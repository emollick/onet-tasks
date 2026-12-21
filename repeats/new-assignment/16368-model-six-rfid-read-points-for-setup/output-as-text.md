# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 36th\_St\_RF\_model.xlsx

[Open the file](output/36th_St_RF_model.xlsx) · Excel workbook, 175 KB

**Sheet: Summary**

| 36th Street read points: RF model summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are yours to change. Everything else in the workbook follows. Text in a yellow cell turns red when it differs from the survey or from the lowest-cost pick. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Read points and picks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read point | Location | Power at reader | Load speed, ft/min | Time, s (stationary loads) | Tags per load | Antenna pick | Cable pick | Result | Failed checks | Mode | Session | Starting Q | Power at antenna, dBm (required) | Antennas and cable | Lowest-cost combination that passes |
|   |   | change | change | change | change | change | change |   |   |   |   |   |   |   |   |
| RP-1 | Dock Door 1 | PoE+ (802.3at) | 264 | n/a | 98 | PA-9 | LMR-240 | PASS | None | 2 | S1 | 7 | 25.4754 | 752.75 | PA-9 / LMR-240 |
| RP-2 | Dock Door 2 | PoE+ (802.3at) | 264 | n/a | 98 | PC-6 | LMR-400 | PASS | None | 3 | S1 | 7 | 28.0013 | 664.75 | PC-6 / LMR-400 |
| RP-3 | Dock Door 3 | PoE (802.3af) | 264 | n/a | 98 | PA-9 | LMR-400 | PASS | None | 2 | S1 | 7 | 25.4754 | 1124.2 | PA-9 / LMR-400 |
| RP-4 | Wash Line Exit | PoE (802.3af) | 60 | n/a | 12 | PN-12 | LMR-240 | PASS | None | 4 | S1 | 4 | 23.955 | 636.75 | PN-12 / LMR-240 |
| RP-5 | Stretch Wrapper | PoE+ (802.3at) | n/a | 28 | 49 | PA-9 | LMR-240 | PASS | None | 4 | S2 | 6 | 27.8793 | 347.05 | PA-9 / LMR-240 |
| RP-6 | Rack Repair Cage Door | PoE (802.3af) | 176 | n/a | 6 | PC-6 | LMR-240 | PASS | None | 4 | S1 | 3 | 27.7244 | 239.3 | PC-6 / LMR-240 |
| All six |   |   |   |   |   |   |   | 6 of 6 pass |   |   |   |   |   | 3764.8 |   |
| 2. How close each pick runs to its limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Amber passes but is within 1 dB of the limit (read time: within 10%). The forward link is not flagged: ENG-014 s.5 sets the lowest power that meets it, so the weakest tag lands just over 6 dB by design. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read point | Location | Read time: time in zone over inventory time | Forward link margin, weakest tag, dB | Return link margin, weakest tag, dB | Positions read | Positions surveyed | Stray tag margin, closest case, dB | Closest stray tag |   | FCC: under conducted limit, dB | FCC: under EIRP limit, dB | Reader supply: under port max, dB | Fastest load in this mode, ft/min | Most tags in this mode |   |
| Limit |   | &gt;= 1.50 | &gt;= 6.00 | &gt;= 6.00 | all |   | &gt;= 3.00 |   |   | &gt;= 0.50 | &gt;= 0.50 | &gt;= 0.00 | information | information |   |
| RP-1 | Dock Door 1 | 1.5943 | 6.2106 | 9.5711 | 6 | 6 | 4.7362 | 1S2 from port 4: Staged load, Lane A |   | 4.314 | 4.314 | 2.25 | 280 | 107 |   |
| RP-2 | Dock Door 2 | 1.7038 | 6.2027 | 13.5554 | 6 | 6 | 8.7406 | 2S2 from port 1: Load in Door 3 lane, near face |   | 1.796 | 4.796 | 1.25 | 299 | 114 |   |
| RP-3 | Dock Door 3 | 1.5943 | 6.2166 | 7.8331 | 6 | 6 | 4.6422 | 3S2 from port 2: Staged load, Lane C |   | 4.294 | 4.294 | 1 | 280 | 107 |   |
| RP-4 | Wash Line Exit | 6.6128 | 6.111 | 29.472 | 4 | 4 | 9.0184 | 4S1 from port 1: Soiled infeed lane, nearest stack |   | 5.934 | 2.934 | 4.25 | 264 | 74 |   |
| RP-5 | Stretch Wrapper | 31.4493 | 6.2307 | 18.1114 | 4 | 4 | 3.602 | 5S2 from port 2: Lane B staging, first load |   | 1.89 | 1.89 | 1.75 | n/a | 1151 |   |
| RP-6 | Rack Repair Cage Door | 10.3235 | 6.2116 | 25.5231 | 4 | 4 | 7.3641 | 6S2 from port 2: Racks waiting outside cage |   | 2.064 | 5.064 | 0.5 | 1211 | 77 |   |
| 3. Cable lengths and port settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read point | Location | Port | Cable length, ft | Antenna | Cable | Cable loss, dB | Port setting, dBm | Power at antenna, dBm |   |   |   |   |   |   |   |
|   |   |   | change |   |   |   |   |   |   |   |   |   |   |   |   |
| RP-1 | Dock Door 1 | 1 | 14 | PA-9 | LMR-240 | 1.564 | 27.25 | 25.686 |   |   |   |   |   |   |   |
| RP-1 | Dock Door 1 | 2 | 11 | PA-9 | LMR-240 | 1.336 | 27 | 25.664 |   |   |   |   |   |   |   |
| RP-1 | Dock Door 1 | 3 | 42 | PA-9 | LMR-240 | 3.692 | 29.25 | 25.558 |   |   |   |   |   |   |   |
| RP-1 | Dock Door 1 | 4 | 38 | PA-9 | LMR-240 | 3.388 | 29 | 25.612 |   |   |   |   |   |   |   |
| RP-2 | Dock Door 2 | 1 | 14 | PC-6 | LMR-400 | 1.046 | 29.25 | 28.204 |   |   |   |   |   |   |   |
| RP-2 | Dock Door 2 | 2 | 11 | PC-6 | LMR-400 | 0.929 | 29 | 28.071 |   |   |   |   |   |   |   |
| RP-2 | Dock Door 2 | 3 | 42 | PC-6 | LMR-400 | 2.138 | 30.25 | 28.112 |   |   |   |   |   |   |   |
| RP-2 | Dock Door 2 | 4 | 38 | PC-6 | LMR-400 | 1.982 | 30 | 28.018 |   |   |   |   |   |   |   |
| RP-3 | Dock Door 3 | 1 | 50 | PA-9 | LMR-400 | 2.45 | 28 | 25.55 |   |   |   |   |   |   |   |
| RP-3 | Dock Door 3 | 2 | 46 | PA-9 | LMR-400 | 2.294 | 28 | 25.706 |   |   |   |   |   |   |   |
| RP-3 | Dock Door 3 | 3 | 72 | PA-9 | LMR-400 | 3.308 | 29 | 25.692 |   |   |   |   |   |   |   |
| RP-3 | Dock Door 3 | 4 | 68 | PA-9 | LMR-400 | 3.152 | 28.75 | 25.598 |   |   |   |   |   |   |   |
| RP-4 | Wash Line Exit | 1 | 9 | PN-12 | LMR-240 | 1.184 | 25.25 | 24.066 |   |   |   |   |   |   |   |
| RP-4 | Wash Line Exit | 2 | 16 | PN-12 | LMR-240 | 1.716 | 25.75 | 24.034 |   |   |   |   |   |   |   |
| RP-5 | Stretch Wrapper | 1 | 12 | PA-9 | LMR-240 | 1.412 | 29.5 | 28.088 |   |   |   |   |   |   |   |
| RP-5 | Stretch Wrapper | 2 | 15 | PA-9 | LMR-240 | 1.64 | 29.75 | 28.11 |   |   |   |   |   |   |   |
| RP-6 | Rack Repair Cage Door | 1 | 8 | PC-6 | LMR-240 | 1.108 | 29 | 27.892 |   |   |   |   |   |   |   |
| RP-6 | Rack Repair Cage Door | 2 | 14 | PC-6 | LMR-240 | 1.564 | 29.5 | 27.936 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Combinations**

