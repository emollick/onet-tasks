# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TRP-4127\_Memo.docx

[Open the file](output/TRP-4127_Memo.docx) · Word document, 38 KB

**To:** Melissa Fox **Cc:** Joseph Yoshida, Bernice Hernandez **From:** Minh **Date:** February 18, 2026

**Re:** Job 26-0187, TRP-4127 Rev D bearing carriers, program check

##### The answer

- **None of the four programs can run as posted.** All four go back to Beverly.

- **Pc 1 is not scrap, but hold it.** It does not go on M3 tomorrow. It needs rework on L2 first, and a decision from Joseph.

- **No wear offsets.** The seal bore and pilot are good. It isn’t Kai, and on those two it isn’t the program either.

##### Why the two rejects are good

Note 7 adds .0010–.0012 of nickel per surface, and print sizes apply after plating. Pc 1 was measured bare. After plating, the seal bore goes from 2.8373 to 2.8351 (limit 2.834–2.836) and the pilot from 5.9966 to 5.9988 (limit 5.998–6.000).

The same math fails two that were passed. **The bearing bore finishes at 4.3293, .0014 too small for the bearing.** The O-ring groove finishes .0011 too narrow.

##### What’s wrong, by op

| **Op** | **Run?** | **What has to change**                                                                                                                                     |
|--------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10     | **No**   | Bearing bore has no plating allowance.                                                                                                                     |
| 20     | **No**   | O-ring groove too narrow. 2-1/2 NPT thread has the wrong taper.                                                                                            |
| 30     | **No**   | **Jackscrew drill crashes through the hub.** Dowels are mirrored, which scraps the part. Guard screw tap feed is wrong. Cover screw holes are too shallow. |
| 40     | **No**   | Makes one port. Rev D calls for two.                                                                                                                       |

Kai fixes one thing at the control, for ops 10 and 20: T2 nose radius on the L2 offset page, .0312 to .0156.

##### Pc 1

The bearing bore, O-ring groove and NPT thread all have metal left and can be recut: bore to 4.3336, groove to .1917, thread to the right taper. The thread is the risky one, because it has to be picked up again. Do all three before op 30, while the flange is still round to hold and indicate.

**Joseph, I need a decision from you:** the wrong T2 radius cut the hub fillet at about R.108 finished, and the print minimum is .115. That’s calculated; Bernice, please gage it. Accept it as is, or we try a tight recut?

##### Wear offsets

Kai should leave them alone. Dialing those two to print size finishes the seal bore near 2.833 and the pilot near 6.001, both out. An offset can’t fix the bearing bore either, because the same tool and pass cut the seal bore.

Bernice, please check the next five to the “Limits before plating” column in the Excel file, so good parts don’t get rejected and bad ones don’t get passed.

##### Keeping Monday and March 6

- **Monday holds** for op 10 if Beverly has O4121 fixed by Friday and Kai has changed the T2 radius. O4122 is needed right behind it.

- **The NPT plug gage is out until Wed 2-25.** Borrow one, or don’t break down op 20 until it’s back.

- **All six must make the Fri 2-27 plater pickup.** Five working days puts them back on March 6 itself, with final inspection still to do. Melissa, please ask the plater for a faster turn.

## TRP-4127\_Program\_Check.xlsx

[Open the file](output/TRP-4127_Program_Check.xlsx) · Excel workbook, 20 KB

**Sheet: Every dimension**

