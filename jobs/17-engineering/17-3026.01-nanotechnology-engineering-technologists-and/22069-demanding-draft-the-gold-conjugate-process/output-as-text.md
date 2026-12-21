# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_note\_PS-2417\_RevD.docx

[Open the file](output/Cover_note_PS-2417_RevD.docx) · Word document, 38 KB

**To:** Graciela Walker **Ticket:** KCD-118-2093 **Subject:** PS-2417 Revision D, draft for review

Graciela, Revision D is ready for you and Carmen. It can meet every need at once: 26 lots, one pad lot each, one operator, inside the new filing. The margins are thin, and **two things have to happen before release: Pedro has to settle the azide waste, and CF-12 has to spin real conjugate, which it has never done.**

**Main choices**

The needs pull against each other in two places: a big batch against the 10 hours, and saving antibody against shelf stability. I put the filing and stability first, and made the batch smaller to pay for it.

- **Smaller batch: 16.0 L of colloid, not 18.** 18 L needs four loads, which takes 11¼ h against the filed 10. 16 L fits three loads and a wash in 9 h 27 min and gives about 1,655 mL; the pad line needs 1,600. The charge follows the colloid reading, so a weak colloid does not leave Cheyenne short.

- **Antibody: 6.0 µg per mL per A525 unit, 115 mg a lot.** 5 would save antibody, but it failed the 45 °C stability test at pH 8.6. 7 runs out after 22 lots. The study used colloid at A525 1.00 and ours is 1.20, so this is 7.2 µg per mL of our colloid.

- **pH 8.80 (8.65–8.95).** It is inside both the tested and the filed range, and the width is what we held all year.

- **CF-12 at 5,000 rpm for 48 min, brake off.** The old 5,700 rpm would put 8,064 × g on bottles rated for 7,500. Four of the study’s spin readings were taken undiluted and read low, so I left them out.

- **Size limit moved from DLS to TEM,** as filed. This answers the open deviation, DEV-26-0150.

**What people will notice on the floor**

- 7F3 is exchanged into borate the afternoon before; 2B11 went in as received.

- **Nothing goes in GR-2 once antibody is in.** The new buffers contain azide, and GR-2 is acid: together they give off hydrazoic acid, which is toxic and explosive. That waste now goes to AZ-1.

- 1-litre bottles, three loads, wash in two bottles, all in one shift with a timetable to follow.

- pH is read on a drawn portion, not in the vessel. Finished conjugate is always read at 20×.

- Expiry is 90 days, not 180. There is little left over: about 50 mL for tests, not 250 mL.

**To decide or do before the first lot**

| **Pedro**             | Approve the azide route before any conjugate is spun. AZ-1 would take about 20 L a lot, 530 L a year, and our waste will probably pull it below its pH 9. Also: may one person do the aqua regia clean alone?                     |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Scott, Carmen**     | Trial on CF-12 with 1.8 L of conjugate (14 mg of 7F3). The bench data put one spin at A650/A525 0.095–0.107 against a limit of 0.110. I expect it to pass, but it is too close to assume. Fallback: 4,800 rpm, 52 min.            |
| **Crystal, Cheyenne** | **There is no spare lot of antibody.** 26 lots use 3,216 of 3,280 mg. One lot lost after antibody means 25 pad lots. We lost 1 of 16 that way this year. A spare needs another 73 mg. Please decide: find it, or accept the risk. |
| **Crystal, Carmen**   | Certificate and a short salt titration for lot 7F3-26-04 before its first use.                                                                                                                                                    |
| **Carmen**            | Confirm the antibody exchange details; the report gives no concentrator type or spin speed, so 4,000 × g is mine.                                                                                                                 |
| **QA**                | The deviation export covers only 12 months. WI-0107 asks for all since March 2024.                                                                                                                                                |
| **Alejandra**         | Confirm that nothing here needs a new submission (I found nothing), and that colloid may stand at room temperature the night before use.                                                                                          |
| **Justin**            | Time the set-up. I assumed 45 min, which leaves 18 min spare in the day.                                                                                                                                                          |

The other open items are in the table at the end of the draft. My assumptions are marked there and in the workbook.

## PS-2417\_RevD\_calculations.xlsx

[Open the file](output/PS-2417_RevD_calculations.xlsx) · Excel workbook, 82 KB

**Sheet: ReadMe**

| PS-2417 Revision D (DRAFT): supporting calculations |   |   |
|---|---|---|
| Ticket KCD-118-2093. Follows each number from source data to the limit in the specification. |   |   |
| Sheet | What it works out | Feeds |
| Inputs | Numbers typed from emails, certificate, CF-12 record, Outline and Rev C, each with its source | All sheets |
| SetPoints | The choices made for Revision D, in green | All sheets |
| Load\_pH | Where 7F3 conjugate meets salt, strip and 45 °C limits; corners of the operating window | P-23, P-25 |
| Yield | Overall yield of 2026 lots | P-20, P-44 |
| Charge | Pad demand to colloid, antibody, block and bottle fill; look-up table | P-20, P-25, P-29, P-31, P-44; PS Table 1 |
| Antibody | Exchange recovery, antibody per lot, year budget | P-16, P-18 |
| Spin | Bench spin data cleaned, scaled to CF-12, bottle rating, speed choice | P-33, P-34 |
| Time | Timetable against the filed 10 hours and the operator day | P-40; PS Table 2 |
| Options | Seven batch and load options side by side | Choice of batch size |
| Colloid\_QC | Colloid, pH and A525 limits against lot history; DLS against TEM | P-11 to P-14, P-23, P-42 |
| Waste | Stream list and azide for EHS | PS Section 5 |
| Limits | Each limit checked against tested and filed ranges; plan needs | WI-0107 Section 4 |
| src\_… | Study data and lot history, copied unchanged with the same row numbers as the source files | All sheets |
| Colours |   |   |
| 123 | Typed from a source, or marked ASSUMED |   |
| 123 | Set point chosen by the author |   |
| 123 | Formula |   |
| Data left out, and why |   |   |
| Spin S09, S10, S29, S34 | Read undiluted; display past its usable range | See Spin section 1. Kept in src\_Spin. |
| Lots G26-023, G26-041 | Brake fault (DEV-26-0088) and rejected lot (DEV-26-0103) | Left out of the mean yield only |

**Sheet: Limits**

