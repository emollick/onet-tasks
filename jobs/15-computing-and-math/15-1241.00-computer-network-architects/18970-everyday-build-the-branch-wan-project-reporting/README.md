# Build the branch WAN project reporting workbook

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18970

> **O\*NET task:** Develop or maintain project reporting systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel workbook that turns weekly carrier, equipment and change exports into a 48-site project tracker and one-page steering committee report. |
|:---|:---|
| Employer (invented) | Tidelands Pipe & Supply Company, Houston, TX |
| To hand over | Excel reporting workbook and one-page PDF status report |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **30 minutes**, so 96.4% of a person's time is saved (three judges: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Harris, Director, Network Services <kharris@tidelandspvf.com>  
> **To:** Hassan Turner, Network Architect <hturner@tidelandspvf.com>  
> **Cc:** Opal Huang; Kelly Harrison  
> **Date:** Monday, March 16, 2026, 7:22 AM  
> **Subject:** NET-2417 reporting workbook, due Tuesday 10:00 AM
>
> Hassan,
>
> The Branch WAN Refresh report is still put together by hand from four places, and it takes Opal most of every Friday. I want that finished before this week's steering committee.
>
> Build one Excel workbook that does the reporting. Opal runs it from March 20 on. Each Friday she should paste in the three new exports (carrier orders, equipment, change tickets), change the report date, and type the comments. Everything else calculates.
>
> It needs:
>
> - A tracker with one row for each of the 48 sites: milestones, stage, forecast cutover, days late, status color and what the site is waiting on.
> - The weekly report on one page, laid out in the order Kelly's rules give.
> - The weekly log, carried forward with the March 13 row.
> - Short refresh steps for Opal on the first tab.
>
> Follow Kelly's Rev 3 rules exactly. The steering committee approved those definitions and I will not reopen them. The exports will grow, so the formulas have to take more rows than we have today. Formulas only, please: no macros, no Power Query, no links to other files. Everyone here is on Microsoft 365.
>
> Load it with the March 13 exports and write the comments for this week's red and amber sites yourself. Comments should say what is holding the site and the next date that matters.
>
> Send me two files by 10:00 AM Tuesday: the workbook (.xlsx) and the March 13 report as a one-page PDF. The committee meets at 2:00 and Richard Smith will have the PDF in front of him, so it has to read cleanly when printed on letter paper.
>
> Attached: site list, the three March 13 exports, the weekly log through March 6, and the reporting rules.
>
> Karen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NET-2417\_reporting\_rules\_rev3.docx](inputs/NET-2417_reporting_rules_rev3.docx) · Word document, 38 KB
- [NET-2417\_site\_list.xlsx](inputs/NET-2417_site_list.xlsx) · Excel workbook, 11 KB
- [carrier\_orders\_2026-03-13.csv](inputs/carrier_orders_2026-03-13.csv) · CSV table, 19 KB
- [change\_tickets\_2026-03-13.csv](inputs/change_tickets_2026-03-13.csv) · CSV table, 14 KB
- [equipment\_2026-03-13.csv](inputs/equipment_2026-03-13.csv) · CSV table, 18 KB
- [weekly\_log.csv](inputs/weekly_log.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NET-2417\_reporting\_workbook.xlsx](output/NET-2417_reporting_workbook.xlsx) · Excel workbook, 161 KB
- [NET-2417\_weekly\_report\_2026-03-13.pdf](output/NET-2417_weekly_report_2026-03-13.pdf) · PDF, 34 KB