| All six antenna and cable combinations at each read point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each is set up by ENG-014 s.5 at its own lowest power, then checked. A combination that fails on read time stops there (dashes). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link shortfalls show up as FCC, supply or stray tag failures, because power is raised until every tag position reads. Amber passes but is within 1 dB of the limit (read time: within 10%). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read point | Location | Antenna | Cable | Antennas, cost | Cable, cost | Total cost | Result | Failed checks | ENG-014 s.6 choice | Mode | Time in zone over inventory time | Required at antenna, dBm | Highest port setting, dBm | Weakest link margin, best antenna, dB | Stray tag margin, dB |
|   |   |   |   |   |   |   |   |   |   |   | &gt;= 1.50 |   |   | &gt;= 6.00 | &gt;= 3.00 |
| RP-1 | Dock Door 1 | PA-9 | LMR-240 | 556 | 196.75 | 752.75 | PASS | None | CHOSEN: lowest cost pass | 2 | 1.5943 | 25.4754 | 29.25 | 6.2106 | 4.7362 |
| RP-1 | Dock Door 1 | PA-9 | LMR-400 | 556 | 312.75 | 868.75 | PASS | None | Passed over: \$116.00 more | 2 | 1.5943 | 25.4754 | 27.75 | 6.2286 | 4.7219 |
| RP-1 | Dock Door 1 | PN-12 | LMR-240 | 1140 | 196.75 | 1336.75 | FAIL | Read time: best ratio 1.16 (Mode 1), needs 1.50 | Passed over: fails | None | 1.1599 | - | - | - | - |
| RP-1 | Dock Door 1 | PN-12 | LMR-400 | 1140 | 312.75 | 1452.75 | FAIL | Read time: best ratio 1.16 (Mode 1), needs 1.50 | Passed over: fails | None | 1.1599 | - | - | - | - |
| RP-1 | Dock Door 1 | PC-6 | LMR-240 | 352 | 196.75 | 548.75 | FAIL | Stray tags: 1.59 dB, needs 3.00; Reader supply: port needs 31.75 dBm, max 31.50 | Passed over: fails | 3 | 1.7038 | 28.0013 | 31.75 | 6.1847 | 1.5947 |
| RP-1 | Dock Door 1 | PC-6 | LMR-400 | 352 | 312.75 | 664.75 | FAIL | Stray tags: 1.58 dB, needs 3.00 | Passed over: fails | 3 | 1.7038 | 28.0013 | 30.25 | 6.2027 | 1.5849 |
| RP-2 | Dock Door 2 | PA-9 | LMR-240 | 556 | 196.75 | 752.75 | PASS | None | Passed over: \$88.00 more | 2 | 1.5943 | 25.4754 | 29.25 | 6.2106 | 8.3024 |
| RP-2 | Dock Door 2 | PA-9 | LMR-400 | 556 | 312.75 | 868.75 | PASS | None | Passed over: \$204.00 more | 2 | 1.5943 | 25.4754 | 27.75 | 6.2286 | 8.2844 |
| RP-2 | Dock Door 2 | PN-12 | LMR-240 | 1140 | 196.75 | 1336.75 | FAIL | Read time: best ratio 1.16 (Mode 1), needs 1.50 | Passed over: fails | None | 1.1599 | - | - | - | - |
| RP-2 | Dock Door 2 | PN-12 | LMR-400 | 1140 | 312.75 | 1452.75 | FAIL | Read time: best ratio 1.16 (Mode 1), needs 1.50 | Passed over: fails | None | 1.1599 | - | - | - | - |
| RP-2 | Dock Door 2 | PC-6 | LMR-240 | 352 | 196.75 | 548.75 | FAIL | Reader supply: port needs 31.75 dBm, max 31.50 | Passed over: fails | 3 | 1.7038 | 28.0013 | 31.75 | 6.1847 | 8.7586 |
| RP-2 | Dock Door 2 | PC-6 | LMR-400 | 352 | 312.75 | 664.75 | PASS | None | CHOSEN: lowest cost pass | 3 | 1.7038 | 28.0013 | 30.25 | 6.2027 | 8.7406 |
| RP-3 | Dock Door 3 | PA-9 | LMR-240 | 556 | 347.4 | 903.4 | FAIL | Reader supply: port needs 31.50 dBm, max 30.00 | Passed over: fails | 2 | 1.5943 | 25.4754 | 31.5 | 6.2246 | 4.6339 |
| RP-3 | Dock Door 3 | PA-9 | LMR-400 | 556 | 568.2 | 1124.2 | PASS | None | CHOSEN: lowest cost pass | 2 | 1.5943 | 25.4754 | 29 | 6.2166 | 4.6422 |
| RP-3 | Dock Door 3 | PN-12 | LMR-240 | 1140 | 347.4 | 1487.4 | FAIL | Read time: best ratio 1.16 (Mode 1), needs 1.50 | Passed over: fails | None | 1.1599 | - | - | - | - |
| RP-3 | Dock Door 3 | PN-12 | LMR-400 | 1140 | 568.2 | 1708.2 | FAIL | Read time: best ratio 1.16 (Mode 1), needs 1.50 | Passed over: fails | None | 1.1599 | - | - | - | - |
| RP-3 | Dock Door 3 | PC-6 | LMR-240 | 352 | 347.4 | 699.4 | FAIL | Stray tags: 1.50 dB, needs 3.00; Reader supply: port needs 34.00 dBm, max 30.00 | Passed over: fails | 3 | 1.7038 | 28.0013 | 34 | 6.1987 | 1.4969 |
| RP-3 | Dock Door 3 | PC-6 | LMR-400 | 352 | 568.2 | 920.2 | FAIL | Stray tags: 1.50 dB, needs 3.00; Reader supply: port needs 31.50 dBm, max 30.00 | Passed over: fails | 3 | 1.7038 | 28.0013 | 31.5 | 6.1907 | 1.5007 |
| RP-4 | Wash Line Exit | PA-9 | LMR-240 | 278 | 66.75 | 344.75 | FAIL | Stray tags: 0.78 dB, needs 3.00 | Passed over: fails | 4 | 12.2548 | 25.9887 | 27.75 | 6.0773 | 0.7831 |
| RP-4 | Wash Line Exit | PA-9 | LMR-400 | 278 | 102.75 | 380.75 | FAIL | Stray tags: 0.69 dB, needs 3.00 | Passed over: fails | 4 | 12.2548 | 25.9887 | 27.25 | 6.1603 | 0.6911 |
| RP-4 | Wash Line Exit | PN-12 | LMR-240 | 570 | 66.75 | 636.75 | PASS | None | CHOSEN: lowest cost pass | 4 | 6.6128 | 23.955 | 25.75 | 6.111 | 9.0184 |
| RP-4 | Wash Line Exit | PN-12 | LMR-400 | 570 | 102.75 | 672.75 | PASS | None | Passed over: \$36.00 more | 4 | 6.6128 | 23.955 | 25.25 | 6.194 | 8.9354 |
| RP-4 | Wash Line Exit | PC-6 | LMR-240 | 176 | 66.75 | 242.75 | FAIL | Stray tags: -2.94 dB, needs 3.00; Reader supply: port needs 30.50 dBm, max 30.00 | Passed over: fails | 4 | 21.6524 | 28.7138 | 30.5 | 6.1022 | -2.9402 |
| RP-4 | Wash Line Exit | PC-6 | LMR-400 | 176 | 102.75 | 278.75 | FAIL | Stray tags: -3.03 dB, needs 3.00 | Passed over: fails | 4 | 21.6524 | 28.7138 | 30 | 6.1852 | -3.0322 |
| RP-5 | Stretch Wrapper | PA-9 | LMR-240 | 278 | 69.05 | 347.05 | PASS | None | CHOSEN: lowest cost pass | 4 | 31.4493 | 27.8793 | 29.75 | 6.2307 | 3.602 |
| RP-5 | Stretch Wrapper | PA-9 | LMR-400 | 278 | 106.65 | 384.65 | PASS | None | Passed over: \$37.60 more | 4 | 31.4493 | 27.8793 | 29 | 6.1527 | 3.68 |
| RP-5 | Stretch Wrapper | PN-12 | LMR-240 | 570 | 69.05 | 639.05 | FAIL | Stray tags: 2.73 dB, needs 3.00 | Passed over: fails | 4 | 31.4493 | 26.0207 | 27.75 | 6.0893 | 2.7343 |
| RP-5 | Stretch Wrapper | PN-12 | LMR-400 | 570 | 106.65 | 676.65 | FAIL | Stray tags: 2.68 dB, needs 3.00 | Passed over: fails | 4 | 31.4493 | 26.0207 | 27.25 | 6.1443 | 2.6793 |
| RP-5 | Stretch Wrapper | PC-6 | LMR-240 | 176 | 69.05 | 245.05 | FAIL | Stray tags: -1.11 dB, needs 3.00; FCC conducted: 30.61 dBm, max 29.50; Reader supply: port needs 32.25 dBm, max 31.50 | Passed over: fails | 4 | 31.4493 | 30.5546 | 32.25 | 6.0554 | -1.1071 |
| RP-5 | Stretch Wrapper | PC-6 | LMR-400 | 176 | 106.65 | 282.65 | FAIL | Stray tags: -1.28 dB, needs 3.00; FCC conducted: 30.78 dBm, max 29.50; Reader supply: port needs 31.75 dBm, max 31.50 | Passed over: fails | 4 | 31.4493 | 30.5546 | 31.75 | 6.2274 | -1.2791 |
| RP-6 | Rack Repair Cage Door | PA-9 | LMR-240 | 278 | 63.3 | 341.3 | PASS | None | Passed over: \$102.00 more | 4 | 5.8429 | 25.1378 | 26.75 | 6.0042 | 7.2527 |
| RP-6 | Rack Repair Cage Door | PA-9 | LMR-400 | 278 | 96.9 | 374.9 | PASS | None | Passed over: \$135.60 more | 4 | 5.8429 | 25.1378 | 26.25 | 6.0502 | 7.2067 |
| RP-6 | Rack Repair Cage Door | PN-12 | LMR-240 | 570 | 63.3 | 633.3 | FAIL | Stray tags: 2.75 dB, needs 3.00; FCC EIRP: 35.69 dBm, max 35.50 | Passed over: fails | 4 | 3.1529 | 26.5482 | 28.25 | 6.0938 | 2.7527 |
| RP-6 | Rack Repair Cage Door | PN-12 | LMR-400 | 570 | 96.9 | 666.9 | FAIL | Stray tags: 2.71 dB, needs 3.00; FCC EIRP: 35.70 dBm, max 35.50 | Passed over: fails | 4 | 3.1529 | 26.5482 | 27.75 | 6.1398 | 2.7067 |
| RP-6 | Rack Repair Cage Door | PC-6 | LMR-240 | 176 | 63.3 | 239.3 | PASS | None | CHOSEN: lowest cost pass | 4 | 10.3235 | 27.7244 | 29.5 | 6.2116 | 7.3641 |
| RP-6 | Rack Repair Cage Door | PC-6 | LMR-400 | 176 | 96.9 | 272.9 | PASS | None | Passed over: \$33.60 more | 4 | 10.3235 | 27.7244 | 29 | 6.2296 | 7.3461 |

… (more columns in the original file)

**Sheet: Settings**

| 36th Street: reader settings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Key in exactly what is shown. Power is the setting at the reader port, in dBm. |   |   |   |   |   |   |   |   |   |
| Reader | Read point | Mode | Session | Starting Q | Port | Antenna | Cable | Cable length, ft | Power setting, dBm |
| R1<br>north stand | RP-1<br>Dock Door 1 | Mode 2<br>Miller 2, 320 kHz | S1 | 7 | 1 | PA-9 | LMR-240 | 14 | 27.25 |
|   |   |   |   |   | 2 | PA-9 | LMR-240 | 11 | 27 |
|   |   |   |   |   | 3 | PA-9 | LMR-240 | 42 | 29.25 |
|   |   |   |   |   | 4 | PA-9 | LMR-240 | 38 | 29 |
| R2<br>north stand | RP-2<br>Dock Door 2 | Mode 3<br>Miller 4, 250 kHz | S1 | 7 | 1 | PC-6 | LMR-400 | 14 | 29.25 |
|   |   |   |   |   | 2 | PC-6 | LMR-400 | 11 | 29 |
|   |   |   |   |   | 3 | PC-6 | LMR-400 | 42 | 30.25 |
|   |   |   |   |   | 4 | PC-6 | LMR-400 | 38 | 30 |
| R3<br>IT closet wall | RP-3<br>Dock Door 3 | Mode 2<br>Miller 2, 320 kHz | S1 | 7 | 1 | PA-9 | LMR-400 | 50 | 28 |
|   |   |   |   |   | 2 | PA-9 | LMR-400 | 46 | 28 |
|   |   |   |   |   | 3 | PA-9 | LMR-400 | 72 | 29 |
|   |   |   |   |   | 4 | PA-9 | LMR-400 | 68 | 28.75 |
| R4<br>conveyor leg | RP-4<br>Wash Line Exit | Mode 4<br>Miller 8, 250 kHz | S1 | 4 | 1 | PN-12 | LMR-240 | 9 | 25.25 |
|   |   |   |   |   | 2 | PN-12 | LMR-240 | 16 | 25.75 |
| R5<br>wrapper mast | RP-5<br>Stretch Wrapper | Mode 4<br>Miller 8, 250 kHz | S2 | 6 | 1 | PA-9 | LMR-240 | 12 | 29.5 |
|   |   |   |   |   | 2 | PA-9 | LMR-240 | 15 | 29.75 |
| R6<br>cage header | RP-6<br>Rack Repair Cage Door | Mode 4<br>Miller 8, 250 kHz | S1 | 3 | 1 | PC-6 | LMR-240 | 8 | 29 |
|   |   |   |   |   | 2 | PC-6 | LMR-240 | 14 | 29.5 |
| R4, R5 and R6 use ports 1 and 2 only. Leave ports 3 and 4 off. |   |   |   |   |   |   |   |   |   |
| Port numbers match drawing BRP-36-RF01. Cables arrive tagged by read point and port. |   |   |   |   |   |   |   |   |   |

