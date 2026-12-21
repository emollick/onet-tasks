# Evaluate a retail scan data processing proposal

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › everyday assignment for O\*NET task 979

> **O\*NET task:** Evaluate data processing proposals to assess project feasibility and requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assess whether a wholesaler's plan to load daily sales files from 412 stores is feasible, what it requires, and what to recommend to the steering committee. |
|:---|:---|
| Employer (invented) | Dunbar Platte Wholesale Co. (convenience store distributor, about 1,300 employees), Omaha, NE |
| To hand over | Word project evaluation and supporting Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **45 minutes**, so 97.1% of a person's time is saved (three judges: 40 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Rachel Herrera  
> **From:** Glenda McDonald  
> **Date:** Thursday, May 14, 2026  
> **Re:** Notes from this morning's project intake meeting
>
> Hi Rachel, typed these up before I lose them. The last item is yours.
>
> **There:** me, David Vandenberg, Anthony Tucker, Folake Carlson, Laura Ortiz
>
> **What we talked about**
>
> - David walked us through his retail scan data proposal, IT-26-041. Daily sales files from our convenience store customers, weekly files out to three manufacturers, and a morning report for each store owner. He'd like it live September 1.
> - Everybody likes the idea. Nobody knows yet if we can really do it the way it's written, or how many of those 412 stores can send us anything.
> - Anthony and Folake ran a load test and worked up rough hours. David also got a hosted quote from ScanBridge, so there's another way to go if we need one.
> - Patrick Cooper wants a clear answer for the steering committee on May 28. He'll ask if it's worth the money and when it would be live.
>
> **Action item: Rachel**
>
> Evaluate the proposal and write it up for the committee. Can we do it, what would it take, and what should we tell David? Use the evaluation guide for the sections and the house numbers. If his version doesn't work but another one does, recommend the one that does.
>
> Send me two files by end of day Tuesday, May 26:
>
> 1. The evaluation, in Word
> 2. The workbook behind it, in Excel, with live formulas so Patrick can poke at it
>
> It goes out under your name. David will read it too, so keep it friendly.
>
> Everything's in the folder: proposal, store survey, batch log, server capacity, Anthony's test results, team hours, the ScanBridge quote and the guide.
>
> Thanks!  
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-26-041\_Retail\_Scan\_Data\_Proposal.docx](inputs/IT-26-041_Retail_Scan_Data_Proposal.docx) · Word document, 39 KB
- [IT\_Project\_Evaluation\_Guide\_2026.pdf](inputs/IT_Project_Evaluation_Guide_2026.pdf) · PDF, 48 KB
- [Load\_test\_results\_2026-05-12.eml](inputs/Load_test_results_2026-05-12.eml) · email, 2 KB
- [ScanBridge\_Quote\_SB-Q-20617.pdf](inputs/ScanBridge_Quote_SB-Q-20617.pdf) · PDF, 5 KB
- [Server\_Capacity\_May2026.xlsx](inputs/Server_Capacity_May2026.xlsx) · Excel workbook, 7 KB
- [Store\_POS\_Survey\_Apr2026.xlsx](inputs/Store_POS_Survey_Apr2026.xlsx) · Excel workbook, 35 KB
- [Team\_Hours\_and\_ROM\_May2026.xlsx](inputs/Team_Hours_and_ROM_May2026.xlsx) · Excel workbook, 12 KB
- [batch\_log\_2026-03-29\_to\_2026-05-09.csv](inputs/batch_log_2026-03-29_to_2026-05-09.csv) · CSV table, 59 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IT-26-041\_Retail\_Scan\_Data\_Evaluation.docx](output/IT-26-041_Retail_Scan_Data_Evaluation.docx) · Word document, 125 KB
- [IT-26-041\_Retail\_Scan\_Data\_Workbook.xlsx](output/IT-26-041_Retail_Scan_Data_Workbook.xlsx) · Excel workbook, 134 KB

