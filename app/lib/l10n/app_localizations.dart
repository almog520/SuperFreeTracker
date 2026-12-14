import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:material_ui/material_ui.dart' show GlobalMaterialLocalizations;
import 'package:intl/intl.dart' as intl;

import 'app_localizations_en.dart';
import 'app_localizations_he.dart';

// ignore_for_file: type=lint

/// Callers can lookup localized strings with an instance of L10n
/// returned by `L10n.of(context)`.
///
/// Applications need to include `L10n.delegate()` in their app's
/// `localizationDelegates` list, and the locales they support in the app's
/// `supportedLocales` list. For example:
///
/// ```dart
/// import 'l10n/app_localizations.dart';
///
/// return MaterialApp(
///   localizationsDelegates: L10n.localizationsDelegates,
///   supportedLocales: L10n.supportedLocales,
///   home: MyApplicationHome(),
/// );
/// ```
///
/// ## Update pubspec.yaml
///
/// Please make sure to update your pubspec.yaml to include the following
/// packages:
///
/// ```yaml
/// dependencies:
///   # Internationalization support.
///   flutter_localizations:
///     sdk: flutter
///   intl: any # Use the pinned version from flutter_localizations
///
///   # Rest of dependencies
/// ```
///
/// ## iOS Applications
///
/// iOS applications define key application metadata, including supported
/// locales, in an Info.plist file that is built into the application bundle.
/// To configure the locales supported by your app, you’ll need to edit this
/// file.
///
/// First, open your project’s ios/Runner.xcworkspace Xcode workspace file.
/// Then, in the Project Navigator, open the Info.plist file under the Runner
/// project’s Runner folder.
///
/// Next, select the Information Property List item, select Add Item from the
/// Editor menu, then select Localizations from the pop-up menu.
///
/// Select and expand the newly-created Localizations item then, for each
/// locale your application supports, add a new item and select the locale
/// you wish to add from the pop-up menu in the Value field. This list should
/// be consistent with the languages listed in the L10n.supportedLocales
/// property.
abstract class L10n {
  L10n(String locale) : localeName = intl.Intl.canonicalizedLocale(locale.toString());

  final String localeName;

  static L10n of(BuildContext context) {
    return Localizations.of<L10n>(context, L10n)!;
  }

  static const LocalizationsDelegate<L10n> delegate = _L10nDelegate();

  /// A list of this localizations delegate along with the default localizations
  /// delegates.
  ///
  /// Returns a list of localizations delegates containing this delegate along with
  /// GlobalMaterialLocalizations.delegates.
  ///
  /// Additional delegates can be added by appending to this list in
  /// MaterialApp. This list does not have to be used at all if a custom list
  /// of delegates is preferred or required.
  static const List<LocalizationsDelegate<dynamic>> localizationsDelegates =
      <LocalizationsDelegate<dynamic>>[delegate, ...GlobalMaterialLocalizations.delegates];

  /// A list of this localizations delegate's supported locales.
  static const List<Locale> supportedLocales = <Locale>[Locale('en'), Locale('he')];

  /// No description provided for @appTitle.
  ///
  /// In en, this message translates to:
  /// **'SuperFreeTracker'**
  String get appTitle;

  /// No description provided for @navList.
  ///
  /// In en, this message translates to:
  /// **'My list'**
  String get navList;

  /// No description provided for @navCompare.
  ///
  /// In en, this message translates to:
  /// **'Compare'**
  String get navCompare;

  /// No description provided for @navScan.
  ///
  /// In en, this message translates to:
  /// **'Scan'**
  String get navScan;

  /// No description provided for @navDeals.
  ///
  /// In en, this message translates to:
  /// **'Deals'**
  String get navDeals;

  /// No description provided for @navSettings.
  ///
  /// In en, this message translates to:
  /// **'Settings'**
  String get navSettings;

  /// No description provided for @searchHint.
  ///
  /// In en, this message translates to:
  /// **'Search a product or barcode'**
  String get searchHint;

