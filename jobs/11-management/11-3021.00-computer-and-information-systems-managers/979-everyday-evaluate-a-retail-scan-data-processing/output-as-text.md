# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-26-041\_Retail\_Scan\_Data\_Evaluation.docx

[Open the file](output/IT-26-041_Retail_Scan_Data_Evaluation.docx) · Word document, 125 KB

For the IT steering committee, May 28, 2026. Prepared by Rachel Herrera, May 26, 2026. Requested by David Vandenberg, Director of Retail Programs.

#### 1. Recommendation and rating

| **Rating: Proceed with conditions.** We should do this project. Run it on the data warehouse server (DWPRD) instead of the ERP server (ERPPRD), and bring stores on in three releases starting the week of November 9. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **Is it worth the money?**   | Yes. It costs \$97,165 to build, pays back in 15.5 months and is ahead by \$128,843 after 36 months.                                |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| **When would it be live?**   | 144 stores the week of November 9, 74 more on January 4, and the last 24 by January 15. All of them can make the 2027 program year. |
| **What does it take?**       | 1,142 hours from our own team, including 20% contingency. That is every hour Folake Carlson has open from June through December.    |
| **Can we do it as written?** | No. September 1 on ERPPRD fails on time, disk space and people.                                                                     |

##### Why the original version doesn't work

- **The night is too short.** The load takes 88 minutes on ERPPRD. It would finish 12 minutes past the 3:45 limit on a regular night and 109 minutes past on month-end.

- **The disk is too small.** ERPPRD would end up 54 GB over our storage ceiling, and that volume can't be expanded in place.

- **The hours aren't there.** By August 31 Folake has 104 open hours. The full build needs 521 of hers.

##### Conditions

1.  Load and store scan data on DWPRD, after the nightly warehouse refresh.

2.  Plan for the 242 stores that can send a file and want in, not all 412.

3.  Go live in three releases by register system, with nothing new between November 20 and January 3.

4.  Never store loyalty IDs or cashier names. Most loyalty IDs are shoppers' phone numbers.

5.  Give Folake no other new project until the last release is live in mid-January.

6.  Keep ScanBridge as the backup. We check progress on July 28. July 30 is the last day we could sign and still get every store on before the freeze.

##### What this means for David

The idea is sound and the date that matters, November 13, still works. Retail Programs can start signing stores now and tell the September 10 sales meeting that the first stores go live in November. Please hold off on promising anything to stores on Tidewell RPOS 6 or plain cash registers, because those can't send us a file today.

#### 2. What is being asked for

David asked IT to collect a daily sales file from each convenience store, match the items to our item master, send weekly files to three manufacturers, and email each owner a one-page report by 6:30 a.m. He asked for all 412 stores, on ERPPRD, live September 1.

| **In scope**                                                           | **Out of scope**                                                          |
|------------------------------------------------------------------------|---------------------------------------------------------------------------|
| Daily files from Tidewell RPOS 8, CornerPro, PumpLine and Kestrel      | Tidewell RPOS 6 (61 stores), cash registers (29) and unknown systems (12) |
| Weekly files for Carolina Leaf, Midland Snack and Great Lakes Beverage | Other manufacturers                                                       |
| One-page owner report by email, and 37 months of history               | An owner website or loyalty reporting                                     |
| Rejects, duplicates, late files and 14-day corrections                 | Paying for register upgrades                                              |

Another 58 stores said yes but can't send a file, and 45 of those are on RPOS 6. If any upgrade to RPOS 8, we can add them without new code. They make a good second wave.

#### 3. Volume and sizing

**We size for 423,570 item lines on a peak day.** The proposal used about 235,000 a night, which is tickets. Each item rung up is its own row, and a ticket averages 2.1 items. That makes 495,441 lines across all 412 stores. Counting only the 242 stores that can send and want in gives 325,823 on an average day. Fridays run 1.3 times average.

| **Register system** | **Signed** | **Interested** | **Stores we size for** | **Average lines a day** | **Peak lines a day** | **Stores counted for money** |
|---------------------|------------|----------------|------------------------|-------------------------|----------------------|------------------------------|
| Tidewell RPOS 8     | 70         | 17             | 87                     | 123,798                 | 160,937              | 78.5                         |
| CornerPro           | 37         | 20             | 57                     | 72,918                  | 94,793               | 47                           |
| PumpLine            | 42         | 32             | 74                     | 100,805                 | 131,047              | 58                           |
| Kestrel             | 5          | 19             | 24                     | 28,303                  | 36,793               | 14.5                         |
| **Total**           | **154**    | **88**         | **242**                | **325,823**             | **423,570**          | **198**                      |

For money, signed stores count in full and interested stores count at half. Sales reps estimated the volume for 42 of the 242 stores, about 17% of the lines.

#### 4. Technical feasibility

**DWPRD can do it and ERPPRD can't.** We took the latest clean finish for each kind of night in the last six weeks and added the peak-day load. We left out April 15, when the EDI job failed and was rerun.

| **Kind of night** | **ERPPRD today** | **With load (88 min)** | **Limit 3:45**  | **DWPRD today** | **With load (43 min)** | **Limit 6:15**    |
|-------------------|------------------|------------------------|-----------------|-----------------|------------------------|-------------------|
| Regular           | 2:29             | 3:57                   | Over by 12 min  | 3:20            | 4:03                   | OK, 132 min spare |
| Saturday          | 3:18             | 4:45                   | Over by 60 min  | 4:16            | 4:59                   | OK, 76 min spare  |
| Month-end         | 4:06             | 5:34                   | Over by 109 min | 5:19            | 6:02                   | OK, 13 min spare  |

Month-end on DWPRD is the tight spot. The log has only two month-ends, and one that lands on a Saturday would run later. The first after go-live is July 31, 2027, and we estimate it would finish near 6:58. DWPRD sits idle while the ERP batch runs, so on month-end nights the scan load can go first and finish by about 3:20. Anthony Tucker will test that before we go live.

| **Storage 36 months after go-live**  | **ERPPRD, live Sept 1** | **DWPRD, live Nov 9** |
|--------------------------------------|-------------------------|-----------------------|
| Used by then, at last year's growth  | 2,300 GB                | 5,663 GB              |
| 37 months of scan data               | 154 GB                  | 154 GB                |
| Share of the volume used (limit 80%) | Over, 81.8%             | OK, 72.7%             |

A smaller start on ERPPRD does not fix it. Release 1 alone would finish at 4:12 on a Saturday, 27 minutes past the limit.

The rest fits too. DWPRD already gets the item and customer masters every night, and our mail service covers the reports. We need one new tool, an SFTP gateway at \$4,200 a year.

#### 5. Requirements

Each one is written so Laura Ortiz can test it. "IT" in the last column means we set the number and the owner can change it.

| **No.** | **The system has to**                                                                                                                                                    | **Level** | **From**              |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|-----------------------|
| S-01    | Accept a daily file by SFTP from each of the four register systems. Line count and dollar total match the store's own daily totals.                                      | Must      | Proposal, survey      |
| S-02    | Store each item line once, by store, date, ticket and line number. Loading the same file twice adds no rows.                                                             | Must      | Proposal, load test   |
| S-03    | Post a file holding two days to the right dates. List any store that sent nothing by 7:00 a.m.                                                                           | Must      | Load test             |
| S-04    | Turn 11, 12 and 14-digit UPCs into one standard form. At least 98% of lines for items we carry match, and the rest go on an exceptions list.                             | Must      | Load test; IT         |
| S-05    | Flag voids and refunds, and keep fuel lines out of PumpLine item sales.                                                                                                  | Must      | Proposal, rough hours |
| S-06    | Write no loyalty ID, cashier, tender or register field to any table, log or backup. Delete each raw file within 24 hours of a clean load.                                | Must      | Guide; IT             |
| S-07    | Load 423,570 lines on a month-end night with the DWPRD queue finished by 6:15 a.m.                                                                                       | Must      | Guide                 |
| S-08    | Email each owner a one-page report by 6:30 a.m. for files received by 2:30. It shows sales by category, top 25 items, wrong-price promotions and items bought elsewhere. | Must      | Proposal; IT          |
| S-09    | Send each manufacturer's Sunday-to-Saturday file in its own layout by Wednesday noon. Its test file passes before go-live.                                               | Must      | Proposal              |
| S-10    | Resend a corrected weekly file up to 14 days after the due date.                                                                                                         | Must      | Proposal              |
| S-11    | Keep 37 months of item lines. Any week in that time can be rebuilt for an audit.                                                                                         | Must      | Proposal              |
| S-12    | Include only stores with a signed letter. Each owner's report shows only that store.                                                                                     | Must      | Survey; IT            |
| S-13    | Alert on-call within 15 minutes of a failed load. A failed scan load never delays the 7:00 a.m. dashboards.                                                              | Must      | Guide; IT             |
| S-14    | Add an upgraded RPOS 8 store with setup only and no new code.                                                                                                            | Should    | Survey                |
| S-15    | Show David which stores' files each manufacturer accepted, every week.                                                                                                   | Should    | Proposal; IT          |

#### 6. People and schedule