**Sheet: Order list**

| 36th Street: antenna and cable order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Corvane quote Q-26-0117 (ENG-021 Rev 7), good through 31 March 2026, freight included. No spares. Readers are in stock. |   |   |   |   |   |   |   |
| All six picks pass the model. |   |   |   |   |   |   |   |
| Antennas |   |   |   |   |   |   |   |
| Model | Type |   |   | For | Qty | Price each | Total |
| PA-9 | Panel, 10 x 10 in, N female |   |   | RP-1, RP-3, RP-5 | 10 | 139 | 1390 |
| PN-12 | Narrow beam panel, 17 x 17 in, N female |   |   | RP-4 | 2 | 285 | 570 |
| PC-6 | Compact panel, 5 x 5 in, RP-TNC female |   |   | RP-2, RP-6 | 6 | 88 | 528 |
| Antennas |   |   |   |   | 18 |   | 2488 |
| Cable assemblies, one per line. Ask Corvane to tag each with the read point and port. |   |   |   |   |   |   |   |
| Read point | Port | Cable | Length, ft | Reader end | Antenna end | Mark tag | Price |
| RP-1 | 1 | LMR-240 | 14 | RP-TNC, to fit CR-4 reader port | N male | RP-1 P1 | 35.1 |
| RP-1 | 2 | LMR-240 | 11 | RP-TNC, to fit CR-4 reader port | N male | RP-1 P2 | 31.65 |
| RP-1 | 3 | LMR-240 | 42 | RP-TNC, to fit CR-4 reader port | N male | RP-1 P3 | 67.3 |
| RP-1 | 4 | LMR-240 | 38 | RP-TNC, to fit CR-4 reader port | N male | RP-1 P4 | 62.7 |
| RP-2 | 1 | LMR-400 | 14 | RP-TNC, to fit CR-4 reader port | RP-TNC male | RP-2 P1 | 54.3 |
| RP-2 | 2 | LMR-400 | 11 | RP-TNC, to fit CR-4 reader port | RP-TNC male | RP-2 P2 | 48.45 |
| RP-2 | 3 | LMR-400 | 42 | RP-TNC, to fit CR-4 reader port | RP-TNC male | RP-2 P3 | 108.9 |
| RP-2 | 4 | LMR-400 | 38 | RP-TNC, to fit CR-4 reader port | RP-TNC male | RP-2 P4 | 101.1 |
| RP-3 | 1 | LMR-400 | 50 | RP-TNC, to fit CR-4 reader port | N male | RP-3 P1 | 124.5 |
| RP-3 | 2 | LMR-400 | 46 | RP-TNC, to fit CR-4 reader port | N male | RP-3 P2 | 116.7 |
| RP-3 | 3 | LMR-400 | 72 | RP-TNC, to fit CR-4 reader port | N male | RP-3 P3 | 167.4 |
| RP-3 | 4 | LMR-400 | 68 | RP-TNC, to fit CR-4 reader port | N male | RP-3 P4 | 159.6 |
| RP-4 | 1 | LMR-240 | 9 | RP-TNC, to fit CR-4 reader port | N male | RP-4 P1 | 29.35 |
| RP-4 | 2 | LMR-240 | 16 | RP-TNC, to fit CR-4 reader port | N male | RP-4 P2 | 37.4 |
| RP-5 | 1 | LMR-240 | 12 | RP-TNC, to fit CR-4 reader port | N male | RP-5 P1 | 32.8 |
| RP-5 | 2 | LMR-240 | 15 | RP-TNC, to fit CR-4 reader port | N male | RP-5 P2 | 36.25 |
| RP-6 | 1 | LMR-240 | 8 | RP-TNC, to fit CR-4 reader port | RP-TNC male | RP-6 P1 | 28.2 |
| RP-6 | 2 | LMR-240 | 14 | RP-TNC, to fit CR-4 reader port | RP-TNC male | RP-6 P2 | 35.1 |
| Cable |   | 18 assemblies | 520 ft |   |   |   | 1276.8 |
| Order total |   |   |   |   |   |   | 3764.8 |
| Cable ends: antenna ends differ by read point. Check that column before the order goes. |   |   |   |   |   |   |   |
| Cable lead time is 8 working days. Ordered Friday 13 February, cables land 25 or 26 February. ENG-021 gives no lead time for antennas: confirm it. |   |   |   |   |   |   |   |
| Mounting hardware is not in ENG-021 and is not on this list. |   |   |   |   |   |   |   |

**Sheet: Read time**

| Read time and mode |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ENG-014 s.4 and s.5. Zone length = 2 x D x tan(beamwidth / 2). Mode is the slowest one with time in zone at least 1.5 x inventory time. Shaded rows are the current picks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Inventory time, s |   |   |   | Time in zone over inventory time |   |
| Read point | Antenna | Beamwidth, deg | Face to tag plane, in | Load speed, ft/min | Surveyed time, s | Zone length, in | Time in zone, s | Tags | Antennas on reader | Mode 1 | Mode 2 | Mode 3 | Mode 4 | Mode 1 | Mode 2 |
| RP-1 | PA-9 | 68 | 36 | 264 | n/a | 48.5646 | 0.9198 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 2.1495 | 1.5943 |
| RP-1 | PN-12 | 40 | 36 | 264 | n/a | 26.2059 | 0.4963 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 1.1599 | 0.8603 |
| RP-1 | PC-6 | 100 | 36 | 264 | n/a | 85.8063 | 1.6251 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 3.7978 | 2.8169 |
| RP-2 | PA-9 | 68 | 36 | 264 | n/a | 48.5646 | 0.9198 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 2.1495 | 1.5943 |
| RP-2 | PN-12 | 40 | 36 | 264 | n/a | 26.2059 | 0.4963 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 1.1599 | 0.8603 |
| RP-2 | PC-6 | 100 | 36 | 264 | n/a | 85.8063 | 1.6251 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 3.7978 | 2.8169 |
| RP-3 | PA-9 | 68 | 36 | 264 | n/a | 48.5646 | 0.9198 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 2.1495 | 1.5943 |
| RP-3 | PN-12 | 40 | 36 | 264 | n/a | 26.2059 | 0.4963 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 1.1599 | 0.8603 |
| RP-3 | PC-6 | 100 | 36 | 264 | n/a | 85.8063 | 1.6251 | 98 | 4 | 0.4279 | 0.5769 | 0.9538 | 1.7806 | 3.7978 | 2.8169 |
| RP-4 | PA-9 | 68 | 32 | 60 | n/a | 43.1685 | 3.5974 | 12 | 2 | 0.1279 | 0.1462 | 0.1923 | 0.2935 | 28.125 | 24.6136 |
| RP-4 | PN-12 | 40 | 32 | 60 | n/a | 23.2941 | 1.9412 | 12 | 2 | 0.1279 | 0.1462 | 0.1923 | 0.2935 | 15.1765 | 13.2817 |
| RP-4 | PC-6 | 100 | 32 | 60 | n/a | 76.2722 | 6.356 | 12 | 2 | 0.1279 | 0.1462 | 0.1923 | 0.2935 | 49.6925 | 43.4886 |
| RP-5 | PA-9 | 68 | n/a | n/a | 28 | n/a | 28 | 49 | 2 | 0.214 | 0.2885 | 0.4769 | 0.8903 | 130.87 | 97.0667 |
| RP-5 | PN-12 | 40 | n/a | n/a | 28 | n/a | 28 | 49 | 2 | 0.214 | 0.2885 | 0.4769 | 0.8903 | 130.87 | 97.0667 |
| RP-5 | PC-6 | 100 | n/a | n/a | 28 | n/a | 28 | 49 | 2 | 0.214 | 0.2885 | 0.4769 | 0.8903 | 130.87 | 97.0667 |
| RP-6 | PA-9 | 68 | 30 | 176 | n/a | 40.4705 | 1.1497 | 6 | 2 | 0.114 | 0.1231 | 0.1462 | 0.1968 | 10.0895 | 9.3416 |
| RP-6 | PN-12 | 40 | 30 | 176 | n/a | 21.8382 | 0.6204 | 6 | 2 | 0.114 | 0.1231 | 0.1462 | 0.1968 | 5.4444 | 5.0408 |
| RP-6 | PC-6 | 100 | 30 | 176 | n/a | 71.5052 | 2.0314 | 6 | 2 | 0.114 | 0.1231 | 0.1462 | 0.1968 | 17.8266 | 16.5051 |
| RP-5 is stationary: the 28 s wrap cycle is used as surveyed, so the antenna does not change its read time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Port power**

