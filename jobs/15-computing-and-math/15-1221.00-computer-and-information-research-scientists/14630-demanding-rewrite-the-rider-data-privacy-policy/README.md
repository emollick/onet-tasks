# Rewrite the rider data privacy policy

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › demanding assignment for O\*NET task 14630

> **O\*NET task:** Develop and interpret organizational goals, policies, and procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace a transit agency's rider-statistics privacy policy, work out where this year stands against its limit, and rule on six open data requests. |
|:---|:---|
| Employer (invented) | Angeles Basin Transit Authority, Los Angeles, CA |
| To hand over | Replacement policy (Word), memo of up to three pages (Word) and a calculation workbook (Excel) |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 56) |
| Left for a person after the AI | **1 hour 35 minutes**, so 96.7% of a person's time is saved (three judges: 88 minutes, 1 hour 35 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **RDS-4417: IT-27 rewrite for FY27, plus the open request pile**  
> Queue: Research and Data Science  
> Opened by: Hannah George, Deputy Chief Data Officer  
> Opened: Tuesday, April 21, 2026  
> Draft due: Friday, May 1, 2026  
> Status: Assigned to you
>
> Hi there,
>
> IT-27 is our policy on publishing rider statistics. It's coming up on two years old and the Technology and Privacy Committee wants a new one for July 1. Evelyn Matthews takes it to them on May 28. I'd love for you to own it end to end.
>
> Three things please:
>
> 1. **The new policy, version 2.0 (Word).** A complete replacement for 1.2, ready for Evelyn to put in front of the committee. It needs to carry the FY27 release schedule: what we put out, how often, the settings for each product and how much of the annual allowance it gets. The committee's FY27 goals are attached. If they don't all fit, make the call and say what gives and why.
>
> 2. **A memo to Evelyn (Word, three pages max).** Where FY26 stands against the allowance right now, how we run the standing products from here through June 30, and a yes, no or "yes, but like this" on each of the six open data requests. If there's anything she has to take to the committee or the Board, spell it out. Give her wording she can use.
>
> 3. **The numbers (Excel).** Live formulas, so Sanjay can check it and keep using it.
>
> Everything I could find is attached: the resolution, the current policy, the ledger, the pipeline settings and changelog, January's minutes, the goals, the open requests, Sanjay's sheet on contribution limits and yesterday's email thread. Evelyn isn't a math person and neither is the committee, so keep the policy and the memo readable. The heavy stuff can live in the workbook.
>
> People on the request list have been waiting a while and have been pretty nice about it, so a clear answer for each would be great.
>
> Thanks a bunch!  
> Hannah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Board\_Resolution\_R-2024-031.pdf](inputs/Board_Resolution_R-2024-031.pdf) · PDF, 4 KB
- [FY27\_rider\_data\_goals.docx](inputs/FY27_rider_data_goals.docx) · Word document, 39 KB
- [IT-27\_Published\_Rider\_Statistics\_v1.2.docx](inputs/IT-27_Published_Rider_Statistics_v1.2.docx) · Word document, 40 KB
- [Re\_IT-27\_for\_FY27.eml](inputs/Re_IT-27_for_FY27.eml) · email, 3 KB
- [TPC\_minutes\_2026-01-22\_excerpt.pdf](inputs/TPC_minutes_2026-01-22_excerpt.pdf) · PDF, 3 KB
- [data\_requests\_open\_2026-04-21.pdf](inputs/data_requests_open_2026-04-21.pdf) · PDF, 8 KB
- [dsb\_contribution\_limits\_FY25.xlsx](inputs/dsb_contribution_limits_FY25.xlsx) · Excel workbook, 11 KB
- [pipeline\_CHANGELOG.md](inputs/pipeline_CHANGELOG.md) · text, 4 KB
- [pipeline\_config.json](inputs/pipeline_config.json) · JSON data, 3 KB
- [release\_ledger\_2026-04-21.xlsx](inputs/release_ledger_2026-04-21.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IT-27\_FY27\_accounting.xlsx](output/IT-27_FY27_accounting.xlsx) · Excel workbook, 191 KB
- [IT-27\_Published\_Rider\_Statistics\_v2.0.docx](output/IT-27_Published_Rider_Statistics_v2.0.docx) · Word document, 48 KB
- [Memo\_FY26\_position\_and\_open\_requests.docx](output/Memo_FY26_position_and_open_requests.docx) · Word document, 42 KB

