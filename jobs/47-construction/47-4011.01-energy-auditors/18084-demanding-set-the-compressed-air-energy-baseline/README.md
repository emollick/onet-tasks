# Set the compressed air energy baseline

[All jobs](../../../README.md) › [Construction](../../README.md) › [Energy Auditors](../README.md) › demanding assignment for O\*NET task 18084

> **O\*NET task:** Quantify energy consumption to establish baselines for energy use or need.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn logger data, service records and production schedules into one agreed annual electricity baseline for a candy plant's air compressors. |
|:---|:---|
| Employer (invented) | Two Branch Air Audits LLC, Chicago, IL |
| To hand over | Excel workbook and a two to three page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **20 minutes**, so 99.2% of a person's time is saved (three judges: 18 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Luz Garcia <luz@twobranchair.com>  
> **To:** Baselines <baselines@twobranchair.com>  
> **Date:** Thursday, July 9, 2026, 7:48 AM  
> **Subject:** FW: Baseline for Exhibit C, Kostner Avenue Candy (26-031)
>
> Morning! This one's yours if you'll have it. Randy is up in Waukegan all week with no signal and I'm on a roof till Friday, so everything we've got is in the folder: his loggers and notes, the service tickets, the shift report, work orders, the draft exhibit. Oh, and the rest of the email thread, which got a little warm.
>
> We need the compressed air baseline, start to finish. Two things please:
>
> 1. An Excel workbook with the whole calculation, live formulas where it counts, so either side can follow it from the readings to the answer. (Big logger crunching can be done elsewhere, just bring the results in and say how.)
> 2. A Word memo, two pages, three at the very most, addressed to Deborah, Helen and Reggie together. One baseline number they can write into Exhibit C, plus the other things the exhibit asks for.
>
> They've each got a favorite number already, so show them how ours squares with both. Be nice about it. Helen isn't a compressor person and Reggie very much is.
>
> Only the baseline. What the new equipment might save is Reggie's homework, and we don't give opinions on it.
>
> If you have to assume something, say so and keep going. Thanks a million, I owe you a paczki.
>
> Luz
>
> ---------- Forwarded message ----------  
> **From:** Deborah Ray (Kostner Avenue Candy Co.)  
> **Sent:** Wednesday, July 8, 2026, 3:15 PM  
> **To:** Luz Garcia  
> **Subject:** Baseline for Exhibit C
>
> Hi Luz,
>
> Files attached, I think that's all of it. Lawyers want Exhibit C filled in so we can sign before the new compressors go in the week of September 14. Helen and Reggie are about 670,000 kWh apart and I would like to stop being in the middle.
>
> Can you send us something we can all sign? It has to hold up for five years, and Minh needs to be able to update it every month from his shift report without calling anybody.
>
> Thanks,  
> Deborah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Compressor\_and\_dryer\_data\_sheets.pdf](inputs/Compressor_and_dryer_data_sheets.pdf) · PDF, 6 KB
- [Exhibit\_C\_Baseline\_draft4.docx](inputs/Exhibit_C_Baseline_draft4.docx) · Word document, 37 KB
- [FW\_RE\_RE\_compressor\_numbers\_for\_Exhibit\_C.eml](inputs/FW_RE_RE_compressor_numbers_for_Exhibit_C.eml) · email, 2 KB
- [Field\_notes\_RT\_26-031.docx](inputs/Field_notes_RT_26-031.docx) · Word document, 37 KB
- [Flow\_header\_pressure\_0602-0623.csv](inputs/Flow_header_pressure_0602-0623.csv) · CSV table, 811 KB
- [HOBO\_AC1-AC2\_amps\_0602-0623.csv](inputs/HOBO_AC1-AC2_amps_0602-0623.csv) · CSV table, 910 KB
- [Maintenance\_WO\_export\_070626.xlsx](inputs/Maintenance_WO_export_070626.xlsx) · Excel workbook, 16 KB
- [PQ\_AC3\_5min\_export.csv](inputs/PQ_AC3_5min_export.csv) · CSV table, 510 KB
- [Shift\_production\_Jul25-Jun26.xlsx](inputs/Shift_production_Jul25-Jun26.xlsx) · Excel workbook, 44 KB
- [TriRail\_service\_tickets\_Jul25-Jul26.pdf](inputs/TriRail_service_tickets_Jul25-Jul26.pdf) · PDF, 33 KB
- [one\_line\_sketch\_RT.png](inputs/one_line_sketch_RT.png) · picture, 92 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Kostner\_26-031\_Baseline\_Memo.docx](output/Kostner_26-031_Baseline_Memo.docx) · Word document, 41 KB
- [Kostner\_26-031\_Exhibit\_C\_Baseline.xlsx](output/Kostner_26-031_Exhibit_C_Baseline.xlsx) · Excel workbook, 1.9 MB

