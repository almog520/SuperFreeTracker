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

  /// No description provided for @scanModeProduct.
  ///
  /// In en, this message translates to:
  /// **'Product'**
  String get scanModeProduct;

  /// No description provided for @scanModeReceipt.
  ///
  /// In en, this message translates to:
  /// **'Receipt'**
  String get scanModeReceipt;

  /// No description provided for @receiptIntro.
  ///
  /// In en, this message translates to:
  /// **'Photograph a supermarket receipt to keep a record of what you bought and what you paid.'**
  String get receiptIntro;

  /// No description provided for @receiptTips.
  ///
  /// In en, this message translates to:
  /// **'For the best reading: lay the receipt flat, in good light, with its whole width in the photo. A long receipt can be photographed in parts: start at the top, then add the rest on the next screen. Scanning as a document suits short, flat receipts: it crops and straightens them, but can bend a curled one.'**
  String get receiptTips;

  /// No description provided for @takePhoto.
  ///
  /// In en, this message translates to:
  /// **'Take a photo'**
  String get takePhoto;

  /// No description provided for @scanDocument.
  ///
  /// In en, this message translates to:
  /// **'Scan as a document'**
  String get scanDocument;

  /// No description provided for @chooseFromGallery.
  ///
  /// In en, this message translates to:
  /// **'Choose from gallery'**
  String get chooseFromGallery;

  /// No description provided for @receiptPrivacy.
  ///
  /// In en, this message translates to:
  /// **'The photo is read on your phone and then deleted. Only the numbers on it are sent.'**
  String get receiptPrivacy;

  /// No description provided for @myReceipts.
  ///
  /// In en, this message translates to:
  /// **'My receipts'**
  String get myReceipts;

  /// No description provided for @receiptSignInTitle.
  ///
  /// In en, this message translates to:
  /// **'Sign in to scan receipts'**
  String get receiptSignInTitle;

  /// No description provided for @receiptSignInBody.
  ///
  /// In en, this message translates to:
  /// **'Receipts are saved to your account, so you can see them on any phone.'**
  String get receiptSignInBody;

  /// No description provided for @signIn.
  ///
  /// In en, this message translates to:
  /// **'Sign in'**
  String get signIn;

  /// No description provided for @receiptDemo.
  ///
  /// In en, this message translates to:
  /// **'Receipts work in the online version of the app.'**
  String get receiptDemo;

  /// No description provided for @photoFailed.
  ///
  /// In en, this message translates to:
  /// **'Couldn\'t get the photo. Try again.'**
  String get photoFailed;

  /// No description provided for @receiptReading.
  ///
  /// In en, this message translates to:
  /// **'Reading the receipt…'**
  String get receiptReading;

  /// No description provided for @receiptMatching.
  ///
  /// In en, this message translates to:
  /// **'Finding the products…'**
  String get receiptMatching;

  /// No description provided for @receiptWaitHint.
  ///
  /// In en, this message translates to:
  /// **'The first time this can take up to a minute.'**
  String get receiptWaitHint;

  /// No description provided for @receiptNothingTitle.
  ///
  /// In en, this message translates to:
  /// **'No items found'**
  String get receiptNothingTitle;

  /// No description provided for @receiptNothingBody.
  ///
  /// In en, this message translates to:
  /// **'The receipt couldn\'t be read. Try again with the receipt flat, in good light, and its whole width in the photo.'**
  String get receiptNothingBody;

  /// No description provided for @retakePhoto.
  ///
  /// In en, this message translates to:
  /// **'Take another photo'**
  String get retakePhoto;

  /// No description provided for @receiptReviewTitle.
  ///
  /// In en, this message translates to:
  /// **'Check the receipt'**
  String get receiptReviewTitle;

  /// No description provided for @receiptStoreUnknown.
  ///
  /// In en, this message translates to:
  /// **'Store not found'**
  String get receiptStoreUnknown;

  /// No description provided for @change.
  ///
  /// In en, this message translates to:
  /// **'Change'**
  String get change;

  /// No description provided for @receiptDateLabel.
  ///
  /// In en, this message translates to:
  /// **'Date'**
  String get receiptDateLabel;

  /// No description provided for @receiptTotalOk.
  ///
  /// In en, this message translates to:
  /// **'The items add up to the total, {total}'**
  String receiptTotalOk(String total);

  /// No description provided for @receiptTotalOff.
  ///
  /// In en, this message translates to:
  /// **'The items add up to {sum}; the receipt says {total}'**
  String receiptTotalOff(String sum, String total);

  /// No description provided for @receiptSum.
  ///
  /// In en, this message translates to:
  /// **'The items add up to {sum}'**
  String receiptSum(String sum);

  /// No description provided for @receiptUnmatched.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =1{1 item wasn\'t recognized} other{{count} items weren\'t recognized}}. Tap an item to choose the product, or save it as it is.'**
  String receiptUnmatched(int count);

  /// No description provided for @receiptItemCount.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =1{1 item} other{{count} items}}'**
  String receiptItemCount(int count);

  /// No description provided for @saveReceipt.
  ///
  /// In en, this message translates to:
  /// **'Save receipt'**
  String get saveReceipt;

  /// No description provided for @receiptSaved.
  ///
  /// In en, this message translates to:
  /// **'Receipt saved'**
  String get receiptSaved;

  /// No description provided for @lineMatchPrice.
  ///
  /// In en, this message translates to:
  /// **'Same as the shelf price'**
  String get lineMatchPrice;

  /// No description provided for @lineMatchProduct.
  ///
  /// In en, this message translates to:
  /// **'Shelf price {price}'**
  String lineMatchProduct(String price);

  /// No description provided for @lineMatchNone.
  ///
  /// In en, this message translates to:
  /// **'Not recognized'**
  String get lineMatchNone;

  /// No description provided for @lineCheckPrice.
  ///
  /// In en, this message translates to:
  /// **'Price not clear in the photo: check it'**
  String get lineCheckPrice;

  /// No description provided for @receiptCheckPrices.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =1{1 price wasn\'t clear in the photo} other{{count} prices weren\'t clear in the photo}}. They\'re filled in from the same item or the store\'s price where possible: tap to check.'**
  String receiptCheckPrices(int count);

  /// No description provided for @discount.
  ///
  /// In en, this message translates to:
  /// **'Discount'**
  String get discount;

  /// No description provided for @unknownItem.
  ///
  /// In en, this message translates to:
  /// **'Item {code}'**
  String unknownItem(String code);

  /// No description provided for @unknownItemNoCode.
  ///
  /// In en, this message translates to:
  /// **'Unrecognized item'**
  String get unknownItemNoCode;

  /// No description provided for @weighed.
  ///
  /// In en, this message translates to:
  /// **'{kg} kg × {price}'**
  String weighed(String kg, String price);

  /// No description provided for @editLine.
  ///
  /// In en, this message translates to:
  /// **'Edit item'**
  String get editLine;

  /// No description provided for @linePaid.
  ///
  /// In en, this message translates to:
  /// **'Price paid (₪)'**
  String get linePaid;

  /// No description provided for @suggestions.
  ///
  /// In en, this message translates to:
  /// **'Is it one of these?'**
  String get suggestions;

  /// No description provided for @searchProduct.
  ///
  /// In en, this message translates to:
  /// **'Search for the product'**
  String get searchProduct;

  /// No description provided for @removeLine.
  ///
  /// In en, this message translates to:
  /// **'Remove from receipt'**
  String get removeLine;

  /// No description provided for @lineRemoved.
  ///
  /// In en, this message translates to:
  /// **'Item removed'**
  String get lineRemoved;

  /// No description provided for @done.
  ///
  /// In en, this message translates to:
  /// **'Done'**
  String get done;

  /// No description provided for @cancel.
  ///
  /// In en, this message translates to:
  /// **'Cancel'**
  String get cancel;

  /// No description provided for @pickStoreTitle.
  ///
  /// In en, this message translates to:
  /// **'Which branch is this receipt from?'**
  String get pickStoreTitle;

  /// No description provided for @storeMatches.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =0{No prices match} =1{1 price matches} other{{count} prices match}}'**
  String storeMatches(int count);

  /// No description provided for @changeStoreTitle.
  ///
  /// In en, this message translates to:
  /// **'Change the store?'**
  String get changeStoreTitle;

  /// No description provided for @changeStoreBody.
  ///
  /// In en, this message translates to:
  /// **'The receipt will be matched again at the new store, and your changes will be undone.'**
  String get changeStoreBody;

  /// No description provided for @receiptsEmptyTitle.
  ///
  /// In en, this message translates to:
  /// **'No receipts yet'**
  String get receiptsEmptyTitle;

  /// No description provided for @receiptsEmptyBody.
  ///
  /// In en, this message translates to:
  /// **'Receipts you scan and save show up here.'**
  String get receiptsEmptyBody;

  /// No description provided for @scanReceipt.
  ///
  /// In en, this message translates to:
  /// **'Scan a receipt'**
  String get scanReceipt;

  /// No description provided for @deleteReceipt.
  ///
  /// In en, this message translates to:
  /// **'Delete receipt'**
  String get deleteReceipt;

  /// No description provided for @deleteReceiptBody.
  ///
  /// In en, this message translates to:
  /// **'Delete this receipt from your account? This can\'t be undone.'**
  String get deleteReceiptBody;

  /// No description provided for @delete.
  ///
  /// In en, this message translates to:
  /// **'Delete'**
  String get delete;

  /// No description provided for @receiptDeleted.
  ///
  /// In en, this message translates to:
  /// **'Receipt deleted'**
  String get receiptDeleted;

  /// No description provided for @receiptPaid.
  ///
  /// In en, this message translates to:
  /// **'Paid'**
  String get receiptPaid;

  /// No description provided for @receiptSaveFailed.
  ///
  /// In en, this message translates to:
  /// **'The receipt wasn\'t saved. Try again.'**
  String get receiptSaveFailed;

  /// No description provided for @addPhoto.
  ///
  /// In en, this message translates to:
  /// **'Add a photo of the rest'**
  String get addPhoto;

  /// No description provided for @addPhotoHint.
  ///
  /// In en, this message translates to:
  /// **'Long receipt? Photograph the part that\'s missing, with a few lines of overlap.'**
  String get addPhotoHint;

  /// No description provided for @photoCount.
  ///
  /// In en, this message translates to:
  /// **'{count, plural, =1{1 photo} other{{count} photos}}'**
  String photoCount(int count);

  /// No description provided for @photoUnreadable.
  ///
  /// In en, this message translates to:
  /// **'No text could be read on that photo. Try again in better light.'**
  String get photoUnreadable;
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
