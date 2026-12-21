# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HD-2291\_scanning\_figures.xlsx

[Open the file](output/HD-2291_scanning_figures.xlsx) · Excel workbook, 226 KB

**Sheet: Summary**

| Scanning prescription slips at intake: figures behind the study |   |   |   |   |   |
|---|---|---|---|---|---|
| HD-2291. Defoor Dental Laboratory, Inc. Every figure on this sheet is pulled from the other sheets. |   |   |   |   |   |
|   | Stay as we are | A, counter scanning | B, copier lease | C, off-site scanning | Where |
| Cash, three years |   |   |   |   |   |
| Paper stays level with the last 12 months | 21386.8 | 14464.2 | 16564.3 | 28898.8 | Cost. B leaves out electrical work, which is not priced. |
| against staying as we are |   | -6922.63 | -4822.54 | 7511.91 | Minus means cheaper than staying. |
| Paper falls 10% a year (about the present pace) | 14179.2 | 14250.9 | 15352.7 | 22384.7 | Paper trend |
| against staying as we are |   | 71.7127 | 1173.49 | 8205.46 |   |
| Paper falls 20% a year | 11061.1 | 14044.1 | 15119.7 | 19651.1 | Paper trend |
| against staying as we are |   | 2983.01 | 4058.56 | 8589.96 |   |
| Paper falls 30% a year | 9831.12 | 13899.8 | 14994.3 | 18516.3 | Paper trend |
| against staying as we are |   | 4068.71 | 5163.23 | 8685.18 |   |
| Overtime |   |   |   |   |   |
| Overtime hours a year, paper level | 109.75 | 0 | 13.079 | 69.3756 | Overtime |
| Mondays with overtime, of 25 in the log | 23 | 0 | 8 | 20 | Overtime |
| Heaviest day, hours of work (11.0 available) | 15.0889 | 10.6868 | 12.8253 | 14.3171 | Overtime |
| Staff time, shown apart from cash |   |   |   |   |   |
| Hours a year on slips | 1041.07 | 264.024 | 566.053 | 847.264 | Staff time |
| Regular hours freed a year, paper level |   | 667.296 | 378.345 | 153.431 | Staff time. Overtime hours are in cash and not repeated here. |
| Value beside it, a year |   | 17616.6 | 9988.32 | 4050.57 | At \$26.40. Not a cash saving. |
| Fit |   |   |   |   |   |
| Checks that fail |   | 0 | 4 | 0 | Fit |
| Checks on this workbook |   |   |   |   |   |
| Cost sheet agrees with Paper trend at level paper | OK |   |   |   |   |
| Log rows add up: paper + digital + VOID | OK |   |   |   | 4,223 + 2,614 + 42 = 6,879 |
| Modelled overtime within 1 hour of timecards, six months | OK |   |   |   | Overtime |
| Quote A one-time total matches the quote | OK |   |   |   | \$2,860.11 |
| Quote B 36-month lease total matches the quote | OK |   |   |   | \$10,506.60 |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Shaded blue figures are the ones to change. Everything else in the workbook follows from them. |   |   |   |
| Item | Value | Unit | Where it comes from |
| Volume |   |   |   |
| Working days a year | 250 | days | Donna. Matches the 250 in the last 12 months. |
| Working days in the case log | 122 | days | Daily sheet |
| First part of the log to fill | 2025-09-16 | date | Cases received before Sep 2 are not in the log, so early September ship counts are short. Through this date the model uses the later daily average. |
| Paper cases a working day | 34.6148 | cases | Log, BOX + PU, cancelled cases included because the slip is handled |
| Digital cases a working day | 21.4262 | cases | Log, DIG |
| Paper cases a year | 8653.69 | cases | Daily rate x 250 |
| Share of paper cases cancelled | 0.0128 |   | Log. These never ship, so they have no close-out. |
| Paper slip lookups a week | 54 | lookups | One week counted, Feb 23 to 27 |
| of which shipped more than 2 weeks ago | 7 | lookups | The only lookups a Fulton portal image could reliably answer (quote C) |
| Sides per paper slip, with anything attached | 1.4228 | sides | Intake copier clicks, Sep to Feb, / 2 copies / paper cases. The 40 trial cases averaged 1.33. |
| Clerks |   |   |   |
| Clerk hours a day for intake, close-out and lookups | 11 | hours | FO-04 section 5: two clerks, about 5.5 hours each |
| Intake clerk, regular hour | 26.4 | \$/hour | Marvin, rates |
| Intake clerk, overtime hour | 33.91 | \$/hour | Marvin, rates |
| Overtime hours a year if we stay as we are | 109.75 | hours | Last 12 months of timecards. The last six months alone, scaled to a year, run about 98. |
| Shortest overtime anyone stays for | 0.25 | hours | Marvin, rates. Modelled overtime is rounded to the quarter hour. |
| Timings per paper case, seconds |   |   |   |
| Unpack and check (same in all four) | 150 | sec | 60 cases timed |
| Key into CrownTrack (same in all four) | 246 | sec | 60 cases timed |
| Today: walk to copier, two copies | 97 | sec | 60 cases timed |
| Today: pan card, attach copy | 54 | sec | 60 cases timed |
| Today: file slip in open-case drawer | 72 | sec | 60 cases timed |
| Today: close-out, pull, staple, refile | 118 | sec | 40 timed |
| Digital case, download, check, key | 276 | sec | 20 timed |
| A: scan and attach | 44 | sec | Trial, 20 cases, Mar 4 |
| A: print label, stick on pan | 20 | sec | Trial, 20 cases, Mar 4 |
| A: close-out | 36 | sec | Trial, 10 tries |
| A: on-screen lookup | 33 | sec | Trial, 10 tries |
| B: walk to copier and scan, per case | 49 | sec | Trial, 4 batches of 5 |
| B: rename and move files, per case | 75 | sec | Trial, 4 batches of 5 |
| B: pan card, per case | 54 | sec | Trial, 4 batches of 5 |
| B: close-out | 38 | sec | Trial, 10 tries |
| B: on-screen lookup | 64 | sec | Trial, 10 tries |
| C: close-out, slip goes in the pickup box | 46 | sec | Estimate, not timed: today's close-out less the time to file a slip in a drawer. |
| C: portal lookup | 64 | sec | Estimate, not timed: same as opening a file from a folder. |
| Today: one lookup | 5 | min | 54 timed, walk to put-back |
| Today's prices |   |   |   |
| Copier service base | 68 | \$/month | Marvin. Month to month. Needed with Stay, A and C for statements, payroll and schedules. |
| Copier meter click | 0.0118 | \$/side | Marvin |
| Copy paper, 5,000 sheets | 47.5 | \$/case | Marvin. Intake copies are one-sided. |
| Intake copier clicks a year | 25468 | clicks | Code 02, last 12 months |
| All other copier clicks a year | 12598 | clicks | Goes on whatever happens with slips |
| Folders, tabs and drawer labels a year | 572.2 | \$/year | Last 12 months, all for slip files |
| Off-site storage minimum | 85 | \$/month | Fulton. Stays in all four: the boxes there are kept 7 years and the minimum covers up to 100 boxes. |
| Retrieval trip | 28 | \$/trip | Marvin |
| Retrieval trips a year, all four choices | 11 | trips | All are for slips over a year old, and old slips are not being scanned. Held level in all four. At most a few hundred dollars could drop out after year 1. |
| Quote A, Larkmoor LS-26-0388 |   |   |   |
| One-time total, with tax | 2860.11 | \$ | Setup, training, 2 scanners, label printer, 3 readers, 8.9% tax on hardware |
| Image Attachment module | 1140 | \$/year | Held 36 months. Can be dropped at any yearly renewal. |
| Roller kits | 116 | \$/year | One per scanner |
| Case labels, roll of 1,000 | 24 | \$/roll | One per paper case, whole rolls. Digital cases keep their pan card. |
| Quote B, Tri-Perimeter TP-11752 |   |   |   |
| Monthly lease, with tax | 291.85 | \$/month | 36 months, cannot be ended early. Includes 3,000 pages a month. |
| Delivery and setup | 275 | \$ | Year 1 |
| Return freight | 195 | \$ | Year 3 |
| Electrical work for a dedicated 20 A circuit | 0 | \$ | NOT PRICED. Left out of the quote and needed. Put the electrician's figure here when you have it. |

… (10 more rows in the original file)

**Sheet: Cost**

