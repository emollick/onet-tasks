# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Room108\_Calculations.xlsx

[Open the file](output/Room108_Calculations.xlsx) · Excel workbook, 81 KB

**Sheet: Guide**

| Room 108, event RS-26-011: calculations behind the final decontamination report |   |
|---|---|
| How to read this | Blue = number copied from a source record. Black = formula. Yellow = result quoted in the report. Every result is a live formula: change a blue cell and it follows through. |
| Order of work | Constants &gt; Spill &gt; Backgrounds &gt; Decon DF &gt; DF summary &gt; Equipment DF &gt; Gamma &gt; Hold points &gt; Smears &gt; Final survey &gt; Waste &gt; Outlook &gt; Letter check. The Status sheet (next tab) counts the outcome. |
| Direct reading to dpm | true cpm = m / (1 - m x tau / 60).   net = true cpm - background.   dpm/100 cm2 = net / efficiency / (15.5 / 100). |
| Dead time | tau is the two-source resolving time on each calibration certificate (detector and meter together). It matters in January (a reading of 423,811 cpm is really about 1.0 million). In the final survey the largest reading, 486 cpm, would change by less than 0.1%, so it is not applied there. |
| Decay correction in DFs | Each reading is put back to the time of the first survey (S0) with the 6.647 d half-life before dividing before by after, so that decay between surveys is not counted as cleaning. |
| Smears | dpm = (Total-region cpm - batch blank) / 0.95, divided by area / 100 cm2. |
| Limits | RS-212 Rev 4 Table 1. Group S (half-life 120 d or less) and Group L (more than 120 d) combined by sum of fractions. Where the share of each has not been measured at that location, the Group L limits apply to the whole result (3.2). |
| Values not in the folder | Lu-177m half-life, emission intensities and isomeric-transition branch, and the two Lu-177 gamma intensities. They are published evaluated nuclear data (ENSDF) entered from reference knowledge, not looked up in a live database. The eleven lines give the same activity to within about 3%, which … |
| Over range | 'OR' readings carry no number, so no DF is calculated from them (n/d = not determined). |
| Sources | Room108\_Survey\_Data.xlsx; LSC\_Smear\_Results.csv; HPGe\_Report\_CL-26-0413.pdf; Survey\_Meter\_Calibration\_Certs.pdf; CoA\_Lu-177\_Lot\_LC-2601-118.pdf; Waste\_Decay\_Log\_2026.xlsx; Room108\_Decon\_Log.docx; RS-212 Rev 4; Interim letter of 30 Jan 2026; Facilities e-mail of 2 Feb 2026 (WO 226-0317). |

**Sheet: Status**

| Status of every surface, item and container, 8 April 2026 |   |   |   |
|---|---|---|---|
| Survey units follow the Final survey sheet. |   |   |   |
| Group | Return | Hold | Held units |
| Floor grids (36) | 32 | 4 | D4, D5, E5, F5 |
| Benches (4) | 4 | 0 |   |
| Counters (3) | 2 | 1 | CT2 |
| Walls (4) | 4 | 0 |   |
| Equipment (11) | 7 | 4 | EQ-03 tongs, EQ-05 cart, EQ-07 sink with trap and drain, EQ-08 hood HF-2 |
| All survey units | 49 | 9 |   |
| Other items |   |   | Status |
| EQ-06 stool, EQ-09 keyboard and mouse |   |   | Discarded uncleaned to W26-007, 15 Jan |
| W26-004, 005, 006, 007, 008 |   |   | In Rm 117. Contain Lu-177m. Hold for low-level waste broker. Not ordinary trash at any date |
| Laboratory samples (D4 plug, 5 g absorbent, tile chip) |   |   | Sent to the Central Counting Laboratory, Memphis. Return or disposal not recorded |
| Plastic covers and lead from hold points |   |   | Removed 8 Apr. Where they went, and any survey of them, not recorded |
| Cleaning materials from floor work on 29 Jan |   |   | Not recorded |

**Sheet: Constants**

| Constants and limits |   |   |   |
|---|---|---|---|
| Each value is named, and the names are used in the formulas on the other sheets. |   |   |   |
| Quantity | Value | Name | Source |
| Lu-177 half-life (d) | 6.647 | T\_S | CoA |
| Lu-177m half-life (d) | 160.44 | T\_L | ENSDF (not in folder) |
| Lu-177m to Lu-177 isomeric-transition branch | 0.214 | IT\_branch | ENSDF (not in folder). Used only in cross-checks |
| Lu-177 208.4 keV photons per decay | 0.104 | g208\_S | Same as laboratory: 8.4 / 80.8 and 1,700 / 16,345 |
| Lu-177 113.0 keV photons per decay | 0.062 | g113\_S | Same as laboratory: 3.34 / 53.9 and 676 / 10,896 |
| Lu-177m 208.4 keV photons per decay | 0.574 | g208\_L | ENSDF (not in folder) |
| Lu-177m 113.0 keV photons per decay | 0.219 | g113\_L | ENSDF (not in folder) |
| Unit A efficiency, Lu-177 (counts per disintegration) | 0.148 | eff\_A | CIC-25-3391 |
| Unit B efficiency, Lu-177 | 0.121 | eff\_B | CIC-25-3402 |
| Unit A resolving time (s) | 0.0001 | tau\_A | CIC-25-3391 |
| Unit B resolving time (s) | 0.0001 | tau\_B | CIC-25-3402 |
| Probe active area (cm2), both units | 15.5 | Aprobe | Both certificates |
| LSC efficiency, Total region | 0.95 | eff\_LSC | LSC file header |
| Group S limit, average | 22000 | S\_avg | RS-212 Table 1 |
| Group S limit, maximum | 66000 | S\_max | RS-212 Table 1 |
| Group S limit, removable | 2200 | S\_rem | RS-212 Table 1 |
| Group L limit, average | 5000 | L\_avg | RS-212 Table 1 |
| Group L limit, maximum | 15000 | L\_max | RS-212 Table 1 |
| Group L limit, removable | 1000 | L\_rem | RS-212 Table 1 |

**Sheet: Spill**

| Quantity spilled at the time |   |   |
|---|---|---|
| The certificate states activity at 14 Jan 2026 12:00, two days after the spill, so it is corrected back to 12 Jan 07:10. |   |   |
| Activity at reference time (GBq) | 37 | CoA |
| Reference time | 2026-01-14 12:00 | CoA, US Central |
| Time of spill | 2026-01-12 07:10 | Decon log |
| Days from spill to reference time | 2.2014 |   |
| Decay factor back to spill | 1.258 |   |
| Vial activity at spill (GBq) | 46.5477 |   |
| Vial volume (mL) | 4 | CoA |
| Left in vial, by weight (mL) | 2.4 | Decon log 07:40 |
| Spilled (mL) | 1.6 |   |
| Lu-177 SPILLED at 12 Jan 07:10 (GBq) | 18.6191 | Report section 1 |
| the same in mCi | 503.219 | RS-212 7.1 reporting level is 100 mCi (3.7 GBq) |
| Lu-177 left in cracked vial at 12 Jan 07:10 (GBq) | 27.9286 | Went into W26-004 with the vial |
| Other lutetium, fraction of Lu-177 at reference time | 0.0006 | CoA (limit 0.07%). Taken as Lu-177m; confirmed on the Gamma sheet |
| Lu-177m in whole vial at reference time (MBq) | 22.2 |   |
| Lu-177m spilled (MBq) | 8.9649 | At time of spill |
| Lu-177m left in vial (MBq) | 13.4473 | At time of spill |
| RINSE BUCKET 1 TO THE HOT SINK, 12 Jan 14:20 |   |   |
| Volume (L) | 6 | Decon log, "about 6 L". Not sampled |
| Concentration in bucket 2 (MBq/L) | 3.1 | Decon log, dose calibrator |
| Bucket 1 if it was no stronger than bucket 2 (MBq) | 18.6 | Estimate only. Bucket 1 was the first rinse, so it was probably stronger than bucket 2 |
| the same in mCi | 0.5027 |   |

**Sheet: Backgrounds**

| Instrument checks and backgrounds |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Vinyl background: Corridor 110, 10-minute counts. Tile background: same green glazed tile, break room Rm 121, no radioactive material used there (log, 10 Apr). |   |   |   |   |   |   |   |   |
| Date / time | Unit | Total counts | Minutes | Background (cpm) | Source check (cpm) | Tolerance low | Tolerance high | In tolerance? |
| 2026-01-12 09:10 | A | 464 | 10 | 46.4 | 8392 | 7560 | 9240 | Yes |
| 2026-01-12 16:40 | A | 434 | 10 | 43.4 | 8407 | 7560 | 9240 | Yes |
| 2026-01-14 14:40 | A | 460 | 10 | 46 | 8259 | 7560 | 9240 | Yes |
| 2026-01-23 10:05 | B | 429 | 10 | 42.9 | 6743 | 6210 | 7590 | Yes |
| 2026-01-28 08:45 | A | 490 | 10 | 49 | 8376 | 7560 | 9240 | Yes |
| 2026-02-04 08:45 | A | 460 | 10 | 46 | 8386 | 7560 | 9240 | Yes |
| 2026-02-18 08:40 | A | 474 | 10 | 47.4 | 8388 | 7560 | 9240 | Yes |
| 2026-03-04 08:45 | A | 442 | 10 | 44.2 | 8483 | 7560 | 9240 | Yes |
| 2026-03-20 08:40 | A | 501 | 10 | 50.1 | 8419 | 7560 | 9240 | Yes |
| 2026-04-08 09:20 | A | 461 | 10 | 46.1 | 8494 | 7560 | 9240 | Yes |
| Glazed tile, Rm 121 | Unit | Count 1 | Count 2 | Count 3 | Mean (cpm) |   |   |   |
| 2026-04-10 11:30 | A | 169 | 176 | 171 | 172 |   |   | No source check or corridor background is recorded for Unit A on 10 Apr |
| Smallest amount that can be detected (95%), dpm per 100 cm2 |   |   |   |   |   |   |   |   |
| 1-min direct reading on vinyl, steel or resin |   |   |   | 1152.07 |   |   |   |   |
| 1-min direct reading on tile |   |   |   | 2302.66 |   |   |   |   |
| 2-min smear, 100 cm2 |   |   |   | 19.2377 |   |   |   |   |

**Sheet: Decon DF**

