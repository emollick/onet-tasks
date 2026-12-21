# Review November performance on 12 network links

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › everyday assignment for O\*NET task 1325

> **O\*NET task:** Monitor network performance to determine whether adjustments are needed and where changes will be needed in the future.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a month of traffic, radio and probe data for a small wireless internet provider, flag links needing adjustment now, and date future capacity changes. |
|:---|:---|
| Employer (invented) | Verdugo Ridge Broadband, Sunland, Los Angeles, CA |
| To hand over | Excel workbook (monthly link review) |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#network-ops**, Thursday, December 3, 2026
>
> **Stephanie Begay** 8:04 AM  
> November link review is yours this month. I need it by 9:00 Monday, before the ops meeting.
>
> **Stephanie Begay** 8:05 AM  
> One Excel file, `Link_Review_2026-11.xlsx`. All 12 links, same columns as October, per NOC-02.
>
> **Stephanie Begay** 8:09 AM  
> October is not good enough to copy. It says "keep watching" three times. Watching until when? For each link I want to know: is it fine, does it need an adjustment now and what adjustment, or will it need a change and in which month. If there is a change coming, I want the date we have to start.
>
> **Stephanie Begay** 8:11 AM  
> If a link is in trouble, give me the cause and the evidence for it. "Busy" is not a cause.
>
> **Ravi Porter** 8:15 AM  
> I have the climb crew on Tuesday the 15th, one day only. Please be clear about which links need hands on a mast and which I can fix from my desk.
>
> **Stephanie Begay** 8:18 AM  
> Summary sheet first, one printed page, worst link at the top. That page is what goes round the table. Add November to the history and chart any link that isn't OK.
>
> **Stephanie Begay** 8:19 AM  
> I will check numbers. Put the calculations in the workbook so I can follow any figure back. The raw 5-minute samples can stay in their own file.
>
> **Stephanie Begay** 8:21 AM  
> Don't spec radios. Raul does that once he knows where and when.
>
> **Raul Jimenez** 8:26 AM  
> Files are in the folder: November traffic, radio and probe exports, the NOC log, link inventory, October's review and NOC-02. Inventory is current.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Link\_Review\_2026-10.xlsx](inputs/Link_Review_2026-10.xlsx) · Excel workbook, 9 KB
- [NOC-02\_Monthly\_link\_review\_rev4.docx](inputs/NOC-02_Monthly_link_review_rev4.docx) · Word document, 38 KB
- [link\_inventory.xlsx](inputs/link_inventory.xlsx) · Excel workbook, 9 KB
- [noc\_log\_2026-11.csv](inputs/noc_log_2026-11.csv) · CSV table, 3 KB
- [probe\_hourly\_2026-11.csv](inputs/probe_hourly_2026-11.csv) · CSV table, 250 KB
- [radio\_hourly\_2026-11.csv](inputs/radio_hourly_2026-11.csv) · CSV table, 447 KB
- [traffic\_5min\_2026-11.csv](inputs/traffic_5min_2026-11.csv) · CSV table, 1.2 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Link\_Review\_2026-11.xlsx](output/Link_Review_2026-11.xlsx) · Excel workbook, 643 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Stephanie, the November link review is ready. All 12 links are in it: 6 are OK, 3 are Watch and 3 are Act. The Summary sheet prints on one page, worst link first.
>
> **Adjust now**
> - **VDC-SDH (Act, needs the climb):** A dish was knocked out of line, most likely by the 64 mph gust on November 14. Both ends fell about 15 dB in that hour and have stayed down, and capacity dropped from 880 to 575 Mbps. No other link moved. The data can't show which dish moved, so the crew should start at VDC and keep time for SDH.
> - **KGL-LPZ (Act, desk):** There is interference at the LPZ end every evening since November 6, when the camera contractor's dishes were powered up 2 m below ours. The fix is to move the channel. The contractor's channel isn't in the files, so scan at LPZ after 17:00 first.
> - **VDC-TJV (Act, desk):** The radio is healthy, but the link has been outgrown. Turn on EVE-1 now and leave it on until new capacity is in.
>
> **Changes coming**
>
> | Link | Limit reached | Start by |
> |---|---|---|
> | VDC-TJV | November 2026 | June 1, 2026 (passed, start now) |
> | TJV-LCR | April 2027 | November 1, 2026 (passed, start now) |
> | TRANSIT-A | March 2027 | Written notice by December 31, 2026 |
> | VDC-KGL | July 2027 | February 1, 2027 |
>
> If VDC-TJV starts Monday, new capacity arrives around May 7, with the trend line at 97% of what the link can carry. There is no slack for a later start.
>
> **Ravi:** VDC-SDH is the only mast job on the 15th. From your desk this week:
> - Move the KGL-LPZ channel.
> - Turn on EVE-1 for VDC-TJV.
> - Turn on EVE-1 for VDC-SDH until the re-aim. This one is my suggestion as a stopgap.
>
> **To settle Monday**
> 1. Can Raul start VDC-TJV and TJV-LCR now, as one job? LCR's traffic runs through both.
> 2. What should the new TRANSIT-A commit be, and who sends the notice? The trend reaches about 2,670 Mbps by November 2027. Missing the date is cheap at first, about \$17 of burst in March. The price of a higher commit isn't in the files.
>
> **When you check the numbers**
> - Every figure traces back by formula from the Links sheet. The highest 5-minute samples are included, so you can see where each 95th falls.
> - VDC-KGL and VDC-SDH trends use July onward only, because LVT moved between them on June 30.
> - EVE-1 will flatten the VDC-TJV and TJV-LCR figures from December. That won't mean demand has slowed.
> - HQF-VDC is OK, but rain on November 21 cut it to 1,150 Mbps for two hours. A busy evening needs about 1,900.
>
> "Prepared by" is blank for you to fill in.
>
> The file is `output/Link_Review_2026-11.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 12 links get a clear verdict, cause, action and date on one page. The traffic figures I rechecked match the raw data, the sums can be followed, and mast work is separated from desk work.
- **Nothing** (counts). The main figures match the raw data when recalculated. Every link gets a clear verdict, with causes, evidence and dates for those in trouble. The one-page summary is ready for the meeting and separates mast work from desk work.
- **Nothing**. I recalculated the main figures from the raw files and they match. Each link has a clear verdict, cause and date, the climb job is separated from desk work, and the summary fits one page.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The review gives every link a clear answer: fine, fix now, or change by a stated date. Causes are backed by evidence, and the one mast job is separated from the desk work. The figures match the source data, and nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every link gets a clear verdict, with a proven cause, named action and start date, all traceable through live formulas. | Gives every link a clear verdict, a proven cause and a dated action on one page, with figures traceable through live formulas. | Every link gets a clear verdict with a proven cause, an owner and a start-by date, and formulas trace each figure back to the data. |
| What holds it back | The one-page summary is dense, with small print in the cause and action columns, and the "Prepared by" line is blank. | The summary page is dense with small text, and the 95th percentile inputs are pasted sorted samples rather than calculated from the raw file. | The one-page summary is dense with small print, and the "Prepared by" line was left blank. |
| Why this grade | The traffic figures I recalculated matched. It correctly separates the knocked dish, the interference and the outgrown link, says which one needs a climb, and gives start dates. Most professionals would miss some of this. | The traffic figures I recalculated matched. It separates the one link needing a climb from desk fixes, explains each fault with evidence, and gives correct start dates. Most professionals would miss some of this. | It correctly separates a knocked dish, interference and real growth, tells Ravi which single link needs a climb, and gives firm start dates. The figures can be checked, and few working administrators would be this thorough. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The traffic, capacity and signal figures I recomputed match the source data. Causes are evidenced, dates are right, and mast and desk jobs are separated. Some dates are typed, but correct and easily checked on the Outlook sheet.
- **Nothing** (counts). Traffic figures match a recalculation from the raw data. Every link has a clear verdict, cause and date, and the one-page summary prints properly. The typed dates are correct, and their calculations sit on the Outlook sheet.
- **Nothing**. Every link has a clear verdict, cause, date and owner on one page, and the figures I checked agree with the supplied files and rules. A few dates are typed, but they are correct and worked out on a clearly labelled sheet.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says every figure traces back by formula from the Links sheet. The limit months, start-by dates and growth rates are typed text, calculated separately on the Outlook sheet, which it should have named. The typed values are correct but won't update. *(wording)*

The verdict: The review gets all 12 links right, with sound causes, clear mast and desk jobs, and correct start dates on a one-page summary. Its only fault is a note that sends anyone checking the dates to the wrong sheet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It names a specific cause, fix, limit month and start date for every troubled link, each backed by evidence that can be checked in the workbook. | Every link gets a clear verdict, evidenced cause, named action and dated start, all on one page backed by live, checkable calculations. | It gives every link a clear verdict, with a proven cause, a named fix and a dated start, all backed by live calculations. |
| What holds it back | The one-page summary is dense with small print, and its limit months and start dates are typed in rather than linked to the calculations. | Dates and growth rates on the Summary are typed text, so they will not update and trace to the Outlook sheet, not Links. | The one-page summary is dense with small text, and some limit dates and growth rates are typed instead of linked to the calculations. |
| Why this grade | The nine traffic figures I recomputed all matched. It separates the one mast job from the desk fixes, catches start dates already missed, and replaces "keep watching" with dated decisions. The only confirmed slip is harmless. | It answers everything the manager asked: causes with proof, firm dates, one mast job separated from desk fixes, and figures she can follow back. Testing found only a harmless slip. Most professionals would miss something here. | It correctly separates the knocked dish, the evening interference and the outgrown link, says who fixes each and when, and gives start dates. The numbers can be checked. Most professionals would miss some of these points. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 24 monthly 95ths plus the billed TRANSIT-A figure from the 5-minute csv, with logged outages, blanks and above-line-rate samples removed: all match (e.g. VDC-TJV 713.6, TRANSIT-A 2,078.1, billed 2,082.7).
- Recomputed delivered capacity, RSL, loss added and RTT added for the last seven days: all match (KGL-LPZ 144 Mbps, 1.48% loss, 8.7 ms; VDC-SDH 575 Mbps, 14.2 dB below design).
- Checked every status against the NOC-02 section 3 limits: 6 OK, 3 Watch, 3 Act is right.
- Checked the trend fits, limit months, lead times and start-by dates: VDC-TJV Nov 2026 / Jun 1 2026, TJV-LCR Apr 2027 / Nov 1 2026, TRANSIT-A Mar 2027 / Dec 31 2026, VDC-KGL Jul 2027 / Feb 1 2027. All correct. The post-move fit from July is applied to the right links.
- Compared the embedded radio and probe sheets and all 25 top-sample columns with the csv files: no differences.
- Compared the October history with the October review: copied unchanged, with November added.
- Recalculated the whole workbook in LibreOffice: no changed values and no errors.
- Tested the causes against the data. VDC-SDH fell at both ends in the 04:00 hour of Nov 14 and no other link moved. KGL-LPZ SNR at LPZ drops from 17:00 every day from Nov 6 with RSL steady. VDC-TJV radio is clean.
- Checked the Nov 21 rain figures: 1,150 Mbps at 14:00 and 15:00, traffic near 1,090, loss 2.2% and 1.0%. They match the files.
- Checked the print and charts: Summary fits one page with the worst link first, all six non-OK links are charted, and nothing on the Summary, Links, Charts, Outlook, History or 95th pages is cut off or overlapping.
- Searched for formulas linking the Summary and Links sheets to the Outlook sheet: none found; the dates and percentages in their text are typed.

Inspector 2:

- Recomputed all 24 link/direction 95ths and the billed TRANSIT-A 95th from the 5-minute csv, with logged outages, blanks and over-line-rate samples removed: all match, as do the sample counts
- Recomputed delivered capacity, RSL, busy-hour loss and RTT added for the last seven days: all match, with LTN taken from the BUR probe
- Checked every status against the NOC-02 limits: 6 OK, 3 Watch, 3 Act is right
- Checked the trend fits, including July-onward fits for VDC-KGL, VDC-SDH and SDH-LVT, plus limit months, lead times and start-by dates: all match NOC-02, including December 31 for the 60-day notice
- Checked history for November 2025 to October 2026 against October's review: copied correctly
- Compared the embedded radio and probe hourly sheets with the csv files: identical, only blanks differ in form
- Recalculated the workbook in LibreOffice: no errors and no differences from the stored values
- Checked cause evidence against the radio export and NOC log: VDC-SDH level drop at 04:00 on 11-14 at both ends, LPZ-end SNR drop from 17:00 since 11-06, VDC-TJV radio healthy; all supported
- Checked the HQF-VDC rain figures: 1,150 Mbps at 14:00 and 15:00, about 1,090 Mbps carried, 1 to 2% loss; correct
- Rendered the pages: Summary fits one page with nothing cut off, and all six non-OK links are charted correctly
- Searched Summary and Links for formulas that point to the Outlook sheet: none found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. November 95ths (Mbps, NOC-02 exclusions, governing direction): TRANSIT-A 2078.1 down (billed on all samples 2082.7), TRANSIT-B 356.3 up, HQF-VDC 1903.1, VDC-KGL 456.3, KGL-LPZ 123.5, VDC-TJV 713.6, TJV-BTJ 95.1, TJV-LCR 287.1, VDC-SDH 481.1, SDH-LVT 190.0, BUR-LTN 215.8, LTN-VDC 0.9 (standby). Small rank-method differences (under about 1 Mbps) are fine.
   - The work **agrees**
2. Status: Act = KGL-LPZ (85.8% of 144 delivered, loss added about 1.5%), VDC-SDH (83.7% of 575 delivered, RSL about 14 dB below design, loss added about 0.8%), VDC-TJV (81.1% of 880). Watch = TRANSIT-A (92.4% of 2,250 commit), TJV-LCR (65.3%), VDC-KGL (63.4%). OK = TRANSIT-B 35.6%, HQF-VDC 39.6%, TJV-BTJ 47.5%, SDH-LVT 43.2%, BUR-LTN 30.0%, LTN-VDC.
   - The work **agrees**
3. VDC-SDH: dish knocked out of alignment by the wind on 2026-11-14 about 04:20. RSL fell from about -42 to about -56 dBm at both ends and stayed there, modulation fell from 4096QAM to 256QAM, capacity from 880 to 575. Adjustment: re-aim, needs the climb crew on Dec 15. Once restored it is about 55% used and no capacity change falls within 12 months. RSL alone cannot say which end moved. Loss seen at LVT comes from this hop, not SDH-LVT.
   - The work **agrees**
4. KGL-LPZ: interference at the LPZ end from the new tenant's 5 GHz dishes (2026-11-06). RSL is at design but evening SNR at the LPZ end falls from about 33 to 21 dB, capacity from 240 to 144. Evenings only. Adjustment: move channel, done from the desk, no climb. At the nominal 240 it is 51% used and beyond 12 months.
   - The work **agrees**
5. VDC-TJV: radio healthy, real demand growth of about 23.5 Mbps a month, much of it from TJV-LCR at about 15. The line reached the 704 limit in November 2026, so the start-by date (2026-06-01) has passed: start the change now. With 5 months' lead time relief comes about May 2027, when the line reads about 856 of 880. Interim adjustment: evening shaping EVE-1.
   - The work **agrees**
6. TJV-LCR: line reaches 352 in April 2027 (fit 363; March 348). Start-by is 2026-11-01, already passed, so start now although it is only Watch.
   - The work **agrees**
7. TRANSIT-A: line passes 2,250 in March 2027 (fit 2,270; February 2,220), about 50 a month. Written notice due by 2026-12-31 for a March 1 commit. No November overage.
   - The work **agrees**
8. VDC-KGL: fitted on July to November only because LVT moved off on 2026-06-30, about 15.9 a month. Reaches 576 in July 2027 (fit 585; June 569). Start-by 2027-02-01. HQF-VDC, TRANSIT-B, TJV-BTJ, SDH-LVT, BUR-LTN and LTN-VDC are beyond 12 months.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
