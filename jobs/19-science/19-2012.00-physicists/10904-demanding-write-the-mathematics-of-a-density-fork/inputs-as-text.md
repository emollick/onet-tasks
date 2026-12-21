# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-012\_technical\_notes.docx

[Open the file](inputs/ENG-012_technical_notes.docx) · Word document, 38 KB

#### 1. Purpose

A technical note (TN) is the permanent record of what we believe about a product and why. Firmware, calibration and marketing all quote from it, so a reader who was not in the room has to be able to use it alone.

#### 2. Front matter

Number, title, author, date, revision, and a summary of no more than half a page that gives the results. The next free number is kept by the engineering office; for October 2026 it is TN-2026-14.

#### 3. Mathematics

Use SI units in equations. Commercial units (mPa·s, bar, °C) may be used in tables and prose. Number the equations. Define every symbol once, with its unit, in a table. Set equations with the Word equation editor, not as pictures.

#### 4. Numbers

State uncertainties at 95 % (k = 2). Combine independent contributions in quadrature. Give fitted coefficients with enough digits that rounding contributes nothing to the result, and say which runs they came from.

#### 5. Review

TNs are reviewed by the engineering director and by the owner of whatever the note will be used for. Superseded notes stay on file.

Owner: Evelyn Crabtree

## FD-40-102\_fork\_tines\_revB.pdf

[Open the file](inputs/FD-40-102_fork_tines_revB.pdf) · PDF, 35 KB

```
Root plate, 9.0 thick, 60.0 dia
85.70 ±0.05
24.70 ±0.03
2× Ø12.70 ±0.01
SIDE VIEW  1:1
END VIEW  1:1
arrows show direction of vibration, tines in opposition
NOTES
1. Dimensions in millimetres.
2. Tines solid bar, AISI 316L, density 7980 kg/m³, annealed.
    Weld to root plate per WPS-31.
3. Tines ground and matched in length to 0.02 after weld.
4. Surface finish 0.4 µm Ra on tines. No coating.
CHEROKEE STRIP INSTRUMENT COMPANY, ENID, OK
FORK TINES, FD-40
DWG FD-40-102  REV B
DRAWN  S. SALAZAR
DATE  2026-05-12
MATERIAL  316L
SHEET 1 OF 1
```

## FD-40\_data\_sheet\_draft\_C.docx

[Open the file](inputs/FD-40_data_sheet_draft_C.docx) · Word document, 38 KB

One probe, two measurements. The FD-40 goes straight into a tank nozzle or a 6-inch line and reports density and viscosity ten times a second, with no sample loop and no moving seals.

#### Where it is used

- UAN and other liquid fertilizers, in storage and at load-out

- Suspension fertilizers

- Crude oil, condensate and produced water, from gathering tank to pipeline skid

#### Performance

| Item | Statement                                                     |
|------|---------------------------------------------------------------|
| K-1  | Density accuracy ±1.0 kg/m³ for liquids from 0.5 to 500 mPa·s |
| K-2  | Density reading is independent of viscosity                   |
| K-3  | Density reading is unaffected by line pressure up to 100 bar  |
| K-4  | Viscosity accuracy ±5 % of reading, 0.5 to 500 mPa·s          |
| K-5  | Mounts in any position with no effect on the reading          |
| K-6  | Fully temperature compensated from −10 to 70 °C               |
| K-7  | Suitable for suspension fertilizers                           |

#### General

| Item                      | Value                              |
|---------------------------|------------------------------------|
| Wetted parts              | 316L stainless steel               |
| Process connection        | 3-inch ANSI 150, 300 or 600 flange |
| Maximum working pressure  | 100 bar                            |
| Immersion below tine root | minimum 60 mm liquid cover         |
| Clearance, tine to wall   | minimum 40 mm                      |
| Supply                    | 24 V DC, 6 W                       |
| Outputs                   | two 4–20 mA, Modbus RTU            |

Accuracy figures are at 95 % confidence, within two years of calibration.

K. Hill, product manager. Performance table to be confirmed by Engineering before the 22 October review.

## FD-40\_run\_log.xlsx

[Open the file](inputs/FD-40_run_log.xlsx) · Excel workbook, 12 KB

**Sheet: Runs**

