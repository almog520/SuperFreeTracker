import 'dart:async';

import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'app.dart';
import 'data/account_api.dart';
import 'data/api.dart';
import 'data/demo_api.dart';
import 'data/sign_in.dart';
import 'data/updates.dart';
import 'state/account.dart';
import 'state/app_state.dart';

/// The API's address is built into the APK: flutter build apk --dart-define=API_URL=https://...
/// Without it the app runs on sample data and says so.
const apiUrl = String.fromEnvironment('API_URL');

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
  // CI numbers release builds; a newer one on GitHub Releases shows "Update" in the app.
  final updater = Updater(source: GitHubReleases(), installer: OtaInstaller());
  unawaited(updater.check());
  runApp(
    SftApp(
      api: api,
      settings: settings,
      list: list,
      account: account,
      location: GpsLocationService(),
      demo: apiUrl.isEmpty,
      updater: updater,
    ),
  );
}