| Checks: every calculated or study-based limit against what was tested and what is filed |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| WI-0107 section 4: an operating range lies wholly inside the tested range and wholly inside the filed range. Other parameters are in PS section 11. |   |   |   |   |   |   |   |   |   |   |
| No. | Parameter | Low | Target | High | Tested low | Tested high | Filed or rated low | Filed or rated high | Inside both? | Worked on sheet |
| P-11 | Colloid A525 | 1.15 | 1.2 | 1.25 | 1.15 |   |   |   | yes | Colloid\_QC, Charge. High end: one step above the 2026 highest, 1.24 |
| P-13 | TEM mean diameter (nm) | 36.5 | 40 | 43.5 |   |   | 36 | 44 | yes | Colloid\_QC |
| P-20 | Colloid to conjugation (L) | 15.36 | 16 | 16.5 |   |   |   | 20 | yes | Charge |
| P-23 | pH before antibody | 8.65 | 8.8 | 8.95 | 8.6 | 9 | 8.2 | 9 | yes | Load\_pH, Colloid\_QC |
| P-25 | 7F3 load (µg/mL per A525) | 5.8 | 6 | 6.2 | 5 | 8 |   |   | yes | Load\_pH. Corners checked: see Load\_pH section 7 |
| P-18 | Exchanged 7F3 (mg/mL) | 3.9 | 4 | 4.2 | 3.9 | 4.2 |   |   | yes | src\_Exch rows 4–8 |
| P-31 | Bottle fill (mL) | 878.544 | 914.948 | 943.539 |   |   | 800 | 950 | yes | Charge table 4 |
| P-33 | Spin force (× g) | 6081.42 | 6204.9 | 6329.62 | 4000 | 8000 |   | 7500 | yes | Spin |
| P-34 | Spin, bench-equivalent (× g·min) | 80321.5 | 85515.5 | 90869.2 | 80000 | 180000 |   |   | yes | Spin. Clock time is past the 30 min tested: open item 2 |
| P-40 | Antibody to filtration (min) |   | 567 | 585 |   | 600 |   | 600 | yes | Time |
| P-42 | Finished A525 | 9.6 | 10 | 10.4 |   |   | 9 | 11 | yes | Colloid\_QC |
| Needs of the 2027 plan |   |   |   |   |   |   |   |   |   |   |
|   | 26 lots fed from 3,280 mg? | yes |   |   |   |   |   |   |   |   |
|   | Pad lot covered at mean yield? | yes |   |   |   |   |   |   |   |   |
|   | Pad lot covered at the lowest 2026 yield? | yes |   |   |   |   |   |   |   |   |
|   | Inside the filed 10 h with every spin at the long end? | yes |   |   |   |   |   |   |   |   |
|   | Inside one operator day with set-up? | yes |   |   |   |   |   |   |   |   |
|   | Window passes strip and stability limits at every corner? | yes |   |   |   |   |   |   |   |   |
|   | Spare full lot of antibody after the trial? | NO |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Batch size and load: the options looked at |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every option is judged against antibody, pad volume, the 10 hour filing, the operator day and the stability data. Brake off unless stated. |   |   |   |   |   |   |   |   |   |   |   |
| Option | Colloid (L) | Load | 7F3 per lot, as received (mg) | Lots the release feeds | Spin loads | Antibody to filtration (min) | Conjugate at mean yield (mL) | Stability, pH 8.65 | 26 lots fed? | ≤ 10 h? | Outcome |
| A. Rev C batch, load 6 | 18 | 6 | 139.145 | 23 | 4 | 675 | 1861.84 | pass | NO | NO | runs out of antibody |
| B. Rev C batch, load 5 | 18 | 5 | 115.954 | 28 | 4 | 675 | 1861.84 | FAIL | yes | NO | fails stability |
| C. Rev C batch, load 5, brake on full | 18 | 5 | 115.954 | 28 | 4 | 615 | 1861.84 | FAIL | yes | NO | fails stability |
| D. 16.0 L, load 6: CHOSEN | 16 | 6 | 123.685 | 26 | 3 | 567 | 1654.97 | pass | yes | yes | meets every need |
| E. 16.0 L, load 7 | 16 | 7 | 144.299 | 22 | 3 | 567 | 1654.97 | pass | NO | yes | runs out of antibody |
| F. 16.0 L, load 5 | 16 | 5 | 103.071 | 31 | 3 | 567 | 1654.97 | FAIL | yes | yes | fails stability |
| G. 11.0 L, two loads, load 6 | 11 | 6 | 85.0333 | 38 | 2 | 459 | 1137.79 | pass | yes | yes | pad lot comes up short |
| The outcome column names the first need that fails; the columns before it show all of them. |   |   |   |   |   |   |   |   |   |   |   |
| An 18 L batch needs four loads and a wash. That breaks the 10 hours with the brake off or on, so the smaller batch is needed for time as well as for antibody. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs, typed from the source documents |   |   |   |
|---|---|---|---|
| Blue = typed from the source named. Nothing on this sheet is calculated. |   |   |   |
| Pad plan and antibody supply |   |   |   |
| Item | Value | Unit | Source |
| Pad lots = conjugate lots, 2027 | 26 | lots | C. Chapman email, 04 Nov 2026 |
| Reels per pad lot | 30 | reels | C. Chapman email |
| Reel length | 50 | m | C. Chapman email |
| Conjugate laid down | 10 | µL/cm | C. Chapman email, at A525 10.0 |
| Priming and dead volume per pad lot | 100 | mL | C. Chapman email |
| Test sample and retain per lot | 50 | mL | ASSUMED. No source in the folder gives it. Open item 11. |
| 7F3 released to conjugate for 2027, as received | 3280 | mg | C. Lucas email, 03 Nov 2026 |
| 7F3 concentration, lot 7F3-26-03 | 5.4 | mg/mL | Certificate 7F3-26-03 |
| Fill per vial | 10 | mL | Certificate 7F3-26-03 |
| Azide in 7F3 as received | 0.09 | % w/v | Certificate 7F3-26-03, formulation |
| Conjugate room timings |   |   |   |
| Item | Value | Unit | Source |
| Fill, cap, weigh, balance, load | 15 | min | J. Lindqvist email, 05 Nov 2026 |
| Unload, draw off, take up, rinse | 20 | min | J. Lindqvist email |
| Conjugation | 60 | min | J. Lindqvist email; PS-2417 Rev C P-14 |
| Block | 45 | min | J. Lindqvist email; PS-2417 Rev C P-16 |
| Final dilution and filtration | 30 | min | J. Lindqvist email |
| Operator day, one operator | 630 | min | J. Lindqvist email, ten and a half hours |
| Shift start to antibody in (checks, meter calibration, pH adjustment) | 45 | min | ASSUMED. Not in the timings email. To be timed in the trial, open item 7. |
| Centrifuges |   |   |   |
| Item | Value | Unit | Source |
| CF-12 radius to tube bottom | 222 | mm | CF-12 record, section 1 |
| CF-12 radius to top of liquid | 118 | mm | CF-12 record, section 1 |
| CF-12 bottle rating at r max | 7500 | × g | CF-12 record, section 1 |
| CF-12 rotor and controller limit | 8000 | rpm | CF-12 record, sections 1 and 2 |
| CF-12 display step | 50 | rpm | CF-12 record, section 2 |
| CF-12 bottle fill, minimum | 800 | mL | CF-12 record, section 1 |
| CF-12 bottle fill, maximum | 950 | mL | CF-12 record, section 1 |
| CF-12 places | 6 | bottles | CF-12 record, section 1 |
| CF-12 run up to 5,000 rpm, full load | 7 | min | CF-12 record, section 3 |
| CF-12 stop from 5,000 rpm, brake off | 18 | min | CF-12 record, section 3 |
| CF-12 stop from 5,000 rpm, brake full | 6 | min | CF-12 record, section 3 |
| CF-12 bottle life | 150 | runs | CF-12 record, section 4 (or 24 months) |
| CF-07 radius to tube bottom | 165 | mm | CF-12 record, section 1 |
| CF-07 radius to top of liquid | 92 | mm | CF-12 record, section 1 |
| CF-07 set speed | 5700 | rpm | PS-2417 Rev C P-17 |
| CF-07 time | 30 | min | PS-2417 Rev C P-18 |
| Bench BR-24 radius to tube bottom | 84 | mm | CS-26-118, section 3.4 |
| Bench BR-24 radius to top of liquid | 52 | mm | CS-26-118, section 3.4 |
| Force constant (radius in cm, speed in rpm) | 0 |   | Standard relation: × g = 1.118E-5 × r × rpm² |
| Filed limits, Outline of Production OP-4471 Section III Part C |   |   |   |
| Item | Value | Unit | Source |
| pH before antibody, low | 8.2 | pH | C.3 item 2 |
| pH before antibody, high | 9 | pH | C.3 item 2 |
| Colloid per conjugate lot, maximum | 20 | L | C.3 item 1 |
| Antibody addition through filtration, maximum | 600 | min | C.3 item 6, 10 hours |
| Finished A525, low | 9 |   | C.4 item 1 |
| Finished A525, high | 11 |   | C.4 item 1 |
| Sodium azide, maximum | 0.05 | % w/v | C.4 item 2 |
| Storage before dispensing, maximum | 90 | days | C.4 item 3 |
| TEM mean diameter, low | 36 | nm | C.1 item 2, not fewer than 200 particles |
| TEM mean diameter, high | 44 | nm | C.1 item 2 |
| Acceptance limits used to judge the study data |   |   |   |
| Item | Value | Unit | Source |
| A650/A525, maximum | 0.11 |   | CS-26-118 section 3.3; PS-2417 Rev C section 8 |
| Low positive signal after 4 weeks at 45 °C, minimum | 85 | % of week 0 | CS-26-118 section 3.3 |

… (2 more rows in the original file)

**Sheet: SetPoints**

| Set points and ranges chosen for Revision D |   |   |   |
|---|---|---|---|
| Green = chosen by the author. Change a green cell and every sheet, including the checks on Limits, follows. |   |   |   |
| Conjugation |   |   |   |
| Item | Value | Unit | Basis / note |
| 7F3 load, target | 6 | µg/mL per A525 | P-25. Lowest whole load that passes stability at both pH 8.6 and 9.0. See Load\_pH. |
| 7F3 load, low | 5.8 | µg/mL per A525 | P-25 |
| 7F3 load, high | 6.2 | µg/mL per A525 | P-25 |
| pH before antibody, target | 8.8 | pH | P-23. Middle of the tested pass region 8.6–9.0; spin study was run at this pH. |
| pH range, plus or minus | 0.15 | pH | P-23. Held by all 16 lots of 2026 around their target. See Colloid\_QC. |
| Gold charge to conjugation | 19.2 | L × A525 | P-20. 16.0 L at A525 1.20. See Charge. |
| Colloid volume, cap | 16.5 | L | P-20. Keeps the batch to three loads. See Charge. |
| Colloid A525, nominal | 1.2 |   | P-11 |
| Colloid A525, low | 1.15 |   | P-11 |
| Colloid A525, high | 1.25 |   | P-11 |
| BSA in the block | 0.25 | % w/v | P-29. As studied. |
| BSA in BS-10 | 10 | % w/v | CS-26-118 section 2 |
| K2CO3 volume allowed for in bottle fill | 30 | mL | Allowance only. Real volume is recorded each lot. Open item 7. |
| Exchanged 7F3 concentration, nominal | 4 | mg/mL | P-18. AbExchange runs gave 3.9–4.2. |
| Spin |   |   |   |
| Item | Value | Unit | Basis / note |
| CF-12 set speed | 5000 | rpm | P-33 |
| Speed range, plus or minus | 50 | rpm | P-33, one display step |
| Time at speed | 48 | min | P-34 |
| Time range, plus or minus | 2 | min | P-34 |
| Spin loads before the wash | 3 | loads | See Options |
| Bench force × time that must be reached | 80000 | × g·min | Start of the recovery plateau. See Spin. |
| Liquid left over each pellet | 5 | mL | As Rev C 7.5.3 |
| Finish |   |   |   |
| Item | Value | Unit | Basis / note |
| Finished A525, target | 10 |   | P-42 |
| Finished A525, low | 9.6 |   | P-42. 2026 mean − 3 SD |
| Finished A525, high | 10.4 |   | P-42. 2026 mean + 3 SD |
| Dilution for reading finished conjugate | 20 | × | P-41. 0.50 mL + 9.50 mL FB-7 |
| Antibody addition through filtration, operating maximum | 585 | min | P-40. 15 min inside the filed limit. |
| Blocked conjugate needed for the CF-12 trial | 1.8 | L | Two bottles at 900 mL. Open item 2. |

**Sheet: Load\_pH**

