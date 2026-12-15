# Receipt scanning: plan

Status: **phase 1 built** (Dec 15 2026): scan, check and save receipts in the app. Written Dec 14
2026. Decisions taken Dec 15 2026 (see the end).

Phase 1 as built: the Scan tab has a **Product | Receipt** switch. A receipt is photographed (or
picked from the gallery) and read **on the phone** by Google's on-device text reader (ML Kit,
free, offline), twice: as taken and as a high-contrast copy. The photo is then deleted; only the
words and their positions go to `POST /me/receipts/read`, which lines them up, finds the store
(by which branch's shelf prices match the printed ones), the date and the products. The user
checks the result (change store or date, pick the product for an unrecognized line, fix a price,
remove a line) and saves it; **My receipts** lists, opens and deletes saved receipts.
Dec 15: Almog chose **no Gemini** (no card, no risk of a bill): the reader is **Tesseract**, free,
on our own machine. Results: "Phase 0 results" below.

## Goal

Photograph a supermarket receipt and keep it as a record of what was bought, where, when and
for how much. With that record the app can:

1. **Build a list faster:** "add what I bought last time", or the items bought most often.
2. **Show price history of what I bought:** for each bought item, the price paid against the
   price history we already store, and today's price at nearby branches.
3. **Later:** a spending breakdown (per month, per chain, per category) and a small dashboard.

Example: Almog shops at Shufersal Holon on Dec 10 and scans the receipt. The app reads 23
lines, matches 21 of them to products in our database, and asks about 2 it is unsure of. The
receipt is saved. Next week, "Repeat last shop" fills the list with those 23 items, and the
compare screen shows where that basket is cheapest today.

## How a receipt becomes data

```
photo -> text and lines (OCR) -> store, date, items -> match items to our products -> user checks -> saved
```

### Step 1: read the photo (OCR)

Israeli receipts are Hebrew, right-to-left, printed on thermal paper, often long and curled.
The options, checked Dec 14 2026:

| Option | Where it runs | Hebrew | Cost | Notes |
| --- | --- | --- | --- | --- |
| Google ML Kit text recognition v2 | phone | **No** (Latin, Chinese, Devanagari, Japanese, Korean only) | free | Out: cannot read Hebrew |
| Tesseract (`flutter_tesseract_ocr`, `heb` model) | phone | yes | free | Private and offline, but weak on thermal paper and photos; we would write our own line parser |
| Google Cloud Vision, document text detection | cloud | yes | first 1,000 images a month free, then $1.50 per 1,000 | Good raw text with positions; we still write the parser (which text is a name, price, quantity) |
| Azure Document Intelligence, receipt model | cloud | Hebrew listed as a language, but receipt locales are only English ones | free tier (F0) of about 500 pages a month | Structured output, but its receipt fields are tuned for US/UK formats; needs a test |
| **Gemini Flash-Lite (vision LLM)** | cloud | yes | free tier; paid ~$0.10 per 1M input tokens, so well under 1 agora a receipt | Returns structured JSON (store, date, lines) straight from the photo; handles messy layouts. **On the free tier, Google may use the content to improve its products** |

**Chosen (Dec 15): Tesseract, numbers only.** We do not need the Hebrew text at all: the
product name comes from our database once the barcode or chain code is known. So the reader
only has to get digits right: barcodes, internal codes, amounts, weights. How
(`backend/src/sft/receipts.py`):

1. Read the photo several times (3 sizes x 3 clean-ups x 2 Tesseract page modes = 18 passes),
   because each pass misreads different digits.
2. Line the passes up row by row and vote on each field.
3. Check each barcode's GS1 check digit; it rejects almost every misread. For a barcode that
   still fails, list every one-digit fix that passes the check digit.
4. The database picks the candidate that is a real product, preferring the one whose shelf
   price at that store that day equals the printed amount.

Anything still unsure goes to the review screen (step 4). Note on **ML Kit**: it cannot read
Hebrew, but since only digits are needed, its Latin model (free, on the phone, offline) is
worth a test in phase 1; it may beat Tesseract and needs no server time.

Before building, test on 10 to 20 real receipts from different chains (see decisions).

### Step 2: pull out the parts

The reader returns:

```json
{
  "chain": "שופרסל", "branch": "שופרסל דיל חולון", "branch_code": "123",
  "date": "2026-12-10", "time": "18:42",
  "lines": [
    {"text": "חלב תנובה 3% 1 ליטר", "code": "7290004131074", "qty": 2, "unit_price": 7.90, "total": 15.80},
    {"text": "הנחת מבצע", "discount": -3.00, "applies_to_previous": true},
    {"text": "עגבניות", "weight_kg": 1.234, "unit_price": 6.90, "total": 8.51}
  ],
  "total": 412.30
}
```

Checks before matching: line totals add up to the receipt total (within a few agorot);
`qty x unit_price = total`. A failed check marks the receipt for review, it does not block it.

### Step 3: match each line to a product

This is where our database helps. We already know **every product's price at every branch on
every day** (`price_history`). So for a line on a receipt from branch B on day D, the
candidates are only the products B sold on D, and the price is a strong clue.

Order of matching, stop at the first hit:

1. **Barcode or item code on the line** (many chains print it): exact match on `product.gtin`
   or `<chain>:<code>` in `item_key`. Certain.
2. **Price and name at that branch and day:** products at B on D whose regular or deal price
   equals the line's unit price, ranked by name similarity (Postgres `pg_trgm`, which Neon
   supports). Receipt names are short ("חלב תנ 3% 1ל"), so similarity alone is weak; with the
   price it is usually enough.
