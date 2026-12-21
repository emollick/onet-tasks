# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PDS-07\_SAT-2\_Plant\_Data\_Sheet.pdf

[Open the file](inputs/PDS-07_SAT-2_Plant_Data_Sheet.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
PDS-07 rev 4
Page 1
ARDMOOR INDUSTRIAL GASES   SAT-2 San Antonio
Plant Data Sheet PDS-07, rev 4    Product measurement, storage and reporting    Effective March 2, 2026    Owner: R. Cooper
1. Conversions (gas at 70 °F and 14.7 psia)
Product
MSCF per ton
lb per gal liquid
LOX
24.160
9.527
LIN
27.605
6.745
LAR
19.342
11.630
Tons are short tons, 2,000 lb.
2. Storage
Tank
Product
Level gauge
Minimum inventory, tons
Unaccounted allowance, tons/day
Basis for minimum
T-502
LOX
LI-502
550
2.5
36 h GOX backup plus hospital reserve
T-602
LIN
LI-602
650
4.0
36 h GAN backup plus cooldown
T-702
LAR
LI-702
60
0.8
Heel plus two loads
3. Strapping tables (liquid tons at gauge reading, inches of water column). Interpolate between points.
in WC
T-502 LOX
T-602 LIN
T-702 LAR
0
0.0
0.0
0.0
20
59.5
88.3
12.0
40
121.3
179.9
24.6
60
183.6
272.4
37.4
80
246.1
365.1
50.2
100
308.7
457.9
63.0
120
371.3
550.7
75.8
140
433.9
643.5
88.6
160
496.4
736.3
101.4
180
559.0
829.1
114.2
200
621.6
921.9
127.0
220
684.2
1,014.7
139.9
240
746.8
1,107.5
152.7
260
809.3
1,200.3
165.5
280
871.9
1,293.1
178.3
300
934.5
1,385.9
191.1
320
997.1
1,478.7
203.9
340
1,059.7
1,571.5
216.7
360
1,122.2
1,664.3
229.6
380
1,184.8
1,757.1
242.4
400
1,247.4
1,849.9
255.2
420
1,310.0
full
268.0
440
1,372.6
full
280.8
460
1,435.1
full
293.6
480
1,497.7
full
306.4

--- page 2 of 2 ---
PDS-07 rev 4
Page 2
4. Meters and instruments
Tag
Service
Notes
FQ-501, 601
LOX and LIN make to storage
Totalizer in MSCF gas equivalent. 7 digits, rolls over at 9,999,999.
FQ-701
LAR make to storage
Totalizer in gallons of liquid.
FQ-301, 401
C-301 GOX and C-401 GAN compressor
discharge
MSCF.
FQ-311, 421, 422
Customer custody meters
MSCF. Proved quarterly.
FQ-312, 412
Header vents
MSCF.
FT/FQ-555
E-555 LOX vaporizer outlet
Span 0 to 600 MSCFH. Low-flow cutoff at 5% of span: below 30 MSCFH the
transmitter reads zero and the totalizer does not count.
FT/FQ-655
E-655 LIN vaporizer outlet
Span 0 to 800 MSCFH. Low-flow cutoff at 5% of span: below 40 MSCFH the
transmitter reads zero and the totalizer does not count.
FV-555, FV-655
Liquid feed valves to E-555 and E-655
Fail open. Open on low header pressure. Manual blocks HV-554 and HV-654
upstream, car-sealed open. No position switch on either valve: ZI shows
controller output.
TI-554, TI-654
Liquid inlet line, between feed valve and
vaporizer
Sits at or a little above ambient when the vaporizer is out of service.
BI-655
E-655 water bath burner firing rate
Standby firing to hold bath temperature is 3 to 5%.
5. Gas day, gauging and scale tickets
• Gas day runs 06:00 to 06:00 and takes the date it starts on. Tank gauges and totalizers are read at 06:00.
• A load belongs to the gas day of its ScaleOut time. The rack is held 05:45 to 06:30 for gauging and shift relief.
• The scale system exports by calendar date, so an export starts at midnight and runs past the last gauge.
• Net weight on the ticket is the custody quantity for all liquid movements.
MoveCode
Meaning
Effect on tank
SAL
Customer load
Out
XFR
Interplant load to another Ardmoor plant
Out
RET
Customer load brought back and returned to tank
In
RCV
Interplant load received
In
VOID
Cancelled ticket, no product moved on it
None
6. Weekly Product Disposition Report basis
• Book closing = opening gauge + make + receipts and returns − truck loads − metered vaporization.
• Unaccounted = book closing − gauge closing. Positive is a loss. Boil-off and loading losses sit in this line.
• Header difference = compressor discharge + metered vaporization − customer deliveries − vent. Either header outside ±1.0% of supply in
a gas day is an exception.
• Truck demand = SAL + XFR − RET. A returned load still counts as a load loaded.
• Days of cover = (closing gauge − minimum inventory) ÷ average daily truck demand for the week.
• Peak pipeline demand is the highest 2-hour log reading of the customer meters, summed per header.
• Forward look: planned make and loads from the Supply Planning weekly plan. Vaporized backup = nomination × backup hours ÷ 24.
Expected loss each day = average unaccounted of the last three gas days, carried flat until the cause of any exception is fixed.
• Exceptions: any day outside an allowance, with the quantity, the start, and what the logs show. Also trips, curtailments, backup runs,
off-spec periods and returned loads.
```

## SAT-2\_Operator\_Logs\_GD\_Oct12-18.xlsx

[Open the file](inputs/SAT-2_Operator_Logs_GD_Oct12-18.xlsx) · Excel workbook, 39 KB

**Sheet: Mon 10-12**

| ARDMOOR INDUSTRIAL GASES   SAT-2 SAN ANTONIO |   |   |   |   |   |   |   | Gas day: Mon Oct 12, 2026  06:00 to 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator Daily Log Sheet   Form OPS-114 rev 6 |   |   |   |   |   |   |   | Days: L. Diaz    Nights: A. Alexander |   |   |   |   |   |   |
| TAG | SERVICE | UNITS | 08:00 | 10:00 | 12:00 | 14:00 | 16:00 | 18:00 | 20:00 | 22:00 | 00:00 | 02:00 | 04:00 | 06:00 |
| AIR / COLD BOX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-101 | MAC air flow | MSCFH | 2460 | 2465 | 2452 | 2468 | 2474 | 2471 | 2468 | 2464 | 2443 | 2463 | 2474 | 2474 |
| PI-102 | MAC disch press | psig | 82.2 | 82.4 | 82.3 | 82.4 | 82.6 | 82.3 | 82.4 | 82.1 | 82.4 | 82.1 | 82 | 82.2 |
| II-101 | MAC motor | amps | 610 | 612 | 615 | 620 | 618 | 622 | 616 | 612 | 607 | 604 | 605 | 602 |
| TI-105 | Ambient | °F | 69 | 74 | 80 | 85 | 85 | 83 | 78 | 72 | 67 | 64 | 63 | 64 |
| AI-210 | GOX purity | % O2 | 99.63 | 99.62 | 99.64 | 99.6 | 99.63 | 99.59 | 99.62 | 99.61 | 99.63 | 99.61 | 99.64 | 99.58 |
| AI-220 | GAN O2 | ppm | 0.9 | 0.9 | 0.8 | 0.9 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.9 | 0.9 | 0.9 |
| AI-230 | LAR O2 | ppm | 1.2 | 1.5 | 1.3 | 1.5 | 1.5 | 1.3 | 1.4 | 1.3 | 1.2 | 1.5 | 1.4 | 1.3 |
| LIQUEFIER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| II-601 | C-601 recycle comp | amps | 420 | 416 | 416 | 412 | 417 | 423 | 419 | 418 | 419 | 419 | 417 | 418 |
| FI-501 | LOX to T-502 | MSCFH | 186 | 187 | 189 | 190 | 189 | 190 | 190 | 191 | 191 | 188 | 189 | 187 |
| FI-601 | LIN to T-602 | MSCFH | 262 | 260 | 262 | 262 | 259 | 262 | 264 | 262 | 263 | 268 | 268 | 267 |
| STORAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LI-502 | LOX tank T-502 | in WC | 327.9 | 332.8 | 330.8 | 328.9 | 328.2 | 332 | 330.2 | 328.4 | 326.6 | 324.7 | 322.8 | 327.7 |
| PI-502 | T-502 press | psig | 0.82 | 0.82 | 0.82 | 0.84 | 0.81 | 0.83 | 0.82 | 0.86 | 0.83 | 0.85 | 0.81 | 0.84 |
| LI-602 | LIN tank T-602 | in WC | 286.7 | 286.5 | 286.3 | 286.1 | 286 | 285.8 | 285.6 | 285.4 | 285.2 | 281 | 282.4 | 285.1 |
| PI-602 | T-602 press | psig | 0.9 | 0.92 | 0.91 | 0.91 | 0.92 | 0.91 | 0.86 | 0.93 | 0.9 | 0.9 | 0.9 | 0.91 |
| LI-702 | LAR tank T-702 | in WC | 280.7 | 283.5 | 286.4 | 289.3 | 292.1 | 295 | 297.8 | 266.6 | 269.5 | 272.4 | 275.4 | 278.3 |
| PI-702 | T-702 press | psig | 1.08 | 1.08 | 1.13 | 1.12 | 1.11 | 1.1 | 1.07 | 1.07 | 1.1 | 1.11 | 1.12 | 1.05 |
| GOX PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-301 | C-301 discharge | MSCFH | 290 | 299 | 321 | 319 | 264 | 266 | 300 | 303 | 283 | 296 | 301 | 294 |
| PI-310 | GOX header | psig | 249.6 | 251.5 | 249.8 | 249.6 | 250 | 250.6 | 250.5 | 249.1 | 249.6 | 250.4 | 249.4 | 250.2 |
| FI-311 | Mission Bar Mill mtr | MSCFH | 290 | 299 | 321 | 318 | 263 | 265 | 300 | 302 | 283 | 295 | 300 | 293 |
| FI-312 | GOX vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-555 | LOX vaporizer E-555 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-554 | E-555 inlet line | °F | 73 | 77 | 85 | 91 | 90 | 88 | 85 | 79 | 72 | 69 | 69 | 72 |
| GAN PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-401 | C-401 discharge | MSCFH | 479 | 482 | 488 | 486 | 480 | 484 | 473 | 471 | 475 | 483 | 474 | 473 |
| TI-403 | C-401 3rd stg disch | °F | 298 | 300 | 302 | 306 | 306 | 307 | 303 | 309 | 313 | 317 | 321 | 326 |
| VI-401 | C-401 vibration | mils | 1.31 | 1.36 | 1.34 | 1.43 | 1.37 | 1.41 | 1.29 | 1.36 | 1.38 | 1.41 | 1.4 | 1.42 |
| PI-410 | GAN header | psig | 134.9 | 135.3 | 134.4 | 134.7 | 134.3 | 135 | 134.8 | 135.1 | 134.9 | 135.2 | 134.5 | 134.6 |
| FI-421 | Leon Creek Semi mtr | MSCFH | 297 | 297 | 300 | 301 | 299 | 300 | 304 | 306 | 304 | 306 | 302 | 307 |
| FI-422 | Applewhite Tire mtr | MSCFH | 181 | 184 | 187 | 184 | 180 | 183 | 168 | 163 | 170 | 175 | 170 | 167 |
| FI-412 | GAN vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-655 | LIN vaporizer E-655 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZI-655 | FV-655 output | % open | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-654 | E-655 inlet line | °F | 77 | 81 | 87 | 92 | 90 | 89 | 85 | 79 | 73 | 71 | 69 | 70 |
| BI-655 | E-655 bath burner firing | % | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 4 | 5 |
| TOTALIZERS | SERVICE | UNITS | 06:00 | 18:00 | 06:00 next |   |   | TANK GAUGES (in WC) |   |   | 06:00 | 18:00 | 06:00 next |   |
| FQ-501 | LOX to T-502 | MSCF | 6215939 | 6218201 | 6220471 |   |   | LI-502  T-502 LOX |   |   | 329.8 | 332 | 327.7 |   |
| FQ-601 | LIN to T-602 | MSCF | 9958120 | 9961251 | 9964430 |   |   | LI-602  T-602 LIN |   |   | 286.9 | 285.8 | 285.1 |   |
| FQ-701 | LAR to T-702 | gal | 445535 | 447459 | 449426 |   |   | LI-702  T-702 LAR |   |   | 277.9 | 295 | 278.3 |   |
| FQ-301 | C-301 GOX discharge | MSCF | 7753088 | 7756600 | 7760168 |   |   |   |   |   |   |   |   |   |
| FQ-555 | LOX vaporizer E-555 | MSCF | 20418 | 20418 | 20418 |   |   |   |   |   |   |   |   |   |
| FQ-311 | Mission Bar Mill | MSCF | 7706869 | 7710376 | 7713938 |   |   |   |   |   |   |   |   |   |
| FQ-312 | GOX vent | MSCF | 48210 | 48210 | 48210 |   |   |   |   |   |   |   |   |   |
| FQ-401 | C-401 GAN discharge | MSCF | 5320241 | 5326031 | 5331747 |   |   |   |   |   |   |   |   |   |
| FQ-655 | LIN vaporizer E-655 | MSCF | 96352 | 96352 | 96352 |   |   |   |   |   |   |   |   |   |
| FQ-421 | Leon Creek Semiconductor | MSCF | 3428193 | 3431772 | 3435428 |   |   |   |   |   |   |   |   |   |
| FQ-422 | Applewhite Tire &amp; Rubber | MSCF | 1889071 | 1891266 | 1893312 |   |   |   |   |   |   |   |   |   |
| FQ-412 | GAN vent | MSCF | 71644 | 71644 | 71644 |   |   |   |   |   |   |   |   |   |
| REMARKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 06:10 | Relieved A.A. Plant steady, all units on line. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 09:30 | LAR sample pulled, sent to lab. OK. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13:15 | Swapped CW pump B to A for PM. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21:40 | C-401 3rd stage disch temp drifting up, opened CW to intercooler a turn. Watching. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 04:30 | C-401 TI-403 still climbing slow. Passed to days. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tue 10-13**

| ARDMOOR INDUSTRIAL GASES   SAT-2 SAN ANTONIO |   |   |   |   |   |   |   | Gas day: Tue Oct 13, 2026  06:00 to 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator Daily Log Sheet   Form OPS-114 rev 6 |   |   |   |   |   |   |   | Days: L. Diaz    Nights: A. Alexander |   |   |   |   |   |   |
| TAG | SERVICE | UNITS | 08:00 | 10:00 | 12:00 | 14:00 | 16:00 | 18:00 | 20:00 | 22:00 | 00:00 | 02:00 | 04:00 | 06:00 |
| AIR / COLD BOX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-101 | MAC air flow | MSCFH | 2472 | 2467 | 2474 | 2474 | 2471 | 2458 | 2451 | 2434 | 2476 | 2475 | 2453 | 2469 |
| PI-102 | MAC disch press | psig | 82.7 | 82.4 | 82.2 | 82.6 | 82.7 | 82.1 | 82.1 | 82.6 | 82.6 | 82.2 | 82.1 | 82.7 |
| II-101 | MAC motor | amps | 609 | 608 | 619 | 623 | 623 | 620 | 617 | 610 | 610 | 605 | 603 | 610 |
| TI-105 | Ambient | °F | 69 | 73 | 79 | 84 | 86 | 84 | 79 | 73 | 68 | 65 | 63 | 64 |
| AI-210 | GOX purity | % O2 | 99.65 | 99.61 | 99.61 | 99.61 | 99.62 | 99.65 | 99.59 | 99.61 | 99.64 | 99.6 | 99.64 | 99.63 |
| AI-220 | GAN O2 | ppm | 1 | 0.9 | 0.8 | 0.8 | 1.1 | 0.9 | 0.9 | 0.9 | 0.9 | 1 | 1 | 0.9 |
| AI-230 | LAR O2 | ppm | 1.3 | 1.5 | 1.5 | 1.4 | 1.5 | 1.4 | 1.6 | 1.5 | 1.2 | 1.3 | 1.3 | 1.6 |
| LIQUEFIER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| II-601 | C-601 recycle comp | amps | 417 | 416 | 417 | 416 | 419 | 415 | 418 | 416 | 418 | 417 | 417 | 418 |
| FI-501 | LOX to T-502 | MSCFH | 186 | 188 | 187 | 186 | 190 | 191 | 189 | 189 | 191 | 192 | 192 | 191 |
| FI-601 | LIN to T-602 | MSCFH | 267 | 266 | 267 | 266 | 267 | 271 | 269 | 271 | 268 | 268 | 266 | 268 |
| STORAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LI-502 | LOX tank T-502 | in WC | 331.4 | 330.6 | 328.9 | 327 | 325.1 | 323.3 | 321.6 | 326.5 | 324.7 | 322.8 | 321 | 326 |
| PI-502 | T-502 press | psig | 0.81 | 0.81 | 0.81 | 0.84 | 0.82 | 0.82 | 0.81 | 0.83 | 0.83 | 0.81 | 0.82 | 0.82 |
| LI-602 | LIN tank T-602 | in WC | 286.4 | 284.8 | 284.8 | 284.8 | 278.5 | 271 | 265 | 262.7 | 264.6 | 264.3 | 264 | 263.7 |
| PI-602 | T-602 press | psig | 0.88 | 0.92 | 0.91 | 0.89 | 0.9 | 0.91 | 0.88 | 0.9 | 0.89 | 0.9 | 0.91 | 0.95 |
| LI-702 | LAR tank T-702 | in WC | 281.3 | 284.3 | 287.2 | 290.1 | 259 | 261.9 | 264.8 | 234 | 236.9 | NR | 242.8 | 245.7 |
| PI-702 | T-702 press | psig | 1.07 | 1.12 | 1.09 | 1.02 | 1.07 | 1.17 | 1.06 | 1.05 | 1.09 | 1.11 | 1.16 | 1.11 |
| GOX PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-301 | C-301 discharge | MSCFH | 321 | 295 | 263 | 301 | 284 | 284 | 290 | 291 | 300 | 298 | 290 | 303 |
| PI-310 | GOX header | psig | 249.9 | 248.9 | 249.7 | 251 | 248.9 | 248.6 | 249.8 | 250 | 251 | 249.4 | 252.8 | 249.9 |
| FI-311 | Mission Bar Mill mtr | MSCFH | 320 | 295 | 263 | 300 | 283 | 283 | 289 | 291 | 299 | 298 | 290 | 302 |
| FI-312 | GOX vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-555 | LOX vaporizer E-555 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-554 | E-555 inlet line | °F | 75 | 82 | 87 | 90 | 91 | 88 | 83 | 79 | 72 | 68 | 69 | 70 |
| GAN PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-401 | C-401 discharge | MSCFH | 490 | 489 | 481 | 480 | 0 | 0 | 452 | 454 | 459 | 459 | 459 | 461 |
| TI-403 | C-401 3rd stg disch | °F | 331 | 338 | 346 | 351 | DOWN | DOWN | 305 | 301 | 299 | 299 | 298 | 300 |
| VI-401 | C-401 vibration | mils | 1.5 | 1.6 | 1.63 | 1.71 | DOWN | DOWN | 1.3 | 1.27 | 1.3 | 1.35 | 1.36 | 1.38 |
| PI-410 | GAN header | psig | 135.8 | 135.8 | 134.5 | 134.8 | 131.4 | 131.2 | 135.8 | 134.6 | 135.4 | 135.1 | 134.5 | 135.1 |
| FI-421 | Leon Creek Semi mtr | MSCFH | 305 | 304 | 301 | 299 | 299 | 303 | 301 | 303 | 308 | 309 | 305 | 307 |
| FI-422 | Applewhite Tire mtr | MSCFH | 185 | 185 | 180 | 181 | 184 | 181 | 166 | 166 | 166 | 166 | 170 | 169 |
| FI-412 | GAN vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-655 | LIN vaporizer E-655 | MSCFH | 0 | 0 | 0 | 0 | 484 | 484 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZI-655 | FV-655 output | % open | 0 | 0 | 0 | 0 | 61 | 61 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-654 | E-655 inlet line | °F | 74 | 79 | 86 | 90 | -311 | -311 | -301 | -304 | -303 | -305 | -305 | -298 |
| BI-655 | E-655 bath burner firing | % | 5 | 5 | 5 | 4 | 88 | 88 | 14 | 13 | 13 | 13 | 12 | 15 |
| TOTALIZERS | SERVICE | UNITS | 06:00 | 18:00 | 06:00 next |   |   | TANK GAUGES (in WC) |   |   | 06:00 | 18:00 | 06:00 next |   |
| FQ-501 | LOX to T-502 | MSCF | 6220471 | 6222720 | 6225012 |   |   | LI-502  T-502 LOX |   |   | 327.7 | 323.3 | 326 |   |
| FQ-601 | LIN to T-602 | MSCF | 9964430 | 9967636 | 9970861 |   |   | LI-602  T-602 LIN |   |   | 285.1 | 271 | 263.7 |   |
| FQ-701 | LAR to T-702 | gal | 449426 | 451389 | 453348 |   |   | LI-702  T-702 LAR |   |   | 278.3 | 261.9 | 245.7 |   |
| FQ-301 | C-301 GOX discharge | MSCF | 7760168 | 7763613 | 7767176 |   |   |   |   |   |   |   |   |   |
| FQ-555 | LOX vaporizer E-555 | MSCF | 20418 | 20418 | 20418 |   |   |   |   |   |   |   |   |   |
| FQ-311 | Mission Bar Mill | MSCF | 7713938 | 7717378 | 7720935 |   |   |   |   |   |   |   |   |   |
| FQ-312 | GOX vent | MSCF | 48210 | 48210 | 48210 |   |   |   |   |   |   |   |   |   |
| FQ-401 | C-401 GAN discharge | MSCF | 5331747 | 5335783 | 5340661 |   |   |   |   |   |   |   |   |   |
| FQ-655 | LIN vaporizer E-655 | MSCF | 96352 | 98118 | 98875 |   |   |   |   |   |   |   |   |   |
| FQ-421 | Leon Creek Semiconductor | MSCF | 3435428 | 3439058 | 3442718 |   |   |   |   |   |   |   |   |   |
| FQ-422 | Applewhite Tire &amp; Rubber | MSCF | 1893312 | 1895482 | 1897492 |   |   |   |   |   |   |   |   |   |
| FQ-412 | GAN vent | MSCF | 71644 | 71644 | 71769 |   |   |   |   |   |   |   |   |   |
| REMARKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 08:00 | C-401 3rd stg temp 330 and still going up. Work request already in for intercooler strainer. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14:20 | C-401 TRIPPED on high 3rd stg disch temp. FV-655 opened on header press, E-655 carrying both GAN customers. Header dipped to 127, recovered. Customers notified. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17:00 | CW strainer on C-401 intercooler pulled, packed with scale. Cleaned and back in. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19:00 | C-401 restarted, venting for purity. E-655 still carrying header. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19:35 | C-401 on spec, vent shut, loaded to header. FV-655 closed to 0%. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Wed 10-14**

| ARDMOOR INDUSTRIAL GASES   SAT-2 SAN ANTONIO |   |   |   |   |   |   |   | Gas day: Wed Oct 14, 2026  06:00 to 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator Daily Log Sheet   Form OPS-114 rev 6 |   |   |   |   |   |   |   | Days: A. Tidwell    Nights: D. Kennedy |   |   |   |   |   |   |
| TAG | SERVICE | UNITS | 08:00 | 10:00 | 12:00 | 14:00 | 16:00 | 18:00 | 20:00 | 22:00 | 00:00 | 02:00 | 04:00 | 06:00 |
| AIR / COLD BOX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-101 | MAC air flow | MSCFH | 2485 | 2463 | 2469 | 2460 | 2472 | 2466 | 2456 | 2472 | 2470 | 2451 | 2454 | 2454 |
| PI-102 | MAC disch press | psig | 82.3 | 82.6 | 82.3 | 82.3 | 81.9 | 82.5 | 82.4 | 82.2 | 82.5 | 81.8 | 82.2 | 83 |
| II-101 | MAC motor | amps | 607 | 616 | 619 | 624 | 621 | 623 | 622 | 616 | 608 | 605 | 605 | 607 |
| TI-105 | Ambient | °F | 68 | 75 | 81 | 85 | 87 | 84 | 81 | 77 | 71 | 67 | 64 | 65 |
| AI-210 | GOX purity | % O2 | 99.62 | 99.63 | 99.63 | 99.63 | 99.63 | 99.67 | 99.63 | 99.62 | 99.6 | 99.57 | 99.67 | 99.61 |
| AI-220 | GAN O2 | ppm | 0.9 | 0.8 | 0.9 | 0.9 | 1 | 0.9 | 0.8 | 0.8 | 0.9 | 0.8 | 0.8 | 0.9 |
| AI-230 | LAR O2 | ppm | 1.4 | 1.3 | 1.7 | 1.3 | 1.5 | 1.2 | 1.6 | 1.3 | 1.4 | 1.3 | 1.3 | 1.3 |
| LIQUEFIER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| II-601 | C-601 recycle comp | amps | 415 | 414 | 417 | 416 | 418 | 415 | 420 | 417 | 418 | 418 | 417 | 417 |
| FI-501 | LOX to T-502 | MSCFH | 190 | 190 | 190 | 189 | 186 | 185 | 186 | 185 | 188 | 188 | 192 | 192 |
| FI-601 | LIN to T-602 | MSCFH | 273 | 270 | 272 | 270 | 271 | 270 | 270 | 269 | 268 | 266 | 265 | 262 |
| STORAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LI-502 | LOX tank T-502 | in WC | 329.9 | 323.6 | 327.5 | 325.7 | 323.7 | 328.6 | 326.7 | 324.7 | 322.8 | 323.2 | 319.1 | 324.2 |
| PI-502 | T-502 press | psig | 0.83 | 0.78 | 0.81 | 0.81 | 0.83 | 0.81 | 0.82 | 0.83 | 0.84 | 0.83 | 0.85 | 0.83 |
| LI-602 | LIN tank T-602 | in WC | 263.5 | 263.2 | 262.9 | 262.6 | 260.1 | 257.7 | 259.5 | 257.2 | 256.8 | 256.4 | 251.8 | 255.6 |
| PI-602 | T-602 press | psig | 0.9 | 0.91 | 0.91 | 0.93 | 0.89 | 0.9 | 0.89 | 0.93 | 0.89 | 0.88 | 0.88 | 0.93 |
| LI-702 | LAR tank T-702 | in WC | 248.6 | 251.4 | 237.4 | 223.4 | 226.3 | 229.1 | 232 | 234.9 | 237.7 | 240.6 | 243.4 | 246.2 |
| PI-702 | T-702 press | psig | 1.09 | 1.08 | 1.07 | 1.11 | 1.13 | 1.09 | 1.1 | 1.1 | 1.08 | 1.07 | 1.12 | 1.13 |
| GOX PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-301 | C-301 discharge | MSCFH | 256 | 281 | 281 | 298 | 283 | 284 | 292 | 298 | 291 | 278 | 308 | 309 |
| PI-310 | GOX header | psig | 249.5 | 251.1 | 251.9 | 250.9 | 250.9 | 249.3 | 249.5 | 250.3 | 251.1 | 249 | 251 | 249.9 |
| FI-311 | Mission Bar Mill mtr | MSCFH | 232 | 256 | 256 | 298 | 283 | 283 | 292 | 297 | 290 | 277 | 307 | 308 |
| FI-312 | GOX vent | MSCFH | 24 | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-555 | LOX vaporizer E-555 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-554 | E-555 inlet line | °F | 74 | 81 | 87 | 90 | 93 | 92 | 89 | 84 | 78 | 74 | 71 | 71 |
| GAN PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-401 | C-401 discharge | MSCFH | 472 | 471 | 467 | 465 | 467 | 470 | 454 | 456 | 456 | 455 | 460 | 459 |
| TI-403 | C-401 3rd stg disch | °F | 301 | 303 | 304 | 304 | 306 | 306 | 307 | 304 | 302 | 299 | 299 | 299 |
| VI-401 | C-401 vibration | mils | 1.38 | 1.34 | 1.34 | 1.4 | 1.39 | 1.35 | 1.34 | 1.38 | 1.4 | 1.37 | 1.36 | 1.38 |
| PI-410 | GAN header | psig | 134.3 | 134.2 | 135.8 | 135.8 | 134.1 | 134.7 | 134.8 | 134.6 | 134.7 | 135.5 | 135.7 | 135.6 |
| FI-421 | Leon Creek Semi mtr | MSCFH | 305 | 306 | 304 | 301 | 300 | 300 | 297 | 300 | 298 | 300 | 300 | 297 |
| FI-422 | Applewhite Tire mtr | MSCFH | 182 | 180 | 178 | 179 | 182 | 185 | 172 | 171 | 173 | 169 | 175 | 177 |
| FI-412 | GAN vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-655 | LIN vaporizer E-655 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZI-655 | FV-655 output | % open | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-654 | E-655 inlet line | °F | -294 | -299 | -296 | -300 | -293 | -295 | -297 | -298 | -303 | -307 | -302 | -300 |
| BI-655 | E-655 bath burner firing | % | 13 | 12 | 14 | 11 | 12 | 13 | 15 | 14 | 13 | 12 | 13 | 12 |
| TOTALIZERS | SERVICE | UNITS | 06:00 | 18:00 | 06:00 next |   |   | TANK GAUGES (in WC) |   |   | 06:00 | 18:00 | 06:00 next |   |
| FQ-501 | LOX to T-502 | MSCF | 6225012 | 6227279 | 6229537 |   |   | LI-502  T-502 LOX |   |   | 326 | 328.6 | 324.2 |   |
| FQ-601 | LIN to T-602 | MSCF | 9970861 | 9974114 | 9977320 |   |   | LI-602  T-602 LIN |   |   | 263.7 | 257.7 | 255.6 |   |
| FQ-701 | LAR to T-702 | gal | 453348 | 455285 | 457203 |   |   | LI-702  T-702 LAR |   |   | 245.7 | 229.1 | 246.2 |   |
| FQ-301 | C-301 GOX discharge | MSCF | 7767176 | 7770550 | 7774096 |   |   |   |   |   |   |   |   |   |
| FQ-555 | LOX vaporizer E-555 | MSCF | 20418 | 20418 | 20418 |   |   |   |   |   |   |   |   |   |
| FQ-311 | Mission Bar Mill | MSCF | 7720935 | 7724166 | 7727706 |   |   |   |   |   |   |   |   |   |
| FQ-312 | GOX vent | MSCF | 48210 | 48346 | 48346 |   |   |   |   |   |   |   |   |   |
| FQ-401 | C-401 GAN discharge | MSCF | 5340661 | 5346261 | 5351757 |   |   |   |   |   |   |   |   |   |
| FQ-655 | LIN vaporizer E-655 | MSCF | 98875 | 98875 | 98875 |   |   |   |   |   |   |   |   |   |
| FQ-421 | Leon Creek Semiconductor | MSCF | 3442718 | 3446354 | 3449943 |   |   |   |   |   |   |   |   |   |
| FQ-422 | Applewhite Tire &amp; Rubber | MSCF | 1897492 | 1899635 | 1901719 |   |   |   |   |   |   |   |   |   |
| FQ-412 | GAN vent | MSCF | 71769 | 71769 | 71769 |   |   |   |   |   |   |   |   |   |
| REMARKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 07:10 | Cracked GOX vent, mill down for roll change, header running high. (AT) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10:45 | Frost on E-655 inlet line downstream of FV-655. Output shows 0%. (AT) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12:50 | GOX vent shut, mill back up. (AT) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22:15 | Walked tank farm. T-602 reliefs seated, no plume at vent stack, no frost at pump seals or rack hoses. (DK) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 02:00 | E-655 burner firing, unit not in service. (DK) |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Thu 10-15**

| ARDMOOR INDUSTRIAL GASES   SAT-2 SAN ANTONIO |   |   |   |   |   |   |   | Gas day: Thu Oct 15, 2026  06:00 to 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator Daily Log Sheet   Form OPS-114 rev 6 |   |   |   |   |   |   |   | Days: A. Tidwell    Nights: D. Kennedy |   |   |   |   |   |   |
| TAG | SERVICE | UNITS | 08:00 | 10:00 | 12:00 | 14:00 | 16:00 | 18:00 | 20:00 | 22:00 | 00:00 | 02:00 | 04:00 | 06:00 |
| AIR / COLD BOX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-101 | MAC air flow | MSCFH | 2471 | 2452 | 2469 | 2458 | 2467 | 2463 | 2452 | 2457 | 2461 | 2456 | 2452 | 2451 |
| PI-102 | MAC disch press | psig | 82.2 | 82.8 | 82.4 | 82.2 | 83.3 | 82.5 | 82.9 | 82.3 | 82.5 | 82.6 | 82.3 | 82.5 |
| II-101 | MAC motor | amps | 612 | 615 | 616 | 619 | 623 | 620 | 615 | 612 | 608 | 608 | 606 | 607 |
| TI-105 | Ambient | °F | 70 | 76 | 80 | 83 | 86 | 85 | 81 | 75 | 69 | 65 | 64 | 66 |
| AI-210 | GOX purity | % O2 | 99.65 | 99.59 | 99.6 | 99.62 | 99.61 | 99.62 | 99.6 | 99.65 | 99.65 | 99.62 | 99.6 | 99.61 |
| AI-220 | GAN O2 | ppm | 0.9 | 0.9 | 0.8 | 0.9 | 1 | 0.8 | 0.9 | 0.9 | 0.8 | 0.9 | 0.9 | 0.9 |
| AI-230 | LAR O2 | ppm | 1.5 | OFF | OFF | OFF | 1.4 | 1.5 | 1.3 | 1.3 | 1.4 | 1.3 | 1.2 | 1.3 |
| LIQUEFIER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| II-601 | C-601 recycle comp | amps | 417 | 420 | 421 | 416 | 420 | 416 | 418 | 419 | 415 | 418 | 417 | 422 |
| FI-501 | LOX to T-502 | MSCFH | 190 | 190 | 191 | 189 | 189 | 189 | 190 | 189 | 189 | 188 | 187 | 186 |
| FI-601 | LIN to T-602 | MSCFH | 263 | 262 | 262 | 263 | 263 | 262 | 265 | 261 | 261 | 263 | 262 | 262 |
| STORAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LI-502 | LOX tank T-502 | in WC | 329.2 | 327.3 | 325.5 | 323.7 | 326.4 | 320.2 | 325.1 | 323.4 | 321.5 | 319.6 | 317.7 | 322.5 |
| PI-502 | T-502 press | psig | 0.8 | 0.77 | 0.83 | 0.81 | 0.8 | 0.82 | 0.83 | 0.84 | 0.86 | 0.85 | 0.83 | 0.83 |
| LI-602 | LIN tank T-602 | in WC | 255.2 | 254.7 | 254.3 | 253.9 | 254.1 | 254.3 | 252.5 | 252 | 251.5 | 248.3 | 249.3 | 250.3 |
| PI-602 | T-602 press | psig | 0.9 | 0.9 | 0.91 | 0.91 | 0.92 | 0.89 | 0.88 | 0.91 | 0.91 | 0.91 | 0.91 | 0.92 |
| LI-702 | LAR tank T-702 | in WC | 249 | 251.4 | 251.3 | 251.3 | 251.9 | 254.8 | 257.6 | 226.3 | 229.1 | 231.9 | 234.7 | 237.6 |
| PI-702 | T-702 press | psig | 1.13 | 1.17 | 1.05 | 1.13 | 1.14 | 1.1 | 1.08 | 1.07 | 1.1 | 1.04 | 1.05 | 1.14 |
| GOX PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-301 | C-301 discharge | MSCFH | 283 | 291 | 304 | 308 | 302 | 293 | 289 | 272 | 286 | 320 | 316 | 310 |
| PI-310 | GOX header | psig | 250.8 | 249.8 | 249.7 | 249.8 | 248.6 | 251.6 | 251.2 | 249.9 | 248.7 | 249.3 | 250.1 | 248.6 |
| FI-311 | Mission Bar Mill mtr | MSCFH | 282 | 290 | 303 | 307 | 301 | 292 | 288 | 271 | 285 | 319 | 315 | 309 |
| FI-312 | GOX vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-555 | LOX vaporizer E-555 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-554 | E-555 inlet line | °F | 76 | 83 | 87 | 90 | 93 | 92 | 87 | 82 | 74 | 72 | 71 | 73 |
| GAN PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-401 | C-401 discharge | MSCFH | 463 | 462 | 463 | 467 | 471 | 471 | 471 | 472 | 470 | 462 | 467 | 464 |
| TI-403 | C-401 3rd stg disch | °F | 299 | 300 | 302 | 304 | 305 | 306 | 304 | 304 | 302 | 301 | 299 | 300 |
| VI-401 | C-401 vibration | mils | 1.29 | 1.35 | 1.31 | 1.29 | 1.33 | 1.29 | 1.32 | 1.37 | 1.43 | 1.44 | 1.41 | 1.38 |
| PI-410 | GAN header | psig | 135.1 | 134.3 | 134.7 | 135 | 134.3 | 135 | 135.6 | 134.8 | 135.2 | 134.6 | 134.7 | 135.4 |
| FI-421 | Leon Creek Semi mtr | MSCFH | 295 | 294 | 298 | 304 | 307 | 309 | 315 | 313 | 309 | 307 | 308 | 306 |
| FI-422 | Applewhite Tire mtr | MSCFH | 182 | 183 | 181 | 178 | 179 | 177 | 172 | 175 | 177 | 171 | 175 | 174 |
| FI-412 | GAN vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-655 | LIN vaporizer E-655 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZI-655 | FV-655 output | % open | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-654 | E-655 inlet line | °F | -300 | -302 | -302 | -303 | -305 | -301 | -297 | -296 | -300 | -293 | -294 | -293 |
| BI-655 | E-655 bath burner firing | % | 14 | 13 | 16 | 18 | 14 | 14 | 12 | 13 | 13 | 13 | 15 | 14 |
| TOTALIZERS | SERVICE | UNITS | 06:00 | 18:00 | 06:00 next |   |   | TANK GAUGES (in WC) |   |   | 06:00 | 18:00 | 06:00 next |   |
| FQ-501 | LOX to T-502 | MSCF | 6229537 | 6231816 | 6234072 |   |   | LI-502  T-502 LOX |   |   | 324.2 | 320.2 | 322.5 |   |
| FQ-601 | LIN to T-602 | MSCF | 9977320 | 9980468 | 9983617 |   |   | LI-602  T-602 LIN |   |   | 255.6 | 254.3 | 250.3 |   |
| FQ-701 | LAR to T-702 | gal | 457203 | 458186 | 460080 |   |   | LI-702  T-702 LAR |   |   | 246.2 | 254.8 | 237.6 |   |
| FQ-301 | C-301 GOX discharge | MSCF | 7774096 | 7777745 | 7781299 |   |   |   |   |   |   |   |   |   |
| FQ-555 | LOX vaporizer E-555 | MSCF | 20418 | 20418 | 20418 |   |   |   |   |   |   |   |   |   |
| FQ-311 | Mission Bar Mill | MSCF | 7727706 | 7731342 | 7734884 |   |   |   |   |   |   |   |   |   |
| FQ-312 | GOX vent | MSCF | 48346 | 48346 | 48346 |   |   |   |   |   |   |   |   |   |
| FQ-401 | C-401 GAN discharge | MSCF | 5351757 | 5357333 | 5362954 |   |   |   |   |   |   |   |   |   |
| FQ-655 | LIN vaporizer E-655 | MSCF | 98875 | 98875 | 98875 |   |   |   |   |   |   |   |   |   |
| FQ-421 | Leon Creek Semiconductor | MSCF | 3449943 | 3453537 | 3457254 |   |   |   |   |   |   |   |   |   |
| FQ-422 | Applewhite Tire &amp; Rubber | MSCF | 1901719 | 1903880 | 1905972 |   |   |   |   |   |   |   |   |   |
| FQ-412 | GAN vent | MSCF | 71769 | 71769 | 71769 |   |   |   |   |   |   |   |   |   |
| REMARKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 09:40 | Crude argon N2 high, dumped column. LAR make off. (AT) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15:06 | LIN load back from Balcones Electronics, customer full. Put back in T-602, see ticket 612024. (AT) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15:30 | Argon back on spec, LAR to T-702. (AT) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20:20 | Inlet line E-655 still iced up, about 10 ft of it. (DK) |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fri 10-16**

| ARDMOOR INDUSTRIAL GASES   SAT-2 SAN ANTONIO |   |   |   |   |   |   |   | Gas day: Fri Oct 16, 2026  06:00 to 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator Daily Log Sheet   Form OPS-114 rev 6 |   |   |   |   |   |   |   | Days: L. Diaz    Nights: A. Alexander |   |   |   |   |   |   |
| TAG | SERVICE | UNITS | 08:00 | 10:00 | 12:00 | 14:00 | 16:00 | 18:00 | 20:00 | 22:00 | 00:00 | 02:00 | 04:00 | 06:00 |
| AIR / COLD BOX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-101 | MAC air flow | MSCFH | 2468 | 2461 | 2463 | 2455 | 2267 | 2290 | 2278 | 2467 | 2467 | 2458 | 2445 | 2447 |
| PI-102 | MAC disch press | psig | 82 | 82.2 | 82.6 | 82.2 | 82.1 | 82.6 | 82.2 | 82.6 | 82.9 | 82.7 | 82 | 82.3 |
| II-101 | MAC motor | amps | 612 | 612 | 621 | 619 | 582 | 578 | 576 | 616 | 608 | 606 | 603 | 604 |
| TI-105 | Ambient | °F | 71 | 76 | 82 | 84 | 85 | 83 | 79 | 74 | 68 | 65 | 62 | 62 |
| AI-210 | GOX purity | % O2 | 99.61 | 99.6 | 99.64 | 99.64 | 99.62 | 99.62 | 99.6 | 99.62 | 99.61 | 99.65 | 99.6 | 99.64 |
| AI-220 | GAN O2 | ppm | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.8 | 0.9 | 0.8 | 0.8 | 0.9 | 0.9 | 1 |
| AI-230 | LAR O2 | ppm | 1.3 | 1.2 | 1.5 | 1.4 | 1.2 | 1.4 | 1.3 | 1.3 | 1.4 | 1.3 | 1.3 | 1.4 |
| LIQUEFIER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| II-601 | C-601 recycle comp | amps | 418 | 419 | 417 | 416 | 0 | 0 | 0 | 422 | 416 | 419 | 418 | 417 |
| FI-501 | LOX to T-502 | MSCFH | 185 | 187 | 187 | 190 | 85 | 85 | 85 | 189 | 190 | 190 | 190 | 190 |
| FI-601 | LIN to T-602 | MSCFH | 263 | 266 | 266 | 267 | 0 | 0 | 0 | 268 | 265 | 267 | 265 | 265 |
| STORAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LI-502 | LOX tank T-502 | in WC | 321.8 | 325.6 | 323.6 | 321.6 | 318.4 | 313.8 | 316 | 313.8 | 311.9 | 313.4 | 308.3 | 313.2 |
| PI-502 | T-502 press | psig | 0.84 | 0.85 | 0.83 | 0.81 | 0.84 | 0.81 | 0.84 | 0.78 | 0.82 | 0.84 | 0.83 | 0.84 |
| LI-602 | LIN tank T-602 | in WC | 249.8 | 251.6 | 249.1 | 248.7 | 246.5 | 240.6 | 236 | 235.6 | 235.2 | 234.8 | 230.5 | 234.3 |
| PI-602 | T-602 press | psig | 0.93 | 0.92 | 0.92 | 0.92 | 0.92 | 0.9 | 0.91 | 0.9 | 0.94 | 0.91 | 0.9 | 0.93 |
| LI-702 | LAR tank T-702 | in WC | 240.4 | 243.2 | 279.2 | 248.1 | 250.9 | 253.7 | 256.6 | 259.4 | 262.2 | 265 | 267.8 | 270.6 |
| PI-702 | T-702 press | psig | 1.1 | 1.11 | 1.05 | 0.99 | 1.09 | 1.04 | 1.11 | 1.1 | 1.13 | 1.13 | 1.1 | 1.08 |
| GOX PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-301 | C-301 discharge | MSCFH | 313 | 313 | 313 | 325 | 303 | 295 | 294 | 290 | 298 | 301 | 287 | 308 |
| PI-310 | GOX header | psig | 248.3 | 249 | 249.7 | 250.3 | 250.2 | 249.1 | 248.2 | 249.7 | 250 | 250.8 | 249.9 | 250.6 |
| FI-311 | Mission Bar Mill mtr | MSCFH | 312 | 312 | 312 | 324 | 302 | 294 | 293 | 289 | 297 | 301 | 286 | 308 |
| FI-312 | GOX vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-555 | LOX vaporizer E-555 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-554 | E-555 inlet line | °F | 77 | 83 | 88 | 90 | 91 | 89 | 85 | 80 | 73 | 69 | 66 | 68 |
| GAN PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-401 | C-401 discharge | MSCFH | 475 | 472 | 469 | 466 | 473 | 472 | 459 | 455 | 460 | 458 | 457 | 455 |
| TI-403 | C-401 3rd stg disch | °F | 302 | 303 | 306 | 306 | 307 | 306 | 304 | 301 | 301 | 300 | 297 | 296 |
| VI-401 | C-401 vibration | mils | 1.32 | 1.24 | 1.24 | 1.21 | 1.31 | 1.32 | 1.32 | 1.39 | 1.36 | 1.36 | 1.35 | 1.32 |
| PI-410 | GAN header | psig | 134.7 | 134.6 | 134.9 | 135.6 | 135.1 | 135.3 | 135.2 | 135.7 | 135 | 134.6 | 134.6 | 135.5 |
| FI-421 | Leon Creek Semi mtr | MSCFH | 306 | 308 | 307 | 304 | 302 | 303 | 299 | 299 | 302 | 302 | 302 | 304 |
| FI-422 | Applewhite Tire mtr | MSCFH | 185 | 179 | 177 | 178 | 187 | 184 | 174 | 171 | 173 | 172 | 171 | 168 |
| FI-412 | GAN vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-655 | LIN vaporizer E-655 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZI-655 | FV-655 output | % open | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-654 | E-655 inlet line | °F | -296 | -300 | -302 | -299 | -297 | -298 | -302 | -298 | -297 | -291 | -295 | -298 |
| BI-655 | E-655 bath burner firing | % | 15 | 16 | 17 | 16 | 15 | 13 | 15 | 13 | 14 | 13 | 16 | 15 |
| TOTALIZERS | SERVICE | UNITS | 06:00 | 18:00 | 06:00 next |   |   | TANK GAUGES (in WC) |   |   | 06:00 | 18:00 | 06:00 next |   |
| FQ-501 | LOX to T-502 | MSCF | 6234072 | 6236021 | 6238072 |   |   | LI-502  T-502 LOX |   |   | 322.5 | 313.8 | 313.2 |   |
| FQ-601 | LIN to T-602 | MSCF | 9983617 | 9986024 | 9988513 |   |   | LI-602  T-602 LIN |   |   | 250.3 | 240.6 | 234.3 |   |
| FQ-701 | LAR to T-702 | gal | 460080 | 461978 | 463883 |   |   | LI-702  T-702 LAR |   |   | 237.6 | 253.7 | 270.6 |   |
| FQ-301 | C-301 GOX discharge | MSCF | 7781299 | 7784982 | 7788513 |   |   |   |   |   |   |   |   |   |
| FQ-555 | LOX vaporizer E-555 | MSCF | 20418 | 20418 | 20418 |   |   |   |   |   |   |   |   |   |
| FQ-311 | Mission Bar Mill | MSCF | 7734884 | 7738558 | 7742080 |   |   |   |   |   |   |   |   |   |
| FQ-312 | GOX vent | MSCF | 48346 | 48346 | 48346 |   |   |   |   |   |   |   |   |   |
| FQ-401 | C-401 GAN discharge | MSCF | 5362954 | 5368594 | 5374101 |   |   |   |   |   |   |   |   |   |
| FQ-655 | LIN vaporizer E-655 | MSCF | 98875 | 98875 | 98875 |   |   |   |   |   |   |   |   |   |
| FQ-421 | Leon Creek Semiconductor | MSCF | 3457254 | 3460916 | 3464531 |   |   |   |   |   |   |   |   |   |
| FQ-422 | Applewhite Tire &amp; Rubber | MSCF | 1905972 | 1908140 | 1910220 |   |   |   |   |   |   |   |   |   |
| FQ-412 | GAN vent | MSCF | 71769 | 71769 | 71769 |   |   |   |   |   |   |   |   |   |
| REMARKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10:31 | LAR trailer LA-5108 in from COR-1, unloaded to T-702. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15:05 | Power price curtailment called by Supply Ops. C-601 down, LOX make cut back. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20:10 | Curtailment released, C-601 restarted. Full LIN make by 21:10. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 01:30 | Rack light 3 out, WR entered. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sat 10-17**

| ARDMOOR INDUSTRIAL GASES   SAT-2 SAN ANTONIO |   |   |   |   |   |   |   | Gas day: Sat Oct 17, 2026  06:00 to 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator Daily Log Sheet   Form OPS-114 rev 6 |   |   |   |   |   |   |   | Days: L. Diaz    Nights: A. Alexander |   |   |   |   |   |   |
| TAG | SERVICE | UNITS | 08:00 | 10:00 | 12:00 | 14:00 | 16:00 | 18:00 | 20:00 | 22:00 | 00:00 | 02:00 | 04:00 | 06:00 |
| AIR / COLD BOX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-101 | MAC air flow | MSCFH | 2473 | 2458 | 2456 | 2460 | 2458 | 2466 | 2471 | 2454 | 2480 | 2461 | 2467 | 2463 |
| PI-102 | MAC disch press | psig | 82.6 | 82.5 | 82.2 | 81.9 | 82.1 | 82.5 | 82.5 | 83.3 | 82.1 | 82.8 | 82 | 82.3 |
| II-101 | MAC motor | amps | 610 | 612 | 613 | 618 | 619 | 619 | 613 | 611 | 605 | 602 | 604 | 605 |
| TI-105 | Ambient | °F | 65 | 71 | 76 | 79 | 82 | 81 | 77 | 71 | 67 | 63 | 61 | 62 |
| AI-210 | GOX purity | % O2 | 99.62 | 99.59 | 99.62 | 99.58 | 99.66 | 99.61 | 99.57 | 99.59 | 99.58 | 99.62 | 99.61 | 99.62 |
| AI-220 | GAN O2 | ppm | 1 | 0.9 | 0.9 | 0.9 | 0.9 | 1 | 0.9 | 0.8 | 1 | 0.9 | 0.8 | 0.9 |
| AI-230 | LAR O2 | ppm | 1.7 | 1.5 | 1.2 | 1.3 | 1.5 | 1.2 | 1.3 | 1.2 | 1.5 | 1.2 | 1.3 | 1.4 |
| LIQUEFIER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| II-601 | C-601 recycle comp | amps | 418 | 415 | 418 | 419 | 413 | 421 | 418 | 417 | 416 | 418 | 422 | 417 |
| FI-501 | LOX to T-502 | MSCFH | 190 | 190 | 188 | 190 | 192 | 190 | 192 | 192 | 191 | 191 | 191 | 192 |
| FI-601 | LIN to T-602 | MSCFH | 268 | 267 | 267 | 269 | 268 | 266 | 266 | 270 | 268 | 267 | 264 | 263 |
| STORAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LI-502 | LOX tank T-502 | in WC | 315.9 | 313 | 314.5 | 312 | 315.4 | 313.5 | 311.7 | 309.9 | 315 | 313.2 | 311.4 | 316.4 |
| PI-502 | T-502 press | psig | 0.82 | 0.84 | 0.84 | 0.86 | 0.82 | 0.81 | 0.81 | 0.82 | 0.83 | 0.84 | 0.85 | 0.8 |
| LI-602 | LIN tank T-602 | in WC | 236 | 235.7 | 233.9 | 232.9 | 236 | 232.2 | 233.9 | 231.4 | 231.2 | 234.3 | 230.5 | 234.3 |
| PI-602 | T-602 press | psig | 0.89 | 0.94 | 0.94 | 0.92 | 0.91 | 0.89 | 0.92 | 0.91 | 0.91 | 0.95 | 0.92 | 0.91 |
| LI-702 | LAR tank T-702 | in WC | 273.4 | 276.3 | 279.1 | 281.9 | 284.7 | 287.6 | 290.4 | 293.3 | 262.5 | 265.4 | 268.2 | 271.1 |
| PI-702 | T-702 press | psig | 1.13 | 1.13 | 1.1 | 1.11 | 1.03 | 1.04 | 1.07 | 1.02 | 1.11 | 1.15 | 1.09 | 1.04 |
| GOX PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-301 | C-301 discharge | MSCFH | 308 | 328 | 297 | 322 | 322 | 295 | 283 | 312 | 274 | 269 | 267 | 298 |
| PI-310 | GOX header | psig | 250 | 249.3 | 250.3 | 244.4 | 244 | 250.9 | 249.7 | 248.7 | 249.8 | 249.4 | 249.2 | 250 |
| FI-311 | Mission Bar Mill mtr | MSCFH | 307 | 328 | 297 | 383 | 376 | 295 | 283 | 311 | 274 | 269 | 267 | 297 |
| FI-312 | GOX vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-555 | LOX vaporizer E-555 | MSCFH | 0 | 0 | 0 | 61 | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-554 | E-555 inlet line | °F | 70 | 77 | 81 | -288 | -288 | -36 | 83 | 78 | 73 | 70 | 67 | 67 |
| GAN PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-401 | C-401 discharge | MSCFH | 472 | 477 | 477 | 475 | 468 | 471 | 458 | 457 | 463 | 464 | 463 | 429 |
| TI-403 | C-401 3rd stg disch | °F | 297 | 300 | 302 | 303 | 303 | 303 | 302 | 300 | 299 | 295 | 295 | 295 |
| VI-401 | C-401 vibration | mils | 1.36 | 1.29 | 1.27 | 1.28 | 1.24 | 1.2 | 1.22 | 1.28 | 1.29 | 1.29 | 1.32 | 1.41 |
| PI-410 | GAN header | psig | 135.4 | 135.5 | 134.7 | 135.6 | 134.8 | 135.1 | 135.1 | 135.4 | 135.1 | 134.7 | 134.8 | 135.1 |
| FI-421 | Leon Creek Semi mtr | MSCFH | 304 | 308 | 306 | 302 | 301 | 302 | 298 | 301 | 301 | 300 | 302 | 305 |
| FI-422 | Applewhite Tire mtr | MSCFH | 184 | 186 | 187 | 189 | 184 | 186 | 177 | 172 | 178 | 180 | 178 | 140 |
| FI-412 | GAN vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-655 | LIN vaporizer E-655 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZI-655 | FV-655 output | % open | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-654 | E-655 inlet line | °F | -294 | -292 | -290 | -292 | -301 | -302 | -303 | -309 | -306 | -298 | -297 | -297 |
| BI-655 | E-655 bath burner firing | % | 15 | 15 | 14 | 15 | 15 | 12 | 12 | 15 | 12 | 13 | 12 | 12 |
| TOTALIZERS | SERVICE | UNITS | 06:00 | 18:00 | 06:00 next |   |   | TANK GAUGES (in WC) |   |   | 06:00 | 18:00 | 06:00 next |   |
| FQ-501 | LOX to T-502 | MSCF | 6238072 | 6240353 | 6242653 |   |   | LI-502  T-502 LOX |   |   | 313.2 | 313.5 | 316.4 |   |
| FQ-601 | LIN to T-602 | MSCF | 9988513 | 9991717 | 9994915 |   |   | LI-602  T-602 LIN |   |   | 234.3 | 232.2 | 234.3 |   |
| FQ-701 | LAR to T-702 | gal | 463883 | 465784 | 467702 |   |   | LI-702  T-702 LAR |   |   | 270.6 | 287.6 | 271.1 |   |
| FQ-301 | C-301 GOX discharge | MSCF | 7788513 | 7792216 | 7795631 |   |   |   |   |   |   |   |   |   |
| FQ-555 | LOX vaporizer E-555 | MSCF | 20418 | 20628 | 20628 |   |   |   |   |   |   |   |   |   |
| FQ-311 | Mission Bar Mill | MSCF | 7742080 | 7745990 | 7749403 |   |   |   |   |   |   |   |   |   |
| FQ-312 | GOX vent | MSCF | 48346 | 48346 | 48346 |   |   |   |   |   |   |   |   |   |
| FQ-401 | C-401 GAN discharge | MSCF | 5374101 | 5379771 | 5385314 |   |   |   |   |   |   |   |   |   |
| FQ-655 | LIN vaporizer E-655 | MSCF | 98875 | 98875 | 98875 |   |   |   |   |   |   |   |   |   |
| FQ-421 | Leon Creek Semiconductor | MSCF | 3464531 | 3468171 | 3471788 |   |   |   |   |   |   |   |   |   |
| FQ-422 | Applewhite Tire &amp; Rubber | MSCF | 1910220 | 1912446 | 1914568 |   |   |   |   |   |   |   |   |   |
| FQ-412 | GAN vent | MSCF | 71769 | 71769 | 71769 |   |   |   |   |   |   |   |   |   |
| REMARKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 07:30 | Ran fire pump weekly test. OK. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13:00 | Mill running two furnaces, over what C-301 can carry. E-555 on to trim header. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16:30 | Mill back to normal, E-555 off and warming up. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22:00 | T-602 reliefs checked again, seated. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sun 10-18**

| ARDMOOR INDUSTRIAL GASES   SAT-2 SAN ANTONIO |   |   |   |   |   |   |   | Gas day: Sun Oct 18, 2026  06:00 to 06:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Operator Daily Log Sheet   Form OPS-114 rev 6 |   |   |   |   |   |   |   | Days: L. Diaz    Nights: A. Alexander |   |   |   |   |   |   |
| TAG | SERVICE | UNITS | 08:00 | 10:00 | 12:00 | 14:00 | 16:00 | 18:00 | 20:00 | 22:00 | 00:00 | 02:00 | 04:00 | 06:00 |
| AIR / COLD BOX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-101 | MAC air flow | MSCFH | 2483 | 2477 | 2456 | 2469 | 2469 | 2446 | 2454 | 2476 | 2459 | 2466 | 2454 | 2466 |
| PI-102 | MAC disch press | psig | 82.8 | 82.7 | 82.6 | 82.6 | 82.2 | 82.4 | 82.1 | 82.3 | 83 | 82.1 | 82 | 82.7 |
| II-101 | MAC motor | amps | 608 | 613 | 615 | 620 | 617 | 618 | 613 | 615 | 605 | 601 | 605 | 598 |
| TI-105 | Ambient | °F | 65 | 71 | 76 | 79 | 80 | 79 | 76 | 71 | 66 | 62 | 61 | 61 |
| AI-210 | GOX purity | % O2 | 99.63 | 99.63 | 99.63 | 99.62 | 99.62 | 99.62 | 99.6 | 99.6 | 99.59 | 99.64 | 99.66 | 99.69 |
| AI-220 | GAN O2 | ppm | 0.8 | 0.9 | 0.8 | 0.9 | 0.9 | 1 | 0.9 | 0.9 | 1 | 0.9 | 0.9 | 0.8 |
| AI-230 | LAR O2 | ppm | 1.3 | 1.6 | 1.6 | 1.5 | 1.4 | 1.2 | 1.3 | 1.3 | 1.5 | 1.4 | 1.3 | 1.4 |
| LIQUEFIER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| II-601 | C-601 recycle comp | amps | 421 | 413 | 420 | 417 | 419 | 418 | 417 | 415 | 419 | 416 | 418 | 416 |
| FI-501 | LOX to T-502 | MSCFH | 190 | 189 | 186 | 188 | 187 | 187 | 186 | 184 | 183 | 185 | 185 | 186 |
| FI-601 | LIN to T-602 | MSCFH | 263 | 263 | 263 | 265 | 267 | 269 | 267 | 266 | 266 | 267 | 266 | 268 |
| STORAGE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LI-502 | LOX tank T-502 | in WC | 321.4 | 319.6 | 322.3 | 315.9 | 320.9 | 319 | 323.9 | 321.9 | 320.2 | 325 | 323.2 | 328 |
| PI-502 | T-502 press | psig | 0.84 | 0.84 | 0.79 | 0.81 | 0.81 | 0.82 | 0.83 | 0.82 | 0.83 | 0.81 | 0.78 | 0.82 |
| LI-602 | LIN tank T-602 | in WC | 238.1 | 237.6 | 237.2 | 236.8 | 236.4 | 236.1 | 235.7 | 239.5 | 239.1 | 238.7 | 239.7 | 242.1 |
| PI-602 | T-602 press | psig | 0.92 | 0.9 | 0.9 | 0.92 | 0.9 | 0.9 | 0.88 | 0.94 | 0.93 | 0.93 | 0.94 | 0.93 |
| LI-702 | LAR tank T-702 | in WC | 273.9 | 276.8 | 279.7 | 282.7 | 285.6 | 288.5 | 291.5 | 294.4 | 297.3 | 300.3 | 303.2 | 306.2 |
| PI-702 | T-702 press | psig | 1.11 | 1.15 | 1.15 | 1.04 | 1.14 | 1.12 | 1.09 | 1.12 | 1.11 | 1.12 | 1.12 | 1.07 |
| GOX PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-301 | C-301 discharge | MSCFH | 298 | 297 | 300 | 261 | 300 | 287 | 268 | 289 | 278 | 267 | 301 | 292 |
| PI-310 | GOX header | psig | 250.6 | 250.5 | 250.6 | 249.8 | 249.6 | 249.1 | 250.1 | 250.3 | 249.4 | 250.6 | 249.8 | 249.9 |
| FI-311 | Mission Bar Mill mtr | MSCFH | 297 | 296 | 299 | 260 | 300 | 286 | 268 | 288 | 278 | 266 | 300 | 292 |
| FI-312 | GOX vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-555 | LOX vaporizer E-555 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-554 | E-555 inlet line | °F | 71 | 77 | 82 | 86 | 85 | 83 | 80 | 77 | 73 | 68 | 67 | 68 |
| GAN PIPELINE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FI-401 | C-401 discharge | MSCFH | 433 | 428 | 432 | 427 | 430 | 430 | 421 | 428 | 431 | 429 | 425 | 462 |
| TI-403 | C-401 3rd stg disch | °F | 296 | 300 | 303 | 305 | 307 | 304 | 302 | 302 | 300 | 299 | 299 | 301 |
| VI-401 | C-401 vibration | mils | 1.47 | 1.52 | 1.54 | 1.45 | 1.35 | 1.31 | 1.42 | 1.42 | 1.36 | 1.35 | 1.29 | 1.33 |
| PI-410 | GAN header | psig | 134.6 | 135 | 134.1 | 134.3 | 135.1 | 134.9 | 135.1 | 134.5 | 135 | 135.1 | 134.5 | 134.6 |
| FI-421 | Leon Creek Semi mtr | MSCFH | 306 | 305 | 304 | 303 | 302 | 301 | 302 | 305 | 309 | 307 | 307 | 306 |
| FI-422 | Applewhite Tire mtr | MSCFH | 144 | 139 | 144 | 140 | 145 | 146 | 135 | 140 | 139 | 139 | 136 | 173 |
| FI-412 | GAN vent | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FI-655 | LIN vaporizer E-655 | MSCFH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZI-655 | FV-655 output | % open | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TI-654 | E-655 inlet line | °F | -301 | -307 | -306 | -304 | -304 | -298 | -293 | -291 | -291 | -292 | -298 | -297 |
| BI-655 | E-655 bath burner firing | % | 11 | 10 | 10 | 11 | 14 | 12 | 14 | 13 | 15 | 14 | 14 | 14 |
| TOTALIZERS | SERVICE | UNITS | 06:00 | 18:00 | 06:00 next |   |   | TANK GAUGES (in WC) |   |   | 06:00 | 18:00 | 06:00 next |   |
| FQ-501 | LOX to T-502 | MSCF | 6242653 | 6244914 | 6247135 |   |   | LI-502  T-502 LOX |   |   | 316.4 | 319 | 328 |   |
| FQ-601 | LIN to T-602 | MSCF | 9994915 | 9998084 | 1283 |   |   | LI-602  T-602 LIN |   |   | 234.3 | 236.1 | 242.1 |   |
| FQ-701 | LAR to T-702 | gal | 467702 | 469660 | 471635 |   |   | LI-702  T-702 LAR |   |   | 271.1 | 288.5 | 306.2 |   |
| FQ-301 | C-301 GOX discharge | MSCF | 7795631 | 7799089 | 7802527 |   |   |   |   |   |   |   |   |   |
| FQ-555 | LOX vaporizer E-555 | MSCF | 20628 | 20628 | 20628 |   |   |   |   |   |   |   |   |   |
| FQ-311 | Mission Bar Mill | MSCF | 7749403 | 7752851 | 7756280 |   |   |   |   |   |   |   |   |   |
| FQ-312 | GOX vent | MSCF | 48346 | 48346 | 48346 |   |   |   |   |   |   |   |   |   |
| FQ-401 | C-401 GAN discharge | MSCF | 5385314 | 5390476 | 5395607 |   |   |   |   |   |   |   |   |   |
| FQ-655 | LIN vaporizer E-655 | MSCF | 98875 | 98875 | 98875 |   |   |   |   |   |   |   |   |   |
| FQ-421 | Leon Creek Semiconductor | MSCF | 3471788 | 3475429 | 3479096 |   |   |   |   |   |   |   |   |   |
| FQ-422 | Applewhite Tire &amp; Rubber | MSCF | 1914568 | 1916285 | 1917953 |   |   |   |   |   |   |   |   |   |
| FQ-412 | GAN vent | MSCF | 71769 | 71769 | 71769 |   |   |   |   |   |   |   |   |   |
| REMARKS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 09:00 | Leon Creek meter proved by their tech, within 0.3%. No adjustment. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14:00 | Applewhite on weekend rates. (LD) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:30 | E-655 inlet still frosted, burner cycling. FV-655 0%. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 01:15 | FQ-601 rolled over through 9,999,999. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 05:50 | Rack held for gauging. Quiet night. (AA) |   |   |   |   |   |   |   |   |   |   |   |   |   |

## SAT-2\_Scale\_Tickets\_Oct12-19.csv

[Open the file](inputs/SAT-2_Scale_Tickets_Oct12-19.csv) · CSV table, 18 KB

| TicketNo | Product | MoveCode | ScaleIn | ScaleOut | Trailer | Carrier | ShipTo\_From | GrossLb | TareLb | NetLb | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 611944 | LOX | SAL | 10/11/2026 23:32 | 10/12/2026 00:26 | LX-4816 | Ardmoor Fleet | New Braunfels Memorial Hosp | 78420 | 37040 | 41380 |   |
| 611945 | LIN | SAL | 10/12/2026 00:19 | 10/12/2026 01:09 | LN-3771 | Ardmoor Fleet | Dilley Pressure Pumping | 79920 | 40220 | 39700 |   |
| 611946 | LIN | SAL | 10/12/2026 03:33 | 10/12/2026 04:27 | LN-3538 | Ardmoor Fleet | Hondo Aero Composites | 79080 | 40080 | 39000 |   |
| 611947 | LOX | SAL | 10/12/2026 03:48 | 10/12/2026 04:46 | LX-4229 | Ardmoor Fleet | Laredo Oxygen &amp; Medical | 79480 | 37220 | 42260 |   |
| 611948 | LIN | SAL | 10/12/2026 06:47 | 10/12/2026 07:51 | LN-3880 | Ardmoor Fleet | Rio Medina Poultry | 79480 | 40080 | 39400 |   |
| 611949 | LOX | SAL | 10/12/2026 07:07 | 10/12/2026 08:09 | LX-4067 | Ardmoor Fleet | New Braunfels Memorial Hosp | 79480 | 36740 | 42740 |   |
| 611950 | LIN | SAL | 10/12/2026 09:08 | 10/12/2026 09:52 | LN-2919 | Trinity Cryo Haul | Guadalupe Beef Packers | 79760 | 40720 | 39040 |   |
| 611951 | LOX | SAL | 10/12/2026 09:52 | 10/12/2026 10:49 | LX-3618 | Trinity Cryo Haul | Tri-County Cutting &amp; Weld | 79980 | 36960 | 43020 |   |
| 611952 | LIN | SAL | 10/12/2026 11:15 | 10/12/2026 12:08 | LN-2605 | Ardmoor Fleet | Laredo Cold Chain | 79220 | 40340 | 38880 |   |
| 611953 | LOX | SAL | 10/12/2026 11:52 | 10/12/2026 12:56 | LX-4636 | Trinity Cryo Haul | Coastal Bend Fabricators | 79800 | 36700 | 43100 |   |
| 611954 | LIN | SAL | 10/12/2026 12:05 | 10/12/2026 13:11 | LN-4294 | Ardmoor Fleet | Hondo Aero Composites | 79360 | 39860 | 39500 |   |
| 611955 | LIN | SAL | 10/12/2026 14:18 | 10/12/2026 15:05 | LN-2182 | Ardmoor Fleet | Seguin Precision Castings | 79220 | 40360 | 38860 |   |
| 611956 | LOX | SAL | 10/12/2026 15:22 | 10/12/2026 16:16 | LX-3111 | Ardmoor Fleet | Coastal Bend Fabricators | 79100 | 36320 | 42780 |   |
| 611957 | LIN | SAL | 10/12/2026 16:06 | 10/12/2026 16:50 | LN-3925 | Ardmoor Fleet | Karnes Well Services | 79060 | 39880 | 39180 |   |
| 611958 | LOX | SAL | 10/12/2026 17:51 | 10/12/2026 18:45 | LX-3727 | Ardmoor Fleet | Uvalde Health District | 79340 | 36860 | 42480 |   |
| 611959 | LIN | SAL | 10/12/2026 18:20 | 10/12/2026 19:19 | LN-3491 | Ardmoor Fleet | Seguin Precision Castings | 79760 | 40260 | 39500 |   |
| 611960 | LOX | SAL | 10/12/2026 19:49 | 10/12/2026 20:52 | LX-3595 | Ardmoor Fleet | Salado Creek WRC | 79980 | 37220 | 42760 |   |
| 611961 | LIN | SAL | 10/12/2026 20:04 | 10/12/2026 20:56 | LN-2947 | Ardmoor Fleet | Laredo Cold Chain | 79760 | 40260 | 39500 |   |
| 611962 | LAR | SAL | 10/12/2026 20:13 | 10/12/2026 21:14 | LA-3565 | Ardmoor Fleet | Seguin Precision Castings | 79980 | 36300 | 43680 |   |
| 611963 | LIN | XFR | 10/12/2026 22:35 | 10/12/2026 23:25 | LN-3922 | Ardmoor Fleet | Ardmoor COR-1 Corpus Christi | 79340 | 40040 | 39300 | Interplant |
| 611964 | LOX | SAL | 10/12/2026 22:42 | 10/12/2026 23:48 | LX-3834 | Ardmoor Fleet | Uvalde Health District | 79440 | 37020 | 42420 |   |
| 611965 | LIN | XFR | 10/13/2026 00:10 | 10/13/2026 00:58 | LN-4073 | Ardmoor Fleet | Ardmoor COR-1 Corpus Christi | 78940 | 40340 | 38600 | Interplant |
| 611966 | LOX | SAL | 10/13/2026 01:05 | 10/13/2026 02:03 | LX-2535 | Ardmoor Fleet | Mission Bar Mill (customer stn) | 79980 | 37020 | 42960 |   |
| 611967 | LIN | SAL | 10/13/2026 01:13 | 10/13/2026 02:08 | LN-2476 | Ardmoor Fleet | Dilley Pressure Pumping | 78800 | 40200 | 38600 |   |
| 611968 | LOX | SAL | 10/13/2026 02:32 | 10/13/2026 03:31 | LX-3312 | Trinity Cryo Haul | Hill Country Respiratory | 79820 | 37220 | 42600 |   |
| 611969 | LIN | SAL | 10/13/2026 03:30 | 10/13/2026 04:22 | LN-4893 | Ardmoor Fleet | Rio Medina Poultry | 78800 | 39800 | 39000 |   |
| 611970 | LIN | SAL | 10/13/2026 07:15 | 10/13/2026 08:18 | LN-2601 | Ardmoor Fleet | Seguin Precision Castings | 79620 | 39720 | 39900 |   |
| 611971 | LOX | SAL | 10/13/2026 07:29 | 10/13/2026 08:36 | LX-3168 | Ardmoor Fleet | Uvalde Health District | 79980 | 37140 | 42840 |   |
| 611972 | LIN | SAL | 10/13/2026 09:10 | 10/13/2026 10:12 | LN-2388 | Ardmoor Fleet | Seguin Precision Castings | 79980 | 40180 | 39800 |   |
| 611973 | LIN | SAL | 10/13/2026 10:02 | 10/13/2026 11:08 | LN-3916 | Ardmoor Fleet | Balcones Electronics | 77940 | 39880 | 38060 |   |
| 611974 | LOX | SAL | 10/13/2026 10:36 | 10/13/2026 11:27 | LX-3445 | Ardmoor Fleet | Laredo Oxygen &amp; Medical | 77980 | 36280 | 41700 |   |
| 611975 | LOX | SAL | 10/13/2026 12:49 | 10/13/2026 13:51 | LX-4670 | Trinity Cryo Haul | Hill Country Respiratory | 79520 | 37100 | 42420 |   |
| 611976 | LIN | SAL | 10/13/2026 12:56 | 10/13/2026 13:56 | LN-4589 | Trinity Cryo Haul | Hondo Aero Composites | 78580 | 39920 | 38660 |   |
| 611977 | LOX | SAL | 10/13/2026 13:55 | 10/13/2026 14:56 | LX-4816 | Ardmoor Fleet | Coastal Bend Fabricators | 79820 | 37140 | 42680 |   |
| 611978 | LIN | VOID | 10/13/2026 14:56 | 10/13/2026 15:43 | LN-3771 | Trinity Cryo Haul | Laredo Cold Chain | 78640 | 40100 | 38540 | Wrong ship-to, reissued next ticket |
| 611979 | LIN | SAL | 10/13/2026 14:56 | 10/13/2026 15:43 | LN-3771 | Trinity Cryo Haul | Guadalupe Beef Packers | 78640 | 40100 | 38540 | Replaces voided ticket |
| 611980 | LAR | SAL | 10/13/2026 14:47 | 10/13/2026 15:46 | LA-2164 | Ardmoor Fleet | Seguin Precision Castings | 79980 | 36600 | 43380 |   |
| 611981 | LIN | SAL | 10/13/2026 16:33 | 10/13/2026 17:35 | LN-3538 | Trinity Cryo Haul | Lackland Cryo Storage | 78520 | 39940 | 38580 |   |
| 611982 | LOX | SAL | 10/13/2026 16:45 | 10/13/2026 17:40 | LX-4229 | Ardmoor Fleet | Austin Northside Hospital | 79720 | 37320 | 42400 |   |
| 611983 | LIN | SAL | 10/13/2026 17:56 | 10/13/2026 18:52 | LN-3880 | Ardmoor Fleet | Laredo Cold Chain | 79020 | 40060 | 38960 |   |
| 611984 | LOX | SAL | 10/13/2026 19:06 | 10/13/2026 20:08 | LX-4067 | Ardmoor Fleet | Salado Creek WRC | 78820 | 36760 | 42060 |   |
| 611985 | LIN | SAL | 10/13/2026 20:30 | 10/13/2026 21:15 | LN-2919 | Ardmoor Fleet | Hondo Aero Composites | 78600 | 40680 | 37920 |   |
| 611986 | LAR | SAL | 10/13/2026 20:18 | 10/13/2026 21:17 | LA-3485 | Ardmoor Fleet | Alamo Weld Supply | 79980 | 36900 | 43080 |   |
| 611987 | LIN | SAL | 10/13/2026 21:19 | 10/13/2026 22:23 | LN-2605 | Ardmoor Fleet | Rio Medina Poultry | 79180 | 40460 | 38720 |   |
| 611988 | LOX | SAL | 10/13/2026 23:00 | 10/13/2026 23:52 | LX-3618 | Ardmoor Fleet | Coastal Bend Fabricators | 79980 | 37120 | 42860 |   |
| 611989 | LIN | SAL | 10/14/2026 00:18 | 10/14/2026 01:20 | LN-4294 | Ardmoor Fleet | Lackland Cryo Storage | 79180 | 39720 | 39460 |   |
| 611990 | LOX | SAL | 10/14/2026 01:15 | 10/14/2026 02:12 | LX-4636 | Ardmoor Fleet | Tri-County Cutting &amp; Weld | 79620 | 36580 | 43040 |   |
| 611991 | LIN | SAL | 10/14/2026 01:39 | 10/14/2026 02:39 | LN-2182 | Ardmoor Fleet | Karnes Well Services | 79240 | 40400 | 38840 |   |
| 611992 | LOX | SAL | 10/14/2026 02:27 | 10/14/2026 03:27 | LX-3111 | Ardmoor Fleet | Salado Creek WRC | 79680 | 36440 | 43240 |   |
| 611993 | LIN | SAL | 10/14/2026 03:37 | 10/14/2026 04:43 | LN-3925 | Ardmoor Fleet | Laredo Cold Chain | 78380 | 39940 | 38440 |   |
| 611994 | LIN | SAL | 10/14/2026 07:00 | 10/14/2026 08:00 | LN-3491 | Ardmoor Fleet | Dilley Pressure Pumping | 78740 | 40280 | 38460 |   |
| 611995 | LOX | SAL | 10/14/2026 07:43 | 10/14/2026 08:34 | LX-3727 | Ardmoor Fleet | Coastal Bend Fabricators | 79980 | 37020 | 42960 |   |
| 611996 | LIN | SAL | 10/14/2026 08:53 | 10/14/2026 09:38 | LN-2947 | Trinity Cryo Haul | Dilley Pressure Pumping | 79500 | 40420 | 39080 |   |
| 611997 | LOX | SAL | 10/14/2026 09:18 | 10/14/2026 10:14 | LX-3595 | Ardmoor Fleet | Austin Northside Hospital | 78780 | 37340 | 41440 |   |
| 611998 | LIN | SAL | 10/14/2026 10:15 | 10/14/2026 10:59 | LN-3922 | Ardmoor Fleet | Dilley Pressure Pumping | 79560 | 40040 | 39520 |   |
| 611999 | LAR | SAL | 10/14/2026 11:39 | 10/14/2026 12:25 | LA-3666 | Ardmoor Fleet | Seguin Precision Castings | 78900 | 35700 | 43200 |   |
| 612000 | LIN | SAL | 10/14/2026 11:57 | 10/14/2026 12:46 | LN-4073 | Trinity Cryo Haul | Balcones Electronics | 79100 | 40220 | 38880 |   |
| 612001 | LOX | SAL | 10/14/2026 12:05 | 10/14/2026 13:06 | LX-3834 | Ardmoor Fleet | Salado Creek WRC | 79620 | 36960 | 42660 |   |
| 612002 | LIN | SAL | 10/14/2026 13:55 | 10/14/2026 14:50 | LN-2476 | Ardmoor Fleet | Seguin Precision Castings | 79600 | 40120 | 39480 |   |

… (99 more rows in the original file)

## SAT-2\_Week41\_Product\_Disposition\_Report.pdf

[Open the file](inputs/SAT-2_Week41_Product_Disposition_Report.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
SAT-2 Week 41 Product Disposition Report, issued Oct 12, 2026
Page 1
ARDMOOR INDUSTRIAL GASES   SAT-2 San Antonio
Weekly Product Disposition Report, Week 41    Gas days Mon Oct 5 to Sun Oct 11, 2026 (06:00 to 06:00)
Prepared: T. Dubois, Mon Oct 12, 2026    Reviewed: R. Cooper    To: K. Carpenter, Supply Planning; M. Lawrence, Loading Rack    Basis: PDS-07 rev 4, section 6
A. Liquid product balance (tons)
Mon 10-05
Tue 10-06
Wed 10-07
Thu 10-08
Fri 10-09
Sat 10-10
Sun 10-11
Week
LOX, tank T-502
Opening inventory, gauge
984.9
977.4
973.0
967.4
960.5
953.3
969.9
984.9
Make
186.9
188.4
188.2
186.7
185.9
189.6
187.2
1,312.9
Receipts and returns to tank
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Truck loads, customers
192.2
192.3
191.8
191.9
191.2
171.6
127.4
1,258.5
Truck loads, interplant
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Vaporized to pipeline, metered
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Closing inventory, book
979.7
973.5
969.3
962.1
955.2
971.3
1,029.7
1,039.3
Closing inventory, gauge
977.4
973.0
967.4
960.5
953.3
969.9
1,027.8
1,027.8
Unaccounted (allowance 2.5/day)
2.3
0.5
1.9
1.6
1.9
1.4
1.9
11.5
LIN, tank T-602
Opening inventory, gauge
1,250.9
1,248.1
1,245.3
1,238.8
1,233.7
1,225.8
1,255.1
1,250.9
Make
235.0
233.9
231.1
232.2
229.7
228.6
229.6
1,620.0
Receipts and returns to tank
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Truck loads, customers
234.6
233.5
234.7
234.5
234.2
195.7
156.8
1,524.0
Truck loads, interplant
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Vaporized to pipeline, metered
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Closing inventory, book
1,251.3
1,248.5
1,241.7
1,236.5
1,229.1
1,258.7
1,327.8
1,346.9
Closing inventory, gauge
1,248.1
1,245.3
1,238.8
1,233.7
1,225.8
1,255.1
1,325.1
1,325.1
Unaccounted (allowance 4.0/day)
3.2
3.2
2.9
2.8
3.3
3.6
2.7
21.8
LAR, tank T-702
Opening inventory, gauge
172.0
172.2
173.2
174.3
175.0
154.7
155.1
172.0
Make
22.3
23.1
22.9
22.8
22.7
22.5
22.3
158.6
Receipts and returns to tank
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Truck loads, customers
21.7
21.6
21.3
21.7
42.6
21.8
0.0
150.6
Truck loads, interplant
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Vaporized to pipeline, metered
0.0
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Closing inventory, book
172.6
173.7
174.8
175.4
155.1
155.5
177.4
179.9
Closing inventory, gauge
172.2
173.2
174.3
175.0
154.7
155.1
177.0
177.0
Unaccounted (allowance 0.8/day)
0.4
0.5
0.5
0.4
0.4
0.4
0.4
2.9

--- page 2 of 3 ---
SAT-2 Week 41 Product Disposition Report, issued Oct 12, 2026
Page 2
B. Pipeline balance (MSCF)
Mon 10-05
Tue 10-06
Wed 10-07
Thu 10-08
Fri 10-09
Sat 10-10
Sun 10-11
Week
GOX header
Compressor discharge
7,396
7,365
6,744
7,172
7,004
7,659
7,633
50,973
Vaporized liquid, metered
0
0
0
0
0
0
0
0
Total supply
7,396
7,365
6,744
7,172
7,004
7,659
7,633
50,973
Delivered, Mission Bar Mill
7,386
7,355
6,734
7,161
6,994
7,644
7,615
50,889
Vent
0
0
0
0
0
0
0
0
Header difference
10
10
10
11
10
15
18
84
Header difference, % of supply
0.14
0.14
0.15
0.15
0.14
0.20
0.24
0.16
GAN header
Compressor discharge
11,554
11,545
11,622
11,467
11,439
11,706
10,570
79,903
Vaporized liquid, metered
0
0
0
0
0
0
0
0
Total supply
11,554
11,545
11,622
11,467
11,439
11,706
10,570
79,903
Delivered, Leon Creek Semiconductor
7,218
7,270
7,379
7,284
7,271
7,419
7,250
51,091
Delivered, Applewhite Tire & Rubber
4,316
4,244
4,218
4,159
4,154
4,268
3,295
28,654
Vent
0
0
0
0
0
0
0
0
Header difference
20
31
25
24
14
19
25
158
Header difference, % of supply
0.17
0.27
0.22
0.21
0.12
0.16
0.24
0.20
C. Product demand
Trucks
Loads
Tons, net of returns
Avg tons/day
Week 40 avg
Change
Days of cover above minimum
LOX
59
1,258.5
179.8
183.9
-2.2%
2.7
LIN
78
1,524.0
217.7
221.4
-1.7%
3.1
LAR
7
150.6
21.5
20.7
+4.0%
5.4
Pipeline
MSCF for week
Avg MSCFH
Week 40 avg
Change
Peak reading, MSCFH
Peak at
GOX
50,889
302.9
297.2
+1.9%
354
Sun 10-11 12:00
GAN
79,745
474.7
478.8
-0.9%
502
Sat 10-10 16:00

--- page 3 of 3 ---
SAT-2 Week 41 Product Disposition Report, issued Oct 12, 2026
Page 3
D. Forward look, Week 42 (tons, on Supply Planning W42 plan rev 1)
Mon 10-12
Tue 10-13
Wed 10-14
Thu 10-15
Fri 10-16
Sat 10-17
Sun 10-18
LOX, minimum 550
Opening
1,027.8
1,021.4
1,014.9
1,008.5
1,002.1
995.6
1,010.5
Planned make
187.0
187.0
187.0
187.0
187.0
187.0
187.0
Scheduled truck loads
191.7
191.7
191.7
191.7
191.7
170.4
149.1
Vaporized backup, planned
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Expected loss
1.7
1.7
1.7
1.7
1.7
1.7
1.7
Projected closing
1,021.4
1,014.9
1,008.5
1,002.1
995.6
1,010.5
1,046.7
Above (below) minimum
471.4
464.9
458.5
452.1
445.6
460.5
496.7
LIN, minimum 650
Opening
1,325.1
1,318.7
1,312.3
1,286.2
1,260.2
1,253.8
1,267.0
Planned make
232.0
232.0
232.0
232.0
232.0
232.0
232.0
Scheduled truck loads
235.2
235.2
254.8
254.8
235.2
215.6
176.4
Vaporized backup, planned
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Expected loss
3.2
3.2
3.2
3.2
3.2
3.2
3.2
Projected closing
1,318.7
1,312.3
1,286.2
1,260.2
1,253.8
1,267.0
1,319.3
Above (below) minimum
668.7
662.3
636.2
610.2
603.8
617.0
669.3
LAR, minimum 60
Opening
177.0
177.6
156.7
157.3
157.9
158.6
159.2
Planned make
22.5
22.5
22.5
22.5
22.5
22.5
22.5
Scheduled truck loads
21.5
43.0
21.5
21.5
21.5
21.5
0.0
Vaporized backup, planned
0.0
0.0
0.0
0.0
0.0
0.0
0.0
Expected loss
0.4
0.4
0.4
0.4
0.4
0.4
0.4
Projected closing
177.6
156.7
157.3
157.9
158.6
159.2
181.3
Above (below) minimum
117.6
96.7
97.3
97.9
98.6
99.2
121.3
E. Exceptions
Unaccounted loss inside allowance every day, all three tanks. Both headers inside 1% every day.
No trips, no backup vaporization, no rejected or returned loads. Forward look stays above minimum on all three products all week.
FQ-601 will roll over through 9,999,999 around the end of Week 42.
```

## W43\_Supply\_Plan\_SAT-2.xlsx

[Open the file](inputs/W43_Supply_Plan_SAT-2.xlsx) · Excel workbook, 6 KB

**Sheet: SAT-2 W43 plan**

| SAT-2 Week 43 supply plan, gas days Mon Oct 19 to Sun Oct 25, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Supply Planning, K. Carpenter. Issued Fri Oct 16, 2026, rev 1 |   |   |   |   |   |   |   |   |
|   | Units | Mon 10-19 | Tue 10-20 | Wed 10-21 | Thu 10-22 | Fri 10-23 | Sat 10-24 | Sun 10-25 |
| Planned make |   |   |   |   |   |   |   |   |
| LOX make | tons | 187 | 187 | 47 | 185 | 187 | 187 | 187 |
| LIN make | tons | 231 | 231 | 58 | 228 | 231 | 231 | 231 |
| LAR make | tons | 22.5 | 22.5 | 4 | 21 | 22.5 | 22.5 | 22.5 |
| Scheduled truck loads |   |   |   |   |   |   |   |   |
| LOX loads | loads | 9 | 9 | 7 | 9 | 9 | 8 | 7 |
| LIN loads | loads | 12 | 12 | 9 | 12 | 12 | 10 | 8 |
| LAR loads | loads | 1 | 1 | 1 | 1 | 2 | 1 | 0 |
| Average load for planning |   |   |   |   |   |   |   |   |
| LOX | tons/load | 21.3 | 21.3 | 21.3 | 21.3 | 21.3 | 21.3 | 21.3 |
| LIN | tons/load | 19.6 | 19.6 | 19.6 | 19.6 | 19.6 | 19.6 | 19.6 |
| LAR | tons/load | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 |
| Pipeline nominations |   |   |   |   |   |   |   |   |
| GOX, Mission Bar Mill | MSCF/day | 7200 | 7200 | 7200 | 7200 | 7200 | 7200 | 7200 |
| GAN, Leon Creek Semiconductor | MSCF/day | 7300 | 7300 | 7300 | 7300 | 7300 | 7300 | 7300 |
| GAN, Applewhite Tire &amp; Rubber | MSCF/day | 4200 | 4200 | 4200 | 4200 | 4200 | 4150 | 3350 |
| Hours on vaporized backup | hours | 0 | 0 | 18 | 0 | 0 | 0 | 0 |
| Notes |   |   |   |   |   |   |   |   |
| 1. Wed Oct 21: cooling water header tie-in. MAC comes down 06:00. Plant back on spec and make restored by 24:00. Both pipelines ride on vaporized liquid for the full 18 hours. |   |   |   |   |   |   |   |   |
| 2. Pipeline nominations are flat through the gas day. Both customers have been told there is no curtailment Wednesday. |   |   |   |   |   |   |   |   |
| 3. Truck loads are the scheduled count by gas day. LIN and LOX schedules can still be changed up to 24 hours ahead. LAR is fixed. |   |   |   |   |   |   |   |   |
| 4. No interplant receipts or transfers planned into or out of SAT-2 this week. |   |   |   |   |   |   |   |   |
