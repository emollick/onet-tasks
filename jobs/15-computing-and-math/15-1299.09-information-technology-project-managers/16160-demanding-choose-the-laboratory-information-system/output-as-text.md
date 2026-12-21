# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LIMS\_comparison\_workbook.xlsx

[Open the file](output/LIMS_comparison_workbook.xlsx) · Excel workbook, 1.9 MB

**Sheet: Summary**

| LIMS selection: summary of the comparison |   |   |   |   |   |
|---|---|---|---|---|---|
| Project IS-2026-04. Every figure on this sheet is a formula that points to the sheets behind it. |   |   |   |   |   |
|   | Corvane | Halvorsen | Quillen | Truebatch | Where it comes from |
| Five-year price as proposed | 696068 | 1118986 | 449743 | 977400 | Proposals. Not comparable: each vendor assumed its own quantities. |
| Five-year evaluated cost | 1,010,034.54 | 1,219,046.14 | 457143 | 763607 | Cost |
| Within the \$800,000 limit? | No | No | Yes | Yes | Board resolution 2026-07 |
| Calendar 2026 cash as offered | 265440 | 373662 | 142000 | 323300 | Cash 2026 |
| Within the \$230,000 limit? | No | No | Yes | No | Truebatch fits once 40% or more of one-time charges moves to 2027 |
| 2026 cash on the payment terms we ask for |   |   |   | 202500 | Cash 2026 |
| Mandatory: not met or not shown | 3 | 0 | 1 | 0 | Mandatory. Corvane: M-03, M-05, M-11. Quillen: M-07. |
| Mandatory: open or partly met | 1 | 0 | 0 | 3 | Truebatch: M-11, M-13, M-14, all closable in the contract. Corvane: M-09. |
| Earliest go-live: vendor plan, our hours, charter blackouts | 2027-03-31 | 2027-10-01 | 2026-11-02 | 2027-02-21 | Schedule. Planned Truebatch date is 1 March 2027. Corvane excludes validation. |
| Isotope dilution in the LIMS by 1 July 2027? | Not with validation | No | No commitment | Yes | Corvane with validation added finishes October 2027 |
| Hours needed from our people | 600 | 1710 | 340 | 1060 | Schedule. Corvane and Quillen leave validation out. |
| Panel technical points (of 70) | 59.0667 | 54.5867 | 51.7 | 50.3 | Scores |
| Panel total with prices as proposed (of 100) | 78.4502 | 66.6443 | 81.7 | 64.1043 | Scores, table A |
| Panel total at evaluated cost (of 100) | 72.6447 | 65.8367 | 81.7 | 68.2599 | Scores, table B |
| Charter ranking among vendors that can be awarded | not ranked | 73.3786 | not ranked | 80.3 | Scores, table C |
| Recommendation: Truebatch, on conditions |   |   |   |   |   |
| Truebatch is the only vendor that can meet every mandatory requirement, the \$800,000 limit and the 1 July 2027 PFAS date. It needs new payment terms to meet the 2026 cash limit. |   |   |   |   |   |
| Fallback is Halvorsen, which meets all 14 mandatory requirements but needs a board vote on both money limits. |   |   |   |   |   |
| What we would buy from Truebatch |   |   |   |   |   |
| Item | Quantity | Unit price | Amount |   | Basis |
| Concurrent licenses, full year | 80 | 1180 | 94400 |   | July 2025 peak of 72 plus 10%, next pack of five. Year 1 at half. |
| Truebatch Link connections, one time | 19 | 2900 | 55100 |   | 19 shares, databases and ports serve all 57 instruments |
| Implementation, fixed | 1 | 128000 | 128000 |   | Travel included |
| Migration Option B | 1 | 38000 | 38000 |   | 24 months loaded, all since 2016 archived |
| Archive audit trail | 1 | 6500 | 6500 |   | Needed for M-09 |
| Validation pack | 1 | 14000 | 14000 |   | Protocol and executed scripts |
| Archive hosting, per year from Year 2 | 1 | 3600 | 3600 |   |   |
| One-time charges (rows 28 to 32) |   |   | 241600 |   |   |
| Checks |   |   |   |   |   |
| Cost bridge agrees with cost blocks | OK |   |   |   |   |
| Work order file agrees with monthly counts for 2025 | OK |   |   |   |   |
| Sensitivity base case agrees with Cost | OK |   |   |   |   |
| Truebatch proposal adds up to its stated total | OK |   |   |   |   |
| Cash by calendar year agrees with evaluated cost | OK |   |   |   |   |
| Planned go-live is on or after the earliest date and by 30 April 2027 | OK |   |   |   |   |
| Panel averages agree with the panel summary sheet (59.1, 54.6, 51.7, 50.3) | OK |   |   |   |   |
| Assumptions the papers leave open |   |   |   |   |   |
| Truebatch has not yet confirmed 80 licenses or 19 connections. Both follow its own definitions and are the first thing to get in writing. |   |   |   |   |   |
| Year 1 Corvane records count only from Phase 1 live (30 November 2026). Counting a full year would put Year 1 in Band B and add \$28,000. |   |   |   |   |   |
| June 2026 hours are the full-month figure, used from 15 June on. Hours are spread evenly across each month. |   |   |   |   |   |
| Archive hosting is assumed to rise 8% a year in Years 4 and 5, like the licenses. |   |   |   |   |   |
| Extended support for a vendor that goes live after 30 June 2027 needs both blocks. Costs that rest on references, not on an offer, are kept out of the evaluated cost and shown on Sensitivity. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: prices, rules and dates |   |   |
|---|---|---|
| Blue on cream = typed in from a source document. Change one here and everything downstream moves. |   |   |
| Item | Value | Source |
| Board and charter rules |   |   |
| Five-year evaluated cost limit | 800000 | Charter s.3, board resolution 2026-07 |
| Calendar 2026 cash limit, all vendors, extended support included | 230000 | Charter s.3 |
| Target signature | 2026-06-01 | Charter s.7 |
| Earliest kickoff | 2026-06-15 | Charter s.7 |
| Contingency on one-time vendor charges | 0.1 | Charter s.5 |
| Yearly increase where the contract has no cap | 0.08 | Charter s.5, on the last fixed price |
| Margin on July 2025 peak sign-ins | 0.1 | Charter s.5, then rounded up to the pack size sold |
| PFAS isotope dilution must be calculated in, and reported from, the LIMS by | 2027-07-01 | Charter s.3, Front Range contract |
| BenchTrack 6 extended support |   |   |
| Price of one six-month block | 34500 | 12\_benchtrack\_support\_extension.eml. Sold whole, no proration. |
| Standard support ends | 2026-12-31 | Same. Nothing to buy if we are off BenchTrack by this date. |
| Block 1 covers to (order by 30 Sep 2026) | 2027-06-30 | Same |
| Block 2 covers to (order by 31 Mar 2027) | 2027-12-31 | Same. No support of any kind after this. |
| Corvane |   |   |
| Fee per connected instrument, Year 1 | 420 | Proposal s.7; counted per physical instrument, Appendix A.4 |
| Yearly increase, platform and instruments (fixed) | 0.03 | Proposal s.7 |
| Implementation, fixed fee | 95000 | Proposal s.7 |
| Data load, 24 months | 28000 | Proposal s.7 |
| Band A: lowest Sample Records a year | 0 | Proposal s.7 band table |
| Band A: annual fee at Year 1 prices | 84000 | Over 160,000 (Band E) is by quotation; not reached |
| Band B: lowest Sample Records a year | 75001 | Proposal s.7 band table |
| Band B: annual fee at Year 1 prices | 112000 | Over 160,000 (Band E) is by quotation; not reached |
| Band C: lowest Sample Records a year | 100001 | Proposal s.7 band table |
| Band C: annual fee at Year 1 prices | 146000 | Over 160,000 (Band E) is by quotation; not reached |
| Band D: lowest Sample Records a year | 125001 | Proposal s.7 band table |
| Band D: annual fee at Year 1 prices | 183000 | Over 160,000 (Band E) is by quotation; not reached |
| Five-year price as proposed | 696068 | Proposal s.7 |
| Batch QC scripting paid by a reference lab | 61000 | 08 notes, Gulf Prairie. Not in the evaluated cost; used on Sensitivity only. |
| Halvorsen |   |   |
| Full named user, per year | 1020 | Proposal s.5 |
| View-only named user, per year | 210 | Proposal s.5 |
| Yearly increase (fixed) | 0.04 | Proposal s.5 |
| Implementation hours, estimate | 1480 | Proposal s.5. Billed as worked; not a ceiling. |
| Hourly rate | 195 | Proposal s.5 |
| Travel, estimate | 22000 | Proposal s.5 |
| Five-year price as proposed | 1118986 | Proposal s.5 |
| Reference lab: hours estimated | 1150 | 08 notes, state agriculture laboratory |
| Reference lab: hours billed | 1910 | Same |
| Quillen |   |   |
| Site subscription, Year 1 | 68000 | Proposal s.5. Any number of users, instruments or samples. |
| Yearly increase (fixed) | 0.05 | Proposal s.5 |
| Upgrade services, fixed | 74000 | Proposal s.5 |
| Five-year price as proposed | 449743 | Proposal s.5 |
| Truebatch |   |   |
| Concurrent license, per year | 1180 | Proposal s.8.1 |
| Licenses per pack | 5 | Proposal s.4 |
| Year 1 share billed while implementing | 0.5 | Proposal s.8.1 |
| Truebatch Link, per connection, one time | 2900 | Proposal s.8.1; per share, database or network port, s.3 |
| Implementation services, fixed, travel included | 128000 | Proposal s.8.1 |
| Migration Option A, all data from January 2016 | 86000 | Proposal s.6.1 |
| Migration Option B, 24 months plus archive | 38000 | Proposal s.6.2 |
| Archive hosting, per year from Year 2 | 3600 | Proposal s.6.2 |
| Audit trail added to the archive | 6500 | Proposal s.6.3. Needed to meet M-09 under Option B. |
| Validation pack | 14000 | Proposal s.8.1 |
| Licenses assumed in the proposal | 110 | Proposal s.4, "two-thirds rule" |
| Connections assumed in the proposal | 57 | Proposal s.8.1, RFP instrument count |

… (8 more rows in the original file)

**Sheet: Quantities**

