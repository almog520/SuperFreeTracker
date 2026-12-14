import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import 'package:ota_update/ota_update.dart';

/// This APK's build number, set by CI: --dart-define=APP_BUILD=`run number`.
/// 0 (local and pull-request builds) turns update checks off.
const appBuild = int.fromEnvironment('APP_BUILD');

/// A newer APK published on the repository's Releases page.
class AppUpdate {
  const AppUpdate({required this.build, required this.apkUrl, this.notes = ''});
  final int build;
  final String apkUrl;
  final String notes;
}

/// Finds the newest published APK.
abstract class UpdateSource {
  Future<AppUpdate?> latest();
}

/// Reads the latest GitHub Release. CI tags each release `build-N` and attaches
/// `superfreetracker.apk` (see .github/workflows/app-ci.yml).
class GitHubReleases implements UpdateSource {
  GitHubReleases({this.repo = 'almog520/SuperFreeTracker', http.Client? client})
    : _client = client ?? http.Client();

  final String repo;
  final http.Client _client;

  static const apkName = 'superfreetracker.apk';

  @override
  Future<AppUpdate?> latest() async {
    final res = await _client
        .get(
          Uri.parse('https://api.github.com/repos/$repo/releases/latest'),
          headers: {'Accept': 'application/vnd.github+json'},
        )
        .timeout(const Duration(seconds: 15));
    if (res.statusCode == 404) return null; // nothing published yet
    if (res.statusCode != 200) throw Exception('GitHub answered ${res.statusCode}');
    return parse(jsonDecode(res.body) as Map<String, dynamic>);
  }

  /// The release as an update, or null if it isn't one of ours.
  static AppUpdate? parse(Map<String, dynamic> release) {
    final m = RegExp(r'^build-(\d+)$').firstMatch(release['tag_name'] as String? ?? '');
    if (m == null) return null;
    final assets = (release['assets'] as List? ?? const []).cast<Map<String, dynamic>>();
    final apk = assets.where((a) => a['name'] == apkName).firstOrNull;
    if (apk == null) return null;
    return AppUpdate(
      build: int.parse(m.group(1)!),
      apkUrl: apk['browser_download_url'] as String,
      notes: (release['body'] as String? ?? '').trim(),
    );
  }
}

/// Downloads an APK and opens Android's installer for it. Progress is 0-100.
abstract class ApkInstaller {
  Stream<int> install(String url);
}

class OtaInstaller implements ApkInstaller {
  @override
  Stream<int> install(String url) async* {
    // A new OtaUpdate per run: the plugin keeps the stream of its first run.
    await for (final e in OtaUpdate().execute(url, destinationFilename: GitHubReleases.apkName)) {
      switch (e.status) {
        case OtaStatus.DOWNLOADING:
          yield int.tryParse(e.value ?? '') ?? 0;
        case OtaStatus.INSTALLING:
        case OtaStatus.INSTALLATION_DONE:
          yield 100;
          return;
        default:
          throw Exception('${e.status.name}: ${e.value ?? ''}');
      }
    }
  }
}

enum UpdatePhase { idle, checking, upToDate, available, downloading, installing, failed }

/// Checks for a newer APK at launch and installs it when asked.
class Updater extends ChangeNotifier {
  Updater({required this.source, required this.installer, this.currentBuild = appBuild});

  /// Never finds anything: for tests and builds without a build number.
  static final off = Updater(source: _NoSource(), installer: _NoInstaller(), currentBuild: 0);

  final UpdateSource source;
  final ApkInstaller installer;
  final int currentBuild;

  UpdatePhase phase = UpdatePhase.idle;
  AppUpdate? update;
  int progress = 0;
  bool dismissed = false;

  /// Update checks only make sense in a build CI numbered.
  bool get enabled => currentBuild > 0;

  Future<void> check() async {
    if (!enabled || phase == UpdatePhase.checking || _busy) return;
    _set(UpdatePhase.checking);
    try {
      final u = await source.latest();
      if (u != null && u.build > currentBuild) {
        update = u;
        _set(UpdatePhase.available);
      } else {
        update = null;
        _set(UpdatePhase.upToDate);
      }
    } catch (_) {
      // Offline or GitHub is busy: try again at the next launch.
      _set(UpdatePhase.idle);
    }
  }

  Future<void> install() async {
    final u = update;
    if (u == null || _busy) return;
    progress = 0;
    _set(UpdatePhase.downloading);
    try {
      await for (final p in installer.install(u.apkUrl)) {
        progress = p;
        notifyListeners();
      }
      // Android's installer is now on screen; the app restarts once it's done.
      _set(UpdatePhase.installing);
    } catch (_) {
      _set(UpdatePhase.failed);
    }
  }

  void dismiss() {
    dismissed = true;
    notifyListeners();
  }

  bool get _busy => phase == UpdatePhase.downloading;

  void _set(UpdatePhase p) {
    phase = p;
    notifyListeners();
  }
}

class _NoSource implements UpdateSource {
  @override
  Future<AppUpdate?> latest() async => null;
}

class _NoInstaller implements ApkInstaller {
  @override
  Stream<int> install(String url) => const Stream.empty();
}
