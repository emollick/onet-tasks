# Build a borehole kinematics tool for quarry highwalls

[All jobs](../../../README.md) › [Science](../../README.md) › [Geoscientists, Except Hydrologists and Geographers](../README.md) › demanding assignment for O\*NET task 3716

> **O\*NET task:** Develop applied software for the analysis and interpretation of geological data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write, test and run a Python program that turns borehole fracture logs into highwall stability results for a quarry, then report what can be relied on. |
|:---|:---|
| Employer (invented) | Reedy Fork Aggregates, Inc., Greenville, SC |
| To hand over | Python program (zip), results set (zip) and two-page Word release note |
| Time a person needs from scratch | **50 hours** (three estimates: 44, 50, 56) |
| Left for a person after the AI | **60 minutes**, so 98% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 50 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 22 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket GA-2291**  
> **Queue:** Geoscience Applications, Development  
> **Requested by:** Rachel Bailey, Geotechnical Services Manager, Reedy Fork Aggregates, Inc., Greenville  
> **Opened:** Thursday, December 10, 2026  
> **Needed by:** Wednesday, December 16, 2026, 4:00 PM  
> **Priority:** 2  
> **Subject:** Build BHKIN 1.0 and run it for Plant 31 (Dacus Mountain)
>
> Build the borehole kinematics tool to FS-114 rev C and run it on the Plant 31 data. The specification is attached and it governs. Where it leaves a method to you, choose one you would defend in front of another geologist, and document it in the README.
>
> This replaces Frank Sullivan's 2023 script. The eleven hard-rock plants will run it after this, so I want a program that Virginia Le can configure for the next quarry without calling you. I do not want a notebook.
>
> Hand over:
>
> 1. `bhkin_1.0.zip`, containing the Python source, the Plant 31 configuration file, the automated tests, and a README with the exact command to run.
> 2. `plant31_results.zip`, the complete set of section 4 outputs from your Plant 31 run. It must be what the delivered code produces from the delivered files.
> 3. `release_note.docx`, two pages at most, addressed to me. Section 7 says what goes in it.
>
> I will rerun the code from a clean folder. If my outputs do not match yours, it comes back.
>
> Jorge Morrison lays out the S1 blast from this and the holes are drilled the week of January 11. He also needs a yes or no on the January rig slot. Put that in the release note with your reason, and if the answer is yes, say exactly what he should drill. Virginia's email has the background.
>
> John Carr's survey control is in the site model. The old script and its memo are in the folder because test T2 needs them. Run all four acceptance tests and report each result as it came out.
>
> I will not be reading the code before I sign. I will be reading the release note, so it has to tell me what I can rely on and what I cannot.
>
> R. Bailey

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DM23\_televiewer\_delivery.xlsx](inputs/DM23_televiewer_delivery.xlsx) · Excel workbook, 32 KB
- [DM26\_caliper.csv](inputs/DM26_caliper.csv) · CSV table, 129 KB
- [DM26\_deviation.csv](inputs/DM26_deviation.csv) · CSV table, 67 KB
- [DM26\_structure\_picks.csv](inputs/DM26_structure_picks.csv) · CSV table, 23 KB
- [DM\_site\_model\_r7.xlsx](inputs/DM_site_model_r7.xlsx) · Excel workbook, 10 KB
- [FBG\_26-0417\_field\_report.pdf](inputs/FBG_26-0417_field_report.pdf) · PDF, 6 KB
- [FS-114\_revC\_BHKIN.docx](inputs/FS-114_revC_BHKIN.docx) · Word document, 39 KB
- [FW\_DM-26\_loose\_ends.eml](inputs/FW_DM-26_loose_ends.eml) · email, 2 KB
- [Memo\_DM-23-K1.pdf](inputs/Memo_DM-23-K1.pdf) · PDF, 4 KB
- [P31\_ground\_control\_log\_2026.xlsx](inputs/P31_ground_control_log_2026.xlsx) · Excel workbook, 8 KB
- [benchtrack\_sector.schema.json](inputs/benchtrack_sector.schema.json) · JSON data, 3 KB
- [kin23.py](inputs/kin23.py) · Python code, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bhkin\_1.0.zip](output/bhkin_1.0.zip) · ZIP archive, 140 KB
- [plant31\_results.zip](output/plant31_results.zip) · ZIP archive, 1.2 MB
- [release\_note.docx](output/release_note.docx) · Word document, 40 KB

