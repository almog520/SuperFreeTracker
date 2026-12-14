# SuperFreeTracker app (Android, Flutter)

## Install it on your phone

1. Open the repository on GitHub, then **Actions → App CI**, and pick the latest green run.
2. Under **Artifacts**, download `superfreetracker-apk` and unzip it on the phone.
3. Open `app-release.apk`. Android asks to allow installs from this source once; allow it.

Until the price service is hosted, the app runs on **sample data** and shows a banner saying so.
When it is hosted, add its address as the repository **variable** `API_URL`
(Settings → Secrets and variables → Actions → Variables) and run App CI again.

## Release key

APKs are signed with one fixed key, so a new APK installs over the old one and keeps your list.
The key lives only in two repository secrets: `ANDROID_KEYSTORE_BASE64` and
`ANDROID_KEYSTORE_PASSWORD`. Without them, CI signs with a throwaway key and says so in a warning.
Keep a private backup of the key: if it is lost, the app can only be uninstalled and reinstalled.

## How the code is laid out

| Folder | What is in it |
|---|---|
| `lib/design/` | The design system: colours, spacing, theme (light/dark), buttons, cards, price and verdict widgets. Screens use only these. |
| `lib/l10n/` | Every text in Hebrew (`app_he.arb`) and English (`app_en.arb`). |
| `lib/data/` | Models, the API client, and `DemoPriceApi` (sample data for demo mode and tests). |
| `lib/state/` | Settings and the shopping list, saved on the phone. |
| `lib/screens/` | Onboarding, list, compare, scan, product, deals, settings. |
| `test/` | Widget tests that drive whole screens on sample data. |

## Run the checks

```
flutter analyze
flutter test
```
