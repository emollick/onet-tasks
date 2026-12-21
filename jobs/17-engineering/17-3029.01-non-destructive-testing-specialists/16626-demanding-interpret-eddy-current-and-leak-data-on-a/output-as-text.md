# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SC-2\_memo\_26-1187.docx

[Open the file](output/SC-2_memo_26-1187.docx) · Word document, 341 KB

**MEMO**

**To:** Debra Herrera, NDT Manager **From:** Mary Gomez **Date:** November 16, 2026

**Subject:** SC-2 condenser, Bermuda Hundred Paperboard, job 26-1187: what the test data show

**Short answer.** River water is getting in at two places: a hole in tube R16-C21 and a leaking joint at the front end of R04-C06. Neither is a river-side pit, so our results do not support the \$86,000 acid clean as the fix for this leak. The hole started on the steam side, in the air cooler section at the lower right of the bundle, most likely by ammonia. The same damage is not on the left side. The tubes to pull are **R16-C21** and **R11-C13**.

##### What is happening to the bundle

I went back through the raw eddy current on all 64 pulls, which turn out to be 62 different tubes, and put it together with the helium, IRIS and videoscope results. There are three separate problems. The other 41 tubes have no wall loss we could measure.

| **Problem**                                                         | **Where**                                                     | **How bad**                                                                                    | **Cause**                                                                             | **How sure**                                   |
|---------------------------------------------------------------------|---------------------------------------------------------------|------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|------------------------------------------------|
| **Grooves on the outside** of the tube, right at the support plates | Air cooler (R13-R18, C18-C23), at S2 and S3, once at S4       | 8 of the 10 tubes we tested there, 14 grooves, 32% to 100% of wall. None in the other 52 tubes | Ammonia attack                                                                        | Grooves: high. Ammonia: likely, lab to confirm |
| **Smooth wear on the outside**                                      | Left edge, C01, R05 to R09, about 72 to 92 in. from the front | 5 tubes, 22% to 38%. Deepest is R06-C01                                                        | Water and steam from the HP heater drip inlet, N7, centered at 82 in., with no baffle | High                                           |
| **Pits on the inside**                                              | Scattered, both passes, both sides                            | 8 tubes, one pit each, 30% to 73%. Deepest is R08-C16                                          | Corrosion under river deposits. There was a nodule at all four we looked at           | Pits: high. Cause: medium                      |

(picture)

**Why ammonia.** Leilani's own history fits. The amine feed went up in April 2025, and ammonia in the condensate went from 0.2 to 0.9 ppm. The air cooler is where ammonia collects, because all the air is drawn off through it. The 60 ppm in the vacuum pump drain shows that. Air in-leakage of 14 scfm against a normal 4 brings in the oxygen that the attack needs. Admiralty brass is sensitive to this, and it shows up where condensate runs down the support plates onto the tubes. Both tubes plugged in September 2025 (R15-C20, R17-C22) are in the same section, though nobody looked into why they failed.

##### How the water is getting in

- **R16-C21, a hole through the wall** 67.7 in. from the front, at the front face of support S3. With the tube filled with helium and stoppered, helium came through the wall. Both end joints were tight. Eddy current puts a full-depth groove at S3, and a second one, 60% deep, at S2.

- **R04-C06, the rolled joint at the front tubesheet.** Here the tube is sound and helium went in around its front end. The helium signal was about one-seventh of the other. The path is outside the tube, so a plug in the bore may not stop it. Kathleen should know that before she writes the repair.

R11-C13 and R08-C16, the two Jordan thought could be through, are inside pits of about 55% and 73%. Each was held full of helium for three minutes with no leak. His readings came out too deep because the instrument setup shifted over lunch and the morning calibration no longer applied.

##### Does this support the acid clean?

No. I would tell Leilani not to buy it this outage on the strength of our data.

- It would not stop either leak, and it would not touch the ammonia damage, which is on the other side of the tube wall. That damage would carry on after restart.

- The September 2025 plugs came ten months before the July 2026 biocide change. That change cannot explain them.

- Acid could open the deeper inside pits, some of which have about a quarter to a half of the wall left.

The vendor is right about one thing. There are pits under deposits on the river side, and they need dealing with. We cannot date them, so we cannot say whether the July change matters. Brushing the tubes would take the deposits off without acid. Whether to go back to chlorine is a separate question that our tests do not answer. The spending that fits the main problem is on the amine feed and the air leak, with her water chemist.

##### Are both sides going?

No. The log says the cart was moved at supper. The support spacing in the raw data shows it went to the return end, and the two plugs Jordan ran into that evening match the drawing only if left and right are swapped. So the evening tubes were numbered from the back. The "left side" supports Jordan saw in the evening are the same right-side area he saw in the morning. The left side does have its own damage, the N7 wear, but it is limited to the outer column in the tubes we tested. I see no case yet for a retube. That should wait for the other air cooler tubes.

**Tube numbers.** None of the evening tube numbers match the drawing. His R16-C04 is R16-C21. Nobody should plug or pull from the truck log. The workbook has the right number for all 64 pulls.

##### What our testing does not tell us

- **Most of the bundle.** We tested 62 of the 476 tubes in service. In the air cooler, 24 of 34 have not been tested. With 8 of 10 grooved, expect more.

- **Cracks.** Ammonia can also crack brass around the tube, and our probe is nearly blind to that. It also cannot see well in the last inch or so at each tubesheet.

- **How fast.** This is one inspection. If the N7 wear began when the line was added in February 2024, R06-C01 is losing about 14% of wall a year. I have no rate for the grooves or pits.

- **Small leaks near the big one,** which R16-C21 could have masked. Nor did we find the air leak. These two leaks pass water in service, not air, and helium was sprayed only at the tubesheets.

- **Exact depth.** Depths are good to roughly 5 to 12% of wall. IRIS agrees within 2% on five spots, after I corrected it from the steel sound velocity to brass.

##### What else to test before the 21st, in this order

1.  **The other 24 air cooler tubes,** full length, same probe, read for grooves hidden at the supports. Then a rotating or array probe at all four supports on all 34, to look for cracks.

2.  **Around N7:** the rest of C01 down to R12 (R01 to R04, R11, R12) and C02 at R05, R06, R08 and R09. With the 24 above that is 34 pulls, about four hours at Tuesday's pace.

3.  **Helium again on both tubesheets** once R16-C21 is pulled and closed off and R04-C06 is repaired. Hotwell sodium back under 3 ppb after restart is the final proof.

4.  **Helium around the shell,** LP glands and air lines, to find the air leak.

5.  **If time allows,** brush and test more tubes for inside pits, and look at N7 from inside the shell.

##### Which two tubes to pull on Tuesday

|                                  | **R16-C21**                                                                                                                                                                                         | **R11-C13**                                                                                                                                                                                        |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Why this one**                 | It is the leak, and it has the groove at two supports. It tests the ammonia answer.                                                                                                                 | It tests the vendor's answer. It has a nodule over a pit, and it is one Leilani was told could be through. The log does not say it was brushed. R08-C16 is deeper, but its nodule was brushed off. |
| **Length needed**                | Front 75 in. at least, to take in S2 and S3                                                                                                                                                         | Front 88 in. at least                                                                                                                                                                              |
| **Handling**                     | Mark the top and the front end. Pull slowly: it may part at S3. Keep both pieces. Do not rinse, because ammonia residue washes off.                                                                 | Mark the top and the front end. Cap the ends. Do not blow out, brush or rinse.                                                                                                                     |
| **If I am right, the lab finds** | A hole at 67.7 in. that started on the outside, in a groove where the plate face sat. A second groove at 44.4 in., about 60% deep. Clean inside. Copper-ammonia corrosion product, possibly cracks. | One pit at 81.6 in. on the bottom, started inside under the nodule, about 55% deep and not through. Outside sound.                                                                                 |
| **I am wrong if**                | The hole started inside, or there is no sign of ammonia.                                                                                                                                            | The pit is through, or it started outside.                                                                                                                                                         |
| **Backup**                       | R14-C19, same grooves, confirmed by IRIS                                                                                                                                                            | R19-C05, pit at 33 in. with its nodule seen                                                                                                                                                        |