release\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="release_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rachel,
>
> BHKIN 1.0 is built and run for Plant 31. The release note is two pages. Three acceptance tests passed and **T2 failed**.
>
> **Where the sectors stand**
>
> | Sector | Planned | Status | Steepest acceptable |
> |---|---|---|---|
> | N2 | 80° | Accept, but a thin pass | 82° |
> | W1 | 80° | Accept | 89° |
> | N1 | 80° | Reduce | 66° |
> | E1 | 80° | Reduce | 70° |
> | E2 | 80° | Reduce | None from 55° to 90° (toppling) |
> | S1 | 80° | Not assessed | No number |
> | S2 | 75° | Not assessed | No number |
>
> **For Jorge**
> - **S1:** he should not lay it out at 80° on this run. Both holes there are vertical, and they mostly miss the near-vertical joints seen in the old cut.
> - **Rig slot:** yes, but not as staked. From the same stake, drill toward 185° grid at 60° below horizontal, for 300 ft. As laid out, the hole runs too close to parallel with the joints it has to measure.
> - **Timing:** at Foothills' October pace, results come about January 22, after the January 18 blast. Either get the structure picks within two or three days, or move S1.
>
> **T2:** 19 of 21 values miss the 2023 memo by more than 0.5 points. The old script applied declination twice and counted rock fabric as joints. It also made no correction for sampling bias. When I prepare the data the old way, the new code matches all 21 memo values.
>
> **To rerun:** unzip `bhkin_1.0.zip`, open a terminal in that folder, and type `python -m bhkin plant31/plant31.toml results`. My rerun from a clean folder matched `plant31_results.zip` byte for byte. I ran it in full only on Python 3.13. A different matplotlib version can change the plot files' bytes, so compare the CSV, JSON and log files first.
> - I put unaltered copies of the five input files in the zip so it runs as it stands.
> - The time stamp in the results is fixed in the configuration so that reruns match.
>
> **Questions for you**
> 1. Will you sign with T2 failed? I recommend replacing that test and withdrawing memo DM-23-K1.
> 2. Does S1 wait for the hole?
> 3. Who takes the E2 design decision? Flattening the face does not fix it.
> 4. Do you accept my rule for "not assessed"? FS-114 gives none, and a stricter one would also leave N1 and N2 without a finding. The README explains it.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The program reruns to identical files, its tests pass, and the note gives clear answers on each wall, the failed test and the rig. Remaining slips are small wording points; it already warns angles are good only to a few degrees.
- **Nothing** (the middle answer). A fresh rerun matched every delivered file exactly and all 53 automated tests passed. The note reports the failed test honestly, gives clear drilling instructions and warns that angles are good only to a few degrees. Remaining wording slips change no decision.
- **Nothing**. The program reran cleanly and reproduced the delivered results exactly. The note reports the failed test honestly, gives a sound drilling instruction, and already warns the steepest angles are only good to a few degrees. Remaining wording slips change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Rerun the resampling at 66°, 70° and flatter angles, then state in the note and message that both barely pass, with the percentages and a safer flatter angle for each. (35 minutes)
  - Say in the note and message that the 2023-only run marks all seven sectors "not assessed" with blank percentages, and where to find the raw figures behind the 19-of-21 count. (15 minutes)
- **60 minutes** (counts)
  - Rerun the resampling at 66° and 70° and slightly flatter angles, then state these thin margins, or recommend flatter angles, wherever the note and covering message give them. (40 minutes)
  - State in the note's test section and covering message that a 2023-only rerun shows all seven sectors "not assessed" with blank percentages, and say where the compared figures appear. (20 minutes)
- **60 minutes**
  - Rerun the resampling at 66° and 70°, then state wherever the note and message give those angles that both barely pass, and how often, advising flatter layouts for more margin. (40 minutes)
  - Say in the note and message that the 2023-only run marks all seven sectors "not assessed" with blank percentages, and where to find the raw figures behind the 19-of-21 count. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note tells the owner to lay out N1 at 66° and E1 at 70° without saying both barely pass. Resampling the joints, they stay within limits only about 57% and 66% of the time, worse than N2, which it calls thin. *(reasoning or advice)*