| Decontamination factors, every surface and every pass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw gross cpm &gt; dead time &gt; background &gt; efficiency &gt; decay to S0 &gt; DF = before / after. Same marked point each time. OR = over range. n/d = cannot be determined. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use = 1 means the DF goes into the averages on DF summary. Reasons for 0 are in the last column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey |   | S0 |   | S1 |   | S2 |   | S3 |   |   |   |   |   |   |   |
| Time |   | 2026-01-12 09:30 |   | 2026-01-12 17:00 |   | 2026-01-14 15:00 |   | 2026-01-23 10:30 |   |   |   |   |   |   |   |
| Decay factor to S0 |   | 1 |   | 1.0331 |   | 1.2617 |   | 3.1627 |   |   |   |   |   |   |   |
| Meter unit |   | A |   | A |   | A |   | B |   |   |   |   |   |   |   |
| Location | Surface | S0 gross cpm | 1st pass | S1 gross cpm | 2nd pass | S2 gross cpm | 3rd pass | S3 gross cpm | S0 net true cpm | S1 net true cpm | S2 net true cpm | S3 net true cpm | S0 dpm/100 cm2 at S0 time | S1 dpm/100 cm2 at S0 time | S2 dpm/100 cm2 at S0 time |
| B3 | open vinyl | 81915 | DET | 32335 | DTPA | 40674 | STRIP | 7449 | 92195.1 | 33786.6 | 43022.1 | 7495 | 4,018,965.99 | 1,521,610.28 | 2,366,205.70 |
| B4 | open vinyl | 119612 | DET | 48428 | DTPA | 16158 | STRIP | 3412 | 142939 | 51817 | 16476.9 | 3387.63 | 6,231,013.97 | 2,333,625.58 | 906225 |
| B5 | open vinyl | 101371 | DET | 43017 | DTPA | 13108 | STRIP | 2562 | 117627 | 45660.5 | 13301.1 | 2529.54 | 5,127,599.59 | 2,056,364.32 | 731558 |
| C2 | open vinyl | 64925 | DET | 19886 | DTPA | 7302 | cut out | 67 | 71200.4 | 20398.2 | 7329.6 | 24.1071 | 3,103,765.77 | 918650 | 403127 |
| C3 | open vinyl | 148950 | DET | 60441 | DTPA | 22924 | STRIP | 4555 | 186975 | 65839.7 | 23619.4 | 4545.19 | 8,150,589.01 | 2,965,153.07 | 1,299,064.25 |
| C4 | open vinyl | 164981 | DET | 50682 | DTPA | 19149 | STRIP | 3682 | 212963 | 54410.4 | 19617.6 | 3660.69 | 9,283,461.11 | 2,450,421.13 | 1,078,964.70 |
| C5 | joint | 397010 | DET | 296411 | DTPA | 197793 | STRIP | 63665 | 867887 | 498206 | 271021 | 70759.2 | 37,832,930.38 | 22,437,166.38 | 14,906,110.99 |
| C6 | open vinyl | 96364 | DTPA | 16601 | DET | 10369 | STRIP | 2305 | 110933 | 16943 | 10472.1 | 2270.54 | 4,835,804.37 | 763043 | 575961 |
| D2 | open vinyl | 58963 | DTPA | 10394 | DET | 5681 | STRIP | 1192 | 64084.4 | 10500.4 | 5679.45 | 1151.35 | 2,793,567.59 | 472894 | 312369 |
| D3 | open vinyl | 136585 | DTPA | 30199 | DET | 17144 | STRIP | 3421 | 167886 | 31455.6 | 17509.3 | 3396.73 | 7,318,477.50 | 1,416,633.35 | 963010 |
| D4 | joint | OR | DET | 423811 | DTPA | 314173 | STRIP | 116656 | OR | 1,007,132.04 | 550526 | 143042 | OR | 45,357,126.34 | 30,278,830.88 |
| D5 | joint | OR | DET | OR | DTPA | 380487 | STRIP | 154556 | OR | OR | 792633 | 204589 | OR | OR | 43,594,700.13 |
| D6 | open vinyl | 113414 | DTPA | 23481 | DET | 13950 | STRIP | 2726 | 134171 | 24216.1 | 14175.1 | 2694.92 | 5,848,788.75 | 1,090,594.74 | 779629 |
| E3 | open vinyl | 109379 | DET | 38704 | DTPA | 13027 | STRIP | 2467 | 128557 | 40822.2 | 13217.1 | 2433.77 | 5,604,045.45 | 1,838,465.90 | 726940 |
| E4 | open vinyl | 90980 | DET | 30623 | DTPA | 9748 | STRIP | 1981 | 103852 | 31917.2 | 9833.62 | 1944.33 | 4,527,127.04 | 1,437,420.58 | 540847 |
| E5 | joint | OR | DET | 418407 | DTPA | 309429 | STRIP | 114553 | OR | 977139 | 536120 | 139891 | OR | 44,006,348.51 | 29,486,530.57 |
| E6 | open vinyl | 78230 | DTPA | 16362 | DET | 8842 | STRIP | 1862 | 87548.8 | 16692.8 | 8904.15 | 1824.61 | 3,816,424.60 | 751778 | 489727 |
| F4 | open vinyl | 85757 | DTPA | 17456 | DET | 9993 | STRIP | 2088 | 97095.8 | 17839.2 | 10085.4 | 2052.03 | 4,232,597.37 | 803406 | 554693 |
| F5 | joint | OR | DET | 356567 | DTPA | 250712 | STRIP | 86396 | OR | 695437 | 381346 | 100044 | OR | 31,319,644.17 | 20,973,967.71 |
| BN1 | stainless | 43339 | DET | 8591 | DTPA | 2257 | none | 784 | 46021.2 | 8649.67 | 2217.98 | 742.074 | 2,006,154.37 | 389546 | 121989 |
| BN2 | stainless | 101268 | DET | 24473 | DTPA | 5766 | none | 1922 | 117488 | 25276.5 | 5765.8 | 1884.97 | 5,121,550.32 | 1,138,348.79 | 317118 |
| BN3 | stainless | 74589 | DET | 18007 | DTPA | 4267 | none | 1399 | 83009.1 | 18417.9 | 4246.03 | 1359.21 | 3,618,532.72 | 829468 | 233531 |
| BN4 | stainless | 36923 | DET | 8403 | DTPA | 2079 | none | 740 | 38838.8 | 8457.22 | 2038.92 | 697.968 | 1,693,060.29 | 380879 | 112140 |
| CT1 | counter | 67168 | DET | 25288 | DTPA | 9905 | STRIP | 2155 | 73910.6 | 26149.8 | 9994.92 | 2119.48 | 3,221,908.20 | 1,177,682.56 | 549719 |
| CT2 | joint | 387063 | DET | 274384 | DTPA | 180470 | STRIP | 59230 | 821719 | 438965 | 239508 | 65316.6 | 35,820,364.31 | 19,769,196.47 | 13,172,909.59 |
| CT3 | counter | 48390 | DET | 19769 | DTPA | 7404 | STRIP | 1419 | 51770.4 | 20274.5 | 7433.69 | 1379.3 | 2,256,774.21 | 913083 | 408851 |
| W1 | tile | 199 | DET | 169 | DTPA | 187 | none | 155 | 152.654 | 125.639 | 141.048 | 112.138 | 6654.5 | 5658.27 | 7757.6 |
| W2 | tile | 165 | DET | 164 | DTPA | 188 | none | 146 | 118.637 | 120.637 | 142.048 | 103.134 | 5171.63 | 5432.99 | 7812.63 |
| W3 | tile | 168 | DET | 166 | DTPA | 176 | none | 144 | 121.639 | 122.638 | 130.042 | 101.133 | 5302.47 | 5523.1 | 7152.31 |
| W4 | tile | 182 | DET | 189 | DTPA | 167 | none | 137 | 135.645 | 145.649 | 121.038 | 94.1297 | 5913.05 | 6559.43 | 6657.08 |

… (more columns in the original file)

**Sheet: DF summary**

| How well each method worked |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Averages of the DFs marked Use = 1 on Decon DF. Percent removed = 1 - 1/DF. Compare methods only within the same surface and the same pass. |   |   |   |   |   |   |   |   |
| Surface and pass | Method | Surface key | n | Mean DF | Lowest | Highest | Percent removed | Remark |
| Open vinyl, 1st pass | DET | open vinyl | 8 | 2.9898 | 2.4935 | 3.7885 | 0.6655 |   |
| Open vinyl, 1st pass | DTPA | open vinyl | 6 | 5.5198 | 5.0765 | 6.3375 | 0.8188 | Like for like with the line above |
| Open vinyl, 2nd pass | DET | open vinyl | 6 | 1.4487 | 1.3248 | 1.5351 | 0.3097 | After DTPA |
| Open vinyl, 2nd pass | DTPA | open vinyl | 7 | 2.4865 | 2.2711 | 2.8109 | 0.5978 | After detergent. B3 left out (recontaminated by cart) |
| Open vinyl, 3rd pass | STRIP | open vinyl | 12 | 1.6558 | 1.5043 | 1.7712 | 0.3961 | After two wipe passes. B3 and C2 left out |
| Stainless benches, 1st pass | DET | stainless | 4 | 4.6142 | 4.3625 | 5.15 | 0.7833 |   |
| Stainless benches, 2nd pass | DTPA | stainless | 4 | 3.4328 | 3.1933 | 3.5897 | 0.7087 | After detergent |
| Stainless benches, no 3rd pass (control) | none | stainless | 4 | 0.986 | 0.9528 | 1.0189 | -0.0142 | Nothing done S2 to S3. A result near 1.0 shows the decay, meter and dead-time corrections are right |
| Resin counters CT1 and CT3, 1st pass | DET | counter | 2 | 2.6037 | 2.4716 | 2.7358 | 0.6159 |   |
| Resin counters CT1 and CT3, 2nd pass | DTPA | counter | 2 | 2.1878 | 2.1423 | 2.2333 | 0.5429 | After detergent |
| Resin counters CT1 and CT3, 3rd pass | STRIP | counter | 2 | 1.6479 | 1.5381 | 1.7578 | 0.3932 |   |
| Seams and joints, 1st pass | DET | joint | 2 | 1.7491 | 1.6862 | 1.8119 | 0.4283 | C5 and CT2 only. D4, D5, E5, F5 over range |
| Seams and joints, 2nd pass | DTPA | joint | 5 | 1.4979 | 1.4924 | 1.5052 | 0.3324 | D5 over range |
| Seams and joints, 3rd pass | STRIP | joint | 6 | 1.2429 | 1.196 | 1.2636 | 0.1954 |   |
| Two wipe passes together, open vinyl (product of the means) |   |   |   |   |   |   |   |   |
| Detergent then DTPA |   |   |   | 7.4341 |   |   |   |   |
| DTPA then detergent |   |   |   | 7.9964 |   |   |   |   |
| Limits on these numbers: one spill, one chemical form (chloride), one floor. Which grids got which method first was decided by which side of the room each technician had and by the supply of detergent, not at random. |   |   |   |   |   |   |   |   |
| The coating was only ever tried third, on what two wipes had left behind, so it cannot be ranked against a first-pass method. DTPA was never tried first on stainless or resin. |   |   |   |   |   |   |   |   |

**Sheet: Equipment DF**

