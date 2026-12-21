# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RFP\_26-03\_Evaluation\_Workbook.xlsx

[Open the file](output/RFP_26-03_Evaluation_Workbook.xlsx) · Excel workbook, 1.6 MB

**Sheet: Summary**

| RFP 26-03: DocHarbor replacement, evaluation of final offers |   |   |   |   |
|---|---|---|---|---|
| Working behind the memo to the selection committee, July 23, 2026. All figures on this sheet are live. |   |   |   |   |
| Result | Corvane | Halden | Pilothouse | Where it comes from |
| Price on the form | 540300 | 478500 | 665000 | Price forms P-1 |
| Five-year cost on our numbers | 910784 | 811947 | 795341 | Costs |
| Left under John's limit (negative = over) | -60783.7 | 38052.9 | 54658.6 | Costs |
| Passes every mandatory requirement? | Fail | Fail | Pass | Mandatory, after allowed repricing |
| Requirements still failed | M-07 | M-02 M-06 M-07 | none | Mandatory |
| Boats and crewing live | 2027-01-17 | 2027-01-20 | 2026-12-05 | Migration. Must be by December 31, 2026 |
| Everything cut over | 2027-01-17 | 2027-01-20 | 2027-02-25 | Migration |
| Score under the RFP | not scored | not scored | 82.5 | Scoring. Offers that fail are not scored |
| Score if all three were let through | 81.2312 | 80.8887 | 82.5 | Scoring, for information |
| How to use this workbook |   |   |   |   |
| • Change only blue numbers on yellow. Most are on Inputs. To test a different head count, type it in the override column there and clear it to go back. |   |   |   |   |
| • To see the effect of skipping disposal, change the Y to N in Inputs section G. To let an offeror go live in groups, change its N to Y in section F. |   |   |   |   |
| • The Pass and Fail marks on Mandatory are judgments, except M-02 and M-07, which follow the numbers. |   |   |   |   |
| • Scenarios lists what could push the recommended offer past the limit. Assumptions lists what was assumed and what each would change. |   |   |   |   |
| • Session data takes a few seconds to recalculate because it checks 9,702 sign-ins against each other. |   |   |   |   |
| Sheet | What it holds |   |   |   |
| Inputs | Every number that can be changed, with its source |   |   |   |
| Counts | People, sign-ins, outages and records, against the RFP and the offers |   |   |   |
| Records | By library: what is in DocHarbor, what is past retention, what is held, what moves |   |   |   |
| Costs | Five years, each offer, line by line; and from form price to our figure |   |   |   |
| Mandatory | M-01 to M-10 for each offer, with evidence |   |   |   |
| Scoring | RFP points, the all-three view, and what changed from the July 8 draft |   |   |   |
| Migration | Load hours, cutover dates, Pilothouse groups, notice dates, crew training Wednesdays |   |   |   |
| Scenarios | What could change the cost or the dates |   |   |   |
| Assumptions | What was assumed |   |   |   |
| Panel, Inventory, People, Outage, Session data; Gateway calendar | Source data from files 05, 07, 08, 09 and 11 with the working columns |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue on yellow = a number you can change. Everything else in the workbook recalculates from this sheet and the data sheets. |   |   |   |   |   |
| A. Money and fleet (John Rios, July 10) |   |   |   |   |   |
| Item | Value |   |   | Unit | Source |
| Most John can sign for, five years, before sales tax | 850000 |   |   | \$ | 12 Rios. Includes what we pay Gulf South after December |
| Boats in service at the start | 18 |   |   | boats | 09 Fleet sheet (18 in service, 2 sold) |
| Newbuilds joining | 2 |   |   | boats | 12 Rios |
| Contract year the newbuilds join | 2 |   |   | year | 12 Rios: start of the second contract year (September 1, 2027) |
| Crew for each newbuild | 11 |   |   | people | 12 Rios: both hitches and reliefs |
| Company tablets on each boat | 2 |   |   | tablets | 01 s.1; 12 Rios |
| B. Counts from our own data. Type an override to test another number; clear it to go back |   |   |   |   |   |
| Item | From our data | Your override | Used | Unit | Source |
| Office and yard staff who need an account | 92 |   | 92 | people | 11, Employees sheet |
| Crew who need their own credential, year 1 | 210 |   | 210 | people | 11, Employees and Agency sheets |
| Most office and yard people signed in at one moment | 41 |   | 41 | people | 07, worked on Halden's license rule |
| Longest loss of connection on a working boat | 84.2 |   | 84.2 | hours | 08, outages that cross a month end joined up |
| C. Storage and growth (RFP 6.5) |   |   |   |   |   |
| Item | Value |   |   | Unit | Source |
| Growth in native files, every version kept | 350 |   |   | GB a year | 01 s.6.5 |
| GB in one TB | 1000 |   |   | GB | 01 s.6.5 |
| D. Offerors' rate cards |   |   |   |   |   |
| Rate | Corvane | Halden | Pilothouse | Unit | Source |
| Annual increase, compounding | 0.05 | 0.04 | 0.03 | a year | 02 s.7, 03 s.7, 04 s.9 |
| Office user license | 552 | – | 410 | each, a year | 02 s.7 (Full), 04 s.9 |
| Crew license, own badge and PIN | 264 | – | – | each, a year | 02 s.7 |
| Pack of 10 concurrent licenses | – | 10500 | – | pack, a year | 03 s.7 |
| Boat, unlimited crew, both tablets | – | – | 3400 | boat, a year | 04 s.9 |
| Platform fee | – | 8000 | 9000 | a year | 03 s.7, 04 s.9 |
| Item added to meet section 4 | – | 11400 | 5400 | a year | Halden: Retention &amp; Holds (M-03, M-10). Pilothouse: Open Export (M-05) |
| Storage included | 1 | 4 | 4 | TB | 02 s.7, 03 s.7, 04 s.9 |
| Each further TB or part of one | 1800 | 1500 | 1100 | a year | as above |
| Implementation, fixed | 164000 | 112000 | 84000 | once | price forms P-1 |
| Migration, per 1,000 stored versions | 42 | 34 | 24 | per 1,000 | Halden: beyond the first 1,500,000 |
| Migration base charge | – | 52000 | – | once | 03 s.7 |
| Versions covered by the base charge | – | 1500 | – | thousand | 03 s.7 |
| Training, fixed | 16000 | 12000 | 9000 | once | price forms P-1 |
| Boat node for an added boat | – | – | 1200 | once | 04 s.9 |
| Text recognition of old scans (not needed for section 4) | 0 | 0.03 | 0.032 | page | 02 s.1, 03 s.7, 04 s.9 |
| Longest the tablets work without a connection | 336 | 72 | 9999 | hours | 02 s.2 (14 days), 03 s.8 (72 h), 04 s.2 (no limit, shown as 9999) |
| Five-year price on the form | 540300 | 478500 | 665000 | \$ | price forms P-1 |
| Yearly charges on the form | 60720 | 60500 | 107920 | a year | price forms P-1 |
| Migration on the form | 56700 | 52000 | 32400 | once | price forms P-1 |
| E. Gulf South Data Vaults (agreement GSDV-1187, Amendments 1 and 2) |   |   |   |   |   |
| Item | Value |   |   | Unit | Source |
| Last day of the current term | 2026-12-31 |   |   | date | 10 s.2, Amendment 2 s.4 |
| Read-only service after the term | 9400 |   |   | month or part | 10 Amendment 2 s.3 |
| Longest read-only period | 6 |   |   | months | 10 Amendment 2 s.3 |
| Monthly fee if the agreement renews | 11650 |   |   | month | 10 Amendment 2 s.1 |
| Days of notice needed before the last day | 120 |   |   | days | 10 Amendment 2 s.2 |
| Export gateway limit, all users together | 6000 |   |   | versions/hour | 10 Amendment 1 s.2; 06 s.2 |
| F. Migration timing |   |   |   |   |   |
| Item | Corvane | Halden | Pilothouse | Unit | Source |
| First day of loading | 2026-11-10 | 2026-10-27 | 2026-10-27 | date | offerors' stage plans |
| Check, final changes and cutover | 3 | 3 | 3 | weeks | offerors' stage plans |
| Offer allows libraries to go live in groups? (Y/N) | N | N | Y | Y/N | 02 s.4 and 03 s.3: one cutover. 04 s.5: any order, checks while loading |
| Forms: first hour | 13900 | 9400 | 6200 | versions/hour | 06 s.2 |
| Forms: 24-hour average | 8100 | 5200 | 3600 | versions/hour | 06 s.2 |
| Documents: first hour | 10700 | 7600 | 4900 | versions/hour | 06 s.2 |
| Documents: 24-hour average | 6500 | 4300 | 2700 | versions/hour | 06 s.2 |
| Scans &amp; drawings: first hour | 5100 | 3700 | 2400 | versions/hour | 06 s.2 |