  /// No description provided for @listEmptyTitle.
  ///
  /// In en, this message translates to:
  /// **'Your list is empty'**
  String get listEmptyTitle;

  /// No description provided for @listEmptyBody.
  ///
  /// In en, this message translates to:
  /// **'Search above to add products, or scan a barcode.'**
  String get listEmptyBody;

  /// No description provided for @comparePrices.
  ///
  /// In en, this message translates to:
  /// **'Compare prices'**
  String get comparePrices;

  /// No description provided for @add.
  ///
  /// In en, this message translates to:
  /// **'Add'**
  String get add;

  /// No description provided for @added.
  ///
  /// In en, this message translates to:
  /// **'Added to your list'**
  String get added;

  /// No description provided for @addToList.
  ///
  /// In en, this message translates to:
  /// **'Add to list'**
  String get addToList;

  /// No description provided for @inList.
  ///
  /// In en, this message translates to:
  /// **'In list'**
  String get inList;

  /// No description provided for @remove.
  ///
  /// In en, this message translates to:
  /// **'Remove'**
  String get remove;

  /// No description provided for @undo.
  ///
  /// In en, this message translates to:
  /// **'Undo'**
  String get undo;

  /// No description provided for @removedItem.
  ///
  /// In en, this message translates to:
  /// **'{name} removed'**
  String removedItem(String name);

  /// No description provided for @quantity.
  ///
  /// In en, this message translates to:
  /// **'Quantity'**
  String get quantity;

  /// No description provided for @increase.
  ///
  /// In en, this message translates to:
  /// **'More'**
  String get increase;

  /// No description provided for @decrease.
  ///
  /// In en, this message translates to:
  /// **'Less'**
  String get decrease;

  /// No description provided for @noResults.
  ///
  /// In en, this message translates to:
  /// **'No products found'**
  String get noResults;

  /// No description provided for @noResultsBody.
  ///
  /// In en, this message translates to:
  /// **'Try other words, or the barcode digits.'**
  String get noResultsBody;

  /// No description provided for @loading.
  ///
  /// In en, this message translates to:
  /// **'Loading…'**
  String get loading;

  /// No description provided for @errorTitle.
  ///
  /// In en, this message translates to:
  /// **'Something went wrong'**
  String get errorTitle;

  /// No description provided for @errorOffline.
  ///
  /// In en, this message translates to:
  /// **'No connection. Check your internet and try again.'**
  String get errorOffline;

  /// No description provided for @errorServer.
  ///
  /// In en, this message translates to:
  /// **'The price service didn\'t answer. Try again in a moment.'**
  String get errorServer;

  /// No description provided for @retry.
  ///
  /// In en, this message translates to:
  /// **'Try again'**
  String get retry;

  /// No description provided for @compareEmptyTitle.
  ///
  /// In en, this message translates to:
  /// **'Nothing to compare yet'**
  String get compareEmptyTitle;

  /// No description provided for @compareEmptyBody.
  ///
  /// In en, this message translates to:
  /// **'Add products to your list, and we\'ll find the cheapest branch near you.'**
  String get compareEmptyBody;

  /// No description provided for @goToList.
  ///
  /// In en, this message translates to:
  /// **'Go to my list'**
  String get goToList;

  /// No description provided for @noStoresTitle.
  ///
  /// In en, this message translates to:
  /// **'No branches in range'**
  String get noStoresTitle;

  /// No description provided for @noStoresBody.
  ///
  /// In en, this message translates to:
  /// **'Widen the search radius in settings.'**
  String get noStoresBody;

  /// No description provided for @openSettings.
  ///
  /// In en, this message translates to:
  /// **'Open settings'**
  String get openSettings;

  /// No description provided for @cheapest.
  ///
  /// In en, this message translates to:
  /// **'Cheapest'**
  String get cheapest;

  /// No description provided for @itemsFound.
  ///
  /// In en, this message translates to:
  /// **'{found} of {total} items'**
  String itemsFound(int found, int total);

