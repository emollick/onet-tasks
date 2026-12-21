# Report tag depths for six idle wells

[All jobs](../../../README.md) › [Construction](../../README.md) › [Service Unit Operators, Oil and Gas](../README.md) › everyday assignment for O\*NET task 7088

> **O\*NET task:** Interpret instrument readings to ascertain the depth of obstruction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A slickline operator was asked to turn recorder data from six idle wells into a report showing how deep each is open and what blocks it. |
|:---|:---|
| Employer (invented) | Box Springs Slickline, Riverside, CA |
| To hand over | PDF tag report: one-page summary table and a page with charts for each of six wells |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: 10 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Wei Hart, whart@boxspringsslickline.com  
> **From:** Judy Moore, Cajalco Oil Company  
> **Date:** Tuesday, July 14, 2026  
> **Subject:** Tag report, Butterfield 2, 5, 6, 8, 11, 14
>
> Wei,
>
> I need the tag report for the six wells you ran July 7 to 9. One PDF. It goes in our idle well file, and Hiroshi Huang is writing the abandonment programs from it, so the depths have to be right.
>
> Page one, a summary table with all six wells:
>
> - Depth of the tag, from KB and from ground
> - What stopped you (fill, bridge, bad casing, plug) and how sure you are of it
> - Feet of fill above PBTD
> - Feet of open perfs above the tag, and feet covered
> - Fluid level, where the weight shows it
> - Largest OD that got to the final depth
>
> If a bigger tool stopped higher up in the same well, I want both depths.
>
> Then a page for each well:
>
> - Weight against depth chart with the tag marked, and a close-up of the set-downs
> - Your pick for each set-down
> - Counter to KB correction written out so Hiroshi can follow it
> - Anything else the tools felt on the way down, with depth
>
> If there's something the runs don't tell us about a well, say so. Don't guess at it.
>
> Our well data sheet is attached. KBs on it are from the original histories, and every depth we keep is from KB. You have your own recorder files, run sheets and counter check.
>
> Leave out pricing and don't recommend tools. Hiroshi will call for those separately.
>
> I need it by noon Thursday, July 16.
>
> Judy Moore  
> Operations, Cajalco Oil Company  
> Corona, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Butterfield\_idle\_well\_data.xlsx](inputs/Butterfield_idle_well_data.xlsx) · Excel workbook, 8 KB
- [Run\_sheets\_Butterfield\_2026-07-07\_to\_09.pdf](inputs/Run_sheets_Butterfield_2026-07-07_to_09.pdf) · PDF, 8 KB
- [U2\_recorder\_2026-07-07.csv](inputs/U2_recorder_2026-07-07.csv) · CSV table, 323 KB
- [U2\_recorder\_2026-07-08.csv](inputs/U2_recorder_2026-07-08.csv) · CSV table, 523 KB
- [U2\_recorder\_2026-07-09.csv](inputs/U2_recorder_2026-07-09.csv) · CSV table, 599 KB
- [Unit2\_counter\_check\_2026-07-06.xlsx](inputs/Unit2_counter_check_2026-07-06.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Butterfield\_Tag\_Report\_2026-07.pdf](output/Butterfield_Tag_Report_2026-07.pdf) · PDF, 1.8 MB