| FD-40 prototype 0007   bench run log   notebook LN-118 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Date | Fluid | T\_C | p\_bar\_g | Baro\_kPa | Orient | Drive | f\_res\_Hz | BW\_Hz | Status | Remarks |
| R-401 | 2026-08-17 | AIR | 20.04 | 0 | 97.3 | V | 1 | 1187.36 | 0.1584 | OK |   |
| R-402 | 2026-08-17 | AIR | 29.99 | 0 | 97.3 | V | 1 | 1185.07 | 0.1574 | OK |   |
| R-403 | 2026-08-17 | AIR | 40.02 | 0 | 97.3 | V | 1 | 1182.73 | 0.1588 | OK |   |
| R-404 | 2026-08-17 | AIR | 50.04 | 0 | 97.3 | V | 1 | 1180.37 | 0.1577 | OK |   |
| R-405 | 2026-08-18 | AIR | 59.98 | 0 | 97.6 | V | 1 | 1177.99 | 0.1581 | OK |   |
| R-406 | 2026-08-18 | AIR | 69.99 | 0 | 97.6 | V | 1 | 1175.57 | 0.1583 | OK |   |
| R-407 | 2026-08-18 | AIR | 20.04 | 0 | 97.6 | V | 1 | 1187.36 | 0.1579 | OK | return to 20 |
| R-408 | 2026-08-18 | AIR | 11.99 | 0 | 97.6 | V | 1 | 1189.19 | 0.1583 | OK |   |
| R-409 | 2026-08-18 | AIR | 4.98 | 0 | 97.6 | V | 1 | 1190.77 | 0.1585 | OK |   |
| R-410 | 2026-08-18 | AIR | 20.03 | 0 | 97.6 | V | 1 | 1187.36 | 0.1585 | OK | return to 20 |
| R-411 | 2026-08-19 | HEP | 20.03 | 0 | 97.2 | V | 1 | 1135.54 | 0.5517 | OK |   |
| R-412 | 2026-08-19 | HEP | 19.97 | 0 | 97.2 | V | 1 | 1135.55 | 0.5549 | OK | refill |
| R-413 | 2026-08-19 | ETH | 20.02 | 0 | 97.2 | V | 1 | 1127.98 | 0.8818 | OK |   |
| R-414 | 2026-08-19 | ETH | 20 | 0 | 97.2 | V | 1 | 1127.98 | 0.8864 | OK | refill |
| R-415 | 2026-08-19 | TOL | 20.02 | 0 | 97.2 | V | 1 | 1122.74 | 0.6794 | OK |   |
| R-416 | 2026-08-19 | TOL | 19.97 | 0 | 97.2 | V | 1 | 1122.75 | 0.6803 | OK | refill |
| R-417 | 2026-08-20 | H2O | 20.03 | 0 | 97 | V | 1 | 1113.76 | 0.8751 | OK |   |
| R-418 | 2026-08-20 | H2O | 20.04 | 0 | 97 | V | 1 | 1113.76 | 0.8786 | OK | refill |
| R-419 | 2026-08-20 | NAC | 20.03 | 0 | 97 | V | 1 | 1108.9 | 0.968 | OK |   |
| R-420 | 2026-08-20 | NAC | 19.98 | 0 | 97 | V | 1 | 1108.91 | 0.9608 | OK | refill |
| R-421 | 2026-08-20 | CAC | 20.02 | 0 | 97 | V | 1 | 1101.8 | 1.2207 | OK |   |
| R-422 | 2026-08-20 | CAC | 19.97 | 0 | 97 | V | 1 | 1105.23 | 1.2284 | VOID | bubble on tine root, seen through window. repeat |
| R-423 | 2026-08-20 | CAC | 20.02 | 0 | 97 | V | 1 | 1101.8 | 1.2278 | OK | refill |
| R-424 | 2026-08-21 | U28 | 19.98 | 0 | 97.5 | V | 1 | 1095.01 | 1.3475 | OK |   |
| R-425 | 2026-08-21 | U28 | 20.04 | 0 | 97.5 | V | 1 | 1095.01 | 1.3374 | OK | refill |
| R-426 | 2026-08-21 | U32 | 20 | 0 | 97.5 | V | 1 | 1092.2 | 1.5491 | OK |   |
| R-427 | 2026-08-21 | U32 | 20.01 | 0 | 97.5 | V | 1 | 1092.2 | 1.5602 | OK | refill |
| R-428 | 2026-08-21 | PCE | 20.01 | 0 | 97.5 | V | 1 | 1074.22 | 0.9421 | OK |   |
| R-429 | 2026-08-21 | PCE | 19.99 | 0 | 97.5 | V | 1 | 1074.22 | 0.9312 | OK | refill |
| R-430 | 2026-08-25 | VS-3 | 19.99 | 0 | 97.8 | V | 1 | 1122.46 | 1.5181 | OK |   |
| R-431 | 2026-08-25 | VS-3 | 25.01 | 0 | 97.8 | V | 1 | 1121.63 | 1.4086 | OK |   |
| R-432 | 2026-08-25 | VS-3 | 40.01 | 0 | 97.8 | V | 1 | 1119.1 | 1.1895 | OK | after warm-up |
| R-433 | 2026-08-25 | VS-3 | 25.01 | 0 | 97.8 | V | 1 | 1121.64 | 1.4162 | OK |   |
| R-434 | 2026-08-25 | VS-6 | 20.01 | 0 | 97.8 | V | 1 | 1121.69 | 2.2329 | OK |   |
| R-435 | 2026-08-25 | VS-6 | 25 | 0 | 97.8 | V | 1 | 1120.92 | 2.0448 | OK |   |
| R-436 | 2026-08-25 | VS-6 | 40.01 | 0 | 97.8 | V | 1 | 1118.48 | 1.6126 | OK | after warm-up |
| R-437 | 2026-08-25 | VS-6 | 25.02 | 0 | 97.8 | V | 1 | 1120.91 | 2.0604 | OK |   |
| R-438 | 2026-08-26 | VS-20 | 20 | 0 | 97.6 | V | 1 | 1121.17 | 4.4667 | OK |   |
| R-439 | 2026-08-26 | VS-20 | 24.99 | 0 | 97.6 | V | 1 | 1120.57 | 3.9285 | OK |   |
| R-440 | 2026-08-26 | VS-20 | 40.01 | 0 | 97.6 | V | 1 | 1118.44 | 2.7829 | OK | after warm-up |
| R-441 | 2026-08-26 | VS-20 | 25 | 0 | 97.6 | V | 1 | 1120.57 | 3.9436 | OK |   |
| R-442 | 2026-08-26 | VS-60 | 20 | 0 | 97.6 | V | 1 | 1118.65 | 8.476 | OK |   |
| R-443 | 2026-08-26 | VS-60 | 25 | 0 | 97.6 | V | 1 | 1118.42 | 7.1813 | OK |   |
| R-444 | 2026-08-26 | VS-60 | 40.01 | 0 | 97.6 | V | 1 | 1116.98 | 4.69 | OK | after warm-up |
| R-445 | 2026-08-26 | VS-60 | 24.98 | 0 | 97.6 | V | 1 | 1118.43 | 7.0979 | OK |   |
| R-446 | 2026-08-27 | VS-200 | 20.01 | 0 | 97.1 | V | 1 | 1114.08 | 16.0354 | OK |   |
| R-447 | 2026-08-27 | VS-200 | 25 | 0 | 97.1 | V | 1 | 1114.61 | 13.1477 | OK |   |
| R-448 | 2026-08-27 | VS-200 | 39.98 | 0 | 97.1 | V | 1 | 1114.49 | 8.0082 | OK | after warm-up |
| R-449 | 2026-08-27 | VS-200 | 24.99 | 0 | 97.1 | V | 1 | 1114.61 | 13.2125 | OK |   |
| R-450 | 2026-09-01 | H2O | 4.99 | 0 | 97.4 | V | 1 | 1116.81 | 1.0493 | OK | degassed |
| R-451 | 2026-09-01 | H2O | 20 | 0 | 97.4 | V | 1 | 1113.77 | 0.8828 | OK | degassed |
| R-452 | 2026-09-01 | H2O | 39.96 | 0 | 97.4 | V | 1 | 1109.83 | 0.7354 | OK | degassed |
| R-453 | 2026-09-01 | H2O | 60.01 | 0 | 97.4 | V | 1 | 1105.94 | 0.6363 | OK | degassed |
| R-454 | 2026-09-01 | H2O | 39.97 | 0 | 97.4 | V | 1 | 1109.83 | 0.7298 | OK | degassed |
| R-455 | 2026-09-01 | H2O | 5.02 | 0 | 97.4 | V | 1 | 1116.8 | 1.0539 | OK | degassed |
| R-456 | 2026-09-03 | H2O | 20.01 | 0 | 97.9 | V | 1 | 1113.77 | 0.8695 | OK | pressure pot, hand pump |
| R-457 | 2026-09-03 | H2O | 20 | 10 | 97.9 | V | 1 | 1113.77 | 0.8766 | OK | pressure pot, hand pump |
| R-458 | 2026-09-03 | H2O | 20.01 | 25 | 97.9 | V | 1 | 1113.77 | 0.8722 | OK | pressure pot, hand pump |

