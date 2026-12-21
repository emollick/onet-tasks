# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FY27\_database\_requests\_estimates.xlsx

[Open the file](output/FY27_database_requests_estimates.xlsx) · Excel workbook, 292 KB

**Sheet: Summary**

| FY27 database requests: what each one takes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every number on this page is a formula. Change the yellow cells on Inputs and it all moves. |   |   |   |   |   |   |
|   | PR-26-011 | PR-26-014 | PR-26-012 | PR-26-017 | Our plan (first three) | Where it comes from |
| Request | Detention and dwell time | Tank test dates and trailer cost | Driver scorecard and "OK to drive" | Load and lane profitability |   |   |
| What we would do | Approve | Approve | Approve | Hold |   |   |
| Order | 1 | 2 | 3 | 4 |   |   |
| Hours, approval through go-live | 775.6 | 414.68 | 642.04 | 749.84 | 1832.32 | Request tabs |
| Hours, 60 days after go-live | 93.072 | 49.7616 | 77.0448 | 89.9808 | 219.878 | History, part 3 |
| Our labor | 63756 | 31599.4 | 51752.6 | 61304 | 147108 | Hours x loaded rates |
| Licence, setup and other one-time purchases | 29588 | 0 | 0 | 0 | 29588 | Purchases |
| First 12 months of running cost | 13416 | 0 | 0 | 0 | 13416 | Purchases |
| Estimate | 106760 | 31599.4 | 51752.6 | 61304 | 190112 |   |
| Contingency | 7650.72 | 3791.93 | 6210.31 | 7356.48 | 17653 | Share of labor on Inputs, worked on History |
| Amount to approve (017: price if funded) | 114500 | 35400 | 58000 | 68700 | 207900 | Rounded up to the next \$100 |
| capital | 71331.6 | 26261.9 | 44908.6 | 53608.4 | 142502 | ASC 350-40, before ASU 2025-06. Accounting to review |
| expense | 43168.4 | 9138.12 | 13091.4 | 15091.6 | 65397.9 |   |
| Running cost, year 2 | 13416 | 0 | 0 | 0 | 13416 | Operating budget, not the pool |
| Running cost, year 3 | 13416 | 0 | 0 | 0 | 13416 |   |
| Price if it were the only one approved | 114411 | 69417.2 | 128651 | 153019 |   | With contingency. Nothing shared |
| The pool | 220000 | less our plan | 207900 | 12100 | left over |   |
| All four, in this order | 276600 | against the pool | 220000 | -56600 | short |   |
| Dates |   |   |   |   |   |   |
| Release | What goes live |   | Needed by | Promised go-live | Earliest by the arithmetic | Why that date |
| PR-26-011, release A | Redbed proof: arrive, depart, backup sheet |   | 2026-09-11 | 2026-09-04 | 2026-08-21 | Redbed's rule starts October 1, inside the fall freeze. September 11 is the last day we could go live, so this leaves one week in hand. |
| PR-26-014, release A | Tests due, past due, lookup |   |   | 2026-09-11 | 2026-09-04 | Last go-live day before the freeze, right behind Redbed. If time runs short this one waits until November 20. |
| PR-26-012, release A | Scorecard, expirations, underwriter page |   | 2026-12-18 | 2026-12-11 | 2026-11-20 | The underwriter wants it the week before Christmas. |
| PR-26-011, release B | Other customers, dwell reports, dispatch screen |   |   | 2027-01-15 | 2026-11-20 | After the freeze and behind Lori's December date. |
| PR-26-014, release B | Cost per trailer, outside shops |   |   | 2027-02-12 | 2026-12-18 | Nothing depends on it. Goes when the people are free. |
| PR-26-012, release B | "OK to drive" screen, restricted lab data |   |   | 2027-03-19 | 2027-01-22 | Lab data waits until the restricted set is signed off. |
| PR-26-017 | Load and lane profitability (if funded) |   | 2027-02-01 | Not promised | 2027-04-23 | Not funded in our recommendation. Shown to answer the question. |
| Hours by person, our plan |   |   |   |   |   |   |
| Person | PR-26-011 | PR-26-014 | PR-26-012 | PR-26-017 | Our plan (first three) |   |
| Alexis Green | 244.328 | 150.732 | 305.111 | 274.815 | 700.171 |   |
| Dmitri Mills | 316.536 | 31.6536 | 94.9608 | 253.229 | 443.15 |   |
| Nadia Choi | 214.5 | 262.544 | 289.371 | 278.921 | 766.414 |   |
| Darnell Lee | 93.3084 | 19.5126 | 29.6418 | 32.856 | 142.463 |   |
| Total | 868.672 | 464.442 | 719.085 | 839.821 | 2052.2 |   |
| Checks | OK |   |   |   |   |   |
| Where things are |   |   |   |   |   |   |
| PR-26-011 to PR-26-017 | One tab per request: hours by type of work and person, dollars, running cost, dates |   |   |   |   |   |
| Schedule | Go-live dates and each person's work list |   |   |   |   |   |
| Options | Other mixes of requests, and the bridge from the first pass |   |   |   |   |   |
| Purchases, Storage | Licence choices, the second copy, TruTrack, disk space |   |   |   |   |   |
| Inputs, Assumptions | What you can change, and what we assumed |   |   |   |   |   |
| Components, History, Calendar, Timesheets | The parts list, what past projects took, working days, and the raw timesheets |   |   |   |   |   |

**Sheet: PR-26-011**

| PR-26-011  Detention and dwell time |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Asked for by Raymond Shaw. Hours, dollars, running cost and dates. |   |   |   |   |   |   |   |   |   |   |   |
| We would do this in two releases. First the Redbed proof, live by Friday, September 4. Then the other customers, the dwell reports and the dispatch screen after the fall freeze. |   |   |   |   |   |   |   |   |   |   |   |
| Changed from the request: no live second copy (see Purchases, part 4), one position a minute instead of every ten seconds (see Storage), and 24 months of dwell history, because TruTrack deletes anything older. |   |   |   |   |   |   |   |   |   |   |   |
| This request is first in line, so it carries the new server, its licence and TruTrack for everyone behind it. Three of its parts (driver master, status log, driver match) get built with release 012-A, which needs them first. |   |   |   |   |   |   |   |   |   |   |   |
| Type of work | Units | Hours each | Alexis | Dmitri | Nadia | Darnell | Total hours | Labor | Capital share | Capital | Expense |
| Source tables, TMS | 10 | 24.2 | 0 | 242 | 0 | 0 | 242 | 19118 | 1 | 19118 | 0 |
| Source tables, SQL Server | 0 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Dimension and match tables | 4 | 16 | 35.2 | 0 | 28.8 | 0 | 64 | 4627.2 | 1 | 4627.2 | 0 |
| Fact tables | 2 | 30 | 33 | 0 | 27 | 0 | 60 | 4338 | 1 | 4338 | 0 |
| Interfaces | 1 | 44 | 26.4 | 0 | 17.6 | 0 | 44 | 3238.4 | 1 | 3238.4 | 0 |
| Reports | 3 | 12 | 0 | 0 | 36 | 0 | 36 | 2088 | 1 | 2088 | 0 |
| Screens | 1 | 24 | 0 | 0 | 24 | 0 | 24 | 1392 | 1 | 1392 | 0 |
| History loads | 1 | 24 | 12 | 0 | 12 | 0 | 24 | 1704 | 0 | 0 | 1704 |
| Restricted data sets | 0 | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| New database server | 1 | 60 | 0 | 0 | 0 | 60 | 60 | 3720 | 1 | 3720 | 0 |
| Parts, total |   |   | 106.6 | 242 | 145.4 | 60 | 554 | 40225.6 |   | 38521.6 | 1704 |
| Requirements |   | 0.1 | 55.4 | 0 | 0 | 0 | 55.4 | 4653.6 | 0 | 0 | 4653.6 |
| Testing |   | 0.18 | 25.66 | 48.4 | 25.66 | 0 | 99.72 | 7467.32 | 1 | 7467.32 | 0 |
| Deployment and training |   | 0.06 | 0 | 0 | 9.972 | 23.268 | 33.24 | 2020.99 | 0.7138 | 1442.62 | 578.376 |
| Project management |   | 0.06 | 33.24 | 0 | 0 | 0 | 33.24 | 2792.16 | 0.8724 | 2435.95 | 356.212 |
| Approval through go-live |   |   | 220.9 | 290.4 | 181.032 | 83.268 | 775.6 | 57159.7 |   | 49867.5 | 7292.19 |
| Help for 60 days after go-live |   | 0.12 | 23.4276 | 26.136 | 33.468 | 10.0404 | 93.072 | 6596.31 | 0 | 0 | 6596.31 |
| All hours |   |   | 244.328 | 316.536 | 214.5 | 93.3084 | 868.672 | 63756 |   | 49867.5 | 13888.5 |
| Loaded rate |   |   | 84 | 79 | 58 | 62 |   |   |   |   |   |
| Labor by person |   |   | 20523.5 | 25006.3 | 12441 | 5785.12 |   | 63756 |   |   |   |
| Dollars |   |   |   |   |   |   |   |   |   |   |   |
| What | How it was worked |   |   |   |   |   |   |   | Amount | Capital | Expense |
| Our labor, approval through go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 57159.7 | 49867.5 | 7292.19 |
| Our labor, 60 days after go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 6596.31 | 0 | 6596.31 |
| Database licence | Standard edition, 4 two-core packs (Purchases, part 1) |   |   |   |   |   |   |   | 15480 | 15480 | 0 |
| Software Assurance, three years prepaid | Same order. Counts in full when bought |   |   |   |   |   |   |   | 11608 | 0 | 11608 |
| TruTrack setup | One time (Purchases, part 2) |   |   |   |   |   |   |   | 2500 | 0 | 2500 |
| TruTrack, first 12 months | \$6.50 x 172 tractors x 12 |   |   |   |   |   |   |   | 13416 | 0 | 13416 |
| Estimate |   |   |   |   |   |   |   |   | 106760 | 65347.5 | 41412.5 |
| Contingency | Labor only, 12%: the worst miss on our 12 finished projects (History, part 3) |   |   |   |   |   |   |   | 7650.72 | 5984.1 | 1666.62 |
| Rounding | Up to the next \$100 |   |   |   |   |   |   |   | 89.2988 | 0 | 89.2988 |
| Amount to approve |   |   |   |   |   |   |   |   | 114500 | 71331.6 | 43168.4 |
| Comes back to the committee above | 110% of the approved amount |   |   |   |   |   |   |   | 125950 |   |   |
| Estimate with contingency, before rounding |   |   |   |   |   |   |   |   | 114411 |   |   |
| Running costs |   |   |   |   |   |   |   |   |   |   |   |
|   | Year 1 |   | Year 2 | Year 3 | Three years |   |   |   |   |   |   |
| Outside running cost | 13416 |   | 13416 | 13416 | 40248 | Year 1 is in the amount above. Years 2 and 3 land in the operating budget. |   |   |   |   |   |
| Dates (Schedule) |   |   |   |   |   |   |   |   |   |   |   |
| Release | Starts |   | Work done by |   | Promised go-live |   | Needed by |   |   |   |   |
| 011-A  Redbed proof: arrive, depart, backup sheet | 2026-06-01 |   | 2026-08-19 |   | 2026-09-04 |   | 2026-09-11 |   |   |   |   |
| 011-B  Other customers, dwell reports, dispatch screen | 2026-09-25 |   | 2026-11-16 |   | 2027-01-15 |   |   |   |   |   |   |
| If this were the only request approved |   |   |   |   |   |   |   |   |   |   |   |
| Nothing shared, so it pays for every part it uses | Estimate with contingency, same unit hours, all its parts counted |   |   |   |   |   |   |   | 114411 |   |   |