**Folake's time sets the schedule.** She writes every file reader and every manufacturer file, and the ERP 9.2 upgrade has first claim on her summer. Splitting the work by register system gets the two easiest formats, and 60% of the stores, live before the freeze.

(picture: Timeline June 2026 to March 2027: release 1 live the week of November 9, release 2 on January 4, release 3 on January 15, with the change freeze from November 20 to January 3.)

| **Hours, with contingency** | **Release 1** | **Release 2** | **Release 3** | **Total** | **Open by Oct 31** | **Open by Dec 31** |
|-----------------------------|---------------|---------------|---------------|-----------|--------------------|--------------------|
| Folake Carlson, integration | 350           | 123           | 48            | 521       | 360                | 528                |
| Anthony Tucker, DBA         | 89            | 0             | 0             | 89        | 104                | 160                |
| Andrea Marquez, BI          | 98            | 0             | 0             | 98        | 136                | 192                |
| Laura Ortiz, BA / QA        | 300           | 98            | 36            | 434       | 328                | 456                |

From release 1 on, support takes 20 hours a month from Folake and 14 from Laura, and we took that out before booking releases 2 and 3. Folake has about 10 hours to spare at the end of October and 6 by January 15. The 20% contingency is already in the build hours.

At the July 28 check, the file landing setup should be finished. If it is not, and the ERP upgrade is slipping too, we recommend switching to ScanBridge that week.

January is tight for Kestrel. Files run Sunday to Saturday, so a store live by January 15 sends its first full week on January 27, two days before the cutoff. That is one try. PumpLine comes first because 42 of its stores have signed, against 5 for Kestrel.

#### 7. Cost and benefit

| **Over 36 months from go-live** | **Amount**      | **How we got there**                                                            |
|---------------------------------|-----------------|---------------------------------------------------------------------------------|
| Income                          | \$342,144       | 198 stores at \$48 a month: \$33 from the manufacturers and \$15 from the owner |
| Team time to run it             | \$103,536       | 34 hours a month                                                                |
| SFTP gateway license            | \$12,600        | \$4,200 a year                                                                  |
| Build, one time                 | \$97,165        | 1,142 hours at our house rates                                                  |
| **Net after 36 months**         | **\$128,843**   | \$6,278 left over each month, less the build                                    |
| **Payback**                     | **15.5 months** | Our hurdle is 24                                                                |

The proposal showed \$237,312 a year because it counted all 412 stores. Counted our way it is \$114,048 a year, less \$38,712 to run it. The \$45,000 placeholder for IT work becomes \$97,165.

**It holds up if sign-ups stall.** The 154 stores already signed are enough on their own, with payback in 23.3 months. At the 198 stores we count on, the build could run 55% over and still pay back in 24. Bringing stores on in releases costs about \$6,700 of early income, which makes it \$122,184 and 16.5 months.

#### 8. Options compared

|                                | **As proposed**       | **In house, DWPRD, three releases** | **ScanBridge hosted**               | **In house, RPOS 8 and CornerPro only** |
|--------------------------------|-----------------------|-------------------------------------|-------------------------------------|-----------------------------------------|
| Fits the night, disk and team? | No on all three       | Yes                                 | Yes                                 | Yes                                     |
| Live                           | Not by Sept 1         | Nov 9 to Jan 15                     | Sept 8 to Oct 20, if signed June 30 | Nov 9                                   |
| Our build hours                | 1,142                 | 1,142                               | 270                                 | 838                                     |
| One-time cost                  | \$97,165              | \$97,165                            | \$59,655                            | \$71,532                                |
| Left over each month           | \$6,278, on paper     | \$6,278                             | \$3,696                             | \$2,798                                 |
| Net after 36 months            | \$128,843, on paper   | \$128,843                           | \$73,401                            | \$29,196                                |
| Payback                        | 15.5 months, on paper | 15.5 months                         | 16.1 months                         | 25.6 months                             |
| Verdict                        | Can't run             | **Recommended**                     | Good backup                         | Misses the 24-month hurdle              |

**ScanBridge is a real choice, and it is faster.** It has every store on before the November 13 list closes and takes a quarter of our hours. We still recommend building, for three reasons:

- It nets about \$55,000 more over 36 months. Even if PumpLine and Kestrel both miss January 29, we would be at \$93,474 against their \$73,401. They only come out ahead if our build also runs more than about 20% over.

- It is safer if sign-ups stall. ScanBridge bills for at least 200 stores. With only today's signed stores, that option loses about \$2,600.

- It keeps the data with us. ScanBridge wants to license combined data, which needs General Counsel sign-off. They also delete history after 25 months, so we priced in their data feed to cover three-year audits.

Building in house is mostly staff time we already pay for. Over 36 months, \$12,600 goes to outside firms if we build and \$207,200 if we use ScanBridge. The trade is that Folake can take on nothing else new until mid-January.

Doing nothing costs nothing, but competitors already offer this and David reports we have lost accounts over it.

#### 9. Risks and open items

Dates are proposed. Each owner should confirm theirs at the meeting.

| **Risk or open item**                                                                                                                                        | **What we do about it**                                                                | **Who**          | **By** |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|------------------|--------|
| The test files on our test boxes hold shopper phone numbers and cashier names.                                                                               | Clear those fields now.                                                                | Anthony Tucker   | Jun 5  |
| The owner report needs our promotion prices and purchase history. We haven't confirmed DWPRD has both.                                                       | Check what the nightly refresh carries.                                                | Andrea Marquez   | Jun 19 |
| The ScanBridge quote expires June 30, before our progress check.                                                                                             | Ask Vikram Collins to hold the price through July 31.                                  | David Vandenberg | Jun 19 |
| The manufacturers may not like a store that is on the list in November but starts in January.                                                                | Get their answer in writing. Also confirm which items each file covers.                | David Vandenberg | Jun 26 |
| If we switch to ScanBridge, the data license has to be settled. They only take PumpLine version 5 and later, and the quote gives no date for adding Kestrel. | Get General Counsel's view, the versions at our 74 PumpLine stores and a Kestrel date. | Rachel Herrera   | Jul 17 |
| Folake is our only integration developer. A sick week or an ERP slip moves every date.                                                                       | Hold her time. Check progress July 28 and again after the ERP cutover, September 30.   | Glenda McDonald  | Jul 28 |
| Volume is a rep's estimate at 42 stores.                                                                                                                     | Get real counts. DWPRD has room for about 78 more average stores.                      | Laura Ortiz      | Aug 28 |
| Month-end leaves 13 minutes on DWPRD.                                                                                                                        | Test running the scan load first on those nights.                                      | Anthony Tucker   | Sep 30 |
| ERPPRD month-end already runs past 3:45 without this project. October 31 is a Saturday, and we estimate 4:52, after the 4:30 handheld sync.                  | Plan that night separately.                                                            | Anthony Tucker   | Sep 30 |
| Three chains hold 43 of the 88 interested stores: Sandhill Stop (19), Flint Hills Fuel (15) and Kolache Corner (9).                                          | Get signed letters. Flint Hills decides most of Kestrel.                               | David Vandenberg | Nov 6  |

## IT-26-041\_Retail\_Scan\_Data\_Workbook.xlsx

[Open the file](output/IT-26-041_Retail_Scan_Data_Workbook.xlsx) · Excel workbook, 134 KB

**Sheet: Summary**

| Retail scan data, IT-26-041: answers at a glance |   |   |   |   |
|---|---|---|---|---|
| Every number on this tab is a live link. Change the blue cells on the Inputs tab and watch this page move. |   |   |   |   |
| Question | Answer |   |   |   |
| Our rating | Proceed with conditions |   |   |   |
| Stores that can send a file and want in | 242 |   |   |   |
| Stores counted for money | 198 |   |   |   |
| Item lines on a peak day | 423570 |   |   |   |
| Build hours, with contingency | 1142.4 |   |   |   |
| Build cost | 97165.2 |   |   |   |
| Left over each month once live | 6278 |   |   |   |
| Payback, months from go-live | 15.4771 |   |   |   |
| Net after 36 months | 128843 |   |   |   |
| First stores live | 2026-11-09 |   |   |   |
| Last stores live | 2027-01-15 |   |   |   |
| Options side by side |   |   |   |   |
|   | As proposed: ERPPRD, Sept 1 | In house on DWPRD, three releases (recommended) | ScanBridge hosted | In house on DWPRD, release 1 formats only |
| Fits the overnight window? | No | Yes | Yes | Yes |
| Fits the storage? | No | Yes | Yes | Yes |
| Team has the hours? | No | Yes | Yes | Yes |
| One-time cost | 97165.2 | 97165.2 | 59655.2 | 71532 |
| Left over each month | 6278 | 6278 | 3696 | 2798 |
| Net after 36 months | 128843 | 128843 | 73400.8 | 29196 |
| Payback, months | 15.4771 | 15.4771 | 16.1405 | 25.5654 |
| Clears the money hurdle? | Yes | Yes | Yes | No |
| The as-proposed dollars are on paper only, because that option cannot run. |   |   |   |   |
| Batch finish on a peak night |   |   |   |   |
| Kind of night | ERPPRD, limit 3:45 | Result | DWPRD, limit 6:15 | Result |
| Regular | 03:57 | Over by 12 min | 04:03 | OK, 132 min to spare |
| Saturday | 04:45 | Over by 60 min | 04:59 | OK, 76 min to spare |
| Month-end | 05:34 | Over by 109 min | 06:02 | OK, 13 min to spare |
| Tabs |   |   |   |   |
| Inputs | Every number you can change |   |   |   |
| Volume | Stores and lines by register system |   |   |   |
| Windows | Nightly finish times and the load on top |   |   |   |
| Storage | Disk after 36 months |   |   |   |
| Effort | Hours by piece of work and release |   |   |   |
| Schedule | Open hours by person and month, and what fits |   |   |   |
| Cost and benefit | All four options over 36 months |   |   |   |
| What if | Sign-ups, overruns, missed dates |   |   |   |
| Stores and Batch log | The source data, as received |   |   |   |
| Sources and checks | Where it came from and what we assumed |   |   |   |

