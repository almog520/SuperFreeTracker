// ignore: unused_import
import 'package:intl/intl.dart' as intl;

import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Hebrew (`he`).
class L10nHe extends L10n {
  L10nHe([String locale = 'he']) : super(locale);

  @override
  String get appTitle => 'SuperFreeTracker';

  @override
  String get navList => 'הרשימה';

  @override
  String get navCompare => 'השוואה';

  @override
  String get navScan => 'סריקה';

  @override
  String get navDeals => 'מבצעים';

  @override
  String get navSettings => 'הגדרות';

  @override
  String get searchHint => 'חיפוש מוצר או ברקוד';

  @override
  String get listEmptyTitle => 'הרשימה ריקה';

  @override
  String get listEmptyBody => 'חפשו למעלה כדי להוסיף מוצרים, או סרקו ברקוד.';

  @override
  String get comparePrices => 'השוואת מחירים';

  @override
  String get add => 'הוספה';

  @override
  String get added => 'נוסף לרשימה';

  @override
  String get addToList => 'הוספה לרשימה';

  @override
  String get inList => 'ברשימה';

  @override
  String get remove => 'הסרה';

  @override
  String get undo => 'ביטול';

  @override
  String removedItem(String name) {
    return '$name הוסר';
  }

  @override
  String get quantity => 'כמות';

  @override
  String get increase => 'עוד';

  @override
  String get decrease => 'פחות';

  @override
  String get noResults => 'לא נמצאו מוצרים';

  @override
  String get noResultsBody => 'נסו מילים אחרות, או את ספרות הברקוד.';

  @override
  String get loading => 'טוען…';

  @override
  String get errorTitle => 'משהו השתבש';

  @override
  String get errorOffline => 'אין חיבור. בדקו את האינטרנט ונסו שוב.';

  @override
  String get errorServer => 'שירות המחירים לא ענה. נסו שוב בעוד רגע.';

  @override
  String get retry => 'נסו שוב';

  @override
  String get compareEmptyTitle => 'אין עדיין מה להשוות';

  @override
  String get compareEmptyBody => 'הוסיפו מוצרים לרשימה, ונמצא את הסניף הזול ביותר לידכם.';

  @override
  String get goToList => 'לרשימה שלי';

  @override
  String get noStoresTitle => 'אין סניפים בטווח';

  @override
  String get noStoresBody => 'הגדילו את רדיוס החיפוש בהגדרות.';

  @override
  String get openSettings => 'פתיחת ההגדרות';

  @override
  String get cheapest => 'הכי זול';

  @override
  String itemsFound(int found, int total) {
    return '$found מתוך $total מוצרים';
  }