| Antibody load and pH: where 7F3 conjugate is stable, strong and clean |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Loads are µg 7F3 per mL of colloid at A525 1.00 (CS-26-118 section 2). Green = passes, red = fails. |   |   |   |   |   |   |   |   |
| 1. Salt titration, mean A650/A525 (limit ≤ 0.110) |   |   |   |   |   |   |   |   |
| pH \\ load | 0 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
| 7.4 | 0.5954 | 0.5099 | 0.4512 | 0.4066 | 0.3605 | 0.3249 | 0.2287 | 0.1398 |
| 8 | 0.6004 | 0.4661 | 0.4079 | 0.3541 | 0.2903 | 0.2209 | 0.0849 | 0.0841 |
| 8.6 | 0.7637 | 0.4963 | 0.367 | 0.2253 | 0.0833 | 0.0846 | 0.0856 | 0.0838 |
| 9 | 0.7674 | 0.4355 | 0.2555 | 0.084 | 0.0826 | 0.0843 | 0.0832 | 0.0841 |
| 9.5 | 0.7671 | 0.4362 | 0.2545 | 0.085 | 0.0835 | 0.0822 | 0.0846 | 0.0835 |
| 2. Low positive signal, mean of 3 strips (limit ≥ 40) |   |   |   |   |   |   |   |   |
| pH \\ load | 4 | 5 | 6 | 7 | 8 | 10 |   |   |
| 8 | 28.7333 | 31.3667 | 32.5333 | 31.9667 | 41.5333 | 35.1 |   |   |
| 8.6 | 44.7333 | 49.5 | 52.3667 | 50.9 | 45.1333 | 39.1667 |   |   |
| 9 | 43.5667 | 48.1333 | 51.3667 | 49.2 | 44.5667 | 37.2333 |   |   |
| 9.5 | 32.0333 | 36.4667 | 37.7 | 36.4667 | 34.2667 | 28.2333 |   |   |
| 3. Blank signal, mean of 3 strips (limit ≤ 2.0) |   |   |   |   |   |   |   |   |
| pH \\ load | 4 | 5 | 6 | 7 | 8 | 10 |   |   |
| 8 | 1.5 | 1.5667 | 1.6667 | 2.0333 | 1.8667 | 2.7 |   |   |
| 8.6 | 0.9 | 1.0333 | 1 | 1.3667 | 1.8333 | 2.7333 |   |   |
| 9 | 0.9333 | 0.8667 | 0.9333 | 1.3 | 1.7333 | 2.7 |   |   |
| 9.5 | 0.8333 | 0.8333 | 1.0333 | 1.2667 | 1.8333 | 2.7667 |   |   |
| 4. A650/A525 after 4 weeks at 45 °C (limit ≤ 0.110) |   |   |   |   |   |   |   |   |
| pH \\ load | 4 | 5 | 6 | 7 | 8 |   |   |   |
| 8.6 | 0.131 | 0.114 | 0.097 | 0.095 | 0.095 |   |   |   |
| 9 | 0.119 | 0.106 | 0.096 | 0.095 | 0.094 |   |   |   |
| 5. Signal after 4 weeks at 45 °C, % of week 0 (limit ≥ 85) |   |   |   |   |   |   |   |   |
| pH \\ load | 4 | 5 | 6 | 7 | 8 |   |   |   |
| 8.6 | 68 | 81 | 92 | 94 | 94 |   |   |   |
| 9 | 77 | 86 | 93 | 93 | 95 |   |   |   |
| 6. All four strip and stability limits met? |   |   |   |   |   |   |   |   |
| pH \\ load | 4 | 5 | 6 | 7 | 8 |   |   |   |
| 8.6 | FAIL | FAIL | pass | pass | pass |   |   |   |
| 9 | FAIL | pass | pass | pass | pass |   |   |   |
| 7. Straight-line interpolation between the tested cells, at the corners of the operating window |   |   |   |   |   |   |   |   |
| Point | pH | Load | A650/A525, wk 4 | Signal %, wk 4 | Low positive | Blank | Inside all limits? |   |
| Target | 8.8 | 6 | 0.0965 | 92.5 | 51.8667 | 0.9667 | yes |   |
| Low pH, low load | 8.65 | 5.8 | 0.1001 | 90.025 | 51.6592 | 0.9958 | yes |   |
| Low pH, high load | 8.65 | 6.2 | 0.0965 | 92.475 | 51.9308 | 1.065 | yes |   |
| High pH, low load | 8.95 | 5.8 | 0.0983 | 91.375 | 50.8542 | 0.9308 | yes |   |
| High pH, high load | 8.95 | 6.2 | 0.0959 | 92.925 | 51.0758 | 1.015 | yes |   |
| For comparison: load 5.0 at target pH | 8.8 | 5 | 0.11 | 83.5 | 48.8167 | 0.95 | NO |   |
| For comparison: load 5.5 at low pH | 8.65 | 5.5 | 0.1049 | 86.875 | 50.7854 | 1.0021 | yes |   |
| Whole operating window inside limits? |   |   |   |   |   |   | yes |   |
| Reading it: load 5 fails at pH 8.6 (0.114 and 81 %) and, by interpolation, at pH 8.8. Loads 6 to 8 pass at both pH values. Load 8 has the least blank margin. So 6.0 is the lowest load the data support across the pH range. |   |   |   |   |   |   |   |   |
| The curves flatten above load 6, so a straight line between load 5 and load 6 is the cautious way to read load 5.8: real values should be no worse. |   |   |   |   |   |   |   |   |
| The salt test alone does not show this. At pH 8.6 a load of 5 passes the salt test (0.084) and still fails four weeks at 45 °C. The salt test finds gross under-loading only. |   |   |   |   |   |   |   |   |
| The data are per mL at A525 1.00. Production colloid is A525 1.15 to 1.25, so the charge is worked per mL per A525 unit. At A525 1.20 a load of 6.0 is 7.2 µg per mL of colloid. |   |   |   |   |   |   |   |   |

**Sheet: Yield**

| Overall yield, colloid to bottle, 2026 lots |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yield = conjugate mL × A525 ÷ (colloid mL × A525). Source: src\_Lots rows 4–19. Covers spins, wash, filter and losses. |   |   |   |   |   |   |   |   |
| Colloid lot | Colloid (L) | Colloid A525 | Conjugate (mL) | Conjugate A525 | Yield (%) | Use? (1/0) | Yield used | Note |
| G26-004 | 18 | 1.19 | 1850 | 10.01 | 86.4542 | 1 | 86.4542 |   |
| G26-010 | 18 | 1.22 | 1870 | 10.11 | 86.0915 | 1 | 86.0915 |   |
| G26-016 | 18 | 1.18 | 1780 | 10.1 | 84.6422 | 1 | 84.6422 |   |
| G26-023 | 18 | 1.21 | 1500 | 10 | 68.8705 | 0 |   | Left out: pellets slid, brake was on (DEV-26-0088) |
| G26-029 | 18 | 1.24 | 2000 | 9.75 | 87.3656 | 1 | 87.3656 |   |
| G26-035 | 18 | 1.16 | 1810 | 10.03 | 86.9459 | 1 | 86.9459 |   |
| G26-041 | 18 | 1.2 | 1900 | 9.88 | 86.9074 | 0 |   | Left out: rejected lot (DEV-26-0103) |
| G26-048 | 18 | 1.22 | 1900 | 10.08 | 87.2131 | 1 | 87.2131 |   |
| G26-052 | 18 | 1.18 | 1840 | 10.11 | 87.5819 | 1 | 87.5819 |   |
| G26-057 | 18 | 1.21 | 1930 | 9.77 | 86.5753 | 1 | 86.5753 |   |
| G26-061 | 18 | 1.15 | 1760 | 10.01 | 85.1092 | 1 | 85.1092 |   |
| G26-066 | 18 | 1.23 | 1910 | 9.77 | 84.285 | 1 | 84.285 |   |
| G26-070 | 18 | 1.2 | 1830 | 10.17 | 86.1625 | 1 | 86.1625 |   |
| G26-074 | 18 | 1.19 | 1830 | 9.98 | 85.2633 | 1 | 85.2633 |   |
| G26-079 | 18 | 1.21 | 1890 | 9.95 | 86.343 | 1 | 86.343 |   |
| G26-083 | 18 | 1.2 | 1860 | 10.07 | 86.7139 | 1 | 86.7139 |   |
| Mean yield | 86.1962 | % | 14 lots |   |   |   |   |   |
| SD | 1.0196 | % |   |   |   |   |   |   |
| Lowest | 84.285 | % |   |   |   |   |   |   |
| Mean − 3 SD | 83.1373 | % |   |   |   |   |   |   |
| Yield with the brake on, DEV-26-0088 | 68.8705 | % | Loss against the mean shows what the brake costs |   |   |   |   |   |

**Sheet: Charge**