| Three-year cash cost, paper level with the last 12 months |   |   |   |   |   |
|---|---|---|---|---|---|
| Today's prices, 250 working days a year. Cash only. Staff time is on its own sheet. |   |   |   |   |   |
| Three years together | Stay as we are | A, counter scanning | B, copier lease | C, off-site scanning | Note |
| One-time charges | 0 | 2860.11 | 470 | 350 | A: setup, training, hardware, tax. B: delivery and return freight, electrical work NOT priced. C: setup. |
| Module, lease or service | 0 | 3768 | 10506.6 | 12871.7 | A: module and rollers. B: lease with tax. C: pickup, portal, scanning, indexing. |
| Case labels | 0 | 648 | 0 | 0 | A: whole rolls, paper cases only. |
| Copier service base | 2448 | 2448 | 0 | 2448 | B takes the present copier away. |
| Copier meter, intake copies | 901.567 | 0 | 0 | 901.567 | Two copies of every slip. Goes away with A and B. |
| Copier meter, everything else | 445.969 | 445.969 | 0 | 445.969 | Statements, payroll, schedules. Inside the 3,000 pages with B. |
| Copy paper, intake copies | 725.838 | 0 | 0 | 725.838 | Other copy paper is the same in all four and is not shown. |
| Folders, tabs, drawer labels | 1716.6 | 0 | 0 | 0 | C is given the benefit of the doubt: it would still need open-case folders. |
| Off-site storage | 3060 | 3060 | 3060 | 3060 | Boxes already at Fulton keep the minimum running. |
| Retrieval trips | 924 | 924 | 924 | 924 | Old slips are not being scanned. |
| Overtime | 11164.9 | 310.135 | 1603.7 | 7171.68 | Year 1 includes one month of changeover overtime for A, B and C. |
| Three-year cash cost | 21386.8 | 14464.2 | 16564.3 | 28898.8 | B also needs an electrician. Price not in hand. |
| Against staying as we are | 0 | -6922.63 | -4822.54 | 7511.91 | Minus means cheaper than staying. |
| First-year cash | 7128.95 | 6934.9 | 5821.89 | 9942.31 |   |
| Years 2 and 3, average a year | 7128.95 | 3764.66 | 5371.21 | 9478.22 |   |
| By year: Stay as we are |   |   |   |   |   |
|   | Year 1 | Year 2 | Year 3 | Total |   |
| One-time charges | 0 | 0 | 0 | 0 |   |
| Module, lease or service | 0 | 0 | 0 | 0 |   |
| Case labels | 0 | 0 | 0 | 0 |   |
| Copier service base | 816 | 816 | 816 | 2448 |   |
| Copier meter, intake copies | 300.522 | 300.522 | 300.522 | 901.567 |   |
| Copier meter, everything else | 148.656 | 148.656 | 148.656 | 445.969 |   |
| Copy paper, intake copies | 241.946 | 241.946 | 241.946 | 725.838 |   |
| Folders, tabs, drawer labels | 572.2 | 572.2 | 572.2 | 1716.6 |   |
| Off-site storage | 1020 | 1020 | 1020 | 3060 |   |
| Retrieval trips | 308 | 308 | 308 | 924 |   |
| Overtime | 3721.62 | 3721.62 | 3721.62 | 11164.9 |   |
| Total | 7128.95 | 7128.95 | 7128.95 | 21386.8 |   |
| By year: A, counter scanning |   |   |   |   |   |
|   | Year 1 | Year 2 | Year 3 | Total |   |
| One-time charges | 2860.11 | 0 | 0 | 2860.11 |   |
| Module, lease or service | 1256 | 1256 | 1256 | 3768 |   |
| Case labels | 216 | 216 | 216 | 648 |   |
| Copier service base | 816 | 816 | 816 | 2448 |   |
| Copier meter, intake copies | 0 | 0 | 0 | 0 |   |
| Copier meter, everything else | 148.656 | 148.656 | 148.656 | 445.969 |   |
| Copy paper, intake copies | 0 | 0 | 0 | 0 |   |
| Folders, tabs, drawer labels | 0 | 0 | 0 | 0 |   |
| Off-site storage | 1020 | 1020 | 1020 | 3060 |   |
| Retrieval trips | 308 | 308 | 308 | 924 |   |
| Overtime | 310.135 | 0 | 0 | 310.135 |   |
| Total | 6934.9 | 3764.66 | 3764.66 | 14464.2 |   |
| By year: B, copier lease |   |   |   |   |   |
|   | Year 1 | Year 2 | Year 3 | Total |   |
| One-time charges | 275 | 0 | 195 | 470 |   |
| Module, lease or service | 3502.2 | 3502.2 | 3502.2 | 10506.6 |   |
| Case labels | 0 | 0 | 0 | 0 |   |
| Copier service base | 0 | 0 | 0 | 0 |   |
| Copier meter, intake copies | 0 | 0 | 0 | 0 |   |
| Copier meter, everything else | 0 | 0 | 0 | 0 |   |
| Copy paper, intake copies | 0 | 0 | 0 | 0 |   |
| Folders, tabs, drawer labels | 0 | 0 | 0 | 0 |   |
| Off-site storage | 1020 | 1020 | 1020 | 3060 |   |
| Retrieval trips | 308 | 308 | 308 | 924 |   |
| Overtime | 716.686 | 443.509 | 443.509 | 1603.7 |   |
| Total | 5821.89 | 5273.71 | 5468.71 | 16564.3 |   |

… (14 more rows in the original file)

**Sheet: Staff time**

| Staff time on the slip, hours a year |   |   |   |   |   |
|---|---|---|---|---|---|
| Clerk hours on the slip only. Unpacking and keying are the same in all four choices and are left out. |   |   |   |   |   |
| Seconds each | Stay as we are | A, counter scanning | B, copier lease | C, off-site scanning | Note |
| Copy or scan the slip | 97 | 44 | 49 | 97 | B includes the walk to the copier. |
| Pan card or pan label | 54 | 20 | 54 | 54 |   |
| Name and move image files | 0 | 0 | 75 | 0 | CrownTrack does this with A. |
| File slip in open-case drawer | 72 | 0 | 0 | 72 |   |
| Close-out after shipping | 118 | 36 | 38 | 46 | C is an estimate, not timed. |
| One lookup | 300 | 33 | 64 | 269.407 | C: 7 lookups in 54 go to the portal, the rest stay in the drawers. |
| Hours a year, paper level with today | Stay as we are | A, counter scanning | B, copier lease | C, off-site scanning | Note |
| Copy or scan the slip | 233.169 | 105.767 | 117.786 | 233.169 |   |
| Pan card or pan label | 129.805 | 48.076 | 129.805 | 129.805 |   |
| Name and move image files | 0 | 0 | 180.285 | 0 |   |
| File slip in open-case drawer | 173.074 | 0 | 0 | 173.074 |   |
| Close-out after shipping | 280.022 | 85.4303 | 90.1765 | 109.161 |   |
| Lookups | 225 | 24.75 | 48 | 202.056 |   |
| Hours a year on slips | 1041.07 | 264.024 | 566.053 | 847.264 |   |
| Hours freed a year, all | 0 | 777.046 | 475.016 | 193.805 | Once settled, from year 2. |
| of which is overtime (already counted in cash) | 0 | 109.75 | 96.671 | 40.3744 | Not counted again below. |
| of which is regular time | 0 | 667.296 | 378.345 | 153.431 | Nobody loses hours. This is time for other work. |
| Regular time freed a working day, hours | 0 | 2.6692 | 1.5134 | 0.6137 |   |
| Regular time freed over three years, hours | 0 | 1946.28 | 1103.51 | 447.506 | Less the changeover month. |
| Value beside it: regular time freed a year | 0 | 17616.6 | 9988.32 | 4050.57 | At \$26.40 an hour. NOT a cash saving and not in any cost total. |

**Sheet: Overtime**

| Overtime test |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Work hours each day from the case log and timings, against the hours the two clerks have. |   |   |   |   |   |   |
| By choice | Stay as we are | A, counter | B, copier lease | C, off-site |   | Note |
| Average Monday, hours of work | 12.5577 | 8.7624 | 10.491 | 11.8177 |   | The clerks have 11.0 hours between them. |
| Heaviest day in the log, hours of work | 15.0889 | 10.6868 | 12.8253 | 14.3171 |   | Monday, Dec 15, 2025: 64 paper and 27 digital cases. |
| Mondays in the log with overtime | 23 | 0 | 8 | 20 |   | Of 25 Mondays. |
| Overtime hours in the log, Mondays | 44.75 | 0 | 5.75 | 29 |   | Modelled. |
| Overtime hours in the log, all days | 48.25 | 0 | 5.75 | 30.5 |   | Modelled. |
| Share of today's overtime left | 1 | 0 | 0.1192 | 0.6321 |   |   |
| Overtime hours a year | 109.75 | 0 | 13.079 | 69.3756 |   | Share left x last 12 months of timecards. |
| of which Mondays, last 12 months | 101.25 |   |   |   |   | Timecards. |
| Does the model match the timecards? |   |   |   |   |   |   |
| Month | Model, Monday | Timecards, Monday | Model, other days | Timecards, other days | Difference, all |   |
| 2025-09-01 | 8.5 | 8.5 | 2.25 | 2 | 0.25 | September other-day overtime was the Tuesday after Labor Day. |
| 2025-10-01 | 7.25 | 7.25 | 0.5 | 0.5 | 0 |   |
| 2025-11-01 | 6 | 6 | 0.75 | 0.75 | 0 |   |
| 2025-12-01 | 8.75 | 8.75 | 0 | 0 | 0 |   |
| 2026-01-01 | 9 | 9 | 0 | 0 | 0 |   |
| 2026-02-01 | 5.25 | 5.25 | 0 | 0 | 0 |   |
| Six months | 44.75 | 44.75 | 3.5 | 3.25 | 0.25 |   |
| How much slack does quote A have? |   |   |   |   |   |   |
| Test | Extra seconds per paper case | OT hours in six months | Heaviest day, hours | OT hours a year | OT cost a year | What it means |
| As timed in the trial | 0 | 0 | 10.6868 | 0 | 0 | No overtime on any of the 122 days. |
| Scanning and labels take half again as long | 32 | 0.25 | 11.2557 | 0.5687 | 19.283 | One day in six months. |
| Pan card still written by hand as well | 54 | 0.75 | 11.6468 | 1.706 | 57.8491 | If the printed label cannot carry due date and shade. One day in six months. |
| Both | 86 | 1.75 | 12.2157 | 3.9806 | 134.981 |   |