NET-2417\_weekly\_report\_2026-03-13.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NET-2417_weekly_report_2026-03-13.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Karen,
>
> The workbook and the one-page March 13 report are ready. I checked the results against a separate calculation of Kelly's rules, for March 13 and for eight made-up later weeks. I also ran a trial March 20 refresh with longer exports, and everything matched. I only had LibreOffice, not Excel, so please have Opal open it in Microsoft 365 before 10:00 and confirm Start reads "All OK".
>
> **March 13 position**
> - **Cutovers:** 21 of 48 sites are cut over, against 26 due by baseline.
> - **Status:** 6 red (up 1 from March 6), 5 amber (no change) and 16 green (down 3).
> - **Finish:** the forecast is June 25 against a June 2 baseline, 23 days late. El Dorado and Ponca City set that date because neither has ordered its primary circuit.
> - **MPLS still billing:** 11 cut-over sites, \$8,311.45 a month. Channelview RDC and Port Arthur are more than 45 days past cutover.
>
> **One extra Friday step for Opal**  
> Besides the pasting, date and comments you listed, she has to lock the week's log row by copying six cells and pasting them back as values. Without a macro, a formula can't keep last week's red, amber and green counts once new exports are pasted in. The March 13 row is already locked. The steps are on the first tab, and the Checks tab flags the row if it isn't locked.
>
> **Questions that may come up at 2:00**
> - **Fort Worth:** its change shows work on March 12 but is still in Review, so the rules count it as Ready, not cut over.
> - **Pleasanton and Gonzales:** both were cut over last week, but the export has no MPLS disconnect order for either. Together they bill \$1,251.05 a month.
> - **Monroe:** its March 24 cutover is approved, but the equipment is still in transit, due March 17.
> - **El Dorado and Ponca City:** the exports give no date for the signed building agreement or the carrier choice. Their comments use June 11, which is the rules' 90-day interval if the circuit is ordered now.
>
> Where the rules left a point open, my reading is on the Rules tab for Kelly to check. None of those readings changes an approved definition. The calculating tabs are protected against accidental typing, with no password.
>
> Files are in output/:
> - NET-2417_reporting_workbook.xlsx
> - NET-2417_weekly_report_2026-03-13.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 1 |
| Without it | 30 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The March 13 report is sound and can go to the committee. But the workbook will wrongly stamp later reports \"Do not send\" once Fort Worth's ticket closes, and Opal cannot clear that herself.
  - Change the check comparing cutover dates with the log so a ticket closed late passes, then test it with Fort Worth closed, so "Do not send" no longer appears. (20 minutes)
  - Make the chart's actual line take past weeks from the locked weekly log, so points already reported to the committee do not change later. (10 minutes)
- **30 minutes** (counts). The March 13 report is sound and can go to the committee. The workbook, though, will raise a false warning Opal cannot clear once Fort Worth's ticket closes, probably in her first week.
  - Change the check comparing cutover dates with the log so a ticket that closes late no longer shows a permanent "Do not send" warning, then test with a late closure. (20 minutes)
  - Make the chart's actual line take past weeks from the locked weekly log, so points already reported to the committee do not change later. (10 minutes)
- **35 minutes**. The March 13 report is sound and can go to the committee. But once Fort Worth's ticket closes, probably within days, the workbook will permanently print "Do not send" and redraw a past week's figure.
  - Change the check comparing cutover dates with the weekly log so a ticket closed a week late passes, then test it with Fort Worth's ticket closed. (20 minutes)
  - Make the chart's actual line take past weeks from the locked weekly log, and only the current week from the new data. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook treats a cutover whose ticket closes a week late as an error. Once Fort Worth's ticket closes, the report says "Do not send" every week, and Opal cannot clear it. Late closures are normal under the rules and should pass. *(does not work)*

Slips that would do no harm:

1. The chart recounts past weeks by cutover date instead of using the locked log. Once Fort Worth's ticket closes, its March 13 point changes from the reported 21 to 22, contradicting the log and the report already issued. *(does not work)*