**Sheet: Inputs**

| Inputs: everything you can change |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = typed in from a source or set by us. Everything else in the workbook is a formula. |   |   |   |   |
| Volume and load |   |   |   |   |
| Peak day, times the average day | 1.3 | A. Tucker email May 12: Fridays, 12 test stores |   |   |
| Minutes to get going | 3 | A. Tucker email May 12, checked against his three runs on the Windows tab |   |   |
| ERPPRD rows per minute | 5000 | A. Tucker email May 12 |   |   |
| DWPRD rows per minute | 10500 | A. Tucker email May 12 |   |   |
| KB per row, with indexes | 0.42 | A. Tucker email May 12 (301,200 rows = 127 MB, so 1 GB = 1,000,000 KB) |   |   |
| Days kept (37 months) | 1126 | Proposal: 37 months. Day count from A. Tucker |   |   |
| Limits |   |   |   |   |
| NIGHTQ must finish by | 03:45 | Evaluation Guide, house numbers |   |   |
| DWQ must finish by | 06:15 | Evaluation Guide, house numbers |   |   |
| Storage ceiling, share of allocated volume | 0.8 | Evaluation Guide, house numbers |   |   |
| ERPPRD data volume, GB | 3000 | Server capacity sheet. Cannot grow in place |   |   |
| DWPRD data volume, GB | 8000 | Server capacity sheet |   |   |
| Dates |   |   |   |   |
| Go-live David asked for | 2026-09-01 | Proposal |   |   |
| Release 1 live (Tidewell RPOS 8, CornerPro) | 2026-11-09 | Our plan. Must be before the freeze starts |   |   |
| Release 2 live (PumpLine) | 2027-01-04 | Our plan. First day after the freeze |   |   |
| Release 3 live (Kestrel) | 2027-01-15 | Our plan. Last Friday that still catches the Jan 17-23 week |   |   |
| Change freeze starts | 2026-11-20 | Evaluation Guide, house numbers |   |   |
| Change freeze ends | 2027-01-03 | Evaluation Guide, house numbers |   |   |
| 2027 store list closes | 2026-11-13 | Proposal |   |   |
| Last day for a first accepted file | 2027-01-29 | Proposal |   |   |
| Share of January's open hours that fall by Jan 15 | 0.5 | 10 of about 20 working days |   |   |
| Money |   |   |   |   |
| Contingency on build hours | 0.2 | Evaluation Guide, house numbers |   |   |
| Integration rate, per hour | 92 | Evaluation Guide, house numbers |   |   |
| DBA rate, per hour | 95 | Evaluation Guide, house numbers |   |   |
| BI rate, per hour | 88 | Evaluation Guide, house numbers |   |   |
| BA / QA rate, per hour | 74 | Evaluation Guide, house numbers |   |   |
| Months in the cost and benefit period | 36 | Evaluation Guide, house numbers |   |   |
| Payback hurdle, months | 24 | Evaluation Guide, house numbers |   |   |
| Carolina Leaf, per store per month | 18 | Proposal |   |   |
| Midland Snack, per store per month | 9 | Proposal |   |   |
| Great Lakes Beverage, per store per month | 6 | Proposal |   |   |
| Store owner report fee, per month | 15 | Proposal |   |   |
| SFTP gateway license, per year | 4200 | Rough hours sheet |   |   |
| ScanBridge quote SB-Q-20617 |   |   |   |   |
| Setup and certification | 28500 | Quote, one time |   |   |
| Per store per month | 21.5 | Quote |   |   |
| Fewest stores billed | 200 | Quote: active stores or 200, whichever is more |   |   |
| Data feed back to us, per month | 400 | Quote. Needed: they keep 25 months, the makers can audit 36 |   |   |
| Adding a register format (Kestrel) | 9500 | Quote |   |   |
| Register systems |   |   |   |   |
| Register system | Can send by itself? (1 = yes) | Our release | ScanBridge supports? | Why |
| Tidewell RPOS 8 | 1 | 1 | Yes | Posts a daily NAXML file by SFTP |
| CornerPro | 1 | 1 | Yes | Standard daily CSV by SFTP |
| PumpLine | 1 | 2 | Yes, v5+ | Journal file by SFTP. Our largest parser job |
| Kestrel | 1 | 3 | Extra fee | CSV v3 by SFTP |
| Tidewell RPOS 6 | 0 | 0 | No | USB stick by hand. Set to 1 and release 1 to see what upgrades would add |
| ECR | 0 | 0 | No | Paper Z tape, no item data |
| Other | 0 | 0 | No | Rep could not confirm any export |
| Store status |   |   |   |   |
| Status | Count for sizing | Count for money |   | Why |
| Signed LOI | 1 | 1 |   | Signed counts in full (Evaluation Guide) |
| Interested | 1 | 0.5 |   | Sized in full, half for money (Evaluation Guide) |
| Declined | 0 | 0 |   | Zero (Evaluation Guide) |
| No response | 0 | 0 |   | Zero (Evaluation Guide) |

**Sheet: Volume**

| Volume: how many stores, how many lines |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts come from the Stores tab. One row of data is one item line, not not one ticket. |   |   |   |   |   |   |   |   |   |   |   |
| Register system | Signed | Interested | No response | Declined | All stores | All lines / day | Can send? | Stores counted for sizing | Lines / day, counted | Peak day lines | Stores counted for money |
| Tidewell RPOS 8 | 70 | 17 | 14 | 20 | 121 | 174549 | Yes | 87 | 123798 | 160937 | 78.5 |
| CornerPro | 37 | 20 | 12 | 7 | 76 | 95249.8 | Yes | 57 | 72917.7 | 94793 | 47 |
| PumpLine | 42 | 32 | 6 | 4 | 84 | 112330 | Yes | 74 | 100805 | 131047 | 58 |
| Kestrel | 5 | 19 | 4 | 1 | 29 | 34668.5 | Yes | 24 | 28302.6 | 36793.4 | 14.5 |
| Tidewell RPOS 6 | 22 | 23 | 10 | 6 | 61 | 57499.8 | No | 0 | 0 | 0 | 0 |
| ECR | 2 | 9 | 13 | 5 | 29 | 12768.6 | No | 0 | 0 | 0 | 0 |
| Other | 0 | 2 | 6 | 4 | 12 | 8374.8 | No | 0 | 0 | 0 | 0 |
| Total | 178 | 122 | 65 | 47 | 412 | 495441 |   | 242 | 325823 | 423570 | 198 |
| From the proposal to our number |   |   |   |   |   |   |   |   |   |   |   |
| Tickets a day, all stores (what the proposal used) | 235138 |   |   |   |   |   |   |   |   |   |   |
| Average lines per ticket, weighted | 2.107 |   |   |   |   |   |   |   |   |   |   |
| Item lines a day, all stores | 495441 |   |   |   |   |   |   |   |   |   |   |
| Less: stores that cannot send a file | -78643.2 |   |   |   |   |   |   |   |   |   |   |
| Less: can send, but declined or no answer | -90974.2 |   |   |   |   |   |   |   |   |   |   |
| Average day we size for | 325823 |   |   |   |   |   |   |   |   |   |   |
| Peak day we size for | 423570 |   |   |   |   |   |   |   |   |   |   |
| Other counts used in the report |   |   |   |   |   |   |   |   |   |   |   |
| Can send, all statuses | 310 |   |   |   |   |   |   |   |   |   |   |
| Cannot send | 102 |   |   |   |   |   |   |   |   |   |   |
| Cannot send, but signed or interested | 58 |   |   |   |   |   |   |   |   |   |   |
| Signed and can send | 154 |   |   |   |   |   |   |   |   |   |   |
| Interested and can send | 88 |   |   |   |   |   |   |   |   |   |   |
| Counted stores whose volume is a rep estimate | 42 |   |   |   |   |   |   |   |   |   |   |
| Share of counted lines from those stores | 0.1733 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Windows**