Kostner\_26-031\_Baseline\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Kostner_26-031_Baseline_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Kostner_26-031_Baseline_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Luz,
>
> The Excel workbook and a two-page memo to Deborah, Helen and Reggie are ready. The number for Exhibit C is **770,000 kWh per year, plus or minus 25,000 at 90 percent confidence**. By the machines' own meters, the plant actually used about 980,000 last year.
>
> **How it squares with theirs**
> - **Helen's 695,000:** that was our phone figure. One of the three current clamps on the AC-3 logger was on backward, so that leg was subtracted instead of added. The quick math also charged AC-1 too much for idling. Two smaller pieces are a drain valve stuck open June 9–12 and the fact that June was slow. The memo says plainly that the error was ours, so give Randy a heads-up before it goes out.
> - **Reggie's 1,367,000:** his hours are right. He priced every hour at full-load kW, but AC-1 idled for about 3,650 of its hours, and AC-2 and AC-3 mostly ran below full power.
>
> **Please look at this before you send it.** On July 1, the day after the Reference Year ended, Tri-Rail found AC-1's automatic stop switched off and turned it on. I read C-3 and C-4 as counting that, which takes out about 130,000 kWh. Without it the baseline is about 900,000. The memo says so openly and asks them to raise it now if they read C-4 differently.
>
> **What I had to assume**
> - Our meters are good to 2 percent; there are no calibration certificates in the folder.
> - The auto stop effect is calculated from June readings. Nobody has logged it yet.
> - The June three-line shifts stand in for the busy season. We have only five clean ones, so that is in the plus-or-minus.
> - The dryer's purge air is worked out from the idle hours, because its setting isn't on the data sheet.
>
> The other assumptions are on the workbook's Notes sheet.
>
> **Two things to watch**
> - Three leak tags are still waiting on parts. Fixing them, or changing any setting before September 14, moves the number. The memo gives them a simple weekend check to run the week before.
> - The fourth wrap line should be named in C-7 now as a reason to reopen the baseline.
>
> Minh's monthly sheet is paste, type the month, read the answer. I tested it with the full report, with bad rows and with an added line column; it refuses to give an answer when something is off. Neither file says anything about what the new equipment might save.
>
> The memo is dated July 9 and comes from the firm, with no preparer named. Add a name if you want one.
>
> Files are in output/:
> - Kostner_26-031_Baseline_Memo.docx
> - Kostner_26-031_Exhibit_C_Baseline.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The 770,000 figure, both reconciliations and the monthly sheet hold up. But the memo gives the client a September check that would fail falsely, and overstates how independent its contract-required cross-check is. Both are quick text fixes.
  - Correct the September weekend check in the memo and workbook: start it Saturday 10 pm, when the plant is really empty, and expect about 1,440 kWh with a smaller tolerance. (10 minutes)
  - Say in the memo that the 1 percent agreement relies on a correction from our own logger, and that without it the gap is about 4 percent, as expected. (8 minutes)
- **20 minutes** (counts). The baseline number, both reconciliations and the monthly sheet hold up. But the memo tells the plant to run a test that cannot work in September, and overstates how independent its cross-check is to parties about to sign.
  - Correct the pre-installation weekend check in memo and workbook: start Saturday 10 pm, not 6 am, expect about 1,440 kWh, and scale the allowed margin to 32 hours. (12 minutes)
  - Reword the memo's independent check: the 1 percent match uses a meter adjusted with the auditors' own logger; without their data the gap is about 4 percent. (8 minutes)