Leilani's noon decision does not need to wait for the lab. The case against the clean this outage rests on where the leaks are, and helium has already settled that. I left out a C01 tube because the position opposite N7 and the IRIS already explain that wear. Accept or reject calls are left to Kathleen. Depths, changed calls and calibration are in the workbook, SC-2_tube_findings_26-1187.xlsx.

## SC-2\_tube\_findings\_26-1187.xlsx

[Open the file](output/SC-2_tube_findings_26-1187.xlsx) · Excel workbook, 317 KB

**Sheet: 1 Wall loss and leaks**

| SC-2 wall loss and leaks, job 26-1187 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tube numbers and supports are per SC2-101 Rev D. Inches are from the inside face of the front tubesheet, the same zero the drawing uses. Add about 1 in. if you measure from the tube end in the front waterbox. Position is good to about 0.5 in. |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth is maximum depth in percent of the 0.049 in. wall. The ± column is my judgment from the cal runs and the IRIS comparison. It is not a qualified sizing tolerance. No accept or reject calls are made here. |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 lines: 27 places with wall loss in 21 tubes, and 1 leaking joint. "Truck-log number" is what the field log calls the tube. Do not use it to find or plug a tube. |   |   |   |   |   |   |   |   |   |   |   |   |
| "No leak found" means nothing showed there when helium was sprayed across the whole tubesheet with tubes open. Of these tubes, only R16-C21, R04-C06, R11-C13 and R08-C16 were tested one at a time with the bore filled. A small leak close to R16-C21 could have been masked. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tube (SC2-101) | Inches from front tubesheet | Nearest support | ID or OD | Depth, % of wall | ± % of wall | What it is | Leaking? | How sure | Basis and remarks | ET record | Truck-log number |
| 1 | R16-C21 | 67.7 | S3, front face of plate | OD | 100 | - | Hole through the wall from an outside groove at the plate face | YES, wall leak | High. ET and helium agree | Helium 3.3E-05 with the bore filled through a stopper. Both end joints tight. Mix phase matches the through hole. The bobbin cannot tell whether there is cracking in or beside it. | 056 | R16-C04 |
| 2 | R16-C21 | 44.4 | S2, return face of plate | OD | 60 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Second groove in the leaking tube. | 056 | R16-C04 |
| 3 | R04-C06 | 0 | Front tubesheet joint | Joint | No wall loss | - | Leak between the tube and the front tubesheet (rolled joint) | YES, joint leak | High. Helium located it. ET and videoscope found the tube sound | Helium 4.2E-06 at the front face with the tube stoppered, repeated twice at 4.2 and 4.4. Nothing with the bore filled for 3 minutes, nothing at the return face. The leak path is outside the tube, so a plug in the bore may not stop it. Roll condition was not inspected. | 003 | R04-C06 |
| 4 | R13-C21 | 43.6 | S2, front face of plate | OD | 48 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Not called in the field. | 025 | R13-C21 |
| 5 | R13-C21 | 68.3 | S3, return face of plate | OD | 63 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | This is Jordan's distorted support. | 025 | R13-C21 |
| 6 | R13-C21 | 95.6 | S4, front face of plate | OD | 32 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Only groove found at S4. Not called in the field. | 025 | R13-C21 |
| 7 | R14-C19 | 44.4 | S2, return face of plate | OD | 41 | 7 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High. Two ET passes and IRIS agree | Records 015 and 052 are the same tube from opposite ends. IRIS 42% after velocity correction. | 015, 052 | R14-C19, R14-C06 |
| 8 | R14-C19 | 67.6 | S3, front face of plate | OD | 55 | 7 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High. Two ET passes and IRIS agree | Records 015 and 052 are the same tube from opposite ends. IRIS 54% after velocity correction. | 015, 052 | R14-C19, R14-C06 |
| 9 | R14-C23 | 43.6 | S2, front face of plate | OD | 39 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Hidden under the plate signal on the 13 kHz strip. Clear in the mix. | 053 | R14-C02 |
| 10 | R15-C22 | 44.4 | S2, return face of plate | OD | 36 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Hidden under the plate signal on the 13 kHz strip. Clear in the mix. | 054 | R15-C03 |
| 11 | R15-C22 | 67.6 | S3, front face of plate | OD | 67 | 12 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | One of two grooves, one on each face of S3. Their signals partly overlap, so the depth is less certain. | 054 | R15-C03 |
| 12 | R15-C22 | 68.5 | S3, return face of plate | OD | 50 | 12 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | One of two grooves, one on each face of S3. Their signals partly overlap, so the depth is less certain. | 054 | R15-C03 |
| 13 | R16-C18 | 68.4 | S3, return face of plate | OD | 34 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Hidden under the plate signal on the 13 kHz strip. Clear in the mix. | 016 | R16-C18 |
| 14 | R17-C20 | 68.4 | S3, return face of plate | OD | 46 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Hidden under the plate signal on the 13 kHz strip. Clear in the mix. | 059 | R17-C05 |
| 15 | R18-C19 | 67.6 | S3, front face of plate | OD | 34 | 10 | Outside groove at the plate face, air cooler. Fits ammonia attack | No leak found | High that it is there, medium on depth | Hidden under the plate signal on the 13 kHz strip. Clear in the mix. | 061 | R18-C06 |
| 16 | R05-C01 | 81.3 | Mid-span S3 to S4 (S3 +14) | OD | 22 | 5 | Long smooth outside wear opposite the N7 drip inlet | No leak found | High. ET and IRIS agree | Runs from about 72 to 90 in. N7 centerline is at 82 in. Seen only on the absolute channel. IRIS 22% after velocity correction. | 006 | R05-C01 |
| 17 | R06-C01 | 81.8 | Mid-span S3 to S4 (S3 +14) | OD | 38 | 8 | Long smooth outside wear opposite the N7 drip inlet | No leak found | High that it is there, medium on depth | Runs from about 72 to 92 in. N7 centerline is at 82 in. Seen only on the absolute channel. Deepest of the five. No IRIS on this tube. | 039 | R06-C24 |
| 18 | R07-C01 | 81.8 | Mid-span S3 to S4 (S3 +14) | OD | 31 | 5 | Long smooth outside wear opposite the N7 drip inlet | No leak found | High. ET and IRIS agree | Runs from about 72 to 92 in. N7 centerline is at 82 in. Seen only on the absolute channel. IRIS 32% after velocity correction. Videoscope: inside clean. | 007 | R07-C01 |
| 19 | R08-C01 | 82.5 | Mid-span S3 to S4 (S3 +14) | OD | 27 | 8 | Long smooth outside wear opposite the N7 drip inlet | No leak found | High that it is there, medium on depth | Runs from about 73 to 92 in. N7 centerline is at 82 in. Seen only on the absolute channel. No IRIS on this tube. | 042 | R08-C24 |
| 20 | R09-C01 | 82.4 | Mid-span S3 to S4 (S3 +14) | OD | 26 | 8 | Long smooth outside wear opposite the N7 drip inlet | No leak found | High that it is there, medium on depth | Runs from about 73 to 92 in. N7 centerline is at 82 in. Seen only on the absolute channel. No IRIS on this tube. | 030 | R09-C01 |
| 21 | R06-C10 | 57 | S3 -11 | ID | 52 | 7 | Inside pit under a nodule, tube bottom | No leak found | High. Two ET passes and IRIS agree | Records 005 and 040 are the same tube from opposite ends. IRIS 50% after velocity correction. | 005, 040 | R06-C10, R06-C15 |
| 22 | R07-C22 | 75 | S3 +7 | ID | 63 | 10 | Inside pit | No leak found | High that it is an ID pit, medium on depth | No IRIS or videoscope on this pit. | 041 | R07-C03 |
| 23 | R08-C16 | 88 | S4 -8 | ID | 73 | 12 | Inside pit under a nodule, tube bottom | No, helium tested | High that it is an ID pit, medium on depth | Helium: bore filled 3 minutes, no response. IRIS lost signal here, so its NDD does not count. Small pit, and the ID curve is steep at this depth. 6.5 kHz reads about 69%. | 031 | R08-C16 |
| 24 | R10-C09 | 12 | S1 -8 | ID | 46 | 10 | Inside pit | No leak found | High that it is an ID pit, medium on depth | No IRIS or videoscope on this pit. | 046 | R10-C16 |
| 25 | R11-C13 | 81.6 | S3 +14 | ID | 55 | 10 | Inside pit under a nodule, tube bottom | No, helium tested | High that it is an ID pit, medium on depth | Helium: bore filled 3 minutes, no response. | 027 | R11-C13 |
| 26 | R12-C07 | 29.9 | S1 +10 | ID | 30 | 10 | Inside pit | No leak found | High that it is an ID pit, medium on depth | No IRIS or videoscope on this pit. | 026 | R12-C07 |
| 27 | R12-C14 | 20 | S1, under the plate | ID | 56 | 12 | Inside pit under the S1 plate | No leak found | High that it is an ID signal, medium on depth | This is Jordan's distorted support R12-C11, S4. It is not a groove: phase is on the ID side and it sits at mid-plate. | 048 | R12-C11 |
| 28 | R19-C05 | 33.1 | S2 -11 | ID | 37 | 10 | Inside pit, nodule seen at tube bottom | No leak found | High that it is an ID pit, medium on depth | Videoscope saw the nodule. The pit itself has not been seen. | 018 | R19-C05 |

