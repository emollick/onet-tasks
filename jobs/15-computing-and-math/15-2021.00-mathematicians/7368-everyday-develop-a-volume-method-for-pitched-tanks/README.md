# Develop a volume method for pitched tanks

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › everyday assignment for O\*NET task 7368

> **O\*NET task:** Develop computational methods for solving problems that occur in areas of science and engineering or that come from applications in business or industry.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Develop and code a fast, accurate method converting probe level to gallons and back for pitched fuel tanks, with tank charts and a method note. |
|:---|:---|
| Employer (invented) | Briar Creek Tank Gauging, Inc., Charlotte, NC |
| To hand over | Python module, Excel strapping charts for eight tanks, and a method note |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 25) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing; GPT-6.2 Sol: 1 hour 40 minutes |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#gauging-eng, Tuesday, March 10, 2026**
>
> **Virginia Watkins** 9:52 AM  
> Arjun, between meetings so quick. Console firmware 3.4 still treats every tank as dead level with flat ends, scaled to whatever full volume got keyed in. Derita Asphalt's tank has 5 in of fall and reads about 350 gal low over most of the top half. Told them we're fixing it properly.
>
> **Virginia Watkins** 9:54 AM  
> Need you to work out a real volume method. Pitched tank, any of our four head types, probe anywhere along the shell. Level to gallons, and gallons back to level. Requirements are in ENG-118, please stick to the interface and the compute limits.
>
> **Ronald Rojas** 9:58 AM  
> I'm porting it to C starting Friday morning. Plain Python I can follow line by line, and a note with the formulas and constants so I'm not reverse engineering it from code again
>
> **Virginia Watkins** 10:41 AM  
> ok out of that one, 5 min. By end of day Thursday:
>
> 1. `tankvol.py`
> 2. `strapping_charts.xlsx` for the 8 tanks on Harold's schedule. He'll load them at the sites by hand until 4.0 ships
> 3. method note, Word or PDF, 4 pages max. Put in the checks against the Yadkin chart and Harold's water fill
>
> **Virginia Watkins** 10:43 AM  
> Also in the note, a small table: for each of the 8 tanks, the biggest change from the 3.4 reading at any whole inch, which way, and at what height. Judith's support line gets the calls when the numbers move
>
> **Virginia Watkins** 10:44 AM  
> Files: ENG-118_revB.docx, D-0412_tank_geometry.pdf, tank_schedule.xlsx, volcalc_34.c, yadkin_chart_PT-4072.pdf, water_fill_2618-01.xlsx. Back in meetings til 3

Files that came with it ([all of them as text](inputs-as-text.md)):

