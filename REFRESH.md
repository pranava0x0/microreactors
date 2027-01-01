# REFRESH.md: data-refresh playbook

The daily refresh (scheduled task `microreactors-daily-refresh`, 16:00 local, on this Mac) follows
this file. A human running a refresh by hand follows it too.

## Cadence and the rolling PR

- **One open refresh PR at a time**, branch `refresh/<start-date>`, title `Refresh <start-date>: ...`,
  label-free. Find it with `gh pr list --state open --search "head:refresh/" --json number,headRefName,createdAt`.
- **Each daily run commits onto that branch.** No open refresh PR -> create the branch from an
  up-to-date `main` and open one.
- **Merge when the PR is 3 days old or older** (createdAt), after the review gate below passes.
  A run that merges starts no new PR; the next day's run opens one.
- **A merge is not done until the site serves it.** After every merge, `python3 tools/check_deploy.py`
  waits for the `pages` run on the merge commit, re-runs a failed deploy once, and compares the live
  `data.js` and `index.html` with the committed bytes. Exit 0 or the run is not finished.
- Every run validates shipped data as well as adding new data (the `checks` agents and the gates).

## One run, step by step

```bash
cd ../microreactors
git fetch origin && git checkout <refresh branch> && git pull --ff-only   # or: git checkout main && git pull && git checkout -b refresh/$(date +%F)
D=$(date +%F)
python3 tools/refresh_init.py --date $D                    # pass dir, CONTRACT.md, prompts/, skip/
python3 tools/news_watch.py --json data/research/$D-refresh/skip/candidates.json   # RSS + SEC leads for the news agent
```

1. **Research agents: Haiku only, at most 4 running at once.** One agent per file in
   `data/research/$D-refresh/prompts/` (news, politics, deals, vendors, applications, costs, ideas).
   Prompt each with: "Read `<repo>/data/research/$D-refresh/prompts/<name>.md` and carry out that
   task exactly." Launch 4, then the other 3 as slots free. A daily run may skip agents whose
   tab rarely moves (costs, ideas, applications) on alternate days.
2. **Repair and verify quotes** (needs the venv, see below):
   ```bash
   V=~/.venvs/microreactors/bin/python
   $V tools/repair_pass_quotes.py data/research/$D-refresh
   $V tools/verify_pass_quotes.py data/research/$D-refresh      # FABRICATED / SLOPPY must be 0
   $V tools/check_pass_numbers.py data/research/$D-refresh      # UNSUPPORTED: fix the prose or drop the record
   python3 tools/research_pass.py validate data/research/$D-refresh
   ```
3. **Integrate:** `python3 tools/refresh_integrate.py data/research/$D-refresh --apply`, then
   `python3 tools/merge_news.py data/research/news`. Re-running on the same pass is safe
   (applied corrections and shipped ids are skipped). To ship a Type S application, set its
   `group` to a `data/segments.json` `_meta.groups` id (add a group there if none fits). Read `REPORT.md`; for every "needs a human"
   line, make the edit by hand only if the fetched source plainly supports it, else leave it.
4. **Read every new news item and correction against its source before committing.** Haiku
   paraphrases: check each number and date in the prose is on the cited page (the quote gate
   checks quotes, not prose). Drop what you cannot confirm.
5. **Cache new sources:** `python3 tools/fetch_source.py <every new url>` (extends the quote gate).
6. **Build and test:**
   ```bash
   python3 tools/build_gaps.py && python3 tools/build_data.py && python3 tools/build_meta.py
   $V tools/verify_quotes.py --cache            # MISMATCH must be 0
   $V -m unittest discover -s tests             # must pass; print the exit code, never tail -1
   $V tools/uat_paths.py                        # phone interaction cost; compare with the last run
   ```
7. **Commit** to the refresh branch (`Refresh <D>: <n> news, <n> corrections`), push, and append a
   section for the day to the PR body.
8. **Merge gate** (PR >= 3 days old): run `/code-review` on the PR diff in the main session,
   fix real findings, re-run step 6, confirm `gh pr checks <n>` is green, then
   `gh pr merge <n> --squash --delete-branch && git checkout main && git pull --ff-only`. Never merge red.
9. **Verify the deploy:** `python3 tools/check_deploy.py` (must exit 0). If it still fails after its one
   re-run, say so at the top of the run's summary and in `docs/agent-runs.md`; the next run re-checks
   with the same command before doing anything else.
10. **Branch hygiene after a merge:** `git branch -d` local `refresh/*` branches already merged into
   main, and `git fetch --prune`. Never delete a branch that is not merged.

## Setup this needs

- Venv at `~/.venvs/microreactors` with `PyMuPDF==1.24.14 pypdf==5.1.0 playwright==1.48.0`
  (system python is stdlib-only; e2e layout tests and the PDF quote gate need it).
- `gh` authenticated as the repo owner. Repo-local git identity `pranava0x0
  <2497510+pranava0x0@users.noreply.github.com>`. No AI attribution in commits or PRs.

## Learned

- **2026-10-18: web search alone misses the news.** Four Haiku agents searching blind found 1 news
  item between them; `tools/news_watch.py` found 14 candidates from RSS + SEC in one run. Always run
  the watcher first and hand the news agent `skip/candidates.json`.
- **2026-10-08: Haiku finds leads well and quotes badly.** WebFetch returns a summary, so a
  "fetched" quote is often a paraphrase. `repair_pass_quotes.py` + `verify_pass_quotes.py` decide
  what ships, never the agent's own status flag.
- **`unverifiable` checks are wasted tokens.** The contract now forbids them; a check ships only
  with a fetched page behind it.
- **2026-10-21: X (x.com) is the best discovery layer for the last 72 hours.** Searched in the
  user's logged-in Chrome (Latest tab, `since:` operator), it surfaced 15 leads in four queries,
  including a Navy selection and a NANO supplier deal posted that morning, which the RSS watcher,
  Reddit and four Haiku web-search agents all missed (search indexes lag 1-2 days). Queries and
  noise patterns: `data/research/news/x-leads-2026-10-21.md`. Hand the leads to Haiku
  agents, but expect them to fail on anything under ~2 days old; the main session sources those
  in the browser. Discovery only: cite the primary page, never a post.
