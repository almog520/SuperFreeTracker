import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../data/account_api.dart';
import '../data/api.dart';
import '../data/sign_in.dart';
import 'app_state.dart';

enum AccountStatus {
  /// No sign-in in this build (the demo).
  unavailable,
  signedOut,

  /// Signing in or loading the account.
  working,
  signedIn,
}

/// Why the last sign-in didn't work, for the message under the button.
enum AccountProblem { none, failed, offline, expired }

/// The Google account and the sync of settings and list to it.
///
/// Sync rules, simple on purpose:
/// * First sign-in: if the account has saved settings, the phone takes them; if not, the
///   phone's settings are saved to the account.
/// * Opening the app signed in: changes not saved yet go up first; otherwise the phone
///   takes the account's copy (it may have changed on another phone).
/// * While signed in, every change is saved a moment later.
/// * Signing out keeps everything on the phone.
class Account extends ChangeNotifier {
  Account({
    required this.prefs,
    required this.settings,
    required this.list,
    this.auth,
    this.api,
    this.saveDelay = const Duration(seconds: 2),
  }) {
    final cached = prefs.getString(_userKey);
    if (cached != null) _user = AccountUser.fromJson(jsonDecode(cached));
  }

  final SharedPreferences prefs;
  final Settings settings;
  final ShoppingList list;
  final AuthService? auth;
  final AccountApi? api;
  final Duration saveDelay;

  static const _userKey = 'account_user';
  static const _dirtyKey = 'account_dirty';

  AccountStatus _status = AccountStatus.signedOut;
  AccountProblem _problem = AccountProblem.none;
  AccountUser? _user;
  String? _detail;
  Timer? _timer;
  bool _applying = false;
  bool _listening = false;

  AccountStatus get status => auth == null || api == null ? AccountStatus.unavailable : _status;
  AccountProblem get problem => _problem;

  /// Technical detail of the last failure, shown small so it can be reported.
  String? get detail => _detail;
  AccountUser? get user => _user;
  bool get signedIn => status == AccountStatus.signedIn;

  /// At start-up: picks up a session saved on this phone.
  Future<void> init() async {
    if (status == AccountStatus.unavailable) return;
    if (!await auth!.restore()) {
      _setUser(null);
      return;
    }
    _status = AccountStatus.signedIn;
    _listen();
    notifyListeners();
    try {
      _setUser(await api!.me());
      if (prefs.getBool(_dirtyKey) ?? false) {
        await _save();
      } else {
        await _pull();
      }
    } catch (e) {
      // Offline at start: stay signed in with what the phone has; try again on the next change.
      await _handle(e);
    }
  }

  Future<void> signIn() async {
    if (status == AccountStatus.unavailable || _status == AccountStatus.working) return;
    _status = AccountStatus.working;
    _problem = AccountProblem.none;
    _detail = null;
    notifyListeners();
    try {
      if (!await auth!.signIn()) {
        _status = AccountStatus.signedOut;
        notifyListeners();
        return;
      }
      _setUser(await api!.me());
      _status = AccountStatus.signedIn;
      _listen();
      notifyListeners();
    } catch (e) {
      await _failSignIn(e);
      return;
    }
    // Signed in. A sync problem now must not undo that: keep the phone's copy and save later.
    try {
      final saved = await api!.loadSettings();
      if (saved == null) {
        await _save();
      } else {
        _apply(saved);
        prefs.setBool(_dirtyKey, false);
      }
    } catch (e) {
      prefs.setBool(_dirtyKey, true);
      await _handle(e);
    }
  }

  Future<void> _failSignIn(Object e) async {
    await auth!.signOut();
    _setUser(null);
    _status = AccountStatus.signedOut;
    _problem = e is ApiException && e.kind == ApiErrorKind.offline
        ? AccountProblem.offline
        : AccountProblem.failed;
    _detail = e is SignInFailure ? e.detail : '$e';
    notifyListeners();
  }

  Future<void> signOut() async {
    _timer?.cancel();
    if (prefs.getBool(_dirtyKey) ?? false) {
      try {
        await _save();
      } catch (_) {
        // Keep going: signing out must always work.
      }
    }
    _unlisten();
    await auth?.signOut();
    _setUser(null);
    _status = AccountStatus.signedOut;
    _problem = AccountProblem.none;
    _detail = null;
    notifyListeners();
  }

  Map<String, dynamic> _payload() => {...settings.toSynced(), 'items': list.toSynced()};

  void _apply(Map<String, dynamic> saved) {
    _applying = true;
    try {
      settings.applySynced(saved);
      final items = saved['items'];
      if (items is List) list.applySynced(items);
    } finally {
      _applying = false;
    }
  }

  Future<void> _pull() async {
    final saved = await api!.loadSettings();
    if (saved != null) _apply(saved);
  }

  Future<void> _save() async {
    await api!.saveSettings(_payload());
    prefs.setBool(_dirtyKey, false);
  }

  void _changed() {
    if (_applying || _status != AccountStatus.signedIn) return;
    prefs.setBool(_dirtyKey, true);
    _timer?.cancel();
    _timer = Timer(saveDelay, () async {
      try {
        await _save();
      } catch (e) {
        await _handle(e);
      }
    });
  }

  /// A failed background call: a gone session signs out; anything else waits for later.
  Future<void> _handle(Object e) async {
    final gone = e is SignedOutException || (e is ApiException && e.kind == ApiErrorKind.signedOut);
    if (!gone) return;
    _unlisten();
    await auth?.signOut();
    _setUser(null);
    _status = AccountStatus.signedOut;
    _problem = AccountProblem.expired;
    notifyListeners();
  }

  void _listen() {
    if (_listening) return;
    settings.addListener(_changed);
    list.addListener(_changed);
    _listening = true;
  }

  void _unlisten() {
    if (!_listening) return;
    settings.removeListener(_changed);
    list.removeListener(_changed);
    _listening = false;
  }

  void _setUser(AccountUser? u) {
    _user = u;
    u == null ? prefs.remove(_userKey) : prefs.setString(_userKey, jsonEncode(u.toJson()));
  }

  @override
  void dispose() {
    _timer?.cancel();
    _unlisten();
    super.dispose();
  }
}