**Sheet: Paper trend**

| What happens if paper keeps dropping |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same cost model as the Cost sheet, rerun at lower paper levels, including overtime that goes away by itself. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What paper has done |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   | Earlier | Later | Change | A year |   |   |   |   |   |   |   |   |   |   |
| Intake clicks a day, Mar-Aug v Sep-Feb |   | 105.086 | 98.5 | -0.0627 | -0.1214 |   |   |   |   |   |   |   |   |   |   |
| Paper cases a day, Sep-Nov v Dec-Feb |   | 35.0484 | 34.1667 | -0.0252 | -0.0969 |   |   |   |   |   |   |   |   |   |   |
| Digital cases a day, Sep-Nov v Dec-Feb |   | 20.629 | 22.25 | 0.0786 | 0.3533 |   |   |   |   |   |   |   |   |   |   |
| Overtime hours, Mar-Aug v Sep-Feb |   | 61.75 | 48 | -0.2227 |   |   |   |   |   |   |   |   |   |   |   |
| Year by year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paper falls each year by | Year | Paper level | Paper cases a year | OT in log: Stay | OT in log: A | OT in log: B | OT in log: C | OT hrs/yr: Stay | OT hrs/yr: A | OT hrs/yr: B | OT hrs/yr: C | Cash: Stay | Cash: A | Cash: B | Cash: C |
| 0 | 1 | 1 | 8653.69 | 48.25 | 0 | 5.75 | 30.5 | 109.75 | 9.1458 | 21.1349 | 72.7402 | 7128.95 | 6934.9 | 5821.89 | 9942.31 |
| 0 | 2 | 1 | 8653.69 | 48.25 | 0 | 5.75 | 30.5 | 109.75 | 0 | 13.079 | 69.3756 | 7128.95 | 3764.66 | 5273.71 | 9478.22 |
| 0 | 3 | 1 | 8653.69 | 48.25 | 0 | 5.75 | 30.5 | 109.75 | 0 | 13.079 | 69.3756 | 7128.95 | 3764.66 | 5468.71 | 9478.22 |
| Three years |   |   |   |   |   |   |   | 329.25 | 9.1458 | 47.293 | 211.492 | 21386.8 | 14464.2 | 16564.3 | 28898.8 |
| 0.1 | 1 | 0.9 | 7788.32 | 30 | 0 | 2 | 17 | 68.2383 | 5.6865 | 9.8566 | 41.1326 | 5667.04 | 6793.6 | 5439.44 | 8601.59 |
| 0.1 | 2 | 0.81 | 7009.49 | 17.25 | 0 | 0.75 | 7.5 | 39.237 | 0 | 1.706 | 17.0596 | 4634.78 | 3740.66 | 4888.05 | 7193.27 |
| 0.1 | 3 | 0.729 | 6308.54 | 8 | 0 | 0 | 2.5 | 18.1969 | 0 | 0 | 5.6865 | 3877.37 | 3716.66 | 5025.2 | 6589.79 |
| Three years |   |   |   |   |   |   |   | 125.672 | 5.6865 | 11.5626 | 63.8787 | 14179.2 | 14250.9 | 15352.7 | 22384.7 |
| 0.2 | 1 | 0.8 | 6922.95 | 16.5 | 0 | 0.75 | 6.75 | 37.5311 | 3.1276 | 4.6914 | 17.2017 | 4571.51 | 6682.82 | 5264.28 | 7521.2 |
| 0.2 | 2 | 0.64 | 5538.36 | 1.75 | 0 | 0 | 0.75 | 3.9806 | 0 | 0 | 1.706 | 3347.02 | 3692.66 | 4830.2 | 6215.49 |
| 0.2 | 3 | 0.512 | 4430.69 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3142.6 | 3668.66 | 5025.2 | 5914.4 |
| Three years |   |   |   |   |   |   |   | 41.5117 | 3.1276 | 4.6914 | 18.9077 | 11061.1 | 14044.1 | 15119.7 | 19651.1 |
| 0.3 | 1 | 0.7 | 6057.58 | 5.25 | 0 | 0 | 1.25 | 11.9417 | 0.9951 | 0.9951 | 3.6015 | 3649.53 | 6610.51 | 5138.95 | 6791.11 |
| 0.3 | 2 | 0.49 | 4240.31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3130.67 | 3668.66 | 4830.2 | 5902.47 |
| 0.3 | 3 | 0.343 | 2968.22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3050.92 | 3620.66 | 5025.2 | 5822.72 |
| Three years |   |   |   |   |   |   |   | 11.9417 | 0.9951 | 0.9951 | 3.6015 | 9831.12 | 13899.8 | 14994.3 | 18516.3 |
| Three-year result, A against staying |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paper falls each year by |   |   |   | Cash: Stay | Cash: A | Cash: B, no electrical | Cash: C | A costs more (+) or less (-) | Regular hours freed, A | Extra cash per hour freed |   |   |   |   |   |
| 0 |   |   |   | 21386.8 | 14464.2 | 16564.3 | 28898.8 | -6922.63 | 1946.28 | 0 |   |   |   |   |   |
| 0.1 |   |   |   | 14179.2 | 14250.9 | 15352.7 | 22384.7 | 71.7127 | 1716.95 | 0.0418 |   |   |   |   |   |
| 0.2 |   |   |   | 11061.1 | 14044.1 | 15119.7 | 19651.1 | 2983.01 | 1426.61 | 2.091 |   |   |   |   |   |
| 0.3 |   |   |   | 9831.12 | 13899.8 | 14994.3 | 18516.3 | 4068.71 | 1134.94 | 3.585 |   |   |   |   |   |
| Break-even: a running year for A once the equipment is bought, at a steady paper level |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paper cases a day |   | Paper level | Paper cases a year | OT in log: Stay | OT in log: A | OT in log: B | OT in log: C | OT hrs/yr: Stay | OT hrs/yr: A | OT hrs/yr: B | OT hrs/yr: C | Cash: Stay | Cash: A | Cash: B | Cash: C |
| 34.6148 |   | 1 | 8653.69 | 48.25 | 0 | 5.75 | 30.5 | 109.75 | 0 | 13.079 | 69.3756 | 7128.95 | 3764.66 | 5273.71 | 9478.22 |
| 32.884 |   | 0.95 | 8221 | 39.25 | 0 | 3.75 | 22.75 | 89.2785 | 0 | 8.5298 | 51.7474 | 6407.64 | 3764.66 | 5119.45 | 8746 |
| 31.1533 |   | 0.9 | 7788.32 | 30 | 0 | 2 | 17 | 68.2383 | 0 | 4.5492 | 38.6684 | 5667.04 | 3740.66 | 4984.46 | 8168.03 |
| 29.4225 |   | 0.85 | 7355.64 | 22.75 | 0 | 1 | 12.25 | 51.7474 | 0 | 2.2746 | 27.864 | 5080.71 | 3740.66 | 4907.33 | 7667.2 |
| 27.6918 |   | 0.8 | 6922.95 | 16.5 | 0 | 0.75 | 6.75 | 37.5311 | 0 | 1.706 | 15.3536 | 4571.51 | 3716.66 | 4888.05 | 7108.53 |
| 25.9611 |   | 0.75 | 6490.27 | 10.5 | 0 | 0.25 | 3.75 | 23.8834 | 0 | 0.5687 | 8.5298 | 4081.59 | 3716.66 | 4849.48 | 6742.68 |
| 24.2303 |   | 0.7 | 6057.58 | 5.25 | 0 | 0 | 1.25 | 11.9417 | 0 | 0 | 2.8433 | 3649.53 | 3716.66 | 4830.2 | 6415.4 |
| 22.4996 |   | 0.65 | 5624.9 | 2.25 | 0 | 0 | 0.75 | 5.1179 | 0 | 0 | 1.706 | 3391.01 | 3692.66 | 4830.2 | 6242.38 |
| 20.7689 |   | 0.6 | 5192.21 | 0.75 | 0 | 0 | 0.5 | 1.706 | 0 | 0 | 1.1373 | 3248.19 | 3692.66 | 4830.2 | 6088.64 |
| 17.3074 |   | 0.5 | 4326.84 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3136.09 | 3668.66 | 4830.2 | 5907.89 |
| Minus means A is cheaper than staying. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paper level 100% is the last 12 months for copier clicks and overtime, and the September to February case log for case counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Folders are held level as paper drops. Every lost paper case is keyed as a digital one; change that share in Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overtime is worked out day by day: the 122 logged days are rerun at each paper level. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fit**