| From pad demand to colloid, antibody, block and bottle fill |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. What the pad lot needs |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |
| Conjugate per reel | 50 | mL | m × 100 cm × µL/cm ÷ 1000 |   |   |   |   |
| Conjugate to the pad line per pad lot | 1600 | mL | 30 reels + priming. Same as the 1,600 mL issued through 2026 (src\_Lots column Q). |   |   |   |   |
| Conjugate to bottle per lot | 1650 | mL | P-44. Adds the test and retain allowance. |   |   |   |   |
| 2. Gold to put in |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |
| Gold needed at mean yield | 19.1424 | L × A525 | Volume × A525 ÷ yield |   |   |   |   |
| Gold charge set | 19.2 | L × A525 | Rounded up to 16.0 L at A525 1.20 |   |   |   |   |
| Colloid volume at nominal A525 | 16 | L | P-20 |   |   |   |   |
| Conjugate expected at mean yield, A525 10.0 | 1654.97 | mL |   |   |   |   |   |
| Conjugate at the lowest 2026 yield, A525 10.0 | 1618.27 | mL | Still covers the pad lot |   |   |   |   |
| Yield at which a lot can still give 1,650 mL at the low end of A525 | 82.5 | % | Below this the lot is short |   |   |   |   |
| … in SDs below the mean | 3.625 | SD |   |   |   |   |   |
| Gold in the pool below which the lot is short | 15.84 | L × A525 | PS section 7.11 and line R-16 |   |   |   |   |
| 3. Charges at the nominal lot (worked example in the PS) |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |
| 7F3 charge, exchanged | 115.2 | mg | load × A525 × L |   |   |   |   |
| 7F3 volume at nominal concentration | 28.8 | mL | mg ÷ mg/mL |   |   |   |   |
| Same load written the Rev C way | 7.2 | µg/mL colloid | Per mL of colloid at A525 1.20 |   |   |   |   |
| BS-10 per litre of colloid | 25.641 | mL/L | Gives 0.25 % BSA after mixing |   |   |   |   |
| BS-10 at nominal volume | 410.256 | mL |   |   |   |   |   |
| Blocked batch | 16.4691 | L |   |   |   |   |   |
| Fill per bottle, 18 fills | 914.948 | mL | P-31. Inside 800–950 mL |   |   |   |   |
| Most that three loads hold | 17.1 | L |   |   |   |   |   |
| Most colloid that fits three loads | 16.6152 | L | P-20 cap is set just below this |   |   |   |   |
| 4. Look-up table for the operator (PS Table 1) |   |   |   |   |   |   |   |
| Colloid A525 | Colloid (L = kg) | Gold (L × A525) | 7F3 target (mg) | 7F3 at 4.0 mg/mL (mL) | BS-10 (mL) | Fill per bottle (mL) | Yield for 1,600 mL at A525 10 |
| 1.15 | 16.5 | 18.975 | 113.85 | 28.4625 | 425 | 943.526 | 0.8432 |
| 1.16 | 16.5 | 19.14 | 114.84 | 28.71 | 425 | 943.539 | 0.8359 |
| 1.17 | 16.41 | 19.1997 | 115.198 | 28.7995 | 420 | 938.267 | 0.8333 |
| 1.18 | 16.27 | 19.1986 | 115.192 | 28.7979 | 415 | 930.211 | 0.8334 |
| 1.19 | 16.13 | 19.1947 | 115.168 | 28.792 | 415 | 922.433 | 0.8336 |
| 1.2 | 16 | 19.2 | 115.2 | 28.8 | 410 | 914.933 | 0.8333 |
| 1.21 | 15.87 | 19.2027 | 115.216 | 28.8041 | 405 | 907.434 | 0.8332 |
| 1.22 | 15.74 | 19.2028 | 115.217 | 28.8042 | 405 | 900.211 | 0.8332 |
| 1.23 | 15.61 | 19.2003 | 115.202 | 28.8005 | 400 | 892.711 | 0.8333 |
| 1.24 | 15.48 | 19.1952 | 115.171 | 28.7928 | 395 | 885.211 | 0.8335 |
| 1.25 | 15.36 | 19.2 | 115.2 | 28.8 | 395 | 878.544 | 0.8333 |
| At A525 1.15 and 1.16 the 16.5 L cap applies. Those lots still give 1,600 mL at the mean yield. |   |   |   |   |   |   |   |

**Sheet: Antibody**

| Antibody exchange and the 2027 budget |   |   |   |
|---|---|---|---|
| 1. Exchange recovery |   |   |   |
| Item | Value | Unit | How |
| Mean recovery | 93.14 | % | src\_Exch rows 4–8 |
| Lowest recovery | 92 | % |   |
| Largest mass in one run | 40 | mg | Scale limit of the exchange data |
| 2. Per lot |   |   |   |
| Item | Value | Unit | How |
| 7F3 to take, as received | 123.685 | mg | P-16. Same for every lot because the gold charge is fixed |
| Volume at the certificate concentration | 22.9046 | mL | P-16 worked example |
| Exchange portions per lot | 4 | portions | Keeps each portion inside the 20–40 mg tested |
| Mass per portion | 30.9212 | mg |   |
| Volume per portion | 5.7261 | mL |   |
| 7F3 out at the lowest recovery | 113.79 | mg |   |
| Load at the lowest recovery | 5.9266 | µg/mL per A525 | Still above the low limit |
| Least exchanged 7F3 to start a nominal lot | 111.36 | mg | P-16, line R-07 |
| Most exchanged 7F3 to add | 119.04 | mg |   |
| 3. Year |   |   |   |
| Item | Value | Unit | How |
| 7F3 for 26 lots | 3215.8 | mg |   |
| Left from the 2027 release | 64.1958 | mg |   |
| … as a share of the release | 1.9572 | % |   |
| 7F3 for the CF-12 trial, as received | 13.5667 | mg | 1.8 L of blocked conjugate, two bottles |
| Left after one trial | 50.6292 | mg |   |
| Extra 7F3 needed to hold one spare full lot | 73.0556 | mg | Open item 3 |
| Highest load the release can feed for 26 lots | 6.1198 | µg/mL per A525 | Little room above 6.0 |
| Volume needed, 26 lots | 595.519 | mL |   |
| Vials needed, 26 lots | 59.5519 | vials |   |
| Vials the release represents | 60.7407 | vials |   |
| Vial hold-up that would use up the remainder | 0.1574 | mL per vial | Why PS section 7.4 rinses each empty vial |
| 2026 rejects after antibody | 6.25 | % | 1 of 16, DEV-26-0103 |
| Lots expected lost in 26 at that rate | 1.625 | lots | Cause of that reject is now controlled by P-37 |

**Sheet: Spin**

| Centrifuge: moving the bench spin to CF-12 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 1. Bench data, sorted by force. A reading is used only if the display was ≤ 1.3 absorbance units. |   |   |   |   |   |   |   |   |
| Run | Force (× g) | Time (min) | Force × time (× g·min) | Display A525 | Used? | Recovery (%) | A650/A525 | Recovery as entered (%) |
| S01 | 4000 | 5 | 20000 | 0.154 | yes | 39.7727 | 0.0877 | 39.7727 |
| S02 | 4000 | 10 | 40000 | 0.287 | yes | 73.9691 | 0.0878 | 73.9691 |
| S03 | 4000 | 15 | 60000 | 0.346 | yes | 90.1981 | 0.0896 | 90.1981 |
| S04 | 4000 | 20 | 80000 | 0.361 | yes | 93.815 | 0.087 | 93.815 |
| S05 | 4000 | 30 | 120000 | 0.364 | yes | 94.3983 | 0.0887 | 94.3983 |
| S21 | 4000 | 5 | 20000 | 0.157 | yes | 40.758 | 0.0879 | 40.758 |
| S22 | 4000 | 10 | 40000 | 0.286 | yes | 74.5568 | 0.0899 | 74.5568 |
| S23 | 4000 | 15 | 60000 | 0.349 | yes | 90.8854 | 0.0885 | 90.8854 |
| S24 | 4000 | 20 | 80000 | 0.366 | yes | 94.5248 | 0.0888 | 94.5248 |
| S25 | 4000 | 30 | 120000 | 0.365 | yes | 94.0722 | 0.0893 | 94.0722 |
| S06 | 6000 | 5 | 30000 | 0.223 | yes | 57.593 | 0.0919 | 57.593 |
| S07 | 6000 | 10 | 60000 | 0.35 | yes | 91.051 | 0.094 | 91.051 |
| S08 | 6000 | 15 | 90000 | 0.363 | yes | 94.2368 | 0.095 | 94.2368 |
| S09 | 6000 | 20 | 120000 | 2.737 | NO |   |   | 70.7601 |
| S10 | 6000 | 30 | 180000 | 2.745 | NO |   |   | 71.114 |
| S26 | 6000 | 5 | 30000 | 0.231 | yes | 59.8446 | 0.0931 | 59.8446 |
| S27 | 6000 | 10 | 60000 | 0.351 | yes | 90.8385 | 0.0934 | 90.8385 |
| S28 | 6000 | 15 | 90000 | 0.362 | yes | 93.6853 | 0.0959 | 93.6853 |
| S29 | 6000 | 20 | 120000 | 2.764 | NO |   |   | 71.2371 |
| S30 | 6000 | 30 | 180000 | 0.363 | yes | 94.2368 | 0.0983 | 94.2368 |
| S11 | 8000 | 5 | 40000 | 0.288 | yes | 75 | 0.101 | 75 |
| S12 | 8000 | 10 | 80000 | 0.361 | yes | 93.2335 | 0.1055 | 93.2335 |
| S13 | 8000 | 15 | 120000 | 0.363 | yes | 93.6533 | 0.1107 | 93.6533 |
| S14 | 8000 | 20 | 160000 | 0.361 | yes | 93.4265 | 0.113 | 93.4265 |
| S15 | 8000 | 30 | 240000 | 0.365 | yes | 94.4617 | 0.1222 | 94.4617 |
| S31 | 8000 | 5 | 40000 | 0.29 | yes | 74.6653 | 0.1007 | 74.6653 |
| S32 | 8000 | 10 | 80000 | 0.361 | yes | 93.3299 | 0.1058 | 93.3299 |
| S33 | 8000 | 15 | 120000 | 0.364 | yes | 93.9112 | 0.1093 | 93.9112 |
| S34 | 8000 | 20 | 160000 | 2.763 | NO |   |   | 71.6546 |
| S35 | 8000 | 30 | 240000 | 0.363 | yes | 93.8469 | 0.1223 | 93.8469 |
| S16 | 10000 | 5 | 50000 | 0.33 | yes | 85.6698 | 0.1155 | 85.6698 |
| S17 | 10000 | 10 | 100000 | 0.364 | yes | 94.3983 | 0.125 | 94.3983 |
| S18 | 10000 | 15 | 150000 | 0.363 | yes | 93.9441 | 0.1344 | 93.9441 |
| S19 | 10000 | 20 | 200000 | 0.364 | yes | 94.3983 | 0.1429 | 94.3983 |
| S20 | 10000 | 30 | 300000 | 0.364 | yes | 94.3983 | 0.1599 | 94.3983 |
| S36 | 10000 | 5 | 50000 | 0.333 | yes | 86.0021 | 0.115 | 86.0021 |
| S37 | 10000 | 10 | 100000 | 0.366 | yes | 95.0156 | 0.1227 | 95.0156 |
| S38 | 10000 | 15 | 150000 | 0.361 | yes | 93.2335 | 0.1341 | 93.2335 |
| S39 | 10000 | 20 | 200000 | 0.363 | yes | 94.0415 | 0.1438 | 94.0415 |
| S40 | 10000 | 30 | 300000 | 0.364 | yes | 94.4964 | 0.1604 | 94.4964 |
| S09, S10, S29 and S34 were read undiluted (dilution 1×, display 2.7 to 2.8) and left out. The other runs at the same settings give about 3.6 undiluted, so the display had flattened. DEV-26-0237 is the same fault on the floor. |   |   |   |   |   |   |   |   |
| 2. Mean recovery (%), readings in use |   |   |   |   |   |   |   |   |
| Force (× g) \\ min | 5 | 10 | 15 | 20 | 30 | Slope of A650/A525 per min | A650/A525 at 0 min |   |
| 4000 | 40.2654 | 74.263 | 90.5418 | 94.1699 | 94.2353 | 0 | 0.0881 |   |
| 6000 | 58.7188 | 90.9447 | 93.961 | no valid | 94.2368 | 0.0002 | 0.0915 |   |
| 8000 | 74.8326 | 93.2817 | 93.7822 | 93.4265 | 94.1543 | 0.0008 | 0.097 |   |
| 10000 | 85.8359 | 94.707 | 93.5888 | 94.2199 | 94.4474 | 0.0018 | 0.1064 |   |
| 3. Mean A650/A525, readings in use (limit ≤ 0.110) |   |   |   |   |   |   |   |   |
| Force (× g) \\ min | 5 | 10 | 15 | 20 | 30 |   |   |   |
| 4000 | 0.0878 | 0.0888 | 0.0891 | 0.0879 | 0.089 |   |   |   |
| 6000 | 0.0925 | 0.0937 | 0.0954 | no valid | 0.0983 |   |   |   |
| 8000 | 0.1009 | 0.1057 | 0.11 | 0.113 | 0.1223 |   |   |   |
| 10000 | 0.1152 | 0.1238 | 0.1343 | 0.1433 | 0.1602 |   |   |   |
| 4. Scaling |   |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |   |
| Mean recovery at force × time ≥ 80,000 | 94.0345 | % | Plateau: more spinning buys nothing |   |   |   |   |   |
| Mean recovery at 60,000 | 90.7433 | % | 4,000 × g for 15 min and 6,000 × g for 10 min agree, so force × time is a fair scale |   |   |   |   |   |