**Sheet: 2 Not wall loss**

| Signals in the data that are not wall loss |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same tube numbers and zero as sheet 1. |   |   |   |   |   |   |   |   |
| No. | Tube (SC2-101) | Inches from front tubesheet | Nearest support | What it is | Why | How sure | ET record | Truck-log number |
| 1 | R01-C09 | 50.6 | S2 +7 | Dent (inward bump) | 13 kHz phase 178 deg, off the end of the OD depth curve, and near 180 deg at every frequency. 5.0 V. Top row, under the exhaust steam. | High | 001 | R01-C09 |
| 2 | R02-C17 | 58.1 | S3 -10 | Dent (inward bump) | 13 kHz phase 179 deg, 4.0 V. Videoscope saw a smooth bump about 1/2 in. long at 58 in. with no break in the surface. | High. Seen on videoscope | 034 | R02-C17 |
| 3 | R01-C18 | 31 | S1 +11 | Dent (inward bump) | 13 kHz phase 178 deg, 6.1 V. Same signature as the other two. Top row. | High | 035 | R01-C07 |
| 4 | R12-C03 | 36 | S2 -8 | Magnetic deposit or steel debris on the outside of the tube | Same phase as a carbon steel support at all three frequencies (88 deg at 13 kHz, 26 deg at 6.5 kHz), and the support mix removes about 86% of it. Videoscope: inside clean. A small OD loss, under about 20%, could hide beneath it. | High on type, medium on nothing beneath | 012 | R12-C03 |
| 5 | R18-C12 | 78 | S3 +10 | Magnetic deposit or steel debris on the outside of the tube | Same as R12-C03: support phase at all three frequencies, and the mix removes about 87% of it. Same limit on what could hide beneath. | High on type, medium on nothing beneath | 021 | R18-C12 |
| 6 | R20-C15 | 55.1 | S2 +11 | Magnetic deposit or steel debris on the outside of the tube | Same as R12-C03: support phase at all three frequencies, and the mix removes about 88% of it. Same limit on what could hide beneath. | High on type, medium on nothing beneath | 064 | R20-C10 |
| 7 | All tested tubes | 20, 44, 68, 96 | S1 to S4 | Carbon steel support plates | Average 6.4 V at 87 deg, 13 kHz. The mix leaves about 0.3 V at a clean plate. Smallest groove I called is about 0.7 V. | High | all | all |
| 8 | R16-C20 | - | - | Helium trace, not a leak | 8.0E-07 at 10:31, right after the R16-C21 hit, with a slow 38 s lag. None after a 5 minute pump down. Left over from R16-C21 next door. This tube was not eddy current tested. | High | none | none |

**Sheet: 3 Changed calls**

