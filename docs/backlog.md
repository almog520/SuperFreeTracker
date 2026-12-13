# Backlog

Work queued after version 1, in addition to phases 2 to 4 of the plan. The build order
(milestones 1 to 15) is unchanged.

## Same-day prices for the geo-blocked chains (option)

**Why:** Victory, Carrefour / Yeinot Bitan and Hatzi Hinam block downloads from outside Israel.
GitHub's runners are in the US, so the daily job reads these chains from the Kaggle dataset,
which is 1 to 2 days behind and skips some days (see [backfill.md](backfill.md)).

**What:** run their daily download on the owner's own computer in Israel, registered as a
GitHub Actions **self-hosted runner** with the label `israel`.

- A separate workflow job for the three chains runs on `[self-hosted, israel]`, downloads
  directly with `israeli-prices`, and feeds the same merge as the other chains.
- **Fallback:** if the runner is offline (computer off or asleep), the job times out and the
  pipeline uses Kaggle for that day, so no day is lost.
- **Security:** the runner job triggers only on `schedule` and `workflow_dispatch`, never on
  `pull_request`, so code from outside (for example a fork's pull request on a public repo)
  can never run on the computer. The runner gets no secrets beyond what the job needs.
- **Setup for the owner:** install the runner app once (GitHub: Settings → Actions → Runners →
  New self-hosted runner, a few copy-paste commands), and leave the computer on at the daily
  run time, or set the runner to start with Windows.
- **Done when:** on a day the computer is on, the three chains show today's date in the app;
  on a day it is off, they show Kaggle's date and nothing fails.
- **Cost:** free.