**Sheet: PR-26-014**

| PR-26-014  Tank test dates and trailer cost |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Asked for by Marvin Stallworth. Hours, dollars, running cost and dates. |   |   |   |   |   |   |   |   |   |   |   |
| Test dates first, trailer cost second. The test-date half can go live before the fall freeze, because it runs on shop data and Nadia's time and needs only one TMS table. |   |   |   |   |   |   |   |   |   |   |   |
| Nothing changed from what Marvin asked for. The foremen clean up the three spreadsheets before we start. |   |   |   |   |   |   |   |   |   |   |   |
| Needs the new server that PR-26-011 pays for. |   |   |   |   |   |   |   |   |   |   |   |
| Type of work | Units | Hours each | Alexis | Dmitri | Nadia | Darnell | Total hours | Labor | Capital share | Capital | Expense |
| Source tables, TMS | 1 | 24.2 | 0 | 24.2 | 0 | 0 | 24.2 | 1911.8 | 1 | 1911.8 | 0 |
| Source tables, SQL Server | 7 | 12 | 0 | 0 | 84 | 0 | 84 | 4872 | 1 | 4872 | 0 |
| Dimension and match tables | 2 | 16 | 17.6 | 0 | 14.4 | 0 | 32 | 2313.6 | 1 | 2313.6 | 0 |
| Fact tables | 2 | 30 | 33 | 0 | 27 | 0 | 60 | 4338 | 1 | 4338 | 0 |
| Interfaces | 0 | 44 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Reports | 4 | 12 | 0 | 0 | 48 | 0 | 48 | 2784 | 1 | 2784 | 0 |
| Screens | 1 | 24 | 0 | 0 | 24 | 0 | 24 | 1392 | 1 | 1392 | 0 |
| History loads | 1 | 24 | 12 | 0 | 12 | 0 | 24 | 1704 | 0 | 0 | 1704 |
| Restricted data sets | 0 | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| New database server | 0 | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Parts, total |   |   | 62.6 | 24.2 | 209.4 | 0 | 296.2 | 19315.4 |   | 17611.4 | 1704 |
| Requirements |   | 0.1 | 29.62 | 0 | 0 | 0 | 29.62 | 2488.08 | 0 | 0 | 2488.08 |
| Testing |   | 0.18 | 24.238 | 4.84 | 24.238 | 0 | 53.316 | 3824.16 | 1 | 3824.16 | 0 |
| Deployment and training |   | 0.06 | 0 | 0 | 5.3316 | 12.4404 | 17.772 | 1080.54 | 0.7138 | 771.305 | 309.233 |
| Project management |   | 0.06 | 17.772 | 0 | 0 | 0 | 17.772 | 1492.85 | 0.8315 | 1241.25 | 251.6 |
| Approval through go-live |   |   | 134.23 | 29.04 | 238.97 | 12.4404 | 414.68 | 28201 |   | 23448.1 | 4752.91 |
| Help for 60 days after go-live |   | 0.12 | 16.5018 | 2.6136 | 23.574 | 7.0722 | 49.7616 | 3398.39 | 0 | 0 | 3398.39 |
| All hours |   |   | 150.732 | 31.6536 | 262.544 | 19.5126 | 464.442 | 31599.4 |   | 23448.1 | 8151.31 |
| Loaded rate |   |   | 84 | 79 | 58 | 62 |   |   |   |   |   |
| Labor by person |   |   | 12661.5 | 2500.63 | 15227.5 | 1209.78 |   | 31599.4 |   |   |   |
| Dollars |   |   |   |   |   |   |   |   |   |   |   |
| What | How it was worked |   |   |   |   |   |   |   | Amount | Capital | Expense |
| Our labor, approval through go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 28201 | 23448.1 | 4752.91 |
| Our labor, 60 days after go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 3398.39 | 0 | 3398.39 |
| Database licence | Standard edition, 4 two-core packs (Purchases, part 1) |   |   |   |   |   |   |   | 0 | 0 | 0 |
| Software Assurance, three years prepaid | Same order. Counts in full when bought |   |   |   |   |   |   |   | 0 | 0 | 0 |
| TruTrack setup | One time (Purchases, part 2) |   |   |   |   |   |   |   | 0 | 0 | 0 |
| TruTrack, first 12 months | \$6.50 x 172 tractors x 12 |   |   |   |   |   |   |   | 0 | 0 | 0 |
| Estimate |   |   |   |   |   |   |   |   | 31599.4 | 23448.1 | 8151.31 |
| Contingency | Labor only, 12%: the worst miss on our 12 finished projects (History, part 3) |   |   |   |   |   |   |   | 3791.93 | 2813.77 | 978.157 |
| Rounding | Up to the next \$100 |   |   |   |   |   |   |   | 8.6545 | 0 | 8.6545 |
| Amount to approve |   |   |   |   |   |   |   |   | 35400 | 26261.9 | 9138.12 |
| Comes back to the committee above | 110% of the approved amount |   |   |   |   |   |   |   | 38940 |   |   |
| Estimate with contingency, before rounding |   |   |   |   |   |   |   |   | 35391.3 |   |   |
| Running costs |   |   |   |   |   |   |   |   |   |   |   |
|   | Year 1 |   | Year 2 | Year 3 | Three years |   |   |   |   |   |   |
| Outside running cost | 0 |   | 0 | 0 | 0 | Year 1 is in the amount above. Years 2 and 3 land in the operating budget. |   |   |   |   |   |
| Dates (Schedule) |   |   |   |   |   |   |   |   |   |   |   |
| Release | Starts |   | Work done by |   | Promised go-live |   | Needed by |   |   |   |   |
| 014-A  Tests due, past due, lookup | 2026-06-10 |   | 2026-08-26 |   | 2026-09-11 |   |   |   |   |   |   |
| 014-B  Cost per trailer, outside shops | 2026-11-10 |   | 2026-12-14 |   | 2027-02-12 |   |   |   |   |   |   |
| If this were the only request approved |   |   |   |   |   |   |   |   |   |   |   |
| Nothing shared, so it pays for every part it uses | Estimate with contingency, same unit hours, all its parts counted |   |   |   |   |   |   |   | 69417.2 |   |   |

**Sheet: PR-26-012**

| PR-26-012  Driver scorecard and "OK to drive" |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Asked for by Lori West. Hours, dollars, running cost and dates. |   |   |   |   |   |   |   |   |   |   |   |
| Scorecard, expirations and the underwriter's page first, live in early December. The "OK to drive" screen comes second. |   |   |   |   |   |   |   |   |   |   |   |
| Changed from the request: the screen shows green or "Call Safety" and no reason. Test results stay with Lori and her two people, in a restricted data set. Federal rules (49 CFR 382.401 and 382.405) require test records to be kept under controlled access and limit who can be told. |   |   |   |   |   |   |   |   |   |   |   |
| Uses the driver tables, server and TruTrack subscription that PR-26-011 pays for, and adds the PayWright feed that PR-26-017 would also use. |   |   |   |   |   |   |   |   |   |   |   |
| Type of work | Units | Hours each | Alexis | Dmitri | Nadia | Darnell | Total hours | Labor | Capital share | Capital | Expense |
| Source tables, TMS | 3 | 24.2 | 0 | 72.6 | 0 | 0 | 72.6 | 5735.4 | 1 | 5735.4 | 0 |
| Source tables, SQL Server | 0 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Dimension and match tables | 1 | 16 | 8.8 | 0 | 7.2 | 0 | 16 | 1156.8 | 1 | 1156.8 | 0 |
| Fact tables | 3 | 30 | 49.5 | 0 | 40.5 | 0 | 90 | 6507 | 1 | 6507 | 0 |
| Interfaces | 3 | 44 | 79.2 | 0 | 52.8 | 0 | 132 | 9715.2 | 1 | 9715.2 | 0 |
| Reports | 5 | 12 | 0 | 0 | 60 | 0 | 60 | 3480 | 1 | 3480 | 0 |
| Screens | 1 | 24 | 0 | 0 | 24 | 0 | 24 | 1392 | 1 | 1392 | 0 |
| History loads | 1 | 24 | 12 | 0 | 12 | 0 | 24 | 1704 | 0 | 0 | 1704 |
| Restricted data sets | 1 | 40 | 24 | 0 | 16 | 0 | 40 | 2944 | 1 | 2944 | 0 |
| New database server | 0 | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Parts, total |   |   | 173.5 | 72.6 | 212.5 | 0 | 458.6 | 32634.4 |   | 30930.4 | 1704 |
| Requirements |   | 0.1 | 45.86 | 0 | 0 | 0 | 45.86 | 3852.24 | 0 | 0 | 3852.24 |
| Testing |   | 0.18 | 34.014 | 14.52 | 34.014 | 0 | 82.548 | 5977.07 | 1 | 5977.07 | 0 |
| Deployment and training |   | 0.06 | 0 | 0 | 8.2548 | 19.2612 | 27.516 | 1672.97 | 0.7138 | 1194.19 | 478.778 |
| Project management |   | 0.06 | 27.516 | 0 | 0 | 0 | 27.516 | 2311.34 | 0.8633 | 1995.3 | 316.041 |
| Approval through go-live |   |   | 280.89 | 87.12 | 254.769 | 19.2612 | 642.04 | 46448 |   | 40097 | 6351.06 |
| Help for 60 days after go-live |   | 0.12 | 24.2214 | 7.8408 | 34.602 | 10.3806 | 77.0448 | 5304.53 | 0 | 0 | 5304.53 |
| All hours |   |   | 305.111 | 94.9608 | 289.371 | 29.6418 | 719.085 | 51752.6 |   | 40097 | 11655.6 |
| Loaded rate |   |   | 84 | 79 | 58 | 62 |   |   |   |   |   |
| Labor by person |   |   | 25629.4 | 7501.9 | 16783.5 | 1837.79 |   | 51752.6 |   |   |   |
| Dollars |   |   |   |   |   |   |   |   |   |   |   |
| What | How it was worked |   |   |   |   |   |   |   | Amount | Capital | Expense |
| Our labor, approval through go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 46448 | 40097 | 6351.06 |
| Our labor, 60 days after go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 5304.53 | 0 | 5304.53 |
| Database licence | Standard edition, 4 two-core packs (Purchases, part 1) |   |   |   |   |   |   |   | 0 | 0 | 0 |
| Software Assurance, three years prepaid | Same order. Counts in full when bought |   |   |   |   |   |   |   | 0 | 0 | 0 |
| TruTrack setup | One time (Purchases, part 2) |   |   |   |   |   |   |   | 0 | 0 | 0 |
| TruTrack, first 12 months | \$6.50 x 172 tractors x 12 |   |   |   |   |   |   |   | 0 | 0 | 0 |
| Estimate |   |   |   |   |   |   |   |   | 51752.6 | 40097 | 11655.6 |
| Contingency | Labor only, 12%: the worst miss on our 12 finished projects (History, part 3) |   |   |   |   |   |   |   | 6210.31 | 4811.64 | 1398.67 |
| Rounding | Up to the next \$100 |   |   |   |   |   |   |   | 37.1341 | 0 | 37.1341 |
| Amount to approve |   |   |   |   |   |   |   |   | 58000 | 44908.6 | 13091.4 |
| Comes back to the committee above | 110% of the approved amount |   |   |   |   |   |   |   | 63800 |   |   |
| Estimate with contingency, before rounding |   |   |   |   |   |   |   |   | 57962.9 |   |   |
| Running costs |   |   |   |   |   |   |   |   |   |   |   |
|   | Year 1 |   | Year 2 | Year 3 | Three years |   |   |   |   |   |   |
| Outside running cost | 0 |   | 0 | 0 | 0 | Year 1 is in the amount above. Years 2 and 3 land in the operating budget. |   |   |   |   |   |
| Dates (Schedule) |   |   |   |   |   |   |   |   |   |   |   |
| Release | Starts |   | Work done by |   | Promised go-live |   | Needed by |   |   |   |   |
| 012-A  Scorecard, expirations, underwriter page | 2026-08-13 |   | 2026-11-12 |   | 2026-12-11 |   | 2026-12-18 |   |   |   |   |
| 012-B  "OK to drive" screen, restricted lab data | 2026-12-14 |   | 2027-01-21 |   | 2027-03-19 |   |   |   |   |   |   |
| If this were the only request approved |   |   |   |   |   |   |   |   |   |   |   |
| Nothing shared, so it pays for every part it uses | Estimate with contingency, same unit hours, all its parts counted |   |   |   |   |   |   |   | 128651 |   |   |

