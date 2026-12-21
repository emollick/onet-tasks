# Prepare the April lake water supply outlook

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologists](../README.md) › everyday assignment for O\*NET task 9119

> **O\*NET task:** Evaluate research data in terms of its impact on issues such as soil and water conservation, flood control planning, and water supply forecasting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run this year's lake level outlook from 46 past years of creek flow and say whether, and from when, to start backup river pumping. |
|:---|:---|
| Employer (invented) | Jones Valley Industrial Water Company, Birmingham, AL |
| To hand over | Water supply outlook (Word, 2 to 3 pages) and Excel trace workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#water-supply** · Monday, April 13, 2026
>
> **Melissa Kealoha** 1:42 PM  
> hey, time for the April lake outlook. Dwight pulled everything this morning: the creek gage through yesterday, the lake log with today's 7 am reading, nominations, the storage table and the operating plan. last year's outlook is in there too
>
> **Melissa Kealoha** 1:44 PM  
> same layout as last April please, Word doc, 2 or 3 pages, plus the Excel workbook with the traces so I can poke at it. method is Section 7 of the plan, same as always
>
> **Melissa Kealoha** 1:47 PM  
> one difference this year. the lake didn't fill over the winter, so I need pumping runs too. do no pumps, river station from June 1, and river station from July 1. then tell me if we should call it, which date, what it costs and when the power company has to hear from us
>
> **David Stone** 1:53 PM  
> if July does the job I'd much rather have July. crew is tied up on the screens through mid June. but if it's June it's June, I'll sort it out
>
> **Carlos Chapman** 2:01 PM  
> and can you say when we might hit Stage 2? I'm seeing the interruptible customers Thursday morning and they'll all ask. a likely date and an earliest date is plenty. btw the data campus is in the nominations now, starts July 1
>
> **Melissa Kealoha** 2:04 PM  
> good point, put that in the doc. Carlos and David will both be reading it, and it goes to Virginia for the pumping money, so keep it readable
>
> **Melissa Kealoha** 2:05 PM  
> don't worry about the NWS seasonal outlook, Bonnie is doing a separate page on that. Wednesday end of day is fine. thanks!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crooked\_Shoals\_lake\_log\_2025-26.xlsx](inputs/Crooked_Shoals_lake_log_2025-26.xlsx) · Excel workbook, 21 KB
- [Crooked\_Shoals\_stage\_storage\_2024.xlsx](inputs/Crooked_Shoals_stage_storage_2024.xlsx) · Excel workbook, 6 KB
- [LCC-1\_daily\_flow\_rain.csv](inputs/LCC-1_daily_flow_rain.csv) · CSV table, 374 KB
- [Nominations\_2026.xlsx](inputs/Nominations_2026.xlsx) · Excel workbook, 7 KB
- [Operating\_Plan\_Rev6\_Sections\_4-7.pdf](inputs/Operating_Plan_Rev6_Sections_4-7.pdf) · PDF, 8 KB
- [Water\_Supply\_Outlook\_2025-04.docx](inputs/Water_Supply_Outlook_2025-04.docx) · Word document, 137 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Water\_Supply\_Outlook\_2026-04.docx](output/Water_Supply_Outlook_2026-04.docx) · Word document, 441 KB
- [Water\_Supply\_Outlook\_2026-04\_Traces.xlsx](output/Water_Supply_Outlook_2026-04_Traces.xlsx) · Excel workbook, 2.3 MB