3. **Name only, same chain:** for lines whose price differs (a club price, a manual
   discount).
4. **No match:** keep the line as free text with its price. It still counts in spending, and
   the user can link it to a product later.

Each match keeps a confidence (`code`, `price_name`, `name`, `manual`). Lines below a
threshold are shown to the user first, with the top 3 candidates to pick from.

**Learning:** when the user fixes a match, save `(chain, receipt text) -> product` in a small
alias table. The next receipt from that chain with the same text matches at step 1. After a
few receipts most lines match this way.

Weighted produce (tomatoes, cucumbers) usually has the chain's internal code and a price per
kg, so it matches on the chain's code or on price per kg.

### Step 4: the user checks it

A review screen: store and date at the top (editable), then the lines, unsure ones first.
"Save" stores the receipt. Nothing is saved without this step in phase 1.

## Data model

New migration `backend/sql/010_receipts.sql`. Per user, keyed by the Neon Auth user id, like
`user_settings`.

| Table | One row per | Key columns |
| --- | --- | --- |
| `receipt` | scanned receipt | `receipt_id`, `user_id`, `store_pk` (null if unknown), `chain_key`, `purchased_at`, `total_agorot`, `item_count`, `status` (`review`, `saved`), `reader` (e.g. `tesseract-5`), `created_at` |
| `receipt_line` | line on a receipt | `receipt_id`, `line_no`, `raw_text`, `raw_code`, `qty`, `weight_kg`, `unit_price_agorot`, `discount_agorot`, `total_agorot`, `product_id` (null if unmatched), `match_kind`, `match_score` |
| `receipt_alias` | learned name per chain | `chain_key`, `raw_text`, `product_id`, `user_id`, `times_used` |

Money in agorot, as everywhere else. The photo itself is **not** stored on the server (see
privacy); the raw text per line is kept so a match can be redone later.

**Size:** a line is about 150 bytes with indexes. 2 receipts a week x 30 lines x 52 weeks is
about 3,100 lines, ~0.5 MB a year per user. Against the 1 GB Neon plan (270 MB used), this is
nothing, even for dozens of users.

**Why not store purchases only on the phone?** Signed-in users already keep their list and
settings on the server, and the dashboard and price-history queries need the purchase next to
`price_history`. A signed-out user could still scan, with receipts kept on the phone only (open
decision).

## API

| Method and path | What it does |
| --- | --- |
| `POST /me/receipts/read` | Upload a photo (JPEG, resized on the phone to ~1600 px wide). Returns the parsed receipt with matches and candidates. Saves nothing |
| `POST /me/receipts` | Save a checked receipt (lines with chosen products). Learns aliases |
| `GET /me/receipts` | My receipts, newest first (date, store, total) |
| `GET /me/receipts/{id}` | One receipt with its lines |
| `DELETE /me/receipts/{id}` | Delete a receipt and its lines |
| `GET /me/purchases/products` | Products I bought: times bought, last price paid, last date (for the list) |
| `GET /me/purchases/{product_id}/history` | What I paid each time, plus the branch's price history (reuses `/products/{id}/history`) |
| `GET /me/spending?from&to&by=month|chain|category` | Phase 3: totals for the dashboard |

No API key or paid service. Reading takes about a minute of CPU per receipt in our test
container (18 Tesseract passes); Render's free plan has a tenth of a CPU, so phase 1 must cut
the passes, run them in the daily GitHub job's spare time, or read on the phone (ML Kit
digits). Decide in phase 1 with the phase 0 numbers.

## App

- **Scan tab:** today it scans barcodes. Add a second mode, "Receipt", with the camera in
  photo mode (the `image_picker` or `camera` package; also pick from gallery).
- **Review screen** (step 4).
- **My purchases** screen: receipts list; tap for lines; each line opens the product screen,
  which gains a "You paid ₪X on Dec 10" marker on its price chart.
- **List screen:** "Repeat last shop" and "Often bought" chips.
- Hebrew and English strings in `app_he.arb` / `app_en.arb`, right-to-left like the rest.

## Privacy

- A receipt shows where and when someone shopped, and sometimes the last 4 card digits and a
  club member name or number. It is personal data.
- The photo goes phone -> our API, is read there by Tesseract and is **not stored** and not
  sent to any other service. Only the
  parsed lines are saved, under the user's id, readable only through `/me/...` with their token.