**Sheet: PR-26-017**

| PR-26-017  Load and lane profitability |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Asked for by Janet Spencer. Hours, dollars, running cost and dates. |   |   |   |   |   |   |   |   |   |   |   |
| We would hold this one. Priced as fourth in line, with everything the first three leave behind. |   |   |   |   |   |   |   |   |   |   |   |
| Counts the driver-pay data as a restricted set. Uses the same maintenance cost table as PR-26-014 and the same detention records as PR-26-011, as Janet asked. |   |   |   |   |   |   |   |   |   |   |   |
| If it were approved by itself, see "If this were the only request" at the bottom. |   |   |   |   |   |   |   |   |   |   |   |
| Type of work | Units | Hours each | Alexis | Dmitri | Nadia | Darnell | Total hours | Labor | Capital share | Capital | Expense |
| Source tables, TMS | 8 | 24.2 | 0 | 193.6 | 0 | 0 | 193.6 | 15294.4 | 1 | 15294.4 | 0 |
| Source tables, SQL Server | 0 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Dimension and match tables | 2 | 16 | 17.6 | 0 | 14.4 | 0 | 32 | 2313.6 | 1 | 2313.6 | 0 |
| Fact tables | 5 | 30 | 82.5 | 0 | 67.5 | 0 | 150 | 10845 | 1 | 10845 | 0 |
| Interfaces | 0 | 44 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Reports | 6 | 12 | 0 | 0 | 72 | 0 | 72 | 4176 | 1 | 4176 | 0 |
| Screens | 1 | 24 | 0 | 0 | 24 | 0 | 24 | 1392 | 1 | 1392 | 0 |
| History loads | 1 | 24 | 12 | 0 | 12 | 0 | 24 | 1704 | 0 | 0 | 1704 |
| Restricted data sets | 1 | 40 | 24 | 0 | 16 | 0 | 40 | 2944 | 1 | 2944 | 0 |
| New database server | 0 | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Parts, total |   |   | 136.1 | 193.6 | 205.9 | 0 | 535.6 | 38669 |   | 36965 | 1704 |
| Requirements |   | 0.1 | 53.56 | 0 | 0 | 0 | 53.56 | 4499.04 | 0 | 0 | 4499.04 |
| Testing |   | 0.18 | 28.844 | 38.72 | 28.844 | 0 | 96.408 | 7154.73 | 1 | 7154.73 | 0 |
| Deployment and training |   | 0.06 | 0 | 0 | 9.6408 | 22.4952 | 32.136 | 1953.87 | 0.7138 | 1394.7 | 559.166 |
| Project management |   | 0.06 | 32.136 | 0 | 0 | 0 | 32.136 | 2699.42 | 0.8706 | 2350.24 | 349.182 |
| Approval through go-live |   |   | 250.64 | 232.32 | 244.385 | 22.4952 | 749.84 | 54976.1 |   | 47864.7 | 7111.39 |
| Help for 60 days after go-live |   | 0.12 | 24.1752 | 20.9088 | 34.536 | 10.3608 | 89.9808 | 6327.97 | 0 | 0 | 6327.97 |
| All hours |   |   | 274.815 | 253.229 | 278.921 | 32.856 | 839.821 | 61304 |   | 47864.7 | 13439.4 |
| Loaded rate |   |   | 84 | 79 | 58 | 62 |   |   |   |   |   |
| Labor by person |   |   | 23084.5 | 20005.1 | 16177.4 | 2037.07 |   | 61304 |   |   |   |
| Dollars |   |   |   |   |   |   |   |   |   |   |   |
| What | How it was worked |   |   |   |   |   |   |   | Amount | Capital | Expense |
| Our labor, approval through go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 54976.1 | 47864.7 | 7111.39 |
| Our labor, 60 days after go-live | Hours above at loaded rates |   |   |   |   |   |   |   | 6327.97 | 0 | 6327.97 |
| Database licence | Standard edition, 4 two-core packs (Purchases, part 1) |   |   |   |   |   |   |   | 0 | 0 | 0 |
| Software Assurance, three years prepaid | Same order. Counts in full when bought |   |   |   |   |   |   |   | 0 | 0 | 0 |
| TruTrack setup | One time (Purchases, part 2) |   |   |   |   |   |   |   | 0 | 0 | 0 |
| TruTrack, first 12 months | \$6.50 x 172 tractors x 12 |   |   |   |   |   |   |   | 0 | 0 | 0 |
| Estimate |   |   |   |   |   |   |   |   | 61304 | 47864.7 | 13439.4 |
| Contingency | Labor only, 12%: the worst miss on our 12 finished projects (History, part 3) |   |   |   |   |   |   |   | 7356.48 | 5743.76 | 1612.72 |
| Rounding | Up to the next \$100 |   |   |   |   |   |   |   | 39.486 | 0 | 39.486 |
| Price if fourth in line (we would hold it) |   |   |   |   |   |   |   |   | 68700 | 53608.4 | 15091.6 |
| Comes back to the committee above | 110% of the approved amount |   |   |   |   |   |   |   | 75570 |   |   |
| Estimate with contingency, before rounding |   |   |   |   |   |   |   |   | 68660.5 |   |   |
| Running costs |   |   |   |   |   |   |   |   |   |   |   |
|   | Year 1 |   | Year 2 | Year 3 | Three years |   |   |   |   |   |   |
| Outside running cost | 0 |   | 0 | 0 | 0 | Year 1 is in the amount above. Years 2 and 3 land in the operating budget. |   |   |   |   |   |
| Dates (Schedule) |   |   |   |   |   |   |   |   |   |   |   |
| Release | Starts |   | Work done by |   | Promised go-live |   | Needed by |   |   |   |   |
| 017  Load and lane profitability (if funded) | 2026-10-13 |   | 2027-04-20 |   | Earliest 04/23/2027 |   | 2027-02-01 |   |   |   |   |
| If this were the only request approved |   |   |   |   |   |   |   |   |   |   |   |
| Nothing shared, so it pays for every part it uses | Estimate with contingency, same unit hours, all its parts counted |   |   |   |   |   |   |   | 153019 |   |   |

**Sheet: Schedule**