… (33 more rows in the original file)

(1 chart on this sheet)

**Sheet: Time**

| The conjugate day, one operator, no overlap |   |   |   |   |   |
|---|---|---|---|---|---|
| Elapsed time starts at the first addition of antibody, as filed (OP-4471 C.3 item 6). |   |   |   |   |   |
| Step | Minutes | Starts (h:mm) | Ends (h:mm) | Latest start (h:mm) | Source of the minutes |
| Conjugation | 60 | 0:00:00 | 1:00:00 | 0:18:00 | Timings email |
| Block | 45 | 1:00:00 | 1:45:00 | 1:18:00 | Timings email |
| Load 1: fill, balance, load | 15 | 1:45:00 | 2:00:00 | 2:03:00 | Timings email |
| Load 1: run up, spin, coast down | 73 | 2:00:00 | 3:13:00 | 2:18:00 | CF-12 record; brake off (DEV-26-0088) |
| Load 1: unload, draw off, take up, rinse | 20 | 3:13:00 | 3:33:00 | 3:31:00 | Timings email |
| Load 2: fill, balance, load | 15 | 3:33:00 | 3:48:00 | 3:51:00 | Timings email |
| Load 2: run up, spin, coast down | 73 | 3:48:00 | 5:01:00 | 4:06:00 | CF-12 record; brake off (DEV-26-0088) |
| Load 2: unload, draw off, take up, rinse | 20 | 5:01:00 | 5:21:00 | 5:19:00 | Timings email |
| Load 3: fill, balance, load | 15 | 5:21:00 | 5:36:00 | 5:39:00 | Timings email |
| Load 3: run up, spin, coast down | 73 | 5:36:00 | 6:49:00 | 5:54:00 | CF-12 record; brake off (DEV-26-0088) |
| Load 3: unload, draw off, take up, rinse | 20 | 6:49:00 | 7:09:00 | 7:07:00 | Timings email |
| Wash: fill, balance, load | 15 | 7:09:00 | 7:24:00 | 7:27:00 | Timings email |
| Wash: run up, spin, coast down | 73 | 7:24:00 | 8:37:00 | 7:42:00 | CF-12 record; brake off (DEV-26-0088) |
| Wash: unload, draw off, take up, rinse | 20 | 8:37:00 | 8:57:00 | 8:55:00 | Timings email |
| Final dilution and filtration | 30 | 8:57:00 | 9:27:00 | 9:15:00 | Timings email |
| Antibody addition through filtration | 567 | min | P-40 target |   |   |
| Same, every spin at the long end of its range | 575 |   |   |   |   |
| Operating limit | 585 |   |   |   |   |
| Filed limit | 600 |   |   |   |   |
| Latest start of wash fill to meet the filed limit (h:mm) | 7:42:00 |   |   |   |   |
| Longest spin that still meets the filed limit, 4 trips | 56.25 |   |   |   |   |
| Whole operator day with set-up | 612 |   |   |   |   |
| Spare in the 630 min day | 18 |   |   |   |   |
| Latest antibody addition after shift start | 63 |   |   |   |   |
| Blocked conjugate held 20 °C, 10 h: A650/A525 | 0.097 |   |   |   |   |
| … signal, % of 0 h | 96.5116 |   |   |   |   |
| … signal at 12 h, % of 0 h | 90.8915 |   |   |   |   |

**Sheet: Colloid\_QC**

| Colloid and pH limits against the 16 lots of 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: src\_Lots rows 4–19. |   |   |   |   |   |   |   |   |   |
| Property | Mean | SD | Lowest | Highest | Mean − 3 SD | Mean + 3 SD | Rev D low | Rev D high | How the limit was set |
| TEM mean diameter (nm) | 40.5 | 1.2187 | 38.4 | 42.7 | 36.8438 | 44.1562 | 36.5 | 43.5 | P-13. Filed 36–44, drawn in 0.5 nm for the counting error below. |
| DLS Z-average (nm) | 45.2 | 1.2843 | 43.1 | 47.6 | 41.3472 | 49.0528 | 41 | 49 | P-14. Alert only, mean ± 3 SD rounded. |
| PDI | 0.0881 | 0.0152 | 0.06 | 0.11 | 0.0427 | 0.1336 |   | 0.15 | P-14. Alert only. |
| Colloid A525 | 1.1994 | 0.0241 | 1.15 | 1.24 | 1.1272 | 1.2716 | 1.15 | 1.25 | P-11. Mean ± 2 SD. Below 1.15 the charge no longer fits three loads. |
| Peak (nm) | 525.019 | 0.5231 | 524.2 | 526.1 | 523.449 | 526.588 | 523 | 527 | P-12. Carried forward; all lots inside. |
| pH before antibody (target 7.6) | 7.5894 | 0.0674 | 7.46 | 7.7 | 7.3872 | 7.7915 |   |   | P-23. Spread is carried to the new target, next table. |
| Finished A525 | 9.9869 | 0.1312 | 9.75 | 10.17 | 9.5932 | 10.3806 | 9.6 | 10.4 | P-42. Mean ± 3 SD, inside filed 9.0–11.0. |
| TEM: counting error of a mean of 200 particles (nm) | 0.2899 |   |   |   |   |   |   |   |   |
| DLS minus TEM, mean (nm) | 4.7 |   |   |   |   |   |   |   |   |
| Lots with DLS above the Rev C limit of 44 nm | 12 |   |   |   |   |   |   |   |   |
| Lots with TEM outside the filed 36–44 nm | 0 |   |   |   |   |   |   |   |   |
| pH: furthest below target in 2026 | -0.14 |   |   |   |   |   |   |   |   |
| pH: furthest above target in 2026 | 0.1 |   |   |   |   |   |   |   |   |
| Rev D pH low | 8.65 |   |   |   |   |   |   |   |   |
| Rev D pH high | 8.95 |   |   |   |   |   |   |   |   |
| Lots that would fall outside ± 0.15 | 0 |   |   |   |   |   |   |   |   |
| DLS reads the particle with its water shell, weighted to large particles, so it sits about 5 nm above TEM. The filed limit is a TEM limit. Rev C put the TEM numbers on the DLS instrument, which is why DEV-26-0150 recurs. |   |   |   |   |   |   |   |   |   |

… (8 more sheets in the original file: Waste, src\_Salt, src\_Line, src\_Stab, src\_Spin, src\_Exch, src\_Hold, src\_Lots)

## PS-2417\_RevD\_DRAFT.docx

[Open the file](output/PS-2417_RevD_DRAFT.docx) · Word document, 65 KB

#### 1 Purpose and scope

This specification sets the materials, equipment, process parameters and tests for making 40 nm colloidal gold conjugated to anti-canine parvovirus monoclonal antibody 7F3. It covers the work from reactor cleaning to bottled conjugate at 2–8 °C. Dispensing onto conjugate pad is covered by PS-2430.

The conjugate is used in the Marais ParvoCheck canine parvovirus antigen test, product code 4471. One conjugate lot feeds one pad lot (30 reels of 50 m). Conjugate lots are not mixed.

Revision D replaces Revision C in full. Revision C was written for antibody 2B11 and centrifuge CF-07, and shall not be used for 7F3 or for CF-12.

#### 2 References

