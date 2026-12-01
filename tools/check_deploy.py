#!/usr/bin/env python3
"""Prove that origin/main is what GitHub Pages is serving.

  python3 tools/check_deploy.py                 # check origin/main, re-run a failed deploy once
  python3 tools/check_deploy.py --sha <commit>  # check a specific commit
  python3 tools/check_deploy.py --no-rerun      # report only

Steps, each of which has failed silently before:

  1. Find the `pages` workflow run for the commit and wait for it to finish.
     On 2026-11-23 the deploy-pages step failed after PR #40 merged and nothing
     looked; the site served stale data for three days until the next merge.
  2. If it failed, re-run the failed job once (`gh run rerun --failed`) and wait.
  3. Fetch the live site/data.js and compare its bytes with the committed file.
     A green workflow is not proof the CDN serves the new build.

Exit 0 only when the live bytes match. Needs `gh` authenticated; stdlib only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import subprocess
import sys
import time
import urllib.request

REPO = "pranava0x0/microreactors"
LIVE = "https://pranava0x0.github.io/microreactors/"
FILES = ("data.js", "index.html")  # data.js carries every record; index.html the dateModified
RUN_WAIT_S = 900
LIVE_WAIT_S = 600

log = logging.getLogger("check_deploy")


def sh(*args: str) -> str:
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout.strip()


def pages_run(sha: str) -> dict | None:
    out = sh("gh", "run", "list", "--repo", REPO, "--workflow", "pages", "--commit", sha,
             "--json", "databaseId,status,conclusion,createdAt,attempt", "--limit", "5")
    runs = json.loads(out)
    return max(runs, key=lambda r: r["createdAt"]) if runs else None


def wait_run(sha: str, deadline: float, min_attempt: int = 1) -> dict | None:
    run = None
    while time.time() < deadline:
        run = pages_run(sha)
        if run and run["status"] == "completed" and run.get("attempt", 1) >= min_attempt:
            return run
        log.info("pages run for %s: %s", sha[:7], run["status"] if run else "not started")
        time.sleep(20)
    return run


def live_matches(sha: str, deadline: float) -> bool:
    want = {f: hashlib.sha256(subprocess.run(["git", "show", f"{sha}:site/{f}"], check=True,
                                             capture_output=True).stdout).hexdigest() for f in FILES}
    while True:
        got = {}
        for f in FILES:
            req = urllib.request.Request(f"{LIVE}{f}?v={sha[:12]}-{int(time.time())}",
                                         headers={"Cache-Control": "no-cache"})
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    got[f] = hashlib.sha256(r.read()).hexdigest()
            except OSError as e:
                got[f] = f"error: {e}"
        bad = [f for f in FILES if got[f] != want[f]]
        if not bad:
            log.info("live site matches %s (%s)", sha[:7], ", ".join(FILES))
            return True
        if time.time() > deadline:
            log.error("live site does NOT match %s: %s differ", sha[:7], ", ".join(bad))
            return False
        log.info("live differs on %s; waiting for the CDN", ", ".join(bad))
        time.sleep(30)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sha", help="commit to check (default: origin/main)")
    ap.add_argument("--no-rerun", action="store_true", help="do not re-run a failed deploy")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    if not a.sha:
        sh("git", "fetch", "-q", "origin", "main")
    sha = sh("git", "rev-parse", a.sha or "origin/main")

    run = wait_run(sha, time.time() + RUN_WAIT_S)
    if not run or run["status"] != "completed":
        log.error("DEPLOY UNKNOWN: no completed pages run for %s", sha[:7])
        return 1
    if run["conclusion"] != "success":
        log.error("pages run %s for %s: %s", run["databaseId"], sha[:7], run["conclusion"])
        if a.no_rerun:
            return 1
        sh("gh", "run", "rerun", str(run["databaseId"]), "--repo", REPO, "--failed")
        log.info("re-running failed job of run %s", run["databaseId"])
        run = wait_run(sha, time.time() + RUN_WAIT_S, min_attempt=run.get("attempt", 1) + 1)
        if not run or run.get("conclusion") != "success":
            log.error("DEPLOY FAILED after one re-run: %s", run)
            return 1
    log.info("pages run %s for %s: success", run["databaseId"], sha[:7])
    return 0 if live_matches(sha, time.time() + LIVE_WAIT_S) else 1


if __name__ == "__main__":
    sys.exit(main())