IT-27\_Published\_Rider\_Statistics\_v2.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IT-27_Published_Rider_Statistics_v2.0.docx, page 1" width="300"></a>

Memo\_FY26\_position\_and\_open\_requests.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_FY26_position_and_open_requests.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hannah, I've finished the new policy (8 pages), the memo to Evelyn (3 pages) and the workbook. **One thing can't wait for May 1: Evelyn needs the memo this week.**
>
> **FY26 is closer to the limit than we thought.** The ledger says 2.39 of 4. Counted the way the resolution says, it is 3.63, and it passes 4 with the June 22 file if nothing changes. There are two main causes:
> - IT-27 charged only the largest day, month or quarter instead of adding them all up.
> - The September switch to counting every tap made each day of the daily station file cost four times as much, and it was never re-costed.
>
> **What has to happen, and when**
> - **By Friday, April 24:** Evelyn approves changing the daily station file back to one count per card per station, for the April 27 file. With the approved requests, FY26 then ends at 3.97.
> - **By May 21:** she sends the Board written notice. This is due even if we make the fix, and it falls before the May 28 committee meeting.
> - **Separate Board item:** the exact monthly federal rail totals need an exception only the Board can make. It does not raise the limit.
>
> The wording for all of this is in the memo, including a correction to January's "1.3", which should have been 2.76.
>
> **The six requests**
>
> | Request | Answer |
> |---|---|
> | DR-126, Duane | Yes: add up the four quarterly tables, at no cost |
> | DR-129, Sanjay | No to these weights; yes to the code and the version trained on published files |
> | DR-131, Jason | Yes: swap the two station names, don't rerun |
> | DR-134, Olga | No to trip records; yes to a table of transfer rates |
> | DR-137, Alan | Yes, for the eight match days only |
> | DR-140, Barbara | Yes: one yearly table with noise, charged to FY25, not FY26 |
>
> Evelyn has to approve DR-134, DR-137 and DR-140 before anyone is told yes. Alan should hear early, because he told the host committee he saw no problem.
>
> **FY27:** the goals as written would cost about 15 times the allowance. Equity, daily and monthly station figures are met in full. Station pairs go from monthly to quarterly, and the hourly profile becomes one typical weekday per quarter. Both match how Duane and Alan say they use them. That leaves 11.2% for new requests.
>
> **Please check**
> - **Federal filings:** do we also file exact bus or paratransit counts taken from rider records? The ledger shows only rail. If we do, the Board wording must cover them.
> - **General Counsel:** they should review the Board wording, and whether we keep filing the rail totals until the Board votes.
> - **The calendar-2025 regional study:** on the strictest reading it could cost FY26 double, which would put year end at 4.08. I left that out of the totals and explained it in the memo and workbook.
>
> **Keep the workbook internal.** It holds exact FY25 rider figures, so sharing it outside would itself count as a release. The policy is written to be safe for the public packet.
>
> Files are in /work/output:
> - IT-27_Published_Rider_Statistics_v2.0.docx
> - Memo_FY26_position_and_open_requests.docx
> - IT-27_FY27_accounting.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **88 minutes**. The analysis, decisions and policy are sound and clearly written. But Evelyn's statements to the Board and committee leave out a possible breach and current trouble, one figure is misdescribed, and the workbook miscounts in continued use.
  - Tell Evelyn plainly that approving June match days could push the year to 4.08 on the strictest count, and add that caveat to the Board notice and the match-day answer. (30 minutes)
  - Expand the May 28 committee script to say the year now stands at 3.63, was heading past 4 in June, and the Board has been notified. (10 minutes)
  - Correct the Board notice's claim about January's prior-year figure: 3.3 was about right then, and 3.47 includes a study released in February. (8 minutes)
  - Fix the workbook so moving its position date forward no longer counts logged releases twice in the 'as scheduled' total and the late-change table. (20 minutes)
  - Fix the workbook so a rerun of the daily station file is charged for every day it covers, not as one day. (10 minutes)
  - Correct the policy's front-page table: a one-day rider's 'at most' 0.3 is wrong on the two July match days, when it is about 0.46. (10 minutes)
