// ignore: unused_import
import 'package:intl/intl.dart' as intl;

import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for English (`en`).
class L10nEn extends L10n {
  L10nEn([String locale = 'en']) : super(locale);

  @override
  String get appTitle => 'SuperFreeTracker';

  @override
  String get navList => 'My list';

  @override
  String get navCompare => 'Compare';

  @override
  String get navScan => 'Scan';

  @override
  String get navDeals => 'Deals';

  @override
  String get navSettings => 'Settings';

  @override
  String get searchHint => 'Search a product or barcode';

  @override
  String get listEmptyTitle => 'Your list is empty';

  @override
  String get listEmptyBody => 'Search above to add products, or scan a barcode.';

  @override
  String get comparePrices => 'Compare prices';

  @override
  String get add => 'Add';

  @override
  String get added => 'Added to your list';

  @override
  String get addToList => 'Add to list';

  @override
  String get inList => 'In list';

  @override
  String get remove => 'Remove';

  @override
  String get undo => 'Undo';

  @override
  String removedItem(String name) {
    return '$name removed';
  }

  @override
  String get quantity => 'Quantity';

  @override
  String get increase => 'More';

  @override
  String get decrease => 'Less';

  @override
  String get noResults => 'No products found';

  @override
  String get noResultsBody => 'Try other words, or the barcode digits.';

  @override
  String get loading => 'Loading…';

  @override
  String get errorTitle => 'Something went wrong';

  @override
  String get errorOffline => 'No connection. Check your internet and try again.';

  @override
  String get errorServer => 'The price service didn\'t answer. Try again in a moment.';

  @override
  String get retry => 'Try again';

  @override
  String get compareEmptyTitle => 'Nothing to compare yet';

  @override
  String get compareEmptyBody =>
      'Add products to your list, and we\'ll find the cheapest branch near you.';

  @override
  String get goToList => 'Go to my list';

  @override
  String get noStoresTitle => 'No branches in range';

  @override
  String get noStoresBody => 'Widen the search radius in settings.';

  @override
  String get openSettings => 'Open settings';

  @override
  String get cheapest => 'Cheapest';

  @override
  String itemsFound(int found, int total) {
    return '$found of $total items';
  }

