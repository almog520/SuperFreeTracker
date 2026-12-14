// End-to-end: the real app on an Android emulator, with the real camera and location
// permission dialogs, on sample data. Run: patrol test -t patrol_test/app_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:patrol/patrol.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:superfreetracker/app.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/l10n/app_localizations.dart';
import 'package:superfreetracker/state/account.dart';
import 'package:superfreetracker/state/app_state.dart';

final en = lookupL10n(const Locale('en'));
final he = lookupL10n(const Locale('he'));

Future<void> startApp(PatrolIntegrationTester $) async {
  final prefs = await SharedPreferences.getInstance();
  await prefs.clear();
  final settings = Settings(prefs);
  final list = ShoppingList(prefs);
  await $.pumpWidgetAndSettle(
    SftApp(
      api: DemoPriceApi(delay: const Duration(milliseconds: 200)),
      settings: settings,
      list: list,
      account: Account(prefs: prefs, settings: settings, list: list),
      location: GpsLocationService(),
      demo: true,
    ),
  );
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
}
