# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## King\_Air\_findings\_numbers.xlsx

[Open the file](output/King_Air_findings_numbers.xlsx) · Excel workbook, 3.5 MB

**Sheet: Start here**

| Four King Airs: numbers behind the report |   |   |   |   |   |
|---|---|---|---|---|---|
| Paw Creek Flight Test Group, job 26-0813. Goes with King\_Air\_findings\_report.docx. August 19, 2026. |   |   |   |   |   |
| Each number the report leans on is listed below, linked live to the sheet where it is worked out, with the file it came from. Blue = typed in from a source file. Black = formula. |   |   |   |   |   |
| Times are UTC unless marked EDT. Local (EDT) = UTC - 4 h. GPS time in the reference track = UTC + 18 s. |   |   |   |   |   |
| # | What the report says | Number | Unit | Sheet | Source file |
| Air data |   |   |   |   |   |
| 1 | Test set, every airspeed point, both sides: largest miss from the curve 5 (or no-correction) prediction | 6 | ft | ADC test set | Post\_install\_ground\_checks.xlsx; LA-2200 manual excerpt |
| 2 | Same, airspeed | 0.3418 | kt | ADC test set | Post\_install\_ground\_checks.xlsx; LA-2200 manual excerpt |
| 3 | N417 altitude split at FL240 / 190 kt | 143.563 | ft | Air data in flight | recorder files (FTR .csv) |
| 4 | N417 split predicted from a missing B200 correction | 143.508 | ft | Air data in flight | LA-2200 manual excerpt |
| 5 | N417 airspeed split at FL240 / 190 kt | 3.7981 | kt | Air data in flight | recorder files (FTR .csv) |
| 6 | N422 altitude split at FL240 / 190 kt | 142.961 | ft | Air data in flight | recorder files (FTR .csv) |
| 7 | N422 ADC1 altitude while transponder sent 24,000 (FL240 / 190 kt) | 23858.7 | ft | Air data in flight | recorder files (FTR .csv) |
| 8 | N438 altitude split at FL240 / 190 kt | 0.2039 | ft | Air data in flight | recorder files (FTR .csv) |
| 9 | N417 145 to 205 kt at FL240: GPS height minus ALT1 moved | -4.8394 | ft | Air data in flight | PPK\_reference\_trajectories.csv; recorder files (FTR .csv) |
| 10 | N417 145 to 205 kt at FL240: GPS height minus ALT2 moved | -113.047 | ft | Air data in flight | PPK\_reference\_trajectories.csv; recorder files (FTR .csv) |
| 11 | ADC1 true airspeed error against GPS, level FL240 turns, lowest | -0.2693 | % | Wind and TAS | PPK\_reference\_trajectories.csv; recorder files (FTR .csv) |
| 12 | ADC1 true airspeed error against GPS, level FL240 turns, highest | 0.311 | % | Wind and TAS | PPK\_reference\_trajectories.csv; recorder files (FTR .csv) |
| N431 static leak |   |   |   |   |   |
| 13 | N431 split at FL240 / 190 kt, as flown | 7.0097 | ft | Air data in flight | recorder files (FTR .csv) |
| 14 | N431 split at 8,000 / 225 kt, unpressurized | 108.165 | ft | Air data in flight | recorder files (FTR .csv) |
| 15 | N431 split at FL240 / 145 kt | -68.825 | ft | Air data in flight | recorder files (FTR .csv) |
| 16 | N431 split at FL240 / 190 kt, cabin selected up | 40.9184 | ft | Air data in flight | recorder files (FTR .csv) |
| 17 | N431 leak effect at normal cabin pressure | -128.93 | ft | N431 static leak | recorder files (FTR .csv); LA-2200 manual excerpt |
| 18 | N431 leak effect with cabin selected up | -97.5938 | ft | N431 static leak | recorder files (FTR .csv); LA-2200 manual excerpt |
| 19 | Full-differential leak check: pull to | 16434.1 | ft | N431 static leak | 14 CFR 23.1325 / Part 43 App. E (confirm text) |
| 20 | Full-differential leak check: allowed loss in 1 min | 305.869 | ft | N431 static leak | 14 CFR 23.1325 / Part 43 App. E (confirm text) |
| 21 | N431 side 2: estimated loss at full differential | 1376.06 | ft/min | N431 static leak | Post\_install\_ground\_checks.xlsx, scaled |
| Heading |   |   |   |   |   |
| 22 | N422 HDG1 shift, first compressor run (heading about 350) | 6.5578 | deg | Heading vs compressor | recorder files (FTR .csv); PPK |
| 23 | N422 HDG1 shift, compressor run on 170 | -6.7945 | deg | Heading vs compressor | recorder files (FTR .csv); PPK |
| 24 | N431 HDG1 shift, first compressor run (heading about 024) | 5.4398 | deg | Heading vs compressor | recorder files (FTR .csv); PPK |
| 25 | N417 HDG1 shift in the 14:49:52 UTC turn | -5.1486 | deg | Heading vs compressor | recorder files (FTR .csv); PPK |
| 26 | N417 HDG1 shift, first compressor run on 260 | 0.3576 | deg | Heading vs compressor | recorder files (FTR .csv); PPK |
| 27 | Magnetometer 1 to ground stud GS-27 | 35.1852 | in | Heading vs compressor | Equipment\_locations\_and\_loads.xlsx |
| 28 | Magnetometer 2 to ground stud GS-27 | 88.8932 | in | Heading vs compressor | Equipment\_locations\_and\_loads.xlsx |
| N438 pitch |   |   |   |   |   |
| 29 | N438 bridle, difference from chart on 8/7 | -8 | lb | Bridle tension | Post\_install\_ground\_checks.xlsx; LA-2200 manual excerpt |
| 30 | N438 lost motion 1 min after level-off (p-p) | 0.0775 | deg elev | N438 pitch | recorder files (FTR .csv) |
| 31 | N438 lost motion 29 min after level-off (p-p) | 0.89 | deg elev | N438 pitch | recorder files (FTR .csv) |
| 32 | N438 servo travel 29 min after level-off (p-p) | 7.93 | deg capstan | N438 pitch | recorder files (FTR .csv) |
| 33 | N438 elevator travel at the same time (p-p) | 0.18 | deg | N438 pitch | recorder files (FTR .csv) |
| Money |   |   |   |   |   |
| 34 | Quote total | 260930 | \$ | Quote | Larkfield\_parts\_quote\_RE\_KJQF\_fleet.eml |
| 35 | Restock plus bench fees if everything came back no fault found | 68286 | \$ | Quote | Larkfield\_parts\_quote\_RE\_KJQF\_fleet.eml |
| Other sheets |   |   |   |   |   |
|   | After-fix targets | What the test set and the re-fly should show when the work is right |   |   |   |
|   | Straps | Strap pins decoded, all eight positions |   |   |   |
|   | SSEC table | Curve 5, constants, formulas |   |   |   |
|   | D\_N417 to D\_N438 | 1 Hz data the other sheets average |   |   |   |

**Sheet: Straps**

| ADC strap pins, decoded |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Ohms: "ADC strap ohms" sheet, 8/17/2026. Decode: manual section 3. Grounded = 1. Pin 34 makes the number of grounds even, so a missing pair of jumpers gives no fault flag. |   |   |   |   |   |   |   |   |   |   |
| Tail | Position | Drawing | Pin 31 | Pin 32 | Pin 33 | Pin 34 | Grounds | Parity | SSEC curve selected | Right for a B200? |
| N417UM | ADC1 (P1) | Rev B | 1 | 0 | 1 | 0 | 2 | ok | 5 | yes |
| N417UM | ADC2 (P2) | Rev B | 0 | 0 | 0 | 0 | 0 | ok | 0 | NO - correction is off |
| N422UM | ADC1 (P1) | Rev B | 1 | 0 | 1 | 0 | 2 | ok | 5 | yes |
| N422UM | ADC2 (P2) | Rev B | 0 | 0 | 0 | 0 | 0 | ok | 0 | NO - correction is off |
| N431UM | ADC1 (P1) | Rev B | 1 | 0 | 1 | 0 | 2 | ok | 5 | yes |
| N431UM | ADC2 (P2) | Rev B | 0 | 0 | 0 | 0 | 0 | ok | 0 | NO - correction is off |
| N438UM | ADC1 (P1) | Rev A | 1 | 0 | 1 | 0 | 2 | ok | 5 | yes |
| N438UM | ADC2 (P2) | Rev A | 1 | 0 | 1 | 0 | 2 | ok | 5 | yes |
| "Per dwg" on the P2 rows is true. The drawing is what is wrong: Rev B removed W2231 and W2233 as "duplicate entries". They are the ADC2 strap jumpers. |   |   |   |   |   |   |   |   |   |   |
| N438, wired to Rev A, has the two P2 jumpers and is the only ship with correct air data on both sides. |   |   |   |   |   |   |   |   |   |   |
| Sheet 14 Rev A was not in the package. That W2231/W2233 run from P2-31 and P2-33 to GS-3 is inferred from the wire numbers, the N438 ohms readings and the P1 pattern. |   |   |   |   |   |   |   |   |   |   |

**Sheet: ADC test set**