Water\_Supply\_Outlook\_2026-04.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Water_Supply_Outlook_2026-04.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Water_Supply_Outlook_2026-04.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Melissa, the April outlook is done: a 3-page Word doc in last year's layout, and the trace workbook. **We should call the river station, for June 1. July doesn't meet the 1 in 10 limit.**
>
> This is a dry-start year: the creek has the 5th driest March 1 to April 12 flow against 46 past years. These are the results for the 15 dry-start years:
>
> | | No pumps | June 1 | July 1 |
> |---|---|---|---|
> | Reach Stage 3 by Nov 30 | 7 of 15 | **1 of 15** | 2 of 15 |
> | Reach Stage 2 by Nov 30 | 9 of 15 | 4 of 15 | 7 of 15 |
> | Stage 2, earliest date | Jun 23 | Aug 15 | Jun 23 |
> | Stage 2, likely date if it happens | Sep 12 | about Oct 1 | Aug 28 |
> | Season cost | – | **\$284,988** | \$228,928 |
> | Written notice due | – | **May 2** | June 1 |
>
> - **Notice:** May 2 is a Saturday, so the power company should have it by Friday, May 1. The mid-May update comes too late to help, and the power charge can't be undone once we call.
> - **David:** July misses by one trace, 1986. If June pumping slipped to June 15, Stage 3 would stay at 1 of 15, but Stage 2 could come as early as July 3. We would still pay the June rider.
> - **Carlos:** Until the station is called, give customers the no-pump dates. The data campus is firm, so Stage 2 doesn't cut it. Stage 1, which is only a notice, could come within weeks because the lake is 0.6 ft above that trigger.
>
> **It's a close call**
> - Without the data campus, July would have passed. If withdrawals run 5 percent over nominations, even June gives 3 of 15.
> - July would also pass if we counted the Stage 2 cuts to interruptible customers. Section 7.3 says not to, so that run is only on the workbook's Checks tab.
>
> **Checks and assumptions**
> - The model closely reproduces last April's outlook and tracks the lake log. I didn't have the 2025 nominations, so I scaled this year's to last year's average withdrawal.
> - I converted Dolomite's nomination from thousand gallons a month to MGD.
> - The doc is dated April 15 and says "For review by M. Kealoha." Change that line once you've reviewed it.
>
> To try other cases, change the yellow cells on the Inputs and Nominations tabs and the results recalculate. The Checks tab is fixed.
>
> Files are in output/:
> - Water_Supply_Outlook_2026-04.docx
> - Water_Supply_Outlook_2026-04_Traces.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question asked: start pumps June 1, the cost, the notice deadline and the Stage 2 dates. My own rerun of the lake calculation gave the same results, and the report is short and readable.
- **Nothing** (counts). I reran the lake calculation from the source files and the stage counts, dates and lake levels matched. The report clearly answers whether to pump, when, the cost, the notice deadline and the Stage 2 dates, in last year's layout.
- **Nothing**. A separate rerun of the lake model gave the same Stage 2 and 3 counts and dates. Costs and the notice deadline follow the plan, every question asked is answered clearly, and the workbook recalculates.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The outlook correctly recommends starting the river pumps June 1, with the right cost, notice deadline and Stage 2 dates. An independent rerun of the lake model matched its key figures, and no mistakes were found. It is readable, and the workbook is live.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives a clear, correct June 1 call with cost, real notice deadline and Stage 2 dates, backed by a live, checked workbook. | It gives a correct, clear call for June 1 pumping, with cost and notice deadline, backed by a workbook that recalculates when inputs change. | It gives a clear, correct call for June 1, with cost, notice deadline and Stage 2 dates that hold up when the method is rerun. |
| What holds it back | The "likely" October 1 Stage 2 date is the midpoint of two August and two November traces, and the document explains this only on page 3. | The headline October 1 "likely" Stage 2 date is a midpoint between August and November clusters, explained only on page 3. | The October 1 "likely" Stage 2 date is a midpoint between August and November clusters, and that caveat only appears on page three. |
| Why this grade | Every question asked is answered on page one, and close testing found no mistake that matters. It also tests how fragile the June answer is, and the workbook recalculates live. Most professionals would deliver less checking and explanation. | I reran the lake model independently and the stage counts, first dates and June-versus-July answer matched. It answers each person's question in three readable pages and tests how fragile the answer is, which most would skip. | I reran the lake calculation independently and the stage counts and dates matched. Every question is answered up front, the Saturday deadline is caught, and the workbook recalculates live. Few professionals would deliver this much this cleanly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. My own rerun of the lake calculation gave the same counts, dates and recommendation. The missing pumping figures are in the accompanying workbook, a chart shows the worst case, and adding them would change nobody's decision.
- **Nothing** (the middle answer). My own rerun gave the same stage counts and key dates. The June call, cost, deadline and customer dates are clear. The omitted pumping figures are in the workbook, the chart shows the worst case, and neither changes the decision.
- **Nothing**. I re-ran the lake model and the stage counts matched. The recommendation, cost, notice date and Stage 2 dates are sound. The omitted pumping figures are in the workbook, a chart shows the worst case, and neither changes the decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Say in the summary, pumping comparison table, river station paragraph and cover message that even with June pumping, 1 of 15 dry-start years hits the intake floor (Stage 4) November 14.
- **15 minutes** (counts). Say in the report's summary, pumping table and discussion, and the cover message, that even with June pumping one dry year in 15 empties the lake to the intake floor, November 14.
- **15 minutes**. State in the summary, pumping comparison table, river station paragraph and cover message that even with June pumping, one dry-start year (2007) hits the intake floor November 14.