| Schedule, worked from hours and the calendar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each person works down their own list, at the planned project hours per week, around vacations, holidays and the fall freeze. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Go-live dates |   |   |   |   |   |   |   |   |   | Blue = work, red = promised go-live, tan = fall freeze. Weeks start Monday. |   |   |   |   |   |
| Release | What goes live | Needed by | Cushion, working days | Work done by | Earliest go-live | Date we would promise | Holds? | Starts | Why that date | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 |
| 011-A | Redbed proof: arrive, depart, backup sheet | 2026-09-11 | 12 | 2026-08-19 | 2026-08-21 | 2026-09-04 | OK | 2026-06-01 | Redbed's rule starts October 1, inside the fall freeze. September 11 is the last day we could go live, so this leaves one week in hand. |   |   |   |   |   |   |
| 014-A | Tests due, past due, lookup |   | 12 | 2026-08-26 | 2026-09-04 | 2026-09-11 | OK | 2026-06-10 | Last go-live day before the freeze, right behind Redbed. If time runs short this one waits until November 20. |   |   |   |   |   |   |
| 012-A | Scorecard, expirations, underwriter page | 2026-12-18 | 21 | 2026-11-12 | 2026-11-20 | 2026-12-11 | OK | 2026-08-13 | The underwriter wants it the week before Christmas. |   |   |   |   |   |   |
| 011-B | Other customers, dwell reports, dispatch screen |   | 44 | 2026-11-16 | 2026-11-20 | 2027-01-15 | OK | 2026-09-25 | After the freeze and behind Lori's December date. |   |   |   |   |   |   |
| 014-B | Cost per trailer, outside shops |   | 44 | 2026-12-14 | 2026-12-18 | 2027-02-12 | OK | 2026-11-10 | Nothing depends on it. Goes when the people are free. |   |   |   |   |   |   |
| 012-B | "OK to drive" screen, restricted lab data |   | 41 | 2027-01-21 | 2027-01-22 | 2027-03-19 | OK | 2026-12-14 | Lab data waits until the restricted set is signed off. |   |   |   |   |   |   |
| 017 | Load and lane profitability (if funded) | 2027-02-01 |   | 2027-04-20 | 2027-04-23 | Not promised | After need | 2026-10-13 | Not funded in our recommendation. Shown to answer the question. |   |   |   |   |   |   |
| Sixty days of help after the last promised go-live ends: |   |   |   | 2027-05-18 |   |   |   |   |   |   |   |   |   |   |   |
| Help after go-live comes out of operations time, as it does today, so it is in the cost but does not take project hours in the lists below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At 85% of planned hours (Inputs, "Share of planned hours we really get"), every promised date still holds. At 75% only Redbed makes its last day. See part 4. Changing the order of requests on Inputs changes the prices. The lists below are our order and do not re-sort. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Hours by release (from Components) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release |   | Parts, hours | REQ | Alexis build + half PM | Alexis test + half PM | Dmitri source + test | Nadia source, build | Nadia test, train | Darnell: server / deployment |   |   |   |   |   |   |
| 011-A | Redbed proof: arrive, depart, backup sheet | 353.2 | 35.32 | 87.596 | 27.864 | 174.24 | 71 | 23.6256 | 74.8344 |   |   |   |   |   |   |
| 014-A | Tests due, past due, lookup | 194.2 | 19.42 | 51.926 | 20.884 | 29.04 | 123.9 | 18.5536 | 8.1564 |   |   |   |   |   |   |
| 012-A | Scorecard, expirations, underwriter page | 415 | 41.5 | 144.35 | 37.7 | 145.2 | 162.1 | 32.72 | 17.43 |   |   |   |   |   |   |
| 011-B | Other customers, dwell reports, dispatch screen | 136.4 | 13.64 | 24.892 | 11.528 | 58.08 | 67.2 | 9.8912 | 5.7288 |   |   |   |   |   |   |
| 014-B | Cost per trailer, outside shops | 102 | 10.2 | 19.56 | 12.24 | 0 | 85.5 | 11.016 | 4.284 |   |   |   |   |   |   |
| 012-B | "OK to drive" screen, restricted lab data | 108 | 10.8 | 53.64 | 12.96 | 0 | 57.6 | 11.664 | 4.536 |   |   |   |   |   |   |
| 017 | Load and lane profitability (if funded) | 535.6 | 53.56 | 152.168 | 44.912 | 232.32 | 205.9 | 38.4848 | 22.4952 |   |   |   |   |   |   |
| Total |   | 1844.4 | 184.44 | 534.132 | 168.088 | 638.88 | 773.2 | 145.955 | 137.465 |   |   |   |   |   |   |
| 3. Each person's list, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release | Task | Who | Hours | Cannot start until | Starts | Finishes | Running start | Running end | Waits for | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 |
| 011-A | TMS tables, pull and test | Dmitri Mills | 174.24 |   | 2026-06-01 | 2026-08-05 | 0 | 174.24 |   |   |   |   |   |   |   |
| 014-A | TMS tables, pull and test | Dmitri Mills | 29.04 |   | 2026-08-05 | 2026-08-13 | 174.24 | 203.28 |   |   |   |   |   |   |   |
| 012-A | TMS tables, pull and test | Dmitri Mills | 145.2 |   | 2026-08-13 | 2026-09-25 | 203.28 | 348.48 |   |   |   |   |   |   |   |
| 011-B | TMS tables, pull and test | Dmitri Mills | 58.08 |   | 2026-09-25 | 2026-10-13 | 348.48 | 406.56 |   |   |   |   |   |   |   |
| 017 | TMS tables, pull and test | Dmitri Mills | 232.32 |   | 2026-10-13 | 2027-01-07 | 406.56 | 638.88 |   |   |   |   |   |   |   |
| 011-A | Build, secure and back up the server | Darnell Lee | 60 |   | 2026-06-01 | 2026-07-23 | 0 | 60 |   |   |   |   |   |   |   |
| 011-A | Deploy | Darnell Lee | 14.8344 | 2026-08-05 | 2026-08-06 | 2026-08-19 | 75.2 | 90.0344 | 011-A build (Alexis); 011-A build (Nadia); 011-A TMS tables (Dmitri); 011-A build (Darnell) |   |   |   |   |   |   |
| 014-A | Deploy | Darnell Lee | 8.1564 | 2026-08-13 | 2026-08-19 | 2026-08-26 | 90.0344 | 98.1908 | 014-A build (Alexis); 014-A build (Nadia); 014-A TMS tables (Dmitri); 011-A build (Darnell) |   |   |   |   |   |   |
| 012-A | Deploy | Darnell Lee | 17.43 | 2026-10-15 | 2026-10-16 | 2026-10-30 | 155.2 | 172.63 | 012-A build (Alexis); 012-A build (Nadia); 012-A TMS tables (Dmitri) |   |   |   |   |   |   |
| 011-B | Deploy | Darnell Lee | 5.7288 | 2026-11-04 | 2026-11-05 | 2026-11-10 | 177.6 | 183.329 | 011-B build (Alexis); 011-B build (Nadia); 011-B TMS tables (Dmitri); 012-A build (Alexis) |   |   |   |   |   |   |
| 014-B | Deploy | Darnell Lee | 4.284 | 2026-12-09 | 2026-12-10 | 2026-12-14 | 214.4 | 218.684 | 014-B build (Alexis); 014-B build (Nadia) |   |   |   |   |   |   |
| 012-B | Deploy | Darnell Lee | 4.536 | 2027-01-18 | 2027-01-19 | 2027-01-21 | 241.6 | 246.136 | 012-B build (Alexis); 012-B build (Nadia) |   |   |   |   |   |   |
| 017 | Deploy | Darnell Lee | 22.4952 | 2027-03-30 | 2027-03-31 | 2027-04-20 | 323.2 | 345.695 | 017 build (Alexis); 017 build (Nadia); 017 TMS tables (Dmitri) |   |   |   |   |   |   |
| 011-A | Requirements | Alexis Green | 35.32 |   | 2026-06-01 | 2026-06-10 | 0 | 35.32 |   |   |   |   |   |   |   |
| 014-A | Requirements | Alexis Green | 19.42 |   | 2026-06-10 | 2026-06-16 | 35.32 | 54.74 |   |   |   |   |   |   |   |
| 011-A | Build | Alexis Green | 87.596 | 2026-06-10 | 2026-06-16 | 2026-07-13 | 54.74 | 142.336 | 011-A requirements (Alexis) |   |   |   |   |   |   |
| 014-A | Build | Alexis Green | 51.926 | 2026-06-16 | 2026-07-13 | 2026-07-28 | 142.336 | 194.262 | 014-A requirements (Alexis) |   |   |   |   |   |   |
| 011-A | Test and train | Alexis Green | 27.864 | 2026-08-05 | 2026-08-06 | 2026-08-13 | 225.6 | 253.464 | 011-A build (Alexis); 011-A build (Nadia); 011-A TMS tables (Dmitri); 011-A build (Darnell) |   |   |   |   |   |   |
| 014-A | Test and train | Alexis Green | 20.884 | 2026-08-13 | 2026-08-14 | 2026-08-20 | 254.4 | 275.284 | 014-A build (Alexis); 014-A build (Nadia); 014-A TMS tables (Dmitri); 011-A build (Darnell) |   |   |   |   |   |   |
| 012-A | Requirements | Alexis Green | 41.5 |   | 2026-08-20 | 2026-09-01 | 275.284 | 316.784 |   |   |   |   |   |   |   |
| 012-A | Build | Alexis Green | 144.35 | 2026-09-01 | 2026-09-02 | 2026-10-15 | 316.8 | 461.15 | 012-A requirements (Alexis) |   |   |   |   |   |   |
| 011-B | Requirements | Alexis Green | 13.64 |   | 2026-10-15 | 2026-10-19 | 461.15 | 474.79 |   |   |   |   |   |   |   |
| 011-B | Build | Alexis Green | 24.892 | 2026-10-19 | 2026-10-20 | 2026-10-27 | 475.2 | 500.092 | 011-B requirements (Alexis) |   |   |   |   |   |   |
| 012-A | Test and train | Alexis Green | 37.7 | 2026-10-15 | 2026-10-27 | 2026-11-06 | 500.092 | 537.792 | 012-A build (Alexis); 012-A build (Nadia); 012-A TMS tables (Dmitri) |   |   |   |   |   |   |
| 011-B | Test and train | Alexis Green | 11.528 | 2026-11-04 | 2026-11-06 | 2026-11-10 | 537.792 | 549.32 | 011-B build (Alexis); 011-B build (Nadia); 011-B TMS tables (Dmitri); 012-A build (Alexis) |   |   |   |   |   |   |
| 014-B | Requirements | Alexis Green | 10.2 |   | 2026-11-10 | 2026-11-12 | 549.32 | 559.52 |   |   |   |   |   |   |   |
| 014-B | Build | Alexis Green | 19.56 | 2026-11-12 | 2026-11-13 | 2026-11-19 | 561.6 | 581.16 | 014-B requirements (Alexis) |   |   |   |   |   |   |
| 014-B | Test and train | Alexis Green | 12.24 | 2026-12-09 | 2026-12-10 | 2026-12-14 | 643.2 | 655.44 | 014-B build (Alexis); 014-B build (Nadia) |   |   |   |   |   |   |
| 012-B | Requirements | Alexis Green | 10.8 |   | 2026-12-14 | 2026-12-16 | 655.44 | 666.24 |   |   |   |   |   |   |   |
| 012-B | Build | Alexis Green | 53.64 | 2026-12-16 | 2026-12-17 | 2027-01-18 | 667.2 | 720.84 | 012-B requirements (Alexis) |   |   |   |   |   |   |
| 012-B | Test and train | Alexis Green | 12.96 | 2027-01-18 | 2027-01-19 | 2027-01-21 | 724.8 | 737.76 | 012-B build (Alexis); 012-B build (Nadia) |   |   |   |   |   |   |
| 017 | Requirements | Alexis Green | 53.56 |   | 2027-01-21 | 2027-02-05 | 737.76 | 791.32 |   |   |   |   |   |   |   |
| 017 | Build | Alexis Green | 152.168 | 2027-02-05 | 2027-02-08 | 2027-03-30 | 792 | 944.168 | 017 requirements (Alexis) |   |   |   |   |   |   |
| 017 | Test and train | Alexis Green | 44.912 | 2027-03-30 | 2027-03-31 | 2027-04-13 | 945.6 | 990.512 | 017 build (Alexis); 017 build (Nadia); 017 TMS tables (Dmitri) |   |   |   |   |   |   |

… (24 more rows and more columns in the original file)

**Sheet: Options**