IT-26-041\_Retail\_Scan\_Data\_Evaluation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IT-26-041_Retail_Scan_Data_Evaluation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="IT-26-041_Retail_Scan_Data_Evaluation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Glenda,
>
> The evaluation (5 pages, Word) and the workbook behind it (Excel, live formulas) are ready for the committee. Patrick can change the blue cells on the Inputs tab and the results update.
>
> **Rating: Proceed with conditions.** David's idea is worth doing, but not on ERPPRD and not by September 1. I recommend building it in house on the data warehouse server (DWPRD) and bringing stores on in three releases.
>
> **For Patrick**
> - **Is it worth the money?** Yes. It costs \$97,165 to build and pays back in 15.5 months. After 36 months it is \$128,843 ahead, or about \$122,000 once you allow for stores starting in stages.
> - **When would it be live?** 144 stores go live the week of November 9, 74 more on January 4, and the last 24 by January 15.
>
> **For David**
> - **What doesn't work:** On ERPPRD, the nightly load runs past the limit on every kind of night and the disk ends up too full. Folake has 104 open hours by August 31, and the build needs 521 of hers.
> - **How many stores:** 310 of the 412 can send a file, and 242 of those have signed or said yes.
> - **His key date:** November 13 still works.
>
> **Before the meeting**
> - **Folake's time:** This takes every open hour she has through December, with about 6 hours to spare by January 15. Please be sure you're comfortable with that.
> - **ScanBridge:** It's faster and takes far less of our time, but nets about \$55,000 less. I kept it as the backup, with a progress check on July 28. The quote expires June 30, so David needs to ask them to hold the price.
> - **Test files:** The store files on our test boxes contain shoppers' phone numbers and cashier names. Anthony should clear those now.
> - **Month-end on ERPPRD:** It already runs past 3:45 without this project. October 31 falls on a Saturday, and I estimate it would finish around 4:52, after the handheld sync.
>
> **My assumptions:** I proposed the names and dates in the risk list, and nobody has confirmed them yet. I also set a few test targets, such as the 98% item match, and marked those "IT" in the requirements table.
>
> Files are in output/:
> - IT-26-041_Retail_Scan_Data_Evaluation.docx
> - IT-26-041_Retail_Scan_Data_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 3 | 3 |
| Without it | 1 hour 45 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It gives the committee a clear, correct answer on feasibility, cost and dates. The main gaps on page one are explained later in the report, with a named person and date. The workbook slips don't change the recommendation.
- **Nothing** (the middle answer). It gives the committee a clear, correct answer on money, dates and workability, backed by a working spreadsheet. The month-end exception and the outside vendor's limits are covered later in the report. The remaining slips would not change the decision.
- **Nothing**. It gives the committee a clear, well-supported answer on cost, dates and conditions. The figures agree with the source files. The month-end and backup-vendor cautions appear later in the report, and the workbook slips don't change the decision.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **85 minutes**
  - Reword page one's first condition so scan data loads before the warehouse refresh on month-end nights, once Anthony's test passes, and check the later sections say the same. (10 minutes)
  - Rebuild the staffing check so available hours are counted up to whatever release dates are entered, then try several dates and confirm the report's figures still match. (50 minutes)
  - Say on page one, in the options section and beside the workbook dates that ScanBridge's timing excludes Kestrel and older PumpLine stores until the vendor confirms them. (25 minutes)
- **1 hour 45 minutes** (counts)
  - Reword the first condition so month-end nights load scan data before the warehouse refresh, once tested, and match the feasibility section, risk list and workbook notes to it. (15 minutes)
  - Rebuild the staffing checks so available hours count up to whatever release dates are entered, update their labels and the yes/no result, then test with mid-November dates. (60 minutes)
  - Say on page one, in the options section and beside the workbook dates that ScanBridge's dates exclude Kestrel and older PumpLine stores until the vendor and store versions are confirmed. (30 minutes)
- **1 hour 45 minutes**
  - Reword condition 1 so month-end nights load scan data before the warehouse refresh, once Anthony's test confirms it, and match the month-end wording in section 4 and the risk table. (15 minutes)
  - Rebuild the staffing checks so available hours, support time and labels follow the release dates entered, then test with mid-November dates and confirm the original plan still passes. (60 minutes)
  - Limit the October 20 and July 30 claims to stores ScanBridge supports today, warning on page one about Kestrel and older PumpLine, and match the options section and workbook. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The first condition on page one says to always load scan data after the nightly warehouse refresh. The report's own estimate shows that order finishing near 6:58 on a Saturday month-end, past the 6:15 limit. Month-end nights need an exception. *(reasoning or advice)*