| Does the equipment fit |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Need against have. Sizes from the quotes and the front office plan, sheet IT-FO-1. |   |   |   |   |   |   |
| Choice and place | Check | Need | Have | Spare | Result | Note |
| A, gap between stations | Width, scanner 1 and label printer, in. | 17.7 | 20 | 2.3 | Fits | Tight but fits. The 20 in. gap is clear now. |
| A, east end of counter | Width, scanner 2, in. | 12.3 | 32 | 19.7 | Fits |   |
| A, counter | Depth, scanner with trays open, in. | 22 | 30 | 8 | Fits |   |
| A, under wall shelf | Height, scanner with trays open, in. | 17 | 20 | 3 | Fits |   |
| A, counter | Outlet positions: 2 scanners, label printer, hub | 4 | 4 | 0 | Fits | Uses every position left at the counter. No power left there for anything else. |
| A, Station 1 PC | USB-A: scanner, label printer, reader | 3 | 8 | 5 | Fits | PC has 2 free. One of the two 7-port powered hubs on the IT shelf covers it. |
| A, Station 2 PC | USB-A: scanner, reader | 2 | 2 | 0 | Fits | Straight into the PC. |
| A, shipping PC | USB-A: reader | 1 | 3 | 2 | Fits |   |
| A, server | CrownTrack version | 9.2 | 9.4 | 0.2 | Fits |   |
| A, server | Images, three years, GB | 6.7974 | 1126.4 | 1119.6 | Fits | Well under 1% of the free disk. |
| A, cloud backup | Images, three years, GB | 6.7974 | 1126.4 | 1119.6 | Fits | Inside the present 2 TB plan. |
| A, licenses | Scan users: Judy, Melissa, Yolanda, shipping | 4 | 5 | 1 | Fits | Viewers are not limited. |
| B, alcove | Width, machine with finisher, in. | 41 | 40 | -1 | Does not fit | Alcove walls are fixed. |
| B, alcove | Width to run and service, in. | 45 | 40 | -5 | Does not fit |   |
| B, alcove | Circuit, amps (dedicated) | 20 | 15 | -5 | Does not fit | Alcove has its own circuit but it is 15 A. |
| B, south wall by File 4 | Width to run and service, in. | 45 | 48 | 3 | Fits | The only other wall with room: between File 4 and the alcove. |
| B, south wall by File 4 | Dedicated 20 A circuits within 6 ft | 1 | 0 | -1 | Does not fit | The outlet there is 20 A but shared with the lobby. Electrician needed, no price in the quote. |
| B, south wall by File 4 | Wired jack, cable run in ft | 8 | 10 | 2 | Fits | Estimate off the plan, around the empty alcove to its jack. There is no jack on the south wall itself. |
| B, any place | Black and white pages a month | 1049.83 | 3000 | 1950.17 | Fits | Slips are scanned, not copied. |
| C, portal | Named users: 2 clerks, Yolanda, Marvin, Donna, Raul, 4 bench groups | 10 | 10 | 0 | Fits | One login per bench group. FO-04 asks for individual logins, so this may fall short. |

**Sheet: Daily**

| Daily work hours, Sep 2, 2025 to Feb 27, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case counts come from the Case log sheet. VOID numbers carry no RX\_IN code and drop out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Weekday | Paper in | Digital in | Paper shipped (log) | Close-outs used | Hours: Stay | Hours: A | Hours: B | Hours: C | OT: Stay | OT: A | OT: B | OT: C |
| 2025-09-02 | Tue | 53 | 27 | 0 | 34.1622 | 13.2028 | 9.2828 | 11.0732 | 12.4278 | 2.25 | 0 | 0 | 1.5 |
| 2025-09-03 | Wed | 38 | 24 | 0 | 34.1622 | 10.3936 | 7.1362 | 8.4515 | 9.6186 | 0 | 0 | 0 | 0 |
| 2025-09-04 | Thu | 27 | 23 | 0 | 34.1622 | 8.4256 | 5.654 | 6.6209 | 7.6506 | 0 | 0 | 0 | 0 |
| 2025-09-05 | Fri | 28 | 24 | 1 | 34.1622 | 8.6742 | 5.8584 | 6.857 | 7.8992 | 0 | 0 | 0 | 0 |
| 2025-09-08 | Mon | 54 | 22 | 3 | 34.1622 | 12.9914 | 9.0273 | 10.8493 | 12.2164 | 2 | 0 | 0 | 1.25 |
| 2025-09-09 | Tue | 31 | 24 | 3 | 34.1622 | 9.19 | 6.2417 | 7.3354 | 8.415 | 0 | 0 | 0 | 0 |
| 2025-09-10 | Wed | 43 | 13 | 10 | 34.1622 | 10.41 | 6.9317 | 8.4054 | 9.635 | 0 | 0 | 0 | 0 |
| 2025-09-11 | Thu | 37 | 17 | 17 | 34.1622 | 9.685 | 6.4717 | 7.7554 | 8.91 | 0 | 0 | 0 | 0 |
| 2025-09-12 | Fri | 29 | 22 | 42 | 34.1622 | 8.6928 | 5.8328 | 6.8632 | 7.9178 | 0 | 0 | 0 | 0 |
| 2025-09-15 | Mon | 60 | 13 | 33 | 34.1622 | 13.3331 | 9.104 | 11.1159 | 12.5581 | 2.25 | 0 | 0 | 1.5 |
| 2025-09-16 | Tue | 38 | 25 | 41 | 34.1622 | 10.4703 | 7.2128 | 8.5282 | 9.6953 | 0 | 0 | 0 | 0 |
| 2025-09-17 | Wed | 26 | 17 | 38 | 38 | 7.9194 | 5.1046 | 6.042 | 7.0677 | 0 | 0 | 0 | 0 |
| 2025-09-18 | Thu | 22 | 25 | 41 | 41 | 7.9433 | 5.2368 | 6.0492 | 7.0316 | 0 | 0 | 0 | 0 |
| 2025-09-19 | Fri | 28 | 17 | 34 | 34 | 8.1322 | 5.3201 | 6.3187 | 7.3604 | 0 | 0 | 0 | 0 |
| 2025-09-22 | Mon | 57 | 22 | 36 | 36 | 13.5675 | 9.429 | 11.347 | 12.7557 | 2.5 | 0 | 0.25 | 1.75 |
| 2025-09-23 | Tue | 33 | 29 | 43 | 43 | 10.2069 | 6.969 | 8.1309 | 9.2552 | 0 | 0 | 0 | 0 |
| 2025-09-24 | Wed | 32 | 20 | 32 | 32 | 8.9844 | 6.0412 | 7.1653 | 8.2527 | 0 | 0 | 0 | 0 |
| 2025-09-25 | Thu | 28 | 18 | 41 | 41 | 8.4383 | 5.4668 | 6.4692 | 7.5266 | 0 | 0 | 0 | 0 |
| 2025-09-26 | Fri | 29 | 17 | 34 | 34 | 8.3042 | 5.4479 | 6.4781 | 7.5324 | 0 | 0 | 0 | 0 |
| 2025-09-29 | Mon | 52 | 28 | 24 | 24 | 12.7744 | 9.1301 | 10.8831 | 12.2027 | 1.75 | 0 | 0 | 1.25 |
| 2025-09-30 | Tue | 41 | 18 | 31 | 31 | 10.3458 | 7.0279 | 8.4364 | 9.6341 | 0 | 0 | 0 | 0 |
| 2025-10-01 | Wed | 26 | 17 | 46 | 46 | 8.1817 | 5.1846 | 6.1264 | 7.1699 | 0 | 0 | 0 | 0 |
| 2025-10-02 | Thu | 27 | 14 | 32 | 32 | 7.6647 | 4.9423 | 5.9081 | 6.9329 | 0 | 0 | 0 | 0 |
| 2025-10-03 | Fri | 28 | 9 | 28 | 28 | 7.3222 | 4.6468 | 5.642 | 6.6704 | 0 | 0 | 0 | 0 |
| 2025-10-06 | Mon | 60 | 22 | 36 | 36 | 14.0833 | 9.8123 | 11.8253 | 13.2716 | 3 | 0 | 0.75 | 2.25 |
| 2025-10-07 | Tue | 31 | 27 | 31 | 31 | 9.3164 | 6.4401 | 7.532 | 8.6046 | 0 | 0 | 0 | 0 |
| 2025-10-08 | Wed | 33 | 19 | 29 | 29 | 8.9814 | 6.0623 | 7.2164 | 8.3096 | 0 | 0 | 0 | 0 |
| 2025-10-09 | Thu | 34 | 26 | 50 | 50 | 10.3783 | 6.9368 | 8.1342 | 9.2866 | 0 | 0 | 0 | 0 |
| 2025-10-10 | Fri | 24 | 15 | 44 | 44 | 7.6189 | 4.7557 | 5.6331 | 6.6471 | 0 | 0 | 0 | 0 |
| 2025-10-13 | Mon | 57 | 17 | 26 | 26 | 12.8564 | 8.9457 | 10.8581 | 12.2446 | 1.75 | 0 | 0 | 1.25 |
| 2025-10-14 | Tue | 29 | 24 | 36 | 36 | 8.9064 | 6.0046 | 7.0359 | 8.0946 | 0 | 0 | 0 | 0 |
| 2025-10-15 | Wed | 24 | 20 | 32 | 32 | 7.6089 | 5.019 | 5.8898 | 6.8771 | 0 | 0 | 0 | 0 |
| 2025-10-16 | Thu | 33 | 17 | 45 | 45 | 9.3525 | 6.069 | 7.232 | 8.3607 | 0 | 0 | 0 | 0 |
| 2025-10-17 | Fri | 27 | 11 | 28 | 28 | 7.3036 | 4.6723 | 5.6359 | 6.6518 | 0 | 0 | 0 | 0 |
| 2025-10-20 | Mon | 26 | 22 | 35 | 35 | 8.2044 | 5.4579 | 6.3937 | 7.4127 | 0 | 0 | 0 | 0 |
| 2025-10-21 | Tue | 31 | 16 | 31 | 31 | 8.4731 | 5.5968 | 6.6887 | 7.7613 | 0 | 0 | 0 | 0 |
| 2025-10-22 | Wed | 42 | 24 | 45 | 45 | 11.4367 | 7.7557 | 9.2037 | 10.4449 | 0.5 | 0 | 0 | 0 |
| 2025-10-23 | Thu | 24 | 16 | 40 | 40 | 7.5644 | 4.7923 | 5.6676 | 6.6727 | 0 | 0 | 0 | 0 |
| 2025-10-24 | Fri | 21 | 12 | 22 | 22 | 6.1519 | 3.9223 | 4.6926 | 5.6202 | 0 | 0 | 0 | 0 |
| 2025-10-27 | Mon | 53 | 35 | 25 | 25 | 13.5158 | 9.8046 | 11.5898 | 12.9241 | 2.5 | 0 | 0.5 | 2 |
| 2025-10-28 | Tue | 32 | 17 | 33 | 33 | 8.7872 | 5.8212 | 6.9459 | 8.0354 | 0 | 0 | 0 | 0 |
| 2025-10-29 | Wed | 42 | 22 | 26 | 26 | 10.6606 | 7.4123 | 8.8498 | 10.0488 | 0 | 0 | 0 | 0 |
| 2025-10-30 | Thu | 36 | 17 | 31 | 31 | 9.4094 | 6.3123 | 7.5626 | 8.6977 | 0 | 0 | 0 | 0 |
| 2025-10-31 | Fri | 18 | 19 | 24 | 24 | 6.2383 | 4.0957 | 4.772 | 5.6666 | 0 | 0 | 0 | 0 |
| 2025-11-03 | Mon | 49 | 21 | 42 | 42 | 12.3119 | 8.3901 | 10.0581 | 11.3802 | 1.25 | 0 | 0 | 0.5 |
| 2025-11-04 | Tue | 39 | 21 | 30 | 30 | 10.1992 | 6.9923 | 8.337 | 9.5074 | 0 | 0 | 0 | 0 |
| 2025-11-05 | Wed | 25 | 24 | 36 | 36 | 8.2186 | 5.4934 | 6.3981 | 7.4068 | 0 | 0 | 0 | 0 |
| 2025-11-06 | Thu | 22 | 20 | 40 | 40 | 7.5272 | 4.8434 | 5.6553 | 6.6354 | 0 | 0 | 0 | 0 |
| 2025-11-07 | Fri | 27 | 22 | 27 | 27 | 8.1142 | 5.5057 | 6.4687 | 7.4824 | 0 | 0 | 0 | 0 |
| 2025-11-10 | Mon | 43 | 24 | 38 | 38 | 11.3792 | 7.8134 | 9.2892 | 10.5274 | 0.5 | 0 | 0 | 0 |
| 2025-11-11 | Tue | 32 | 24 | 25 | 25 | 9.0617 | 6.2779 | 7.3981 | 8.4699 | 0 | 0 | 0 | 0 |
| 2025-11-12 | Wed | 33 | 18 | 33 | 33 | 9.0358 | 6.0257 | 7.182 | 8.2841 | 0 | 0 | 0 | 0 |
| 2025-11-13 | Thu | 32 | 23 | 33 | 33 | 9.2472 | 6.2812 | 7.4059 | 8.4954 | 0 | 0 | 0 | 0 |
| 2025-11-14 | Fri | 23 | 23 | 34 | 34 | 7.7325 | 5.1412 | 5.9814 | 6.9607 | 0 | 0 | 0 | 0 |
| 2025-11-17 | Mon | 51 | 19 | 36 | 36 | 12.3058 | 8.4323 | 10.1603 | 11.4941 | 1.25 | 0 | 0 | 0.5 |
| 2025-11-18 | Tue | 31 | 18 | 24 | 24 | 8.3969 | 5.6801 | 6.7681 | 7.8252 | 0 | 0 | 0 | 0 |
| 2025-11-19 | Wed | 31 | 23 | 32 | 32 | 9.0425 | 6.1434 | 7.2359 | 8.3107 | 0 | 0 | 0 | 0 |