### Confirmed mistakes

Mistakes that matter:

1. The report never states that, even with the recommended June pumping, 1 of 15 dry-start years drops the lake to the intake floor, the worst stage (November 14). It says only that this year "reaches Stage 3". The figure is in the workbook. *(missing)*

Slips that would do no harm:

1. For the two pumping options, the report leaves out Stage 1 counts and nearly all results for the full 46 years, including lake levels. The operating plan requires every stage for both groups. These figures appear only in the workbook. *(missing)*

The verdict: The forecast, June 1 recommendation, cost, notice deadline and Stage 2 dates are all correct and clearly explained. The report's one real gap is not saying that the lake could still fall to the intake floor even with June pumping.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Gives a clear, correct June 1 call with cost, notice date and Stage 2 dates, backed by a live, checked workbook. | Every stage count and date I recomputed matched, and it gives a clear June 1 call with cost, notice deadline and tests of how close it is. | It gives a clear, correct decision to call June 1 pumping, with cost, notice deadline and Stage 2 dates, backed by a live, tested workbook. |
| What holds it back | The report's text never says the one failing June-pumping trace falls all the way to the intake floor in mid-November. | The text never says that one dry-start year still drops the lake to the intake floor in November even with June pumping. | The report never says in words that one dry-start year still drops the lake to the intake floor even with June pumping. |
| Why this grade | Every question asked gets a usable, correct answer, and the model was tested against last year's outlook. The unstated worst case is visible in a chart and the workbook, and would not change the decision. | The decision, dates and costs are right and easy to act on, and the live workbook exceeds usual practice. The unstated worst case matters, but it shows in a chart and the workbook and doesn't change the decision. | Every question asked gets a usable answer, and the model was checked against last year's outlook and the lake log. Leaving out the worst-case result is a real gap, but it doesn't change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own Section 7 daily routing from the inputs (46 traces, 2003 and 2004 left out). All stage counts, earliest dates and medians in Tables 2 and 3 match.
- Recomputed the month-end 90/50/10 percent lake levels in Table 1 for no pumps, June 1 and July 1. All match to 0.1 ft.
- Recomputed the antecedent class: 63.6 cfs, rank 5 from the bottom, dry start, 15 dry-start years. Matches.
- Recomputed nominations, including Dolomite kgal/month to MGD, the 1.04 factor and the data campus from July. The 37.2 MGD May to October average matches.
- Recomputed the costs: June \$284,988 (1,453 MG), July \$228,928 (1,093 MG), difference \$56,060. All match.
- Checked the notice dates: May 2, 2026 is 30 days before June 1 and is a Saturday; June 1 is 30 days before July 1. Correct.
- Reran the what-ifs: no data campus, plus and minus 5 percent demand, plus and minus 0.5 ft start level, Stage 2 cuts applied, and late pump starts of June 8, 15, 18 and 21. All match the Checks tab and the text.
- Reran the April 2025 outlook with scaled nominations. Stage counts match and levels are within 0.2 ft, as claimed.
- Ran the water balance against the lake log. Monthly mean differences match the Checks tab (largest -0.11 ft, February 2025).
- Checked the log for Stage 1 status: declared October 14, 2025 and lifted February 7, 2026, so it is not in force now. The document is consistent with this.
- Compared the Flow and Rain tabs with the CSV for every trace and day. No differences and no error cells.
- Recalculated the workbook in LibreOffice as issued and with changed start level, pump months and customer switch. It recalculates correctly, and the as-issued results are unchanged.
- Looked at all three document pages and the workbook page images. Figures agree with the tables, and I found nothing overlapping or unreadable.

