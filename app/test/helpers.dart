import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:superfreetracker/app.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/l10n/app_localizations.dart';
import 'package:superfreetracker/state/app_state.dart';

final en = lookupL10n(const Locale('en'));
final he = lookupL10n(const Locale('he'));

/// Coffee: the demo's "fake sale".
const coffeeBarcode = '7290000000053';

class FakeLocation implements LocationService {
  FakeLocation([this.result]);
  final ({double lat, double lon})? result;

  @override
  Future<({double lat, double lon})?> current() async => result;
}

/// Stands in for the camera: a button that "reads" [code].
Widget fakeScanner(
  BuildContext context,
  ValueChanged<String> onCode, [
  String code = coffeeBarcode,
]) => Center(
  child: TextButton(
    key: const Key('fake-scan'),
    onPressed: () => onCode(code),
    child: const Text('scan'),
  ),
);

class Harness {
  Harness(this.api, this.settings, this.list);
  final DemoPriceApi api;
  final Settings settings;
  final ShoppingList list;
}

/// Pumps the whole app on a phone-sized screen, on demo data.
Future<Harness> pumpApp(
  WidgetTester tester, {
  bool onboarded = true,
  String language = 'en',
  ThemeMode theme = ThemeMode.light,
  List<int> listIds = const [],
  LocationService? location,
  DemoPriceApi? api,
}) async {
  tester.view.physicalSize = const Size(1080, 2340);
  tester.view.devicePixelRatio = 2.75;
  addTearDown(tester.view.reset);
  SharedPreferences.setMockInitialValues({
    'onboarded': onboarded,
    'language': language,
    'theme': theme.name,
  });
  final prefs = await SharedPreferences.getInstance();
  final settings = Settings(prefs);
  final list = ShoppingList(prefs);
  final demo = api ?? DemoPriceApi();
  for (final id in listIds) {
    final p = DemoPriceApi.productsData.firstWhere((p) => p.id == id);
    list.add(p.id, p.nameHe);
  }
  await tester.pumpWidget(
    SftApp(
      api: demo,
      settings: settings,
      list: list,
      location: location ?? FakeLocation(),
      demo: true,
      scanner: fakeScanner,
    ),
  );
  await tester.pumpAndSettle();
  return Harness(demo, settings, list);
}

Future<void> openTab(WidgetTester tester, String label) async {
  await tester.tap(find.descendant(of: find.byType(NavigationBar), matching: find.text(label)));
  await tester.pumpAndSettle();
}