The verdict: The March 13 report is accurate, follows the approved rules and fits cleanly on one page. The workbook has one real fault: a routine late ticket closure, likely as soon as March 20, sets off a \"Do not send\" warning that Opal cannot clear.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The March 13 one-page report follows the approved rules exactly, with correct figures and short, specific comments the committee can use as handed in. | The March 13 report applies Kelly's rules correctly, with sound comments on all eleven red and amber sites, on one clean printable page. | The March 13 report follows the approved rules, gets its counts and dates right, and fits cleanly on one printed page with specific, useful comments. |
| What holds it back | Once Fort Worth's ticket closes late, the workbook shows a permanent false "Do not send" warning that Opal cannot clear. | Once Fort Worth's ticket closes late, a false "Do not send" warning shows every week and Opal cannot clear it. | Once Fort Worth's late ticket closes, the report shows a "Do not send" warning every week that Opal cannot clear. |
| Why this grade | Tuesday's report is correct, clear and ready to print, and the workbook calculates properly with easy steps. A faulty check will raise a false alarm in coming weeks, but it sits off the printed page and is fixable. | The committee's page is correct and ready, and the workbook recalculates properly from new exports. A false on-screen warning will confuse Opal from the first live weeks and needs a fix, but the headline figures stay right. | Tuesday's committee page is correct and ready, and the workbook recalculates properly with new data. A false warning will likely appear from the first live week, but the figures stay right and the fix is small. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The March 13 report is right and can go to the committee. But the workbook will probably show a false 'Do not send' warning on Opal's first Friday, which she cannot clear, so two checks need correcting first.
  - Change the check comparing cutover dates with past log weeks, so a cutover closed a week late shows as a note, not a permanent 'Do not send'. (20 minutes)
  - Make the three 'export is from this week' checks show a caution instead of an error when nothing moved that week, and match the help text. (10 minutes)
- **30 minutes** (counts). The March 13 page is accurate and ready for the committee. But the workbook will probably say 'Do not send' on Opal's first Friday, over a normal late closure, and she has no way to clear it.
  - Change the check comparing cutovers with past weeks so a cutover closed a week late shows a note, not a permanent 'Do not send', and correct its help text. (20 minutes)
  - Change the three 'export is from this week' checks so a week with no activity gives a caution to confirm, not an error that blocks the report. (10 minutes)
- **35 minutes**. The March 13 report is sound and can go to the committee today. But the workbook will probably tell Opal 'Do not send' on her first Friday, with no way to clear it, so its warnings need correcting first.
  - Change the check comparing cutover dates with past weeks so a cutover closed a week late shows a note, not a permanent 'Do not send', and reword its help text. (20 minutes)
  - Make the three 'export is from this week' checks show a caution, not an error, when nothing moved in seven days, while still rejecting exports dated after the report. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When a cutover done one week is closed the next, a check fails for good and the workbook says 'Do not send'. Fort Worth will probably trigger this on Opal's first run, and she cannot clear it. A normal late closure should only be a note. *(does not work)*

Slips that would do no harm:

1. If no equipment moved in the past seven days, a correct, current export is still marked FIX and the workbook says 'Do not send'. The help text beside it says to carry on. A quiet week should be a caution, not an error. *(does not work)*

The verdict: The March 13 report is accurate, follows the approved rules and fits cleanly on one page. The workbook calculates correctly, but one built-in check will wrongly say 'Do not send' once Fort Worth's finished cutover is closed, probably on Opal's first run.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It applies Kelly's rules correctly to all 48 sites and produces a clean one-page report with specific, dated comments the committee can use. | It applies the approved rules faithfully and produces a clean one-page committee report with specific, dated comments for every red and amber site. | It applies the approved rules correctly across all 48 sites and produces a clean, accurate one-page report with specific, well-sourced comments. |
| What holds it back | A cutover closed a week late leaves a permanent "Do not send" warning that Opal cannot clear, probably on her first run. | A normal late-closed cutover, probably Fort Worth next week, sets off a permanent "Do not send" warning that Opal cannot clear. | A normal late closure, likely Fort Worth next week, leaves a permanent "Do not send" warning that Opal cannot clear. |
| Why this grade | The committee report is correct and easy to read, and the workbook covers everything asked. Its false alarm will confuse Opal and needs a small fix, but it does not print or change the reported figures. | Tuesday's report is ready to use and the workbook calculates everything requested. False warnings will confuse Opal from the first refresh and need a quick fix, but they do not change the figures or the printed page. | Tuesday's report is right and prints cleanly, and the workbook still calculates correctly the following week. But an over-strict check will probably raise a false "Do not send" on Opal's first run, needing a small fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Rev 3 rules in separate code from the raw inputs: stage, forecast, days late, color and waiting-on match the Tracker for all 48 sites
- Compared the three pasted exports and the Sites tab with the input files, cell by cell: no differences
- Checked the PDF headline, wave table, red and amber list, next 14 days and MPLS total (\$8,311.45, 11 sites): all correct
- Checked all 11 comments against the carrier, equipment and change notes: facts and dates are supported
- Ran eight made-up later weeks with changed and longer exports through LibreOffice: no tracker differences from the separate code
- Checked the PDF: one landscape letter page, fonts embedded, nothing cut off or overlapping
- Ran a March 20 refresh in which Fort Worth's March 12 change closes as Successful: Checks shows a FIX that cannot be cleared and the Report tab says 'Do not send'
- Ran March 27 after locking the March 20 log row: the same FIX remains