| Calls I would change, and why |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Jordan, reason A: wrong cal run. The instrument setup shifted over lunch, between records 019 (11:24) and 020 (12:48). Raw support angle jumps 14 deg at 13 kHz and the CALA2 hole moves by the same amount. Records 020 to 034 need CALA2. They were read on CALA1. |   |   |   |   |   |   |
| Jordan, reason B: mirrored tube numbers. From record 035 the cart was at the return end. Columns counted from the left there are 25 minus the drawing column, and supports and inches count from the wrong tubesheet. Support spacing in the raw data proves the direction (sheet 4). The two plugs he met … |   |   |   |   |   |   |
| Jordan, reason C: the 13 kHz strip alone cannot separate a groove from the plate, or a magnetic deposit from a pit, and it does not show long smooth wear. |   |   |   |   |   |   |
| Kavita: the IRIS was set to 0.2330 in/us, which is right for steel. C44300 is about 0.185. Sound wall therefore read 0.062 in. instead of 0.049, and loss came out too small (sheet 8). |   |   |   |   |   |   |
| Whose call | Record | Tube as called | Call as made | Tube (SC2-101) | Call now | Reason |
| Jordan | 001 | R01-C09 | OD 15%, S2 +6.5 | R01-C09 | Dent at 50.6 in. No wall loss | Phase 178 deg is off the OD curve at every frequency. |
| Jordan | 012 | R12-C03 | OD 45%, S1 +16.0 | R12-C03 | Magnetic deposit outside, 36.0 in. No wall loss measured | Reason C. Support phase at all three frequencies, and the mix removes it. |
| Jordan | 021 | R18-C12 | OD 30%, S3 +10.0 | R18-C12 | Magnetic deposit outside, 78.0 in. No wall loss measured | Reasons A and C. |
| Jordan | 025 | R13-C21 | Distorted support S3 | R13-C21 | Three OD grooves: S2 front face 48%, S3 return face 63%, S4 front face 32% | Reason C. The mix shows all three. |
| Jordan | 026 | R12-C07 | ID 60%, S1 +10.0 | R12-C07 | ID pit 30% at 29.9 in. | Reason A. Reading it on CALA1 gives about 60%, which is his number. |
| Jordan | 027 | R11-C13 | ID 98%, S3 +13.5, suspected leaker | R11-C13 | ID pit 55% at 81.6 in. No helium leak | Reason A. Reading it on CALA1 puts it at about 98%. Helium: no response with the bore filled for 3 minutes. |
| Jordan | 031 | R08-C16 | OD 92%, S3 +20.0, suspected leaker | R08-C16 | ID pit 73% at 88.0 in. No helium leak | Reason A. The 14 deg shift carries it past the hole and onto the OD curve. Videoscope saw a pit from inside. Helium: no response. |
| Jordan | 034 | R02-C17 | ID 25%, S2 +14.0 | R02-C17 | Dent at 58.1 in. No wall loss | Reason A. True phase is 179 deg. The shift wraps it onto the ID curve. Videoscope saw a smooth bump. |
| Jordan | 035 | R01-C07 | OD 15%, S3 +13.0 | R01-C18 | Dent at 31.0 in. No wall loss | Reason B, and phase 178 deg is off the OD curve. |
| Jordan | 040 | R06-C15 | ID 50%, S2 +11.0 | R06-C10 | Same pit as record 005: R06-C10, 52% at 57.0 in. | Reason B. One tube tested twice, not two pitted tubes. |
| Jordan | 041 | R07-C03 | ID 63%, S1 +21.0 | R07-C22 | ID pit 63% at 75.0 in. | Reason B. Depth stands. Tube and position change. |
| Jordan | 046 | R10-C16 | ID 45%, S4 +8.0 | R10-C09 | ID pit 46% at 12.0 in. | Reason B. Depth stands. Tube and position change. |
| Jordan | 048 | R12-C11 | Distorted support S4 | R12-C14 | ID pit 56% under the S1 plate | Reasons B and C. Phase is on the ID side. |
| Jordan | 054 | R15-C03 | Distorted support S2 | R15-C22 | Three OD grooves: S2 return face 36%, S3 front face 67%, S3 return face 50% | Reasons B and C. His S2 is the drawing's S3. |
| Jordan | 056 | R16-C04 | Distorted support S2, big, suspected leaker | R16-C21 | Hole through the wall at S3 front face, and a groove 60% at S2 return face | Reasons B and C. He was right that it leaks. Helium at 13:33 Wednesday was on the drawing's R16-C04, a different tube that has never been eddy current tested. |
| Jordan | 064 | R20-C10 | OD 45%, S2 +13.0 | R20-C15 | Magnetic deposit outside, 55.1 in. No wall loss measured | Reasons B and C. |
| Jordan | 006 | R05-C01 | NDD | R05-C01 | OD wear 22% at 81 in. | Reason C. On the absolute channel only. |
| Jordan | 007 | R07-C01 | NDD | R07-C01 | OD wear 31% at 82 in. | Reason C. On the absolute channel only. |
| Jordan | 030 | R09-C01 | NDD | R09-C01 | OD wear 26% at 82 in. | Reason C. On the absolute channel only. |
| Jordan | 039 | R06-C24 | NDD | R06-C01 | OD wear 38% at 82 in. Deepest of the five | Reasons B and C. His number puts it on the wrong side of the bundle. |
| Jordan | 042 | R08-C24 | NDD | R08-C01 | OD wear 27% at 82 in. | Reasons B and C. |
| Jordan | 015 | R14-C19 | NDD | R14-C19 | OD grooves: S2 return face 41%, S3 front face 55% | Reason C. IRIS confirms both. |
| Jordan | 052 | R14-C06 | NDD | R14-C19 | Same tube as record 015: R14-C19, same two grooves | Reasons B and C. One tube tested twice. |
| Jordan | 016 | R16-C18 | NDD | R16-C18 | OD groove 34% at S3 return face | Reason C. |
| Jordan | 053 | R14-C02 | NDD | R14-C23 | OD groove 39% at S2 front face | Reasons B and C. |
| Jordan | 059 | R17-C05 | NDD | R17-C20 | OD groove 46% at S3 return face | Reasons B and C. |
| Jordan | 061 | R18-C06 | NDD | R18-C19 | OD groove 34% at S3 front face | Reasons B and C. |
| Jordan | 035 to 064 | - | All evening tube numbers, including the NDD tubes | - | Read column as 25 minus the logged column. See sheet 4 | Reason B. |
| Jordan | - | - | 64 tubes tested | - | 62 tubes tested. R06-C10 and R14-C19 were each tested from both ends | Reason B. |
| Jordan | - | - | Bad supports on both sides of the bundle | - | All groove signals are on the right side, in the air cooler | Reason B. The evening "left side" is the same right side seen from the back. |
| Kavita (IRIS) | - | R05-C01 | NDD, loss under 5% | R05-C01 | OD wear, 22% at 81.5 in. | Velocity. |
| Kavita (IRIS) | - | R07-C01 | 14% loss, OD, long and smooth | R07-C01 | OD wear, 32% at 82 in. | Velocity. Type and position stand. |
| Kavita (IRIS) | - | R06-C10 | 37% loss, ID pit | R06-C10 | ID pit, 50% at 57 in. | Velocity. Type and position stand. |
| Kavita (IRIS) | - | R08-C16 | NDD | R08-C16 | No valid reading at 88 in. | It lost signal for 2 or 3 revolutions exactly at the pit. ET and videoscope both show an ID pit there. A dropout is not a clean tube. The pit is likely too small for the beam. |
| Kavita (IRIS) | - | R14-C19 | 26.5% loss, OD next to S2 | R14-C19 | OD groove, 42% at 44.4 in. | Velocity. Type and position stand. |
| Kavita (IRIS) | - | R14-C19 | 42.7% loss, OD next to S3 | R14-C19 | OD groove, 54% at 67.6 in. | Velocity. Type and position stand. |
| Calls I keep: R06-C10 ID 52% (record 005), R19-C05 ID 38% (record 018, I get 37%), the NDD calls not listed above, and Kavita's NDD on R02-C12. |   |   |   |   |   |   |

**Sheet: 4 Tube numbers**