| TRP-4127 Rev D: every print dimension against the posted code |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-0187. 76 lines: 64 good, 12 not good. Programs and offsets as punched out 2-17-26. Nothing in the programs was changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plating (note 7) is .0010–.0012 per surface and print sizes apply after plating. "Finished part" uses .0011 per surface. Good / not good was checked at both .0010 and .0012. Check parts coming off L2 and M3 to "Limits before plating". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Predicted sizes assume tools touched off as the setup sheets say. Each line is judged on its own, as if the program got that far. T2 diameters include the -.0003 wear on the offset page. Inches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Print sheet | Dimension or hole | Print wants | Finished limits | Limits before plating | Program | Block | Tool | Program cuts (before plating) | Plating adds | Finished part | Good? | Pc 1 measured 2‑17 | Pc 1 after plating | First piece sheet # |
| OP10  DRIVE END  (O4121, L2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Sh 1 | Hub length, hub face to flange | 2.250 | 2.2450 – 2.2550 | 2.2450 – 2.2550 | O4121 | N330, N100–N105 | T2 | 2.25 | 0 | 2.25 | GOOD | 2.2496 | 2.2496 | 2 |
| 2 | Sh 1 | Hub OD | 5.500 | 5.4950 – 5.5050 | 5.4930 – 5.5026 | O4121 | N85–N90 | T2 | 5.4997 | 0.0022 | 5.5019 | GOOD | 5.4996 | 5.5018 | 5 |
| 3 | Sh 1 | Hub OD chamfer | .06 X 45° | .045 – .075 | same | O4121 | N80–N85 | T2 | .069 | under .001 | .069 | GOOD | — | — | — |
| 4 | Sh 1 | Cone start from hub face | 1.95 | 1.935 – 1.965 | 1.934 – 1.964 | O4121 | N90–N95 | T2 | 1.9386 | 0.0008 | 1.9394 | GOOD | — | — | — |
| 5 | Sh 3 F | Hub cone angle | 30° | 29° – 31° | same | O4121 | N90–N95 | T2 | 30.0° | none | 30.0° | GOOD | Visual | — | 24 |
| 6 | Sh 3 F | Hub / flange fillet | R.125 ±.010 | .1150 – .1350 | .1162 – .1360 | O4121 | N100 (cut by N350–N355) | T2 | 0.1094 | -0.0011 | 0.1083 | NOT GOOD | Visual | .108 (calc.) | 25 |
| 7 | Sh 1 | Bearing bore | Ø110 H7 | 4.3307 – 4.3321 | 4.3331 – 4.3341 | O4121 | N235–N240 | T8 | 4.3314 | -0.0022 | 4.3292 | NOT GOOD | 4.3315 | 4.3293 | 7 |
| 8 | Sh 1 | Bearing bore chamfer | .03 X 45° | .015 – .045 | same | O4121 | N230–N235 | T8 | 0.03 | under .001 | 0.03 | GOOD | — | — | — |
| 9 | Sh 1 | Bearing bore depth | 1.500 ±.003 | 1.4970 – 1.5030 | 1.4970 – 1.5030 | O4121 | N240–N245 | T8 | 1.5 | 0 | 1.5 | GOOD | 1.5002 | 1.5002 | 8 |
| 10 | Sh 1 | Runout, bearing bore to A-B | .002 | .002 max | same | Setup | OP20 indicate | — | Setup | none | .0007 | GOOD | 0.0007 | 0.0007 | 9 |
| 11 | Sh 1 | Cavity diameter | Ø3.875 | 3.8700 – 3.8800 | 3.8724 – 3.8820 | O4121 | N245–N250 | T8 | 3.875 | -0.0022 | 3.8728 | GOOD | 3.8752 | 3.873 | 10 |
| 12 | Sh 1 | Cavity depth | 1.875 | 1.8700 – 1.8800 | 1.8700 – 1.8800 | O4121 | N250–N255 | T8 | 1.875 | 0 | 1.875 | GOOD | 1.8748 | 1.8748 | 11 |
| 13 | Sh 1 | Seal bore | Ø2.835 ±.001 | 2.8340 – 2.8360 | 2.8364 – 2.8380 | O4121 | N260–N265 | T8 | 2.8372 | -0.0022 | 2.835 | GOOD | 2.8373 | 2.8351 | 12 |
| 14 | Sh 1 | Seal bore chamfer | .03 X 45° | .015 – .045 | same | O4121 | N255–N260 | T8 | 0.03 | under .001 | 0.03 | GOOD | — | — | — |
| 15 | Sh 1 | Seal bore depth from hub face | 2.275 | 2.2700 – 2.2800 | 2.2700 – 2.2800 | O4121 | N265–N270 | T8 | 2.275 | 0 | 2.275 | GOOD | 2.2753 | 2.2753 | 13 |
| 16 | Sh 1 | Thru bore | Ø2.250 THRU | 2.2450 – 2.2550 | 2.2474 – 2.2570 | O4121 | N275–N280 | T8 | 2.25 | -0.0022 | 2.2478 | GOOD | 2.2504 | 2.2482 | 14 |
| 17 | Sh 3 D | Ring groove width | .1635 +.0050/-.0000 | .1635 – .1685 | .1659 – .1705 | O4121 | N460, N475, N485 | T7 | 0.168 | -0.0022 | 0.1658 | GOOD | 0.1681 | 0.1659 | 15 |
| 18 | Sh 3 D | Ring groove diameter | Ø4.488 | 4.4830 – 4.4930 | 4.4854 – 4.4950 | O4121 | N480–N485 | T7 | 4.4902 | -0.0022 | 4.488 | GOOD | 4.4901 | 4.4879 | 16 |
| 19 | Sh 3 D | Ring groove, hub face to far wall | .432 ±.003 | .4290 – .4350 | .4290 – .4350 | O4121 | N460, N485 | T7 | 0.432 | 0 | 0.432 | GOOD | 0.4321 | 0.4321 | 17 |
| OP20  PUMP END  (O4122, L2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | Sh 1 | Overall length | 3.750 | 3.7450 – 3.7550 | 3.7430 – 3.7526 | O4122 | N240–N245 | T2 | 3.75 | 0.0022 | 3.7522 | GOOD | 3.7503 | 3.7525 | 1 |
| 21 | Sh 1 | Flange thickness | 1.000 | .9950 – 1.0050 | .9930 – 1.0026 | O4122 | N90–N95 | T2 | 1 | 0.0022 | 1.0022 | GOOD | 1.0005 | 1.0027 | 3 |
| 22 | Sh 1 | Pilot length | .500 | .4950 – .5050 | .4950 – .5050 | O4122 | N90–N95 | T2 | 0.5 | 0 | 0.5 | GOOD | 0.5001 | 0.5001 | 4 |
| 23 | Sh 1 | Pilot OD (datum B) | Ø6.0000 +.0000/-.0020 | 5.9980 – 6.0000 | 5.9960 – 5.9976 | O4122 | N85–N90 | T2 | 5.9965 | 0.0022 | 5.9987 | GOOD | 5.9966 | 5.9988 | 18 |
| 24 | Sh 3 E | Pilot lead | 20° X .12 | .105 – .135; 19° – 21° | .104 – .134 | O4122 | N80–N85 | T2 | .133 at 20° | 0.0009 | .134 at 20° | GOOD | .13 | .131 | 22 |
| 25 | Sh 3 E | Pilot corner radius | R.02 MAX | .020 max | same | O4122 | N90–N95 | T2 | 0.0156 | -0.0011 | 0.0145 | GOOD | Visual | — | 23 |
| 26 | Sh 1 | Flange OD | Ø9.000 | 8.9950 – 9.0050 | 8.9930 – 9.0026 | O4122 | N100–N105 | T2 | 8.9997 | 0.0022 | 9.0019 | GOOD | 8.9998 | 9.002 | 6 |
| 27 | Sh 1 | Flange chamfer, pump side (1 of 2) | .03 X 45° | .015 – .045 | same | O4122 | N95–N100 | T2 | .039 | under .001 | .039 | GOOD | — | — | — |
| 28 | Sh 1 | Flange chamfer, drive side (2 of 2) | .03 X 45° | .015 – .045 | same | O4121 | N105–N110 | T2 | .039 | under .001 | .039 | GOOD | — | — | — |
| 29 | Sh 3 E | O-ring groove diameter | Ø5.776 ±.003 | 5.7730 – 5.7790 | 5.7710 – 5.7766 | O4122 | N390–N395 | T4 | 5.7738 | 0.0022 | 5.776 | GOOD | 5.7739 | 5.7761 | 19 |
| 30 | Sh 3 E | O-ring groove width | .187 +.005/-.000 | .1870 – .1920 | .1894 – .1940 | O4122 | N370, N385, N395 | T4 | 0.188 | -0.0022 | 0.1858 | NOT GOOD | 0.1881 | 0.1859 | 20 |
| 31 | Sh 3 E | O-ring groove location from pilot face | .150 | .1450 – .1550 | .1430 – .1526 | O4122 | N370 | T4 | 0.15 | 0.0022 | 0.1522 | GOOD | 0.1499 | 0.1521 | 21 |
| 32 | Sh 1, 3 G | 2-1/2 - 8 NPT thread | 2-1/2 - 8 NPT | L1 plug flush ±1 turn | same (masked) | O4122 | N450 | T10 | Taper .049 in/in on dia | masked | Taper .049 in/in; should be .0625 | NOT GOOD | N/C | — | 26 |
| 33 | Sh 3 G | Taper bore before threading | 3/4 in/ft (NPT) | per B1.20.1 | same (masked) | O4122 | N180–N185 | T8 | 2.6621 at face | masked | 2.6621 at face | GOOD | — | — | — |
| 34 | Sh 3 G | Bore behind thread | Ø2.593 | 2.5880 – 2.5980 | 2.5904 – 2.6000 | O4122 | N185–N190 | T8 | 2.5934 | -0.0022 | 2.5912 | GOOD | 2.593 | 2.5908 | 27 |
| 35 | Sh 3 G | Thread length | 1.10 | 1.085 – 1.115 | same | O4122 | N450 | T10 | 1.1 | masked | 1.1 | GOOD | — | — | — |
| 36 | Sh 3 G | Depth to shoulder | 1.30 | 1.285 – 1.315 | same | O4122 | N190–N195 | T8 | 1.3 | none | 1.3 | GOOD | — | — | — |
| 37 | Sh 3 G | Mouth csk | Ø2.88 X 90° | 2.865 – 2.895 | same | O4122 | N175–N180 | T8 | 2.88 | under .001 | 2.88 | GOOD | 2.88 | 2.88 | 28 |
| FINISH AND GENERAL NOTES  (lathe) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 | Sh 3 | Finish, bearing bore | 32 RMS | 32 max | same | O4121 | N410 | T8 | about 20 | — | about 20 | GOOD | 22 | — | 29 |
| 39 | Sh 3 | Finish, pilot | 63 RMS | 63 max | same | O4122 | N265 | T2 | about 56 | — | about 56 | GOOD | 48 | — | 30 |
| 40 | Sh 3 | Finish, seal bore | 63 RMS | 63 max | same | O4121 | N410 | T8 | about 20 | — | about 20 | GOOD | — | — | — |
| 41 | Sh 1 n.3 | Finish, all other surfaces | 125 RMS | 125 max | same | All | All finish passes | All | under 125 | — | under 125 | GOOD | — | — | — |
| 42 | Sh 1 n.4 | Break sharp edges | .005–.020 | .005 – .020 | same | OP50 | Bench | — | By hand | — | By hand | GOOD | — | — | — |
| OP30  FLANGE AND HUB FACE  (O4123, M3).  Print looks at the pump end. Machine looks at the hub end. So machine X = print X with the sign flipped. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 43 | Sh 2 | Flat, from pilot axis (datum C) | 4.250 | 4.2450 – 4.2550 | 4.2440 – 4.2538 | O4123 | N125–N130 | T1 | 4.25 | 0.0011 | 4.2511 | GOOD | — | — | — |
| 44 | Sh 2 | B1  bolt hole | Ø.562 THRU at<br>X+3.6378 Y+1.5068 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N205, drill N350, repeat 3, spotface N810 | T2, T3, T4 | Ø.5625 at machine<br>X‑3.6378 Y+1.5068 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |
| 45 | Sh 2 | B2  bolt hole | Ø.562 THRU at<br>X+1.5068 Y+3.6378 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N200, drill N350, repeat 2, spotface N800 | T2, T3, T4 | Ø.5625 at machine<br>X‑1.5068 Y+3.6378 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |
| 46 | Sh 2 | B3  bolt hole | Ø.562 THRU at<br>X‑1.5068 Y+3.6378 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N195, drill N350, repeat 1, spotface N790 | T2, T3, T4 | Ø.5625 at machine<br>X+1.5068 Y+3.6378 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |
| 47 | Sh 2 | B4  bolt hole | Ø.562 THRU at<br>X‑3.6378 Y+1.5068 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N190, drill N345, spotface N780 | T2, T3, T4 | Ø.5625 at machine<br>X+3.6378 Y+1.5068 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |
| 48 | Sh 2 | B5  bolt hole | Ø.562 THRU at<br>X‑3.6378 Y‑1.5068 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N225, drill N350, repeat 7, spotface N850 | T2, T3, T4 | Ø.5625 at machine<br>X+3.6378 Y‑1.5068 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |
| 49 | Sh 2 | B6  bolt hole | Ø.562 THRU at<br>X‑1.5068 Y‑3.6378 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N220, drill N350, repeat 6, spotface N840 | T2, T3, T4 | Ø.5625 at machine<br>X+1.5068 Y‑3.6378 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |
| 50 | Sh 2 | B7  bolt hole | Ø.562 THRU at<br>X+1.5068 Y‑3.6378 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N215, drill N350, repeat 5, spotface N830 | T2, T3, T4 | Ø.5625 at machine<br>X‑1.5068 Y‑3.6378 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |
| 51 | Sh 2 | B8  bolt hole | Ø.562 THRU at<br>X+3.6378 Y‑1.5068 | .557 – .567<br>pos. Ø.014 M | .5594 – .5690 | O4123 | Spot N210, drill N350, repeat 4, spotface N820 | T2, T3, T4 | Ø.5625 at machine<br>X‑3.6378 Y‑1.5068 | -0.0022 | Ø.5603, on location | GOOD | — | — | — |

… (26 more rows and more columns in the original file)

**Sheet: Problems**

| TRP-4127 Rev D: the problems only |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 9 problems: 8 go back to Beverly, 1 is an entry Kai can fix at the control. Leave every wear offset where it is. |   |   |   |   |   |   |   |   |   |
| # | Program | Block | What | What it says | What it should say | What happens if it runs | Who fixes it | Can Kai fix it with an offset? | Pc 1 |
| 1 | O4121 | N230<br>N235 | Bearing bore | N230 X4.3914<br>N235 X4.3314 Z-.03 | N230 X4.3936<br>N235 X4.3336 Z-.03 | Finishes 4.3292 after plating. Low limit is 4.3307. The bearing won't go in. | BEVERLY | No. T8 cuts this bore and the seal bore in the same pass. A wear offset that fixes one ruins the other. | BAD, can be saved. Open the bore from 4.3315 to 4.3336 (4.3331–4.3341). Leave the seal bore alone. |
| 2 | L2 offset page<br>(O4121 and O4122) | G 002, R<br>Used at O4121 N350–N355, O4122 N260–N265 | T2 nose radius | R .0312 | R .0156 | Hub fillet cuts R.109, finishes R.108. Low limit is .115. Also makes every T2 chamfer, the cone and the pilot lead bigger. Diameters and faces don't move. | KAI,<br>AT CONTROL | Yes. Geometry page, offset 002, R column. Check the insert says DNMG-431 first. Don't change the insert. | BAD on the fillet (calculated, so gage it). Metal is already gone. Joseph decides. If he won't accept it, a recut at R.117 with the flange face .004 deeper still holds hub length (2.2534), but it's tight. |
| 3 | O4122 | N385 | O-ring groove width | N385 Z-.338 | N385 Z-.3417 | Cuts .188, finishes .1858. Low limit is .187. | BEVERLY | No. An offset moves the whole groove. It can't change the width. | BAD, can be saved. Take .0036 off the flange-side wall, to .1917 wide (.1894–.1940). |
| 4 | O4122 | N450 | 2-1/2 - 8 NPT taper | N450 G76 X2.7934 Z-1.1 R.0344 … | N450 G76 X2.7934 Z-1.1 R.0438 …<br>(rest of the block stays) | R was figured over the 1.10 thread. The tool starts at Z.3, so it travels 1.40, and 1.40 / 32 = .0438. Mouth comes out .0147 small. L1 plug stands out about 1.9 turns; limit is 1. | BEVERLY | No. An X offset moves the whole thread. It can't change the taper. | BAD, can be saved. Pick up the thread and recut it at the right taper. Don't just rerun O4122: it won't line up with the old thread. |
| 5 | O4123 | N410 | Jackscrew drill: CRASH | N410 G99 G83 X3.9375 Y0 … | N410 G98 G83 X3.9375 Y0 …<br>(rest of the block stays) | After the first hole the drill only comes up to Z-2.15. N415 then rapids it across at Y0, straight through the hub. G98 brings it up to Z.5, over the top. | BEVERLY | No. | Not run yet. |
| 6 | O4123 | N250, N255<br>N650, N660, N665<br>N710, N720, N725 | Dowels, wrong place | N250, N650, N660, N710, N720:<br>X2.7842 Y2.7842<br>N255, N665, N725:<br>X-2.7842 Y-2.7842 | N250, N650, N660, N710, N720:<br>X-2.7842 Y2.7842<br>N255, N665, N725:<br>X2.7842 Y-2.7842 | Print is seen from the pump end; the part is drilled hub up. X has to flip. Guard screws were flipped, dowels weren't. Scraps the part: note 8 says the pattern isn't reversible. | BEVERLY | No. A work offset would move every hole. | Not run yet. |
| 7 | O4123 | N600 | Guard screw tap feed | N600 … F22.22 | N600 … F16.67 | Spindle is 300 RPM (N595), and 300 / 18 = 16.67. F22.22 is the feed for 400 RPM. Breaks the tap or strips both holes. | BEVERLY | No. | Not run yet. |
| 8 | O4123 | N915 | Cover screw drill depth | N915 … Z-.75 … | N915 … Z-.83 … | Gives .690 full diameter. Print wants .75 minimum. Z-.83 gives .770. | BEVERLY | Would work (H11 wear -.080), but the program is going back anyway. Fix it there. | Not run yet. |
| 9 | O4124 | After N40, N95, N150, N210 | Second port missing | Port cycles at A0 only | Same four cycles again at A180.<br>Retract to Z home (G91 G28 Z0) before turning the 4th axis.<br>Back to A0 at the end. | Rev D calls for 2 ports, 180° apart. Program makes 1. Z home matters because the flange swings 4.5 and the program only clears to Z4. | BEVERLY | No. | Not run yet. |