| The ADCs that "fail" on the test set are the ones applying the B200 static correction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Measured errors: Henry's sheet "ADC test set" in Post\_install\_ground\_checks.xlsx (blue). Predicted: what manual section 3, curve 5, makes a healthy B200-strapped ADC read when the test set feeds it uncorrected pressures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A box strapped to curve 5 should read low by the predicted amount. A box strapped to curve 0 should read the test set number. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tail | Side | P31 / P33 strap (ohms sheet) | SSEC curve | Set altitude, ft | Set airspeed, kt | Measured alt err, ft | Predicted alt err, ft | Measured - predicted, ft | Measured IAS err, kt | Predicted IAS err, kt | Measured - predicted, kt | Within 50 ft / 2 kt of prediction? | P, inHg | Qc, inHg | Ind. Mach |
| N417UM | ADC1 | grounded | 5 | 10000 | 200 | -83 | -80.5955 | -2.4045 | -3.4 | -3.2449 | -0.1551 | yes | 20.577 | 1.9589 | 0.3628 |
| N417UM | ADC1 | grounded | 5 | 24000 | 190 | -132 | -135.754 | 3.7535 | -3.7 | -3.6418 | -0.0582 | yes | 11.5967 | 1.764 | 0.4543 |
| N417UM | ADC1 | grounded | 5 | 24000 | 205 | -164 | -165.59 | 1.5897 | -3.9 | -4.0943 | 0.1943 | yes | 11.5967 | 2.0604 | 0.4891 |
| N422UM | ADC1 | grounded | 5 | 10000 | 200 | -78 | -80.5955 | 2.5955 | -3 | -3.2449 | 0.2449 | yes | 20.577 | 1.9589 | 0.3628 |
| N422UM | ADC1 | grounded | 5 | 24000 | 190 | -137 | -135.754 | -1.2465 | -3.5 | -3.6418 | 0.1418 | yes | 11.5967 | 1.764 | 0.4543 |
| N422UM | ADC1 | grounded | 5 | 24000 | 205 | -161 | -165.59 | 4.5897 | -4.3 | -4.0943 | -0.2057 | yes | 11.5967 | 2.0604 | 0.4891 |
| N431UM | ADC1 | grounded | 5 | 10000 | 200 | -80 | -80.5955 | 0.5955 | -3 | -3.2449 | 0.2449 | yes | 20.577 | 1.9589 | 0.3628 |
| N431UM | ADC1 | grounded | 5 | 24000 | 190 | -131 | -135.754 | 4.7535 | -3.3 | -3.6418 | 0.3418 | yes | 11.5967 | 1.764 | 0.4543 |
| N431UM | ADC1 | grounded | 5 | 24000 | 205 | -161 | -165.59 | 4.5897 | -3.8 | -4.0943 | 0.2943 | yes | 11.5967 | 2.0604 | 0.4891 |
| N438UM | ADC1 | grounded | 5 | 10000 | 200 | -86 | -80.5955 | -5.4045 | -3.1 | -3.2449 | 0.1449 | yes | 20.577 | 1.9589 | 0.3628 |
| N438UM | ADC1 | grounded | 5 | 24000 | 190 | -138 | -135.754 | -2.2465 | -3.5 | -3.6418 | 0.1418 | yes | 11.5967 | 1.764 | 0.4543 |
| N438UM | ADC1 | grounded | 5 | 24000 | 205 | -164 | -165.59 | 1.5897 | -4.4 | -4.0943 | -0.3057 | yes | 11.5967 | 2.0604 | 0.4891 |
| N417UM | ADC2 | open | 0 | 10000 | 200 | 6 | 0 | 6 | 0 | 0 | 0 | yes | 20.577 | 1.9589 | 0.3628 |
| N417UM | ADC2 | open | 0 | 24000 | 190 | 2 | 0 | 2 | -0.2 | 0 | -0.2 | yes | 11.5967 | 1.764 | 0.4543 |
| N417UM | ADC2 | open | 0 | 24000 | 205 | 0 | 0 | 0 | 0.1 | 0 | 0.1 | yes | 11.5967 | 2.0604 | 0.4891 |
| N422UM | ADC2 | open | 0 | 10000 | 200 | 3 | 0 | 3 | 0.3 | 0 | 0.3 | yes | 20.577 | 1.9589 | 0.3628 |
| N422UM | ADC2 | open | 0 | 24000 | 190 | -1 | 0 | -1 | 0.3 | 0 | 0.3 | yes | 11.5967 | 1.764 | 0.4543 |
| N422UM | ADC2 | open | 0 | 24000 | 205 | -4 | 0 | -4 | -0.2 | 0 | -0.2 | yes | 11.5967 | 2.0604 | 0.4891 |
| N431UM | ADC2 | open | 0 | 10000 | 200 | 2 | 0 | 2 | 0.3 | 0 | 0.3 | yes | 20.577 | 1.9589 | 0.3628 |
| N431UM | ADC2 | open | 0 | 24000 | 190 | 2 | 0 | 2 | -0.2 | 0 | -0.2 | yes | 11.5967 | 1.764 | 0.4543 |
| N431UM | ADC2 | open | 0 | 24000 | 205 | 5 | 0 | 5 | 0 | 0 | 0 | yes | 11.5967 | 2.0604 | 0.4891 |
| N438UM | ADC2 | grounded | 5 | 10000 | 200 | -82 | -80.5955 | -1.4045 | -3.5 | -3.2449 | -0.2551 | yes | 20.577 | 1.9589 | 0.3628 |
| N438UM | ADC2 | grounded | 5 | 24000 | 190 | -131 | -135.754 | 4.7535 | -3.9 | -3.6418 | -0.2582 | yes | 11.5967 | 1.764 | 0.4543 |
| N438UM | ADC2 | grounded | 5 | 24000 | 205 | -163 | -165.59 | 2.5897 | -4.2 | -4.0943 | -0.1057 | yes | 11.5967 | 2.0604 | 0.4891 |
| Largest difference, ft |   |   |   |   |   |   |   | 6 |   |   | 0.3418 |   |   |   |   |
| Why "static only" passed on every box |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The correction is a fraction of impact pressure. With no airspeed applied Qc is zero, so the correction is zero and strapped and unstrapped boxes read the same. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N417 8/17 swap: both boxes were moved and the left side still read low. The low reading belongs to the position (its strap pins), not to the box. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Air data in flight**