| **Document** | **Title**                                                                                            |
|--------------|------------------------------------------------------------------------------------------------------|
| OP-4471      | Outline of Production, Canine Parvovirus Antigen Test Kit, Section III, pages dated 11 Aug 2026      |
| CS-26-118    | Characterization Study Report: Clone 7F3 on 40 nm Colloidal Gold, with data file CS-26-118_data.xlsx |
| CF-12 record | Equipment Record: CF-12 Floor Centrifuge, issue 1                                                    |
| PS-2417 calc | PS-2417 Revision D supporting calculations (Excel workbook filed with this draft)                    |
| WI-0107      | Writing Process Specifications                                                                       |
| WI-0233      | TEM Particle Sizing (EM Room)                                                                        |
| WI-0241      | Dynamic Light Scattering, Aqueous Colloids                                                           |
| WI-0250      | UV-Visible Spectrophotometer SP-11, Operation                                                        |
| WI-0318      | Aqua Regia Preparation and Use                                                                       |
| WSP-GR2      | Waste Stream Profile, Gold Reclaim Drum GR-2                                                         |
| QC-4471-02   | Strip line signal and blank signal test                                                              |
| FRM-2417     | Conjugate Lot Record                                                                                 |
| PS-2430      | Conjugate Pad Dispensing and Drying                                                                  |

#### 3 Materials

| **Item**             | **Part no.** | **Description**                                                                                                                                                              | **Per lot**                     | **Storage**           |
|----------------------|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|-----------------------|
| Gold chloride stock  | CH-1140      | HAuCl4·3H2O, 1.0 % w/v in purified water                                                                                                                                     | 213 mL                          | 2–8 °C, amber glass   |
| Citrate stock        | CH-1152      | Trisodium citrate dihydrate, 1.0 % w/v, 0.2 µm filtered, use within 24 h                                                                                                     | 214 mL                          | Room temp.            |
| Purified water       | UT-003       | ≥ 18 MΩ·cm, 0.2 µm filtered at point of use                                                                                                                                  | 17.57 L + rinses                | Draw fresh            |
| Potassium carbonate  | CH-1166      | K2CO3, 0.2 M, 0.2 µm filtered                                                                                                                                                | To pH                           | Room temp.            |
| Antibody 7F3         | BR-2217      | Anti-CPV VP2 monoclonal, mouse IgG1, 5.0–6.0 mg/mL in 10 mM phosphate, 150 mM NaCl, pH 7.4, 0.09 % sodium azide. **Not used as received.** Exchange into borate first (7.4). | 123.7 mg (22.9 mL at 5.4 mg/mL) | 2–8 °C, do not freeze |
| Exchange buffer      | Open item 4  | 5 mM sodium borate, pH 8.6, 0.2 µm filtered, no salt, no preservative                                                                                                        | 200 mL                          | Room temp.            |
| Concentrators        | Open item 4  | Centrifugal, 30 kDa, 15 mL                                                                                                                                                   | 4                               | —                     |
| Block stock BS-10    | BR-3010      | BSA 10 % w/v, pH 8.5, 0.05 % **sodium azide**                                                                                                                                | 410 mL                          | 2–8 °C                |
| Wash buffer WB-4     | BR-3014      | 5 mM borate pH 8.6, 0.5 % BSA, 0.05 % Tween-20, 0.05 % **sodium azide**                                                                                                      | 2 L                             | 2–8 °C                |
| Final buffer FB-7    | BR-3027      | 20 mM Tris pH 8.5, 1 % BSA, 10 % sucrose, 5 % trehalose, 0.25 % Tween-20, 0.05 % **sodium azide**                                                                            | 2 L                             | 2–8 °C                |
| Salt test solution   | CH-1171      | NaCl, 10 % w/v                                                                                                                                                               | 0.1 mL                          | Room temp.            |
| Aqua regia           | made in hood | 3 volumes conc. hydrochloric acid to 1 volume conc. nitric acid, per WI-0318                                                                                                 | 2 L                             | Do not store          |
| pH buffers and paper | —            | pH 7.00 and 10.00 buffers; pH paper covering 8 to 10                                                                                                                         | —                               | Room temp.            |

BS-9, WB-3 and FB-6 contain ProClin 300, which raises the blank signal with 7F3. They shall not be used in this process.

#### 4 Equipment

| **ID** | **Equipment**                                                                                                                                                                        |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-04   | Jacketed glass reactor, 22 L, PTFE pitched-blade stirrer, reflux condenser, thermocouple TC-04                                                                                       |
| CV-02  | Conjugation vessel, 25 L, polypropylene liner (new for each lot), overhead stirrer                                                                                                   |
| CF-12  | Floor centrifuge, fixed-angle rotor FA-6x1000, 1,000 mL polypropylene copolymer bottles, set B-12 (six and two spare). **Bottle rating 7,500 × g at the tube bottom, r max 222 mm.** |
| MF-3   | Bench centrifuge, rotor BR-24 (24 × 2 mL), and a rotor for 15 mL concentrators                                                                                                       |
| SP-11  | UV-visible spectrophotometer, 1 cm cuvettes (quartz for A280)                                                                                                                        |
| DL-02  | Dynamic light scattering instrument, 25 °C                                                                                                                                           |
| EM-01  | Transmission electron microscope (EM Room)                                                                                                                                           |
| PH-06  | Benchtop pH meter, glass combination electrode, not more than 6 months in use                                                                                                        |
| FH-12  | Filter holder, **142 mm**, with 0.45 µm low-binding PES membrane                                                                                                                     |
| —      | Floor scale reading to 0.01 kg, bench balance reading to 0.1 g, conductivity meter, timers                                                                                           |
| —      | Plastic draw-off line with no metal parts; 2 L polypropylene pool vessel; 2 L graduated cylinder                                                                                     |

#### 5 Safety and waste

##### 5.1 People

- Gold chloride is corrosive and a sensitizer. Wear nitrile gloves, splash goggles and lab coat.

- Aqua regia is prepared and used in the fume hood only, per WI-0318, with face shield, apron and heavy gloves. It shall not be stoppered.

- The reactor runs at reflux. Let R-04 cool below 40 °C before opening a port.

- Sodium azide is toxic. Wear nitrile gloves and goggles with BS-10, WB-4, FB-7, antibody 7F3 and everything made from them.

##### 5.2 Azide and acid shall not meet

Sodium azide in acid gives hydrazoic acid, a highly toxic and explosive gas. GR-2 is kept below pH 2. One lot puts about 1.2 g of sodium azide into waste. Azide also forms explosive salts with copper, lead and other metals.

**Room rule: before antibody goes in, gold waste goes to GR-2. From antibody onward, nothing goes to GR-2.** This replaces the Revision C rule that all gold-bearing liquid goes to GR-2.

**Waste streams for Revision D**

| **Stream**                                                  | **About, per lot** | **Contains**                                       | **Goes to**                                                                                                                                                             |
|-------------------------------------------------------------|--------------------|----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Spent aqua regia and reactor rinses 1 and 2                 | 4 L                | Hydrochloric and nitric acid, gold                 | GR-2                                                                                                                                                                    |
| Surplus or rejected colloid, no antibody; pH test portions  | 2 L                | Gold, citrate, carbonate                           | GR-2                                                                                                                                                                    |
| Antibody exchange filtrate                                  | 0.1 L              | Phosphate, salt, borate, azide                     | **AZ-1**                                                                                                                                                                |
| First-spin supernatant                                      | 16.4 L             | Citrate, carbonate, BSA, azide 0.001 %, trace gold | **AZ-1**                                                                                                                                                                |
| Wash supernatant                                            | 1.8 L              | Borate, BSA, Tween-20, azide 0.05 %, trace gold    | **AZ-1**                                                                                                                                                                |
| Bottle rinses, filter pre-wet, test portions after antibody | 2 L                | Buffers, azide, trace gold                         | **AZ-1**                                                                                                                                                                |
| Rejected batch or conjugate, any stage after antibody       | As arises          | Gold, BSA, azide                                   | **Hold carboy**: 20 L polyethylene, plastic cap, beside AZ-1, labelled “Gold conjugate with sodium azide. Keep out of GR-2. Keep away from acid.” EHS arranges removal. |

- AZ-1 is kept at pH 9 to 10, in plastic, with no metal fittings. Azide waste shall not go to GR-2, AQ-5 or any sink.

- AZ-1 shall stand away from the reactor hood and from GR-2.

- Record each volume on the container log.

##### 5.3 Centrifuge

- CF-12 will run to 8,000 rpm. Its bottles may not. At 5,500 rpm the force passes the bottle rating of 7,500 × g. **CF-12 shall never be set above 5,450 rpm.**

- The Revision C setting of 5,700 rpm gives 8,064 × g on CF-12 and is over the bottle rating.

- CF-12 does not show × g and does not know which bottle is fitted. The operator is the only check.

#### 6 Process parameters

\(C\) marks a critical parameter: it affects conjugate stability, test signal or safety. R-numbers are lines of the reaction plan, section 9. “Load” means µg of 7F3 per mL of colloid per unit of colloid A525. Force is given at the tube bottom. Numbers have changed from Revision C; section 11 gives the old number.