| Equipment: all cleaning taken together |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Highest reading on the item, 12 Jan (Unit A) and 23 Jan (Unit B), corrected the same way. The highest spot need not be the same spot, and no item had a reading between methods, so these DFs cannot be given to one method. |   |   |   |   |   |   |   |   |   |
| Item | Description | Method | S0 gross cpm (A) | Post-clean gross cpm (B) | S0 net true cpm | Post-clean net true cpm | Raw ratio | DF | Note |
| EQ-01 | L-block shield, body and lead glass | DET wipe x2 | 55750 | 1701 | 60301.6 | 1662.69 | 32.7748 | 9.3753 |   |
| EQ-02 | Dose calibrator dipper and well liner | DTPA soak 30 min | 36107 | 722 | 37934.8 | 679.926 | 50.0097 | 14.4226 |   |
| EQ-03 | Stainless tongs, 2 pair | DTPA soak x2, pad scrub | 319010 | 44193 | 565554 | 47475 | 7.2186 | 3.0795 |   |
| EQ-04 | Tungsten vial shields (4) | DET wipe, DTPA wipe | 21664 | 353 | 22278.6 | 310.297 | 61.3711 | 18.56 |   |
| EQ-05 | Utility cart, 2-shelf. R1 to R4 = one per caster | DET wipe shelves; casters DTPA brush | OR | 151173 | OR | 198701 | n/d | n/d | S0 over range |
| EQ-07 | Hot sink basin and faucet | DET wipe; DTPA wipe | 16677 | 342 | 17019.6 | 299.285 | 48.7632 | 14.7005 |   |
| EQ-08 | Laminar flow hood HF-2, work surface and sash | DET wipe; DTPA wipe | 38982 | 748 | 41129.2 | 705.987 | 52.115 | 15.0599 |   |
| EQ-10 | Label printer | DET wipe | 1881 | 94 | 1839.45 | 51.114 | 20.0106 | 9.3028 |   |
| EQ-11 | Refrigerator handle and door | DET wipe | 1329 | 64 | 1285.02 | 21.1065 | 20.7656 | 15.7384 |   |
| EQ-12 | Sharps container shield | DET wipe x2 | 12200 | 366 | 12360.5 | 323.312 | 33.3333 | 9.8828 |   |
| EQ-13 | Dose transport cases (2), exterior | DET wipe | 950 | 72 | 904.835 | 29.1082 | 13.1944 | 8.0357 |   |

**Sheet: Gamma**

| What is left: Lu-177m in the gamma spectra (lab report CL-26-0413) |   |   |   |   |   |
|---|---|---|---|---|---|
| The laboratory library has no Lu-177m, so its eleven lines were listed as unmatched and its 208.4 and 113.0 keV photons were credited to Lu-177. Photons per second / photons per decay = Bq. |   |   |   |   |   |
| Line (keV) | Lu-177m photons per decay | D4 plug: photons/s | D4 plug: Lu-177m (Bq) | W26-004, 5 g: photons/s | W26-004, 5 g: Lu-177m (Bq) |
| 105.4 | 0.123 | 1.66 | 13.4959 | 333 | 2707.32 |
| 128.5 | 0.156 | 2.1 | 13.4615 | 424 | 2717.95 |
| 153.3 | 0.17 | 2.33 | 13.7059 | 459 | 2700 |
| 174.4 | 0.127 | 1.72 | 13.5433 | 343 | 2700.79 |
| 204.1 | 0.139 | 1.86 | 13.3813 | 377 | 2712.23 |
| 228.5 | 0.371 | 5.01 | 13.504 | 1002 | 2700.81 |
| 281.8 | 0.142 | 1.94 | 13.662 | 386 | 2718.31 |
| 327.7 | 0.181 | 2.37 | 13.0939 | 488 | 2696.13 |
| 378.5 | 0.299 | 4.06 | 13.5786 | 804 | 2688.96 |
| 413.7 | 0.175 | 2.38 | 13.6 | 472 | 2697.14 |
| 418.5 | 0.213 | 2.81 | 13.1925 | 580 | 2723 |
| Lu-177m, mean of eleven lines (Bq) |   |   | 13.4745 |   | 2705.7 |
| spread of the eleven lines (1 SD, %) |   |   | 0.014 |   | 0.004 |
| 208.4 keV photons/s, as reported |   |   | 8.4 |   | 1700 |
| of which from Lu-177m |   |   | 7.7343 |   | 1553.07 |
| Lu-177 from the remainder (Bq) |   |   | 6.4006 |   | 1412.8 |
| 113.0 keV photons/s, as reported |   |   | 3.34 |   | 676 |
| of which from Lu-177m |   |   | 2.9509 |   | 592.547 |
| Lu-177 from the remainder (Bq) |   |   | 6.2757 |   | 1346.01 |
| Lu-177, mean of the two lines (Bq) |   |   | 6.3382 |   | 1379.41 |
| Lu-177 as reported by the laboratory, 208.4 / 113.0 keV (Bq) |   |   | 80.8 / 53.9 |   | 16,345 / 10,896 |
| disagreement between its two lines before correction |   |   | 1.4991 |   | 1.5001 |
| agreement between the two lines after correction |   |   | 1.0199 |   | 1.0496 |
| Cross-check against the certificate |   |   |   |   |   |
| Count start |   |   | 2026-04-10 16:00 |   | 2026-04-11 10:30 |
| Lu-177 fed by decay of Lu-177m (Bq) |   |   | 3.0082 |   | 604.044 |
| Lu-177m / Lu-177 at 14 Jan 12:00 (certificate: 0.06%, limit 0.07%) |   |   | 0.0007 |   | 0.0006 |
| The W26-004 sample has the statistics to test the certificate. In the D4 plug the Lu-177 left over is the small difference of two nearly equal numbers, so its ratio is loose (uncertain by about a third or more). |   |   |   |   |   |
| Share of Group L at D4 on the survey day, 8 Apr 13:00 (RS-212 3.2) |   |   |   |   |   |
| Survey time |   |   | 2026-04-08 13:00 |   |   |
| Lu-177m in plug (Bq) |   |   | 13.5987 |   |   |
| Lu-177 in plug (Bq) |   |   | 7.192 |   |   |
| Group L share at D4 |   |   | 0.6541 |   |   |
| Does the pancake probe see Lu-177m? D4 marked point, probe against laboratory |   |   |   |   |   |
| Probe, 336 cpm gross, Lu-177 efficiency (dpm/100 cm2) |   |   | 12637.3 |   |   |
| Laboratory, total Bq in 10.0 cm2 plug (dpm/100 cm2) |   |   | 12474.4 |   |   |
| Probe / laboratory |   |   | 1.0131 |   |   |
| The calibration certificate has no Lu-177m efficiency. This one comparison shows the Lu-177 value gives the right answer for the mixture on this floor to within about 10%. |   |   |   |   |   |
| Sample 3, tile chip from W2 |   |   |   |   |   |
| 186.2 | Ra-226 / U-235 |   |   |   |   |
| 238.6 | Pb-212 (thorium series) |   |   |   |   |
| 295.2 | Pb-214 (radium series) |   |   |   |   |
| 338.3 | Ac-228 (thorium series) |   |   |   |   |
| 351.9 | Pb-214 (radium series) |   |   |   |   |
| 583.2 | Tl-208 (thorium series) |   |   |   |   |
| 609.3 | Bi-214 (radium series) |   |   |   |   |
| 911.2 | Ac-228 (thorium series) |   |   |   |   |
| 969 | Ac-228 (thorium series) |   |   |   |   |
| 1120.3 | Bi-214 (radium series) |   |   |   |   |
| 1460.8 | K-40 |   |   |   |   |
| 1764.5 | Bi-214 (radium series) |   |   |   |   |
| 2614.5 | Tl-208 (thorium series) |   |   |   |   |
| All natural. No Lu-177 (below 0.06 Bq) and no Lu-177m line. The wall reading is the tile itself. |   |   |   |   |   |

**Sheet: Hold points**

| Hold points: decay since 23 January, and the effect of the floor epoxy |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The floor epoxy went on E5 and F5 on 29 Jan (two coats, about 5 mil each). It stops part of the beta radiation, so the probe under-reads on those two squares from then on. |   |   |   |   |   |   |   |
| Gross cpm | 2026-01-23 10:30 | 2026-01-28 09:00 | 2026-02-04 09:00 | 2026-02-18 09:00 | 2026-03-04 09:00 | 2026-03-20 09:00 | 2026-04-08 10:00 |
| Unit | B | A | A | A | A | A | A |
| C5 | 63665 | 48314 | 24083 | 5811 | 1496 | 443 | 177 |
| D4 | 116656 | 92162 | 47498 | 11844 | 2999 | 812 | 338 |
| D5 | 154556 | 124415 | 66181 | 16938 | 4214 | 1128 | 471 |
| E5 | 114553 | 89737 | 17382 | 3997 | 1091 | 308 | 137 |
| F5 | 86396 | 66345 | 12374 | 3089 | 789 | 233 | 123 |
| CT2 | 59230 | 44805 | 22218 | 5394 | 1446 | 384 | 170 |
| dpm/100 cm2, corrected |   |   |   |   |   |   |   |
| C5 | 3,772,815.44 | 2,252,862.46 | 1,083,549.74 | 253275 | 63420.4 | 17139 | 5708.06 |
| D4 | 7,626,849.56 | 4,594,335.28 | 2,212,263.48 | 522732 | 129344 | 33252.1 | 12731.3 |
| D5 | 10,908,527.17 | 6,532,462.99 | 3,169,840.64 | 753792 | 182834 | 47063.7 | 18535.5 |
| E5 | 7,458,844.29 | 4,456,485.26 | 774148 | 173128 | 45703.1 | 11248 | 3963.63 |
| F5 | 5,334,279.40 | 3,178,353.61 | 546681 | 133160 | 32504.4 | 7976.21 | 3353.12 |
| CT2 | 3,482,621.44 | 2,078,401.19 | 996851 | 234815 | 61232.1 | 14564.2 | 5402.77 |
| Apparent half-life since the last count (d) |   |   |   |   |   |   |   |
| C5 |   | 6.6375 | 6.6288 | 6.6762 | 7.0081 | 8.4761 | 12.0045 |
| D4 |   | 6.7523 | 6.6393 | 6.7263 | 6.9484 | 8.1645 | 13.7479 |
| D5 |   | 6.6745 | 6.71 | 6.7562 | 6.8505 | 8.1722 | 14.1645 |
| E5 |   | 6.6449 | 2.772 | 6.4792 | 7.2861 | 7.9105 | 12.6541 |
| F5 |   | 6.6097 | 2.7564 | 6.871 | 6.8814 | 7.894 | 15.2309 |
| CT2 |   | 6.6302 | 6.6036 | 6.7119 | 7.2196 | 7.7225 | 13.3098 |
| Lu-177 alone would stay at 6.6 d. The first interval (Unit B to Unit A) also gives 6.6 to 6.8 d, so the two meters agree once corrected. The climb to 12 d and more in March and April is the Lu-177m showing through. The 2.8 d at E5 and F5 is the epoxy, not decay. |   |   |   |   |   |   |   |
| Epoxy factor = fall at E5 or F5 since 28 Jan / fall at uncoated points |   |   |   |   |   |   |   |
| E5, mean over C5, D4, D5, CT2 |   |   | 2.7738 | 2.9253 | 2.773 | 2.8781 | 3.0193 |
| F5, mean over C5, D4, D5, CT2 |   |   | 2.8014 | 2.7125 | 2.7808 | 2.8947 | 2.5455 |
| The 4 Feb value is used (first count after coating, best statistics). The later values run from about 2.5 to 3.0. This is an estimate to judge by, not a calibrated measurement. |   |   |   |   |   |   |   |