| Quantities: what we would be billed for, counted the way each contract counts it |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 1. Concurrent licenses (Truebatch) |   |   |   |   |   |   |
| Peak people signed in at once, July 2025 | 72 |   |   |   |   | One person on two workstations holds one license. View-only staff included, service accounts not. |
| Peak plus 10% | 79.2 |   |   |   |   | Charter s.5 |
| Licenses to buy | 80 |   |   |   |   | Rounded up to the next pack of five. The proposal assumed 110. |
| 2. Instruments and connections |   |   |   |   |   |   |
| Physical instruments in service | 57 |   |   |   |   | Corvane bills each instrument, even when it reaches the platform through another data system (A.4). |
| Distinct connections | 19 |   |   |   |   | Truebatch bills each share, database or port. Halvorsen's gateway counts the same way; up to 25 channels are in its base price. The proposal assumed 57. |
| 3. Named users (Halvorsen) |   |   |   |   |   |   |
| Role | Denver | Grand Junction | Total |   |   |   |
| Analyst - organics | 38 | 0 | 38 |   |   | Source: 09\_lab\_operations\_data.xlsx, User accounts, 28 February 2026. |
| Analyst - inorganics | 36 | 5 | 41 |   |   |   |
| Sample receiving | 18 | 3 | 21 |   |   |   |
| Reporting / project management | 25 | 1 | 26 |   |   |   |
| QA | 7 | 0 | 7 |   |   |   |
| Supervisor | 8 | 1 | 9 |   |   |   |
| View only | 20 | 1 | 21 |   |   |   |
| Service account | 9 | 0 | 9 |   |   |   |
| Full named users | 142 |   |   |   |   | No added headcount planned for PFAS. |
| View-only named users | 21 |   |   |   |   | Service accounts (row 21) are not people and are not licensed. |
| 4. Sample Records (Corvane) |   |   |   |   |   |   |
|   | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Basis |
| Field samples, forecast | 64000 | 70600 | 73100 | 75800 | 78500 | Field samples only, so QC must be added. |
| QC records per field sample, calendar 2025 | 0.4801 | 0.4801 | 0.4801 | 0.4801 | 0.4801 | Blanks, LCS/LCSD, MS/MSD and duplicates each carry their own lab ID, so each is a Sample Record under A.3. |
| All records made in the year | 94727.2 | 104496 | 108196 | 112193 | 116189 |   |
| Share of base work logged in Corvane in the year | 0.4312 | 1 | 1 | 1 | 1 | Year 1 counts 1 December to 31 May only, because Phase 1 goes live 30 November 2026. PFAS starts January 2027, so all of it counts. |
| Sample Records on the platform | 43376.3 | 104496 | 108196 | 112193 | 116189 | The RFP figure of 60,000, which Corvane used for Band A, is field samples alone. |
| Band | A | C | C | C | C |   |
| Annual fee at Year 1 prices | 84000 | 146000 | 146000 | 146000 | 146000 |   |
| QC rate below which Year 2 would fall to Band B |   | 0.4164 |   |   |   |   |

**Sheet: Cost**

| Five-year evaluated cost (charter section 5) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sixty months from 1 June 2026. Dollars as billed, no discounting, no sales tax, no cost for our own staff time. |   |   |   |   |   |   |   |
| Corvane |   |   |   |   |   |   |   |
| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Basis |
| Platform, by band | 84000 | 150380 | 154891 | 159538 | 164324 | 713134 | Band from Quantities section 4, plus 3% a year. A higher band applies to the whole year and is billed in arrears (A.5). |
| Connected instruments | 23940 | 24658.2 | 25397.9 | 26159.9 | 26944.7 | 127101 | 57 instruments, plus 3% a year |
| Implementation and 24-month data load | 123000 |   |   |   |   | 123000 | Fixed fees |
| Contingency | 12300 |   |   |   |   | 12300 | 10% of one-time charges |
| BenchTrack extended support | 34500 |   |   |   |   | 34500 | Corvane's own date, organics live 31 March 2027. Scripting, Level IV templates and validation help are extra and are not in this figure; see Sensitivity. |
| Evaluated cost | 277740 | 175038 | 180289 | 185698 | 191269 | 1,010,034.54 | OVER the limit by \$210,035 |
| Halvorsen |   |   |   |   |   |   |   |
| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Basis |
| Named user subscription | 149250 | 155220 | 161429 | 167886 | 174601 | 808386 | 142 full and 21 view-only users, plus 4% a year |
| Implementation and travel (estimates) | 310600 |   |   |   |   | 310600 | 1,480 hours at \$195 plus travel. Billed as worked, not capped. Gateway: 19 connections, 25 included. |
| Contingency | 31060 |   |   |   |   | 31060 | 10% of one-time charges |
| BenchTrack extended support | 69000 |   |   |   |   | 69000 | Number of six-month blocks follows from the go-live date on Schedule. Block 2 must be ordered by 31 March 2027, so it is also a Year 1 cost. |
| Evaluated cost | 559910 | 155220 | 161429 | 167886 | 174601 | 1,219,046.14 | OVER the limit by \$419,046 |
| Quillen |   |   |   |   |   |   |   |
| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Basis |
| Site subscription | 68000 | 71400 | 74970 | 78718.5 | 82654.4 | 375743 | Flat for up to 250 staff, plus 5% a year |
| Upgrade services | 74000 |   |   |   |   | 74000 | Fixed fee |
| Contingency | 7400 |   |   |   |   | 7400 | 10% of one-time charges |
| BenchTrack extended support | 0 |   |   |   |   | 0 | Waived if we sign BenchTrack Cloud by 30 June 2026 |
| Evaluated cost | 149400 | 71400 | 74970 | 78718.5 | 82654.4 | 457143 | Within the limit by \$342,857 |
| Truebatch (Option B with archive audit trail) |   |   |   |   |   |   |   |
| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Basis |
| Concurrent licenses | 47200 | 94400 | 94400 | 101952 | 110108 | 448060 | 80 licenses. Year 1 at half price, Years 2 and 3 fixed. Years 4 and 5 are at list price with no cap, so 8% a year. |
| Archive hosting | 0 | 3600 | 3600 | 3888 | 4199.04 | 15287 | From Year 2. Same 8% assumed after the fixed term. |
| Implementation services | 128000 |   |   |   |   | 128000 | Fixed fee, travel included |
| Truebatch Link | 55100 |   |   |   |   | 55100 | 19 connections |
| Migration Option B | 38000 |   |   |   |   | 38000 | 24 months loaded, everything since January 2016 in a read-only archive |
| Archive audit trail | 6500 |   |   |   |   | 6500 | Without it Option B does not meet M-09 |
| Validation pack | 14000 |   |   |   |   | 14000 | Protocol and executed scripts. Saves about 110 QA hours (240 against 130, H. Flores). |
| Contingency | 24160 |   |   |   |   | 24160 | 10% of one-time charges |
| BenchTrack extended support | 34500 |   |   |   |   | 34500 | Number of six-month blocks follows from the go-live date on Schedule. Block 2 must be ordered by 31 March 2027, so it is also a Year 1 cost. |
| Evaluated cost | 347460 | 98000 | 98000 | 105840 | 114307 | 763607 | Within the limit by \$36,393 |
| From the price proposed to the evaluated cost |   |   |   |   |   |   |   |
| Step | Corvane | Halvorsen | Quillen | Truebatch |   |   |   |
| Price as proposed | 696068 | 1118986 | 449743 | 977400 |   |   |   |
| Quantities counted from our records | 267167 | 0 | 0 | -269500 |   |   |   |
| Migration Option B, archive and audit trail in place of Option A | 0 | 0 | 0 | -27100 |   |   |   |
| Uncapped renewals at 8% a year | 0 | 0 | 0 | 24147 |   |   |   |
| Contingency | 12300 | 31060 | 7400 | 24160 |   |   |   |
| BenchTrack extended support | 34500 | 69000 | 0 | 34500 |   |   |   |
| Evaluated cost | 1010035 | 1219046 | 457143 | 763607 |   |   |   |
| Check against the blocks above (should be zero) | 0 | 0 | 0 | 0 |   |   |   |

**Sheet: Cash 2026**

| Cash paid to vendors in calendar 2026 (board limit \$230,000) |   |   |   |   |   |
|---|---|---|---|---|---|
| Includes BenchTrack extended support. Ten percent contingency is shown separately because it is not a billed amount. |   |   |   |   |   |
| As offered | Corvane | Halvorsen | Quillen | Truebatch | Basis |
| First-year subscription, paid at signature | 107940 | 149250 | 68000 | 47200 | All four bill the year in advance. Corvane bills the order-form band; any step up comes in arrears. |
| One-time charges falling due in 2026 | 123000 | 189912 | 74000 | 241600 | Corvane: half at signature, half at Phase 1 live, 30 Nov. Quillen: half at signature, half at go-live, 2 Nov. Truebatch: 60% at signature, 40% on delivery to test, about 2 Nov. Halvorsen: monthly on hours worked; share estimated below. |
| BenchTrack extended support, Block 1 | 34500 | 34500 | 0 | 34500 | Order by 30 September 2026, invoiced on order, net 30 |
| 2026 cash as offered | 265440 | 373662 | 142000 | 323300 |   |
| Over (under) the \$230,000 limit | 35440 | 143662 | -88000 | 93300 |   |
| Within the limit? | No | No | Yes | No |   |
| Truebatch payment terms: what we need to change |   |   |   |   |   |
|   | As offered | We ask | Could live with | Most we can pay | Basis |
| Share of one-time charges paid in 2026 | 1 | 0.5 | 0.6 | 0.6138 | Last column solves for exactly \$230,000, with nothing left for contingency. |
| One-time charges paid in 2026 | 241600 | 120800 | 144960 | 148300 |   |
| Year 1 subscription | 47200 | 47200 | 47200 | 47200 |   |
| BenchTrack Block 1 | 34500 | 34500 | 34500 | 34500 |   |
| 2026 cash | 323300 | 202500 | 226660 | 230000 | Most that can go to Truebatch itself in 2026 is the limit less Block 1: \$195,500. |
| Room left under \$230,000 | -93300 | 27500 | 3340 | 0 | At our ask, the room left covers the full contingency. At the fallback it does not, so extras would have to wait for January 2027. |
| Contingency on one-time charges, if all spent in 2026 | 24160 | 24160 | 24160 | 24160 |   |
| Halvorsen: share of services worked by 31 December 2026 | 0.6114 |   |   |   | Phases 1 and 2 done and phase 3 part done, by planned weeks. An estimate. Subscription and Block 1 alone leave about \$46,000 for services, or 237 of 1,480 hours. |
| Halvorsen as fallback, kickoff 13 July: 2026 cash, estimate | 353168 |   |   |   | First two phases worked by year end (Schedule). What the board would be asked to allow. |
| Truebatch by calendar year, on the payment terms we ask for |   |   |   |   |   |
| Calendar year | One-time | Subscription and archive | BenchTrack | Total | Note |
| 2026 | 120800 | 47200 | 34500 | 202500 | Yearly fees fall due each June |
| 2027 | 120800 | 98000 | 0 | 218800 |   |
| 2028 | 0 | 98000 | 0 | 98000 |   |
| 2029 | 0 | 105840 | 0 | 105840 |   |
| 2030 | 0 | 114307 | 0 | 114307 |   |
| Total before contingency | 241600 | 463347 | 34500 | 739447 |   |
| Contingency |   |   |   | 24160 |   |
| Evaluated cost |   |   |   | 763607 |   |

**Sheet: Schedule**

