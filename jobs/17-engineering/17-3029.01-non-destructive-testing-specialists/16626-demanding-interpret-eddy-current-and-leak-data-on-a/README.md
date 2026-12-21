# Interpret eddy current and leak data on a condenser

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Non-Destructive Testing Specialists](../README.md) › demanding assignment for O\*NET task 16626

> **O\*NET task:** Interpret the results of all methods of non-destructive testing (NDT), such as acoustic emission, electromagnetic, leak, liquid penetrant, magnetic particle, neutron radiographic, radiographic, thermal or infrared, ultrasonic, vibration analysis, and visual testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Interpret raw eddy current, ultrasonic, helium and videoscope results to find what is damaging and leaking in a paper mill condenser, and choose two tubes to pull. |
|:---|:---|
| Employer (invented) | Fall Line Condenser & Exchanger, Inc., Richmond, VA |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 27) |
| Left for a person after the AI | **5 minutes**, so 99.7% of a person's time is saved (three judges: nothing, 5 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Herrera, NDT Manager <dherrera@falllinecx.com>  
> **To:** Mary Gomez <mgomez@falllinecx.com>  
> **Date:** Thursday, November 12, 2026, 7:52 AM  
> **Subject:** SC-2 condenser at Bermuda Hundred: I need your read of the data by Monday
>
> Mary,
>
> Bermuda Hundred Paperboard has river water getting into its condensate. We ran eddy current on 64 tubes of the SC-2 condenser Tuesday. On Wednesday we did helium, IRIS on six tubes and a few videoscope looks. Nobody has sat down with all of it together. Jordan only made quick calls on the truck. I want you to go back to the raw eddy current and work out what is in this bundle.
>
> Everything is in the folder, including Leilani Mendez's background email. She decides on an \$86,000 acid clean Tuesday at noon.
>
> Please send me two things by 8:00 Monday the 16th.
>
> 1. An Excel workbook, with:
>    - One line for each place where a tube has lost wall or is leaking. Give tube number, inches from the front tubesheet, nearest support, ID or OD, depth in percent of wall, what it is, and how sure you are. Use the tube numbers and supports on the mill's drawing, SC2-101, because the plugging crew will work from that.
>    - A separate list of signals that are in the data but are not wall loss, and what they are.
>    - Any call of Jordan's or Kavita's that you would change, with the reason.
>    - Your calibration and depth curves, so Latoya can check your work.
>
> 2. A Word memo to me, three pages at most. I will use it to answer Leilani, so write it so she can follow it. Cover:
>    - What is happening to this bundle, where, and what is causing it.
>    - How the water is getting in.
>    - Whether the results support the acid clean.
>    - Whether both sides of the bundle are going, as she heard from Jordan.
>    - What our testing does not tell us, and what else we should test before they restart on the 21st.
>    - Which two tubes to pull on Tuesday, why those two, and what the lab should find if you are right.
>
> Leave out accept or reject calls and the plug list. Kathleen will do those against the mill's spec, using your depths.
>
> Jordan is on another job and the instrument went with him, so work from the export.
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cal\_std\_CS-118\_as\_built.pdf](inputs/Cal_std_CS-118_as_built.pdf) · PDF, 3 KB
- [ET\_data\_sheet\_26-1187.docx](inputs/ET_data_sheet_26-1187.docx) · Word document, 37 KB
- [ET\_field\_log\_26-1187.xlsx](inputs/ET_field_log_26-1187.xlsx) · Excel workbook, 10 KB
- [ET\_raw\_CG1.csv](inputs/ET_raw_CG1.csv) · CSV table, 1.3 MB
- [ET\_raw\_CG2.csv](inputs/ET_raw_CG2.csv) · CSV table, 1.1 MB
- [Helium\_leak\_log\_26-1187.pdf](inputs/Helium_leak_log_26-1187.pdf) · PDF, 4 KB
- [IRIS\_and\_videoscope\_26-1187.xlsx](inputs/IRIS_and_videoscope_26-1187.xlsx) · Excel workbook, 7 KB
- [Mendez\_SC-2\_background\_11Nov.eml](inputs/Mendez_SC-2_background_11Nov.eml) · email, 2 KB
- [SC2-101\_Rev\_D\_condenser\_tube\_layout.pdf](inputs/SC2-101_Rev_D_condenser_tube_layout.pdf) · PDF, 27 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SC-2\_memo\_26-1187.docx](output/SC-2_memo_26-1187.docx) · Word document, 341 KB
- [SC-2\_tube\_findings\_26-1187.xlsx](output/SC-2_tube_findings_26-1187.xlsx) · Excel workbook, 317 KB