… (66 more rows in the original file)

**Sheet: Timings**

| Timings and trials |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from intake\_timing.xlsx. Seconds unless marked minutes. Averages are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Intake, paper (60 cases) |   |   |   |   |   | Intake, digital (20) |   | Close-out (40) |   | Lookups, week of Feb 23 (54) |   |   | Trial, counter scanner (20) |   |   |
| Date | 1 Unpack and check | 2 Key | 3 Copy slip | 4 Pan card, attach copy | 5 File in open drawer | Date | Download, check, key | Ship date | 6 Pull, staple, refile | Date | Where the case was | Minutes | Date | Sides | Scan and attach |
| 2026-02-23 | 168 | 179 | 96 | 62 | 59 | 2026-02-23 | 267 | 2026-02-23 | 108 | 2026-02-23 | Open | 4.5 | 2026-03-04 | 1 | 39 |
| 2026-02-23 | 124 | 233 | 105 | 69 | 96 | 2026-02-23 | 216 | 2026-02-23 | 105 | 2026-02-23 | Open | 4.5 | 2026-03-04 | 1 | 41 |
| 2026-02-23 | 295 | 234 | 130 | 47 | 64 | 2026-02-23 | 214 | 2026-02-23 | 168 | 2026-02-23 | Shipped, under 2 weeks | 2 | 2026-03-04 | 1 | 33 |
| 2026-02-23 | 91 | 469 | 77 | 57 | 56 | 2026-02-23 | 246 | 2026-02-23 | 161 | 2026-02-23 | Open | 9.5 | 2026-03-04 | 3 | 39 |
| 2026-02-23 | 180 | 202 | 95 | 54 | 60 | 2026-02-24 | 234 | 2026-02-23 | 114 | 2026-02-23 | Shipped, under 2 weeks | 5.5 | 2026-03-04 | 1 | 38 |
| 2026-02-23 | 142 | 342 | 92 | 53 | 83 | 2026-02-24 | 291 | 2026-02-23 | 152 | 2026-02-23 | Shipped, under 2 weeks | 3 | 2026-03-04 | 3 | 70 |
| 2026-02-23 | 133 | 266 | 62 | 50 | 52 | 2026-02-24 | 289 | 2026-02-23 | 95 | 2026-02-23 | Shipped, over 2 weeks | 2.5 | 2026-03-04 | 1 | 38 |
| 2026-02-23 | 204 | 229 | 84 | 63 | 111 | 2026-02-24 | 226 | 2026-02-23 | 124 | 2026-02-23 | Open | 7 | 2026-03-04 | 1 | 33 |
| 2026-02-23 | 86 | 266 | 69 | 62 | 68 | 2026-02-25 | 211 | 2026-02-24 | 126 | 2026-02-23 | Open | 3.5 | 2026-03-04 | 1 | 42 |
| 2026-02-23 | 110 | 262 | 100 | 40 | 75 | 2026-02-25 | 372 | 2026-02-24 | 138 | 2026-02-23 | Shipped, over 2 weeks | 3 | 2026-03-04 | 1 | 62 |
| 2026-02-23 | 143 | 233 | 94 | 47 | 128 | 2026-02-25 | 251 | 2026-02-24 | 60 | 2026-02-23 | Open | 3 | 2026-03-04 | 2 | 37 |
| 2026-02-23 | 250 | 219 | 104 | 53 | 123 | 2026-02-25 | 175 | 2026-02-24 | 112 | 2026-02-23 | Open | 3 | 2026-03-04 | 1 | 42 |
| 2026-02-24 | 152 | 211 | 103 | 63 | 57 | 2026-02-26 | 285 | 2026-02-24 | 86 | 2026-02-23 | Open | 5 | 2026-03-04 | 1 | 30 |
| 2026-02-24 | 194 | 210 | 69 | 57 | 55 | 2026-02-26 | 401 | 2026-02-24 | 117 | 2026-02-23 | Open | 6 | 2026-03-04 | 1 | 48 |
| 2026-02-24 | 84 | 256 | 98 | 64 | 61 | 2026-02-26 | 323 | 2026-02-24 | 118 | 2026-02-24 | Open | 6 | 2026-03-04 | 1 | 47 |
| 2026-02-24 | 102 | 227 | 108 | 52 | 71 | 2026-02-26 | 392 | 2026-02-24 | 164 | 2026-02-24 | Shipped, over 2 weeks | 5.5 | 2026-03-04 | 1 | 52 |
| 2026-02-24 | 198 | 315 | 120 | 49 | 96 | 2026-02-27 | 213 | 2026-02-25 | 138 | 2026-02-24 | Open | 4 | 2026-03-04 | 1 | 46 |
| 2026-02-24 | 122 | 356 | 98 | 56 | 53 | 2026-02-27 | 246 | 2026-02-25 | 138 | 2026-02-24 | Shipped, under 2 weeks | 5.5 | 2026-03-04 | 1 | 54 |
| 2026-02-24 | 145 | 232 | 85 | 71 | 67 | 2026-02-27 | 448 | 2026-02-25 | 125 | 2026-02-24 | Open | 3.5 | 2026-03-04 | 1 | 53 |
| 2026-02-24 | 184 | 216 | 103 | 48 | 45 | 2026-02-27 | 220 | 2026-02-25 | 192 | 2026-02-24 | Open | 8.5 | 2026-03-04 | 1 | 36 |
| 2026-02-24 | 78 | 350 | 131 | 50 | 104 |   |   | 2026-02-25 | 94 | 2026-02-24 | Open | 4 |   |   |   |
| 2026-02-24 | 104 | 231 | 103 | 47 | 98 |   |   | 2026-02-25 | 126 | 2026-02-24 | Open | 6 |   |   |   |
| 2026-02-24 | 144 | 251 | 68 | 53 | 36 |   |   | 2026-02-25 | 84 | 2026-02-24 | Open | 3 | Counter scanner, other times |   |   |
| 2026-02-24 | 93 | 210 | 109 | 66 | 71 |   |   | 2026-02-25 | 186 | 2026-02-24 | Shipped, under 2 weeks | 6.5 | Try | Close-out | On-screen lookup |
| 2026-02-25 | 119 | 245 | 99 | 54 | 62 |   |   | 2026-02-26 | 85 | 2026-02-24 | Open | 4.5 | 1 | 38 | 29 |
| 2026-02-25 | 146 | 347 | 98 | 52 | 70 |   |   | 2026-02-26 | 168 | 2026-02-25 | Open | 5.5 | 2 | 39 | 32 |
| 2026-02-25 | 121 | 308 | 90 | 50 | 72 |   |   | 2026-02-26 | 60 | 2026-02-25 | Shipped, over 2 weeks | 6 | 3 | 41 | 24 |
| 2026-02-25 | 137 | 170 | 99 | 43 | 66 |   |   | 2026-02-26 | 155 | 2026-02-25 | Open | 5.5 | 4 | 35 | 36 |
| 2026-02-25 | 150 | 183 | 100 | 51 | 77 |   |   | 2026-02-26 | 71 | 2026-02-25 | Shipped, under 2 weeks | 5.5 | 5 | 46 | 35 |
| 2026-02-25 | 221 | 209 | 71 | 30 | 63 |   |   | 2026-02-26 | 124 | 2026-02-25 | Open | 6 | 6 | 38 | 27 |
| 2026-02-25 | 238 | 215 | 117 | 57 | 100 |   |   | 2026-02-26 | 143 | 2026-02-25 | Open | 4 | 7 | 41 | 28 |
| 2026-02-25 | 132 | 291 | 92 | 48 | 92 |   |   | 2026-02-26 | 111 | 2026-02-25 | Open | 5.5 | 8 | 28 | 39 |
| 2026-02-25 | 115 | 124 | 95 | 60 | 36 |   |   | 2026-02-27 | 84 | 2026-02-25 | Shipped, under 2 weeks | 5 | 9 | 28 | 39 |
| 2026-02-25 | 194 | 347 | 90 | 54 | 91 |   |   | 2026-02-27 | 63 | 2026-02-25 | Open | 3 | 10 | 26 | 41 |
| 2026-02-25 | 173 | 167 | 133 | 54 | 69 |   |   | 2026-02-27 | 91 | 2026-02-25 | Shipped, under 2 weeks | 8.5 |   |   |   |
| 2026-02-25 | 160 | 322 | 123 | 46 | 46 |   |   | 2026-02-27 | 90 | 2026-02-26 | Open | 5 |   |   |   |
| 2026-02-26 | 113 | 162 | 135 | 66 | 60 |   |   | 2026-02-27 | 156 | 2026-02-26 | Open | 5 | Trial, copier scan (4 batches) |   |   |
| 2026-02-26 | 180 | 222 | 92 | 64 | 75 |   |   | 2026-02-27 | 97 | 2026-02-26 | Shipped, under 2 weeks | 4 | Batch | Cases | Scan batch |
| 2026-02-26 | 193 | 305 | 72 | 42 | 95 |   |   | 2026-02-27 | 103 | 2026-02-26 | Open | 5 | 1 | 5 | 262 |
| 2026-02-26 | 86 | 238 | 92 | 55 | 98 |   |   | 2026-02-27 | 88 | 2026-02-26 | Open | 5.5 | 2 | 5 | 241 |
| 2026-02-26 | 201 | 334 | 125 | 74 | 59 |   |   |   |   | 2026-02-26 | Open | 5.5 | 3 | 5 | 229 |
| 2026-02-26 | 145 | 469 | 129 | 56 | 63 |   |   |   |   | 2026-02-26 | Shipped, under 2 weeks | 6.5 | 4 | 5 | 248 |
| 2026-02-26 | 118 | 202 | 81 | 45 | 95 |   |   |   |   | 2026-02-26 | Open | 2.5 |   |   |   |
| 2026-02-26 | 92 | 176 | 129 | 37 | 69 |   |   |   |   | 2026-02-26 | Open | 9.5 |   |   |   |
| 2026-02-26 | 134 | 166 | 71 | 72 | 60 |   |   |   |   | 2026-02-26 | Open | 7 | Copier scan, other times |   |   |
| 2026-02-26 | 145 | 150 | 96 | 42 | 36 |   |   |   |   | 2026-02-27 | Open | 4.5 | Try | Close-out | On-screen lookup |
| 2026-02-26 | 133 | 217 | 100 | 36 | 80 |   |   |   |   | 2026-02-27 | Shipped, over 2 weeks | 4.5 | 1 | 42 | 69 |
| 2026-02-26 | 103 | 145 | 135 | 67 | 74 |   |   |   |   | 2026-02-27 | Open | 3.5 | 2 | 31 | 61 |
| 2026-02-27 | 104 | 123 | 65 | 60 | 59 |   |   |   |   | 2026-02-27 | Open | 3 | 3 | 41 | 89 |
| 2026-02-27 | 183 | 194 | 71 | 55 | 66 |   |   |   |   | 2026-02-27 | Open | 6 | 4 | 32 | 47 |
| 2026-02-27 | 150 | 381 | 58 | 58 | 41 |   |   |   |   | 2026-02-27 | Shipped, over 2 weeks | 8.5 | 5 | 42 | 60 |
| 2026-02-27 | 162 | 255 | 78 | 53 | 78 |   |   |   |   | 2026-02-27 | Open | 4 | 6 | 44 | 52 |
| 2026-02-27 | 179 | 160 | 62 | 60 | 102 |   |   |   |   | 2026-02-27 | Shipped, over 2 weeks | 5.5 | 7 | 50 | 64 |
| 2026-02-27 | 183 | 181 | 106 | 55 | 93 |   |   |   |   | 2026-02-27 | Shipped, under 2 weeks | 1.5 | 8 | 34 | 67 |
| 2026-02-27 | 250 | 300 | 75 | 56 | 51 |   |   |   |   |   |   |   | 9 | 31 | 64 |
| 2026-02-27 | 145 | 250 | 83 | 54 | 53 |   |   |   |   |   |   |   | 10 | 33 | 67 |