… (15 more rows in the original file)

**Sheet: Counts**

| Our own counts (RFP 6.4) |   |   |   |
|---|---|---|---|
| What we counted, against what the RFP estimated or the offerors assumed. |   |   |   |
| People |   |   |   |
| Count | Ours | RFP or offer | How it was counted |
| Office and yard staff on the list | 102 |   | File 11, position file June 30 |
| less: no account needed (yard labor, gate, janitorial, launch, crane) | -8 |   | 'Uses DMS' = N |
| less: left in June | -2 |   | People on leave are kept in: they still need an account |
| check: lines above less the total below | 0 |   | Should be 0 |
| Office and yard staff who need an account | 92 | 92 | Agrees with the RFP |
| Fleet employees on the list | 198 |   |   |
| less: left in June | -9 |   |   |
| Agency hands cleared for work | 24 |   | They stand watches and sign the same forms (file 11, Notes). 8 of the 32 are not cleared |
| less: agency hands we have since hired | -3 |   | Matched on credential number: AG-302, AG-303 and AG-304. AG-304 is not marked as hired on the agency list |
| Crew who need their own credential, year 1 | 210 | 18 boat accounts | Corvane priced one shared license per boat |
| Crew from the year the newbuilds join | 232 |   | Two boats, 11 crew each |
| People signed in at once (Halden licenses) |   |   |   |
| Count | Ours | RFP or offer | How it was counted |
| Office and yard people in the log | 92 |   | All 92 account holders appear in the six weeks of sessions |
| Most office and yard people signed in at one moment | 41 | about 45 | One license a person however many windows; released at sign-out or 30 minutes after the last action |
| when (reached twice: May 19 and June 10) | 2026-06-10 10:24 |   |   |
| Tablets, each holding a license all the time | 36 |   | Halden s.8 and Hassan's trial: an enabled tablet keeps its license even overnight. 40 once the newbuilds join |
| Longest loss of connection (M-02) |   |   |   |
| Count | Ours | RFP or offer | How it was counted |
| Longest on a working boat, hours | 84.2 | 72 h (Halden) | Outages split at a month end are joined |
| which boat | M/V Pointe a la Hache |   |   |
| began | 2026-01-29 21:52 |   |   |
| ended | 2026-02-02 10:04 |   |   |
| Longest single line in the log for a working boat, not joined | 68.7 |   | Read line by line, the log seems to show nothing over 72 hours |
| Outages longer than Halden's limit | 2 |   | M/V Pointe a la Hache (Jan 29 to Feb 2) and M/V Twelve Mile (Nov 28 to Dec 1, 77.4 h) |
| Left out: M/V Harvey Canal at the Houma shipyard | 414.4 |   | October 6 to 23, 2025, crew off and shore power down. Not a working boat |
| Records |   |   |   |
| Count | Ours | RFP or offer | How it was counted |
| Documents in DocHarbor | 1835145 | 1,350,000 | File 09, June 30 |
| Stored versions in DocHarbor | 4307367 |   | Every saved version; this is what offerors load and charge for |
| Stored versions past retention and not held | 2215560 |   | Disposed of before loading |
| Stored versions to move | 2091807 | 1,350,000 | Used for every offer |
| Native files to move, GB | 1397.6 |   |   |
| held at end of contract year 1, GB | 1747.6 |   | Plus 350 GB a year |
| held at end of contract year 2, GB | 2097.6 |   |   |
| held at end of contract year 3, GB | 2447.6 |   |   |
| held at end of contract year 4, GB | 2797.6 |   |   |
| held at end of contract year 5, GB | 3147.6 |   |   |

**Sheet: Records**