| Batch windows: can the load finish in time? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Latest clean finish of each kind of night in the last six weeks, plus the peak-day load. |   |   |   |   |   |   |   |   |
| Load time on a peak day |   |   |   |   |   |   |   |   |
|   | ERPPRD | DWPRD |   |   |   |   |   |   |
| Peak day lines | 423570 | 423570 |   |   |   |   |   |   |
| Minutes to load | 87.714 | 43.34 |   |   |   |   |   |   |
| Finish times with the scan load added at the end |   |   |   |   |   |   |   |   |
| Kind of night | ERPPRD today | ERPPRD with load | Limit | Result | DWPRD today | DWPRD with load | Limit | Result |
| Regular | 02:29 | 03:57 | 03:45 | Over by 12 min | 03:19 | 04:02 | 06:15 | OK, 132 min to spare |
| Saturday | 03:17 | 04:45 | 03:45 | Over by 60 min | 04:15 | 04:59 | 06:15 | OK, 76 min to spare |
| Month-end | 04:05 | 05:33 | 03:45 | Over by 109 min | 05:18 | 06:01 | 06:15 | OK, 13 min to spare |
| Room left |   |   |   |   |   |   |   |   |
| Most lines DWPRD can take on a month-end night | 560700 |   |   |   |   |   |   |   |
| Average stores we could still add | 78.3469 |   |   |   |   |   |   |   |
| Most lines ERPPRD can take on a regular night | 363167 |   |   |   |   |   |   |   |
| Most lines ERPPRD can take on a Saturday | 122083 |   |   |   |   |   |   |   |
| Estimate: a month-end that falls on a Saturday (not in the log) |   |   |   |   |   |   |   |   |
| ERPPRD finish: month-end night plus the two weekly jobs | 04:51 | Saturday month-ends through 2029: Oct 31, 2026, Jul 31, 2027, Sep 30, 2028, Mar 31, 2029, Jun 30, 2029 |   |   |   |   |   |   |
| DWREF minutes: month-end run plus the extra a Saturday adds | 82.8 | Our estimate from the longest runs in the log. A. Tucker to confirm. |   |   |   |   |   |   |
| DWPRD finish before any scan load | 06:14 |   |   |   |   |   |   |   |
| DWPRD finish with the scan load last | 06:57 |   |   |   |   |   |   |   |
| Scan load finish if it runs before DWREF, starting 2:35 | 03:18 |   |   |   |   |   |   |   |
| All 42 nights |   |   |   |   |   |   |   |   |
| A night with an abend is left out of the test, as the guide says. That is April 15: EDIOUT died on a bad partner file and was rerun. |   |   |   |   |   |   |   |   |
| Batch date | Day | Kind of night | ERPPRD last job ends | DWREF ends | DWREF minutes | Abends |   |   |
| 2026-03-29 | Sun | Regular | 02:13 | 03:02 | 48.8 | 0 |   |   |
| 2026-03-30 | Mon | Regular | 02:23 | 03:08 | 44.8 | 0 |   |   |
| 2026-03-31 | Tue | Month-end | 04:05 | 05:18 | 72.6 | 0 |   |   |
| 2026-04-01 | Wed | Regular | 02:25 | 03:10 | 45 | 0 |   |   |
| 2026-04-02 | Thu | Regular | 02:24 | 03:12 | 47.4 | 0 |   |   |
| 2026-04-03 | Fri | Regular | 02:22 | 03:09 | 47.2 | 0 |   |   |
| 2026-04-04 | Sat | Saturday | 03:17 | 04:15 | 58.2 | 0 |   |   |
| 2026-04-05 | Sun | Regular | 02:12 | 03:01 | 48.2 | 0 |   |   |
| 2026-04-06 | Mon | Regular | 02:22 | 03:10 | 47.8 | 0 |   |   |
| 2026-04-07 | Tue | Regular | 02:26 | 03:12 | 46.1 | 0 |   |   |
| 2026-04-08 | Wed | Regular | 02:21 | 03:08 | 46.8 | 0 |   |   |
| 2026-04-09 | Thu | Regular | 02:26 | 03:14 | 48.4 | 0 |   |   |
| 2026-04-10 | Fri | Regular | 02:22 | 03:11 | 48.7 | 0 |   |   |
| 2026-04-11 | Sat | Saturday | 03:17 | 04:15 | 58.2 | 0 |   |   |
| 2026-04-12 | Sun | Regular | 02:13 | 03:01 | 47.8 | 0 |   |   |
| 2026-04-13 | Mon | Regular | 02:23 | 03:10 | 46.7 | 0 |   |   |
| 2026-04-14 | Tue | Regular | 02:22 | 03:10 | 48.1 | 0 |   |   |
| 2026-04-15 | Wed | Left out | 03:17 | 04:02 | 45.6 | 1 |   |   |
| 2026-04-16 | Thu | Regular | 02:25 | 03:11 | 46.7 | 0 |   |   |
| 2026-04-17 | Fri | Regular | 02:23 | 03:13 | 49.3 | 0 |   |   |
| 2026-04-18 | Sat | Saturday | 03:15 | 04:12 | 56.8 | 0 |   |   |
| 2026-04-19 | Sun | Regular | 02:15 | 03:04 | 48.7 | 0 |   |   |
| 2026-04-20 | Mon | Regular | 02:25 | 03:14 | 48.9 | 0 |   |   |
| 2026-04-21 | Tue | Regular | 02:23 | 03:11 | 47.9 | 0 |   |   |
| 2026-04-22 | Wed | Regular | 02:24 | 03:13 | 49 | 0 |   |   |
| 2026-04-23 | Thu | Regular | 02:23 | 03:12 | 49 | 0 |   |   |
| 2026-04-24 | Fri | Regular | 02:21 | 03:08 | 46.4 | 0 |   |   |
| 2026-04-25 | Sat | Saturday | 03:13 | 04:12 | 59.3 | 0 |   |   |
| 2026-04-26 | Sun | Regular | 02:15 | 03:02 | 47.1 | 0 |   |   |
| 2026-04-27 | Mon | Regular | 02:26 | 03:12 | 46 | 0 |   |   |
| 2026-04-28 | Tue | Regular | 02:26 | 03:13 | 46.9 | 0 |   |   |
| 2026-04-29 | Wed | Regular | 02:28 | 03:16 | 48 | 0 |   |   |
| 2026-04-30 | Thu | Month-end | 03:56 | 05:07 | 70.8 | 0 |   |   |
| 2026-05-01 | Fri | Regular | 02:22 | 03:09 | 46.1 | 0 |   |   |
| 2026-05-02 | Sat | Saturday | 03:14 | 04:14 | 60.2 | 0 |   |   |

… (12 more rows in the original file)

**Sheet: Storage**

| Storage: will it fit for 36 months? |   |   |   |   |
|---|---|---|---|---|
| Last 12 months of growth carried forward in a straight line, plus 37 months of scan data. |   |   |   |   |
| Scan data, full retention |   |   |   |   |
| Average lines a day | 325823 |   |   |   |
| GB for all 37 months | 154.088 |   |   |   |
| 36 months after go-live |   |   |   |   |
|   | ERPPRD, live Sept 1 | DWPRD, live Sept 1 | ERPPRD, live Nov 9 | DWPRD, live Nov 9 |
| Go-live | 2026-09-01 | 2026-09-01 | 2026-11-09 | 2026-11-09 |
| Months of growth from April 30, 2026 | 40 | 40 | 43 | 43 |
| Used now, GB | 1780 | 3900 | 1780 | 3900 |
| Growth a month, GB | 13 | 41 | 13 | 41 |
| Used by then without scan data, GB | 2300 | 5540 | 2339 | 5663 |
| Used by then with scan data, GB | 2454.09 | 5694.09 | 2493.09 | 5817.09 |
| Ceiling, GB | 2400 | 6400 | 2400 | 6400 |
| Share of volume used | 0.818 | 0.7118 | 0.831 | 0.7271 |
| Result | Over by 54 GB | OK, 706 GB to spare | Over by 93 GB | OK, 583 GB to spare |
| Month-end history from the capacity sheet, GB used |   |   |   |   |
| Month end | ERPPRD | DWPRD |   |   |
| 2025-04-30 | 1624 | 3408 |   |   |
| 2025-05-31 | 1636 | 3452 |   |   |
| 2025-06-30 | 1651 | 3489 |   |   |
| 2025-07-31 | 1662 | 3533 |   |   |
| 2025-08-31 | 1677 | 3571 |   |   |
| 2025-09-30 | 1688 | 3617 |   |   |
| 2025-10-31 | 1703 | 3654 |   |   |
| 2025-11-30 | 1715 | 3698 |   |   |
| 2025-12-31 | 1727 | 3739 |   |   |
| 2026-01-31 | 1742 | 3774 |   |   |
| 2026-02-28 | 1755 | 3819 |   |   |
| 2026-03-31 | 1766 | 3860 |   |   |
| 2026-04-30 | 1780 | 3900 |   |   |

**Sheet: Effort**