… (4 more rows and more columns in the original file)

**Sheet: Actuals**

| Last 12 months of paper costs and overtime |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from front\_office\_costs.xlsx. Charges are formulas on the rates in Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Working days | Copier service | Intake clicks (code 02) | All other clicks | Meter charge | Copy paper, intake | Folders, tabs, labels | Off-site storage | Retrieval trips | Retrieval charge | OT hours, Monday | OT hours, other days | OT cost |
| 2025-03-01 | 21 | 68 | 2275 | 1069 | 39.46 | 21.61 | 0 | 85 | 1 | 28 | 8 | 0.75 | 296.71 |
| 2025-04-01 | 22 | 68 | 2289 | 1101 | 40 | 21.75 | 148.6 | 85 | 0 | 0 | 7 | 0.75 | 262.8 |
| 2025-05-01 | 21 | 68 | 2304 | 1055 | 39.64 | 21.89 | 0 | 85 | 2 | 56 | 8.75 | 2.5 | 381.49 |
| 2025-06-01 | 21 | 68 | 2228 | 1067 | 38.88 | 21.17 | 0 | 85 | 1 | 28 | 11.25 | 1.25 | 423.88 |
| 2025-07-01 | 22 | 68 | 2230 | 939 | 37.39 | 21.19 | 131.25 | 85 | 1 | 28 | 14 | 0 | 474.74 |
| 2025-08-01 | 21 | 68 | 2125 | 1061 | 37.59 | 20.19 | 0 | 85 | 0 | 0 | 7.5 | 0 | 254.33 |
| 2025-09-01 | 21 | 68 | 2247 | 967 | 37.93 | 21.35 | 0 | 85 | 1 | 28 | 8.5 | 2 | 356.06 |
| 2025-10-01 | 23 | 68 | 2107 | 1058 | 37.35 | 20.02 | 152.4 | 85 | 2 | 56 | 7.25 | 0.5 | 262.8 |
| 2025-11-01 | 18 | 68 | 1737 | 1094 | 33.41 | 16.5 | 0 | 85 | 0 | 0 | 6 | 0.75 | 228.89 |
| 2025-12-01 | 20 | 68 | 1924 | 958 | 34.01 | 18.28 | 0 | 85 | 1 | 28 | 8.75 | 0 | 296.71 |
| 2026-01-01 | 20 | 68 | 2090 | 1046 | 37 | 19.86 | 139.95 | 85 | 1 | 28 | 9 | 0 | 305.19 |
| 2026-02-01 | 20 | 68 | 1912 | 1183 | 36.52 | 18.16 | 0 | 85 | 1 | 28 | 5.25 | 0 | 178.03 |
| Total | 250 | 816 | 25468 | 12598 | 449.18 | 241.97 | 572.2 | 1020 | 11 | 308 | 101.25 | 8.5 | 3721.63 |