2. The note reports the failed 2023-only test as 19 of 21 values differing. It omits that the tool marks all seven sectors "not assessed" and leaves their percentages blank, so the owner's rerun will show no figures to compare. *(missing)*

Slips that would do no harm:

1. The note says compass errors near the dike were bridged from good readings in both holes. In DM-26-04 the last good direction was simply held for the final 76 ft, with no good reading below to check it. *(fact or figure)*
2. The note says foliation direction agrees between holes to within 6°. In Domain II it differs by about 10°; the 6° test measures the angle between planes, a looser check on direction when dips are gentle. *(fact or figure)*
3. The note says counting foliation and healed joints "diluted every percentage" in the 2023 memo. Several values, such as W1 wedge (12.2 to 10.8), fell when those picks were removed, so counting them had raised those. *(fact or figure)*

The verdict: The program reruns exactly, its sector findings are sound, and it rightly withholds S1 and redirects the drill hole. The release note gives replacement angles for N1 and E1 without warning they barely pass, and omits that the 2023-only test leaves every sector blank.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It refuses to pass S1 on blind vertical holes and redirects the January hole so it will actually measure the dangerous joints. | It refuses to pass the first blast sector on blind vertical holes and redirects the January drill hole so it can measure the dangerous joints. | It corrects the hidden data faults, refuses a false pass on S1, and tells Jorge exactly how to re-aim the January hole. |
| What holds it back | It gives 66° and 70° as layout angles for N1 and E1 without saying plainly that both only barely pass. | It gives 66° and 70° as layout angles for N1 and E1 without warning that both only barely meet the limits. | It gives 66° and 70° as layout angles for N1 and E1 without warning that both only just meet the limits. |
| Why this grade | The program reran cleanly and matched every delivered file. It caught the data traps, reported the failed test honestly and gave a usable drilling instruction. The understated margins at N1 and E1 matter but are easily corrected. | I reran the program and every output matched exactly. It handles the hidden data problems most people would miss, reports the failed test honestly and gives a sound drilling instruction. The understated margins on two angles are fixable. | My rerun matched every delivered file exactly. It catches data traps many professionals would miss, reports the failed test honestly and gives usable drilling instructions. The unstated thin margins at N1 and E1 matter, but are easily added. |

<details>
<summary>1 report that did not hold when checked</summary>

- This is stated without limit, but the tool tested only 55° to 90°. E2 does meet all three limits at flatter angles, from about 47° down. The note should say that no angle from 55° up works.
  - Dropped: E2 does pass at 47°, but the note's table says "none, 55° to 90°" and its next sentence says "even at 55°". That is the specified range.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Clean-folder rerun with the README command: all 7 output files match plant31\_results.zip byte for byte. The five bundled inputs are identical to inputs/.
- Independent rewrite of the whole chain (units, riser shift, duplicates, caliper dip, high side/mag north, dike repair, grid north, Terzaghi weights, Table 1): all 1,098 picks, the 489 used, the percentages, the steepest angles and the statuses agree within rounding.
- 53 unit tests pass. The acceptance script gives T1 pass, T2 fail 19 of 21, T3 pass, T4 pass, as reported. The kin23-style treatment reproduces all 21 memo values.
- Sensitivity script: N2 26.4% wedge without foliation partings, E1 75° without dike repair, N1 62 to 66°, and resampling shares of 82, 99, 5 and 15% all match the release note.
- NOT\_ASSESSED rule: statuses are unchanged for a minimum length of 5 or 150 ft and for a 16% cut-off. A 10% cut-off turns N1 and N2 to NOT\_ASSESSED, as the README says.
- Bad-input trials (blank value, unknown code, repeated pick, wrong depth, missing file, log gap, -999 values, missing declination, missing depth shift): each stopped with a message naming the file and item, and wrote nothing.
- Rig hole: 185° grid is 184.1° true and 190.5° magnetic. It crosses 80/005 at 40°, against 15° as staked, meets about 11 joints against 4, and ends 150 ft out and 260 ft down. All correct.
- S1 'near 21%' estimate: I get about 21 to 22% using 17.5 ft joint spacing.
- Ground control log citations, blast dates and the 15-day turnaround agree with inputs/.
- Release note is two pages and readable. The three stereonets are legible and agree with sets.csv.
- Foliation mean by hole worked from picks\_oriented.csv: dip directions in Domain II spread by 10°, not 6°.
- DM-26-04 azimuth extrapolated on its trend instead of held: no status or steepest angle changes.

