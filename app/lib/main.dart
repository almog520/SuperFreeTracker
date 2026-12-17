import 'dart:async';

import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:workmanager/workmanager.dart';

import 'app.dart';
import 'background/alert_worker.dart';
import 'config.dart';
import 'data/account_api.dart';
import 'data/api.dart';
import 'data/demo_api.dart';
import 'data/receipt_reader.dart';
import 'data/receipts.dart';
import 'data/sign_in.dart';
import 'data/updates.dart';
import 'state/account.dart';
import 'state/alerts.dart';
import 'state/app_state.dart';
import 'state/receipts.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final prefs = await SharedPreferences.getInstance();
  final PriceApi api = apiUrl.isEmpty
      ? DemoPriceApi(delay: const Duration(milliseconds: 300))
      : HttpPriceApi(apiUrl);
  final settings = Settings(prefs);
  final list = ShoppingList(prefs);
  // Sign-in works only against the real service; the demo has no accounts.
  final auth = apiUrl.isEmpty ? null : OAuthService(config: AuthConfig(api: apiUrl));
  final account = Account(
    prefs: prefs,
    settings: settings,
    list: list,
    auth: auth,
    api: auth == null ? null : HttpAccountApi(apiUrl, auth.accessToken),
  );
  unawaited(account.init());
  // Price drops: the background check, and opening the alerts from a tapped notification.
  final alerts = PriceAlerts(prefs);
  final notifier = AlertNotifier();
  await Workmanager().initialize(alertCallbackDispatcher);
  await notifier.init(onTap: alerts.requestOpen);
  if (await notifier.launchedFromNotification()) alerts.requestOpen();
  // CI numbers release builds; a newer one on GitHub Releases shows "Update" in the app.
  final updater = Updater(source: GitHubReleases(), installer: OtaInstaller());
  unawaited(updater.check());
  runApp(
    SftApp(
      api: api,
      settings: settings,
      list: list,
      account: account,
      alerts: alerts,
      alertScheduler: WorkmanagerAlertScheduler(notifier),
      location: GpsLocationService(),
      demo: apiUrl.isEmpty,
      updater: updater,
      receipts: ReceiptTools(
        api: auth == null ? null : HttpReceiptApi(apiUrl, auth.accessToken),
        reader: MlKitReceiptReader(),
        photos: ScannerPhotoSource(),
      ),
    ),
  );
}