**Sheet: Case log**

| Case log |   |   |   |   |
|---|---|---|---|---|
| Columns used from case\_log\_2025-09\_to\_2026-02.csv. All 6,879 rows. |   |   |   |   |
| CASE\_NO | RECV\_DATE | RX\_IN | SHIP\_DATE | STATUS |
| 211510 | 2025-09-02 | DIG | 2025-09-10 | SHIP |
| 211511 | 2025-09-02 | DIG | 2025-09-09 | SHIP |
| 211512 | 2025-09-02 | DIG | 2025-09-11 | SHIP |
| 211513 | 2025-09-02 | BOX | 2025-09-11 | SHIP |
| 211514 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211515 | 2025-09-02 | DIG | 2025-09-10 | SHIP |
| 211516 | 2025-09-02 | DIG | 2025-09-15 | SHIP |
| 211517 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211518 | 2025-09-02 | PU | 2025-09-12 | SHIP |
| 211519 | 2025-09-02 | BOX | 2025-09-11 | SHIP |
| 211520 | 2025-09-02 | DIG | 2025-09-12 | SHIP |
| 211521 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211522 | 2025-09-02 | BOX | 2025-09-08 | SHIP |
| 211523 | 2025-09-02 | PU | 2025-09-15 | SHIP |
| 211524 | 2025-09-02 | PU | 2025-09-11 | SHIP |
| 211525 | 2025-09-02 | DIG | 2025-09-12 | SHIP |
| 211526 | 2025-09-02 | PU | 2025-09-08 | SHIP |
| 211527 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211528 | 2025-09-02 | BOX | 2025-09-11 | SHIP |
| 211529 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211530 | 2025-09-02 | BOX | 2025-09-05 | SHIP |
| 211531 | 2025-09-02 | BOX | 2025-09-11 | SHIP |
| 211532 | 2025-09-02 | PU | 2025-09-10 | SHIP |
| 211533 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211534 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211535 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211536 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211537 | 2025-09-02 | BOX | 2025-09-16 | SHIP |
| 211538 | 2025-09-02 | BOX | 2025-09-10 | SHIP |
| 211539 | 2025-09-02 | BOX | 2025-09-10 | SHIP |
| 211540 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211541 | 2025-09-02 | DIG | 2025-09-11 | SHIP |
| 211542 | 2025-09-02 | DIG | 2025-09-11 | SHIP |
| 211543 | 2025-09-02 | PU | 2025-09-10 | SHIP |
| 211544 | 2025-09-02 | DIG | 2025-09-12 | SHIP |
| 211545 | 2025-09-02 | BOX | 2025-09-16 | SHIP |
| 211546 | 2025-09-02 | DIG | 2025-09-12 | SHIP |
| 211547 | 2025-09-02 | BOX | 2025-09-10 | SHIP |
| 211548 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211549 | 2025-09-02 | BOX | 2025-09-11 | SHIP |
| 211550 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211551 | 2025-09-02 | BOX | 2025-09-15 | SHIP |
| 211552 | 2025-09-02 | BOX | 2025-09-15 | SHIP |
| 211553 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211554 | 2025-09-02 | PU | 2025-09-11 | SHIP |
| 211555 | 2025-09-02 | PU | 2025-09-11 | SHIP |
| 211556 | 2025-09-02 | DIG | 2025-09-12 | SHIP |
| 211557 | 2025-09-02 | BOX | 2025-09-11 | SHIP |
| 211558 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211559 | 2025-09-02 | BOX | 2025-09-16 | SHIP |
| 211560 | 2025-09-02 | DIG | 2025-09-12 | SHIP |
| 211561 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211562 | 2025-09-02 | BOX | 2025-09-12 | SHIP |
| 211563 | 2025-09-02 | BOX | 2025-09-11 | SHIP |
| 211564 | 2025-09-02 | DIG | 2025-09-11 | SHIP |
| 211565 | 2025-09-02 | DIG | 2025-09-12 | SHIP |
| 211566 | 2025-09-02 | BOX | 2025-09-15 | SHIP |

… (6,822 more rows in the original file)

## HD-2291\_slip\_scanning\_study.docx

[Open the file](output/HD-2291_slip_scanning_study.docx) · Word document, 1.1 MB

Feasibility study for Donna Schmidt, General Manager. Managers' meeting, Monday, March 23, 2026.  
Work order HD-2291, requested by Yolanda Moore.

#### Recommendation

**Take quote A.** Larkmoor's module lets the clerks scan each slip at the intake counter and attaches the image to the case in CrownTrack. Larkmoor's charges are \$4,332 in the first year, then about \$1,470 a year. The module can be dropped at any yearly renewal.

**The case for it is time and overtime. It is not a sure cash saving.**

- **Cash:** if paper stays level, A costs \$6,923 less than staying over three years. Paper has been falling about 10% a year, though, and at that pace the two come out even (A is \$72 more). If paper falls 20% a year, A costs about \$3,000 more.

- **Monday overtime:** yes, it would go away. Rerun with the trial timings, none of the 122 days in the case log goes over the clerks' hours.

- **Staff time:** about 667 regular hours a year come free, or 2.7 hours a working day, on top of the overtime. Slip questions take half a minute on a screen instead of a five-minute walk.

- **Fit:** A fits the counter, the power and the PCs we have. The quote B copier is too wide for the copier alcove. Quote C only scans after a case has shipped, and most questions come before that.

Table 1. The four choices

|                                             | **Stay as we are** | **A, counter scanning** | **B, copier lease**        | **C, off-site scanning** |
|---------------------------------------------|--------------------|-------------------------|----------------------------|--------------------------|
| **Three-year cash, paper level**            | **\$21,387**       | **\$14,464**            | **\$16,564\***             | **\$28,899**             |
| **Three-year cash, paper falls 10% a year** | **\$14,179**       | **\$14,251**            | **\$15,353\***             | **\$22,385**             |
| Three-year cash, paper falls 20% a year     | \$11,061           | \$14,044                | \$15,120\*                 | \$19,651                 |
| Overtime hours a year, paper level          | 110                | 0                       | 13                         | 69                       |
| Mondays with overtime, of 25 in the log     | 23                 | 0                       | 8                          | 20                       |
| Regular hours freed a year, paper level     | none               | 667                     | 378                        | 153                      |
| Fits the front office                       | Yes                | Yes                     | Not without an electrician | Yes                      |

\* B also needs a new electrical circuit. It is not in the quote and has not been priced, so B will cost more than shown.

**If cash is the only test** and you expect paper to fall faster than about 10% a year, staying as we are is the cheapest choice. Overtime will shrink by itself as paper does. A is worth the money if the freed hours matter to you: even at a 20% yearly drop the extra cash works out to about \$2 for each regular hour freed.

