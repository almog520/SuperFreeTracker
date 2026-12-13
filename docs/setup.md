# Setup guide

Everything in this project runs in the cloud (GitHub Actions), so you only need a browser.
This page lists each one-time step, in order.

## 1. GitHub repository secrets

A *secret* is a value GitHub keeps encrypted and passes to workflows as an environment
variable. Nobody can read it back, not even you, and it never appears in the code or logs.

To add one: open the repository on github.com, then **Settings → Secrets and variables →
Actions → New repository secret**. Type the name exactly as below, paste the value, save.

| Secret name | Needed from | Where to get it |
| --- | --- | --- |
| `KAGGLE_USERNAME` | milestone 2 | kaggle.com → your profile picture → Settings → API → **Create New Token**. This downloads `kaggle.json`; open it, copy the `username` value. |
| `KAGGLE_KEY` | milestone 2 | the `key` value from the same `kaggle.json`. Delete the file afterwards. |
| `DATABASE_URL` | milestone 4 | Neon console → your project → **Connect** → copy the connection string (pooled, with `sslmode=require`). |

Kaggle and Neon's free tier cost nothing. Never paste these values into a chat, an issue or
a file in the repository.

## 2. Check the database connection

After adding `DATABASE_URL`: **Actions → Check Neon connection → Run workflow**. A green run
prints the Postgres version and database size.

## 3. Install the app on your phone (from milestone 11)

The workflow `Build APK` will produce an `.apk` file you download from the run page
(Actions → the run → Artifacts). On the phone: open the file, allow "install unknown apps"
for your browser or Files app when asked, and install. Details come with milestone 11.