**Sheet: Smears**

| Smears by liquid scintillation, Total region |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dpm per 100 cm2 = (Total cpm - blank) / 0.95 / (area / 100). The last numeric column shows the result put back to the time of collection as if it were all Lu-177; it changes no decision. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Smear | Location | Area (cm2) | Collected | Counted | Region A cpm | Region B cpm | Total cpm | Blank cpm | dpm on smear | Removable dpm/100 cm2 | Upper case: decay to collection | Remark |
| 26-0126 | BLK | blank |   |   | 2026-01-26 08:00 | 9.5 | 17 | 26.5 |   |   |   |   |   |
| 26-0126 | J001 | B3 | 100 | 2026-01-23 11:15 | 2026-01-26 08:03 | 484 | 5834 | 6318 | 26.5 | 6622.63 | 6622.63 | 8930.1 |   |
| 26-0126 | J002 | B4 | 100 | 2026-01-23 11:15 | 2026-01-26 08:06 | 369 | 4519 | 4888 | 26.5 | 5117.37 | 5117.37 | 6901.87 |   |
| 26-0126 | J003 | B5 | 100 | 2026-01-23 11:15 | 2026-01-26 08:09 | 177 | 2104.5 | 2281.5 | 26.5 | 2373.68 | 2373.68 | 3202.12 |   |
| 26-0126 | J004 | C2 | 100 | 2026-01-23 11:15 | 2026-01-26 08:12 | 11 | 25 | 36 | 26.5 | 10 | 10 | 13.493 |   |
| 26-0126 | J005 | C3 | 100 | 2026-01-23 11:15 | 2026-01-26 08:15 | 303 | 3685 | 3988 | 26.5 | 4170 | 4170 | 5627.81 |   |
| 26-0126 | J006 | C4 | 100 | 2026-01-23 11:15 | 2026-01-26 08:18 | 177 | 2060.5 | 2237.5 | 26.5 | 2327.37 | 2327.37 | 3141.69 |   |
| 26-0126 | J007 | E3 | 100 | 2026-01-23 11:15 | 2026-01-26 08:21 | 226 | 2734 | 2960 | 26.5 | 3087.89 | 3087.89 | 4169.22 |   |
| 26-0126 | J008 | E4 | 100 | 2026-01-23 11:15 | 2026-01-26 08:24 | 168.5 | 2199 | 2367.5 | 26.5 | 2464.21 | 2464.21 | 3327.85 |   |
| 26-0126 | J009 | C6 | 100 | 2026-01-23 11:15 | 2026-01-26 08:27 | 178.5 | 2158.5 | 2337 | 26.5 | 2432.11 | 2432.11 | 3285.21 |   |
| 26-0126 | J010 | D2 | 100 | 2026-01-23 11:15 | 2026-01-26 08:30 | 91.5 | 953 | 1044.5 | 26.5 | 1071.58 | 1071.58 | 1447.77 |   |
| 26-0126 | J011 | D3 | 100 | 2026-01-23 11:15 | 2026-01-26 08:33 | 374 | 4444.5 | 4818.5 | 26.5 | 5044.21 | 5044.21 | 6816.52 |   |
| 26-0126 | J012 | D6 | 100 | 2026-01-23 11:15 | 2026-01-26 08:36 | 278 | 3182.5 | 3460.5 | 26.5 | 3614.74 | 3614.74 | 4885.85 |   |
| 26-0126 | J013 | E6 | 100 | 2026-01-23 11:15 | 2026-01-26 08:39 | 106.5 | 1197.5 | 1304 | 26.5 | 1344.74 | 1344.74 | 1818.01 |   |
| 26-0126 | J014 | F4 | 100 | 2026-01-23 11:15 | 2026-01-26 08:42 | 182 | 2049 | 2231 | 26.5 | 2320.53 | 2320.53 | 3137.9 |   |
| 26-0126 | J015 | C5 | 100 | 2026-01-23 11:50 | 2026-01-26 08:45 | 15958 | 199912 | 215870 | 26.5 | 227204 | 227204 | 306523 |   |
| 26-0126 | J016 | D4 | 100 | 2026-01-23 11:50 | 2026-01-26 08:48 | 25672.5 | 322235 | 347908 | 26.5 | 366191 | 366191 | 494137 |   |
| 26-0126 | J017 | D5 | 100 | 2026-01-23 11:50 | 2026-01-26 08:51 | 37575 | 473414 | 510990 | 26.5 | 537856 | 537856 | 725940 |   |
| 26-0126 | J018 | E5 | 100 | 2026-01-23 11:50 | 2026-01-26 08:54 | 28058 | 354754 | 382812 | 26.5 | 402932 | 402932 | 543952 |   |
| 26-0126 | J019 | F5 | 100 | 2026-01-23 11:50 | 2026-01-26 08:57 | 19119.5 | 240282 | 259402 | 26.5 | 273026 | 273026 | 368662 |   |
| 26-0126 | J020 | BN1 | 100 | 2026-01-23 11:50 | 2026-01-26 09:00 | 80.5 | 872 | 952.5 | 26.5 | 974.737 | 974.737 | 1316.45 |   |
| 26-0126 | J021 | BN2 | 100 | 2026-01-23 11:50 | 2026-01-26 09:03 | 152 | 1754 | 1906 | 26.5 | 1978.42 | 1978.42 | 2672.58 |   |
| 26-0126 | J022 | BN3 | 100 | 2026-01-23 11:50 | 2026-01-26 09:06 | 116 | 1395 | 1511 | 26.5 | 1562.63 | 1562.63 | 2111.36 |   |
| 26-0126 | J023 | BN4 | 100 | 2026-01-23 11:50 | 2026-01-26 09:09 | 48 | 601.5 | 649.5 | 26.5 | 655.789 | 655.789 | 886.268 |   |
| 26-0126 | J024 | CT1 | 100 | 2026-01-23 11:50 | 2026-01-26 09:12 | 150.5 | 1767.5 | 1918 | 26.5 | 1991.05 | 1991.05 | 2691.4 |   |
| 26-0126 | J025 | CT2 | 100 | 2026-01-23 11:50 | 2026-01-26 09:15 | 36336.5 | 456569 | 492906 | 26.5 | 518820 | 518820 | 701465 |   |
| 26-0126 | J026 | CT3 | 100 | 2026-01-23 11:50 | 2026-01-26 09:18 | 66.5 | 871.5 | 938 | 26.5 | 959.474 | 959.474 | 1297.53 |   |
| 26-0126 | J027 | W1 | 100 | 2026-01-23 11:50 | 2026-01-26 09:21 | 8 | 16.5 | 24.5 | 26.5 | -2.1053 | -2.1053 | -2.8476 |   |
| 26-0126 | J028 | W2 | 100 | 2026-01-23 11:50 | 2026-01-26 09:24 | 11.5 | 16 | 27.5 | 26.5 | 1.0526 | 1.0526 | 1.4241 |   |
| 26-0126 | J029 | W3 | 100 | 2026-01-23 11:50 | 2026-01-26 09:27 | 12.5 | 18 | 30.5 | 26.5 | 4.2105 | 4.2105 | 5.6977 |   |
| 26-0126 | J030 | W4 | 100 | 2026-01-23 11:50 | 2026-01-26 09:30 | 8.5 | 12.5 | 21 | 26.5 | -5.7895 | -5.7895 | -7.8361 |   |
| 26-0409 | BLK | blank |   |   | 2026-04-09 08:00 | 9 | 17 | 26 |   |   |   |   |   |
| 26-0409 | F001 | A1 | 100 | 2026-04-08 11:30 | 2026-04-09 08:03 | 5.5 | 18 | 23.5 | 26 | -2.6316 | -2.6316 | -2.8774 |   |
| 26-0409 | F002 | A2 | 100 | 2026-04-08 11:30 | 2026-04-09 08:06 | 9.5 | 15 | 24.5 | 26 | -1.5789 | -1.5789 | -1.7268 |   |
| 26-0409 | F003 | A3 | 100 | 2026-04-08 11:30 | 2026-04-09 08:09 | 8.5 | 18.5 | 27 | 26 | 1.0526 | 1.0526 | 1.1514 |   |
| 26-0409 | F004 | A4 | 100 | 2026-04-08 11:30 | 2026-04-09 08:12 | 11 | 17 | 28 | 26 | 2.1053 | 2.1053 | 2.3034 |   |
| 26-0409 | F005 | A5 | 100 | 2026-04-08 11:30 | 2026-04-09 08:15 | 11 | 21 | 32 | 26 | 6.3158 | 6.3158 | 6.9117 |   |
| 26-0409 | F006 | A6 | 100 | 2026-04-08 11:30 | 2026-04-09 08:18 | 9 | 17 | 26 | 26 | 0 | 0 | 0 |   |
| 26-0409 | F007 | B1 | 100 | 2026-04-08 11:30 | 2026-04-09 08:21 | 7.5 | 17 | 24.5 | 26 | -1.5789 | -1.5789 | -1.7287 |   |
| 26-0409 | F008 | B2 | 100 | 2026-04-08 11:30 | 2026-04-09 08:24 | 10 | 22.5 | 32.5 | 26 | 6.8421 | 6.8421 | 7.4925 |   |
| 26-0409 | F009 | B3 | 100 | 2026-04-08 11:30 | 2026-04-09 08:27 | 11.5 | 34.5 | 46 | 26 | 21.0526 | 21.0526 | 23.0589 |   |
| 26-0409 | F010 | B4 | 100 | 2026-04-08 11:30 | 2026-04-09 08:30 | 9 | 21 | 30 | 26 | 4.2105 | 4.2105 | 4.6128 |   |
| 26-0409 | F011 | B5 | 100 | 2026-04-08 11:30 | 2026-04-09 08:33 | 10 | 23 | 33 | 26 | 7.3684 | 7.3684 | 8.0741 |   |
| 26-0409 | F012 | B6 | 100 | 2026-04-08 11:30 | 2026-04-09 08:36 | 7 | 16.5 | 23.5 | 26 | -2.6316 | -2.6316 | -2.8842 |   |
| 26-0409 | F013 | C1 | 100 | 2026-04-08 11:30 | 2026-04-09 08:39 | 8 | 21 | 29 | 26 | 3.1579 | 3.1579 | 3.4618 |   |
| 26-0409 | F014 | C2 | 100 | 2026-04-08 11:30 | 2026-04-09 08:42 | 6.5 | 17.5 | 24 | 26 | -2.1053 | -2.1053 | -2.3084 |   |
| 26-0409 | F015 | C3 | 100 | 2026-04-08 11:30 | 2026-04-09 08:45 | 10.5 | 24 | 34.5 | 26 | 8.9474 | 8.9474 | 9.8128 |   |
| 26-0409 | F016 | C4 | 100 | 2026-04-08 11:30 | 2026-04-09 08:48 | 10.5 | 17.5 | 28 | 26 | 2.1053 | 2.1053 | 2.3094 |   |
| 26-0409 | F017 | C5 | 100 | 2026-04-08 11:30 | 2026-04-09 08:51 | 52.5 | 554 | 606.5 | 26 | 611.053 | 611.053 | 670.45 |   |
| 26-0409 | F018 | C6 | 100 | 2026-04-08 11:30 | 2026-04-09 08:54 | 10 | 20.5 | 30.5 | 26 | 4.7368 | 4.7368 | 5.1984 |   |
| 26-0409 | F019 | D1 | 100 | 2026-04-08 11:30 | 2026-04-09 08:57 | 8.5 | 19.5 | 28 | 26 | 2.1053 | 2.1053 | 2.3109 |   |
| 26-0409 | F020 | D2 | 100 | 2026-04-08 11:30 | 2026-04-09 09:00 | 6 | 18 | 24 | 26 | -2.1053 | -2.1053 | -2.3114 |   |
| 26-0409 | F021 | D3 | 100 | 2026-04-08 11:30 | 2026-04-09 09:03 | 11 | 25.5 | 36.5 | 26 | 11.0526 | 11.0526 | 12.1375 |   |
| 26-0409 | F022 | D4 | 100 | 2026-04-08 11:30 | 2026-04-09 09:06 | 64 | 792 | 856 | 26 | 873.684 | 873.684 | 959.652 |   |
| 26-0409 | F023 | D5 | 100 | 2026-04-08 11:30 | 2026-04-09 09:09 | 108 | 1268 | 1376 | 26 | 1421.05 | 1421.05 | 1561.22 |   |
| 26-0409 | F024 | D6 | 100 | 2026-04-08 11:30 | 2026-04-09 09:12 | 7.5 | 19.5 | 27 | 26 | 1.0526 | 1.0526 | 1.1567 |   |
| 26-0409 | F025 | E1 | 100 | 2026-04-08 13:10 | 2026-04-09 09:15 | 7 | 16 | 23 | 26 | -3.1579 | -3.1579 | -3.4458 |   |