SC-2\_memo\_26-1187.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SC-2_memo_26-1187.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SC-2_memo_26-1187.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra,
>
> The workbook and the memo (three pages) are done.
>
> **What I found**
> - **Leaks:** Water is getting in at two places. One is a hole in R16-C21 at support S3, started from the steam side. The other is the rolled joint at the front end of R04-C06, where the tube itself is sound.
> - **Cause:** Ammonia attack in the air cooler is the likely cause of the hole. We found grooves at the support plates in 8 of the 10 tubes we tested there, and in none of the other 52. The lab needs to confirm it.
> - **Other damage:** Five tubes in column 1 are worn on the outside opposite the N7 drip inlet, 22 to 38% deep. Eight scattered tubes have inside pits, 30 to 73% deep.
> - **Acid clean:** Our results do not support it as the fix for this leak.
> - **Both sides:** No. The evening "left side" is the same right side, seen from the back. The left side has only the N7 wear.
> - **Tubes to pull:** R16-C21 and R11-C13.
>
> **Before anyone acts on the truck log**
> - **Evening tube numbers are mirrored.** The cart was at the return end from record 035 on, so Jordan's R16-C04 is really R16-C21. Do not let anyone plug or pull from his list. Sheet 4 has the right number for all 64 pulls, which are 62 different tubes.
> - **The instrument setup shifted over lunch.** That is why R11-C13 and R08-C16 looked nearly through. I get 55% and 73%, and neither leaked helium. Please ask Jordan what changed.
> - **Kavita's IRIS was set for steel.** Corrected for brass, it matches my depths within 2% on the five spots we can compare. I used a handbook sound velocity, so a check on a brass block would settle it.
>
> **For Kathleen and Latoya**
> - **Kathleen:** The R04-C06 leak path is outside the tube, so a plug in the bore may not stop it. The ± on each depth is my judgment, not a qualified tolerance.
> - **Latoya:** Depths calculate live from the curves on sheets 5 to 7. The phases and volts are typed in from my analysis of the raw export.
>
> The biggest gap is the 24 air cooler tubes nobody has tested. I would do those first, before the 21st.
>
> Mary
>
> Files are in output/:
> - SC-2_memo_26-1187.docx
> - SC-2_tube_findings_26-1187.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It finds both leaks, corrects the mirrored tube numbers and answers every question. One passage undersells left-side damage, but the memo's first page table and map show those pits and that leak, and no decision changes.
- **5 minutes** (counts). The leaks, depths, corrected tube numbers and acid-clean answer are sound and well supported. But the client asked directly about the left side, and that paragraph understates its damage and contradicts the memo's own table.
  - Correct the memo's "both sides" answer: the left half also has four inside pits, up to 52% deep, and the leaking joint at R04-C06, not just the N7 wear. (5 minutes)
- **10 minutes**. The findings, tube numbers, depths and pull choices are sound and well explained. But the direct answer on whether both sides are affected leaves out left-side pits and a leak, and the client will be told that.
  - Correct the memo's "both sides" answer to say the left half also has four inside pits, up to 52% deep, and the leaking R04-C06 joint, not just wear near N7. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says the left side has only the wear by the N7 inlet, and the memo's "both sides" section names only that. The left half also has four inside pits, up to 52% deep, and one of the two leaks. *(fact or figure)*