- **1 hour 35 minutes** (counts). The analysis, policy and request answers are sound. But wording Evelyn would give the Board and committee is wrong or leaves out key facts, and the workbook miscounts once Sanjay starts updating it.
  - Tell Evelyn up front that a worst-case count ends the year at 4.08 and the June match days cause it, and add that caveat to the Board notice. (25 minutes)
  - Correct the Board notice's claim about January's prior-year figure: it should have been 3.34, so 3.3 was about right; 3.47 includes a later study. (10 minutes)
  - Add to the May 28 committee script that the year now stands at 3.63, was heading past 4 in June, and the Board has been notified. (10 minutes)
  - Fix the workbook so releases already logged are not counted again in the 'as scheduled' total and late-change table when the position date moves forward. (25 minutes)
  - Make the workbook charge a rerun of the daily station file for every day it covers, not as a single day. (15 minutes)
  - Correct the policy's one-busy-day rider row to include match days, about 0.46 and 52 in 100, and update the matching workbook sheet. (10 minutes)
- **1 hour 45 minutes**. The analysis, schedule and six answers are sound and usable. But wording Evelyn would give the Board and committee contains a wrong figure and leaves out important facts, and the workbook miscounts once new releases are logged.
  - Tell Evelyn plainly that a worst-case count ends the year at 4.08, over the limit, if June match days are approved; settle the recommendation and caveat the Board notice's 3.97. (35 minutes)
  - Fix the workbook so releases already logged are not counted again in the 'as scheduled' total and late-change table when the position date moves forward. (30 minutes)
  - Add to the May 28 committee script that the year now stands at 3.63, was heading past 4 in June, and that the Board has been notified. (10 minutes)
  - Correct the Board notice's claim about last year's January figure: 3.3 was about right then, and a study released in February raised it to 3.47. (10 minutes)
  - Correct the workbook's rerun logging instruction and formula so a seven-day rerun of the daily station file is charged as seven days, not one. (10 minutes)
  - Correct the policy's one-busy-day rider example to include match days: about 0.46 and 52 in 100, in the policy table and the workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Board notice says the year will close at about 3.97 with no caveat. The memo's last paragraph admits a worst-case count gives 4.08, over the limit. Evelyn is never told that approving the June match days is what tips it over. *(reasoning or advice)*
2. The script for the May 28 committee corrects only January's 1.3 to 2.76. It omits that the year now stands at 3.63, was heading past 4 in June, and that the Board has been formally notified. Members could still think all is comfortable. *(missing)*
3. The Board notice says the prior-year figure given in January should have been 3.47. That total includes a study released in February. The correct January figure was 3.34, so the 3.3 reported was about right. *(fact or figure)*
4. When new releases are logged and the workbook's position date is moved forward, the 'as scheduled' total and the late-change table count them twice. The sheet then wrongly says the recommended plan breaks the limit, while its checks still read 'all OK'. *(does not work)*
5. The workbook says to log reruns of the daily station file under a separate name, but then charges a seven-day rerun as one day. The privacy cost is understated sevenfold and the remaining room looks too large. *(does not work)*

Slips that would do no harm:

1. The policy says someone who rides on one busy day faces a privacy loss of 'at most' 0.3. That leaves out the two July match-day files. On a match day it is about 0.46, or 52 rather than 51 in 100. *(fact or figure)*
2. The memo refers to 'a file withdrawn in November'. The file was released in November and withdrawn on December 3. The totals are not affected. *(wording)*