  /// No description provided for @missingItems.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =1{1 item missing} other{{count} items missing}}'**
  String missingItems(int count);

  /// No description provided for @youSave.
  ///
  /// In en, this message translates to:
  /// **'You save {amount}'**
  String youSave(String amount);

  /// No description provided for @kmAway.
  ///
  /// In en, this message translates to:
  /// **'{km} km'**
  String kmAway(String km);

  /// No description provided for @clubSavingsTitle.
  ///
  /// In en, this message translates to:
  /// **'Clubs that would save you money'**
  String get clubSavingsTitle;

  /// No description provided for @clubSaving.
  ///
  /// In en, this message translates to:
  /// **'Join to save {amount} on this list'**
  String clubSaving(String amount);

  /// No description provided for @joinInfoUnknown.
  ///
  /// In en, this message translates to:
  /// **'How to join: ask at the branch.'**
  String get joinInfoUnknown;

  /// No description provided for @branchDetails.
  ///
  /// In en, this message translates to:
  /// **'Branch details'**
  String get branchDetails;

  /// No description provided for @regularPrice.
  ///
  /// In en, this message translates to:
  /// **'Regular {price}'**
  String regularPrice(String price);

  /// No description provided for @dealMinQty.
  ///
  /// In en, this message translates to:
  /// **'Deal from {qty} units'**
  String dealMinQty(String qty);

  /// No description provided for @scanTitle.
  ///
  /// In en, this message translates to:
  /// **'Scan a barcode'**
  String get scanTitle;

  /// No description provided for @scanHint.
  ///
  /// In en, this message translates to:
  /// **'Point the camera at the barcode'**
  String get scanHint;

  /// No description provided for @typeBarcode.
  ///
  /// In en, this message translates to:
  /// **'Type the barcode'**
  String get typeBarcode;

  /// No description provided for @barcodeHint.
  ///
  /// In en, this message translates to:
  /// **'Barcode digits'**
  String get barcodeHint;

  /// No description provided for @check.
  ///
  /// In en, this message translates to:
  /// **'Check'**
  String get check;

  /// No description provided for @cameraDenied.
  ///
  /// In en, this message translates to:
  /// **'Camera permission is off. You can type the barcode instead, or allow the camera in settings.'**
  String get cameraDenied;

  /// No description provided for @unknownBarcodeTitle.
  ///
  /// In en, this message translates to:
  /// **'We don\'t know this barcode'**
  String get unknownBarcodeTitle;

  /// No description provided for @unknownBarcodeBody.
  ///
  /// In en, this message translates to:
  /// **'It isn\'t sold at the branches near you, or it\'s sold by weight.'**
  String get unknownBarcodeBody;

  /// No description provided for @scanAgain.
  ///
  /// In en, this message translates to:
  /// **'Scan again'**
  String get scanAgain;

  /// No description provided for @pricesNearby.
  ///
  /// In en, this message translates to:
  /// **'Prices near you'**
  String get pricesNearby;

  /// No description provided for @priceHistory.
  ///
  /// In en, this message translates to:
  /// **'Price at {store}'**
  String priceHistory(String store);

  /// No description provided for @last30Days.
  ///
  /// In en, this message translates to:
  /// **'Last 30 days: {min} – {max}'**
  String last30Days(String min, String max);

  /// No description provided for @verdictGreat.
  ///
  /// In en, this message translates to:
  /// **'Great deal: lowest in 30 days'**
  String get verdictGreat;

  /// No description provided for @verdictReal.
  ///
  /// In en, this message translates to:
  /// **'Real deal: below the usual price'**
  String get verdictReal;

  /// No description provided for @verdictFake.
  ///
  /// In en, this message translates to:
  /// **'Fake discount: not below the usual price'**
  String get verdictFake;

  /// No description provided for @verdictNormal.
  ///
  /// In en, this message translates to:
  /// **'Normal price'**
  String get verdictNormal;

  /// No description provided for @verdictUnknown.
  ///
  /// In en, this message translates to:
  /// **'Not enough history yet'**
  String get verdictUnknown;