… (31 more rows in the original file)

**Sheet: Columns**

| Column | Meaning |
|---|---|
| T\_C | Bath temperature at the tines, °C |
| p\_bar\_g | Cell pressure above atmospheric, bar |
| Baro\_kPa | Station barometer in the lab that day, not corrected to sea level, kPa |
| Orient | V fork vertical, tines down. H fork horizontal |
| Drive | Drive level, 1 is normal |
| f\_res\_Hz | Loop frequency with tine velocity in phase with drive force, mean of 64 |
| BW\_Hz | Frequency at +45° minus frequency at −45° of loop phase, size only, mean of 64 |
| Status | OK or VOID |
| Fluid code | Fluid |
| AIR | Cell empty, dry air |
| H2O | Deionized water |
| HEP | n-Heptane, HPLC grade |
| ETH | Ethanol, anhydrous |
| TOL | Toluene |
| NAC | Sodium chloride brine, 10 % w/w |
| CAC | Calcium chloride brine, 20 % w/w |
| U28 | UAN-28 solution |
| U32 | UAN-32 solution |
| PCE | Tetrachloroethylene |
| VS-3 | Viscosity standard VS-3, Osage Reference Materials |
| VS-6 | Viscosity standard VS-6, Osage Reference Materials |
| VS-20 | Viscosity standard VS-20, Osage Reference Materials |
| VS-60 | Viscosity standard VS-60, Osage Reference Materials |
| VS-200 | Viscosity standard VS-200, Osage Reference Materials |
| SUSP | 10-30-0 suspension fertilizer with attapulgite clay |