… (36 more rows in the original file)

**Sheet: Final survey**

| Final survey, 8 April 2026, against RS-212 Table 1: all 58 survey units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit A, gross cpm. Net uses the corridor background, except walls, which use the background of the same tile in Rm 121. dpm/100 cm2 = net / 0.148 / 0.155. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L share = 100% unless measured at that location (only D4 was). Beta loss factor = 1 except E5 and F5 (epoxy, Hold points sheet). Sum of fractions = share x result / Group L limit + (1 - share) x result / Group S limit. 1 or less meets the limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey unit | Surface | Pt 1 | Pt 2 | Pt 3 | Pt 4 | Pt 5 (marked) | Mean gross | Highest gross | Back-ground | Average as read, dpm/100 cm2 | Highest as read, dpm/100 cm2 | Removable dpm/100 cm2 | L share | Beta loss factor | Average used |
| A1 | vinyl | 51 | 51 | 39 | 43 | 39 | 44.6 | 51 | 46.1 | -65.388 | 213.601 | -2.6316 | 1 | 1 | -65.388 |
| A2 | vinyl | 44 | 51 | 56 | 39 | 41 | 46.2 | 56 | 46.1 | 4.3592 | 431.561 | -1.5789 | 1 | 1 | 4.3592 |
| A3 | vinyl | 50 | 43 | 44 | 51 | 47 | 47 | 51 | 46.1 | 39.2328 | 213.601 | 1.0526 | 1 | 1 | 39.2328 |
| A4 | vinyl | 55 | 52 | 48 | 47 | 42 | 48.8 | 55 | 46.1 | 117.698 | 387.969 | 2.1053 | 1 | 1 | 117.698 |
| A5 | vinyl | 37 | 49 | 45 | 38 | 43 | 42.4 | 49 | 46.1 | -161.29 | 126.417 | 6.3158 | 1 | 1 | -161.29 |
| A6 | vinyl | 48 | 42 | 51 | 45 | 44 | 46 | 51 | 46.1 | -4.3592 | 213.601 | 0 | 1 | 1 | -4.3592 |
| B1 | vinyl | 46 | 53 | 52 | 49 | 39 | 47.8 | 53 | 46.1 | 74.1064 | 300.785 | -1.5789 | 1 | 1 | 74.1064 |
| B2 | vinyl | 37 | 51 | 38 | 43 | 49 | 43.6 | 51 | 46.1 | -108.98 | 213.601 | 6.8421 | 1 | 1 | -108.98 |
| B3 | vinyl | 57 | 49 | 46 | 55 | 76 | 56.6 | 76 | 46.1 | 457.716 | 1303.4 | 21.0526 | 1 | 1 | 457.716 |
| B4 | vinyl | 48 | 48 | 51 | 48 | 47 | 48.4 | 51 | 46.1 | 100.262 | 213.601 | 4.2105 | 1 | 1 | 100.262 |
| B5 | vinyl | 68 | 42 | 62 | 40 | 64 | 55.2 | 68 | 46.1 | 396.687 | 954.664 | 7.3684 | 1 | 1 | 396.687 |
| B6 | vinyl | 47 | 43 | 40 | 54 | 45 | 45.8 | 54 | 46.1 | -13.0776 | 344.377 | -2.6316 | 1 | 1 | -13.0776 |
| C1 | vinyl | 42 | 39 | 43 | 39 | 48 | 42.2 | 48 | 46.1 | -170.009 | 82.8248 | 3.1579 | 1 | 1 | -170.009 |
| C2 | vinyl | 53 | 41 | 55 | 43 | 42 | 46.8 | 55 | 46.1 | 30.5144 | 387.969 | -2.1053 | 1 | 1 | 30.5144 |
| C3 | vinyl | 52 | 53 | 50 | 35 | 54 | 48.8 | 54 | 46.1 | 117.698 | 344.377 | 8.9474 | 1 | 1 | 117.698 |
| C4 | vinyl | 69 | 40 | 41 | 56 | 57 | 52.6 | 69 | 46.1 | 283.348 | 998.256 | 2.1053 | 1 | 1 | 283.348 |
| C5 | vinyl | 145 | 121 | 141 | 110 | 201 | 143.6 | 201 | 46.1 | 4250.22 | 6752.4 | 611.053 | 1 | 1 | 4250.22 |
| C6 | vinyl | 40 | 44 | 56 | 43 | 59 | 48.4 | 59 | 46.1 | 100.262 | 562.337 | 4.7368 | 1 | 1 | 100.262 |
| D1 | vinyl | 44 | 41 | 46 | 36 | 45 | 42.4 | 46 | 46.1 | -161.29 | -4.3592 | 2.1053 | 1 | 1 | -161.29 |
| D2 | vinyl | 53 | 48 | 53 | 43 | 46 | 48.6 | 53 | 46.1 | 108.98 | 300.785 | -2.1053 | 1 | 1 | 108.98 |
| D3 | vinyl | 42 | 59 | 33 | 45 | 55 | 46.8 | 59 | 46.1 | 30.5144 | 562.337 | 11.0526 | 1 | 1 | 30.5144 |
| D4 | vinyl | 236 | 177 | 220 | 170 | 336 | 227.8 | 336 | 46.1 | 7920.66 | 12637.3 | 873.684 | 0.6541 | 1 | 7920.66 |
| D5 | vinyl | 36 | 43 | 47 | 46 | 446 | 123.6 | 446 | 46.1 | 3378.38 | 17432.4 | 1421.05 | 1 | 1 | 3378.38 |
| D6 | vinyl | 62 | 36 | 54 | 48 | 46 | 49.2 | 62 | 46.1 | 135.135 | 693.112 | 1.0526 | 1 | 1 | 135.135 |
| E1 | vinyl | 56 | 45 | 44 | 51 | 50 | 49.2 | 56 | 46.1 | 135.135 | 431.561 | -3.1579 | 1 | 1 | 135.135 |
| E2 | vinyl | 58 | 49 | 47 | 39 | 48 | 48.2 | 58 | 46.1 | 91.5432 | 518.745 | 2.1053 | 1 | 1 | 91.5432 |
| E3 | vinyl | 55 | 44 | 47 | 35 | 62 | 48.6 | 62 | 46.1 | 108.98 | 693.112 | 4.7368 | 1 | 1 | 108.98 |
| E4 | vinyl | 48 | 52 | 51 | 43 | 51 | 49 | 52 | 46.1 | 126.417 | 257.193 | 0 | 1 | 1 | 126.417 |
| E5 | vinyl | 109 | 85 | 88 | 91 | 144 | 103.4 | 144 | 46.1 | 2497.82 | 4267.65 | 10.5263 | 1 | 2.7738 | 6928.37 |
| E6 | vinyl | 46 | 50 | 46 | 51 | 55 | 49.6 | 55 | 46.1 | 152.572 | 387.969 | 3.6842 | 1 | 1 | 152.572 |
| F1 | vinyl | 47 | 41 | 53 | 42 | 42 | 45 | 53 | 46.1 | -47.9512 | 300.785 | 2.1053 | 1 | 1 | -47.9512 |
| F2 | vinyl | 38 | 41 | 39 | 46 | 44 | 41.6 | 46 | 46.1 | -196.164 | -4.3592 | -3.1579 | 1 | 1 | -196.164 |
| F3 | vinyl | 52 | 35 | 47 | 51 | 38 | 44.6 | 52 | 46.1 | -65.388 | 257.193 | 3.6842 | 1 | 1 | -65.388 |
| F4 | vinyl | 46 | 51 | 51 | 29 | 51 | 45.6 | 51 | 46.1 | -21.796 | 213.601 | 6.8421 | 1 | 1 | -21.796 |
| F5 | vinyl | 112 | 88 | 103 | 108 | 127 | 107.6 | 127 | 46.1 | 2680.91 | 3526.59 | 7.3684 | 1 | 2.8014 | 7510.2 |
| F6 | vinyl | 44 | 49 | 52 | 36 | 39 | 44 | 52 | 46.1 | -91.5432 | 257.193 | 2.1053 | 1 | 1 | -91.5432 |
| BN1 | stainless | 42 | 47 | 60 | 45 | 63 | 51.4 | 63 | 46.1 | 231.037 | 736.704 | 6.3158 | 1 | 1 | 231.037 |
| BN2 | stainless | 55 | 41 | 45 | 27 | 55 | 44.6 | 55 | 46.1 | -65.388 | 387.969 | 2.6316 | 1 | 1 | -65.388 |
| BN3 | stainless | 52 | 47 | 35 | 40 | 65 | 47.8 | 65 | 46.1 | 74.1064 | 823.888 | 3.6842 | 1 | 1 | 74.1064 |
| BN4 | stainless | 48 | 47 | 50 | 37 | 47 | 45.8 | 50 | 46.1 | -13.0776 | 170.009 | 1.0526 | 1 | 1 | -13.0776 |
| CT1 | resin counter | 59 | 51 | 54 | 52 | 43 | 51.8 | 59 | 46.1 | 248.474 | 562.337 | 3.6842 | 1 | 1 | 248.474 |
| CT2 | resin counter | 108 | 102 | 103 | 94 | 185 | 118.4 | 185 | 46.1 | 3151.7 | 6054.93 | 1319.47 | 1 | 1 | 3151.7 |
| CT3 | resin counter | 35 | 44 | 44 | 51 | 43 | 43.4 | 51 | 46.1 | -117.698 | 213.601 | -2.6316 | 1 | 1 | -117.698 |
| W1 | glazed tile | 173 | 177 | 164 | 190 | 161 | 173 | 190 | 172 | 43.592 | 784.656 | -1.5789 | 1 | 1 | 43.592 |
| W2 | glazed tile | 176 | 173 | 175 | 201 | 161 | 177.2 | 201 | 172 | 226.678 | 1264.17 | 0 | 1 | 1 | 226.678 |
| W3 | glazed tile | 172 | 168 | 171 | 168 | 174 | 170.6 | 174 | 172 | -61.0288 | 87.184 | 3.1579 | 1 | 1 | -61.0288 |
| W4 | glazed tile | 187 | 161 | 182 | 166 | 187 | 176.6 | 187 | 172 | 200.523 | 653.88 | -0.5263 | 1 | 1 | 200.523 |
| EQ-01 | L-block shield | 55 | 39 | 40 | 39 |   | 43.25 | 55 | 46.1 | -124.237 | 387.969 | 8.4211 | 1 | 1 | -124.237 |
| EQ-02 | Dose calibrator dipper and well liner | 43 | 53 | 34 | 41 |   | 42.75 | 53 | 46.1 | -146.033 | 300.785 | 39.4737 | 1 | 1 | -146.033 |
| EQ-03 | Stainless tongs | 123 | 119 | 137 | 113 |   | 123 | 137 | 46.1 | 3352.22 | 3962.51 | 1305.26 | 1 | 1 | 3352.22 |
| EQ-04 | Tungsten vial shields (4) | 51 | 56 | 43 | 45 |   | 48.75 | 56 | 46.1 | 115.519 | 431.561 | 7.8947 | 1 | 1 | 115.519 |
| EQ-05 | Utility cart | 190 | 486 | 59 | 42 |   | 194.25 | 486 | 46.1 | 6458.15 | 19176.1 | 268.421 | 1 | 1 | 6458.15 |
| EQ-07 | Hot sink basin and faucet | 51 | 53 | 45 | 49 |   | 49.5 | 53 | 46.1 | 148.213 | 300.785 | 16.3158 | 1 | 1 | 148.213 |
| EQ-08 | Laminar flow hood HF-2 | 45 | 38 | 43 | 49 |   | 43.75 | 49 | 46.1 | -102.441 | 126.417 | 26.3158 | 1 | 1 | -102.441 |
| EQ-10 | Label printer | 46 | 46 | 55 | 59 |   | 51.5 | 59 | 46.1 | 235.397 | 562.337 | -1.5789 | 1 | 1 | 235.397 |
| EQ-11 | Refrigerator handle and door | 32 | 45 | 42 | 38 |   | 39.25 | 45 | 46.1 | -298.605 | -47.9512 | 2.6316 | 1 | 1 | -298.605 |

