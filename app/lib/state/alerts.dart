import 'dart:async';

import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../data/api.dart';
import '../data/models.dart';

/// Price drops on the list's items, and which of them the shopper has already seen.
///
/// The app asks the service on start, when the list or the area changes, and when the alerts
/// screen is pulled down. The service compares with a week ago, so a drop stays listed for a
/// week; [unseen] counts only the ones not shown yet (a further drop of the same item counts
/// again). The background check (see background/alert_worker.dart) uses the same keys to
/// notify about each drop once.
class PriceAlerts extends ChangeNotifier {
  PriceAlerts(this._prefs) {
    _seen = {...?_prefs.getStringList(seenKey)};
    _notify = _prefs.getBool(notifyKey) ?? false;
  }

  static const seenKey = 'alerts_seen';
  static const notifiedKey = 'alerts_notified';
  static const notifyKey = 'alerts_notify';

  /// Keys older than this many are dropped, so the stored sets stay small.
  static const keep = 300;

  final SharedPreferences _prefs;
  late Set<String> _seen;
  late bool _notify;
  List<PriceAlert> _alerts = [];
  Object? _error;
  bool _loading = false;
  Object? _lastQuery;

  List<PriceAlert> get alerts => List.unmodifiable(_alerts);
  Object? get error => _error;
  bool get loading => _loading;
  bool isNew(PriceAlert a) => !_seen.contains(a.key);
  int get unseen => _alerts.where(isNew).length;

  /// Phone notifications when a background check finds a new drop (off until turned on).
  bool get notify => _notify;

  void setNotify(bool on) {
    _notify = on;
    _prefs.setBool(notifyKey, on);
    notifyListeners();
  }

  /// Asks the service again, unless the same list and area were asked already (pass
  /// [force] to ask anyway). Errors are kept in [error]; the last good result stays.
  Future<void> refresh(PriceApi api, List<ListEntry> items, Area area, {bool force = false}) async {
    final query = Object.hash(
      Object.hashAll([for (final i in items) Object.hash(i.productId, i.qty)]),
      area.lat,
      area.lon,
      area.radiusKm,
      Object.hashAllUnordered(area.clubs),
    );
    if (!force && query == _lastQuery) return;
    _lastQuery = query;
    if (items.isEmpty) {
      _alerts = [];
      _error = null;
      notifyListeners();
      return;
    }
    _loading = true;
    notifyListeners();
    try {
      _alerts = await api.alerts(items, area);
      _error = null;
    } catch (e) {
      _error = e;
      _lastQuery = null; // try again next time
    } finally {
      _loading = false;
      notifyListeners();
    }
  }

  /// The shopper opened the alerts: what is listed now is no longer new.
  void markAllSeen() {
    if (unseen == 0) return;
    final kept = merge(_prefs.getStringList(seenKey), [for (final a in _alerts) a.key]);
    unawaited(_prefs.setStringList(seenKey, kept));
    _seen = kept.toSet();
    notifyListeners();
  }

  /// A tapped notification asks the app to show the alerts.
  bool _openRequested = false;
  bool get openRequested => _openRequested;

  void requestOpen() {
    _openRequested = true;
    notifyListeners();
  }

  void opened() => _openRequested = false;

  /// [old] with [keys] added at the end, keeping the newest [keep].
  static List<String> merge(List<String>? old, Iterable<String> keys) {
    final all = [...?old];
    for (final k in keys) {
      all
        ..remove(k)
        ..add(k);
    }
    return all.length > keep ? all.sublist(all.length - keep) : all;
  }
}