| What fits in the pool, and how we got from the first pass to here |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Any mix of requests, with shared parts paid for once. |   |   |   |   |   |   |   |   |
| 1. Mixes of requests |   |   |   |   |   |   |   |   |
| Request (1 = in) | Our plan: 011, 014, 012 | All four | 011, 014, 017 | 011, 012, 017 | 011 and 017 | 014, 012, 017 | 011 only |   |
| PR-26-011  Detention and dwell time | 1 | 1 | 1 | 1 | 1 | 0 | 1 | PR-26-011 |
| PR-26-014  Tank test dates and trailer cost | 1 | 1 | 1 | 0 | 0 | 1 | 0 | PR-26-014 |
| PR-26-012  Driver scorecard and "OK to drive" | 1 | 1 | 0 | 1 | 0 | 1 | 0 | PR-26-012 |
| PR-26-017  Load and lane profitability | 0 | 1 | 1 | 1 | 1 | 1 | 0 | PR-26-017 |
| Source tables, TMS, count | 14 | 22 | 19 | 22 | 19 | 20 | 10 |   |
| Source tables, SQL Server, count | 7 | 7 | 7 | 3 | 3 | 7 | 0 |   |
| Dimension and match tables, count | 7 | 9 | 8 | 8 | 7 | 9 | 4 |   |
| Fact tables, count | 7 | 12 | 9 | 11 | 8 | 10 | 2 |   |
| Interfaces, count | 4 | 4 | 2 | 4 | 2 | 3 | 1 |   |
| Reports, count | 12 | 18 | 13 | 14 | 9 | 15 | 3 |   |
| Screens, count | 3 | 4 | 3 | 3 | 2 | 3 | 1 |   |
| History loads, count | 3 | 4 | 3 | 3 | 2 | 3 | 1 |   |
| Restricted data sets, count | 1 | 2 | 1 | 2 | 1 | 2 | 0 |   |
| New database server, count | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| Labor, through 60 days after go-live | 147108 | 208412 | 161712 | 188586 | 141887 | 181942 | 63756 |   |
| Licence, with Software Assurance | 27088 | 27088 | 27088 | 27088 | 27088 | 27088 | 27088 |   |
| TruTrack, setup and 12 months | 15916 | 15916 | 15916 | 15916 | 15916 | 15916 | 15916 |   |
| Estimate | 190112 | 251416 | 204716 | 231590 | 184891 | 224946 | 106760 |   |
| Contingency | 17653 | 25009.4 | 19405.5 | 22630.4 | 17026.4 | 21833 | 7650.72 |   |
| With contingency | 207765 | 276425 | 224122 | 254221 | 201917 | 246779 | 114411 |   |
| Pool | 220000 | 220000 | 220000 | 220000 | 220000 | 220000 | 220000 |   |
| Left over (short) | 12235.1 | -56425.4 | -4121.95 | -34220.6 | 18082.8 | -26779 | 105589 |   |
| Left over (short) with no contingency at all | 29888 | -31416 | 15283.5 | -11590.3 | 35109.2 | -4945.97 | 113240 |   |
| 2. From the first pass to our numbers, all four requests, hours |   |   |   |   |   |   |   |   |
| Step | Hours | Running total |   |   |   |   |   |   |
| First pass, 04/09/2026 (all parts, each request by itself) | 2497.6 | 2497.6 |   |   |   |   |   |   |
| Take out parts listed twice or more | -487.2 | 2010.4 |   |   |   |   |   |   |
| Add a server to run on, and two restricted data sets | 196 | 2206.4 |   |   |   |   |   |   |
| TMS tables at what they really take | 375.76 | 2582.16 |   |   |   |   |   |   |
| Help for 60 days after go-live | 309.859 | 2892.02 |   |   |   |   |   |   |
| All four requests, hours | 2892.02 |   |   |   |   |   |   |   |
| First pass at our average labor rate | 179988 | Under the pool, which is why it looked as though all four fit. No server, licence, subscription or help after go-live was in it. |   |   |   |   |   |   |
| Average labor rate, all four | 72.0645 |   |   |   |   |   |   |   |
| 3. PR-26-017, three ways to think about it |   |   |   |   |   |   |   |   |
| Fourth in line, with contingency | 68660.5 |   |   |   |   |   |   |   |
| By itself, nothing else built | 153019 |   |   |   |   |   |   |   |
| Already built by the first three | 84358.8 |   |   |   |   |   |   |   |
| Pool money left after our plan | 12100 |   |   |   |   |   |   |   |
| Short of the fourth request by | 56560.5 |   |   |   |   |   |   |   |
| Earliest go-live, worked after the others | 2027-04-23 | Needed February 1, 2027. |   |   |   |   |   |   |
| The TMS tables PR-26-017 still needs, by themselves | 26683.8 | More than the money left, so there is no useful first piece to buy with it. |   |   |   |   |   |   |
| 4. What one restricted set or one interface adds (with add-ons, help and contingency) |   |   |   |   |   |   |   |   |
| Lab feed and its restricted set, PR-26-012 | 10804.3 | What the committee saves if Lori keeps the lab file in its locked folder and Safety marks drivers by phone. |   |   |   |   |   |   |
| One more interface, if TruTrack hours and events must be two | 5659.39 |   |   |   |   |   |   |   |

**Sheet: Purchases**

| Purchases, licences and running costs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prices from the spring 2026 vendor quotes. |   |   |   |   |   |   |
| 1. Database licence for the new server |   |   |   |   |   |   |
| Choice | 2-core packs | Price each | Total | First-year | Allowed? | Why |
| As quoted: Standard, licence only | 2 | 3870 | 7740 | 7740 | No | Covers 4 cores. The server needs 8. A licence without Software Assurance cannot be assigned to one virtual machine, only to the whole physical host. |
| Enough packs, still licence only | 4 | 3870 | 15480 | 15480 | No | Right size, wrong kind. Same problem with the virtual machine. |
| Standard, 4 packs with three years of Software Assurance | 4 | 6772 | 27088 | 27088 | Yes | What we priced. 8 virtual cores = 4 packs. Covers the disaster-recovery copy as well, as long as nobody reads from it. |
| Raymond's live second copy: Enterprise, two servers | 8 | 25953 | 207624 | 207624 | Yes | A copy people can read needs Enterprise edition on both servers. 2 x 8 cores = 8 packs. |
| For comparison: a second Standard server | 8 | 6772 | 54176 | 54176 | Yes | Two Standard servers. Separate, but not a live copy. |
| Plains Meridian quote PM-88214, March 18, 2026. Good through June 30, 2026, so the order has to go in during June. Ask them to re-issue it for item SQL22-STD-LSA3, quantity 4. |   |   |   |   |   |   |
| of which licence (capital) |   |   | 15480 | The quote prices the licence by itself, so the difference is the Software Assurance. |   |   |
| of which three years of Software Assurance (expense, spread over the term) |   |   | 11608 |   |   |   |
| 2. TruTrack automated access |   |   |   |   |   |   |
| Price per active tractor per month | 6.5 | Proposal 26-3307, March 31, 2026. Price fixed for 36 months. |   |   |   |   |
| Active tractors | 172 | Proposal and tractor master |   |   |   |   |
| Per month | 1118 |   |   |   |   |   |
| First 12 months | 13416 | Counts against the pool |   |   |   |   |
| Setup, one time | 2500 | Counts against the pool |   |   |   |   |
| 3. Running costs by request (first in line carries the shared ones) |   |   |   |   |   |   |
| Request | Carries it? | Year 1 (counts against pool) | Year 2 | Year 3 | Three years | What it is |
| PR-26-011  Detention and dwell time | 1 | 13416 | 13416 | 13416 | 40248 | TruTrack. Also feeds PR-26-012. |
| PR-26-014  Tank test dates and trailer cost | 0 | 0 | 0 | 0 | 0 | None. |
| PR-26-012  Driver scorecard and "OK to drive" | 0 | 0 | 0 | 0 | 0 | None while PR-26-011 pays for TruTrack. |
| PR-26-017  Load and lane profitability | 0 | 0 | 0 | 0 | 0 | None. |
| Total |   | 13416 | 13416 | 13416 | 40248 |   |
| Software Assurance is prepaid for three years. If we renew in year 4 it is about the same again: |   |   |   |   |   |   |
| Software Assurance, next three years (not in any total here) |   |   | 11608 |   |   |   |
| After the first 60 days, the tickets in our timesheets stop. Upkeep is done inside normal operations time, so no added running cost is shown for it. |   |   |   |   |   |   |
| 4. PR-26-011 the way it was asked for, and our way |   |   |   |   |   |   |
|   | As asked | Our way | Difference |   |   |   |
| Database licences | 207624 | 27088 | 180536 |   |   |   |
| Servers to build, labor and contingency | 13875.7 | 6937.84 | 6937.84 |   |   |   |
| Storage shelf, 7.6 TB | 31400 | 0 | 31400 |   |   |   |
| Everything else in the request | 80384.9 | 80384.9 | 0 |   |   |   |
| Total for PR-26-011, with contingency | 333285 | 114411 | 218874 |   |   |   |
| Positions would also be stored twice with a second copy, which the Storage tab does not count. The shelf is needed in the second year, not the first (Storage tab). |   |   |   |   |   |   |
| 5. If the acceptance test shows dispatch can still be slowed down |   |   |   |   |   |   |
| Build a small separate server for the dispatch screen only | 6937.84 | 60 hours of work with add-ons. The screen needs one row per truck, which fits the free SQL Server Express edition, so no licence. Not in the estimate. |   |   |   |   |

**Sheet: Storage**

