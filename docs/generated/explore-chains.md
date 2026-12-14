# Chains we could add

Generated 2026-12-14T15:27Z by `backend/scripts/explore_chains.py`. Distances are from Holon to each branch's city centre, so they are rough. Space estimate = branches x items x 160 B + one product row per item; it does not include promotions or the price history that builds up over time.

| Chain | Sector | Branches | ≤10 km | ≤15 km | ≤20 km | Items (sample branch) | MB at 10 | MB at 15 | MB at 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dor Alon / דור אלון | convenience | 155 | 47 | 53 | 65 | 3937 | 30.6 | 34.4 | 41.9 |
| Yellow / ילו | convenience | 242 | 37 | 54 | 65 | 1397 | 8.6 | 12.4 | 14.9 |
| Super Cofix / סופר קופיקס | convenience | 34 | 12 | 14 | 18 |  |  |  |  |
| Shuk Hayir / שוק העיר | supermarket | 18 | 3 | 5 | 6 | 4375 | 3.2 | 4.6 | 5.3 |
| Maayan 2000 / מעיין 2000 | supermarket | 38 | 3 | 3 | 3 | 2591 | 1.9 | 1.9 | 1.9 |
| Stop Market / סטופ מרקט | supermarket | 11 | 1 | 1 | 3 | 18688 | 7.7 | 7.7 | 13.6 |
| King Store / קינג סטור | supermarket | 29 | 1 | 2 | 2 | 2007 | 0.8 | 1.1 | 1.1 |
| Shefa Birkat Hashem / שפע ברכת השם | supermarket | 22 | 1 | 1 | 2 | 6204 | 2.5 | 2.5 | 3.5 |
| Zol VeBegadol / זול ובגדול | supermarket | 35 | 0 | 1 | 1 | 6470 | 0 | 2.7 | 2.7 |
| Meshnat Yosef / משנת יוסף | supermarket | 4 | 0 | 0 | 0 |  |  |  |  |
| Politzer / פוליצר | supermarket | 8 | 0 | 0 | 0 |  |  |  |  |
| Salach Dabach / סאלח דבאח | supermarket | 12 | 0 | 0 | 0 |  |  |  |  |

## Nearest branches

- **Dor Alon**: בת ים 2.8 km, בת ים 2.8 km, בת ים 2.8 km, בת ים 2.8 km, בית דגן 4.8 km, ראשון לציון 6.0 km, גבעתיים 7.2 km, גבעתיים 7.2 km. Sample: Am-pm בן גוריון (בת ים, 2.8 km)
- **Yellow**: חולון 0.9 km, חולון 0.9 km, חולון 0.9 km, בת ים 2.8 km, אזור 2.9 km, בית דגן 4.8 km, ראשון לציון 6.0 km, ראשון לציון 6.0 km. Sample: חולון - משה זנזורי (חולון, 0.9 km)
- **Super Cofix**: חולון 0.9 km, ראשון לציון 6.0 km, גבעתיים 7.2 km, רמת גן 7.7 km, אור יהודה 8.0 km, תל אביב - יפו 8.3 km, תל אביב - יפו 8.3 km, תל אביב - יפו 8.3 km. Sample: -
  - price file error: 401: super-cofix: no PriceFull file for store 401
  - price file error: 339: super-cofix: no PriceFull file for store 339
  - price file error: 337: super-cofix: no PriceFull file for store 337
- **Shuk Hayir**: חולון 0.9 km, בני ברק 9.8 km, בני ברק 9.8 km, רמלה 12.0 km, רמלה 12.0 km, אפרת 19.2 km. Sample: חולון סיירים (חולון, 0.9 km)
- **Maayan 2000**: בני ברק 9.8 km, בני ברק 9.8 km, בני ברק 9.8 km. Sample: גן ורשא (בני ברק, 9.8 km)
- **Stop Market**: ראשון לציון 6.0 km, הרצליה 18.3 km, הוד השרון 19.4 km. Sample: ראשון לציון (ראשון לציון, 6.0 km)
- **King Store**: תל אביב - יפו 8.3 km, רמלה 12.0 km. Sample: יפת-יפו תל אביב יום ביום (תל אביב - יפו, 8.3 km)
- **Shefa Birkat Hashem**: בני ברק 9.8 km, אלעד 16.8 km. Sample: כהנמן בני ברק (בני ברק, 9.8 km)
- **Zol VeBegadol**: יפית 13.2 km. Sample: הבקעה (יפית, 13.2 km)

## Errors

- **Mahsanei HaShuk**: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: timed out
- **Het Cohen**: PortalError: GET https://laibcatalog.co.il/webapi/api/getfiles failed after 3 attempts: timed out