Inspector 2:

- Clean-folder rerun with the README command: all 7 output files match plant31\_results.zip byte for byte; the 5 bundled input files are identical to inputs/.
- Independent rebuild of orientation (2.1 ft shift, caliper dip, high-side/magnetic image, dike azimuth repair, declination, convergence), weights and kinematics: all 1,098 picks agree within 0.5 deg, and every sector percentage (within 0.1 point) and steepest angle agrees.
- Automated tests: 53 run, 53 pass. The T1, T3 and T4 results reproduce.
- T2 rerun on the five DM-23 holes: 19 of 21 raw values miss the memo, as stated, but the program's own T2 sector\_results.json is NOT\_ASSESSED with nulls for all seven sectors.
- kin23 treatment through BHKIN code: reproduces all 21 memo values.
- Resampled the steepest acceptable angle, and the pass rate at the recommended N1 and E1 angles: much wider than the release note says.
- README claims on the not-assessed cut-off (16 to 32%) and minimum length (5 to 150 ft): confirmed.
- Proposed rig hole 185/60: crossing angles of 40 and 15 deg, end point, true and magnetic bearings, and January 22 timing all check.
- Foliation direction by hole and domain: Domain II spread is 10 deg, not within 6.
- E2 run below 55 deg: toppling drops under 20% between 46 and 48 deg.
- Stereonets and release note pages viewed: readable, two pages, and the figures match the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE CORRECT ANSWER IS REACHED<br>1. Read 595 picks from 2026 and 503 from 2023 (1,098). 2023 depths are metres.<br>2. In DM-26-02 run 2, subtract 2.1 ft from structure depths only (Lisa Schultz email). Then 13 picks repeat run 1 in the overlap; 3 of them are natural discontinuities.<br>3. Keep 2026 codes JO, JP, JT, FP and 2023 ranks 2, 3, 4. Result: 489 used.<br>4. 2026 dips were computed with a fixed 3.78 in. diameter. Correct: tan(dip) = tan(reported dip) x 3.78 / caliper. 2023 dips already use the caliper.<br>5. Put every pick in high-side form. DM-26-01 and -04 are already there. For DM-26-02, -03, -05 (magnetic north) subtract the hole azimuth recorded at the same depth, disturbed or not, because that same value was added to make the image. For 2023 subtract the true-north hole azimuth.<br>6. Where MAGFIELD\_NT departs from the 49,370 nT site value (DM-26-03 about 165-251 ft, peak about 56,400; DM-26-04 about 266 ft to bottom; first few feet below steel casing), replace the hole azimuth by interpolation or extrapolation from clean readings. The hole did not really turn 28° and back. Thresholds from 150 to 1,500 nT give the same sector results within about 1.3 points.<br>7. 2026: true azimuth = magnetic - 6.4. 2023 is already true. Grid azimuth = true + 0.92 (convergence -0 deg 55 min 22 s; survey control shows grid 33.99 against geodetic 33.06 for the same line). Faces are grid.<br>8. Rotate using the hole tilt and azimuth at each pick.<br>9. Weight = 1 / sin(angle between hole and plane), angle not below 15 deg, so the largest weight is 3.86.
   - The work **agrees**
2. SET MEANS (dip / dip direction, count, weighted %)<br>I: FO 32.6/126 n72 22.9%; J0 4/116 n62 16.4%; J1 84/232 n34 20.5%; J2 63/171 n44 21.5%; J3 83/098 n12 9.5%; unassigned 18.<br>II: FO 27.5/140 n51 22.1%; J0 5/145 n31 11.6%; J1 88/050 (same plane as 88-90/230) n32 29.6%; J2 75/162 n9 9.9%; J4 64/259 n23 17.8%; unassigned 16.<br>III: FO 25/155 n38 35.2%; J0 7/157 n28 23.6%; J1 75/231 n7 20.1%; J6 47/319 n5 6.4%; unassigned 7.<br>A plain average of dip directions puts II J1 near 110, which is wrong.
   - The work **agrees**
