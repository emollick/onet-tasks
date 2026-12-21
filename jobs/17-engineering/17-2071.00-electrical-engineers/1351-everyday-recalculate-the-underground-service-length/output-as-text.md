# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## UG-14\_Rev3\_Calculation.xlsx

[Open the file](output/UG-14_Rev3_Calculation.xlsx) · Excel workbook, 64 KB

**Sheet: Results**

| UG-14 Rev 3: results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every number here is pulled from the calculation sheets. Tables 1 and 2 are what is printed on UG-14 Rev 3. |   |   |   |   |   |   |   |
| Yellow cells with blue figures are typed inputs. White cells are formulas. Green cells are the published lengths. |   |   |   |   |   |   |   |
| Table 1. Maximum trench length, feet |   |   |   |   |   |   |   |
| VD = voltage drop sets the length. FL = flicker sets it. 400 ft limit = both allow 400 ft or more. |   |   |   |   |   |   |   |
| Compressor | kVA | 1/0-1/0-2 |   | 4/0-4/0-2/0 |   | 350-350-4/0 |   |
|   |   | ft | Set by | ft | Set by | ft | Set by |
| 3 ton and smaller | 25 | 145 | VD | 295 | VD | 400 | 400 ft limit |
| 3 ton and smaller | 37.5 | 155 | VD | 315 | VD | 400 | 400 ft limit |
| 3 ton and smaller | 50 | 155 | VD | 315 | VD | 400 | 400 ft limit |
| 3 ton and smaller | 75 | 155 | VD | 320 | VD | 400 | 400 ft limit |
| 3 ton and smaller | 100 | 160 | VD | 325 | VD | 400 | 400 ft limit |
| 3-1/2 and 4 ton | 25 | 95 | FL | 180 | FL | 260 | FL |
| 3-1/2 and 4 ton | 37.5 | 130 | VD | 265 | VD | 400 | 400 ft limit |
| 3-1/2 and 4 ton | 50 | 130 | VD | 265 | VD | 400 | 400 ft limit |
| 3-1/2 and 4 ton | 75 | 130 | VD | 265 | VD | 400 | 400 ft limit |
| 3-1/2 and 4 ton | 100 | 130 | VD | 270 | VD | 400 | 400 ft limit |
| 5 ton | 25 | 40 | FL | 85 | FL | 125 | FL |
| 5 ton | 37.5 | 100 | FL | 190 | FL | 275 | FL |
| 5 ton | 50 | 110 | VD | 225 | VD | 335 | FL |
| 5 ton | 75 | 110 | VD | 230 | VD | 370 | VD |
| 5 ton | 100 | 110 | VD | 230 | VD | 375 | VD |
| Table 2. Minimum trench length for fault current, feet |   |   |   |   |   |   |   |
| At these lengths and longer, fault current at the meter base is 10,000 A or less. L-L or L-N = the fault that sets the length. |   |   |   |   |   |   |   |
| Compressor | kVA | 1/0-1/0-2 |   | 4/0-4/0-2/0 |   | 350-350-4/0 |   |
|   |   | ft | Set by | ft | Set by | ft | Set by |
| All | 25 | none | - | none | - | none | - |
| All | 37.5 | none | - | 5 | L-N | 10 | L-N |
| All | 50 | none | - | 15 | L-N | 30 | L-N |
| All | 75 | 25 | L-L | 50 | L-L | 80 | L-L |
| All | 100 | 35 | L-L | 75 | L-L | 110 | L-L |
| Checks |   |   |   |   |   |   |   |
| New pads used in the impedance values |   |   |   |   | 51 | all five sizes |   |
| Nameplates used for LRA |   |   |   |   | 45 | across-the-line only |   |
| Table 1: drop and flicker within limits at every published length |   |   |   |   | OK | 45 cases |   |
| Design demand current within duct ampacity (EG-07 3.4) |   |   |   |   | OK | 45 cases |   |
| Table 2: both faults 10,000 A or less at every published length |   |   |   |   | OK | 15 cases |   |
| Every Table 2 minimum is shorter than the Table 1 maximum |   |   |   |   | OK | 15 cases |   |
| Change from Rev 2 (06/2009), feet |   |   |   |   |   |   |   |
| 75 and 100 kVA pads are new in Rev 3. |   |   |   |   |   |   |   |
| Compressor | kVA | 1/0-1/0-2 |   | 4/0-4/0-2/0 |   | 350-350-4/0 |   |
|   |   | Rev 2 | Change | Rev 2 | Change | Rev 2 | Change |
| 3 ton and smaller | 25 | 370 | -225 | 400 | -105 | 400 | 0 |
| 3 ton and smaller | 37.5 | 380 | -225 | 400 | -85 | 400 | 0 |
| 3 ton and smaller | 50 | 380 | -225 | 400 | -85 | 400 | 0 |
| 3-1/2 and 4 ton | 25 | 220 | -125 | 400 | -220 | 400 | -140 |
| 3-1/2 and 4 ton | 37.5 | 260 | -130 | 400 | -135 | 400 | 0 |
| 3-1/2 and 4 ton | 50 | 280 | -150 | 400 | -135 | 400 | 0 |
| 5 ton | 25 | 140 | -100 | 260 | -175 | 380 | -255 |
| 5 ton | 37.5 | 180 | -80 | 330 | -140 | 400 | -125 |
| 5 ton | 50 | 200 | -90 | 360 | -135 | 400 | -65 |

**Sheet: Criteria**

| Design criteria |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: EG-07, issued November 18, 2026. Change a yellow cell and the whole workbook follows. |   |   |   |   |   |
| Item | Value | Unit | EG-07 | Name used in formulas |   |
| Steady voltage drop limit, transformer plus service | 4.2 | % of 240 V | 3.1 | Drop\_limit |   |
| Motor starting dip (flicker) limit, transformer plus service | 4 | % of 240 V | 3.2 | Flicker\_limit |   |
| Available fault current limit at meter base | 10000 | A symmetrical | 3.3 | Fault\_limit |   |
| Line-to-line voltage | 240 | V | 1 | V\_LL |   |
| Line-to-neutral voltage | 120 | V | 1 | V\_LN |   |
| Load power factor | 0.95 | per unit | 2 | PF\_load |   |
| Motor starting power factor | 0.6 | per unit | 4.4 | PF\_start |   |
| Transformer loading for steady drop | 1.25 | x nameplate kVA | 4.3 | Xfmr\_loading |   |
| Conductor temperature, voltage drop and flicker | 75 | deg C | 4.2 | Temp\_drop |   |
| Conductor temperature, fault current | 25 | deg C | 4.2 | Temp\_fault |   |
| Half-winding resistance multiplier, line-to-neutral fault | 1.5 | x %R | 4.5 | Half\_R |   |
| Half-winding reactance multiplier, line-to-neutral fault | 1.2 | x %X | 4.5 | Half\_X |   |
| Cable in the tails (5 ft transformer + 10 ft riser and meter base) | 15 | ft | 5.1 | Tails\_ft |   |
| Rounding step | 5 | ft | 5.2 | Round\_ft |   |
| Longest trench shown | 400 | ft | 5.3 | Cap\_ft |   |
| Load reactive factor | 0.3122 | sin of load angle | derived | RF\_load |   |
| Starting reactive factor | 0.8 | sin of starting angle | derived | RF\_start |   |
| Service classes (EG-07 section 2) |   |   |   |   |   |
| Largest compressor | Class | Up to, tons | Demand without charger, kW | Vehicle charger adder, kW | Design demand, kW |
| 3 ton and smaller | A | 3 | 12 | 7 | 19 |
| 3-1/2 and 4 ton | B | 4 | 15.5 | 7 | 22.5 |
| 5 ton | C | 5 | 19 | 7 | 26 |

