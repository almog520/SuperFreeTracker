import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'app.dart';
import 'data/api.dart';
import 'data/demo_api.dart';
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
  runApp(
    SftApp(
      api: api,
      settings: Settings(prefs),
      list: ShoppingList(prefs),
      location: GpsLocationService(),
      demo: apiUrl.isEmpty,
    ),
  );
}
