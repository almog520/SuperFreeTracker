#!/usr/bin/env bash
# Pushes the report commit a data job just made, even when another job pushed first.
#
# Several jobs write the same generated files (Daily calls Prices and Promotions, and a manual
# Prices or Stores run can overlap with it), so a plain `git pull --rebase` stops on a conflict
# and the run is marked failed although the data loaded fine. Here, on a conflict:
#   - a JSON file (the geocode cache) keeps the keys of both sides, ours winning on a clash;
#   - any other file (a markdown report) takes this run's version, since it is regenerated anyway.
# A push that loses the race is retried a few times.
set -euo pipefail

branch=$(git rev-parse --abbrev-ref HEAD)

resolve_conflicts() {
  local f
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    if [[ "$f" == *.json ]]; then
      # During a rebase, stage 2 is the upstream side and stage 3 is this run's commit.
      python3 - "$f" <<'EOF'
import json, subprocess, sys
path = sys.argv[1]
def side(stage):
    out = subprocess.run(["git", "show", f":{stage}:{path}"], capture_output=True, text=True)
    return json.loads(out.stdout) if out.returncode == 0 and out.stdout.strip() else {}
merged = {**side(2), **side(3)}
with open(path, "w", encoding="utf-8") as fh:
    fh.write(json.dumps(merged, ensure_ascii=False, indent=0, sort_keys=True))
EOF
    else
      git checkout --theirs -- "$f"
    fi
    git add -- "$f"
  done < <(git diff --name-only --diff-filter=U)
}

for attempt in 1 2 3 4 5; do
  git fetch --quiet origin "$branch"
  if ! git rebase "origin/$branch"; then
    for _ in 1 2 3 4 5; do
      [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ] || break
      resolve_conflicts
      if git diff --cached --quiet; then
        git rebase --skip || true  # nothing left to commit: upstream already has it
      else
        GIT_EDITOR=true git rebase --continue || true
      fi
    done
    if [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ]; then
      git rebase --abort
      echo "Could not resolve the rebase (attempt $attempt), retrying"
      sleep $((attempt * 5))
      continue
    fi
  fi
  if git push origin "HEAD:$branch"; then
    exit 0
  fi
  echo "Push rejected (attempt $attempt), retrying"
  sleep $((attempt * 5))
done
echo "::error::Could not push the report after 5 attempts"
exit 1
