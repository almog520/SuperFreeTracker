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

  @override
  String get scanModeProduct => 'מוצר';

  @override
  String get scanModeReceipt => 'קבלה';

  @override
  String get receiptIntro => 'צלמו קבלה מהסופר כדי לשמור תיעוד של מה שקניתם וכמה שילמתם.';

  @override
  String get receiptTips =>
      'לקריאה הכי טובה: הניחו את הקבלה שטוחה, באור טוב, כשכל הרוחב שלה בתמונה. קבלה ארוכה אפשר לצלם בחלקים: מתחילים מלמעלה, ואת ההמשך מוסיפים במסך הבא. סריקה כמסמך מתאימה לקבלה קצרה ושטוחה: היא חותכת ומיישרת אותה, אבל עלולה לעקם קבלה מקופלת.';

  @override
  String get takePhoto => 'צילום';

  @override
  String get scanDocument => 'סריקה כמסמך';

  @override
  String get chooseFromGallery => 'בחירה מהגלריה';

  @override
  String get receiptPrivacy => 'התמונה נקראת בטלפון ואז נמחקת. רק המספרים שעליה נשלחים.';

  @override
  String get myReceipts => 'הקבלות שלי';

  @override
  String get receiptSignInTitle => 'התחברו כדי לסרוק קבלות';

  @override
  String get receiptSignInBody => 'הקבלות נשמרות בחשבון שלכם, כך שתראו אותן בכל טלפון.';

  @override
  String get signIn => 'התחברות';

  @override
  String get receiptDemo => 'קבלות עובדות בגרסה המקוונת של האפליקציה.';

  @override
  String get photoFailed => 'לא הצלחנו לקבל את התמונה. נסו שוב.';

  @override
  String get receiptReading => 'קוראים את הקבלה…';

  @override
  String get receiptMatching => 'מחפשים את המוצרים…';

  @override
  String get receiptWaitHint => 'בפעם הראשונה זה יכול לקחת עד דקה.';

  @override
  String get receiptNothingTitle => 'לא נמצאו פריטים';

  @override
  String get receiptNothingBody =>
      'לא הצלחנו לקרוא את הקבלה. נסו שוב כשהקבלה שטוחה, באור טוב, וכל הרוחב שלה בתמונה.';

  @override
  String get retakePhoto => 'צילום נוסף';

  @override
  String get receiptReviewTitle => 'בדיקת הקבלה';

  @override
  String get receiptStoreUnknown => 'הסניף לא נמצא';

  @override
  String get change => 'שינוי';

  @override
  String get receiptDateLabel => 'תאריך';

  @override
  String receiptTotalOk(String total) {
    return 'הפריטים מסתכמים בסך הכול, $total';
  }

  @override
  String receiptTotalOff(String sum, String total) {
    return 'הפריטים מסתכמים ב־$sum; בקבלה כתוב $total';
  }

  @override
  String receiptSum(String sum) {
    return 'הפריטים מסתכמים ב־$sum';
  }

  @override
  String receiptUnmatched(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count פריטים לא זוהו',
      one: 'פריט אחד לא זוהה',
    );
    return '$_temp0. הקישו על פריט כדי לבחור את המוצר, או שמרו אותו כמו שהוא.';
  }

  @override
  String receiptItemCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count פריטים',
      one: 'פריט אחד',
    );
    return '$_temp0';
  }

  @override
  String get saveReceipt => 'שמירת הקבלה';

  @override
  String get receiptSaved => 'הקבלה נשמרה';

  @override
  String get lineMatchPrice => 'זהה למחיר על המדף';

  @override
  String lineMatchProduct(String price) {
    return 'מחיר על המדף $price';
  }

  @override
  String get lineMatchNone => 'לא זוהה';

  @override
  String get lineCheckPrice => 'המחיר לא ברור בצילום: בדקו אותו';

  @override
  String receiptCheckPrices(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count מחירים לא היו ברורים בצילום',
      one: 'מחיר אחד לא היה ברור בצילום',
    );
    return '$_temp0. כשאפשר, הם מולאו מאותו פריט או ממחיר החנות: הקישו כדי לבדוק.';
  }

  @override
  String get discount => 'הנחה';

  @override
  String unknownItem(String code) {
    return 'פריט $code';
  }

  @override
  String get unknownItemNoCode => 'פריט לא מזוהה';

  @override
  String weighed(String kg, String price) {
    return '$kg ק״ג × $price';
  }

  @override
  String get editLine => 'עריכת פריט';

  @override
  String get linePaid => 'המחיר ששולם (₪)';

  @override
  String get suggestions => 'האם זה אחד מאלה?';

  @override
  String get searchProduct => 'חיפוש המוצר';

  @override
  String get removeLine => 'הסרה מהקבלה';

  @override
  String get lineRemoved => 'הפריט הוסר';

  @override
  String get done => 'סיום';

  @override
  String get cancel => 'ביטול';

  @override
  String get pickStoreTitle => 'מאיזה סניף הקבלה?';

  @override
  String storeMatches(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count מחירים תואמים',
      one: 'מחיר אחד תואם',
      zero: 'אין מחירים תואמים',
    );
    return '$_temp0';
  }

  @override
  String get changeStoreTitle => 'להחליף סניף?';

  @override
  String get changeStoreBody => 'הקבלה תותאם מחדש בסניף החדש, והשינויים שעשיתם יבוטלו.';

  @override
  String get receiptsEmptyTitle => 'אין עדיין קבלות';

  @override
  String get receiptsEmptyBody => 'קבלות שתסרקו ותשמרו יופיעו כאן.';

  @override
  String get scanReceipt => 'סריקת קבלה';

  @override
  String get deleteReceipt => 'מחיקת הקבלה';

  @override
  String get deleteReceiptBody => 'למחוק את הקבלה מהחשבון? אי אפשר לבטל את זה.';

  @override
  String get delete => 'מחיקה';

  @override
  String get receiptDeleted => 'הקבלה נמחקה';

  @override
  String get receiptPaid => 'שולם';

  @override
  String get receiptSaveFailed => 'הקבלה לא נשמרה. נסו שוב.';

  @override
  String get addPhoto => 'הוספת צילום של ההמשך';

  @override
  String get addPhotoHint => 'קבלה ארוכה? צלמו את החלק שחסר, עם כמה שורות חפיפה.';

  @override
  String photoCount(int count) {
    String _temp0 = intl.Intl.pluralLogic(
      count,
      locale: localeName,
      other: '$count צילומים',
      one: 'צילום אחד',
    );
    return '$_temp0';
  }

  @override
  String get photoUnreadable => 'לא הצלחנו לקרוא טקסט בצילום הזה. נסו שוב באור טוב יותר.';
}