| Port power, FCC and reader supply for the current picks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Port setting = required power at the antenna + this port's cable loss, rounded up to the next 0.25 dB. FCC and supply are checked at the rounded setting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | &gt;= 0.50 |   | &gt;= 0.50 |
| Read point | Port | Antenna | Cable | Length, ft | Linear gain, dBi | Beamwidth, deg | Cable, dB per 100 ft | Loss per run with connectors, dB | Required at antenna, dBm | Needed at port, dBm | Port setting, dBm | Power at antenna, dBm | Under conducted limit, dB | EIRP, dBm | Under EIRP limit, dB |
| RP-1 | 1 | PA-9 | LMR-240 | 14 | 6 | 68 | 7.6 | 1.564 | 25.4754 | 27.0394 | 27.25 | 25.686 | 4.314 | 31.686 | 4.314 |
| RP-1 | 2 | PA-9 | LMR-240 | 11 | 6 | 68 | 7.6 | 1.336 | 25.4754 | 26.8114 | 27 | 25.664 | 4.336 | 31.664 | 4.336 |
| RP-1 | 3 | PA-9 | LMR-240 | 42 | 6 | 68 | 7.6 | 3.692 | 25.4754 | 29.1674 | 29.25 | 25.558 | 4.442 | 31.558 | 4.442 |
| RP-1 | 4 | PA-9 | LMR-240 | 38 | 6 | 68 | 7.6 | 3.388 | 25.4754 | 28.8634 | 29 | 25.612 | 4.388 | 31.612 | 4.388 |
| RP-2 | 1 | PC-6 | LMR-400 | 14 | 3 | 100 | 3.9 | 1.046 | 28.0013 | 29.0473 | 29.25 | 28.204 | 1.796 | 31.204 | 4.796 |
| RP-2 | 2 | PC-6 | LMR-400 | 11 | 3 | 100 | 3.9 | 0.929 | 28.0013 | 28.9303 | 29 | 28.071 | 1.929 | 31.071 | 4.929 |
| RP-2 | 3 | PC-6 | LMR-400 | 42 | 3 | 100 | 3.9 | 2.138 | 28.0013 | 30.1393 | 30.25 | 28.112 | 1.888 | 31.112 | 4.888 |
| RP-2 | 4 | PC-6 | LMR-400 | 38 | 3 | 100 | 3.9 | 1.982 | 28.0013 | 29.9833 | 30 | 28.018 | 1.982 | 31.018 | 4.982 |
| RP-3 | 1 | PA-9 | LMR-400 | 50 | 6 | 68 | 3.9 | 2.45 | 25.4754 | 27.9254 | 28 | 25.55 | 4.45 | 31.55 | 4.45 |
| RP-3 | 2 | PA-9 | LMR-400 | 46 | 6 | 68 | 3.9 | 2.294 | 25.4754 | 27.7694 | 28 | 25.706 | 4.294 | 31.706 | 4.294 |
| RP-3 | 3 | PA-9 | LMR-400 | 72 | 6 | 68 | 3.9 | 3.308 | 25.4754 | 28.7834 | 29 | 25.692 | 4.308 | 31.692 | 4.308 |
| RP-3 | 4 | PA-9 | LMR-400 | 68 | 6 | 68 | 3.9 | 3.152 | 25.4754 | 28.6274 | 28.75 | 25.598 | 4.402 | 31.598 | 4.402 |
| RP-4 | 1 | PN-12 | LMR-240 | 9 | 9 | 40 | 7.6 | 1.184 | 23.955 | 25.139 | 25.25 | 24.066 | 5.934 | 33.066 | 2.934 |
| RP-4 | 2 | PN-12 | LMR-240 | 16 | 9 | 40 | 7.6 | 1.716 | 23.955 | 25.671 | 25.75 | 24.034 | 5.966 | 33.034 | 2.966 |
| RP-5 | 1 | PA-9 | LMR-240 | 12 | 6 | 68 | 7.6 | 1.412 | 27.8793 | 29.2913 | 29.5 | 28.088 | 1.912 | 34.088 | 1.912 |
| RP-5 | 2 | PA-9 | LMR-240 | 15 | 6 | 68 | 7.6 | 1.64 | 27.8793 | 29.5193 | 29.75 | 28.11 | 1.89 | 34.11 | 1.89 |
| RP-6 | 1 | PC-6 | LMR-240 | 8 | 3 | 100 | 7.6 | 1.108 | 27.7244 | 28.8324 | 29 | 27.892 | 2.108 | 30.892 | 5.108 |
| RP-6 | 2 | PC-6 | LMR-240 | 14 | 3 | 100 | 7.6 | 1.564 | 27.7244 | 29.2884 | 29.5 | 27.936 | 2.064 | 30.936 | 5.064 |

… (more columns in the original file)

**Sheet: Tag links**