| Truck-log number to drawing number, all 64 records |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For records 035 to 064, drawing column = 25 minus logged column. The gaps are sample counts between landmarks in the order recorded, about 10 samples to the inch. SC2-101 gives 20, 24, 24, 28, 22 in. front to return. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The probe was pushed to the far end and recorded on the way back. Records 001 to 034 run 22, 28, 24, 24, 20, so the cart was at the front. Records 035 to 064 run 20, 24, 24, 28, 22, so the cart was at the return end. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ET record | Start | Truck-log number | Tube (SC2-101) | Cart at | Gap 1 | Gap 2 | Gap 3 | Gap 4 | Gap 5 | Raw 13 kHz support angle, deg | Cal run that applies | Air cooler? | Result (detail on sheets 1 and 2) |
| 001 | 09:12 | R01-C09 | R01-C09 | Front | 221 | 283 | 240 | 243 | 199 | 304.4 | CALA1 | No | Dent. No wall loss measured |
| 002 | 09:19 | R02-C05 | R02-C05 | Front | 223 | 282 | 237 | 244 | 198 | 304.8 | CALA1 | No | No wall loss found |
| 003 | 09:26 | R04-C06 | R04-C06 | Front | 222 | 278 | 238 | 238 | 203 | 304.6 | CALA1 | No | No wall loss. Front tubesheet joint LEAKS |
| 004 | 09:32 | R03-C12 | R03-C12 | Front | 217 | 278 | 237 | 240 | 199 | 304.2 | CALA1 | No | No wall loss found |
| 005 | 09:42 | R06-C10 | R06-C10 | Front | 222 | 279 | 242 | 243 | 196 | 304.7 | CALA1 | No | ID pit |
| 006 | 09:50 | R05-C01 | R05-C01 | Front | 221 | 281 | 238 | 239 | 199 | 304.4 | CALA1 | No | OD wear opposite N7 |
| 007 | 09:57 | R07-C01 | R07-C01 | Front | 222 | 283 | 242 | 239 | 199 | 304.4 | CALA1 | No | OD wear opposite N7 |
| 008 | 10:03 | R07-C02 | R07-C02 | Front | 223 | 286 | 241 | 238 | 198 | 304.3 | CALA1 | No | No wall loss found |
| 009 | 10:09 | R06-C20 | R06-C20 | Front | 220 | 283 | 240 | 239 | 201 | 304.7 | CALA1 | No | No wall loss found |
| 010 | 10:15 | R09-C24 | R09-C24 | Front | 221 | 278 | 243 | 241 | 197 | 304.5 | CALA1 | No | No wall loss found |
| 011 | 10:23 | R10-C12 | R10-C12 | Front | 220 | 277 | 239 | 242 | 202 | 304 | CALA1 | No | No wall loss found |
| 012 | 10:32 | R12-C03 | R12-C03 | Front | 220 | 282 | 245 | 244 | 195 | 304.8 | CALA1 | No | Magnetic deposit outside. No wall loss measured |
| 013 | 10:39 | R13-C05 | R13-C05 | Front | 219 | 278 | 241 | 240 | 197 | 305.5 | CALA1 | No | No wall loss found |
| 014 | 10:45 | R14-C04 | R14-C04 | Front | 223 | 278 | 238 | 239 | 199 | 304.4 | CALA1 | No | No wall loss found |
| 015 | 10:52 | R14-C19 | R14-C19 | Front | 219 | 275 | 240 | 241 | 195 | 303.8 | CALA1 | Yes | 2 OD grooves at support |
| 016 | 11:01 | R16-C18 | R16-C18 | Front | 221 | 279 | 241 | 237 | 200 | 304.6 | CALA1 | Yes | 1 OD groove at support |
| 017 | 11:10 | R16-C03 | R16-C03 | Front | 217 | 278 | 243 | 243 | 200 | 304.7 | CALA1 | No | No wall loss found |
| 018 | 11:17 | R19-C05 | R19-C05 | Front | 219 | 275 | 242 | 241 | 200 | 305 | CALA1 | No | ID pit |
| 019 | 11:24 | R20-C20 | R20-C20 | Front | 224 | 278 | 240 | 242 | 199 | 304.5 | CALA1 | No | No wall loss found |
| 020 | 12:48 | R20-C08 | R20-C08 | Front | 219 | 282 | 240 | 243 | 200 | 318.7 | CALA2 | No | No wall loss found |
| 021 | 12:54 | R18-C12 | R18-C12 | Front | 217 | 285 | 239 | 240 | 199 | 318.5 | CALA2 | No | Magnetic deposit outside. No wall loss measured |
| 022 | 13:01 | R18-C16 | R18-C16 | Front | 219 | 279 | 240 | 244 | 198 | 318.4 | CALA2 | No | No wall loss found |
| 023 | 13:08 | R17-C06 | R17-C06 | Front | 219 | 280 | 237 | 239 | 198 | 318.3 | CALA2 | No | No wall loss found |
| 024 | 13:14 | R15-C10 | R15-C10 | Front | 217 | 278 | 239 | 236 | 199 | 318.9 | CALA2 | No | No wall loss found |
| 025 | 13:21 | R13-C21 | R13-C21 | Front | 222 | 278 | 241 | 236 | 198 | 316.7 | CALA2 | Yes | 3 OD grooves at support |
| 026 | 13:28 | R12-C07 | R12-C07 | Front | 222 | 281 | 238 | 239 | 199 | 318.4 | CALA2 | No | ID pit |
| 027 | 13:35 | R11-C13 | R11-C13 | Front | 217 | 280 | 239 | 242 | 200 | 318.8 | CALA2 | No | ID pit |
| 028 | 13:42 | R11-C02 | R11-C02 | Front | 221 | 279 | 241 | 242 | 201 | 318.4 | CALA2 | No | No wall loss found |
| 029 | 13:49 | R10-C19 | R10-C19 | Front | 218 | 280 | 239 | 239 | 199 | 318.9 | CALA2 | No | No wall loss found |
| 030 | 13:56 | R09-C01 | R09-C01 | Front | 221 | 278 | 239 | 239 | 199 | 319.2 | CALA2 | No | OD wear opposite N7 |
| 031 | 14:03 | R08-C16 | R08-C16 | Front | 217 | 285 | 241 | 238 | 204 | 318.7 | CALA2 | No | ID pit |
| 032 | 14:09 | R05-C22 | R05-C22 | Front | 216 | 281 | 242 | 239 | 201 | 318.7 | CALA2 | No | No wall loss found |
| 033 | 14:18 | R03-C20 | R03-C20 | Front | 217 | 281 | 243 | 238 | 201 | 318.2 | CALA2 | No | No wall loss found |
| 034 | 14:25 | R02-C17 | R02-C17 | Front | 220 | 281 | 244 | 236 | 204 | 319.1 | CALA2 | No | Dent. No wall loss measured |
| 035 | 18:58 | R01-C07 | R01-C18 | Return | 199 | 242 | 237 | 283 | 219 | 170.9 | CALB1/CALB2 | No | Dent. No wall loss measured |
| 036 | 19:05 | R02-C13 | R02-C12 | Return | 200 | 239 | 239 | 280 | 220 | 170.5 | CALB1/CALB2 | No | No wall loss found |
| 037 | 19:12 | R04-C09 | R04-C16 | Return | 200 | 239 | 236 | 282 | 216 | 170.3 | CALB1/CALB2 | No | No wall loss found |
| 038 | 19:19 | R05-C17 | R05-C08 | Return | 201 | 239 | 238 | 280 | 221 | 170 | CALB1/CALB2 | No | No wall loss found |
| 039 | 19:27 | R06-C24 | R06-C01 | Return | 198 | 238 | 239 | 281 | 220 | 170.8 | CALB1/CALB2 | No | OD wear opposite N7 |
| 040 | 19:34 | R06-C15 | R06-C10 | Return | 202 | 243 | 237 | 276 | 217 | 170.5 | CALB1/CALB2 | No | ID pit |
| 041 | 19:40 | R07-C03 | R07-C22 | Return | 201 | 238 | 239 | 281 | 219 | 171.1 | CALB1/CALB2 | No | ID pit |
| 042 | 19:47 | R08-C24 | R08-C01 | Return | 198 | 239 | 239 | 283 | 217 | 171 | CALB1/CALB2 | No | OD wear opposite N7 |
| 043 | 19:53 | R08-C19 | R08-C06 | Return | 199 | 239 | 242 | 283 | 219 | 170 | CALB1/CALB2 | No | No wall loss found |
| 044 | 20:02 | R09-C06 | R09-C19 | Return | 200 | 237 | 242 | 284 | 221 | 170.9 | CALB1/CALB2 | No | No wall loss found |
| 045 | 20:09 | R10-C24 | R10-C01 | Return | 199 | 239 | 238 | 279 | 222 | 170.4 | CALB1/CALB2 | No | No wall loss found |
| 046 | 20:16 | R10-C16 | R10-C09 | Return | 200 | 242 | 239 | 281 | 221 | 170.4 | CALB1/CALB2 | No | ID pit |
| 047 | 20:24 | R11-C14 | R11-C11 | Return | 196 | 241 | 239 | 287 | 221 | 170.4 | CALB1/CALB2 | No | No wall loss found |
| 048 | 20:32 | R12-C11 | R12-C14 | Return | 196 | 239 | 241 | 276 | 219 | 170.2 | CALB1/CALB2 | No | ID pit |
| 049 | 20:39 | R12-C01 | R12-C24 | Return | 198 | 240 | 240 | 280 | 220 | 170.8 | CALB1/CALB2 | No | No wall loss found |
| 050 | 20:47 | R13-C17 | R13-C08 | Return | 199 | 242 | 240 | 280 | 220 | 170.1 | CALB1/CALB2 | No | No wall loss found |
| 051 | 20:55 | R13-C06 | R13-C19 | Return | 199 | 239 | 239 | 285 | 219 | 170.6 | CALB1/CALB2 | Yes | No wall loss found |
| 052 | 21:02 | R14-C06 | R14-C19 | Return | 199 | 243 | 238 | 279 | 220 | 169.4 | CALB1/CALB2 | Yes | 2 OD grooves at support |
| 053 | 21:09 | R14-C02 | R14-C23 | Return | 199 | 240 | 239 | 274 | 220 | 170.5 | CALB1/CALB2 | Yes | 1 OD groove at support |
| 054 | 21:16 | R15-C03 | R15-C22 | Return | 198 | 238 | 240 | 282 | 220 | 169.7 | CALB1/CALB2 | Yes | 3 OD grooves at support |
| 055 | 21:23 | R16-C13 | R16-C12 | Return | 198 | 242 | 241 | 279 | 219 | 170.9 | CALB1/CALB2 | No | No wall loss found |
| 056 | 21:29 | R16-C04 | R16-C21 | Return | 197 | 242 | 238 | 281 | 221 | 169.5 | CALB1/CALB2 | Yes | LEAKS at S3. 2 OD grooves at support |

