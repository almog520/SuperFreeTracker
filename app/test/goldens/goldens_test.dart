// Screenshots of every main screen in Hebrew and English, light and dark, and with large text.
// They catch unintended visual changes, and they are what the UI review looks at.
// Update them after an intended change:  flutter test --update-goldens test/goldens
@Tags(['golden'])
library;

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:superfreetracker/app.dart';

import '../helpers.dart';

Future<void> _loadFonts() async {
  Future<ByteData> asset(String path) => rootBundle.load(path);
  await (FontLoader('Heebo')..addFont(asset('assets/fonts/Heebo.ttf'))).load();
  await (FontLoader('MaterialIcons')..addFont(asset('fonts/MaterialIcons-Regular.otf'))).load();
}

/// Font rendering differs a hair between machines; allow 0.5% of pixels to differ.
class _TolerantComparator extends LocalFileComparator {
  _TolerantComparator(super.testFile);

  @override
  Future<bool> compare(Uint8List imageBytes, Uri golden) async {
    final result = await GoldenFileComparator.compareLists(
      imageBytes,
      await getGoldenBytes(golden),
    );
    if (result.passed || result.diffPercent <= 0.005) return true;
    final error = await generateFailureOutput(result, golden, basedir);
    throw FlutterError(error);
  }
}

typedef _Open = Future<void> Function(WidgetTester tester, String lang);

final _screens = <String, (_Open, List<int>)>{
  'list': ((t, _) async {}, [1, 2, 5]),
  'compare': ((t, lang) => openTab(t, (lang == 'he' ? he : en).navCompare), [1, 2, 3, 4]),
  'product': (
    (t, lang) async {
      await openTab(t, (lang == 'he' ? he : en).navScan);
      await t.tap(find.byKey(const Key('fake-scan')));
      await t.pumpAndSettle();
    },
    const <int>[],
  ),
  'deals': ((t, lang) => openTab(t, (lang == 'he' ? he : en).navDeals), const <int>[]),
  'settings': ((t, lang) => openTab(t, (lang == 'he' ? he : en).navSettings), const <int>[]),
};

void main() {
  setUpAll(() async {
    await _loadFonts();
    final base = (goldenFileComparator as LocalFileComparator).basedir;
    goldenFileComparator = _TolerantComparator(base.resolve('goldens_test.dart'));
  });

  for (final lang in ['he', 'en']) {
    for (final theme in [ThemeMode.light, ThemeMode.dark]) {
      for (final MapEntry(key: name, value: (open, items)) in _screens.entries) {
        testWidgets('$name $lang ${theme.name}', (tester) async {
          await pumpApp(tester, language: lang, theme: theme, listIds: items);
          await open(tester, lang);
          await expectLater(
            find.byType(SftApp),
            matchesGoldenFile('images/${name}_${lang}_${theme.name}.png'),
          );
        });
      }
    }
  }

  testWidgets('onboarding he light', (tester) async {
    await pumpApp(tester, onboarded: false, language: 'he');
    await expectLater(find.byType(SftApp), matchesGoldenFile('images/onboarding_he_light.png'));
  });

  for (final name in ['compare', 'product']) {
    testWidgets('$name he large text', (tester) async {
      tester.platformDispatcher.textScaleFactorTestValue = 1.4;
      addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
      final (open, items) = _screens[name]!;
      await pumpApp(tester, language: 'he', listIds: items);
      await open(tester, 'he');
      await expectLater(find.byType(SftApp), matchesGoldenFile('images/${name}_he_large.png'));
    });
  }

  for (final (lang, signedIn) in [('he', true), ('en', true), ('he', false)]) {
    final state = signedIn ? 'signed_in' : 'signed_out';
    testWidgets('account $lang $state', (tester) async {
      await pumpApp(
        tester,
        language: lang,
        auth: FakeAuth(saved: signedIn),
      );
      await openTab(tester, (lang == 'he' ? he : en).navSettings);
      await expectLater(
        find.byType(SftApp),
        matchesGoldenFile('images/account_${lang}_$state.png'),
      );
    });
  }
}