| Tag links: every antenna to every tag position, out and back, for the current picks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one antenna to one tag. Not every row has to pass: Coverage needs one antenna per position that meets both links. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link |   |   |   |   | Path |   |   |   |   | Tag and cable |   |   |   | Lowest power at antenna, dBm |   |
| Read point | Position | Where on the load | Port | Antenna | Distance, in | Off boresight, deg | Free-space loss, dB | Roll-off, dB | Load loss, dB | Net path gain one way, dB | Tag threshold, dBm | Backscatter loss, dB | Cable run loss, dB | For forward link | For return link |
| RP-1 | 1A | Left face, bottom tote | 1 | PA-9 | 51.264 | 20.556 | 33.9691 | 1.0966 | 1 | -30.0657 | -16.2 | 8.2 | 1.564 | 19.8657 | 10.8954 |
| RP-1 | 1A | Left face, bottom tote | 2 | PA-9 | 76.8375 | 51.3402 | 37.4843 | 6.8404 | 1 | -39.3247 | -16.2 | 8.2 | 1.336 | 29.1247 | 29.1854 |
| RP-1 | 1A | Left face, bottom tote | 3 | PA-9 | 74.2159 | 14.0362 | 37.1828 | 0.5113 | 1 | -32.6941 | -16.2 | 8.2 | 3.692 | 22.4941 | 18.2802 |
| RP-1 | 1A | Left face, bottom tote | 4 | PA-9 | 93.723 | 39.8056 | 39.2098 | 4.112 | 1 | -38.3218 | -16.2 | 8.2 | 3.388 | 28.1218 | 29.2316 |
| RP-1 | 1B | Left face, top tote | 1 | PA-9 | 76.8375 | 51.3402 | 37.4843 | 6.8404 | 1 | -39.3247 | -16.2 | 8.2 | 1.564 | 29.1247 | 29.4134 |
| RP-1 | 1B | Left face, top tote | 2 | PA-9 | 51.264 | 20.556 | 33.9691 | 1.0966 | 1 | -30.0657 | -16.2 | 8.2 | 1.336 | 19.8657 | 10.6674 |
| RP-1 | 1B | Left face, top tote | 3 | PA-9 | 93.723 | 39.8056 | 39.2098 | 4.112 | 1 | -38.3218 | -16.2 | 8.2 | 3.692 | 28.1218 | 29.5356 |
| RP-1 | 1B | Left face, top tote | 4 | PA-9 | 74.2159 | 14.0362 | 37.1828 | 0.5113 | 1 | -32.6941 | -16.2 | 8.2 | 3.388 | 22.4941 | 17.9762 |
| RP-1 | 1C | Right face, bottom tote | 1 | PA-9 | 74.2159 | 14.0362 | 37.1828 | 0.5113 | 1 | -32.6941 | -16.2 | 8.2 | 1.564 | 22.4941 | 16.1522 |
| RP-1 | 1C | Right face, bottom tote | 2 | PA-9 | 93.723 | 39.8056 | 39.2098 | 4.112 | 1 | -38.3218 | -16.2 | 8.2 | 1.336 | 28.1218 | 27.1796 |
| RP-1 | 1C | Right face, bottom tote | 3 | PA-9 | 51.264 | 20.556 | 33.9691 | 1.0966 | 1 | -30.0657 | -16.2 | 8.2 | 3.692 | 19.8657 | 13.0234 |
| RP-1 | 1C | Right face, bottom tote | 4 | PA-9 | 76.8375 | 51.3402 | 37.4843 | 6.8404 | 1 | -39.3247 | -16.2 | 8.2 | 3.388 | 29.1247 | 31.2374 |
| RP-1 | 1D | Right face, top tote | 1 | PA-9 | 93.723 | 39.8056 | 39.2098 | 4.112 | 1 | -38.3218 | -16.2 | 8.2 | 1.564 | 28.1218 | 27.4076 |
| RP-1 | 1D | Right face, top tote | 2 | PA-9 | 74.2159 | 14.0362 | 37.1828 | 0.5113 | 1 | -32.6941 | -16.2 | 8.2 | 1.336 | 22.4941 | 15.9242 |
| RP-1 | 1D | Right face, top tote | 3 | PA-9 | 76.8375 | 51.3402 | 37.4843 | 6.8404 | 1 | -39.3247 | -16.2 | 8.2 | 3.692 | 29.1247 | 31.5414 |
| RP-1 | 1D | Right face, top tote | 4 | PA-9 | 51.264 | 20.556 | 33.9691 | 1.0966 | 1 | -30.0657 | -16.2 | 8.2 | 3.388 | 19.8657 | 12.7194 |
| RP-1 | 1E | Center column, mid-height, tag facing in | 1 | PA-9 | 63.2456 | 18.4349 | 35.7935 | 0.882 | 5 | -35.6754 | -16.2 | 8.2 | 1.564 | 25.4754 | 22.1149 |
| RP-1 | 1E | Center column, mid-height, tag facing in | 2 | PA-9 | 63.9062 | 20.1363 | 35.8837 | 1.0523 | 5 | -35.936 | -16.2 | 8.2 | 1.336 | 25.736 | 22.408 |
| RP-1 | 1E | Center column, mid-height, tag facing in | 3 | PA-9 | 63.2456 | 18.4349 | 35.7935 | 0.882 | 5 | -35.6754 | -16.2 | 8.2 | 3.692 | 25.4754 | 24.2429 |
| RP-1 | 1E | Center column, mid-height, tag facing in | 4 | PA-9 | 63.9062 | 20.1363 | 35.8837 | 1.0523 | 5 | -35.936 | -16.2 | 8.2 | 3.388 | 25.736 | 24.46 |
| RP-1 | 1F | Pallet tag, center stringer | 1 | PA-9 | 64.622 | 21.8014 | 35.9805 | 1.2335 | 4 | -35.214 | -15.8 | 8.6 | 1.564 | 25.414 | 21.5919 |
| RP-1 | 1F | Pallet tag, center stringer | 2 | PA-9 | 89.1964 | 47.7263 | 38.7798 | 5.9112 | 4 | -42.6911 | -15.8 | 8.6 | 1.336 | 32.8911 | 36.3181 |
| RP-1 | 1F | Pallet tag, center stringer | 3 | PA-9 | 64.622 | 21.8014 | 35.9805 | 1.2335 | 4 | -35.214 | -15.8 | 8.6 | 3.692 | 25.414 | 23.7199 |
| RP-1 | 1F | Pallet tag, center stringer | 4 | PA-9 | 89.1964 | 47.7263 | 38.7798 | 5.9112 | 4 | -42.6911 | -15.8 | 8.6 | 3.388 | 32.8911 | 38.3701 |
| RP-2 | 2A | Left face, bottom tote | 1 | PC-6 | 51.264 | 20.556 | 33.9691 | 0.5071 | 1 | -32.4762 | -16.2 | 8.2 | 1.046 | 22.2762 | 9.1984 |
| RP-2 | 2A | Left face, bottom tote | 2 | PC-6 | 76.8375 | 51.3402 | 37.4843 | 3.163 | 1 | -38.6473 | -16.2 | 8.2 | 0.929 | 28.4473 | 21.4236 |
| RP-2 | 2A | Left face, bottom tote | 3 | PC-6 | 74.2159 | 14.0362 | 37.1828 | 0.2364 | 1 | -35.4192 | -16.2 | 8.2 | 2.138 | 25.2192 | 16.1765 |
| RP-2 | 2A | Left face, bottom tote | 4 | PC-6 | 93.723 | 39.8056 | 39.2098 | 1.9014 | 1 | -39.1112 | -16.2 | 8.2 | 1.982 | 28.9112 | 23.4044 |
| RP-2 | 2B | Left face, top tote | 1 | PC-6 | 76.8375 | 51.3402 | 37.4843 | 3.163 | 1 | -38.6473 | -16.2 | 8.2 | 1.046 | 28.4473 | 21.5406 |
| RP-2 | 2B | Left face, top tote | 2 | PC-6 | 51.264 | 20.556 | 33.9691 | 0.5071 | 1 | -32.4762 | -16.2 | 8.2 | 0.929 | 22.2762 | 9.0814 |
| RP-2 | 2B | Left face, top tote | 3 | PC-6 | 93.723 | 39.8056 | 39.2098 | 1.9014 | 1 | -39.1112 | -16.2 | 8.2 | 2.138 | 28.9112 | 23.5604 |
| RP-2 | 2B | Left face, top tote | 4 | PC-6 | 74.2159 | 14.0362 | 37.1828 | 0.2364 | 1 | -35.4192 | -16.2 | 8.2 | 1.982 | 25.2192 | 16.0205 |
| RP-2 | 2C | Right face, bottom tote | 1 | PC-6 | 74.2159 | 14.0362 | 37.1828 | 0.2364 | 1 | -35.4192 | -16.2 | 8.2 | 1.046 | 25.2192 | 15.0845 |
| RP-2 | 2C | Right face, bottom tote | 2 | PC-6 | 93.723 | 39.8056 | 39.2098 | 1.9014 | 1 | -39.1112 | -16.2 | 8.2 | 0.929 | 28.9112 | 22.3514 |
| RP-2 | 2C | Right face, bottom tote | 3 | PC-6 | 51.264 | 20.556 | 33.9691 | 0.5071 | 1 | -32.4762 | -16.2 | 8.2 | 2.138 | 22.2762 | 10.2904 |
| RP-2 | 2C | Right face, bottom tote | 4 | PC-6 | 76.8375 | 51.3402 | 37.4843 | 3.163 | 1 | -38.6473 | -16.2 | 8.2 | 1.982 | 28.4473 | 22.4766 |
| RP-2 | 2D | Right face, top tote | 1 | PC-6 | 93.723 | 39.8056 | 39.2098 | 1.9014 | 1 | -39.1112 | -16.2 | 8.2 | 1.046 | 28.9112 | 22.4684 |
| RP-2 | 2D | Right face, top tote | 2 | PC-6 | 74.2159 | 14.0362 | 37.1828 | 0.2364 | 1 | -35.4192 | -16.2 | 8.2 | 0.929 | 25.2192 | 14.9675 |
| RP-2 | 2D | Right face, top tote | 3 | PC-6 | 76.8375 | 51.3402 | 37.4843 | 3.163 | 1 | -38.6473 | -16.2 | 8.2 | 2.138 | 28.4473 | 22.6326 |
| RP-2 | 2D | Right face, top tote | 4 | PC-6 | 51.264 | 20.556 | 33.9691 | 0.5071 | 1 | -32.4762 | -16.2 | 8.2 | 1.982 | 22.2762 | 10.1344 |
| RP-2 | 2E | Center column, mid-height, tag facing in | 1 | PC-6 | 63.2456 | 18.4349 | 35.7935 | 0.4078 | 5 | -38.2013 | -16.2 | 8.2 | 1.046 | 28.0013 | 20.6486 |
| RP-2 | 2E | Center column, mid-height, tag facing in | 2 | PC-6 | 63.9062 | 20.1363 | 35.8837 | 0.4866 | 5 | -38.3703 | -16.2 | 8.2 | 0.929 | 28.1703 | 20.8696 |
| RP-2 | 2E | Center column, mid-height, tag facing in | 3 | PC-6 | 63.2456 | 18.4349 | 35.7935 | 0.4078 | 5 | -38.2013 | -16.2 | 8.2 | 2.138 | 28.0013 | 21.7406 |
| RP-2 | 2E | Center column, mid-height, tag facing in | 4 | PC-6 | 63.9062 | 20.1363 | 35.8837 | 0.4866 | 5 | -38.3703 | -16.2 | 8.2 | 1.982 | 28.1703 | 21.9226 |
| RP-2 | 2F | Pallet tag, center stringer | 1 | PC-6 | 64.622 | 21.8014 | 35.9805 | 0.5704 | 4 | -37.5508 | -15.8 | 8.6 | 1.046 | 27.7508 | 19.7477 |
| RP-2 | 2F | Pallet tag, center stringer | 2 | PC-6 | 89.1964 | 47.7263 | 38.7798 | 2.7334 | 4 | -42.5132 | -15.8 | 8.6 | 0.929 | 32.7132 | 29.5554 |
| RP-2 | 2F | Pallet tag, center stringer | 3 | PC-6 | 64.622 | 21.8014 | 35.9805 | 0.5704 | 4 | -37.5508 | -15.8 | 8.6 | 2.138 | 27.7508 | 20.8397 |
| RP-2 | 2F | Pallet tag, center stringer | 4 | PC-6 | 89.1964 | 47.7263 | 38.7798 | 2.7334 | 4 | -42.5132 | -15.8 | 8.6 | 1.982 | 32.7132 | 30.6084 |
| RP-3 | 3A | Left face, bottom tote | 1 | PA-9 | 51.264 | 20.556 | 33.9691 | 1.0966 | 1 | -30.0657 | -16.2 | 8.2 | 2.45 | 19.8657 | 11.7814 |
| RP-3 | 3A | Left face, bottom tote | 2 | PA-9 | 76.8375 | 51.3402 | 37.4843 | 6.8404 | 1 | -39.3247 | -16.2 | 8.2 | 2.294 | 29.1247 | 30.1434 |
| RP-3 | 3A | Left face, bottom tote | 3 | PA-9 | 74.2159 | 14.0362 | 37.1828 | 0.5113 | 1 | -32.6941 | -16.2 | 8.2 | 3.308 | 22.4941 | 17.8962 |
| RP-3 | 3A | Left face, bottom tote | 4 | PA-9 | 93.723 | 39.8056 | 39.2098 | 4.112 | 1 | -38.3218 | -16.2 | 8.2 | 3.152 | 28.1218 | 28.9956 |
| RP-3 | 3B | Left face, top tote | 1 | PA-9 | 76.8375 | 51.3402 | 37.4843 | 6.8404 | 1 | -39.3247 | -16.2 | 8.2 | 2.45 | 29.1247 | 30.2994 |
| RP-3 | 3B | Left face, top tote | 2 | PA-9 | 51.264 | 20.556 | 33.9691 | 1.0966 | 1 | -30.0657 | -16.2 | 8.2 | 2.294 | 19.8657 | 11.6254 |
| RP-3 | 3B | Left face, top tote | 3 | PA-9 | 93.723 | 39.8056 | 39.2098 | 4.112 | 1 | -38.3218 | -16.2 | 8.2 | 3.308 | 28.1218 | 29.1516 |
| RP-3 | 3B | Left face, top tote | 4 | PA-9 | 74.2159 | 14.0362 | 37.1828 | 0.5113 | 1 | -32.6941 | -16.2 | 8.2 | 3.152 | 22.4941 | 17.7402 |

… (41 more rows and more columns in the original file)

**Sheet: Coverage**

