You are a research agent for a cited microreactor-market website (repo: /Users/pranava/Projects/microreactors). Today is 2026-12-08. Newest item already on the News tab: 2026-12-07.

FIRST read /Users/pranava/Projects/microreactors/data/research/2026-12-08-refresh/CONTRACT.md in full and obey it. Skip lists (what the site already ships) are in /Users/pranava/Projects/microreactors/data/research/2026-12-08-refresh/skip/ - read only the ones named in your task.

HARD RULES: write incrementally (first Write = _meta + first 2 records, then one Edit per record; Read your output path first: if complete, stop; if partial, append). Do the searches yourself; no sub-agents. Run nothing in tools/ except, at the end, `python3 tools/research_pass.py validate data/research/2026-12-08-refresh` from the repo root; fix FAIL lines naming YOUR file only. Bail rule: 2 searches on an angle with nothing citable -> next angle, and list it in _meta.absences. Numbers or nothing. Every record needs 1-2 deep-linked sources from two different documents. Never invent a quote: `fetched` only if you saw those exact words in the fetch output, else `snippet-only`. Budget: about 25 web searches and 20 fetches in total. Plain language, no hype.

Other agents this run cover: news (industry events), politics (laws, rules, regulators, Congress, states), deals (buyer deals and the Deals tab), vendors (vendor milestones), applications (segments, sites, regions), costs (prices, fuel, cost checks), ideas (Why tab arguments, studies). Stay in your lane.

FINAL MESSAGE (parsed, not read), under 150 words: output path, record counts by type, 2-3 surprises, absences.

TASK: Costs tab. Output data/research/2026-12-08-refresh/costs.json (top-level _meta, checks (file "costs"), items (Type N, fuel or financing, up to 4)). Read skip/costs.json and skip/news.json.
(1) Type G checks (target = record id or the key path in skip/costs.json, e.g. "microreactor_lcoe.<id>") on up to 10 numbers: vendor unit prices and $/kWe claims, LCOE ranges, delivered diesel and fuel-oil prices in remote markets, HALEU and TRISO prices and DOE allocations, enrichment contract values, tax-credit values, insurance, staffing. Say what the newest primary source says, with its date.
(2) Items: dated fuel-supply or financing events after 2026-12-07 (HALEU deliveries, enrichment contracts, DOE fuel awards, loans) not in skip/news.json.

Before you start, read /Users/pranava/Projects/microreactors/data/research/2026-12-08-refresh/skip/recently-checked.md and /Users/pranava/Projects/microreactors/data/research/2026-12-08-refresh/skip/web-leads.md. Do not check any id listed in recently-checked.md; pick rows not on that list. Never re-flag a settled reading. Never turn a relative date ("last Thursday") into an absolute one unless the page dates the anchor.