- The parser drops card digits, member names and numbers; they are never saved.
- "Delete receipt" and "Delete all my purchases" in Settings.

## Phases

| Phase | What | Done when |
| --- | --- | --- |
| **0. Test** (1 to 2 days) | Script in `backend/scripts/` that runs 10 to 20 real receipt photos through Tesseract (`scripts/receipts_phase0.py`), matches against the DB, and reports per chain: lines read, matched by code, by price, unmatched | We know the match rate per chain and pick the reader |
| **1. Scan and save** | Migration, `read` + save endpoints, receipt mode in Scan, review screen, My purchases list | A receipt from Shufersal, Rami Levy and Victory saves with 90%+ lines matched after review |
| **2. Use it** | "Repeat last shop" and "Often bought" on the list, "You paid" on the product chart, alias learning | A list can be built from the last receipt in one tap |
| **3. Breakdown** | Spending per month, per chain, per category; savings: what the same basket would have cost at the cheapest nearby branch that day | Numbers match a hand count on 3 receipts |
| **4. Dashboard** | A small home card: this month's spending, trend, top items, "you could have saved ₪X" | - |

Categories (phase 3) need a product category, which the price files do not give. Options: a
keyword map on the Hebrew name, or a free category list if one is found. Decide in phase 3.

## Risks

- **Receipt formats differ per chain** and per till. Phase 0 exists to find this out early.
- **Discount lines** ("הנחה", "מבצע") follow the item they apply to, or come in a block at the
  end. The paid price per item is the goal; when we cannot place a discount, it is kept as a
  receipt-level discount.
- **Store not found:** branch names on receipts do not always match our `store` names. Fall
  back to the chain plus the nearest branch to where the photo was taken, and let the user
  pick.
- **Data delay:** Victory, Carrefour and Hatzi Hinam reach us 1 to 3 days late, so a receipt
  scanned the same day may find no prices for D yet. Match on the latest day we have, and
  re-match once D arrives.

## Phase 0 results (Dec 15 2026, Tesseract)

Run with `backend/scripts/receipts_phase0.py`; the photos stay in the private Drive folder.

| Receipt | Lines read | Right after the database check | Notes |
| --- | --- | --- | --- |
| Super Sapir (Neto Hisachon Bat Yam), Dec 13, one phone photo, curled | 32 items + 2 discounts, all found | **31 of 32 products**, 32 of 34 amounts (checked by hand, line by line) | 8 barcodes were misread and fixed by check digit + database + price. The one miss is in the small, curled print at the bottom. The total was hidden behind the phone's buttons in the screenshot |
| Super Sapir, Nov 29, several photos stitched into one image | 121 items + 28 discounts | 114 matched to a real product (79 with the same shelf price), 7 unmatched | The photos overlap, so sections repeat; not checked line by line. Our Bat Yam prices start Dec 2, so Dec 2 prices stood in |
| Shufersal Deal, 2012 (from a news site), low resolution, folded | 13 items + 5 discounts of 21 lines | Most amounts right, most codes wrong | Too blurry for Tesseract; shows that a sharp photo matters |

What this tells us:

- On a reasonable phone photo, numbers-only Tesseract + check digits + our prices gets about
  **95% of lines right**; the review screen handles the rest.
- **Photo quality decides it:** flat, well-lit, whole receipt in one photo. The app should
  guide the photo (a frame, "hold flat") and warn when it is too blurry.
- **Overlapping photos** of a long receipt need de-duplication (phase 1), or one photo per
  part with the app joining them.
- **Speed:** about 45 to 60 s of CPU per receipt here, 4 min for the long stitched image. Too
  slow for Render's free plan as is (see API).

Still needed: 2 to 3 more receipts (other chains, flat and well lit) to confirm.

## Decisions (Almog, Dec 15 2026)

1. **Reader:** **Tesseract, free, on our own machine; no Gemini** and no other paid or
   card-requiring service (Almog, Dec 15: no risk of unexpected bills). Photos go to no third
   party. (This replaces the first answer, Gemini's free tier.)
2. **Sample receipts:** yes, Almog photographs 10 to 20 receipts from the chains he shops at.
   They contain personal data, so they **never go in this repository** (it is public): they
   live in Almog's private Google Drive folder "SuperFreeTracker receipts" (owner-only), are copied into the phase 0 run's scratch space
   and deleted after.
3. **Digital receipts:** none found in Gmail; SMS or chain-app receipts unknown. Plan for
   **photos**; add a digital source later if one turns up.
4. **Signed-out users:** **signed-in only** in phase 1.
5. **Keep the photo:** **no**, only the parsed lines.

## Sources (checked Dec 14 2026)

- ML Kit text recognition languages: https://developers.google.com/ml-kit/vision/text-recognition/languages
- Cloud Vision pricing: https://cloud.google.com/vision/pricing
- Azure Document Intelligence prebuilt language support: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/language-support/prebuilt?view=doc-intel-4.0.0
- Tesseract for Flutter: https://pub.dev/packages/flutter_tesseract_ocr