## FW-0427\_signal\_interface\_revB.pdf

[Open the file](inputs/FW-0427_signal_interface_revB.pdf) · PDF, 44 KB

```
FW-0427 rev B    Cherokee Strip Instrument Company
Page 1
FW-0427. FD-40 signal interface and arithmetic
Adam Hall, firmware. Revision B, 28 September 2026.
1. What the transmitter measures
Ten times a second the loop delivers the quantities below, by the same method and with the same
definitions as the bench electronics (LN-118). Accuracy is at 95 %, for the production unit over two years and
the full ambient range. The errors are independent of one another.
Signal
Meaning
Unit
Accuracy in service
FRES
loop resonance frequency
Hz
±4 ppm of reading
BW
frequency at +45° minus frequency at −45°
Hz
±1.5 % of reading
TEMP
platinum probe in the tine root
°C
±0.15 °C
2. What it does not measure
There is no pressure transmitter in the FD-40. A constant LINE_P, in bar gauge, can be entered at
commissioning. It is 0 unless somebody sets it. Viscosity is an output only, and nothing in the field will
supply it.
3. Arithmetic available
Single pass. The density and viscosity expressions must be closed forms in FRES, BW, TEMP and LINE_P. No
iteration and no lookup tables. Add, subtract, multiply, divide and square root are available, in IEEE double
precision.
4. Coefficients
Eight coefficient slots, C1 to C8, each entered as a decimal with up to seven significant digits. They are set
per fork at calibration. Reference temperature is 20 °C and reference pressure is 0 bar gauge.
5. Outputs
Density in kg/m³ to 0.1. Dynamic viscosity in mPa·s to three significant digits. One status word. Bit 4, “result
outside stated accuracy”, is free, and I need a test for it that uses only the signals above.
6. Open items
6.1 The density and viscosity expressions.
6.2 The test for status bit 4.
6.3 Worked values to check the code against. The six September field readings would do.
```

## LN-118\_bench\_notebook.docx

[Open the file](inputs/LN-118_bench_notebook.docx) · Word document, 40 KB

FD-40 insertion fork, prototype serial 0007. Bench characterization.  
Kept by Minh Stephens, test technician. Typed from the handwritten book; run numbers refer to FD-40_run_log.xlsx.

#### Mon 17 Aug 2026

Fork 0007 received from assembly with the 316L rod tines per drawing FD-40-102. Mounted vertical in the 6-inch glass-windowed cell, clamp torqued to 25 N·m. Loop electronics rev D. Clearance from the tines to the cell wall is more than 40 mm all round, and the cell is filled to 60 mm above the tine roots for every liquid.