| Coverage: best antenna at each tag position, for the current picks |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| A position is covered when one antenna meets both links. The highest figure in the "lowest power" column at each read point sets the power for all its ports. |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | &gt;= 6.00 | &gt;= 6.00 |   |   |
| Read point | Position | Where on the load | Tag code | Lowest power at antenna, dBm | Sets the power | Best port | Forward margin, dB | Return margin, dB | Covered | Antennas that meet both |
| RP-1 | 1A | Left face, bottom tote | TL-D | 19.8657 |   | 1 | 11.8203 | 20.7906 | Yes | 2 |
| RP-1 | 1B | Left face, top tote | TL-D | 19.8657 |   | 2 | 11.7983 | 20.9966 | Yes | 2 |
| RP-1 | 1C | Right face, bottom tote | TL-D | 19.8657 |   | 3 | 11.6923 | 18.5346 | Yes | 2 |
| RP-1 | 1D | Right face, top tote | TL-D | 19.8657 |   | 4 | 11.7463 | 18.8926 | Yes | 2 |
| RP-1 | 1E | Center column, mid-height, tag facing in | TL-D | 25.4754 | Yes | 1 | 6.2106 | 9.5711 | Yes | 2 |
| RP-1 | 1F | Pallet tag, center stringer | PL | 25.414 |   | 1 | 6.272 | 10.0941 | Yes | 2 |
| RP-2 | 2A | Left face, bottom tote | TL-D | 22.2762 |   | 1 | 11.9278 | 25.0056 | Yes | 2 |
| RP-2 | 2B | Left face, top tote | TL-D | 22.2762 |   | 2 | 11.7948 | 24.9896 | Yes | 2 |
| RP-2 | 2C | Right face, bottom tote | TL-D | 22.2762 |   | 3 | 11.8358 | 23.8216 | Yes | 2 |
| RP-2 | 2D | Right face, top tote | TL-D | 22.2762 |   | 4 | 11.7418 | 23.8836 | Yes | 2 |
| RP-2 | 2E | Center column, mid-height, tag facing in | TL-D | 28.0013 | Yes | 1 | 6.2027 | 13.5554 | Yes | 2 |
| RP-2 | 2F | Pallet tag, center stringer | PL | 27.7508 |   | 1 | 6.4532 | 14.4563 | Yes | 2 |
| RP-3 | 3A | Left face, bottom tote | TL-D | 19.8657 |   | 1 | 11.6843 | 19.7686 | Yes | 2 |
| RP-3 | 3B | Left face, top tote | TL-D | 19.8657 |   | 2 | 11.8403 | 20.0806 | Yes | 2 |
| RP-3 | 3C | Right face, bottom tote | TL-D | 19.8657 |   | 3 | 11.8263 | 19.0526 | Yes | 2 |
| RP-3 | 3D | Right face, top tote | TL-D | 19.8657 |   | 4 | 11.7323 | 19.1146 | Yes | 2 |
| RP-3 | 3E | Center column, mid-height, tag facing in | TL-D | 25.4754 | Yes | 3 | 6.2166 | 7.8331 | Yes | 2 |
| RP-3 | 3F | Pallet tag, center stringer | PL | 25.414 |   | 3 | 6.278 | 8.3561 | Yes | 2 |
| RP-4 | 4A | Stack, near side, bottom tote | TL-W | 19.3098 |   | 1 | 10.7562 | 38.7624 | Yes | 1 |
| RP-4 | 4B | Stack, near side, top tote | TL-W | 21.039 |   | 1 | 9.027 | 35.3041 | Yes | 2 |
| RP-4 | 4C | Stack, far side, bottom tote | TL-W | 23.955 | Yes | 1 | 6.111 | 29.472 | Yes | 1 |
| RP-4 | 4D | Stack, far side, top tote | TL-W | 22.2875 |   | 2 | 7.7465 | 32.2431 | Yes | 2 |
| RP-5 | 5A | Outer column, bottom tote | TL-D | 17.7428 |   | 1 | 16.3452 | 38.5904 | Yes | 2 |
| RP-5 | 5B | Outer column, top tote | TL-D | 20.5611 |   | 2 | 13.5489 | 32.7478 | Yes | 1 |
| RP-5 | 5C | Center column, mid-height, tag facing in | TL-D | 27.8793 | Yes | 2 | 6.2307 | 18.1114 | Yes | 2 |
| RP-5 | 5D | Pallet tag, center stringer | PL | 24.9271 |   | 1 | 9.1609 | 24.6218 | Yes | 1 |
| RP-6 | 6A | Rack post, left, low | RK | 25.3126 |   | 1 | 8.5794 | 30.7587 | Yes | 2 |
| RP-6 | 6B | Rack post, right, low | RK | 25.3126 |   | 2 | 8.6234 | 30.3467 | Yes | 2 |
| RP-6 | 6C | Rack post, right, high | RK | 24.1602 |   | 2 | 9.7758 | 32.6516 | Yes | 2 |
| RP-6 | 6D | Rack post, cart center, behind rail | RK | 27.7244 | Yes | 2 | 6.2116 | 25.5231 | Yes | 2 |

**Sheet: Stray links**

| Stray links: every antenna to every stray tag, for the current picks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margin is how far the incident power sits below the most sensitive bench threshold. Every row has to pass, at the rounded port setting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read point | Position | What it is | Port | Antenna | Distance, in | Off boresight, deg | Free-space loss, dB | Roll-off, dB | Fixed isolation, dB | Linear gain, dBi | Net path gain, dB | Power at antenna, dBm | Incident at tag, dBm | Most sensitive threshold, dBm | Margin below threshold, dB |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | &gt;= 3.00 |
| RP-1 | 1S1 | Load in Door 2 lane, near face | 1 | PA-9 | 204.978 | 5.5993 | 46.007 | 0.0814 | 12 | 6 | -52.0884 | 25.686 | -26.4024 | -18.1 | 8.3024 |
| RP-1 | 1S1 | Load in Door 2 lane, near face | 2 | PA-9 | 205.183 | 6.1552 | 46.0157 | 0.0983 | 12 | 6 | -52.114 | 25.664 | -26.45 | -18.1 | 8.35 |
| RP-1 | 1S1 | Load in Door 2 lane, near face | 3 | PA-9 | 86.3481 | 166.607 | 38.4979 | 20 | 12 | 6 | -64.4979 | 25.558 | -38.9399 | -18.1 | 20.8399 |
| RP-1 | 1S1 | Load in Door 2 lane, near face | 4 | PA-9 | 86.8332 | 165.324 | 38.5466 | 20 | 12 | 6 | -64.5466 | 25.612 | -38.9346 | -18.1 | 20.8346 |
| RP-1 | 1S2 | Staged load, Lane A | 1 | PA-9 | 196.367 | 100.564 | 45.6342 | 20 | 0 | 6 | -59.6342 | 25.686 | -33.9482 | -18.1 | 15.8482 |
| RP-1 | 1S2 | Staged load, Lane A | 2 | PA-9 | 196.581 | 100.552 | 45.6437 | 20 | 0 | 6 | -59.6437 | 25.664 | -33.9797 | -18.1 | 15.8797 |
| RP-1 | 1S2 | Staged load, Lane A | 3 | PA-9 | 248.194 | 51.0574 | 47.6687 | 6.7652 | 0 | 6 | -48.4339 | 25.558 | -22.8759 | -18.1 | 4.7759 |
| RP-1 | 1S2 | Staged load, Lane A | 4 | PA-9 | 248.363 | 51.0889 | 47.6746 | 6.7736 | 0 | 6 | -48.4482 | 25.612 | -22.8362 | -18.1 | 4.7362 |
| RP-2 | 2S1 | Load in Door 1 lane, near face | 1 | PC-6 | 86.3481 | 166.607 | 38.4979 | 20 | 12 | 3 | -67.4979 | 28.204 | -39.2939 | -18.1 | 21.1939 |
| RP-2 | 2S1 | Load in Door 1 lane, near face | 2 | PC-6 | 86.8332 | 165.324 | 38.5466 | 20 | 12 | 3 | -67.5466 | 28.071 | -39.4756 | -18.1 | 21.3756 |
| RP-2 | 2S1 | Load in Door 1 lane, near face | 3 | PC-6 | 204.978 | 5.5993 | 46.007 | 0.0376 | 12 | 3 | -55.0446 | 28.112 | -26.9326 | -18.1 | 8.8326 |
| RP-2 | 2S1 | Load in Door 1 lane, near face | 4 | PC-6 | 205.183 | 6.1552 | 46.0157 | 0.0455 | 12 | 3 | -55.0612 | 28.018 | -27.0432 | -18.1 | 8.9432 |
| RP-2 | 2S2 | Load in Door 3 lane, near face | 1 | PC-6 | 204.978 | 5.5993 | 46.007 | 0.0376 | 12 | 3 | -55.0446 | 28.204 | -26.8406 | -18.1 | 8.7406 |
| RP-2 | 2S2 | Load in Door 3 lane, near face | 2 | PC-6 | 205.183 | 6.1552 | 46.0157 | 0.0455 | 12 | 3 | -55.0612 | 28.071 | -26.9902 | -18.1 | 8.8902 |
| RP-2 | 2S2 | Load in Door 3 lane, near face | 3 | PC-6 | 86.3481 | 166.607 | 38.4979 | 20 | 12 | 3 | -67.4979 | 28.112 | -39.3859 | -18.1 | 21.2859 |
| RP-2 | 2S2 | Load in Door 3 lane, near face | 4 | PC-6 | 86.8332 | 165.324 | 38.5466 | 20 | 12 | 3 | -67.5466 | 28.018 | -39.5286 | -18.1 | 21.4286 |
| RP-3 | 3S1 | Load in Door 2 lane, near face | 1 | PA-9 | 86.3481 | 166.607 | 38.4979 | 20 | 12 | 6 | -64.4979 | 25.55 | -38.9479 | -18.1 | 20.8479 |
| RP-3 | 3S1 | Load in Door 2 lane, near face | 2 | PA-9 | 86.8332 | 165.324 | 38.5466 | 20 | 12 | 6 | -64.5466 | 25.706 | -38.8406 | -18.1 | 20.7406 |
| RP-3 | 3S1 | Load in Door 2 lane, near face | 3 | PA-9 | 204.978 | 5.5993 | 46.007 | 0.0814 | 12 | 6 | -52.0884 | 25.692 | -26.3964 | -18.1 | 8.2964 |
| RP-3 | 3S1 | Load in Door 2 lane, near face | 4 | PA-9 | 205.183 | 6.1552 | 46.0157 | 0.0983 | 12 | 6 | -52.114 | 25.598 | -26.516 | -18.1 | 8.416 |
| RP-3 | 3S2 | Staged load, Lane C | 1 | PA-9 | 248.194 | 51.0574 | 47.6687 | 6.7652 | 0 | 6 | -48.4339 | 25.55 | -22.8839 | -18.1 | 4.7839 |
| RP-3 | 3S2 | Staged load, Lane C | 2 | PA-9 | 248.363 | 51.0889 | 47.6746 | 6.7736 | 0 | 6 | -48.4482 | 25.706 | -22.7422 | -18.1 | 4.6422 |
| RP-3 | 3S2 | Staged load, Lane C | 3 | PA-9 | 196.367 | 100.564 | 45.6342 | 20 | 0 | 6 | -59.6342 | 25.692 | -33.9422 | -18.1 | 15.8422 |
| RP-3 | 3S2 | Staged load, Lane C | 4 | PA-9 | 196.581 | 100.552 | 45.6437 | 20 | 0 | 6 | -59.6437 | 25.598 | -34.0457 | -18.1 | 15.9457 |
| RP-4 | 4S1 | Soiled infeed lane, nearest stack | 1 | PN-12 | 132 | 0 | 42.1844 | 0 | 18 | 9 | -51.1844 | 24.066 | -27.1184 | -18.1 | 9.0184 |
| RP-4 | 4S1 | Soiled infeed lane, nearest stack | 2 | PN-12 | 115.603 | 59.8863 | 41.0322 | 20 | 18 | 9 | -70.0322 | 24.034 | -45.9982 | -18.1 | 27.8982 |
| RP-4 | 4S2 | Next stack, upstream on accumulation | 1 | PN-12 | 84.309 | 67.6938 | 38.2904 | 20 | 0 | 9 | -49.2904 | 24.066 | -25.2244 | -14.1 | 11.1244 |
| RP-4 | 4S2 | Next stack, upstream on accumulation | 2 | PN-12 | 97.2008 | 53.3659 | 39.5263 | 20 | 0 | 9 | -50.5263 | 24.034 | -26.4923 | -14.1 | 12.3923 |
| RP-5 | 5S1 | Wrapped load on outfeed | 1 | PA-9 | 181.395 | 68.6633 | 44.9454 | 12.2353 | 0 | 6 | -51.1806 | 28.088 | -23.0926 | -18.1 | 4.9926 |
| RP-5 | 5S1 | Wrapped load on outfeed | 2 | PA-9 | 181.395 | 68.6633 | 44.9454 | 12.2353 | 0 | 6 | -51.1806 | 28.11 | -23.0706 | -18.1 | 4.9706 |
| RP-5 | 5S2 | Lane B staging, first load | 1 | PA-9 | 198.816 | 5.1944 | 45.7419 | 0.07 | 10 | 6 | -49.812 | 28.088 | -21.724 | -18.1 | 3.624 |
| RP-5 | 5S2 | Lane B staging, first load | 2 | PA-9 | 198.816 | 5.1944 | 45.7419 | 0.07 | 10 | 6 | -49.812 | 28.11 | -21.702 | -18.1 | 3.602 |
| RP-6 | 6S1 | Scrap rack row along fence | 1 | PC-6 | 150 | 0 | 43.2947 | 0 | 9 | 3 | -49.2947 | 27.892 | -21.4027 | -13.9 | 7.5027 |
| RP-6 | 6S1 | Scrap rack row along fence | 2 | PC-6 | 78 | 180 | 37.6148 | 20 | 9 | 3 | -63.6148 | 27.936 | -35.6788 | -13.9 | 21.7788 |
| RP-6 | 6S2 | Racks waiting outside cage | 1 | PC-6 | 136.821 | 74.7449 | 42.4959 | 6.7042 | 3 | 3 | -49.2001 | 27.892 | -21.3081 | -13.9 | 7.4081 |
| RP-6 | 6S2 | Racks waiting outside cage | 2 | PC-6 | 136.821 | 74.7449 | 42.4959 | 6.7042 | 3 | 3 | -49.2001 | 27.936 | -21.2641 | -13.9 | 7.3641 |