… (5 more rows and more columns in the original file)

… (3 more sheets in the original file: Waste, Outlook, Letter check)

## Room108\_Final\_Decontamination\_Report.docx

[Open the file](output/Room108_Final_Decontamination_Report.docx) · Word document, 360 KB

**To:** Virginia Singh, Alabama Department of Public Health, Office of Radiation Control; Katherine Hanson, Chair, Corporate Radiation Safety Committee. **From:** Denise Fernandez, Radiation Safety Officer. **Final survey:** 8 April 2026.

#### Summary

**Room 108 can go back into use in part.** Of 58 survey units, 49 meet the limits in our procedure RS-212 and nine do not or could not be fully surveyed. The room can reopen on Monday 20 April if those nine are first isolated and posted (section 7) and the Radiation Safety Officer signs the release.

| **Can return to use**                                                                                                                                                                              | **Must stay out of use**                                                                                                                                                                                                  |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 32 of 36 floor grids; all four benches; counters CT1 and CT3; all four walls; L-block, dose calibrator dipper and liner, vial shields, label printer, refrigerator, sharps shield, transport cases | **Floor D4, D5, E5, F5** and **counter CT2**: over limit. **Tongs EQ-03** and **cart EQ-05**: over limit. **Hot sink EQ-07**: trap and drain never surveyed. **Hood HF-2 (EQ-08)**: plenum and HEPA filter never surveyed |

**What was spilled.** 18.6 GBq (503 mCi) of lutetium-177, at 07:10 on 12 January 2026. The four people in the room were frisked at the door and were clean.

**What is left is mostly lutetium-177m, not lutetium-177.** The lot contained about 0.06% of this longer-lived form, which has a half-life of 160 days. It is why the room did not reach background in March, and the stricter RS-212 limits apply to it.

**None of the five waste containers can go in the ordinary trash, now or later.** All hold material from this lot, so all contain lutetium-177m and must go to the licensed low-level waste broker. This includes W26-008, which already reads background.

**How well each method worked.** The decontamination factor (DF) is contamination before divided by contamination after, with radioactive decay taken out. A DF of 1 means no effect.

| **Average DF**                | **Neutral detergent** | **DTPA solution**     | **Strippable coating** |
|-------------------------------|-----------------------|-----------------------|------------------------|
| Open vinyl floor, first pass  | 3.0                   | **5.5**               | not tested first       |
| Open vinyl floor, second pass | 1.4 (after DTPA)      | 2.5 (after detergent) | not tested second      |
| Open vinyl floor, third pass  | not tested            | not tested            | 1.7                    |
| Stainless benches             | 4.6 (first pass)      | 3.4 (second pass)     | not tested             |
| Seams and joints              | 1.7 (first pass)      | 1.5 (second pass)     | 1.2 (third pass)       |

On open vinyl, DTPA did better than detergent in the same pass. The coating added a modest gain after two wipes. Our January statement that it was the most effective method was wrong and is withdrawn. No method cleared the floor seams.

**Corrections.** Our interim letter of 30 January was also wrong about the sewer (about 6 L of rinse water did go down the hot sink), the walls (never contaminated; the tile is naturally radioactive), the date the room would be clean, and the waste. Section 8 sets these right. Section 9 lists what the records cannot settle.

#### 1 The event and the quantity spilled

At 07:10 on Monday 12 January 2026 a vial of lutetium-177 chloride (lot LC-2601-118) was dropped at the L-block in Room 108, the dispensing room. It cracked on the floor at the line between grids D4 and D5 and splashed the bench fronts, the sink-side counter and a cart. The room was cleared and posted. Four people were in the room; hands, feet and hair were frisked clean at the door. Two pairs of shoe covers were contaminated and bagged. The file holds no air sample or bioassay record.

The certificate gives 37.0 GBq in 4.00 mL at noon on 14 January, two days after the spill. Corrected back to 07:10 on 12 January with the 6.647-day half-life, the vial held 46.5 GBq. By weight 2.40 mL stayed in the vial, so 1.60 mL was lost:

**Spilled: 46.5 GBq × 1.60 / 4.00 = 18.6 GBq (503 mCi) of lutetium-177,** with about 9 MBq (0.24 mCi) of lutetium-177m. This is above the 3.7 GBq (100 mCi) reporting level in RS-212 7.1.

#### 2 What was decontaminated and how

Nineteen floor grids, four benches, three counters and eleven items of equipment were cleaned between 12 and 23 January. Rows A, B1, B2, B6, C1, D1, E1, E2, F1 to F3 and F6 were at background from the start and were not cleaned.

Table 1. Cleaning sequence

| **Date**                 | **Surfaces**                                                                                                     | **Method**                                                                               |
|--------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| 12 Jan, first pass       | B3, B4, B5, C2, C3, C4, E3, E4; seam and joint grids C5, D4, D5, E5, F5; benches BN1 to BN4; counters CT1 to CT3 | Neutral detergent: spray, 2 min, wipe from the outside in                                |
| 12 Jan, first pass       | C6, D2, D3, D6, E6, F4                                                                                           | DTPA solution, 10 g/L: 10 min dwell, wipe, rinse, dry                                    |
| 14 Jan, second pass      | All of the above, methods swapped                                                                                | DTPA where detergent had been used, detergent where DTPA had been used                   |
| 14 to 23 Jan, third pass | All of the cleaned floor grids except C2; counters CT1 to CT3. Benches not coated                                | Strippable coating, 2 coats, left nine days and peeled. It tore along the seam and at D4 |
| 15 Jan                   | C2                                                                                                               | Cut vinyl, about 40 × 40 cm, removed and replaced. Slab underneath at background         |
| 12 and 14 Jan            | Walls W1 to W4                                                                                                   | Detergent, then DTPA. No change, because there was nothing to remove (section 5)         |
| 12 to 23 Jan             | Equipment                                                                                                        | Detergent or DTPA by wipe, brush or soak; pad scrub on the tongs. Listed in Appendix B   |
| 16 Jan                   | Hood HF-2                                                                                                        | Turned off. Prefilter pulled, 920 cpm on the upstream face. Nothing beyond it was opened |

Two later events affect the results. On 14 January the cart with hot casters was rolled over B3 and put contamination back on it. On 29 January Facilities cleaned the lifted seam in E5 and F5 and put two coats of clear epoxy over both grids.

#### 3 How well each method worked

Every DF compares two readings at the same marked point. Four corrections were made to each reading: the meter’s dead time, background, the different efficiencies of the two meters, and decay between surveys. The raw ratios in our January letter had none of these. Between the second and third surveys decay alone cut every reading by a factor of 2.5, and the change to the less efficient Unit B by a further 1.2. Together they made up most of the 5.0 we quoted for the coating.

The four benches give a check. Nothing was done to them between those two surveys, so their DF should be 1.0. It is **0.99**.

Figure 1. Decontamination factor at each marked point. Bars and figures are averages

(picture: Dot plot of decontamination factors by surface, pass and method)

Table 2. Average DF, with range and number of points

| **Surface and pass**    | **Neutral detergent**    | **DTPA solution**        | **Strippable coating**   |
|-------------------------|--------------------------|--------------------------|--------------------------|
| Open vinyl, 1st         | 3.0 (2.5 to 3.8; 8)      | 5.5 (5.1 to 6.3; 6)      | –                        |
| Open vinyl, 2nd         | 1.4 (1.3 to 1.5; 6)      | 2.5 (2.3 to 2.8; 7)      | –                        |
| Open vinyl, 3rd         | –                        | –                        | 1.7 (1.5 to 1.8; 12)     |
| Stainless benches       | 1st: 4.6 (4.4 to 5.2; 4) | 2nd: 3.4 (3.2 to 3.6; 4) | –                        |
| Resin counters CT1, CT3 | 1st: 2.6 (2.5 to 2.7; 2) | 2nd: 2.2 (2.1 to 2.2; 2) | 3rd: 1.6 (1.5 to 1.8; 2) |
| Seams and joints        | 1st: 1.7 (1.7 to 1.8; 2) | 2nd: 1.5 (1.5 to 1.5; 5) | 3rd: 1.2 (1.2 to 1.3; 6) |

**What the numbers support for stocking**

