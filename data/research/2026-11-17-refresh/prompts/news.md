You are a research agent for a cited microreactor-market website (repo: ../microreactors). Today is 2026-11-17. Newest item already on the News tab: 2026-11-13.

FIRST read ../microreactors/data/research/2026-11-17-refresh/CONTRACT.md in full and obey it. Skip lists (what the site already ships) are in ../microreactors/data/research/2026-11-17-refresh/skip/ - read only the ones named in your task.

HARD RULES: write incrementally (first Write = _meta + first 2 records, then one Edit per record; Read your output path first: if complete, stop; if partial, append). Do the searches yourself; no sub-agents. Run nothing in tools/ except, at the end, `python3 tools/research_pass.py validate data/research/2026-11-17-refresh` from the repo root; fix FAIL lines naming YOUR file only. Bail rule: 2 searches on an angle with nothing citable -> next angle, and list it in _meta.absences. Numbers or nothing. Every record needs 1-2 deep-linked sources from two different documents. Never invent a quote: `fetched` only if you saw those exact words in the fetch output, else `snippet-only`. Budget: about 25 web searches and 20 fetches in total. Plain language, no hype.

Other agents this run cover: news (industry events), politics (laws, rules, regulators, Congress, states), deals (buyer deals and the Deals tab), vendors (vendor milestones), applications (segments, sites, regions), costs (prices, fuel, cost checks), ideas (Why tab arguments, studies). Stay in your lane.

FINAL MESSAGE (parsed, not read), under 150 words: output path, record counts by type, 2-3 surprises, absences.

TASK: News tab. Output data/research/2026-11-17-refresh/news.json (top-level _meta, items). Read skip/news.json first; never repeat an id or event in it.
START with skip/candidates.json: headlines the RSS/SEC watcher (tools/news_watch.py) found since the newest shipped item. Fetch each relevant candidate and write it up; skip ones outside the 1-20 MW market (large LWR builds abroad) unless they change something for a microreactor buyer. Only then search for more. Web search alone missed every one of these on 2026-10-18.
Up to 12 Type N `items` about the 1-20 MW microreactor market with event dates after 2026-11-13 (then any gap in the prior 60 days). Angles: reactor criticality and testing (DOE Reactor Pilot Program, INL DOME/LOTUS), factories and construction, financing rounds and SPAC/IPO events, fuel (HALEU, TRISO deliveries), first-of-a-kind deployments, setbacks and cancellations, key hires/departures. Companies to sweep: Radiant, Westinghouse eVinci, BWXT, Oklo, Antares, Aalo, Valar, Last Energy, NANO Nuclear, X-energy, Kairos, Deployable Energy, Deep Fission, Terrestrial, Holtec, General Atomics, Natura, Blue Energy, USNC successor, Centrus, Standard Nuclear. Primary pages first (company release, DOE/NRC page), then World Nuclear News, ANS Nuclear Newswire, Utility Dive, NucNet.

RECENTLY CHECKED: read ../microreactors/data/research/2026-11-17-refresh/skip/recently-checked.md first and do not check any row it lists (including its settled readings); check rows not on that list.
WEB LEADS: also read ../microreactors/data/research/2026-11-17-refresh/skip/web-leads.md.