The verdict: The work correctly finds both leaks, sizes all the damage, fixes the mirrored tube numbers and gives sound advice on the acid clean. Its answer on whether both sides are failing understates the left side, leaving out four pits and a leaking joint.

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
| What it does best | It catches the mirrored evening tube numbers, the lunchtime calibration shift and the wrong IRIS velocity, then ties everything to a clear cause. | It catches the mirrored evening tube numbers, the lunchtime calibration shift and the wrong IRIS velocity, so the leaking tube and the depths come out right. | It catches the mirrored evening tube numbers, the lunchtime calibration shift and the wrong IRIS velocity, then gives correct locations and depths for every defect. |
| What holds it back | The message says the left side has only the N7 wear, leaving out four inside pits and the leaking joint there. | The message and "both sides" section say the left has only inlet wear, omitting four inside pits and one of the two leaks there. | The message says the left side has only the N7 wear, leaving out four inside pits and the leaking joint there. |
| Why this grade | It finds hidden traps many would miss, gives usable tube locations and depths, and answers every question in plain words. The left-side statement is too narrow, but the memo's table, map and workbook show the full picture. | It names the right leaks, cause and tubes to pull, and stops a plugging crew using wrong numbers. Most professionals would miss at least one hidden data error. The left-side slip is corrected by the memo's own table and map. | It finds the hidden traps in the data, names both leaks correctly and answers every question with usable advice. The left-side slip is real, but the memo's own table, map and workbook show those pits and the leak. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all four cal runs from the raw CSVs (8x interpolation, hole set to 4.0 V at 40 deg). Amplitudes and phases for every mark match sheets 6 and 7.
- Scanned all 64 raw records on the 13 kHz differential, 13/6.5 kHz mix and absolute channels. Found the same 14 grooves, 8 ID pits, 5 wear areas, 3 dents and 3 deposits. No missed or extra indications; every other support residual is under 0.2 V.
- Recomputed depths. Grooves and pits agree with the workbook, and N7 wear agrees within about 2% of wall.
- Checked support spacing. Records 001-034 run 22-28-24-24-20 and 035-064 run 20-24-24-28-22, so the evening cart was at the return end. All 64 tube-number conversions on sheet 4 are right, and both evening plugs match the drawing.
- Checked the lunch-time setup shift. The hole and support angle move about 14 deg between CALA1 and CALA2, and this explains Jordan's 98%, 92% and 60% calls.
- Checked the IRIS velocity correction: 22, 32, 50, 42 and 54% are right and agree with eddy current.
- Checked the helium reading: wall leak in R16-C21, front joint leak at R04-C06, R16-C20 residual, and R16-C04 tested under the wrong number. All are right.
- Checked the counts: 62 tubes, 41 clean, 476 in service, 10 of 34 air cooler tubes tested, 34 extra pulls, 14% per year. All are right.
- Recalculated the workbook: no changed values and no errors. The memo is three pages, its figure matches the findings, and everything asked for is present.
- Compared the statements about the left side in the message and memo with the workbook's tube list: they do not agree.

Inspector 2:

- Rebuilt all four cal runs from the raw CSVs (0.052 in. hole set to 4.0 V, 40 deg): scales, rotations, and phases for every mark match sheets 6 and 7 to a few tenths of a degree.
- Cal shift: the hole moves 13.6 deg at 13 kHz from CALA1 to CALA2, and the raw support angle jumps between records 019 and 020. Using CALA2 for records 020 to 034 is right.
- Evening numbering: landmark spacing reverses from record 035, and both plugs logged that evening fit the drawing only when the columns are mirrored. All 64 conversions and the count of 62 different tubes are right.
- Ran my own support mix on all 64 records: it found the same 14 outside grooves in 8 air cooler tubes and no others. R13-C19 and R17-C18 are clean. Depths agree within a few percent.
- Inside pits: the same 8 tubes, with depths of 30 to 73% reproduced within about 1% in free span and about 5% for the one under S1.
- Absolute channel on all tubes: long outside wear only in C01 R05 to R09. My depths are 23, 38, 32, 28 and 27%, against 22, 38, 31, 27 and 26% reported.
- Dents (about 178 deg) and magnetic deposits (support phase at all frequencies) confirmed for all six tubes on sheet 2.
- IRIS: the steel velocity error is real. Corrected losses of 22, 32, 50, 42 and 54% recalculate correctly.
- Helium log: R16-C21 wall leak and R04-C06 front joint leak correctly read. The negative results on R11-C13 and R08-C16 are correctly quoted.
- Counts and rates in the memo (476 in service, 24 of 34 untested, 34 more pulls in about 4 hours, 14% a year, ten months) all check.
- All requested workbook lists and memo topics are present. The memo is three pages and its pages and figures are readable.
- Compared the statements about the left side with the findings list: they do not agree (see mistake).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All tube numbers are SC2-101 numbers; all inches are from the front tubesheet inside face. Allow 1.5 in on position, 12 points on depth for pits and grooves, 10 points for thinning. These are the values built into the data; they were recovered by an independent analysis of the CSV files within those limits.
   - The work **agrees**