- [D-0412\_tank\_geometry.pdf](inputs/D-0412_tank_geometry.pdf) · PDF, 42 KB
- [ENG-118\_revB.docx](inputs/ENG-118_revB.docx) · Word document, 38 KB
- [tank\_schedule.xlsx](inputs/tank_schedule.xlsx) · Excel workbook, 7 KB
- [volcalc\_34.c](inputs/volcalc_34.c) · C file, 1 KB
- [water\_fill\_2618-01.xlsx](inputs/water_fill_2618-01.xlsx) · Excel workbook, 6 KB
- [yadkin\_chart\_PT-4072.pdf](inputs/yadkin_chart_PT-4072.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [strapping\_charts.xlsx](output/strapping_charts.xlsx) · Excel workbook, 26 KB
- [tankvol.py](output/tankvol.py) · Python code, 9 KB
- [VT-2\_method\_note.docx](output/VT-2_method_note.docx) · Word document, 151 KB

VT-2\_method\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="VT-2_method_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="VT-2_method_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Virginia, the volume routine, the charts for Harold's 8 tanks and the method note (3 pages) are done. The routine meets every limit in ENG-118 and passes both field checks:
>
> | Check | Limit | Worst found |
> |---|---|---|
> | Yadkin chart | 1 gal | 0.5 gal; all 72 entries match once rounded |
> | Harold's water fill | 0.5% of capacity | 0.19% (13 gal); 3.4 reads 71 to 359 gal low on the same readings |
> | Volume accuracy, full range of tanks | 0.02% of capacity | 0.0016% |
> | Gallons back to level | 0.01 in | 0.00014 in |
> | sqrt and trig calls per volume | 300 | 197 |
> | Volume evaluations per height | 15 | 15 |
>
> **For Judith** (the full table is in section 2 of the note):
>
> | Tank | Biggest change from 3.4 | At height |
> |---|---|---|
> | 2611-01 | 78 gal lower | 96 in |
> | 2611-02 | 343 gal higher | 47 in |
> | 2611-03A | 193 gal lower | 89 in |
> | 2611-03B | 83 gal higher | 80 in |
> | 2614-01 | 22 gal higher | 37 in |
> | 2615-01 | 14 gal lower | 19 in |
> | 2617-01 | 231 gal lower | 29 in |
> | 2618-01 (Derita) | 354 gal higher | 63 in |
>
> 2611-02 also reads up to 122 gal lower near the top, so that site may call about both directions.
>
> **Please act on this one: alarm and shutoff heights change too.** If the consoles still use the setpoints 3.4 worked out at setup, six of the eight tanks trip late. Derita's 95% shutoff would sit at 75.8 in, which is 96.6% of true capacity; the chart says 73.8 in. Harold should enter the new 90% and 95% heights along with the charts, starting with Derita and 2611-02.
>
> **Derita:** re-keying the full volume alone won't fix it. The keyed 6,500 gal should be 6,717, but even with that corrected 3.4 would still read up to 194 gal low.
>
> **Question for Ronald, before Friday:** is "Slope = fall / l" on D-0412 the sine of the pitch? I assumed so, because the drawing measures length along the shell. If he meant the tangent, it is a one-line change. It makes no practical difference on these eight tanks (0.04 gal at most), but on a very long, steep tank it would exceed the 0.02% limit. The note also has a table of test values for checking his C port.
>
> The charts are only as good as the surveyed fall and probe position. An extra 1/8 in of fall moves 2611-02 by up to 12 gal, so any tank that settles or is re-shot needs a new chart.
>
> Files are in /work/output:
> - tankvol.py
> - strapping_charts.xlsx
> - VT-2_method_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 50 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I re-ran the code: all eight charts and the support table match. The dip at the very top needs a probe at the extreme end, is thousandths of a gallon at measurable slopes, and touches none of these tanks.
- **Nothing** (the middle answer). Charts, comparison table and field checks hold up. The dip at the very top is under 0.01 gallon for any slope the crew can measure, and affects none of the eight tanks.
- **Nothing**. Charts, code and note agree, and match the real-world checks. The dip at the very top needs a probe exactly at the tank's end and almost no slope; at slopes people can measure it is under 0.01 gallon.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**. Replace the rounding-sensitive arcsine step in the shell formula with a stable equivalent, retest near-full tanks with the probe at either end, and correct the note's formula and claims.
- **50 minutes** (counts). Rewrite the shell formula's angle step so rounding cannot distort it near a full tank, retest with the probe at the high end, and correct the note's formula and claims.
- **60 minutes**. Rewrite the shell formula so rounding cannot lose gallons when the high end is almost full, retest with the probe at that end, and correct the note's formula and claims.

**Confirmed mistakes**

Mistakes that matter:

1. The note says a rising level can never show falling volume. When the probe sits exactly at the tank's high end, the code can lose up to about 0.3 gal at the very top, breaking an absolute requirement. The C version would inherit this. *(does not work)*

The verdict: The charts, setpoints and comparison table for all eight tanks are correct, and both field checks hold. The one fault is a tiny volume drop at the very top when a probe sits at the tank's high end, which the note wrongly says cannot happen.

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
| What it does best | The volume routine is accurate and simple to port, and it is backed by independent checks, real field data and ready-made test values. | The volume method is correct for all eight tanks, stays inside the compute limits, and matches both the manufacturer's chart and the water fill. | An exact shell formula with a fixed, simple head calculation meets the accuracy and compute limits and matches both real-world checks closely. |
| What holds it back | The note claims volume can never fall as level rises, but rounding breaks this slightly when the probe sits exactly at the high end. | The note claims volume can never fall as level rises, but a rounding fault at the very top breaks this in a rare corner case. | It claims volume can never fall as level rises, but rounding can lose up to 0.3 gal with the probe exactly at the high end. |
| Why this grade | All eight charts, the setpoints and the support table held up on recalculation, and the note lets the programmer port the code directly. The one flaw is a fraction of a gallon in a rare, nearly full case. | My independent recalculation matched every chart and the support table. The note gives the programmer formulas, constants and test values in three pages. The one fault needs a nearly level tank with its probe at the extreme end. | All eight charts match the code, the support table is right, and the note lets the programmer port without guessing. The one flaw is a fraction of a gallon in a rare setup none of these tanks has. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation matched all eight charts, the alarm heights and the table of changes. The code follows the specification, and the note is clear enough to port from. The open slope question makes no practical difference to these tanks.
- **Nothing** (counts). An independent recalculation matched the routine, all eight charts, the alarm heights and the support table. The note is within the page limit and clear enough to port from. The one open question barely affects these tanks.
- **Nothing**. An independent recalculation reproduced all eight charts, the alarm heights and the changes from the old readings. The maker's chart matches, the limits are met, and the note gives the programmer what he needs.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The volume routine, the eight tank charts and the method note are correct and complete. Independent recalculation matched every chart entry, both field checks and the accuracy and computing limits, and no mistakes were found. It also usefully warns that old alarm heights trip late.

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
| What it does best | The volume method is correct, stays inside every compute limit, and matches both the manufacturer's chart and the real water fill. | The volume routine is correct, stays within every compute limit, and is proven against both the manufacturer's chart and the real water fill. | The volume method is exact for the shell and tightly accurate for the heads, and it matches both field checks inside every compute limit. |
| What holds it back | The three-page note is dense, and the port test table covers only the eight scheduled tanks, with no bad-input or extreme cases. | The three-page note is dense, and the support-line table sits among technical material that Judith's team will not need. | The method note is dense, and the support-line table shares space with formulas that only the firmware engineer needs. |
| Why this grade | I recomputed the charts, change table and random tanks independently, and everything agreed. The code is easy to port, and the author also warned that existing alarm and shutoff heights would trip late, which most would miss. | My re-run matched every chart entry, setpoint and change-table figure. It meets every written requirement, gives the programmer test values, and warns unprompted that existing alarm heights on six tanks would trip late. | My independent recalculation confirmed the routine, charts and change table. The code is easy to port, the note fits the page limit, and it warns that alarm and shutoff heights must change, which nobody had asked about. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent 20,000-slice integration for all 8 tanks. Capacities match, and tankvol.py is within 0.03 gal at every whole inch.
- Compared every strapping chart entry with the independent volumes. All match to the gallon except two exact half-gallon ties (2611-03A at 32 in, 2617-01 at 27 in), where the gap is under 0.01 gal and well inside the accuracy limit.
- Checked volume at h = 0 and the 90% and 95% heights rounded down to 0.1 in. All 8 sheets are right, and the tank records match the schedule.
- Ran 3,000 corner and random tanks over the accepted ranges. Worst volume error was 0.0014% of capacity. The claimed worst case (144 x 24 in, level, FD heads) gave 0.00155%, which agrees with the stated 0.0016%.
- Ran 60,000 height(volume(h)) round trips, including corner tanks. Worst error was 0.00013 in, against a 0.01 in limit.
- Stepped 400 tanks at 0.01 in near both ends of the probe. Volume never fell.
- Counted compute in the running code: 195 sqrt and trig calls on one tank (197 worst case by the structure) and 15 volume evaluations in height(). Both are within limits.
- Tried NaN, infinity, None, unknown head codes, out-of-range fields, and h at or beyond 0 and d. Status codes and returned values follow ENG-118.
- Yadkin chart: all 72 entries match after rounding, with a largest difference of 0.496 gal.
- Water fill: all 20 differences in the note reproduce, worst -13.0 gal (0.19%). The 3.4 column and the 71 to 359 gal low range also reproduce.
- Support table: size, direction and height of the biggest change reproduce for all 8 tanks. For 2615-01, 19 in and 20 in are tied to within 0.001 gal.
- Setpoint claims reproduce: six of eight tanks trip late, Derita at 75.8 in is 96.6%, and 2611-02 at 108.3 in is 96.1%.
- Note constants (Gauss points and weights, FD joint, depth and volume) and the port test table all reproduce.
- Sine versus tangent: 0.04 gal at most on these tanks and 0.044% on an 800 in tank at full pitch, as stated. The 1/8 in fall sensitivity and the room left at h = d also reproduce.
- Viewed all three note pages and two of the eight chart page images. They are legible, nothing overlaps, and the note is within the 4-page limit.

Inspector 2:

- Independent 20,000-slice integration of all 8 tanks at every whole inch: all chart entries are present and agree to the nearest gallon; capacities and h = 0 volumes match
- 90% and 95% setpoint heights re-solved independently: all 16 are correct and rounded down to 0.1 in
- volume() against my own integration on 6,000 random and corner tanks: worst 0.0013% of capacity; level 144 x 24 in FD tank 0.00155% (limit 0.02%)
- height(volume(h)) on 200,000 random and corner cases from 0.5 in to d - 0.5 in: worst 0.00015 in, all status OK (limit 0.01 in)
- Monotonic test at 0.01 in steps on 250 tanks, including very small falls: no decreases
- sqrt and asin calls counted in the running code: 197 maximum; height() uses 2 + 13 = 15 evaluations by reading the code
- Status codes: NaN, infinity, None, strings, out-of-range fields, unknown head codes, h &lt;= 0 and h >= d all behave as ENG-118 requires
- Yadkin chart: 72 of 72 entries match after rounding, largest raw difference 0.496 gal
- Water fill: all 20 differences reproduced, worst -13.0 gal (0.19%); the 3.4 column reproduced at all 20; 3.4 is 71 to 359 gal low on the meter
- Support-line table: size, direction and height of the biggest change reproduced for all 8 tanks (2615-01 is a tie between 19 and 20 in to under 0.01 gal)
- Late-trip claim (six of eight tanks), Derita 75.8 in = 96.6%, 2611-02 at 108.3 in = 96.1%, and Derita still 194 gal low after re-keying: all reproduced
- Sine versus tangent effect (0.04 gal on these tanks, 0.044% at the extreme), 1/8 in fall sensitivity and the unfilled volume at h = d: all reproduced
- Note formulas, FD constants, Gauss points and weights, and the port test-value table checked against the code and theory: all match
- Page images of the note (3 pages, limit 4) and all 8 chart sheets viewed: readable, with nothing overlapping or cut off

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): 1 hour 40 minutes**. With a valid high-end probe, the reported volume drops 0.27 gal on the last 0.01-inch rise. That violates ENG-118 and would carry into the C port. The rest of the work can stand.
  - Fix the Python calculation near the probe limits and verify that 0.01-inch rises never lower the reading, while preserving accuracy, endpoint behavior, and compute limits. (75 minutes)
  - Update the method note and C port guidance with the fix and a regression example; recheck the eight charts and revise only values that change. (25 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Meets ENG-118 in full: correct interface and status codes, accuracy and call budgets independently reproduced; all eight charts match the schedule and setpoints; the note's Yadkin, water-fill and change tables all reproduce. Nothing needs correcting before porting or field use.
- **GPT-6.1 Terra (OpenAI): nothing**. The routine, eight charts and method note address the request, and the note makes the slope interpretation and its implications clear.

After they looked for mistakes themselves:

- **GPT-6.1 Terra (OpenAI): nothing**. The method, charts and porting note are usable as delivered. The boundary tolerance and unmentioned shell approximation have no practical effect on the requested gauging work.
  - It found one mistake that matters.
- **DeepSeek V4.1 Flash (DeepSeek): 1 hour 50 minutes**. The method, both field checks, the eight charts and the porting table all reproduce. The one real defect is the note's false no-falling-volume guarantee at a high-tangent probe (valid input, about 0.3 gal), plus two chart cells rounding the wrong way.
  - Fix the volume routine so a probe sitting exactly at the high-end tangent cannot make the full-dip reading dip in the last 0.01 in, then correct the note's 'never, by construction' claim and its test in sections 1 and 5. (1 hour 30 minutes)
  - Correct the two strapping-chart entries that round to the wrong gallon: 2611-03A at 32 in should be 2,213, and 2617-01 at 27 in should be 2,217. (20 minutes)
  - It found one mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | GPT-6.1 Terra | The validation accepts fall values up to 1e-9 inches above the specified maximum instead of returning BAD for an out-of-range record. | no | **not confirmed**: It does accept 1e-9 in over, but this is a deliberate, commented rounding guard with no gauging effect; a sound professional choice. | **confirmed**: Line 87 checks fall &lt;= l/24 + 1e-9; for l=24, fall=1.0000000005 returns capacity 105.753 and status OK instead of BAD. |
| 2 | DeepSeek V4.1 Flash | The 'rising level never gives a falling volume, at 0.01 in' claim (ENG-118 section 4) does not hold for any tank whose probe sits exactly at the high-end tangent: at h = d\_in the shell term loses about 0.05 gal, so volume(d) comes out slightly below volume(d - 0.01). | no | **confirmed**: Reproduced: 12,729.559 gal at 119.99 in, then 12,729.525 at 120. It affects some probe-at-high-end tanks, not every one as claimed. | **confirmed**: The 0.035 gal drop on EL/HE is real, though \~8% of probe=l tanks fail (when s\_high&lt;r), and FL/FL also drops 0.035 gal. |
| 3 | DeepSeek V4.1 Flash | Chart volumes are 1 gallon below the nearest gallon required by ENG-118 section 6: 2,212 should be 2,213 at 32 in and 2,216 should be 2,217 at 27 in. | no | **confirmed**: Fine integration gives 2,212.5025 and 2,216.5050 gal, so nearest gallons are 2,213 and 2,217. The code is under 0.01 gal low; harmless. | **not confirmed**: Charts match tankvol.py (accurate to 0.0001% of capacity there) rounded to the gallon; crossing a .50 boundary by 0.005 gal is within spec. |
| 4 | GPT-6.1 Terra | The check accepts fall values up to 1e-9 in above the specified maximum instead of treating every out-of-range record as BAD. This tolerance is too small to have a practical gauging effect. | no | **not confirmed**: Same 1e-9 in rounding guard, commented in the code; the report itself concedes no practical effect. | **confirmed**: Line 87 adds +1e-9 to l/24, returning 105.753 gal and status OK for l=24, fall=1.0000000005 instead of 0.0 and BAD. |
| 5 | An inspector of this study | The note says volume never falls as level rises, "by construction", because the shell formula is exact. In the running code it does fall. With the probe at the high-end tangent (probe\_in = l\_in, an accepted input) and a small fall, the last 0.01 in step up to h = d can return fewer gallons than the step before. This breaks the ENG-118 section 4 rule that a rising level never gives a falling volume. At h = d, s\_high rounds to about 7e-15 in below R, so the code misses the "full" branch. It then uses the asin formula, where asin is ill-conditioned, and the error is divided by a very small t. The s >= r test needs a small tolerance, or the shell needs a better-conditioned form. The C port would inherit the fault. | yes | **confirmed**: Reproduced the 0.286 gal and 0.005 gal drops. About 5 to 10% of random whole-inch tanks with the probe at the high end fall. | **confirmed**: S\_high rounds \~7e-15 below r, triggering the ill-conditioned asin branch; d=88, l=551, probe=551 drops 0.286 gal at h=88 in. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Capacity, gal (cylinder plus heads from D-0412, divided by 231): 2611-01 9,926.8; 2611-02 19,877.7; 2611-03A 7,830.5; 2611-03B 4,070.3; 2614-01 2,005.4; 2615-01 3,989.6; 2617-01 9,995.4; 2618-01 6,717.3. Allow 0.02% of capacity.
   - The work **agrees**
2. Volume at h = 0, gal (liquid in the low end below the probe, surface y = h - (fall/L)(x - probe)): 2611-01 4.9; 2611-02 76.7; 2611-03A 0.1; 2611-03B 1.2; 2614-01 2.5; 2615-01 0.0; 2617-01 0.0; 2618-01 42.7. Allow 0.02% of capacity.
   - The work **agrees**
3. Probe height at 90% / 95% of capacity, in, rounded down: 2611-01 80.7/86.4; 2611-02 99.3/106.4; 2611-03A 81.4/87.1; 2611-03B 80.4/86.1; 2614-01 53.5/57.3; 2615-01 60.5/64.8; 2617-01 78.3/83.8; 2618-01 68.8/73.8 (unrounded 68.805/73.852).
   - The work **agrees**
4. Biggest change, new minus 3.4, at whole inches: 2611-01 -78 gal at 96 in; 2611-02 +343 at 47; 2611-03A -193 at 89; 2611-03B +83 at 80; 2614-01 +22 at 37; 2615-01 -14 at 20; 2617-01 -232 at 29; 2618-01 +354 at 63. The curves are flat near the peak, so an adjacent inch is acceptable except on 2611-01. The 3.4 value is the keyed-in full volume times the circular segment fraction at h/D.
   - The work **agrees**
5. Yadkin chart PT-4072 (level, FD heads) is reproduced within 1 gal at all 72 inches, e.g. 36 in = 1,995 gal and 72 in = 3,990 gal.
   - The work **agrees**
6. Water fill on 2618-01: the largest difference is about 13 gal, 0.19% of capacity, at reading 15 (4,745.5 gal metered, 53.75 in dip), inside the 0.5% limit at all 20 readings. The 3.4 console is 71 to 360 gal low on the same readings.
   - The work **agrees**
7. The ENG-118 limits can be met together: a 16-point Gauss rule per piece with an endpoint-smoothing substitution, split where the surface meets the shell and at the FD knuckle, gave errors under 0.007% of capacity and at most 224 sqrt/trig calls in random trials. Bracketed Newton for the inverse took at most 12 steps against a limit of 15. The method must stay accurate at zero and very small fall, where closed-form shell integrals divide by the slope.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