**Sheet: Transformers**

| Transformer impedance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: xfmr\_receipts\_1ph\_2023-2026.xlsx, all 63 receipts copied as received. Used = padmount, bought new, received since January 2023 (EG-07 4.1). Pole units and shop rebuilds are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| %R = load loss (W) / (kVA x 10).  %X = SQRT(%IZ^2 - %R^2).  No temperature correction (EG-07 4.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New padmounts: values used in the calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| kVA | Units used | Average %IZ | Average load loss, W | Average %R | Average %X | Lowest %IZ | Serial of that unit | Its load loss, W | Its %R | Its %X |   |   |   |   |
| 25 | 13 | 2.0354 | 269.769 | 1.0791 | 1.7258 | 1.87 | PG-2392657 | 254 | 1.016 | 1.5699 |   |   |   |   |
| 37.5 | 8 | 1.9038 | 366.375 | 0.977 | 1.6339 | 1.77 | H5037655 | 351 | 0.936 | 1.5023 |   |   |   |   |
| 50 | 15 | 1.9367 | 473.133 | 0.9463 | 1.6898 | 1.77 | H7109648 | 455 | 0.91 | 1.5182 |   |   |   |   |
| 75 | 9 | 2.0278 | 669.333 | 0.8924 | 1.8208 | 1.85 | PG-2665132 | 694 | 0.9253 | 1.602 |   |   |   |   |
| 100 | 6 | 2.0683 | 844 | 0.844 | 1.8883 | 1.88 | 26E648936 | 820 | 0.82 | 1.6917 |   |   |   |   |
| Total | 51 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reconditioned padmounts: not used for UG-14, shown for the side check on the Min length sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| kVA | Units |   |   |   |   | Lowest %IZ | Serial of that unit | Its load loss, W | Its %R | Its %X |   |   |   |   |
| 25 | 1 |   |   |   |   | 1.62 | R62294 | 345 | 1.38 | 0.8485 |   |   |   |   |
| 37.5 | 1 |   |   |   |   | 1.58 | R29215 | 470 | 1.2533 | 0.9621 |   |   |   |   |
| 50 | 2 |   |   |   |   | 1.51 | R33097 | 598 | 1.196 | 0.9218 |   |   |   |   |
| Receipts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns A to M are the warehouse file. Columns N and O are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rec'd | PO | Mfr | Serial | kVA | Type | Cond | Pri V | Sec V | % IZ (85 C) | NL loss (W) | Load loss (W) | Yard / remarks | Group | Lookup key |
| 2023-02-23 | 41236 | ERM | 23E514002 | 50 | POLE | NEW | 7200 | 120/240 | 1.74 | 103 | 489 |   | not used | not used\|50\|1.74 |
| 2023-04-05 | 41268 | PGT | PG-2338140 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 2.02 | 105 | 441 |   | new pad | new pad\|50\|2.02 |
| 2023-04-12 | 41304 | HWI | H5037655 | 37.5 | PAD | NEW | 12470GY/7200 | 240/120 | 1.77 | 84 | 351 | Yard B | new pad | new pad\|37.5\|1.77 |
| 2023-04-17 | 41316 | PGT | PG-2392657 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 1.87 | 63 | 254 | Yard A, rack 2 | new pad | new pad\|25\|1.87 |
| 2023-04-17 | 41316 | ERM | 23E705136 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 2.09 | 97 | 496 |   | new pad | new pad\|50\|2.09 |
| 2023-04-25 | 41360 | ERM | 23E403677 | 25 | POLE | NEW | 7200 | 120/240 | 1.77 | 63 | 281 |   | not used | not used\|25\|1.77 |
| 2023-05-02 | 41405 | HWI | H4032085 | 37.5 | PAD | NEW | 12470GY/7200 | 240/120 | 2.06 | 85 | 362 | Yard A, rack 2 | new pad | new pad\|37.5\|2.06 |
| 2023-06-26 | 41454 | ERM | 23E490487 | 75 | PAD | NEW | 12470GY/7200 | 240/120 | 1.87 | 136 | 708 | Yard A, rack 2 | new pad | new pad\|75\|1.87 |
| 2023-07-03 | 41466 | PGT | PG-2399181 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 1.97 | 105 | 462 | Yard B | new pad | new pad\|50\|1.97 |
| 2023-08-07 | 41524 | HWI | H8603172 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 2.17 | 65 | 252 |   | new pad | new pad\|25\|2.17 |
| 2023-08-14 | 41583 | ERM | 23E832948 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 2.07 | 104 | 467 | Yard A | new pad | new pad\|50\|2.07 |
| 2023-11-03 | 41625 | HWI | H8530188 | 37.5 | POLE | NEW | 7200 | 120/240 | 1.81 | 82 | 381 |   | not used | not used\|37.5\|1.81 |
| 2023-11-06 | 41641 | PGT | PG-2354833 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 1.91 | 103 | 474 |   | new pad | new pad\|50\|1.91 |
| 2023-11-07 | 41676 | ERM | 23E800675 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 2.18 | 60 | 283 | Yard A | new pad | new pad\|25\|2.18 |
| 2023-11-09 | 41706 | PGT | PG-2386008 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 1.95 | 62 | 260 |   | new pad | new pad\|25\|1.95 |
| 2023-11-13 | 41720 | HWI | H2090518 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 1.86 | 100 | 465 | Yard A, rack 2 | new pad | new pad\|50\|1.86 |
| 2023-11-24 | 41772 | HWI | H7472506 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 2.05 | 64 | 283 |   | new pad | new pad\|25\|2.05 |
| 2023-11-27 | 41810 | HWI | H2964541 | 100 | PAD | NEW | 12470GY/7200 | 240/120 | 1.92 | 178 | 836 |   | new pad | new pad\|100\|1.92 |
| 2024-01-04 | 41868 | HWI | H5154287 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 2.01 | 105 | 484 |   | new pad | new pad\|50\|2.01 |
| 2024-02-01 | 41882 | ERM | 24E571007 | 75 | PAD | NEW | 12470GY/7200 | 240/120 | 2.02 | 140 | 649 |   | new pad | new pad\|75\|2.02 |
| 2024-02-28 | 41918 | PGT | PG-2457024 | 100 | PAD | NEW | 12470GY/7200 | 240/120 | 2.14 | 165 | 810 | Yard B | new pad | new pad\|100\|2.14 |
| 2024-02-28 | RO-338 | SER | R33097 | 50 | PAD | RECON | 12470GY/7200 | 240/120 | 1.51 | 168 | 598 | shop rebuild, tested in house | recon pad | recon pad\|50\|1.51 |
| 2024-03-01 | 41941 | PGT | PG-2473565 | 75 | PAD | NEW | 12470GY/7200 | 240/120 | 2.11 | 139 | 665 |   | new pad | new pad\|75\|2.11 |
| 2024-03-04 | 41966 | HWI | H3444044 | 25 | POLE | NEW | 7200 | 120/240 | 1.9 | 60 | 274 | Yard A | not used | not used\|25\|1.9 |
| 2024-03-07 | 42014 | PGT | PG-2477566 | 100 | PAD | NEW | 12470GY/7200 | 240/120 | 2.24 | 165 | 838 |   | new pad | new pad\|100\|2.24 |
| 2024-04-05 | RO-400 | SER | R62294 | 25 | PAD | RECON | 12470GY/7200 | 240/120 | 1.62 | 96 | 345 | shop rebuild, tested in house | recon pad | recon pad\|25\|1.62 |
| 2024-06-06 | 42067 | HWI | H7718312 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 1.79 | 99 | 495 |   | new pad | new pad\|50\|1.79 |
| 2024-06-26 | 42089 | HWI | H2844290 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 2.05 | 99 | 485 |   | new pad | new pad\|50\|2.05 |
| 2024-07-22 | 42104 | ERM | 24E694315 | 37.5 | PAD | NEW | 12470GY/7200 | 240/120 | 1.84 | 84 | 354 | Yard A | new pad | new pad\|37.5\|1.84 |
| 2024-08-07 | 42152 | ERM | 24E173731 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 1.91 | 63 | 274 |   | new pad | new pad\|25\|1.91 |
| 2024-08-26 | 42201 | HWI | H7109648 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 1.77 | 97 | 455 |   | new pad | new pad\|50\|1.77 |
| 2024-09-23 | 42241 | HWI | H9117398 | 75 | PAD | NEW | 12470GY/7200 | 240/120 | 2.12 | 143 | 637 |   | new pad | new pad\|75\|2.12 |
| 2024-10-10 | 42256 | PGT | PG-2472733 | 37.5 | PAD | NEW | 12470GY/7200 | 240/120 | 1.84 | 80 | 355 | set - storm stock | new pad | new pad\|37.5\|1.84 |
| 2024-10-14 | RO-476 | SER | R29215 | 37.5 | PAD | RECON | 12470GY/7200 | 240/120 | 1.58 | 131 | 470 | shop rebuild, tested in house | recon pad | recon pad\|37.5\|1.58 |
| 2024-12-05 | 42309 | ERM | 24E894970 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 1.89 | 61 | 277 |   | new pad | new pad\|25\|1.89 |
| 2024-12-09 | 42362 | HWI | H7152201 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 2 | 59 | 280 |   | new pad | new pad\|25\|2 |
| 2025-01-17 | 42405 | PGT | PG-2553209 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 2.2 | 63 | 282 |   | new pad | new pad\|25\|2.2 |
| 2025-02-10 | 42453 | ERM | 25E945234 | 25 | PAD | NEW | 12470GY/7200 | 240/120 | 2.19 | 63 | 268 |   | new pad | new pad\|25\|2.19 |
| 2025-04-15 | 42495 | HWI | H1486206 | 75 | PAD | NEW | 12470GY/7200 | 240/120 | 2.22 | 140 | 679 |   | new pad | new pad\|75\|2.22 |
| 2025-04-21 | 42520 | ERM | 25E826161 | 75 | PAD | NEW | 12470GY/7200 | 240/120 | 1.96 | 134 | 666 | Yard A | new pad | new pad\|75\|1.96 |
| 2025-04-25 | 42534 | ERM | 25E207119 | 50 | PAD | NEW | 12470GY/7200 | 240/120 | 1.95 | 99 | 447 | Yard A | new pad | new pad\|50\|1.95 |

… (22 more rows in the original file)

**Sheet: Compressors**

| Compressor starting current |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: ac\_nameplate\_survey\_2026.csv, all 51 nameplates. Used = started across the line (ATL). Inverter (INV) and soft starter (SS) units are left out (EG-07 4.4). |   |   |   |   |   |   |   |   |   |   |   |
| Class | Compressor | Units used | Highest LRA, A |   |   |   |   |   |   |   |   |
| A | 3 ton and smaller | 20 | 82 |   |   |   |   |   |   |   |   |
| B | 3-1/2 and 4 ton | 16 | 121 |   |   |   |   |   |   |   |   |
| C | 5 ton | 9 | 151 |   |   |   |   |   |   |   |   |
| Nameplates |   |   |   |   |   |   |   |   |   |   |   |
| Date | Tech | Location no. | Subdivision | Unit | Tons | Volts | RLA | LRA | Start | Remarks | Class if used |
| 2026-06-03 | JD | 15-5406 | Oak Hollow | HP | 3.5 | 208/230 | 16.3 | 94 | ATL |   | B |
| 2026-06-03 | JD | 16-4643 | Oak Hollow | HP | 4 | 208/230 | 20.4 | 104 | ATL |   | B |
| 2026-06-08 | CE | 40-1189 | Grants Mill Trace | AC | 2.5 | 208/230 | 12.6 | 67 | ATL |   | A |
| 2026-06-08 | CE | 19-1707 | Dunnavant Cove | AC | 3 | 208/230 | 16.6 | 82 | ATL |   | A |
| 2026-06-09 | JD | 21-5290 | Oak Hollow | HP | 2.5 | 208/230 | 12.8 | 20 | INV | inverter drive, LRA is max starting amps on plate | not used |
| 2026-06-11 | JD | 30-5997 | Dunnavant Cove | HP | 5 | 208/230 | 27.5 | 133 | ATL |   | C |
| 2026-06-12 | JD | 39-9193 | Sterling Ridge | HP | 4 | 208/230 | 22.1 | 107 | ATL |   | B |
| 2026-06-12 | JD | 12-5103 | Oak Hollow | AC | 4 | 208/230 | 19.5 | 117 | ATL | 2nd unit at house | B |
| 2026-06-15 | JD | 43-4104 | Dunnavant Cove | HP | 2 | 208/230 | 10.9 | 52 | ATL |   | A |
| 2026-06-15 | JD | 39-2741 | Overton Pl | AC | 4 | 208/230 | 22.5 | 113 | ATL |   | B |
| 2026-06-17 | CE | 36-9301 | Grants Mill Trace | HP | 5 | 208/230 | 27.5 | 139 | ATL |   | C |
| 2026-06-22 | JD | 32-4254 | Sterling Ridge | HP | 3 | 208/230 | 15.6 | 81 | ATL |   | A |
| 2026-06-22 | JD | 14-3126 | Oak Hollow | HP | 3 | 208/230 | 15 | 71 | ATL | 2nd unit at house | A |
| 2026-06-22 | JD | 38-3674 | Oak Hollow | HP | 2.5 | 208/230 | 12.7 | 60 | ATL |   | A |
| 2026-06-24 | JD | 43-5619 | Sterling Ridge | HP | 4 | 208/230 | 19.1 | 112 | ATL |   | B |
| 2026-06-26 | CE | 40-4036 | Sterling Ridge | AC | 3.5 | 208/230 | 18 | 101 | ATL |   | B |
| 2026-06-29 | CE | 11-5312 | Grants Mill Trace | HP | 5 | 208/230 | 29.4 | 39 | INV | inverter drive, LRA is max starting amps on plate | not used |
| 2026-06-30 | CE | 31-5005 | Oak Hollow | AC | 3 | 208/230 | 16.2 | 75 | ATL |   | A |
| 2026-07-06 | CE | 33-3997 | Oak Hollow | AC | 3 | 208/230 | 16.5 | 74 | ATL |   | A |
| 2026-07-06 | CE | 16-8776 | Grants Mill Trace | HP | 5 | 208/230 | 23.7 | 139 | ATL |   | C |
| 2026-07-06 | CE | 43-1081 | Oak Hollow | HP | 3 | 208/230 | 15.1 | 24 | INV | inverter drive, LRA is max starting amps on plate | not used |
| 2026-07-06 | CE | 20-7545 | Oak Hollow | AC | 5 | 208/230 | 28.5 | 151 | ATL |   | C |
| 2026-07-06 | CE | 30-5984 | Sterling Ridge | AC | 3 | 208/230 | 16.9 | 70 | ATL |   | A |
| 2026-07-08 | JD | 20-7381 | Grants Mill Trace | HP | 4 | 208/230 | 20.6 | 121 | ATL |   | B |
| 2026-07-13 | CE | 29-3371 | Oak Hollow | HP | 4 | 208/230 | 22.2 | 117 | ATL |   | B |
| 2026-07-13 | CE | 19-9581 | Dunnavant Cove | HP | 5 | 208/230 | 28.2 | 131 | ATL |   | C |
| 2026-07-13 | CE | 16-1510 | Oak Hollow | AC | 4 | 208/230 | 19.9 | 51 | SS | soft starter, LRA is reduced value on starter label | not used |
| 2026-07-14 | JD | 17-7170 | Bear Creek Rd | HP | 3 | 208/230 | 15.6 | 71 | ATL | 2nd unit at house | A |
| 2026-07-14 | JD | 45-5006 | Bear Creek Rd | AC | 5 | 208/230 | 25.2 | 147 | ATL |   | C |
| 2026-07-16 | CE | 40-2148 | Dunnavant Cove | HP | 2 | 208/230 | 12 | 54 | ATL |   | A |
| 2026-07-17 | JD | 15-8763 | Grants Mill Trace | HP | 2.5 | 208/230 | 13.3 | 66 | ATL |   | A |
| 2026-07-20 | JD | 26-4362 | Sterling Ridge | HP | 2 | 208/230 | 11.7 | 60 | ATL |   | A |
| 2026-07-22 | CE | 35-2257 | Bear Creek Rd | AC | 3 | 208/230 | 15.2 | 81 | ATL | changeout | A |
| 2026-07-22 | CE | 23-2269 | Sterling Ridge | AC | 3 | 208/230 | 16.1 | 77 | ATL |   | A |
| 2026-07-24 | CE | 30-3186 | Oak Hollow | AC | 5 | 208/230 | 28.2 | 148 | ATL |   | C |
| 2026-07-27 | CE | 42-5403 | Oak Hollow | HP | 3.5 | 208/230 | 16.4 | 99 | ATL |   | B |
| 2026-07-27 | CE | 29-9462 | Grants Mill Trace | HP | 3 | 208/230 | 16.8 | 76 | ATL | changeout | A |
| 2026-07-27 | CE | 40-2941 | Dunnavant Cove | HP | 4 | 208/230 | 21.1 | 116 | ATL | changeout | B |
| 2026-07-29 | JD | 16-8748 | Oak Hollow | AC | 3.5 | 208/230 | 18.3 | 92 | ATL |   | B |
| 2026-08-03 | CE | 15-9300 | Bear Creek Rd | HP | 4 | 208/230 | 21.8 | 33 | INV | inverter drive, LRA is max starting amps on plate | not used |
| 2026-08-03 | CE | 24-4452 | Oak Hollow | HP | 5 | 208/230 | 28.7 | 141 | ATL |   | C |
| 2026-08-05 | JD | 44-5289 | Grants Mill Trace | AC | 3.5 | 208/230 | 17.8 | 100 | ATL |   | B |
| 2026-08-05 | JD | 28-2846 | Grants Mill Trace | HP | 3.5 | 208/230 | 18 | 98 | ATL |   | B |
| 2026-08-05 | JD | 42-7456 | Oak Hollow | HP | 2.5 | 208/230 | 12.9 | 64 | ATL | changeout | A |
| 2026-08-06 | JD | 42-8385 | Overton Pl | HP | 5 | 208/230 | 26.4 | 62 | SS | soft starter, LRA is reduced value on starter label | not used |
| 2026-08-10 | CE | 37-6635 | Overton Pl | AC | 4 | 208/230 | 20.7 | 115 | ATL |   | B |
| 2026-08-10 | CE | 32-1028 | Grants Mill Trace | AC | 2.5 | 208/230 | 11.9 | 65 | ATL |   | A |
| 2026-08-13 | CE | 18-4207 | Oak Hollow | HP | 2.5 | 208/230 | 11.5 | 73 | ATL |   | A |
| 2026-08-19 | CE | 34-2064 | Overton Pl | HP | 2 | 208/230 | 12 | 49 | ATL |   | A |
| 2026-08-25 | CE | 34-8013 | Grants Mill Trace | HP | 5 | 208/230 | 26.6 | 133 | ATL |   | C |
| 2026-08-26 | JD | 17-1845 | Grants Mill Trace | HP | 3.5 | 208/230 | 17.5 | 108 | ATL |   | B |

**Sheet: Cable**

| Cable impedance |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: Coosa bulletin 614-C, Table 2, ohms per 1000 ft per conductor. Reactance is the same for phase and neutral (bulletin note 1). |   |   |   |   |   |   |   |   |   |
| Resistance at temperature T = R at 25 C x (228.1 + T) / (228.1 + 25), bulletin note 3. |   |   |   |   |   |   |   |   |   |
| Aluminum temperature constant |   |   | 228.1 |   |   |   |   |   |   |
| Temperature of bulletin resistances, deg C |   |   | 25 |   |   |   |   |   |   |
| Multiplier for voltage drop and flicker |   |   | 1.1976 |   |   |   |   |   |   |
| Multiplier for fault current |   |   | 1 |   |   |   |   |   |   |
| Triplex | Phase | Neutral | Phase R at 25 C | Neutral R at 25 C | Reactance X | Ampacity in duct, A | Phase R, drop and flicker | Phase R, fault | Neutral R, fault |
| 1/0-1/0-2 | 1/0 | 2 | 0.168 | 0.267 | 0.0311 | 165 | 0.2012 | 0.168 | 0.267 |
| 4/0-4/0-2/0 | 4/0 | 2/0 | 0.0836 | 0.133 | 0.0288 | 245 | 0.1001 | 0.0836 | 0.133 |
| 350-350-4/0 | 350 | 4/0 | 0.0506 | 0.0836 | 0.0281 | 325 | 0.0606 | 0.0506 | 0.0836 |

**Sheet: Max length**

| Maximum trench length: voltage drop and flicker |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Steady drop: transformer % = loading x (%R x pf + %X x rf) at 125% of nameplate. Cable volts per ft = 2 x load amps x (R x pf + X x rf) / 1000. Neutral carries no current. (EG-07 4.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flicker: transformer % = LRA / (rated amps) x (%R x 0.6 + %X x 0.8). Cable volts per ft = 2 x LRA x (R x 0.6 + X x 0.8) / 1000. (EG-07 4.4) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trench = (volts left for cable) / (volts per ft) - 15 ft of tails. The shorter of the two sets the length, rounded down to 5 ft, not over 400 ft. The last columns put the published length back in and check it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   |   |   |   |   |   |   |   | Impedance |   |   |   | Steady voltage drop |   |   |
| Class | Compressor | kVA | Cable | Design demand, kW | Load, A | Ampacity in duct, A | Ampacity | Highest LRA, A | Xfmr avg %R | Xfmr avg %X | Cable R, 75 C, ohm/1000 ft | Cable X, ohm/1000 ft | Xfmr drop, % | Left for cable, V | Cable, V per ft |
| A | 3 ton and smaller | 25 | 1/0-1/0-2 | 19 | 83.3333 | 165 | OK | 82 | 1.0791 | 1.7258 | 0.2012 | 0.0311 | 1.955 | 5.388 | 0.0335 |
| A | 3 ton and smaller | 25 | 4/0-4/0-2/0 | 19 | 83.3333 | 245 | OK | 82 | 1.0791 | 1.7258 | 0.1001 | 0.0288 | 1.955 | 5.388 | 0.0174 |
| A | 3 ton and smaller | 25 | 350-350-4/0 | 19 | 83.3333 | 325 | OK | 82 | 1.0791 | 1.7258 | 0.0606 | 0.0281 | 1.955 | 5.388 | 0.0111 |
| A | 3 ton and smaller | 37.5 | 1/0-1/0-2 | 19 | 83.3333 | 165 | OK | 82 | 0.977 | 1.6339 | 0.2012 | 0.0311 | 1.7979 | 5.765 | 0.0335 |
| A | 3 ton and smaller | 37.5 | 4/0-4/0-2/0 | 19 | 83.3333 | 245 | OK | 82 | 0.977 | 1.6339 | 0.1001 | 0.0288 | 1.7979 | 5.765 | 0.0174 |
| A | 3 ton and smaller | 37.5 | 350-350-4/0 | 19 | 83.3333 | 325 | OK | 82 | 0.977 | 1.6339 | 0.0606 | 0.0281 | 1.7979 | 5.765 | 0.0111 |
| A | 3 ton and smaller | 50 | 1/0-1/0-2 | 19 | 83.3333 | 165 | OK | 82 | 0.9463 | 1.6898 | 0.2012 | 0.0311 | 1.7832 | 5.8003 | 0.0335 |
| A | 3 ton and smaller | 50 | 4/0-4/0-2/0 | 19 | 83.3333 | 245 | OK | 82 | 0.9463 | 1.6898 | 0.1001 | 0.0288 | 1.7832 | 5.8003 | 0.0174 |
| A | 3 ton and smaller | 50 | 350-350-4/0 | 19 | 83.3333 | 325 | OK | 82 | 0.9463 | 1.6898 | 0.0606 | 0.0281 | 1.7832 | 5.8003 | 0.0111 |
| A | 3 ton and smaller | 75 | 1/0-1/0-2 | 19 | 83.3333 | 165 | OK | 82 | 0.8924 | 1.8208 | 0.2012 | 0.0311 | 1.7705 | 5.8309 | 0.0335 |
| A | 3 ton and smaller | 75 | 4/0-4/0-2/0 | 19 | 83.3333 | 245 | OK | 82 | 0.8924 | 1.8208 | 0.1001 | 0.0288 | 1.7705 | 5.8309 | 0.0174 |
| A | 3 ton and smaller | 75 | 350-350-4/0 | 19 | 83.3333 | 325 | OK | 82 | 0.8924 | 1.8208 | 0.0606 | 0.0281 | 1.7705 | 5.8309 | 0.0111 |
| A | 3 ton and smaller | 100 | 1/0-1/0-2 | 19 | 83.3333 | 165 | OK | 82 | 0.844 | 1.8883 | 0.2012 | 0.0311 | 1.7393 | 5.9057 | 0.0335 |
| A | 3 ton and smaller | 100 | 4/0-4/0-2/0 | 19 | 83.3333 | 245 | OK | 82 | 0.844 | 1.8883 | 0.1001 | 0.0288 | 1.7393 | 5.9057 | 0.0174 |
| A | 3 ton and smaller | 100 | 350-350-4/0 | 19 | 83.3333 | 325 | OK | 82 | 0.844 | 1.8883 | 0.0606 | 0.0281 | 1.7393 | 5.9057 | 0.0111 |
| B | 3-1/2 and 4 ton | 25 | 1/0-1/0-2 | 22.5 | 98.6842 | 165 | OK | 121 | 1.0791 | 1.7258 | 0.2012 | 0.0311 | 1.955 | 5.388 | 0.0396 |
| B | 3-1/2 and 4 ton | 25 | 4/0-4/0-2/0 | 22.5 | 98.6842 | 245 | OK | 121 | 1.0791 | 1.7258 | 0.1001 | 0.0288 | 1.955 | 5.388 | 0.0205 |
| B | 3-1/2 and 4 ton | 25 | 350-350-4/0 | 22.5 | 98.6842 | 325 | OK | 121 | 1.0791 | 1.7258 | 0.0606 | 0.0281 | 1.955 | 5.388 | 0.0131 |
| B | 3-1/2 and 4 ton | 37.5 | 1/0-1/0-2 | 22.5 | 98.6842 | 165 | OK | 121 | 0.977 | 1.6339 | 0.2012 | 0.0311 | 1.7979 | 5.765 | 0.0396 |
| B | 3-1/2 and 4 ton | 37.5 | 4/0-4/0-2/0 | 22.5 | 98.6842 | 245 | OK | 121 | 0.977 | 1.6339 | 0.1001 | 0.0288 | 1.7979 | 5.765 | 0.0205 |
| B | 3-1/2 and 4 ton | 37.5 | 350-350-4/0 | 22.5 | 98.6842 | 325 | OK | 121 | 0.977 | 1.6339 | 0.0606 | 0.0281 | 1.7979 | 5.765 | 0.0131 |
| B | 3-1/2 and 4 ton | 50 | 1/0-1/0-2 | 22.5 | 98.6842 | 165 | OK | 121 | 0.9463 | 1.6898 | 0.2012 | 0.0311 | 1.7832 | 5.8003 | 0.0396 |
| B | 3-1/2 and 4 ton | 50 | 4/0-4/0-2/0 | 22.5 | 98.6842 | 245 | OK | 121 | 0.9463 | 1.6898 | 0.1001 | 0.0288 | 1.7832 | 5.8003 | 0.0205 |
| B | 3-1/2 and 4 ton | 50 | 350-350-4/0 | 22.5 | 98.6842 | 325 | OK | 121 | 0.9463 | 1.6898 | 0.0606 | 0.0281 | 1.7832 | 5.8003 | 0.0131 |
| B | 3-1/2 and 4 ton | 75 | 1/0-1/0-2 | 22.5 | 98.6842 | 165 | OK | 121 | 0.8924 | 1.8208 | 0.2012 | 0.0311 | 1.7705 | 5.8309 | 0.0396 |
| B | 3-1/2 and 4 ton | 75 | 4/0-4/0-2/0 | 22.5 | 98.6842 | 245 | OK | 121 | 0.8924 | 1.8208 | 0.1001 | 0.0288 | 1.7705 | 5.8309 | 0.0205 |
| B | 3-1/2 and 4 ton | 75 | 350-350-4/0 | 22.5 | 98.6842 | 325 | OK | 121 | 0.8924 | 1.8208 | 0.0606 | 0.0281 | 1.7705 | 5.8309 | 0.0131 |
| B | 3-1/2 and 4 ton | 100 | 1/0-1/0-2 | 22.5 | 98.6842 | 165 | OK | 121 | 0.844 | 1.8883 | 0.2012 | 0.0311 | 1.7393 | 5.9057 | 0.0396 |
| B | 3-1/2 and 4 ton | 100 | 4/0-4/0-2/0 | 22.5 | 98.6842 | 245 | OK | 121 | 0.844 | 1.8883 | 0.1001 | 0.0288 | 1.7393 | 5.9057 | 0.0205 |
| B | 3-1/2 and 4 ton | 100 | 350-350-4/0 | 22.5 | 98.6842 | 325 | OK | 121 | 0.844 | 1.8883 | 0.0606 | 0.0281 | 1.7393 | 5.9057 | 0.0131 |
| C | 5 ton | 25 | 1/0-1/0-2 | 26 | 114.035 | 165 | OK | 151 | 1.0791 | 1.7258 | 0.2012 | 0.0311 | 1.955 | 5.388 | 0.0458 |
| C | 5 ton | 25 | 4/0-4/0-2/0 | 26 | 114.035 | 245 | OK | 151 | 1.0791 | 1.7258 | 0.1001 | 0.0288 | 1.955 | 5.388 | 0.0237 |
| C | 5 ton | 25 | 350-350-4/0 | 26 | 114.035 | 325 | OK | 151 | 1.0791 | 1.7258 | 0.0606 | 0.0281 | 1.955 | 5.388 | 0.0151 |
| C | 5 ton | 37.5 | 1/0-1/0-2 | 26 | 114.035 | 165 | OK | 151 | 0.977 | 1.6339 | 0.2012 | 0.0311 | 1.7979 | 5.765 | 0.0458 |
| C | 5 ton | 37.5 | 4/0-4/0-2/0 | 26 | 114.035 | 245 | OK | 151 | 0.977 | 1.6339 | 0.1001 | 0.0288 | 1.7979 | 5.765 | 0.0237 |
| C | 5 ton | 37.5 | 350-350-4/0 | 26 | 114.035 | 325 | OK | 151 | 0.977 | 1.6339 | 0.0606 | 0.0281 | 1.7979 | 5.765 | 0.0151 |
| C | 5 ton | 50 | 1/0-1/0-2 | 26 | 114.035 | 165 | OK | 151 | 0.9463 | 1.6898 | 0.2012 | 0.0311 | 1.7832 | 5.8003 | 0.0458 |
| C | 5 ton | 50 | 4/0-4/0-2/0 | 26 | 114.035 | 245 | OK | 151 | 0.9463 | 1.6898 | 0.1001 | 0.0288 | 1.7832 | 5.8003 | 0.0237 |
| C | 5 ton | 50 | 350-350-4/0 | 26 | 114.035 | 325 | OK | 151 | 0.9463 | 1.6898 | 0.0606 | 0.0281 | 1.7832 | 5.8003 | 0.0151 |
| C | 5 ton | 75 | 1/0-1/0-2 | 26 | 114.035 | 165 | OK | 151 | 0.8924 | 1.8208 | 0.2012 | 0.0311 | 1.7705 | 5.8309 | 0.0458 |
| C | 5 ton | 75 | 4/0-4/0-2/0 | 26 | 114.035 | 245 | OK | 151 | 0.8924 | 1.8208 | 0.1001 | 0.0288 | 1.7705 | 5.8309 | 0.0237 |
| C | 5 ton | 75 | 350-350-4/0 | 26 | 114.035 | 325 | OK | 151 | 0.8924 | 1.8208 | 0.0606 | 0.0281 | 1.7705 | 5.8309 | 0.0151 |
| C | 5 ton | 100 | 1/0-1/0-2 | 26 | 114.035 | 165 | OK | 151 | 0.844 | 1.8883 | 0.2012 | 0.0311 | 1.7393 | 5.9057 | 0.0458 |
| C | 5 ton | 100 | 4/0-4/0-2/0 | 26 | 114.035 | 245 | OK | 151 | 0.844 | 1.8883 | 0.1001 | 0.0288 | 1.7393 | 5.9057 | 0.0237 |
| C | 5 ton | 100 | 350-350-4/0 | 26 | 114.035 | 325 | OK | 151 | 0.844 | 1.8883 | 0.0606 | 0.0281 | 1.7393 | 5.9057 | 0.0151 |

… (more columns in the original file)

**Sheet: Min length**

| Minimum trench length: fault current at the meter base |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Infinite bus, bolted fault, conductors at 25 C, lowest-impedance new pad of each size (EG-07 4.1, 4.5). Transformer ohms = % / 100 x V^2 / (kVA x 1000), on 240 V for line-to-line and 120 V with 1.5 x %R and 1.2 x %X for line-to-neutral. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The loop has to reach at least V / 10,000 ohms. Cable length d solves (Rt + r d)^2 + (Xt + x d)^2 = (V / 10,000)^2, which is a quadratic in d:  a = r^2 + x^2,  b = 2(Rt r + Xt x),  c = Rt^2 + Xt^2 - (V / 10,000)^2,  d = (-b + SQRT(b^2 - 4ac)) / 2a. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If c is zero or more, the transformer alone holds the fault to 10,000 A and d = 0. Trench = longer d - 15 ft of tails, rounded up to 5 ft. "none" = the tails are already enough. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case and impedance (cable in ohm/1000 ft) |   |   |   |   |   |   |   |   | Line-to-line, 240 V, two phase conductors |   |   |   |   |   |   |
| kVA | Cable | Lowest-Z unit | %IZ | %R | %X | Phase R, 25 C | Neutral R, 25 C | Cable X | Rt, ohm | Xt, ohm | r, ohm/ft | x, ohm/ft | a | b | c |
| 25 | 1/0-1/0-2 | PG-2392657 | 1.87 | 1.016 | 1.5699 | 0.168 | 0.267 | 0.0311 | 0.0234 | 0.0362 | 0.0003 | 0.0001 | 0 | 0 | 0.0013 |
| 25 | 4/0-4/0-2/0 | PG-2392657 | 1.87 | 1.016 | 1.5699 | 0.0836 | 0.133 | 0.0288 | 0.0234 | 0.0362 | 0.0002 | 0.0001 | 0 | 0 | 0.0013 |
| 25 | 350-350-4/0 | PG-2392657 | 1.87 | 1.016 | 1.5699 | 0.0506 | 0.0836 | 0.0281 | 0.0234 | 0.0362 | 0.0001 | 0.0001 | 0 | 0 | 0.0013 |
| 37.5 | 1/0-1/0-2 | H5037655 | 1.77 | 0.936 | 1.5023 | 0.168 | 0.267 | 0.0311 | 0.0144 | 0.0231 | 0.0003 | 0.0001 | 0 | 0 | 0.0002 |
| 37.5 | 4/0-4/0-2/0 | H5037655 | 1.77 | 0.936 | 1.5023 | 0.0836 | 0.133 | 0.0288 | 0.0144 | 0.0231 | 0.0002 | 0.0001 | 0 | 0 | 0.0002 |
| 37.5 | 350-350-4/0 | H5037655 | 1.77 | 0.936 | 1.5023 | 0.0506 | 0.0836 | 0.0281 | 0.0144 | 0.0231 | 0.0001 | 0.0001 | 0 | 0 | 0.0002 |
| 50 | 1/0-1/0-2 | H7109648 | 1.77 | 0.91 | 1.5182 | 0.168 | 0.267 | 0.0311 | 0.0105 | 0.0175 | 0.0003 | 0.0001 | 0 | 0 | -0.0002 |
| 50 | 4/0-4/0-2/0 | H7109648 | 1.77 | 0.91 | 1.5182 | 0.0836 | 0.133 | 0.0288 | 0.0105 | 0.0175 | 0.0002 | 0.0001 | 0 | 0 | -0.0002 |
| 50 | 350-350-4/0 | H7109648 | 1.77 | 0.91 | 1.5182 | 0.0506 | 0.0836 | 0.0281 | 0.0105 | 0.0175 | 0.0001 | 0.0001 | 0 | 0 | -0.0002 |
| 75 | 1/0-1/0-2 | PG-2665132 | 1.85 | 0.9253 | 1.602 | 0.168 | 0.267 | 0.0311 | 0.0071 | 0.0123 | 0.0003 | 0.0001 | 0 | 0 | -0.0004 |
| 75 | 4/0-4/0-2/0 | PG-2665132 | 1.85 | 0.9253 | 1.602 | 0.0836 | 0.133 | 0.0288 | 0.0071 | 0.0123 | 0.0002 | 0.0001 | 0 | 0 | -0.0004 |
| 75 | 350-350-4/0 | PG-2665132 | 1.85 | 0.9253 | 1.602 | 0.0506 | 0.0836 | 0.0281 | 0.0071 | 0.0123 | 0.0001 | 0.0001 | 0 | 0 | -0.0004 |
| 100 | 1/0-1/0-2 | 26E648936 | 1.88 | 0.82 | 1.6917 | 0.168 | 0.267 | 0.0311 | 0.0047 | 0.0097 | 0.0003 | 0.0001 | 0 | 0 | -0.0005 |
| 100 | 4/0-4/0-2/0 | 26E648936 | 1.88 | 0.82 | 1.6917 | 0.0836 | 0.133 | 0.0288 | 0.0047 | 0.0097 | 0.0002 | 0.0001 | 0 | 0 | -0.0005 |
| 100 | 350-350-4/0 | 26E648936 | 1.88 | 0.82 | 1.6917 | 0.0506 | 0.0836 | 0.0281 | 0.0047 | 0.0097 | 0.0001 | 0.0001 | 0 | 0 | -0.0005 |
| Side check, not part of UG-14: lowest-impedance reconditioned pad of each size. The 50 kVA needs more length than Table 2 shows; 25 and 37.5 kVA come out the same. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case and impedance (cable in ohm/1000 ft) |   |   |   |   |   |   |   |   | Line-to-line, 240 V, two phase conductors |   |   |   |   |   |   |
| kVA | Cable | Lowest-Z unit | %IZ | %R | %X | Phase R, 25 C | Neutral R, 25 C | Cable X | Rt, ohm | Xt, ohm | r, ohm/ft | x, ohm/ft | a | b | c |
| 25 | 1/0-1/0-2 | R62294 | 1.62 | 1.38 | 0.8485 | 0.168 | 0.267 | 0.0311 | 0.0318 | 0.0196 | 0.0003 | 0.0001 | 0 | 0 | 0.0008 |
| 25 | 4/0-4/0-2/0 | R62294 | 1.62 | 1.38 | 0.8485 | 0.0836 | 0.133 | 0.0288 | 0.0318 | 0.0196 | 0.0002 | 0.0001 | 0 | 0 | 0.0008 |
| 25 | 350-350-4/0 | R62294 | 1.62 | 1.38 | 0.8485 | 0.0506 | 0.0836 | 0.0281 | 0.0318 | 0.0196 | 0.0001 | 0.0001 | 0 | 0 | 0.0008 |
| 37.5 | 1/0-1/0-2 | R29215 | 1.58 | 1.2533 | 0.9621 | 0.168 | 0.267 | 0.0311 | 0.0193 | 0.0148 | 0.0003 | 0.0001 | 0 | 0 | 0 |
| 37.5 | 4/0-4/0-2/0 | R29215 | 1.58 | 1.2533 | 0.9621 | 0.0836 | 0.133 | 0.0288 | 0.0193 | 0.0148 | 0.0002 | 0.0001 | 0 | 0 | 0 |
| 37.5 | 350-350-4/0 | R29215 | 1.58 | 1.2533 | 0.9621 | 0.0506 | 0.0836 | 0.0281 | 0.0193 | 0.0148 | 0.0001 | 0.0001 | 0 | 0 | 0 |
| 50 | 1/0-1/0-2 | R33097 | 1.51 | 1.196 | 0.9218 | 0.168 | 0.267 | 0.0311 | 0.0138 | 0.0106 | 0.0003 | 0.0001 | 0 | 0 | -0.0003 |
| 50 | 4/0-4/0-2/0 | R33097 | 1.51 | 1.196 | 0.9218 | 0.0836 | 0.133 | 0.0288 | 0.0138 | 0.0106 | 0.0002 | 0.0001 | 0 | 0 | -0.0003 |
| 50 | 350-350-4/0 | R33097 | 1.51 | 1.196 | 0.9218 | 0.0506 | 0.0836 | 0.0281 | 0.0138 | 0.0106 | 0.0001 | 0.0001 | 0 | 0 | -0.0003 |

… (more columns in the original file)

**Sheet: Fault at length**

| Available fault current at a given trench length |   |   |   |
|---|---|---|---|
| Type the trench length in the yellow cell. Same basis as Table 2: lowest-impedance new pad of each size, infinite bus, 15 ft of tails added. Not valid for reconditioned or older pads. |   |   |   |
| Trench length, ft | 12 | 12 ft is the house in Floyd's December 10 e-mail. |   |
| Higher of the two, A |   |   |   |
| Transformer kVA | 1/0-1/0-2 | 4/0-4/0-2/0 | 350-350-4/0 |
| 25 | 4990.39 | 6256.68 | 6851.16 |
| 37.5 | 7038.68 | 8523.76 | 9717.42 |
| 50 | 8764.5 | 10073.6 | 11834 |
| 75 | 11223.6 | 13270.1 | 14696.6 |
| 100 | 13399.4 | 16443.9 | 17769.7 |
| Line-to-line, 240 V, A |   |   |   |
| Transformer kVA | 1/0-1/0-2 | 4/0-4/0-2/0 | 350-350-4/0 |
| 25 | 4811.91 | 5113.38 | 5232.54 |
| 37.5 | 7038.68 | 7731.8 | 8011.1 |
| 50 | 8764.5 | 9900.67 | 10367.4 |
| 75 | 11223.6 | 13270.1 | 14146.8 |
| 100 | 13399.4 | 16443.9 | 17769.7 |
| Line-to-neutral, 120 V, A |   |   |   |
| Transformer kVA | 1/0-1/0-2 | 4/0-4/0-2/0 | 350-350-4/0 |
| 25 | 4990.39 | 6256.68 | 6851.16 |
| 37.5 | 6258.44 | 8523.76 | 9717.42 |
| 50 | 7001.94 | 10073.6 | 11834 |
| 75 | 7803.29 | 12000.3 | 14696.6 |
| 100 | 8404.3 | 13577.5 | 17174.1 |
| Red = over 10,000 A. |   |   |   |

## UG-14\_Rev3\_Service\_Lateral\_Lengths.docx

[Open the file](output/UG-14_Rev3_Service_Lateral_Lengths.docx) · Word document, 65 KB

[TABLE]

(picture: Elevation of a service lateral from padmount transformer to meter base, showing how trench length is measured)

**Table 1. Maximum trench length, feet**

[TABLE]

VD = voltage drop sets the length. FL = flicker sets the length. No letters = 400 ft limit (Note 5).

**Table 2. Minimum trench length for fault current, feet**

| **Transformer kVA** | **1/0-1/0-2** | **4/0-4/0-2/0** | **350-350-4/0** |
|---------------------|---------------|-----------------|-----------------|
| 25                  | none          | none            | none            |
| 37.5                | none          | 5               | 10              |
| 50                  | none          | 15              | 30              |
| 75                  | 25            | 50              | 80              |
| 100                 | 35            | 75              | 110             |

**NOTES**

1\. Lengths are along the trench, pad to meter base. Cable for the transformer and riser tails is already allowed for.

2\. Go by the largest single compressor at the house. Two or more units are not assumed to start together.

3\. Tables are for one service run directly from the transformer. For a pedestal see UG-15. For 320 A see UG-16.

4\. Table 1 is based on 4.2% voltage drop at the peak house load, with a Level 2 vehicle charger counted at every house, and on 4% flicker on compressor starting.

5\. No service over 400 ft without approval from Engineering.

6\. Units larger than 5 ton: call Engineering before staking.

7\. Trench, bedding, duct and backfill per UG-03. Cable item nos.: 360-0110 (1/0), 360-0140 (4/0), 360-0350 (350).

8\. At Table 2 lengths and longer, fault current at the meter base is 10,000 A or less, which suits a 10 kAIC main breaker. If the run is too short, use a smaller cable if Table 1 allows it, or call Engineering before staking.

9\. Table 2 is for new pads. For a short run from a reconditioned pad or an older pad already in service, call Engineering.

| **Rev.** | **Date** | **Description**                                             | **Approved** |
|----------|----------|-------------------------------------------------------------|--------------|
| 0        | 03/1994  | Issued                                                      | R.L.T.       |
| 1        | 08/2001  | Added 350 cable                                             | R.L.T.       |
| 2        | 06/2009  | Revised for 50 kVA pads and new heat pump sizes             | G.A.         |
| 3        | 12/2026  | Revised to new EG-07. Added 75 and 100 kVA pads and Table 2 |              |
