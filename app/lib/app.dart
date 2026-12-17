import 'package:cupertino_ui/cupertino_ui.dart' show GlobalCupertinoLocalizations;
import 'package:flutter_localizations/flutter_localizations.dart' show GlobalWidgetsLocalizations;
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import 'background/alert_worker.dart';
import 'data/api.dart';
import 'data/receipts.dart';
import 'data/updates.dart';
import 'design/components.dart';
import 'l10n/app_localizations.dart';
import 'screens/home_shell.dart';
import 'screens/onboarding_screen.dart';
import 'screens/scan_screen.dart';
import 'state/account.dart';
import 'state/alerts.dart';
import 'state/app_state.dart';
import 'state/receipts.dart';
import 'widgets/demo_banner.dart';

const _noReceipts = ReceiptTools(api: null, reader: _NoReader(), photos: _NoPhotos());

class _NoReader implements ReceiptReader {
  const _NoReader();
  @override
  Future<List<OcrPass>> read(String imagePath) async => const [];
}

class _NoPhotos implements PhotoSource {
  const _NoPhotos();
  @override
  Future<List<String>> take() async => const [];
  @override
  Future<List<String>> pick() async => const [];
}

/// The whole app, with its dependencies passed in so tests can use fakes.
class SftApp extends StatelessWidget {
  const SftApp({
    super.key,
    required this.api,
    required this.settings,
    required this.list,
    required this.location,
    required this.account,
    required this.alerts,
    this.alertScheduler = const NoAlertScheduler(),
    this.demo = false,
    this.scanner,
    this.updater,
    this.receipts,
  });

  final PriceApi api;
  final Settings settings;
  final ShoppingList list;
  final LocationService location;
  final Account account;
  final PriceAlerts alerts;
  final AlertScheduler alertScheduler;
  final bool demo;

  /// The camera view; tests pass a fake one.
  final ScannerBuilder? scanner;

  /// Checks for and installs new APKs; null (tests, local builds) turns it off.
  final Updater? updater;

  /// Receipt scanning; null turns it off (as in the demo).
  final ReceiptTools? receipts;

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        Provider<PriceApi>.value(value: api),
        Provider<LocationService>.value(value: location),
        Provider<DemoMode>.value(value: DemoMode(demo)),
        Provider<AlertScheduler>.value(value: alertScheduler),
        Provider<ScannerBuilder>.value(value: scanner ?? cameraScanner),
        Provider<ReceiptTools>.value(value: receipts ?? _noReceipts),
        ChangeNotifierProvider.value(value: settings),
        ChangeNotifierProvider.value(value: list),
        ChangeNotifierProvider.value(value: account),
        ChangeNotifierProvider.value(value: alerts),
        ChangeNotifierProvider.value(value: updater ?? Updater.off),
      ],
      child: Consumer<Settings>(
        builder: (context, s, _) => MaterialApp(
          debugShowCheckedModeBanner: false,
          onGenerateTitle: (c) => L10n.of(c).appTitle,
          theme: buildTheme(Brightness.light),
          darkTheme: buildTheme(Brightness.dark),
          themeMode: s.theme,
          locale: s.locale,
          supportedLocales: L10n.supportedLocales,
          localizationsDelegates: const [
            L10n.delegate,
            GlobalMaterialLocalizations.delegate,
            GlobalWidgetsLocalizations.delegate,
            GlobalCupertinoLocalizations.delegate,
          ],
          home: s.onboarded ? const HomeShell() : const OnboardingScreen(),
        ),
      ),
    );
  }
}
