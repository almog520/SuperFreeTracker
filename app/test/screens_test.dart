import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:superfreetracker/data/api.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/data/sign_in.dart';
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
      // The price-drop section sits between the radius and the clubs: scroll back up.
      await tester.scrollUntilVisible(find.byKey(const Key('radius')), -200);
      await tester.drag(find.byType(Scrollable).first, const Offset(0, 200));
      await tester.pumpAndSettle();
      await tester.drag(find.byKey(const Key('radius')), const Offset(-500, 0));
      await tester.pumpAndSettle();
      expect(h.settings.radiusKm, lessThan(5));
    });

    testWidgets('drugstores can be left out of comparisons', (tester) async {
      final h = await pumpApp(tester);
      expect(h.settings.area.sectors, isEmpty);
      await openTab(tester, en.navSettings);
      final toggle = find.byKey(const Key('include-drugstores'));
      await tester.scrollUntilVisible(toggle, 200);
      await tester.pumpAndSettle();
      await tester.tap(toggle);
      await tester.pumpAndSettle();
      expect(h.settings.includeDrugstores, isFalse);
      expect(h.settings.area.sectors, ['supermarket']);
      expect(h.settings.area.toQuery()['sector'], ['supermarket']);
      expect(h.settings.toSynced()['include_drugstores'], isFalse);
      h.settings.applySynced({'include_drugstores': true});
      expect(h.settings.includeDrugstores, isTrue);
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

  group('account', () {
    Future<void> openAccount(WidgetTester tester) => openTab(tester, en.navSettings);

    testWidgets('the demo explains sign-in is in the online app', (tester) async {
      await pumpApp(tester);
      await openAccount(tester);
      expect(find.text(en.signInDemo), findsOneWidget);
      expect(find.byKey(const Key('sign-in')), findsNothing);
    });

    testWidgets('first sign-in saves the phone\'s list and settings to the account', (
      tester,
    ) async {
      final server = FakeAccountApi();
      final h = await pumpApp(tester, listIds: [1], auth: FakeAuth(), accountApi: server);
      await openAccount(tester);
      expect(find.text(en.signInWhy), findsOneWidget);
      await tester.tap(find.byKey(const Key('sign-in')));
      await tester.pumpAndSettle();
      expect(h.account.signedIn, isTrue);
      expect(find.text('Almog Cohen'), findsOneWidget);
      expect(find.text('almog@example.com'), findsOneWidget);
      expect(find.text(en.signedInSynced), findsOneWidget);
      expect(server.stored!['language'], 'en');
      expect(server.stored!['items'], [
        {'product_id': 1, 'name_he': h.list.items.single.nameHe, 'qty': 1},
      ]);
    });

    testWidgets('signing in on a new phone brings the saved list and settings', (tester) async {
      final server = FakeAccountApi(
        stored: {
          'language': 'he',
          'theme': 'dark',
          'radius_km': 10,
          'clubs': [2],
          'items': [
            {'product_id': 3, 'name_he': 'חלב', 'qty': 2},
          ],
        },
      );
      final h = await pumpApp(tester, auth: FakeAuth(), accountApi: server);
      await openAccount(tester);
      await tester.tap(find.byKey(const Key('sign-in')));
      await tester.pumpAndSettle();
      expect(h.settings.language, 'he');
      expect(h.settings.theme, ThemeMode.dark);
      expect(h.settings.radiusKm, 10);
      expect(h.settings.clubs, {2});
      expect(h.list.items.single.productId, 3);
      expect(h.list.items.single.qty, 2);
      expect(server.saves, 0, reason: 'taking the account\'s copy must not save it back');
    });

    testWidgets('changes while signed in are saved to the account', (tester) async {
      final server = FakeAccountApi(stored: {'language': 'en'});
      final h = await pumpApp(tester, auth: FakeAuth(saved: true), accountApi: server);
      expect(h.account.signedIn, isTrue);
      h.list.add(4, 'ביצים');
      h.settings.setRadius(7);
      await tester.pumpAndSettle();
      expect(server.stored!['radius_km'], 7);
      expect((server.stored!['items'] as List).single['product_id'], 4);
    });

    testWidgets('closing the sign-in page changes nothing and shows no error', (tester) async {
      final h = await pumpApp(tester, auth: FakeAuth(result: false));
      await openAccount(tester);
      await tester.tap(find.byKey(const Key('sign-in')));
      await tester.pumpAndSettle();
      expect(h.account.signedIn, isFalse);
      expect(find.byKey(const Key('account-problem')), findsNothing);
    });

    testWidgets('a failed sign-in says so, with details to report', (tester) async {
      await pumpApp(tester, auth: FakeAuth(failure: const SignInFailure('invalid_client')));
      await openAccount(tester);
      await tester.tap(find.byKey(const Key('sign-in')));
      await tester.pumpAndSettle();
      expect(find.text(en.signInFailed), findsOneWidget);
      expect(find.text(en.signInDetail('invalid_client')), findsOneWidget);
      // Trying again works.
      expect(tester.widget<FilledButton>(find.byType(FilledButton)).onPressed, isNotNull);
    });

    testWidgets('an expired session signs out and asks to sign in again', (tester) async {
      final server = FakeAccountApi()..error = const ApiException(ApiErrorKind.signedOut);
      final h = await pumpApp(tester, auth: FakeAuth(saved: true), accountApi: server);
      await openAccount(tester);
      expect(h.account.signedIn, isFalse);
      expect(find.text(en.signInExpired), findsOneWidget);
    });

    testWidgets('offline at start stays signed in and saves later', (tester) async {
      final server = FakeAccountApi()..error = const ApiException(ApiErrorKind.offline);
      final h = await pumpApp(tester, auth: FakeAuth(saved: true), accountApi: server);
      expect(h.account.signedIn, isTrue);
      h.list.add(1, 'x');
      await tester.pumpAndSettle();
      server.error = null;
      h.settings.setRadius(3);
      await tester.pumpAndSettle();
      expect(server.stored!['radius_km'], 3);
      expect((server.stored!['items'] as List).length, 1);
    });

    testWidgets('a failed first save keeps you signed in and saves on the next change', (
      tester,
    ) async {
      final server = _FailingSave();
      final h = await pumpApp(tester, auth: FakeAuth(), accountApi: server);
      await openTab(tester, en.navSettings);
      await tester.tap(find.byKey(const Key('sign-in')));
      await tester.pumpAndSettle();
      expect(h.account.signedIn, isTrue);
      expect(find.byKey(const Key('account-problem')), findsNothing);
      server.broken = false;
      h.settings.setRadius(9);
      await tester.pumpAndSettle();
      expect(server.stored!['radius_km'], 9);
    });

    testWidgets('signing out keeps the list on the phone', (tester) async {
      final h = await pumpApp(tester, listIds: [1], auth: FakeAuth(saved: true));
      await openAccount(tester);
      await tester.tap(find.byKey(const Key('sign-out')));
      await tester.pumpAndSettle();
      expect(h.account.signedIn, isFalse);
      expect(h.list.items, hasLength(1));
      expect(find.text(en.signedOutKept), findsOneWidget);
      expect(find.byKey(const Key('sign-in')), findsOneWidget);
    });
  });
}

/// The server's save fails (as it did on Render) until [broken] is cleared.
class _FailingSave extends FakeAccountApi {
  bool broken = true;

  @override
  Future<void> saveSettings(Map<String, dynamic> settings) async {
    if (broken) throw const ApiException(ApiErrorKind.server, 'HTTP 500');
    await super.saveSettings(settings);
  }
}