- **25 minutes**. The 770,000 figure, both reconciliations and the monthly sheet hold up. But the weekend check would fail falsely in September, and the memo oversells how independent its cross-check is to people about to sign a contract.
  - Change the pre-installation weekend check to Saturday 10 pm to Monday 6 am, about 1,440 kWh with a smaller tolerance, in both memo and workbook, because the plant works Saturdays in September. (15 minutes)
  - Reword the memo's "agree within 1 percent" claim to say one meter was scaled using our own logger, and that without our data the gap is about 4 percent. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo's pre-installation check needs an empty plant from Saturday 6 am to Monday 6 am. In September the plant wraps and cleans on Saturdays, so the check would fail falsely or be impossible. The empty window starts Saturday 10 pm, about 1,440 kWh. *(reasoning or advice)*
2. The memo says an independent check agrees within 1 percent, but one meter's readings were first scaled up 8.7 percent using the auditors' own temporary logger. Without their data the gap is about 4.4 percent, which only the workbook shows. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's Notes back up the five-hour clock correction with match scores of 0.91 and 0.60 for compressor AC-3. Those are not AC-3's scores; 0.91 belongs to all three compressors together, which score 0.76 one hour off. The correction itself is right. *(fact or figure)*
2. The workbook says the service tickets confirm all three of Reggie's running-hour figures. They show 8,728 hours for the largest compressor, not 8,760, because it was down 32 hours in January. The baseline is unaffected. *(fact or figure)*

The verdict: The 770,000 kWh baseline is sound, traceable, and tactfully reconciled with both sides' numbers. Two things need fixing before it goes out: the weekend check assumes an empty plant on working Saturdays, and the 1 percent independent check leans on the auditors' own logger.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It reaches a sound 770,000 kWh baseline and reconciles it line by line with both Helen's and Reggie's figures in a courteous two-page memo. | It gives one traceable baseline number and walks both Helen's and Reggie's figures to it, line by line, in live formulas. | It reaches a traceable 770,000 kWh baseline, reconciles both parties' figures line by line, and openly flags the one contestable 130,000 kWh judgment. |
| What holds it back | The weekend check before installation assumes an empty plant from Saturday morning, but the plant normally works Saturdays in September, so it could fail falsely. | The suggested weekend check assumes an empty plant from Saturday morning, when September Saturdays are worked, so it would fail or mislead. | The memo's weekend check assumes an empty plant on September Saturdays, when it is running, and its "within 1 percent" check is less independent than stated. |
| Why this grade | It caught the reversed sensor, stuck drain, leak repair and July setting change, which many would miss, and answers every exhibit clause. The flawed weekend check and overstated independent check are easily corrected and leave the baseline unchanged. | It catches the backward sensor, the idling compressor and the late setting change, fills every exhibit clause and gives Minh a working monthly sheet. The faulty weekend check and overstated independent agreement are easily corrected and leave the baseline unchanged. | It catches the backward sensor, idling machine, April leak repair and July setting change, and fills every exhibit clause. Minh gets a working monthly sheet. The flawed weekend check needs a quick fix but leaves the baseline untouched. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Baseline independently from the raw 1-minute amps, 5-minute AC-3 power and shift log: 769,500 kWh before rounding, against 770,000 submitted. Agrees.
- AC-3 logger: leg B is negative in all 6,025 intervals. Summing absolute values gives 43.8 kW against 15.2 kW exported. The UTC to local shift of -5 h is right.
- Logger\_5min columns for amps, flow, pressure and AC-3 legs match my own 5-minute averages of the raw files.
- Shift counts of 318 / 177 / 90 / 176 / 334 (1,095 in all) for the Reference Year are confirmed from the shift report.
- Mode kW, delivered scfm and the AC-1 auto-stop effect (about -130,000 kWh) are reproduced. Changing the idle threshold or timer moves the answer by less than 3,500 kWh, as stated.
- Exclusion of the stuck drain (6/9 10:40 to 6/12 9:20), the April 11 leak repair treatment, the October and January upsets and the rental kWh were traced to tickets and work orders. They are correct.
- Both bridges (Helen's 694,900 and Reggie's 1,366,900) tie to 770,000. The actual-use total of 979,600 was traced through the ticket readings.
- Baseline Demand of 142 kW (148 as found) was traced to the 6/5 and 6/22 half hours. It holds.
- Air: the acfm to scfm factor of 0.9325, purge of 102 scfm and the kWh per 1,000 scf figures were recalculated. They are correct.
- Recalculated the workbook in LibreOffice: no error cells, same answers.
- Monthly\_update with the full report pasted gives 74,206 for September 2025. A bad status code and an added W4 column both return 'See checks', as the message claims.
- Weekend check tested against the September 2025 shift log: it fails, because Saturdays are worked.
- C-8 check tested for independence: the 1 percent agreement relies on a factor taken from the temporary logger.
- Clock-correlation figures on the Notes sheet were recomputed: they do not match the quantity named.
- Memo is two pages and legible, and covers C-3 to C-8. It gives no opinion on new-equipment savings.