- **DTPA solution:** the better first wipe on open vinyl. It removed 82% in one pass, against 67% for detergent, and the two ranges do not overlap.

- **Neutral detergent:** worked well on stainless steel (78% in one pass). DTPA was never tried first on steel or resin, so the two cannot be ranked there.

- **Order on vinyl:** matters little if both are used. Detergent then DTPA gives about 7; DTPA then detergent about 8.

- **Strippable coating:** removed about 40% of what two wipes had left. It was only tested third, so it cannot be ranked against a first wipe. These results do not support stocking it as the most effective method.

- **Seams and joints:** no method did well, and at four of the six points the first reading was over range so the first-pass DF is unknown. Cutting out the vinyl at C2 did work.

**Limits of this evidence.** It is one spill of one chemical form on one floor. Which grids got which wipe first depended on the detergent supply and on which side each technician was working, not on a random choice. Left out of the averages: B3 after the cart crossed it, C2 after it was cut, and all over-range readings. Equipment DFs (Appendix B) cover all cleaning of an item together and cannot be credited to one method.

#### 4 What is left: lutetium-177m

The counting laboratory’s nuclide library does not include lutetium-177m. Its report (CL-26-0413) therefore listed eleven lines from the D4 floor plug as “not matched” and credited some of the lutetium-177m photons to lutetium-177. All eleven lines are lutetium-177m lines, and each gives the same activity.

Table 3. Gamma results, corrected for lutetium-177m

| **Sample**                        | **Lu-177m**                    | **Lu-177, corrected**   | **Lu-177, as reported** |
|-----------------------------------|--------------------------------|-------------------------|-------------------------|
| D4 vinyl plug, 10 cm², 10 April   | 13.5 Bq (lines agree to 1.4%)  | 6.3 Bq                  | 80.8 Bq                 |
| W26-004 absorbent, 5 g, 11 April  | 2,710 Bq (lines agree to 0.4%) | 1,380 Bq                | 16,345 Bq               |
| W2 wall tile chip, 31 g, 11 April | None                           | None, less than 0.06 Bq | None                    |

Worked back to 14 January, the W26-004 sample held 0.059% lutetium-177m. The certificate states 0.06% other lutetium, so the material was within its specification. The hold-point readings show the same thing: they followed the 6.6-day half-life until early March, then slowed.

Figure 2. Hold points since 23 January. By April the readings are several times higher than lutetium-177 alone would give

(picture: Log plot of hold point readings against time compared with pure lutetium-177 decay)

RS-212 puts nuclides with half-lives over 120 days in Group L, with stricter limits. At D4 the plug gives a measured share of 65% Group L on the survey day, so the sum of fractions is used there. No other location has a measured share, so the Group L limits apply to the whole result, as RS-212 3.2 requires.

#### 5 Final survey, 8 April 2026

##### Instruments and limits

| **Measurement**                                                | **Instrument**                                                    | **Calibration and efficiency**                           |
|----------------------------------------------------------------|-------------------------------------------------------------------|----------------------------------------------------------|
| Direct readings: final survey and all others except 23 January | Unit A: Ludlum 2241-2 with 44-9 pancake GM, S/N 284417 / PR291066 | CIC-25-3391, due 18 Aug 2026. 0.148 for Lu-177, 15.5 cm² |
| Direct readings, 23 January                                    | Unit B: same model, S/N 251980 / PR240318                         | CIC-25-3402, due 21 Aug 2026. 0.121 for Lu-177, 15.5 cm² |
| Smears                                                         | Tri-Carb 2910TR liquid scintillation counter, Total region        | Efficiency 0.95                                          |
| Gamma samples                                                  | HPGe detector 2, Central Counting Laboratory, Memphis             | Report CL-26-0413                                        |

The meters passed their source check on every survey day. Five 1-minute readings were taken on each surface and four on each item of equipment, with one smear each. Background was 46.1 cpm. A single reading can detect about 1,150 dpm/100 cm² (2,300 on tile). The certificate gives no efficiency for lutetium-177m. At D4 the meter, using the lutetium-177 value, gave 12,640 dpm/100 cm² and the laboratory plug gave 12,470, so on this one comparison the value holds for this residue.

Table 4. RS-212 Table 1 limits, dpm per 100 cm² above background

| **Group**                              | **Average** | **Maximum** | **Removable** |
|----------------------------------------|-------------|-------------|---------------|
| S: half-life 120 days or less (Lu-177) | 22,000      | 66,000      | 2,200         |
| L: half-life over 120 days (Lu-177m)   | 5,000       | 15,000      | 1,000         |

##### Results

Appendix A gives every survey unit. The units that do not meet the limits, and the one that passes with the least margin, are:

Table 5. Units over or close to a limit, dpm per 100 cm². The limit exceeded is in bold

| **Unit**              | **Average**                                | **Highest**                             | **Removable**    | **Result**                                                                 |
|-----------------------|--------------------------------------------|-----------------------------------------|------------------|----------------------------------------------------------------------------|
| D4, patch joint       | **7,920**                                  | 12,640                                  | 874              | HOLD. Sum of fractions for the average is 1.16 with the measured 65% share |
| D5, seam              | 3,380                                      | **17,430**                              | **1,421**        | HOLD. One spot at the seam; the other four readings are at background      |
| E5, seam              | 2,500 as read; **about 6,900** under epoxy | 4,270 as read; about 11,800 under epoxy | 11, on the epoxy | HOLD. See below                                                            |
| F5, seam              | 2,680 as read; **about 7,500** under epoxy | 3,530 as read; about 9,900 under epoxy  | 7, on the epoxy  | HOLD. See below                                                            |
| CT2, backsplash joint | 3,150                                      | 6,050                                   | **1,319**        | HOLD                                                                       |
| EQ-03 tongs           | 3,350                                      | 3,960                                   | **1,305**        | HOLD. 457 dpm on 35 cm², scaled to 100 cm²                                 |
| EQ-05 cart casters    | **6,460**                                  | **19,180**                              | 268              | HOLD. A gamma measurement on the casters could change this result          |
| C5, seam              | 4,250                                      | 6,750                                   | 611              | Meets limits, at 85% of the average limit                                  |

**E5 and F5.** As read, these two grids look as if they pass. They do not. The epoxy stops much of the beta radiation the probe counts. Between 28 January and 4 February the readings there fell 2.8 times more than at the four uncoated points. With that loss put back, both averages are over 5,000. The factor is an estimate, but anything above 2.0 at E5 or 1.9 at F5 gives the same answer, and every later count gives 2.5 or more. The smears are of the epoxy surface only.

**Walls W1 to W4.** The walls read about 173 cpm. The same tile in the break room (Room 121), where no radioactive material is used, reads 172. The chip from W2 shows only natural potassium, thorium and uranium-series lines. The walls were never contaminated and meet the limits.

**Hot sink smear.** The first count of the sink smear gave 2,342 cpm, almost all in the lowest energy region. The sink had been wiped with bleach that morning, which makes the counting liquid glow. Kept in the dark, the vial fell to 117.5 and then 41.5 cpm. The last count is used: 16 dpm/100 cm². The basin and faucet meet the limits. The trap and drain were not surveyed.

#### 6 Waste

RS-212 6.1 allows decay in storage only if **every** radionuclide in the container has a half-life of 120 days or less. Lutetium-177m does not qualify, so holding the containers longer does not help. All five go to the licensed low-level waste broker.

Table 6. Room 108 waste in Room 117. Contact readings, unshielded; background 0.02 mR/h

| **Container** | **Contents**                                       | **Net kg** | **23 Jan mR/h** | **8 Apr mR/h** | **Status**      |
|---------------|----------------------------------------------------|------------|-----------------|----------------|-----------------|
| W26-004       | Absorbents, cracked vial with 2.40 mL, shoe covers | 11.3       | 49.46           | 1.58           | HOLD for broker |
| W26-005       | Detergent wipes, gloves, gowns                     | 9.6        | 2.74            | 0.11           | HOLD for broker |
| W26-006       | DTPA wipes, solidified rinse (buckets 2 to 5)      | 27.8       | 5.95            | 0.21           | HOLD for broker |
| W26-007       | C2 vinyl, stool EQ-06, keyboard and mouse EQ-09    | 19.2       | 0.32            | 0.03           | HOLD for broker |
| W26-008       | Peeled coating, HF-2 prefilter                     | 7.4        | 0.14            | 0.02           | HOLD for broker |

Only W26-004 was sampled, but all five hold material from the same lot. The four that still read above background have fallen by the same factor since 23 January, about 30. Lutetium-177 alone would have fallen about 2,500 times. On the same pattern W26-008 would now read about 0.004 mR/h above background, which this meter cannot show. Its background reading does not mean it is free of lutetium-177m.

The sample from the top of W26-004 held about 540 Bq/g of lutetium-177m. It does not include the cracked vial, which held about 13 MBq of lutetium-177m when it went in. The waste log lists lutetium-177 only. Lutetium-177m must be added to the log and the labels, and the labels must not be defaced.

Containers W26-003 (Room 106) and W26-009 (Room 104) in the same log are not from this event.

##### Release to the sewer

At 14:20 on 12 January the first rinse bucket, about 6 L, was poured down the hot sink. It was not sampled. Bucket 2 measured 3.1 MBq/L. If bucket 1 was the same, the release was about **19 MBq (0.5 mCi)** of lutetium-177. Bucket 1 was the first rinse off the floor, so the true figure is probably higher. Some of it, including lutetium-177m, may still be in the trap and drain.

#### 7 Where everything stands and what must happen before the room opens

Table 7. Present status

| **Group**               | **Return to use**                                                                                                                           | **Stay out of use**                                                              |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| Floor, 36 grids         | 32: all except those at right                                                                                                               | HOLD 4: D4, D5, E5, F5                                                           |
| Benches and counters, 7 | 6: BN1 to BN4, CT1, CT3                                                                                                                     | HOLD 1: CT2                                                                      |
| Walls, 4                | 4: W1 to W4                                                                                                                                 | None                                                                             |
| Equipment, 11 items     | 7: EQ-01 L-block, EQ-02 dipper and liner, EQ-04 vial shields, EQ-10 printer, EQ-11 refrigerator, EQ-12 sharps shield, EQ-13 transport cases | HOLD 4: EQ-03 tongs, EQ-05 cart, EQ-07 sink with trap and drain, EQ-08 hood HF-2 |
| Equipment discarded     | –                                                                                                                                           | EQ-06 stool, EQ-09 keyboard and mouse: in W26-007                                |
| Waste                   | –                                                                                                                                           | W26-004 to W26-008: held in Room 117 for the broker                              |

RS-212 3.3 allows a partial return when the units that fail are physically isolated and posted. Before anyone works in the room:

1.  Cover, barrier and post D4, D5, E5, F5 and CT2. The covers and lead came off on 8 April, and the floor at D4 has an open 10 cm² hole where the plug was cut.

2.  Shut off and tag the hot sink. Post the floor under it: the trap weeps, and that floor has not been surveyed.

3.  Lock off and tag hood HF-2. Do not run it.

4.  Confirm that tongs EQ-03 and cart EQ-05 are bagged, labeled and in a posted area.