2. The workbook invites readers to change release dates, but its staffing check counts hours to fixed dates. Moving the last two releases to mid-November still shows the team has the hours, when the lead developer would be well short. *(does not work)*
3. The report says ScanBridge could have every store on by October 20, or before the freeze if signed by July 30. The quote gives no date for adding Kestrel registers and excludes older PumpLine versions. Page one gives no such warning. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's freeze check tests only whether release 2 falls after the freeze ends. A date before the freeze starts, such as November 16, is wrongly labelled 'inside the freeze'. *(does not work)*
2. The Inputs tab says it holds everything you can change and that all else is a formula. Typed-in hours, disk history and what-if percentages also sit on other tabs, though they are marked there as inputs. *(wording)*
3. A note on the Volume tab reads 'not not one ticket'. It should say 'not one ticket'. *(wording)*

The verdict: The recommendation is sound, and the store counts, timings, costs and staffing plan match the source files. Three things need fixing: a page-one condition that fails on some month-ends, overconfident backup-vendor dates, and a staffing check that ignores changed release dates.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It shows why September 1 fails on time, disk and people, then recommends a costed, staffed three-release plan that still meets the manufacturers' dates. | Page one gives the committee a clear answer on cost, date, effort and why the original fails, with every figure traceable to a live workbook. | Page one gives the committee a clear yes, the cost, the live dates and a workable replacement plan, all traceable to live workbook formulas. |
| What holds it back | Page one states the load order and the ScanBridge backup dates too firmly, leaving the month-end exception and Kestrel and PumpLine limits to later pages. | Page one overstates the ScanBridge fallback and omits the month-end exception, and the workbook's staffing check ignores changed release dates. | Page one states the load order and the ScanBridge fallback date too firmly; the exceptions appear only later in the report. |
| Why this grade | It gives the committee a clear, well-supported answer on feasibility, cost and dates, following the house guide closely. The errors are real, but later pages disclose most of them and none changes the recommendation. | It reaches a sound, workable recommendation, follows the house rules and gets the key numbers right. The confirmed mistakes are real, but the report discloses two of them later and none changes the decision. | It sizes the job correctly, shows why the original plan fails, and recommends a version that fits the servers, staff and deadlines. The confirmed flaws are mostly disclosed later in the report and don't change the decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The recommendation, costs and main schedule are sound and well supported. But page 1 overstates what the backup vendor can deliver, and the workbook gives false reassurance when Patrick changes dates, which he is invited to do.
  - Correct the claim, on page 1 and in the options section, that ScanBridge can have every store running by November; its quote excludes Kestrel registers and older PumpLine versions. (15 minutes)
  - Make the workbook's "team has the hours" answer follow the go-live dates Patrick types in, and show a change-freeze warning on the Summary tab. (25 minutes)
- **45 minutes** (counts). The recommendation, costs and main schedule are sound and well supported. But page 1 overstates what the backup vendor can deliver, and the workbook wrongly approves unworkable dates when Patrick tries them.
  - Correct the claims, including page 1's July 30 fallback date, that ScanBridge can have every store running in time; Kestrel and older PumpLine stores are not assured. (15 minutes)
  - Make the workbook's team-hours answer follow the go-live dates entered, and show a change-freeze warning on the Summary, or lock those dates and say so. (30 minutes)
- **50 minutes**. The recommendation, costs and main schedule hold up and are clearly written. But page 1 gives the committee a backup date the vendor's quote doesn't support, and the workbook Patrick will test approves impossible dates.
  - Correct the claim that ScanBridge can have every store running by November, and the July 30 fallback date: 24 Kestrel stores have no date and older PumpLine versions aren't supported. (20 minutes)
  - Make the workbook's Summary warn when someone enters go-live dates the team can't meet or that fall in the change freeze, instead of still answering yes. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says the outside vendor, ScanBridge, would have every store running before the November 13 deadline. Its quote does not support Kestrel registers (24 stores), gives no date for adding them, and takes only newer PumpLine versions. The July 30 fallback date on page 1 has the same flaw. *(fact or figure)*