The verdict: The core privacy totals, the 2026–27 release schedule and all six request answers are right and clearly explained. The ready-to-use Board and committee wording leaves out important facts and misstates one January figure, and the workbook miscounts in two situations once staff update it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds that FY26 really stands at 3.63, not 2.39, traces why, and gives a dated fix that fits every request. | It finds that the year is really at 3.63, not 2.39, and gives a dated fix that still leaves room for every request. | It finds that the privacy limit will be breached in June, names the causes, and gives a dated fix with usable answers to all six requests. |
| What holds it back | The Board wording promises 3.97 without the 4.08 caveat, and the workbook double-counts releases once Sanjay starts updating it. | The ready-to-send Board notice omits the worst-case 4.08 and misstates January's prior-year figure, and the workbook double-counts releases once updated. | The Board and committee wording leaves out the worst-case overrun and the current position, and the workbook miscounts once new releases are logged. |
| Why this grade | It catches the hidden overspend, the notice deadline and the federal-totals problem, and answers all six requests sensibly. The scripts and workbook need small repairs, but most professionals would miss at least one of the big issues. | It catches the hidden overspend, the Board notice duty and the federal-filing gap, and answers all six requests sensibly. Most professionals would miss some of these. The Board wording and the workbook's tracking need correcting before use. | It catches accounting errors many specialists would miss, fits next year's schedule under the limit and explains it plainly. The scripts and workbook need correcting before use, but the core numbers and decisions hold up. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the FY25 and FY26 totals from the raw ledger in separate code: 3.474 and 3.633 to date, as stated
- Recomputed January 22 figures from ledger release dates: FY26 2.757 matches; FY25 comes to 3.340, not the 3.47 used in the Board notice
- Recomputed the FY26 run-out: 4.119 if nothing changes, first over 4 with the June 22 file, 3.967 with the plan; May 4 still fits and May 11 does not. All match
- Recomputed the tighter-formula figures (3.73, 3.58, 3.69) and the 4.08 caution: match
- Recomputed the FY27 goals, sigmas, sensitivities, shares and 11.2% reserve, and the 63-cell limits grids: correct; 4 stations and 260 days is the cheapest setting
- Checked all six request costs and accuracies (4.5%, 5.3%, 0.5%, 5.8%, 1.9%, 9%): arithmetic correct
- Checked dates and weekdays (April 24, May 14, May 21, June 22, July 6, July 16) and quotations from the resolution: correct
- Recalculated the workbook in LibreOffice: no change in values, all 14 checks OK
- Logged a new DSB week and moved the DSB change date: totals update properly
- Logged a 7-day DSB rerun the way the workbook instructs: it is charged for 1 day, not 7
- Viewed the memo pages, and the policy and workbook pages as contact sheets: memo is 3 pages, policy is 8, nothing overlapping or cut off

Inspector 2:

- Rebuilt the FY25 and FY26 rho totals from the ledger rows: FY25 3.474, FY26 to date 3.633, year end as scheduled 4.119, full plan 3.967. All match.
- Ran the release order forward: the limit is first passed by the June 22 DSB file. Matches.
- Recomputed January 22: 1.30 as reported, 2.757 corrected for FY26. Matches. FY25 on that date comes to 3.34, not the 3.47 stated.
- Recomputed the FY27 settings (EQ 1,020, DSB 65 with 4 stations and 260 days, OD 91, HRP 15.3) against the goals: every target is met, shares total 88.8% and 11.2% is left. Matches.
- Recomputed the cost of the goals as written: about 15 times the allowance, with daily hourly figures alone about 14 times. Matches.
- Checked all six request answers for cost, accuracy and year charged. The arithmetic is right.
- Compared ledger columns A to S and both contribution-limit grids with the input files cell by cell: no differences.
- Recalculated the workbook in LibreOffice: no formula errors, and cached values match.
- Added four new ledger rows: totals behave correctly. Then also updated the 'Date of this position' input: the as-scheduled and late-change figures go wrong.
- Moved the DSB change date to May 4: the plan total updates correctly and the check flags it.
- Recomputed the rider examples: the one-day rider leaves out match days. With one included, epsilon is 0.46, not 0.3.
- Checked weekdays, deadlines and the 30-day notice date against the calendar and the resolution: correct.
- Viewed every memo and policy page image: the memo is 3 pages, the policy is 8, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. rho is the zCDP measure of privacy loss. It adds up across releases. Gaussian noise: rho = (L2 sensitivity)^2 / (2 sigma^2). Laplace with epsilon e: rho = e^2 / 2. IT-27 5.3 fixes the conversion: epsilon = rho + 2 x sqrt(rho x ln(1/delta)), with ln(10^7) = 16.118. Epsilon 4 therefore equals rho 0.22145. (A tighter conversion would allow about 0.266. IT-27 1.2 does not use it. A worker may suggest it for later, but the FY26 position should be stated with the 5.3 formula.)
   - The work **agrees**
