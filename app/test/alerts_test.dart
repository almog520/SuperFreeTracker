import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:superfreetracker/background/alert_worker.dart';
import 'package:superfreetracker/data/api.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/state/alerts.dart';

import 'helpers.dart';

/// Scrolls the settings until the switch is clear of the navigation bar.
Future<void> showSwitch(WidgetTester tester) async {
  final settings = find.byType(ListView).last;
  await tester.scrollUntilVisible(
    find.byKey(const Key('alerts-notify')),
    200,
    scrollable: find.descendant(of: settings, matching: find.byType(Scrollable)).first,
  ); // fmt: skip
  await tester.drag(settings, const Offset(0, -300));
  await tester.pumpAndSettle();
}

void main() {
  group('alerts screen', () {
    testWidgets('a bell counts new drops; opening them clears the count', (tester) async {
      final h = await pumpApp(tester, listIds: [1, 3, 6]);
      // Milk and hummus got cheaper (sample data); eggs did not.
      expect(h.alerts.unseen, 2);
      expect(
        find.descendant(of: find.byKey(const Key('alerts-button')), matching: find.text('2')),
        findsOneWidget,
      ); // fmt: skip
      await tester.tap(find.byKey(const Key('alerts-button')));
      await tester.pumpAndSettle();
      expect(find.text(en.alertsTitle), findsOneWidget);
      expect(find.byKey(const Key('alert-1')), findsOneWidget);
      expect(find.byKey(const Key('alert-6')), findsOneWidget);
      expect(find.byKey(const Key('alert-3')), findsNothing);
      expect(find.text(en.alertNew), findsNWidgets(2));
      expect(h.alerts.unseen, 0);

      // Biggest drop first: hummus 9.90 -> 8.50 (14%), then milk 6.90 -> 6.50 (6%).
      final hummus = tester.getTopLeft(find.byKey(const Key('alert-6')));
      final milk = tester.getTopLeft(find.byKey(const Key('alert-1')));
      expect(hummus.dy, lessThan(milk.dy));

      await tester.tap(find.byKey(const Key('alert-6')));
      await tester.pumpAndSettle();
      expect(find.text('חומוס 400 גרם'), findsWidgets); // the product page
    });

    testWidgets('a new item that got cheaper counts again', (tester) async {
      final h = await pumpApp(tester, listIds: [1]);
      expect(h.alerts.unseen, 1);
      h.alerts.markAllSeen();
      h.list.add(6, 'חומוס 400 גרם');
      await tester.pumpAndSettle();
      expect(h.alerts.unseen, 1);
    });

    testWidgets('nothing cheaper: an empty, explained screen', (tester) async {
      await pumpApp(tester, listIds: [3]);
      await tester.tap(find.byKey(const Key('alerts-button')));
      await tester.pumpAndSettle();
      expect(find.text(en.alertsEmptyTitle), findsOneWidget);
    });

    testWidgets('a tapped notification opens the alerts', (tester) async {
      await pumpApp(tester, listIds: [1], openAlerts: true);
      expect(find.byKey(const Key('alert-1')), findsOneWidget);
    });

    testWidgets('Hebrew', (tester) async {
      await pumpApp(tester, language: 'he', listIds: [1]);
      await tester.tap(find.byKey(const Key('alerts-button')));
      await tester.pumpAndSettle();
      expect(find.text(he.alertsTitle), findsOneWidget);
      expect(find.textContaining('הכי זול בסביבה'), findsOneWidget);
    });
  });

  group('notifications switch', () {
    testWidgets('turns on when Android allows it', (tester) async {
      final h = await pumpApp(tester);
      await openTab(tester, en.navSettings);
      await showSwitch(tester);
      await tester.tap(find.byKey(const Key('alerts-notify')));
      await tester.pumpAndSettle();
      expect(h.alerts.notify, isTrue);
      await tester.tap(find.byKey(const Key('alerts-notify')));
      await tester.pumpAndSettle();
      expect(h.alerts.notify, isFalse);
    });

    testWidgets('stays off and says why when notifications are blocked', (tester) async {
      final h = await pumpApp(tester, alertScheduler: const NoAlertScheduler(allowed: false));
      await openTab(tester, en.navSettings);
      await showSwitch(tester);
      await tester.tap(find.byKey(const Key('alerts-notify')));
      await tester.pumpAndSettle();
      expect(h.alerts.notify, isFalse);
      expect(find.text(en.alertsNotifyDenied), findsOneWidget);
    });
  });

  group('background check', () {
    Future<SharedPreferences> prefsWith(Map<String, Object> values) async {
      SharedPreferences.setMockInitialValues({
        'list': '[{"id":1,"name":"חלב","qty":1},{"id":6,"name":"חומוס","qty":1}]',
        ...values,
      });
      return SharedPreferences.getInstance();
    }

    test('notifies once about new drops, in the chosen language', () async {
      final prefs = await prefsWith({PriceAlerts.notifyKey: true, 'language': 'en'});
      final shown = <(String, String)>[];
      Future<void> show(String t, String b) async => shown.add((t, b));
      expect(await checkAndNotify(api: DemoPriceApi(), prefs: prefs, show: show), isTrue);
      expect(shown, [(en.alertNotifyMany('2'), 'חומוס 400 גרם · חלב 3% 1 ליטר')]);
      expect(await checkAndNotify(api: DemoPriceApi(), prefs: prefs, show: show), isTrue);
      expect(shown, hasLength(1)); // already told
    });

    test('one drop: the item, its price and the branch', () async {
      final prefs = await prefsWith({
        PriceAlerts.notifyKey: true,
        PriceAlerts.seenKey: ['6:12:850'], // hummus was seen in the app
      });
      final shown = <(String, String)>[];
      await checkAndNotify(
        api: DemoPriceApi(),
        prefs: prefs,
        show: (t, b) async => shown.add((t, b)),
        deviceLocale: const Locale('he'),
      );
      expect(shown.single.$1, startsWith('חלב 3% 1 ליטר עכשיו ב-'));
      expect(shown.single.$2, contains('רמי לוי חולון'));
    });

    test('off, or offline: nothing shown; offline asks Android to retry', () async {
      var shown = 0;
      Future<void> show(String t, String b) async => shown++;
      final off = await prefsWith({});
      expect(await checkAndNotify(api: DemoPriceApi(), prefs: off, show: show), isTrue);
      final on = await prefsWith({PriceAlerts.notifyKey: true});
      final offline = DemoPriceApi(failWith: ApiErrorKind.offline);
      expect(await checkAndNotify(api: offline, prefs: on, show: show), isFalse);
      expect(shown, 0);
    });
  });
}
