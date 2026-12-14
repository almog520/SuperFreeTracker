import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';

/// Prices arrive in agorot (790 = ₪7.90). Shown with the shekel sign, as the locale writes it.
String formatPrice(BuildContext context, num agorot) {
  final locale = Localizations.localeOf(context).languageCode;
  return NumberFormat.currency(locale: locale, symbol: '₪', decimalDigits: 2).format(agorot / 100);
}

String formatDate(BuildContext context, DateTime date, {bool short = false}) {
  final locale = Localizations.localeOf(context).languageCode;
  return (short ? DateFormat.Md(locale) : DateFormat.MMMd(locale)).format(date);
}

String formatKm(BuildContext context, double km) {
  final locale = Localizations.localeOf(context).languageCode;
  return NumberFormat('0.0', locale).format(km);
}

/// Wraps text from the data (a branch name, a deal text) so it keeps its own direction when
/// placed inside a sentence in the other language. Without it, "שופרסל דיל · 0.4 km" scrambles.
String isolate(String text) => '\u2068$text\u2069';