… (more columns in the original file)

**Sheet: Calc tags**

| Calculation: tag links for all six combinations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds Combinations. Geometry comes from Tag links. Power figures are at the antenna terminal, dBm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link |   |   |   |   |   | Net path gain one way, dB |   |   | Lowest power meeting both links |   |   |   |   |   | Best antenna for the position |
| Read point | Position | Port | Load loss, dB | Threshold, dBm | Backscatter, dB | PA-9 | PN-12 | PC-6 | PA-9<br>LMR-240 | PA-9<br>LMR-400 | PN-12<br>LMR-240 | PN-12<br>LMR-400 | PC-6<br>LMR-240 | PC-6<br>LMR-400 | PA-9<br>LMR-240 |
| RP-1 | 1A | 1 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-1 | 1A | 2 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 29.1854 | 29.1247 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-1 | 1A | 3 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-1 | 1A | 4 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 29.2316 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-1 | 1B | 1 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 29.4134 | 29.1247 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-1 | 1B | 2 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-1 | 1B | 3 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 29.5356 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-1 | 1B | 4 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-1 | 1C | 1 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-1 | 1C | 2 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 28.1218 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-1 | 1C | 3 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-1 | 1C | 4 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 31.2374 | 29.8314 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-1 | 1D | 1 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 28.1218 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-1 | 1D | 2 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-1 | 1D | 3 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 31.5414 | 29.9874 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-1 | 1D | 4 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-1 | 1E | 1 | 5 | -16.2 | 8.2 | -35.6754 | -34.3423 | -38.2013 | 25.4754 | 25.4754 | n/a | n/a | 28.0013 | 28.0013 | 25.4754 |
| RP-1 | 1E | 2 | 5 | -16.2 | 8.2 | -35.936 | -34.9248 | -38.3703 | 25.736 | 25.736 | n/a | n/a | 28.1703 | 28.1703 | 25.4754 |
| RP-1 | 1E | 3 | 5 | -16.2 | 8.2 | -35.6754 | -34.3423 | -38.2013 | 25.4754 | 25.4754 | n/a | n/a | 28.0013 | 28.0013 | 25.4754 |
| RP-1 | 1E | 4 | 5 | -16.2 | 8.2 | -35.936 | -34.9248 | -38.3703 | 25.736 | 25.736 | n/a | n/a | 28.1703 | 28.1703 | 25.4754 |
| RP-1 | 1F | 1 | 4 | -15.8 | 8.6 | -35.214 | -34.5452 | -37.5508 | 25.414 | 25.414 | n/a | n/a | 27.7508 | 27.7508 | 25.414 |
| RP-1 | 1F | 2 | 4 | -15.8 | 8.6 | -42.6911 | -50.8633 | -42.5132 | 36.3181 | 35.9111 | n/a | n/a | 32.7132 | 32.7132 | 25.414 |
| RP-1 | 1F | 3 | 4 | -15.8 | 8.6 | -35.214 | -34.5452 | -37.5508 | 25.414 | 25.414 | n/a | n/a | 27.7508 | 27.7508 | 25.414 |
| RP-1 | 1F | 4 | 4 | -15.8 | 8.6 | -42.6911 | -50.8633 | -42.5132 | 38.3701 | 36.9641 | n/a | n/a | 32.7132 | 32.7132 | 25.414 |
| RP-2 | 2A | 1 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-2 | 2A | 2 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 29.1854 | 29.1247 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-2 | 2A | 3 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-2 | 2A | 4 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 29.2316 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-2 | 2B | 1 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 29.4134 | 29.1247 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-2 | 2B | 2 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-2 | 2B | 3 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 29.5356 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-2 | 2B | 4 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-2 | 2C | 1 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-2 | 2C | 2 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 28.1218 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-2 | 2C | 3 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-2 | 2C | 4 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 31.2374 | 29.8314 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-2 | 2D | 1 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 28.1218 | 28.1218 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-2 | 2D | 2 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-2 | 2D | 3 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 31.5414 | 29.9874 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-2 | 2D | 4 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-2 | 2E | 1 | 5 | -16.2 | 8.2 | -35.6754 | -34.3423 | -38.2013 | 25.4754 | 25.4754 | n/a | n/a | 28.0013 | 28.0013 | 25.4754 |
| RP-2 | 2E | 2 | 5 | -16.2 | 8.2 | -35.936 | -34.9248 | -38.3703 | 25.736 | 25.736 | n/a | n/a | 28.1703 | 28.1703 | 25.4754 |
| RP-2 | 2E | 3 | 5 | -16.2 | 8.2 | -35.6754 | -34.3423 | -38.2013 | 25.4754 | 25.4754 | n/a | n/a | 28.0013 | 28.0013 | 25.4754 |
| RP-2 | 2E | 4 | 5 | -16.2 | 8.2 | -35.936 | -34.9248 | -38.3703 | 25.736 | 25.736 | n/a | n/a | 28.1703 | 28.1703 | 25.4754 |
| RP-2 | 2F | 1 | 4 | -15.8 | 8.6 | -35.214 | -34.5452 | -37.5508 | 25.414 | 25.414 | n/a | n/a | 27.7508 | 27.7508 | 25.414 |
| RP-2 | 2F | 2 | 4 | -15.8 | 8.6 | -42.6911 | -50.8633 | -42.5132 | 36.3181 | 35.9111 | n/a | n/a | 32.7132 | 32.7132 | 25.414 |
| RP-2 | 2F | 3 | 4 | -15.8 | 8.6 | -35.214 | -34.5452 | -37.5508 | 25.414 | 25.414 | n/a | n/a | 27.7508 | 27.7508 | 25.414 |
| RP-2 | 2F | 4 | 4 | -15.8 | 8.6 | -42.6911 | -50.8633 | -42.5132 | 38.3701 | 36.9641 | n/a | n/a | 32.7132 | 32.7132 | 25.414 |
| RP-3 | 3A | 1 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-3 | 3A | 2 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 31.8454 | 30.1434 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-3 | 3A | 3 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |
| RP-3 | 3A | 4 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 31.5116 | 28.9956 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-3 | 3B | 1 | 1 | -16.2 | 8.2 | -39.3247 | -49.253 | -38.6473 | 32.1494 | 30.2994 | n/a | n/a | 28.4473 | 28.4473 | 19.8657 |
| RP-3 | 3B | 2 | 1 | -16.2 | 8.2 | -30.0657 | -29.1383 | -32.4762 | 19.8657 | 19.8657 | n/a | n/a | 22.2762 | 22.2762 | 19.8657 |
| RP-3 | 3B | 3 | 1 | -16.2 | 8.2 | -38.3218 | -43.0934 | -39.1112 | 31.8156 | 29.1516 | n/a | n/a | 28.9112 | 28.9112 | 19.8657 |
| RP-3 | 3B | 4 | 1 | -16.2 | 8.2 | -32.6941 | -30.6604 | -35.4192 | 22.4941 | 22.4941 | n/a | n/a | 25.2192 | 25.2192 | 19.8657 |

… (40 more rows and more columns in the original file)

**Sheet: Calc ports**