| Effort: hours to build and run it |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Folake's bare hours from May 11. Contingency is added in the totals. Same hours on either server. |   |   |   |   |   |   |   |
| Ref | Piece of work | Integration | DBA | BI | BA / QA | Release | Comment |
| B1 | SFTP landing, store credentials, folder setup | 40 | 8 | 0 | 12 | 1 |   |
| B2 | Parser: Tidewell RPOS 8 (NAXML) | 44 | 0 | 0 | 16 | 1 |   |
| B3 | Parser: CornerPro CSV | 26 | 0 | 0 | 10 | 1 |   |
| B4 | Parser: PumpLine journal | 84 | 0 | 0 | 26 | 2 | Layout is ugly, voids and fuel are mixed in with item lines |
| B5 | Parser: Kestrel CSV v3 | 34 | 0 | 0 | 12 | 3 |   |
| B6 | Staging, validation, rejects, duplicate and late files | 52 | 28 | 0 | 22 | 1 |   |
| B7 | UPC match to item master, exceptions list | 44 | 22 | 10 | 30 | 1 |   |
| B8 | Weekly manufacturer files, three layouts | 32 | 0 | 12 | 28 | 1 | Includes passing each maker's test file |
| B9 | Daily store report and email | 0 | 0 | 60 | 16 | 1 |   |
| B10 | Scheduling, monitoring, alerts, runbook | 18 | 16 | 0 | 8 | 1 |   |
| B11 | Store onboarding, release 1 | 36 | 0 | 0 | 108 | 1 | 144 stores x the per-store hours in row 20 |
| B11 | Store onboarding, release 2 | 18.5 | 0 | 0 | 55.5 | 2 | 74 stores x the per-store hours in row 20 |
| B11 | Store onboarding, release 3 | 6 | 0 | 0 | 18 | 3 | 24 stores x the per-store hours in row 20 |
|   | Total bare hours | 434.5 | 74 | 82 | 361.5 |   |   |
| B11 | Onboarding hours per store | 0.25 | 0 | 0 | 0.75 |   |   |
| R1 | Running it, hours a month | 20 | 0 | 0 | 14 |   |   |
| Build hours by release, with contingency |   |   |   |   |   |   |   |
|   | Release | Integration | DBA | BI | BA / QA | Total | Build cost |
| 1 | Release 1: Tidewell RPOS 8 and CornerPro | 350.4 | 88.8 | 98.4 | 300 | 837.6 | 71532 |
| 2 | Release 2: PumpLine | 123 | 0 | 0 | 97.8 | 220.8 | 18553.2 |
| 3 | Release 3: Kestrel | 48 | 0 | 0 | 36 | 84 | 7080 |
|   | Total | 521.4 | 88.8 | 98.4 | 433.8 | 1142.4 | 97165.2 |
| If we go hosted with ScanBridge |   |   |   |   |   |   |   |
| Ref | Piece of work | Integration | DBA | BI | BA / QA |   | Comment |
| H1 | Outbound item master and store list to the vendor | 32 | 8 | 0 | 16 |   |   |
| H2 | Load vendor feed to DWPRD | 16 | 12 | 8 | 12 |   |   |
| H3 | Store onboarding, per store | 0 | 0 | 0 | 0.5 |   | Vendor does the technical side |
| H4 | Running it, per month | 4 | 0 | 0 | 10 |   |   |
|   | Hosted build hours, with contingency | 57.6 | 24 | 9.6 | 178.8 | 270 |   |

**Sheet: Schedule**

| Schedule: can the team do it, and by when? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Open hours from the May 11 sheet. Work is filled in release order, month by month, after live support is taken out. |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 |   |
| Folake Carlson, Integration |   |   |   |   |   |   |   |   |   |   | Total |
| Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |   |
| PTO / holidays | 16 | 24 | 24 | 8 | 0 | 24 | 40 | 16 | 0 | 8 |   |
| Support | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 |   |
| Approved projects | 112 | 104 | 72 | 24 | 16 | 24 | 48 | 40 | 32 | 48 |   |
| Open hours | 24 | 32 | 48 | 120 | 136 | 96 | 72 | 88 | 104 | 104 | 824 |
| Scan data support once live | 0 | 0 | 0 | 0 | 0 | 14.6667 | 20 | 20 | 20 | 20 | 94.6667 |
| Release 1 build | 24 | 32 | 48 | 120 | 126.4 | 0 | 0 | 0 | 0 | 0 | 350.4 |
| Release 2 build | 0 | 0 | 0 | 0 | 9.6 | 81.3333 | 32.0667 | 0 | 0 | 0 | 123 |
| Release 3 build | 0 | 0 | 0 | 0 | 0 | 0 | 19.9333 | 28.0667 | 0 | 0 | 48 |
| Hours left over | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 39.9333 | 84 | 84 | 207.933 |
| Anthony Tucker, DBA |   |   |   |   |   |   |   |   |   |   | Total |
| Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |   |
| PTO / holidays | 8 | 32 | 8 | 8 | 8 | 16 | 40 | 16 | 8 | 8 |   |
| Support | 64 | 64 | 64 | 64 | 64 | 64 | 64 | 64 | 64 | 64 |   |
| Approved projects | 92 | 76 | 76 | 76 | 72 | 56 | 56 | 60 | 56 | 80 |   |
| Open hours | 12 | 12 | 20 | 28 | 32 | 32 | 24 | 28 | 32 | 32 | 252 |
| Scan data support once live | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Release 1 build | 12 | 12 | 20 | 28 | 16.8 | 0 | 0 | 0 | 0 | 0 | 88.8 |
| Release 2 build | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Release 3 build | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hours left over | 0 | 0 | 0 | 0 | 15.2 | 32 | 24 | 28 | 32 | 32 | 163.2 |
| Andrea Marquez, BI |   |   |   |   |   |   |   |   |   |   | Total |
| Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |   |
| PTO / holidays | 24 | 16 | 16 | 8 | 8 | 24 | 32 | 16 | 8 | 16 |   |
| Support | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 | 56 |   |
| Approved projects | 72 | 96 | 72 | 80 | 72 | 56 | 72 | 64 | 60 | 76 |   |
| Open hours | 24 | 16 | 24 | 32 | 40 | 32 | 24 | 32 | 36 | 36 | 296 |
| Scan data support once live | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Release 1 build | 24 | 16 | 24 | 32 | 2.4 | 0 | 0 | 0 | 0 | 0 | 98.4 |
| Release 2 build | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Release 3 build | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hours left over | 0 | 0 | 0 | 0 | 37.6 | 32 | 24 | 32 | 36 | 36 | 197.6 |
| Laura Ortiz, BA / QA |   |   |   |   |   |   |   |   |   |   | Total |
| Work hours | 176 | 184 | 168 | 176 | 176 | 168 | 184 | 168 | 160 | 184 |   |
| PTO / holidays | 8 | 24 | 32 | 8 | 8 | 16 | 32 | 16 | 8 | 8 |   |
| Support | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 |   |
| Approved projects | 80 | 64 | 48 | 48 | 32 | 40 | 56 | 48 | 40 | 64 |   |
| Open hours | 48 | 56 | 48 | 80 | 96 | 72 | 56 | 64 | 72 | 72 | 664 |
| Scan data support once live | 0 | 0 | 0 | 0 | 0 | 10.2667 | 14 | 14 | 14 | 14 | 66.2667 |
| Release 1 build | 48 | 56 | 48 | 80 | 68 | 0 | 0 | 0 | 0 | 0 | 300 |
| Release 2 build | 0 | 0 | 0 | 0 | 28 | 61.7333 | 8.0667 | 0 | 0 | 0 | 97.8 |
| Release 3 build | 0 | 0 | 0 | 0 | 0 | 0 | 33.9333 | 2.0667 | 0 | 0 | 36 |
| Hours left over | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 47.9333 | 58 | 58 | 163.933 |
| Does each release get done in time? |   |   |   |   |   |   |   |   |   |   |   |
| Check | Need | Have |   | Result |   |   |   |   |   |   |   |
| Integration: everything David asked for, by Aug 31 | 521.4 | 104 |   | Short by 417 |   |   |   |   |   |   |   |
| DBA: everything David asked for, by Aug 31 | 88.8 | 44 |   | Short by 45 |   |   |   |   |   |   |   |
| BI: everything David asked for, by Aug 31 | 98.4 | 64 |   | Short by 34 |   |   |   |   |   |   |   |
| BA / QA: everything David asked for, by Aug 31 | 433.8 | 152 |   | Short by 282 |   |   |   |   |   |   |   |
| Integration: release 1 by Oct 31 | 350.4 | 360 |   | OK, 10 to spare |   |   |   |   |   |   |   |
| DBA: release 1 by Oct 31 | 88.8 | 104 |   | OK, 15 to spare |   |   |   |   |   |   |   |
| BI: release 1 by Oct 31 | 98.4 | 136 |   | OK, 38 to spare |   |   |   |   |   |   |   |
| BA / QA: release 1 by Oct 31 | 300 | 328 |   | OK, 28 to spare |   |   |   |   |   |   |   |
| Integration: releases 1 and 2 by Dec 31, after support | 473.4 | 493.333 |   | OK, 20 to spare |   |   |   |   |   |   |   |
| BA / QA: releases 1 and 2 by Dec 31, after support | 397.8 | 431.733 |   | OK, 34 to spare |   |   |   |   |   |   |   |
| Integration: all three by Jan 15, after support | 521.4 | 527.333 |   | OK, 6 to spare |   |   |   |   |   |   |   |

… (12 more rows in the original file)

**Sheet: Cost and benefit**

