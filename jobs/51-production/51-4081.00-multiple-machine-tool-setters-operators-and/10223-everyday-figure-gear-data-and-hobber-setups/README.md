# Figure gear data and hobber setups

[All jobs](../../../README.md) › [Production](../../README.md) › [Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10223

> **O\*NET task:** Compute data, such as gear dimensions or machine settings, applying knowledge of shop mathematics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out dimensions, inspection sizes and hobbing machine settings for eight replacement mill gears, with one setup sheet per gear and a machine-hours tally. |
|:---|:---|
| Employer (invented) | Ten Mile Creek Mill Repair, Toledo, OH |
| To hand over | Excel workbook with eight gear setup sheets and an hours tally |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Bishop <maxine@tenmilecreekmill.com>  
> **To:** Layla Gomez <layla@tenmilecreekmill.com>  
> **Date:** Thursday, May 7, 2026, 4:52 PM  
> **Subject:** Fwd: Fulton Prairie gears, job 26-118
>
> Hi Layla,
>
> Josiah's gears from Delta, see below. Eight of them, four pairs. Can you figure them and the hobber setups so we can cut? One filled-out setup sheet per gear, on our blank form, all in one Excel file with a tab for each gear. Fill in the Hobber Tally tab at the back too, I need the total hours so I can tell Paul a date.
>
> Jose turns blanks Monday and only needs your ODs. Jorge starts hobbing Wednesday on second shift and he'll be going straight off your sheets, so actual gears off the rack please, not just ratios. All of it goes on Hobber No. 2.
>
> Attached everything I could think of: Josiah's teardown, the hobber data sheet, the hob list, how we cut gears, the blank form, and that old parts page. Oh, and use the hob list as is, I walked the rack last week and it's right.
>
> If you have to make a call on something, put it in the notes box on that gear's sheet so Jorge sees it.
>
> There's half a coffee cake in the office, help yourself!
>
> Maxine
>
> ---------- Forwarded message ----------  
> **From:** Josiah Simmons <josiah@tenmilecreekmill.com>  
> **Date:** Wed, May 6, 2026, 6:18 PM  
> **Subject:** Fulton Prairie gears, job 26-118
>
> Maxine, teardown sheet's attached. Roller mill, the No. 3 leg and the seed cleaner are all apart on Paul's floor. He wants them back together before wheat comes in. Teeth I counted, the rest is off worn parts, so ODs are going to be a little under what they were new. Centers are good, I took those off the housings. The leg pair is a funny one, Paul dug out the original parts page and I scanned it.
>
> Josiah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-118\_teardown.xlsx](inputs/26-118_teardown.xlsx) · Excel workbook, 7 KB
- [Gear\_Hob\_Setup\_Sheet\_BLANK.xlsx](inputs/Gear_Hob_Setup_Sheet_BLANK.xlsx) · Excel workbook, 8 KB
- [Hobber\_No2\_data\_sheet.pdf](inputs/Hobber_No2_data_sheet.pdf) · PDF, 6 KB
- [How\_we\_cut\_gears.docx](inputs/How_we_cut_gears.docx) · Word document, 37 KB
- [KA\_bulletin47\_p12\_scan.png](inputs/KA_bulletin47_p12_scan.png) · picture, 1,001 KB
- [hob\_rack\_list\_2026-04.csv](inputs/hob_rack_list_2026-04.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_Gear\_Hob\_Setup\_Sheets.xlsx](output/26-118_Gear_Hob_Setup_Sheets.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Maxine,
>
> The setup sheets for job 26-118 are done: one tab per gear on our form, with the Hobber Tally filled in at the back. Change gears are actual gears off the rack, and I checked each set for stud clearance and for using the same gear twice.
>
> **Date for Paul:** Hobber No. 2 needs **22.65 hours** for all 13 pieces. If Jorge starts Wednesday 5/13 and gets 8 full hours a shift, he finishes late Friday 5/15 with about an hour to spare. I'd tell Paul they come off the hobber Monday 5/18. That doesn't count any work after hobbing or the drive to Delta.
>
> **Blank ODs for Jose (+.000 / -.005):**
>
> | Gear | Qty | Material | Blank OD |
> |---|---|---|---|
> | A1 | 2 | 4140 PH | 8.333 |
> | A2 | 2 | 1045 | 12.333 |
> | B1 | 2 | 1045 | 3.250 |
> | B2 | 2 | Cast iron, cl. 40 | 7.000 |
> | C1 | 2 | 4140 PH | 3.280 |
> | C2 | 1 | 1045 | 12.120 |
> | D1 | 1 | 1045 | 2.953 |
> | D2 | 1 | Cast nylon 6 | 8.622 |
>
> **Calls I made, all in the notes boxes:**
> - **A pair (roll drive):** The helix is 23° 33', figured from the 10.000 centers. Josiah's 24 was only a protractor reading.
> - **C pair (No. 3 leg):** I followed the factory parts page, so the pinion is .080 over standard on the OD and the gear is .080 under. Jose shouldn't "correct" either one.
> - **D pair (seed cleaner):** It's module 3, not 8 pitch, so it gets hob H-13. Backlash is doubled to .012 because the gear is nylon.
> - **D2 blank:** I figured the OD, because Josiah's came off melted teeth.
>
> **Two things to go over with Jorge:**
> - **Feed gears on A1 and A2:** The rough and finish cuts use different feed gears, and the data sheet warns you can lose the tooth on a helical if the feed is disengaged. The sheets say how to swap them. If he'd rather not, he can rough at the finish feed, which adds about 1.5 hours for the four pieces and pushes the finish past Friday.
> - **Table worm:** It needs taking up before A1, and checking again before C1, since both are 4140.
>
> I put L. Gomez and 5/7/2026 on the sheets as figured by and date.
>
> Files are in output/:
> - 26-118_Gear_Hob_Setup_Sheets.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All eight sheets and the hours tally are complete. Blank sizes, pin measurements, gear choices, speeds and times agree with the shop's own documents, and the judgement calls are noted for the operator.
- **Nothing** (counts). All eight setup sheets and the hours tally are complete. Blank sizes, gear choices, pin measurements and times matched my checks and the shop's rules, and judgement calls are noted for the operator.
- **Nothing**. All eight gears are figured correctly, with real gears from the rack, the right cutters, blank sizes and checking sizes. The hours add up, and judgment calls are noted where the operator will see them.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All eight setup sheets and the 22.65-hour total check out against the shop's own rules. Blank sizes, tooth sizes, gear picks, speeds and times are right, and judgment calls are noted for the operator. I found nothing wrong.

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
| What it does best | Every blank size, pin measurement, gear train and cutting time checks out, including the tricky helical, long-addendum and metric pairs. | Every blank size, over-pins size, change gear train and cutting time checks out, including the helical, long-addendum and metric pairs. | Every blank size, gear train, pin size and cutting time checks out, including the awkward helical, long-addendum and metric pairs. |
| What holds it back | Notes boxes are dense small print, and the feed-gear swap on the helicals leaves the operator a delicate step to manage. | The helical sheets default to swapping feed gears between cuts, which risks losing the tooth, though a safer option is given. | Swapping feed gears between rough and finish on the helicals risks losing the tooth, though the sheet warns of it and gives an alternative. |
| Why this grade | All eight sheets can go straight to the machine. I recalculated the over-pin sizes and they match to four places, the change gears are in the rack and fit, and the notes catch the traps most people would miss. | All eight sheets can go straight to the machine. I recalculated the key sizes and gear trains and they were right, the traps in the old measurements were caught, and the notes tell the operator what matters. | The operator can cut straight from these sheets. My recalculation of gear trains and pin sizes matched, the traps in the teardown were caught, and the notes explain each call. Most setters would slip somewhere across eight gears. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Blank sizes, measuring-pin sizes, gear choices, speeds and hours all check out against the shop's own rules. The tricky gears were handled correctly, and the judgement calls are written where the operator will see them.
- **Nothing** (counts). All eight sheets and the hours tally are complete. I recalculated gear sizes, pin measurements, change gears, speeds and times, and they match the shop's own rules. Judgment calls are explained where the operator will see them.
- **Nothing**. All eight sheets and the hours total are complete on the shop's own form. Blank sizes, gear choices, pin measurements and times checked out against the shop's rules, and judgement calls are noted for the operator.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All eight setup sheets and the hours tally are complete and correct: blank sizes, tooth sizes, rack gears, speeds and the 22.65-hour total all check out. The notes give the operator clear, sound calls on the odd pairs, and nothing needs fixing.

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
| What it does best | Every gear size, pin measurement, change-gear set and time checks out, so the operator can cut straight off the sheets. | Every gear size, over-pins limit, change-gear set and cutting time checks out, and all the odd pairs were read correctly. | Every gear's sizes, over-pin checks, change gears and cutting times check out, so the operator can cut straight from the sheets. |
| What holds it back | The mid-job feed gear swap on the helical gears carries some risk and is left for the operator to settle. | Swapping feed gears between helical cuts goes against the data sheet's warning and leaves Jorge to choose, though a safe fallback is given. | The helical sheets default to swapping feed gears between cuts, which risks losing the tooth, though a safer option is given. |
| Why this grade | I recalculated the over-pin sizes and checked the gear trains, and all were right. It handles the odd leg pair, the metric pair and the nylon gear correctly, with short useful notes and a supported finish date. | The operator can cut straight from these sheets. The numbers I recalculated were right, the traps in the old parts were caught, and the manager gets blank sizes, total hours and a realistic date. | All eight setups are right, including the traps: true helix angle, odd-sized leg gears, metric pair and nylon backlash. Notes are practical and the hours give a usable date. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Gear geometry: helix from 10.000 centers (23.5565 deg), leads, pitch diameters, all eight blank ODs, C pair +/-.040 addendum from the parts page, D pair module 3. All agree.
- Finish depths, tooth thickness max/min and backlash, including the doubled nylon allowance. All agree.
- Over-pins max/min for all eight gears, worked separately from involute geometry, with odd-tooth and helical corrections. All match to four places.
- Pin choice: closest to 1.728/DP that stands past the OD. The .1920 pin does sit below the tips on D1 and D2, as the note says.
- Index trains: all eight ratios exact, every gear is in the rack, both stud clearance rules are met, and no gear is used twice.
- Differential train 59-54-62-71: ratio .954095 against .954100 needed. Lead error is about .000006, inside .0003. Same gears on A1 and A2, idler only on the LH gear.
- Hob choice, head swivel angle and scale side checked against the hob list and data sheet. All correct.
- RPM and feed taken as next one down from the shop table, with feed gear pairs, machine capacity and table RPM limit. All correct.
- Approach, travel, minutes, hours per gear and tally total recalculated. 22.65 hr for 13 pieces is correct.
- Message: dates, spare time, OD table and the added time for roughing at finish feed (about 1.5 hr) all check.
- Feed gear swap on A1 and A2 compared with the data sheet warning. It is marked as a call, with a no-swap option and its added time given, so not counted as a mistake.
- Form labels compared with the blank form: none changed. All nine page images are readable, with no cut-off text.

Inspector 2:

- Pitch, helix, pitch diameter and blank OD refigured for all 8 gears from tooth counts, centers and the parts page: all match, including 23 deg 33 min off the 10.000 centers, +/-.040 addendum on C1/C2, and module 3 on D1/D2
- Backlash, tooth thickness max/min and finish depth (aimed at mid-tolerance): all match the shop rules, including doubled backlash for nylon
- Over-pins sizes recalculated independently, with helical and odd-tooth geometry: all 16 values agree to four places
- Pin choice checked against the pin set and the OD: correct, and the .1920 pin does sit below the OD on D1
- Hob choice, lead angle, head swivel and scale side: all correct against the hob list and data sheet
- Index and differential change gears: ratios exact or well inside the lead limit, every gear is in the rack, none used twice, both stud clearances pass on every set, idler correct on A2 only
- RPM and feed choices: each is the next one down from the shop table, and the feed gear pairs match the data sheet
- Approach, travel, cutting minutes, setup and load times: all recalculate, and the tally totals 22.65 hours for 13 pieces
- Dates: 5/13/2026 is a Wednesday, and 22.65 hours fits in three 8-hour shifts with about 1.35 hours spare
- Operator notes: which gears stay on between setups, the minutes added by roughing at finish feed, and the pin change per .001 of dial all check out
- Feed gear swap on A1/A2 compared with the data sheet warning: the shop feed table needs different rough and finish feeds. The sheets give a stopped-swap method and a same-feed alternative, and the message flags the risk, so I treat it as a disclosed judgment call
- Form labels compared with the blank form: all unchanged, with a tab for each gear and the tally at the back
- All 9 page images viewed: nothing cut off, overlapping or unreadable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pitch, hob and helix. A pair: 6 normal DP, 20 deg, hob H-06; cos(helix) = (44+66)/(2 x 6 x 10.000) = 0.916667, so helix = 23.556 deg (23 deg 33 min), A1 RH and A2 LH; leads 57.646 and 86.469 in. B pair: 8 DP, 14-1/2 deg, hob H-09 (single thread, not H-10). C pair: 5 DP, 20 deg, hob H-04. D pair: module 3 (8.467 DP), 20 deg, hob H-13; centers 141 mm = 5.551 in.
   - The work **agrees**
2. Pitch diameter / blank OD (in): A1 8.0000 / 8.3333; A2 12.0000 / 12.3333; B1 3.0000 / 3.2500; B2 6.7500 / 7.0000; C1 2.8000 / 3.2800 (addendum .240, long); C2 11.8000 / 12.1200 (addendum .160, short); D1 2.7165 / 2.9528; D2 8.3858 / 8.6220. Each is slightly above the worn OD on the teardown.
   - The work **agrees**
3. Normal tooth thickness MAX (MIN is .002 less), after half the pair backlash (A .008, B .006, C .010, D .012 doubled for nylon): A1 and A2 .2578; B1 and B2 .1933; C1 .3383; C2 .2800; D1 and D2 .1795. The C pair also shifts by plus or minus 2 x .040 x tan 20 = .0291 for the long and short addendum.
   - The work **agrees**
4. Over pins MAX / MIN (in): A1 8.3954 / 8.3903 and A2 12.3967 / 12.3915 on .2880 pins; B1 3.2944 / 3.2885 and B2 7.0505 / 7.0438 on .2160; C1 3.3236 / 3.3196 and C2 12.1941 / 12.1888 on .3456; D1 3.0202 / 3.0157 and D2 8.7007 / 8.6956 on .2160. For the D pair .1920 pins sit below the OD, so .2160 is the right pick. C2, D1 and D2 have odd teeth and need the cos(90/N) correction. Differences of .0001 to .0002 are rounding.
   - The work **agrees**
5. Finish depth from OD = whole depth + (half backlash + .001) / (2 tan pressure angle): A .3819, B .2773, C .4582, D .2753. Rough depth, A and C only, is .030 less: A .3519, C .4282. B and D are single cuts.
   - The work **agrees**
6. Head swivel to the nearest 5 min: A1 20 deg 55 min on R (helix less 2 deg 40 min); A2 26 deg 15 min on L (helix plus 2 deg 40 min); B 2 deg 40 min on L; C 3 deg 05 min on L; D 2 deg 30 min on L.
   - The work **agrees**
7. Change gears. Index = 24/N exactly, any rack gears that meet the stud rule, e.g. A1 24x24/(30x55), A2 24x33/(28x56); C2 needs the 59 and D2 the 71. Differential ratio for both A gears = 1.25 x 6 x sin(23.556 deg)/pi = 0.95410, same gears for both, e.g. 59x62/(54x71) = 0.954095, with the idler in for A2 (LH) only. Lead error must be .0003 or less over the 2.5 in. face, so the ratio must be within about .00026. No gear may appear in both trains at once, except that there are two 24s. Spurs: differential locked out.
   - The work **agrees**
8. RPM and feed, next step down: A1 52 RPM, .050 rough / .040 finish; A2 79, .080 / .050; B1 97, .050; B2 79, .063; C1 52, .050 / .040; C2 79, .080 / .050; D1 97, .050; D2 280, .080. Hobber hours for the quantity, with setup and loading: A1 6.97, A2 5.42, B1 1.44, B2 1.90, C1 2.49, C2 2.34, D1 1.08, D2 1.02. Total about 22.6 hours for 13 pieces.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