Inspector 2:

- Rebuilt the kWh model from the raw logger files with my own script (leg B sign fixed, UTC minus 5 h, two-point amps-to-kW, 10-minute auto stop, drain days out). I got 770,067 kWh before rounding the factors, against 769,984 handed in. As found I got 900,362, which matches.
- Counted shifts from the shift report for 7/1/25 to 6/30/26: 318 Off, 177 sanitation, 90 one-line, 176 two-line, 334 three-line. All match.
- Highest 30-minute averages: 142.0 kW on 6/5 and 148.5 kW as found on 6/22. Both match.
- Checked ticket readings, hour differences, rental hours, AC-3 display factor and actual use of 979,572 kWh against the PDFs and field notes. They match.
- Added up both reconciliation tables in the memo, from 694,900 and from 1,366,900. Both reach 770,000 within rounding.
- Compared auto stop, leak repair, drain, October and January treatment with C-3 and C-4. Consistent with the clauses.
- Recalculated the workbook in LibreOffice: no error cells, same answers.
- Monthly\_update: pasted the full report (October 2025 gives 80,434, same as the Baseline sheet), an inserted W4 column, a bad status code and a short month. It refuses an answer in the last three, as claimed.
- Auto stop sensitivity at 62 A, 90 A, 8 min and 12 min: each moves the Baseline by less than 3,500 kWh, as stated.
- Correlation of AC-3 kW with flow at -5 h: does not reproduce the stated 0.91.
- Compared the memo's weekend check with the shift report for the same season: the plant was working every Saturday.
- Viewed both memo pages: two pages, readable, nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mode hours, Reference Year: idle 2,544; sanitation 1,416; one line 720; two lines 1,408; three lines 2,672; total 8,760.
   - The work **agrees**
2. Average kW by mode from the June log, June 9 10:40 to June 12 09:20 removed: idle 74.0; sanitation 94.2; one line 95.2; two lines 97.4; three lines 139.6. Times hours = about 900,000 kWh (as logged, leaks fixed, auto stop off).
   - The work **agrees**
3. Auto stop: AC-1 power in unloaded minutes beyond the first 10 of each spell, by mode: idle 25.0; sanitation 11.7; one line 14.2; two lines 1.2; three lines 14.4 kW. Times hours = about 130,000 kWh. Baseline kW by mode: 49.0; 82.5; 81.0; 96.2; 125.2. BASELINE ENERGY = about 770,000 kWh (accept 750,000 to 795,000).
   - The work **agrees**
4. Actual Reference Year from ticket meters: AC-1 about 5,040 loaded hours x 87.8 kW plus about 3,690 unloaded x about 26 kW = 538,000; AC-2 2,689 h x 48.8 = 131,000; AC-3 display 276,294 x 1.09 = 301,000; rental 104 h x 66 + 227 h x 19 = 11,000. Total about 981,000 (accept 955,000 to 1,010,000). About 157 of the AC-1 loaded hours are an estimate for December 16 to January 8, which includes the winter shutdown; 100 to 250 is acceptable.
   - The work **agrees**
5. Walk: 981,000 actual; leaks about -76,000; AC-3 drive failure with rental and AC-1 board outage, net about -4,000; June drain about -1,000; = 900,000 as logged; auto stop -130,000; = 770,000. The split between leaks and upsets is approximate, and a worker may combine small items if this is said. The drain added only about 800 kWh in the real year, but leaving those days in the mode averages would inflate the as-logged year by about 18,000 kWh.
   - The work **agrees**
6. Reggie: 1,366,900; AC-1 unloaded time and measured power -248,600; AC-2 throttled -13,900; AC-3 part speed -134,300; rental +11,200; = 981,300 actual, then the walk above.
   - The work **agrees**