| ADC1 / ADC2 split, missing-correction prediction, and GPS height, by stabilized window |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every average is a live AVERAGEIFS on the 1 Hz data sheets (D\_...). Change a start or end time and the row recalculates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Predicted split = the correction ADC2 is not applying (curve 5 worked at ADC2's own altitude and airspeed). N438 has ADC2 strapped, so its predicted split is zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unexplained = measured split minus predicted. It is under 1 ft everywhere except N431 when the cabin is pressurized. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GPS height minus pressure altitude drifts slowly with the weather, so read it as a change between neighboring windows, not as an absolute check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tail | Condition | Start UTC | End UTC | ALT1, ft | IAS1, kt | ALT2, ft | IAS2, kt | Alt split ADC2-ADC1, ft | IAS split, kt | Split limit, ft (man. sec 9) | Over limit? | Cabin alt, ft | Cabin dP, psi | Predicted split, ft | Unexplained, ft |
| N417UM | 8,000 / 140 kt | 14:09 | 14:11 | 7998.72 | 139.874 | 8024.79 | 141.45 | 26.0661 | 1.576 | 75 | ok | 7998.02 | 0.0003 | 25.9697 | 0.0964 |
| N417UM | 8,000 / 225 kt | 14:14 | 14:16 | 7996.78 | 225.107 | 8105.02 | 229.038 | 108.242 | 3.9319 | 75 | OVER | 7996.87 | -0 | 108.339 | -0.0972 |
| N417UM | 8,000 / 170 kt | 14:18 | 14:18 | 7999.57 | 169.936 | 8047.54 | 172.296 | 47.9643 | 2.3607 | 75 | ok | 7995.39 | 0.0017 | 47.8717 | 0.0926 |
| N417UM | FL240 / 190 kt | 14:28 | 14:30 | 24002.7 | 189.782 | 24146.3 | 193.58 | 143.563 | 3.7981 | 75 | OVER | 6182.77 | 6.001 | 143.508 | 0.0553 |
| N417UM | FL240 / 145 kt | 14:32 | 14:32 | 23998.8 | 145.048 | 24066.7 | 147.423 | 67.875 | 2.375 | 75 | ok | 6181.57 | 6.0006 | 67.9871 | -0.1121 |
| N417UM | FL240 / 205 kt | 14:35 | 14:37 | 23997.5 | 205.062 | 24173.6 | 209.326 | 176.082 | 4.2644 | 75 | OVER | 6181.04 | 6.0005 | 176.339 | -0.2563 |
| N417UM | FL240 / 190 kt, before card C | 14:38 | 14:38 | 24002.3 | 189.891 | 24146.3 | 193.716 | 143.953 | 3.8256 | 75 | OVER | 6183.07 | 6.0008 | 143.772 | 0.1811 |
| N417UM | FL240 / 190 kt, cabin at \~9,750 | 14:40 | 14:41 | 24001.7 | 190.024 | 24145.4 | 193.771 | 143.775 | 3.7469 | 75 | OVER | 9772.43 | 4.5007 | 143.874 | -0.0981 |
| N417UM | FL240 / 190 kt, cabin back down | 14:42 | 14:43 | 24001.6 | 189.905 | 24146.1 | 193.686 | 144.546 | 3.7818 | 75 | OVER | 6181.68 | 6.0012 | 143.713 | 0.832 |
| N417UM | Descent / 215 kt | 15:00 | 15:03 | 18445.9 | 215.017 | 18600.5 | 219.271 | 154.608 | 4.2536 | 75 | OVER | 6197.09 | 4.4849 | 154.013 | 0.595 |
| N422UM | 8,000 / 140 kt | 13:02 | 13:04 | 8002.13 | 139.803 | 8027.97 | 141.306 | 25.8347 | 1.5025 | 75 | ok | 8000.98 | 0.0005 | 25.8916 | -0.0569 |
| N422UM | 8,000 / 225 kt | 13:07 | 13:09 | 7888.07 | 225.263 | 7996.44 | 229.307 | 108.374 | 4.044 | 75 | OVER | 7888.25 | -0.0001 | 108.175 | 0.1989 |
| N422UM | 8,000 / 170 kt | 13:11 | 13:11 | 7958.07 | 169.461 | 8004.82 | 171.914 | 46.75 | 2.4536 | 75 | ok | 7952.61 | 0.0023 | 47.4707 | -0.7207 |
| N422UM | FL240 / 190 kt | 13:21 | 13:23 | 23858.7 | 189.994 | 24001.7 | 193.677 | 142.961 | 3.6825 | 75 | OVER | 6105.74 | 5.9995 | 142.72 | 0.2407 |
| N422UM | FL240 / 145 kt | 13:25 | 13:25 | 23934.7 | 144.65 | 24002 | 147.067 | 67.325 | 2.4175 | 75 | ok | 6145.68 | 6.0006 | 67.3111 | 0.0139 |
| N422UM | FL240 / 205 kt | 13:29 | 13:30 | 23821.4 | 205.392 | 23997.2 | 209.582 | 175.849 | 4.1904 | 75 | OVER | 6081.75 | 6.0008 | 175.469 | 0.38 |
| N422UM | FL240 / 190 kt, before card C | 13:31 | 13:31 | 23860.7 | 189.695 | 24003 | 193.358 | 142.279 | 3.6628 | 75 | OVER | 6104.42 | 6.0005 | 142.118 | 0.1616 |
| N422UM | FL240 / 190 kt, cabin at \~9,750 | 13:33 | 13:34 | 23855.2 | 190.029 | 23998.5 | 193.865 | 143.286 | 3.8367 | 75 | OVER | 9681.51 | 4.5004 | 143.062 | 0.2237 |
| N422UM | FL240 / 190 kt, cabin back down | 13:35 | 13:36 | 23858.4 | 190.05 | 24001.3 | 193.704 | 142.909 | 3.6545 | 75 | OVER | 6101.91 | 6.0011 | 142.772 | 0.1374 |
| N422UM | Descent / 215 kt | 13:54 | 13:57 | 18377.3 | 214.989 | 18531.4 | 219.273 | 154.121 | 4.2834 | 75 | OVER | 6152.03 | 4.4843 | 153.538 | 0.5839 |
| N431UM | 8,000 / 140 kt | 15:24 | 15:26 | 8001.32 | 139.719 | 8027.31 | 141.385 | 25.9835 | 1.6661 | 75 | ok | 8000.46 | 0.0004 | 25.9359 | 0.0476 |
| N431UM | 8,000 / 225 kt | 15:29 | 15:30 | 7997.46 | 225.037 | 8105.63 | 229.02 | 108.165 | 3.9824 | 75 | OVER | 7998.92 | -0.0006 | 108.318 | -0.1529 |
| N431UM | 8,000 / 170 kt | 15:32 | 15:33 | 7997.32 | 169.964 | 8045.46 | 172.6 | 48.1429 | 2.6357 | 75 | ok | 7995.68 | 0.0007 | 48.1107 | 0.0321 |
| N431UM | FL240 / 190 kt | 15:43 | 15:44 | 24001.2 | 189.886 | 24008.2 | 190.072 | 7.0097 | 0.1854 | 75 | ok | 6186.12 | 5.9991 | 135.94 | -128.93 |
| N431UM | FL240 / 145 kt | 15:46 | 15:47 | 23999.5 | 145.005 | 23930.7 | 142.625 | -68.825 | -2.38 | 75 | ok | 6183 | 6.0001 | 61.4585 | -130.284 |
| N431UM | FL240 / 205 kt | 15:50 | 15:51 | 24001 | 204.992 | 24040.1 | 205.927 | 39.0685 | 0.9356 | 75 | ok | 6182.95 | 6.0005 | 167.881 | -128.813 |
| N431UM | FL240 / 190 kt, before card C | 15:52 | 15:53 | 23987.5 | 190.344 | 23995.3 | 190.484 | 7.8605 | 0.1395 | 75 | ok | 6180.84 | 5.9981 | 136.626 | -128.765 |
| N431UM | FL240 / 190 kt, cabin at \~9,750 | 15:55 | 15:55 | 23960.6 | 190.353 | 24001.5 | 191.467 | 40.9184 | 1.1143 | 75 | ok | 9748.22 | 4.5001 | 138.512 | -97.5938 |
| N431UM | FL240 / 190 kt, cabin back down | 15:57 | 15:57 | 23992.9 | 189.714 | 23999.2 | 189.905 | 6.3636 | 0.1909 | 75 | ok | 6179.36 | 6.0001 | 135.571 | -129.207 |
| N431UM | Descent / 215 kt | 16:15 | 16:18 | 18661.6 | 214.98 | 18732.1 | 216.889 | 70.547 | 1.9094 | 75 | ok | 6345.3 | 4.4837 | 150.551 | -80.0041 |
| N438UM | 8,000 / 140 kt | 13:46 | 13:48 | 8003.07 | 139.761 | 8003.19 | 139.775 | 0.1157 | 0.014 | 75 | ok | 8003.74 | -0.0003 | 0 | 0.1157 |
| N438UM | 8,000 / 225 kt | 13:51 | 13:52 | 8001.56 | 224.97 | 8001.82 | 224.892 | 0.2637 | -0.078 | 75 | ok | 8001.37 | 0.0001 | 0 | 0.2637 |
| N438UM | 8,000 / 170 kt | 13:54 | 13:55 | 7997.32 | 170.096 | 7997.46 | 170.086 | 0.1429 | -0.0107 | 75 | ok | 7996.64 | 0.0003 | 0 | 0.1429 |
| N438UM | FL240 / 190 kt | 14:05 | 14:06 | 24002.6 | 189.822 | 24002.8 | 189.877 | 0.2039 | 0.0544 | 75 | ok | 6184.69 | 6.0001 | 0 | 0.2039 |
| N438UM | FL240 / 145 kt | 14:08 | 14:09 | 24003.3 | 144.898 | 24003.2 | 144.9 | -0.2 | 0.0025 | 75 | ok | 6185.02 | 6.0002 | 0 | -0.2 |
| N438UM | FL240 / 205 kt | 14:12 | 14:13 | 23999.1 | 205.067 | 23999.1 | 205.103 | -0.0411 | 0.0356 | 75 | ok | 6181.6 | 6.0006 | 0 | -0.0411 |
| N438UM | FL240 / 190 kt, before card C | 14:14 | 14:15 | 24000 | 190.088 | 23999.7 | 190.098 | -0.2326 | 0.0093 | 75 | ok | 6182.28 | 6.0005 | 0 | -0.2326 |
| N438UM | FL240 / 190 kt, cabin at \~9,750 | 14:17 | 14:17 | 23997 | 190.008 | 23996.8 | 190.059 | -0.1224 | 0.051 | 75 | ok | 9769.31 | 4.5007 | 0 | -0.1224 |
| N438UM | FL240 / 190 kt, cabin back down | 14:19 | 14:19 | 24007.3 | 189.759 | 24008 | 189.818 | 0.7727 | 0.0591 | 75 | ok | 6188.18 | 5.9997 | 0 | 0.7727 |
| N438UM | Descent / 215 kt | 14:37 | 14:40 | 18291.7 | 214.96 | 18291.7 | 215.007 | 0.011 | 0.0475 | 75 | ok | 6096.09 | 4.4834 | 0 | 0.011 |
| GPS height test: which side is telling the truth? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If an altimeter is right at every speed, GPS height minus that altimeter must not move when the airplane only changes speed. One side passes; on N417 and N422 the other does not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tail | Speed change | Change in GPS ht - ALT1, ft | Change in GPS ht - ALT2, ft | Predicted for an uncorrected ADC, ft | Reads true with speed |   |   |   |   |   |   |   |   |   |   |
| N417UM | 8,000: 140 to 225 kt | 4.4809 | -77.6948 | -82.3693 | ADC1 only |   |   |   |   |   |   |   |   |   |   |
| N417UM | FL240: 145 to 205 kt | -4.8394 | -113.047 | -108.351 | ADC1 only |   |   |   |   |   |   |   |   |   |   |
| N422UM | 8,000: 140 to 225 kt | -0.7279 | -83.2669 | -82.2832 | ADC1 only |   |   |   |   |   |   |   |   |   |   |
| N422UM | FL240: 145 to 205 kt | 9.2311 | -99.2932 | -108.158 | ADC1 only |   |   |   |   |   |   |   |   |   |   |
| N431UM | 8,000: 140 to 225 kt | 3.9075 | -78.2739 | -82.3819 | ADC1 only |   |   |   |   |   |   |   |   |   |   |
| N431UM | FL240: 145 to 205 kt | 13.5025 | -94.391 | -106.423 | ADC1 only |   |   |   |   |   |   |   |   |   |   |
| N438UM | 8,000: 140 to 225 kt | 4.6264 | 4.4783 | -77.4094 | both |   |   |   |   |   |   |   |   |   |   |
| N438UM | FL240: 145 to 205 kt | 8.4395 | 8.2806 | -101.228 | both |   |   |   |   |   |   |   |   |   |   |
| N431: the leak offsets ADC2 by a steady amount at constant cabin pressure, so its GPS-height slope with speed still shows the missing correction. N438 column E is what it would have shown without its two jumpers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: N431 static leak**

| N431 static side 2: the cabin is leaking into the line |   |   |   |   |   |
|---|---|---|---|---|---|
| After the missing correction is accounted for, what is left on N431 ADC2 follows cabin pressure differential. The other three ships show nothing. |   |   |   |   |   |
| Pressure error = static pressure implied by corrected ALT2, minus static pressure at ALT1. A leak from the cabin gives a constant fraction of cabin differential. |   |   |   |   |   |
| Tail | Condition | Cabin dP, psi | Unexplained split, ft | Pressure error on side 2, psi | Error / cabin dP, % |
| N431UM | 8,000 / 170 kt | 0.0007 | 0.0321 | -0 | n/a |
| N431UM | FL240 / 190 kt | 5.9991 | -128.93 | 0.0319 | 0.531 |
| N431UM | FL240 / 145 kt | 6.0001 | -130.284 | 0.0322 | 0.5365 |
| N431UM | FL240 / 205 kt | 6.0005 | -128.813 | 0.0318 | 0.5304 |
| N431UM | FL240 / 190 kt, before card C | 5.9981 | -128.765 | 0.0318 | 0.5306 |
| N431UM | FL240 / 190 kt, cabin at \~9,750 | 4.5001 | -97.5938 | 0.0241 | 0.5363 |
| N431UM | FL240 / 190 kt, cabin back down | 6.0001 | -129.207 | 0.0319 | 0.5322 |
| N431UM | Descent / 215 kt | 4.4837 | -80.0041 | 0.0237 | 0.5289 |
| N417UM | 8,000 / 170 kt | 0.0017 | 0.0926 | -0 | n/a |
| N417UM | FL240 / 190 kt | 6.001 | 0.0553 | -0 | -0.0002 |
| N417UM | FL240 / 145 kt | 6.0006 | -0.1121 | 0 | 0.0005 |
| N417UM | FL240 / 205 kt | 6.0005 | -0.2563 | 0.0001 | 0.0011 |
| N417UM | FL240 / 190 kt, before card C | 6.0008 | 0.1811 | -0 | -0.0007 |
| N417UM | FL240 / 190 kt, cabin at \~9,750 | 4.5007 | -0.0981 | 0 | 0.0005 |
| N417UM | FL240 / 190 kt, cabin back down | 6.0012 | 0.832 | -0.0002 | -0.0034 |
| N417UM | Descent / 215 kt | 4.4849 | 0.595 | -0.0002 | -0.004 |
| N422UM | 8,000 / 170 kt | 0.0023 | -0.7207 | 0.0003 | n/a |
| N422UM | FL240 / 190 kt | 5.9995 | 0.2407 | -0.0001 | -0.001 |
| N422UM | FL240 / 145 kt | 6.0006 | 0.0139 | -0 | -0.0001 |
| N422UM | FL240 / 205 kt | 6.0008 | 0.38 | -0.0001 | -0.0016 |
| N422UM | FL240 / 190 kt, before card C | 6.0005 | 0.1616 | -0 | -0.0007 |
| N422UM | FL240 / 190 kt, cabin at \~9,750 | 4.5004 | 0.2237 | -0.0001 | -0.0012 |
| N422UM | FL240 / 190 kt, cabin back down | 6.0011 | 0.1374 | -0 | -0.0006 |
| N422UM | Descent / 215 kt | 4.4843 | 0.5839 | -0.0002 | -0.0039 |
| N438UM | 8,000 / 170 kt | 0.0003 | 0.1429 | -0.0001 | n/a |
| N438UM | FL240 / 190 kt | 6.0001 | 0.2039 | -0.0001 | -0.0008 |
| N438UM | FL240 / 145 kt | 6.0002 | -0.2 | 0 | 0.0008 |
| N438UM | FL240 / 205 kt | 6.0006 | -0.0411 | 0 | 0.0002 |
| N438UM | FL240 / 190 kt, before card C | 6.0005 | -0.2326 | 0.0001 | 0.001 |
| N438UM | FL240 / 190 kt, cabin at \~9,750 | 4.5007 | -0.1224 | 0 | 0.0007 |
| N438UM | FL240 / 190 kt, cabin back down | 5.9997 | 0.7727 | -0.0002 | -0.0032 |
| N438UM | Descent / 215 kt | 4.4834 | 0.011 | -0 | -0.0001 |
| What happens to N431 if you change only one thing (FL240 / 190 kt, pressurized) |   |   |   |   |   |
| Configuration | ADC2 + transponder vs ADC1, ft | Limit, ft | Result |   |   |
| As flown: both faults, hiding each other | 7.0097 | 75 | looks ok |   |   |
| Strap P2 only, leave the leak | -128.93 | 75 | OVER |   |   |
| Fix the leak only, leave P2 open | 135.94 | 75 | OVER |   |   |
| Fix both | 0 | 75 | ok |   |   |
| As flown, N431 passes in cruise only because two errors of about 130 ft cancel. Unpressurized at 8,000 ft / 225 kt the same airplane is 108 ft apart, over the limit. |   |   |   |   |   |
| The leak check that was done, and the one a pressurized airplane needs |   |   |   |   |   |
| Henry pulled 1,000 ft and allowed 100 ft in 1 minute. That is the unpressurized-airplane test (about half a psi). Pressurized airplanes are pulled to full cabin differential (14 CFR 23.1325(b)(2), called out by Part 43 App. E). |   |   |   |   |   |
| Limit for pressurized airplanes: the greater of 100 ft or 2% of the altitude equivalent of max cabin differential, in 1 minute. Cited without the regulation in hand; confirm against the current text and the B200 maintenance manual. |   |   |   |   |   |
| Max cabin differential, psi | 6.5 | Equipment\_locations\_and\_loads.xlsx, row 14 |   |   |   |
| Field reading at 29.92, ft | 705 | Static leak sheet |   |   |   |
| Field pressure, psi | 14.3254 |   |   |   |   |
| Pull to this altimeter reading, ft | 16434.1 | test-set altimeter at 29.92, from this field reading |   |   |   |
| Altitude equivalent of 6.5 psi, ft | 15293.4 | measured from sea level standard |   |   |   |
| Allowed loss in 1 min, ft | 305.869 |   |   |   |   |
| Estimate only: scaling each 1,000 ft result up to full differential, assuming leak rate is proportional to pressure difference. |   |   |   |   |   |
| Tail / side | Loss at 1,000 ft pull, ft/min | Estimated loss at full differential, ft/min | Expected result | Psi held at start | Psi held at end |
| N417UM side 1 | 10 | 200.253 | pass expected | 0.5126 | 0.5076 |
| N417UM side 2 | 10 | 200.253 | pass expected | 0.5126 | 0.5076 |
| N422UM side 1 | 5 | 100.284 | pass expected | 0.5126 | 0.5101 |
| N422UM side 2 | 10 | 200.253 | pass expected | 0.5126 | 0.5076 |
| N431UM side 1 | 10 | 200.253 | pass expected | 0.5126 | 0.5076 |
| N431UM side 2 | 70 | 1376.06 | FAIL expected | 0.5126 | 0.4772 |

… (2 more rows in the original file)

**Sheet: Heading vs compressor**

| Heading error follows the med rack air compressor on N417, N422 and N431 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reference heading = direction of (GPS velocity - wind) + 8 deg W variation. Wind is fitted in the turns from GPS and TAS1 (sheet "Wind and TAS"), so the reference does not use either AHRS. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compressor on/off is read from the 12 A steps in total generator current. "Before" = 12 s before switch-on. "End" = last 8 s running. All averages are live on the D\_ sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The heading slave time constant is 20 s (manual sec 5), so the error ramps in and out with that lag. Predicted = fit to N422 and N431 only; N417 was not used to make it. The fit was run in Python and pasted as values. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tail | Compressor ON, UTC | Compressor OFF, UTC | Seconds on | Ref heading at end | HDG1 error before | HDG1 error at end | HDG1 shift, deg | HDG2 error before | HDG2 error at end | HDG2 shift, deg | Shift in HDG1-HDG2 | Predicted HDG1 shift | Note |
| N417UM | 14:44 | 14:45 | 75 | 259.746 | -0.0535 | 0.3041 | 0.3576 | -0.6619 | -0.6459 | 0.0159 | 0.3417 | 0.4725 |   |
| N417UM | 14:46 | 14:48 | 76 | 259.889 | 0.4897 | 0.1115 | -0.3782 | -0.1937 | -0.7635 | -0.5698 | 0.1917 | 0.4677 |   |
| N417UM | 14:49 | 14:51 | 76 | 145.23 | 0.1816 | -4.967 | -5.1486 | -0.4101 | -3.1045 | -2.6944 | -2.4542 | -5.985 | IN TURN from 260 through south to 080. The only time N417 was off east/west with the compressor running. |
| N417UM | 14:52 | 14:53 | 77 | 79.4652 | 0.2679 | 0.6223 | 0.3545 | -0.3905 | -0.0152 | 0.3753 | -0.0208 | -0.3744 |   |
| N417UM | 14:55 | 14:56 | 65 | 79.6026 | 0.7447 | 0.5349 | -0.2099 | 0.0364 | -0.1276 | -0.164 | -0.0458 | -0.4279 |   |
| N422UM | 13:36 | 13:38 | 80 | 344.073 | -0.4308 | 6.1269 | 6.5578 | 0.6442 | 3.0769 | 2.4328 | 4.125 | 6.8799 |   |
| N422UM | 13:39 | 13:41 | 81 | 343.924 | -0.2477 | 6.2259 | 6.4736 | 0.5773 | 3.2009 | 2.6236 | 3.85 | 6.8221 |   |
| N422UM | 13:42 | 13:44 | 81 | 112.126 | -0.2943 | -0.3506 | -0.0563 | 0.5557 | -0.1756 | -0.7313 | 0.675 | -0.566 | Compressor on going into the turn |
| N422UM | 13:45 | 13:47 | 81 | 176.967 | -0.2976 | -7.0921 | -6.7945 | 0.0524 | -2.6046 | -2.657 | -4.1375 | -6.7663 |   |
| N422UM | 13:48 | 13:49 | 46 | 175.114 | -0.2804 | -5.9145 | -5.6341 | 0.153 | -1.8145 | -1.9675 | -3.6667 | -6.0604 |   |
| N431UM | 15:58 | 15:59 | 71 | 23.1596 | 0.7881 | 6.2279 | 5.4398 | 0.1881 | 2.4279 | 2.2398 | 3.2 | 5.4085 |   |
| N431UM | 16:00 | 16:02 | 72 | 22.8927 | 0.8659 | 6.1073 | 5.2414 | 0.2576 | 2.1698 | 1.9122 | 3.3292 | 5.3516 |   |
| N431UM | 16:03 | 16:04 | 72 | 36.7226 | 0.9142 | 5.7524 | 4.8382 | 0.2392 | 2.3274 | 2.0882 | 2.75 | 5.1618 |   |
| N431UM | 16:06 | 16:07 | 72 | 217.508 | -0.0433 | -4.4329 | -4.3895 | 0.0567 | -2.1954 | -2.252 | -2.1375 | -4.3171 |   |
| N431UM | 16:09 | 16:10 | 75 | 217.478 | -0.2909 | -4.4401 | -4.1492 | -0.5409 | -2.3651 | -1.8242 | -2.325 | -4.1758 |   |
| Other loads switched on with the compressor off: no effect on heading |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tail | Load ON, UTC | Last second checked, UTC | Seconds | Ref heading | HDG1 before | HDG1 at end | HDG1 shift, deg | HDG2 before | HDG2 at end | HDG2 shift, deg | Shift in HDG1-HDG2 |   | Load |
| N422UM | 13:36 | 13:36 | 35 | 350.365 | -0.3709 | -0.4521 | -0.0812 | 0.6125 | 0.6729 | 0.0605 | -0.1417 |   | Med rack inverter, 18 A, twisted pair to GS-11 |
| N431UM | 15:57 | 15:58 | 18 | 22.924 | 0.585 | 0.851 | 0.266 | -0.0817 | 0.226 | 0.3077 | -0.0417 |   | Med rack inverter, 18 A, twisted pair to GS-11 |
| N422UM | 13:50 | 13:51 | 44 | 169.386 | -0.169 | 0.6891 | 0.8582 | 0.5726 | 1.1266 | 0.554 | 0.3042 |   | Windshield heat, 15-16 A, with prop deice running. Both headings still settling from the compressor run that ended 13:49:39 |
| N431UM | 16:12 | 16:12 | 44 | 217.43 | -0.2526 | -0.0551 | 0.1975 | -0.4942 | -0.4051 | 0.0891 | 0.1083 |   | Windshield heat, 15-16 A, with prop deice running |
| Control: every turn N417 made. Same turns, same airplane, only one had the compressor running |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tail | Turn start UTC | Turn end UTC | Compressor seconds on in turn | Min HDG1-HDG2 in turn, deg | Max HDG1-HDG2 in turn, deg |   |   |   |   |   |   |   |   |
| N417UM | 14:13 | 14:14 | 0 | 0.86 | 1.78 |   |   |   |   |   |   |   |   |
| N417UM | 14:18 | 14:19 | 0 | 0.56 | 1.64 |   |   |   |   |   |   |   |   |
| N417UM | 14:31 | 14:32 | 0 | 0.76 | 1.68 |   |   |   |   |   |   |   |   |
| N417UM | 14:38 | 14:40 | 0 | 0.54 | 1.72 |   |   |   |   |   |   |   |   |
| N417UM | 14:49 | 14:51 | 69 | -1.98 | 0.88 |   |   |   |   |   |   |   |   |
| N417UM | 14:59 | 15:01 | 0 | -0.36 | 0.7 |   |   |   |   |   |   |   |   |
| Split is a 5-second running mean of two recorder channels. No GPS, wind or fitting in this table. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Geometry and field: is 12 A enough to do this? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | FS, in | BL, in | WL, in | Distance to GS-27, in | Field from 12 A, microtesla | Expected error, deg | Fitted error amplitude, deg (N422+N431) | 60 in rule (man. sec 5) | Distance to pitch servo, in | 24 in rule |   |   |   |
| Ground stud GS-27 | 345 | -14 | 96 |   |   |   |   |   |   |   |   |   |   |
| Pitch servo | 405 | 0 | 104 |   |   |   |   |   |   |   |   |   |   |
| Magnetometer 1 | 372 | -9 | 118 | 35.1852 | 2.6855 | 7.1196 | 7 | VIOLATED | 36.9594 | met |   |   |   |
| Magnetometer 2 | 428 | 9 | 118 | 88.8932 | 1.0629 | 2.8303 | 3.2 | met | 28.3901 | met |   |   |   |
| Positions: Equipment\_locations\_and\_loads.xlsx. Field uses the long-straight-wire formula, 0.2 x amps / meters, which is an approximation; the real return path through structure is not known. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Horizontal earth field taken as 21.5 microtesla for central North Carolina (assumed, not in your files). The match says the size is right; the on/off timing is the proof. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Magnetometer 2 meets the 60 in rule and still picks up about 3 deg. So fix the return wire. Moving magnetometer 1 alone would not be enough. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Error peaks near north and south and vanishes near east and west. N417 flew its compressor legs on 080 and 260. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: N438 pitch**

| N438: the pitch servo moves, the elevator does not follow |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lost motion = servo position / 8.0 - elevator surface angle (8.0 deg capstan = 1.0 deg elevator, per the channel notes). A tight bridle gives a flat line with about 0.1 deg of sensor noise. |   |   |   |   |   |   |   |   |   |   |   |   |
| Two-minute bins at FL240 from level-off. MAXIFS / MINIFS are live on the D\_ sheets. ALT-hold limit is +/-20 ft, no sustained oscillation (manual sec 9). |   |   |   |   |   |   |   |   |   |   |   |   |
| Tail | Start UTC | End UTC | Min. since level-off | SAT, C | Lost motion, deg elev (peak to peak) | Servo travel, deg capstan (p-p) | Elevator if bridle were tight, deg (p-p) | Actual elevator travel, deg (p-p) | ALT1 highest above SEL\_ALT, ft | ALT1 lowest, ft | Servo current, A (mean) | Over +/-20 ft? |
| N438UM | 14:04 | 14:06 | 1 | -20.5508 | 0.0775 | 0.54 | 0.0675 | 0.09 | 18 | -5 | 0.2507 | ok |
| N438UM | 14:06 | 14:08 | 3 | -20.5308 | 0.0975 | 3.17 | 0.3962 | 0.43 | 11 | -11 | 0.2547 | ok |
| N438UM | 14:08 | 14:10 | 5 | -20.5467 | 0.1812 | 1.96 | 0.245 | 0.21 | 11 | -8 | 0.2291 | ok |
| N438UM | 14:10 | 14:12 | 7 | -20.56 | 0.3425 | 4.93 | 0.6162 | 0.49 | 9 | -19 | 0.1912 | ok |
| N438UM | 14:12 | 14:14 | 9 | -20.5475 | 0.4313 | 4.42 | 0.5525 | 0.21 | 20 | -23 | 0.1728 | OVER |
| N438UM | 14:14 | 14:16 | 11 | -20.5442 | 0.5325 | 4.75 | 0.5938 | 0.15 | 19 | -26 | 0.1539 | OVER |
| N438UM | 14:16 | 14:18 | 13 | -20.5742 | 0.6062 | 5.25 | 0.6562 | 0.14 | 27 | -18 | 0.142 | OVER |
| N438UM | 14:18 | 14:20 | 15 | -20.5308 | 0.6913 | 6.2 | 0.775 | 0.18 | 21 | -28 | 0.1447 | OVER |
| N438UM | 14:20 | 14:22 | 17 | -20.5492 | 0.7275 | 6.25 | 0.7812 | 0.14 | 23 | -23 | 0.144 | OVER |
| N438UM | 14:22 | 14:24 | 19 | -20.5608 | 0.7662 | 6.86 | 0.8575 | 0.19 | 26 | -31 | 0.1403 | OVER |
| N438UM | 14:24 | 14:26 | 21 | -20.5717 | 0.8025 | 7.14 | 0.8925 | 0.19 | 27 | -28 | 0.1296 | OVER |
| N438UM | 14:26 | 14:28 | 23 | -20.5408 | 0.8225 | 7.33 | 0.9163 | 0.17 | 30 | -30 | 0.1402 | OVER |
| N438UM | 14:28 | 14:30 | 25 | -20.5592 | 0.835 | 7.56 | 0.945 | 0.17 | 28 | -23 | 0.1341 | OVER |
| N438UM | 14:30 | 14:32 | 27 | -20.5442 | 0.865 | 7.71 | 0.9637 | 0.17 | 27 | -21 | 0.134 | OVER |
| N438UM | 14:32 | 14:34 | 29 | -20.5475 | 0.89 | 7.93 | 0.9912 | 0.18 | 27 | -30 | 0.1338 | OVER |
| N438UM | 14:34 | 14:36 | 31 | -20.58 | 0.9025 | 7.85 | 0.9812 | 0.19 | 28 | -27 | 0.1278 | OVER |
| N417UM | 14:27 | 14:29 | 1 | -20.5617 | 0.0788 | 0.58 | 0.0725 | 0.09 | 13 | -9 | 0.2537 | ok |
| N417UM | 14:37 | 14:39 | 11 | -20.5492 | 0.0925 | 1.12 | 0.14 | 0.13 | 6 | -5 | 0.2501 | ok |
| N417UM | 14:47 | 14:49 | 21 | -20.5517 | 0.0725 | 0.63 | 0.0788 | 0.07 | 9 | -8 | 0.2524 | ok |
| N417UM | 14:55 | 14:57 | 29 | -20.5542 | 0.0688 | 0.51 | 0.0638 | 0.07 | 11 | -8 | 0.2507 | ok |
| N431UM | 15:42 | 15:44 | 1 | -20.56 | 0.0887 | 0.55 | 0.0688 | 0.06 | 13 | -6 | 0.2523 | ok |
| N431UM | 15:52 | 15:54 | 11 | -20.5233 | 0.0762 | 1.24 | 0.155 | 0.16 | 11 | -19 | 0.2523 | ok |
| N431UM | 16:10 | 16:12 | 29 | -20.5567 | 0.0775 | 0.57 | 0.0712 | 0.07 | 12 | -9 | 0.2522 | ok |
| Bins that contain the card B speed changes (about 3 to 11 min after level-off) show extra elevator and servo travel from retrimming. Lost motion is not affected by that. |   |   |   |   |   |   |   |   |   |   |   |   |
| N431 is compared only in bins when ADC1 was coupled. Oscillation period at FL240 is 31 s (spectral peak of ALT1, servo, elevator and pitch, all at the same period). |   |   |   |   |   |   |   |   |   |   |   |   |
| Coupling to ADC2 (10:25:50 to 10:30:30 EDT) did not change it, so it is not an air data fault. At 8,000 ft, before cold soak, N438 lost motion was the same as the other ships. |   |   |   |   |   |   |   |   |   |   |   |   |
| Servo current falls to about 0.08 A while the servo is crossing the slack. The motor is unloaded, not struggling. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bridle tension**

| Pitch servo bridle tension against the temperature chart |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Measured: "Servo bridle" sheet. Chart: manual section 6, tolerance 2 lb either side, aircraft at hangar temperature at least 2 hours, elevator streamlined. |   |   |   |   |   |   |   |
| Structure temp, F | Chart tension, lb |   |   |   |   |   |   |
| 0 | 11.5 |   |   |   |   |   |   |
| 20 | 14.5 |   |   |   |   |   |   |
| 40 | 17.5 |   |   |   |   |   |   |
| 50 | 19 |   |   |   |   |   |   |
| 60 | 20.5 |   |   |   |   |   |   |
| 70 | 22 |   |   |   |   |   |   |
| 80 | 23.5 |   |   |   |   |   |   |
| 90 | 25 |   |   |   |   |   |   |
| 100 | 26.5 |   |   |   |   |   |   |
| Tail | Date | Hangar temp, F | Measured, lb | Chart, lb | Difference, lb | Within 2 lb? | Estimated tension at -5 F, lb |
| N417UM | 6/23/2026 | 89 | 25 | 24.85 | 0.15 | yes | 10.9 |
| N422UM | 7/9/2026 | 92 | 24 | 25.3 | -1.3 | yes | 9.45 |
| N431UM | 7/28/2026 | 91 | 26 | 25.15 | 0.85 | yes | 11.6 |
| N438UM | 4/20/2026 | 61 | 21 | 20.65 | 0.35 | yes | 11.1 |
| N438UM | 8/7/2026 | 90 | 17 | 25 | -8 | NO | 2.75 |
| -5 F is the recorded static air temperature at FL240 (about -20.5 C). The chart stops at 0 F; the last column extends its 0.15 lb per deg F slope and carries the same error along. Estimate only. |   |   |   |   |   |   |   |
| The "15-25 range" remark on the 8/7 entry mixes readings taken at different temperatures. Each reading has to be compared with the chart at its own temperature. |   |   |   |   |   |   |   |

**Sheet: After-fix targets**

| What Henry should see after the work |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A correctly strapped ADC must read LOW on the test set with airspeed applied. Manual 8.2 says 50 ft and 2 kt but does not say the correction shifts the target. Get Larkfield to confirm these targets in writing. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set altitude, ft | Set airspeed, kt | ADC should read, ft | Altitude error to expect, ft | IAS should read, kt | IAS error to expect, kt | Altitude tolerance, ft | IAS tolerance, kt | P | Qc | Mach | k | Corrected alt | Corrected IAS |
| 8000 | 140 | 7974.88 | -25.1196 | 138.433 | -1.5675 | 50 | 2 | 22.225 | 0.9488 | 0.2451 | 0.0225 | 7974.88 | 138.433 |
| 8000 | 170 | 7954.13 | -45.8652 | 167.663 | -2.3365 | 50 | 2 | 22.225 | 1.4064 | 0.2974 | 0.0277 | 7954.13 | 167.663 |
| 8000 | 225 | 7897.46 | -102.538 | 221.136 | -3.8638 | 50 | 2 | 22.225 | 2.4942 | 0.3928 | 0.035 | 7897.46 | 221.136 |
| 10000 | 200 | 9919.4 | -80.5955 | 196.755 | -3.2449 | 50 | 2 | 20.577 | 1.9589 | 0.3628 | 0.0329 | 9919.4 | 196.755 |
| 24000 | 145 | 23935.3 | -64.6899 | 142.695 | -2.3054 | 50 | 2 | 11.5967 | 1.0186 | 0.3489 | 0.0319 | 23935.3 | 142.695 |
| 24000 | 190 | 23864.2 | -135.754 | 186.358 | -3.6418 | 50 | 2 | 11.5967 | 1.764 | 0.4543 | 0.0387 | 23864.2 | 186.358 |
| 24000 | 205 | 23834.4 | -165.59 | 200.906 | -4.0943 | 50 | 2 | 11.5967 | 2.0604 | 0.4891 | 0.0405 | 23834.4 | 200.906 |
| With static only (no airspeed) both sides should still read the set altitude. ADC1 and ADC2 should agree with each other at every point. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Re-fly pass marks |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Flown in August | Pass mark | Where the pass mark comes from |   |   |   |   |   |   |   |   |   |   |
| ADC1/ADC2 split, N417 FL240 / 190 kt, ft | 143.563 | 75 ft max; expect under 10 | Manual sec 9; N438 flew 0-1 ft |   |   |   |   |   |   |   |   |   |   |
| ADC1/ADC2 split, N431 FL240 / 190 kt, cabin at \~9,750, ft | 40.9184 | No change when the cabin is selected up and back | Leak test in flight |   |   |   |   |   |   |   |   |   |   |
| Heading against reference, HDG1 N422, worst shift, deg | 6.5578 | 2 deg, compressor running, north and south | Manual sec 5 and sec 9 |   |   |   |   |   |   |   |   |   |   |
| N438 ALT hold after 30 min at FL240, ft above SEL\_ALT | 27 | +/-20 ft, no sustained oscillation | Manual sec 9 |   |   |   |   |   |   |   |   |   |   |
| N438 lost motion, deg elevator (p-p) | 0.89 | About 0.1, same as the other ships | N417 and N431 in August |   |   |   |   |   |   |   |   |   |   |

**Sheet: Quote**

| Larkfield quote of August 18, line by line |   |   |   |   |   |
|---|---|---|---|---|---|
| Prices: Larkfield\_parts\_quote\_RE\_KJQF\_fleet.eml. |   |   |   |   |   |
| Line | Qty | Unit price | Extended | Buy? | Reason |
| ADC, LA-2210-1 | 5 | 21650 | 108250 | NO | All five "failed" boxes read what a B200-strapped ADC should read on a test set. The N417 swap moved the boxes and the reading stayed on the left. |
| AHRS, LA-2240-2 | 8 | 17900 | 143200 | NO | Error follows the air compressor, not the box. The N422 swap moved the boxes and the error stayed on the left. N438 has no heading fault and two of the eight are for it. |
| Pitch servo, LA-2275-1 | 1 | 9480 | 9480 | NO | Servo moves, elevator does not follow. Bridle is 8 lb under chart. Clutch 61 in-lb, inside 55-65. |
| AP gain file 3.2 | 0 | 0 | 0 | NO | Load nowhere. Takes about 30% out of the altitude loop and would cover up slack. |
| Total | 14 |   | 260930 |   |   |
| What it could cost to buy the boxes, find nothing wrong and send them back |   |   |   |   |   |
| Restock, 20% once opened | 0.2 |   | 52186 |   |   |
| Bench fee per no-fault-found unit | 14 | 1150 | 16100 |   |   |
| If both were charged on everything |   |   | 68286 |   | Upper figure. The email does not say whether both charges apply to the same unit. |
| AHRS serials against Service Advisory 2207 (S/N 2210 through 2268) |   |   |   |   |   |
| Tail | AHRS1 S/N | AHRS2 S/N | AHRS1 in range? | AHRS2 in range? | Heading fault in flight? |
| N417UM | 2231 | 2240 | yes | yes | Yes, with compressor running |
| N422UM | 2252 | 2249 | yes | yes | Yes, with compressor running |
| N431UM | 2266 | 2271 | yes | no | Yes, with compressor running. HDG2 moves too, and that AHRS is outside the advisory. |
| N438UM | 2187 | 2190 | no | no | No |
| The advisory covers slow alignment (up to 4 min) after a cold-soaked start. The errors here come and go more than half an hour into flight, in step with a compressor. |   |   |   |   |   |

**Sheet: Wind and TAS**

| Wind fitted in each turn, and a GPS check of ADC1 true airspeed |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Method: in a turn the GPS velocity sweeps a circle around the wind. Least squares for wind north, wind east and a TAS scale factor, using GPS velocity and TAS1, from 30 s before to 30 s after the turn. |   |   |   |   |   |   |   |   |
| Wind between turns is interpolated. It feeds the REF\_HDG\_MAG column on the D\_ sheets. These fits were run in Python and pasted as values. |   |   |   |   |   |   |   |   |
| Tail | Turn start UTC | Turn end UTC | Pressure alt, ft | Level at FL240? | Wind N, kt (blowing toward) | Wind E, kt (blowing toward) | TAS scale (GPS / TAS1) | ADC1 TAS error, % |
| N417UM | 14:13 | 14:14 | 8000 | no | 8.1 | 11.9 | 1.002 | -0.1996 |
| N417UM | 14:18 | 14:19 | 9072 | no | 5 | 16.4 | 0.9852 | 1.5022 |
| N417UM | 14:31 | 14:32 | 23999 | yes | 0.4 | 37.1 | 0.9978 | 0.2205 |
| N417UM | 14:38 | 14:40 | 24000 | yes | 2.5 | 36.2 | 1.0005 | -0.05 |
| N417UM | 14:49 | 14:51 | 24000 | yes | 1.5 | 36.8 | 1.0022 | -0.2195 |
| N417UM | 14:59 | 15:01 | 22319 | no | 4.7 | 33.5 | 1.0053 | -0.5272 |
| N422UM | 13:07 | 13:08 | 7892 | no | 10.1 | 13.7 | 0.996 | 0.4016 |
| N422UM | 13:24 | 13:26 | 23934 | yes | -0.3 | 39 | 0.9988 | 0.1201 |
| N422UM | 13:31 | 13:33 | 23858 | yes | 3.2 | 36.3 | 0.9976 | 0.2406 |
| N422UM | 13:43 | 13:44 | 23856 | yes | 2.5 | 36.4 | 0.9997 | 0.03 |
| N422UM | 13:52 | 13:54 | 22457 | no | 0.9 | 32.1 | 1.015 | -1.4778 |
| N431UM | 15:28 | 15:30 | 7997 | no | 9.3 | 10.1 | 1.0065 | -0.6458 |
| N431UM | 15:46 | 15:47 | 24002 | yes | 2.3 | 38.8 | 1.0017 | -0.1697 |
| N431UM | 15:53 | 15:55 | 23979 | yes | 0 | 35.2 | 1.0002 | -0.02 |
| N431UM | 16:04 | 16:06 | 23998 | yes | -0.2 | 39 | 1.0027 | -0.2693 |
| N438UM | 13:50 | 13:51 | 8002 | no | 9.8 | 14.5 | 1.0009 | -0.0899 |
| N438UM | 14:08 | 14:09 | 24002 | yes | 1.6 | 35.5 | 1.0003 | -0.03 |
| N438UM | 14:15 | 14:16 | 23999 | yes | 3.2 | 36.3 | 0.9969 | 0.311 |
| N438UM | 14:26 | 14:28 | 23995 | yes | 0.2 | 36.7 | 1.0004 | -0.04 |
| N438UM | 14:36 | 14:37 | 23177 | no | 4.7 | 37.5 | 1.0074 | -0.7346 |
| Level FL240 turns: smallest and largest ADC1 TAS error, % |   |   |   |   |   |   | -0.2693 | 0.311 |
| For comparison, an uncorrected ADC at FL240 / 190 kt reads about 3.8 kt high in IAS, which is 2.0% high in TAS. Turns in climb or descent have wind shear and are not used for this check. |   |   |   |   |   |   |   |   |

**Sheet: SSEC table**

| SSEC curve 5 (Beech B200) and constants |   |   |
|---|---|---|
| Source: Larkfield manual 22-10-417 Rev B, section 3. Correction the ADC adds to sensed static pressure, as a fraction of Qci. |   |   |
| Every SSEC calculation in this workbook points at the table and constants on this sheet. |   |   |
| Indicated Mach | +dPs / Qci |   |
| 0.1 | 0.006 |   |
| 0.15 | 0.012 |   |
| 0.2 | 0.018 |   |
| 0.25 | 0.023 |   |
| 0.3 | 0.028 |   |
| 0.35 | 0.032 |   |
| 0.4 | 0.0355 |   |
| 0.45 | 0.0385 |   |
| 0.5 | 0.041 |   |
| 0.55 | 0.043 |   |
| Standard-atmosphere constants |   |   |
| P0 | 29.9213 | inHg, sea level pressure |
| LAPSE | 0 | 1/ft |
| EXP | 5.2559 | exponent |
| A0 | 661.479 | kt, sea level speed of sound |
| INHG\_PSI | 2.036 | inHg per psi |
| Formulas used |   |   |
| P = P0 x (1 - LAPSE x h)^EXP     Qc = P0 x ((1 + 0.2 (V/A0)^2)^3.5 - 1)     Mach = sqrt(5 x ((Qc/P + 1)^(2/7) - 1)) |   |   |
| dPs = k x Qc, with k interpolated from the table.     Corrected altitude comes from P + dPs; corrected airspeed comes from Qc - dPs. |   |   |
| Adding static pressure makes altitude read LOWER. That is why a correctly strapped ADC reads low on a test set. |   |   |

… (4 more sheets in the original file: D\_N417, D\_N422, D\_N431, D\_N438)

## King\_Air\_findings\_report.docx

[Open the file](output/King_Air_findings_report.docx) · Word document, 463 KB

To: Leticia Turner, Director of Maintenance, Uwharrie Air Medical. Copy: Henry Garza.  
From: Paw Creek Flight Test Group, job 26-0813. August 19, 2026. Times are EDT.

**Do not sign the Larkfield PO.** Nothing in your data shows a bad box, and \$260,930 of boxes would not fix any of the four airplanes. The faults are in the wiring, a static line and a cable: two missing jumpers and one ground return on three ships, a static leak on N431, and a slack servo cable on N438.

**Take N431 off Friday’s trip and do not copy its setup.** It has the most faults of the four. Two of them cancel in cruise, which is why it looked clean.

**No airplane is ready for Friday as of today.** N417 is the one to try for. It can go only if it clears every gate in the Friday section by 6 PM Thursday. Line up a backup now.

| **Tail** | **What you had**                | **What it is**                                                                                                                                                                                                                                                                                              | **Fix**                                                                |
|----------|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| **N417** | Left ADC bad. Heading good.     | Left ADC is right. **Right ADC is missing its B200 static correction**: 144 ft high and 4 kt fast at FL240, and the transponder sends it. **Left heading went 5° off** when the med rack air compressor ran as the airplane turned through south. It looked good only because both legs were east and west. | Add two ADC2 jumpers. Move the compressor ground return.               |
| **N422** | Left ADC bad. AHRS bad.         | Same two faults as N417. Heading is up to 7° off. The S-turns are the autopilot following that heading, not the roll servo.                                                                                                                                                                                 | Same as N417.                                                          |
| **N431** | Clean.                          | Same two faults, **plus cabin air leaking into the right static line**. The leak pulls the right side down 129 ft; the missing correction pushes it up 136 ft.                                                                                                                                              | Fix the leak and add the jumpers together. Move the compressor return. |
| **N438** | Both ADCs bad. Pitch servo bad. | Both ADCs are right and so is the heading. **The pitch servo bridle cable is 8 lb under the chart** and goes slack when it gets cold.                                                                                                                                                                       | Set the cable to the chart. Leave its two extra jumpers in.            |

##### What to do now

1\. **Today, Larkfield.** Tell them no PO. Ask for three things in writing: (a) a corrected wiring sheet 14 that puts W2231 and W2233 back, or approval to wire P2 to Rev A; (b) agreement that a B200-strapped ADC should read low on a test set by the amounts in Job A; (c) that they are warning the owners of the other six Rev B kits, who probably have the same altitude error.

2\. **Today, the fleet.** Keep N417, N422 and N431 off the line until Jobs A, B and C are done (for C, securing the compressor off is the stopgap). At FL240 and 190 kt, the N417 and N422 transponders are over 140 ft from the left altimeter. 14 CFR 91.217 allows 125 ft. N431’s error is hidden and changes with cabin pressure. Keep N438 down until its cable is set.

3\. **Today, Henry.** Start Job B on N417 and the Job C ramp check; neither waits on Larkfield. Two planned items would do harm: do not remove the N438 jumpers, and do not load gain file 3.2. All four quote lines and all seven open items are answered below; none of them goes ahead as written.

4\. **Thursday by 6 PM, you.** Go or no-go on N417 for Friday. 6 PM is our suggested cutoff.

#### How we know

##### 1. The left ADCs are right. The right ADCs on the three Rev B ships are not.

A B200 senses static pressure slightly low in flight, so the ADC adds a correction. Grounding pins 31 and 33 tells it to. Henry’s test set feeds the ports true pressure, so a box that is correcting **must read low** once airspeed is applied. The manual’s B200 table works out to 81 ft low at 10,000 ft / 200 kt, 136 ft at 24,000 / 190, and 166 ft at 24,000 / 205. All 15 readings on the strapped boxes match that within 6 ft and 0.4 kt. The boxes that “passed” are the three with no correction. With no airspeed the correction is zero, which is why every box was fine on static only.

In flight, the N417 and N422 splits match the missing correction within 1 ft at every speed. GPS height shows which side is true: when N417 went from 145 to 205 kt at FL240, GPS height against the left altimeter moved 5 ft. Against the right it moved 113 ft. Left-side true airspeed agrees with GPS within 0.4% on all four.

Rev B of sheet 14 removed W2231 and W2233 as “duplicates.” They are the ADC2 jumpers. N438 was wired to Rev A, still has them, and is the only ship right on both sides. Nothing flags the fault: no jumpers at all passes the parity check, and the altitude comparator waits for 200 ft.

(picture: Line chart of ADC2 minus ADC1 altitude for four aircraft)

**Figure 1.** Altitude split on all four flights. Without the cabin pressurized, N431 is the same as N417 and N422.

##### 2. The heading error is the med rack air compressor, on all three ships that have one.

The left heading starts to move when the 12 A compressor starts and recovers when it stops (Figure 2). Its current returns through structure at stud GS-27, 35 in from magnetometer 1. The manual wants 60 in. The 18 A inverter is on a twisted pair to GS-11 and does nothing to heading. Larkfield’s advisory covers slow alignment after a cold start, not this.

The error is largest near north and south and close to zero near east and west. **N417 flew its legs on 080 and 260, so it looked good.** One compressor run caught it turning through south, and the left heading went 5.1° off. Its other five turns, compressor off, show nothing. The right heading moves up to 3° as well, so new AHRS boxes or a new magnetometer spot will not cure it. The compass swings passed because cabin power was off.

(picture: Three stacked charts of left heading error with compressor running periods shaded)

**Figure 2.** Left heading error against GPS track and wind. Shaded: compressor on. Dotted: 2° limit. The ramps are the AHRS’s 20 s lag.

##### 3. N431 has a cabin leak into static side 2.

With the cabin open at 8,000 ft and 225 kt, N431 is 108 ft apart, the same as N417 and over the 75 ft limit. With 6.0 psi in the cabin, the right side is pulled down 129 ft and the split shrinks to 7 ft. When Frank selected the cabin up to about 9,750 ft (4.5 psi), the pull dropped to 98 ft. The error is 0.53% of cabin differential both times, as a leak would be. No other ship shows it. **Fix only one of the two faults and N431 will be about 130 ft off.**

Henry’s check hinted at it: side 2 lost 70 ft, every other line 5 to 10. It passed because the check used the 1,000 ft pull for unpressurized airplanes. A pressurized airplane is pulled to full cabin differential. Scaled up, 70 ft becomes roughly 1,400 ft against a limit of about 306.

##### 4. N438 porpoises because the servo cable is slack when cold.

By the end of cruise the servo swings 7.9° at the capstan, enough for 1.0° of elevator. The elevator moves 0.18°. The slack was not there at 8,000 ft or at level-off. It appeared 6 minutes later and grew as the tail cold-soaked (Figure 3). After the elevator cable change the bridle was set to 17 lb at 90°F; the chart calls for 25. “15 to 25 like the rest” mixed readings taken at different temperatures. At FL240 that leaves about 3 lb. Servo current drops while it crosses the slack, so the motor is unloaded, not failing. The clutch is in limits, and switching ADCs changed nothing.

(picture: Two charts showing lost motion between pitch servo and elevator on N438)

**Figure 3.** Left: lost motion. Right: two minutes late in the cruise. The cycle is 31 s; altitude swings 30 ft against a 20 ft limit.

#### Work for Henry

[TABLE]

##### Re-fly cards

| **Card**        | **Fly**                                                                                                            | **Pass**                                                                                                                       |
|-----------------|--------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| **R1** Air data | 8,000 ft, cabin open: 140, 170, 225 kt. FL240, pressurized: 145, 190, 205 kt. At 190, cabin up to 10,000 and back. | Split 75 ft and 3 kt or less everywhere; expect under 10 ft. No change with cabin pressure. Transponder within 125 ft of ALT1. |
| **R2** Heading  | HDG mode, rack on, 350 then 170. At least three compressor runs each leg, about 10 minutes a leg.                  | Both headings within 2° of the GPS reference. Left and right within 4°. Bug held within 1°.                                    |
| **R3** Pitch    | FL240, ALT hold, 45 minutes level.                                                                                 | Within 20 ft, no repeating cycle. Servo and elevator move together.                                                            |

#### By tail

| **Tail** | **What is wrong**                              | **How we know**                                                                                                                                                                                 | **Fix, in this order**                                                                       | **Re-fly**                    |
|----------|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|-------------------------------|
| **N417** | ADC2 not strapped. Compressor return at GS-27. | P2-31 and P2-33 open. Split 144 ft, 3.8 kt at FL240 / 190. Left heading −5.1° in the 10:49:52 turn. ADC swap: low reading stayed on the left.                                                   | A (jumpers), B (leak check), C (compressor return)                                           | R1, R2                        |
| **N422** | Same two.                                      | Split 143 ft. On ADC2 the airplane flew 23,859 ft while reporting 24,000. Left heading +6.6° on the 350 leg and −6.8° on 170, in step with the compressor. AHRS swap: error stayed on the left. | A, B, C, same as N417                                                                        | R1, R2                        |
| **N431** | Same two, plus static side 2 leak.             | Split 108 ft cabin open, 7 ft pressurized, 41 ft with cabin up. Left heading +5.4° on the 030 leg and −4.4° on 210. NAV hid it because NAV steers to the course, not the heading.               | B (find and fix side 2), A, repeat B if a line was opened, C. Do not fly it between B and A. | R1, R2                        |
| **N438** | Bridle 17 lb, chart 25.                        | Splits 0 ft and 0 kt. No compressor, no heading shift. Servo moves, elevator does not.                                                                                                          | D (bridle), B (leak check)                                                                   | R3, then the cabin step of R1 |

Ship order: N417 and N422 first, for Friday. Then N438, which needs no outside paperwork. N431 last.

#### The quote, line by line

| **Line**               | **Buy?** | **Reason**                                                                                                                                             |
|------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5 ADCs, \$108,250      | **NO**   | All five read what a correct B200 ADC should. Swapping them on N417 moved nothing.                                                                     |
| 8 AHRS, \$143,200      | **NO**   | The error follows the compressor. N438’s two have no fault at all. Five of your eight serials are in Advisory 2207, but it covers slow alignment only. |
| 1 pitch servo, \$9,480 | **NO**   | The servo works. Its cable is 8 lb slack.                                                                                                              |
| Gain file 3.2, free    | **NO**   | It takes about 30% out of the altitude loop. On N438 it would soften the porpoise and leave the slack cable. The other three hold altitude well.       |

If you bought all 14 and they came back no-fault-found, restock and bench fees could reach \$68,286.

#### Henry’s open items

| **\#** | **Item and plan**                                         | **Do it?**     | **Reason**                                                                                                                 |
|--------|-----------------------------------------------------------|----------------|----------------------------------------------------------------------------------------------------------------------------|
| 1      | All: exchange ADC1                                        | **NO**         | ADC1 is correct on all four. Close it.                                                                                     |
| 2      | N438: exchange ADC2                                       | **NO**         | Correct too. Close it.                                                                                                     |
| 3      | N438: remove P2 jumpers                                   | **NO**         | They are the B200 strap. Pull them and N438 gets the N417 fault, with no flag. Record them against the corrected sheet 14. |
| 4      | N417, N422: close split when ADC1 is exchanged; copy N431 | **NO**         | New ADC1s would leave the split as it is. N431 has the same missing jumpers. Close on Job A and R1.                        |
| 5      | N422, N431: exchange AHRS, re-swing                       | **NO** to AHRS | **Yes** to the re-swing, after Job C, compressor running. Add N417 to this item.                                           |
| 6      | N438: pitch servo and file 3.2                            | **NO**         | Do Job D. Keep file 3.1.                                                                                                   |
| 7      | N431: none, ready for line                                | **NO**         | Reopen: Jobs A, B and C.                                                                                                   |

#### Friday, 0600 out of Concord

**Only N417, and only if all of these are done by 6 PM Thursday.** It has no static leak in the flight data, its bridle is on the chart, and it has the rack and one stretcher. We assumed one stretcher is enough.

1\. Larkfield’s written wiring data is in hand, and Job A is complete on the test set and transponder.

2\. Job B passes on both static sides.

3\. Job C is complete, **or** the compressor is off with its breaker secured for the trip. The second way needs your medical crew to agree they can do without it, and your inoperative-equipment procedure to allow it.

4\. R1 and R2 pass in flight Thursday. If the compressor is secured, fly R2 with the rest of the rack on. The GPS comparison needs our recorder and base antenna, and Thursday is not scheduled, so arrange it with us today. Without them, the check is that the left/right heading split does not move when the compressor starts.

5\. Your inspector signs it back to service.

Miss one and N417 stays home. Whether the work fits is Henry’s call; Larkfield’s written data is the likeliest holdup. N422 needs the same work, so run it alongside as the spare if Henry has the hands. N431 also needs a leak found and fixed. N438 has no med rack or stretcher position.

#### What the data cannot settle

| **Open question**                                                                                                | **What settles it**                                                                         |
|------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Where the N431 side 2 leak is. The new tee is the first suspect, not proven.                                     | Section-by-section isolation in Job B.                                                      |
| Whether N438’s cable was set low or its clamps slipped.                                                          | Slip mark and clamp torque, before anyone adjusts it.                                       |
| Whether N438’s servo is fully healthy.                                                                           | R3 after Job D. If it still porpoises with tension on the chart, the servo is back in play. |
| N417’s error on a steady north or south heading. We have one turn.                                               | Job C step 1, a few minutes on the ramp.                                                    |
| What Rev A sheet 14 says. We were not given it and worked from the wire numbers, N438’s ohms and the P1 pattern. | Larkfield’s Rev A sheet and written correction.                                             |
| Whether N417, N422 or N431 flew trips since the kits went in. The log does not say.                              | Your flight records. If they did, talk to your FAA inspector about the altitude reporting.  |
| Exact regulation wording. We cited 91.217, 23.1325 and Part 43 App. E without the books in hand.                 | Henry checks current text and the B200 manual before sign-off.                              |

#### If Larkfield argues

| **They say**                                                                      | **Answer (workbook sheet)**                                                                                                                 |
|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| “If it reads 130+ low against a calibrated test set I can’t argue with that.”     | Your section 3 table says it should. 15 of 15 readings match within 6 ft. (ADC test set)                                                    |
| “A drafting cleanup … two lines that looked like duplicates of the ADC1 jumpers.” | They are on P2, the ADC2 connector. The split equals your missing correction within 1 ft on two ships. (Air data in flight)                 |
| “I’d rather swap than argue.” (AHRS)                                              | The error comes and goes with a 12 A compressor on three ships, and stayed on the left when the boxes were swapped. (Heading vs compressor) |
