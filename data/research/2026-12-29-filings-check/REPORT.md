# Filings check, 2026-12-29

The four files in `data/research/2026-09-09-orderbook-filings/` were captured in September and
never merged. Each claim was read again at its primary source before it shipped. The September
files are unchanged; this page records what replaced them.

## Wrong or out of date in the September files

| September claim | What the source says | Shipped in |
|---|---|---|
| Treasury has not published foreign-supplier thresholds for power plants; the only 2026 figure is 55% for storage | The statute sets them: 40% for a 2026 construction start, 45% in 2027, 50% in 2028, 55% in 2029, 60% from 2030 (26 U.S.C. 7701(a)(52)(B)(i)) | `costs.json` incentives |
| TRISO fabrication and enriched uranium count toward the cost ratio | Not established. The ratio counts manufactured products incorporated into the plant when construction is complete; the definition does not name nuclear fuel | `costs.json` incentives |
| Part 57 would scale Price-Anderson cover to a facility's risk (from two law-firm notes) | NRC proposed no lower number. It considered one and would decide per joint application (91 FR 23679) | `mechanisms.json` |
| NEIL's builders' risk program reinsured Vogtle 3 and 4 | The site's own earlier notes credit a pool run by American Nuclear Insurers, a separate body. The claim is gone; the row now rests on NEIL's audited accounts | `mechanisms.json` |
| Aalo cut permitting time by 92% and saved $80 million a year | Both are forecasts in a Microsoft customer story. The 85% figure is about purchase orders | `policy.json` AI group |
| Project Prometheus was awarded $60 million | Selected for up to $60 million, subject to appropriations and negotiation | `policy.json` AI group |
| Janus is a $2.2 billion commitment | A ceiling. Later milestones are not obligated in advance and the Army described the five as chosen for negotiation | `mechanisms.json` |
| Dominion's Rider SMR is before the Virginia SCC | Approved 2025-07-29; updated costs approved 2026-07-10 in PUR-2025-00196 (SCC report RD731) | `dockets.json` |

## Wrong on the site until now

- The ARC Act row and the overrun-pool card said federal money was gated on three or more
  projects. S. 3814 has no such test.
- The FERC EL25-49 row stopped at the June 2026 order.

## New, not in the September files

- NRC final rule on designs already authorized by DOE or the military, 91 FR 67195, in force
  2026-11-25.
- Executive Order 14300 set 2026-11-23 as the deadline for a final Part 57 rule. None was found
  in the Federal Register by 2026-12-28.
- Eielson: the Army Corps opened bidding on 2026-12-18 to connect the planned reactor to the
  base (W911KB27RWP09), and its October notice gives 5 MWe and 45 MWt.
- The 2026 §45Y rate: 3.1 cents per kWh with the wage and apprenticeship rules, 91 FR 56942.

## Looked for and not found

- **Colorado (Buckley), Montana (Malmstrom), San Antonio (JBSA):** web searches on 2026-12-28 found
  no utility commission, city council or interconnection filing for the reactor. CPS Energy calls
  itself a partner at JBSA; no agreement or site is published. The commissions' own docket systems
  were not searched.
- **ERCOT, Haskell County:** no nuclear project in a county listing built from the November 2026
  queue report. ERCOT's own spreadsheet was not opened.
- **Alaska:** no Regulatory Commission docket on a microreactor turned up in web search.
- **FY2027 defense authorization act:** no Janus text confirmed. The House report's contents list a
  section on a transportable microreactor (Sec. 315); its text was not read.

## Not verified

- The Air Force's Eielson FAQ. The base website refused the page.
- The final orders in the Virginia cases. The SCC docket site does not allow automated reading, so
  the dates come from the SCC's report to the Governor of 2026-10-30.
- Whether nuclear fuel counts in the foreign-supplier ratio.
- The case number of Appalachian Power's November 2026 recovery request.