  /// No description provided for @dealsTitle.
  ///
  /// In en, this message translates to:
  /// **'Deals of the day'**
  String get dealsTitle;

  /// No description provided for @dealsEmptyTitle.
  ///
  /// In en, this message translates to:
  /// **'No deals near you today'**
  String get dealsEmptyTitle;

  /// No description provided for @dealsEmptyBody.
  ///
  /// In en, this message translates to:
  /// **'Check again tomorrow, or widen the radius in settings.'**
  String get dealsEmptyBody;

  /// No description provided for @savePercent.
  ///
  /// In en, this message translates to:
  /// **'−{pct}%'**
  String savePercent(String pct);

  /// No description provided for @priceDrop.
  ///
  /// In en, this message translates to:
  /// **'Price drop'**
  String get priceDrop;

  /// No description provided for @promotion.
  ///
  /// In en, this message translates to:
  /// **'Promotion'**
  String get promotion;

  /// No description provided for @settingsTitle.
  ///
  /// In en, this message translates to:
  /// **'Settings'**
  String get settingsTitle;

  /// No description provided for @language.
  ///
  /// In en, this message translates to:
  /// **'Language'**
  String get language;

  /// No description provided for @languageSystem.
  ///
  /// In en, this message translates to:
  /// **'Phone'**
  String get languageSystem;

  /// No description provided for @theme.
  ///
  /// In en, this message translates to:
  /// **'Theme'**
  String get theme;

  /// No description provided for @themeSystem.
  ///
  /// In en, this message translates to:
  /// **'Phone'**
  String get themeSystem;

  /// No description provided for @themeLight.
  ///
  /// In en, this message translates to:
  /// **'Light'**
  String get themeLight;

  /// No description provided for @themeDark.
  ///
  /// In en, this message translates to:
  /// **'Dark'**
  String get themeDark;

  /// No description provided for @radius.
  ///
  /// In en, this message translates to:
  /// **'Search radius'**
  String get radius;

  /// No description provided for @includeDrugstores.
  ///
  /// In en, this message translates to:
  /// **'Include drugstores'**
  String get includeDrugstores;

  /// No description provided for @includeDrugstoresHelp.
  ///
  /// In en, this message translates to:
  /// **'Super-Pharm: cosmetics, health and baby products. Turn off to compare supermarkets only.'**
  String get includeDrugstoresHelp;

  /// No description provided for @drugstore.
  ///
  /// In en, this message translates to:
  /// **'Drugstore'**
  String get drugstore;

  /// No description provided for @radiusValue.
  ///
  /// In en, this message translates to:
  /// **'{km} km'**
  String radiusValue(String km);

  /// No description provided for @location.
  ///
  /// In en, this message translates to:
  /// **'Location'**
  String get location;

  /// No description provided for @locationHolon.
  ///
  /// In en, this message translates to:
  /// **'Holon centre (default)'**
  String get locationHolon;

  /// No description provided for @locationGps.
  ///
  /// In en, this message translates to:
  /// **'My location'**
  String get locationGps;

  /// No description provided for @useMyLocation.
  ///
  /// In en, this message translates to:
  /// **'Use my location'**
  String get useMyLocation;

  /// No description provided for @locationDenied.
  ///
  /// In en, this message translates to:
  /// **'Location is off, so we use Holon\'s centre. You can allow it in the phone\'s settings.'**
  String get locationDenied;

  /// No description provided for @clubs.
  ///
  /// In en, this message translates to:
  /// **'My clubs'**
  String get clubs;

  /// No description provided for @clubsHelp.
  ///
  /// In en, this message translates to:
  /// **'Tick the clubs and cards you have. Their member prices then count in your totals.'**
  String get clubsHelp;

  /// No description provided for @creditCard.
  ///
  /// In en, this message translates to:
  /// **'Credit card'**
  String get creditCard;

  /// No description provided for @club.
  ///
  /// In en, this message translates to:
  /// **'Club'**
  String get club;