The loop locks so that tine velocity is in phase with the drive force. That gives f_res. It then steps the phase to +45° and to −45° and records the two frequencies; BW is the gap between them. Each logged value is the mean of 64 readings. Bath thermometer is the F-14 platinum probe, calibrated in June, good to 0.01 °C.

Started with the cell empty and dry, stepping the jacket up: R-401 to R-404. Station barometer 97.3 kPa. With nothing in the cell there is still a bandwidth of about 0.158 Hz and it doesn’t change with temperature.

#### Tue 18 Aug

Finished the empty-cell temperature steps, R-405 to R-410, 60 and 70 °C then down to 5 °C and home to 20. Came back to the same frequency within a couple of mHz both times. Checked for condensation at 5 °C through the window, none; dry air purge was on.

#### Wed 19 to Fri 21 Aug

Thin liquids at 20 °C, two fills of each: heptane, ethanol, toluene, water, two brines, UAN-28, UAN-32, perc. Rinsed with the next liquid or with ethanol, then dried, between changes. R-411 to R-429.

R-422 is void. A bubble was sitting in the root between the tines and the frequency was more than 3 Hz high. Tipped it out and repeated as R-423.

The UAN samples were drawn by Tammy Padilla at the Enid Farmers Fertilizer terminal on 20 Aug. Donna Hamilton ran density and viscosity on our own densitometer and capillary viscometer, report QA-2231.

#### Tue 25 to Thu 27 Aug

Viscosity standards from Osage Reference Materials, five grades, each at 20, 25, 40 and 25 again. R-430 to R-449. Allowed 40 minutes to settle at each temperature. The heavy one, VS-200, took over an hour.

VS-200 at 20 °C has a bandwidth of 16 Hz. The loop still locks cleanly.

#### Tue 1 Sep

Degassed deionized water at 5, 20, 40, 60 and back down. R-450 to R-455. Atmospheric.

#### Thu 3 Sep

Moved fork to the pressure pot, degassed water at 20 °C, hand pump, up to 100 bar gauge and back down. R-456 to R-465. Jacket on the pot held the bath temperature within 0.01 °C. Waited ten minutes after each step for the pumping heat to go away.

#### Tue 8 and Wed 9 Sep

Back in the glass cell, water. Six pairs, fork vertical and then the whole cell turned on its side: R-466 to R-477. Next day drive level 1, 2 and 4 in turn, three rounds: R-478 to R-486. Level 1 is the normal drive, about 2 µm at the tip in water.

#### Tue 15 Sep

Rebecca Austin at Enid Farmers asked whether the fork would do for their suspension fertilizer, so I ran some. 10-30-0 with attapulgite clay, from the nurse tank, stirred hard and poured. R-487 to R-489.

Weighing cup gives 1412.3 kg/m³ at 20 °C, mean of three, ±0.5. On the spindle viscometer it reads 1,140 mPa·s at 10 rpm and 265 mPa·s at 100 rpm, same spindle, same cup.

#### Fri 18 Sep. What I saw

Evelyn asked me to finish with a plain list, so here it is.

O-1. The heavier the liquid, the lower the frequency. For the thin liquids at 20 °C plus the empty cell, density against period squared is a straight line: density = 10,289 × (1000/f)² − 7,297, with f in Hz. Everything is within about 3 kg/m³ of it.

O-2. Thick oils read heavy on that line. At 20 °C, VS-3 reads 5 kg/m³ heavy, VS-6 10, VS-20 26, VS-60 56 and VS-200 112. Another way to say it: at 25 °C the oils lose 3.2 Hz for every factor of ten in viscosity.

O-3. The thicker the liquid, the wider the resonance. On log-log paper, bandwidth against viscosity has a slope of 0.48 for the oils at 25 °C and 0.46 for all the liquids together. I was told to expect a square root and it isn’t quite.

O-4. A warm fork runs slow. I get −197 ppm per °C in air from 5 to 70 °C and −178 ppm per °C in water from 5 to 60 °C. I don’t know which of the two to give Adam.

O-5. Pressure does nothing. From 0 to 100 bar in water, up and down, the frequency stayed within 5 ppm. The fork doesn’t feel pressure.

O-6. Which way up it is mounted makes no difference. Lying down came out about 11 ppm lower than upright, and that is nothing.