| Room on the array for truck positions |   |   |   |   |
|---|---|---|---|---|
| Seven years at one a minute needs about a third of the free space. Seven years at ten seconds needs more than twice all of it. |   |   |   |   |
| 1. From the March 2026 pilot table |   |   |   |   |
| Rows loaded, one week | 4118400 | Inventory, Space tab |   |   |
| Data, GB | 1.26 |   |   |   |
| Indexes, GB | 0.43 |   |   |   |
| Bytes per position, with indexes | 410.353 |   |   |   |
| GB on the array for each GB of live data | 3.2 | D. Lee, April 8: DR copy, backups and test refresh |   |   |
| Positions in February and March 2026 | 35951185 | TruTrack usage statement. The trucks went from one position a minute to one every ten seconds in February |   |   |
| Positions per year at that rate | 222,409,873.31 |   |   |   |
| 2. Seven years, two ways |   |   |   |   |
|   | Every 10 seconds (as asked) | One a minute (our way) |   |   |
| Positions per year | 222,409,873.31 | 37,068,312.22 |   |   |
| Live data per year, GB | 91.2667 | 15.2111 |   |   |
| Live data, seven years, GB | 638.867 | 106.478 |   |   |
| On the array, seven years, GB | 2044.37 | 340.729 |   |   |
| On the array, each year, GB | 292.053 | 48.6756 |   |   |
| 3. How long the free space lasts |   |   |   |   |
| Free on the array now, GB | 900 | 900 |   |   |
| Growth of everything else, GB per year | 216 | 216 |   |   |
| First 24 months of history, GB on the array | 136.603 | 97.2622 |   |   |
| Copied TMS and shop tables, GB on the array (our figure: 40 GB live) | 128 | 128 | Records x fields x 8 bytes for the 22 TMS files comes to 35 GB. Shop tables are small. All four requests. |   |
| Years until full | 1.2507 | 2.5493 |   |   |
| Shelf needed for this request in FY27? | Not in year 1 | No |   |   |
| A shelf is coming either way: normal growth alone fills the array in about four years. Our plan brings that forward to about two and a half years, some time in FY29. The shelf is \$31,400 at today's price and is not in any FY27 amount. Page compression, which Standard edition includes, would push it … |   |   |   |   |
| What we give up: from a minute-by-minute record nobody can see what happened between two positions. TruTrack itself keeps the ten-second record for 24 months, so a claim can be pulled from there. Redbed asks for times within five minutes (4.5). One a minute meets that. |   |   |   |   |
| Positions recorded, from the TruTrack usage statement |   |   |   |   |
| Month | Tractors | Seconds |   | Positions |
| 2024-04 | 164 | 60 |   | 2916795 |
| 2024-05 | 164 | 60 |   | 3131208 |
| 2024-06 | 164 | 60 |   | 3018367 |
| 2024-07 | 165 | 60 |   | 3102974 |
| 2024-08 | 165 | 60 |   | 3043872 |
| 2024-09 | 165 | 60 |   | 3071042 |
| 2024-10 | 166 | 60 |   | 3196083 |
| 2024-11 | 166 | 60 |   | 3028373 |
| 2024-12 | 166 | 60 |   | 3127653 |
| 2025-01 | 167 | 60 |   | 3085324 |
| 2025-02 | 167 | 60 |   | 2738919 |
| 2025-03 | 167 | 60 |   | 3116018 |
| 2025-04 | 168 | 60 |   | 3080998 |
| 2025-05 | 168 | 60 |   | 3065648 |
| 2025-06 | 168 | 60 |   | 3127126 |
| 2025-07 | 169 | 60 |   | 3121399 |
| 2025-08 | 169 | 60 |   | 3121501 |
| 2025-09 | 169 | 60 |   | 2978419 |
| 2025-10 | 170 | 60 |   | 3317006 |
| 2025-11 | 170 | 60 |   | 3152020 |
| 2025-12 | 170 | 60 |   | 3288647 |
| 2026-01 | 171 | 60 |   | 3247657 |
| 2026-02 | 171 | 10 |   | 16866104 |
| 2026-03 | 171 | 10 |   | 19085081 |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells with blue type are inputs. Everything else in the workbook is worked from them. |   |   |   |   |   |   |   |
| People |   |   |   |   |   |   |   |
| Name | Role | Loaded rate, \$/hour | Planned project hours per week |   |   |   |   |
| Alexis Green | Database Architect | 84 | 24 |   |   |   | IS staffing plan FY27. Rates from Payroll, good through May 2027. |
| Dmitri Mills | Senior Developer, TMS | 79 | 24 |   |   |   |   |
| Nadia Choi | Report and Data Developer | 58 | 28 |   |   |   |   |
| Darnell Lee | Systems Administrator | 62 | 8 |   |   |   |   |
| Order of the requests |   |   | 1 = first in line. A shared part is charged to the first request that needs it. Change the order and the prices follow. The Approve and Hold labels and the schedule stay in our order. |   |   |   |   |
| PR-26-011  Detention and dwell time | 1 | PR-26-011 |   |   |   |   |   |
| PR-26-014  Tank test dates and trailer cost | 2 | PR-26-014 |   |   |   |   |   |
| PR-26-012  Driver scorecard and "OK to drive" | 3 | PR-26-012 |   |   |   |   |   |
| PR-26-017  Load and lane profitability | 4 | PR-26-017 |   |   |   |   |   |
| Unit hours |   |   |   |   |   |   |   |
| Part | Code | EST-03 rev. 2 | We used | Why |   |   |   |
| Source table, TMS (IBM i) | SRC-TMS | 12 | 24.2 | Our projects took twice the standard. See History, part 3. |   |   |   |
| Source table, SQL Server | SRC-SQL | 12 | 12 | Standard holds. |   |   |   |
| Dimension or match table | DIM | 16 | 16 | Standard holds. |   |   |   |
| Fact table | FCT | 30 | 30 | Standard holds. |   |   |   |
| Interface | IFC | 44 | 44 | Standard holds. |   |   |   |
| Report | RPT | 12 | 12 | Standard holds. |   |   |   |
| Screen | SCR | 24 | 24 | Standard holds. |   |   |   |
| History load | HST | 24 | 24 | Standard holds. |   |   |   |
| Restricted data set | SEC | 40 | 40 | No project in the register had one. Standard, untested. |   |   |   |
| New database server | PLT | 60 | 60 | No EST-03 project had one. Standard, untested. |   |   |   |
| Add-ons and allowances |   |   |   |   |   |   |   |
| Requirements (REQ) | 0.1 | EST-03 section 3 |   |   |   |   |   |
| Testing (TST) | 0.18 | EST-03 section 3 |   |   |   |   |   |
| Deployment and training (DEP) | 0.06 | EST-03 section 3 |   |   |   |   |   |
| Project management (PM) | 0.06 | EST-03 section 3 |   |   |   |   |   |
| Add-ons, total | 0.4 |   |   |   |   |   |   |
| Help for 60 days after go-live, share of project hours | 0.12 | History, part 3. Not in EST-03 |   |   |   |   |   |
| Dmitri's share of help, on his own project hours | 0.09 | History, part 3 |   |   |   |   |   |
| Contingency on our own labor | 0.12 | History, part 3: the worst miss on 12 finished projects. None on purchases, which are quoted |   |   |   |   |   |
| Other |   |   |   |   |   |   |   |
| Arbuckle, IBM i / RPG developer, \$/hour | 165 | Letter of April 1, 2026. Not used in the estimates |   |   |   |   |   |
| IS pool for FY27 | 220000 | Committee guide, March 2, 2026 |   |   |   |   |   |
| Share of planned hours we really get | 1 | 100% = staffing plan. Try 85% to see which dates move |   |   |   |   |   |
| Round requested amounts up to the next | 100 |   |   |   |   |   |   |
| Who does each type of work, share of hours |   |   |   |   |   |   |   |
| Type of work | Alexis | Dmitri | Nadia | Darnell | Counts as capital? |   | Where it comes from |
| SRC-TMS | 0 | 1 | 0 | 0 | 1 |   | Staffing plan and timesheets |
| SRC-SQL | 0 | 0 | 1 | 0 | 1 |   | Staffing plan and timesheets |
| DIM | 0.55 | 0 | 0.45 | 0 | 1 |   | History, part 4 |
| FCT | 0.55 | 0 | 0.45 | 0 | 1 |   | History, part 4 |
| IFC | 0.6 | 0 | 0.4 | 0 | 1 |   | History, part 4 |
| RPT | 0 | 0 | 1 | 0 | 1 |   | History, part 4 |
| SCR | 0 | 0 | 1 | 0 | 1 |   | History, part 4 |
| HST | 0.5 | 0 | 0.5 | 0 | 0 |   | History, part 4. Data conversion is expense |
| SEC | 0.6 | 0 | 0.4 | 0 | 1 |   | No history. Split like an interface |
| PLT | 0 | 0 | 0 | 1 | 1 |   | Staffing plan: servers are Darnell's |
| REQ | 1 | 0 | 0 | 0 | 0 |   | History, part 4. Preliminary stage is expense |
| DEP | 0 | 0 | 0.3 | 0.7 | part |   | Darnell's share installs (capital). Nadia's trains (expense) |
| PM | 1 | 0 | 0 | 0 | part |   | Follows the capital share of the rest of the request |
| SUP | 0.35 | 0 | 0.5 | 0.15 | 0 |   | What Dmitri does not take splits 35 / 50 / 15 in the tickets. Expense |
| Dmitri tests his own tables: share of his source hours |   | 0.2 |   |   | 1 |   | History, part 4. The rest of TST splits evenly, Alexis and Nadia. Testing is capital |
| What one part costs, all in: its own hours, add-ons, 60 days of help, and contingency |   |   |   |   |   |   |   |
| Part | Alexis, hours | Dmitri, hours | Nadia, hours | Darnell, hours | All hours | Labor | With contingency |
| SRC-TMS | 4.1382 | 31.6536 | 0.9196 | 1.2342 | 37.9456 | 2978.1 | 3335.47 |
| SRC-SQL | 3.7056 | 0 | 14.304 | 0.8064 | 18.816 | 1190.9 | 1333.81 |

… (8 more rows in the original file)

**Sheet: Assumptions**