Inspector 2:

- Recomputed all 48 sites from the three CSVs and the Rev 3 rules in separate code: stage, forecast, days late, color and waiting-on all match the Tracker.
- Headline, wave table, log row (26/21/6/5/16/11), 14-day list and MPLS total (11 sites, \$8,311.45; 92 and 50 days) all agree with my figures.
- Compared the pasted exports and the site list in the workbook with inputs/ cell by cell: no differences.
- Checked the 11 comments and the message's figures against carrier notes, equipment lines and change notes: facts and dates agree.
- Recalculated in LibreOffice for March 13: Start reads All OK and no sites mismatch.
- Simulated March 20 with Fort Worth's change closed as Successful: site results are correct, but Checks raises a FIX that cannot be cleared and the Report tab says 'Do not send'.
- Simulated March 27 with the March 20 row locked: the same FIX is still there.
- Simulated March 20 with no new equipment activity: Checks again shows FIX and 'Do not send'.
- Checked file structure: no macros, queries or external links; array formulas are stored properly; formula ranges cover 5,000 rows; the PDF is one landscape letter page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. At March 13, 2026: 21 of 48 sites cut over against a baseline to date of 26 (5 behind). Last week was 19 against 23. The two new cutovers are B027 Pleasanton (3/10) and B041 Gonzales (3/11). Fort Worth B048 does not count because its change is still in Review.
   - The work **agrees**
2. Stages: 9 Closed, 12 Cut over, 4 Ready (B030 Bryan, B039 Houma, B042 Belle Chasse, B048 Fort Worth), 21 In progress, 2 Not started (B070 El Dorado, B071 Ponca City). B011 Freeport stays Cut over because its backup is not accepted, though its MPLS is off.
   - The work **agrees**
3. Status: 6 red, 5 amber, 16 green. Change from March 6 (5/5/19): red +1, amber 0, green -3.
   - The work **agrees**
4. Red sites, days late and forecast: B033 Longview 59 (4/17, revised FOC 4/3 plus 10 working days); B052 Pecos 37 (5/22); B070 El Dorado 28 (6/25, draft order); B047 Dallas RDC 24 (3/27, switches due 3/20 plus 5 working days); B071 Ponca City 23 (6/25, draft order); B044 Shreveport 14 (3/24, red because the 3/10 cutover was backed out and the new change is only in Assess).
   - The work **agrees**
5. Amber sites: B030 Bryan 20 days (3/18); B062 Elk City 20 (6/9, Not before date); B058 Lubbock 15 (4/24); B065 Mobile 15 (5/27, no FOC, submitted 2/12 plus 90 days plus 10 working days); B053 Big Spring 0 days (4/14), amber on its jeopardy code. B059 Borger at 7 days is green.
   - The work **agrees**
6. Forecast finish is 6/25/2026 against a baseline finish of 6/2/2026. Last forecast by wave: W1 12/11/2025, W2 2/3, W3 4/17, W4 3/27, W5 5/22, W6 6/25.
   - The work **agrees**
7. Approved cutovers March 14 to 27: B042 Belle Chasse 3/17, B030 Bryan 3/18, B039 Houma 3/19, B045 Monroe 3/24. Monroe still has equipment on site open (shipped 3/12, due 3/17) and Houma still has its backup open (FOC 3/18).
   - The work **agrees**
8. MPLS still billing after cutover: 11 sites, \$8,311.45 a month. More than 45 days past cutover: B012 Channelview RDC (92 days, \$1,577.25) and B016 Port Arthur (50 days, \$855.52). March 13 log row: 26, 21, 6, 5, 16, 11.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