| Schedule: each vendor's plan run against the hours our people can give |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A phase ends when both its planned weeks and the hours it needs from each group have been used. Unused hours do not roll forward. Phases run in order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours our people can give, by month (G. Rivera, 18 March 2026), and running total at the start of each month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Days | QA | IT / LIMS | Organics | Inorg, wet | Receiving | Start: QA | Start: IT / LIMS | Start: Organics | Start: Inorg, wet | Start: Receiving |   |   |   |
| 2026-06-01 | 30 | 30 | 60 | 30 | 30 | 20 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| 2026-07-01 | 31 | 25 | 60 | 24 | 30 | 20 | 30 | 60 | 30 | 30 | 20 |   |   |   |
| 2026-08-01 | 31 | 25 | 60 | 24 | 30 | 20 | 55 | 120 | 54 | 60 | 40 |   |   |   |
| 2026-09-01 | 30 | 40 | 60 | 40 | 40 | 30 | 80 | 180 | 78 | 90 | 60 |   |   |   |
| 2026-10-01 | 31 | 0 | 60 | 50 | 50 | 40 | 120 | 240 | 118 | 130 | 90 |   |   |   |
| 2026-11-01 | 30 | 60 | 70 | 60 | 60 | 40 | 120 | 300 | 168 | 180 | 130 |   |   |   |
| 2026-12-01 | 31 | 40 | 50 | 40 | 40 | 30 | 180 | 370 | 228 | 240 | 170 |   |   |   |
| 2027-01-01 | 31 | 80 | 80 | 70 | 70 | 50 | 220 | 420 | 268 | 280 | 200 |   |   |   |
| 2027-02-01 | 28 | 80 | 80 | 70 | 70 | 50 | 300 | 500 | 338 | 350 | 250 |   |   |   |
| 2027-03-01 | 31 | 80 | 80 | 70 | 70 | 50 | 380 | 580 | 408 | 420 | 300 |   |   |   |
| 2027-04-01 | 30 | 80 | 80 | 60 | 60 | 40 | 460 | 660 | 478 | 490 | 350 |   |   |   |
| 2027-05-01 | 31 | 30 | 60 | 30 | 30 | 20 | 540 | 740 | 538 | 550 | 390 |   |   |   |
| 2027-06-01 | 30 | 25 | 60 | 24 | 30 | 20 | 570 | 800 | 568 | 580 | 410 |   |   |   |
| 2027-07-01 | 31 | 25 | 60 | 24 | 30 | 20 | 595 | 860 | 592 | 610 | 430 |   |   |   |
| 2027-08-01 | 31 | 25 | 60 | 24 | 30 | 20 | 620 | 920 | 616 | 640 | 450 |   |   |   |
| 2027-09-01 | 30 | 40 | 60 | 40 | 40 | 30 | 645 | 980 | 640 | 670 | 470 |   |   |   |
| 2027-10-01 | 31 | 80 | 80 | 60 | 60 | 40 | 685 | 1040 | 680 | 710 | 500 |   |   |   |
| 2027-11-01 | 30 | 80 | 80 | 60 | 60 | 40 | 765 | 1120 | 740 | 770 | 540 |   |   |   |
| 2027-12-01 | 31 | 60 | 60 | 40 | 40 | 30 | 845 | 1200 | 800 | 830 | 580 |   |   |   |
| Truebatch, migration Option B (recommended) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Weeks | QA | IT / LIMS | Organics | Inorg, wet | Receiving | Start | Weeks done | QA hours done | IT / LIMS hours done | Organics hours done | Inorg, wet hours done | Receiving hours done | Phase ends |
| 1. Discovery and design | 6 | 30 | 30 | 30 | 30 | 20 | 2026-06-15 | 2026-07-27 | 2026-07-19 | 2026-06-30 | 2026-07-20 | 2026-07-16 | 2026-07-16 | 2026-07-27 |
| 2. Configuration, reports, connections | 14 | 40 | 120 | 60 | 50 | 40 | 2026-07-27 | 2026-11-02 | 2026-09-10 | 2026-09-27 | 2026-09-26 | 2026-09-13 | 2026-09-18 | 2026-11-02 |
| 3. Data migration, Option B | 6 | 40 | 100 | 10 | 10 | 10 | 2026-11-02 | 2026-12-14 | 2026-11-22 | 2026-12-22 | 2026-11-07 | 2026-11-07 | 2026-11-10 | 2026-12-22 |
| 4. Validation, training, parallel run | 8 | 150 | 60 | 90 | 80 | 60 | 2026-12-22 | 2027-02-16 | 2027-02-21 | 2027-01-18 | 2027-02-04 | 2027-01-31 | 2027-02-02 | 2027-02-21 |
| Hours needed / ready to cut over |   | 260 | 310 | 190 | 170 | 130 |   |   |   |   |   |   |   | 2027-02-21 |
| Go-live stated in the proposal |   |   |   |   |   |   |   |   |   |   |   |   |   | 2027-02-08 |
| Earliest cutover the charter allows |   |   |   |   |   |   |   |   |   |   |   |   | 2027-02-21 | 2027-02-21 |
| QA hours in phase 4 set the date. Configured system is due about 2 November 2026, which is also the first day production data could be loaded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Truebatch, migration Option A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Weeks | QA | IT / LIMS | Organics | Inorg, wet | Receiving | Start | Weeks done | QA hours done | IT / LIMS hours done | Organics hours done | Inorg, wet hours done | Receiving hours done | Phase ends |
| 1. Discovery and design | 6 | 30 | 30 | 30 | 30 | 20 | 2026-06-15 | 2026-07-27 | 2026-07-19 | 2026-06-30 | 2026-07-20 | 2026-07-16 | 2026-07-16 | 2026-07-27 |
| 2. Configuration, reports, connections | 14 | 40 | 120 | 60 | 50 | 40 | 2026-07-27 | 2026-11-02 | 2026-09-10 | 2026-09-27 | 2026-09-26 | 2026-09-13 | 2026-09-18 | 2026-11-02 |
| 3. Data migration, Option A | 14 | 160 | 330 | 40 | 40 | 10 | 2026-11-02 | 2027-02-08 | 2027-01-26 | 2027-03-22 | 2026-11-22 | 2026-11-22 | 2026-11-10 | 2027-03-22 |
| 4. Validation, training, parallel run | 8 | 150 | 60 | 90 | 80 | 60 | 2027-03-22 | 2027-05-17 | 2027-06-19 | 2027-04-14 | 2027-05-09 | 2027-04-30 | 2027-05-07 | 2027-06-19 |
| Hours needed / ready to cut over |   | 380 | 540 | 220 | 200 | 130 |   |   |   |   |   |   |   | 2027-06-19 |
| Go-live stated in the proposal |   |   |   |   |   |   |   |   |   |   |   |   |   | 2027-04-05 |
| Earliest cutover the charter allows |   |   |   |   |   |   |   |   |   |   |   |   | 2027-06-19 | 2027-10-01 |
| Loading every record since 2016 takes 330 IT hours and 160 QA hours. The work then ends inside field season, so cutover waits for October, after the 1 July PFAS date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Truebatch Option B: how late can we accept the migrated data? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Weeks | QA | IT / LIMS | Organics | Inorg, wet | Receiving | Start | Weeks done | QA hours done | IT / LIMS hours done | Organics hours done | Inorg, wet hours done | Receiving hours done | Phase ends |
| 4. Validation, training, parallel run | 8 | 150 | 60 | 90 | 80 | 60 | 2027-03-01 | 2027-04-26 | 2027-04-28 | 2027-03-25 | 2027-04-11 | 2027-04-06 | 2027-04-09 | 2027-04-28 |
| Hours needed / ready to cut over |   | 150 | 60 | 90 | 80 | 60 |   |   |   |   |   |   |   | 2027-04-28 |
| Earliest cutover the charter allows |   |   |   |   |   |   |   |   |   |   |   |   | 2027-04-28 | 2027-04-28 |
| Change the start date. Data accepted on 1 March 2027 or before still gives a cutover by 30 April 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halvorsen, kickoff 15 June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase | Weeks | QA | IT / LIMS | Organics | Inorg, wet | Receiving | Start | Weeks done | QA hours done | IT / LIMS hours done | Organics hours done | Inorg, wet hours done | Receiving hours done | Phase ends |
| 1. Requirements and design | 8 | 50 | 60 | 50 | 50 | 30 | 2026-06-15 | 2026-08-10 | 2026-08-13 | 2026-07-16 | 2026-08-14 | 2026-08-06 | 2026-07-31 | 2026-08-14 |
| 2. Configuration, reports, gateway | 16 | 80 | 200 | 90 | 80 | 50 | 2026-08-14 | 2026-12-04 | 2026-11-14 | 2026-11-21 | 2026-10-24 | 2026-10-15 | 2026-10-08 | 2026-12-04 |
| 3. Data migration, January 2016 on | 10 | 90 | 220 | 30 | 30 | 20 | 2026-12-04 | 2027-02-12 | 2027-01-22 | 2027-03-07 | 2026-12-28 | 2026-12-28 | 2026-12-25 | 2027-03-07 |
| 4. Validation, training, parallel run | 10 | 200 | 80 | 120 | 110 | 70 | 2027-03-07 | 2027-05-16 | 2027-07-02 | 2027-04-07 | 2027-05-05 | 2027-04-28 | 2027-04-24 | 2027-07-02 |
| Hours needed / ready to cut over |   | 420 | 560 | 290 | 270 | 170 |   |   |   |   |   |   |   | 2027-07-02 |
| Go-live stated in the proposal |   |   |   |   |   |   |   |   |   |   |   |   |   | 2027-04-19 |
| Earliest cutover the charter allows |   |   |   |   |   |   |   |   |   |   |   |   | 2027-07-02 | 2027-10-01 |
| Proposal says April 2027; 44 weeks from 15 June is 19 April. Our hours push the finish into field season. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halvorsen as fallback, kickoff 13 July 2026 after a board vote on 24 June |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (31 more rows in the original file)

**Sheet: Mandatory**

