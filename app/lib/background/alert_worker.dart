import 'dart:ui' show PlatformDispatcher;

import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:workmanager/workmanager.dart';

import '../config.dart';
import '../data/api.dart';
import '../data/demo_api.dart';
import '../data/models.dart';
import '../l10n/app_localizations.dart';
import '../state/alerts.dart';
import '../state/app_state.dart';

/// Background price-drop check (Android WorkManager): every few hours, with a network, the
/// phone asks the service about its own list at its saved place and shows one notification
/// for drops it has not shown before. The list and the place never leave the phone except in
/// that request, as when the app is open.
const alertTask = 'price-drop-check';

/// How often Android runs the check. The prices load twice a day (about 07:00 and 16:00
/// Israel time), so every 6 hours finds each load within a few hours.
const alertFrequency = Duration(hours: 6);

@pragma('vm:entry-point')
void alertCallbackDispatcher() {
  Workmanager().executeTask((task, _) async {
    if (task != alertTask) return true;
    WidgetsFlutterBinding.ensureInitialized();
    final prefs = await SharedPreferences.getInstance();
    await prefs.reload();
    final PriceApi api = apiUrl.isEmpty ? DemoPriceApi() : HttpPriceApi(apiUrl);
    final notifier = AlertNotifier();
    await notifier.init();
    return checkAndNotify(api: api, prefs: prefs, show: notifier.show);
  });
}

/// One check. Returns false only when the service could not be reached (Android retries).
Future<bool> checkAndNotify({
  required PriceApi api,
  required SharedPreferences prefs,
  required Future<void> Function(String title, String body) show,
  Locale? deviceLocale,
}) async {
  if (!(prefs.getBool(PriceAlerts.notifyKey) ?? false)) return true;
  final settings = Settings(prefs);
  final items = ShoppingList(prefs).items;
  if (items.isEmpty) return true;
  final List<PriceAlert> alerts;
  try {
    alerts = await api.alerts(items, settings.area);
  } on ApiException catch (e) {
    return e.kind != ApiErrorKind.offline;
  }
  final done = {
    ...?prefs.getStringList(PriceAlerts.notifiedKey),
    ...?prefs.getStringList(PriceAlerts.seenKey),
  };
  final fresh = [
    for (final a in alerts)
      if (!done.contains(a.key)) a,
  ];
  if (fresh.isEmpty) return true;
  final lang = _language(settings.locale ?? deviceLocale ?? PlatformDispatcher.instance.locale);
  final l = lookupL10n(Locale(lang));
  final first = fresh.first;
  final price = NumberFormat.currency(
    locale: lang,
    symbol: '₪',
    decimalDigits: 2,
  ).format(first.price / 100);
  final title = fresh.length == 1
      ? l.alertNotifyOne(first.product.nameHe, price)
      : l.alertNotifyMany(fresh.length.toString());
  final body = fresh.length == 1
      ? l.alertNotifyAt(first.store.name, first.dropPct.round().toString())
      : [for (final a in fresh.take(3)) a.product.nameHe].join(' · ');
  await show(title, body);
  await prefs.setStringList(
    PriceAlerts.notifiedKey,
    PriceAlerts.merge(prefs.getStringList(PriceAlerts.notifiedKey), [for (final a in fresh) a.key]),
  );
  return true;
}

String _language(Locale locale) => locale.languageCode == 'en' ? 'en' : 'he';

/// Shows the notification; a tap opens the app on the alerts.
class AlertNotifier {
  AlertNotifier([FlutterLocalNotificationsPlugin? plugin])
    : _plugin = plugin ?? FlutterLocalNotificationsPlugin();

  final FlutterLocalNotificationsPlugin _plugin;
  static const _channel = AndroidNotificationDetails(
    'price_drops',
    'Price drops',
    channelDescription: 'Items on your list that got cheaper near you',
    importance: Importance.defaultImportance,
  );

  Future<void> init({void Function()? onTap}) async {
    await _plugin.initialize(
      settings: const InitializationSettings(
        android: AndroidInitializationSettings('@mipmap/ic_launcher'),
      ),
      onDidReceiveNotificationResponse: onTap == null ? null : (_) => onTap(),
    );
  }

  /// True when the app was opened by tapping one of these notifications.
  Future<bool> launchedFromNotification() async =>
      (await _plugin.getNotificationAppLaunchDetails())?.didNotificationLaunchApp ?? false;

  Future<bool> requestPermission() async =>
      await _plugin
          .resolvePlatformSpecificImplementation<AndroidFlutterLocalNotificationsPlugin>()
          ?.requestNotificationsPermission() ??
      true;

  Future<void> show(String title, String body) => _plugin.show(
    id: 1,
    title: title,
    body: body,
    notificationDetails: const NotificationDetails(android: _channel),
  );
}

/// Turns the background check on and off. An interface so tests need no Android.
abstract interface class AlertScheduler {
  /// Asks for the notification permission and starts the check; false when refused.
  Future<bool> enable();
  Future<void> disable();
}

class WorkmanagerAlertScheduler implements AlertScheduler {
  WorkmanagerAlertScheduler(this._notifier);
  final AlertNotifier _notifier;

  @override
  Future<bool> enable() async {
    if (!await _notifier.requestPermission()) return false;
    await Workmanager().registerPeriodicTask(
      alertTask,
      alertTask,
      frequency: alertFrequency,
      constraints: Constraints(networkType: NetworkType.connected),
      existingWorkPolicy: ExistingPeriodicWorkPolicy.keep,
    );
    return true;
  }

  @override
  Future<void> disable() => Workmanager().cancelByUniqueName(alertTask);
}

/// Does nothing (tests, and platforms without background work).
class NoAlertScheduler implements AlertScheduler {
  const NoAlertScheduler({this.allowed = true});
  final bool allowed;

  @override
  Future<bool> enable() async => allowed;

  @override
  Future<void> disable() async {}
}