  /// No description provided for @account.
  ///
  /// In en, this message translates to:
  /// **'Account'**
  String get account;

  /// No description provided for @signInGoogle.
  ///
  /// In en, this message translates to:
  /// **'Sign in with Google or email'**
  String get signInGoogle;

  /// No description provided for @signInWhy.
  ///
  /// In en, this message translates to:
  /// **'Keep your list, clubs and settings when you change phones.'**
  String get signInWhy;

  /// No description provided for @signingIn.
  ///
  /// In en, this message translates to:
  /// **'Signing in…'**
  String get signingIn;

  /// No description provided for @signedInSynced.
  ///
  /// In en, this message translates to:
  /// **'Your list and settings are saved to your account.'**
  String get signedInSynced;

  /// No description provided for @signOut.
  ///
  /// In en, this message translates to:
  /// **'Sign out'**
  String get signOut;

  /// No description provided for @signedOutKept.
  ///
  /// In en, this message translates to:
  /// **'Signed out. Your list stays on this phone.'**
  String get signedOutKept;

  /// No description provided for @signInFailed.
  ///
  /// In en, this message translates to:
  /// **'Sign-in didn\'t work. Try again.'**
  String get signInFailed;

  /// No description provided for @signInExpired.
  ///
  /// In en, this message translates to:
  /// **'You were signed out. Sign in again to keep saving.'**
  String get signInExpired;

  /// No description provided for @signInDemo.
  ///
  /// In en, this message translates to:
  /// **'Sign-in works in the online version of the app.'**
  String get signInDemo;

  /// No description provided for @signInDetail.
  ///
  /// In en, this message translates to:
  /// **'Details: {detail}'**
  String signInDetail(String detail);

  /// No description provided for @demoBanner.
  ///
  /// In en, this message translates to:
  /// **'Demo data: the app isn\'t connected to the price service yet.'**
  String get demoBanner;

  /// No description provided for @welcomeTitle.
  ///
  /// In en, this message translates to:
  /// **'Welcome to SuperFreeTracker'**
  String get welcomeTitle;

  /// No description provided for @welcomeBody.
  ///
  /// In en, this message translates to:
  /// **'Compare supermarket prices at the branches near you, and check if a deal is real.'**
  String get welcomeBody;

  /// No description provided for @chooseLanguage.
  ///
  /// In en, this message translates to:
  /// **'Choose a language'**
  String get chooseLanguage;

  /// No description provided for @allowLocationTitle.
  ///
  /// In en, this message translates to:
  /// **'Find branches near you'**
  String get allowLocationTitle;

  /// No description provided for @allowLocationBody.
  ///
  /// In en, this message translates to:
  /// **'Allow location so we can show the closest branches. Without it we use Holon\'s centre.'**
  String get allowLocationBody;

  /// No description provided for @allowLocation.
  ///
  /// In en, this message translates to:
  /// **'Allow location'**
  String get allowLocation;

  /// No description provided for @notNow.
  ///
  /// In en, this message translates to:
  /// **'Not now'**
  String get notNow;

  /// No description provided for @getStarted.
  ///
  /// In en, this message translates to:
  /// **'Get started'**
  String get getStarted;

  /// No description provided for @continueLabel.
  ///
  /// In en, this message translates to:
  /// **'Continue'**
  String get continueLabel;

  /// No description provided for @pricesFrom.
  ///
  /// In en, this message translates to:
  /// **'Prices from {date}'**
  String pricesFrom(String date);

  /// No description provided for @updateAvailable.
  ///
  /// In en, this message translates to:
  /// **'A new version of the app is ready.'**
  String get updateAvailable;

  /// No description provided for @updateNow.
  ///
  /// In en, this message translates to:
  /// **'Update'**
  String get updateNow;

  /// No description provided for @updateDownloading.
  ///
  /// In en, this message translates to:
  /// **'Downloading the update… {percent}%'**
  String updateDownloading(String percent);