2. The workbook invites Patrick to change the go-live dates and watch the Summary. Enter impossible dates, or one inside the change freeze, and it still says the team has the hours. The check uses fixed cut-offs, and the freeze warning stays on another tab. *(does not work)*
3. Page 1 tells the committee to run the load after the nightly warehouse refresh, with no exception. Section 4 estimates that order would miss the 6:15 limit when month-end falls on a Saturday, and plans the reverse order. Page 1 should say so. *(reasoning or advice)*

Slips that would do no harm:

1. The smaller two-register option is charged the full monthly support hours that the source gives for all four register types, and the report does not say so. About two fewer hours a month would turn its 'misses the 24-month hurdle' into a pass. *(reasoning or advice)*
2. The report says the first release covers the two easiest register types. By the team's own hours the easiest are CornerPro and Kestrel; Tidewell RPOS 8 is third. It goes first because it has the most stores. *(fact or figure)*
3. A note on the workbook's Volume tab says a row is 'not not one ticket'. It should say 'not one ticket'. *(wording)*

The verdict: The recommendation is sound, and the store counts, timings, costs and schedule match the source files. But it overstates how fast the backup vendor could connect every store, page 1 omits a month-end exception, and the workbook approves impossible go-live dates.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds a workable version of David's project, with sizing, server time, staffing and money all worked correctly from the files and answered on page one. | It turns a proposal that can't run into a workable staged plan, with sizing, overnight timing, disk, staffing and payback all worked out from the source files. | It gives the committee a clear, workable alternative, with cost, payback and go-live dates on page one, all traced to the source files. |
| What holds it back | It overstates the backup vendor, saying every store would be on before November 13 when the quote gives no date for Kestrel registers. | It says the backup vendor would have every store on before November 13, though the quote doesn't support that for Kestrel or older PumpLine stores. | It overstates the ScanBridge fallback, saying every store would be on in time when the quote gives no Kestrel date and limits PumpLine versions. |
| Why this grade | The committee gets a clear, well-supported yes with conditions, costs and realistic dates. The vendor overclaim and weak date check in the workbook need fixing, but neither changes the recommendation, and the risk list partly discloses the first. | Page one answers the committee's questions clearly, and the main figures agree with the source files. The vendor-date overclaim and weak workbook date check need fixing, but neither changes the recommendation. Most professionals would miss more. | The sizing, overnight timing, staffing and money figures follow the house rules and support the right recommendation. The backup vendor claim and the workbook's date check need fixing, but neither changes the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the 412-store survey: 310 can send, 242 can send and want in, 198 counted for money, 325,823 average lines and 423,570 peak lines. All match.
- Rebuilt latest clean finishes from the batch log by kind of night, leaving out April 15. ERPPRD and DWPRD finishes and overruns all match.
- Recalculated storage at 36 months: ERPPRD 81.8% (54 GB over), DWPRD 72.7%. Matches.
- Recalculated build hours, contingency, rates, \$97,165 cost, \$6,278 a month, 15.5-month payback and \$128,843 net. All match.
- Recalculated ScanBridge: 200-store minimum, \$38,000 setup plus Kestrel format, \$73,401 net, Sept 8 / Oct 20 / July 30 dates. The arithmetic matches.
- Recalculated open hours for all four people, support after go-live, and Folake's spare hours (10 at Oct 31, 6 at Jan 15). All match.
- Checked the phasing, signed-only, missed-January and build-overrun sensitivities. All match.
- Compared the Stores and Batch log tabs cell by cell with the source files: no differences.
- Changed blue input cells and recalculated in LibreOffice (12 scenarios). Volume, effort and money flow through, but go-live date changes do not drive the Summary feasibility answers properly.
- Checked the guide's required sections, order, ratings, page count, and names and dates in the risk list. All present.
- Looked at report pages 1, 3, 4 and 5, including the timeline chart. Readable and consistent with the text.

Inspector 2:

