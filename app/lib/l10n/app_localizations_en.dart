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

  @override
  String get scanModeProduct => 'Product';

  @override
  String get scanModeReceipt => 'Receipt';

  @override
  String get receiptIntro =>
      'Photograph a supermarket receipt to keep a record of what you bought and what you paid.';

  @override
  String get receiptTips =>
      'For the best reading: lay the receipt flat, in good light, with its whole width in the photo. A long receipt can be photographed in parts: start at the top, then add the rest on the next screen. Scanning as a document suits short, flat receipts: it crops and straightens them, but can bend a curled one.';

  @override
  String get takePhoto => 'Take a photo';

  @override
  String get scanDocument => 'Scan as a document';

  @override
  String get chooseFromGallery => 'Choose from gallery';

  @override
  String get receiptPrivacy =>
      'The photo is read on your phone and then deleted. Only the numbers on it are sent.';

  @override
  String get myReceipts => 'My receipts';

  @override
  String get receiptSignInTitle => 'Sign in to scan receipts';

  @override
  String get receiptSignInBody =>
      'Receipts are saved to your account, so you can see them on any phone.';

  @override
  String get signIn => 'Sign in';

  @override
  String get receiptDemo => 'Receipts work in the online version of the app.';

  @override
  String get photoFailed => 'Couldn\'t get the photo. Try again.';

  @override
  String get receiptReading => 'Reading the receipt…';

  @override
  String get receiptMatching => 'Finding the products…';

  @override
  String get receiptWaitHint => 'The first time this can take up to a minute.';

  @override
  String get receiptNothingTitle => 'No items found';

  @override
  String get receiptNothingBody =>
      'The receipt couldn\'t be read. Try again with the receipt flat, in good light, and its whole width in the photo.';

  @override
  String get retakePhoto => 'Take another photo';

  @override
  String get receiptReviewTitle => 'Check the receipt';

  @override
  String get receiptStoreUnknown => 'Store not found';

  @override
  String get change => 'Change';

  @override
  String get receiptDateLabel => 'Date';

  @override
  String receiptTotalOk(String total) {
    return 'The items add up to the total, $total';
  }

  @override
  String receiptTotalOff(String sum, String total) {
    return 'The items add up to $sum; the receipt says $total';
  }

  @override
  String receiptSum(String sum) {
    return 'The items add up to $sum';
  }

  @override
  String receiptUnmatched(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count items weren\'t recognized',
      one: '1 item wasn\'t recognized',
    );
    return '$_temp0. Tap an item to choose the product, or save it as it is.';
  }

  @override
  String receiptItemCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count items',
      one: '1 item',
    );
    return '$_temp0';
  }

  @override
  String get saveReceipt => 'Save receipt';

  @override
  String get receiptSaved => 'Receipt saved';

  @override
  String get lineMatchPrice => 'Same as the shelf price';

  @override
  String lineMatchProduct(String price) {
    return 'Shelf price $price';
  }

  @override
  String get lineMatchNone => 'Not recognized';

  @override
  String get lineCheckPrice => 'Price not clear in the photo: check it';

  @override
  String receiptCheckPrices(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count prices weren\'t clear in the photo',
      one: '1 price wasn\'t clear in the photo',
    );
    return '$_temp0. They\'re filled in from the same item or the store\'s price where possible: tap to check.';
  }

  @override
  String get discount => 'Discount';

  @override
  String unknownItem(String code) {
    return 'Item $code';
  }

  @override
  String get unknownItemNoCode => 'Unrecognized item';

  @override
  String weighed(String kg, String price) {
    return '$kg kg × $price';
  }

  @override
  String get editLine => 'Edit item';

  @override
  String get linePaid => 'Price paid (₪)';

  @override
  String get suggestions => 'Is it one of these?';

  @override
  String get searchProduct => 'Search for the product';

  @override
  String get removeLine => 'Remove from receipt';

  @override
  String get lineRemoved => 'Item removed';

  @override
  String get done => 'Done';

  @override
  String get cancel => 'Cancel';

  @override
  String get pickStoreTitle => 'Which branch is this receipt from?';

  @override
  String storeMatches(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count prices match',
      one: '1 price matches',
      zero: 'No prices match',
    );
    return '$_temp0';
  }

  @override
  String get changeStoreTitle => 'Change the store?';

  @override
  String get changeStoreBody =>
      'The receipt will be matched again at the new store, and your changes will be undone.';

  @override
  String get receiptsEmptyTitle => 'No receipts yet';

  @override
  String get receiptsEmptyBody => 'Receipts you scan and save show up here.';

  @override
  String get scanReceipt => 'Scan a receipt';

  @override
  String get deleteReceipt => 'Delete receipt';

  @override
  String get deleteReceiptBody => 'Delete this receipt from your account? This can\'t be undone.';

  @override
  String get delete => 'Delete';

  @override
  String get receiptDeleted => 'Receipt deleted';

  @override
  String get receiptPaid => 'Paid';

  @override
  String get receiptSaveFailed => 'The receipt wasn\'t saved. Try again.';

  @override
  String get addPhoto => 'Add a photo of the rest';

  @override
  String get addPhotoHint =>
      'Long receipt? Photograph the part that\'s missing, with a few lines of overlap.';

  @override
  String photoCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count photos',
      one: '1 photo',
    );
    return '$_temp0';
  }

  @override
  String get photoUnreadable => 'No text could be read on that photo. Try again in better light.';
}