  /// No description provided for @updateInstalling.
  ///
  /// In en, this message translates to:
  /// **'Tap Update in Android\'s window to finish.'**
  String get updateInstalling;

  /// No description provided for @updateFailed.
  ///
  /// In en, this message translates to:
  /// **'The update didn\'t download.'**
  String get updateFailed;

  /// No description provided for @about.
  ///
  /// In en, this message translates to:
  /// **'About'**
  String get about;

  /// No description provided for @appVersion.
  ///
  /// In en, this message translates to:
  /// **'Version {version}'**
  String appVersion(String version);

  /// No description provided for @appVersionLocal.
  ///
  /// In en, this message translates to:
  /// **'Developer build'**
  String get appVersionLocal;

  /// No description provided for @checkForUpdates.
  ///
  /// In en, this message translates to:
  /// **'Check for updates'**
  String get checkForUpdates;

  /// No description provided for @upToDate.
  ///
  /// In en, this message translates to:
  /// **'You have the latest version.'**
  String get upToDate;

  /// No description provided for @alertsTitle.
  ///
  /// In en, this message translates to:
  /// **'Price drops'**
  String get alertsTitle;

  /// No description provided for @alertsTooltip.
  ///
  /// In en, this message translates to:
  /// **'Price drops on your list'**
  String get alertsTooltip;

  /// No description provided for @alertsEmptyTitle.
  ///
  /// In en, this message translates to:
  /// **'No price drops this week'**
  String get alertsEmptyTitle;

  /// No description provided for @alertsEmptyBody.
  ///
  /// In en, this message translates to:
  /// **'We check the items on your list at the branches near you, and show here when one gets cheaper.'**
  String get alertsEmptyBody;

  /// No description provided for @alertWas.
  ///
  /// In en, this message translates to:
  /// **'Best nearby a week ago: {price}'**
  String alertWas(String price);

  /// No description provided for @alertNew.
  ///
  /// In en, this message translates to:
  /// **'New'**
  String get alertNew;

  /// No description provided for @alertNotifyOne.
  ///
  /// In en, this message translates to:
  /// **'{name} is now {price}'**
  String alertNotifyOne(String name, String price);

  /// No description provided for @alertNotifyAt.
  ///
  /// In en, this message translates to:
  /// **'{pct}% cheaper than a week ago, at {store}'**
  String alertNotifyAt(String pct, String store);

  /// No description provided for @alertNotifyMany.
  ///
  /// In en, this message translates to:
  /// **'{count} items on your list got cheaper'**
  String alertNotifyMany(String count);

  /// No description provided for @alertsNotify.
  ///
  /// In en, this message translates to:
  /// **'Notify me about price drops'**
  String get alertsNotify;

  /// No description provided for @alertsNotifyBody.
  ///
  /// In en, this message translates to:
  /// **'Checks your list a few times a day, even when the app is closed.'**
  String get alertsNotifyBody;

  /// No description provided for @alertsNotifyDenied.
  ///
  /// In en, this message translates to:
  /// **'Notifications are blocked. Allow them in the phone\'s settings.'**
  String get alertsNotifyDenied;
}

class _L10nDelegate extends LocalizationsDelegate<L10n> {
  const _L10nDelegate();

  @override
  Future<L10n> load(Locale locale) {
    return SynchronousFuture<L10n>(lookupL10n(locale));
  }

  @override
  bool isSupported(Locale locale) => <String>['en', 'he'].contains(locale.languageCode);

  @override
  bool shouldReload(_L10nDelegate old) => false;
}

L10n lookupL10n(Locale locale) {
  // Lookup logic when only language code is specified.
  switch (locale.languageCode) {
    case 'en':
      return L10nEn();
    case 'he':
      return L10nHe();
  }

  throw FlutterError(
    'L10n.delegate failed to load unsupported locale "$locale". This is likely '
    'an issue with the localizations generation tool. Please file an issue '
    'on GitHub with a reproducible sample app and the gen-l10n configuration '
    'that was used.',
  );
}