| What we assumed, and who can confirm it |   |   |   |
|---|---|---|---|
| Written down so nobody has to remember it a year from now. |   |   |   |
| No. | What we assumed | Why, and what happens if it is wrong | Who can confirm |
| 1 | A TMS source table takes 24.2 hours, not the 12 in EST-03. | Dmitri spent 1,815.5 hours on 75 TMS tables in seven finished projects. The TMS files have no written field lists; CUSMST is the one exception among ours, and we gave it no discount. If the tables went back to 12 hours we would be over on every one, as we have been. | Dmitri Mills; timesheets |
| 2 | We pull each TMS table in whole, with its keys, once. Later requests use it as it stands. | The old projects pulled filtered pieces, so their 24.2 hours may be a little light for whole tables. The contingency is there for that. | Dmitri Mills |
| 3 | Every other EST-03 unit and the 40% of add-ons stay as they are. | Twelve finished projects come within about 2% of the standard on all of them. SEC and PLT have no history here, so 40 and 60 hours are the standard and nothing more. | Rosemary Clark, owner of EST-03 |
| 4 | Help after go-live is 12% of project hours. | EST-03 stops at go-live. The committee counts 60 more days. The tickets are in OPS / SUP, so the project register does not show them. | Timesheets |
| 5 | Contingency is 12% of our labor, inside each amount. | The worst miss among the 12 finished projects once the TMS hours are corrected. It covers the work as listed. Anything added later is a change request with its own price: CR-2 on P24-03 more than doubled that job. | Rosemary Clark |
| 6 | A shared part is charged to the first request in line that needs it. | PR-26-011 carries the server, its licence and TruTrack. If it is not approved, the next request pays for them. Change the order on Inputs to see it. | Capital committee |
| 7 | All four requests run on one new virtual server, 8 vCPU and 128 GB, SQL Server 2022 Standard. | SFRPT01 averages 88% busy from 7 to 9 in the morning, and SQL Server 2016 goes out of Microsoft support on July 14, 2026. Assumes the host cluster has the 128 GB Darnell offered. | Darnell Lee |
| 8 | The licence is four 2-core packs with Software Assurance. | The \$7,740 quote was for a 4-core physical machine. A virtual machine under the 2022 terms needs Software Assurance, and 8 vCPU needs four packs. Have Plains Meridian confirm in writing and re-issue the quote. It is good through June 30, 2026. | Plains Meridian; Darnell Lee |
| 9 | No live second copy. | Dispatch gets its own small table of trucks on site, refreshed every few minutes. Big month-end reports run before 5 am or after hours with a limit on how much of the server they can use. Before release 011-B goes live we run the largest report while dispatch uses the screen. We propose that the … | Raymond Shaw |
| 10 | One position a minute for every truck, kept seven years on line. | Ten-second positions would fill the array in the second year. The most exact record stays in TruTrack for 24 months. We do not know why the rate changed in February. | Raymond Shaw |
| 11 | Dwell history starts in June 2024. | TruTrack deletes positions after 24 months. We ask for the history the first week of June 2026. Every month we wait loses a month. By June 2027 Raymond will have his three years. | TruTrack; Raymond Shaw |
| 12 | Redbed's site boundaries arrive by June 12, 2026. | They are in Exhibit D of the amendment. We were given pages 2 and 3 only. Release 011-A cannot be tested without them. | Raymond Shaw |
| 13 | Appointments are copied every day from the first day. | The TMS overwrites an appointment when it changes, and Redbed free time starts from the scheduled one. | Dmitri Mills |
| 14 | Check-call times are never used as Redbed proof. | Section 4.3 rules out times keyed by a driver or dispatcher. Where positions are missing, the stop is marked and not billed under 4.3. | Raymond Shaw; Billing |
| 15 | If release 011-A slips past September 11, it waits until November 20. | That would be about seven weeks of Redbed detention, roughly \$32,000 at \$19,400 a month. The stopgap is for Billing to pull the positions for those loads, about 70 a month, from the TruTrack portal by hand. | Raymond Shaw |
| 16 | Dispatch, terminal managers and supervisors see "OK" or "Call Safety". Nobody outside Safety sees a reason or a test result. | 49 CFR 382.401 calls for controlled access to test records and 382.405 limits their release. If the screen gave every reason but one, people would guess the other. Lori should have counsel confirm the wording. | Lori West; counsel |
| 17 | Safety matches former drivers back to January 2022. | Lori's spreadsheet covers current people only, and TMS driver codes are re-used. PayWright hire and end dates will settle most of them. Her staff settles the rest. | Lori West |
| 18 | TruTrack hours and safety events count as one interface. | One vendor and one sign-on, built after the position feed. If they turn out to be two, Options part 4 shows what it adds. It would fit in the PR-26-012 contingency. | TruTrack |
| 19 | The foremen clean up the three trailer spreadsheets before June 1, and settle the 60 or so trailer numbers that do not match. | Marvin offered the first part. Their time is not in our hours. | Marvin Stallworth |
| 20 | Driver pay in PR-26-017 is a restricted data set. | Settlements show what each driver earned. The people who quote rates need the cost of the load, not the name. | Janet Spencer |
| 21 | Only IS time is counted. | The committee guide says our own people's time. Past timesheets hold IS hours only, so testing by dispatch, Safety, Billing and Accounting is not priced. | Janet Spencer |
| 22 | Planned project hours per week are what we get. | Dmitri has averaged about 16 in weeks with project work, but 27 in the weeks he was needed full time on source work. Every promised date still holds at 85% of plan. Redbed still makes September 11 at 75%. | Rosemary Clark |
| 23 | Nobody is out beyond the IS calendar, and there is no project work from December 21 to January 4. | People took about 18 days a year in 2024 and 2025, and the calendar lists fewer. The cushion covers it. | Rosemary Clark |
| 24 | Dmitri is the only person who can do the TMS work. | An outside developer cost 36 hours a table on P24-07 and still took 12 of his. If he is out for more than three weeks this summer, the September date is at risk and there is no one to call. | Rosemary Clark |
| 25 | Capital: build, test, install, licence. Expense: requirements, history loads, training, help after go-live, Software Assurance, TruTrack. | ASC 350-40 before ASU 2025-06. Project management follows the rest of the request. Contingency splits like the labor. We do not know the company's capitalization threshold. | Accounting |
| 26 | Not in any price: moving the 14 report databases already on SFRPT01. | They will be on an unsupported server after July 14, 2026. That needs its own plan and its own number. | Rosemary Clark; Darnell Lee |

**Sheet: Components**

| Parts list, with shared parts counted once |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N. Choi's list of 04/09/2026, plus the parts it was missing. A shared part is charged to the first request in line that needs it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grey rows are already paid for by a request earlier in line. Green rows were added to the original list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Working columns for the Options tab: first use of each part inside each mix. |
| Request | Item | Code | Part | System | Source | Shared key | Release | Order in line | First order for key | Counted here? 1/0 | Counted if alone | Unit hours | Hours charged | Note | In? Our plan: 011, 014, 012 |
| PR-26-011 | 011-01 | SRC-TMS | Order header | TMS (IBM i) | ORDHDR | SRC ORDHDR | 011-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-011 | 011-02 | SRC-TMS | Order stops | TMS (IBM i) | ORDSTP | SRC ORDSTP | 011-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-011 | 011-03 | SRC-TMS | Customer master | TMS (IBM i) | CUSMST | SRC CUSMST | 011-B | 1 | 1 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-011 | 011-04 | SRC-TMS | Shipper / consignee locations | TMS (IBM i) | LOCMST | SRC LOCMST | 011-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-011 | 011-05 | SRC-TMS | Tractor master | TMS (IBM i) | TRCMST | SRC TRCMST | 011-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-011 | 011-06 | SRC-TMS | Appointment schedule | TMS (IBM i) | APTSCH | SRC APTSCH | 011-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 | Appointment changes overwrite. Copied from the first day, so we keep what the appointment was. | 1 |
| PR-26-011 | 011-07 | SRC-TMS | Detention terms by customer | TMS (IBM i) | RATDTN | SRC RATDTN | 011-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-011 | 011-08 | SRC-TMS | Driver master | TMS (IBM i) | DRVMST | SRC DRVMST | 012-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 | Built with release 012-A, which needs it first. Charged here because this request is first in line. | 1 |
| PR-26-011 | 011-09 | SRC-TMS | Dispatch status log | TMS (IBM i) | DSPLOG | SRC DSPLOG | 012-A | 1 | 1 | 1 | 1 | 24.2 | 24.2 | Built with release 012-A. Check-call times do not count as proof for Redbed (4.3). Kept for other customers and for Lori's late loads. | 1 |
| PR-26-011 | 011-10 | SRC-TMS | Invoice header | TMS (IBM i) | INVHDR | SRC INVHDR | 011-B | 1 | 1 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-011 | 011-11 | IFC | ELD truck position feed | TruTrack API | /positions | IFC 011-11 | 011-A | 1 | 1 | 1 | 1 | 44 | 44 | Loaded at one position a minute. | 1 |
| PR-26-011 | 011-12 | DIM | Driver match table | Reporting | DRVMST + ELD driver ID | DIM Driver match | 012-A | 1 | 1 | 1 | 1 | 16 | 16 | Built with release 012-A. One driver match table, with room for the PayWright number and start and end dates, because TMS codes get re-used. | 1 |
| PR-26-011 | 011-13 | DIM | Customer | Reporting | CUSMST | DIM Customer | 011-B | 1 | 1 | 1 | 1 | 16 | 16 |   | 1 |
| PR-26-011 | 011-14 | DIM | Location with site boundary | Reporting | LOCMST | DIM Location | 011-A | 1 | 1 | 1 | 1 | 16 | 16 |   | 1 |
| PR-26-011 | 011-15 | DIM | Tractor | Reporting | TRCMST + ELD unit | DIM Tractor | 011-A | 1 | 1 | 1 | 1 | 16 | 16 |   | 1 |
| PR-26-011 | 011-16 | FCT | Stop events (arrive / depart) | Reporting | ORDSTP + positions | FCT 011-16 | 011-A | 1 | 1 | 1 | 1 | 30 | 30 |   | 1 |
| PR-26-011 | 011-17 | FCT | Detention charge | Reporting | Stop events + RATDTN + INVHDR | FCT 011-17 | 011-A | 1 | 1 | 1 | 1 | 30 | 30 |   | 1 |
| PR-26-011 | 011-18 | RPT | Detention invoice backup sheet | Reporting |   | RPT 011-18 | 011-A | 1 | 1 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-011 | 011-19 | RPT | Detention owed vs. billed by customer | Reporting |   | RPT 011-19 | 011-B | 1 | 1 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-011 | 011-20 | RPT | Dwell time by site | Reporting |   | RPT 011-20 | 011-B | 1 | 1 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-011 | 011-21 | SCR | Dispatch dwell screen | Reporting |   | SCR 011-21 | 011-B | 1 | 1 | 1 | 1 | 24 | 24 |   | 1 |
| PR-26-011 | 011-22 | HST | Dwell history load | TruTrack API | /positions | HST 011-22 | 011-B | 1 | 1 | 1 | 1 | 24 | 24 | Three years asked. TruTrack keeps 24 months. Raw history is pulled the first week. | 1 |
| PR-26-011 | 011-P1 | PLT | New database server | New |   | PLT Reporting server | 011-A | 1 | 1 | 1 | 1 | 60 | 60 | ADDED. Not on the list. SFRPT01 runs at 88% in the morning and its SQL Server 2016 goes out of support July 14, 2026. One server serves all four. | 1 |
| PR-26-011 | 011-P2 | BUY-LIC | Database licence for the server | Purchase |   | BUY Licence | 011-A | 1 | 1 | 1 | 1 | 0 | 0 | ADDED. See Purchases. | 1 |
| PR-26-011 | 011-P3 | BUY-ELD | TruTrack automated access | Purchase |   | BUY TruTrack | 011-A | 1 | 1 | 1 | 1 | 0 | 0 | ADDED. One subscription covers positions, hours and safety events. | 1 |
| PR-26-012 | 012-01 | SRC-TMS | Driver master | TMS (IBM i) | DRVMST | SRC DRVMST | 012-A | 3 | 1 | 0 | 1 | 24.2 | 0 |   | 1 |
| PR-26-012 | 012-02 | SRC-TMS | Driver qualification file index | TMS (IBM i) | DRVQAL | SRC DRVQAL | 012-A | 3 | 3 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-012 | 012-03 | SRC-TMS | Dispatch status log | TMS (IBM i) | DSPLOG | SRC DSPLOG | 012-A | 3 | 1 | 0 | 1 | 24.2 | 0 |   | 1 |
| PR-26-012 | 012-04 | SRC-TMS | Order header | TMS (IBM i) | ORDHDR | SRC ORDHDR | 012-A | 3 | 1 | 0 | 1 | 24.2 | 0 |   | 1 |
| PR-26-012 | 012-05 | SRC-TMS | Order stops | TMS (IBM i) | ORDSTP | SRC ORDSTP | 012-A | 3 | 1 | 0 | 1 | 24.2 | 0 |   | 1 |
| PR-26-012 | 012-06 | SRC-TMS | Accident register | TMS (IBM i) | ACCHDR | SRC ACCHDR | 012-A | 3 | 3 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-012 | 012-07 | SRC-TMS | Roadside violations | TMS (IBM i) | VIOLTN | SRC VIOLTN | 012-A | 3 | 3 | 1 | 1 | 24.2 | 24.2 |   | 1 |
| PR-26-012 | 012-08 | SRC-TMS | Tractor master | TMS (IBM i) | TRCMST | SRC TRCMST | 012-A | 3 | 1 | 0 | 1 | 24.2 | 0 |   | 1 |
| PR-26-012 | 012-09 | IFC | ELD hours-of-service and safety events | TruTrack API | /hos, /events | IFC 012-09 | 012-A | 3 | 3 | 1 | 1 | 44 | 44 | Counted as one: one vendor, one sign-on, built right after the position feed. If it has to be two, add one IFC (Inputs, unit price table). | 1 |
| PR-26-012 | 012-10 | IFC | PayWright employee export | PayWright (hosted) | EMPEXP.csv | IFC PayWright export | 012-A | 3 | 3 | 1 | 1 | 44 | 44 |   | 1 |
| PR-26-012 | 012-11 | IFC | Testing lab results file | Lab SFTP | RESULTS.csv | IFC 012-11 | 012-B | 3 | 3 | 1 | 1 | 44 | 44 | Goes only into the restricted data set. Dispatch never sees it. | 1 |
| PR-26-012 | 012-12 | DIM | Driver cross-reference | Reporting | DRVMST + ELD + PayWright IDs | DIM Driver match | 012-A | 3 | 1 | 0 | 1 | 16 | 0 |   | 1 |
| PR-26-012 | 012-13 | DIM | Tractor | Reporting | TRCMST + ELD unit | DIM Tractor | 012-A | 3 | 1 | 0 | 1 | 16 | 0 |   | 1 |
| PR-26-012 | 012-14 | DIM | Safety event type | Reporting | new | DIM 012-14 | 012-A | 3 | 3 | 1 | 1 | 16 | 16 |   | 1 |
| PR-26-012 | 012-15 | FCT | Safety events | Reporting |   | FCT 012-15 | 012-A | 3 | 3 | 1 | 1 | 30 | 30 |   | 1 |
| PR-26-012 | 012-16 | FCT | Driver qualification status | Reporting |   | FCT 012-16 | 012-A | 3 | 3 | 1 | 1 | 30 | 30 |   | 1 |
| PR-26-012 | 012-17 | FCT | Monthly driver score | Reporting |   | FCT 012-17 | 012-A | 3 | 3 | 1 | 1 | 30 | 30 |   | 1 |
| PR-26-012 | 012-18 | RPT | Driver scorecard | Reporting |   | RPT 012-18 | 012-A | 3 | 3 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-012 | 012-19 | RPT | Expiring documents, 60 days | Reporting |   | RPT 012-19 | 012-A | 3 | 3 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-012 | 012-20 | RPT | Hours-of-service violations by terminal | Reporting |   | RPT 012-20 | 012-A | 3 | 3 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-012 | 012-21 | RPT | Accident register | Reporting |   | RPT 012-21 | 012-A | 3 | 3 | 1 | 1 | 12 | 12 | Moved over as it is today. | 1 |
| PR-26-012 | 012-22 | RPT | Insurance renewal summary | Reporting |   | RPT 012-22 | 012-A | 3 | 3 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-012 | 012-23 | SCR | "OK to drive" screen | Reporting |   | SCR 012-23 | 012-B | 3 | 3 | 1 | 1 | 24 | 24 | Shows green or "Call Safety". No reason and no test result. | 1 |
| PR-26-012 | 012-24 | HST | Accident and violation history load | TMS (IBM i) | ACCHDR, VIOLTN | HST 012-24 | 012-A | 3 | 3 | 1 | 1 | 24 | 24 |   | 1 |
| PR-26-012 | 012-P1 | PLT | New database server | New |   | PLT Reporting server | 012-A | 3 | 1 | 0 | 1 | 60 | 0 | ADDED. Not on the list. SFRPT01 runs at 88% in the morning and its SQL Server 2016 goes out of support July 14, 2026. One server serves all four. | 1 |
| PR-26-012 | 012-P2 | BUY-LIC | Database licence for the server | Purchase |   | BUY Licence | 012-A | 3 | 1 | 0 | 1 | 0 | 0 | ADDED. See Purchases. | 1 |
| PR-26-012 | 012-P3 | BUY-ELD | TruTrack automated access | Purchase |   | BUY TruTrack | 012-A | 3 | 1 | 0 | 1 | 0 | 0 | ADDED. One subscription covers positions, hours and safety events. | 1 |
| PR-26-012 | 012-S1 | SEC | Lab results, limited to Safety | New |   | SEC Lab results | 012-B | 3 | 3 | 1 | 1 | 40 | 40 | ADDED. Not on the list. Three named people, separate role, access log, sign-off by Lori. | 1 |
| PR-26-014 | 014-01 | SRC-SQL | Work orders | ShopLine (SQL Server) | WORKORD | SRC WORKORD | 014-B | 2 | 2 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-014 | 014-02 | SRC-SQL | Work order lines | ShopLine (SQL Server) | WOLINE | SRC WOLINE | 014-B | 2 | 2 | 1 | 1 | 12 | 12 |   | 1 |
| PR-26-014 | 014-03 | SRC-SQL | Parts | ShopLine (SQL Server) | PARTS | SRC PARTS | 014-B | 2 | 2 | 1 | 1 | 12 | 12 |   | 1 |