**Decision needed on March 23:** approval of quote A at \$4,332 for the first year, and agreement to check it at each renewal. The equipment will be paid for by then, so the rule is simple: renew while paper averages above about 25 cases a day. It is 35 now.

#### How a paper case moves now

The front office takes in about 35 paper cases and 21 digital cases a working day. Handling the slips, apart from unpacking and keying, takes the two clerks about 1,041 hours a year, or 4.2 hours a day. Figure 1 shows the steps. In Judy's week of lookups, 36 of the 54 questions were about cases still open, and 13 were asked because the copy was too light or its shade was unclear.

Figure 1. Paper case, today

(picture: Flow chart of a paper case today in four lanes: intake, work, close-out and questions. The clerk unpacks, keys, walks the slip to the copier, writes a pan card and files the original. After shipping the clerk pulls, staples and refiles it. Questions mean a walk to the drawers, five minutes each.)

#### How it would move with quote A

The clerk stays at the counter. The original slip, in color, travels in the pan in place of the copy (Figure 2). Intake slip handling drops from 223 seconds a case to 64, and close-out from 118 to 36. The 60-day hold and shredding are already in our procedure, FO-04. Digital cases do not change.

Figure 2. Paper case, with quote A

(picture: Flow chart of a paper case with quote A. After unpacking and keying, the clerk prints a label and scans the slip at the counter. The original goes in the pan. After shipping the clerk checks the image is readable, holds the slip 60 days, then shreds it. Questions are answered on a CrownTrack screen in about half a minute.)

#### What each choice costs

Table 2. Cash over three years, paper level with the last 12 months

|                                           | **Stay as we are** | **A, counter scanning** | **B, copier lease** | **C, off-site scanning** |
|-------------------------------------------|--------------------|-------------------------|---------------------|--------------------------|
| One-time charges                          | \$0                | \$2,860                 | \$470\*             | \$350                    |
| Module, lease or scanning service, labels | \$0                | \$4,416                 | \$10,507            | \$12,872                 |
| Present copier: service and meter         | \$3,796            | \$2,894                 | \$0                 | \$3,796                  |
| Copy paper for slips, folders and tabs    | \$2,442            | \$0                     | \$0                 | \$726                    |
| Fulton storage and retrieval trips        | \$3,984            | \$3,984                 | \$3,984             | \$3,984                  |
| Overtime                                  | \$11,165           | \$310                   | \$1,604             | \$7,172                  |
| **Total**                                 | **\$21,387**       | **\$14,464**            | **\$16,564\***      | **\$28,899**             |
| Against staying                           |                    | -\$6,923                | -\$4,823            | +\$7,512                 |

Overtime is the line that decides it. Fulton's \$85 monthly minimum stays in every choice, because the boxes already there are kept for seven years. The present copier stays with A, for statements, payroll and schedules. Year 1 of A, B and C includes one month of today's overtime while the old slips work through.

Table 3. Staff time, hours a year, not counted as savings

|                                           | **Stay as we are** | **A, counter scanning** | **B, copier lease** | **C, off-site scanning** |
|-------------------------------------------|--------------------|-------------------------|---------------------|--------------------------|
| Hours on slips                            | 1,041              | 264                     | 566                 | 847                      |
| Hours freed                               |                    | 777                     | 475                 | 194                      |
| overtime, already in Table 2              |                    | 110                     | 97                  | 40                       |
| **regular time**                          |                    | **667**                 | **378**             | **153**                  |
| Value beside the regular time, at \$26.40 |                    | \$17,617                | \$9,988             | \$4,051                  |

C's close-out and portal times are estimates. Nobody has timed them here. C comes last on cash at every paper level tested.

##### Would the Monday overtime go away?

Yes, with quote A. The clerks have 11.0 hours a day between them for this work. An average Monday takes 12.6 hours now and would take 8.8. The heaviest day in the log, December 15, took 15.1 and would take 10.7. Last year's 101 Monday hours cost about \$3,430; all overtime cost \$3,722. B would still leave overtime on 8 Mondays in 25, and C on 20.

The method reproduces the timecards closely: 48.25 overtime hours worked out from the log for September to February, against 48.00 paid. The margin on the very busiest days is thin. The log has no summer months, and July had the most overtime last year, so an odd quarter or half hour could still turn up on a peak Monday.

#### If paper keeps dropping

The copier meter and the case log both point to paper falling by 10% to 12% a year. Slip copies per day were 6% lower in September to February than in the six months before. Digital cases rose from 20.6 to 22.3 a day within the log. One year of figures is not much to go on, so Figure 3 tests a range.

Figure 3. Cash cost as paper falls (\* B without the electrical work)

(picture: Line chart of three-year cash cost at level paper and at 10, 20 and 30 percent yearly falls. Staying drops from about \$21,400 to \$9,800. Quote A stays near \$14,000, meeting staying at 10 percent.)")

Staying gets cheaper because overtime fades quickly. With 20% less paper it would fall from 110 hours a year to about 38. Quote A costs about the same at any volume. Counting the equipment, A breaks even if paper averages about 28 cases a day over the three years. After the equipment is bought, each renewal pays for itself in cash down to about 25 a day.

#### Does the equipment fit?

Table 4. Space, power, network and PCs

|         | **A, counter scanning**                                                                                                                                                           | **B, copier lease**                                                                                                                                        | **C, off-site scanning**                                                                   |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| Space   | Fits. Scanner and label printer need 17.7 in. of the 20 in. gap between stations. Second scanner takes 12.3 of the clear 32 in. Open scanner is 17 in. high under a 20 in. shelf. | Does not fit the alcove. Machine is 41 in. wide and needs 45; alcove is 40 and its walls are fixed. The 48 in. of south wall beside File 4 is wide enough. | Nothing to place. Uses the pickup box.                                                     |
| Power   | Fits, with none spare. Two scanners, label printer and hub take the last 4 outlets at the counter.                                                                                | Fails. Needs its own 20 A circuit. Alcove is 15 A; the south wall outlet is shared with the lobby.                                                         | No change.                                                                                 |
| Network | No new jacks. Images use about 7 GB in three years; the server has 1.1 TB free and is backed up nightly.                                                                          | Alcove jack can be reached if the cable runs around the empty alcove. No jack on the south wall.                                                           | Web portal only.                                                                           |
| PCs     | Fits. Windows 11 and CrownTrack 9.4 meet the requirements. Station 1 needs a USB hub; we have two new ones on the shelf.                                                          | No link to CrownTrack. Clerks rename every file by hand. 2 of 20 were named wrong in the trial.                                                            | 10 portal logins, just enough for the front office, managers and one for each bench group. |

Figure 4. Front office with quote A: room plan above, counter enlarged below

(picture: Scale plan of the front office with quote A. One scanner and the label printer stand between the two stations, the second scanner stands east of Station 2, a USB hub sits behind the first scanner, and readers go at both stations and the shipping table. File 1 becomes the 60-day hold.)

**1** Scanner. **2** Label printer, shared by both stations. **3** Powered USB hub, from stock. **4** Barcode reader, three in all. **5** 60-day hold. Scanner and hub plug in at the Station 1 outlet; the other scanner and the label printer at Station 2. Sizes in inches. Based on sheet IT-FO-1, measured February 18, 2026.

#### If you say yes

Table 5. Steps to start

| **When**        | **What**                                                                                                                                                                                                | **Who**                          |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| Before ordering | Get Larkmoor (Stephanie Jensen) to confirm the pan label can print the due date and shade, as the pan card does now. If it cannot, the clerks still write the card: about 130 fewer hours freed a year. | IT                               |
| Before ordering | Check that each person at the production screens has their own CrownTrack login. FO-04 requires it wherever images can be seen.                                                                         | IT, Raul Boudreaux               |
| March 24        | Order. Larkmoor installs in about 10 working days, so about April 7. The quote is good through May 29.                                                                                                  | Yolanda Moore                    |
| By April 7      | Revise FO-04 sections 2, 3, 4 and 6. Shipping must send the original slip back with the ship ticket.                                                                                                    | Yolanda Moore                    |
| About April 8   | Train for two hours and start midweek, not on a Monday. New slips only. Slips already open finish on paper, most within two weeks.                                                                      | Judy Burke, Melissa Franklin, IT |
| Early May       | Time 20 cases and look at Monday overtime against this study.                                                                                                                                           | Yolanda Moore, Marvin Moretti    |
| Each renewal    | Renew if paper is still above about 25 cases a day.                                                                                                                                                     | Donna Schmidt                    |

##### What could change the answer

- **A small trial.** The scanner timings come from 20 cases on one Wednesday. If scanning and labels took half as long again, the log shows overtime on one Monday in six months.

- **Overtime is easing.** The level-paper figures use the full 12 months. At the pace of the last six, A would save about \$5,800 over three years at level paper, not \$6,923.

- **One week of lookups.** The 54 a week is a single count. Lookups are about a quarter of the freed hours.

- **Retrieval trips held level.** A few hundred dollars could drop out after year 1 with A, B or C. That is not counted.

The figures and formulas are in the workbook HD-2291_scanning_figures.xlsx. Prices, volumes and the paper trend can be changed there.