Inspector 2:

- Rebuilt the Section 7 daily water balance from inputs/ and ran all 46 traces for the three pumping cases. Every stage count, earliest date, median date and month-end level in the doc matches.
- Compared the workbook's daily elevations with my model for every trace and day. The largest difference is under 0.00001 ft, and there are no error cells.
- Recalculated the workbook with changed start level, pump month and data campus switched off. Counts and levels match my model and the costs update.
- Antecedent class: 2026 mean flow is 63.6 cfs, rank 5 against 46 past years, dry start. The 15 dry-start years are correct.
- Nominations: Dolomite kgal/month conversion, the 1.04 factor, and the 37.2 MGD May to October average are all correct.
- Costs: \$284,988 for June and \$228,928 for July are right. May 2, 2026 is 30 days before June 1 and is a Saturday.
- Reran the Checks tab: start level, withdrawal, data campus, cutback and late-start cases, the April 2025 rerun, and the lake log comparison. All reproduce.
- Text claims checked: 1986 margins of -1.1 ft and +1.7 ft, seven traces at Stage 1 by May 2, June 15 slip, and 3 of 15 at 5 percent higher withdrawal. All are correct.
- Viewed the doc pages and figures. They are readable and agree with the numbers.
- Compared the doc's contents with Plan 7.4 and 7.5. Pumping-run results are incomplete; see the mistake reported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Starting point: lake at 507.04 ft on April 13, 2026, about 16,864 ac-ft or 78% of full pool (21,704 ac-ft), and 0.6 ft above the Stage 1 trigger for that day (506.4 ft). Found from the lake log, the storage table and interpolation of Table 4-1.
   - The work **agrees**
2. Years used and class: 46 traces, 1978 to 2025 without 2003 and 2004 (gage out of service). Mean LCC-1 flow March 1 to April 12, 2026 is 63.6 cfs; only 4 of the 46 years were lower, so 2026 is a dry start. The 15 dry-start years are 1978, 1983, 1986, 1988, 1992, 1997, 2000, 2002, 2007, 2009, 2012, 2014, 2018, 2022 and 2024.
   - The work **agrees**
3. Withdrawal at the intake, nominations x 1.04, with Dolomite converted from kgal per month and the data campus from July: Apr 32.6, May 31.4, Jun 36.4, Jul 39.9, Aug 41.1, Sep 39.1, Oct 35.4, Nov 34.0 MGD (May to October average about 37.2).
   - The work **agrees**
4. No pumping: dry-start traces reaching Stage 1, 2, 3, 4 by November 30 are 13, 9, 7 and 4 of 15; all years 23, 14, 8 and 5 of 46. Stage 3 risk is 47% in the matching class, well over the 1 in 10 limit. One trace either way is acceptable: 2012 passes Stage 3 by only 0.4 ft.
   - The work **agrees**
5. Pumps from June 1: dry-start traces reaching Stage 1, 2, 3, 4 are 9, 4, 1 and 1 of 15 (Stage 3 = 7%, within the limit). Pumps from July 1: 10, 7, 2 and 1 of 15 (Stage 3 = 13%, over the limit). On all years July would look acceptable (3 of 46, 7%), but Section 7.4 bases decisions on the matching class.
   - The work **agrees**
6. Recommendation: call the river station from June 1. Written notice must reach the power company by May 2, 2026 (30 days before), which is a Saturday, so in practice by Friday, May 1. That is before the mid-May update. July 1 does not meet the tolerance.
   - The work **agrees**
7. Cost: June 1 start = 38,000 + 5 x 21,500 + 96 x 1,453 MG = \$284,988. July 1 start = 38,000 + 4 x 21,500 + 96 x 1,093 MG = \$228,928. June costs \$56,060 more.
   - The work **agrees**
8. Stage 2 dates for the interruptible customers, dry-start years: no pumps, earliest June 23 and median September 12 (9 of 15). Pumps from June 1, earliest August 15 and median about October 1 (4 of 15). Pumps from July 1, earliest June 23 and median August 28 (7 of 15). Dates may shift by a day or two with the day convention used.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