| Cost and benefit over 36 months, by option |   |   |   |   |
|---|---|---|---|---|
| Flat dollars, full run rate from go-live, no discounting. Counted the same way for every option. |   |   |   |   |
|   | As proposed: ERPPRD, Sept 1 | In house on DWPRD, three releases (recommended) | ScanBridge hosted | In house on DWPRD, release 1 formats only |
| Register systems included (1 = yes) |   |   |   |   |
| Tidewell RPOS 8 | 1 | 1 | 1 | 1 |
| CornerPro | 1 | 1 | 1 | 1 |
| PumpLine | 1 | 1 | 1 | 0 |
| Kestrel | 1 | 1 | 1 | 0 |
| Tidewell RPOS 6 | 0 | 0 | 0 | 0 |
| ECR | 0 | 0 | 0 | 0 |
| Other | 0 | 0 | 0 | 0 |
| Follows the 1s and release numbers on the Inputs tab. |   |   |   |   |
| Stores |   |   |   |   |
| Stores that could join (sizing) | 242 | 242 | 242 | 144 |
| Stores counted for money | 198 | 198 | 198 | 125.5 |
| One-time |   |   |   |   |
| Integration hours, with contingency | 521.4 | 521.4 | 57.6 | 350.4 |
| DBA hours, with contingency | 88.8 | 88.8 | 24 | 88.8 |
| BI hours, with contingency | 98.4 | 98.4 | 9.6 | 98.4 |
| BA / QA hours, with contingency | 433.8 | 433.8 | 178.8 | 300 |
| Team cost to build | 97165.2 | 97165.2 | 21655.2 | 71532 |
| ScanBridge setup and extra format | 0 | 0 | 38000 | 0 |
| One-time total | 97165.2 | 97165.2 | 59655.2 | 71532 |
| Every month |   |   |   |   |
| Paid per store per month | 48 | 48 | 48 | 48 |
| Income | 9504 | 9504 | 9504 | 6024 |
| Team time to run it | 2876 | 2876 | 1108 | 2876 |
| SFTP gateway license | 350 | 350 | 0 | 350 |
| Stores ScanBridge would bill | 0 | 0 | 200 | 0 |
| ScanBridge monthly service and data feed | 0 | 0 | 4700 | 0 |
| Left over each month | 6278 | 6278 | 3696 | 2798 |
| 36 months |   |   |   |   |
| Income | 342144 | 342144 | 342144 | 216864 |
| Running cost | 116136 | 116136 | 209088 | 116136 |
| One-time cost | 97165.2 | 97165.2 | 59655.2 | 71532 |
| Net after 36 months | 128843 | 128843 | 73400.8 | 29196 |
| Payback, months from go-live | 15.4771 | 15.4771 | 16.1405 | 25.5654 |
| Clears the hurdle? | Yes | Yes | Yes | No |
| Of the cost, cash paid to outside firms | 12600 | 12600 | 207200 | 12600 |
| Can it be done? |   |   |   |   |
| Fits the overnight window? | No | Yes | Yes | Yes |
| Fits the storage? | No | Yes | Yes | Yes |
| Team has the hours? | No | Yes | Yes | Yes |
| The as-proposed dollars are on paper only. That option cannot run. |   |   |   |   |
| DWPRD tests use all counted stores, so they are a safe high side for ScanBridge (pre-checked data) and for the release 1 only option. |   |   |   |   |
| The license starts at go-live here. If we need it for testing from late summer, add about \$350 a month. |   |   |   |   |
| The proposal's number next to ours, per year |   |   |   |   |
| Proposal: 412 stores at \$48 x 12 | 237312 |   |   |   |
| Ours: stores counted for money x \$48 x 12 | 114048 |   |   |   |
| Less running cost | -38712 |   |   |   |
| Left over per year | 75336 |   |   |   |
| Proposal placeholder for IT work | 45000 |   |   |   |
| Our build cost | 97165.2 |   |   |   |

**Sheet: What if**

| What if: how sturdy is the answer? |   |   |   |   |   |
|---|---|---|---|---|---|
| Live. Change the blue cells in the first column of each table. |   |   |   |   |   |
| If more or fewer of the interested stores sign |   |   |   |   |   |
| Share of interested stores that sign | Stores | In house: net, 36 months | In house: payback, months | ScanBridge: net, 36 months | ScanBridge: payback, months |
| 0 | 154 | 52810.8 | 23.3234 | -2631.2 | 37.6611 |
| 0.25 | 176 | 90826.8 | 18.6069 | 35384.8 | 22.5967 |
| 0.5 | 198 | 128843 | 15.4771 | 73400.8 | 16.1405 |
| 0.75 | 220 | 166859 | 13.2486 | 95936.8 | 13.8027 |
| 1 | 242 | 204875 | 11.5811 | 116925 | 12.1621 |
| Onboarding hours stay at all 242 stores in every row, so the low rows are slightly hard on both options. |   |   |   |   |   |
| Stores needed to clear the hurdle |   |   |   |   |   |
|   | In house | ScanBridge |   |   |   |
| To pay back within 24 months | 151.553 | 172.784 |   |   |   |
| To break even at 36 months | 123.438 | 155.523 |   |   |   |
| Signed today and able to send | 154 | 154 |   |   |   |
| If the in-house build runs over |   |   |   |   |   |
| Over the build estimate by | Build cost | Net, 36 months | Payback, months |   |   |
| 0 | 97165.2 | 128843 | 15.4771 |   |   |
| 0.25 | 121456 | 104552 | 19.3464 |   |   |
| 0.5 | 145748 | 80260.2 | 23.2156 |   |   |
| 0.75 | 170039 | 55968.9 | 27.0849 |   |   |
| Most it can run over and still pay back in 24 months | 0.5507 |   |   |   |   |
| What bringing stores on in releases does to the number |   |   |   |   |   |
| Release 2 stores counted for money | 58 |   |   |   |   |
| Release 3 stores counted for money | 14.5 |   |   |   |   |
| Income missed before releases 2 and 3 are live | 6658.72 |   |   |   |   |
| Net after 36 months, with that taken out | 122184 |   |   |   |   |
| Payback, months, with that taken out | 16.5377 |   |   |   |   |
| If stores miss the January 29 date and the makers do not pay for them until 2028 |   |   |   |   |   |
| Maker money per store per month | 33 |   |   |   |   |
| Lost in 2027 if release 3 misses | 5742 |   |   |   |   |
| Lost in 2027 if releases 2 and 3 both miss | 28710 |   |   |   |   |
| Net after 36 months if both miss, releases counted | 93474.1 |   |   |   |   |
| ScanBridge net after 36 months, for comparison | 73400.8 |   |   |   |   |
| Same, and the build also runs 25% over | 69182.8 |   |   |   |   |
| Other checks |   |   |   |   |   |
| ScanBridge exit fee after 12 months | 51600 |   |   |   |   |
| Release 1 formats alone on ERPPRD: Saturday finish | 04:11 |   |   |   |   |

**Sheet: Stores**

