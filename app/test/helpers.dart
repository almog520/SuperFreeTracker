import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:superfreetracker/app.dart';
import 'package:superfreetracker/background/alert_worker.dart';
import 'package:superfreetracker/data/account_api.dart';
import 'package:superfreetracker/data/sign_in.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/data/updates.dart';
import 'package:superfreetracker/l10n/app_localizations.dart';
import 'package:superfreetracker/state/account.dart';
import 'package:superfreetracker/state/alerts.dart';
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

/// Sign-in without a browser: [result] is what the sign-in page "returns".
class FakeAuth implements AuthService {
  FakeAuth({this.saved = false, this.result = true, this.failure});
  bool saved;
  bool result;
  SignInFailure? failure;
  int signIns = 0;

  @override
  Future<bool> restore() async => saved;

  @override
  Future<bool> signIn() async {
    signIns++;
    if (failure != null) throw failure!;
    saved = result;
    return result;
  }

  @override
  Future<void> signOut() async => saved = false;

  @override
  Future<String> accessToken() async => saved ? 'token' : throw const SignedOutException();
}

/// The account's server side, in memory.
class FakeAccountApi implements AccountApi {
  FakeAccountApi({
    this.stored,
    this.user = const AccountUser(id: 'u1', name: 'Almog Cohen', email: 'almog@example.com'),
  });
  Map<String, dynamic>? stored;
  AccountUser user;
  int saves = 0;
  Object? error;

  @override
  Future<AccountUser> me() async => error != null ? throw error! : user;

  @override
  Future<Map<String, dynamic>?> loadSettings() async => error != null ? throw error! : stored;

  @override
  Future<void> saveSettings(Map<String, dynamic> settings) async {
    if (error != null) throw error!;
    saves++;
    stored = settings;
  }
}

class Harness {
  Harness(this.api, this.settings, this.list, this.account, this.alerts);
  final DemoPriceApi api;
  final Settings settings;
  final ShoppingList list;
  final Account account;
  final PriceAlerts alerts;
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
  FakeAuth? auth,
  FakeAccountApi? accountApi,
  AlertScheduler alertScheduler = const NoAlertScheduler(),
  bool openAlerts = false,
  Updater? updater,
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
  final account = Account(
    prefs: prefs,
    settings: settings,
    list: list,
    auth: auth,
    api: auth == null ? null : (accountApi ?? FakeAccountApi()),
    saveDelay: Duration.zero,
  );
  await account.init();
  final alerts = PriceAlerts(prefs);
  if (openAlerts) alerts.requestOpen();
  await tester.pumpWidget(
    SftApp(
      account: account,
      alerts: alerts,
      alertScheduler: alertScheduler,
      api: demo,
      settings: settings,
      list: list,
      location: location ?? FakeLocation(),
      demo: true,
      scanner: fakeScanner,
      updater: updater,
    ),
  );
  await tester.pumpAndSettle();
  return Harness(demo, settings, list, account, alerts);
}

Future<void> openTab(WidgetTester tester, String label) async {
  await tester.tap(find.descendant(of: find.byType(NavigationBar), matching: find.text(label)));
  await tester.pumpAndSettle();
}