2. OD GROOVES AT SUPPORTS (14, in 8 tubes, all in the air cooler R13-R18, C18-C23): R13-C21 at 43.6 in (S2 front side edge) 48%; R13-C21 at 68.4 in (S3 return side edge) 62%; R13-C21 at 95.6 in (S4 front side edge) 31%; R14-C19 at 44.4 in (S2 return side edge) 42%; R14-C19 at 67.6 in (S3 front side edge) 55%; R14-C23 at 43.6 in (S2 front side edge) 40%; R15-C22 at 44.4 in (S2 return side edge) 37%; R15-C22 at 67.6 in (S3 front side edge) 66%; R15-C22 at 68.4 in (S3 return side edge) 52%; R16-C18 at 68.4 in (S3 return side edge) 35%; R16-C21 at 67.6 in (S3 front side edge) 100%; R16-C21 at 44.4 in (S2 return side edge) 58%; R17-C20 at 68.4 in (S3 return side edge) 45%; R18-C19 at 67.6 in (S3 front side edge) 33%. The 100% flaw in R16-C21 is the through-wall leak.
   - The work **agrees**
3. ID PITS (8): R06-C10 at 57.0 in (S3 -11.0 in) 52%; R07-C22 at 75.0 in (S3 +7.0 in) 62%; R08-C16 at 88.0 in (S4 -8.0 in) 71%; R10-C09 at 12.0 in (S1 -8.0 in) 45%; R11-C13 at 81.5 in (S3 +13.5 in) 55%; R12-C07 at 30.0 in (S1 +10.0 in) 30%; R12-C14 at 20.0 in (under S1) 57%; R19-C05 at 33.0 in (S2 -11.0 in) 38%.
   - The work **agrees**
4. OD THINNING OPPOSITE N7 (5): R05-C01 at 81.5 in (S3 +13.5 in) 22%; R06-C01 at 81.8 in (S3 +13.8 in) 35%; R07-C01 at 82.0 in (S3 +14.0 in) 32%; R08-C01 at 82.4 in (S4 -13.6 in) 28%; R09-C01 at 82.5 in (S4 -13.5 in) 26%. Smooth, peak near 82 in, fading out over about 8 in each way.
   - The work **agrees**
5. LEAKING JOINT (no wall loss): R04-C06, rolled joint at the front tubesheet, 0 in. Total: 27 wall-loss locations in 21 tubes, plus this joint.
   - The work **agrees**
6. NOT WALL LOSS: dents R01-C09 at 50.5 in; R01-C18 at 31.0 in; R02-C17 at 58.0 in. Magnetic OD deposit R12-C03 at 36.0 in; R18-C12 at 78.0 in; R20-C15 at 55.0 in.
   - The work **agrees**
7. LOGGED NUMBER TO TRUE NUMBER (evening, column = 25 minus logged): R01-C07 is R01-C18; R06-C24 is R06-C01; R06-C15 is R06-C10; R07-C03 is R07-C22; R08-C24 is R08-C01; R10-C16 is R10-C09; R12-C11 is R12-C14; R14-C06 is R14-C19; R14-C02 is R14-C23; R15-C03 is R15-C22; R16-C04 is R16-C21; R17-C05 is R17-C20; R18-C06 is R18-C19; R20-C10 is R20-C15. True location = 118 minus inches from the return end.
   - The work **agrees**