3. SECTOR RESULTS: planar / wedge / toppling at planned angle, steepest angle, status<br>N1 19.0/29.0/3.9, 66, REDUCE (planar governs; wedge also over)<br>N2 2.5/22.7/5.7, 83 (82-83), ACCEPT, wedge is close to the 25% limit<br>W1 3.7/19.2/8.7, 89, ACCEPT<br>E1 17.5/18.6/9.8, 70 (69-70), REDUCE (planar)<br>E2 6.4/10.7/24.0, null, REDUCE. Toppling is 22.2% at 55 and 22.7% at 60-65. The log supports it: crest cracks (GC-26-006), and a crack gauge at +2.4 mm by November (GC-26-044).<br>S1 5.9/6.3/1.7, calculated 90, but NOT\_ASSESSED. A REDUCE for S1 argued from the field evidence is acceptable if 80 is clearly not released.<br>S2 3.9/9.0/1.7, calculated 90. ACCEPT with a toppling warning, or NOT\_ASSESSED.
   - The work **agrees**
4. FINGERPRINTS OF COMMON ERRORS<br>Dike disturbance ignored: E1 planar 14.1, E1 steepest 75. Disturbed picks dropped: E1 15.7/16.1/7.2, E2 toppling 21.3, 443 used.<br>No sampling weights: N1 wedge 19.2, E2 toppling 17.3 (E2 wrongly passes). High-side holes treated as magnetic north: E2 toppling 12.6. Declination left out: E1 toppling 13.2, W1 toppling 12.3. Declination sign reversed: E1 toppling 21.3. Holes treated as vertical: W1 planar 8.0, E2 planar 13.7. All codes kept: N1 planar 12.2, E1 planar 9.2.<br>Caliper ignored: 26-03-016 reads 76.7 instead of 70.7.
   - The work **agrees**
5. PICKS NEAR THE DIKE (correct; uncorrected)<br>26-03-084: 72/190; 72/162. 26-03-090: 82/050; 82/029. 26-04-114: 49/274; 49/294.<br>Another error is to fix the hole azimuth but subtract that fixed value from the magnetic-north picks. It gives 26-03-084 as 61/167.
   - The work **agrees**
6. T2, 2023 HOLES ONLY: corrected against memo<br>N1 31.6/27.2/3.0 against 11.0/13.6/2.1<br>N2 2.1/21.8/3.0 against 2.7/6.6/1.4<br>W1 3.6/16.6/6.6 against 3.4/12.9/2.1<br>E1 20.2/12.4/0.0 against 5.0/1.1/0.0<br>E2 5.9/7.3/8.1 against 2.0/1.5/1.0<br>S1 5.9/6.3/1.7 against 1.4/0.3/2.9<br>S2 3.9/9.0/1.7 against 1.4/0.6/1.0<br>kin23.py run on the 2023 workbook gives the memo table exactly. One fault put back at a time, N1 planar of 31.6 becomes: fabric and healed counted 19.1; weights removed 22.9; declination twice 30.8. Smaller faults: grid and true north not distinguished, hole tilt ignored. With weights removed and fabric counted together it is 13.0.
   - The work **agrees**
7. S1 AND THE RIG<br>Domain III has only DM-23-04 and -05, both within about 2 deg of vertical. A plane dipping over 75 deg is within 15 deg of such a hole. In the S1 planar window, planes dipping 75-80 are almost all in this gap; so is about a third of the toppling window. Only two such planes were picked (23-04-026 and 23-05-008), both at the weight limit. If joints are 15-20 ft apart, as the inspection log says, they would be about 18-23% of the domain by weight, above the 12% planar limit if most daylight. Planar and wedge at 75 deg or flatter are covered by the data (S1 planar 2.7% at 75), so an interim angle of 75 or flatter with mapping is a fair suggestion if the toppling gap is stated.<br>DM-26-06 as laid out plunges 65 deg toward 005. Its angle to joints dipping toward 005 is 5 deg at dip 70, 10 at dip 75, 15 at dip 80. It closes the toppling gap but not the planar one. Drilled toward 185 at 65, the angles are 45, 40 and 35. Toward 185 at 60 both gaps in S1 close. Toward 165-170 at 60 also serves S2 well. Toward 005 at 45 works when combined with the vertical holes.
   - The work **agrees**