… (8 more rows in the original file)

**Sheet: 5 Sizing**

| How each depth was worked out |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Phase is measured first lobe to second lobe after setting the 0.052 in. hole to 4.0 V, 40 deg on the cal run that applies (sheet 6). The depth column is a live formula: straight-line interpolation on the curves in sheet 7. |   |   |   |   |   |   |   |   |   |   |
| Pits in free span: 13 kHz differential. Anything at a support plate: the 13/6.5 kHz mix, less the average mix residual at clean supports. Long smooth wear: 13 kHz absolute, with the baseline taken from each side of the wear. |   |   |   |   |   |   |   |   |   |   |
| Tube | Inches | ET record | Cal run used | Channel | ID or OD curve | Volts | Phase, deg | Depth, % | Cross-check: depth from mix, % | IRIS depth, velocity corrected, % |
| R16-C21 | 67.7 | 056 | CALB1/CALB2 mean | 13/6.5 mix | OD | 4.78 | 39.2 | 100 |   |   |
| R16-C21 | 44.4 | 056 | CALB1/CALB2 mean | 13/6.5 mix | OD | 1.66 | 82.4 | 60.1252 |   |   |
| R13-C21 | 43.6 | 025 | CALA2 | 13/6.5 mix | OD | 1.16 | 92.8 | 47.5762 |   |   |
| R13-C21 | 68.3 | 025 | CALA2 | 13/6.5 mix | OD | 1.94 | 79.1 | 63.4141 |   |   |
| R13-C21 | 95.6 | 025 | CALA2 | 13/6.5 mix | OD | 0.75 | 106.6 | 31.5726 |   |   |
| R14-C19 | 44.4 | 015 | CALA1 | 13/6.5 mix | OD | 0.9 | 99.1 | 40.0403 |   | 41.6532 |
| R14-C19 | 44.4 | 052 | CALB1/CALB2 mean | 13/6.5 mix | OD | 0.93 | 96.7 | 42.8703 |   | 41.6532 |
| R14-C19 | 67.6 | 015 | CALA1 | 13/6.5 mix | OD | 1.47 | 86.5 | 55.178 |   | 54.4571 |
| R14-C19 | 67.6 | 052 | CALB1/CALB2 mean | 13/6.5 mix | OD | 1.53 | 86 | 55.7813 |   | 54.4571 |
| R14-C23 | 43.6 | 053 | CALB1/CALB2 mean | 13/6.5 mix | OD | 0.97 | 100.4 | 38.5726 |   |   |
| R15-C22 | 44.4 | 054 | CALB1/CALB2 mean | 13/6.5 mix | OD | 0.96 | 102.9 | 35.75 |   |   |
| R15-C22 | 67.6 | 054 | CALB1/CALB2 mean | 13/6.5 mix | OD | 1.96 | 75.7 | 66.6016 |   |   |
| R15-C22 | 68.5 | 054 | CALB1/CALB2 mean | 13/6.5 mix | OD | 1.37 | 90.9 | 49.8688 |   |   |
| R16-C18 | 68.4 | 016 | CALA1 | 13/6.5 mix | OD | 0.84 | 104.5 | 33.9435 |   |   |
| R17-C20 | 68.4 | 059 | CALB1/CALB2 mean | 13/6.5 mix | OD | 1.04 | 94.4 | 45.6456 |   |   |
| R18-C19 | 67.6 | 061 | CALB1/CALB2 mean | 13/6.5 mix | OD | 0.79 | 104.3 | 34.1694 |   |   |
| R05-C01 | 81.3 | 006 | CALA1 | 13 kHz abs | OD | 1.3 | 120.6 | 21.7854 |   | 22.1683 |
| R06-C01 | 81.8 | 039 | CALB1/CALB2 mean | 13 kHz abs | OD | 2.44 | 108.6 | 38.1093 |   |   |
| R07-C01 | 81.8 | 007 | CALA1 | 13 kHz abs | OD | 2.16 | 113.6 | 31.3077 |   | 31.5447 |
| R08-C01 | 82.5 | 042 | CALB1/CALB2 mean | 13 kHz abs | OD | 1.84 | 116.7 | 27.0907 |   |   |
| R09-C01 | 82.4 | 030 | CALA2 | 13 kHz abs | OD | 1.43 | 117.3 | 26.2745 |   |   |
| R06-C10 | 57 | 005 | CALA1 | 13 kHz diff | ID | 2.84 | 26.8 | 51.8176 | 53.6041 | 50.2423 |
| R06-C10 | 57.1 | 040 | CALB1/CALB2 mean | 13 kHz diff | ID | 2.88 | 26.9 | 52.1149 | 52.5265 | 50.2423 |
| R07-C22 | 75 | 041 | CALB1/CALB2 mean | 13 kHz diff | ID | 2.62 | 30.7 | 63.4122 | 62.2245 |   |
| R08-C16 | 88 | 031 | CALA2 | 13 kHz diff | ID | 2.33 | 33.8 | 72.6284 | 73 |   |
| R10-C09 | 12 | 046 | CALB1/CALB2 mean | 13 kHz diff | ID | 2.7 | 24 | 45.7658 | 46.4799 |   |
| R11-C13 | 81.6 | 027 | CALA2 | 13 kHz diff | ID | 2.92 | 27.9 | 55.0878 | 55.7592 |   |
| R12-C07 | 29.9 | 026 | CALA2 | 13 kHz diff | ID | 2.67 | 16.4 | 30.0115 | 30.3281 |   |
| R12-C14 | 20 | 048 | CALB1/CALB2 mean | 13/6.5 mix | ID | 3.37 | 31 | 55.7592 |   |   |
| R19-C05 | 33.1 | 018 | CALA1 | 13 kHz diff | ID | 2.78 | 20 | 37.4741 | 37.8013 |   |

**Sheet: 6 Cal runs**