… (61 more rows and more columns in the original file)

… (4 more sheets in the original file: History, Calendar, Checks, Timesheets)

## FY27\_database\_requests\_memo.docx

[Open the file](output/FY27_database_requests_memo.docx) · Word document, 95 KB

Salt Fork Tank Lines, Inc. \| Information Systems

**Memorandum**

**To** Capital Committee: Janet Spencer (chair), Raymond Shaw, Lori West, General Manager

**From** Rosemary Clark, Director of Information Systems, and Alexis Green, Database Architect

**Date** April 24, 2026, for the May 12 meeting

**Subject** The four FY27 database requests

We ask the committee to approve three of the four requests, for **\$207,900** of the \$220,000 pool, and to hold the fourth, load and lane profitability. All four together would cost \$276,600, which is \$56,600 more than the pool.

[TABLE]

Hours and dollars run from approval through 60 days after each piece goes live. Amounts are rounded up to the next \$100. The dates are ones we would promise, not the best case. They still hold if our people get only 85% of the project hours we planned for them.

##### What you would get, and what we would do differently

**1. Detention and dwell time, \$114,500.** Redbed stops paying detention on October 1 unless the arrival and departure times come from the truck. That is \$19,400 a month. October falls inside the fall freeze, when nothing new goes live, so the Redbed piece has to be working by September 11. We plan on September 4. The other customers, the plant reports and the dispatch screen follow in January. This amount also pays for a new reporting server that all the requests share, and for the TruTrack data subscription that Lori's request uses too. The whole amount is about six months of Redbed detention. The present server runs near its limit every morning, and Microsoft stops supporting its database software on July 14.

We would change three things Raymond asked for:

- **No live second copy of the database.** It would add about \$187,500, nearly the whole pool. Instead the dispatch screen reads its own small table, and big reports run outside dispatch's busy hours. Before dispatch depends on it, we will run our largest report against it and show Raymond the result. If it slows down, a small separate server for dispatch would cost about \$6,900.

- **One truck position a minute, kept seven years,** not one every ten seconds. That is close enough for Redbed, which asks for five minutes. It takes a sixth of the space.

- **Two years of back history, not three.** TruTrack deletes anything older than 24 months. If we ask in the first week of June, Raymond will have his three years by June 2027.

**2. Tank test dates and trailer cost, \$35,400.** Tests due, the past-due list and the foremen's lookup go live September 11, before the freeze. Two trailers past their pressure test hauled in February, so this should not wait for winter. It can run beside the Redbed work because it is mostly Nadia's time and shop data. If the two collide, Redbed goes first and this waits until November 20. Cost per trailer and outside-shop spending follow in February.

**3. Driver scorecard and "OK to drive," \$58,000.** The scorecard, the expiring-documents list and the underwriter's page go live December 11, in time for the January 1 renewal. The "OK to drive" screen follows in March. We would not put drug and alcohol results on it. Federal rules (49 CFR 382.401 and 382.405) call for those records to be kept under controlled access and limit who may see them. Dispatch would see "OK" or "Call Safety," with no reason given. The results stay with Lori and her two people. We ask Lori to have counsel confirm this.

##### Why we would hold load and lane profitability

It is a good request, and it costs \$68,700 after the other three. Only \$12,100 would be left. That will not buy a useful part of it: pulling the eight dispatch-system tables it still needs costs about \$26,700 by itself.

Janet needs it by February 1 for FY28 budget work. Behind the other three, the earliest it could finish is April 23, 2027. It could make February 1 only by going ahead of Lori's scorecard, which would then miss the insurance renewal. If the committee would rather have it in place of Lori's request, those three come to about \$224,100, which is \$4,100 over the pool with contingency in it.

Waiting does not waste anything. The first three requests build more than half of what it needs: alone it would cost about \$153,000. We would like to bring it back first in line for FY28, when it could be ready for FY29 budget work.

##### Why the first count looked smaller

Nadia's first pass came to 2,498 hours, about \$180,000, so it looked as though all four would fit. She was right to count from the forms, and the workbook starts from her list. Four things moved it. Counting shared parts once took out 487 hours. Going the other way, our last seven projects that used the dispatch system took twice our standard hours for each table. The first pass also had no server, licence or subscription in it, and no help after go-live, which has run 12% of project hours.

The contingency is 12% of our labor. That is the most any of our last 12 finished projects ran over, once the dispatch-system hours are corrected. It covers the work described here. If someone adds to a request later, we will bring you a new price.

##### Capital, expense and running costs

|                                    | **Amount to approve** | **Capital**   | **Expense**  | **Running cost, year 2** | **Running cost, year 3** |
|------------------------------------|-----------------------|---------------|--------------|--------------------------|--------------------------|
| Detention and dwell time           | \$114,500             | \$71,332      | \$43,168     | \$13,416                 | \$13,416                 |
| Tank test dates and trailer cost   | \$35,400              | \$26,262      | \$9,138      | \-                       | \-                       |
| Driver scorecard and "OK to drive" | \$58,000              | \$44,909      | \$13,091     | \-                       | \-                       |
| **Total**                          | **\$207,900**         | **\$142,502** | **\$65,398** | **\$13,416**             | **\$13,416**             |

The split follows ASC 350-40 as it stood before ASU 2025-06, and Accounting will review it. Building, testing and the licence are capital. Requirements, loading old records, training, help after go-live, software maintenance and TruTrack are expense. The running cost is TruTrack, at \$1,118 a month. Separately, the company will need more disk space around FY29, \$31,400 at today's price. Normal growth would call for it a year or two later anyway.

##### When each piece would be finished

(picture)

Bars are planned work. Dotted lines are cushion. Diamonds are the dates we would promise.

##### What could change these numbers

- **Dmitri is the only person who knows the dispatch system.** If he is out more than about three weeks this summer, the Redbed date is in trouble. Hiring the work out does not solve it, because the contractor needs his time too.

- **The Redbed site boundaries.** They are in Exhibit D of the amendment, which we have not seen. We need them from Raymond by June 12.

- **The licence price is good through June 30.** The quote we have is for a smaller machine and the wrong kind of licence, so we are asking for a corrected one at the prices already listed.

- **Approving fewer than three.** The server and TruTrack are in the first amount. If detention is not approved, the next request has to carry them. The workbook shows every combination we thought you might ask about.

- **Not in any amount:** moving the 14 report databases that already run on the old server. They will be on unsupported software after July 14. We will bring a separate plan for that.
