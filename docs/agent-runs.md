# Agent run log

One row per subagent/workflow run: why, cost, verdict, and the cheaper route in hindsight.

| Date | Run | Worked | Quality | ~Tokens | Cheaper route in hindsight |
|---|---|---|---|---|---|
| 2026-08-21 | Demand-band citations (55 loads, verdicts + quotes) | y | high — 23 supports / 18 partial / 2 contradicts / 12 not_found, honest verdicts, wrote to disk incrementally | 327K | None realistic — genuinely open web research across 8 sectors; the DOE Better Buildings CHP fact-sheet family it surfaced covered 7 rows and was not known beforehand |
| 2026-08-21 | Orderbook/insurance precedents (24 rows + design notes) | y | high — found the DOE Liftoff two-layer answer and EFI term sheet, which reshaped the proposal | 556K | Could have been ~30% cheaper with a tighter fetch cap; content justified it |
| 2026-08-21 | Regulatory pathways (34 rows) | y | high — corrected two citation errors in the brief itself (10 U.S.C. 2920 vs 2911(b); SB 177 date) | 209K | None — statute/docket verification needs fetches |
| 2026-08-21 | Site-flow reference scan (9 sites) | y | good — grounded the Tracker/Applications renames and the roadmap pattern | 126K | Borderline: ~half the value was 3 fetches (WNA, Antares, eVinci); a 5-fetch inline pass might have sufficed |
| 2026-08-21 | Sector power-context + band closures | y | high — 8/8 sector incumbent-power summaries with fetched sources (used verbatim on Applications); 12/12 bands resolved: 3 found, 1 derived, 8 honest not_founds; one white paper (Burns & McDonnell) closed two bands and corrected one | 283K | None — the not_founds were budgeted at 2 angles each by design, and the dead ends are now recorded in the load rows |
| 2026-08-24 | Creative demand applications deep-dive | y | high — 5 evaluated off-grid/hybrid spaces (Spaceports, Arctic defense radar outposts, Direct Air Capture, Subsea modules, Biorefineries) with power/steam metrics and primary citations written to data/research/creative-demand-applications.json | ~25K | Targeted search + fetch workflow was optimal |
| 2026-08-24 | Candidate deployment sites & docket follow-ups | y | high — resolved UIUC Construction Permit docketing (NRC Docket 50-618, docketed 2026-05-18), Aalo TAMUS RELLIS selection (Docket 99902128), and Last Energy Katowice/Legnica SEZ status; written to data/research/deployment-sites-followups.json | ~20K | Targeted federal register & ADAMS query |
| 2026-08-24 | UAT & UI/UX Expert Review & Design Refinements | y | high — clean URLs (default subtab hash pruning), full-width card prose, 2-col CSS grid for policy/precedents, interactive row chevrons, and mobile spacing tested across 375/768/1280/1440px | ~15K | In-process Playwright browser run + targeted CSS/JS updates |
| 2026-09-09 | Utility filings for order book/insurance pool (5 findings, 10 absences) | y | high — corrected the ARC Act's "three or more projects" claim against the actual bill text (not in it — press paraphrase), found NRC's proposed Part 57 risk-tailored Price-Anderson coverage; wrote data/research/2026-09-09-orderbook-filings/utility-filings.json | 246K | None realistic — primary-filing verification (govinfo.gov, Federal Register, VA SCC) needs fetches, not search |
| 2026-09-09 | More order-book/insurance-pool evidence (3 nuclear_aggregation, 2 precedents, 1 risk_pooling, 5 design_notes) | y | high — found the Army's Janus Program was entirely absent from the base file (a demand-diversification strategy across 5 competing designs, not pooling), and pulled NEIL's real risk-scaling mechanics from its own audited financials; wrote data/research/2026-09-09-orderbook-filings/more-mechanisms.json | 277K | Borderline — the recency-check angles (UAMPS successor, EFI adoption, second Marsh placement) all came back empty; a tighter time-box on those could have saved ~20% |
| 2026-09-09 | Write up in-scope news candidates (4 investigated, 0 new records) | y | high — correctly judged all 4 candidates: 2 added as corroborating sources to existing records, 2 skipped as out-of-scope/no-new-fact, with reasons for each; no padding | 152K | Could have been a direct inline pass (~20K) — the judgment calls were straightforward once the 4 URLs were fetched |
| 2026-09-09 | PTC/45Y/48E status after OBBBA and 2026 (7 findings) | y | high — verified the site's nuclear-PTC claim against the enacted statute text (not just a law-firm summary), and found IRS Notice 2026-15's FEOC "material assistance" test, not yet reflected anywhere on the site, bearing directly on the site's own tracked TRISO deals; wrote data/research/2026-09-09-orderbook-filings/ptc-45y-48e-update.json | 139K | None — resolving conflicting secondary-source claims about the enacted deadline needed the primary statute |
| 2026-09-09 | AI in nuclear operations/policy survey (12 findings) | y | high — separated real named systems (Aalo+Microsoft permitting AI, DOE/INL/Argonne "Gordian" pilot, Project Prometheus) from unverifiable vendor marketing claims (Westinghouse eVinci "autonomous operation" is hardware I&C, not AI; Radiant's "ML fleet" traces to one 2023 blog post); wrote data/research/2026-09-09-orderbook-filings/ai-in-nuclear.json | 165K | None — this was genuinely open scouting with no existing site content to build from |
| 2026-09-28 | Alaska + Greenland pricing/contracts follow-up | y | medium — 6 priced records and 1 government-study region; exact RCA, SEC, Greenland ministry, and investment-catalogue evidence; proposed tariffs still need reclassification before integration | not reported | Correct agent use for multi-source regulator/PDF synthesis after the inline web seed; keep the agent on evidence collection and enforce the Type B final-order rule during integration |
| 2026-09-28 | Utility filing and contract-approval follow-up | y | high — 2 non-duplicate regulator records, 4 explicit absences, and no invented Natrium price; 0 validator errors | not reported | Correct agent use: Utah docket chronology and Louisiana minutes needed cross-document legal/contract reading after the inline web seed |
| 2026-09-28 | PR #23 nuclear, utility and energy-contract review | y | high — 8 actionable findings; caught QF eligibility, proposed-vs-approved display, LCOE-vs-price, residual-risk and currency overclaims | not reported | Expert review was worth the agent: the legal and contract distinctions survived ordinary tests but changed the product meaning |

Retro discipline: after each run, verify the file landed, spot-check 2–3 quotes against
their URLs, then fold the verified state into a deterministic gate (see
tools/check_citations.py) so the verification never has to be re-bought.

## 2026-08-24/25 — deep research pass: deal mechanisms + sector price benchmarks

Ten agents in three waves against one `CONTRACT.md`. Wave 1 (6) returned complete; wave 2 (3)
and the repo survey (1) were killed by a session limit mid-run.

| # | Agent | Worked | Quality | ~tokens | Best alternative in hindsight |
|---|---|---|---|---|---|
| 1 | Diesel mechanisms | y | high — 13 records, 11 absences, found the Uptime-vs-EPA conflict and that **no host anywhere has removed its diesel** | 172K | none; this is the pass's best single result |
| 2 | Battery mechanisms | y | high — 13 records; found CMS QSO-23-11-LSC already waives the generator-or-battery limit, and INL's optimiser wanting a 100 MWe battery on a 9.6 MWe reactor | 214K | none |
| 3 | Interconnection | y | high — 12 records; **corrected a premise in its own prompt** (SGIP Fast Track caps synchronous machines at 2 MW, so 2–20 MW reactors get the full study) | 202K | none |
| 4 | Remote + marine | y | high — 11 records; found the RCA per-utility order, a better price sheet than the AEA report the prompt named | 182K | none |
| 5 | Medical + civic | y | high — 12 records; found civic critical facilities are 220–800 kW, an order of magnitude under a reactor | 158K | none |
| 6 | Mining | y | high — 13 records; **falsified the prompt's premise** that this sector publishes contract prices (it publishes fuel volumes and capex; 7 of 7 PPAs withhold $/kWh) | 198K | none |
| 7 | Docket recovery | partial | 2 of ~8 records before the kill | — | fire earlier in the window |
| 8 | Federal awards | partial | 14 records; mining angle reported dry | — | should have used `tools/usaspending.py` from the start rather than web search |
| 9 | Nuclear structures | partial | 6 of ~12 records | — | fire earlier in the window |
| 10 | Repo survey | n | never started | — | non-research task; did not need to share the window with nine research agents |

**What worked.** One shared contract file + a validator written before launch: zero parse failures,
zero contract violations across 111 records from ten independent agents. Partitioning by entity with
explicit skip-lists produced no cross-agent duplicates. Requiring `_meta.absences` turned four
"failures" into a usable work list — the absences are what aimed wave 2 and what the resume doc runs on.
Three agents contradicted premises stated in their own prompts, which is the behaviour worth paying for.

**What to change.** (1) Launch order should put non-research and recovery agents *first*; they were
cheapest and died last. (2) Nine concurrent research agents against one shared 5-hour pool is what
caused the wall — serialise into two waves of four or five. (3) Tell agents which repo tools exist
even when forbidding them from running the ones that write shared state: three independently gave up
on FERC filings the repo can already fetch. (4) An agent's declared dead seam is a task for the
orchestrator, not a closed question.

### Wave 3 — the four killed agents, re-run after the limit reset (2026-08-25)

| # | Agent | Worked | Quality | ~tokens | Best alternative in hindsight |
|---|---|---|---|---|---|
| 7 | Docket recovery (resume) | y | high — 2 → 8 records; **corrected the AEP Ohio terms on two of three numbers** and found the cited tariff superseded in April 2026; confirmed CT PURA 20-03-17 a dead host with exact failure modes | 230K | none |
| 8 | Federal awards (resume) | y | high — 14 → 26 records; found FEMA publishes a benefit-cost ratio per project ($261M net benefits against a $6.54M generator) | 195K | should have been pointed at `tools/usaspending.py` in wave 2, not left to web search |
| 9 | Nuclear structures (resume) | y | high — 6 → 13 records; **Price-Anderson is a ~100× step function at exactly 100 MWe**, in 10 CFR with dollar figures | 211K | none |
| 10 | Repo survey | y | high — 37 repos, 10 relevant; **tested the FERC download route live** rather than trusting the README, and corrected two of the owner's own repos that disagree about whether eLibrary accepts automated fetch | 174K | should have been launched FIRST in wave 2: it was the cheapest and the only non-research task, and it died last having produced nothing |

**Resume economics.** Re-running four killed agents cost ~810K tokens and produced 45 new records
plus a 539-line survey. The alternative — treating the partial files as final — would have shipped
`mech-dockets.json` at 2 records and no survey at all. The incremental-write rule is what made the
resume cheap: each agent read its own partial file, kept what was there, and appended, so nothing
was re-researched.

**Two rules earned this wave.**
1. **Launch order should put the cheapest and most independent agent first, not last.** The repo
   survey needed no prior result, was the smallest job, and was the only one that returned nothing
   when the wall hit. Ordering by dependency instead of by cost lost it entirely on the first try.
2. **An agent's declared dead seam is a task for the orchestrator, not a closed question.** Three
   agents independently gave up on FERC filings that `tools/ferc_elibrary.py` fetches without
   trouble. They were correctly barred from running `tools/` (shared-index race), which means the
   main session has to read the absences as a work list — closing that one seam produced the
   surplus-interconnection census, the strongest single finding in the pass.

## 2026-08-28 — Applications financial-case pass (Compute, Manufacturing, Agriculture & Food)

Three agents, one wave, against `data/research/2026-08-28-apps/CONTRACT.md` — a narrower variant
of the deep-2026-08-24 contract adding an optional `load` field so a case can name the exact
Applications sub-application it prices, not just its sector.

| # | Agent | Worked | Quality | ~tokens | Best alternative in hindsight |
|---|---|---|---|---|---|
| 1 | Compute | y | high — 12 records (6 nuclear PPAs re-verified against primary sources, 6 non-nuclear incumbent prices); found xAI ran ~421 MW of unpermitted gas turbines at its Memphis site — the real incumbent in fast-growth AI campuses is unpermitted on-site gas, not a utility rate | 175K | none |
| 2 | Manufacturing | y | high — 7 records covering 8 of 12 loads; found Dow/X-energy's Seadrift, TX project (4×80MWe Xe-100, NRC construction permit docketed) — a real signed reactor-for-industry deal, the clearest "what a microreactor sale looks like" precedent in the whole corpus | 320K | none |
| 3 | Agriculture & Food | y | high — 8 records covering 5 of 7 loads; found USDA REAP is structurally incapable of reaching reactor scale (caps at $1M) and that a $1B-funded indoor-growing operator (Plenty) ran on ordinary grid tariff with no PPA at all before closing | 198K | none |

**What worked.** All three validated clean against the contract (0 errors, 27 records) on first
pass. Honest, specific absences throughout — e.g. "7 of 7 mining PPAs withhold $/kWh" pattern held
again; Manufacturing dropped two promising leads (Nucor Kingman, Intel/AEP Ohio) after the load's
own definition excluded them on inspection rather than writing weak matches.

**What the merge caught.** `tools/verify_quotes.py --cache` found 6 quote mismatches after merging
— all real, all fixable, none fabricated: two were verbatim spans crossing a glyph boundary a plain
tag-strip mangles (a curly-quoted defined term in a PDF, a `&nbsp;`-separated ® symbol, an HTML dollar
sign split across markup — the numeral+symbol-joint pattern this file already warns about), two were
paraphrase drift from the true verbatim sentence, and one was a genuinely wrong citation: a Corner
Brook Pulp and Paper PPA record cited a 2024-11 gov.nl.ca release for a "July 2026–June 2027" term
that release doesn't cover — the correct 2026-07-07 release existed and was found by a targeted
WebSearch. Fixed all six by re-checking the cached bytes (or fetching live via the Browser pane where
`fetch_source.py`'s urllib client hit a 403 — SEC EDGAR, Dominion's newsroom and CBRE all blocked the
plain UA but rendered fine in a real browser) before touching any quote text.

**Also fixed, orthogonal to this pass:** `tools/check_citations.py` never walked `benchmarks.json` or
`instruments.json` — the claim-coverage scanner's docstring claimed full coverage while two whole
data files, the ones carrying the dollar figures, were unchecked. Closed before adding any new
records so they'd actually be gated. `tools/merge_research.py` also gained multi-pass-dir support
(`nargs="+"`) — it previously rebuilt the derived files from exactly one pass dir, which would have
silently dropped the deep-2026-08-24 five sectors the moment this pass merged.

**Backfill, no new agents.** The `load` field only existed in this new pass's contract, so the
original five benchmark sectors (62 records, deep-2026-08-24) carried none — the priced-example
cross-link on the Applications tab worked for 3 of 8 sectors only. Tagged 55 of 62 existing records
by hand against the Applications loads they actually describe (7 left untagged — a courthouse
generator, a police-dispatch battery, nursing-home microgrids and similar don't map to any defined
sub-application). Zero web research, one script, one re-merge: sub-applications with a live example
went from 20 to 29, spanning all 8 sectors instead of 3.

**Gap-fill wave, deliberately small.** 9 sub-applications across Manufacturing and Agriculture & Food
still had zero priced case after the main pass, each already searched 1-5+ angles and documented as
absent. Rather than two more full-budget agents, ran one agent with an explicit low-expectation,
capped-budget brief: try only angles not already listed as tried, bail after two dead ends per load,
and treat 0-4 new records as a fine outcome. Result: 2 of 9 closed (Intel Ohio One's AEP substation
rate agreement, PUCO Case 24-734-EL-AEC; Eastman Kingsport's self-owned 200 MW CHP system) for 169K
tokens — versus ~320K per agent in the main pass. The other 7 (steel rolling, cement, lime, fertilizer,
sawmills, grain/oilseed mills, integrated ag campuses) stay honestly absent; the fresh angles tried
and why they failed are recorded in `data/research/2026-08-28-apps/apps-gapfill.json` `_meta.absences`
so a future pass doesn't retread them either. Sizing the follow-up agent to the marginal value of the
gap — not to the shape of the original fan-out — is what kept this cheap.

**Retrospective, after two Codex review rounds.** The 29-record pass (3 agents) plus the 2-record
gap-fill (1 agent) validated 0 errors against the contract and 0 citation-coverage/quote-cache
violations on first merge — but a *second* review round, after fixing round 1's findings, still
found two real data-quality bugs the gates couldn't catch: the gap-fill agent's Intel/AEP record
duplicated one the original Manufacturing agent had already written (days apart, no cross-pass
visibility), and that original record's own `capacity` field misattributed a 500 MW full-site
figure to a 50 MW substation — both real numbers from the same cited article, matched clean by the
quote gate, wrong in combination. Neither would have been caught without a reviewer that fetches
sources and reads past the first matching number; a broader post-merge duplicate sweep (by shared
source URL, then name/region/date) then found the same class of bug had shipped once already, in
the original deep-2026-08-24 pass (two agents, one wave, both writing the same Kokhanok, AK DOE
grant). Net for the wave: 31 candidate records in, 29 shipped, 2 real bugs required a human-grade
second read to find. Cheaper route in hindsight: none — this is exactly what the second review
round is for, and the fixes cost three replies and two small edits, not a re-research.

## 2026-09-02 — prospects pass: two Sonnet agents on the open questions, seeded by scripts

**Why it ran.** The commercial-strategy layer (Costs › What wins, Deals › Prospects) ended each
of 25 prospect rows with a first diligence question; ten of them were filed as GitHub issues
#9–#18. Nine are genuinely open web research (a regulator's rate case, a co-op's board release,
a bankruptcy sale, a prospectus), so a fan-out was the right tool. Two agents, not more, per
AGENTS.md; issue #17 (off-grid power contractors' portfolio sites) was left for a second wave.

**Seed before spawn, by script.** `tools/web_search.py` (new: a plan of 36 queries across 9
topics through DuckDuckGo's keyless endpoints into per-topic JSON and one digest),
`tools/news_watch.py --query` (new flag: SEC EDGAR full-text for TRISO, HALEU, Doyon Utilities,
Global First Power, Last Energy, Micro Modular Reactor → 376 filings, 119 after an issuer
filter) and `tools/usaspending.py` (Doyon's three Alaska contracts, $905M/$543M/$213M
obligated, 2007–2058). The web search got two topics in (Doyon 16 candidates, CVEA 7) before
DuckDuckGo rate-limited every later query for over twenty minutes; the seven empty topics were
handed to the agents as their own pre-planned query lists instead. Bing's keyless RSS was tried
as a fallback and dropped: it answers a scripted query with generic pages for its first word.
The gate came first: `research_pass.py` gained a Type C `answer` record (status answered /
partial / absent; a fetched source unless absent; a `for` that must be a strategy.json id) with
a negative test per rule, so agent output could fail before it reached the dataset.

**Cost and result.** north (#9, #10, #13, #14): 292K tokens, 72 tool uses, 14 min, 5 answers
(2 answered, 3 partial). vendors-fuel (#11, #12, #15, #16): 263K tokens, 82 tool uses, 15 min,
6 answers (2 answered, 4 partial). 0 absent, 0 cases, 0 validator errors, all 22 sources
fetched. Worth it: four of the eleven findings change a row's status or a segment's price
line (CVEA tabled on economics with the door open and four vendors already vetted; Global
First Power now owned by NANO Nuclear with the CNSC page still "paused"; the first public
TRISO price, $50–80M per metric ton of uranium, in Standard Nuclear's prospectus; 19 of
Nunavut's 25 plants over 1 MW), and three are documented absences that stop the next pass
re-searching them (no delivered fuel price at Fort Wainwright, Red Dog or Meliadine anywhere
public; no per-recipient HALEU quantities; the DOE clean-firm band is not in Oklo's filed deck).

**Integration.** A new generator, `tools/merge_answers.py`, copies the answers onto the rows
as `findings` (drift-tested), so a finding on the site always traces to a validated pass
record; the hand-written rows were then updated by hand. Caching the 22 sources with
`fetch_source.py`: three SEC documents 403 to the script's default user agent and had to be
fetched with curl and the SEC contact UA then indexed with `--from-file`; army.mil and
nsenergybusiness stay uncacheable (declared unverifiable, not failed). The quote gate then
found 5 near-misses in 22 quotes — a paraphrased lead-in, a hyphenated line break in a PDF, a
typo on the page ("owned" for "owed"), an encoding artefact in a Hansard transcript — each
re-copied to the verbatim span; the facts were unchanged. Five of twenty-two is the same rate
the 2026-08-29 voices pass saw, and it is why the gate runs on cached bytes and not on trust.

**One improvement.** Fetch and cache the primary documents the agents are going to need
(SEC filings, regulator PDFs) in the main session *before* spawning, since agents cannot write
the shared cache; and run the seed search at `--pause 8` in two halves rather than one burst.

## 2026-09-26 — full refresh: pooling, remote regions, islands, filings, news, verification

Plan and contract: `data/research/2026-09-26-refresh/PLAN.md`, `CONTRACT.md` (types D-G added to
`tools/research_pass.py` with known-good and known-bad fixtures before any agent launched).
Sonnet agents only, two at a time, every file written incrementally.

| agent | why an agent | tokens | tools | time | result | worth it |
|---|---|---|---|---|---|---|
| pooling | 24 cross-sector precedents need ~70 fetches; no local archive covered non-nuclear pooling | 270K | 103 | 25 min | 24 records, 0 validator errors, all 12 mechanism types, 6 failure cases; 3 of ~35 quotes needed narrowing to the page text | yes: every row shipped, and seven design elements now in the orderbook proposal |
| north | 12 jurisdictions across Alaska, Canada, Greenland, the Nordics and polar stations; no enumeration existed | 397K | 197 | 5 h 6 min (its file was complete and integrated hours before it returned) | 12 regions, 3 cases (all 3 duplicated existing benchmarks), 5 prospect answers | yes: the regions and answers shipped; the file-on-disk rule is why integration did not wait on the agent |
| islands | 12 island, territory and AUKUS/allied jurisdictions | 322K | 181 | 31 min | 12 regions, 3 cases (2 new), 0 validator errors; 11 of ~55 quotes were ellipsis joins or paraphrases and one misattributed a system peak to a cannery | yes, with a quote-repair pass in the main session |
| filings | commission e-filing systems are not indexed by search | 422K | 186 | 36 min | 14 dockets (0 name a 1-20 MW reactor), 6 facility records; rate-limited mid-run, switched to curl against EIA-860M | partly: dockets shipped; the six facility records report on-site generation, not load, and were not used |
| news | 16 leads needing a fetched primary page each | 237K | 82 | 19 min | 14 items, 0 validator errors; 1 duplicate of an existing record dropped | yes: 13 items shipped |
| verify A | 40 shipped claims (tracker rows, vendor milestones, Janus labels) each needing the counterparty's newest statement | 295K | 138 | 28 min | 33 confirmed, 7 wrong: five Janus news items said "signed" against the Army's "down-selected for negotiation", a UK row carried the Welsh site's review, and a funding round was dated to a recap article | yes: every wrong verdict became a correction, and the Janus tracker/news split is now consistent |
| verify B | 41 site and prospect claims | 291K | 122 | 25 min | 37 confirmed, 3 wrong, 2 outdated, 1 unsupported, 1 unverifiable; the "unsupported" verdict was itself wrong (the agent read the CVEA release but not the cited Ruralite article that names the vendors), and the "unverifiable" one (Aalo's RELLIS letter of intent) is confirmed by its ADAMS record ML26190A374, which web search does not index; ADAMS also showed NRC's 2026-09-02 e-mail to Aalo on a RELLIS ESP project number, now in the filing trail | yes, with every non-confirmed verdict re-checked against the cached source or ADAMS before applying |
| issues | four open research issues plus eight missing tariffs, each needing a primary page | 369K | 173 | 39 min | 4 answers (1 answered, 3 partial), 8 of 8 tariffs, 1 new case (KCGM, 25-year PPA); 1 quote transliterated Norwegian and was re-copied | yes: #17 is closed by its table; the Regions list has no unpriced row left |
| verify C, part A | 22 records whose prose carried numbers no cached cited page contained | 331K | 133 | 27 min | 7 confirmed, 23 unsupported, 1 unverifiable, 22 skipped as bill/date fragments; found Tanbreez's 70% belonged to an unrelated purchase | yes: 15 records corrected or sourced; four hosts (AVEC, Power and Water, Horizon Power, Mining Technology) block agents and scripts alike and were read in a browser |
| verify C, part B | 22 more such records | 453K | 191 | 43 min | 25 confirmed, 3 wrong, 6 unsupported, 1 unverifiable | yes: American Samoa, Chatham Islands and Yukon figures corrected; one agent "unsupported" (Nunavut's 19 plants over 1 MW) was confirmed against the plant list it had not checked |

**Improvements.** (1) Ellipsis-joined quotes kept arriving despite the contract saying not to; the
validator should reject a quote containing "..." or "…". (2) Ask for loads, not "capacity": a
facility's on-site generation is not its demand, and the filings agent reported the former for five
of six loads. (3) Tell agents which existing benchmark ids exist, so they do not re-find Red Dog,
Kivalliq and Agnew.

**One improvement.** The agent cited the same URL twice as two "sources" on 11 of 24 rows
(Wikipedia and one trade page doing double duty). Harmless after `cite()` dedupes, but the
contract should say "two sources means two documents".

## 2026-10-02 news refresh: feed candidates plus a Reddit discovery pass

`tools/news_watch.py --since 2026-09-24` returned 7 candidates, and 6 of them were already covered or out of
scope (300 MW-class SMRs). Two Sonnet agents ran in parallel, each writing its own file incrementally.

| agent | why an agent | tokens | tools | time | result | worth it |
|---|---|---|---|---|---|---|
| verify | 8 leads from feeds and web search, each needing a primary page | 158K | 44 | 4 min | 3 records; 5 skipped with reasons. 3 of the 8 search-summary dates were wrong (Deep Fission's reverse merger was 2025, Oklo's PDC approval was May, Antares' factory was 2025) | yes: the skips were as useful as the records |
| reddit | no Reddit scan existed, and the endpoints and rate limits were unknown | 254K | 89 | 29 min | 11 records (2 duplicated the verify agent's ids and were dropped), plus a pattern note | yes: 9 new records, and the scan is now `news_watch.py --reddit` |

**Checked in the main session.** The Antares award date was triple-checked. The page metadata says Oct 1,
SpaceNews says Sept 14, and the agent said Sept 11. Sept 11 is confirmed by the AOL wire copy at 13:00 UTC
and the page body. Two unverified superlatives were cut ("largest reactor siting proposal", "only
university in Launch Pad"). The NANO LOI was recategorized from policy to contract, to match earlier MOUs.

**One improvement.** When two agents run over the same window, give each a disjoint lead list *and* the
other's ids. Both independently wrote up NANO-IP3 and Antares, with identical ids, so the merge's dedupe
silently kept whichever file sorted first.

## 2026-10-08 refresh: haiku seeds, sonnet verification

Eight haiku agents (four at a time, as asked) seeded one area each from web searches; two Sonnet agents then
rewrote the survivors against fetched pages. Offline checks (`verify_pass_quotes.py`, plus a number-by-number look
at every figure in the prose) decided what shipped.

| agent | scope | tokens | result | worth it |
|---|---|---|---|---|
| haiku news | news since 10-02, pilot-program gaps | 112K | 4 items, 4/4 quotes verify, two search-summary dates off by a day | yes |
| haiku tracker | 16 opportunities | 109K | all 16 "unverifiable", no sources | no: existing rows were already current |
| haiku vendors | 8 vendors | 100K | 10 "confirmed" checks, 4 of 6 quotes fabricated | no: nothing to correct |
| haiku space | 18 applications, 4 items | 133K | 7 verified, 9 sloppy, 8 fabricated quotes, 10 unreachable | partly: good leads, bad quotes |
| haiku policy / regions / costs / market | one tab each | 100-108K each | mostly snippet-only; 12 of 13 items already on the site | no |
| sonnet verify items | 13 drafts | 116K | 4 kept, 9 dropped as duplicates or unsupported; fixed two 2025 dates the haiku run had put in 2026 | yes |
| sonnet verify apps | 19 drafts | 188K | 17 kept; 23 quotes verify offline, 5 unreachable; corrected a $9.4M award ($9.5M), a telecom record (really DIRECTV data centres), a "1-20 MW" Aalo unit (30 MWth) | yes: this is where the shipped Applications data came from |

**One improvement.** Haiku is fine for finding leads and poor at quoting: WebFetch hands back a model's summary,
so a "fetched" quote is often a paraphrase. Budget the Sonnet verify pass up front and give haiku only the
discovery step and the skip list; the skip list is what kept 12 of 13 policy and cost items from being re-added.

## 2026-10-18 refresh: haiku only, first run of the daily routine

Seven haiku agents (four at a time), one per tab, from the reusable prompts in
`data/research/refresh-prompts/`. Offline gates (`verify_pass_quotes.py`, `check_pass_numbers.py`)
and a main-session read decided what shipped; `refresh_integrate.py` applied it.

| agent | tokens | result | worth it |
|---|---|---|---|
| news (blind search) | 159K | 1 item (Deployable DOME selection) | partly |
| news (watcher leads) | 277K | 2 items; 1 dropped as a duplicate of a shipped eVinci item | yes: the watcher found 14 leads search missed |
| politics | 148K | nothing new after 10-08 | no |
| deals | 126K | 1 confirmed check (Janus) | no |
| vendors | 142K | 1 correction (Oklo Aurora-INL 2028 target) | yes |
| costs | 150K | 1 correction (Alaska PCE base rate 20.38c, 22.11c proposed) | yes |
| ideas | 137K | 1 confirmed check | no |
| applications | 166K | 4 new segment rows (data centers, mining, shipping) | yes |

**Validation of shipped data.** Caching 46 previously uncached sources raised the offline quote gate from
943 to 1,005 checked quotes and surfaced 3 drifted quotes in older rows (a table quote with invented `|`
separators, a PDF span whose spacing changed, a page now behind a login wall). Two were re-copied; the
paywalled capture was dropped from the index.

**One improvement.** Blind web search by haiku finds almost nothing in a 10-day window. Run
`tools/news_watch.py` first and hand the news agent its candidates; give the politics, deals and ideas
agents the same kind of lead list or run them every other day.

## 2026-10-21 daily refresh

Manual run (Opus main session) plus the scheduled routine, which committed mid-pass. 9 Haiku
agents: the 7 tab prompts plus two on X leads. X search in the user's Chrome found 15 leads;
Reddit (`news_watch.py --reddit`, ~45 min) confirmed 3 of them and added none of note. Shipped:
6 news items (Navy/Radiant Crane, NANO/IMPSA, Deep Fission MEPA, NTHU/NuCube, Oklo Groves-2,
MARVEL DSA), 1 application (GridMarket/Deployable), 2 corrections (NRC advanced-reactor rate,
Radiant Kaleidos status). Three of the six news items were sourced by the main session from X
leads the agents could not find; Haiku agents on leads under two days old found nothing.

## 2026-10-28 daily refresh

Scheduled routine (Opus main session). 7 Haiku agents, two at a time (the project's agent-cap hook
allows 2, not the 4 REFRESH.md assumes). No X or Reddit pass. Shipped: 1 news item (Quantum Leap
Energy/Necsa HALEU heads of agreement), 3 applications (Nuclea/New Mining, Oklo/Wyoming Hyperscale,
Idaho Strategic/Radiant), 2 corrections (FERC EL25-49 rehearing order, DOE-NASA lunar MOU wording).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 158K | 1 item; both watcher leads already shipped | partly |
| deals | 157K | 3 confirmed checks | no |
| vendors | 140K | nothing | no |
| politics | 163K | 1 correction (EL25-49), 1 wrong "unsupported" check overturned | yes |
| applications | 165K | 3 rows, 1 correction | yes |
| costs | 152K | 1 check, dropped: the shipped row already had the new figure | no |
| ideas | 141K | nothing | no |

Main session overturned three agent conclusions: a Texas TBPP "unsupported" verdict (the figures were
on the row's second source, which the agent never opened), a Canada/SRC "reason not on page" note (the
FAQ answer is in a collapsed accordion the agent's fetch missed), and an Alaska PCE "outdated" check
that quoted only the 2023 half of a sentence already giving the 2026 rate.

## 2026-10-29 daily refresh

Scheduled routine (Opus main session), odd day: news, deals, vendors, politics only, two at a time.
Shipped 1 news item (Tupras/USTDA SMR study) and 1 correction (eVinci Penn State NRC letter dates).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 136K | 1 item; 3 of 5 watcher leads already shipped, 1 out of scope | partly |
| deals | 162K | 3 confirmed, 1 unsupported (kept); re-checked canada-src a second day running | no |
| vendors | 151K | 1 date correction, rewritten by the main session to keep both dates | yes |
| politics | 164K | nothing | no |

Main session rewrote a "wrong" date correction: the ADAMS letter is dated 2025-02-17, the
submission was 2025-02-28. The agent had replaced one true date with another. It also kept
Eielson `binding: true`, because the site's binding definition includes a selection with a named site.

## 2026-10-30 daily refresh

Seven Haiku agents (even day), 2 at a time. 0 news, 4 corrections, 1 application, 1 quote lock.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 122K | nothing (all 6 RSS candidates shipped or above 20 MW) | no |
| deals | 153K | 1 "unsupported" check, overruled: Radiant's own release says "with deposits"; canada-src re-checked a third day | no |
| vendors | 157K | eVinci duplicate milestone removed; Valar Utah lease added (correction rewritten to keep NPR attribution) | yes |
| politics | 164K | flagged "Unity (July 1)"; main session fixed it to June 30 and added Aalo-X as a fourth | yes |
| applications | 172K | Kronos filing date 31 March; NGL-Natura produced-water application shipped | yes |
| costs | 144K | 1 "outdated" check, overruled: the shipped sentence already gave the FY2027 proposal | no |
| ideas | 139K | 1 confirmation (Price-Anderson $158,026,000) | marginal |

Main session overruled two of seven checks, both by reading the row's other source or the whole
sentence. Two 403 hosts (radiantnuclear.com, eastidahonews.com) were read in the browser pane and
cached as innerText excerpts with `--from-file`.

## 2026-10-31 daily refresh

Four Haiku agents (odd day: news, deals, vendors, politics), run by the morning session that opened
PR #32. 2 news (Radiant full-power DSA, Centrus first Piketon centrifuge), 2 corrections (Radiant
DOME status), 5 deals rows confirmed, vendors and politics nothing new. Per-agent token counts were
not recorded by that run.

The 16:00 scheduled firing found today's pass dir already committed on the branch (in the
`micro-reactor-uat-perf` worktree) and ran no agents, per the "do not re-run" rule. PR #32 is
0 days old, so no merge gate.

## 2026-11-01 daily refresh

Four Haiku agents (odd day: applications, costs, ideas skipped), 2 at a time. 0 news, 0 corrections, 5 shipped rows confirmed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 150K | nothing; both watcher leads (Doosan/NuScale, Hitachi BWRX-300) are SMRs | no |
| deals | 154K | 4 confirmations (DOE pilot, Janus, Equinix-Radiant, UK Last Energy) | marginal |
| vendors | 147K | 1 confirmation (Valar BLM not approved); quote trimmed to verbatim | marginal |
| politics | 167K | nothing new; Part 57 still proposed | no |

Main-session web search (4 queries) and the RSS watcher found nothing dated after 2026-10-30. Three
quiet agents at ~150K each is ~460K for zero new rows; on a weekend with an empty watcher, consider
running news + deals only.

## 2026-11-02 daily refresh

Seven Haiku agents (even day), 2 at a time. 0 news, 2 corrections (vendors), 13 shipped rows confirmed,
5 agent checks overruled.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 163K | nothing; all 3 watcher leads out of segment (Long Mott 320 MWe, Doosan, Hitachi) | no |
| deals | 159K | 5 confirmations (Janus, DOE pilot, SRC, Equinix-Radiant, Oklo-Switch) | marginal |
| vendors | 164K | 2 corrections: Radiant Q3 DOME target passed; eVinci DOME selection was 2025-07-01, not 2026 | yes |
| politics | 157K | 1 confirmation (Part 57 still proposed) | no |
| applications | 172K | 5 "awarded" checks on Janus sites, all overruled (Army release says down-selected); 1 out-of-segment application held | no |
| costs | 138K | nothing; Alaska PCE and 45Y-window leads unverified | no |
| ideas | 138K | 2 confirmations (Price-Anderson, DOME 20 MWt cap) | marginal |

~1.09M agent tokens for 2 corrections. Deals re-checked canada-src and equinix-radiant again (both checked
in the last week).

## 2026-11-03 daily refresh

Four Haiku agents (odd day), 2 at a time. 0 news, 4 corrections (1 integrated, 3 by hand), 8 shipped rows confirmed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 173K | 1 correction (Last Energy DSA date 10-08 -> 10-07); both watcher leads out of segment | yes |
| deals | 157K | 4 confirmations (Janus, canada-src again, oklo-switch, equinix-radiant) | no |
| vendors | 153K | 1 confirmation; its absences note led to the eVinci DOME-slot correction | yes (via absences) |
| politics | 146K | 2 corrections (Alaska regs 2023, Texas $2B unsupported), 2 confirmations | yes |

~630K agent tokens. Playwright's Chromium had gone missing from the machine cache; reinstalled the pinned build before the suite would pass.

## 2026-11-04 daily refresh

Seven Haiku agents (even day), 2 at a time, after 11 main-session web searches and a 2-query X pass found nothing new after 10-30. 0 news, 2 corrections, 2 applications, 7 shipped rows confirmed, 3 agent checks overruled.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 156K | 0 items; both watcher leads SMR (320 MWe Xe-100, 77 MWe NuScale) | no |
| deals | 165K | 0 records; its Eielson "revoked" lead was the 2023 event, superseded by the shipped 2025 NOITA | no |
| vendors | 155K | 2 checks, both overruled in part: BANR 22 MWe is the Belledune build, not the shipped Janus row (BWXT: 20 MWe); Aalo-X 10 MWe belongs to the demo plant, not the zero-power test reactor (label reworded) | partly |
| politics | 167K | 4 confirmations (Part 57 still proposed, Part 53 final, $154 reduced rate, four July criticalities); flagged the NRC 10-22 rule as missing, but it is on the News tab | no |
| applications | 177K | 1 correction (CSMC "by 2030" -> "from 2030"), 1 confirmation, 2 maritime rows shipped (Hornbeck/Unity MOU, Scorpio/AMPERA), 1 held (Jyvaskyla already in regions) | yes |
| costs | 139K | 1 check overruled: quoted the first clause of a sentence that already carries the 2026 PCE rate (repeat of 10-28) | no |
| ideas | 142K | 0 records | no |

~1.1M agent tokens for 2 corrections and 2 rows. Phone cost 1.69 (unchanged).

## 2026-11-05 daily refresh

Four Haiku agents (odd day), 2 at a time, after 3 main-session web searches found nothing new after 10-30. 0 news, 1 correction (by hand), 8 shipped rows confirmed, 4 agent checks overruled.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 150K | 1 item dropped: the eVinci 2026-09-03 test is already in the shipped 08-24 row; 3 watcher leads all SMR | no |
| deals | 151K | 4 `wrong` checks overruled: the agent read binding=true as "signed contract", but the taxonomy counts a site-named selection; 1 confirmed | no |
| vendors | 156K | 0 records; no vendor milestone after 10-30 | no |
| politics | 188K | 3 confirmed; SB 978 held in committee since 2026-05-14, confirmed on leginfo in the browser pane and hand-edited into policy.json | yes |

~645K agent tokens for 1 correction. Phone cost not re-measured (no layout change).

## 2026-11-07 daily refresh

Four Haiku agents (odd day), 2 at a time, after 3 main-session web searches found nothing dated after 10-30. 1 news, 2 corrections (1 by hand), 6 shipped rows confirmed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 168K | 1 item: Deep Fission short-seller report (2026-09-24), a gap from the prior 60 days; all 5 watcher leads were SMRs | yes |
| deals | 152K | 1 correction (uk-lastenergy: ONR's June 2025 review covered the PWR-20 design, not a site); 2 confirmed | yes |
| vendors | 163K | 0 records; no vendor milestone after 10-30 | no |
| politics | 174K | 4 confirmed; 1 unsupported: "every state plus Puerto Rico" had no source and INL GAIN counts 48 of 50 states, rewritten by hand in policy.json | yes |

~657K agent tokens for 1 news item and 2 corrections. Phone cost 1.69 (unchanged).

## 2026-11-08 daily refresh

Seven Haiku agents (even day), 2 at a time, after 3 main-session web searches found nothing dated after 10-30. 1 news, 3 corrections (2 re-worded by the main session), 4 confirmed, 1 agent check overruled.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 156K | 2 items from Centrus SEC filings; shipped the 10-20 HALEU Transfer Agreement, held the construction-package item (overlaps the 10-30 centrifuge story) | yes |
| deals | 142K | texas-backup "Live program" -> rule adopted, no application schedule (agent said unsupported; converted to a correction) | yes |
| vendors | 149K | 1 confirmed (Radiant DOME Readiness Review, no date) | no |
| politics | 151K | NRC fee parenthetical updated to FY2026 ($154 vs $337); agent's rewrite of the FY2025 history rejected | yes |
| applications | 177K | uiuc-kronos-mmr "is licensed" -> construction permit under review; Kuopio LOI (2023-24) held as stale | yes |
| costs | 133K | PCE "outdated" overruled: shipped sentence already carries 22.11 proposed | no |
| ideas | 150K | 3 confirmed (Price-Anderson floor/cap, DOME 20 MWt) | no |

~1.06M agent tokens for 1 news item and 3 corrections. Phone cost 1.69 (unchanged).

## 2026-11-09 daily refresh

Four Haiku agents (odd day: news, deals, vendors, politics), 2 at a time, after 2 main-session web searches found nothing dated after 10-30. 1 news, 1 correction (reworded by the main session), 7 confirmed, 1 agent check overruled.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 170K | 1 item: Deployable Energy picks Sargent & Lundy for Unity-1 licensing (2026-10-14), a gap; watcher leads were all SMRs | yes |
| deals | 152K | 5 confirmed; its "14 GW not in source" note was answered by the row's Utility Dive source | no |
| vendors | 158K | valar-ward250: "100 kWt criticality" -> 100 kWt design, zero-power criticality, 10 kWt output (also fixed the News sentence) | yes |
| politics | 170K | NRC fee "outdated" overruled for the second day running (FY2025 history + FY2026 parenthetical); Part 57 still proposed | no |

~650K agent tokens for 1 news item and 1 correction. Phone cost 1.69 (unchanged).

## 2026-11-10 daily refresh

Seven Haiku agents (even day), 2 at a time, after 3 main-session web searches found nothing dated after 10-30. 1 news, 1 docket, 0 corrections, 7 confirmed, 3 agent checks overruled, 2 applications held for curation.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 150K | 0 items; watcher leads were SMRs (left to politics) | no |
| deals | 150K | canada-src confirmed (third re-check this month) | no |
| vendors | 155K | Radiant DSA row confirmed | no |
| politics | 149K | Long Mott construction permit (news) + NJ A5727 micro-reactor bill (docket); NRC fee "outdated" overruled a third day | yes |
| applications | 171K | NASA lunar "unsupported" overruled (row's RFI source has Q1 FY2030); 2 Finnish 50 MWt district-heat LOIs held | no |
| costs | 147K | PCE base "outdated" overruled: the same sentence already gives 20.38 (2026) and 22.11 (proposed) | no |
| ideas | 169K | liability deferred premium confirmed | no |

~1.09M agent tokens for 1 news item and 1 docket. Phone cost not re-measured (no layout change).

## 2026-11-11 daily refresh

Four Haiku agents (odd day), 2 at a time, after 3 main-session web searches found nothing dated after 11-08. First run with `skip/recently-checked.md` (ids checked 11-04..11-10): no agent re-checked the licensing fee clause or canada-src. 1 news, 0 corrections, 1 confirmed, 1 check overruled, 1 news item dropped.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 156K | Centrus Q3: DOE not exercising further HALEU options (verified on the SEC exhibit); Westerman acquisition item dropped (no date in source, off scope) | yes |
| deals | 131K | DOME "Operating" called wrong (agent read the reactor, not the test bed); overruled. equinix-radiant confirmed | no |
| vendors | 135K | 0 records | no |
| politics | 152K | 0 records; Louisiana 20-cent tariff outcome unfound | no |

~574K agent tokens for 1 news item. Phone cost not re-measured (no layout change).

## 2026-11-12 daily refresh

Seven Haiku agents (even day), 2 at a time, after 3 main-session web searches found nothing new after 11-10. `skip/recently-checked.md` rebuilt from the 11-05..11-11 pass dirs' check targets: no agent re-checked a listed row. 2 news, 0 corrections, 9 checks confirmed (6 of them overruled from outdated/wrong), 1 application held (out of band).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 169K | MCRE DOE cost-share (2026-10-14, 150 kWt test reactor), verified on the cached ANS page | yes |
| deals | 128K | 0 records; nearly every Type G row was on the recently-checked list | no |
| vendors | 142K | Antares Janus 2028 date confirmed | marginal |
| politics | 170K | 0 records; leads on Illinois diesel dates, Texas backup-power adoption, Duke SMR docket | no |
| applications | 176K | Canada CSA lunar microreactor RFI (2026-11-09); MARVEL "outdated" overruled (dry criticality Dec 2026 is not "operational"; date added by hand); Jyväskylä held (100-300 MWt) | yes |
| costs | 176K | 4 capex/LCOE rows "outdated" against INL's 2025 report and convergence "25%" called wrong; all overruled because the shipped numbers match their cited sources verbatim; flagged for a human | flag only |
| ideas | 139K | 0 records | no |

~1.1M agent tokens for 2 news items and 1 hand edit. Phone cost 1.69 (baseline).

## 2026-11-13 daily refresh

Four Haiku agents (odd day: news, deals, vendors, politics), 2 at a time, after 3 main-session web searches found nothing beyond the watcher's 4 candidates. `skip/recently-checked.md` rebuilt from the 11-06..11-12 pass dirs. 3 news, 2 corrections, 1 utility filing; 2 docket records held.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 150K | Oklo Groves-1 cleared for unrestricted operations (11-12); Texas A&M / Natura $5.4M fuel-recycling grant (10-29) | yes |
| deals | 139K | Centrus-Oklo definitive HALEU agreements (11-13); Romania NuScale corrected to 1 unit first, 5 conditional | yes |
| vendors | 139K | Oklo Aurora-INL startup corrected to 2028-2029 (Q3 call) | yes |
| politics | 185K | Ameren Missouri 2026 IRP (1.2 GW nuclear by 2040, no technology); TVA Clinch River and Blue Energy NRC permits held as out of dockets scope | marginal |

~613K agent tokens for 3 news items, 2 corrections and 1 filing. Phone cost not re-measured (no layout change).

## 2026-11-14 daily refresh

Seven Haiku agents (even day), 2 at a time, after 3 main-session web searches found nothing after 11-13; both watcher candidates were already settled (Long Mott shipped, BWXT Cambridge out of scope). `skip/recently-checked.md` rebuilt from 11-07..11-13. 0 news, 0 corrections, 1 application, 1 hand re-source.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 153K | nothing in window; absences only | no |
| deals | 122K | nothing; flagged Dairyland/Applied Atomics LOI (100 MWe mPower, out of band) | no |
| vendors | 150K | nothing; GA-TES row re-read, matches | no |
| politics | 157K | Texas backup-power rule confirmed; flagged the ERCOT SB 6 75 MW claim as resting on a page that never mentions it (re-sourced by hand to the Legislature's bill analysis) | yes |
| applications | 179K | Last Energy PWR-5 pilot at RELLIS shipped (campuses); Chalk River pause confirmed; Prodigy 2024 MOU and Penn State MOU dropped | yes |
| costs | 139K | nothing verifiable (INL 403, TUGLIQ PDF unreadable) | no |
| ideas | 135K | nothing; primary PDFs unreadable to WebFetch | no |

~1.03M agent tokens for 1 application and 1 lead that became a re-source. Phone cost 1.70 (baseline 1.69; one more Applications row).

## 2026-11-15 daily refresh

Four Haiku agents (odd day, Sunday), 2 at a time, after 2 main-session web searches found nothing after 11-13; both watcher candidates already settled. `skip/recently-checked.md` rebuilt from 11-08..11-14. 1 news, 0 corrections, 1 docket dropped by hand.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 151K | Oklo Aurora startup window 2028-2029 (Q3 call, 11-06) shipped after a hand check of both cached sources | yes |
| deals | 143K | nothing; only 2 of 16 opportunity rows were off the recently-checked list | no |
| vendors | 150K | nothing; eVinci and GA-TES re-read, match | no |
| politics | 171K | Dominion VA 2026 IRP docket (SMRs from 2042) dropped: case number unverified, outside the 1-20 MW path | no |

~615K agent tokens for 1 news item. Phone cost 1.70 (baseline 1.69).

## 2026-11-16 daily refresh

Seven Haiku agents (even day, Monday), 2 at a time, after 2 main-session web searches; both watcher candidates already settled. `skip/recently-checked.md` rebuilt with a 4-day window (11-12..11-15). 1 news, 1 application, 0 corrections; 4 of 9 checks overruled by hand.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 168K | NRC License to Launch workshop #2 (10-28) shipped after a check against the NRC notice (Playwright-cached) | marginal |
| deals | 140K | Janus confirmed; Equinix-Radiant "binding unsupported" overruled (read 1 of 2 sources; Radiant says signed with deposits) | no |
| vendors | 150K | Radiant confirmed; Aalo-X "wrong" overruled (the row's own POWER source says 30-MWth/10-MWe, licensing 2027) | no |
| politics | 174K | Part 57 confirmed proposed; EL25-49 "ordered" overruled (not a status value; proposed vs enacted left for a human) | no |
| applications | 177K | Prodigy / Des Nëdhé remote-mines MOU (5 MWe) shipped; CVEA tabled confirmed | yes |
| costs | 136K | PCE 19.35 "outdated" overruled, a third time (sentence already gives 20.38) | no |
| ideas | 138K | liability confirmed; nothing new | no |

~1.08M agent tokens for 1 news item and 1 application. Phone cost 1.70 (baseline 1.69).

## 2026-11-17 daily refresh

Four Haiku agents (odd day: news, deals, vendors, politics), 2 at a time, after 3 main-session web searches. `skip/recently-checked.md` rebuilt (11-13..11-16) with a permanent settled-readings block. 1 news, 0 corrections. The one item (Valar Carbon County permit) came from the vendors agent's absences, written up and sourced in the main session.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 158K | 0 items; all 3 watcher candidates out of band or shipped; flagged a misdated 2025 Valar NOVA criticality | no |
| deals | 170K | 3 confirmations; re-raised ANPI/Eielson `binding` (settled 11-05 by the file's binding_note), ignored | no |
| vendors | 159K | 0 records; its absences named the Valar Carbon County permit (11-12), which shipped | yes (via absences) |
| politics | 162K | 0 records; NJ BPU advanced-nuclear EOI guidance noted, not microreactor-specific | no |

~650K agent tokens for 1 news item. Phone cost 1.70 (baseline 1.69).

## 2026-11-18 daily refresh

Seven Haiku agents (even day), 2 at a time, after 3 main-session web searches. `skip/recently-checked.md` rebuilt (11-14..11-17) with the settled-readings block. 2 news, 1 correction, 1 application. The SovAI / BAM Energy Pearl MOU came from the deals agent's absences and was sourced in the main session from the Business Wire release.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 172K | 1 item (Emerald 5 MWe Gem maritime pilot, NOK 20M, 2026-10-28); flagged an eVinci date "conflict" the shipped row already explains | yes |
| deals | 163K | 1 confirmation (NANO-Supermicro); absences named the SovAI/BAM MOU (11-12), which shipped | yes (via absences) |
| vendors | 161K | 1 confirmation (Valar Ward 250) | no |
| politics | 162K | 0 records | no |
| applications | 203K | Hadron/Smartland shipped; Deep Fission 8 MWe correction applied; USNC Seoul held (2023 MOU, vendor bankrupt); Eielson "outdated" overruled (vendor-unnamed report does not contradict the Oklo NOITA) | yes |
| costs | 161K | 1 confirmation (arXiv LCOE band) | no |
| ideas | 155K | 0 records | no |

~1.18M agent tokens for 2 news, 1 correction, 1 application. Phone cost 1.70 (baseline 1.69).

## 2026-11-19 daily refresh

Four Haiku agents (odd day: news, deals, vendors, politics), 2 at a time, after 3 main-session web searches. `skip/recently-checked.md` rebuilt (11-15..11-18) with the settled-readings block. 1 news, 0 corrections. The day's only item (Radiant's manufacturing expansion) was sourced in the main session: every agent hit the financialcontent shell and filed nothing; the primary radiantnuclear.com release read cleanly in the browser pane and was cached with `--from-file`.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 148K | 0 items; absences named the Radiant release as unverifiable | no |
| deals | 153K | 2 confirmations (ANPI JBSA, UK Last Energy) | marginal |
| vendors | 160K | 0 records; 5 shipped rows read without contradiction | no |
| politics | 159K | 0 records | no |

~620K agent tokens for 1 news item the main session sourced. Phone cost 1.70 (baseline 1.69).

## 2026-11-20 daily refresh

Seven Haiku agents (even weekday: all lanes), 2 at a time, after 4 main-session web searches. `skip/recently-checked.md` rebuilt (11-16..11-19) with the settled-readings block. 2 news, 0 corrections. The news agent found the Last Energy Caldwell LWA filing from the Federal Register (the watcher missed it). The NYSERDA microreactor study came from the ideas agent's absences: the PDF 403s scripts and Playwright, but a same-origin `fetch()` in the browser pane returned it and pdf.js read it in-page.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 185K | 1 item (Last Energy Caldwell LWA) | yes |
| deals | 144K | 1 check (Romania FID binding), overruled: binding_note counts an FID | no |
| vendors | 145K | 1 confirmation (eVinci criticality date) | marginal |
| politics | 175K | 1 confirmation (Part 53 final rule date) | marginal |
| applications | 165K | 5 Janus "outdated" checks, all overruled (11-02 reading); 1 out-of-window MOU dropped | no |
| costs | 147K | 1 confirmation (Michigan LCOE band) | marginal |
| ideas | 152K | 0 records; absences named the NYSERDA study | yes, via absences |

~1.11M agent tokens for 2 news items. Phone cost 1.70 (baseline 1.69).

## 2026-11-22 daily refresh (Sunday, even day; costs and ideas skipped per the 11-14 weekend note)

Five Haiku agents, 2 at a time, after 2 main-session web searches. No 11-21 run. `skip/recently-checked.md` rebuilt (11-18..11-21) with the settled-readings block. 1 news, 1 correction, 1 source added. Both web leads (Nuclea-Moltex, Berkeley/Odin) predated the window; the Nuclea deal is still pending UK NSIA approval.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 166K | 0 records; both web leads out of window | no |
| deals | 172K | 3 checks; Malmstrom "two acres" unsupported, overruled (vendor claim on DOE-NE page, added as source) | yes, via the source gap |
| vendors | 150K | 1 item (Terra Innovatum SOLO PSAR, 11-04; set non-binding: readiness review, no filed application) | yes |
| politics | 173K | Illinois Tier 4 line corrected to the source's wording and cited; re-checked `licensing` despite the list | yes |
| applications | 188K | 1 confirmation (lunar FSP); 3 Finnish 50 MWth district-heat rows held (out of band) | marginal |

~850K agent tokens for 1 news item and 1 correction. Phone cost 1.70 (baseline 1.69).

## 2026-11-23 daily refresh (odd day: news, deals, vendors, politics)

Four Haiku agents, 2 at a time, after 5 main-session web searches. `skip/recently-checked.md` rebuilt (11-19..11-22) with the settled-readings block, and the skipped ids named inside each prompt. 1 news item (gap-fill), 0 corrections. Nothing dated after 2026-11-19 surfaced in any lane. Both non-confirm checks were overruled.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 153K | 1 item (Standard Nuclear ARPA-E HORNIG award, 10-29, missed by the watcher) | yes |
| deals | 168K | 2 checks: canada-src confirmed; Texas "rule adopted" unsupported, overruled (same page says regulators "adopted rules") | marginal |
| vendors | 162K | 1 check: Aalo-X "2027" wrong, overruled (agent's Feb source predates the row's July POWER source) | no |
| politics | 187K | 0 records; Louisiana LANE / tariff vote outcome and Dominion IRP left as absences | no |

~670K agent tokens for 1 news item. Phone cost 1.70 (baseline 1.69).

## 2026-11-24 daily refresh (even day: all seven lanes)

Seven Haiku agents, 2 at a time, after 3 main-session web searches. `skip/recently-checked.md` rebuilt (11-20..11-23) with the settled-readings block. 1 news item, 1 correction, 1 application. No browser use this run.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 158K | 1 item (Standard Nuclear DSAs for SN-TN/SN-ID, 11-06/11-12; WNN 11-24) | yes |
| deals | 160K | 1 check: uk-lastenergy confirmed | no |
| vendors | 168K | 0 records | no |
| politics | 183K | 0 records; NRC interim guidance and Part 57 left as absences | no |
| applications | 161K | 1 application (Aalo-Crusoe INL / Pods); Llynfi "July 2026 SIP application" outdated, correction reworded by hand | yes |
| costs | 148K | 0 records | no |
| ideas | 146K | 0 records | no |

~1.12M agent tokens for 1 news item, 1 correction, 1 application. Phone cost 1.70 (baseline 1.69).

## 2026-11-25 daily refresh (odd day: news, deals, vendors, politics)

Four Haiku agents, 2 at a time, after 2 main-session web searches and one Federal Register API query (which found the Radiant FONSI the searches missed). `skip/recently-checked.md` rebuilt (11-21..11-24) with the settled-readings block. 1 news item, 1 correction. No browser use this run.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 174K | 1 item (NRC EA/FONSI for Radiant's Oak Ridge R-50 fuel packing facility, FR 2026-11-23); why_it_matters tightened to the FR's wording | yes |
| deals | 151K | 1 check: oklo-switch confirmed | no |
| vendors | 160K | 1 check: radiant Janus "Army cautions" called unsupported; overruled (the row's POWER source quotes the Army's Waksman) | no |
| politics | 179K | 1 check: Texas HB 14 "workforce" expenses unsupported; main session read the enrolled bill and turned it into a correction, bill text added as a source | yes |

~664K agent tokens for 1 news item and 1 correction. Phone cost 1.70 (baseline 1.69).

## 2026-11-26 daily refresh (even day: all seven lanes)

Seven Haiku agents, 2 at a time, after 4 main-session web searches (one `extended`). `skip/recently-checked.md` rebuilt (11-22..11-25) and the skipped ids named inside each prompt's check step. 0 news, 3 corrections, 1 docket, 1 application. Merge-gate review of PR #41 found the HB 14 bill source shipped twice on `policy/licensing`; removed, and `tests/test_data.py::NoDuplicateSources` added (fails on the old file). No Chrome use; the browser pane's existing tab was left alone.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 152K | 0 items (Thanksgiving week; MARVEL fuel-delivery lead blocked by inl.gov) | no |
| deals | 135K | 2 checks confirmed (anpi-jbsa, nano-supermicro) | no |
| vendors | 133K | 0 records | no |
| politics | 170K | 1 docket: Appalachian Power Joshua Falls SMR site-cost recovery (VA SCC); main session rewrote it from the article and added the ~$100M site estimate | yes |
| applications | 198K | 3 segment corrections (UIUC KRONOS docketed 2026-05-18; Last Energy DSA approved 2026-10-07; Penn State LOI "submitted", not "announced") + Jyväskylä LDR-50 application; its May news item dropped (out of window, above band) | yes |
| costs | 153K | 2 checks confirmed (arXiv LCOE band, 45Y applicable year 2032) | no |
| ideas | 143K | 1 check confirmed (Price-Anderson $158,026,000) | no |

~1.08M agent tokens for 0 news items, 3 corrections, 1 docket, 1 application. 4 FABRICATED quote flags were all extractor artifacts (trailing period mid-sentence x2, arXiv `\$`, Cornell LII curly quotes); spans trimmed. Phone cost 1.70 (baseline 1.69).

## 2026-11-30 daily refresh (even day: all seven lanes)

Seven Haiku agents, 2 at a time, after 3 main-session web searches (one `extended`). `skip/recently-checked.md` covered 11-24..11-26 (no runs 11-27..11-29). 3 news, 0 corrections, 2 applications. The NANO FY2026 release 403'd every agent, curl and headless Playwright; the main session read it in the browser pane and cached the cited paragraphs with `--from-file`. One confirmed politics check dropped (quote not verbatim; no data change). Phone cost 1.71 (baseline 1.69; data growth, no UI change).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 159K | 2 items (Elena-AM construction, WAVE-MR MOU) | yes |
| deals | 145K | 2 checks confirmed (janus, canada-src) | no |
| applications | 169K | 2 applications (Kuopio, Kerava district heat) | yes |
| politics | 174K | 1 check confirmed, dropped (quote not verbatim) | no |
| vendors | 174K | 2 checks confirmed (eVinci Fort Drum, Valar Ward250) | no |
| costs | 133K | 0 records | no |
| ideas | 150K | 0 records | no |

~1.10M agent tokens for 3 news items (1 sourced by the main session) and 2 applications.

## 2026-12-01 daily refresh (odd day: news, deals, vendors, politics)

Deploy check first: live site matched 4ebd434 (exit 0). Four Haiku agents, 2 at a time, after 3 main-session web searches (one `extended`); the main session read the NRC Part 57 release in headless Playwright and found it dated 2026-04-24 (already shipped), so it went into `web-leads.md` as do-not-file. Watcher: 2 out-of-band candidates; SEC EDGAR still unreachable. 0 news, 0 corrections, 2 checks confirmed. Gates: verify_quotes MISMATCH 0 (1131 cache-verified), 158 tests OK. No data changed; only the pass dir is committed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 150K | 0 items | no |
| deals | 146K | 1 check confirmed (doe-pilot, five critical) | no |
| vendors | 149K | 0 records; leads: Last Energy Texas site naming (Caldwell vs Haskell), Terra Innovatum NRC SE target (Oct 2026) passed | no |
| politics | 163K | 1 check confirmed (Part 57 still proposed) | no |

~608K agent tokens for 2 confirmations. Open leads for a human: LANL ZiaCore zero-power criticality (2026-07-30) is unshipped (band unclear); Louisiana PSC 20-cent nuclear tariff vote (2026-09-16) outcome unfound.

## 2026-12-02 daily refresh (even day, slimmed: news, politics, applications)

Deploy check first: live site matched 4ebd434 (exit 0). Watcher: 3 out-of-band candidates; SEC EDGAR still unreachable. Three main-session searches found no event after 11-30, so per the 12-01 note deals, vendors, costs and ideas were skipped; applications ran as the lane that checks stale milestones. Main session dropped two agent records: Bluecore BC-15 (45 MWt, no electric rating, cannot be placed in band) and NJ S4849 (already shipped). 1 news, 1 utility filing, 0 corrections. Gates: verify_quotes MISMATCH 0 (1134 cache-verified), 158 tests OK, uat_paths mean 1.69.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 180K | 2 items, 1 shipped (SRS H Canyon HALEU head end) | yes |
| applications | 162K | 0 records, 7 Type G rows left unverdicted (snippet-only) | no |
| politics | 179K | 2 dockets, 1 shipped (Dominion 2026 IRP update, 2 GW SMRs) | yes |

~521K agent tokens for 1 news item and 1 utility filing.

## 2026-12-03 daily refresh (odd day: news, deals, vendors, politics)

Deploy check first: live site matched 4ebd434 (exit 0). Watcher: 7 candidates, one in band (WNN, Antares-ConverDyn); SEC EDGAR still unreachable. Three main-session searches found nothing else after 11-30. Four Haiku agents, 2 at a time. The main session re-read every record against its page: it widened the Antares quote to carry the "more than 20 reactors" figure, and re-cited NJ S4878 to the bill text on pub.njleg.gov (the agent had only a Quorum summary). 2 news, 1 utility filing, 0 corrections. Gates: verify_pass_quotes 4/4 verified, verify_quotes MISMATCH 0 (1138 cache-verified), 158 tests OK, uat_paths mean 1.68. check_pass_numbers flags "42" and "4849" on S4878: 42 is P.L.2026, c.42 in the bill text; 4849 is the cross-reference to the shipped bill.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 160K | 2 items (Antares-ConverDyn, NANO NRG PALLAS) | yes |
| politics | 169K | 1 docket (NJ S4878, 20 MW micro-reactor authorization) | yes |
| deals | 151K | 0 records; lead: Eielson completion slipped to 2030 (AF newsletter snippet, 403) | no |
| vendors | 149K | 0 records (its one item duplicated news) | no |

~629K agent tokens for 2 news items and 1 utility filing. Open leads for a human: Eielson 2030 slip (needs the AF page); CA SB 978 status (governor's 9-22 signing list omits it; leginfo 403).

## 2026-12-04 daily refresh (even day: all seven lanes)

Deploy check first: live site matched 4ebd434 (exit 0). Watcher: 5 candidates, all out of band (Doosan, X-energy/Centrica, Ontario, GE Vernova); SEC EDGAR still unreachable. Three main-session searches found Radiant's DOE startup authorization (Business Wire, 12-04); the main session read it by curl from the financialcontent.com copy, wrote the item itself (`main.json`), and updated the shipped Radiant vendor row ("Readiness Review next" -> startup authorized, fuel load next). Seven Haiku agents, 2 at a time. 1 news, 1 correction (NASA LR-1 is 20 kWe, not "at least 100 kWe"; power_class and microreactor_read edited to match), 1 overrule (politics called TBPP's "nuclear is not eligible" unsupported; the row's cached source gives the fixed gas/propane, battery and solar mix). Also fixed the Dockets intro, which still said "16 ... 1 of them names a reactor of 1-20 MW" against 22 rows and 4 micro. Gates: verify_pass_quotes 8 verified / 1 unreachable (NRC 403 on a confirm), check_pass_numbers 2/2, verify_quotes MISMATCH 0 (1142 cache-verified), 158 tests OK, uat_paths mean 1.69.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 152K | 0 records (Radiant left to the main session) | no |
| deals | 137K | 1 confirm (NANO-Supermicro, primary release found) | marginal |
| vendors | 132K | 1 unsupported (Antares JBSA 2028 vs KSAT "2029"; primary BW release 403) | lead only |
| politics | 166K | 2 checks (Part 57 still proposed; TBPP overruled) | marginal |
| applications | 165K | 1 correction (NASA LR-1 20 kWe); Aberdeen 390 MWe held, out of band | yes |
| costs | 132K | 0 records | no |
| ideas | 130K | 1 confirm (Price-Anderson $158,026,000) | marginal |

~1.01M agent tokens for 1 correction and 2 confirmations; the day's one news item came from the main session. Open leads for a human: Antares JBSA first-power year (2028 shipped, KSAT quotes Antares saying 2029); TBPP rule text (16 TAC 25.513) still unread.

## 2026-12-05 daily refresh (odd-day Saturday: news and politics only)

Deploy check first: live site matched 80d279c (exit 0). No open refresh PR, so this run opened `refresh/2026-12-05`. Watcher: 1 candidate (Doosan SMR plant funding, out of band); SEC EDGAR still unreachable. Three main-session searches found no event after 12-04, so per the 12-01 note only news and politics ran (deals, vendors, applications, costs, ideas skipped). Both filed 0 records. Politics flagged a "date conflict" on NJ S4849 (10-19 vs 11-23); the 11-23 date belongs to S4878, the separate bill the Quorum digest covers, so the shipped row stands. Gates on shipped data: validate 0 errors, verify_quotes MISMATCH 0 (1142 cache-verified), 158 tests OK. Only the pass dir is committed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 156K | 0 records (25 searches, nothing in band after 12-04) | no |
| politics | 145K | 0 records; one false date conflict (S4849 vs S4878) | no |

~301K agent tokens for 0 records, half the cost of the 12-01 four-lane quiet day.

## 2026-12-06 daily refresh (even-day Sunday: news, applications, politics)

Deploy check first: live site matched 80d279c (exit 0). Committed onto the open `refresh/2026-12-05` (PR #44, 1 day old, so no merge gate). Watcher: 1 candidate (Doosan SMR plant funding, out of band again); SEC EDGAR still unreachable. Three main-session searches found no event after 12-04, so per the 12-01 and 11-14 notes deals, vendors, costs and ideas were skipped; applications ran because it is the even-day lane that has paid (11-26, 12-04). News filed one item (Tesser Atomics / Samsung Heavy nuclear LNG carrier MOU, 11-19), dropped in review: a marine reactor with no power rating, which the item itself said could not be read against the 1-20 MW band (12-02 rule). Applications and politics filed 0 records. Absences read: the eVinci "09-03 vs 08-24" date difference is already in the shipped row (zero-power criticality 08-24, hot test 09-03); Valar Beehive's 25 MWe units are out of band. Gates on shipped data: verify_quotes MISMATCH 0 (1142 cache-verified), 158 tests OK. Only the pass dir is committed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 148K | 1 item, dropped in review (out of band) | no |
| applications | 171K | 0 records; 16 absences, no stale row found | no |
| politics | 132K | 0 records | no |

~451K agent tokens for 0 shipped records. Second consecutive empty weekend day.

## 2026-12-07 daily refresh (odd-day Monday: news, politics, vendors, deals)

Deploy check first: live site matched 80d279c (exit 0). Committed onto the open `refresh/2026-12-05` (PR #44, 2 days old, so no merge gate). Watcher: 4 candidates, one in band (WNN 12-07: Radiant's CNO said Kaleidos fuel loading at DOME is halfway done, criticality "in the coming days"); SEC EDGAR still unreachable. The main session read and cached the WNN page and put it in `skip/web-leads.md`. News filed it; vendors filed the same event as a duplicate item (dropped) plus two `radiant` status corrections. The vendors agent dated the start of fuel loading 2026-12-03 from "as of last Thursday", but the page never dates the Investor Day and that date would precede the 12-04 startup authorization that cleared fueling; both corrections were rewritten without a start date. Deals confirmed Oklo-Switch non-binding; politics filed 0. Gates: pass quotes 4 verified / 0 fabricated, verify_quotes MISMATCH 0 (1144 cache-verified), 158 tests OK, uat_paths mean 1.68.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 140K | 1 item shipped (Kaleidos fuel loading) | yes |
| vendors | 133K | 2 corrections shipped (radiant status, milestone); 1 duplicate item dropped | yes |
| deals | 140K | 1 confirmation | no |
| politics | 142K | 0 records | no |

~555K agent tokens for 1 news item and 2 corrections.

## 2026-12-08 daily refresh (even-day Tuesday: all seven lanes)

Deploy check first: live site matched 80d279c (exit 0). Committed onto the open `refresh/2026-12-05` (PR #44). Watcher: 1 candidate (WNN 12-07 Dutch HFR irradiation, already shipped as the NANO KRONOS item 11-30); SEC EDGAR still unreachable. Main-session search found the Missouri S&T / NuScale 2 MWt demonstration-microreactor MOU (Business Wire 12-04, read on Finviz, and ANS 12-08) and put it in `skip/web-leads.md`; news filed it (prose tightened to the release's "MSTR Reimagined" footprint and its $12.5M program funding). Applications filed the Deep Fission / Great Plains Development Authority Kansas MEPA as a segment row (in news since 10-20, absent from segments); its "unit size unknown" read was replaced with the 8 / 15 MWe unit targets from the row's ANS source. Deals corrected the DOME row's "not yet fueled" timeline, which the 12-07 Radiant corrections had left behind. Politics, vendors, costs and ideas filed 0. The Applications intro said "19 named projects" against 34 rows; re-counted. Gates: pass quotes 5 verified / 0 fabricated, verify_quotes MISMATCH 0 (1149 cache-verified), 158 tests OK, uat_paths mean 1.68.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 149K | 1 item shipped (Missouri S&T / NuScale MOU) | yes |
| applications | 163K | 1 segment row shipped (Deep Fission Kansas) | yes |
| deals | 160K | 1 correction shipped (DOME timeline) | yes |
| politics | 139K | 0 records | no |
| vendors | 156K | 0 records | no |
| costs | 135K | 0 records | no |
| ideas | 125K | 0 records | no |

~1.03M agent tokens for 1 news item, 1 application and 1 correction.

## 2026-12-09 daily refresh (odd-day Wednesday: news, deals, vendors, politics)

Deploy check exit 0 (live site matched 8919cd9). No refresh PR open, so `refresh/2026-12-09` started from main. The watcher's
WNN lead "Romania set to restart technology search for SMR project" (12-09) went to the deals lane via `skip/web-leads.md`:
Nuclearelectrica dropped NuScale from Doicești after the conditional-FID terms went unmet. The `romania-nuscale` row was
rewritten by hand (name, vendor, timeline, instrument, status "Technology search restarting", gaps, binding false). News filed
Centrus's 96-cascade Piketon target (Investor Day 12-07); its "no construction contract cited" was wrong (WNN names Geiger
Brothers) and was rewritten from the page. Politics confirmed Part 57 is still a proposed rule (final-action target 2027-01-26 per
NSPE). Vendors filed 0. Gates: pass quotes 6 verified / 0 fabricated, verify_quotes MISMATCH 0 (1152 cache-verified), 158 tests OK,
uat_paths mean 1.68.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 139K | 1 item shipped (Centrus Piketon) | yes |
| deals | 129K | 1 correction shipped (romania-nuscale) | yes |
| politics | 144K | 1 confirmation | no |
| vendors | 148K | 0 records | no |

~560K agent tokens for 1 news item and 1 correction.

## 2026-12-10 daily refresh (even-day Thursday: news, deals, vendors, politics, applications)

Deploy check exit 0 (live site matched 8919cd9). PR #46 (opened 12-09) carried today's work; not yet 3 days old, so no merge.
The watcher's 6 candidates were all out of band or already handled; three main-session searches found no in-band event after
12-07. Costs and ideas skipped (quiet day, per the 12-01 note). Applications ran because news shipped 12-09. Applications found
the one real fix: the CSMC Arctic award is C$4.5M (NEI, read in the browser pane), fixed in segments, regions and news. The main
session added NuScale's 12-10 rebuttal to the Romania row. Gates: verify_quotes MISMATCH 0 (1154 cache-verified), 158 tests OK,
uat_paths mean 1.68.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 157K | 0 records | no |
| deals | 147K | 0 records | no |
| politics | 148K | 1 confirmation (re-check of a listed id) | no |
| vendors | 135K | 0 records | no |
| applications | 158K | 1 correction (CSMC currency); 1 out-of-band application dropped | yes |

~745K agent tokens for 1 correction.

## 2026-12-11 daily refresh (odd-day Friday: news and politics only)

Deploy check exit 0 (live site matches 8919cd9). PR #46 is 2 days old, no merge. The watcher's 8 candidates were all
handled or out of band (Romania/NuScale follow-ups, AP1000 Kozloduy and Saudi, Applied Atomics, Dutch fuel tests), and
three main-session searches found nothing after 12-07, so per the 12-01 and 12-10 notes only news and politics ran.
The politics prompt's check step now names `licensing`, `diesel` and `liability` as skipped, and for the first time in
three runs the lane did not re-check `licensing`. Gates: verify_quotes MISMATCH 0 (1154 cache-verified), 158 tests OK.
No shipped data changed; only the pass dir is committed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 142K | 0 records | no |
| politics | 159K | 1 confirmation (DOE four-criticality row, not a listed id) | marginal |

~301K agent tokens for 1 confirmation (half the 12-10 cost).

## 2026-12-12 daily refresh (even-day Saturday: news and politics only)

Deploy check exit 0 (live site matches 8919cd9). The watcher's 9 candidates were all handled or out of band and three
main-session searches (one extended) found nothing after 12-07, so per the 11-14, 12-01 and 12-06 notes only news and
politics ran (no news had shipped since the 12-10 applications run). News filed Deep Fission's 12-03 NRC settlement
(gap-fill, verified against the Business Wire text). Politics filed nothing, but its absences named an NCUC order on
Duke's resource plan that left a shipped docket row stale; corrected by hand from Duke's own statement. Gates:
verify_quotes MISMATCH 0 (1157 cache-verified), 158 tests OK, uat_paths mean 1.68.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 148K | 1 news item (Deep Fission NRC settlement) | yes |
| politics | 149K | 0 records; absence -> 1 docket correction | yes, via absences |

~297K agent tokens for 1 news item and 1 correction.

## 2026-12-13 daily refresh (odd-day Sunday: news, deals, vendors, politics)

Deploy check exit 0 (live site matches e005b9d). No refresh PR was open (#46 merged 12-12), so this run opened
`refresh/2026-12-13`. The watcher's 9 candidates were all handled or out of band, but a main-session search of the ANS
feed found the 12-09 Texas TANDF first-round grants (14 projects, ~$345M; four microreactor-class awards of up to
$7,873,700 each). The news lane filed it and found TANEO's own award PDF on govdelivery (the governor's release URL
404s to curl and Playwright); the main session dropped Terrestrial (no power rating, IMSR out of band) and added the
PDF's JBSA plan (up to 3 MWe, expandable to ~10 MWe, Unit 1 in 2028/29). The Texas HB 14 policy row got a hand-added
sentence on the first awards, cited to ANS. Gates: verify_quotes MISMATCH 0 (1160 cache-verified), 158 tests OK.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 149K | 1 news item (Texas TANDF awards) | yes |
| deals | 137K | 0 records | no |
| vendors | 142K | 0 records | no |
| politics | 159K | 1 confirmation (PJM EL25-49 rehearing) | marginal |

~587K agent tokens for 1 news item and 1 policy update.

## 2026-12-14 daily refresh (even-day Monday: news, politics, applications)

Deploy check exit 0 (live site matches e005b9d). Committed onto the rolling `refresh/2026-12-13` branch (PR #47, 1 day
old, no merge). The watcher's 7 candidates were all handled or out of band, and five main-session searches found no
in-band event after 12-09, so per the 12-01 and 12-13 notes deals, vendors, costs and ideas were skipped; applications
ran because news (TANDF) had shipped since its last run. The news lane found two items the earlier runs missed: the
12-01 Natura-BWXT HALEU fuel contract and Hadron's 12-10 North Charleston HQ incentives. The main session rewrote the
Hadron prose (the January 2027 unit is a one-third-scale non-nuclear demonstrator, not a reactor) and swapped a dead
investing.com source for the PR Newswire original. Gates: verify_quotes MISMATCH 0 (1164 cache-verified), 158 tests OK,
phone mean 1.70.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 169K | 2 news items (Natura-BWXT fuel, Hadron HQ) | yes |
| politics | 144K | 0 records | no |
| applications | 160K | 0 records (3 rows re-read, all consistent) | no |

~473K agent tokens for 2 news items.

## 2026-12-15 daily refresh (odd-day Tuesday: news, politics)

Deploy check exit 0 (live site matches e005b9d). Committed onto the rolling `refresh/2026-12-13` branch (PR #47, 2 days
old, no merge). The watcher's 5 candidates were all shipped or out of band (the DCD "Brookfield's Radiant" item is a
data-center business, not Radiant Industries), and three main-session searches (one extended) found no in-band event
after 12-10, so per the 12-01 note only news and politics ran. Both filed 0 records. Gates on shipped data:
verify_quotes MISMATCH 0 (1164 cache-verified), 158 tests OK. No data files changed; only the pass dir is committed.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 141K | 0 records | no |
| politics | 141K | 0 records (every rule its check step names sits in the excluded `licensing` group) | no |

~283K agent tokens for 0 records.

## 2026-12-16 daily refresh (even-day Wednesday: news, politics, deals, vendors)

Deploy check exit 0 (live site matches e005b9d). Committed onto the rolling `refresh/2026-12-13` branch (PR #47, 3 days
old, merge gate run). The RSS watcher caught POWER's same-day report that Radiant's Kaleidos reached zero-power criticality
at INL's DOME; the main session read POWER and Radiant's own release in headless Playwright (curl got the nav shell),
cached both, filed the lead to the news lane, and hand-corrected the `radiant` vendor row and the `dome` opportunity row.
Applications, costs and ideas skipped (12-06 note: the applications rows were swept 12-14 and only today's event, already
handled, has shipped since). Gates: verify_quotes MISMATCH 0 (1169 cache-verified), 158 tests OK.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 124K | 1 news item (Kaleidos criticality) | yes |
| politics | 164K | 2 confirmations (licensing: Part 57 still proposed, Part 53 final) | marginal |
| deals | 154K | 1 confirmation (canada-src); Janus citation concern overruled | no |
| vendors | 150K | 0 records | no |

~592K agent tokens for 1 news item and 2 hand corrections.

## 2026-12-17 daily refresh (odd-day Thursday: news, politics, deals, vendors)

Deploy check exit 0 (live site matches 2512151). No open refresh PR (#47 merged 12-16), so this run opened
`refresh/2026-12-17`. The RSS watcher caught POWER's same-day report that DOE authorized Valar's Ward 250 for
unrestricted operations within its approved safety basis; the main session read it in headless Playwright, cached it,
filed it to the news lane and hand-updated the `valar-ward250` vendor row (first electricity 2026-07-01, the 12-17
authorization, and the 30 MW NVIDIA AI-factory exploration replacing "not re-checked"). Gates: verify_quotes MISMATCH 0
(1174 cache-verified), 158 tests OK, uat_paths mean 1.69 (baseline).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 128K | 1 news item (Valar unrestricted operations); one overstated clause fixed by hand | yes |
| politics | 160K | 0 records; flagged FERC EL25-49 `status: proposed` (left as an editorial call) | no |
| deals | 147K | 0 records | no |
| vendors | 151K | 1 confirmation (antares 2028) | no |

~586K agent tokens for 1 news item, 1 confirmation and 1 hand correction.

## 2026-12-18 daily refresh (even-day Friday: news, politics, applications, costs, ideas)

Deploy check exit 0 (live site matches 2512151). Committed onto the rolling `refresh/2026-12-17` branch (PR #48, 1 day
old, no merge). The watcher's 5 candidates and three main-session searches found no in-band event after 12-17 (NRC's
R-50 Part 70 target date was today; no decision found). Deals and vendors were skipped (ran 12-17 on a quiet day, per the
12-01 note); applications ran because news shipped since its 12-14 run; costs and ideas had not run since 12-08.
Main session verified the BlueCore 10 MWe figure on the WNN page (curl), and rewrote the AB 2647 docket's prose: the
agent had shipped "the sources disagree on the deadline, so confirm it against the chaptered text" inside `what_it_says`;
the ANS page gives January 1, 2028, and the governor's page (headless Playwright) carries the assessment line. Dockets
and Applications intro counts re-counted (23, 35). Gates: verify_quotes MISMATCH 0 (1177 cache-verified), 158 tests OK,
uat_paths mean 1.69 (baseline).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 134K | 0 records | no |
| applications | 177K | 1 application (Port of Long Beach / BlueCore 10 MWe, July 2026, missed until now) | yes |
| politics | 166K | 1 docket (California AB 2647, signed 2026-09-30); prose fixed by hand | yes |
| costs | 125K | 0 records | no |
| ideas | 133K | 0 records | no |

~735K agent tokens for 1 application and 1 docket, both gap-fills from months back.

## 2026-12-19 daily refresh (odd-day Saturday: news, politics, deals, vendors)

Deploy check exit 0 (live site matches 2512151). Committed onto the rolling `refresh/2026-12-17` branch (PR #48, 2 days
old, no merge). The watcher surfaced DOE-NE's MARVEL criticality release (12-18), the day's only in-band event; two
main-session searches found no NRC decision on Radiant's R-50 Part 70 license (target was 12-18). Main session rewrote
the MARVEL item's prose (the agent called the zero-power run a "licensing test"; DOE says it validates reactor physics),
updated the `inl-marvel-desalination` segment timeline, and hand-applied the DOE pilot row beyond the spliced status:
timeline adds Radiant (DOE's "sixth DOE-authorized advanced reactor", 12-16), `reactors_critical_2026` 5 -> 6, and
Deployable Unity's date 07-01 -> 06-30 (criticality per POWER; 07-01 is the announcement, as the news row already says).
Pennsylvania Act 37 (HB 2017; micro reactor definitions and fee structure) surfaced in the politics lane's notes; the
sponsor's release confirms it, but its signing date and enacted definition need the enacted text, so it is left as a lead.
Gates: verify_quotes MISMATCH 0 (1184 cache-verified), 158 tests OK, uat_paths mean 1.69 (baseline).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 136K | 1 news item (MARVEL zero-power criticality, 12-17); prose fixed by hand | yes |
| politics | 153K | 0 records (named PA Act 37 as out of window) | partly |
| deals | 151K | 1 correction (DOE pilot five -> six critical), 2 confirmations | yes |
| vendors | 152K | 1 correction (eVinci NCERC zero-power testing done Aug 2026) | yes |

~592K agent tokens for 1 news item and 2 corrections.

## 2026-12-20 daily refresh (even-day Sunday: news, politics, deals, vendors)

Deploy check exit 0 (live site matches 2512151). Committed onto `refresh/2026-12-17` (PR #48). Costs and ideas skipped
(weekend rule); applications skipped because the only news since its 12-18 run (MARVEL) was already applied to its segment
row. Three main-session searches found no new event and no NRC decision on Radiant's R-50 license. The news lane found
Antares's $465M Series D (announced 2026-12-14), missed by the watcher and by every run since. The main session read both
pages by curl, dropped the agent's "three R1 units at Fort Bragg" (on neither page), rewrote why_it_matters from SatNews's
dated steps, and added a Series D milestone to the antares vendor row. Gates: verify_quotes MISMATCH 0 (1187 cache-verified),
158 tests OK, uat_paths mean 1.69 (baseline).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 156K | 1 news item (Antares Series D); prose fixed by hand | yes |
| politics | 152K | 1 confirmation (TBPP fuel mix) | partly |
| deals | 131K | 0 records | no |
| vendors | 140K | 0 records | no |

~579K agent tokens for 1 news item and 1 confirmation.

## 2026-12-21: daily refresh (Haiku lanes, Opus 5.5 main session)

Odd day: news, politics, deals, vendors, 2 at a time (the agent hook's cap). The Federal Register API gave the day's one event, DOE's
proposed part 835 rule; the main session read the full text and rewrote the politics lane's item. The main session also
corrected MARVEL's output in segments from "up to 20 kWe" to about 10 kWe (POWER, ANS). Gates: verify_quotes MISMATCH 0,
full test suite exit 0, uat_paths mean 1.70 (baseline 1.69; same taps and swipes budget, 0 swipes).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 143K | 0 records | no |
| politics | 227K | 1 news item, rewritten by hand | yes |
| deals | 180K | 0 records, 0 fetches | no |
| vendors | 148K | 0 records | no |

~698K agent tokens for 1 news item.

## 2026-12-22: daily refresh (Haiku lanes, Opus 5.5 main session)

Even-day Tuesday, news and politics only: the watcher's two candidates were out-of-band SMRs, and main-session searches plus the
Federal Register API found no in-band event after 12-21, so deals, vendors, applications, costs and ideas were skipped (12-01 and
12-06 notes). The news lane found Deep Fission's 12-18 $100M at-the-market sales agreement; the main session read the 424B5 by curl
(generic SEC UA), cached it, and rewrote the prose from the filing. The politics lane's one docket duplicated the shipped
Appalachian Power Joshua Falls row under a new id and was dropped. Gates: verify_quotes MISMATCH 0, full test suite exit 0
(158 tests), uat_paths mean 1.70 (baseline 1.69, 0 swipes). PR #49 is 1 day old, so no merge.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 149K | 1 news item, prose tightened by hand | yes |
| politics | 159K | 1 duplicate docket, dropped | no |

~308K agent tokens for 1 news item.

## 2026-12-23: daily refresh (Haiku lanes, Opus 5.5 main session)

Odd day: news, deals, vendors, politics (2 at a time under the agent cap). The watcher's one in-band lead was BWXT's Lynchburg
TRISO expansion (WNN and POWER, 12-23); the news lane filed it and the main session read POWER in Playwright, cached both pages and
rewrote why_it_matters (the lane had written "adds no fuel supply before 2028", which the page does not say). Deals confirmed
canada-src (SRC's own FAQ). The vendors lane doubted Valar's "10 kWt output on June 22"; the row's cached ANS source says exactly
that, so no check. Politics found nothing new. Gates: verify_quotes MISMATCH 0, full test suite exit 0 (158 tests), uat_paths mean
1.69 (baseline 1.69, 0 swipes). PR #49 is 2 days old, so no merge.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 157K | 1 news item (BWXT TRISO), prose edited | yes |
| deals | 153K | 1 confirmation | marginal |
| vendors | 145K | 0 records | no |
| politics | 129K | 0 records | no |

~584K agent tokens for 1 news item.

## 2026-12-24: daily refresh (Haiku lanes, Opus 5.5 main session)

Even day: all seven lanes, 2 at a time under the agent cap. PR #49 merged 12-23, so this run opened `refresh/2026-12-24`;
check_deploy exit 0 before starting. Watcher (3 leads: Kairos-Omterra, Vistra-Amazon-X-energy) and main-session searches found no
in-band event. Politics found the licensing row's Part 57 line said "for reactors of 100 MWe or less"; the Federal Register text
sets eligibility by a dose value and a fuel cap and says it is not defining reactors by power level, so the main session applied the
correction by hand (integrate drops `unsupported`) and added the FR page as the row's first fetched source. Applications filed 3
rows: Tillman-NANO KRONOS framework shipped (compute-industry); a 2024 Blockfusion MOU whose 23-month term had lapsed and a 50 MWth
Steady Energy MOU were held. Costs confirmed 2 rows. Gates: verify_quotes MISMATCH 0, full test suite exit 0 (158 tests), uat_paths
mean 1.69 (baseline 1.69, 0 swipes). PR is new, so no merge.

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 146K | 0 records | no |
| deals | 136K | 0 records | no |
| vendors | 143K | 0 records | no |
| politics | 179K | 1 correction (Part 57 scope) | yes |
| applications | 173K | 1 application shipped, 2 held | yes |
| costs | 143K | 2 confirmations | marginal |
| ideas | 136K | 0 records | no |

~1.06M agent tokens for 1 correction and 1 application.

## 2026-12-25: daily refresh (Haiku lanes, Opus 5.5 main session)

Odd day (Christmas): news, politics, deals, vendors, 2 at a time under the agent cap. check_deploy exit 0 before starting; PR #50
is 1 day old, so no merge. Watcher (3 leads, all out of band), two main-session searches and the Federal Register API found no
in-band event after 12-22. The politics lane's absences named BAAJA (H.R. 2347), the federal permitting law with an NRC licensing
title, as unverified; the main session confirmed the 2026-12-03 signing on the White House notice and Section 1501 (no mandatory
uncontested hearings) on Orrick, cached both, and shipped it as news three weeks late. Deals filed 3 checks: Janus and NANO-Supermicro
confirmed; its JBSA "2028 is wrong" (KSAT quotes 2029) was overruled because Antares's own statement in the cached POWER article
says "by 2028 or earlier", and that page was added to the row. Gates: verify_quotes MISMATCH 0, full test suite exit 0 (158 tests),
uat_paths mean 1.69 (baseline 1.69, 0 swipes).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 135K | 0 records | no |
| politics | 171K | 0 records; BAAJA in absences | yes (the absence was the day's item) |
| deals | 163K | 2 confirmations, 1 overruled | marginal |
| vendors | 135K | 0 records | no |

~604K agent tokens for 1 news item (main-session sourced from an absence) and 1 added source.

## 2026-12-26: daily refresh (Haiku lanes, Opus 5.5 main session)

Even day, but a Saturday (Boxing Day): news, politics, deals, vendors only; applications, costs and ideas skipped per the
2026-11-14 weekend and 2026-12-06 notes. check_deploy exit 0 before starting; PR #50 is 2 days old, so no merge. Watcher (3 leads,
all out of band), two main-session searches and the Federal Register API found no in-band event. The news lane found NANO's
2026-12-23 release (NRC finished the KRONOS draft safety evaluation early; final safety evaluation now targeted for May 2027), but
its quote was StockTitan's AI summary, not the release: the main session read the release text on the same page in Playwright,
replaced the quote with the release's own sentence, added the draft environmental review's slip to March 2027, cached the page, and
carried the milestone to the uiuc-kronos-mmr segment and uiuc-kronos site rows. The politics lane's only check was on `licensing`,
which its prompt excluded; removed. Gates: verify_quotes MISMATCH 0, full test suite exit 0 (158 tests), uat_paths mean 1.69
(baseline 1.69, 0 swipes).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 143K | 1 news item (quote replaced by main session) | yes |
| politics | 134K | 1 check, on an excluded row; removed | no |
| deals | 142K | 0 records | no |
| vendors | 142K | 0 records | no |

~561K agent tokens for 1 news item and 2 row updates.

## 2026-12-27: daily refresh (Haiku lanes, Opus 5.5 main session)

Odd day, a Sunday after Christmas: news and politics only. The watcher (3 leads, all out of band), two main-session searches
and the Federal Register API all came back empty, so the 2026-12-01 quiet-day note applies. check_deploy exit 0 before
starting. Both lanes filed 0 records. The politics lane's absences named the FY2027 NDAA's transportable-microreactor
provision; the White House briefings index (curl-readable) shows December's only bill signing is H.R. 11270 (farm bill,
12-23), so the NDAA is not law yet. Merge-gate review of PR #50 (3 days old) found one defect: the segments intro still said
"35 named projects" after the 12-24 Tillman row made 36. Fixed. Gates: verify_quotes MISMATCH 0, full test suite exit 0
(158 tests), uat_paths mean 1.69 (baseline 1.69, 0 swipes).

| agent | tokens | result | worth it |
|---|---|---|---|
| news | 159K | 0 records | no |
| politics | 151K | 0 records | no |

~310K agent tokens for 0 records; the review fix came from the main session.

## 2026-12-28: daily refresh (Haiku lanes, Opus 5.5 main session)

Watcher and main-session searches empty, so news, politics and applications only. 0 news; 2 corrections: California SB 978 died ("From committee without further action", 11/30/26, Legislature history read in Playwright) and NASA LR-1 now launch-ready by December 2030 (ANS 2026-11-24). 3 applications held (two above band; Los Alamos County belongs with the utilities sector tab). Gates: verify_quotes MISMATCH 0, 158 tests OK. ~457K agent tokens. Run cut short by a usage limit: uat_paths not run, REFRESH.md Learned not updated.

## 2026-12-29: daily refresh (Haiku lanes, Opus 5.5 main session)

Odd day: news, deals, vendors and politics. The watcher found 2 candidates (Kairos Omterra turbines, Vistra-Amazon X-energy 960 MW), both out of band. Main-session searches (late-December microreactor news, the Radiant Part 70 decision, FY2027 NDAA signing) found nothing in band. 0 news, 0 corrections; 1 confirmed (canada-src cancellation, SRC FAQ read verbatim in the browser pane after a 403). Leads held: Antares rebuilding Mark-0 as a non-nuclear test stand (ANS 12-23 roundup, no primary page). Local main had diverged from a rewritten origin/main and was reset. Gates: verify_quotes MISMATCH 0, tests exit 0. ~685K agent tokens. Deploy check exit 0 (a7f2c0a).

## 2026-12-30: daily refresh

Even day: news, politics, deals, vendors, costs and ideas. Applications skipped under the 12-06 rule (no news shipped since its 12-28 run). The watcher found 2 candidates, both out of band; the Federal Register API and the White House's list of 103 bills signed 12-30 held nothing nuclear. The lanes filed 0 items and 1 confirmation (Radiant full power still open). 1 news, 1 correction, both main-session: the Louisiana PSC adopted its LANE rule 4-1 on 2026-10-22, found from a politics-lane absence and read in the Commission's transcript. Gates: verify_quotes MISMATCH 0 (1,214 checked, 201 not in cache), 159 tests OK, uat_paths mean 1.70. ~950K agent tokens. Deploy check exit 0 (a7f2c0a).

## 2026-12-31: daily refresh

Odd day: news, politics, deals and vendors. The watcher found 2 candidates, both out of band. The lanes filed 1 item (Oklo-Lightbridge MOU, dropped: its own prose says it supplies no 1-20 MW reactor), 3 confirmations and 1 upheld correction. 4 news, all main-session: Aalo's test reactor in temporary layup, Antares rebuilding Mark-0 as a non-nuclear test stand, graphite machining equipment for Terra Innovatum, and Aalo's executive hires. 1 correction: the policy row "No battery major has signed a nuclear pairing" missed Energy Vault and NuCube (January 2025); the Aalo-Crusoe timeline and two vendor rows were updated from the same ANS page. Gates: verify_quotes MISMATCH 0 (1,224 checked, 201 not in cache), 159 tests OK, uat_paths mean 1.70. ~675K agent tokens. Deploy check exit 0 (a7f2c0a). PR #53 is 2 days old, so not merged.

## 2027-01-01: daily refresh

Odd day: news, politics, deals and vendors. The watcher found 2 candidates, both out of band; the Federal Register API had nothing on microreactors since 12-28. The lanes filed 0 items and 3 checks: Eielson and Oklo-Switch confirmed, and a Texas Backup Power Package "unsupported" that was overruled, with the row's wording narrowed to what its source says. 1 news, main-session: the Army Corps moved the deadline for the $114.5 million Eielson reactor hookup to January 12, found from a deals-lane absence and confirmed in the SAM.gov amendment history. Gates: verify_quotes MISMATCH 0, 159 tests OK, uat_paths mean 1.71. ~650K agent tokens. Deploy check before the run exit 0 (a7f2c0a).