O-7. Drive level makes no difference, 1 to 4.

O-8. The empty cell is the zero-density point: 1187.36 Hz at 20 °C.

O-9. The suspension fertilizer is odd. The bandwidth is about what I’d expect from an oil near 100 mPa·s, which is neither of the spindle numbers.

M. Stephens, 18 Sep 2026. Witnessed D. Hamilton.

## Re\_FD-30\_formula.eml

[Open the file](inputs/Re_FD-30_formula.eml) · email, 2 KB

```
From: Scott Salazar <scott.salazar@cherokeestripinstrument.com>
To: Evelyn Crabtree <evelyn.crabtree@cherokeestripinstrument.com>
Cc: Minh Stephens <minh.stephens@cherokeestripinstrument.com>, Adam Hall <adam.hall@cherokeestripinstrument.com>
Date: Tue, 06 Oct 2026 16:22:10 -0500
Subject: Re: FD-30 formula, for the FD-40

Evelyn,

Here is what the FD-30 has used since 2011, from my old calibration file:

    rho_0 = K0 + K1*tau + K2*tau^2          tau = 1/f, in microseconds
    rho_20 = rho_0 * (1 + K18*(T - 20)) + K19*(T - 20)
    rho = rho_20 - KV*eta                   eta in mPa.s, typed in by the customer

K0, K1 and K2 came from a least squares fit to air, heptane, water and perc.
K18 and K19 came from water at two temperatures. KV was about 0.4 for the
FD-30 and we got it from one oil at 60 mPa.s.

It did what we asked of it. Nearly everything we sold it for was thinner than
10 mPa.s, and the customer knew his viscosity. Nobody measured bandwidth in
those days, so there was nothing else to go on. You could refit the same form
to Minh's runs in an afternoon if you want a starting point, but I never
worked out why it had that form, and I'd be glad to see somebody do it
properly before I retire.

The FD-30 was never used above 10 bar, so I have nothing on pressure.

Scott

On Mon, 5 Oct 2026 at 09:41, Evelyn Crabtree wrote:
> Scott, would you send round whatever we have on the FD-30 density formula?
> I'm getting the FD-40 mathematics written up and I'd like the history to
> hand.
> Evelyn
```

## Reference\_fluids\_ORM-26-07715\_and\_QA-2231.pdf