  @override
  String missingItems(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count items missing',
      one: '1 item missing',
    );
    return '$_temp0';
  }

  @override
  String youSave(String amount) {
    return 'You save $amount';
  }

  @override
  String kmAway(String km) {
    return '$km km';
  }

  @override
  String get clubSavingsTitle => 'Clubs that would save you money';

  @override
  String clubSaving(String amount) {
    return 'Join to save $amount on this list';
  }

  @override
  String get joinInfoUnknown => 'How to join: ask at the branch.';

  @override
  String get branchDetails => 'Branch details';

  @override
  String regularPrice(String price) {
    return 'Regular $price';
  }

  @override
  String dealMinQty(String qty) {
    return 'Deal from $qty units';
  }

  @override
  String get scanTitle => 'Scan a barcode';

  @override
  String get scanHint => 'Point the camera at the barcode';

  @override
  String get typeBarcode => 'Type the barcode';

  @override
  String get barcodeHint => 'Barcode digits';

  @override
  String get check => 'Check';

  @override
  String get cameraDenied =>
      'Camera permission is off. You can type the barcode instead, or allow the camera in settings.';

  @override
  String get unknownBarcodeTitle => 'We don\'t know this barcode';

  @override
  String get unknownBarcodeBody =>
      'It isn\'t sold at the branches near you, or it\'s sold by weight.';

  @override
  String get scanAgain => 'Scan again';

  @override
  String get pricesNearby => 'Prices near you';

  @override
  String priceHistory(String store) {
    return 'Price at $store';
  }

  @override
  String last30Days(String min, String max) {
    return 'Last 30 days: $min – $max';
  }

  @override
  String get verdictGreat => 'Great deal: lowest in 30 days';

  @override
  String get verdictReal => 'Real deal: below the usual price';

  @override
  String get verdictFake => 'Fake discount: not below the usual price';

  @override
  String get verdictNormal => 'Normal price';

  @override
  String get verdictUnknown => 'Not enough history yet';

  @override
  String get dealsTitle => 'Deals of the day';

  @override
  String get dealsEmptyTitle => 'No deals near you today';

  @override
  String get dealsEmptyBody => 'Check again tomorrow, or widen the radius in settings.';

  @override
  String savePercent(String pct) {
    return '−$pct%';
  }

  @override
  String get priceDrop => 'Price drop';

  @override
  String get promotion => 'Promotion';

  @override
  String get settingsTitle => 'Settings';

  @override
  String get language => 'Language';

  @override
  String get languageSystem => 'Phone';

  @override
  String get theme => 'Theme';

  @override
  String get themeSystem => 'Phone';

  @override
  String get themeLight => 'Light';

  @override
  String get themeDark => 'Dark';

  @override
  String get radius => 'Search radius';

  @override
  String get includeDrugstores => 'Include drugstores';

  @override
  String get includeDrugstoresHelp =>
      'Super-Pharm: cosmetics, health and baby products. Turn off to compare supermarkets only.';

  @override
  String get drugstore => 'Drugstore';

  @override
  String radiusValue(String km) {
    return '$km km';
  }

  @override
  String get location => 'Location';

  @override
  String get locationHolon => 'Holon centre (default)';

  @override
  String get locationGps => 'My location';

  @override
  String get useMyLocation => 'Use my location';

  @override
  String get locationDenied =>
      'Location is off, so we use Holon\'s centre. You can allow it in the phone\'s settings.';

  @override
  String get clubs => 'My clubs';

  @override
  String get clubsHelp =>
      'Tick the clubs and cards you have. Their member prices then count in your totals.';

  @override
  String get creditCard => 'Credit card';

  @override
  String get club => 'Club';

  @override
  String get account => 'Account';

  @override
  String get signInGoogle => 'Sign in with Google or email';

  @override
  String get signInWhy => 'Keep your list, clubs and settings when you change phones.';

  @override
  String get signingIn => 'Signing in…';

  @override
  String get signedInSynced => 'Your list and settings are saved to your account.';

  @override
  String get signOut => 'Sign out';

  @override
  String get signedOutKept => 'Signed out. Your list stays on this phone.';

  @override
  String get signInFailed => 'Sign-in didn\'t work. Try again.';

  @override
  String get signInExpired => 'You were signed out. Sign in again to keep saving.';

  @override
  String get signInDemo => 'Sign-in works in the online version of the app.';

  @override
  String signInDetail(String detail) {
    return 'Details: $detail';
  }

  @override
  String get demoBanner => 'Demo data: the app isn\'t connected to the price service yet.';

  @override
  String get welcomeTitle => 'Welcome to SuperFreeTracker';

  @override
  String get welcomeBody =>
      'Compare supermarket prices at the branches near you, and check if a deal is real.';

  @override
  String get chooseLanguage => 'Choose a language';

  @override
  String get allowLocationTitle => 'Find branches near you';

  @override
  String get allowLocationBody =>
      'Allow location so we can show the closest branches. Without it we use Holon\'s centre.';

  @override
  String get allowLocation => 'Allow location';

  @override
  String get notNow => 'Not now';

  @override
  String get getStarted => 'Get started';

  @override
  String get continueLabel => 'Continue';

  @override
  String pricesFrom(String date) {
    return 'Prices from $date';
  }

  @override
  String get updateAvailable => 'A new version of the app is ready.';

  @override
  String get updateNow => 'Update';

  @override
  String updateDownloading(String percent) {
    return 'Downloading the update… $percent%';
  }

  @override
  String get updateInstalling => 'Tap Update in Android\'s window to finish.';

  @override
  String get updateFailed => 'The update didn\'t download.';

  @override
  String get about => 'About';

  @override
  String appVersion(String version) {
    return 'Version $version';
  }

  @override
  String get appVersionLocal => 'Developer build';

  @override
  String get checkForUpdates => 'Check for updates';

  @override
  String get upToDate => 'You have the latest version.';

  @override
  String get alertsTitle => 'Price drops';

  @override
  String get alertsTooltip => 'Price drops on your list';

  @override
  String get alertsEmptyTitle => 'No price drops this week';

  @override
  String get alertsEmptyBody =>
      'We check the items on your list at the branches near you, and show here when one gets cheaper.';

  @override
  String alertWas(String price) {
    return 'Best nearby a week ago: $price';
  }

  @override
  String get alertNew => 'New';

  @override
  String alertNotifyOne(String name, String price) {
    return '$name is now $price';
  }

  @override
  String alertNotifyAt(String pct, String store) {
    return '$pct% cheaper than a week ago, at $store';
  }

  @override
  String alertNotifyMany(String count) {
    return '$count items on your list got cheaper';
  }

  @override
  String get alertsNotify => 'Notify me about price drops';

  @override
  String get alertsNotifyBody => 'Checks your list a few times a day, even when the app is closed.';

  @override
  String get alertsNotifyDenied =>
      'Notifications are blocked. Allow them in the phone\'s settings.';
}