| Calibration runs on CS-118 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Setup: 0.052 in. through hole = 4.0 V peak to peak, 40 deg, every channel. Scale = 4 / raw amplitude. Rotation = 40 minus raw angle. Records 001 to 019 use CALA1, 020 to 034 use CALA2, 035 to 064 use the mean of CALB1 and CALB2. |   |   |   |   |   |   |   |   |   |   |   |   |
| Amplitudes are from 8x cubic interpolation of the samples, because the hole lobes are only a few samples wide. The absolute channel is measured from null, the others first lobe to second lobe. |   |   |   |   |   |   |   |   |   |   |   |   |
| Hole, raw | 26 kHz amp, counts | 26 kHz angle | 13 kHz amp, counts | 13 kHz angle | 6.5 kHz amp, counts | 6.5 kHz angle | Abs amp, counts | Abs angle |   |   |   |   |
| CALA1 | 1643.8 | 148.9 | 1820.8 | 258.1 | 1538.5 | 332 | 1194.2 | 14.9 |   |   |   |   |
| CALA2 | 1442.9 | 173.4 | 1638.4 | 271.7 | 1418.4 | 340.1 | 1075.9 | 29.2 |   |   |   |   |
| CALB1 | 1716.4 | 242.3 | 1744 | 123.5 | 1579.9 | 280.8 | 1216.3 | 180.1 |   |   |   |   |
| CALB2 | 1714.3 | 242.7 | 1750.7 | 124.5 | 1565.4 | 281.5 | 1240.2 | 180.5 |   |   |   |   |
| Change, A1 to A2 | -0.1222 | 24.5 | -0.1002 | 13.6 | -0.0781 | 8.1 | -0.0991 | 14.3 |   |   |   |   |
| Change, B1 to B2 | -0.0012 | 0.4 | 0.0038 | 1 | -0.0092 | 0.7 | 0.0196 | 0.4 |   |   |   |   |
| Applied setup | 26 kHz scale, V/count | 26 kHz rotation | 13 kHz scale | 13 kHz rotation | 6.5 kHz scale | 6.5 kHz rotation | Abs scale | Abs rotation |   |   |   |   |
| 001 to 019 | 0.0024 | -108.9 | 0.0022 | -218.1 | 0.0026 | -292 | 0.0033 | 25.1 |   |   |   |   |
| 020 to 034 | 0.0028 | -133.4 | 0.0024 | -231.7 | 0.0028 | -300.1 | 0.0037 | 10.8 |   |   |   |   |
| 035 to 064 | 0.0023 | -202.5 | 0.0023 | -84 | 0.0025 | -241.15 | 0.0033 | -140.3 |   |   |   |   |
| Support mix |   |   |   |   |   |   |   |   |   |   |   |   |
| MIX = G x ( Z13 - K x Z6.5 ), on channels already set up as above. K = 0.3745 at 61.8 deg. G = 1.128 at 21.8 deg, which puts the hole back to 4.0 V, 40 deg. |   |   |   |   |   |   |   |   |   |   |   |   |
| K is a least-squares fit over 192 clean supports in the bundle (48 records), because the plates in the bundle differ slightly from the cal ring. It takes a 6.4 V plate down to about 0.3 V. |   |   |   |   |   |   |   |   |   |   |   |   |
| Phase by mark, deg | Depth, % | Side | 13 kHz CALA1 | 13 kHz CALA2 | 13 kHz CALB1 | 13 kHz CALB2 | mix CALA1 | mix CALA2 | mix CALB1 | mix CALB2 | Largest spread 13 kHz | Largest spread mix |
| A  100 hole | 100 | - | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 0 | 0 |
| B  OD hole | 79 | OD | 64 | 64.5 | 64.6 | 63.9 | 62.3 | 62.9 | 63.1 | 61.6 | 0.7 | 1.5 |
| C  OD hole | 61 | OD | 84 | 83.6 | 85.8 | 84.3 | 81.7 | 80.2 | 83.2 | 81.6 | 2.2 | 3 |
| D  OD hole | 41 | OD | 101.2 | 102.2 | 103.3 | 101.5 | 96.7 | 98.3 | 99.9 | 98.1 | 2.1 | 3.2 |
| E  4 OD holes | 19 | OD | 120.5 | 121.6 | 121.7 | 120.1 | 115.1 | 118.2 | 118.1 | 116.9 | 1.6 | 3.1 |
| J  OD groove | 21 | OD | 121.1 | 120.6 | 121.1 | 119.3 | 118 | 116.7 | 117.4 | 114.4 | 1.8 | 3.6 |
| K  ID groove | 9 | ID | 3.7 | 5.1 | 4.1 | 4.3 | 9.5 | 10.8 | 10.2 | 9.8 | 1.4 | 1.3 |
| H  ID pit | 24 | ID | 13.5 | 13.2 | 13.7 | 13.6 | 18.4 | 18.3 | 18.8 | 18.4 | 0.5 | 0.5 |
| G  ID pit | 51 | ID | 25.8 | 26.9 | 27.5 | 25.9 | 29 | 30.2 | 30.9 | 28.6 | 1.7 | 2.3 |
| F  ID pit | 73 | ID | 33.6 | 34 | 34.4 | 33.7 | 35.4 | 35.9 | 36.4 | 35.5 | 0.8 | 1 |
| Phase by mark, deg | Depth, % | Side | abs CALA1 | abs CALA2 | abs CALB1 | abs CALB2 | 26 kHz CALA1 | 26 kHz CALA2 | 26 kHz CALB1 | 26 kHz CALB2 |   |   |
| A  100 hole | 100 | - | 40 | 40 | 40 | 40 | 40 | 40 | 40 | 40 |   |   |
| B  OD hole | 79 | OD | 64.7 | 65.1 | 66.1 | 64.4 | 79.1 | 78.8 | 78.8 | 78 |   |   |
| C  OD hole | 61 | OD | 85.9 | 85.4 | 85 | 82.7 | 109.9 | 108.9 | 109 | 109.8 |   |   |
| D  OD hole | 41 | OD | 110.4 | 105.7 | 104 | 105.8 | 140.2 | 138.2 | 138 | 138.8 |   |   |
| E  4 OD holes | 19 | OD | 123.7 | 121.1 | 123.4 | 124.9 | 168.8 | 166.3 | 173.1 | 169.3 |   |   |
| J  OD groove | 21 | OD | 120.6 | 121.1 | 120.3 | 120.2 | 167.2 | 165.7 | 167.5 | 165.7 |   |   |
| K  ID groove | 9 | ID | 3.8 | 4 | 3.2 | 3.4 | 3.1 | 2.7 | 2.2 | 2.6 |   |   |
| H  ID pit | 24 | ID | 12.7 | 12.8 | 12.5 | 12.2 | 15 | 14.6 | 14.5 | 14.3 |   |   |
| G  ID pit | 51 | ID | 26.1 | 25.9 | 25.9 | 25.7 | 30.2 | 29.9 | 29.9 | 29.6 |   |   |
| F  ID pit | 73 | ID | 33.4 | 33.8 | 32.7 | 34.1 | 36.7 | 36.9 | 36.4 | 36.2 |   |   |
| Amplitude by mark, V | Depth, % | Side | 13 kHz CALA1 | 13 kHz CALA2 | 13 kHz CALB1 | 13 kHz CALB2 | mix CALA1 | mix CALA2 | mix CALB1 | mix CALB2 |   |   |
| A  100 hole | 100 | - | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |   |   |
| B  OD hole | 79 | OD | 2.37 | 2.38 | 2.42 | 2.4 | 2.2 | 2.2 | 2.25 | 2.23 |   |   |
| C  OD hole | 61 | OD | 1.6 | 1.6 | 1.62 | 1.63 | 1.37 | 1.38 | 1.36 | 1.38 |   |   |
| D  OD hole | 41 | OD | 1.07 | 1.09 | 1.09 | 1.09 | 0.86 | 0.88 | 0.86 | 0.87 |   |   |
| E  4 OD holes | 19 | OD | 1.07 | 1.1 | 1.11 | 1.13 | 0.78 | 0.79 | 0.8 | 0.83 |   |   |
| J  OD groove | 21 | OD | 1.58 | 1.57 | 1.58 | 1.55 | 1.15 | 1.13 | 1.13 | 1.12 |   |   |
| K  ID groove | 9 | ID | 3.08 | 3.08 | 3.11 | 3.07 | 3.22 | 3.2 | 3.26 | 3.21 |   |   |
| H  ID pit | 24 | ID | 2.04 | 2.05 | 2.07 | 2.1 | 2.1 | 2.11 | 2.13 | 2.17 |   |   |
| G  ID pit | 51 | ID | 2.82 | 2.81 | 2.83 | 2.81 | 2.86 | 2.84 | 2.84 | 2.86 |   |   |
| F  ID pit | 73 | ID | 3.13 | 3.16 | 3.15 | 3.15 | 3.14 | 3.14 | 3.15 | 3.15 |   |   |