- Store counts, item lines, peak and money count recomputed from the survey: 310 can send, 242 sized, 198 counted, 325,823 average and 423,570 peak. All match.
- Batch log recomputed by kind of night with April 15 left out. ERPPRD is over by 12, 60 and 109 min; DWPRD has 132, 76 and 13 min to spare. All match.
- Storage recomputed: 154 GB of scan data, ERPPRD at 81.8% and DWPRD at 72.7%. Both match.
- Build hours (1,142.4), build cost (\$97,165), monthly margin (\$6,278), net (\$128,843) and payback (15.5 months) recomputed. All match.
- ScanBridge figures recomputed: \$59,655 one-time, \$3,696 a month, \$73,401 net, 16.1 months, and a \$2,631 loss with signed stores only. All match.
- Phasing, missed-date, overrun and signed-only sensitivities recomputed. All match.
- Open hours by person and month compared with the team sheet, and release fit by Oct 31, Dec 31 and Jan 15 checked. All match.
- Stores and Batch log tabs compared cell by cell with the source files: no differences.
- Workbook recalculated in LibreOffice with no formula errors, and all 11 built-in checks show OK.
- Blue inputs changed on the Inputs tab: volume and register-system changes flow through, but go-live date changes do not drive the hours or freeze result on Summary.
- Calendar facts checked: Saturday month-ends, the Jan 27 due date for a Jan 15 start, and the July 30 ScanBridge sign-by date. The arithmetic is right.
- Report checked against the guide: nine sections in order, five pages, every risk has a name and date, and the page images and timeline are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stores that can take part: 242 of 412 (154 signed, 88 interested) on register systems that send files automatically: RPOS 8 87, CornerPro 57, PumpLine 74, Kestrel 24. RPOS 6, ECR and Other are out. Counted for benefit: 154 + 88/2 = 198 stores.
   - The work **agrees**
2. Volume: rows are item lines (tickets x lines per ticket), not tickets. The 242 stores give about 325,800 rows on an average day and 423,600 at the 1.3 peak. All 412 stores would be about 495,400 average and 644,100 peak, against the proposal's 235,000.
   - The work **agrees**
3. ERPPRD as proposed does not fit. Latest clean NIGHTQ finishes: regular 02:29 (May 7), Saturday 03:18 (Apr 11), month-end 04:06 (Mar 31), against a 03:45 limit; April 15 excluded for the EDIOUT rerun. The load takes 3 + 423,600/5,000 = about 88 min for 242 stores (132 min for 412), so it ends about 03:57 on a regular night and 05:34 at month-end.
   - The work **agrees**
4. DWPRD fits behind DWREF. The load takes 3 + 423,600/10,500 = about 43 min. Latest finishes become about 04:03 regular, 04:59 Saturday and 06:02 month-end, inside the 06:15 limit and the 6:30 report time. The month-end margin is only about 13 min, and all 412 stores would miss it (about 06:23).
   - The work **agrees**
5. Storage: 37 months x 242 stores = 325,800 x 1,126 days x 0.42 KB = about 154 GB. With growth of 13 GB a month on ERPPRD and 41 GB on DWPRD, carried to about Nov 2029, ERPPRD reaches about 83% of 3,000 GB (over the 80% limit, and cannot expand) and DWPRD about 73% of 8,000 GB.
   - The work **agrees**
6. Schedule: September 1 is not feasible. The full build needs about 521 integration hours with 20% contingency; Folake has 104 open through August. A first release for RPOS 8 and CornerPro (144 stores) needs about 350 integration hours against 360 open through October, so it can go live in early to mid November, before the November 13 list close and the November 20 freeze. PumpLine and Kestrel (98 stores, 171 more hours) finish in December and go live from January 4, before the January 29 deadline.
   - The work **agrees**
7. Cost and benefit of the in-house build on DWPRD: build about 1,142 hours, \$97,200; run cost \$38,700 a year; income 198 x \$48 x 12 = \$114,000 a year (not \$237,312); net about \$75,300 a year, payback about 15.5 months, 36-month net about +\$128,800. First release alone (125.5 counted stores) misses the hurdle at about 25.6 months using the full run cost, so both phases are needed.
   - The work **agrees**
8. ScanBridge as quoted: 183.5 counted stores without Kestrel, billed at the 200-store minimum; upfront about \$49,100, net about \$36,000 a year, payback about 16 months, 36-month net about +\$58,900 (about +\$73,400 with Kestrel added for \$9,500). It could start sooner, but its data-use clause needs General Counsel sign-off. Best supported rating: Proceed with conditions, meaning build in house on DWPRD in two phases, without loyalty IDs or cashier data.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