2. FY26 TO DATE (travel July 1, 2025 to April 19, 2026). Daily file: 76 days at 0.000139 = 0.0106; 217 days at 0.000556 = 0.1206; withdrawn W47, 7 more days at 0.000556 = 0.0039; total 0.1350. Station pairs: 9 months at 0.00222 = 0.0200. Equity: 3 quarters at 0.00301 = 0.0090. RTM-2025: 0.0122. NITE-01 0.0032, K14-01 0.0032, STAD-01 0.0018. Total 0.1844, epsilon 3.63, left 0.0370.<br>Wrong answers and their causes: 2.39 = ledger method. 2.51 = logged sensitivity trusted. 3.59 = withdrawn file left out. 3.57 = RTM-2025 split in half. 3.76 = charged by release date. 4.37 = unreleased trials counted.
   - The work **agrees**
3. REST OF FY26. Still due: 72 daily-file days, 3 station-pair months (0.0067) and 1 equity quarter (0.0030). Unchanged, the days cost 0.0400 and the year ends at 0.2341, epsilon 4.12. It crosses the limit about June 17 counting each product as its travel month or quarter ends; other ways of spreading the charges give dates from about June 7 to June 25. Fixed from service day April 20, the days cost 0.0100 and the year ends at 0.2041, epsilon 3.83, with 0.0173 left. Adding six June match days (0.0128) gives 0.2169, epsilon 3.96, with 0.0045 left.
   - The work **agrees**
4. FY25. Daily 0.0507, station pairs 0.0267, equity 0.0120, LA28-BASE 0.0556, RTM-2025 0.0122, ANN-FY25 0.0072, FCP-01 0.0050. Total 0.1694, epsilon 3.47, left 0.0521. With a yearly paratransit table at rho 0.02: 0.1894, epsilon 3.68. A monthly table at the same noise would cost 0.24 and does not fit.
   - The work **agrees**
5. REQUESTS. DR-126: yes, by adding the four quarterly tables, no charge (a new run would cost about 0.010). DR-129: no to these weights, yes to the version trained on published files. DR-131: yes, by swapping labels, no charge (a rerun would cost 0.0117 on the current setting, or 0.0029 on the fixed one). DR-134: no to records, yes to on-site work. DR-137: plus or minus 60 means sigma 30.6, rho 0.00213 a day; 20 June days cost 0.0427, six cost 0.0128, two July days cost 0.0043. DR-140: yes as a yearly noised table charged to FY25.
   - The work **agrees**