| Store survey, April 2026, with our flags |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A-M are the survey as received. Columns N-R are formulas. "Counted" = can send and has signed or said yes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cust No | Store | City | St | DC | POS System | Export Format | Export Method | Avg Tickets/Day | Avg Lines/Ticket | Source | Status | Notes | Lines / day | Can send? | Counted for sizing |
| 10243 | Overpass Quick Shop | Norfolk | NE | Sioux City | Tidewell RPOS 6 | NAXML | Manual - USB at register | 486 | 2 | S | Interested |   | 972 | 0 | 0 |
| 10266 | Old Mill Gas &amp; Grocery | Glenwood | IA | Omaha | Tidewell RPOS 6 | NAXML | Manual - USB at register | 391 | 2.4 | S | Interested | 24 hr store | 938.4 | 0 | 0 |
| 10357 | Four Rivers Oil #15 | Red Oak | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 669 | 2 | S | Signed LOI |   | 1338 | 1 | 1 |
| 10384 | Bluestem Express #23 | North Platte | NE | Grand Island | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 359 | 2.1 | S | Signed LOI |   | 753.9 | 1 | 1 |
| 10433 | Northside Convenience | Cherokee | IA | Sioux City | PumpLine | Journal file (.pjl) | Scheduled SFTP | 606 | 2.1 | S | Signed LOI |   | 1272.6 | 1 | 1 |
| 10502 | Four Rivers Oil #13 | Papillion | NE | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 600 | 2.7 | S | Signed LOI | Rep to follow up | 1620 | 1 | 1 |
| 10549 | Main Street Corner Store | Topeka | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 720 | 2.5 | E | No response | Left voicemail 4/9 | 1800 | 1 | 0 |
| 10590 | County Line Food Shop | Red Oak | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 946 | 2.2 | S | Interested | Owner wants to see a sample report first | 2081.2 | 1 | 1 |
| 10593 | Overpass Food Shop | Atchison | KS | Topeka | Tidewell RPOS 6 | NAXML | Manual - USB at register | 445 | 2.1 | S | Signed LOI |   | 934.5 | 0 | 0 |
| 10673 | Courthouse Oil | Sioux City | IA | Sioux City | PumpLine | Journal file (.pjl) | Scheduled SFTP | 686 | 1.7 | S | Signed LOI | Prefers email over portal | 1166.2 | 1 | 1 |
| 10744 | Elm Street Convenience | Grand Island | NE | Grand Island | ECR | None | None - paper Z tape | 208 | 2.2 | E | Declined |   | 457.6 | 0 | 0 |
| 10746 | Bluestem Express #08 | St. Joseph | MO | Topeka | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 805 | 2.4 | S | Signed LOI |   | 1932 | 1 | 1 |
| 10857 | Prairie Pantry #09 | Emporia | KS | Topeka | Tidewell RPOS 6 | NAXML | Manual - USB at register | 346 | 2 | S | Interested | Asked Tidewell for RPOS 8 upgrade price | 692 | 0 | 0 |
| 10862 | Hwy 275 Corner Store | Sioux City | IA | Sioux City | Tidewell RPOS 6 | NAXML | Manual - USB at register | 450 | 2.3 | S | Interested | Prefers email over portal | 1035 | 0 | 0 |
| 10887 | River Road Market | Le Mars | IA | Sioux City | PumpLine | Journal file (.pjl) | Scheduled SFTP | 625 | 2.1 | E | Declined |   | 1312.5 | 1 | 0 |
| 10888 | Depot Quick Shop | South Sioux City | NE | Sioux City | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 489 | 1.6 | S | Signed LOI |   | 782.4 | 1 | 1 |
| 10911 | Fairgrounds C-Store | Columbus | NE | Grand Island | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 637 | 2 | S | Interested |   | 1274 | 1 | 1 |
| 10938 | Flint Hills Fuel #09 | Atchison | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 549 | 2.3 | S | Interested |   | 1262.7 | 1 | 1 |
| 10957 | Four Rivers Oil #20 | Red Oak | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 343 | 2.7 | S | Signed LOI |   | 926.1 | 1 | 1 |
| 11013 | Flint Hills Fuel #10 | Marysville | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 525 | 2.2 | S | Interested |   | 1155 | 1 | 1 |
| 11037 | Flint Hills Fuel #12 | Emporia | KS | Topeka | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 531 | 2 | S | Interested | Owner wants to see a sample report first | 1062 | 1 | 1 |
| 11066 | Northside C-Store | Lexington | NE | Grand Island | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 399 | 2.2 | E | Declined | Owner wants to see a sample report first | 877.8 | 1 | 0 |
| 11135 | Cottonwood Oil | Sioux City | IA | Sioux City | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 454 | 2.1 | S | Signed LOI | Prefers email over portal | 953.4 | 1 | 1 |
| 11224 | Tri-County Fuel &amp; Food | Wayne | NE | Sioux City | Tidewell RPOS 6 | NAXML | Manual - USB at register | 397 | 2.3 | E | Declined | Prefers email over portal | 913.1 | 0 | 0 |
| 11326 | Westgate Convenience | Ord | NE | Grand Island | Tidewell RPOS 6 | NAXML | Manual - USB at register | 419 | 2 | S | Signed LOI |   | 838 | 0 | 0 |
| 11435 | Four Rivers Oil #09 | Papillion | NE | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 692 | 2.3 | E | Signed LOI |   | 1591.6 | 1 | 1 |
| 11443 | Mile 12 Convenience | Papillion | NE | Omaha | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 483 | 1.9 | S | Signed LOI |   | 917.7 | 1 | 1 |
| 11472 | Junction C-Store | Broken Bow | NE | Grand Island | Other | Unknown | None confirmed | 414 | 2.1 | E | Declined | Rep to follow up | 869.4 | 0 | 0 |
| 11489 | Mile 12 Fuel &amp; Food | Aurora | NE | Grand Island | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 614 | 2.3 | S | Interested |   | 1412.2 | 1 | 1 |
| 11652 | Parkside Fuel &amp; Food | Marysville | KS | Topeka | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 471 | 1.7 | E | No response | Left voicemail 4/9 | 800.7 | 1 | 0 |
| 11675 | Lakeview Oil | Grand Island | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 546 | 1.9 | E | No response | No reply to 2 emails | 1037.4 | 1 | 0 |
| 11747 | Westgate Quick Shop | Hiawatha | KS | Topeka | Other | Unknown | None confirmed | 379 | 1.9 | S | Interested |   | 720.1 | 0 | 0 |
| 11788 | Sandhill Stop #01 | Grand Island | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 663 | 2.1 | S | Interested |   | 1392.3 | 1 | 1 |
| 11835 | Northside Oil | Aurora | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 728 | 2.1 | S | Signed LOI |   | 1528.8 | 1 | 1 |
| 11843 | Bluestem Express #13 | Cherokee | IA | Sioux City | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 312 | 2.7 | S | Signed LOI |   | 842.4 | 1 | 1 |
| 11857 | Cedar Gas &amp; Grocery | Council Bluffs | IA | Omaha | Kestrel | CSV (Kestrel v3) | Scheduled SFTP | 361 | 1.9 | S | Interested |   | 685.9 | 1 | 1 |
| 11888 | Kolache Corner #07 | Bellevue | NE | Omaha | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 643 | 2.4 | S | Interested |   | 1543.2 | 1 | 1 |
| 11912 | Depot Market | Norfolk | NE | Sioux City | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 587 | 1.8 | E | Signed LOI | Remodel in July, POS stays | 1056.6 | 1 | 1 |
| 11921 | Sandhill Stop #04 | Grand Island | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 670 | 2.5 | S | Interested |   | 1675 | 1 | 1 |
| 11942 | Windmill Corner Store | Nebraska City | NE | Omaha | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 686 | 2.3 | S | Interested | Remodel in July, POS stays | 1577.8 | 1 | 1 |
| 12020 | Prairie Pantry #02 | Manhattan | KS | Topeka | Tidewell RPOS 6 | NAXML | Manual - USB at register | 377 | 2.2 | S | Interested | Asked Tidewell for RPOS 8 upgrade price | 829.4 | 0 | 0 |
| 12076 | Sandhill Stop #15 | Kearney | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 360 | 1.9 | S | Interested |   | 684 | 1 | 1 |
| 12100 | Four Rivers Oil #14 | Harlan | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 706 | 2.1 | S | Signed LOI | Rep to follow up | 1482.6 | 1 | 1 |
| 12113 | Fairgrounds Market | Fremont | NE | Omaha | ECR | None | None - paper Z tape | 233 | 2.1 | E | Declined |   | 489.3 | 0 | 0 |
| 12131 | Northside Mini Mart | St. Joseph | MO | Topeka | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 775 | 1.9 | S | Interested | Owner wants to see a sample report first | 1472.5 | 1 | 1 |
| 12157 | Stockyards Market | Glenwood | IA | Omaha | Tidewell RPOS 6 | NAXML | Manual - USB at register | 151 | 2.1 | E | Signed LOI |   | 317.1 | 0 | 0 |
| 12311 | Hwy 30 Fuel &amp; Food | Lexington | NE | Grand Island | Tidewell RPOS 6 | NAXML | Manual - USB at register | 675 | 2.1 | E | Declined | Closes at 10 pm | 1417.5 | 0 | 0 |
| 12354 | Sandhill Stop #19 | Broken Bow | NE | Grand Island | PumpLine | Journal file (.pjl) | Scheduled SFTP | 627 | 2.6 | S | Interested | Remodel in July, POS stays | 1630.2 | 1 | 1 |
| 12388 | Husk &amp; Go #12 | Glenwood | IA | Omaha | Tidewell RPOS 8 | NAXML | Scheduled SFTP | 610 | 2.2 | S | Signed LOI |   | 1342 | 1 | 1 |
| 12423 | Airport Oil | Council Bluffs | IA | Omaha | PumpLine | Journal file (.pjl) | Scheduled SFTP | 603 | 2.1 | S | Interested | Owner wants to see a sample report first | 1266.3 | 1 | 1 |
| 12484 | Northside Fuel &amp; Food | North Platte | NE | Grand Island | ECR | None | None - paper Z tape | 216 | 2 | E | Declined | Prefers email over portal | 432 | 0 | 0 |
| 12493 | Elm Street Fuel &amp; Food | Le Mars | IA | Sioux City | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 721 | 1.9 | E | No response |   | 1369.9 | 1 | 0 |
| 12535 | Tri-County Quick Shop | Aurora | NE | Grand Island | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 623 | 1.6 | S | Signed LOI | 24 hr store | 996.8 | 1 | 1 |
| 12561 | Kolache Corner #04 | Papillion | NE | Omaha | CornerPro | CSV (CornerPro std) | Scheduled SFTP | 242 | 1.9 | E | Interested |   | 459.8 | 1 | 1 |
| 12603 | Southside Mini Mart | Norfolk | NE | Sioux City | Other | Unknown | None confirmed | 276 | 2.2 | E | Declined | Closes at 10 pm | 607.2 | 0 | 0 |
| 12641 | Junction Gas &amp; Grocery | York | NE | Grand Island | Other | Unknown | None confirmed | 451 | 2.4 | S | Interested |   | 1082.4 | 0 | 0 |
| 12655 | College Mini Mart | Nebraska City | NE | Omaha | Tidewell RPOS 6 | NAXML | Manual - USB at register | 350 | 1.9 | E | No response | No reply to 2 emails | 665 | 0 | 0 |

