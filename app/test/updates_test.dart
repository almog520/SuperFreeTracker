import 'dart:async';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:superfreetracker/data/updates.dart';

import 'helpers.dart';

class FakeSource implements UpdateSource {
  FakeSource(this.update);
  AppUpdate? update;
  int calls = 0;

  @override
  Future<AppUpdate?> latest() async {
    calls++;
    return update;
  }
}

class FakeInstaller implements ApkInstaller {
  final urls = <String>[];
  bool fail = false;

  @override
  Stream<int> install(String url) async* {
    urls.add(url);
    yield 50;
    if (fail) throw Exception('no network');
    yield 100;
  }
}

const build7 = AppUpdate(build: 7, apkUrl: 'https://example.com/7.apk');

void main() {
  group('reading GitHub Releases', () {
    test('a build-N release with the APK is an update', () {
      final u = GitHubReleases.parse({
        'tag_name': 'build-42',
        'body': 'Faster search\n',
        'assets': [
          {'name': 'other.txt', 'browser_download_url': 'https://x/other.txt'},
          {'name': 'superfreetracker.apk', 'browser_download_url': 'https://x/sft.apk'},
        ],
      });
      expect(u?.build, 42);
      expect(u?.apkUrl, 'https://x/sft.apk');
      expect(u?.notes, 'Faster search');
    });

    test('other tags, or no APK, are ignored', () {
      expect(GitHubReleases.parse({'tag_name': 'v1.0', 'assets': []}), isNull);
      expect(GitHubReleases.parse({'tag_name': 'build-3', 'assets': []}), isNull);
    });
  });

  group('updater', () {
    test('a newer build is offered, the same build is not', () async {
      final newer = Updater(
        source: FakeSource(build7),
        installer: FakeInstaller(),
        currentBuild: 6,
      );
      await newer.check();
      expect(newer.phase, UpdatePhase.available);

      final same = Updater(source: FakeSource(build7), installer: FakeInstaller(), currentBuild: 7);
      await same.check();
      expect(same.phase, UpdatePhase.upToDate);
    });

    test('builds without a number never check', () async {
      final source = FakeSource(build7);
      final u = Updater(source: source, installer: FakeInstaller(), currentBuild: 0);
      await u.check();
      expect(source.calls, 0);
      expect(u.phase, UpdatePhase.idle);
    });

    test('no network: nothing shown, try again next launch', () async {
      final u = Updater(source: _Failing(), installer: FakeInstaller(), currentBuild: 1);
      await u.check();
      expect(u.phase, UpdatePhase.idle);
    });
  });

  group('update banner', () {
    testWidgets('one tap downloads the new APK and opens the installer', (tester) async {
      final installer = FakeInstaller();
      final u = Updater(source: FakeSource(build7), installer: installer, currentBuild: 6);
      await u.check();
      await pumpApp(tester, updater: u);
      expect(find.text(en.updateAvailable), findsOneWidget);
      await tester.tap(find.byKey(const Key('update-now')));
      await tester.pumpAndSettle();
      expect(installer.urls, [build7.apkUrl]);
      expect(find.text(en.updateInstalling), findsOneWidget);
    });

    testWidgets('a failed download can be retried', (tester) async {
      final installer = FakeInstaller()..fail = true;
      final u = Updater(source: FakeSource(build7), installer: installer, currentBuild: 6);
      await u.check();
      await pumpApp(tester, updater: u);
      await tester.tap(find.byKey(const Key('update-now')));
      await tester.pumpAndSettle();
      expect(find.text(en.updateFailed), findsOneWidget);
      installer.fail = false;
      await tester.tap(find.byKey(const Key('update-now')));
      await tester.pumpAndSettle();
      expect(installer.urls, hasLength(2));
      expect(find.text(en.updateInstalling), findsOneWidget);
    });

    testWidgets('closing the banner hides it', (tester) async {
      final u = Updater(source: FakeSource(build7), installer: FakeInstaller(), currentBuild: 6);
      await u.check();
      await pumpApp(tester, updater: u);
      await tester.tap(find.byTooltip('Close'));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('update-banner')), findsNothing);
    });

    testWidgets('no banner when the app is up to date', (tester) async {
      final u = Updater(source: FakeSource(null), installer: FakeInstaller(), currentBuild: 6);
      await u.check();
      await pumpApp(tester, updater: u);
      expect(find.byKey(const Key('update-banner')), findsNothing);
    });
  });

  group('settings', () {
    testWidgets('shows the version and checks for updates on request', (tester) async {
      final source = FakeSource(null);
      final u = Updater(source: source, installer: FakeInstaller(), currentBuild: 6);
      await pumpApp(tester, updater: u);
      await openTab(tester, en.navSettings);
      final check = find.byKey(const Key('check-updates'));
      await tester.scrollUntilVisible(check, 300);
      expect(find.text(en.appVersion('1.0.6')), findsOneWidget);
      await tester.tap(check);
      await tester.pumpAndSettle();
      expect(find.text(en.upToDate), findsOneWidget);

      source.update = build7;
      await tester.tap(check);
      await tester.pumpAndSettle();
      expect(find.text(en.updateAvailable), findsOneWidget);
    });
  });
}

class _Failing implements UpdateSource {
  @override
  Future<AppUpdate?> latest() => Future.error(TimeoutException('offline'));
}