**Sheet: 7 Depth curves**

| Depth curves |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Points are the mean phase of the four cal runs against the as-built depths on the CS-118 drawing. Sheet 5 interpolates in straight lines between them. |   |   |   |   |   |   |   |
| The 20% OD point averages mark E (four holes, 19%) and mark J (groove, 21%). All curves meet at the through hole, 40 deg. |   |   |   |   |   |   |   |
| The ID curve is steep near full depth: from 73% to 100% is only about 6 deg at 13 kHz, so 1 deg is about 4% of wall. Below 9% ID or 20% OD there is no cal point and nothing is sized. |   |   |   |   |   |   |   |
| Curve | Marks | Run 1 | Run 2 | Run 3 | Run 4 | Mean phase, deg | Depth, % |
| 13 kHz diff ID | K | 3.7 | 5.1 | 4.1 | 4.3 | 4.3 | 9 |
| 13 kHz diff ID | H | 13.5 | 13.2 | 13.7 | 13.6 | 13.5 | 24 |
| 13 kHz diff ID | G | 25.8 | 26.9 | 27.5 | 25.9 | 26.525 | 51 |
| 13 kHz diff ID | F | 33.6 | 34 | 34.4 | 33.7 | 33.925 | 73 |
| 13 kHz diff ID | A | 40 | 40 | 40 | 40 | 40 | 100 |
| Curve | Marks | Run 1 | Run 2 | Run 3 | Run 4 | Mean phase, deg | Depth, % |
| 13 kHz diff OD | A | 40 | 40 | 40 | 40 | 40 | 100 |
| 13 kHz diff OD | B | 64 | 64.5 | 64.6 | 63.9 | 64.25 | 79 |
| 13 kHz diff OD | C | 84 | 83.6 | 85.8 | 84.3 | 84.425 | 61 |
| 13 kHz diff OD | D | 101.2 | 102.2 | 103.3 | 101.5 | 102.05 | 41 |
| 13 kHz diff OD | E and J | 120.8 | 121.1 | 121.4 | 119.7 | 120.75 | 20 |
| Curve | Marks | Run 1 | Run 2 | Run 3 | Run 4 | Mean phase, deg | Depth, % |
| 13/6.5 mix ID | K | 9.5 | 10.8 | 10.2 | 9.8 | 10.075 | 9 |
| 13/6.5 mix ID | H | 18.4 | 18.3 | 18.8 | 18.4 | 18.475 | 24 |
| 13/6.5 mix ID | G | 29 | 30.2 | 30.9 | 28.6 | 29.675 | 51 |
| 13/6.5 mix ID | F | 35.4 | 35.9 | 36.4 | 35.5 | 35.8 | 73 |
| 13/6.5 mix ID | A | 40 | 40 | 40 | 40 | 40 | 100 |
| Curve | Marks | Run 1 | Run 2 | Run 3 | Run 4 | Mean phase, deg | Depth, % |
| 13/6.5 mix OD | A | 40 | 40 | 40 | 40 | 40 | 100 |
| 13/6.5 mix OD | B | 62.3 | 62.9 | 63.1 | 61.6 | 62.475 | 79 |
| 13/6.5 mix OD | C | 81.7 | 80.2 | 83.2 | 81.6 | 81.675 | 61 |
| 13/6.5 mix OD | D | 96.7 | 98.3 | 99.9 | 98.1 | 98.25 | 41 |
| 13/6.5 mix OD | E and J | 116.55 | 117.45 | 117.75 | 115.65 | 116.85 | 20 |
| Curve | Marks | Run 1 | Run 2 | Run 3 | Run 4 | Mean phase, deg | Depth, % |
| 13 kHz abs OD | A | 40 | 40 | 40 | 40 | 40 | 100 |
| 13 kHz abs OD | B | 64.7 | 65.1 | 66.1 | 64.4 | 65.075 | 79 |
| 13 kHz abs OD | C | 85.9 | 85.4 | 85 | 82.7 | 84.75 | 61 |
| 13 kHz abs OD | D | 110.4 | 105.7 | 104 | 105.8 | 106.475 | 41 |
| 13 kHz abs OD | E and J | 122.15 | 121.1 | 121.85 | 122.55 | 121.912 | 20 |

(3 charts on this sheet)

**Sheet: 8 IRIS check**

| IRIS readings corrected for sound velocity |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The set was checked on a steel step block (SB-2) at 0.2330 in/us. C44300 is about 0.185 in/us (handbook value, not measured on this tube). Kavita's own sound-wall readings on a 0.049 in. tube give the same number: 0.049 / 0.0617 x 0.2330 = 0.185. |   |   |   |   |   |   |   |   |   |
| True wall = reading x 0.185 / 0.2330. Depth = 1 minus minimum wall / sound wall, so it does not depend on the velocity chosen. A check on a brass or C44300 step block would close this out. |   |   |   |   |   |   |   |   |   |
| Velocity used, in/us |   |   | 0.233 |   |   |   |   |   |   |
| Velocity for C44300, in/us |   |   | 0.185 |   |   |   |   |   |   |
| Tube | Span read, in. | At, in. | Sound wall as read | Min wall as read | Sound wall, corrected | Min wall, corrected | Depth, corrected, % | ET depth, % (sheet 1) | Remark |
| R02-C12 | full length |   | 0.0616 | 0.0611 | 0.0489 | 0.0485 | 0.8117 | no wall loss | Clean. ET agrees |
| R05-C01 | 74 to 90 | 81.5 | 0.0618 | 0.0481 | 0.0491 | 0.0382 | 22.1683 | 22 | Kavita called this NDD, under 5% |
| R07-C01 | 74 to 91 | 82 | 0.0615 | 0.0421 | 0.0488 | 0.0334 | 31.5447 | 31 |   |
| R06-C10 | 55 to 59 | 57 | 0.0619 | 0.0308 | 0.0491 | 0.0245 | 50.2423 | 52 |   |
| R08-C16 | 86 to 90 | 88 | 0.0616 | 0.0612 | 0.0489 | 0.0486 | no reading | 73 | Signal dropout at the pit. Not a valid reading of the pit |
| R14-C19 | 42 to 46 | 44.4 | 0.0617 | 0.036 | 0.049 | 0.0286 | 41.6532 | 41 | S2, return face |
| R14-C19 | 66 to 70 | 67.6 | 0.0617 | 0.0281 | 0.049 | 0.0223 | 54.4571 | 55 | S3, front face |

**Sheet: 9 Plots**

- Plots from the raw export
- 1. The setup shift over lunch.   2. Support plates on 13 kHz and on the mix.   3. Wear opposite N7.
