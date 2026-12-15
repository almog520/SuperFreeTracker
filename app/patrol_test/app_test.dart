// End-to-end: the real app on an Android emulator, with the real camera and location
// permission dialogs, on sample data. Run: patrol test -t patrol_test/app_test.dart
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:patrol/patrol.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:workmanager/workmanager.dart';
import 'package:superfreetracker/app.dart';
import 'package:superfreetracker/background/alert_worker.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/data/receipt_reader.dart';
import 'package:superfreetracker/l10n/app_localizations.dart';
import 'package:superfreetracker/state/account.dart';
import 'package:superfreetracker/state/alerts.dart';
import 'package:superfreetracker/state/app_state.dart';

final en = lookupL10n(const Locale('en'));
final he = lookupL10n(const Locale('he'));

/// A receipt drawn on the device (no photo of a real one in the repository): black text
/// on white, saved as a PNG in the temp folder.
Future<String> drawReceipt() async {
  const lines = [
    'SUPER TEST LTD',
    '13/12/2026 19:47',
    '7290000000015   MILK 3%      6.90',
    '7290000000022   BREAD       10.00',
    'TOTAL                       16.90',
  ];
  final rec = ui.PictureRecorder();
  final canvas = ui.Canvas(rec)
    ..drawRect(const ui.Rect.fromLTWH(0, 0, 1100, 700), ui.Paint()..color = Colors.white);
  for (var i = 0; i < lines.length; i++) {
    final b = ui.ParagraphBuilder(ui.ParagraphStyle(fontSize: 40, fontFamily: 'monospace'))
      ..pushStyle(ui.TextStyle(color: Colors.black))
      ..addText(lines[i]);
    final para = b.build()..layout(const ui.ParagraphConstraints(width: 1050));
    canvas.drawParagraph(para, ui.Offset(30, 40 + i * 120.0));
  }
  final image = await rec.endRecording().toImage(1100, 700);
  final png = await image.toByteData(format: ui.ImageByteFormat.png);
  final file = File('${Directory.systemTemp.path}/receipt_e2e.png');
  await file.writeAsBytes(png!.buffer.asUint8List());
  return file.path;
}

/// The notifier the app was started with (initialized, so a tap opens the alerts).
late AlertNotifier startedNotifier;

Future<SharedPreferences> startApp(PatrolIntegrationTester $) async {
  final prefs = await SharedPreferences.getInstance();
  await prefs.clear();
  final settings = Settings(prefs);
  final list = ShoppingList(prefs);
  // Price-drop notifications as in main.dart: the real scheduler and notifier.
  final alerts = PriceAlerts(prefs);
  final notifier = startedNotifier = AlertNotifier();
  await Workmanager().initialize(alertCallbackDispatcher);
  await notifier.init(onTap: alerts.requestOpen);
  await $.pumpWidgetAndSettle(
    SftApp(
      api: DemoPriceApi(delay: const Duration(milliseconds: 200)),
      settings: settings,
      list: list,
      account: Account(prefs: prefs, settings: settings, list: list),
      alerts: alerts,
      alertScheduler: WorkmanagerAlertScheduler(notifier),
      location: GpsLocationService(),
      demo: true,
    ),
  );
  return prefs;
}

/// Grants the system permission dialog. A freshly booted emulator can take a while to show
/// it, so this looks for up to 45 seconds.
Future<void> allowIfAsked(PatrolIntegrationTester $) async {
  for (var i = 0; i < 3; i++) {
    if (await $.platform.mobile.isPermissionDialogVisible(timeout: const Duration(seconds: 15))) {
      await $.platform.mobile.grantPermissionWhenInUse();
      await $.pumpAndSettle();
      return;
    }
  }
  // Some emulator images draw the dialog with other view ids than Patrol knows: tap the
  // button by its text instead (location: "While using the app"; notifications: "Allow").
  for (final text in ['While using the app', 'Allow']) {
    try {
      await $.platform.mobile.tap(Selector(text: text), timeout: const Duration(seconds: 3));
      await $.pumpAndSettle();
      return;
    } catch (_) {
      // not on screen
    }
  }
}

/// Waits for [target] while answering the permission dialog whenever it shows. On a busy
/// emulator the dialog can appear late, or be missed by one look, so this keeps checking
/// both instead of betting on the dialog's timing.
Future<void> allowUntilVisible(
  PatrolIntegrationTester $,
  String target, {
  Duration timeout = const Duration(seconds: 90),
}) async {
  final end = DateTime.now().add(timeout);
  while (DateTime.now().isBefore(end)) {
    await $.pump(const Duration(milliseconds: 500));
    if ($(target).exists) return;
    if (await $.platform.mobile.isPermissionDialogVisible(timeout: const Duration(seconds: 3))) {
      await $.platform.mobile.grantPermissionWhenInUse();
    }
  }
  await $(target).waitUntilVisible(); // fails with Patrol's usual message
}

Future<void> openTab(PatrolIntegrationTester $, String label) async {
  await $(NavigationBar).$(label).tap();
}

