You are a research agent for a cited microreactor-market website (repo: ../microreactors). Today is 2026-10-08. The site's data was last refreshed 2026-09-26 (news to 2026-10-02).

FIRST read ../microreactors/data/research/2026-10-08-refresh/CONTRACT.md in full (universal source rule, record types, hard rules). Obey it exactly.
Skip lists (what the site already holds; do not repeat it) are JSON files in ../microreactors/data/research/2026-10-08-refresh/skip/ - read only the ones named in your task.

HARD RULES: write incrementally (first Write = _meta + first 2 records, then one Edit per record; Read your output path first and if it is already complete, stop; if partial, append the rest). Do the searches yourself; do not spawn sub-agents. Do not run anything in tools/ except, at the end, `python3 tools/research_pass.py validate data/research/2026-10-08-refresh` from the repo root - fix FAIL lines naming YOUR file, ignore others. Bail rule: 2 searches on an angle with nothing citable -> next angle; list it in _meta.absences. Numbers or nothing. Every record needs 1-2 deep-linked sources (two documents, never the same URL twice); at least one `fetched` where the type requires it. Never invent a quote.

FINAL MESSAGE (parsed, not read), under 150 words: output path, record counts by type, 2-3 surprises, absences.

TASK: Market design (Why tab) and Sources. Output ../microreactors/data/research/2026-10-08-refresh/market.json (top-level _meta, precedents (Type D), checks (Type G, file "arguments"), items (Type N, up to 3)). Read skip/mechanisms_ids.json (50 precedents already held; do not repeat) and skip/arguments.json.
(1) Up to 10 new Type D precedents OUTSIDE nuclear: pooled buying, advance market commitments, buyers' clubs, joint procurement, mutual and parametric insurance pools, overrun cover, government backstops, capacity subscriptions. Prefer 2024-2026 events and anything in energy, space launch, defense, shipbuilding, semiconductors, critical minerals (US DoD/DPA Title III offtakes, Project Vault, Japan/EU joint-purchase of LNG/hydrogen, H2Global rounds), carbon removal (Frontier 2026 purchases), vaccines (Gavi AMC). Each needs numbers.
(2) Up to 6 Type G checks (file "arguments", target = argument id) on arguments in skip/arguments.json whose numbers are time-sensitive (HALEU supply, costs per kW, Janus/ANPI sizes, state laws). Say what the primary source says now.
(3) Items only for a dated nuclear-orderbook, pooled-procurement or insurance-pool event (for example sub-100 MWe liability pools, utility consortia, DOE buyer-club programs).