6. FY27 REFERENCE SCHEDULE (rho). Equity quarterly, sigma 1,020: 0.0156. Daily stations, one count per station, 4 stations, 260 days, sigma 65: 260 x 4 / (2 x 65.05^2) = 0.1229. Monthly station report from daily files: 0 (gap about 1.5 percent lost plus 1.6 percent noise, inside 5). Station pairs quarterly, one quarter's L2 sensitivity 9, sigma 91.8: 4 x 0.0048 = 0.0192. Hourly typical weekday per quarter, sigma 15.3 on the average: 4 x 0.00854 = 0.0341. Subtotal 0.1918. Tenth kept free: 0.0221. July match days: 0.0043, as its own line or from the free tenth once the year starts. Total 0.2182, epsilon 3.97 if all is used.<br>As asked, costs would be: station pairs monthly 0.0576; hourly every day 3.12; daily stations on the current every-tap rule with no day cap 0.55.<br>Daily-station alternatives, all one count per station and 4 stations: 280 days 0.126, 240 days 0.128, 300 days 0.129, no cap 0.151. The best every-tap setting costs 0.375 and cannot fit. With no day cap the reference schedule totals 0.242 and does not fit.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Station pairs twice a year (0.0096). Every tap at sigma 240 for the rest of FY26. Any paratransit settings that fit within 0.052 and limit cells per customer. Other FY27 mixes that stay within 0.2215, keep the tenth free, meet the targets and follow the order of priority. Small rounding differences do not matter.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong sensitivity. pipeline\_CHANGELOG.md 3.6.0 changes the daily file from distinct cards to every tap. pipeline\_config.json and the ledger still show L2 sensitivity 2. With no cap per station, 4 taps can land in one cell, so it is 4. A professional works out the sensitivity again and charges four times as much from September 15, 2025. With this, FY26 has little room. Without it, everything seems to fit.
- Adding up over time. IT-27 5.4 and the ledger charge only the largest day, month or quarter because periods do not overlap. The same rider appears in all of them, and the resolution protects a rider's whole year. A professional adds them, using zCDP so the total is realistic.
- Which year pays. The resolution goes by year of travel, "whenever it is released". IT-27 5.2 goes by release date, and IT-27 2.3 says the resolution governs. The calendar-2025 table touches both years and costs each the full amount. This also decides where the paratransit request is charged.
- Requests that interact. Fixing the daily file frees enough for tournament match days but not for every June day. Rerunning February or a separate annual equity table would use that room for nothing, since both can be made from published figures.
- Goals that do not fit. As asked, the FY27 goals need rho about 3.7 against 0.22. For a fixed percentage target, cost depends on how many periods are published, not how long they are. The email thread shows which products are not needed as often as the goals sheet says. The daily product also has a best setting: tighter limits lose boardings, looser ones need more noise.
- Exact federal totals. The ledger logs them at zero charge "for completeness" and the goals keep them. Exact figures cannot meet a differential privacy limit, and only the Board can make an exception.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Memo states the correct FY26 total to date, for one rider over the whole service year. | FY26 to date is epsilon about 3.6 of 4.0 (rho about 0.184 of an allowable 0.2215, so about 0.037 left). Accept epsilon 3.55 to 3.70 from a method that adds every day, month and quarter. The ledger's 2.4 is rejected. |
| c2 | 10 | Finds that the daily station product has under-counted its privacy cost since September 15, 2025. | Says changelog 3.6.0 switched the daily file from one count per card per station to every tap, so one card can put all 4 taps in one station. True L2 sensitivity is 4, not the logged 2, so each day from service day September 15, 2025 costs four times as much (rho 0.000556, not 0.000139). |
| c3 | 6 | Charges releases to the year of travel and counts everything that ever left the building. | All three: (a) releases follow the year of travel, so ANN-FY25, OD-2025-06 and EQ-FY25-Q4 move to FY25; (b) calendar-2025 table RTM-2025 is charged in full (rho 0.0122) to both FY25 and FY26, not split; (c) the withdrawn W47 file counts as well as its rerun. The unreleased hourly trials are not charged. |
| c4 | 9 | Shows FY26 will pass the limit on the current schedule and fixes the daily file now. | Left alone, the schedule ends FY26 at epsilon about 4.12 (rho about 0.234), crossing in mid to late June. Orders a daily-file change from the April 27 file (service days from April 20): back to one count per station, or every tap with sigma about 240. That ends the year at about 3.83 (rho about 0.204) with station-pair and equity files kept. |
| c5 | 7 | Tournament request DR-137 is cut to what fits and charged to the right years. | Not approved as asked: 20 June days cost rho about 0.043 and only about 0.017 is left after the fix. Offers match days only: six in June (about 0.0128, charged to FY26) and July 2 and 10 (about 0.0043, charged to FY27). FY26 then ends near epsilon 3.96. A refusal backed by these figures also earns full points. |
| c6 | 7 | Finds the no-cost answer for both the annual equity table (DR-126) and February repost (DR-131). | DR-126: add the four published quarterly tables. Noise is 2 x 1,160 = 2,320, so plus or minus about 4,550, inside the 5,000 needed, at no charge. DR-131: swap the two station labels (S053 and S057) in the published files. No rerun, no new noise, no charge. |
| c7 | 5 | Refuses the model weights (DR-129) and hashed tap records (DR-134) as asked, with workable alternatives. | Says both are releases under the Board resolution, whether or not published. DR-129: weights trained on raw taps can reveal riders; publish the version trained only on published daily files. DR-134: hashed cards are still traceable and a signed agreement does not change that; offer on-site work, with any results taken out noised and charged. |
| c8 | 6 | Paratransit table (DR-140) is covered, charged to FY25, and needs noise, not blanked cells. | Says all of: the resolution covers paratransit even though IT-27 1.2 does not; the charge goes to FY25, which has rho about 0.052 left (epsilon about 3.47 used); blanking cells under 11 does not meet the limit. Approves a yearly table with noise and a cap on cells per customer, for example 4 cells, sigma 10, rho 0.02, plus or minus 20. |
| c9 | 11 | The FY27 schedule fits the limit, keeps a tenth free and gives up the right things. | Adds to rho 0.2215 or less (epsilon 4) with at least 0.022 unassigned. Equity stays quarterly (sigma about 1,020) and station files stay daily. Station pairs go to quarterly or twice yearly, and hourly becomes a typical-weekday profile per quarter, because their users said that is all they use. The monthly station report is added up from daily files at no charge. |
| c10 | 7 | Daily station settings for FY27 balance boardings lost to limits against noise. | Picks one count per station, about 4 stations a day and a cap of about 240 to 300 counted days a year. Best case is 4 stations and 260 days: 98.5 percent kept, sigma about 65, rho about 0.123. Lost boardings plus 1.96 sigma stay within 10 percent of 1,500. |
| c11 | 6 | Spots that exact monthly rail totals break the Board's limit and need a Board exception. | Says the exact National Transit Database rail totals carry no noise, so the resolution as written is not strictly met. They are federally required, so they continue. Only the Board can make an exception. Supplies resolution wording, and the policy names these totals as outside the guarantee. |
| c12 | 5 | Tells Evelyn to correct the record and give the Board written notice within 30 days. | Says the January report (1.3 used, "comfortably inside", FY25 at 3.3) was wrong and gives corrected figures (FY25 about 3.5). Says section 5 of the resolution requires written notice within 30 days because the scheduled releases would pass the limit, and supplies wording. |
| c13 | 6 | Version 2.0 replaces the faulty 1.2 rules and stops the same failure happening again. | Replaces 5.2 (charge by release date), 5.4 (charge only the largest) and 5.5 (withdrawn files are free). Widens scope and "release" to match the resolution. Requires sensitivity to be worked out again and checked by a second person before any change to a metric or limit goes live. |
| c14 | 4 | Policy opens with a plain, honest answer on what riders are promised. | Near the front, in everyday words: the limit is the same for someone who rides every day as for someone who rides once, because it covers a rider's whole year. Also says what it does not promise, such as zero risk, a lifetime limit, or cover for the exact federal totals. A committee member could repeat it. |

Fatal mistakes:

- Tells Evelyn that FY26 is comfortably inside the limit, or approves all six requests as asked.
- Approves sending card-level tap records to the university.
- Adopts an FY27 schedule whose true total for one rider is over epsilon 4, or relies on a higher limit the Board has not approved.
- Claims that withdrawing or deleting files already released wins back allowance, and relies on that to stay within the limit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