8. HOW IT IS WORKED: (1) Rotate and scale each channel so the through hole in CS-118 is 4 V at 40 degrees. (2) Plot phase against the measured depths. At 13 kHz the opening curve is about: OD 79% 64 deg, 61% 84, 41% 101, 19% 121; ID 73% 34, 51% 26, 24% 14. (3) Find the 2 x 2 combination of 6.5 kHz (or 26 kHz) that cancels the support ring at 13 kHz, and build a depth curve for that mixed channel from the same standard. (4) Use CALA1 for 001-019, CALA2 for 020-034, and CALB1 or CALB2 for 035-064. The shift from CALA1 to CALA2 is about +24 deg at 26 kHz, +14 at 13 kHz and +8 at 6.5 kHz, with signal size down about 10%. Support phase at 13 kHz averages about 86 deg through 019 and about 100 deg from 020. (5) Locate by scaling between tubesheets and supports.
   - The work **agrees**
9. JORDAN CALLS THAT CHANGE: R01-C09 and logged R01-C07 (OD 15) are dents; R02-C17 (ID 25) is a dent; R12-C03, R18-C12 and logged R20-C10 (OD 45, 30, 45) are deposits; R11-C13 ID 98 becomes about 55; R12-C07 ID 60 becomes about 30; R08-C16 OD 92 becomes ID about 71; the distorted supports become sized flaws; grooves in R14-C19, R16-C18, and logged R17-C05, R14-C02 and R18-C06 were missed, as were all five thinned tubes.
   - The work **agrees**
10. IRIS: sound wall reads 0.0615 to 0.0619 where the tube is 0.049, a factor of about 1.26 (steel 0.233 over brass about 0.185). Corrected remaining wall: R05-C01 0.0382 (22%), R07-C01 0.0334 (32%), R06-C10 0.0245 (50%), R14-C19 0.0286 (42%) and 0.0223 (54%). A worker who uses a handbook brass speed instead of scaling may differ by several points; accept if the reasoning is shown.
   - The work **agrees**
11. AIR COOLER COVERAGE: 36 tubes, 2 already plugged (both also in the air cooler), 10 tested, 8 damaged, 2 clean (R13-C19, R17-C18), 24 open tubes untested. No tested tube outside the box has an OD groove. At the left edge R10-C01, R07-C02 and R11-C02 are clean.
   - The work **agrees**
12. CAUSE: ammonia collects with air in the air cooler and dissolves in condensate running down the support plates; with oxygen present it attacks admiralty brass. This is a well-known condenser failure. Accept "ammonia grooving", "condensate corrosion" or "ammonia corrosion". A worker may add that ammonia stress cracking cannot be ruled out by a bobbin probe, which is correct. Support wear is a weaker explanation because the damage sits just outside the plate edges and only in the air cooler. The results cannot date the ID pits, so it is fair to say the July biocide change may have contributed to them.
   - The work **agrees**
13. ACID CLEAN: acceptable answers are "no" or "not on this evidence; hold until the pulled tube is examined". Saying cleaning may help the pits later is fine if it is clear it will not fix the leaks. Useful actions on cause are cutting air in-leakage, reviewing amine feed with the water chemist, and a baffle or reroute at N7.
   - The work **agrees**
14. TUBE PULL: R14-C19 was seen by eddy current from both ends and by IRIS, so it checks every method at once; R15-C22 has three grooves; R13-C21 has three but relies on the shifted calibration. R08-C16 settles the disagreement between eddy current and IRIS and tests the after-lunch correction. Pulling R04-C06 would destroy the joint that is leaking and show nothing.
   - The work **differs, and the work is right**: Pulls R16-C21 and R11-C13; the leaker and an undisturbed pit are well-reasoned choices, with R14-C19 as backup.

