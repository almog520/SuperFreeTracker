import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:superfreetracker/app.dart';
import 'package:superfreetracker/background/alert_worker.dart';
import 'package:superfreetracker/data/account_api.dart';
import 'package:superfreetracker/data/sign_in.dart';
import 'package:superfreetracker/data/demo_api.dart';
import 'package:superfreetracker/data/models.dart';
import 'package:superfreetracker/data/receipts.dart';
import 'package:superfreetracker/data/updates.dart';
import 'package:superfreetracker/l10n/app_localizations.dart';
import 'package:superfreetracker/state/account.dart';
import 'package:superfreetracker/state/alerts.dart';
import 'package:superfreetracker/state/app_state.dart';
import 'package:superfreetracker/state/receipts.dart';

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
  ReceiptTools? receipts,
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
      receipts: receipts,
    ),
  );
  await tester.pumpAndSettle();
  return Harness(demo, settings, list, account, alerts);
}

Future<void> openTab(WidgetTester tester, String label) async {
  await tester.tap(find.descendant(of: find.byType(NavigationBar), matching: find.text(label)));
  await tester.pumpAndSettle();
}

/// Stands in for the document scanner or the gallery: "scans" [paths] (none: the user
/// cancelled).
class FakePhotos implements PhotoSource {
  FakePhotos([String? path = '/photo.jpg']) : paths = [?path];
  List<String> paths;
  int taken = 0;

  final List<PhotoFrom> sources = [];

  @override
  Future<List<String>> get(PhotoFrom from) async {
    taken++;
    sources.add(from);
    return from == PhotoFrom.scanner ? paths : paths.take(1).toList();
  }
}

/// Stands in for the on-phone text reader: one reading with one word, or none.
class FakeReader implements ReceiptReader {
  FakeReader({this.empty = false});
  bool empty;

  @override
  Future<OcrPhoto> read(String imagePath) async => [
    if (!empty)
      [
        [const OcrWord(0, 0, 10, 10, '7290000000015')],
      ],
  ];
}

const shufersal = ReceiptStore(
  id: 1,
  chainNameEn: 'Shufersal',
  chainNameHe: 'שופרסל',
  name: 'שופרסל דיל חולון',
  matches: 3,
);
const tivTaam = ReceiptStore(
  id: 2,
  chainNameEn: 'Tiv Taam',
  chainNameHe: 'טיב טעם',
  name: 'טיב טעם חולון',
  matches: 1,
);

/// What the service "read" on the fake receipt: two matched items, a discount, a weighed
/// item and one it didn't recognize (with suggestions). Adds up to the printed total.
ReceiptScan sampleScan({ReceiptStore store = shufersal}) => ReceiptScan(
  date: DateTime(2026, 12, 13),
  datePrinted: true,
  time: '19:47',
  total: 2911,
  store: store,
  stores: const [shufersal, tivTaam],
  lines: const [
    ReceiptLine(
      kind: 'item',
      amount: 690,
      code: '7290000000015',
      productId: 1,
      name: 'חלב 3% 1 ליטר',
      shelfPrice: 690,
      match: LineMatch.price,
    ),
    ReceiptLine(
      kind: 'item',
      amount: 1000,
      code: '7290000000022',
      productId: 2,
      name: 'לחם אחיד פרוס',
      shelfPrice: 1090,
      match: LineMatch.product,
    ),
    ReceiptLine(kind: 'discount', amount: -100),
    ReceiptLine(
      kind: 'item',
      amount: 711,
      code: '1557',
      productId: 3,
      name: 'בטטה',
      weightKg: 0.9,
      unitPrice: 790,
      shelfPrice: 790,
      match: LineMatch.price,
    ),
    ReceiptLine(
      kind: 'item',
      amount: 610,
      code: '7290000000039',
      match: LineMatch.none,
      options: [ReceiptOption(productId: 4, name: 'קפה נמס 200 גרם', shelfPrice: 610)],
    ),
  ],
);

/// The receipts service, in memory.
class FakeReceiptApi implements ReceiptApi {
  FakeReceiptApi({List<SavedReceipt>? saved}) : saved = saved ?? [];
  final List<SavedReceipt> saved;
  ReceiptScan Function(int? storeId)? scan;
  final reads = <int?>[];
  final photoCounts = <int>[];
  List<ReceiptLine>? lastSaved;
  List<OcrPhoto>? lastReading;
  Object? error;

  @override
  Future<ReceiptScan> read(List<OcrPhoto> photos, Area area, {int? storeId, DateTime? date}) async {
    reads.add(storeId);
    photoCounts.add(photos.length);
    if (error != null) throw error!;
    return (scan ?? (id) => sampleScan(store: id == 2 ? tivTaam : shufersal))(storeId);
  }

  @override
  Future<SavedReceipt> save({
    required DateTime date,
    required List<ReceiptLine> lines,
    int? storeId,
    String? time,
    int? total,
    List<OcrPhoto>? reading,
  }) async {
    lastSaved = lines;
    lastReading = reading;
    final store = storeId == 2 ? tivTaam : shufersal;
    final r = SavedReceipt(
      id: saved.length + 1,
      date: date,
      time: time,
      total: total,
      storeName: store.name,
      chainNameEn: store.chainNameEn,
      chainNameHe: store.chainNameHe,
      items: lines.where((l) => !l.isDiscount).length,
      sum: lines.fold(0, (s, l) => s + l.amount),
      lines: lines,
    );
    saved.insert(0, r);
    return r;
  }

  @override
  Future<List<SavedReceipt>> list() async => List.of(saved);

  @override
  Future<SavedReceipt> get(int id) async => saved.firstWhere((r) => r.id == id);

  @override
  Future<void> delete(int id) async => saved.removeWhere((r) => r.id == id);
}

ReceiptTools fakeReceipts({FakeReceiptApi? api, FakeReader? reader, FakePhotos? photos}) =>
    ReceiptTools(
      api: api ?? FakeReceiptApi(),
      reader: reader ?? FakeReader(),
      photos: photos ?? FakePhotos(),
    );

/// The Scan tab in receipt mode.
Future<void> openReceipts(WidgetTester tester, L10n l) async {
  await openTab(tester, l.navScan);
  await tester.tap(find.text(l.scanModeReceipt));
  await tester.pumpAndSettle();
}