void main() {
  patrolTest('first run: language, location permission, then an empty list', ($) async {
    await startApp($);
    await $(en.welcomeTitle).waitUntilVisible();
    await $('English').tap();
    await $(en.continueLabel).tap();
    await $(en.allowLocation).tap();
    // Grant the dialog whenever it shows; then finding the position takes up to 8 seconds.
    await allowUntilVisible($, en.listEmptyTitle);
  });

  patrolTest('build a list and compare it across branches', ($) async {
    await startApp($);
    await $('English').tap();
    await $(en.continueLabel).tap();
    await $(en.notNow).tap();

    await $(const Key('search')).enterText('חלב');
    await $(const Key('add-1')).tap();
    await $(const Key('search')).enterText('לחם');
    await $(const Key('add-2')).tap();
    await $(Icons.close).tap();
    await $(const Key('item-2')).waitUntilVisible();

    await $(const Key('compare-button')).tap();
    await $(en.cheapest).waitUntilVisible();
    await $(en.cheapest).tap();
    await $(en.branchDetails).waitUntilVisible();
    await $.tester.pageBack();
    await $.pumpAndSettle();
    await $(en.cheapest).waitUntilVisible();

    // A Tiv Taam item makes its club worth joining.
    await openTab($, en.navList);
    await $(const Key('search')).enterText('קולה');
    await $(const Key('add-4')).tap();
    await openTab($, en.navCompare);
    await $(en.clubSavingsTitle).scrollTo();
  });

  patrolTest('scan: camera permission, typed barcode, fake-sale warning', ($) async {
    await startApp($);
    await $('English').tap();
    await $(en.continueLabel).tap();
    await $(en.notNow).tap();

    await openTab($, en.navScan);
    await allowIfAsked($); // the camera
    await $(const Key('barcode-field')).enterText('7290000000053');
    await $(const Key('check-button')).tap();
    await $(en.verdictFake).waitUntilVisible();
    await $(const Key('add-to-list')).tap();
    await $(en.inList).waitUntilVisible();

    await $.tester.pageBack();
    await $.pumpAndSettle();
    await $(const Key('barcode-field')).enterText('123');
    await $(const Key('check-button')).tap();
    await $(en.unknownBarcodeTitle).waitUntilVisible();
    await $(en.scanAgain).tap();
    await $(const Key('barcode-field')).waitUntilVisible();
  });

  patrolTest('deals and settings; Hebrew turns the app right-to-left', ($) async {
    await startApp($);
    await $('English').tap();
    await $(en.continueLabel).tap();
    await $(en.notNow).tap();

    await openTab($, en.navDeals);
    await $(const Key('deal-add-2')).tap();
    await $(en.inList).waitUntilVisible();

    await openTab($, en.navSettings);
    await $('עברית').tap();
    await $(he.settingsTitle).waitUntilVisible();
    expect(Directionality.of($.tester.element(find.byType(NavigationBar))), TextDirection.rtl);
  });

  patrolTest('price drops: notification permission, a notification, tap opens the alerts', (
    $,
  ) async {
    final prefs = await startApp($);
    await $('English').tap();
    await $(en.continueLabel).tap();
    await $(en.notNow).tap();

    // Milk is cheaper at Rami Levy than a week ago (sample data).
    await $(const Key('search')).enterText('חלב');
    await $(const Key('add-1')).tap();
    await $(Icons.close).tap();

    await openTab($, en.navSettings);
    await $(const Key('alerts-notify')).scrollTo().tap();
    await allowIfAsked($); // Android 13+: the notification permission (the test install may
    await $.pumpAndSettle(); // have granted it already, then no dialog shows)
    expect(prefs.getBool(PriceAlerts.notifyKey), isTrue, reason: 'the switch did not turn on');

    // What the background check does every few hours, run now.
    final ok = await checkAndNotify(
      api: DemoPriceApi(),
      prefs: prefs,
      show: startedNotifier.show,
      deviceLocale: const Locale('en'),
    );
    expect(ok, isTrue);
    await $.platform.mobile.openNotifications();
    final shown = await $.platform.mobile.getNotifications();
    debugPrint(
      'notifications: ${[for (final n in shown) '${n.appName} | ${n.title} | ${n.content}']}',
    );
    expect(shown.any((n) => '${n.title} ${n.content}'.contains('חלב')), isTrue);
    await $.platform.mobile.tapOnNotificationByIndex(0);
    await $(const Key('alert-1')).waitUntilVisible(timeout: const Duration(seconds: 15));
  });

  patrolTest('receipts: the phone reads the numbers on a receipt, then deletes the photo', (
    $,
  ) async {
    final path = await drawReceipt();
    final passes = await MlKitReceiptReader().read(path);
    final words = [
      for (final p in passes)
        for (final line in p)
          for (final w in line) w.text,
    ];
    debugPrint('receipt words: $words');
    expect(passes, hasLength(2), reason: 'the photo and its high-contrast copy');
    expect(words, contains('7290000000015'));
    expect(words, contains('10.00'));
    expect(
      passes.first.expand((l) => l).every((w) => w.right > w.left && w.bottom > w.top),
      isTrue,
    );
    expect(File(path).existsSync(), isFalse, reason: 'the photo must not stay on the phone');
  });
}