Butterfield\_Tag\_Report\_2026-07.pdf (the first 2 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Butterfield_Tag_Report_2026-07.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Butterfield_Tag_Report_2026-07.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Judy,
>
> The tag report for the six wells is done. It is one PDF, seven pages: the summary table on page one, then a page for each well. Depths are from KB, good to +/- 3 ft.
>
> | Well | Tag, KB | Tag, ground | What stopped us |
> |---|---|---|---|
> | Butterfield 2 | 2,781 | 2,770 | Fill, fairly sure |
> | Butterfield 5 | 3,105 | 3,095 | Cement on the CIBP, sure |
> | Butterfield 6 | 2,934 | 2,923 | Fill, fairly sure |
> | Butterfield 6, higher stop | 1,618 | 1,607 | Bad casing, sure |
> | Butterfield 8 | 2,611 | 2,600 | Fill inside the liner, fairly sure |
> | Butterfield 11 | 2,427 | 2,415 | Bridge, fairly sure |
> | Butterfield 11, higher stop | 2,417 | 2,405 | Top of the same bridge |
> | Butterfield 14 | 2,596 | 2,586 | Fill, fairly sure |
>
> Hiroshi should know these before he uses the depths:
>
> - **Butterfield 11:** We did not get through the bridge. It sits 763 ft above the top perf, so I left fill and covered perfs as "not known." The old casing leak you squeezed in 1994 starts 11 ft below our final depth. The runs don't say whether the two are connected.
> - **Butterfield 6:** 4.625" and 4.50" tools both stopped at 1,618, and a 2.50" bar dragged through. Below that, the casing is only shown open to 2.50". We can't say what kind of damage it is.
> - **Butterfield 14:** The depths come from the second run. The counter slipped 21 ft on the first, so I threw it out. The fill top is only 6 ft below the bottom perf.
> - **Fill footage:** This is your PBTD less the tag, and it assumes solid fill in between. We only felt the top.
>
> Two known depths came out within 1 ft of your data sheet: the Butterfield 5 PBTD and the Butterfield 8 liner top.
>
> **One thing to check:** we measured wellhead heights from the ground as it is now and took that as the ground elevation on your sheet. If a location has been cut or filled since the well was drilled, its KB depths shift by the same amount.
>
> The report is `output/Butterfield_Tag_Report_2026-07.pdf`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every main depth from KB matches the recorder files, and each cause is supported. The one-foot rounding slips sit inside the stated three-foot accuracy, and the loose weight wording on Butterfield 5 changes no decision.
- **Nothing** (counts). Every depth, cause and unknown asked for is there and matches the field records. The 1 ft rounding slips sit inside the stated 3 ft accuracy, and one loose phrase about weight changes no finding.
- **Nothing**. All six wells are covered as asked, with sound depths, causes and stated unknowns. The 1 ft rounding slips sit inside the stated 3 ft accuracy, and one loosely worded line does not change the plug finding.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Three Butterfield 8 depths are rounded twice and come out 1 ft too deep. The liner top should be 2,204 ft, not 2,205. The tag from ground should be 2,599, not 2,600, and the last set-down from ground 2,600, not 2,601. *(fact or figure)*
2. The Butterfield 5 headline says all the weight was gone in 1.5 ft. The page's own table and the recorder show it fell from about 236 to 112 lb, roughly half. The plug finding and depth are still right. *(wording)*

The verdict: A dependable report: tag depths, causes, fill, perforation footage and fluid levels match the recorder files for all six wells, and it says plainly what is unknown. The only faults are 1 ft rounding slips on Butterfield 8 and one overstated phrase on Butterfield 5.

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
| What it does best | Every depth is traced step by step from counter to KB, with the right wellhead offset for each well and the slipped run thrown out. | Every reported depth is worked step by step from counter to KB, with the slipped run, the running-speed hits and the varying zero points handled correctly. | Every tag depth is corrected from counter to KB in steps the abandonment engineer can follow, with the bad run thrown out and both stops reported. |
| What holds it back | Three Butterfield 8 depths are rounded 1 ft too deep, and one Butterfield 5 line overstates how much weight came off. | Three Butterfield 8 depths are rounded twice and read 1 ft deep, and one Butterfield 5 line overstates the weight loss. | Three Butterfield 8 depths are rounded one foot too deep, and the Butterfield 5 headline overstates how much weight came off. |
| Why this grade | All six wells have usable depths, causes, charts and plain statements of what is unknown. The slips are 1 ft, inside the stated 3 ft tolerance. Most crews would hand in less checking and explanation. | All six wells have sound depths, clear causes with stated confidence, readable charts and honest limits. The few 1 ft rounding slips sit inside the stated 3 ft tolerance. Most crews would hand in something thinner and less traceable. | All six wells have sound depths, clear charts, worked corrections and honest statements of what is unknown. The only errors are one-foot rounding slips, inside the stated three-foot tolerance, and one loose phrase. Few crews report this thoroughly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All six wells are covered and the main depths hold up. The rounding slips are one foot, inside the stated three-foot accuracy, and the loose wording about weight sits beside the correct figures. Neither would change the abandonment plans.
- **Nothing** (counts). Everything requested is there, with workings shown and unknowns stated. The one-foot rounding slips sit well inside the stated three-foot accuracy, and the loose wording on Butterfield 5 is corrected by its own table. No abandonment decision changes.
- **Nothing**. All six wells are covered, the depth corrections can be followed, and unknowns are stated. The one-foot rounding slips sit well inside the stated three-foot accuracy, and the loose weight wording is corrected by the table beneath it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Three Butterfield 8 depths were rounded twice and came out 1 ft too deep. The liner top should be 2,204 ft, not 2,205; the tag from ground 2,599, not 2,600; and the last set-down from ground 2,600, not 2,601. *(fact or figure)*
2. The Butterfield 5 summary says "all the weight" came off in 1.5 ft when the tool landed. The recorder and the page's own table show it fell from about 236 lb to about 112 lb, roughly half. *(wording)*

The verdict: The report gives sound depths, causes and fill footages for all six wells, shows its arithmetic and says plainly what the runs cannot tell. Its only faults are 1 ft rounding slips on Butterfield 8 and one overstated phrase on Butterfield 5.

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
| What it does best | Every reported depth is traced step by step from counter to KB, and the report states plainly what each well's runs cannot show. | Every tag depth is corrected from counter to KB in written steps, with charts, repeat set-downs and honest limits on what the runs show. | Every reported depth traces from counter reading to KB and ground, with traps like the slipped counter and recessed flanges handled correctly. |
| What holds it back | Three Butterfield 8 depths are 1 ft too deep from double rounding, and one Butterfield 5 phrase overstates the weight loss. | Three Butterfield 8 depths were rounded twice and read 1 ft deep, and one Butterfield 5 line overstates the weight lost. | Three Butterfield 8 depths are 1 ft too deep from double rounding, and one Butterfield 5 sentence overstates the weight loss. |
| Why this grade | It delivers everything asked, avoids the traps in the records (slipped counter, different zero points, a bridge mistaken for fill) and admits unknowns. The slips are 1 ft, inside the stated 3 ft tolerance. Most crews would hand in less. | All six wells are covered as asked, the slipped run is thrown out, and unknowns are stated plainly. The only errors are 1 ft, well inside the stated 3 ft tolerance. Most field crews would hand in less. | The depths are right within the stated tolerance, everything asked for is there, and unknowns are stated plainly, not guessed. The few slips are a foot or a loose phrase. Most crews would hand in something thinner. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recorder picks: pulled all slow set-downs for the six wells from the CSVs. Every reported counter pick is the last full-weight reading before weight falls off, and all of them match.
- KB and ground corrections: recalculated all picks from counter x 1.0015 plus the zero offset. All agree except three Butterfield 8 figures that were rounded twice.
- Zero offsets (flange or valve above or below ground, cellar wells 5 and 11): all six are right.
- Fill footage and perfs above/covered: recalculated from the Cajalco sheet, and all are right, including the 'not known' entries on Butterfield 11.
- Fluid levels: checked against the weight breaks going in and coming out. All are within the stated +/- 5 ft.
- Extra pull, weights before and after, and speeds: recalculated for every set-down, and they match within a few lb.
- Other tool indications: the Butterfield 6 drag at 1,618-1,623, the Butterfield 8 liner top and 4 lb drag, and the Butterfield 14 wax at 906-1,010 are all confirmed in the recorder data.
- Butterfield 14 run 1: correctly rejected. The counter came back at -21.0 ft against a 1 ft limit.
- Run sheet, well history and casing details quoted in the report: traced to the inputs and correct.
- Request coverage: the summary table, both depths on wells 6 and 11, charts, close-ups, picks, corrections and unknowns are all there. There is no pricing and no tool recommendation.
- Page images: all seven pages are readable and the charts match the tables.

Inspector 2:

- Recalculated every pick on all six wells (counter x 1.0015 + zero offset) from the recorder CSVs. KB and ground depths agree to the nearest foot, except the two Butterfield 8 roundings reported.
- Checked each pick against the 1-second weight data. Each is the last full-weight reading on a slow pass, and the before/after weights and extra pulls match.
- Checked flange and valve offsets against the run sheets, including cellar flanges added and above-ground heights subtracted. All are correct.
- Recalculated fill footage and open perfs above and below each tag from the data sheet. All are correct, and leaving Butterfield 11 fill and covered perfs as 'not known' is justified.
- Checked fluid levels against the weight breaks going in and coming out. 1,185, 1,630, 1,205, 840, 1,905 and 655 all hold.
- Scanned all ten runs for other weight anomalies. The Butterfield 6 drag at 1,618-1,623, Butterfield 14 wax at 906-1,010 and Butterfield 8 liner top are reported, and no unreported obstruction was found.
- Checked the Butterfield 14 run 1 rejection. The counter came back at -21.0 ft and the tag was 21.0 ft high, so using run 2 is right.
- Viewed all seven pages. The charts are readable, the tags are marked and the labels match the tables.
- Checked brief coverage. All requested columns, charts, picks, corrections and 'runs don't tell us' sections are there, with no pricing or tool advice.
- Checked the message against the report. The depths, 763 ft, 11 ft and 6 ft figures and history references agree.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Everything asked for is there, within the stated ±3 ft. The Butterfield 8 depths are 1 ft off from double rounding, inside tolerance and 2,204 is shown on the page; the Butterfield 5 table gives the true half-weight drop.
- **GPT-6.1 Terra (OpenAI): 10 minutes**. The landing description overstates the evidence for the plug. The one-foot Butterfield 8 rounding differences are within the stated depth tolerance and do not change the abandonment planning information.
  - Correct the Butterfield 5 landing description to say the recorded weight fell from about 236 lb to 112 lb, rather than all the weight coming off. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Method: KB depth = counter x 1.0015 + (KB elev - GL elev) - height of counter zero above ground (add if flange is in a cellar). Datum shifts: B-2 +9.7, B-5 +12.7, B-6 +10.0, B-8 +8.7, B-11 +15.0, B-14 +8.5 ft. Ground depth = KB depth minus KB height (11.0, 10.5, 11.0, 11.5, 12.0, 10.0). Tag is the first weight loss on a slow pass; +/- 3 ft.
   - The work **agrees**
2. Butterfield 2: counter 2,767.2, tag 2,781 KB / 2,770 ground (repeats 2,782). Soft sand fill: gradual weight loss, overpull to free, sand on tools. 87 ft fill above PBTD 2,868. Perfs 96 ft open, 49 ft covered of 145. Fluid level about 1,185-1,190 KB. 6.00 in. OD.
   - The work **agrees**
3. Butterfield 5: counter 3,087.7 on all three set-downs, tag 3,105 KB / about 3,094-3,095 ground. Hard, repeatable, no overpull: cement on the CIBP, PBTD 3,106, so no fill within accuracy. All 145 ft of open perfs clear; 3,150-3,205 is isolated below the CIBP. Fluid level about 1,630-1,635 KB. 4.625 in. OD.
   - The work **agrees**
4. Butterfield 6: 4.625 in. ring and 4.50 in. block stop hard at counter 1,605.6 = 1,618 KB / 1,607 ground; one-sided crescent with no sand means damaged casing (drag about 1,618-1,623). The 2.50 in. bar passes and tags soft fill at counter 2,919.6 = 2,934 KB / 2,923 ground; 86 ft fill above PBTD 3,020; perfs 134 ft open, 26 ft covered of 160. Fluid level about 1,205-1,210 KB.
   - The work **agrees**
5. Butterfield 8: two hang-ups at counter 2,193.0 = 2,205 KB are the liner top (record 2,204), not the tag, and confirm the depth correction. Final tag counter 2,598.9 = 2,611 (2,612) KB / 2,600 ground, soft fill; about 177 ft above PBTD 2,788; slots about 281 ft open, 169 ft covered of 450. Fluid level about 842-848 KB. 3.75 in. OD.
   - The work **agrees**
6. Butterfield 11: stop at counter 2,398.4 = 2,417 KB / 2,405 ground (first fast pass reads 2,416). Worked down to a last tag at about 2,427 KB with the 2.50 in. bailer, deepest counter reading 2,410.7 = 2,429. Sand, scale and oil bridge most likely, 763 ft above the top perf and just above the 1994 squeezed leak at 2,438-2,446. None of the 235 ft of perfs was reached; fill on PBTD and condition below cannot be stated (1,123 ft from stop to PBTD is not proven fill). Fluid level about 1,905-1,910 KB.
   - The work **agrees**
7. Butterfield 14: use Run 2 only; Run 1 counter slipped 21 ft and would give 2,575. Run 2 counter 2,583.6 = 2,596 KB / 2,586 ground, soft fill; 59 ft above PBTD 2,655; all 145 ft of perfs open, tag 6 ft below the bottom perf. Wax drag about 905-1,010 KB. Fluid level about 655-660 KB. 4.625 in. OD.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
