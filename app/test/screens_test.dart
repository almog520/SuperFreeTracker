import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:superfreetracker/data/api.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/design/components.dart';
import 'package:superfreetracker/state/app_state.dart';

import 'helpers.dart';

void main() {
  group('onboarding', () {
    testWidgets('choose English, skip location, land on an empty list', (tester) async {
      final h = await pumpApp(tester, onboarded: false, language: '');
      expect(find.text(en.welcomeTitle), findsOneWidget);
      await tester.tap(find.text('English'));
      await tester.pumpAndSettle();
      await tester.tap(find.text(en.continueLabel));
      await tester.pumpAndSettle();
      await tester.tap(find.text(en.notNow));
      await tester.pumpAndSettle();
      expect(h.settings.onboarded, isTrue);
      expect(h.settings.usingGps, isFalse);
      expect(find.text(en.listEmptyTitle), findsOneWidget);
    });

    testWidgets('allowing location uses the phone position', (tester) async {
      final h = await pumpApp(
        tester,
        onboarded: false,
        location: FakeLocation((lat: 32.0, lon: 34.8)),
      );
      await tester.tap(find.text(en.continueLabel));
      await tester.pumpAndSettle();
      await tester.tap(find.text(en.allowLocation));
      await tester.pumpAndSettle();
      expect(h.settings.usingGps, isTrue);
      expect(h.settings.area.lat, 32.0);
    });
  });

  group('list', () {
    testWidgets('search, add, change quantity, remove and undo, then compare', (tester) async {
      final h = await pumpApp(tester);
      expect(find.text(en.demoBanner), findsOneWidget);
      await tester.enterText(find.byKey(const Key('search')), 'חלב');
      await tester.pump(const Duration(milliseconds: 400));
      await tester.pumpAndSettle();
      await tester.tap(find.byKey(const Key('add-1')));
      await tester.pumpAndSettle();
      expect(h.list.items.single.productId, 1);

      await tester.tap(
        find.byTooltip(
          MaterialLocalizations.of(tester.element(find.byKey(const Key('search'))))
              .deleteButtonTooltip,
        ),
      );
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('item-1')), findsOneWidget);

      await tester.tap(find.byTooltip(en.increase));
      await tester.pumpAndSettle();
      expect(h.list.items.single.qty, 2);

      await tester.tap(find.byKey(const Key('remove-1')));
      await tester.pumpAndSettle();
      expect(h.list.items, isEmpty);
      await tester.tap(find.text(en.undo));
      await tester.pumpAndSettle();
      expect(h.list.items.single.qty, 2);

      await tester.tap(find.byKey(const Key('compare-button')));
      await tester.pumpAndSettle();
      expect(find.text(en.cheapest), findsOneWidget);
    });

    testWidgets('a search with no match says so', (tester) async {
      await pumpApp(tester);
      await tester.enterText(find.byKey(const Key('search')), 'zzzz');
      await tester.pump(const Duration(milliseconds: 400));
      await tester.pumpAndSettle();
      expect(find.text(en.noResults), findsOneWidget);
    });
  });

  group('compare', () {
    testWidgets('empty list points back to the list', (tester) async {
      await pumpApp(tester);
      await openTab(tester, en.navCompare);
      expect(find.text(en.compareEmptyTitle), findsOneWidget);
      await tester.tap(find.text(en.goToList));
      await tester.pumpAndSettle();
      expect(find.text(en.listEmptyTitle), findsOneWidget);
    });

    testWidgets('branches cheapest first, club savings, branch details', (tester) async {
      await pumpApp(tester, listIds: [1, 2, 3, 4]);
      await openTab(tester, en.navCompare);
      expect(find.text(en.cheapest), findsOneWidget);
      await tester.scrollUntilVisible(find.text(en.clubSavingsTitle), 200);
      expect(find.text(en.clubSavingsTitle), findsOneWidget);
      await tester.scrollUntilVisible(find.byType(AppBar), -200);
      await tester.tap(find.text(en.cheapest));
      await tester.pumpAndSettle();
      expect(find.text(en.branchDetails), findsOneWidget);
    });

    testWidgets('offline shows an error with retry that recovers', (tester) async {
      final api = DemoPriceApi(failWith: ApiErrorKind.offline);
      await pumpApp(tester, listIds: [1], api: api);
      await openTab(tester, en.navCompare);
      expect(find.text(en.errorOffline), findsOneWidget);
      api.failWith = null;
      await tester.tap(find.text(en.retry));
      await tester.pumpAndSettle();
      expect(find.text(en.cheapest), findsOneWidget);
    });
  });

  group('scan', () {
    testWidgets('a scanned fake sale shows the warning and can be added', (tester) async {
      final h = await pumpApp(tester);
      await openTab(tester, en.navScan);
      await tester.tap(find.byKey(const Key('fake-scan')));
      await tester.pumpAndSettle();
      expect(find.text(en.pricesNearby), findsOneWidget);
      expect(find.text(en.verdictFake), findsOneWidget);
      await tester.tap(find.byKey(const Key('add-to-list')));
      await tester.pumpAndSettle();
      expect(h.list.contains(5), isTrue);
    });

    testWidgets('an unknown typed barcode offers to scan again', (tester) async {
      await pumpApp(tester);
      await openTab(tester, en.navScan);
      await tester.enterText(find.byKey(const Key('barcode-field')), '123');
      await tester.tap(find.byKey(const Key('check-button')));
      await tester.pumpAndSettle();
      expect(find.text(en.unknownBarcodeTitle), findsOneWidget);
      await tester.tap(find.text(en.scanAgain));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('barcode-field')), findsOneWidget);
    });

    testWidgets('choosing another branch shows its history', (tester) async {
      await pumpApp(tester);
      await openTab(tester, en.navScan);
      await tester.tap(find.byKey(const Key('fake-scan')));
      await tester.pumpAndSettle();
      final other = find.byKey(const Key('price-12'));
      await tester.scrollUntilVisible(other, 200);
      await tester.drag(find.byType(Scrollable).first, const Offset(0, -150));
      await tester.pumpAndSettle();
      await tester.tap(other);
      await tester.pumpAndSettle();
      final name = isolate(DemoPriceApi.storesData.firstWhere((s) => s.id == 12).name);
      expect(find.text(en.priceHistory(name)), findsOneWidget);
    });
  });

  group('deals', () {
    testWidgets('real deals only; add one to the list', (tester) async {
      final h = await pumpApp(tester);
      await openTab(tester, en.navDeals);
      expect(find.text(en.dealsTitle), findsWidgets);
      expect(find.byKey(const Key('deal-5-11')), findsNothing, reason: 'fake coffee sale');
      final add = find.byKey(const Key('deal-add-2'));
      await tester.tap(add.first);
      await tester.pumpAndSettle();
      expect(h.list.contains(2), isTrue);
    });
  });

  group('settings', () {
    testWidgets('Hebrew switches the app to right-to-left', (tester) async {
      final h = await pumpApp(tester);
      await openTab(tester, en.navSettings);
      await tester.tap(find.text('עברית'));
      await tester.pumpAndSettle();
      expect(h.settings.language, 'he');
      expect(Directionality.of(tester.element(find.byType(NavigationBar))), TextDirection.rtl);
      expect(find.text(he.settingsTitle), findsWidgets);
    });

    testWidgets('clubs, dark theme and radius are saved', (tester) async {
      final h = await pumpApp(tester);
      await openTab(tester, en.navSettings);
      await tester.tap(find.text(en.themeDark));
      await tester.pumpAndSettle();
      expect(h.settings.theme, ThemeMode.dark);
      final club = find.byKey(const Key('club-2'));
      await tester.scrollUntilVisible(club, 200);
      await tester.drag(find.byType(Scrollable).first, const Offset(0, -200));
      await tester.pumpAndSettle();
      await tester.tap(club);
      await tester.pumpAndSettle();
      expect(h.settings.clubs, {2});
      await tester.drag(find.byKey(const Key('radius')), const Offset(-500, 0));
      await tester.pumpAndSettle();
      expect(h.settings.radiusKm, lessThan(5));
    });

    testWidgets('location refused keeps Holon and explains', (tester) async {
      final h = await pumpApp(tester);
      await openTab(tester, en.navSettings);
      await tester.tap(find.byKey(const Key('use-gps')));
      await tester.pumpAndSettle();
      expect(h.settings.usingGps, isFalse);
      expect(h.settings.area.lat, holon.lat);
      expect(find.text(en.locationDenied), findsOneWidget);
    });
  });
}