| Calculation: port settings for all six combinations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds Combinations. Same rules as Port power. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Cable run loss, dB |   | Port setting, dBm |   |   |   |   |   | Power at antenna, dBm |   |   |   |   |
| Read point | Port | Length, ft | LMR-240 | LMR-400 | PA-9<br>LMR-240 | PA-9<br>LMR-400 | PN-12<br>LMR-240 | PN-12<br>LMR-400 | PC-6<br>LMR-240 | PC-6<br>LMR-400 | PA-9<br>LMR-240 | PA-9<br>LMR-400 | PN-12<br>LMR-240 | PN-12<br>LMR-400 | PC-6<br>LMR-240 |
| RP-1 | 1 | 14 | 1.564 | 1.046 | 27.25 | 26.75 | n/a | n/a | 29.75 | 29.25 | 25.686 | 25.704 | n/a | n/a | 28.186 |
| RP-1 | 2 | 11 | 1.336 | 0.929 | 27 | 26.5 | n/a | n/a | 29.5 | 29 | 25.664 | 25.571 | n/a | n/a | 28.164 |
| RP-1 | 3 | 42 | 3.692 | 2.138 | 29.25 | 27.75 | n/a | n/a | 31.75 | 30.25 | 25.558 | 25.612 | n/a | n/a | 28.058 |
| RP-1 | 4 | 38 | 3.388 | 1.982 | 29 | 27.5 | n/a | n/a | 31.5 | 30 | 25.612 | 25.518 | n/a | n/a | 28.112 |
| RP-2 | 1 | 14 | 1.564 | 1.046 | 27.25 | 26.75 | n/a | n/a | 29.75 | 29.25 | 25.686 | 25.704 | n/a | n/a | 28.186 |
| RP-2 | 2 | 11 | 1.336 | 0.929 | 27 | 26.5 | n/a | n/a | 29.5 | 29 | 25.664 | 25.571 | n/a | n/a | 28.164 |
| RP-2 | 3 | 42 | 3.692 | 2.138 | 29.25 | 27.75 | n/a | n/a | 31.75 | 30.25 | 25.558 | 25.612 | n/a | n/a | 28.058 |
| RP-2 | 4 | 38 | 3.388 | 1.982 | 29 | 27.5 | n/a | n/a | 31.5 | 30 | 25.612 | 25.518 | n/a | n/a | 28.112 |
| RP-3 | 1 | 50 | 4.3 | 2.45 | 30 | 28 | n/a | n/a | 32.5 | 30.5 | 25.7 | 25.55 | n/a | n/a | 28.2 |
| RP-3 | 2 | 46 | 3.996 | 2.294 | 29.5 | 28 | n/a | n/a | 32 | 30.5 | 25.504 | 25.706 | n/a | n/a | 28.004 |
| RP-3 | 3 | 72 | 5.972 | 3.308 | 31.5 | 29 | n/a | n/a | 34 | 31.5 | 25.528 | 25.692 | n/a | n/a | 28.028 |
| RP-3 | 4 | 68 | 5.668 | 3.152 | 31.25 | 28.75 | n/a | n/a | 33.75 | 31.25 | 25.582 | 25.598 | n/a | n/a | 28.082 |
| RP-4 | 1 | 9 | 1.184 | 0.851 | 27.25 | 27 | 25.25 | 25 | 30 | 29.75 | 26.066 | 26.149 | 24.066 | 24.149 | 28.816 |
| RP-4 | 2 | 16 | 1.716 | 1.124 | 27.75 | 27.25 | 25.75 | 25.25 | 30.5 | 30 | 26.034 | 26.126 | 24.034 | 24.126 | 28.784 |
| RP-5 | 1 | 12 | 1.412 | 0.968 | 29.5 | 29 | 27.5 | 27 | 32 | 31.75 | 28.088 | 28.032 | 26.088 | 26.032 | 30.588 |
| RP-5 | 2 | 15 | 1.64 | 1.085 | 29.75 | 29 | 27.75 | 27.25 | 32.25 | 31.75 | 28.11 | 27.915 | 26.11 | 26.165 | 30.61 |
| RP-6 | 1 | 8 | 1.108 | 0.812 | 26.25 | 26 | 27.75 | 27.5 | 29 | 28.75 | 25.142 | 25.188 | 26.642 | 26.688 | 27.892 |
| RP-6 | 2 | 14 | 1.564 | 1.046 | 26.75 | 26.25 | 28.25 | 27.75 | 29.5 | 29 | 25.186 | 25.204 | 26.686 | 26.704 | 27.936 |

… (more columns in the original file)

**Sheet: Calc stray**

| Calculation: stray tag margins for all six combinations |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds Combinations. Margin below the most sensitive threshold, dB, at the rounded port setting. |   |   |   |   |   |   |   |   |   |   |   |   |
| Link |   |   |   | Net path gain, dB |   |   | Margin below threshold, dB |   |   |   |   |   |
| Read point | Position | Port | Most sensitive threshold, dBm | PA-9 | PN-12 | PC-6 | PA-9<br>LMR-240 | PA-9<br>LMR-400 | PN-12<br>LMR-240 | PN-12<br>LMR-400 | PC-6<br>LMR-240 | PC-6<br>LMR-400 |
| RP-1 | 1S1 | 1 | -18.1 | -52.0884 | -49.2422 | -55.0446 | 8.3024 | 8.2844 | n/a | n/a | 8.7586 | 8.7406 |
| RP-1 | 1S1 | 2 | -18.1 | -52.114 | -49.2998 | -55.0612 | 8.35 | 8.443 | n/a | n/a | 8.7972 | 8.8902 |
| RP-1 | 1S1 | 3 | -18.1 | -64.4979 | -61.4979 | -67.4979 | 20.8399 | 20.7859 | n/a | n/a | 21.3399 | 21.2859 |
| RP-1 | 1S1 | 4 | -18.1 | -64.5466 | -61.5466 | -67.5466 | 20.8346 | 20.9286 | n/a | n/a | 21.3346 | 21.4286 |
| RP-1 | 1S2 | 1 | -18.1 | -59.6342 | -56.6342 | -54.7699 | 15.8482 | 15.8302 | n/a | n/a | 8.4839 | 8.4659 |
| RP-1 | 1S2 | 2 | -18.1 | -59.6437 | -56.6437 | -54.7766 | 15.8797 | 15.9727 | n/a | n/a | 8.5126 | 8.6056 |
| RP-1 | 1S2 | 3 | -18.1 | -48.4339 | -58.2201 | -47.7969 | 4.7759 | 4.7219 | n/a | n/a | 1.6389 | 1.5849 |
| RP-1 | 1S2 | 4 | -18.1 | -48.4482 | -58.2502 | -47.8067 | 4.7362 | 4.8302 | n/a | n/a | 1.5947 | 1.6887 |
| RP-2 | 2S1 | 1 | -18.1 | -64.4979 | -61.4979 | -67.4979 | 20.7119 | 20.6939 | n/a | n/a | 21.2119 | 21.1939 |
| RP-2 | 2S1 | 2 | -18.1 | -64.5466 | -61.5466 | -67.5466 | 20.7826 | 20.8756 | n/a | n/a | 21.2826 | 21.3756 |
| RP-2 | 2S1 | 3 | -18.1 | -52.0884 | -49.2422 | -55.0446 | 8.4304 | 8.3764 | n/a | n/a | 8.8866 | 8.8326 |
| RP-2 | 2S1 | 4 | -18.1 | -52.114 | -49.2998 | -55.0612 | 8.402 | 8.496 | n/a | n/a | 8.8492 | 8.9432 |
| RP-2 | 2S2 | 1 | -18.1 | -52.0884 | -49.2422 | -55.0446 | 8.3024 | 8.2844 | n/a | n/a | 8.7586 | 8.7406 |
| RP-2 | 2S2 | 2 | -18.1 | -52.114 | -49.2998 | -55.0612 | 8.35 | 8.443 | n/a | n/a | 8.7972 | 8.8902 |
| RP-2 | 2S2 | 3 | -18.1 | -64.4979 | -61.4979 | -67.4979 | 20.8399 | 20.7859 | n/a | n/a | 21.3399 | 21.2859 |
| RP-2 | 2S2 | 4 | -18.1 | -64.5466 | -61.5466 | -67.5466 | 20.8346 | 20.9286 | n/a | n/a | 21.3346 | 21.4286 |
| RP-3 | 3S1 | 1 | -18.1 | -64.4979 | -61.4979 | -67.4979 | 20.6979 | 20.8479 | n/a | n/a | 21.1979 | 21.3479 |
| RP-3 | 3S1 | 2 | -18.1 | -64.5466 | -61.5466 | -67.5466 | 20.9426 | 20.7406 | n/a | n/a | 21.4426 | 21.2406 |
| RP-3 | 3S1 | 3 | -18.1 | -52.0884 | -49.2422 | -55.0446 | 8.4604 | 8.2964 | n/a | n/a | 8.9166 | 8.7526 |
| RP-3 | 3S1 | 4 | -18.1 | -52.114 | -49.2998 | -55.0612 | 8.432 | 8.416 | n/a | n/a | 8.8792 | 8.8632 |
| RP-3 | 3S2 | 1 | -18.1 | -48.4339 | -58.2201 | -47.7969 | 4.6339 | 4.7839 | n/a | n/a | 1.4969 | 1.6469 |
| RP-3 | 3S2 | 2 | -18.1 | -48.4482 | -58.2502 | -47.8067 | 4.8442 | 4.6422 | n/a | n/a | 1.7027 | 1.5007 |
| RP-3 | 3S2 | 3 | -18.1 | -59.6342 | -56.6342 | -54.7699 | 16.0062 | 15.8422 | n/a | n/a | 8.6419 | 8.4779 |
| RP-3 | 3S2 | 4 | -18.1 | -59.6437 | -56.6437 | -54.7766 | 15.9617 | 15.9457 | n/a | n/a | 8.5946 | 8.5786 |
| RP-4 | 4S1 | 1 | -18.1 | -54.1844 | -51.1844 | -57.1844 | 10.0184 | 9.9354 | 9.0184 | 8.9354 | 10.2684 | 10.1854 |
| RP-4 | 4S1 | 2 | -18.1 | -62.3394 | -70.0322 | -60.3359 | 18.2054 | 18.1134 | 27.8982 | 27.8062 | 13.4519 | 13.3599 |
| RP-4 | 4S2 | 1 | -14.1 | -44.1825 | -49.2904 | -40.7893 | 4.0165 | 3.9335 | 11.1244 | 11.0414 | -2.1267 | -2.2097 |
| RP-4 | 4S2 | 2 | -14.1 | -40.9171 | -50.5263 | -39.9438 | 0.7831 | 0.6911 | 12.3923 | 12.3003 | -2.9402 | -3.0322 |
| RP-5 | 5S1 | 1 | -18.1 | -51.1806 | -55.9454 | -47.6029 | 4.9926 | 5.0486 | 11.7574 | 11.8134 | -1.0851 | -1.2791 |
| RP-5 | 5S1 | 2 | -18.1 | -51.1806 | -55.9454 | -47.6029 | 4.9706 | 5.1656 | 11.7354 | 11.6804 | -1.1071 | -1.1621 |
| RP-5 | 5S2 | 1 | -18.1 | -49.812 | -46.9443 | -52.7743 | 3.624 | 3.68 | 2.7563 | 2.8123 | 4.0863 | 3.8923 |
| RP-5 | 5S2 | 2 | -18.1 | -49.812 | -46.9443 | -52.7743 | 3.602 | 3.797 | 2.7343 | 2.6793 | 4.0643 | 4.0093 |
| RP-6 | 6S1 | 1 | -13.9 | -46.2947 | -43.2947 | -49.2947 | 7.2527 | 7.2067 | 2.7527 | 2.7067 | 7.5027 | 7.4567 |
| RP-6 | 6S1 | 2 | -13.9 | -60.6148 | -57.6148 | -63.6148 | 21.5288 | 21.5108 | 17.0288 | 17.0108 | 21.7788 | 21.7608 |
| RP-6 | 6S2 | 1 | -13.9 | -53.9945 | -56.4959 | -49.2001 | 14.9525 | 14.9065 | 15.9539 | 15.9079 | 7.4081 | 7.3621 |
| RP-6 | 6S2 | 2 | -13.9 | -53.9945 | -56.4959 | -49.2001 | 14.9085 | 14.8905 | 15.9099 | 15.8919 | 7.3641 | 7.3461 |

… (4 more sheets in the original file: Survey, Parts and rules, Bench data, Notes)