- **2026-10-21: a page that blocks scripts can still be cached.** radiantnuclear.com and inl.gov
  (403 to curl) and newsfilecorp.com (HTTP 202 with an empty body) all render in headless
  Playwright from the venv; index the rendered HTML with `fetch_source.py URL --from-file
  page.html --force` and the offline quote gate checks it. neimagazine.com and energynews.pro
  403 even to Playwright: verify those in the browser pane (`document.body.innerText`). An empty
  body is now FETCH FAILED / UNREACHABLE in both tools, not a page the quote is missing from.
- **2026-10-21: two refreshes in one checkout collide.** The scheduled routine ran while a manual
  refresh was mid-pass, committed its working tree and opened the PR, dropping an item the manual
  run had verified. Before a manual run, check `gh pr list --search head:refresh/` and the
  sessions list; a routine that finds an uncommitted pass dir it did not create should stop.
  `refresh_integrate.py` re-runs now append to `refresh-<date>.json` instead of overwriting it.
- **2026-10-27: SEC EDGAR full-text search 403s the GitHub noreply address.** `news_watch.py` sends
  `2497510+pranava0x0@users.noreply.github.com` and efts.sec.gov answers 403 (a generic
  `@example.org` contact gets 200, so it is the domain, not the tool). The SEC leg is dark until
  the contact is read from `SEC_CONTACT_EMAIL` (open PR #29) and that variable is set to a real
  mailbox. The watcher reports it as `unreachable SEC EDGAR: HTTPError`, not as zero filings.
- **2026-10-27: the agent hook caps this project at 2 concurrent agents**
  (`.claude/agent-cap`), not the 4 this playbook assumed. Seven Haiku lanes plus a prospects
  lane ran as 2-wide waves in ~20 minutes. Order the waves by what the run is for: this run
  put news and deals first, applications and politics second.
- **2026-10-27: main-session web search first, then agents.** Eight searches in the main
  session (one `extended`) found the week's leads in ~2 minutes and went to every agent as
  `skip/web-leads.md`. Agents still could not open 403 press releases (BWXT, GlobeNewswire);
  the adjudicator (Sonnet) retried alternate copies.
- **2026-10-27: measure phone navigation cost each refresh.** `tools/uat_paths.py` (venv)
  prints taps, swipes and screens for 14 key questions. Baseline after this run at 375x812:
  mean 1.65, 0 swipes (re-measured 1.69 on 2026-10-31 after a tool fix, below). A new tab, sub-tab or Home block that raises the mean is a regression
  to justify in the PR.
- **2026-10-28: `refresh_integrate.py` drops `unsupported` verdicts without a report line.** Only
  `outdated`/`wrong` are applied and only `confirmed` is counted, so an `unsupported` check vanishes from
  REPORT.md. Read every check in the pass files, not just the report. Haiku also judges "unsupported"
  after opening one of a row's sources: open them all before acting on it.
- **2026-10-28: a check that a row is "outdated" must quote the whole shipped sentence.** The costs
  agent flagged a 2023 base rate as stale; the same sentence already gave the 2026 rate. Before applying
  an `outdated` check, grep the shipped field for the corrected figure.
- **2026-10-28: the agent-cap hook allows 2 concurrent agents here.** Seven agents run as four pairs
  (~25 min wall clock). Start quote repair on finished files while the last pairs run.
- **2026-10-29: two different dates for one filing are not a contradiction.** The vendors agent marked
  "NRC notice filed 2025-02-17" wrong because Westinghouse says the letter was submitted 2025-02-28.
  Both are true: one is the letter's date, the other is the submission date. Before applying a
  date correction, check whether the two dates name different events, and write both if they do.
  The deals agent also re-checked `canada-src` for a second day running. A shipped row that passed a
  check in the last week is wasted tokens; the skip list should carry recently checked ids.
- **2026-10-30: integrate splices a correction into the claim's sentence, and has no "rejected" verdict.**
  A costs check's claim was the first clause of a longer sentence; `--apply` would have left
  "...is proposed.: its per-utility appendix..." in the shipped note. Read each correction against the
  surrounding text before `--apply`. To overrule an agent check, set `verdict: confirmed`, keep the
  agent's call in `agent_verdict`, and write why in `review`; the validator rejects any other verdict.
  Two of seven checks were overruled this run, both because the agent read one source or one clause.
- **2026-10-31: `uat_paths.py` charged free scroll to every journey after the first.** Re-navigating to
  the same `#home` URL is a same-document hash change, and the anchor jump counted as travel already
  done (phone lead story 1.27 screens instead of 1.94). Journeys now start from `about:blank`; the
  corrected phone baseline is **1.69**. Compare against that number, not 1.65.
- **2026-10-31: a refresh in a git worktree needs two fixes before agents launch.** `refresh_init.py`
  writes prompts naming the main checkout, so agents would write there: `sed` the pass dir's prompts
  and CONTRACT.md to the worktree path. `data/cache/` is gitignored and empty in a fresh worktree, so
  the quote gate checks nothing: symlink it to the main checkout's cache (and add `data/cache` to
  `.git/info/exclude`, since the gitignore's `data/cache/` does not match a symlink).
- **2026-10-31: radiantnuclear.com now times out headless Playwright too** (the 10-21 note no longer
  holds). Read it in the browser pane, write the paragraphs you cite to an HTML file, and index that
  with `fetch_source.py URL --from-file`. A quiet week: four Haiku lanes found one item between them
  (Centrus); the main session's own searches found the week's only microreactor event (Radiant's DSA).
- **2026-11-01: `verify_pass_quotes.py` labels a check's punctuation slip FABRICATED.** A check record
  has no `name`/`speaker`, so any span not found verbatim falls to FABRICATED ("subject: (none)"),
  never SLOPPY. The Valar KUNC quote was real; Haiku had swapped the page's trailing comma for a
  period. When a check is FABRICATED with no subject, grep the page for the span before dropping it.
- **2026-11-01: a weekend with an empty watcher is a confirmations-only day.** The watcher found 2
  SMR leads, web search nothing after 10-30, and four agents spent ~620K tokens on 5 confirmations.
- **2026-11-02: a wire-service paraphrase does not outrank the agency's own verb.** The applications agent
  marked all five Janus sites `awarded` on AP ("has awarded") and Reuters ("is awarding"); the Army's own
  2026-08-26 release says it "down-selected potential industry awardees for negotiation". Status fields
  follow the primary document's verb; overrule secondary-press upgrades. A milestone dated as a past
  quarter with `status: target` is a free stale-row finder: grep for it each refresh.
- **2026-11-03: `merge_news.py` regenerates `data/news.json`, so a hand correction to a news item goes in
  `data/research/news/<file>.json`** (1-space indent; match it or the diff is pure re-encoding). An edit
  made to `data/news.json` directly is silently overwritten by the next merge.
- **2026-11-03: read the agents' `_meta.absences`, not just their records.** The vendors agent noted that
  NEI reported Westinghouse giving up its 2027 DOME slot, then filed nothing because the report predated the
  window. The shipped eVinci row still implied the slot was held, a month after the 2026-11-02 run re-checked
  that very field. An out-of-window fact that contradicts a shipped row is a correction, not an absence.
- **2026-11-03: the e2e tests error (not skip) when Playwright's browser is missing from
  `~/Library/Caches/ms-playwright`.** Fix with `~/.venvs/microreactors/bin/python -m playwright install chromium`
  (build 1140 for playwright 1.48.0); it is an environment failure, not a data one.
- **2026-11-04: one vendor name can cover two machines, and one core two electrical ratings.** POWER calls both
  Aalo's zero-power Critical Test Reactor and its 30 MWth / 10 MWe demonstration plant "Aalo-X"; the vendors agent
  read the 10 MWe onto the test reactor. BWXT's 75 MWt BANR is 20 MWe for Janus and 22 MWe for Belledune, and the
  agent marked the Janus row stale on the Belledune figure. Before applying an output correction, check which
  machine and which configuration the shipped row describes.
- **2026-11-04: an agent's "absent from the skip list" is a grep, not a finding.** The politics agent reported the
  NRC 2026-10-22 authorization-data rule as missing; `grep -n "2026-10-22" data/news.json` found it in seconds.
  Grep `data/news.json` for the date or headline before treating any reported gap as real.
- **2026-11-04: a superscript ordinal splits a quote span.** steadyenergy.com marks up "12th February" as
  `12<sup>th</sup>`, so every extractor reads "12 th" and a verbatim span across it is FABRICATED. Stop the span
  before the ordinal, as with the "%o" and "$1" joints.
- **2026-11-05: an agent's "binding: true is unsupported" must be read against the file's own `_meta.binding_note`.** The deals
  agent flagged all three ANPI rows and Eielson as wrong because no signed contract exists; `data/opportunities.json`
  defines binding=true to include "selection with a named site". All four were overruled. Also, "confirmed" can still hide
  a stale status: the politics agent confirmed SB 978's text but its own evidence said the bill was held in committee on
  2026-05-14. Read confirmed checks' evidence for status words ("held", "withdrawn", "paused"), not only the verdict.
- **2026-11-07: a `snippet-only` source is an unchecked claim, and an `unsupported` check on one is usually right.** The policy row "What
  states actually did in 2025" rested on one snippet-only Neutron Bytes link whose page mentions neither Puerto Rico nor TerraPower, and
  its "every state plus Puerto Rico" was wrong (INL GAIN: 48 of 50 states). Grep `"status": "snippet-only"` on a row an agent calls
  unsupported and treat the row as uncited until a fetched page backs it.
- **2026-11-08: sec.gov blocks the repo's fetch User-Agent, but `curl -A "<name> <contact>@example.org"` gets 200.** Two Centrus filings
  (8-K exhibit, 10-Q) were UNREACHABLE in `verify_pass_quotes.py`; curl with a generic contact UA fetched both and
  `fetch_source.py URL --from-file` cached them for the offline gate. Same root cause as the 10-27 EDGAR note. Also, a status
  word like "Live program" can overstate a funded-but-unopened program: the agent's `unsupported` became an `outdated`
  correction once the source said "has not released an application schedule".

- **2026-11-09: a row fixed yesterday gets re-flagged today.** The politics agent called the NRC fee clause
  outdated a day after the 11-08 run settled it, on the same misreading (the $148 is the FY2025 history; $154 is
  already in the parenthetical). Until the skip list carries recently checked ids (10-29 note), grep the previous
  pass dirs for a check's `target` before acting on it. Also: nrc.gov pages that 403 `fetch_source.py` render in
  headless Playwright from the venv (HTTP 200); cache them with `--from-file`.

- **2026-11-10: three of four non-confirm checks were clause-only misreads, and the fee row was re-flagged a third day.** Costs
  flagged "19.35 cents/kWh" outdated in a sentence that continues "was 20.38 cents/kWh in 2026"; applications called NASA's
  Q1 FY2030 date unsupported after reading the row's second source, not its first. Before acting on any outdated/unsupported
  check: read the whole shipped sentence and every source on the row. The `licensing` fee check has now been overruled on
  11-08, 11-09 and 11-10: the skip list needs a "recently checked" column (10-29 note) more than any prompt tweak.

- **2026-11-11: a hand-written `skip/recently-checked.md` stopped the re-checks.** Listing the ids checked 11-04..11-10 (with the fee
  clause's settled reading) and appending one line to each prompt kept every agent off them; the licensing fee clause was not
  re-flagged for the first time in four days. Until `refresh_init.py` generates it, build it from the previous week's pass dirs'
  `checks[].target`. Also: the deals agent called DOME "Operating" wrong because Radiant's reactor is unfueled; the row is the
  test bed, which WNN reports open for business, so a status check must first ask which object the row names (same family as the 11-04 Aalo-X note).

- **2026-11-12: an "outdated" check that cites a newer report than the row's own source is an editorial call, not a correction.** The costs
  agent marked four capex/LCOE rows outdated against INL/RPT-25-87273 while each row quotes INL/RPT-24-80433 verbatim; `--apply` would
  have put 2025 numbers under 2024 quotes. Overrule and flag the switch for a human. Same day, MARVEL "dry criticality in December" was
  called a contradiction of "operational by late 2027": different events (the 11-04/11-11 object family again). And arxiv.org abstracts
  write `\$48.21` (MathJax escape), so a verbatim `$48.21` span reads FABRICATED: grep the page before dropping it.

- **2026-11-13: once `recently-checked.md` covers every row a prompt names, that agent's check step has nothing to do.** The deals
  prompt's step (1) lists Janus, ANPI, the DOE pilot, Equinix-Radiant, Oklo-Switch, NANO, Last Energy and Canada, and every one was on
  the list; the agent flagged the conflict and checked an unlisted row (Romania) instead, which found a real correction. Point the
  check step at "rows not on the list" rather than at named rows. Also, the politics agent filed two NRC construction permits for
  300 MW BWRX-300s as dockets; `data/dockets.json` is utility plans, dockets and state laws, so NRC licensing actions belong in news
  (if in band) or nowhere.

- **2026-11-14: a cached source can be a nav-and-footer shell, so the offline gate passes a quote it never saw.** The ERCOT pathway's
  Beatty & Wozniak cache file was 4,206 characters of menus and office addresses; the live page never mentions SB 6 or 75 MW. The
  politics agent caught it, and the row now cites the Legislature's SB 6 bill analysis (cached, verbatim). Before trusting a cached copy,
  check its text length. A Saturday even-day run cost ~1.03M agent tokens for one application: on a weekend, skip costs and ideas even on even days.

- **2026-11-15: a 7-day recently-checked list leaves the deals and vendors agents almost nothing to check.** It covered 14 of 16
  opportunity rows and 6 of 8 vendors; deals and vendors spent ~290K tokens for 0 records. On a quiet weekend day, run news and
  politics only, or shorten the list's window to 4 days so every row comes back into rotation within the week.

- **2026-11-16: a 4-day recently-checked window brings settled misreads back.** The PCE "19.35 is outdated" clause (overruled 11-10)
  was re-flagged the day it fell off the list, and Aalo-X's 30 MWth / 10 MWe (settled 11-04) came back "wrong" from an older article.
  4 of 9 checks were overruled, every one because the agent read one source or one clause. Keep the 4-day window for rotation, but
  carry a permanent "settled readings" block (fee clause, PCE 19.35 -> 20.38, Aalo-X CTR vs demo plant, Equinix deposits) in every
  recently-checked.md. Also: the register lint rejects a colon in an application `name` ("X and Y: what it is"); rename before building.

- **2026-11-17: the week's only new item sat in an agent's absences, dismissed as "one day before the window".** The vendors agent
  found Carbon County's 11-12 permit for Valar and filed nothing because it predated 11-13, though the prompt allows a 60-day gap
  window. Read every agent's `_meta.absences` for dated in-band events (same family as the 11-03 note), and grep `data/news.json`
  before treating them as gaps. Also add the 11-05 `binding_note` reading of ANPI/Eielson to the settled-readings block: the deals
  agent re-raised it today.

- **2026-11-18: a secondary column is a pointer to a primary release, not a source.** The deals agent's absences named a SovAI / BAM
  Energy MOU found only on an opinion column (briefglance); one `extended` search found the Business Wire text syndicated on
  financialcontent.com, which curl fetches cleanly. The second absence-sourced item in two days: keep reading absences. Also, the
  applications agent marked Eielson "outdated" because a report said the Air Force "selected a microreactor" without naming the
  vendor; an unnamed vendor does not contradict a named one, so a correction that replaces a specific fact with a vaguer one is an overrule.

- **2026-11-19: a syndication URL that serves a market-data shell sinks every agent at once.** The financialcontent.com copy of
  Radiant's release (clean on 11-18 for SovAI) returned a Motley Fool ticker page today, and all three agents that tried it filed
  nothing. The primary radiantnuclear.com page read in the browser pane (`[...document.querySelectorAll('p,h1,h2,h3')]` after a 3s
  wait; `get_page_text` returns only the nav). When a web lead is a company release, put the company's own news URL in
  `skip/web-leads.md`, not the wire copy. Four odd-day agents cost ~620K tokens for 0 shipped records.

- **2026-11-20: a PDF that 403s curl and Playwright can still be read through the browser pane's own origin.** NYSERDA's
  Nuclear Microreactor Technologies Study 403'd WebFetch, curl and headless Playwright (even after loading the parent page),
  but `fetch()` run in the pane on nyserda.ny.gov returned the 768 KB PDF, and pdf.js imported from cdnjs extracted it in-page.
  Write the cited paragraphs to HTML and cache with `fetch_source.py URL --from-file`. Also: two settled readings came back
  (Janus "awarded" from 11-02; Romania's FID as non-binding against `_meta.binding_note`). Both are now in the settled-readings block.

- **2026-11-22: an `unsupported` or `wrong` check is often a citation gap on a true claim.** Malmstrom's "5 MWe on sites as small as
  two acres" is Westinghouse's own claim (on DOE-NE's eVinci page, already cached) but neither of the row's sources carried it; the
  Illinois Tier 4 line was near-right with no Illinois source at all. Before dropping or rewording, grep `data/cache` for the claimed
  phrase: if a cached primary page has it, add that page to the row's sources and overrule. Also, the politics agent re-checked
  `licensing` although it was on the recently-checked list: name the skipped ids inside the check step itself, not only at the end.

- **2026-11-23: a source older than the row's own source cannot make the row wrong.** The vendors agent called Aalo-X's
  "construction and licensing in 2027" wrong on Aalo's February 2026 plan; the row cites POWER from July 2026, which says
  exactly that. Before applying any `wrong`/`outdated` check, compare the publication date of the agent's source with the
  row's: an older page is a superseded plan, not a correction. Same day, the deals agent called Texas "rule adopted"
  unsupported because the lede says "unveiled"; the page's own summary says "adopted rules". Both overruled; an odd-day run
  with no post-window news costs ~670K tokens for one gap-fill item.

- **2026-11-24: a web-search summary's "effective date" can be off by a step, and a lead headline can name the wrong company.** The
  summary said NRC "interim guidance" took effect 11-23; the Federal Register API (`/api/v1/documents/<doc>.json`) shows it is the
  DOE/DoW prior-authorization final rule, published 10-26, effective 11-25, and shipped 10-22. The WNN "TRISO fuel facilities" lead
  that the main session took for Radiant's R-50 FONSI was Standard Nuclear's DSAs. Check a lead against the FR API or the article text
  before writing it into `web-leads.md` as a fact. Also, `verify_pass_quotes.py` marks a news quote FABRICATED when the span starts
  at the verb ("has submitted ..."); prefixing the subject ("Standard Nuclear has submitted ...") clears it.

- **2026-11-25: query the Federal Register API for named leads before handing them to agents.** Yesterday's pass left the Radiant
  R-50 FONSI as an absence ("no Federal Register notice found"); `federalregister.gov/api/v1/documents.json?conditions[term]=Radiant+Industries`
  returned it (doc 2026-23754, published 11-23) in one call, with a plain-text `full_text/text/...txt` URL that `fetch_source.py`
  caches cleanly. Same day, an agent's `unsupported` on an enacted-bill row was right but for the wrong reason: read the enrolled
  bill text (capitol.texas.gov `billtext/html/*F.htm` curls fine) before deciding, and cite it on the row.

- **2026-11-26: on a holiday week the applications lane is the only one that pays, because it checks stale milestones, not new events.**
  All seven lanes cost ~1.08M tokens; news, deals, vendors, costs and ideas produced 0 shipped records, while applications found three
  segment rows frozen at an earlier milestone (UIUC KRONOS docketing, Last Energy's DSA approval, both already in the news tab). A row
  whose `timeline` names a step the news tab has since overtaken is the cheapest correction there is: grep news.json for the row's
  vendor before each run. Also, inl.gov now serves a bot-verification page to headless Playwright (supersedes the 10-21 note), and a
  merged-twice source on `policy/licensing` passed every gate until `NoDuplicateSources` was added to `tests/test_data.py`.

- **2026-11-30: a GlobeNewswire release that 403s agents, curl and headless Playwright reads in the browser pane.** NANO's FY2026
  results (the day's most concrete item: KRONOS permit decision and UIUC construction start both targeted for 2H CY2027) were an
  absence in three agents. `document.body.innerText` in the pane returned the full release after a 3s wait; write the cited
  paragraphs to HTML and cache with `fetch_source.py URL --from-file --force`. Same-day company releases on globenewswire.com are
  main-session work. Also: after a run gap (no runs 11-27..11-29), widen recently-checked.md to the last runs that exist rather
  than the calendar window, or it comes out nearly empty.

- **2026-12-01: a failed Pages deploy went unnoticed for three days.** PR #40 merged on 11-23 and the `pages`
  run failed in `deploy-pages`; the routine checked CI before the merge but never the deploy after it, so the site
  served pre-11-20 data until #41 merged on 11-26. `tools/check_deploy.py` now closes the loop (step 9), and the
  merge age moved from 2 days to 3.

- **2026-12-01: an odd-day Monday after a heavy 11-30 run had nothing left to find.** The watcher's two candidates were
  out of band and three main-session searches found no event after 11-30; four lanes cost ~608K tokens for two
  confirmations. When the watcher and the main-session searches both come back empty, run news and politics only
  (deals and vendors re-confirm rows on a 4-day rotation that one skipped day does not hurt). Also: a search result's
  "NRC proposes microreactor framework" URL was the April Part 57 release; open the page date before treating any
  regulator headline as new.

- **2026-12-02: an agent will re-file a shipped docket under its own id.** The politics agent filed NJ S4849 with the
  exact id already in `data/dockets.json`; `check_pass_numbers.py` flagged its companion-bill number, and integrate would
  have skipped the id anyway. Grep each new record's id in `data/` before reviewing its prose. Also, a news item that says
  its own subject "cannot yet be read against the 1-20 MW band" (Bluecore BC-15, 45 MWt) is out of band: drop it.

- **2026-12-03: a policy newsletter names a bill; the legislature's own text URL is guessable.** The politics agent cited NJ S4878 to a
  Quorum digest only. The shipped S4849 row's URL pattern (`pub.njleg.gov/Bills/2026/S5000/<n>_I1.HTM`) fetched S4878's introduced
  text by curl on the first try, and its wording (amends the Power NJ Act, P.L.2026, c.42) was sharper than the digest's. For any
  state bill a digest names, try the pattern a shipped row already uses before accepting a secondary source.

- **2026-12-04: a hand-typed count in a `_meta.what_this_is` intro rots while every gate stays green.** The Dockets intro still said
  "16 ... 1 of them names a reactor of 1-20 MW" two months and six added rows later (22 rows, 4 micro); the merge-gate review
  caught it, no test did. After integrate adds a docket, segment or region, re-count the intro's numbers by `size_class`/`type`.
  Same day: the even-day Friday run cost ~1.01M agent tokens for one correction (applications again, per the 11-26 note), and
  the day's only news was a same-day Business Wire release that the main session read by curl from financialcontent.com.

- **2026-12-05: two bills in one digest read as one bill with two dates.** The politics agent reported S4849's introduction date as
  conflicting (10-19 tracker vs 11-23 Quorum); the Quorum digest covers S4878, a separate NJ micro-reactor bill introduced 11-23
  and already shipped. Before acting on a date conflict, check that both sources name the same bill number. Also: a quiet
  Saturday with news and politics only cost ~301K tokens for 0 records, half the 12-01 four-lane cost.

- **2026-12-06: the even-day applications lane does not pay when its rows were just swept.** It paid on 11-26 and 12-04 by finding
  segment rows the news tab had overtaken; two days after the 12-04 sweep, with no news shipped since, there was nothing for it to
  overtake (171K tokens, 0 records). Run applications on an even day only if news shipped since the last applications run.
  Also: a news agent will still file an out-of-band item if its own prose concedes the band question ("no published power rating
  to check against the 1-20 MW range"); grep each new item's why_it_matters for that concession and drop it.

- **2026-12-07: an agent will turn a relative date into an absolute one that contradicts the row it corrects.** WNN quoted Radiant's
  CNO saying fuel loading began "as of last Thursday"; the vendors agent wrote 2026-12-03, though the page never dates the Investor
  Day and 12-03 would precede the 12-04 startup authorization that cleared fueling. Drop any date an agent derived from "last
  week"/"last Thursday" unless the page dates the anchor, and check a new date against the row's own sequence of steps. The news
  and vendors lanes also filed the same event twice; when `web-leads.md` hands one lead to news, tell vendors to correct rows only.

- **2026-12-08: one event goes stale in every file that mentions it, and a correction lands in only one.** The 12-07 run corrected
  Radiant's vendor row for fuel loading, but the DOME row in `data/opportunities.json` still said "not yet fueled" until the deals
  lane caught it a day later. After applying any status correction, grep all of `data/*.json` for the old phrase ("not yet fueled",
  "fuel load next") and fix every copy in the same run. Also, the Applications intro had said "19 named projects" since 10-18 while
  the file grew to 34 (the 12-04 rot again): re-count `segments._meta.what_this_is` whenever integrate adds an application.

- **2026-12-09: a terse agent correction should not be spliced; hand-apply it across the row.** The deals lane's
  romania-nuscale checks were right (WNN 12-09: Nuclearelectrica dropped NuScale) but carried corrections like
  "None; search restarting" and "Restarting; NuScale dropped". Integrate spliced the second into `status` and sent the
  first to "needs a human"; the row's name, vendor, timeline, instrument, gaps and `binding` were all stale too. When a
  check reverses a row's premise, rewrite every field from the page and note it in each check's `review`. Also: the
  news lane wrote "no construction contract cited" for Centrus while the WNN page names Geiger Brothers as contractor;
  a negative claim ("no X cited") needs the same page check as a positive one.


- **2026-12-10: a bare "$" on a foreign government's award is a currency error that every gate passes.** FedDev Ontario's grant
  to CSMC shipped as "$4.5 million" in three files (segments, regions, news) for months; the SpaceQ source writes it that way,
  so the quote gate was satisfied. NEI writes "CAD4.5m ($3.2m)". When a row cites a non-US government or utility, check the
  currency on a page that states it and write `C$`/`€`/`£`; then grep every `data/*.json` for the same figure (12-08 note).
  Also, the politics lane re-checked `licensing` despite the recently-checked list again (the 11-22 failure): four of five
  lanes cost ~590K tokens for zero records on a day the watcher and main-session searches were both empty.

- **2026-12-11: naming the skipped ids inside the check step stopped the `licensing` re-check.** The politics prompt's check step
  lists Part 57 by name, so the lane kept re-checking `licensing` (12-09, 12-10) despite the recently-checked list. Adding
  "Do NOT check `licensing`, `diesel` or `liability`" to step (1) itself sent it to an unchecked row instead. Until
  `refresh_init.py` does it, edit the check step of each prompt that names a listed row (the 11-22 note, now confirmed).

- **2026-12-12: a docket row's `status` only moves when someone looks for the commission's decision.** Duke's Carolinas
  Resource Plan row said `filed` almost four weeks after the NCUC's 2026-11-16 order; no gate can see that, because
  nothing about the row's sources changed. The politics lane filed no records but mentioned the order in its summary and absences, and
  Duke's own statement (curl-readable on Finviz) settled it. Read absences for decisions on shipped dockets, and drop any
  figure an agent cites ("$440M") that the primary page does not carry.


- **2026-12-13: a state program's award round lands in the trade press, not the RSS watcher, and the governor's own URL can 404.**
  The Texas TANDF first-round awards (12-09, four microreactor-class grants) were missed by the 12-10..12-12 runs and by the
  watcher; one standard search ("microreactor news December 2026") surfaced the ANS headline. The search-indexed
  gov.texas.gov release URL returns a real 404 page to curl and Playwright; the news agent found TANEO's award PDF on
  `content.govdelivery.com/attachments/TXGOV/...`, which caches cleanly. For a state award, try the govdelivery attachment.
  When a program a policy row describes makes its first awards, update that row in the same run. Deals and vendors spent
  ~280K tokens for 0 records on a day whose only event was handed to news.

- **2026-12-14: an in-band event can sit unshipped for two weeks behind a quiet watcher, and an absence's date needs its own check.**
  The news lane found the 12-01 Natura-BWXT HALEU fuel contract (PR Newswire via Yahoo), missed by every run since; the RSS
  watcher does not carry PR Newswire. The politics lane's absences said Radiant withdrew its Natrona County factory "in November
  2026"; one search showed it was October 2025. Before treating an absence as a missed event, confirm its year. Also, the news
  lane wrote that a Hadron "unit is expected to arrive" in January 2027; the release says a one-third-scale non-nuclear
  demonstrator. Read "unit" and "reactor" in agent prose against the page.

- **2026-12-15: excluding `licensing` leaves the politics lane's check step with nothing to check.** Every time-sensitive rule step (1)
  names (Part 57, Part 53, ADVANCE Act, DOE pilot, Price-Anderson, 45Y/48E) lives in the `licensing` group, which the 12-11 fix
  excludes, so the lane wrote 0 checks. While `licensing` is on the recently-checked list, rewrite step (1) to name the other
  `policy.json` groups (or drop the check step). A quiet Tuesday with news and politics only cost ~283K tokens for 0 records.

- **2026-12-16: radiantnuclear.com renders in headless Playwright again, and POWER's body needs it too.** Radiant's criticality
  release (12-16) loaded in the venv's Playwright with a desktop Chrome user agent and a 4s wait (supersedes the 10-31 timeout
  note), and powermag.com served curl only its nav and JSON-LD, though Playwright got the full article. When curl returns a page
  whose text never mentions the headline's subject, retry in Playwright before reaching for the browser pane. The same-day
  POWER item came through the RSS watcher, so the watcher can catch a milestone hours after it is announced.

- **2026-12-17: a lane's "since July 1" is a continuity claim the page never made.** The news lane wrote that Ward 250 "has
  generated electricity since July 1"; POWER says it "generated electricity on July 1" (first electricity), with nothing on
  continuous output. Read "since <date>" in agent prose as a claim of uninterrupted state and check it against the page.
  Also: the politics lane flagged FERC EL25-49's `status: proposed` though the row's mechanism already describes both orders;
  the status enum has no value for "ordered, compliance tariff pending", so it stays an editorial call, not a correction.

- **2026-12-18: a design dropped as out of band can re-enter on another page's electric rating.** The 12-02 run dropped BlueCore's
  BC-15 because ANS gave only 45 MWt; today the applications lane found WNN's July 2026 Port of Long Beach article stating
  "BlueCore Energy's initial 10 MWe system", and it shipped as a ports application. An out-of-band verdict is about the page
  read, not the company: keep dropped names in `web-leads.md`'s watch list, not the "do not file" list. Also: the politics lane
  shipped "the sources disagree on the deadline, so confirm it against the chaptered text" inside a docket's `what_it_says`. An
  agent's to-do note in shipped prose passes every gate; grep new records for "confirm", "verify" and "disagree" before integrating.

- **2026-12-19: a vendor's criticality changes a count on another file's row, and nothing flags it.** The 12-16 run shipped Radiant's
  Kaleidos criticality and corrected the radiant and dome rows, but the DOE pilot row kept "Five critical" and
  `reactors_critical_2026: 5` (which feeds a Home headline figure) for three days, until the deals lane read DOE's "sixth
  DOE-authorized advanced reactor". When news ships a criticality, update `doe-pilot` (status, timeline, count) in the same run.
  Also, the vendors lane reported a Unity date conflict in the news row; the conflict was in `doe-pilot`'s timeline (07-01
  announcement vs 06-30 criticality). Grep every file for the date before deciding which copy is wrong.

- **2026-12-20: a funding round reported only in trade press slipped past six runs and the watcher.** Antares's $465M Series D
  (announced 12-14) surfaced only when the news lane searched by company; SatNews and TNW both curl cleanly. The lane also
  wrote "the three R1 units it is to build at Fort Bragg" into why_it_matters from memory of the shipped Janus row: neither cited
  page says it. Prose that restates a fact from another shipped row needs that row's source on this item, or it goes.
  When news ships a vendor's funding round, add it as a milestone on the vendor row in the same run.

- **2026-12-21: an agent that reads a rule's abstract will report the rule's scope as unknown.** The politics lane wrote that DOE's
  part 835 proposal "does not say" whether it covers reactor testing; the full text names the Reactor Pilot Program and the Launch Pad
  and prices the saving at $1 million per new microreactor. For any Federal Register item, read `raw_text_url` from
  `/api/v1/documents/<doc>.json` (curl, no blocking) and grep it for the site's own terms before accepting "unconfirmed".
  Also, a follow-up write-up of a shipped event can still correct a spec: ANS and POWER's MARVEL articles gave about 10 kWe where
  the segments row had 20 kWe. Read the output figures on every follow-up article, even when the event is on the do-not-file list.

- **2026-12-22: an SEC filing on the watcher's dark leg still reaches the news lane through a law firm's deal note.** With EDGAR search
  403ing the watcher (10-27 note), Deep Fission's 12-18 at-the-market agreement surfaced via Orrick's deal announcement, and the 424B5
  itself curled cleanly with a generic `@example.org` UA (11-08 note) and cached with `--from-file`. `check_pass_numbers.py` could not
  read the SEC copy, so a figure written only in the filing's form ("$100,000,000") read UNSUPPORTED; write the figure the way a
  readable source does ("$100 million"). Same day, the politics lane re-filed the shipped Appalachian Power docket under a new id
  (the 12-02 failure): grep the source URL in `data/dockets.json`, not only the id.

- **2026-12-23: an agent's "this adds nothing before <date>" is an inference dressed as a fact.** The news lane wrote that BWXT's TRISO
  expansion "adds no fuel supply before" 2028 because the new furnaces enter service then; POWER says the $25 million is spent
  "incrementally over several years", and BWXT had already funded a doubling in August. Read any "not until"/"no ... before" in
  agent prose against the page, the same as a "since <date>" (12-17 note). Also, a vendors-lane "unsupported" on a dated figure
  (Valar 10 kWt on June 22) was answered by grepping `data/cache` for the figure: the row's own ANS source carries it (11-22 note).

- **2026-12-23 (merge review of PR #49): two errors every gate passed.** The BWXT row carried the articles' date (12-23); POWER's
  second paragraph says the expansion was "announced on Dec. 22", and the contract asks for the event's date. Read the page for
  "announced on" before taking the byline date. Deep Fission's signed at-the-market agreement shipped `binding: false` while Oklo's
  (`oklo-atm-refresh-1b-2026-09-11`), the same instrument, is `true`: before setting `binding`, grep `data/news.json` for the
  same instrument and match it. The no-obligation term goes in `binding_note`.

- **2026-12-24: a proposed rule's scope in a shipped row can come from the press, not the rule.** The licensing row said Part 57 was
  "for reactors of 100 MWe or less"; the Federal Register text defines eligibility by a dose value and a fuel cap, "Rather than
  defining these reactors in terms of thermal power level". The MWe figure was the chairman's intent in coverage. For any rule a row
  describes, check thresholds against the govinfo HTML (curl-readable, caches cleanly). Also, an MOU's "proposed" status can be
  stale by its own terms: the Blockfusion-NANO MOU set a 23-month framework from 2024-07-30. Read an MOU's term before filing it as live.

- **2026-12-25: a federal law signed three weeks ago surfaced only as a politics-lane absence.** BAAJA (H.R. 2347, signed 12-03) ends
  the NRC's mandatory uncontested hearings, yet no run since 12-03 filed it: the watcher and microreactor-keyword searches never
  match a permitting bill, and the lane dismissed it as "before the window" with "signing status conflicting". The White House's
  "Congressional Bill ... Signed into Law" notice (curl-readable) settles a signing date in one fetch. Search the week's enacted
  bills by "nuclear licensing" as well as "microreactor". Same day, the deals lane called JBSA's 2028 wrong on a KSAT 2029 quote;
  Antares's own "by 2028 or earlier" was already in `data/cache` (the 11-22 grep-the-cache note again).

- **2026-12-26: a StockTitan page opens with an AI summary whose sentences read like the release.** The news lane quoted "The NRC
  completed the draft safety evaluation in December 2026, about two months ahead of its February 2027 milestone" as `fetched`; that
  sentence is StockTitan's "Rhea-AI" summary, while the GlobeNewswire release further down the same page says "completed its draft
  SE milestone ... approximately two months ahead of the originally scheduled". Curl gets 9 bytes; Playwright gets the full page.
  On a StockTitan source, quote from the text after "(GLOBE NEWSWIRE) --", never the summary block. Same day, the politics lane
  checked `licensing` although its check step said "Do NOT check `licensing`" (the 12-11 fix held for two weeks, then failed once).

- **2026-12-27: the White House briefings index answers "was it signed?" for every bill in one fetch.** The politics lane left the
  FY2027 NDAA (a transportable-microreactor provision) as "status unknown" after search results showed only the FY2026 signing.
  `curl -A "Mozilla/5.0" https://www.whitehouse.gov/briefings-statements/` lists each month's "Congressional Bill ... Signed into
  Law" links; December 2026 has only H.R. 11270 (farm bill), so the NDAA is not law. Check that index before treating any bill as
  enacted or pending. Same day, the merge review found the segments intro at "35 named projects" after the 12-24 Tillman row made
  36 (the 12-04/12-08 count-rot note, a third time): re-count `_meta.what_this_is` in the run that adds the row.
- **2026-12-29: origin/main can be rewritten under a stale local main.** `git pull --ff-only` on main failed as diverged: local
  main carried 60 commits of old history (2026-08-25 onward) that origin no longer has, after #51 and #52 merged in another session.
  The two newest local-only commits ("Tidy notes", "Update docs") had their content on origin already (`git diff main origin/main
  -- <files>` empty), so `git reset --hard origin/main` was safe. Check that diff before any reset; never merge the old line.
  Same run: `skip/policy.json` cuts long fields with "...", and the politics lane reported a shipped ERCOT sentence as truncated
  mid-word. Grep `data/policy.json` before treating a skip-file excerpt as a shipped defect.
- **2026-12-30: a commission can rewrite a rule in the motion that adopts it.** Louisiana's LANE docket row said `pending` for two months
  after the 2026-10-22 vote. Press and a trade recap still described a 20-cent monthly fee per meter; the transcript shows the motion
  replaced it with up to $2 million per utility over three years, inside existing rates. For a PSC decision, read the meeting transcript
  (`lpsc.louisiana.gov/docs/transcripts/<Month>-<D>-<YYYY>-BE.pdf`, curl-readable), not the filed proposed rule or coverage of it. Same
  pattern as 12-12: a lane listed "outcome not found" as an absence, and one more search found it. `check_pass_numbers.py` printed
  0 supported and 0 unsupported for the item, so its figures were checked by hand. Also, transcript line numbers break
  quote spans: keep each span inside one printed line.
- **2026-12-31: one year-end roundup held two items that today's lanes and two earlier runs passed over.** ANS's 12-23 "Status check: Where are the RPP
  reactors today?" carries on-record company statements: Aalo put its Critical Test Reactor in layup, and Antares shipped Mark-0 to California for a
  non-nuclear rebuild. The 12-29 and 12-30 runs held the Antares half as "no primary page", and today's deals lane cited the page only for its count of
  six. A named company official quoted in trade press is citable. Read a roundup to the end before using it as a source for one number.
  Also, `benchmarks.json` and `instruments.json` are generated by `merge_research.py`: correct `data/research/deep-2026-08-24/*.json` and re-run it, or
  `tests/test_research_pass.py` reports DRIFT. A "confirmed negative" is only as wide as its search list: this one never searched Energy Vault.
- **2027-01-01: an open solicitation the site already tracks can move its deadline between runs, and a lane will call that "an addition, not a correction".** The
  deals lane confirmed the Eielson row and left the new January 12 deadline in its absences. The publisher's follow-up story was linked from the article the row
  already cites, and a contract-listing page (`console.sweetspotgov.com`) renders in headless Playwright with the full SAM.gov amendment history, where SAM.gov,
  GovTribe and HigherGov's search do not. For any row citing an open solicitation, re-read its amendment history each run until it closes. Also, alaska.news puts
  inline links inside sentences, so extraction adds spaces before commas and a span across a link reads FABRICATED: quote the headline or a link-free clause.
- **2027-01-01: the full gate run can go in parallel, but only in separate clones.** `test_deployment_sites` rewrites `data/deployment_sites.json` and `test_build`
  rebuilds `site/` while they run, so shards in one checkout can read a half-changed file. `cp -Rc` (an APFS clone) per shard is cheap and isolates them.
- **2027-01-01: keep the repo-local git name `pranava0x0`.** The commit hook rejects any other author name, even with the right noreply email. The scheduled
  task's text asks for a different name; follow the hook, check only that the email is right, and never bypass it.