| Mandatory requirements: vendor claim and project manager finding |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Claim = the code on the response form. Finding = judged from proposal, demo and reference calls (charter section 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Corvane |   |   | Halvorsen |   |   | Quillen |   |   | Truebatch |   |   |
| ID | Area | Requirement | Claim | Finding | Evidence | Claim | Finding | Evidence | Claim | Finding | Evidence | Claim | Finding | Evidence |
| M-01 | Sample login | Log samples from a chain of custody with multiple containers, matrices and preservatives per sample. | Y | Meets | Demo step 1, four minutes on a tablet. | Y | Meets | Demo step 1, eleven minutes. | Y | Meets | Demo step 1, as today. | Y | Meets | Demo step 1, nine minutes, mostly keyboard. |
| M-02 | Workflow | Schedule, prepare and analyze work by method across departments with holding-time alerts. | Y | Meets | Proposal s.2 boards. Not a separate demo step. | Y | Meets | Proposal s.2.1. Not a separate demo step. | Y | Meets | As BenchTrack 6 today. | Y | Meets | Response form; demo step 2. |
| M-03 | Batch QC | Build preparation and analysis batches. Tie each field sample to its method blank, LCS/LCSD, MS/MSD and duplicate. Re-evaluate and flag all linked results when a batch changes. Must be standard supported product, not custom code. | Y | Does not meet | Moved samples kept the old flags and the link to the old blank (demo step 2). Proposal s.2: rules that act across records are written as scripts. Gulf Prairie paid \$61,000 for this and rechecks scripts at each big release. The requirement rules out custom code. | Y | Meets | Batch move worked and flags re-ran. | Y | Meets | Batch move worked. | Y | Meets | Links and flags re-worked without anyone touching them. LCS re-run also fine. |
| M-04 | Calculations | Final results with dilution, moisture, MDL/RL logic and significant figures by method. | Y | Meets | Formula builder gave the right answer in the demo. | Y | Meets | Demo steps 1 to 3. | Y | Meets | As BenchTrack 6 today. | Y | Meets | Demo step 3. |
| M-05 | Data packages | Produce Level II, III and IV data packages from the system. | C | Not shown | Level II excellent. Level IV was a mock-up PDF, and custom Level IV templates are priced extra. | Y | Meets | Full Level IV, 214 pages, bookmarked. | Y | Meets | Demo step 4. | Y | Meets | Level IV, bookmarked. |
| M-06 | EDD | Produce the EDD formats we use today (12 formats, Attachment C). | Y | Meets | EQuIS file passed the checker. | C | Meets | Three of 12 formats to configure, in the estimate. | Y | Meets | Carried over. | Y | Meets | EQuIS passed. One of 12 to build inside the fixed fee. |
| M-07 | Isotope dilution | Calculate PFAS by isotope dilution, with labeled-compound recovery limits and flags, inside the system. | C | Meets, with set-up | Right answer on our data from a template. Recovery limits typed in per compound. | Y | Meets | Standard since 2023; demo fine. | R | Does not meet | Not shown. Planned for release 9.2, "targeted" Q4 2026; proposal 3.4 says not to rely on it. Asked to put a date in the contract; no answer by 15 April after two reminders. Tidewater heard the same about 8.9 and 9.0 and is still on workbooks. | Y | Meets | Right first time; failed recovery caught. Cascade Shoreline runs it in production. |
| M-08 | Audit trail | Record who, when, old value, new value and reason for every change to a result. Cannot be switched off. | Y | Meets | Demo step 6. | Y | Meets | Demo step 6. | Y | Meets | Demo step 6. | Y | Meets | Best audit trail of the four. |
| M-09 | Legacy data | Results, links to raw data and audit trail from 1 January 2016 on stay retrievable for our retention period. | C | Partly meets | 24 months loaded. Older data is left to us as our own export, with a folder structure. A read-only BenchTrack copy might cover the rest; not offered or priced by Corvane. | Y | Meets | Full load from January 2016 in the estimate. | Y | Meets | Upgraded in place, audit trail included. | Y | Meets, if 6.3 is bought | Option B archive leaves out the audit trail unless item 6.3 (\$6,500) is added. Included in our cost. |
| M-10 | Access control | Role-based access by site, department and function. | Y | Claimed | Response form only; not tested. | Y | Claimed | Response form only; not tested. | Y | Claimed | Response form; as today. | Y | Claimed | Response form only; not tested. |
| M-11 | Security assurance | SOC 2 Type II report, or equal independent audit, covering the service we would use, in our hands before production data is loaded. | Y | Does not meet | The Type II report belongs to Northgate Cloud, the hosting company. Corvane's own processes are "aligned to" the criteria. No audit of Corvane is planned in the papers we have. | Y | Meets | Type II on its own hosted service, to 30 Sep 2025, no exceptions. | Y | Meets | Type II on its own hosted service, to 30 Nov 2025. | P | Open, closable | Type I dated 12 Dec 2025, no exceptions. Type II examination runs 1 Jan to 30 Jun 2026, same auditor, engaged, report due September. We load production data from about 2 November. Accept on condition. |
| M-12 | Sign-on | Single sign-on with our Microsoft Entra ID, with multi-factor sign-in. | Y | Claimed | SAML / OIDC; not tested. | Y | Claimed | SAML; not tested. | Y | Claimed | SAML; not tested. | Y | Claimed | SAML, desktop client included; not tested. |
| M-13 | Data return | Full copy of our data on request and at the end of the contract. | Y | Meets | API export in JSON, 60 days after the term. | Y | Meets | Database copy within 30 days, no charge. | Y | Meets | Database copy, no charge. | Y | Open, contract wording | Offer gives a backup in Truebatch format only; CSV or SQL is "just hours" at their rate, and nothing on request mid-term. Fix in contract. |
| M-14 | Availability | Hosted service available 99.5% or better each month. | Y | Meets | 99.9% with credits. | Y | Meets | 99.9% with credits. | Y | Meets | 99.5% a month. | Y | Open, contract wording | 99.5%, but clause 8.9 calls it "a target". Make it a commitment with credits. |
|   |   | Does not meet, or not shown |   | 3 |   |   | 0 |   |   | 1 |   |   | 0 |   |
|   |   | Open or partly met |   | 1 |   |   | 0 |   |   | 0 |   |   | 3 |   |
| "Claimed" means we have only the vendor's word. The same two items (M-10, M-12) are untested for all four, so they do not separate the vendors. Test both in the Truebatch test environment before accepting the configured system. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Desirable**

| Desirable requirements: vendor codes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Codes are the vendors' own. The charter gives these no separate points; they inform the panel's scores. |   |   |   |   |   |   |   |
| ID | Area | Requirement | Corvane | Halvorsen | Quillen | Truebatch | Where the vendors differ most |
| D-01 | Sample login | Bar-code and tablet login at the receiving dock. | Y | C | P | P | Corvane strongest at the dock. |
| D-02 | Sample login | Bottle order and cooler tracking. | Y | C | Y | Y |   |
| D-03 | Sample login | Read PDF chain of custody forms automatically. | Y | N | N | R | Only Corvane reads PDF chain of custody forms today. |
| D-04 | Workflow | Analyst workload dashboard. | Y | Y | P | P |   |
| D-05 | Workflow | Subcontract lab tracking. | P | Y | Y | Y |   |
| D-06 | Batch QC | Control charts and limit updates by method and matrix. | C | Y | Y | Y |   |
| D-07 | Batch QC | MDL study support under the current EPA procedure. | C | Y | P | Y | MDL study support: Halvorsen and Truebatch standard. |
| D-08 | Calculations | Hold standards and reagents with expiry and link to batches. | Y | Y | Y | Y |   |
| D-09 | Reporting | Client portal with result status and downloads. | Y | Y | C | Y |   |
| D-10 | Reporting | Compare results with permit or cleanup limits. | Y | Y | Y | Y |   |
| D-11 | Reporting | Custom report writer our staff can use. | Y | C | C | C |   |
| D-12 | Reporting | CDPHE drinking water upload. | Y | C | Y | Y |   |
| D-13 | Integration | Pass invoicing data to our accounting system. | Y | Y | Y | C |   |
| D-14 | Integration | Two-way instrument link (worklists out, results in). | P | Y | P | Y | Truebatch and Halvorsen send worklists out; the others partly. |
| D-15 | Integration | Open, documented API. | Y | Y | P | C |   |
| D-16 | Integration | Keep working at Grand Junction when the link drops. | P | C | N | P | Grand Junction: no one covers this fully. Truebatch queues instrument files only. |
| D-17 | Quality | Corrective action and nonconformance tracking. | Y | Y | N | Y | Corrective action is a gap with Quillen. |
| D-18 | Quality | Analyst training and demonstration of capability records. | C | Y | N | Y |   |
| D-19 | Quality | Vendor-supplied validation protocol and executed test scripts. | N | Y | N | Y | Saves QA about 110 hours. Halvorsen in estimate, Truebatch \$14,000. |
| D-20 | Security | Data held in the United States. | Y | Y | Y | Y |   |
| D-21 | Security | Separate test environment for the life of the contract. | Y | Y | P | Y |   |
| D-22 | Security | Notice of a security incident within 72 hours. | Y | Y | Y | P | Truebatch: "without undue delay". On the contract list. |
| D-23 | Support | Support desk 7 am to 7 pm Mountain. | Y | Y | P | Y | Quillen closes at 3 pm Mountain. |
| D-24 | Support | Named customer success contact. | Y | Y | N | C |   |
| D-25 | Support | User group or customer input to the roadmap. | Y | Y | Y | Y |   |
| D-26 | General | Modern web interface on all functions. | Y | P | P | P | A third of Truebatch functions need a Windows client. |
|   |   | Y: meets today | 19 | 19 | 10 | 16 |   |
|   |   | C: after configuration | 3 | 5 | 2 | 4 |   |
|   |   | P: partly | 3 | 1 | 8 | 5 |   |
|   |   | R: roadmap | 0 | 0 | 0 | 1 |   |
|   |   | N: does not meet | 1 | 1 | 6 | 0 |   |

**Sheet: Scores**

| Panel scores and charter scoring |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Scores are as the panel gave them, 30 March to 3 April 2026, before the reference calls. Nothing has been changed. Blanks are left out of averages. |   |   |   |   |   |   |
| Panel average | Weight | Corvane | Halvorsen | Quillen | Truebatch |   |
| Fit to environmental lab workflow | 20 | 4.1667 | 4 | 3.5 | 4.5 | Later evidence and checks that bear on scores (not row by row) |
| Reports, data packages and EDDs | 12 | 4.1667 | 4.1667 | 3.6667 | 4 | Corvane, fit: custom script needed for batch QC at Gulf Prairie |
| Ease of use | 10 | 4.6667 | 3.2 | 3.5 | 2.5 | Corvane, security: Type II report is the hosting company's |
| Instruments and integration | 8 | 4 | 4.2 | 4 | 3.6667 | Corvane, implementation: validation not in the plan; assessor finding at Gulf Prairie |
| Implementation approach | 10 | 4.3333 | 3.4 | 4.1667 | 3 | Truebatch, implementation: Redbud seven months late; Cascade finished validation before cutover |
| Security and hosting | 5 | 4.1667 | 4.3333 | 3.6667 | 2.8333 | Truebatch, support: slower since the sale; 11% renewal |
| Vendor strength and support | 5 | 3.8333 | 4.3333 | 3.5 | 3 | Quillen, reports and fit: PFAS slipped from earlier releases at Tidewater |
| Technical points (of 70) | 70 | 59.0667 | 54.5867 | 51.7 | 50.3 | Halvorsen, implementation: 19 months against a plan of 11 |
| A. As on the panel summary sheet: prices straight from the proposals |   |   |   |   |   |   |
| Five-year price used |   | 696068 | 1118986 | 449743 | 977400 |   |
| Price points (of 30) |   | 19.3836 | 12.0576 | 30 | 13.8043 |   |
| Total (of 100) |   | 78.4502 | 66.6443 | 81.7 | 64.1043 |   |
| Rank |   | 2 | 3 | 1 | 4 |   |
| B. All four at evaluated cost (charter section 5) |   |   |   |   |   |   |
| Five-year price used |   | 1,010,034.54 | 1,219,046.14 | 457143 | 763607 |   |
| Price points (of 30) |   | 13.578 | 11.25 | 30 | 17.9599 |   |
| Total (of 100) |   | 72.6447 | 65.8367 | 81.7 | 68.2599 |   |
| Rank |   | 2 | 4 | 1 | 3 |   |
| C. Charter ranking: only vendors that meet the mandatory requirements, Truebatch on conditions |   |   |   |   |   |   |
| Five-year price used |   | not ranked | 1,219,046.14 | not ranked | 763607 |   |
| Price points (of 30) |   |   | 18.7919 |   | 30 |   |
| Total (of 100) |   |   | 73.3786 |   | 80.3 |   |
| Rank |   |   | 2 |   | 1 |   |
| Individual score sheets |   |   |   |   |   |   |
| Guadalupe Rivera |   |   |   |   |   |   |
| Fit to environmental lab workflow |   | 4 | 4 | 3 | 5 |   |
| Reports, data packages and EDDs |   | 4 | 4 | 4 | 4 |   |
| Ease of use |   | 5 | 3 | 3 | 3 |   |
| Instruments and integration |   | 4 | 5 | 4 | 4 |   |
| Implementation approach |   | 4 | 4 | 4 | 3 |   |
| Security and hosting |   | 4 | 4 | 3 | 3 |   |
| Vendor strength and support |   | 4 | 4 | 4 | 3 |   |
| Homer Flores |   |   |   |   |   |   |
| Fit to environmental lab workflow |   | 4 | 4 | 3 | 4 |   |
| Reports, data packages and EDDs |   | 3 | 4 | 3 | 3 |   |
| Ease of use |   | 4 | 3 | 3 | 2 |   |
| Instruments and integration |   | 3 | 4 | 3 | 3 |   |
| Implementation approach |   | 4 | 4 | 3 | 3 |   |
| Security and hosting |   | 4 | 4 | 3 | 2 |   |
| Vendor strength and support |   | 4 | 4 | 3 | 3 |   |
| Terry Pruitt |   |   |   |   |   |   |
| Fit to environmental lab workflow |   | 4 | 4 | 4 | 4 |   |
| Reports, data packages and EDDs |   | 5 | 4 | 4 | 5 |   |
| Ease of use |   | 5 | 4 | 4 | 2 |   |
| Instruments and integration |   | 4 | 4 | 5 | 4 |   |
| Implementation approach |   | 4 | 3 | 4 | 3 |   |
| Security and hosting |   | 4 | 5 | 4 | 3 |   |
| Vendor strength and support |   | 4 | 5 | 4 | 3 |   |
| Bobby Perry |   |   |   |   |   |   |
| Fit to environmental lab workflow |   | 4 | 5 | 3 | 5 |   |
| Reports, data packages and EDDs |   | 5 | 4 | 4 | 4 |   |
| Ease of use |   | 5 |   | 4 | 3 |   |
| Instruments and integration |   | 5 |   | 4 | 4 |   |
| Implementation approach |   | 4 |   | 5 | 3 |   |
| Security and hosting |   | 5 | 5 | 4 | 3 |   |
| Vendor strength and support |   | 4 | 4 | 4 | 3 |   |
| Julia Butler |   |   |   |   |   |   |

… (15 more rows in the original file)

**Sheet: Sensitivity**

| Sensitivity: what would change the answer |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each row re-runs the cost with the changed items. Cream cells can be overtyped. |   |   |   |   |   |   |   |   |
| Truebatch |   |   |   |   |   |   |   |   |
| Case | Licenses | Connections | Renewal increase | Migration | Support blocks | Evaluated cost | Change from base | Against \$800,000 |
| Base case (recommended purchase) | 80 | 19 | 0.08 | B | 1 | 763607 | 0 | under by \$36,393 |
| Cutover misses 30 April 2027: Block 2 needed | 80 | 19 | 0.08 | B | 2 | 798107 | 34500 | under by \$1,893 |
| Renewals rise 11%, as one reference lab saw in January 2026 | 80 | 19 | 0.11 | B | 1 | 772986 | 9378.6 | under by \$27,014 |
| Both of the above | 80 | 19 | 0.11 | B | 2 | 807486 | 43878.6 | OVER by \$7,486 |
| Renewals capped at 3% (our ask) | 80 | 19 | 0.03 | B | 1 | 748368 | -15239 | under by \$51,632 |
| Renewals capped at 5% (could live with) | 80 | 19 | 0.05 | B | 1 | 754405 | -9202.2 | under by \$45,595 |
| Cap of 3% and Block 2 needed | 80 | 19 | 0.03 | B | 2 | 782868 | 19261 | under by \$17,132 |
| One more pack: 85 licenses | 85 | 19 | 0.08 | B | 1 | 791611 | 28003.8 | under by \$8,389 |
| Two more packs: 90 licenses | 90 | 19 | 0.08 | B | 1 | 819615 | 56007.5 | OVER by \$19,615 |
| Full subscription price from go-live, not from Year 2 | 80 | 19 | 0.08 | B | 1 | 775504 | 11897 | under by \$24,496 |
| Counts from the RFP kept: 110 licenses, 57 connections | 110 | 57 | 0.08 | B | 1 | 1,052,849.76 | 289243 | OVER by \$252,850 |
| Migration Option A, live October 2027 | 80 | 19 | 0.08 | A | 2 | 828470 | 64863 | OVER by \$28,470 |
| Corvane |   |   |   |   |   |   |   |   |
| Case |   |   |   |   |   | Evaluated cost | Change from base | Against \$800,000 |
| Base case, at Corvane's own dates |   |   |   |   |   | 1,010,034.54 | 0 | OVER by \$210,035 |
| Validation pushes organics to October 2027: Block 2 needed |   |   |   |   |   | 1,044,534.54 | 34500 | OVER by \$244,535 |
| Batch QC scripting at what Gulf Prairie paid, plus 10% |   |   |   |   |   | 1,077,134.54 | 67100 | OVER by \$277,135 |
| Both of the above |   |   |   |   |   | 1,111,634.54 | 101600 | OVER by \$311,635 |
| Band B in Years 2 to 5 (QC rate would have to fall below 42% in Year 2 and 27% by Year 5) |   |   |   |   |   | 863524 | -146511 | OVER by \$63,524 |
| Band A all five years, as proposed (no QC records counted) |   |   |   |   |   | 742868 | -267166 | under by \$57,132 |
| Halvorsen |   |   |   |   |   |   |   |   |
| Case |   |   |   |   |   | Evaluated cost | Change from base | Against \$800,000 |
| Base case |   |   |   |   |   | 1,219,046.14 | 0 | OVER by \$419,046 |
| At its own go-live of April 2027: one block |   |   |   |   |   | 1,184,546.14 | -34500 | OVER by \$384,546 |
| Services overrun by as much as the state agriculture laboratory saw (1,150 to 1,910 hours) |   |   |   |   |   | 1,428,845.79 | 209800 | OVER by \$628,846 |
| Subscription alone, nothing else |   |   |   |   |   | 808386 | -410660 | OVER by \$8,386 |
| Reading this |   |   |   |   |   |   |   |   |
| Truebatch stays under \$800,000 with a late cutover or with one more license pack, but not with both, and not with a late cutover and 11% renewals together. That is why the renewal cap is on the contract list. |   |   |   |   |   |   |   |   |
| Corvane only comes under \$800,000 if QC samples are not billed. Its order form says they are. Money is not the only bar: M-03 and M-11 are unmet at any price. |   |   |   |   |   |   |   |   |
| Halvorsen is over the limit on subscription alone. |   |   |   |   |   |   |   |   |
| Quillen's cost is fixed and has no case here. What it lacks is PFAS isotope dilution, not money. |   |   |   |   |   |   |   |   |

**Sheet: Data instruments**

| Instrument list with connection count |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: 09\_lab\_operations\_data.xlsx, sheet Instruments. Columns J to L are added here. |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset | Site | Department | Technique | Make / model | Year | Status | Data system | Results written to | Connection (server and share, database or port) | In service | New connection | Notes |
| PF-1041 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer Avio 550 | 2011 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP02 | \\\\pf-icp01\\syngistix | 1 | 1 |   |
| PF-1048 | Denver | Metals | Mercury CVAA | Teledyne QuickTrace M-7600 | 2021 | In service | QuickTrace | \\\\pf-hg01\\results\\HG02 | \\\\pf-hg01\\results | 1 | 1 |   |
| PF-1055 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer NexION 1000 | 2023 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP03 | \\\\pf-icp01\\syngistix | 1 | 0 |   |
| PF-1062 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer NexION 2000 | 2022 | In service | Syngistix | \\\\PF-icp01\\syngistix\\ICP04 | \\\\pf-icp01\\syngistix | 1 | 0 |   |
| PF-1069 | Denver | Metals | ICP-MS | Thermo iCAP RQ | 2015 | In service | Qtegra | \\\\pf-icp02\\qtegra\\export | \\\\pf-icp02\\qtegra | 1 | 1 | On lease to Aug 2028 |
| PF-1076 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer Avio 550 | 2021 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP05 | \\\\pf-icp01\\syngistix | 1 | 0 |   |
| PF-1083 | Denver | Metals | GFAA | PerkinElmer AAnalyst 600 | 2005 | Retired 2025 | WinLab32 | \\\\pf-old02\\winlab\\AA1 | \\\\pf-old02\\winlab | 0 | 0 | Parts only |
| PF-1090 | Denver | Metals | Mercury CVAA | Teledyne QuickTrace M-7600 | 2011 | In service | QuickTrace | \\\\pf-hg01\\results\\HG01 | \\\\pf-hg01\\results | 1 | 0 |   |
| PF-1097 | Denver | Metals | ICP-MS / ICP-OES | PerkinElmer NexION 2000 | 2013 | In service | Syngistix | \\\\pf-icp01\\syngistix\\ICP01 | \\\\pf-icp01\\syngistix | 1 | 0 |   |
| PF-1104 | Denver | Microbiology | Quanti-Tray reader | IDEXX Sealer PLUS / reader PC | 2009 | In service | CSV drop | \\\\pf-mic01\\quanti\\out | \\\\pf-mic01\\quanti | 1 | 1 |   |
| PF-1111 | Denver | Organics | LC-MS/MS | Agilent 6470B | 2015 | In service | MassHunter | \\\\pf-ms01\\mhunter\\LCMS03 | \\\\pf-ms01\\mhunter | 1 | 1 | PFAS - second unit, qualified Nov 2025 |
| PF-1118 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2021 | In service | MassHunter | \\\\pf-voa01\\data\\MSV06 | \\\\pf-voa01\\data | 1 | 1 | Low-level 8260 SIM |
| PF-1125 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890B | 2014 | In service | OpenLab CDS | \\\\PF-cds02\\openlab\\GC04 | \\\\pf-cds02\\openlab | 1 | 1 |   |
| PF-1132 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890A | 2020 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC03 | \\\\pf-cds02\\openlab | 1 | 0 | Pesticides / PCBs only |
| PF-1139 | Denver | Organics | GC-ECD | HP 6890 | 2003 | Retired 2024 | ChemStation | \\\\pf-old02\\chem\\GC11 | \\\\pf-old02\\chem | 0 | 0 | Awaiting surplus |
| PF-1146 | Denver | Organics | GC-ECD / GC-FID | Agilent 8890 | 2020 | In service | OpenLab CDS | \\\\PF-cds02\\openlab\\GC08 | \\\\pf-cds02\\openlab | 1 | 0 | Backup for GC05 |
| PF-1153 | Denver | Organics | GC/MS - semivolatiles | Agilent 8890/5977B | 2009 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS01 | \\\\pf-ms01\\mhunter | 1 | 0 |   |
| PF-1160 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890B | 2022 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC07 | \\\\pf-cds02\\openlab | 1 | 0 |   |
| PF-1167 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890A | 2019 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC09 | \\\\pf-cds02\\openlab | 1 | 0 |   |
| PF-1174 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890A | 2020 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC06 | \\\\pf-cds02\\openlab | 1 | 0 |   |
| PF-1181 | Denver | Organics | HPLC-UV | Dionex UltiMate 3000 | 2012 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\LC01 | \\\\pf-cds01\\chromeleon | 1 | 1 |   |
| PF-1188 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2012 | In service | MassHunter | \\\\pf-voa01\\data\\MSV07 | \\\\pf-voa01\\data | 1 | 0 |   |
| PF-1195 | Denver | Organics | HPLC-UV | Dionex UltiMate 3000 | 2015 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\LC02 | \\\\pf-cds01\\chromeleon | 1 | 0 | Explosives |
| PF-1202 | Denver | Organics | GC/MS - semivolatiles | Agilent 7890B/5977A | 2016 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS06 | \\\\pf-ms01\\mhunter | 1 | 0 |   |
| PF-1209 | Denver | Organics | GC-ECD / GC-FID | Agilent 7890B | 2018 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC01 | \\\\pf-cds02\\openlab | 1 | 0 |   |
| PF-1216 | Denver | Organics | GC/MS - semivolatiles | Agilent 8890/5977B | 2014 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS05 | \\\\pf-ms01\\mhunter | 1 | 0 | PAH SIM |
| PF-1223 | Denver | Organics | GC-ECD / GC-FID | Agilent 8890 | 2021 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC05 | \\\\pf-cds02\\openlab | 1 | 0 |   |
| PF-1230 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2019 | In service | MassHunter | \\\\PF-voa01\\data\\MSV08 | \\\\pf-voa01\\data | 1 | 0 |   |
| PF-1237 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2023 | In service | MassHunter | \\\\pf-voa01\\data\\MSV01 | \\\\pf-voa01\\data | 1 | 0 | Teledyne Tekmar P&amp;T front end |
| PF-1244 | Denver | Organics | Extraction log | Dionex ASE 350 | 2017 | In service | ASE log export | \\\\pf-ext01\\ase\\log | \\\\pf-ext01\\ase | 1 | 1 |   |
| PF-1251 | Denver | Organics | LC-MS/MS | Agilent 6470B | 2022 | In service | MassHunter | \\\\pf-ms01\\mhunter\\LCMS01 | \\\\pf-ms01\\mhunter | 1 | 0 |   |
| PF-1258 | Denver | Organics | GC-ECD / GC-FID | Agilent 8890 | 2013 | In service | OpenLab CDS | \\\\pf-cds02\\openlab\\GC02 | \\\\pf-cds02\\openlab | 1 | 0 |   |
| PF-1265 | Denver | Organics | GC/MS - semivolatiles | Agilent 8890/5977B | 2011 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS03 | \\\\pf-ms01\\mhunter | 1 | 0 |   |
| PF-1272 | Denver | Organics | LC-MS/MS | Agilent 6495C | 2012 | In service | MassHunter | \\\\pf-ms01\\mhunter\\LCMS02 | \\\\pf-ms01\\mhunter | 1 | 0 | PFAS |
| PF-1279 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2009 | In service | MassHunter | \\\\pf-voa01\\data\\MSV03 | \\\\pf-voa01\\data | 1 | 0 |   |
| PF-1286 | Denver | Organics | GC/MS - volatiles | Agilent 7890B/5977B | 2016 | In service | MassHunter | \\\\pf-voa01\\data\\MSV05 | \\\\pf-voa01\\data | 1 | 0 |   |
| PF-1293 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2022 | In service | MassHunter | \\\\PF-voa01\\data\\MSV04 | \\\\pf-voa01\\data | 1 | 0 |   |
| PF-1300 | Denver | Organics | GC/MS - semivolatiles | Agilent 7890B/5977A | 2010 | In service | MassHunter | \\\\PF-ms01\\mhunter\\MSS04 | \\\\pf-ms01\\mhunter | 1 | 0 |   |
| PF-1307 | Denver | Organics | GC/MS - semivolatiles | Agilent 7890B/5977A | 2023 | In service | MassHunter | \\\\pf-ms01\\mhunter\\MSS02 | \\\\pf-ms01\\mhunter | 1 | 0 |   |
| PF-1314 | Denver | Organics | GC/MS - volatiles | Agilent 8890/5977C | 2017 | In service | MassHunter | \\\\pf-voa01\\data\\MSV02 | \\\\pf-voa01\\data | 1 | 0 |   |
| PF-1321 | Denver | Radiochemistry | Gamma spectroscopy | Ortec GEM HPGe | 2021 | In service | GammaVision | \\\\pf-rad01\\gamma\\out | \\\\pf-rad01\\gamma | 1 | 1 |   |
| PF-1328 | Denver | Radiochemistry | Gas proportional counter | Protean WPC-9550 | 2012 | In service | Vista | \\\\pf-rad01\\gpc\\out | \\\\pf-rad01\\gpc | 1 | 1 |   |
| PF-1335 | Denver | Wet chemistry | Ion chromatography | Dionex Integrion | 2018 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC02 | \\\\pf-cds01\\chromeleon | 1 | 0 |   |
| PF-1342 | Denver | Wet chemistry | Autotitrator (stand-alone) | Mantech PC-1300 | 2011 | In service | Serial | 10.20.4.31:4001 | 10.20.4.31:4001 | 1 | 1 | Through serial-to-IP box |
| PF-1349 | Denver | Wet chemistry | Autotitrator | Metrohm 855 | 2016 | In service | tiamo | \\\\pf-wet01\\titrator\\T01 | \\\\pf-wet01\\titrator | 1 | 1 |   |
| PF-1356 | Denver | Wet chemistry | Ion chromatography | Dionex Integrion | 2020 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC05 | \\\\pf-cds01\\chromeleon | 1 | 0 |   |
| PF-1363 | Denver | Wet chemistry | TKN digestion / distillation | Foss Kjeltec 8400 | 2022 | In service | SQL export | SQL: PF-SQL02\\KJELTEC | sql: pf-sql02\\kjeltec | 1 | 1 |   |
| PF-1370 | Denver | Wet chemistry | Autotitrator | Metrohm 855 | 2011 | In service | tiamo | \\\\pf-wet01\\titrator\\T02 | \\\\pf-wet01\\titrator | 1 | 0 |   |
| PF-1377 | Denver | Wet chemistry | BOD robot | Skalar SP2000 | 2009 | In service | Serial | 10.20.4.32:4001 | 10.20.4.32:4001 | 1 | 1 |   |
| PF-1384 | Denver | Wet chemistry | TOC | Shimadzu TOC-L | 2018 | In service | LabSolutions TOC | \\\\pf-wet01\\toc\\TOC01 | \\\\pf-wet01\\toc | 1 | 1 |   |
| PF-1391 | Denver | Wet chemistry | Ion chromatography | Dionex ICS-6000 | 2010 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC01 | \\\\pf-cds01\\chromeleon | 1 | 0 |   |
| PF-1398 | Denver | Wet chemistry | Ion chromatography | Dionex ICS-2100 | 2012 | In service | Chromeleon 7 | \\\\pf-cds01\\chromeleon\\IC03 | \\\\pf-cds01\\chromeleon | 1 | 0 |   |
| PF-1405 | Denver | Wet chemistry | Ion chromatography | Dionex ICS-6000 | 2009 | In service | Chromeleon 7 | \\\\PF-cds01\\chromeleon\\IC04 | \\\\pf-cds01\\chromeleon | 1 | 0 |   |
| PF-1412 | Denver | Wet chemistry | Discrete / flow analyzer | Seal AQ400 | 2021 | In service | Vendor export | \\\\pf-wet01\\discrete\\DA01 | \\\\pf-wet01\\discrete | 1 | 1 |   |
| PF-1419 | Denver | Wet chemistry | TOC | Shimadzu TOC-L | 2018 | In service | LabSolutions TOC | \\\\pf-wet01\\toc\\TOC02 | \\\\pf-wet01\\toc | 1 | 0 |   |
| PF-1426 | Denver | Wet chemistry | Discrete analyzer | Konelab 20 | 2006 | Retired 2023 | Vendor export | \\\\pf-old03\\kone\\out | \\\\pf-old03\\kone | 0 | 0 |   |
| PF-1433 | Denver | Wet chemistry | Discrete / flow analyzer | Lachat QuikChem 8500 | 2011 | In service | Vendor export | \\\\pf-wet01\\discrete\\DA03 | \\\\pf-wet01\\discrete | 1 | 0 |   |

… (5 more rows in the original file)

**Sheet: Data volumes**

| BenchTrack monthly counts and field sample forecast |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: 09\_lab\_operations\_data.xlsx, sheets Monthly volumes and Volume forecast; 11\_work\_orders\_2025.csv. |   |   |   |   |   |   |   |   |   |
| Month | Field samples | Method blanks | LCS / LCSD | MS / MSD | Duplicates | Work orders | QC records | All records | QC per field sample |
| 2024-01-01 | 3343 | 341 | 531 | 531 | 182 | 382 | 1585 | 4928 | 0.4741 |
| 2024-02-01 | 3139 | 325 | 507 | 507 | 174 | 359 | 1513 | 4652 | 0.482 |
| 2024-03-01 | 4326 | 443 | 691 | 691 | 237 | 494 | 2062 | 6388 | 0.4767 |
| 2024-04-01 | 4614 | 475 | 739 | 739 | 254 | 527 | 2207 | 6821 | 0.4783 |
| 2024-05-01 | 5206 | 529 | 825 | 825 | 283 | 595 | 2462 | 7668 | 0.4729 |
| 2024-06-01 | 6125 | 628 | 978 | 978 | 336 | 700 | 2920 | 9045 | 0.4767 |
| 2024-07-01 | 5816 | 593 | 925 | 925 | 317 | 665 | 2760 | 8576 | 0.4746 |
| 2024-08-01 | 5901 | 597 | 930 | 930 | 319 | 674 | 2776 | 8677 | 0.4704 |
| 2024-09-01 | 5211 | 533 | 830 | 830 | 285 | 596 | 2478 | 7689 | 0.4755 |
| 2024-10-01 | 4991 | 518 | 808 | 808 | 277 | 570 | 2411 | 7402 | 0.4831 |
| 2024-11-01 | 3405 | 348 | 542 | 542 | 186 | 389 | 1618 | 5023 | 0.4752 |
| 2024-12-01 | 3278 | 342 | 533 | 533 | 183 | 375 | 1591 | 4869 | 0.4854 |
| 2025-01-01 | 3453 | 349 | 544 | 544 | 187 | 405 | 1624 | 5077 | 0.4703 |
| 2025-02-01 | 3284 | 341 | 531 | 531 | 182 | 386 | 1585 | 4869 | 0.4826 |
| 2025-03-01 | 4483 | 472 | 736 | 736 | 253 | 490 | 2197 | 6680 | 0.4901 |
| 2025-04-01 | 4851 | 489 | 762 | 762 | 262 | 560 | 2275 | 7126 | 0.469 |
| 2025-05-01 | 5363 | 560 | 873 | 873 | 300 | 616 | 2606 | 7969 | 0.4859 |
| 2025-06-01 | 6398 | 655 | 1021 | 1021 | 350 | 698 | 3047 | 9445 | 0.4762 |
| 2025-07-01 | 6142 | 626 | 975 | 975 | 335 | 715 | 2911 | 9053 | 0.4739 |
| 2025-08-01 | 6129 | 637 | 993 | 993 | 341 | 679 | 2964 | 9093 | 0.4836 |
| 2025-09-01 | 5415 | 549 | 855 | 855 | 294 | 623 | 2553 | 7968 | 0.4715 |
| 2025-10-01 | 5169 | 546 | 851 | 851 | 292 | 596 | 2540 | 7709 | 0.4914 |
| 2025-11-01 | 3535 | 367 | 572 | 572 | 196 | 403 | 1707 | 5242 | 0.4829 |
| 2025-12-01 | 3427 | 359 | 559 | 559 | 192 | 408 | 1669 | 5096 | 0.487 |
| 2026-01-01 | 3577 | 364 | 567 | 567 | 195 | 409 | 1693 | 5270 | 0.4733 |
| 2026-02-01 | 3468 | 359 | 559 | 559 | 192 | 396 | 1669 | 5137 | 0.4813 |
| 2026-03-01 | 4615 | 486 | 757 | 757 | 260 | 527 | 2260 | 6875 | 0.4897 |
| Calendar 2025 | 57649 | 5950 | 9272 | 9272 | 3184 | 6579 | 27678 | 85327 | 0.4801 |
| Calendar 2024 | 55355 | 5672 | 8839 | 8839 | 3033 | 6326 | 26383 | 81738 | 0.4766 |
| Dec to May share of 2025 field samples | 0.4312 |   |   |   |   |   |   |   |   |
| Field sample forecast (J. Butler / G. Rivera, 11 March 2026) |   |   |   |   |   |   |   |   |   |
| LIMS contract year | Base work | Front Range PFAS | Total field |   |   |   |   |   |   |
| Year 1 | 61000 | 3000 | 64000 |   |   |   |   |   |   |
| Year 2 | 63400 | 7200 | 70600 |   |   |   |   |   |   |
| Year 3 | 65900 | 7200 | 73100 |   |   |   |   |   |   |
| Year 4 | 68600 | 7200 | 75800 |   |   |   |   |   |   |
| Year 5 | 71300 | 7200 | 78500 |   |   |   |   |   |   |
| Work orders needing both organics and another department, 2025 (counted from 11\_work\_orders\_2025.csv) |   |   |   |   |   |   |   |   |   |
| Month | Work orders | Field samples | Need both | Share | Ties to above? |   |   |   |   |
| 2025-01-01 | 405 | 3453 | 235 | 0.5802 | yes |   |   |   |   |
| 2025-02-01 | 386 | 3284 | 233 | 0.6036 | yes |   |   |   |   |
| 2025-03-01 | 490 | 4483 | 297 | 0.6061 | yes |   |   |   |   |
| 2025-04-01 | 560 | 4851 | 327 | 0.5839 | yes |   |   |   |   |
| 2025-05-01 | 616 | 5363 | 360 | 0.5844 | yes |   |   |   |   |
| 2025-06-01 | 698 | 6398 | 398 | 0.5702 | yes |   |   |   |   |
| 2025-07-01 | 715 | 6142 | 410 | 0.5734 | yes |   |   |   |   |
| 2025-08-01 | 679 | 6129 | 386 | 0.5685 | yes |   |   |   |   |
| 2025-09-01 | 623 | 5415 | 369 | 0.5923 | yes |   |   |   |   |
| 2025-10-01 | 596 | 5169 | 341 | 0.5721 | yes |   |   |   |   |
| 2025-11-01 | 403 | 3535 | 224 | 0.5558 | yes |   |   |   |   |
| 2025-12-01 | 408 | 3427 | 226 | 0.5539 | yes |   |   |   |   |
| Calendar 2025 | 6579 | 57649 | 3806 | 0.5785 |   |   |   |   |   |
| Dec to March (Corvane Phase 2 months) | 1689 | 14647 | 991 | 0.5867 |   |   |   |   |   |

… (1 more sheets in the original file: Data sessions)

## LIMS\_recommendation\_memo.docx

[Open the file](output/LIMS_recommendation_memo.docx) · Word document, 44 KB

**To:** LIMS steering committee: Guadalupe Rivera (chair), Nathan Richardson, Homer Flores  
**From:** Alexis Meyer, IT Project Manager **Copy:** Pamela Daniels, LIMS panel  
**Date:** 27 April 2026, for decision on Thursday 30 April, 1:30 pm

#### Recommendation

**Choose Truebatch, on five contract conditions. It costs \$763,607 over five years, against the board's \$800,000 limit, and we would go live on 1 March 2027.**

Truebatch is the only one of the four that can meet every mandatory requirement, stay under \$800,000, and report PFAS by isotope dilution from the LIMS before the Front Range contract requires it on 1 July 2027. Three of its mandatory items are still open, and its payment terms break the 2026 cash limit. The conditions below close all of these.

The panel's scores put Truebatch last. I explain on page 3 why I came out somewhere else.

|                              | **Corvane**                       | **Halvorsen**           | **Quillen**                   | **Truebatch**                |
|------------------------------|-----------------------------------|-------------------------|-------------------------------|------------------------------|
| **Five-year evaluated cost** | **\$1,010,035**                   | **\$1,219,046**         | **\$457,143**                 | **\$763,607**                |
| Within \$800,000?            | No                                | No                      | Yes                           | Yes                          |
| 2026 cash within \$230,000?  | No                                | No                      | Yes                           | With new payment terms       |
| Mandatory requirements       | 3 not met or not shown            | All met                 | PFAS isotope dilution not met | 3 open, closable in contract |
| Full go-live                 | Mar 2027; Oct 2027 once validated | Oct 2027                | Nov 2026, without PFAS        | 1 Mar 2027                   |
| Can we award it?             | No                                | Only after a board vote | No                            | Yes, on conditions           |

#### What I need you to decide on Thursday

1.  **Select Truebatch** and authorize Pamela to sign by 1 June if these five conditions are in the contract: (a) a SOC 2 Type II report in our hands before production data is loaded, with a date and a way out; (b) no more than 60% of one-time charges paid in 2026; (c) 80 licenses and 19 connections, with the counting rules written in; (d) a full copy of our data in an open format, on request and at the end; (e) 99.5% availability as a commitment, not a target.

2.  **Accept the Type II gap** (M-11) under charter section 4, on condition (a).

3.  **Move go-live** from 31 December 2026 to 1 March 2027, and no later than 30 April 2027. Reason to record: no vendor that meets the requirements can be live this year with the hours our people have. The board expected this year, so we should tell it on 24 June.

4.  **Approve \$34,500** for six months of BenchTrack extended support, to be ordered by 30 September 2026.

5.  **Name Halvorsen as the fallback.** If the five conditions are not agreed in writing by 22 May, I bring it back to you and we prepare a paper for the 24 June board.

#### The numbers

| **Five years from 1 June 2026**        | **Corvane**     | **Halvorsen**   | **Quillen**     | **Truebatch**  |
|----------------------------------------|-----------------|-----------------|-----------------|----------------|
| Price as proposed                      | \$696,068       | \$1,118,986     | \$449,743       | \$977,400      |
| Subscription, hosting, instrument fees | \$840,235       | \$808,386       | \$375,743       | \$463,347      |
| One-time charges                       | \$123,000       | \$310,600       | \$74,000        | \$241,600      |
| Contingency, 10% of one-time           | \$12,300        | \$31,060        | \$7,400         | \$24,160       |
| BenchTrack extended support            | \$34,500        | \$69,000        | Waived          | \$34,500       |
| **Evaluated cost**                     | **\$1,010,035** | **\$1,219,046** | **\$457,143**   | **\$763,607**  |
| Against \$800,000                      | \$210,035 over  | \$419,046 over  | \$342,857 under | \$36,393 under |
| 2026 cash as offered (limit \$230,000) | \$265,440       | about \$374,000 | \$142,000       | \$323,300      |

**Why these differ from the proposals.** The vendors priced on the round figures in our RFP. The charter asks us to count from our own records, the way each contract counts.

- **Truebatch goes down \$213,793.** It assumed 110 licenses; our July 2025 peak was 72 people signed in at once, which with 10% added and rounding to packs of five is 80. It priced 57 connections; our 57 instruments write to 19 shares, databases and ports, which is what it charges for. I added 8% a year in Years 4 and 5, because its renewals have no cap.

- **Corvane goes up \$313,967.** It bills every record with its own sample ID, so our blanks, spikes and duplicates count. That is 48 QC records for every 100 field samples, or about 104,000 records in Year 2, not 60,000. We would be in Band C from Year 2 (\$146,000 a year, not \$84,000).

- **Halvorsen** is over the limit on subscription alone. Its services are an estimate billed by the hour.

**2026 cash.** As offered, Truebatch wants all its one-time charges by about 2 November. With the first-year subscription (\$47,200) and extended support (\$34,500), that is \$323,300. We will ask to pay half in 2027, which brings 2026 to **\$202,500** and leaves enough room for the full contingency. The most we could accept is 60% in 2026: \$226,660.

**How firm is the \$36,393 margin?** It is thin. These are the changes that matter:

| **If this happens to Truebatch**                                             | **Five-year cost** | **Against \$800,000** |
|------------------------------------------------------------------------------|--------------------|-----------------------|
| Renewals are capped at 3% (our ask)                                          | \$748,368          | \$51,632 under        |
| We need one more pack of five licenses                                       | \$791,611          | \$8,389 under         |
| Cutover slips past 30 April 2027, so we buy a second support block           | \$798,107          | \$1,893 under         |
| That slip, and renewals rise 11% as one reference lab saw this year          | \$807,486          | \$7,486 over          |
| We load all data since 2016 (Option A), which pushes go-live to October 2027 | \$828,470          | \$28,470 over         |

#### Why Truebatch, and why not the others

**Truebatch.** Batch QC is standard product. In the demo it moved two samples between batches and every link and flag corrected itself. PFAS was right first time, and Cascade Shoreline, a 150-person lab with a large PFAS program, runs it in production. Its SOC 2 Type I report was clean. The Type II examination, by the same auditor, covers January to June this year and is due in September. We would load no production data until about 2 November, so there is good reason to expect this gap to close in time. The other two open items are contract wording: its offer returns our data only in its own format (M-13), and calls 99.5% availability a target (M-14).

**Why not the cheapest?** Quillen would save \$306,464 and be live in November. But it cannot do PFAS by isotope dilution. That is planned for release 9.2, and its own proposal says not to rely on the plan. At the demo we asked for a date in the contract. Terry has chased twice, and there was no answer by 15 April. Tidewater Analytical was told the feature was coming in two earlier releases and still works from workbooks. From 1 July 2027 that would put us in breach of the Front Range reporting terms, so the charter does not let me recommend it.

**Why not Corvane?** It was the nicest to use of the four, and the room was right about that. But when samples moved between batches, the flags and the link to the old blank stayed behind. Fixing that takes custom script, which our requirement rules out. Gulf Prairie paid \$61,000 for it. The Type II report Corvane cites belongs to its hosting company and does not cover Corvane. The Level IV package was a mock-up. Organics would stay on BenchTrack until 31 March 2027, so over the winter about 59% of work orders would be logged twice. It is also \$210,035 over the limit before any scripting.

**Why not Halvorsen first?** It meets all 14 requirements and would do the job well. It breaks both money limits, and with our people's hours it cannot go live until October 2027.

#### Where I differ from the panel

| **Panel scores**                                     | **Corvane** | **Halvorsen** | **Quillen** | **Truebatch** |
|------------------------------------------------------|-------------|---------------|-------------|---------------|
| Technical points (of 70)                             | 59.1        | 54.6          | 51.7        | 50.3          |
| Total with prices as proposed (of 100)               | 78.5        | 66.6          | 81.7        | 64.1          |
| Total at evaluated cost (of 100)                     | 72.6        | 65.8          | 81.7        | 68.3          |
| Ranked under the charter (mandatory met or closable) | not ranked  | 73.4          | not ranked  | 80.3          |

On the panel's own sheet Truebatch is fourth, and at evaluated cost it is third. I have not changed a score. I differ for two reasons. First, the charter ranks only vendors that meet the mandatory requirements, and neither Quillen nor Corvane does. Second, the scores were in by 3 April, before the reference calls and before anyone had checked prices or the security reports.

The panel's view of Truebatch still matters. It gave Truebatch the highest mark of the four for fit to our work (4.5 of 5) and the lowest for ease of use (2.5). Both look right to me. People will find the screens dense, a third of the functions need a Windows client, and one reference lab says new staff take about a month to get quick. We also give up Corvane's tablet login and its smarter client portal.

Later evidence bears on both sides: Corvane's fit, security and implementation scores, and Truebatch's implementation and support scores (a late project at Redbud, slower support since its sale). Any panel member who wants to look again before Thursday should tell me. New scores would not make Corvane or Quillen eligible.

#### What we would be buying

| **Item**                                                                            | **Quantity**  | **Price**                                      |
|-------------------------------------------------------------------------------------|---------------|------------------------------------------------|
| Concurrent licenses, hosting and support included                                   | 80 at \$1,180 | \$94,400 a year; \$47,200 in Year 1            |
| Instrument connections (Truebatch Link)                                             | 19 at \$2,900 | \$55,100 once                                  |
| Implementation, fixed fee, travel included                                          | 1             | \$128,000 once                                 |
| Migration Option B: 24 months loaded, everything since 2016 in a searchable archive | 1             | \$38,000 once, then \$3,600 a year from Year 2 |
| Audit trail added to the archive (needed for M-09)                                  | 1             | \$6,500 once                                   |
| Validation pack: protocol and executed test scripts                                 | 1             | \$14,000 once                                  |

I recommend against Option A, which loads everything since 2016. It needs 330 IT hours and 160 QA hours in one phase. With the hours we have, the work would finish in June 2027, inside field season, and cutover would wait until October. That is after the 1 July PFAS date. Option B with the audit trail keeps every record retrievable.

#### When we would be live

| **Step**                                   | **Dates**                       | **What sets the date**                     |
|--------------------------------------------|---------------------------------|--------------------------------------------|
| Sign; kick off                             | By 1 June; 15 June 2026         | Offer lapses 22 May unless extended        |
| Design and configuration                   | 15 June to 2 November           | Truebatch's 20 weeks; our hours fit        |
| Type II report due; order extended support | By 30 September                 | Audit timetable; Quillen's order deadline  |
| Load and accept 24 months of data          | 2 November to 22 December       | Our IT hours (Truebatch says 14 December)  |
| Validation, training, parallel run         | 22 December to 21 February 2027 | QA hours; all of QA's project time is used |
| **Cut over**                               | **Monday 1 March 2027**         | Last allowed date is 30 April              |
| Order a second support block if not live   | By 31 March 2027                | Quillen's order deadline; \$34,500         |
| Isotope dilution required in the LIMS      | 1 July 2027                     | Front Range contract                       |

Truebatch says 8 February. I ran its plan against the monthly hours Guadalupe and the department heads gave us, and validation takes until 21 February. We can absorb about ten weeks of delay: if we accept the migrated data by 1 March, we still make 30 April. Miss that and we wait until October and miss the Front Range date. From January to June 2027, PFAS results go out from the controlled workbook, then from the LIMS once we are live.

#### Main risks

- **Our own hours.** Redbud went live seven months late after its data scope grew and its lead consultant was moved. We should freeze migration at 24 months, get the consultant named in the contract, and protect QA's time in January and February.

- **The vendor changed hands** in October 2025. Support has slowed and one renewal rose 11%. I have not seen its accounts; Pamela should ask for them before signing.

- **The counts are ours.** Truebatch has not yet confirmed 80 licenses or 19 connections. At its original counts the cost is \$1,052,850 and we could not proceed.

- **The Type II report is late or not clean.** We would load no data and could leave with our money back, but would then be short of time for PFAS.

- **Two items rest on the vendor's word:** access control by site and single sign-on. We test both before accepting the system.

#### If talks with Truebatch fail

**We turn to Halvorsen.** It is the only other vendor that meets all the mandatory requirements, and its offer is open until 30 June. It needs three things we do not have today:

- **A board vote on 24 June** to raise both limits: to at least \$1.22 million over five years, and about \$350,000 for 2026 with a July start. A Halvorsen reference saw hours run 66% over the estimate; the same here would mean \$1.43 million.

- **Front Range's agreement** to accept workbook results from 1 July 2027 until an October 2027 go-live.

- **Both blocks of extended support** (\$69,000), which run out on 31 December 2027 with no further extension.

If, before 30 June, Quillen commits in the contract to a date for isotope dilution, gives us a way out, and shows it working on our data, I would bring it back to you, because it fits both money limits. I am not counting on it.

The workbook (LIMS_comparison_workbook.xlsx) has every figure here with live formulas, including how the licenses, connections and records were counted.

## Truebatch\_negotiation\_list.docx

[Open the file](output/Truebatch_negotiation_list.docx) · Word document, 42 KB

For Pamela Daniels, from Alexis Meyer. 27 April 2026. For use in the week of 4 May, if the committee selects Truebatch on the 30th. Clause numbers are from its proposal of 13 March 2026.

##### Before anything else: two things in writing

1.  **Extend the offer.** Prices lapse on **22 May** and we plan to sign on 1 June. Ask for the same prices to 30 June. If they refuse, 22 May becomes our signing date.

2.  **Confirm the counts: 80 licenses and 19 connections.** By their own definitions, with Option B, their five-year price drops from \$977,400 to \$680,800. Expect them to feel that. The unit prices are in a live offer, so hold them.

##### A. Must have. We cannot sign without these five

[TABLE]

##### B. Push hard. Agree to less only for a reason

| **\#** | **Subject**                | **Their offer**                                                                            | **Ask for**                                                                                                                                                             | **Could live with**                                                                                | **Worth / why**                                                                        |
|--------|----------------------------|--------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| 6      | **Named consultant** (8.7) | May change staff at its discretion. The consultant who ran our demo is "likely".           | That consultant named in the contract, and not moved until 30 days after go-live without our consent.                                                                   | A replacement of equal experience that we approve, with two weeks' handover at their cost.         | The smoothest reference project kept one consultant. The late one lost theirs.         |
| 7      | **Liability** (8.5)        | Fees paid in the three months before the claim.                                            | The greater of 24 months' fees or \$500,000. \$2 million for a breach of our data.                                                                                      | 12 months' fees, never less than \$250,000. \$1 million for a data breach.                         | We pay once a year, so for most of the year three months' fees is zero.                |
| 8      | **Renewal** (8.2)          | 36 months, then yearly at list price, uncapped. Either side may leave on 120 days' notice. | Our option to renew for Years 4 and 5, increase capped at 3% a year. Renewal price to us 180 days ahead. No right for them to end before month 60.                      | Cap of 5%. Our budget assumes 8%, so never above that.                                             | 3% saves \$15,239 and 5% saves \$9,202 against budget. Covers the archive fee too.     |
| 9      | **Late delivery**          | Nothing.                                                                                   | If cutover misses 30 April 2027 because of them, they pay our second BenchTrack support block, \$34,500, and Year 1 pricing continues.                                  | Half of it, as a credit.                                                                           | A slip leaves \$1,893 under the board limit. We must order the block by 31 March 2027. |
| 10     | **Acceptance** (8.4)       | Silence for ten business days means accepted.                                              | Written acceptance only; silence is never acceptance. 20 business days to report defects, and other work carries on meanwhile. Go-live needs Homer's signed validation. | Ten business days for the configured system. Silence still never accepts migrated data or go-live. | Our payments hang on acceptance. Our plan has us accepting the data by 22 December.    |
| 11     | **Migration scope** (6.2)  | 24 months loaded, rest in the archive. Our staff clean up older records if loaded.         | Fixed at 24 months. Changes only by a written order that shows the effect on price and date, signed by you.                                                             | No change needed.                                                                                  | Scope growth is what sank one reference project. This one protects us from ourselves.  |

##### C. Ask, and trade away if it buys something above

| **\#** | **Subject**                   | **Their offer**                                             | **Ask for**                                                                                                      | **Could live with**                                           | **Worth / why**                          |
|--------|-------------------------------|-------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|------------------------------------------|
| 12     | **Year 1 rate** (8.1)         | Half price "while you are implementing".                    | Half price for all of Year 1, as their price table shows.                                                        | Full price from go-live.                                      | \$11,897 if full price starts 1 March.   |
| 13     | **Sale or transfer** (8.8)    | May assign to an affiliate or successor. We may not assign. | Notice of any sale. Right to leave with a pro-rata refund within 12 months of one. Same assignment right for us. | Notice, and the new owner takes on every term.                | Owned by Garnet Peak since October 2025. |
| 14     | **Accounts and source code**  | Says 43 people and profitable. No accounts offered.         | Two years of accounts under NDA before signing. Source code in escrow.                                           | A letter from their accountant. Escrow at our cost if modest. | Nobody has checked their finances.       |
| 15     | **Security incidents** (8.9)  | "Without undue delay".                                      | Notice within 72 hours.                                                                                          | 72 hours from when they confirm it.                           | Our desirable D-22; the others offer it. |
| 16     | **Support**                   | 7 to 7 Mountain. No response times.                         | One-hour reply if we cannot work; one business day for ordinary tickets.                                         | Two business days for ordinary tickets.                       | Support has slowed since the sale.       |
| 17     | **Archive audit trail** (6.3) | \$6,500 extra.                                              | Included free.                                                                                                   | Pay it; it is in our budget. Do not drop it.                  | Without it we fail M-09.                 |

##### Order of play

| **When**      | **What**                                                                                                                                                                             |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Friday 1 May  | Ask for the offer extension and send the counts with a list of the 19 connections by system name (from the workbook, Data instruments; leave out server names and network addresses) |
| Week of 4 May | First call: items 1 to 5 only. Ask for the Type I report, the engagement letter and the accounts                                                                                     |
| By 15 May     | Their written answer on A and B. Second call on what is left                                                                                                                         |
| 22 May        | Items 1 to 5 agreed in writing, or we go back to the committee                                                                                                                       |
| 1 June        | Sign. Kickoff 15 June                                                                                                                                                                |

##### What we can offer, and what to keep to ourselves

- **We can offer:** a signature in May, a plan to stay five years if item 8 is agreed, yearly payment in advance, and a visit or call with future customers once we are live and happy.

- **Say:** our board has fixed what we can pay in 2026. **Do not say:** the limits of \$800,000 or \$230,000, how the others priced or scored, or that the fallback needs a board vote.

- **Do not quote the reference labs.** Terry promised not to quote anyone. Items 6, 8, 11 and 16 draw on those calls, so make each point as our own concern.

- **When to stop:** if items 1 to 5 are not agreed in writing by **22 May**, we go back to the committee. Halvorsen then needs a paper for the 24 June board, and its offer ends 30 June.

- **Have counsel read** items 1, 7, 8 and 13 before you sign. The liability figures are my opening numbers, not legal advice.