[Open the file](inputs/Reference_fluids_ORM-26-07715_and_QA-2231.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
ORM-26-07715 and QA-2231, filed together by D. Hamilton 24 Aug 2026
Page 1
Osage Reference Materials, Inc.
Tulsa, Oklahoma. Certificate of analysis ORM-26-07715. Issued 22 July 2026, valid 24 months unopened.
Customer: Cherokee Strip Instrument Company, Enid, OK. PO 88214. Contents: five Newtonian mineral-oil
viscosity standards, 500 mL each.
Standard
Lot
T, °C
Kinematic viscosity, mm²/s
Density, kg/m³
VS-3
26031
20.00
4.436
865.0
VS-3
26031
25.00
3.830
861.6
VS-3
26031
40.00
2.636
851.4
VS-6
26044
20.00
10.36
870.8
VS-6
26044
25.00
8.554
867.4
VS-6
26044
40.00
5.253
857.4
VS-20
26052
20.00
44.38
862.1
VS-20
26052
25.00
33.88
858.9
VS-20
26052
40.00
17.03
849.3
VS-60
25987
20.00
163.9
869.4
VS-60
25987
25.00
117.2
866.2
VS-60
25987
40.00
49.76
856.8
VS-200
26060
20.00
582.4
881.0
VS-200
26060
25.00
395.3
877.9
VS-200
26060
40.00
147.0
868.6
Expanded uncertainty (k = 2): kinematic viscosity 0.2 % of value, density 0.1 kg/m³. Values are at
atmospheric pressure. Kinematic viscosity by master capillary viscometer, traceable to water at 20 °C.
Density by oscillating U-tube.
Released electronically by the ORM quality office.

--- page 2 of 2 ---
ORM-26-07715 and QA-2231, filed together by D. Hamilton 24 Aug 2026
Page 2
Cherokee Strip Instrument Company quality laboratory
Report QA-2231. 21 August 2026. Donna Hamilton. Liquids used in FD-40 bench runs R-411 to R-429.
Code
Liquid
Lot or sample
T, °C
Density, kg/m³
Viscosity, mm²/s
HEP
n-Heptane, HPLC grade
Lot HX-4471
15.00
688.00
0.625
HEP
n-Heptane, HPLC grade
Lot HX-4471
20.00
683.75
0.599
HEP
n-Heptane, HPLC grade
Lot HX-4471
25.00
679.50
0.574
ETH
Ethanol, anhydrous
Lot 200P-118
15.00
793.67
1.657
ETH
Ethanol, anhydrous
Lot 200P-118
20.00
789.42
1.514
ETH
Ethanol, anhydrous
Lot 200P-118
25.00
785.17
1.384
TOL
Toluene
Lot TL-9032
15.00
871.53
0.718
TOL
Toluene
Lot TL-9032
20.00
866.88
0.681
TOL
Toluene
Lot TL-9032
25.00
862.23
0.646
NAC
Sodium chloride brine, 10 % w/w
Batch 26-08-A
15.00
1072.49
1.242
NAC
Sodium chloride brine, 10 % w/w
Batch 26-08-A
20.00
1070.74
1.113
NAC
Sodium chloride brine, 10 % w/w
Batch 26-08-A
25.00
1068.99
0.997
CAC
Calcium chloride brine, 20 % w/w
Batch 26-08-B
15.00
1179.36
1.859
CAC
Calcium chloride brine, 20 % w/w
Batch 26-08-B
20.00
1177.46
1.665
CAC
Calcium chloride brine, 20 % w/w
Batch 26-08-B
25.00
1175.56
1.492
U28
UAN-28 solution
Terminal, 20 Aug
15.00
1285.60
1.965
U28
UAN-28 solution
Terminal, 20 Aug
20.00
1282.60
1.760
U28
UAN-28 solution
Terminal, 20 Aug
25.00
1279.60
1.577
U32
UAN-32 solution
Terminal, 20 Aug
15.00
1328.45
2.592
U32
UAN-32 solution
Terminal, 20 Aug
20.00
1325.35
2.310
U32
UAN-32 solution
Terminal, 20 Aug
25.00
1322.25
2.059
PCE
Tetrachloroethylene
Lot PC-2206
15.00
1631.00
0.572
PCE
Tetrachloroethylene
Lot PC-2206
20.00
1622.75
0.548
PCE
Tetrachloroethylene
Lot PC-2206
25.00
1614.50
0.525
Density by bench densitometer DM-2, expanded uncertainty 0.05 kg/m³. Viscosity is kinematic, by glass
capillary, expanded uncertainty 0.5 %. All at atmospheric pressure.
Deionized water, reference values used in the laboratory
T, °C
Density, kg/m³
Dynamic viscosity, mPa·s
5
999.97
1.5182
10
999.70
1.3059
15
999.10
1.1375
20
998.21
1.0016
25
997.05
0.8900
30
995.65
0.7972
40
992.22
0.6527
50
988.04
0.5465
60
983.20
0.4660
At 101.325 kPa, from the standard steam-table formulation.
```

## field\_readings\_2026-09.csv

[Open the file](inputs/field_readings_2026-09.csv) · CSV table, 1 KB

| tag | date | time | fork\_serial | service | T\_C | p\_bar\_g | f\_res\_Hz | BW\_Hz | read\_by |
|---|---|---|---|---|---|---|---|---|---|
| FR-1 | 2026-09-21 | 09:14 | 0007 | UAN-32 storage tank 7, recirculation line | 14.2 | 1.8 | 1093.126 | 1.6824 | T. Padilla |
| FR-2 | 2026-09-22 | 10:52 | 0007 | Condensate, pipeline custody skid, upstream of the choke | 31.4 | 68.0 | 1129.406 | 0.6598 | T. Padilla |
| FR-3 | 2026-09-22 | 14:31 | 0007 | Crude oil, gathering tank battery | 24.6 | 2.4 | 1117.985 | 4.5412 | T. Padilla |
| FR-4 | 2026-09-24 | 08:47 | 0007 | Heavy crude blend, truck unload line | 22.3 | 3.1 | 1110.295 | 12.9969 | T. Padilla |
| FR-5 | 2026-09-25 | 13:20 | 0007 | 10-30-0 suspension fertilizer (attapulgite clay), nurse tank | 18.9 | 1.2 | 1084.29 | 9.3772 | T. Padilla |
| FR-6 | 2026-09-24 | 15:06 | 0007 | Produced water, separator water leg | 57.7 | 6.2 | 1099.961 | 0.7415 | T. Padilla |