7. Helen: 694,900; power factor -112,300; AC-3 sensor +251,200; = 833,800, the true three-week average times 8,760; full-year schedule and drain removal +66,600; = 900,400; auto stop -130,500; = 769,900. The order of steps may change the amounts slightly.
   - The work **agrees**
8. Demand: 148 kW, June 22 about 10:45 to 11:15. Including the drain days gives about 160.
   - The work **differs, and the work is right**: 142 kW applies the auto stop, matching the baseline condition; the memo also gives 148 kW as before the change.
9. Air: delivered by mode, idle 129; sanitation 232; one line 236; two lines 330; three lines 413; year average 274 scfm (144 million cubic feet). Compressed is about 105 scfm more in each mode; year average about 379 scfm (199 million cubic feet). Energy per thousand cubic feet at 770,000 kWh: 3.9 compressed, 5.4 delivered. If clearly labelled as the logged condition (900,000 kWh), 4.5 and 6.3 are also correct.
   - The work **agrees**
10. Acceptable alternatives: modes split by which lines run rather than how many; hourly or shift regression with a fixed idle load; sanitation merged with one line, since their kW are nearly equal. A worker who leaves auto stop out of the headline but shows its value has misread C-3: mark c3 and c4 at partial.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unloaded motors: the amp logger needs the spot kW readings in the field notes. A fixed 0.87 power factor makes AC-1 idle at about 43 kW instead of 25 and inflates the as-logged year to about 1,024,000 kWh.
- Reversed sensor: the AC-3 power log has negative kW on phase B, so its total is one third of true. The controller kWh in the field notes confirms the fix. The same file is stamped in UTC, five hours ahead of the other loggers.
- Leak repair: one line among about 210 work orders shows 31 leaks fixed on April 11, 2026. The twelve months of hour meters include them for nine months. Exhibit C-4 makes the repaired state the baseline. A professional compares meters before and after.
- Setting changed after logging: the last service ticket (July 1) says AC-1 auto stop was turned on. The log shows AC-1 idling for long spells that will not recur. Exhibit C-3 asks for the condition just before installation, so the idle time past 10 minutes must come out.
- Stuck drain: opened at the June 9 service and fixed June 12, inside the logging period, upstream of the flow meter. It raises compressor power but not metered flow. A professional excludes those hours.
- Purge air: the heatless dryer vents about 15% of its rating before the flow meter. The files do not give the percentage; the sketch, the data sheet, trade knowledge and the compressor air balance together reveal it.
- Slow season and broken records: June has few three-line shifts while autumn runs three lines round the clock, so kW by mode must be applied to yearly shift hours. The meter record also has a lost AC-1 board and a two-week rental unit.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | AC-1 and AC-2 amps are turned into kW using the field spot readings, not one fixed power factor. | AC-1 power follows the two spot points (121.9 A = 87.8 kW loaded, 60.1 A = 25.0 kW unloaded), so AC-1 shows about 25 kW when idling (23 to 29 accepted). AC-2 averages about 46 to 51 kW while running. The memo or workbook says why a fixed 0.87 power factor is wrong for an unloaded motor. |
| c2 | 8 | The AC-3 power log is corrected for a backwards current sensor on phase B. | States that phase B reads negative because its current transformer was reversed, so the kW\_Total column is about one third of true. Uses A + \|B\| + C: about 49 kW in idle hours and about 44 kW average over the log. Confirms it against the AC-3 controller display (20,254 kWh between site visits; corrected log is about 1.09 times that, which fits drive and fan losses, while the raw total would be about 0.36). |
| c3 | 13 | The single Baseline Energy figure is close to 770,000 kWh a year. | One clear headline figure between 750,000 and 795,000 kWh, for the plant as it stands before installation: leaks fixed, drain fixed, AC-1 auto stop on, full Reference Year shift schedule. |
| c4 | 12 | The July 1 auto stop setting on AC-1, made after logging ended, is found and carried into the baseline. | Cites ticket 52066 (July 1, 2026: auto start/stop turned ON, 10 minutes). Reasons that Exhibit C-3 and C-4 make it part of the existing condition though no logger saw it. Removes AC-1 idle power only beyond 10 minutes unloaded, by operating mode, from the log. Total 115,000 to 145,000 kWh a year (about 25 kW in idle hours; 11 to 15 kW in sanitation, one-line and three-line hours; about 1 kW in two-line hours). |
| c5 | 9 | The April 2026 leak repair is found, kept out of the baseline and given a kWh value. | Cites the work order closed April 11, 2026 (31 of 34 leak tags fixed). Explains that service-ticket hours before that date include leaks that no longer exist, so last year's actual use is not the baseline. Puts the leak effect at 65,000 to 90,000 kWh over the Reference Year, from data. |
| c6 | 5 | Log data from June 9 to 12, when a receiver drain was stuck open, are left out of the baseline. | Excludes about June 9, 10:40 to June 12, 09:20, or subtracts the excess. Cites ticket 51940, or shows it in the data: compressors make about 100 scfm more than usual while the flow meter, which sits after the drain, shows no change. |
| c7 | 8 | Actual Reference Year use is worked out from the service-ticket meters, with the gaps in them handled. | Total between 955,000 and 1,010,000 kWh (about 981,000). Must split AC-1 into loaded and unloaded hours, bridge the missing AC-1 readings from December 16 to January 8 with a stated estimate, scale AC-3 display kWh up to input (about 1.09), and add the October rental unit (about 331 hours, about 11,000 kWh). |
| c8 | 8 | Energy is built from kW in each operating mode times that mode's hours in the full-year shift report. | Modes are idle, sanitation, and one, two or three wrap lines. Hours are close to idle 2,544, sanitation 1,416, one line 720, two lines 1,408, three lines 2,672 (total 8,760). Third shift is started at 10 pm the night before. A monthly table or formula needs only Minh's shift counts. Rejects total or kettle pounds as the driver, because much of that product never uses air. |
| c9 | 8 | Air compressed and air delivered are reported separately, with the dryer's purge air accounted for. | Delivered about 265 to 282 scfm on yearly average (idle about 129, three lines about 413). Compressed is 90 to 120 scfm higher, about 365 to 395 scfm. Says the gap is purge air vented by the heatless dryer ahead of the flow meter, normally about 15% of its 700 scfm rating (105 scfm). Converts compressor acfm to scfm (factor about 0.93 to 0.95). With the 770,000 kWh baseline, about 3.9 kWh per thousand cubic feet compressed and 5.4 delivered. |
| c10 | 4 | Baseline Demand is the highest normal 30-minute average of all compressors together. | Between 144 and 156 kW (about 148 kW, June 22, late morning), with the AC-3 log shifted five hours from UTC to local time so the three machines line up. |
| c11 | 6 | The baseline is tested against the service-ticket meters and carries a reasoned uncertainty. | Compares the mode model, before the auto stop change, with ticket meters for a period after the April repair. Agreement is within about 3% (April 28 to May 27: about 62,400 against 62,300 kWh; May 27 to July 1: about 77,000 against 77,800). Gives an uncertainty at 90% confidence between about 3% and 8% that includes meter and conversion error and the unmeasured auto stop effect, not just scatter in the log. |
| c12 | 5 | The memo shows, in steps with numbers, why Reggie's and Helen's figures differ from the baseline. | Reggie: 1,367,000 treats every running hour as full power; correcting gives about 981,000, then leaks and auto stop. Helen: about 695,000 has two logger errors that partly cancel (about -112,000 for power factor, about +251,000 for the AC-3 sensor), covers a slow season, and predates auto stop. Steps add up to the baseline. Tone is fair to both and a non-specialist can follow it. |
| c13 | 3 | The memo names the specific things at this plant that would reopen the baseline. | Names at least three of: the fourth wrap line due early 2027; the three leaks still unrepaired; AC-1 auto stop being changed or not staying on (with a check before installation); hand operation of AC-2; pressure settings; the dryer purge. |
| c14 | 3 | A non-specialist can find the number in the memo and trace it through the workbook. | Memo is at most three pages and puts the baseline figure in the opening lines. Workbook has live formulas from mode kW and hours to the annual figure, labelled units and stated assumptions. Figures match between the two, with no savings claims for the new equipment. |

Fatal mistakes:

- Adopts Reggie's 1,367,000 kWh or Helen's 695,000 kWh as the baseline.
- Uses the raw AC-3 kW\_Total column, so the largest share of idle-hour power is understated by two thirds.
- Gives no single Baseline Energy figure that could be written into Exhibit C.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