| **No.**                   | **Parameter**                                             | **Target**                                           | **Operating range**                                     | **Method**                            | **Checked**                           | **Line** |
|---------------------------|-----------------------------------------------------------|------------------------------------------------------|---------------------------------------------------------|---------------------------------------|---------------------------------------|----------|
| **Reactor and colloid**   |                                                           |                                                      |                                                         |                                       |                                       |          |
| P-01 (C)                  | Aqua regia contact time                                   | 30 min                                               | 30–40 min                                               | Timer                                 | Every synthesis                       | R-01     |
| P-02                      | Final rinse conductivity                                  | —                                                    | ≤ 2 µS/cm                                               | Conductivity meter                    | Every synthesis                       | R-01     |
| P-03                      | Reactor water charge                                      | 17.57 L (17.54 kg)                                   | ± 0.10 kg                                               | Floor scale                           | Every synthesis                       | R-02     |
| P-04                      | Gold stock charge                                         | 213 mL                                               | ± 2 mL                                                  | Graduated cylinder                    | Every synthesis                       | R-02     |
| P-05                      | Temperature before gold and before citrate                | 98 °C                                                | ≥ 97 °C                                                 | TC-04                                 | Before each addition                  | R-02     |
| P-06                      | Stir speed, synthesis                                     | 300 rpm                                              | 280–320 rpm                                             | Drive display                         | Start and each addition               | R-02     |
| P-07                      | Citrate stock charge                                      | 214 mL                                               | ± 2 mL                                                  | Graduated cylinder                    | Every synthesis                       | R-02     |
| P-08                      | Citrate addition time                                     | 8 s                                                  | ≤ 10 s                                                  | Stopwatch                             | Every synthesis                       | R-02     |
| P-09                      | Reflux after colour is wine red                           | 30 min                                               | 30–35 min                                               | Timer                                 | Every synthesis                       | R-02     |
| P-10                      | Colloid temperature at filtration                         | 25 °C                                                | ≤ 30 °C                                                 | TC-04                                 | Every synthesis                       | R-02     |
| P-11                      | Colloid A525                                              | 1.20                                                 | 1.15–1.25                                               | SP-11                                 | Every colloid lot                     | R-03     |
| P-12                      | Colloid peak wavelength                                   | 525 nm                                               | 523–527 nm                                              | SP-11                                 | Every colloid lot                     | R-03     |
| P-13 (C)                  | Colloid mean diameter by TEM, ≥ 200 particles             | 40 nm                                                | 36.5–43.5 nm (filed 36–44)                              | EM-01                                 | Every colloid lot, before conjugation | R-04     |
| P-14                      | Colloid Z-average by DLS. Alert only, not a release limit | 45 nm                                                | 41–49 nm; PDI ≤ 0.15                                    | DL-02                                 | Every colloid lot                     | R-05     |
| P-15 (C)                  | Colloid storage                                           | 2–8 °C                                               | 2–8 °C, not frozen; ≤ 30 days                           | Cold room logger, date                | Before conjugation                    | R-06     |
| **Antibody**              |                                                           |                                                      |                                                         |                                       |                                       |          |
| P-16                      | 7F3 to exchange, as received                              | 123.7 mg                                             | ± 1.0 mg (22.9 ± 0.2 mL at 5.4 mg/mL)                   | Pipette                               | Every lot                             | R-07     |
| P-17                      | Exchange volumes                                          | 5                                                    | 5                                                       | Count                                 | Every lot                             | R-07     |
| P-18                      | Exchanged 7F3 concentration                               | 4.0 mg/mL                                            | 3.9–4.2 mg/mL                                           | SP-11, A280                           | Every lot                             | R-07     |
| P-19 (C)                  | Hold of exchanged 7F3                                     | Overnight, 2–8 °C                                    | ≤ 48 h, 2–8 °C                                          | Clock, logger                         | Every lot                             | R-07     |
| **Conjugation and block** |                                                           |                                                      |                                                         |                                       |                                       |          |
| P-20                      | Colloid to conjugation                                    | 19.2 ÷ A525, in L (16.0 L at 1.20)                   | ± 0.1 L, never over 16.5 L (filed ≤ 20 L)               | Floor scale, 1 kg = 1 L               | Every lot                             | R-08     |
| P-21                      | Colloid temperature                                       | 20 °C                                                | 18–25 °C                                                | Thermometer                           | Before carbonate                      | R-08     |
| P-22                      | Carbonate addition                                        | 2 mL/min at 250 rpm                                  | ≤ 2 mL/min                                              | Pipette, timer                        | Throughout                            | R-09     |
| P-23 (C)                  | pH before antibody                                        | 8.80                                                 | 8.65–8.95 (filed 8.2–9.0)                               | PH-06 on a drawn portion; paper check | Every lot                             | R-09     |
| P-24                      | Time from final pH to antibody                            | 10 min                                               | ≤ 30 min                                                | Clock                                 | Every lot                             | R-09     |
| P-25 (C)                  | 7F3 load                                                  | 6.0 (115.2 mg, 28.8 mL at 4.0 mg/mL)                 | 5.8–6.2                                                 | Volume from formula, 7.8.1            | Every lot                             | R-10     |
| P-26                      | 7F3 addition                                              | 20 s at 250 rpm                                      | ≤ 30 s                                                  | Stopwatch                             | Every lot                             | R-10     |
| P-27                      | Conjugation time, 150 rpm                                 | 60 min                                               | 55–65 min                                               | Timer                                 | Every lot                             | R-12     |
| P-28 (C)                  | Salt test, A650/A525                                      | 0.084                                                | ≤ 0.110                                                 | SP-11                                 | Every lot, at 45 min                  | R-11     |
| P-29 (C)                  | BS-10                                                     | 25.6 mL per L colloid (410 mL at 16.0 L; 0.25 % BSA) | ± 10 mL                                                 | Graduated cylinder                    | Every lot                             | R-12     |
| P-30                      | Block time, 150 rpm                                       | 45 min                                               | 40–50 min                                               | Timer                                 | Every lot                             | R-12     |
| **Spin and wash**         |                                                           |                                                      |                                                         |                                       |                                       |          |
| P-31                      | Fill per 1,000 mL bottle                                  | Batch ÷ 18 (915 mL at nominal)                       | 850–950 mL (rated 800–950)                              | Bench balance, 1 g = 1 mL             | Every bottle                          | R-13     |
| P-32 (C)                  | Balance of opposite bottles, caps on                      | 0 g                                                  | ≤ 5 g                                                   | Bench balance                         | Every pair                            | R-13     |
| P-33 (C)                  | Spin speed, loads and wash                                | **5,000 rpm** on the display = 6,205 × g             | 4,950–5,050 rpm = 6,081–6,330 × g. Never over 5,450 rpm | CF-12 display                         | Every spin                            | R-13     |
| P-34 (C)                  | Spin time at set speed, loads and wash                    | 48 min                                               | 46–50 min                                               | CF-12 timer (starts at set speed)     | Every spin                            | R-13     |
| P-35                      | Spin temperature                                          | 20 °C                                                | 18–22 °C                                                | CF-12 display                         | Every spin                            | R-13     |
| P-36 (C)                  | Brake                                                     | Off                                                  | Off                                                     | CF-12 setting                         | Every spin                            | R-13     |
| P-37 (C)                  | Rotor stop to last pellet being swirled                   | 10 min                                               | ≤ 15 min                                                | Timer                                 | Every spin                            | R-14     |
| P-38                      | First-spin supernatant A525                               | 0.07                                                 | ≤ 0.10                                                  | SP-11, undiluted                      | One bottle per load                   | R-14     |
| P-39                      | Wash volume                                               | 1.80 L in two bottles                                | 1.75–1.85 L                                             | Graduated cylinder                    | Every lot                             | R-13     |
| P-40 (C)                  | First antibody to end of filtration                       | 9 h 27 min                                           | ≤ 9 h 45 min (filed ≤ 10 h)                             | Clock, Table 2                        | Every step in Table 2                 | R-15     |
| **Finish**                |                                                           |                                                      |                                                         |                                       |                                       |          |
| P-41                      | Reading of finished conjugate                             | Dilute 20×                                           | Display 0.20–1.30                                       | SP-11, FB-7 blank                     | Every reading                         | R-16     |
| P-42 (C)                  | Finished A525                                             | 10.0                                                 | 9.6–10.4 (filed 9.0–11.0)                               | SP-11, reading × 20                   | Every lot                             | R-16     |
| P-43 (C)                  | Finished A650/A525                                        | 0.095                                                | ≤ 0.110                                                 | SP-11                                 | Every lot                             | R-17     |
| P-44                      | Conjugate bottled                                         | 1,650 mL                                             | ≥ 1,650 mL (1,600 to pad, 50 to tests and retain)       | Graduated cylinder                    | Every lot                             | R-16     |
| P-45 (C)                  | Storage of conjugate until dispensed                      | 2–8 °C                                               | 2–8 °C, not frozen; ≤ 90 days (filed)                   | Logger, expiry on label               | Daily; at issue                       | R-19     |
| P-46 (C)                  | Sodium azide in conjugate                                 | 0.05 % w/v                                           | ≤ 0.05 % w/v (filed)                                    | Buffer part numbers; add no other     | Every lot                             | R-19     |

**Table 1. Charges by colloid A525 (nominal lot in bold)**

| **Colloid A525** | **Colloid, L (= kg)** | **7F3, mg** | **7F3, mL at 4.0 mg/mL** | **BS-10, mL** | **Fill per bottle, mL (= g)** |
|------------------|-----------------------|-------------|--------------------------|---------------|-------------------------------|
| 1.15             | 16.50                 | 113.8       | 28.5                     | 425           | 944                           |
| 1.16             | 16.50                 | 114.8       | 28.7                     | 425           | 944                           |
| 1.17             | 16.41                 | 115.2       | 28.8                     | 420           | 938                           |
| 1.18             | 16.27                 | 115.2       | 28.8                     | 415           | 930                           |
| 1.19             | 16.13                 | 115.2       | 28.8                     | 415           | 922                           |
| **1.20**         | **16.00**             | **115.2**   | **28.8**                 | **410**       | **915**                       |
| 1.21             | 15.87                 | 115.2       | 28.8                     | 405           | 907                           |
| 1.22             | 15.74                 | 115.2       | 28.8                     | 405           | 900                           |
| 1.23             | 15.61                 | 115.2       | 28.8                     | 400           | 893                           |
| 1.24             | 15.48                 | 115.2       | 28.8                     | 395           | 885                           |
| 1.25             | 15.36                 | 115.2       | 28.8                     | 395           | 879                           |

Below 1.17 the 16.5 L cap applies. If the exchanged 7F3 is not at 4.0 mg/mL, use the formula in 7.8.1 and not the fourth column. Fill per bottle allows 30 mL for carbonate; the weighed batch governs (7.9.2).

#### 7 Procedure

Sections 7.1 to 7.3 are done on an earlier day. Sections 7.4 and 7.5 are done the afternoon before. Sections 7.6 to 7.11 are the conjugate day.

##### 7.1 Reactor preparation

> **WARNING.** Aqua regia burns and gives off chlorine and nitrogen oxides. Work in the fume hood with face shield, apron and heavy gloves. Keep every azide-containing buffer out of the hood.