5.  Radiation Safety Officer signs the partial release below.

With the hood and hot sink out of use, only work that needs neither can be done in Room 108. A person can still reach the benches and CT3 through column 6, and CT1 through E4 and F4.

Figure 3. Room 108 on 8 April 2026. Hatched = stay out of use. Tongs EQ-03 and cart EQ-05 are also held

(picture: Floor plan of Room 108 showing held grids D4, D5, E5, F5, counter CT2, the hot sink and hood HF-2)

##### Getting the held items back

Waiting will work for most of them, but slowly. If all the residue were lutetium-177m, the latest dates to meet the limits by decay alone would be: EQ-05 7 June, EQ-03 9 June, CT2 12 June, E5 23 June, D5 29 June, F5 12 July, D4 24 July. Each needs a new survey, and E5 and F5 cannot be shown to pass with a beta probe while the epoxy is on. Cutting out the seam vinyl in D4, D5, E5 and F5 and surveying the slab, as was done at C2, is likely to be quicker. The vinyl would go to the broker.

**Partial release of Room 108 under RS-212 3.3, conditions 1 to 4 confirmed:**

Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 8 Corrections to our letter of 30 January 2026

| **The letter said**                                                                                                                                      | **The record shows**                                                                                                                                                      |
|----------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Average reductions: detergent 2.8, DTPA 3.8, strippable coating 5.0. The coating was the most effective method and we plan to stock it at all pharmacies | These were raw ratios with decay and the change of meter left in and all passes mixed. The corrected figures are in Table 2. The statement about the coating is withdrawn |
| Nothing was released to the sewer. All liquids were collected and solidified                                                                             | About 6 L of unsampled first rinse went down the hot sink on 12 January. Buckets 2 to 5 were solidified (section 6)                                                       |
| Walls W1 to W4 retain fixed contamination of about 5,500 dpm/100 cm²                                                                                     | The walls are not contaminated. The reading is natural radioactivity in the tile                                                                                          |
| The remaining activity is lutetium-177 and every surface should be at background by 20 March                                                             | Lutetium-177m, half-life 160 days, is also present. Nine survey units are still held                                                                                      |
| All five waste containers will be disposed of as ordinary trash after 31 March                                                                           | None may be. All five are held for the low-level waste broker                                                                                                             |
| Readings on the open floor fell from as high as 165,000 cpm to 7,500 cpm or less                                                                         | True for the open floor, but the seam grids and CT2 were not mentioned. On 23 January they still read 59,000 to 155,000 cpm. Much of the fall was decay                   |

#### 9 What the records cannot settle

The Radiation Safety Officer will follow up each of these.

| **Open item**                                                                                                                                                                                                     | **What is needed**                                                                                                                   |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Sewer release.** Amount and concentration unknown                                                                                                                                                               | Building water use for January, to compare with the sewer discharge limit, and a decision on any further report to the State         |
| **Sink trap and drain (work order 226-0398).** Never opened; weeping                                                                                                                                              | Radiation safety staff present when it is opened. Survey and sample of trap, drain and the floor below. No plumbing work before then |
| **Hood HF-2 plenum and HEPA filter.** Not surveyed                                                                                                                                                                | Service contractor to open the plenum panel, with a survey                                                                           |
| **Floor work on 29 January.** Facilities cleaned the edges of the E5 and F5 seam the day after it read 66,000 to 90,000 cpm. No exit survey of people or tools is recorded, nor where the cleaning materials went | Statements from those present; survey of the tools; location of the waste                                                            |
| **Covers and lead removed 8 April.** No survey or location recorded                                                                                                                                               | Locate and survey. Contaminated plastic goes to the broker                                                                           |
| **Waste package for the broker.** The vial went into W26-004 with 2.40 mL of liquid in it. The log does not say whether the lead pig went in too. Four containers have not been assayed                           | Check the drum contents and broker acceptance rules for liquid and lead; assay for lutetium-177m                                     |
| **Laboratory library.** Lutetium-177m is missing. The emission data used here are published values that are not in our file                                                                                       | Laboratory to add lutetium-177m, confirm the values and reissue CL-26-0413. Record the return or disposal of the three samples       |
| **Other lutetium-177 waste.** Product of this type may carry lutetium-177m wherever it is used                                                                                                                    | Check whether lutetium-177 waste at our pharmacies is being held for decay and discarded as trash                                    |
| **Two checks not recorded.** No meter source check is logged for 16 January (prefilter) or 10 April (break-room tile)                                                                                             | None for the walls: the W2 chip supports the result independently. The prefilter reading is indicative only                          |

The workbook Room108_Calculations.xlsx carries every calculation from raw counts to the results above.

Submitted by:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Denise Fernandez  
Radiation Safety Officer, Nuclear Pharmacy Services  
Kincaid Lowery Health Distribution, Inc.

#### Appendix A Final survey results and status, every survey unit

dpm per 100 cm² above background, 8 April 2026, rounded to 10. Results below background are shown as negative. “Highest fraction” is the largest of the three results as a fraction of its limit; more than 1 fails. E5 and F5 show the estimate under the epoxy. Walls use the tile background.

| **Unit** | **Surface or item**           | **Average** | **Highest** | **Removable** | **Highest fraction** | **Status** |
|----------|-------------------------------|-------------|-------------|---------------|----------------------|------------|
| A1       | vinyl                         | −70         | 210         | −3            | 0.01                 | Return     |
| A2       | vinyl                         | 0           | 430         | −2            | 0.03                 | Return     |
| A3       | vinyl                         | 40          | 210         | 1             | 0.01                 | Return     |
| A4       | vinyl                         | 120         | 390         | 2             | 0.03                 | Return     |
| A5       | vinyl                         | −160        | 130         | 6             | 0.01                 | Return     |
| A6       | vinyl                         | 0           | 210         | 0             | 0.01                 | Return     |
| B1       | vinyl                         | 70          | 300         | −2            | 0.02                 | Return     |
| B2       | vinyl                         | −110        | 210         | 7             | 0.01                 | Return     |
| B3       | vinyl                         | 460         | 1,300       | 21            | 0.09                 | Return     |
| B4       | vinyl                         | 100         | 210         | 4             | 0.02                 | Return     |
| B5       | vinyl                         | 400         | 950         | 7             | 0.08                 | Return     |
| B6       | vinyl                         | −10         | 340         | −3            | 0.02                 | Return     |
| C1       | vinyl                         | −170        | 80          | 3             | 0.01                 | Return     |
| C2       | vinyl                         | 30          | 390         | −2            | 0.03                 | Return     |
| C3       | vinyl                         | 120         | 340         | 9             | 0.02                 | Return     |
| C4       | vinyl                         | 280         | 1,000       | 2             | 0.07                 | Return     |
| C5       | vinyl                         | 4,250       | 6,750       | 611           | 0.85                 | Return     |
| C6       | vinyl                         | 100         | 560         | 5             | 0.04                 | Return     |
| D1       | vinyl                         | −160        | 0           | 2             | 0.00                 | Return     |
| D2       | vinyl                         | 110         | 300         | −2            | 0.02                 | Return     |
| D3       | vinyl                         | 30          | 560         | 11            | 0.04                 | Return     |
| D4       | vinyl                         | 7,920       | 12,640      | 874           | 1.16                 | HOLD       |
| D5       | vinyl                         | 3,380       | 17,430      | 1,421         | 1.42                 | HOLD       |
| D6       | vinyl                         | 140         | 690         | 1             | 0.05                 | Return     |
| E1       | vinyl                         | 140         | 430         | −3            | 0.03                 | Return     |
| E2       | vinyl                         | 90          | 520         | 2             | 0.03                 | Return     |
| E3       | vinyl                         | 110         | 690         | 5             | 0.05                 | Return     |
| E4       | vinyl                         | 130         | 260         | 0             | 0.03                 | Return     |
| E5       | vinyl                         | 6,930\*     | 11,840\*    | 11            | 1.39                 | HOLD       |
| E6       | vinyl                         | 150         | 390         | 4             | 0.03                 | Return     |
| F1       | vinyl                         | −50         | 300         | 2             | 0.02                 | Return     |
| F2       | vinyl                         | −200        | 0           | −3            | 0.00                 | Return     |
| F3       | vinyl                         | −70         | 260         | 4             | 0.02                 | Return     |
| F4       | vinyl                         | −20         | 210         | 7             | 0.01                 | Return     |
| F5       | vinyl                         | 7,510\*     | 9,880\*     | 7             | 1.50                 | HOLD       |
| F6       | vinyl                         | −90         | 260         | 2             | 0.02                 | Return     |
| BN1      | stainless                     | 230         | 740         | 6             | 0.05                 | Return     |
| BN2      | stainless                     | −70         | 390         | 3             | 0.03                 | Return     |
| BN3      | stainless                     | 70          | 820         | 4             | 0.05                 | Return     |
| BN4      | stainless                     | −10         | 170         | 1             | 0.01                 | Return     |
| CT1      | resin counter                 | 250         | 560         | 4             | 0.05                 | Return     |
| CT2      | resin counter                 | 3,150       | 6,050       | 1,319         | 1.32                 | HOLD       |
| CT3      | resin counter                 | −120        | 210         | −3            | 0.01                 | Return     |
| W1       | glazed tile                   | 40          | 780         | −2            | 0.05                 | Return     |
| W2       | glazed tile                   | 230         | 1,260       | 0             | 0.08                 | Return     |
| W3       | glazed tile                   | −60         | 90          | 3             | 0.01                 | Return     |
| W4       | glazed tile                   | 200         | 650         | −1            | 0.04                 | Return     |
| EQ-01    | L-block shield                | −120        | 390         | 8             | 0.03                 | Return     |
| EQ-02    | Dose calibrator dipper, liner | −150        | 300         | 39            | 0.04                 | Return     |
| EQ-03    | Stainless tongs               | 3,350       | 3,960       | 1,305         | 1.31                 | HOLD       |
| EQ-04    | Tungsten vial shields (4)     | 120         | 430         | 8             | 0.03                 | Return     |
| EQ-05    | Utility cart                  | 6,460       | 19,180      | 268           | 1.29                 | HOLD       |
| EQ-07    | Hot sink basin and faucet     | 150         | 300         | 16            | 0.03                 | HOLD       |
| EQ-08    | Hood HF-2                     | −100        | 130         | 26            | 0.03                 | HOLD       |
| EQ-10    | Label printer                 | 240         | 560         | −2            | 0.05                 | Return     |
| EQ-11    | Refrigerator handle and door  | −300        | −50         | 3             | 0.00                 | Return     |
| EQ-12    | Sharps container shield       | −50         | 170         | 10            | 0.01                 | Return     |
| EQ-13    | Dose transport cases (2)      | −60         | 80          | −3            | 0.01                 | Return     |

\* Estimated with the epoxy correction. As read: E5 2,500 and 4,270; F5 2,680 and 3,530. EQ-07 and EQ-08 meet the limits on the surfaces reached and are held because the trap and drain, and the plenum and HEPA filter, were not surveyed.

#### Appendix B Readings and decontamination factors by location


… (the rest is in the original file)
