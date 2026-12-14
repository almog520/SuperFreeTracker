# SuperFreeTracker app (Android, Flutter)

## Install it on your phone

First time: on the phone, open
https://github.com/almog520/SuperFreeTracker/releases/latest/download/superfreetracker.apk
and open the downloaded file. Android asks once to allow installs from the browser; allow it.

After that the app updates itself. Every change merged to `main` builds a new APK and publishes
it on the repository's **Releases** page. When the app starts and a newer build is there, a
bar saying "A new version of the app is ready" appears above the tabs: tap **Update**, then **Update**
in Android's window (the first time, Android asks to allow installs from SuperFreeTracker).
Settings → About shows the version and has **Check for updates**.

Updates install over the old app (keeping your list) only because every published APK is
signed with the same key; see "Release key" below. Builds from pull requests or without the
key are not published and never check for updates.

The APK uses the live price service on Render (https://superfreetracker-api.onrender.com).
The free host sleeps when idle, so the first screen after a quiet hour can take up to a minute.
To build the sample-data version instead, set the repository **variable** `API_URL` to `demo`
(Settings → Secrets and variables → Actions → Variables) and run App CI again.

## Sign-in

Settings → Account → **Sign in with Google or email**. The phone's browser opens our login page
(`/auth/login` on the API), which signs in with Google, or with email and password (new accounts confirm a code sent
by email), through Neon Auth and returns to the app.
Once signed in, the list, clubs, language, theme and radius are saved to the account and come
back on another phone. The location never leaves the phone. Signing out keeps everything on
the phone.

How it works: OAuth 2 with PKCE (`flutter_appauth`). Tokens are issued for the API (the
`resource` parameter), last an hour, and are renewed with a refresh token kept in the phone's
encrypted storage. Code: `lib/data/sign_in.dart`, `lib/data/account_api.dart`,
`lib/state/account.dart`.

## Release key

APKs are signed with one fixed key, so a new APK installs over the old one and keeps your list.
The key lives only in two repository secrets: `ANDROID_KEYSTORE_BASE64` and
`ANDROID_KEYSTORE_PASSWORD`. Without them, CI signs with a throwaway key and says so in a warning.
Without the key nothing is published, so the app gets no updates.
Keep a private backup of the key: if it is lost, the app can only be uninstalled and reinstalled.

## How the code is laid out

| Folder | What is in it |
|---|---|
| `lib/design/` | The design system: colours, spacing, theme (light/dark), buttons, cards, price and verdict widgets. Screens use only these. |
| `lib/l10n/` | Every text in Hebrew (`app_he.arb`) and English (`app_en.arb`). |
| `lib/data/` | Models, the API client, sign-in, and `DemoPriceApi` (sample data for demo mode and tests). |
| `lib/state/` | Settings and the shopping list (saved on the phone), and the account that syncs them. |
| `lib/screens/` | Onboarding, list, compare, scan, product, deals, settings. |
| `test/` | Widget tests that drive whole screens on sample data. |

## Run the checks

```
flutter analyze
flutter test
```