  @override
  String missingItems(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: 'חסרים $count מוצרים',
      one: 'חסר מוצר אחד',
    );
    return '$_temp0';
  }

  @override
  String youSave(String amount) {
    return 'חיסכון של $amount';
  }

  @override
  String kmAway(String km) {
    return '$km ק\"מ';
  }

  @override
  String get clubSavingsTitle => 'מועדונים שיחסכו לכם';

  @override
  String clubSaving(String amount) {
    return 'הצטרפות תחסוך $amount ברשימה הזו';
  }

  @override
  String get joinInfoUnknown => 'איך מצטרפים: שאלו בסניף.';

  @override
  String get branchDetails => 'פרטי הסניף';

  @override
  String regularPrice(String price) {
    return 'מחיר רגיל $price';
  }

  @override
  String dealMinQty(String qty) {
    return 'מבצע החל מ-$qty יחידות';
  }

  @override
  String get scanTitle => 'סריקת ברקוד';

  @override
  String get scanHint => 'כוונו את המצלמה אל הברקוד';

  @override
  String get typeBarcode => 'הקלדת ברקוד';

  @override
  String get barcodeHint => 'ספרות הברקוד';

  @override
  String get check => 'בדיקה';

  @override
  String get cameraDenied => 'הרשאת המצלמה כבויה. אפשר להקליד את הברקוד, או לאשר מצלמה בהגדרות.';

  @override
  String get unknownBarcodeTitle => 'הברקוד הזה לא מוכר לנו';

  @override
  String get unknownBarcodeBody => 'הוא לא נמכר בסניפים לידכם, או שהוא נמכר במשקל.';

  @override
  String get scanAgain => 'סריקה נוספת';

  @override
  String get pricesNearby => 'מחירים לידכם';

  @override
  String priceHistory(String store) {
    return 'המחיר ב$store';
  }

  @override
  String last30Days(String min, String max) {
    return 'ב-30 הימים האחרונים: $min – $max';
  }

  @override
  String get verdictGreat => 'מבצע מצוין: הכי זול ב-30 יום';

  @override
  String get verdictReal => 'מבצע אמיתי: מתחת למחיר הרגיל';

  @override
  String get verdictFake => 'הנחה מדומה: לא מתחת למחיר הרגיל';

  @override
  String get verdictNormal => 'מחיר רגיל';

  @override
  String get verdictUnknown => 'עוד אין מספיק היסטוריה';

  @override
  String get dealsTitle => 'מבצעי היום';

  @override
  String get dealsEmptyTitle => 'אין היום מבצעים לידכם';

  @override
  String get dealsEmptyBody => 'בדקו שוב מחר, או הגדילו את הרדיוס בהגדרות.';

  @override
  String savePercent(String pct) {
    return '‎−$pct%';
  }

  @override
  String get priceDrop => 'ירידת מחיר';

  @override
  String get promotion => 'מבצע';

  @override
  String get settingsTitle => 'הגדרות';

  @override
  String get language => 'שפה';

  @override
  String get languageSystem => 'כמו בטלפון';

  @override
  String get theme => 'ערכת צבעים';

  @override
  String get themeSystem => 'כמו בטלפון';

  @override
  String get themeLight => 'בהירה';

  @override
  String get themeDark => 'כהה';

  @override
  String get radius => 'רדיוס חיפוש';

  @override
  String get includeDrugstores => 'לכלול פארם';

  @override
  String get includeDrugstoresHelp =>
      'סופר-פארם: קוסמטיקה, בריאות ותינוקות. כבו כדי להשוות רק סופרמרקטים.';

  @override
  String get drugstore => 'פארם';

  @override
  String radiusValue(String km) {
    return '$km ק\"מ';
  }

  @override
  String get location => 'מיקום';

  @override
  String get locationHolon => 'מרכז חולון (ברירת מחדל)';

  @override
  String get locationGps => 'המיקום שלי';

  @override
  String get useMyLocation => 'שימוש במיקום שלי';

  @override
  String get locationDenied =>
      'המיקום כבוי, ולכן נשתמש במרכז חולון. אפשר לאשר אותו בהגדרות הטלפון.';

  @override
  String get clubs => 'המועדונים שלי';

  @override
  String get clubsHelp => 'סמנו את המועדונים והכרטיסים שיש לכם. מחירי החברים ייכללו בסכומים.';

  @override
  String get creditCard => 'כרטיס אשראי';

  @override
  String get club => 'מועדון';

  @override
  String get account => 'חשבון';

  @override
  String get signInGoogle => 'התחברות עם Google או אימייל';

  @override
  String get signInWhy => 'שמירת הרשימה, המועדונים וההגדרות גם כשמחליפים טלפון.';

  @override
  String get signingIn => 'מתחבר…';

  @override
  String get signedInSynced => 'הרשימה וההגדרות נשמרות בחשבון שלך.';

  @override
  String get signOut => 'התנתקות';

  @override
  String get signedOutKept => 'התנתקת. הרשימה נשארת בטלפון.';

  @override
  String get signInFailed => 'ההתחברות לא הצליחה. אפשר לנסות שוב.';

  @override
  String get signInExpired => 'נותקת מהחשבון. צריך להתחבר שוב כדי להמשיך לשמור.';

  @override
  String get signInDemo => 'התחברות זמינה בגרסה המחוברת של האפליקציה.';

  @override
  String signInDetail(String detail) {
    return 'פרטים: $detail';
  }

  @override
  String get demoBanner => 'נתוני הדגמה: האפליקציה עוד לא מחוברת לשירות המחירים.';

  @override
  String get welcomeTitle => 'ברוכים הבאים ל-SuperFreeTracker';

  @override
  String get welcomeBody => 'השוו מחירי סופרמרקטים בסניפים לידכם, ובדקו אם מבצע אמיתי.';

  @override
  String get chooseLanguage => 'בחרו שפה';

  @override
  String get allowLocationTitle => 'מציאת סניפים לידכם';

  @override
  String get allowLocationBody =>
      'אשרו מיקום כדי שנציג את הסניפים הקרובים. בלי זה נשתמש במרכז חולון.';

  @override
  String get allowLocation => 'אישור מיקום';

  @override
  String get notNow => 'לא עכשיו';

  @override
  String get getStarted => 'בואו נתחיל';

  @override
  String get continueLabel => 'המשך';

  @override
  String pricesFrom(String date) {
    return 'מחירים מ-$date';
  }

  @override
  String get updateAvailable => 'גרסה חדשה של האפליקציה מוכנה.';

  @override
  String get updateNow => 'עדכון';

  @override
  String updateDownloading(String percent) {
    return 'מוריד את העדכון… $percent%';
  }

  @override
  String get updateInstalling => 'כדי לסיים, יש להקיש על \'עדכון\' בחלון של Android.';

  @override
  String get updateFailed => 'העדכון לא ירד.';

  @override
  String get about => 'אודות';

  @override
  String appVersion(String version) {
    return 'גרסה $version';
  }

  @override
  String get appVersionLocal => 'גרסת פיתוח';

  @override
  String get checkForUpdates => 'בדיקת עדכונים';

  @override
  String get upToDate => 'הגרסה שלך היא העדכנית ביותר.';

  @override
  String get alertsTitle => 'ירידות מחיר';

  @override
  String get alertsTooltip => 'ירידות מחיר ברשימה';

  @override
  String get alertsEmptyTitle => 'אין ירידות מחיר השבוע';

  @override
  String get alertsEmptyBody =>
      'אנחנו בודקים את הפריטים ברשימה בסניפים הקרובים, ומציגים כאן כשמשהו מוזל.';

  @override
  String alertWas(String price) {
    return 'הכי זול בסביבה לפני שבוע: $price';
  }

  @override
  String get alertNew => 'חדש';

  @override
  String alertNotifyOne(String name, String price) {
    return '$name עכשיו ב-$price';
  }

  @override
  String alertNotifyAt(String pct, String store) {
    return 'זול ב-$pct% מלפני שבוע, בסניף $store';
  }

  @override
  String alertNotifyMany(String count) {
    return '$count פריטים ברשימה הוזלו';
  }

  @override
  String get alertsNotify => 'התראה על ירידות מחיר';

  @override
  String get alertsNotifyBody => 'בדיקת הרשימה כמה פעמים ביום, גם כשהאפליקציה סגורה.';

  @override
  String get alertsNotifyDenied => 'ההתראות חסומות. אפשר לאשר אותן בהגדרות הטלפון.';
}