7.1.1 Clean R-04 with aqua regia before **every** synthesis. A water rinse alone shall not be accepted.

7.1.2 Make 2 L of aqua regia in the hood: add 0.5 L conc. nitric acid slowly to 1.5 L conc. hydrochloric acid.

7.1.3 Pour it slowly into R-04.

7.1.4 Wet all inner glass and the stirrer.

7.1.5 Keep the acid in contact for 30 min (30–40 min). Wet the glass again every 10 min.

7.1.6 Drain to GR-2.

7.1.7 Rinse five times with purified water.

7.1.8 Drain rinses one and two to GR-2.

7.1.9 Read the conductivity of the fifth rinse. It shall be ≤ 2 µS/cm.

7.1.10 Look at the glass against a light. It shall show no pink, purple or metallic film.

7.1.11 Sign the clean on FRM-2417. Synthesis shall not start without this signature.

##### 7.2 Colloid synthesis

7.2.1 Weigh 17.54 kg (17.57 L) purified water into R-04. Range ± 0.10 kg.

7.2.2 Start the stirrer at 300 rpm (280–320 rpm).

7.2.3 Heat to reflux, 98 °C (≥ 97 °C).

7.2.4 Add 213 mL (± 2 mL) gold stock CH-1140.

7.2.5 Wait until the temperature is back to ≥ 97 °C.

7.2.6 Add 214 mL (± 2 mL) citrate stock CH-1152 in one addition, in 8 s (≤ 10 s).

7.2.7 Watch the colour go from pale yellow through grey-blue to wine red, usually within 10 min. Start the timer when it is wine red.

7.2.8 Reflux for 30 min (30–35 min).

7.2.9 Cool to 25 °C (≤ 30 °C) with stirring.

> **WARNING.** Do not open a port while R-04 is above 40 °C.

7.2.10 Filter through 0.45 µm into clean amber glass.

7.2.11 Label with colloid lot, date and “use by” date, 30 days from synthesis.

##### 7.3 Colloid tests and storage

7.3.1 Read A525 and peak wavelength on SP-11, undiluted, against purified water. A525 shall be 1.15–1.25 and the peak 523–527 nm. If the display is over 1.30, dilute 2× with purified water and multiply by 2.

7.3.2 Read Z-average and PDI on DL-02. 41–49 nm and ≤ 0.15 are alert limits.

7.3.3 Send a sample to the EM Room for TEM. The mean of not fewer than 200 particles shall be 36.5–43.5 nm.

> **WARNING.** Frozen colloid falls out and cannot be recovered.

7.3.4 Store at 2–8 °C for not more than 30 days.

7.3.5 Keep the lot on hold until the TEM result is on FRM-2417.

##### 7.4 Antibody exchange (afternoon before)

7F3 comes in phosphate and salt at pH 7.4. Both work against bare gold, and the pH 8.8 colloid has no protection until the antibody is on it. The study used exchanged antibody only.

7.4.1 Check the label: part BR-2217, lot released, certificate concentration 5.0–6.0 mg/mL, before retest date.

> **WARNING.** 7F3 as received contains 0.09 % sodium azide. Wear gloves and goggles. The filtrate goes to AZ-1.

7.4.2 Work out the volume to take: **mL = 123.7 ÷ certificate mg/mL**. Example, lot 7F3-26-03: 123.7 ÷ 5.4 = 22.9 mL.

7.4.3 Take from the opened vial of the last lot first.

7.4.4 Pool that volume in a 50 mL polypropylene tube.

7.4.5 Rinse each emptied vial with 1 mL exchange buffer.

7.4.6 Add the rinses to the pool.

7.4.7 Share the pool equally between four 30 kDa concentrators. Each then holds about 31 mg. No concentrator shall hold more than 40 mg.

7.4.8 Add 5.7 mL exchange buffer to each.

7.4.9 Spin at 4,000 × g until each is back to its starting volume, about 10–20 min.

7.4.10 Repeat the last two steps until each has had five additions (28.5 mL).

7.4.11 Pool the antibody.

7.4.12 Rinse each membrane with 0.5 mL exchange buffer into the pool.

7.4.13 Make up to 29 mL with exchange buffer.

7.4.14 Clear it in 2 mL tubes in MF-3, rotor BR-24, at 10,320 rpm (10,000 × g) for 10 min.

7.4.15 Draw the liquid off any pellet into one weighed tube.

7.4.16 Dilute 0.10 mL with 0.90 mL exchange buffer.

7.4.17 Read A280 in quartz against exchange buffer.

7.4.18 Work out the concentration: **mg/mL = A280 × 10 ÷ 1.40**. Example: 0.560 × 10 ÷ 1.40 = 4.0 mg/mL. It shall be 3.9–4.2 mg/mL.

7.4.19 Work out the mass: mg = mg/mL × mL. It shall be ≥ 111.4 mg. Expect about 115 mg.

7.4.20 Label with antibody lot, mg/mL, mL, date and time.

7.4.21 Store at 2–8 °C and use within 48 h.

7.4.22 Pour the concentrator filtrate into AZ-1. It contains azide.

7.4.23 Label the part-used vial with the date opened and return it to 2–8 °C.

##### 7.5 Colloid charge (afternoon before)

7.5.1 Check FRM-2417: A525, peak and TEM shall all be in range.

7.5.2 Check that the colloid will be not more than 30 days old tomorrow.

7.5.3 Check the cold room logger for the whole time the colloid was stored. It shall read 2–8 °C.

7.5.4 Look at each bottle against a light. It shall be clear wine red with no sediment.

7.5.5 Fit a new liner in CV-02.

7.5.6 Weigh CV-02 empty, with its liner, and record the weight.

7.5.7 Read the colloid charge from Table 1, or work it out: **L = 19.2 ÷ A525, never more than 16.5 L**. Example at A525 1.20: 19.2 ÷ 1.20 = 16.0 L.

7.5.8 Weigh that volume into CV-02 (± 0.1 kg, 1 kg = 1 L).

7.5.9 Cover CV-02 and let it stand overnight in Room 118 to reach 18–25 °C.

7.5.10 Return the surplus colloid, about 2 L, to 2–8 °C. Send it to GR-2 when the lot is released.

##### 7.6 Start of shift

7.6.1 Clear BS-9, WB-3, FB-6, 2B11 and all 500 mL bottles from the room.

7.6.2 Check AZ-1 with pH paper. It shall be pH 9 to 10.

7.6.3 Check that AZ-1 has room for at least 22 L.

7.6.4 Look over each CF-12 bottle for crazing. Set aside any that is crazed.

7.6.5 Check the bottle log. A bottle shall have not more than 146 runs and be in service less than 24 months (set B-12: until 21 October 2028).

7.6.6 Check that the PH-06 electrode is less than 6 months old.

7.6.7 Calibrate PH-06 with pH 7.00 and pH 10.00 buffers.

7.6.8 Read the pH 10.00 buffer again. It shall read 9.95–10.05.

7.6.9 Set CF-12 to 20 °C and let it reach temperature.

7.6.10 Check that the colloid is at 18–25 °C.

7.6.11 **Hold point.** Start 7.7 only if it is not later than 35 min after shift start. If it is later, go to line R-08.

##### 7.7 pH adjustment

> **WARNING.** Carbonate added fast makes blue specks and loses the lot. Add it into the vortex, never in one pour. Gold fouls the electrode and makes it read low. Do not lower the electrode into CV-02.

7.7.1 Stir CV-02 at 250 rpm.

7.7.2 Add 0.2 M K2CO3 (CH-1166) into the vortex at not more than 2 mL/min.

7.7.3 After each 5 mL, stop and wait 1 min.

7.7.4 Draw 10 mL into a clean tube.

7.7.5 Read the pH of that portion on PH-06.

7.7.6 Rinse the electrode with purified water at once after each reading.

7.7.7 Put the portion in GR-2. Do not return it to CV-02.

7.7.8 From pH 8.5, add 1 mL at a time.

7.7.9 Stop at pH 8.80. The range is 8.65–8.95.

7.7.10 Check the last portion with pH paper. Paper and meter shall agree within 0.5.

7.7.11 Record the pH, the carbonate volume and the time.

7.7.12 Add antibody within 30 min (7.8).

##### 7.8 Conjugation and block

7.8.1 Work out the antibody volume: **mL = 6.0 × colloid A525 × colloid L ÷ antibody mg/mL**. Example: 6.0 × 1.20 × 16.0 ÷ 4.0 = 28.8 mL (115.2 mg).

7.8.2 Work out the limits with 5.8 and with 6.2 in place of 6.0. Example: 27.8 mL and 29.8 mL.

7.8.3 Check that the time is not later than 1 h 00 min after shift start.

7.8.4 With the stirrer at 250 rpm, add the antibody into the vortex in 20 s (≤ 30 s).

7.8.5 **Write down the clock time. The filed 10 hours start now.**

7.8.6 Fill in the clock times in Table 2.

7.8.7 Turn the stirrer to 150 rpm and stir for 60 min (55–65 min).

7.8.8 At 45 min, take 1.0 mL into a cuvette.

7.8.9 Add 100 µL of 10 % NaCl and mix.

7.8.10 Wait 10 min.

7.8.11 Read A525 and A650. The ratio A650/A525 shall be ≤ 0.110. A good lot reads about 0.084. **This test finds gross under-dosing only. It does not prove the load.** The volume in 7.8.1 does that.

> **WARNING.** BS-10 contains sodium azide. From here the batch shall be kept away from acid and out of GR-2.

7.8.12 At 60 min, add BS-10: **25.6 mL × colloid L** (± 10 mL). Example: 25.6 × 16.0 = 410 mL.

7.8.13 Stir at 150 rpm for 45 min (40–50 min).

**Table 2. Conjugate day, time from first antibody (h:min)**


… (the rest is in the original file)