… (355 more rows and more columns in the original file)

**Sheet: Batch log**

| Batch log, March 29 to May 9, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| As received. Finish times are read from here by the Windows tab. |   |   |   |   |   |   |   |   |   |   |
| batch\_date | server | queue | job | description | start\_time | end\_time | elapsed\_min | records | status | rc |
| 2026-03-29 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-03-29 22:30 | 2026-03-29 22:51 | 21.8 | 2080 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-03-29 22:51 | 2026-03-29 23:09 | 17.8 | 59888 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-03-29 23:09 | 2026-03-29 23:23 | 13.9 | 2502 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-03-29 23:24 | 2026-03-29 23:32 | 8.7 | 398 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-03-29 23:32 | 2026-03-29 23:49 | 16.8 | 17808 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-03-29 23:49 | 2026-03-30 00:14 | 25.1 | 38496 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-03-30 00:14 | 2026-03-30 00:36 | 21.4 | 1294 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-03-30 00:36 | 2026-03-30 00:47 | 10.7 | 638 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-03-30 00:47 | 2026-03-30 01:21 | 34.4 | 52124 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-03-30 01:21 | 2026-03-30 01:36 | 14.8 | 1019 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-03-30 01:36 | 2026-03-30 01:47 | 10.9 | 7810 | OK | 0 |
| 2026-03-29 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-03-30 01:47 | 2026-03-30 02:13 | 26.3 |   | OK | 0 |
| 2026-03-29 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-03-30 02:14 | 2026-03-30 03:02 | 48.8 | 699541 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-03-30 22:30 | 2026-03-30 22:53 | 23.2 | 2049 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-03-30 22:53 | 2026-03-30 23:13 | 19.6 | 55116 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-03-30 23:13 | 2026-03-30 23:27 | 14.3 | 2291 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-03-30 23:27 | 2026-03-30 23:36 | 9 | 385 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-03-30 23:37 | 2026-03-30 23:54 | 17.5 | 19916 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-03-30 23:54 | 2026-03-31 00:21 | 26.7 | 42843 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-03-31 00:21 | 2026-03-31 00:42 | 21.1 | 1431 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-03-31 00:42 | 2026-03-31 00:53 | 10.6 | 585 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-03-31 00:53 | 2026-03-31 01:30 | 37.2 | 52890 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-03-31 01:30 | 2026-03-31 01:46 | 15.9 | 985 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-03-31 01:46 | 2026-03-31 01:58 | 11.9 | 8865 | OK | 0 |
| 2026-03-30 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-03-31 01:58 | 2026-03-31 02:23 | 24.8 |   | OK | 0 |
| 2026-03-30 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-03-31 02:23 | 2026-03-31 03:08 | 44.8 | 730172 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-03-31 22:30 | 2026-03-31 22:54 | 24.4 | 2250 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-03-31 22:54 | 2026-03-31 23:13 | 18.9 | 64974 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-03-31 23:13 | 2026-03-31 23:27 | 13.8 | 2426 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-03-31 23:27 | 2026-03-31 23:37 | 9.2 | 370 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-03-31 23:37 | 2026-03-31 23:53 | 16.3 | 17520 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-03-31 23:53 | 2026-04-01 00:20 | 26.9 | 38503 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-04-01 00:20 | 2026-04-01 00:43 | 22.6 | 1490 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-04-01 00:43 | 2026-04-01 00:54 | 10.9 | 613 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-04-01 00:54 | 2026-04-01 01:34 | 40.6 | 48369 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-04-01 01:35 | 2026-04-01 01:51 | 16.8 | 1060 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-04-01 01:51 | 2026-04-01 02:03 | 11.7 | 8496 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | MECLS | Month-end close | 2026-04-01 02:03 | 2026-04-01 03:04 | 60.7 | 87942 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | MESTMT | Customer statements | 2026-04-01 03:04 | 2026-04-01 03:36 | 31.8 | 1713 | OK | 0 |
| 2026-03-31 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-04-01 03:36 | 2026-04-01 04:05 | 29.4 |   | OK | 0 |
| 2026-03-31 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-04-01 04:06 | 2026-04-01 05:18 | 72.6 | 738930 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-04-01 22:30 | 2026-04-01 22:54 | 23.9 | 2084 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-04-01 22:54 | 2026-04-01 23:14 | 20.3 | 59119 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-04-01 23:14 | 2026-04-01 23:28 | 14.1 | 2356 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | APVCH | A/P voucher post | 2026-04-01 23:28 | 2026-04-01 23:38 | 9.7 | 417 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | CIGTAX | Cig tax stamp recon (NE IA KS SD MO) | 2026-04-01 23:38 | 2026-04-01 23:54 | 16.1 | 17161 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | PRCUPD | Price and promo update | 2026-04-01 23:54 | 2026-04-02 00:20 | 25.4 | 41119 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | EDIOUT | EDI invoices out | 2026-04-02 00:20 | 2026-04-02 00:42 | 21.9 | 1589 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | EDIIN | EDI PO acks in | 2026-04-02 00:42 | 2026-04-02 00:53 | 10.9 | 607 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | RPLFCST | Replenishment forecast | 2026-04-02 00:53 | 2026-04-02 01:31 | 37.3 | 54019 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | RTEBLD | Route manifest build | 2026-04-02 01:31 | 2026-04-02 01:47 | 16.2 | 1083 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | GLPOST | G/L post | 2026-04-02 01:47 | 2026-04-02 01:58 | 11.1 | 7783 | OK | 0 |
| 2026-04-01 | ERPPRD | NIGHTQ | BKPERP | ERP database backup | 2026-04-02 01:58 | 2026-04-02 02:25 | 26.7 |   | OK | 0 |
| 2026-04-01 | DWPRD | DWQ | DWREF | Warehouse refresh from ERP | 2026-04-02 02:25 | 2026-04-02 03:10 | 45 | 755181 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | ORDCLS | Order close / invoice post | 2026-04-02 22:30 | 2026-04-02 22:52 | 22.1 | 2103 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | INVUPD | Inventory update | 2026-04-02 22:52 | 2026-04-02 23:11 | 19.3 | 58412 | OK | 0 |
| 2026-04-02 | ERPPRD | NIGHTQ | ARPOST | A/R post | 2026-04-02 23:11 | 2026-04-02 23:26 | 14.3 | 2221 | OK | 0 |

… (506 more rows in the original file)

**Sheet: Sources and checks**

| Sources, assumptions and checks |   |   |   |
|---|---|---|---|
| Where the numbers came from, what we assumed, and proof that nothing was dropped on the way in. |   |   |   |
| Check | Here | Expected | Result |
| Stores in the survey | 412 | 412 | OK |
| Tickets a day, matches the proposal (about 235,000) | 235138 | 235138 | OK |
| Every store has a register system and status we know | 412 | 412 | OK |
| Store customer numbers are unique | 412 | 412 | OK |
| Lines in the batch log | 563 | 563 | OK |
| Nights in the batch log | 42 | 42 | OK |
| Nights left out | 1 | 1 | OK |
| Build hours add up the same on Effort and Cost tabs | 1142.4 | 1142.4 | OK |
| Build cost adds up the same on Effort and Cost tabs | 97165.2 | 97165.2 | OK |
| What-if table at 50% matches the Cost tab | 128843 | 128843 | OK |
| Scheduled build hours match Effort (Integration) | 521.4 | 521.4 | OK |
| Sources |   |   |   |
| Retail Scan Data Proposal, IT-26-041, D. Vandenberg, May 4, 2026 |   |   |   |
| IT Project Evaluation Guide, rev. January 2026 |   |   |   |
| Store POS Survey, March 16 to April 24, 2026 |   |   |   |
| Batch log, March 29 to May 9, 2026 |   |   |   |
| Server Capacity, A. Tucker, May 11, 2026 |   |   |   |
| Load test email, A. Tucker, May 12, 2026 |   |   |   |
| Team open hours and rough hours, F. Carlson, May 11, 2026 |   |   |   |
| ScanBridge quote SB-Q-20617, May 8, 2026. Good through June 30, 2026 |   |   |   |
| Assumptions we made |   |   |   |
| Peak load can land on any night. A month-end can fall on a Friday, so we test the peak against the month-end finish. |   |   |   |
| Onboarding hours cover all 242 stores that could join. Income counts 198. This keeps the plan and the cost on the safe side. |   |   |   |
| Contingency goes on build hours only. Monthly running hours are used as Folake gave them, from release 1 on. |   |   |   |
| All three programs and the owner report are sold to every store that joins, as the proposal says. |   |   |   |
| Dollars are the same for the as-proposed option because the hours are the same on either server. |   |   |   |
| ScanBridge bills on 198 stores, the count for money, so the 200-store minimum applies. |   |   |   |
| The data feed is in the ScanBridge price. They delete data after 25 months and the makers can audit back three years. |   |   |   |
| Work fills open hours in release order. Nobody is booked past open hours in any month. |   |   |   |
| The 10-second gaps between batch jobs are ignored. |   |   |   |