| What is in DocHarbor and what moves |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stored versions are the unit every offeror charges and loads by. Records past retention and not on hold are disposed of first (RFP Appendix A). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Libraries and stored versions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Library | Content type | Keep, years | Clock starts at | Daily use on boats or crewing | Documents in DocHarbor | Stored versions in DocHarbor | Past retention, not held: versions to dispose of | Past retention but held: versions to keep | Versions with no usable year, kept | Versions to move | Documents to move | Native GB to move | Image-only pages to move |
| L01 | TSMS Controlled Documents | Documents | 5 | Superseded | Yes | 7271 | 87425 | 35957 | 0 | 0 | 51468 | 4029 | 16 | 0 |
| L02 | Vessel Logs &amp; Daily Forms | Forms | 3 | Record year | Yes | 632088 | 1469478 | 1050858 | 28558 | 0 | 418620 | 180214 | 41.5 | 0 |
| L03 | Crew Files | Documents | 5 | Separation | Yes | 19459 | 63761 | 26201 | 0 | 0 | 37560 | 11122 | 16 | 34326 |
| L04 | Cargo Documents &amp; Declarations of Inspection | Forms | 5 | Record year | No | 246524 | 474355 | 202543 | 70453 | 4256 | 271812 | 142133 | 59.1 | 392432 |
| L05 | Maintenance &amp; Repair | Documents | 3 | Vessel sale | No | 115028 | 529376 | 17604 | 0 | 5152 | 511772 | 111208 | 282 | 137402 |
| L06 | Vessel Drawings &amp; Class Documents | Scans &amp; drawings | 3 | Vessel sale | No | 11272 | 85476 | 3325 | 0 | 0 | 82151 | 10847 | 439.8 | 16207 |
| L07 | Barge Inspection Files | Scans &amp; drawings | 5 | Record year | No | 201674 | 250308 | 122872 | 28386 | 4225 | 127436 | 102240 | 123.6 | 664803 |
| L08 | Accounts Payable | Scans &amp; drawings | 7 | Record year | No | 253345 | 296074 | 148133 | 0 | 0 | 147941 | 127373 | 45.4 | 701185 |
| L09 | Charters &amp; Contracts | Documents | 10 | Expiry | No | 21564 | 159293 | 45242 | 0 | 0 | 114051 | 15445 | 57.7 | 11891 |
| L10 | Claims &amp; Incident Files | Documents | 10 | Close | No | 38120 | 183916 | 46060 | 0 | 7008 | 137856 | 28490 | 213.5 | 98798 |
| L11 | Spill &amp; Environmental Reports | Documents | 5 | Record year | No | 8885 | 29599 | 18147 | 0 | 0 | 11452 | 3327 | 7.6 | 4027 |
| L12 | Department Correspondence | Documents | 3 | Record year | No | 279915 | 678306 | 498618 | 0 | 14844 | 179688 | 73710 | 95.4 | 17646 |
| Total |   |   |   |   |   | 1835145 | 4307367 | 2215560 | 127397 | 35485 | 2091807 | 810138 | 1397.6 | 2078717 |
| RFP planning figure was 1.35 million documents (February estimate). Offerors priced 1.35 million items, each stored version counting as one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| System renditions (8.4 million thumbnails, text layers and previews) are not moved. All three products build their own (file 06, s.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boats sold (file 09, Fleet). Vessel-sale libraries run from December 31 of the year of sale |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vessel | Year sold |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M/V Caernarvon | 2021 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M/V Shell Beach | 2024 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hold flags in DocHarbor are out of date and must be fixed before anything is destroyed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   | Stored versions |   |   |   |   |   |   |   |   |   |   |   |   |
| On hold now, not flagged in DocHarbor, and past retention. A disposal run on the old flags would destroy these |   | 88787 |   |   |   |   |   |   |   |   |   |   |   |   |
| Flagged in DocHarbor but no hold applies now (Fort Jackson, released March 11, 2026) |   | 58222 |   |   |   |   |   |   |   |   |   |   |   |   |
| L04 and L07 lines with no usable year. Kept, because they may fall under H-2026-01 |   | 8481 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Costs**

| Five-year cost on the same footing (RFP 6.2 to 6.6) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Our counts, the offerors' own rate cards, anything section 4 needs, and Gulf South after December 31. Before sales tax. |   |   |   |   |   |   |   |
| Corvane |   |   |   |   |   |   |   |
| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Basis |
| Price level after annual increase | 1 | 1.05 | 1.1025 | 1.1576 | 1.2155 | 5.5256 | Applied on each anniversary |
| Full licenses, office and yard | 50784 | 53323.2 | 55989.4 | 58788.8 | 61728.3 | 280614 | 92 named people |
| Crew licenses, own badge and PIN | 55440 | 64310.4 | 67525.9 | 70902.2 | 74447.3 | 332626 | Replaces the 18 shared boat licenses (M-01) |
| Storage beyond 1 TB | 1800 | 3780 | 3969 | 4167.45 | 6563.73 | 20280.2 | Version trimming must be off (M-03), so every version is kept |
| Yearly charges | 108024 | 121414 | 127484 | 133858 | 142739 | 633520 |   |
| Implementation | 164000 | 0 | 0 | 0 | 0 | 164000 | Fixed |
| Migration | 87864 | 0 | 0 | 0 | 0 | 87864 | Thousands of stored versions x \$42 |
| Training | 16000 | 0 | 0 | 0 | 0 | 16000 | Fixed |
| DocHarbor read-only after December 31 | 9400 | 0 | 0 | 0 | 0 | 9400 | Months on the Migration sheet, \$9,400 each |
| Corvane: five-year cost | 385288 | 121414 | 127484 | 133858 | 142739 | 910784 |   |
| Halden |   |   |   |   |   |   |   |
| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Basis |
| Price level after annual increase | 1 | 1.04 | 1.0816 | 1.1249 | 1.1699 | 5.4163 | Applied on each anniversary |
| Concurrent licenses, packs of 10 | 84000 | 98280 | 102211 | 106300 | 110552 | 501342 | Office peak plus 2 tablets a boat: 8 packs, then 9 |
| Platform fee | 8000 | 8320 | 8652.8 | 8998.91 | 9358.87 | 43330.6 |   |
| Retention &amp; Holds | 11400 | 11856 | 12330.2 | 12823.4 | 13336.4 | 61746.1 | Left out of the form (note 1). Needed for M-03 and M-10 |
| Storage beyond 4 TB | 0 | 0 | 0 | 0 | 0 | 0 | Under 4 TB throughout |
| Yearly charges | 103400 | 118456 | 123194 | 128122 | 133247 | 606419 |   |
| Implementation | 112000 | 0 | 0 | 0 | 0 | 112000 | Fixed |
| Migration | 72128 | 0 | 0 | 0 | 0 | 72128 | \$52,000, then \$34 a thousand beyond 1.5 million |
| Training | 12000 | 0 | 0 | 0 | 0 | 12000 | Fixed |
| DocHarbor read-only after December 31 | 9400 | 0 | 0 | 0 | 0 | 9400 | Months on the Migration sheet, \$9,400 each |
| Halden: five-year cost | 308928 | 118456 | 123194 | 128122 | 133247 | 811947 |   |
| Pilothouse |   |   |   |   |   |   |   |
| Line | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years | Basis |
| Price level after annual increase | 1 | 1.03 | 1.0609 | 1.0927 | 1.1255 | 5.3091 | Applied on each anniversary |
| Boats, unlimited crew | 61200 | 70040 | 72141.2 | 74305.4 | 76534.6 | 354221 | 18, then 20 with the newbuilds |
| Office users | 37720 | 38851.6 | 40017.1 | 41217.7 | 42454.2 | 200261 | 92 named people |
| Platform fee | 9000 | 9270 | 9548.1 | 9834.54 | 10129.6 | 47782.2 |   |
| Open Export | 5400 | 5562 | 5728.86 | 5900.73 | 6077.75 | 28669.3 | Needed for M-05: all versions and the audit trail |
| Storage beyond 4 TB | 0 | 0 | 0 | 0 | 0 | 0 | Under 4 TB throughout |
| Yearly charges | 113320 | 123724 | 127435 | 131258 | 135196 | 630933 |   |
| Implementation, includes 18 boat nodes | 84000 | 0 | 0 | 0 | 0 | 84000 | Fixed |
| Migration | 50208 | 0 | 0 | 0 | 0 | 50208 | Thousands of stored versions x \$24 |
| Training | 9000 | 0 | 0 | 0 | 0 | 9000 | Fixed, includes dockside days |
| Boat nodes for the newbuilds | 0 | 2400 | 0 | 0 | 0 | 2400 | Two at \$1,200, one time, no annual increase |
| DocHarbor read-only after December 31 | 18800 | 0 | 0 | 0 | 0 | 18800 | Months on the Migration sheet, \$9,400 each |
| Pilothouse: five-year cost | 275328 | 126124 | 127435 | 131258 | 135196 | 795341 |   |
| Side by side |   |   |   |   |   |   |   |
|   | Corvane | Halden | Pilothouse |   |   |   |   |
| Yearly charges, five years | 633520 | 606419 | 630933 |   |   |   |   |
| Implementation and training | 180000 | 124000 | 93000 |   |   |   |   |
| Migration | 87864 | 72128 | 50208 |   |   |   |   |
| Boat nodes for the newbuilds | 0 | 0 | 2400 |   |   |   |   |
| DocHarbor after December 31 | 9400 | 9400 | 18800 |   |   |   |   |
| Five-year cost | 910784 | 811947 | 795341 |   |   |   |   |
| Left under John's limit (negative = over) | -60783.7 | 38052.9 | 54658.6 |   |   |   |   |
| Rank on cost | 3 | 2 | 1 |   |   |   |   |
| From the offeror's form to our figure |   |   |   |   |   |   |   |
|   | Corvane | Halden | Pilothouse |   |   |   |   |
| Five-year price on the form | 540300 | 478500 | 665000 |   |   |   |   |
| Annual increase the form leaves out | 31916.3 | 25187.5 | 33361.9 |   |   |   |   |
| Items section 4 needs: crew licenses in place of 18 shared ones; Retention &amp; Holds; Open Export | 277723 | 61746.1 | 28669.3 |   |   |   |   |
| Our counts in place of theirs, and the two newbuilds | 0 | 216986 | 31702.1 |   |   |   |   |
| Storage beyond what is included | 20280.2 | 0 | 0 |   |   |   |   |
| Migration of the versions we really have to move | 31164 | 20128 | 17808 |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Mandatory**

| Mandatory requirements, pass or fail (RFP 4 and 7.1) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| "As offered" is the offer as priced. "After repricing" allows only a change of licenses or options from the offeror's own rate card. M-02 and M-07 are worked by formula. |   |   |   |   |   |   |   |   |   |   |
|   |   | Corvane |   |   | Halden |   |   | Pilothouse |   |   |
| No. | Requirement | As offered | After repricing | Evidence | As offered | After repricing | Evidence | As offered | After repricing | Evidence |
| M-01 | Each person signs with their own credential | Fail | Pass | Priced one shared login per boat; crew pick a name from a list (02 s.3.2). That is the practice our auditor wrote up. Crew licenses with badge and PIN are on the rate card: 210, then 232. | Pass | Pass | Personal accounts are free (03 s.2); the signature follows the signed-in user. | Pass | Pass | Badge and PIN for each person, agency hands included (04 s.2). Used in our trial (06 s.6). |
| M-02 | Works offline as long as our longest outage | Pass | Pass | 14 days (336 h) on file and in the console. | Fail | Fail | Locks after 72 hours (03 s.8; 06 s.3). The 14-day version is release 9.2, not yet released and "not a commitment" (03 s.5). RFP 7.1 says unreleased software does not count. | Pass | Pass | Boat node has no time limit (04 s.2). Trial ran 24 hours only. |
| M-03 | A legal hold stops all deletion | Fail | Pass | Version trimming cut held items from 612 to 431 stored versions (06 s.4). With trimming switched off for the tenant, 612 of 612. Off means more storage, which we have priced. | Fail | Pass | Needs Retention &amp; Holds, left out of the price (03 note 1). With it, 612 of 612 in the trial. | Pass | Pass | 612 of 612 in the trial (06 s.4). |
| M-04 | Every version, index, original dates and audit history move | Pass | Pass | Dates came across correctly once 'preserve source dates' was set (06 s.6). | Pass | Pass | Standard loader. Same date setting needed. | Pass | Pass | Standard loader. Same date setting needed; written into the acceptance test. |
| M-05 | Full export at any time, readable without the product | Pass | Pass | 3,870 of 3,870 files with audit trail (06 s.5). | Pass | Pass | 3,870 of 3,870 files with audit trail (06 s.5). | Fail | Pass | Free package returned 500 of 3,870 files and no audit trail (06 s.5). Open Export, \$5,400 a year, gives the rest. Not in our trial; a Mobile customer opened a full copy without the product (05, June 22 call). |
| M-06 | Independent report on the service over six months or more | Pass | Pass | SOC 2 Type 2 on Corvane Vault, April 2025 to March 2026, no exceptions. | Fail | Fail | Type 1 only: controls as designed on one day, March 31, 2026. The Type 2 report is the data center provider's, for buildings and network, not for ContentWorks. No option on the rate card cures this. | Pass | Pass | SOC 2 Type 2 on Pilothouse Docs, calendar 2025, unqualified. One exception: 3 of 25 leavers kept access 9 to 26 days. We treat this as a pass and ask for proof of the fix. |
| M-07 | Daily-use libraries live by December 31, 2026 | Fail | Fail | One cutover for all libraries, after the last item is loaded and three weeks of checks (02 s.4). On the gateway's hours that is January. A schedule is not a license or option, so it cannot be repriced. | Fail | Fail | One cutover for all libraries (03 s.3). On the gateway's hours that is January. | Pass | Pass | Will load in any order and check one group while loading the next, at no charge (04 s.5). Daily-use libraries go first. |
| M-08 | Content and backups in the United States | Pass | Pass | Ohio and Arizona. | Pass | Pass | Virginia and Oregon. | Pass | Pass | Alabama and Texas. |
| M-09 | Office sign-in through Entra ID with MFA | Pass | Pass | Offeror's statement; not tested. | Pass | Pass | Offeror's statement; not tested. | Pass | Pass | Offeror's statement; not tested. |
| M-10 | Disposal by schedule, named approver, certificate | Pass | Pass | In base product. Offeror's statement. | Fail | Pass | Needs Retention &amp; Holds. | Pass | Pass | Offeror's statement; not tested. Goes into the acceptance test. |
|   | Result | Fail | Fail | 1 of 10 still failed after repricing | Fail | Fail | 3 of 10 still failed after repricing | Fail | Pass | 0 of 10 still failed after repricing |

**Sheet: Scoring**

| Scoring (RFP 7.2 and 7.3) |   |   |   |   |
|---|---|---|---|---|
| Panel averages use only members who attended that demonstration. Cost points use the lowest cost among offers that pass. |   |   |   |   |
| 1. Score under the RFP |   |   |   |   |
| Item | Corvane | Halden | Pilothouse | Note |
| Passes section 4 after repricing? | Fail | Fail | Pass | From the Mandatory sheet |
| Function and fit (45) | 36.2 | 35 | 34.5 | Pilothouse: four members. S. Johnston was away on May 14 |
| Implementation plan (20) | 15 | 14 | 14.5 | Pilothouse: the same four members, as 7.3 reads |
| References and standing (10) | 8.2 | 7.4 | 8.5 |   |
| Five-year cost | 910784 | 811947 | 795341 |   |
| Lowest cost among offers that pass | 795341 | 795341 | 795341 |   |
| Cost points (25) | not scored | not scored | 25 |   |
| Total out of 100 | not scored | not scored | 82.5 | Offers that do not pass are not scored (7.2) |
| 2. What if the committee let all three through? |   |   |   |   |
| Item | Corvane | Halden | Pilothouse | Note |
| Cost points, all three counted | 21.8312 | 24.4887 | 25 |   |
| Total, all three counted | 81.2312 | 80.8887 | 82.5 | For information. The order does not depend on the failures |
| Rank | 2 | 3 | 1 |   |
| 3. How this differs from the July 8 draft |   |   |   |   |
| Item | Corvane | Halden | Pilothouse | Note |
| Draft: function and fit | 36.2 | 35 | 27.6 | Pilothouse had four scores but was divided by five, which cost it 6.9 points |
| Draft: plan and references | 23.2 | 21.4 | 23 |   |
| Draft: cost points on the form prices | 22.1405 | 25 | 17.9887 | Form prices leave out the annual increase, our counts and items section 4 needs |
| Draft total | 81.5405 | 81.4 | 68.5887 | The draft also passed all three on the offerors' own F and C answers |
| Change, draft to all-three total | -0.3092 | -0.5113 | 13.9113 |   |
| 4. Does S. Johnston's paper scoring matter? |   |   |   |   |
| Item | Corvane | Halden | Pilothouse | Note |
| Plan and references, all who scored them | 23.2 | 21.4 | 23 | She scored Pilothouse's plan and references from the papers |
| Plan and references, attendees only | 23.2 | 21.4 | 23 | Same total either way |

**Sheet: Migration**

| Migration timing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Everything comes out of DocHarbor through the Gulf South gateway: 6,000 versions an hour at most, 60 hours a week, one content type at a time. |   |   |   |   |   |   |   |   |
| 1. Versions an hour each offeror can load (the lower of its trial rate and the gateway limit) |   |   |   |   |   |   |   |   |
|   | Content type |   | Corvane | Halden | Pilothouse |   |   |   |
|   | Forms | versions/hour | 6000 | 5200 | 3600 |   |   |   |
|   | Documents | versions/hour | 6000 | 4300 | 2700 |   |   |   |
|   | Scans &amp; drawings | versions/hour | 3000 | 2100 | 1300 |   |   |   |
| 2. Gateway hours by library |   |   |   |   |   |   |   |   |
| Code | Library | Content type | Pilothouse group | Versions to move | Corvane hours | Halden hours | Pilothouse hours | All versions, Pilothouse hours (no disposal) |
| L01 | TSMS Controlled Documents | Documents | 1 | 51468 | 8.578 | 11.9693 | 19.0622 | 32.3796 |
| L02 | Vessel Logs &amp; Daily Forms | Forms | 1 | 418620 | 69.77 | 80.5038 | 116.283 | 408.188 |
| L03 | Crew Files | Documents | 1 | 37560 | 6.26 | 8.7349 | 13.9111 | 23.6152 |
| L04 | Cargo Documents &amp; Declarations of Inspection | Forms | 2 | 271812 | 45.302 | 52.2715 | 75.5033 | 131.765 |
| L05 | Maintenance &amp; Repair | Documents | 3 | 511772 | 85.2953 | 119.017 | 189.545 | 196.065 |
| L06 | Vessel Drawings &amp; Class Documents | Scans &amp; drawings | 3 | 82151 | 27.3837 | 39.1195 | 63.1931 | 65.7508 |
| L07 | Barge Inspection Files | Scans &amp; drawings | 2 | 127436 | 42.4787 | 60.6838 | 98.0277 | 192.545 |
| L08 | Accounts Payable | Scans &amp; drawings | 3 | 147941 | 49.3137 | 70.4481 | 113.801 | 227.749 |
| L09 | Charters &amp; Contracts | Documents | 3 | 114051 | 19.0085 | 26.5235 | 42.2411 | 58.9974 |
| L10 | Claims &amp; Incident Files | Documents | 2 | 137856 | 22.976 | 32.0595 | 51.0578 | 68.117 |
| L11 | Spill &amp; Environmental Reports | Documents | 3 | 11452 | 1.9087 | 2.6633 | 4.2415 | 10.9626 |
| L12 | Department Correspondence | Documents | 3 | 179688 | 29.948 | 41.7879 | 66.5511 | 251.224 |
| Total |   |   |   | 2091807 | 408.223 | 545.782 | 853.418 | 1667.36 |
| Group 1 = daily use (L01, L02, L03, required by M-07). Group 2 = open claims and the two libraries on the new legal hold. Group 3 = the rest. |   |   |   |   |   |   |   |   |
| 3. Dates on each offeror's own stage plan |   |   |   |   |   |   |   |   |
|   | Step |   | Corvane | Halden | Pilothouse | Note |   |   |
|   | Loading starts |   | 2026-11-10 | 2026-10-27 | 2026-10-27 |   |   |   |
|   | Gateway hours, everything |   | 408.223 | 545.782 | 853.418 |   |   |   |
|   | Weeks of loading |   | 6.8037 | 9.0964 | 14.2236 | Offers said: Corvane 1 to 2, Halden 2 to 3, Pilothouse 4 to 5, at first-hour rates and 1.35 to 1.5 million items |   |   |
|   | Last item loaded |   | 2026-12-27 | 2026-12-30 | 2027-02-04 |   |   |   |
|   | Everything cut over |   | 2027-01-17 | 2027-01-20 | 2027-02-25 | Check stage starts after the last item is loaded |   |   |
|   | Daily-use libraries: gateway hours |   | 84.608 | 101.208 | 149.257 |   |   |   |
|   | Daily-use libraries: loaded |   | 2026-11-21 | 2026-11-08 | 2026-11-14 | If loaded first |   |   |
|   | Daily-use libraries: live |   | 2027-01-17 | 2027-01-20 | 2026-12-05 | Same as the full cutover where the offer has a single cutover day |   |   |
|   | Meets M-07? |   | No | No | Yes |   |   |   |
|   | Months of DocHarbor needed after the term |   | 1 | 1 | 2 | A part month is charged as a whole one. Six is the most Gulf South must give |   |   |
|   | Within the six months? |   | Yes | Yes | Yes |   |   |   |
| 4. Pilothouse, group by group |   |   |   |   |   |   |   |   |
| Group | What |   | Hours | Running hours | Loaded | Ready after 3-week check | Planned go-live |   |
| 1 | Boats and crewing: L01, L02, L03 |   | 149.257 | 149.257 | 2026-11-14 | 2026-12-05 | 2026-12-08 |   |
| 2 | Claims, cargo, barge inspection: L10, L04, L07 |   | 224.589 | 373.846 | 2026-12-10 | 2026-12-31 | 2027-01-05 |   |
| 3 | The rest: L05, L06, L08, L09, L11, L12 |   | 479.573 | 853.418 | 2027-02-04 | 2027-02-25 | 2027-02-25 |   |
| Planned dates are the ones in the memo. Group 1 goes live on a Tuesday clear of Thanksgiving week and December 21 onward; group 2 waits for the first full week of January. |   |   |   |   |   |   |   |   |
| 5. Could a single cutover meet December 31 at any speed? |   |   |   |   |   |   |   |   |
|   | If every version moved at the full gateway limit |   | Corvane | Halden |   |   |   |   |
|   | Gateway hours |   | 348.635 | 348.635 |   |   |   |   |
|   | Last item loaded |   | 2026-12-20 | 2026-12-06 |   |   |   |   |
|   | Everything cut over |   | 2027-01-10 | 2026-12-27 |   |   |   |   |
| Corvane's single cutover misses even at the gateway's top speed. Halden's would just make it, but its trial rates were well below that speed. |   |   |   |   |   |   |   |   |
| 6. Gulf South notice |   |   |   |   |   |   |   |   |
|   | Non-renewal notice must be received by |   | 2026-09-02 |   |   |   |   |   |
|   | Cost if it is missed (a full year, used or not) |   | 139800 |   |   |   |   |   |
|   | To end read-only on February 28, 2027, notice received by |   | 2027-02-13 |   |   |   |   |   |
| 7. Crew training at the dock: one hour each, every Wednesday, six Wednesdays to reach everyone |   |   |   |   |   |   |   |   |
|   | Wednesday |   | People (about) | Clear of Thanksgiving week and December 21? |   |   |   |   |
|   | 2026-10-14 | Main round | 35 | Yes |   |   |   |   |
|   | 2026-10-21 | Main round | 35 | Yes |   |   |   |   |
|   | 2026-10-28 | Main round | 35 | Yes |   |   |   |   |
|   | 2026-11-04 | Main round | 35 | Yes |   |   |   |   |
|   | 2026-11-11 | Main round | 35 | Yes |   |   |   |   |
|   | 2026-11-18 | Main round | 35 | Yes |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Scenarios**

| What could move the Pilothouse figure, and does it still fit John's limit? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line is worked live from the other sheets. Change the numbers on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Cost before migration, options and Gulf South | Stored versions, thousands | Migration | Options added | Gateway hours | Everything loaded | Everything cut over | DocHarbor months | DocHarbor charge | Five-year cost | Left under John's limit | Boats live | Boats live by Dec 31? |
| 1. Recommended offer as priced | 726333 | 2092 | 50208 | 0 | 853.418 | 2027-02-04 | 2027-02-25 | 2 | 18800 | 795341 | 54658.6 | 2026-12-05 | Yes |
| 2. Loading takes 7% longer (items filed since June 30) | 726333 | 2239 | 53736 | 0 | 913.158 | 2027-02-11 | 2027-03-04 | 3 | 28200 | 808269 | 41730.6 | 2026-12-06 | Yes |
| 3. DocHarbor kept for the full six months | 726333 | 2092 | 50208 | 0 | 853.418 | 2027-02-04 | 2027-02-25 | 6 | 56400 | 832941 | 17058.6 | 2026-12-05 | Yes |
| 4. Nothing is disposed of first; all versions load | 726333 | 4308 | 103392 | 0 | 1667.36 | 2027-05-09 | 2027-05-30 | 5 | 47000 | 876725 | -26725.4 | 2027-01-10 | No |
| 5. Gulf South notice missed; agreement renews for 2027 | 726333 | 2092 | 50208 | 0 | 853.418 | 2027-02-04 | 2027-02-25 | 12 | 139800 | 916341 | -66341.4 | 2026-12-05 | Yes |
| 6. Text recognition: Claims library (L10) only | 726333 | 2092 | 50208 | 3161.54 | 853.418 | 2027-02-04 | 2027-02-25 | 2 | 18800 | 798503 | 51497.1 | 2026-12-05 | Yes |
| 7. Text recognition: every old scan we move | 726333 | 2092 | 50208 | 66518.9 | 853.418 | 2027-02-04 | 2027-02-25 | 2 | 18800 | 861860 | -11860.3 | 2026-12-05 | Yes |
| 8. Cases 2 and 6 together | 726333 | 2239 | 53736 | 3161.54 | 913.158 | 2027-02-11 | 2027-03-04 | 3 | 28200 | 811431 | 38569.1 | 2026-12-06 | Yes |
| Case 4: storage stays inside the 4 TB included until the end of year 5 even with nothing disposed of (2,120 GB plus 1,750 GB). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corvane: would changing its terms rescue it? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Five-year cost | Left under John's limit | Daily-use libraries live | By Dec 31? |   |   |   |   |   |   |   |   |   |
| As offered, repriced to section 4 | 910784 | -60783.7 | 2027-01-17 | No |   |   |   |   |   |   |   |   |   |
| If it agreed to load the daily-use libraries first | 910784 | -60783.7 | 2026-12-12 | Yes |   |   |   |   |   |   |   |   |   |
| The same, and it paid Gulf South itself | 901384 | -51383.7 | 2026-12-12 | Yes |   |   |   |   |   |   |   |   |   |
| In every case it is over John's limit, so it goes to the owners, who next meet October 14. That is six weeks after the contract is due to start. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions and judgments |   |   |   |
|---|---|---|---|
| Where the folder did not settle a point, this is what was assumed and what it would change. |   |   |   |
| No. | Assumption | Why | If it is wrong |
| 1 | Loading runs at each offeror's 24-hour trial average, capped at the gateway's 6,000 an hour. | Hassan reports the first hour is always faster. The gateway cap is in our agreement and was confirmed by Gulf South. | Set the load rate to 1 on Inputs. Corvane still misses December 31. |
| 2 | An outage that runs past the end of a month is one outage. | The log closes open outages at 23:59 on the last day and reopens them at 00:00 for the same boat and cause. | Unjoined, the longest working-boat outage would read 68.7 hours and Halden would seem to pass M-02. |
| 3 | M/V Harvey Canal was not a working boat October 6 to 23, 2025. | In the shipyard, crew off, shore power down. | At 414 hours, Corvane would also fail M-02. Pilothouse would not. |
| 4 | People on leave and cleared agency hands each need a credential. Agency hands we have hired are counted once. | File 11 notes; matched on credential number. | Changes Corvane only, by \$264 a year a person before increases. |
| 5 | Records with no usable year are kept and moved. | Retention cannot be shown to have run, and some may be under H-2026-01 or H-2024-02. | 35,485 versions, about \$850 of Pilothouse migration. |
| 6 | Retention is tested as of October 23, 2026. Records whose last day is December 31, 2026 are moved. | They are still in retention when loading starts. | About 198,000 versions fall due that day. Those in groups still to load could be left behind if a named approver signs. |
| 7 | Versions, storage and timing start from the June 30 inventory, as the RFP says. | RFP Appendix A. | We add about 26,000 versions a month. Scenario 2 shows the effect: one more month of DocHarbor. |
| 8 | DocHarbor can dispose of about 2.2 million versions between mid-August and October 23. | Nothing has been disposed of since 2019, so this is untested. | Scenario 4. Too late for December 31 and over the limit. Test a small library first. |
| 9 | Pilothouse's 2025 report meets M-06 despite one exception. | The opinion is unqualified and the report covers the service for twelve months. | If the committee disagrees, no offer passes. |
| 10 | Plan and references for Pilothouse are averaged over the four members at its demonstration. | RFP 7.3 read as written. | None. The total is the same with S. Johnston's paper scores in. |
| 11 | One-time prices and node charges do not rise with the annual increase. | The rate cards apply the increase to yearly rates. | About \$72 on two nodes. |
| 12 | Features marked F but not tried in our trial are accepted as stated. | Offers are final and no questions may be asked. | They go into the acceptance test before final payment. |
| 13 | 24-hour support, text recognition and extra training stay out of the comparison. | RFP 6.4: options not needed for section 4 stay out. | Pilothouse includes 24-hour boat support and dockside training. Corvane charges \$14,500 a year for 24-hour support. |

**Sheet: Panel data**

| Panel scores (file 05) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| As entered by the panel. The last column is added here. |   |   |   |   |   |   |
| Panel member | Vendor | Function and fit (45) | Implementation plan (20) | References and standing (10) | Comment | At that offeror's demonstration? |
| D. Sorensen | Corvane | 37 | 15 | 8 | Best forms builder. Clean screens. | Y |
| S. Johnston | Corvane | 36 | 15 | 8 | Training material is excellent. | Y |
| H. Perry | Corvane | 35 | 16 | 8 | Solid loader, good admin console. | Y |
| S. Ramirez | Corvane | 38 | 15 | 9 | Production sets and redaction would save my team days. | Y |
| L. Andrews | Corvane | 35 | 14 | 8 | No one else on the water uses it. | Y |
| D. Sorensen | Halden | 34 | 14 | 7 | Fine. Small buttons. | Y |
| S. Johnston | Halden | 35 | 13 | 8 | Webinar training won't reach deckhands. | Y |
| H. Perry | Halden | 36 | 15 | 8 | Good tools, odd licensing. | Y |
| S. Ramirez | Halden | 36 | 14 | 7 | Search is good. | Y |
| L. Andrews | Halden | 34 | 14 | 7 | Feels like an office product. | Y |
| D. Sorensen | Pilothouse | 38 | 16 | 9 | Built by people who have stood a watch. | Y |
| S. Johnston | Pilothouse |   | 15 | 8 | Out for the crewing audit May 14. Scored plan and references from the papers. | N |
| H. Perry | Pilothouse | 32 | 13 | 8 | Slow loader, thin documentation. | Y |
| S. Ramirez | Pilothouse | 31 | 14 | 8 | No production sets. I would have to number outside. | Y |
| L. Andrews | Pilothouse | 37 | 15 | 9 | Acknowledgments by boat is what the auditor asked for. | Y |

**Sheet: Inventory data**

| DocHarbor inventory, report RPT-118, June 30, 2026 (file 09) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to K are the report as received. Columns L to R are worked here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Library | Filed under | Record year | Documents (current) | Stored versions (all) | System renditions | Native GB | Rendition GB | Image-only pages | Hold flag | Year as a number | Hold in force now | Retention ends Dec 31 of | Past retention? | Moves to new system? (1 = yes) |
| 1 | L01 | Safety &amp; Compliance | 2010 | 253 | 3166 | 6509 | 1 | 0.3 | 0 | N | 2010 |   | 2015 | Yes | 0 |
| 2 | L01 | Safety &amp; Compliance | 2011 | 196 | 2322 | 4812 | 0.7 | 0.2 | 0 | N | 2011 |   | 2016 | Yes | 0 |
| 3 | L01 | Safety &amp; Compliance | 2012 | 267 | 3048 | 6316 | 1.2 | 0.4 | 0 | N | 2012 |   | 2017 | Yes | 0 |
| 4 | L01 | Safety &amp; Compliance | 2013 | 223 | 2367 | 4918 | 0.9 | 0.3 | 0 | N | 2013 |   | 2018 | Yes | 0 |
| 5 | L01 | Safety &amp; Compliance | 2014 | 262 | 3126 | 5704 | 0.9 | 0.3 | 0 | N | 2014 |   | 2019 | Yes | 0 |
| 6 | L01 | Safety &amp; Compliance | 2015 | 331 | 3905 | 7672 | 1 | 0.3 | 0 | N | 2015 |   | 2020 | Yes | 0 |
| 7 | L01 | Safety &amp; Compliance | 2016 | 361 | 3634 | 6942 | 1.2 | 0.5 | 0 | N | 2016 |   | 2021 | Yes | 0 |
| 8 | L01 | Safety &amp; Compliance | 2017 | 317 | 3395 | 6601 | 1 | 0.3 | 0 | N | 2017 |   | 2022 | Yes | 0 |
| 9 | L01 | Safety &amp; Compliance | 2018 | 358 | 4007 | 8380 | 1.1 | 0.3 | 0 | N | 2018 |   | 2023 | Yes | 0 |
| 10 | L01 | Safety &amp; Compliance | 2019 | 405 | 4330 | 7921 | 1.4 | 0.5 | 0 | N | 2019 |   | 2024 | Yes | 0 |
| 11 | L01 | Safety &amp; Compliance | 2020 | 269 | 2657 | 4794 | 0.9 | 0.2 | 0 | N | 2020 |   | 2025 | Yes | 0 |
| 12 | L01 | Safety &amp; Compliance | 2021 | 354 | 4143 | 7671 | 1.5 | 0.4 | 0 | N | 2021 |   | 2026 | No | 1 |
| 13 | L01 | Safety &amp; Compliance | 2022 | 431 | 4332 | 9072 | 1.2 | 0.4 | 0 | N | 2022 |   | 2027 | No | 1 |
| 14 | L01 | Safety &amp; Compliance | 2023 | 430 | 5149 | 10020 | 1.7 | 0.4 | 0 | N | 2023 |   | 2028 | No | 1 |
| 15 | L01 | Safety &amp; Compliance | 2024 | 485 | 5261 | 10573 | 1.4 | 0.4 | 0 | N | 2024 |   | 2029 | No | 1 |
| 16 | L01 | Safety &amp; Compliance | 2025 | 338 | 3367 | 6346 | 1 | 0.4 | 0 | N | 2025 |   | 2030 | No | 1 |
| 17 | L01 | Safety &amp; Compliance | 2026 | 151 | 1796 | 3750 | 0.7 | 0.2 | 0 | N | 2026 |   | 2031 | No | 1 |
| 18 | L01 | Safety &amp; Compliance | OPEN | 1840 | 27420 | 52098 | 8.5 | 2.6 | 0 | N | 0 |   | 9999 | No | 1 |
| 19 | L02 | M/V Algiers Bend | 2010 | 1412 | 3511 | 6786 | 0.4 | 0.1 | 0 | N | 2010 |   | 2013 | Yes | 0 |
| 20 | L02 | M/V Algiers Bend | 2011 | 1436 | 2965 | 5935 | 0.2 | 0.1 | 0 | N | 2011 |   | 2014 | Yes | 0 |
| 21 | L02 | M/V Algiers Bend | 2012 | 1587 | 3609 | 7574 | 0.3 | 0.1 | 0 | N | 2012 |   | 2015 | Yes | 0 |
| 22 | L02 | M/V Algiers Bend | 2013 | 1499 | 3183 | 6080 | 0.4 | 0.1 | 0 | N | 2013 |   | 2016 | Yes | 0 |
| 23 | L02 | M/V Algiers Bend | 2014 | 1425 | 2898 | 5717 | 0.3 | 0.1 | 0 | N | 2014 |   | 2017 | Yes | 0 |
| 24 | L02 | M/V Algiers Bend | 2015 | 2005 | 4511 | 8802 | 0.5 | 0.2 | 0 | N | 2015 |   | 2018 | Yes | 0 |
| 25 | L02 | M/V Algiers Bend | 2016 | 2328 | 4771 | 9435 | 0.4 | 0.1 | 0 | N | 2016 |   | 2019 | Yes | 0 |
| 26 | L02 | M/V Algiers Bend | 2017 | 2540 | 5461 | 11201 | 0.5 | 0.1 | 0 | N | 2017 |   | 2020 | Yes | 0 |
| 27 | L02 | M/V Algiers Bend | 2018 | 2345 | 5906 | 10730 | 0.6 | 0.2 | 0 | N | 2018 |   | 2021 | Yes | 0 |
| 28 | L02 | M/V Algiers Bend | 2019 | 1782 | 3810 | 7832 | 0.3 | 0.1 | 0 | N | 2019 |   | 2022 | Yes | 0 |
| 29 | L02 | M/V Algiers Bend | 2020 | 2108 | 5243 | 9600 | 0.5 | 0.1 | 0 | N | 2020 |   | 2023 | Yes | 0 |
| 30 | L02 | M/V Algiers Bend | 2021 | 1752 | 3749 | 6778 | 0.3 | 0.1 | 0 | N | 2021 |   | 2024 | Yes | 0 |
| 31 | L02 | M/V Algiers Bend | 2022 | 2067 | 5304 | 10362 | 0.6 | 0.2 | 0 | N | 2022 |   | 2025 | Yes | 0 |
| 32 | L02 | M/V Algiers Bend | 2023 | 2645 | 5726 | 11355 | 0.5 | 0.1 | 0 | N | 2023 |   | 2026 | No | 1 |
| 33 | L02 | M/V Algiers Bend | 2024 | 2420 | 5014 | 10183 | 0.5 | 0.1 | 0 | N | 2024 |   | 2027 | No | 1 |
| 34 | L02 | M/V Algiers Bend | 2025 | 2474 | 6234 | 11895 | 0.6 | 0.2 | 0 | N | 2025 |   | 2028 | No | 1 |
| 35 | L02 | M/V Algiers Bend | 2026 | 1102 | 2785 | 5734 | 0.3 | 0.1 | 0 | N | 2026 |   | 2029 | No | 1 |
| 36 | L02 | M/V Bayou Barataria | 2010 | 1321 | 2921 | 5999 | 0.3 | 0.1 | 0 | N | 2010 |   | 2013 | Yes | 0 |
| 37 | L02 | M/V Bayou Barataria | 2011 | 1381 | 3207 | 6373 | 0.4 | 0.1 | 0 | N | 2011 |   | 2014 | Yes | 0 |
| 38 | L02 | M/V Bayou Barataria | 2012 | 1822 | 4492 | 8649 | 0.5 | 0.2 | 0 | N | 2012 |   | 2015 | Yes | 0 |
| 39 | L02 | M/V Bayou Barataria | 2013 | 1933 | 4768 | 9023 | 0.5 | 0.2 | 0 | N | 2013 |   | 2016 | Yes | 0 |
| 40 | L02 | M/V Bayou Barataria | 2014 | 1743 | 3923 | 7991 | 0.3 | 0.1 | 0 | N | 2014 |   | 2017 | Yes | 0 |
| 41 | L02 | M/V Bayou Barataria | 2015 | 1508 | 3940 | 7563 | 0.4 | 0.1 | 0 | N | 2015 |   | 2018 | Yes | 0 |
| 42 | L02 | M/V Bayou Barataria | 2016 | 1601 | 3716 | 7718 | 0.4 | 0.2 | 0 | N | 2016 |   | 2019 | Yes | 0 |
| 43 | L02 | M/V Bayou Barataria | 2017 | 2135 | 5103 | 9302 | 0.5 | 0.2 | 0 | N | 2017 |   | 2020 | Yes | 0 |
| 44 | L02 | M/V Bayou Barataria | 2018 | 1594 | 3988 | 7826 | 0.4 | 0.1 | 0 | N | 2018 |   | 2021 | Yes | 0 |
| 45 | L02 | M/V Bayou Barataria | 2019 | 2444 | 5657 | 10397 | 0.6 | 0.2 | 0 | N | 2019 |   | 2022 | Yes | 0 |
| 46 | L02 | M/V Bayou Barataria | 2020 | 2174 | 5550 | 10317 | 0.6 | 0.1 | 0 | N | 2020 |   | 2023 | Yes | 0 |
| 47 | L02 | M/V Bayou Barataria | 2021 | 2034 | 4743 | 8961 | 0.6 | 0.1 | 0 | N | 2021 |   | 2024 | Yes | 0 |
| 48 | L02 | M/V Bayou Barataria | 2022 | 1649 | 3771 | 7170 | 0.4 | 0.1 | 0 | N | 2022 |   | 2025 | Yes | 0 |
| 49 | L02 | M/V Bayou Barataria | 2023 | 2762 | 6598 | 13479 | 0.7 | 0.3 | 0 | N | 2023 |   | 2026 | No | 1 |
| 50 | L02 | M/V Bayou Barataria | 2024 | 2276 | 5853 | 10786 | 0.5 | 0.1 | 0 | N | 2024 |   | 2027 | No | 1 |
| 51 | L02 | M/V Bayou Barataria | 2025 | 2129 | 4416 | 8480 | 0.5 | 0.2 | 0 | N | 2025 |   | 2028 | No | 1 |
| 52 | L02 | M/V Bayou Barataria | 2026 | 1198 | 2648 | 5548 | 0.2 | 0.1 | 0 | N | 2026 |   | 2029 | No | 1 |
| 53 | L02 | M/V Belle Chasse | 2010 | 1432 | 3739 | 7376 | 0.4 | 0.1 | 0 | N | 2010 |   | 2013 | Yes | 0 |
| 54 | L02 | M/V Belle Chasse | 2011 | 2284 | 5401 | 11231 | 0.4 | 0.1 | 0 | N | 2011 |   | 2014 | Yes | 0 |
| 55 | L02 | M/V Belle Chasse | 2012 | 2373 | 4911 | 9561 | 0.6 | 0.2 | 0 | N | 2012 |   | 2015 | Yes | 0 |
| 56 | L02 | M/V Belle Chasse | 2013 | 2290 | 5606 | 10656 | 0.5 | 0.1 | 0 | N | 2013 |   | 2016 | Yes | 0 |
| 57 | L02 | M/V Belle Chasse | 2014 | 1717 | 4289 | 7831 | 0.4 | 0.1 | 0 | N | 2014 |   | 2017 | Yes | 0 |

… (1,746 more rows and more columns in the original file)

… (4 more sheets in the original file: People data, Outage data, Session data, Gateway calendar)

## RFP\_26-03\_Recommendation\_Memo.docx

[Open the file](output/RFP_26-03_Recommendation_Memo.docx) · Word document, 44 KB

**Memorandum**

**To** DMS selection committee: John Rios, Helen Owens, Dylan Sorensen, Samuel Ramirez, Soo-ah Johnston, Hassan Perry, Leticia Andrews, Lorraine Reyes

**From** Records & Document Systems, for Lorraine Reyes (WO-26-0388)

**Date** July 20, 2026, for the meeting on July 23

**Subject** RFP 26-03: who should replace DocHarbor

#### Recommendation

**Negotiate with Pilothouse.** It is the only offer that meets all ten mandatory requirements. On our own numbers it is also the cheapest over five years, at **\$795,341**. That is \$54,659 inside the \$850,000 John can sign for. Its standard contract terms are poor, and we should not sign without the first five changes listed below.

We ask the committee to decide four things on July 23:

1.  Open negotiations with Pilothouse, with items 1 to 5 of the contract list as conditions of signing.

2.  Approve notice to Gulf South that we will not renew DocHarbor, to go once the contract is signed. **It must reach them by September 2.** If it does not, we owe \$139,800 for 2027 and go over John's limit.

3.  Name Lorraine as approver for destroying records that are past retention and not on hold, with Helen clearing each list first. The dates and the budget both depend on this.

4.  Meet again on August 17 if items 1 to 5 are not agreed by August 14. No other offer passes, so the fallback is to pay Gulf South \$139,800 for another year and reopen the choice.

|                                     | **Corvane**          | **Halden**                                                        | **Pilothouse**   |
|-------------------------------------|----------------------|-------------------------------------------------------------------|------------------|
| Price on the offer form             | \$540,300            | \$478,500                                                         | \$665,000        |
| **Five-year cost on our numbers**   | **\$910,784**        | **\$811,947**                                                     | **\$795,341**    |
| Against John's \$850,000            | \$60,784 over        | \$38,053 under                                                    | \$54,659 under   |
| **Mandatory requirements failed**   | **Live date (M‑07)** | **Offline time (M‑02), security report (M‑06), live date (M‑07)** | **None**         |
| Boats live (deadline December 31)   | January 17, 2027     | January 20, 2027                                                  | December 8, 2026 |
| Score under the RFP                 | Not scored           | Not scored                                                        | 82.5             |
| Score if all three were let through | 81.2                 | 80.9                                                              | 82.5             |

#### Why Pilothouse, and why not the other two

**Pilothouse.** Each crew member signs with a badge and PIN. The boat keeps working with no signal for as long as it has to. The daily-use libraries can be loaded first, so the boats are live before DocHarbor freezes on December 31. One fault was correctable. Its free export gives only current versions with no audit trail, so we added Open Export from its rate card at \$5,400 a year.

**Halden is not the lowest, and it does not meet the requirements.** John asked for this in plain words:

- **Its tablets lock after 72 hours without a signal.** M/V Pointe a la Hache was out for 84 hours from January 29 to February 2, and M/V Twelve Mile for 77 hours from November 28 to December 1. The outage log splits each at the month end, which hides them. The longer period is in a release Halden calls a target and "not a commitment". The RFP does not let us count unreleased software.

- **It has no report showing its security controls worked over time.** Its report covers one day. The longer report belongs to its data center, not to the product.

- **It priced 50 licenses and we need 80, then 90.** Every tablet holds a license around the clock, so 36 are gone before the office signs in. Its price also leaves out the retention and holds module.

- It moves everything over on one day. At its trial speed, that day is January 20, too late for the boats.

**Corvane** scored highest with the panel on function (36.2, against 34.5 for Pilothouse), and the claims tools are better. It misses on two counts:

- **Date.** It also has one cutover day, after everything is loaded and checked. Gulf South releases at most 6,000 versions an hour, 60 hours a week, so that day is January 17. Even if Corvane loaded at the full 6,000 throughout, it would be January 10. By then DocHarbor is read-only and the boats have nowhere to log.

- **Money.** It priced one shared login per boat, which is what our auditor wrote up. With a credential for each of our 210 crew, it is over John's limit and must go to the owners on October 14, six weeks after the contract should start. Even if Corvane agreed to load the boats' libraries first, the cost would not change.

**What we give up with Pilothouse.** It has no numbered production sets, Word compare or Microsoft 365 co-authoring, and its office screens are plainer. Backups run every four hours; we asked for one. It is a 41-person company, bought by Norvane Maritime Group in May, and one customer says support has slowed since. It loads most slowly, so the last libraries move in February. If all three had passed, the scores would be within two points. The failures and the money decide this, not the points.

**Why this differs from the July 8 draft.** The draft used form prices and the offerors' own answers on the mandatory items. It also divided Pilothouse's four function scores by five, because Soo-ah was away that day. That cost Pilothouse 6.9 points.

#### Five-year cost and John's limit

| **Before sales tax**                            | **Corvane**   | **Halden**    | **Pilothouse** |
|-------------------------------------------------|---------------|---------------|----------------|
| Yearly charges, with annual increases           | \$633,520     | \$606,419     | \$630,933      |
| Implementation and training                     | \$180,000     | \$124,000     | \$93,000       |
| Migration, 2.09 million stored versions         | \$87,864      | \$72,128      | \$50,208       |
| Boat equipment for the two newbuilds            | \$0           | \$0           | \$2,400        |
| DocHarbor after December 31, at \$9,400 a month | \$9,400       | \$9,400       | \$18,800       |
| **Five-year cost**                              | **\$910,784** | **\$811,947** | **\$795,341**  |

We used 92 office and yard staff and 210 crew, agency hands included. Two newbuilds with 22 more crew join in September 2027. Offerors charge by stored version, meaning every saved copy of a document. DocHarbor holds 4.3 million. About 2.2 million are past retention and not on hold, so 2.09 million move. The offerors priced 1.35 million or a flat 1.5 million.

What could use the \$54,659 left:

- **A third month of DocHarbor.** The price assumes it ends February 28. Records filed since June 30 will probably push the finish into early March. With their migration charge that makes the total \$808,269. Even all six months Gulf South must offer would bring it to \$832,941.

- **Not clearing out old records first.** The cost rises to \$876,725, over the limit, and the boats go live January 10, too late. One Pilothouse customer finished seven weeks late for this reason.

- **Samuel's old scans.** Making every old scan searchable costs \$66,519 with Pilothouse and takes the total to \$861,860. The whole Claims library costs **\$3,162** and fits. We suggest adding that; it is not in the figures above. New scans are included. Corvane's "no extra charge" comes inside an offer that costs \$115,000 more.

#### What must be agreed before anyone signs

Most important first. **Do not sign without 1 to 5.** Paul leads, with Helen on the wording.

|                       | **What the offer says**                                                                            | **What we need**                                                                                                                                                                                                        |
|-----------------------|----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Staying power     | Pilothouse may assign the contract, or withdraw a product or module, on 90 days' notice.           | No withdrawal of anything we buy for five years. Assignment only with our consent. If either fails: unused fees back, a full export, and service until we have moved.                                                   |
| 2\. Our data          | Current versions only, within 30 days after the term. Everything is deleted on day 31.             | Open Export for the whole term and at exit: every version, index data and audit trail. Nothing deleted until 90 days after the term and our written release. A test export of our own records before the boats go live. |
| 3\. Dates and payment | One cutover on December 18. 70% at signing, 30% when loading starts.                               | The load order and dates in the plan below. Implementation paid in quarters: training copy ready, boats live, claims group live, final acceptance. Pilothouse pays Gulf South for any month past February it causes.    |
| 4\. Liability         | Three months' fees, about \$28,000, even for losing our data.                                      | Twelve months' fees, and three times that for data loss. Corvane offered this.                                                                                                                                          |
| 5\. Security          | Incident notice "within a reasonable time". Its report found 3 of 25 leavers kept access too long. | Notice within 72 hours, as Gulf South gives now. Proof the access fault is fixed, a letter covering January 2026 to signing, and a new report every year.                                                               |
| 6\. Acceptance test   | Nothing stated. Our trial ran 24 hours offline and did not include Open Export.                    | Four days offline on one boat. Original dates and DocHarbor history intact. Held records survive a disposal run. A disposal certificate. Office sign-in through Entra.                                                  |
| 7\. Prices            | 3% a year for five years, then "rates then in force".                                              | Rate card fixed for added boats and users. A cap on increases at renewal.                                                                                                                                               |
| 8\. Support           | 24-hour boat support, no response times.                                                           | Response times in writing, with credits. Hourly backups if they can be had.                                                                                                                                             |

#### Plan from decision to switch-off

| **Date**                              | **What happens**                                                                                                                                                                                                                                                                                                         | **Who**                                       |
|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| Thu July 23                           | Committee decides.                                                                                                                                                                                                                                                                                                       | Committee                                     |
| By Fri July 31                        | Update the hold flags in DocHarbor to Helen's July 9 list; they date from 2024. **Nothing is destroyed until this is done.** 88,787 versions on hold and past retention are not flagged.                                                                                                                                 | Leticia, Helen                                |
| Fri August 14                         | Contract items 1 to 5 agreed, or the committee meets August 17.                                                                                                                                                                                                                                                          | Paul, Helen                                   |
| August 17 to October 23               | Destroy records past retention, with certificates. Try one small library first. Boat and crewing libraries done by October 9, the rest by October 23.                                                                                                                                                                    | Lorraine approves, Helen clears, Leticia runs |
| Thu August 20                         | Contract signed, after Paul's four weeks.                                                                                                                                                                                                                                                                                | John, Paul                                    |
| Fri August 21                         | Notice of non-renewal goes to Gulf South's Contracts Office by courier; email does not count. It must also ask for up to six months of read-only service, which we cannot request later. **Last day for receipt: Wed September 2.** If we have not signed by August 27, the committee decides whether to send it anyway. | Helen, Lorraine                               |
| Tue September 1                       | Contract starts. Set-up runs to October 26, with equipment fitted on all 18 boats at crew changes.                                                                                                                                                                                                                       | Hassan, Pilothouse                            |
| Fri October 9                         | Training copy with our forms, and crew badges, ready.                                                                                                                                                                                                                                                                    | Pilothouse, Hassan                            |
| Wednesdays, October 14 to November 18 | One hour at the dock for each person going aboard, about 35 a week. Six Wednesdays reach everyone once. October 14 is the latest start that avoids Thanksgiving week.                                                                                                                                                    | Soo-ah, Dylan, Pilothouse                     |
| October 27 to December 5              | Load procedures, vessel logs and crew files (done November 14), then three weeks of checks. Nothing asked of the boats Thanksgiving week.                                                                                                                                                                                | Hassan, Leticia, Soo-ah                       |
| November 30 to December 18            | Office training. From January 1 DocHarbor is read-only, so all new filing goes into Pilothouse.                                                                                                                                                                                                                          | Soo-ah, Hassan                                |
| **Tue December 8**                    | **Boats and crewing go live.** Refresher help at the dock December 9 and 16. Nothing asked of Operations from December 21.                                                                                                                                                                                               | Dylan, Soo-ah, Hassan                         |
| Tue January 5, 2027                   | Claims, cargo and barge inspection libraries go live (loaded by December 10), with the new legal hold checked.                                                                                                                                                                                                           | Samuel, Helen, Leticia                        |
| Fri February 12                       | Last load finished (February 4). If checks are clean, give Gulf South notice to end February 28; it needs 15 days. If not, pay \$9,400 for March.                                                                                                                                                                        | Lorraine, Hassan, John                        |
| Thu February 25                       | Remaining six libraries go live. Final acceptance.                                                                                                                                                                                                                                                                       | Hassan, Leticia                               |
| **Sun February 28**                   | **DocHarbor is switched off.** March 31 if the March month is needed. Gulf South deletes our content 30 days later; get its certificate.                                                                                                                                                                                 | Hassan, Leticia                               |

#### What we assumed

- Loading runs at each product's full-day trial speed, not its first hour, and never above the Gulf South limit.

- DocHarbor can destroy 2.2 million versions in ten weeks. Nothing has been disposed of since 2019, so this is untested.

- An outage that crosses a month end is one outage. M/V Harvey Canal's 17 days in the Houma shipyard, crew off, do not count.

- People on leave still need an account. Three agency hands we have since hired are counted once.

- Records with no usable date are kept and moved, since some may be on hold.

- Pilothouse's security report passes M-06 despite its one exception, because the auditor's opinion was unqualified. If the committee disagrees, no offer passes.

- Features we did not try, including Entra sign-in and disposal certificates, work as the offers say. The acceptance test checks them.

The evaluation workbook has the full working and a longer list of assumptions. Its Inputs sheet lets John change any number.
