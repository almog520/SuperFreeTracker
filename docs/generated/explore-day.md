# One day of chain files: raw profile

Generated 2026-12-14T21:10:36.545338+00:00 on runner `GitHub Actions 1000000293` by `backend/scripts/explore_day.py`.

| Chain | Status | Branches | In area (by city) | Sample branch | Items | Barcoded | Weighted | Promos | Club-only |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | ok | 416 | 77 | שלי גבעתיים-שביט 6300 | 5321 | 5264 | 349 | 1216 | 1 |
| Rami Levy | ok | 99 | 14 | רמת גן  איילון 6100 | 13564 | 13249 | 660 | 2544 | 19 |
| Victory | error |  |  |   |  |  |  |  |  |
| Yochananof | ok | 51 | 10 | יוחננוף מפוח 0 | 10677 | 10143 | 664 | 1372 | 13 |
| Osher Ad | ok | 24 | 6 | בני ברק 6100 | 5982 | 5836 | 559 | 781 | 0 |
| Yeinot Bitan / Carrefour | error |  |  |   |  |  |  |  |  |
| Hatzi Hinam | error |  |  |   |  |  |  |  |  |
| Tiv Taam | ok | 54 | 10 | בת ים 6200 | 15952 | 14939 | 888 | 2259 | 1387 |
| Super Sapir (incl. Neto Hischon) | ok | 131 | 21 | סופר ספיר חולון 6600 | 5430 | 5087 | 216 | 613 | 0 |
| Fresh Market / Super Dosh | ok | 73 | 9 | פרשמרקט אזורי חו 5000 | 8295 | 7850 | 276 | 848 | 2 |
| Super Yuda | ok | 26 | 5 | סופר יודה יהודה מכבי 5000 | 6252 | 5926 | 128 | 422 | 0 |
| City Market | ok | 73 | 35 | רש"י 33 רמת גן 8600 | 3691 | 3560 | 56 | 0 | 0 |
| Super Bareket | ok | 15 | 9 | יהוד 9400 | 6568 | 6281 | 233 | 924 | 0 |
| Keshet Teamim | ok | 28 | 5 | קרית אליעזר 0 | 15270 | 13801 | 1237 | 2862 | 634 |
| Good Pharm | ok | 85 | 34 | נס ציונה - הבנים 7200 | 2924 | 2885 | 0 | 327 | 0 |
| Super-Pharm | error |  |  |   |  |  |  |  |  |

## Errors

- **Victory**: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: timed out  
- **Yeinot Bitan / Carrefour**: PortalError: GET https://prices.carrefour.co.il/ failed after 3 attempts: timed out  
- **Hatzi Hinam**: PortalError: GET https://shop.hazi-hinam.co.il/Prices -> HTTP 403  
- **City Market**:   006: city-market: no PriceFull file for store 006; 006: city-market: no PriceFull file for store 006
- **Super-Pharm**: PortalError: GET https://prices.super-pharm.co.il -> HTTP 247: not a file listing (518 bytes)  

## Government roster (israeli-prices)

- Shufersal / שופרסל (7290027600007), implemented=True
- Super-Pharm / סופר פארם (7290172900007), implemented=True
- Wolt Market / וולט (7290058249350), implemented=True
- Carrefour Israel / קרפור (7290055700007), implemented=True
- Hatzi Hinam / חצי חינם (7290700100008), implemented=True
- Rami Levy / רמי לוי (7290058140886), implemented=True
- Tiv Taam / טיב טעם (7290873255550), implemented=True
- Yochananof / יוחננוף (7290803800003), implemented=True
- Osher Ad / אושר עד (7290103152017), implemented=True
- Dor Alon / דור אלון (7290492000005), implemented=True
- Keshet Teamim / קשת טעמים (7290785400000), implemented=True
- Super Cofix / סופר קופיקס (7291056200008), implemented=True
- Politzer / פוליצר (7291059100008), implemented=True
- Stop Market / סטופ מרקט (7290639000004), implemented=True
- Fresh Market / פרש מרקט (7290876100000), implemented=True
- Salach Dabach / סאלח דבאח (7290526500006), implemented=True
- Super Yuda / סופר יודה (7290058177776), implemented=True
- Yellow / ילו (7290644700005), implemented=True
- Good Pharm / גוד פארם (7290058197699), implemented=True
- Super Bareket / סופר ברקת (7290875100001), implemented=True
- King Store / קינג סטור (7290058108879), implemented=True
- Maayan 2000 / מעיין 2000 (7290058159628), implemented=True
- Meshnat Yosef / משנת יוסף (7290058289400), implemented=True
- Shefa Birkat Hashem / שפע ברכת השם (7290058134977), implemented=True
- Shuk Hayir / שוק העיר (7290058148776), implemented=True
- Super Sapir / סופר ספיר (7290058156016), implemented=True
- Zol VeBegadol / זול ובגדול (7290058173198), implemented=True
- City Market / סיטי מרקט (7290058266241), implemented=True
- Victory / ויקטורי (7290696200003), implemented=True
- Mahsanei HaShuk / מחסני השוק (7290661400001), implemented=True
- Het Cohen / ח. כהן (7290455000004), implemented=True
- Nativ HaHesed / נתיב החסד (7290058160839), implemented=False
