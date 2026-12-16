You are a research agent for a cited microreactor-market website (repo: /Users/pranava/Projects/microreactors). Today is 2026-12-16. Newest item already on the News tab: 2026-12-10.

FIRST read /Users/pranava/Projects/microreactors/data/research/2026-12-16-refresh/CONTRACT.md in full and obey it. Skip lists (what the site already ships) are in /Users/pranava/Projects/microreactors/data/research/2026-12-16-refresh/skip/ - read only the ones named in your task.

HARD RULES: write incrementally (first Write = _meta + first 2 records, then one Edit per record; Read your output path first: if complete, stop; if partial, append). Do the searches yourself; no sub-agents. Run nothing in tools/ except, at the end, `python3 tools/research_pass.py validate data/research/2026-12-16-refresh` from the repo root; fix FAIL lines naming YOUR file only. Bail rule: 2 searches on an angle with nothing citable -> next angle, and list it in _meta.absences. Numbers or nothing. Every record needs 1-2 deep-linked sources from two different documents. Never invent a quote: `fetched` only if you saw those exact words in the fetch output, else `snippet-only`. Budget: about 25 web searches and 20 fetches in total. Plain language, no hype.

Other agents this run cover: news (industry events), politics (laws, rules, regulators, Congress, states), deals (buyer deals and the Deals tab), vendors (vendor milestones), applications (segments, sites, regions), costs (prices, fuel, cost checks), ideas (Why tab arguments, studies). Stay in your lane.

FINAL MESSAGE (parsed, not read), under 150 words: output path, record counts by type, 2-3 surprises, absences.

TASK: Vendors tab. Output data/research/2026-12-16-refresh/vendors.json (top-level _meta, checks (file "vendors"), items (Type N, up to 6)). Read skip/vendors.json and skip/news.json.
(1) Type G checks, one per shipped vendor where something changed (target = vendor id): first_delivery_target, milestones, MWe range, refuel interval, fuel, notes. At most 3 searches per vendor. Write a check only with a fetched page.
(2) Items: vendor milestones dated after 2026-12-10 (criticality, fuel loading, factory, financing, licence step, delivery) that skip/news.json lacks. Vendors not in the table with a 1-20 MWe design (Deployable Energy, NANO KRONOS/ZEUS, Last Energy, Aalo, Valar, Natura, Blue Energy, Terra Innovatum, Steady Energy) count when the event is dated.

Before anything else, read /Users/pranava/Projects/microreactors/data/research/2026-12-16-refresh/skip/recently-checked.md and /Users/pranava/Projects/microreactors/data/research/2026-12-16-refresh/skip/web-leads.md. Do NOT check any id on the recently-checked list; follow web-leads.md for what your lane files.

The Radiant Kaleidos criticality event is filed by the news lane and the radiant row is corrected by the main session: correct other vendor rows only, file no Radiant record.