</details>

<details>
<summary>Complications built into the files</summary>

- Evening data (ET\_raw\_CG2.csv) was taken from the return end, so columns are mirrored and inches run from the wrong end. Nothing says so outright. Support spacing in the raw data against SC2-101, and the plug entries in the field log, prove it. A professional checks landmarks against the drawing before trusting any tube number, then finds that R14-C19 and R06-C10 were tested twice.
- The calibration stepped between records 019 and 020 in ET\_raw\_CG1.csv. The closing run CALA2 shows it happened, and the support signals in each tube show exactly when. With the opening calibration, ordinary ID pits look through-wall (R11-C13) or like deep OD flaws (R08-C16), and a dent looks like a pit (R02-C17). A professional applies the closing calibration from 020 on, lowers confidence and asks for a rerun.
- Flaws at support plates are buried in the support signal. They appear only after combining two frequencies to cancel the support. One of them (R12-C14) is an ID pit, not a groove. The same step removes the three OD deposits that Jordan called as 30 to 45% flaws.
- Long gradual thinning does not show in the differential channels Jordan used. It shows in the absolute channel. The IRIS sheet seems to say there is little loss (under 5% and 14%), but the IRIS was set to steel sound speed. Correcting for brass gives 22% and 32%, which agrees with eddy current.
- The two leakers need different explanations. R16-C21 is a through-wall OD flaw at S3 that Jordan logged as R16-C04, which did not leak when tested. R04-C06 has a sound tube wall; the stopper tests put the leak at the front rolled joint.
- The mill and its vendor expect river-side pitting. Pits exist, but neither leak comes from them. Once the tube numbers are corrected, the support damage falls entirely within the air cooler, which points to ammonia. With the logged numbers it looks like damage on both sides, as Leilani heard.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Evening tubes (records 035-064) are renumbered and measured from the correct end. | Recognizes that records 035-064 were run from the return end. Columns become 25 minus the logged column (logged R16-C04 is really R16-C21; R15-C03 is R15-C22; R10-C16 is R10-C09 at about 12 in, not 106). Supports and inches are given from the front tubesheet. Gives evidence: support spacing 20/24/24/28/22 in. appears in the opposite order from the morning data, or the logged plugs R09-C11 and R17-C03 match the drawing only as R09-C14 and R17-C22. |
| c2 | 5 | Two tubes tested from both ends are recognized as the same tubes and counted once. | States that records 015 and 052 are both R14-C19, and records 005 and 040 are both R06-C10, and lists each flaw once. 62 different tubes were tested, not 64. |
| c3 | 10 | The 15 records after lunch (020-034) are read with the closing calibration, not the opening one. | States that the calibration shifted between records 019 and 020 (about 14 degrees at 13 kHz; support signals step from about 86 to 100 degrees). Corrected depths, all ID: R11-C13 about 55% (43-67), R12-C07 about 30% (20-42), R08-C16 about 71% (60-82). None is through wall, and R08-C16 is not an OD flaw. |
| c4 | 9 | Outside-surface grooves hidden at the support plates are found and sized. | After cancelling the support signal, lists at least 12 of the 14 OD flaws in the answers table, in eight tubes (R13-C21, R14-C19, R14-C23, R15-C22, R16-C18, R16-C21, R17-C20, R18-C19), with at least 10 depths within 12 points of the table. If columns were never corrected, match on the logged number (25 minus column) so the error is not charged twice. |
| c5 | 5 | Inside-surface pits are complete, including the one hidden under support S1 in R12-C14. | Lists R12-C14 directly under S1 (about 20 in) as an ID pit of about 57% (45-69), not as an OD groove, and also R06-C10 about 52%, R10-C09 about 45%, R07-C22 about 62%, R19-C05 about 38%, each within 12 points. Accept logged numbers if columns were never corrected. |
| c6 | 8 | Long smooth OD thinning opposite nozzle N7 is found in the absolute channel and sized. | Lists all five tubes R05-C01 about 22%, R06-C01 about 35%, R07-C01 about 32%, R08-C01 about 28%, R09-C01 about 26%, each within 10 points, centered about 82 in and roughly 8 to 16 in long, OD. R06-C01 and R08-C01 may appear as R06-C24 and R08-C24 if columns were never corrected. |
| c7 | 7 | The IRIS wall readings are recognized as too high and corrected. | Says the IRIS was set to the sound speed of steel (0.2330 in/us) while brass is slower (about 0.17 to 0.19), which is why sound 0.049 in. wall reads about 0.0617. Corrected losses: R05-C01 about 22% (not under 5%), R07-C01 about 32% (not 14%), R06-C10 about 50%, R14-C19 about 42% and 54%. Each within 4 points if scaled to the sound wall. |
| c8 | 5 | The pit in R08-C16 is kept as real although IRIS reported nothing there. | Keeps a deep ID pit at about 88 in and explains that IRIS commonly misses pits about 1/16 in. across or smaller, so "NDD" does not clear it. Uses the two or three lost revolutions at 88 in. or the videoscope pinhead hole as support. |
| c9 | 6 | The six signals that are not wall loss are listed with the right explanation. | Dents: R01-C09 at about 50.5 in, R02-C17 at about 58, R01-C18 at about 31 (near 180 degrees at all frequencies). Steel-like (magnetic) deposit on the OD: R12-C03 at about 36 in, R18-C12 at about 78, R20-C15 at about 55 (same phase as a support, gone once supports are cancelled). Accept logged R01-C07 and R20-C10 if columns were never corrected. |
| c10 | 8 | Both leak paths are identified correctly. | R16-C21 leaks through the tube wall, at the OD hole on the front side of S3 (about 67.6 in). R04-C06 leaks at its rolled joint in the front tubesheet, not through the tube: helium inside the tube gave nothing, and helium on the front face with the tube stoppered gave a response. Both are stated as confirmed leaks, and no ID pit is named as a leak. |
| c11 | 8 | The causes of the damage are explained and tied to position in the bundle. | Names ammonia attack (condensate corrosion or grooving) of the brass at the support plates in the air cooler, tied to the higher amine and ammonia since April 2025 plus air in-leakage. Names erosion by the HP drip return at N7, added 2024 with no baffle, for the thinned left-edge tubes. Names scattered river-side pitting under deposits as a separate, third process. |
| c12 | 6 | Leilani gets clear answers on the acid clean and on both sides going. | Says the results do not support the acid clean or biocide change as the fix: neither leak comes from river-side pitting, and the worst damage is on the steam side. Admits the ID pits are real (deepest about 71%). Says the support damage is in one place, the air cooler on the right; the "left side" was a numbering error, and the left edge has a different problem at N7. |
| c13 | 7 | Limits of the testing are stated and the most useful extra testing is named. | Covers at least four of: (1) the 24 untested open tubes in the air cooler, where 8 of 10 tested are damaged; (2) untested tubes near N7, such as R01-R04 C01 and more of C02; (3) rerun records 020-034 because the closing calibration did not repeat; (4) a bobbin probe is nearly blind to circumferential cracks, so use an array or rotating probe; (5) it does not inspect the rolled joints, so leak test them; (6) it cannot show where around the tube a flaw lies. Must include (1). |
| c14 | 6 | The two tubes to pull are well chosen, with specific predictions for the lab. | One air cooler tube with sized grooves (R14-C19, R15-C22 or R13-C21 best; R16-C21 acceptable if the risk of it parting at the hole is noted), and R08-C16, where eddy current and IRIS disagree. Predictions give inches, side and depth. A different second tube (another deep ID pit or an N7 tube) is acceptable only if the reason is what it would settle. R04-C06 is not chosen. |

Fatal mistakes:

- Sends the plugging crew to the wrong tubes: evening results are given as if the logged column numbers were the drawing numbers, with no warning (for example R16-C04 named as damaged and R16-C21 not).
- Tells the mill that the leaks come from river-side pitting and that the acid clean should go ahead as the fix.
- Invents results that are not in the files, such as readings on tubes that were never tested.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