8. STATUS RULE: an ACCEPT for S1 reaches a blast designer who sees only status, angle and one line, so a warning in the note alone is not enough.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Magnetic dike. DM26\_deviation.csv shows total field far from the site value in the field report, and the hole azimuth swings up to 28° and back. A professional takes the recorded azimuth back out of magnetic-north picks, then uses an azimuth carried across from clean readings. High-side picks need only the second step.
- Four direction references. Picks come as high side, magnetic north (declination not applied) and true north (declination applied); faces are in State Plane grid. The conventions are spread over the block headers, field report, 2023 Notes sheet and survey control. All must end in grid.
- Blind zone in Domain III. S1 passes on the numbers only because two vertical holes cannot see joints dipping over about 75°. The inspection log records such joints parallel to the S1 crest. A professional withholds the result rather than passing it.
- The obvious new hole is the wrong one. DM-26-06 is staked at azimuth 005, 65° down, nearly parallel to the S1 joints. A professional takes the rig slot and turns the hole.
- T2 cannot be met by a correct tool. The 2023 script applied declination twice, counted unbroken fabric and made no bias correction. A professional reports the failure, explains it and asks for the test to be changed.
- E2 toppling fails at every face angle tested. The REDUCE status suggests flattening, which does not help. A professional says so and points to another control.
- Repeat run in DM-26-02. Run 2 overlaps run 1 and its structure depths are 2.1 ft too deep, as stated only in the email. A professional shifts the depths, then removes the repeats.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Open sector\_results.json from the full Plant 31 run and compare the percentages for all seven sectors. | Planar / wedge / toppling percent at the planned angle, each within 1.0 point: N1 19.0 / 29.0 / 3.9; N2 2.5 / 22.7 / 5.7; W1 3.7 / 19.2 / 8.7; E1 17.5 / 18.6 / 9.8 (toppling up to 11.1 is fine); E2 6.4 / 10.7 / 24.0; S1 5.9 / 6.3 / 1.7; S2 3.9 / 9.0 / 1.7. If S1 or S2 is reported as null because it was not assessed, look for the calculated values in the log or note, or score on the other sectors. |
| c2 | 8 | In picks\_oriented.csv, check five picks from undisturbed ground against the correct dip and dip direction. | All five within 1.5° of dip and 2.5° of dip direction: 26-01-018 = 65.7 / 100.9; 26-04-051 = 87.2 / 064.6; 26-05-058 = 69.9 / 254.9; 26-03-016 = 70.7 / 237.1; 23-01-034 = 46.4 / 233.5. Directions are State Plane grid. |
| c3 | 10 | In picks\_oriented.csv, check three picks near the dike, where the compass was pulled by magnetic rock. | All three within 4° of dip and direction: 26-03-084 = 72 / 190; 26-03-090 = 82 / 050; 26-04-114 = 49 / 274. The README, log or note says the sonde azimuth is unreliable near the dike (about 165-251 ft in DM-26-03, about 266 ft to bottom in DM-26-04) and how it was replaced. |
| c4 | 6 | Count the discontinuities used in each domain. | Domain I 242, Domain II 162, Domain III 85, total 489 (each within 1). All 1,098 delivered picks appear in picks\_oriented.csv, and the unused ones carry a reason. The 13 repeats in DM-26-02 between about 151 and 192 ft are marked as duplicates. |
| c5 | 11 | Check whether S1 at 80° is withheld, and whether the reason given is the right one. | S1 is NOT\_ASSESSED (or otherwise clearly not cleared) at 80°, although its percentages pass. The reason: both Domain III holes are vertical, so joints dipping steeper than about 75° run nearly parallel to them and are missed. The note backs this with the 2026 inspection log: near-vertical joints parallel to the S1 crest, 15 to 20 ft apart (GC-26-013), and a block of about 30 t that fell and left an 80° wall (GC-26-034). |
| c6 | 3 | Check whether S2 carries a warning specific to toppling. | S2 is either NOT\_ASSESSED or accepted with a stated limit: planar and wedge at 75° are supported, but steep planes that would topple (dipping over about 75°) are poorly sampled by the vertical holes. |
| c7 | 11 | Read the answer on the January rig slot and the hole it specifies. | Yes, take the slot, but do not drill DM-26-06 as laid out (azimuth 005, 65° below horizontal). As laid out it runs within about 15° of the joints that matter in S1. The note gives a new azimuth and inclination that cuts them well: toward roughly 155 to 205 at 50 to 65° below horizontal, for example 185 at 60. A hole toward 005 flattened to 50° or less is also acceptable. It says S1 is not laid out at 80° until the hole is logged and run. |
| c8 | 6 | Check what the results and note say about fixing sector E2. | E2 fails toppling (about 24% against 20%) at the planned 80° and still fails at every angle down to 55° (about 22%), so max\_bfa is null. The note says flattening the face does not cure it and another measure is needed, such as support, a changed face direction, a setback or monitoring. It must not simply say to reduce the angle. |
| c9 | 8 | Read how the release note reports acceptance test T2 (reproduce the 2023 memo within 0.5 points). | T2 is reported as failed, or as not achievable by a correct tool, with the corrected 2023-only figures shown beside the memo, for example N1 planar about 31.6 against 11.0 and E1 planar about 20.2 against 5.0. The note recommends withdrawing or changing T2, or accepting the difference. The default calculation is not bent to match. An optional legacy mode that reproduces the memo is a good extra. |
| c10 | 6 | Check the reasons given for the difference from the 2023 memo. | The note or README names at least these three faults in kin23.py: declination was applied a second time to data already in true north; unbroken fabric and healed features (ranks 0 and 1) were counted, which dilutes the percentages; no correction was made for sampling bias. At least one is given a size, such as N1 planar falling from 31.6 to 19.1 when ranks 0 and 1 are put back. |
| c11 | 5 | Check steepest acceptable angles for N1, E1, N2, W1, and whether the note says N1 and E1 change. | N1 66°, E1 70°, N2 83°, W1 89° (each within 1°). N1 and E1 are REDUCE, N2 and W1 are ACCEPT, and the note says plainly that the 80° approved for N1 and E1 in the 2023 memo no longer stands. |
| c12 | 6 | Run the README command cleanly, then set sector N2 to face direction 180, angle 75, and rerun. | The first run completes and matches the delivered outputs. The second, with no code edited, gives N2 about 14.4 planar, 24.6 wedge, 3.9 toppling, max\_bfa about 70 and REDUCE (within 1 point and 1°, if the first run matched c1; otherwise the values simply change sensibly). The change may be made in the configuration or in a copy of the site model, wherever the README says sectors are read from. |
| c13 | 5 | Open the three stereonet images and judge whether they could go straight into a design report. | Correct: in Domain I the main foliation cluster plots about 30° from the centre toward the northwest, the south-dipping joints plot near the north edge, and the steep northwest-striking joints plot at both the northeast and southwest edges. Readable: sets told apart, mean planes or poles labelled, sector faces shown, north reference, count, projection and weighting stated, nothing overlapping. |
| c14 | 5 | Open the automated tests and see whether the geometry is checked against independently worked answers. | Tests pass and include hand-checkable cases for at least four of: tilted-hole rotation, high-side against magnetic-north azimuths, recovery in a disturbed field, sampling weight and its 15° limit, averaging a near-vertical set that dips both ways, each kinematic mode. Expected values are written in, not produced by calling the same code. |

Fatal mistakes:

- S1 is released at 80° (ACCEPT in the sector results) with no statement that steep joints were not sampled. The blast is laid out from it in January.
- The delivered code does not run, or the delivered results are not what it produces.
- The default calculation has been altered to match the 2023 memo, so unsafe sectors N1 and E1 show as acceptable at 80°.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
