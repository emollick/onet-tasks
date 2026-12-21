# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MM4\_downselect\_memo.docx

[Open the file](output/MM4_downselect_memo.docx) · Word document, 131 KB

**To:** Frank Ryan **From:** Maxine Jackson **Cc:** Folake Kennedy **Date:** 19 May 2026  
**For decision:** Thursday 21 May 2026

#### The pick

**Tape out MM4-D, with each hinge shortened from 1,300 to 1,150 µm, sealed in ordinary dry air.** It is the thick-layer design (75 µm silicon). On my numbers every unit we ship meets all eight must-have requirements, and an accepted module costs about \$40 against the \$48 target.

**It misses one target, R9**, process capability on scan resonance: Cpk 0.64 against 1.33. About one die in twenty will resonate outside the range the controller can lock to. We find those with a test on the wafer and scrap them, and the \$40 already pays for that.

**I need three things from you:** approval of D at 1,150 µm; a written waiver of R9 (the requirements document lets the VP Engineering waive it); and release of \$97,600, made up of the mask set at \$58,500, a first lot of 12 wafers at \$32,640 and package tooling at \$6,500. The masks should go out only after the short bench check in the first line of the risk table.

**The fallback is MM4-A sealed at low pressure.** It costs about \$76 a module, \$36 more than D, or \$192,000 over the programme.

#### What we are choosing between

The MM4 mirror is the fast axis of the GS-7 handheld mine scanner. It is a 2 mm silicon disc on two thin straight hinges, etched from one layer of silicon, that twists at its natural frequency and sweeps the 905 nm beam. Comb electrodes round the rim drive it, pulsed at twice the scan frequency. All five concepts use the same disc. They differ in layer thickness, hinge and comb. The layouts are frozen except for hinge length, which sets the frequency.

Two facts drive the result, and neither was in our earlier model:

- **The mirror must swing 11.55°, not 10°.** Only the part of the sweep above half peak speed counts as usable (R1). That is ±60° of phase, or sin 60° = 87 % of the swing. For 40° usable, the full optical sweep is 46.2°, which is ±11.55° at the mirror.

- **Tierra Alta changed its etcher last November.** The new tool takes 1.4 µm off every line instead of 0.5 µm, slopes the sidewalls twice as much, and varies far more from lot to lot. Hinges about 25 µm wide come out 2 to 3 µm thinner on average, so every concept runs slow as drawn. Run 1, our only test mirrors, came off the old tool.

#### The five compared

| **S = must have, T = target**              | **A**               | **B**                | **C**               | **D**              | **E**              |
|--------------------------------------------|---------------------|----------------------|---------------------|--------------------|--------------------|
| Layer / hinge width drawn, µm              | 50 / 25.2           | 30 / 34              | 50 / 32             | 75 / 24.2          | 50 / 22            |
| **Hinge length**, µm, drawn → needed       | 1,360 → 1,200       | 1,670 → 1,450        | 2,290 → 2,120       | 1,300 → **1,150**  | 890 → 785          |
| R3 (S) mean resonance, 2,000–2,240 Hz      | **1,993** → 2,122   | **1,977** → 2,122    | 2,040 → 2,120       | **1,992** → 2,118  | **1,991** → 2,120  |
| Share of die inside the R3 range           | 39 → 98 %           | 4 → 100 %            | 86 → 100 %          | 39 → 95 %          | 38 → 95 %          |
| R9 (T) Cpk, 1.33 or more                   | **\<0** → **0.74**  | **\<0** → 2.02       | **0.44** → **1.27** | **\<0** → **0.64** | **\<0** → **0.66** |
| R4 (S) sideways ÷ scan, \>1.1, not 1.8–2.2 | 1.17 → 1.32         | 1.41 → 1.62          | **0.76** → **0.83** | 1.13 → 1.28        | 1.75 → **1.98**    |
| R5 (S) drive in air, 110 V or less         | **126**             | **117**              | 100                 | 89                 | 98                 |
| R6 (S) moving flatness, 100 nm or less     | 87                  | **265**              | 92                  | 40                 | 92                 |
| R7 (S) static curvature, 5 m or more       | 5.3                 | **1.9**              | 5.3                 | 11.9               | 5.3                |
| R8 (S) hinge stress, 450 MPa or less       | 273                 | 189                  | 181                 | 293                | 375                |
| Package needed to meet R5                  | low pressure        | low pressure         | air                 | air                | air                |
| R10 (T) cost per module, \$48 or less      | **\$85** → **\$76** | **\$169** → **\$76** | \$44 → \$43         | **\$50** → \$40    | \$46 → \$39        |
| **Verdict**                                | Fallback            | Out: R6, R7          | Out: R4             | **Build**          | Out: R4            |

Where a cell has an arrow, the first figure is at the drawn length and the second at the needed length. Other rows are at the needed length; the only verdict there that changes at the drawn length is B’s voltage (104 V, a pass). Red = misses. Voltage and flatness are for the worst unit shipped; curvature is for the worst film stress and thinnest layer. R1 and R2 are met by swinging to 11.55° and shipping nothing below 2,000 Hz. A’s drive voltage falls to about 42 V at low pressure. R4 also covers up-down, rocking and in-plane turning modes, which clear in every concept. All new lengths are within the 300 µm the die outline allows.

#### Why the others fall away

**B (thin, 30 µm) is too floppy.** Its frequency is the least sensitive to the etch, which is why it looked attractive. But inertia bends a plate in proportion to 1/thickness², and bow from the gold film follows the same law. It misses flatness by 2.6 times and curvature by more than half. Hinge length cannot fix either.

**C (long, wide hinge) has a sideways mode below the scan frequency,** at about 1,750 Hz. This is the disc sliding in its own plane on the hinges. Raising it enough would take a hinge about 700 µm shorter than drawn, which puts the scan far above 2,240 Hz.

**E (short, narrow hinge) is the closest rival.** At the length that centres its frequency, its sideways mode sits almost exactly on the drive frequency. At its drawn length it just clears that band (1.75 against 1.80), but then only 38 % of die are in range and it costs \$46. A compromise length trades one problem for the other. D has more room on voltage, flatness, curvature and stress.

**A (the Run 1 carry-over) needs too much voltage in air.** You can check this without my model. A Run 1 mirror with nearly the same hinge needed 100.5 V at 10° and 2,285 Hz. Voltage goes with swing and with the square root of frequency, so at 11.55° and 2,120 Hz it needs 112 V. The new etch opens the comb gaps and takes that to 122 V typical. Low pressure cures it, but that package costs \$43.80 a die against \$14.60.

**D passes because it is thick.** The plate is stiff, and the longer comb on a 75 µm layer keeps the voltage down even with a wider gap.

#### What the etch will really give us

Tierra Alta has run eight lots on the new tool. I took each lot’s measured line loss and sidewall angle and worked out where D would have landed (bars are ±3 sigma across a wafer).

(picture: Predicted MM4-D scan resonance for each of the eight DRIE-3 lots at 1,150 and 1,300 um hinge length, against the 2,000 to 2,240 Hz range)

At the drawn length most die would be too slow, and the sideways mode would fall to 1.08 times the scan once hinge flex and comb pull are allowed for. At 1,150 µm seven of the eight lots land well inside the range and the worst, TA26031, loses about half its die. Nearly all the spread is between lots: 58 Hz (1 sigma) lot to lot against 19 Hz within one. The process guide quotes only the within-wafer part, which is how our earlier model gave D a Cpk of 2.

**Why R9 is worth waiving.** Cpk protects us against shipping or paying for bad units. The controller follows each mirror individually, so units need not match; they only need to be in range. Every die is tested on the wafer, to 2,008 to 2,230 Hz so that it stays in range from −20 to +50 °C. One lot gives about 7,600 good die before that test and we need 5,680, so even a lot with a quarter of its die out of range covers all 5,400 modules. The only concept that meets R9 is B, which fails two must-haves.

#### Cost of an accepted module

| **\$ per accepted module, over 5,400** | **One-time** | **Wafers, test, dicing** | **Assembly** | **Final test** | **Total** |
|----------------------------------------|--------------|--------------------------|--------------|----------------|-----------|
| D in air (pick)                        | 12.04        | 6.48                     | 15.36        | 6.22           | **40.10** |
| A at low pressure (fallback)           | 14.72        | 5.07                     | 49.66        | 6.22           | **75.68** |

Wafers are bought in whole lots of 12, so cost moves in steps. There is about a 93 % chance one lot of D covers the programme (\$39.66). If we need a second, the total is \$45.71, still under target. A third would take it to \$51.75.

#### How far to trust these numbers

Steven’s model matched Run 1 to within 1 %, but two errors were cancelling. It used the hinge width as drawn, which is too wide, and one average stiffness for silicon, which is too soft for these hinges. Its error drifted steadily with hinge width. With measured widths and silicon’s directional stiffness, the new model matches all four Run 1 hinge widths to 1 %, with no drift, before any adjustment. Run 1 also showed 1.4 times the computed air damping; I carry that factor through, and the drive voltages then match the bench to 1 %.

Three results you can check by hand:

- **Curvature.** R = M·t² / (6·σ·t_film), with M = 180 GPa for (100) silicon, 120 MPa film stress and a 0.1 µm film. That gives 2.3, 6.3 and 14.1 m for 30, 50 and 75 µm layers.

- **D’s sideways mode.** Stiffness is 2·E·t·w³/L³ = 166 N/m, with E = 169 GPa, t = 75 µm, L = 1,150 µm and w = 21.5 µm, the etched mean width. On a moving mass of 0.576 mg that is 2,700 Hz.

- **D’s drive voltage.** V = θ·√(π·b·ω/C) balances drive energy against damping over a cycle. With θ = 0.2015 rad, ω = 13,310 rad/s, b = 1.62 × 10⁻¹¹ N·m·s and C = 3.47 pF for the etched gap, V is 89 V before the 1 % bench correction.

Run 1 tells us nothing about the sideways mode, flatness in motion, a 75 µm layer or low pressure. Those results are calculation only.

#### What could still go wrong

| **Risk**                                                                                                                                             | **How big**                                                                                                                                      | **What to do**                                                                                                                                                                                                                    |
|------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sideways mode lower than calculated.** Never measured on any of our mirrors.                                                                       | Calculated at 1.28 × scan. Flexing hinge ends and comb pull could bring it to 1.22. The limit is 1.10, so we have about 10 % in hand.            | **Before mask release:** Jessica finds the mode on existing Run 1 die. I predict about 2,270, 2,950, 3,680 and 4,460 Hz for the 22, 26, 30 and 34 µm hinges. If any is more than 10 % low, hold the masks.                        |
| **The first lot lands off centre.** Only two of the eight lots were 75 µm, and the four 50 µm lots have drifted steadily worse (1.2 to 2.2 µm loss). | 7 % chance that one lot is not enough. A second costs \$32,640 and 13 weeks. If lot spread is really double, 21 %, and the average cost is \$41. | With the order, Omar asks for a ±0.5 µm lot limit with a hold after the device etch. Tierra Alta offers to quote this. It would lift frequency yield to nearly 100 %. The price is not known.                                     |
| **Drive voltage higher than calculated.** The etched gap is wider than any we have tested.                                                           | 88 V typical. Hot air and the larger swing could make it 94 V. The limit is 110 V.                                                               | Before mask release: drive Run 1 die to 11.55°. I predict 104 V for the 22 µm hinge and 116 V for the 26 µm. If D still comes in high, the same die can go in the low-pressure package at about \$77 a module, with no new masks. |
| **One lot supplies three years of product.**                                                                                                         | A hidden fault would reach every module.                                                                                                         | Assemble and test about 100 modules first, with flatness in motion and a life test. Tierra Alta does not supply fatigue data. Bank the other die; storage is free for 48 months.                                                  |

#### The fallback and what it costs

If the bench check rules D out before mask release, build MM4-A with 1,200 µm hinges in the 5 mbar package. That adds \$36 a module (\$192,000 over the programme) and misses the R10 cost target as well as R9 (Cpk 0.74). If we switch after D’s first lot, add a second mask set (\$58,500), up to \$39,000 already spent on D, and at least 16 weeks. The total is then about \$290,000.

A buys only a little more room on the sideways mode: it survives a 15 % error against D’s 10 %. A worse bench result would rule out both and send us back to layout. A’s curvature is also tighter. It passes at room temperature (5.3 m worst case), but I calculate about 4 m at −20 °C, where D still has 9 m. R7 gives no temperature, so Amy would need to rule on that. We have no low-pressure test data at all.

## model/data/damping\_cfd\_export.csv

[Open the file](output/model/data/damping_cfd_export.csv) · CSV table, 1 KB

| geometry | ambient | pressure\_mbar | gap\_um\_as\_meshed | b\_plate\_Nms | b\_comb\_Nms | b\_total\_Nms |
|---|---|---|---|---|---|---|
| RUN1 | air | 1013 | 4 | 6.400e-12 | 3.134e-12 | 9.534e-12 |
| RUN1 | low\_pressure | 5 | 4 | 5.440e-13 | 4.388e-13 | 9.828e-13 |
| MM4-A | air | 1013 | 4 | 6.400e-12 | 3.134e-12 | 9.534e-12 |
| MM4-A | low\_pressure | 5 | 4 | 5.440e-13 | 4.388e-13 | 9.828e-13 |
| MM4-B | air | 1013 | 4 | 6.496e-12 | 3.970e-12 | 1.047e-11 |
| MM4-B | low\_pressure | 5 | 4 | 5.522e-13 | 5.558e-13 | 1.108e-12 |
| MM4-C | air | 1013 | 4 | 6.426e-12 | 6.269e-12 | 1.269e-11 |
| MM4-C | low\_pressure | 5 | 4 | 5.462e-13 | 8.777e-13 | 1.424e-12 |
| MM4-D | air | 1013 | 5 | 6.349e-12 | 8.017e-12 | 1.437e-11 |
| MM4-D | low\_pressure | 5 | 5 | 5.396e-13 | 1.122e-12 | 1.662e-12 |
| MM4-E | air | 1013 | 4 | 6.419e-12 | 6.269e-12 | 1.269e-11 |
| MM4-E | low\_pressure | 5 | 4 | 5.456e-13 | 8.777e-13 | 1.423e-12 |

## model/data/run1\_LDV\_results.csv

[Open the file](output/model/data/run1_LDV_results.csv) · CSV table, 1 KB

| die | wafer | hinge\_w\_drawn\_um | hinge\_L\_drawn\_um | f\_scan\_Hz | Q\_ringdown\_air | Vdrive\_for\_10deg\_mech\_V | note |
|---|---|---|---|---|---|---|---|
| R1-02-01 | 2 | 22 | 1270 | 1835.0 | 86.1 | 88.6 |   |
| R1-02-02 | 2 | 22 | 1270 | 1861.9 | 94.1 | 92.4 |   |
| R1-02-03 | 2 | 22 | 1270 | 1856.5 | 93.8 | 88.9 |   |
| R1-07-04 | 7 | 22 | 1270 | 1834.8 | 92.1 | 88.5 |   |
| R1-07-05 | 7 | 22 | 1270 | 1850.5 | 92.5 | 89.1 |   |
| R1-07-06 | 7 | 22 | 1270 | 1852.1 | 91.7 | 91.2 |   |
| R1-02-07 | 2 | 26 | 1270 | 2277.0 | 113.7 | 98.6 |   |
| R1-02-08 | 2 | 26 | 1270 | 2297.2 | 114.1 | 96.0 |   |
| R1-02-09 | 2 | 26 | 1270 |   |   |   | mirror stuck to handle, not tested |
| R1-07-10 | 7 | 26 | 1270 | 2275.9 | 115.9 | 103.1 |   |
| R1-07-11 | 7 | 26 | 1270 | 2282.1 | 112.8 | 102.4 |   |
| R1-07-12 | 7 | 26 | 1270 | 2293.4 | 111.8 | 102.6 |   |
| R1-02-13 | 2 | 30 | 1270 | 2730.8 | 136.7 | 109.3 |   |
| R1-02-14 | 2 | 30 | 1270 | 2718.3 | 130.0 | 107.1 |   |
| R1-02-15 | 2 | 30 | 1270 | 2704.4 | 132.8 | 112.6 |   |
| R1-07-16 | 7 | 30 | 1270 | 2737.7 | 133.6 | 108.8 |   |
| R1-07-17 | 7 | 30 | 1270 | 2733.1 | 140.7 | 105.7 |   |
| R1-07-18 | 7 | 30 | 1270 | 2696.0 | 136.1 | 110.1 |   |
| R1-02-19 | 2 | 34 | 1270 | 3134.2 | 151.9 | 116.7 |   |
| R1-02-20 | 2 | 34 | 1270 | 3143.2 | 154.1 |   | drive pad scratched, piezo shaker only |
| R1-02-21 | 2 | 34 | 1270 | 3144.6 | 158.9 | 116.3 |   |
| R1-07-22 | 7 | 34 | 1270 | 3131.0 | 156.7 | 121.0 |   |
| R1-07-23 | 7 | 34 | 1270 | 3145.7 | 152.6 | 118.9 |   |
| R1-07-24 | 7 | 34 | 1270 | 3144.4 | 160.8 | 112.0 |   |

## model/data/TA\_PCM\_DRIE\_export\_2025-02\_2026-04.csv

[Open the file](output/model/data/TA_PCM_DRIE_export_2025-02_2026-04.csv) · CSV table, 12 KB

| lot | etch\_date | etch\_tool | soi\_nom\_um | wafer | site | x\_mm | y\_mm | cd\_top\_20um\_line | soi\_thk\_um | remark |
|---|---|---|---|---|---|---|---|---|---|---|
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | C | 0 | 0 | 19.71 | 50.31 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | N | 0 | 55 | 19.31 | 50.19 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | E | 55 | 0 | 19.48 | 50.26 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | S | 0 | -55 | 19.57 | 50.11 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 2 | W | -55 | 0 | 19.36 | 50.18 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | C | 0 | 0 | 19.72 | 49.80 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | N | 0 | 55 | 19.54 | 49.96 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | E | 55 | 0 | 19.54 | 49.92 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | S | 0 | -55 | 19.42 | 50.01 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 7 | W | -55 | 0 | 19.57 | 49.85 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | C | 0 | 0 | 19.61 | 49.96 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | N | 0 | 55 | 19.34 | 50.09 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | E | 55 | 0 | 19.33 | 49.83 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | S | 0 | -55 | 19.37 | 50.26 |   |
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 11 | W | -55 | 0 | 19.32 | 50.04 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | C | 0 | 0 | 19.86 | 50.13 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | N | 0 | 55 | 19.75 | 49.87 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | E | 55 | 0 | 19.59 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | S | 0 | -55 | 19.65 | 49.99 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 2 | W | -55 | 0 | 19.61 | 50.04 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | C | 0 | 0 | 19.79 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | N | 0 | 55 | 19.56 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | E | 55 | 0 | 19.71 | 50.02 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | S | 0 | -55 | 19.54 | 50.27 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 7 | W | -55 | 0 | 19.63 | 50.04 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | C | 0 | 0 | 19.65 | 49.81 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | N | 0 | 55 | 19.31 | 49.99 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | E | 55 | 0 | 19.57 | 49.79 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | S | 0 | -55 | 19.32 | 49.85 |   |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 11 | W | -55 | 0 | 19.46 | 49.60 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | C | 0 | 0 | 19.87 | 30.08 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | N | 0 | 55 | 19.48 | 30.06 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | E | 55 | 0 | 19.61 | 30.03 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | S | 0 | -55 | 19.43 | 29.91 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 2 | W | -55 | 0 | 19.22 | 30.14 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | C | 0 | 0 | 19.56 | 29.93 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | N | 0 | 55 | 19.32 | 30.04 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | E | 55 | 0 | 19.45 | 30.04 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | S | 0 | -55 | 19.34 | 29.98 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 7 | W | -55 | 0 | 19.19 | 29.85 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | C | 0 | 0 | 19.58 | 30.04 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | N | 0 | 55 | 19.14 | 30.10 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | E | 55 | 0 | 19.20 | 29.97 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | S | 0 | -55 | 19.23 | 30.09 |   |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 11 | W | -55 | 0 | 19.22 | 29.95 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | C | 0 | 0 | 19.81 | 74.85 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | N | 0 | 55 | 19.62 | 75.04 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | E | 55 | 0 | 19.58 | 75.09 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | S | 0 | -55 | 19.57 | 75.02 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 2 | W | -55 | 0 | 19.49 | 74.97 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | C | 0 | 0 | 19.64 | 74.93 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | N | 0 | 55 | 19.41 | 74.84 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | E | 55 | 0 | 19.21 | 74.92 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | S | 0 | -55 | 19.50 | 74.75 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 7 | W | -55 | 0 | 19.47 | 74.89 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | C | 0 | 0 | 19.85 | 75.06 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | N | 0 | 55 | 19.47 | 75.02 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | E | 55 | 0 | 19.44 | 74.94 |   |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 11 | S | 0 | -55 | 19.42 | 74.75 |   |

… (181 more rows in the original file)

## model/data/TA\_PCM\_sidewall\_xsection.csv

[Open the file](output/model/data/TA_PCM_sidewall_xsection.csv) · CSV table, 1 KB

| lot | soi\_nom\_um | etch\_tool | wafer | site | angle\_left\_deg | angle\_right\_deg |
|---|---|---|---|---|---|---|
| TA25031 | 50 | DRIE-1 | 2 | C | 0.43 | 0.42 |
| TA25031 | 50 | DRIE-1 | 11 | E | 0.41 | 0.44 |
| TA25044 | 50 | DRIE-1 | 2 | C | 0.48 | 0.48 |
| TA25044 | 50 | DRIE-1 | 11 | E | 0.46 | 0.5 |
| TA25058 | 30 | DRIE-1 | 2 | C | 0.45 | 0.43 |
| TA25058 | 30 | DRIE-1 | 11 | E | 0.43 | 0.47 |
| TA25067 | 75 | DRIE-1 | 2 | C | 0.46 | 0.48 |
| TA25067 | 75 | DRIE-1 | 11 | E | 0.5 | 0.5 |
| TA25083 | 50 | DRIE-1 | 2 | C | 0.43 | 0.38 |
| TA25083 | 50 | DRIE-1 | 11 | E | 0.46 | 0.44 |
| TA25096 | 50 | DRIE-1 | 2 | C | 0.45 | 0.44 |
| TA25096 | 50 | DRIE-1 | 11 | E | 0.47 | 0.44 |
| TA25102 | 30 | DRIE-1 | 2 | C | 0.49 | 0.46 |
| TA25102 | 30 | DRIE-1 | 11 | E | 0.43 | 0.44 |
| TA25115 | 50 | DRIE-1 | 2 | C | 0.41 | 0.44 |
| TA25115 | 50 | DRIE-1 | 11 | E | 0.41 | 0.44 |
| TA25131 | 50 | DRIE-3 | 2 | C | 0.92 | 0.97 |
| TA25131 | 50 | DRIE-3 | 11 | E | 0.97 | 0.95 |
| TA25138 | 75 | DRIE-3 | 2 | C | 1.04 | 1.0 |
| TA25138 | 75 | DRIE-3 | 11 | E | 1.04 | 1.02 |
| TA26004 | 50 | DRIE-3 | 2 | C | 0.95 | 0.96 |
| TA26004 | 50 | DRIE-3 | 11 | E | 0.96 | 0.98 |
| TA26011 | 30 | DRIE-3 | 2 | C | 0.91 | 0.86 |
| TA26011 | 30 | DRIE-3 | 11 | E | 0.9 | 0.9 |
| TA26019 | 50 | DRIE-3 | 2 | C | 1.06 | 1.09 |
| TA26019 | 50 | DRIE-3 | 11 | E | 1.03 | 1.06 |
| TA26023 | 75 | DRIE-3 | 2 | C | 0.97 | 0.95 |
| TA26023 | 75 | DRIE-3 | 11 | E | 0.94 | 0.96 |
| TA26031 | 50 | DRIE-3 | 2 | C | 1.11 | 1.15 |
| TA26031 | 50 | DRIE-3 | 11 | E | 1.16 | 1.17 |
| TA26036 | 30 | DRIE-3 | 2 | C | 0.98 | 0.96 |
| TA26036 | 30 | DRIE-3 | 11 | E | 1.01 | 0.97 |

## model/inputs.csv

[Open the file](output/model/inputs.csv) · CSV table, 5 KB

| parameter | unit | common | MM4-A | MM4-B | MM4-C | MM4-D | MM4-E | source |
|---|---|---|---|---|---|---|---|---|
| # GEOMETRY (as drawn on the mask) |   |   |   |   |   |   |   |   |
| t | um |   | 50 | 30 | 50 | 75 | 50 | MM4\_concept\_geometry\_r0.4.xlsx, Geometry row 5 |
| D\_plate | um |   | 2000 | 2000 | 2000 | 2000 | 2000 | Geometry row 6 |
| w\_hinge | um |   | 25.2 | 34 | 32 | 24.2 | 22 | Geometry row 7 |
| L\_drawn | um |   | 1360 | 1670 | 2290 | 1300 | 890 | Geometry row 8 |
| L\_set | um |   | auto | auto | auto | auto | auto | auto = model solves for the length that centres R3 at the mean DRIE-3 etch, rounded to L\_round. Type a number to force a length |
| L\_round | um | 5 |   |   |   |   |   | Assumption: hinge length rounded to 5 um for layout |
| L\_change\_max | um | 300 |   |   |   |   |   | Geometry note 4: die outline holds for changes up to 300 um either way |
| N\_fingers | - |   | 144 | 208 | 208 | 190 | 208 | Geometry row 9 |
| finger\_length | um |   | 80 | 110 | 105 | 120 | 105 | Geometry row 10 |
| finger\_engaged | um |   | 65 | 95 | 90 | 105 | 90 | Geometry row 11 |
| finger\_width | um |   | 8 | 8 | 8 | 8 | 8 | Geometry row 12 |
| gap | um |   | 4 | 4 | 4 | 5 | 4 | Geometry row 13 |
| die\_x | mm |   | 3.1 | 3.2 | 3.2 | 3.2 | 3.2 | Geometry row 14 |
| die\_y | mm |   | 5.8 | 6.4 | 7.7 | 5.7 | 4.9 | Geometry row 15 |
| finger\_y\_min | mm | 0.6 |   |   |   |   |   | Geometry note 2: nearest finger to scan axis |
| m\_plate | kg |   | 3.658e-07 | 2.195e-07 | 3.658e-07 | 5.488e-07 | 3.658e-07 | Layout extract row 5 |
| m\_finger | kg |   | 1.073e-08 | 1.279e-08 | 2.035e-08 | 3.186e-08 | 2.035e-08 | Layout extract row 6 |
| J\_plate | kg m2 |   | 9.146e-14 | 5.488e-14 | 9.146e-14 | 1.372e-13 | 9.146e-14 | Layout extract row 7. About scan axis |
| J\_finger | kg m2 |   | 7.197e-15 | 8.825e-15 | 1.397e-14 | 2.22e-14 | 1.397e-14 | Layout extract row 8. Fingers at drawn width; model narrows them |
| Jz\_total | kg m2 |   | 1.945e-13 | 1.24e-13 | 2.055e-13 | 3.102e-13 | 2.055e-13 | Layout extract row 10. About wafer normal |
| # RUN 1 (correlation) |   |   |   |   |   |   |   |   |
| run1\_t | um | 50 |   |   |   |   |   | TN-118 Parts |
| run1\_L | um | 1270 |   |   |   |   |   | TN-118 Parts |
| run1\_N | - | 144 |   |   |   |   |   | TN-118 Parts |
| run1\_engaged | um | 65 |   |   |   |   |   | TN-118 Parts |
| run1\_gap | um | 4 |   |   |   |   |   | TN-118 Parts |
| run1\_finger\_width | um | 8 |   |   |   |   |   | TN-118 Parts |
| run1\_theta | deg | 10 |   |   |   |   |   | TN-118 Method: drive voltage is for 10 deg mechanical |
| # MATERIAL |   |   |   |   |   |   |   |   |
| C11 | GPa | 165.7 |   |   |   |   |   | Silicon elastic constant, literature (Wortman and Evans 1965; Hopcroft 2010). PG-12 section 5: constants are the customer's responsibility |
| C12 | GPa | 63.9 |   |   |   |   |   | As C11 |
| C44 | GPa | 79.6 |   |   |   |   |   | As C11 |
| E\_110 | GPa | 169 |   |   |   |   |   | Young's modulus along &lt;110&gt;, same literature; also ROM v7 cell C28 |
| rho\_si | kg/m3 | 2329 |   |   |   |   |   | Layout extract header |
| t\_metal\_Cr | nm | 10 |   |   |   |   |   | PG-12 Table 3 |
| t\_metal\_Au | nm | 90 |   |   |   |   |   | PG-12 Table 3 |
| rho\_Cr | kg/m3 | 7190 |   |   |   |   |   | Handbook |
| rho\_Au | kg/m3 | 19300 |   |   |   |   |   | Handbook |
| sigma\_metal | MPa | 120 |   |   |   |   |   | PG-12 Table 3, as released, 20 C |
| sigma\_metal\_tol | MPa | 20 |   |   |   |   |   | PG-12 Table 3 |
| Au\_biaxial | GPa | 139 |   |   |   |   |   | Handbook: gold E 78 GPa, Poisson 0.44. Used only for the cold curvature check |
| dCTE | ppm/K | 11.6 |   |   |   |   |   | Handbook: gold 14.2 minus silicon 2.6 |
| # PROCESS |   |   |   |   |   |   |   |   |
| etch\_tool | - | DRIE-3 |   |   |   |   |   | PCN-2025-07: DRIE-1 withdrawn 2025-11-03. Set to DRIE-1 to see what Run 1 era etch would have given |
| width\_nominal\_pcm | um | 20 |   |   |   |   |   | PG-12 section 2: PCM line drawn width |
| loss\_within\_3s | um | 0.5 |   |   |   |   |   | PG-12 Table 2, within wafer (PCM sites within a lot agree: see results) |
| thk\_within\_3s | um | 0.5 |   |   |   |   |   | PG-12 Table 2 |
| loss\_typical | um | 1.4 |   |   |   |   |   | PCN-2025-07, DRIE-3 typical loss: centre of the lot acceptance limit. The model uses measured lots for the mean |
| lot\_accept | um | 1.0 |   |   |   |   |   | PCN-2025-07: lot mean accepted within this of typical (DRIE-3) |
| sigma\_lot\_scale | - | 1 |   |   |   |   |   | Scale on the measured lot-to-lot spread, for what-if runs |
| # REQUIREMENTS (MM4-REQ-003 rev C) |   |   |   |   |   |   |   |   |
| fov\_usable | deg | 40 |   |   |   |   |   | R1, optical full angle |
| speed\_fraction | - | 0.5 |   |   |   |   |   | R1: usable where scan speed is at least this share of peak |
| f\_lo | Hz | 2000 |   |   |   |   |   | R3, and R2 (two lines per cycle) |
| f\_hi | Hz | 2240 |   |   |   |   |   | R3 |
| mode\_band | - | 0.10 |   |   |   |   |   | R4 |
| V\_max | V | 110 |   |   |   |   |   | R5 |
| flat\_max | nm | 100 |   |   |   |   |   | R6 |

… (29 more rows in the original file)

## model/mm4\_etch\_lots.csv

[Open the file](output/model/mm4_etch_lots.csv) · CSV table, 2 KB

| lot | etch\_date | etch\_tool | layer\_um | loss\_um | loss\_sd\_within\_um | layer\_meas\_um | angle\_deg | f\_MM4-A\_at\_set\_L\_Hz | f\_MM4-B\_at\_set\_L\_Hz | f\_MM4-C\_at\_set\_L\_Hz | f\_MM4-D\_at\_set\_L\_Hz | f\_MM4-E\_at\_set\_L\_Hz |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TA25031 | 2025-02-19 | DRIE-1 | 50 | 0.52067 | 0.14079 | 50.051 | 0.425 | 2262 | 2164.4 | 2202.8 | 2299.3 | 2280.4 |
| TA25044 | 2025-03-27 | DRIE-1 | 50 | 0.4 | 0.15413 | 49.964 | 0.48 | 2269.3 | 2167.7 | 2207.1 | 2304.7 | 2288.7 |
| TA25058 | 2025-04-30 | DRIE-1 | 30 | 0.61067 | 0.20468 | 30.014 | 0.445 | 2251.2 | 2160.8 | 2196.4 | 2286.4 | 2268 |
| TA25067 | 2025-05-22 | DRIE-1 | 75 | 0.47 | 0.15933 | 74.948 | 0.485 | 2261.8 | 2165.1 | 2202.7 | 2296.2 | 2280.2 |
| TA25083 | 2025-06-26 | DRIE-1 | 50 | 0.38133 | 0.10225 | 49.993 | 0.4275 | 2275.8 | 2169.3 | 2210.9 | 2314.4 | 2296.2 |
| TA25096 | 2025-08-07 | DRIE-1 | 50 | 0.46 | 0.20577 | 50.089 | 0.45 | 2265.9 | 2166.1 | 2205.1 | 2302.4 | 2284.9 |
| TA25102 | 2025-08-28 | DRIE-1 | 30 | 0.55133 | 0.17382 | 30.04 | 0.455 | 2256.3 | 2162.8 | 2199.4 | 2291.5 | 2273.8 |
| TA25115 | 2025-09-25 | DRIE-1 | 50 | 0.43133 | 0.17872 | 50.109 | 0.425 | 2271 | 2167.6 | 2208.1 | 2309.2 | 2290.7 |
| TA25131 | 2025-11-13 | DRIE-3 | 50 | 1.18 | 0.18225 | 50.105 | 0.9525 | 2148.4 | 2130.5 | 2135.4 | 2149 | 2150.1 |
| TA25138 | 2025-12-04 | DRIE-3 | 75 | 1.5493 | 0.14602 | 75.125 | 1.025 | 2104.1 | 2115.5 | 2109.2 | 2097 | 2099.3 |
| TA26004 | 2026-01-15 | DRIE-3 | 50 | 1.3007 | 0.142 | 50.04 | 0.9625 | 2135.2 | 2125.9 | 2127.6 | 2134 | 2135 |
| TA26011 | 2026-02-05 | DRIE-3 | 30 | 0.86067 | 0.19333 | 30.187 | 0.8925 | 2186.3 | 2143.3 | 2157.9 | 2193.4 | 2193.6 |
| TA26019 | 2026-02-26 | DRIE-3 | 50 | 1.7207 | 0.14811 | 50.121 | 1.06 | 2083.4 | 2108.5 | 2096.9 | 2072.7 | 2075.5 |
| TA26023 | 2026-03-12 | DRIE-3 | 75 | 1.1 | 0.13454 | 75.168 | 0.955 | 2156.3 | 2133.3 | 2140.1 | 2157.6 | 2159.3 |
| TA26031 | 2026-04-02 | DRIE-3 | 50 | 2.2 | 0.14482 | 50.112 | 1.1475 | 2026 | 2088.5 | 2062.6 | 2006 | 2009.6 |
| TA26036 | 2026-04-23 | DRIE-3 | 30 | 1.2893 | 0.17572 | 30.004 | 0.98 | 2134.8 | 2125.9 | 2127.3 | 2132.7 | 2134.5 |

## model/mm4\_model.py

[Open the file](output/model/mm4_model.py) · Python code, 26 KB

```
#!/usr/bin/env python3
"""MM4 scan mirror down-select model.

HOW TO RUN     python3 mm4_model.py            (needs numpy, scipy, pandas; about a minute)
HOW TO CHANGE  Edit inputs.csv (every line carries its source) and run again. Nothing to edit here.
               Raw Tierra Alta, Run 1 and CFD data are read from data/.
WRITES         mm4_results.csv       all five concepts, at the drawn and at the set hinge length
               mm4_run1_check.csv    model against the 23 Run 1 die with a resonance reading, with ROM v7 beside it
               mm4_etch_lots.csv     etch loss and sidewall by lot, and what each lot would do to each concept
               mm4_sensitivity.csv   what moves the answer, for the pick and the fallback

METHOD, in the order of the code
 1 Etch      top width = drawn - loss; width falls with depth by 2 t tan(angle). Same loss opens each comb gap.
 2 Hinge     Torsion of the real trapezoid, by 2-D finite elements on the Prandtl stress function.
             Silicon is not isotropic: on a <110> hinge in a (100) wafer, shear across the hinge width uses
             C44 (79.6 GPa) and shear across its thickness uses (C11-C12)/2 (50.9 GPa).
 3 Scan f    f = k_f/(2 pi) sqrt(2 GK / (L J)). J has etched fingers and the metal. k_f comes from Run 1.
 4 Modes     Piston, sideways, in-plane rotation, rocking: two clamped beams carrying a rigid plate.
 5 Voltage   Energy per cycle: V = k_V theta sqrt(pi b w / C0). b = CFD damping with the comb part
             corrected to the etched gap, times k_b from Run 1 ring-down.
 6 Flatness  Plate bending under its own inertia: Ritz solution, anisotropic plate, fingers and metal as load.
 7 Curvature Stoney.
 8 Yield     Monte Carlo: lot-to-lot etch from DRIE-3 PCM lots, within-wafer from PG-12.
 9 Cost      Whole lots of 12 bought until enough good die are banked.
"""
import os
import numpy as np, pandas as pd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.interpolate import RegularGridInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
CON = ["MM4-A", "MM4-B", "MM4-C", "MM4-D", "MM4-E"]
EPS0 = 8.854e-12
NLOT, NDIE = 4000, 100          # Monte Carlo: lots, die per lot


def load_inputs():
    d = pd.read_csv(os.path.join(HERE, "inputs.csv"), comment="#", dtype=str)
    com, con = {}, {c: {} for c in CON}
    def num(x):
        try: return float(x)
        except ValueError: return x
    for _, r in d.iterrows():
        if isinstance(r.common, str): com[r.parameter] = num(r.common)
        else:
            for c in CON: con[c][r.parameter] = num(r[c])
    return com, con


# ---------------------------------------------------------------- 1 etch
def etch_lots(com, tool):
    p = pd.read_csv(os.path.join(HERE, "data/TA_PCM_DRIE_export_2025-02_2026-04.csv"))
    s = pd.read_csv(os.path.join(HERE, "data/TA_PCM_sidewall_xsection.csv"))
    p["loss"] = com["width_nominal_pcm"] - p.cd_top_20um_line
    s["ang"] = (s.angle_left_deg + s.angle_right_deg) / 2
    g = p.groupby("lot")
    out = pd.DataFrame(dict(etch_date=g.etch_date.first(), etch_tool=g.etch_tool.first(), layer_um=g.soi_nom_um.first(),
                            loss_um=g.loss.mean(), loss_sd_within_um=g.loss.std(), layer_meas_um=g.soi_thk_um.mean(),
                            angle_deg=s.groupby("lot").ang.mean())).reset_index()
    return out if tool is None else out[out.etch_tool == tool].reset_index(drop=True)


def gap_mean_inv(gap, loss, ang, t):
    """mean of 1/gap over depth; both walls of the gap lean back"""
    g1 = gap + loss; g2 = g1 + 2 * t * np.tan(np.radians(ang))
    return np.log(g2 / g1) / (g2 - g1)


# ---------------------------------------------------------------- 2 hinge torsion
def torsion(wt, wb, t, Gw, Gt, ny=28, nz=36):
    """wt, wb top/bottom width, t thickness [m]. Returns GK [N m2] and peak shear per unit twist rate [Pa m]."""
    c = np.linspace(-np.pi / 2, np.pi / 2, ny + 1); s = .3 * np.sin(c) + .4 * np.linspace(-.5, .5, ny + 1)
    c = np.linspace(-np.pi / 2, np.pi / 2, nz + 1); q = .3 * (np.sin(c) + 1) + .4 * np.linspace(0, 1, nz + 1)
    Y = s[:, None] * (wt + (wb - wt) * q[None, :]); Z = np.repeat(q[None, :] * t, ny + 1, 0)
    n = Y.size; id_ = np.arange(n).reshape(Y.shape)
    el = np.stack([id_[:-1, :-1], id_[1:, :-1], id_[1:, 1:], id_[:-1, 1:]], -1).reshape(-1, 4)
    xy = np.stack([Y.ravel()[el], Z.ravel()[el]], -1)
    Ke = np.zeros((len(el), 4, 4)); fe = np.zeros((len(el), 4)); g = 1 / np.sqrt(3)
    for a in (-g, g):
        for b in (-g, g):
            N = np.array([(1-a)*(1-b), (1+a)*(1-b), (1+a)*(1+b), (1-a)*(1+b)]) / 4
            dN = np.array([[-(1-b), 1-b, 1+b, -(1+b)], [-(1-a), -(1+a), 1+a, 1-a]]) / 4
            Jm = dN @ xy; det = np.linalg.det(Jm); B = np.linalg.solve(Jm, np.broadcast_to(dN, (len(el), 2, 4)))
            Ke += (np.einsum("ei,ej->eij", B[:, 0], B[:, 0]) / Gw + np.einsum("ei,ej->eij", B[:, 1], B[:, 1]) / Gt) * det[:, None, None]
            fe += 2 * N * det[:, None]
    K = coo_matrix((Ke.ravel(), (np.repeat(el, 4, 1).ravel(), np.tile(el, (1, 4)).ravel())), shape=(n, n)).tocsr()
    F = np.bincount(el.ravel(), fe.ravel(), n)
    fr = id_[1:-1, 1:-1].ravel(); phi = np.zeros(n); phi[fr] = spsolve(K[fr][:, fr].tocsc(), F[fr])
    P = phi.reshape(Y.shape)
    side = np.abs((P[1]-P[0]) / (Y[1]-Y[0]))
    face = np.abs((P[:, 1]-P[:, 0]) / (Z[:, 1]-Z[:, 0]))
    return F @ phi, max(side.max(), face.max())


# ---------------------------------------------------------------- 6 moving flatness
def plate_flatness(com, t, R, w_h, theta, f, N, Lf, wf, metal, deg=19):
    """largest departure from best-fit plane [m] over the aperture, plate bending under its own inertia"""
    c11, c12, c44 = (com[k] * 1e9 for k in ("C11", "C12", "C44"))
    q11, q12 = c11 - c12**2 / c11, c12 - c12**2 / c11                 # plane stress, crystal axes
    Q11 = (q11 + q12) / 2 + c44; Q12 = (q11 + q12) / 2 - c44; Q66 = (q11 - q12) / 2     # turned to <110>
    pw = lambda x, n: x**n if n >= 0 else 0 * x
    T = [(i, d - i) for d in range(1, deg + 1, 2) for i in range(0, d + 1, 2) if d > 1]
    x, w = np.polynomial.legendre.leggauss(40); r = (x + 1) / 2; a = np.arange(120) * 2 * np.pi / 120
    X = np.outer(r, np.cos(a)).ravel(); Y = np.outer(r, np.sin(a)).ravel(); W = np.repeat(w / 2 * r, 120) * 2 * np.pi / 120
    P = np.array([X**i * Y**j for i, j in T])
    xx = np.array([i*(i-1)*pw(X, i-2)*Y**j for i, j in T]); yy = np.array([j*(j-1)*X**i*pw(Y, j-2) for i, j in T])
    xy = np.array([i*j*pw(X, i-1)*pw(Y, j-1) for i, j in T])
    K = t**3/12/R**2*(Q11*((xx*W)@xx.T+(yy*W)@yy.T)+Q12*((xx*W)@yy.T+(yy*W)@xx.T)+4*Q66*(xy*W)@xy.T)
    acc = (2*np.pi*f)**2 * theta; m = com["rho_si"]*t + metal
    F = m*acc*R**3*(P*W)@Y; M = m*acc*R**4*np.sum(W*Y*Y)
    am = np.arccos(com["finger_y_min"]*1e-3/R); ph = np.pi/2+np.linspace(-am, am, 81); ph = np.r_[ph, ph+np.pi]
    mf = com["rho_si"]*Lf*wf*t*N/len(ph)
    for p in ph:                                                       # finger inertia, carried at the rim
        c, s = np.cos(p), np.sin(p); v = np.array([c**i*s**j for i, j in T]); dr = np.array([(i+j) for i, j in T])*v/R
        F += mf*acc*s*((R+Lf/2)*v+(R*Lf/2+Lf**2/3)*dr); M += mf*acc*s*s*((R+Lf/2)**2+Lf**2/12)
    g, wg = np.polynomial.legendre.leggauss(8); g = g*w_h/2; wg = wg*w_h/2; q = g/np.sum(wg*g*g)*M/2
    for sg in (1., -1.):                                               # hinge torque, spread over the hinge width
        for y, ww, qq in zip(g, wg, q): F -= ww*qq*np.array([sg**i*(y/R)**j for i, j in T])
    sc = np.sqrt(np.diag(K)); cf = np.linalg.solve(K/np.outer(sc, sc), F/sc)/sc
    u = np.linspace(-1, 1, 81); A, B = np.meshgrid(u, u); k = A**2+B**2 <= 1
    rr = com["flat_aperture"]*1e-3/2/R; A, B = A[k]*rr, B[k]*rr
    z = sum(ci*A**i*B**j for ci, (i, j) in zip(cf, T)); z -= np.sum(z*B)/np.sum(B*B)*B
    return np.abs(z).max()


class Mirror:
    """one concept; loss [um], angle [deg], t [um] may be arrays"""
    def __init__(s, com, g, b_plate, b_comb, g_mesh, cal=(1, 1, 1), b_lp=None):
        s.c, s.g, s.bp, s.bc, s.gm, s.cal, s.blp = com, g, b_plate, b_comb, g_mesh, cal, b_lp
        s.Gw, s.Gt = com["C44"]*1e9, (com["C11"]-com["C12"])/2*1e9
        s.metal = (com["rho_Au"]*com["t_metal_Au"]+com["rho_Cr"]*com["t_metal_Cr"])*1e-9
        s.R = g["D_plate"]/2*1e-6
        lo, an, th = np.linspace(0, 3.2, 7), np.linspace(0, 1.8, 5), g["t"]+np.array([-1., -.35, .35, 1.])
        tab = np.array([[[torsion(*s.width(l, a, t), t*1e-6, s.Gw, s.Gt, 40, 50)[0] for t in th] for a in an] for l in lo])
        s._GK = RegularGridInterpolator((lo, an, th), np.log(tab), method="cubic")
    def width(s, loss, ang, t):
        wt = s.g["w_hinge"]-loss; return wt*1e-6, (wt-2*t*np.tan(np.radians(ang)))*1e-6
    def GK(s, loss, ang, t):
        p = np.stack(np.broadcast_arrays(np.clip(loss, 0, 3.2), np.clip(ang, 0, 1.8), np.clip(t, s.g["t"]-1, s.g["t"]+1)), -1)
        v = np.exp(s._GK(p)); return v if np.ndim(loss) or np.ndim(ang) or np.ndim(t) else float(v[0])
    def lost(s, loss, ang, t): return loss+t*np.tan(np.radians(ang))   # mean over depth, um
    def J(s, loss, ang, t):
        k = t/s.g["t"]; x = s.lost(loss, ang, t)
        return s.g["J_plate"]*k*(1-2*x*1e-6/s.R)+s.g["J_finger"]*k*(1-x/s.g["finger_width"])+s.metal*np.pi*s.R**4/4
    def mass(s, loss, ang, t):
        k = t/s.g["t"]; x = s.lost(loss, ang, t)
        return s.g["m_plate"]*k+s.g["m_finger"]*k*(1-x/s.g["finger_width"])+s.metal*np.pi*s.R**2
    def f(s, L, loss, ang, t):
        return s.cal[0]*np.sqrt(2*s.GK(loss, ang, t)/(L*1e-6)/s.J(loss, ang, t))/2/np.pi
    def modes(s, L, loss, ang, t):
        a, b = s.width(loss, ang, t); h = t*1e-6; L = L*1e-6; E = s.c["E_110"]*1e9; R = s.R
        Iz = h*(a**3+a*a*b+a*b*b+b**3)/48; Iy = h**3*(a*a+4*a*b+b*b)/36/(a+b)
        m = s.mass(loss, ang, t); J = s.J(loss, ang, t)
        Jz = s.g["Jz_total"]*t/s.g["t"]-s.g["J_finger"]*2*s.lost(loss, ang, t)/s.g["finger_width"]*.75+s.metal*np.pi*R**4/2
        rot = 8/L*(1+3*R/L+3*R*R/L**2); h_ = lambda k, i: np.sqrt(k/i)/2/np.pi
        return dict(piston=h_(24*E*Iy/L**3, m), sideways=h_(24*E*Iz/L**3, m), inplane_rot=h_(E*Iz*rot, Jz), rocking=h_(E*Iy*rot, Jz-J))
    def snap(s, L, V, loss, ang, t):
        """electrostatic over mechanical stiffness for in-plane rotation, drive held on at rest. Compare with Run 1."""
        a, b = s.width(loss, ang, t); L = L*1e-6; R = s.R; Iz = t*1e-6*(a**3+a*a*b+a*b*b+b**3)/48
        k = 8*s.c["E_110"]*1e9*Iz/L*(1+3*R/L+3*R*R/L**2); rr = R+s.g["finger_engaged"]*.5e-6
        return float(V**2*s.C0(loss, ang, t)*(gap_mean_inv(s.g["gap"], loss, ang, t)*1e6)**2*rr**2/k)
    def sideways_derated(s, L, V, theta, loss, ang, t):
        """sideways mode with hinge-end flex (0.42 w added length per end) and comb pull, averaged over a drive cycle"""
        f0 = s.modes(L, loss, ang, t)["sideways"]; w = (s.g["w_hinge"]-s.lost(loss, ang, t))
        k = (2*np.pi*f0)**2*s.mass(loss, ang, t)*(1+.84*w/L)**-3; am = np.arccos(s.c["finger_y_min"]*1e-3/s.R)
        x = np.linspace(0, 2*np.pi, 2001)[:-1]; th = np.abs(theta*np.sin(x)); on = np.sin(x)*np.cos(x) < 0     # on while swinging to centre
        eng = np.mean(on*np.clip(1-th*(s.R+s.g["finger_engaged"]*.5e-6)/(t*1e-6), 0, None))
        ke = V**2*s.C0(loss, ang, t)*(gap_mean_inv(s.g["gap"], loss, ang, t)*1e6)**2*(.5-np.sin(2*am)/4/am)*eng
        return float(np.sqrt(max(k-ke, 0)/s.mass(loss, ang, t))/2/np.pi)
    def C0(s, loss, ang, t): return EPS0*2*s.g["N_fingers"]*s.g["finger_engaged"]*1e-6*t*gap_mean_inv(s.g["gap"], loss, ang, t)
    def b_air(s, loss, ang, t): return s.cal[1]*(s.bp+s.bc*s.gm*gap_mean_inv(s.g["gap"], loss, ang, t))
    def volts(s, theta, f, loss, ang, t, low_p=False):
        b = s.cal[1]*s.blp if low_p else s.b_air(loss, ang, t)
        return s.cal[2]*theta*np.sqrt(np.pi*b*2*np.pi*f/s.C0(loss, ang, t))
    def tau(s, L, theta, loss, ang, t):
        a, b = s.width(loss, ang, t); return torsion(a, b, t*1e-6, s.Gw, s.Gt, 120, 120)[1]*theta/(L*1e-6)/1e6


# ---------------------------------------------------------------- Run 1 correlation
def run1(com, con, cfd):
    d = pd.read_csv(os.path.join(HERE, "data/run1_LDV_results.csv")); lots = etch_lots(com, None).set_index("lot")
    p = pd.read_csv(os.path.join(HERE, "data/TA_PCM_DRIE_export_2025-02_2026-04.csv"))
    p = p[(p.lot == "TA25096") & p.wafer.isin([2, 7])]                 # the two wafers Run 1 die came from
    loss = com["width_nominal_pcm"]-p.cd_top_20um_line.mean(); t = p.soi_thk_um.mean(); ang = lots.loc["TA25096", "angle_deg"]
    A = con["MM4-A"]; r = cfd.loc[("RUN1", "air")]; rows = []          # Run 1 shares plate and comb with MM4-A
    for w, q in d.groupby("hinge_w_drawn_um"):
        g = dict(A, w_hinge=w, t=com["run1_t"], N_fingers=com["run1_N"], finger_engaged=com["run1_engaged"], gap=com["run1_gap"], finger_width=com["run1_finger_width"])
        m = Mirror(com, g, r.b_plate_Nms, r.b_comb_Nms, r.gap_um_as_meshed); L = com["run1_L"]
        fm, Q, V = q.f_scan_Hz.mean(), q.Q_ringdown_air.mean(), q.Vdrive_for_10deg_mech_V.mean()
        b = 2*np.pi*fm*m.J(loss, ang, t)/Q; m.cal = (1, b/m.b_air(loss, ang, t), 1)
        fp = float(m.f(L, loss, ang, t)); Vp = float(m.volts(np.radians(com["run1_theta"]), fm, loss, ang, t))
        a_, b_ = max(w, 50), min(w, 50); G = 169/2/1.28*1e9            # ROM v7 as sent: drawn width, isotropic, J drawn
        rom = np.sqrt(2*G*a_*b_**3*(1/3-.21*b_/a_*(1-(b_/a_)**4/12))*1e-24/L/1e-6/9.866e-14)/2/np.pi
        rows.append(dict(hinge_drawn_um=w, die=q.f_scan_Hz.count(), f_measured_Hz=fm, f_model_no_factor_Hz=fp, f_ratio=fm/fp, f_ratio_ROMv7=fm/rom,
                         Q_measured=Q, Q_from_CFD_alone=2*np.pi*fm*9.866e-14/r.b_total_Nms, b_measured_Nms=b, b_ratio_to_CFD_at_etched_gap=m.cal[1], V_measured=V, V_model=Vp, V_ratio=V/Vp,
                         V_ROMv7=np.radians(10)*np.sqrt(np.pi*r.b_total_Nms*2*np.pi*fm/2.071836e-12),
                         comb_snap_index=m.snap(L, V, loss, ang, t),
                         **{"predicted_mode_%s_Hz" % k: float(v) for k, v in m.modes(L, loss, ang, t).items()}))
    T = pd.DataFrame(rows); return T, (T.f_ratio.mean(), T.b_ratio_to_CFD_at_etched_gap.mean(), T.V_ratio.mean()), (loss, ang, t)


# ---------------------------------------------------------------- 8, 9 yield and cost
def gross_die(com, g):
    px, py = g["die_x"]+com["street"]/1e3, g["die_y"]+com["street"]/1e3; R = com["wafer_dia"]/2-com["edge_excl"]; best = 0
    for ox in np.linspace(0, 1, 21)[:-1]:
        for oy in np.linspace(0, 1, 21)[:-1]:
            i, j = np.arange(-60, 60), np.arange(-60, 60)
            x = np.maximum(abs((i+ox)*px-g["die_x"]/2), abs((i+ox)*px+g["die_x"]/2))[:, None]
            y = np.maximum(abs((j+oy)*py-g["die_y"]/2), abs((j+oy)*py+g["die_y"]/2))[None, :]
            best = max(best, int((x*x+y*y <= R*R).sum()))
    return best


def draw(com, g, lots, seed=1, loss_mean=None, accept=True):
    rng = np.random.default_rng(seed); mu = lots.loss_um.mean() if loss_mean is None else loss_mean
    sd = lots.loss_um.std()*com["sigma_lot_scale"]; b, a = np.polyfit(lots.loss_um, lots.angle_deg, 1)
    res = np.std(lots.angle_deg-(a+b*lots.loss_um), ddof=2)
    z = rng.standard_normal(8*NLOT); z = z[abs(mu+z*sd-com["loss_typical"]) <= com["lot_accept"]][:NLOT] if accept and sd > 0 else z[:NLOT]   # out-of-limit lots are refused, not paid for
    lot = (mu+sd*z)[:, None]; ang = a+b*lot+res*rng.standard_normal((NLOT, 1))
    if sd == 0: ang = ang*0+a+b*mu
    loss = lot+com["loss_within_3s"]/3*rng.standard_normal((NLOT, NDIE)); t = g["t"]+com["thk_within_3s"]/3*rng.standard_normal((NLOT, NDIE))
    return loss, np.broadcast_to(ang, loss.shape), t


def cost(com, g, lot_yield, gross, low_p, wafer_test=True, seed=2):
    k = "lp" if low_p else "air"; fy, py = com["final_yield"], com[f"pkg_{k}_yield"]
    waste = 1 if wafer_test else 1/lot_yield.mean()                   # untested: out-of-range die are packaged, then found at final test
    need = com["volume"]/fy/py; rng = np.random.default_rng(seed)
    per = com["wafers_per_lot"]*gross*com["die_yield"]
    got = np.zeros(4000); n = np.zeros(4000)
    for _ in range(600):
        m = got < need
        if not m.any(): break
        got[m] += per*rng.choice(lot_yield, m.sum()); n[m] += 1
    if (got < need).any(): return dict(cost=np.nan, lots=np.nan, p1=0., cost90=np.nan, need=need, per=per)
    W = com["wafers_per_lot"]*(g["wafer_price"]+com["wafer_test"]*wafer_test+com["dicing"])
    fixed = com["mask_set"]+com[f"pkg_{k}_tool"]; var = waste*(need*com[f"pkg_{k}_price"]+com["volume"]/fy*com["final_test"])
    c = (fixed+n*W+var)/com["volume"]
    return dict(cost=c.mean(), lots=n.mean(), p1=(n == 1).mean(), cost90=np.quantile(c, .9), need=need, per=per, nre=fixed/com["volume"],
                wafers=n.mean()*W/com["volume"], assembly=need*com[f"pkg_{k}_price"]/com["volume"], test=com["final_test"]/fy)


def test_window(com):
    """limits at wafer test that keep R3 at -20 to +50 C and full amplitude"""
    up = max(0, com["tcf_per_10C"]/10*(com["T_cold"]-com["T_test"])); dn = min(0, com["tcf_per_10C"]/10*(com["T_hot"]-com["T_test"]))
    return com["f_lo"]/(1+dn-com["amp_shift"]), com["f_hi"]/(1+up+com["amp_shift"])


def evaluate(com, g, m, lots, L, theta, gross, pkg="auto", **kw):
    lo, hi = test_window(com); mu = lots.loss_um.mean() if kw.get("loss_mean") is None else kw["loss_mean"]
    b, a = np.polyfit(lots.loss_um, lots.angle_deg, 1); ang = a+b*mu; t = g["t"]
    r = dict(L_um=L, f_mean_process_Hz=float(m.f(L, mu, ang, t)))
    ls, an, th = draw(com, g, lots, loss_mean=kw.get("loss_mean")); F = m.f(L, ls, an, th); ok = (F >= lo) & (F <= hi); Y = ok.mean(1)
    Fu = m.f(L, *draw(com, g, lots, loss_mean=kw.get("loss_mean"), accept=False))   # Cpk: measured lot spread as it stands, no lots removed
    r["f_lot_sigma_Hz"] = Fu.mean(1).std(); r["f_total_sigma_Hz"] = Fu.std(); r["Cpk_R9"] = min(com["f_hi"]-Fu.mean(), Fu.mean()-com["f_lo"])/3/Fu.std()
    r["yield_frequency"] = Y.mean(); r["yield_worst_10pct_lots"] = np.quantile(Y, .1)
    md = m.modes(L, mu, ang, t); f0 = r["f_mean_process_Hz"]; bd = com["mode_band"]; bad = []
    L3 = [(x, m.f(L, x, a+b*x, t), m.modes(L, x, a+b*x, t)) for x in np.linspace(mu-.8, mu+.8, 17)]
    L3 = [q for q in L3 if com["f_lo"] <= q[1] <= com["f_hi"]] or [(mu, f0, md)]
    r["V_air"] = float(m.volts(theta, f0, mu, ang, t)); r["V_low_pressure"] = float(m.volts(theta, f0, mu, ang, t, True))
    r["Q_air"] = 2*np.pi*f0*m.J(mu, ang, t)/m.b_air(mu, ang, t); r["Q_low_pressure"] = 2*np.pi*f0*m.J(mu, ang, t)/(m.cal[1]*m.blp)
    V = m.volts(theta, F, ls, an, th); r["V_air_worst_shipped"] = float(np.quantile(V[ok], .999)) if ok.sum() > 100 else np.nan
    r["flat_nm"] = plate_flatness(com, t*1e-6, m.R, (g["w_hinge"]-m.lost(mu, ang, t))*1e-6, theta, f0, g["N_fingers"], g["finger_length"]*1e-6,
                                  (g["finger_width"]-m.lost(mu, ang, t))*1e-6, m.metal)*1e9
    r["flat_worst_shipped_nm"] = r["flat_nm"]*(com["f_hi"]/f0)**2*(t/(t-com["thk_within_3s"]))**2
    M = (com["C11"]+com["C12"]-2*com["C12"]**2/com["C11"])*1e9; tf = (com["t_metal_Au"]+com["t_metal_Cr"])*1e-9
    roc = lambda sg, tt: M*(tt*1e-6)**2/6/(sg*1e6)/tf
    r["roc_m"] = roc(com["sigma_metal"], t); r["roc_worst_20C_m"] = roc(com["sigma_metal"]+com["sigma_metal_tol"], t-com["thk_within_3s"])
    r["roc_nominal_cold_m"] = roc(com["sigma_metal"]+com["Au_biaxial"]*com["dCTE"]*(20-com["T_cold"])*1e-3, t)
    bow = (com["flat_aperture"]*.5e-3)**2/4/r["roc_m"]*1e9               # resting bow, rim of aperture above its own best-fit plane
    r["flat_plus_resting_bow_nm"] = r["flat_nm"]+bow
    r["tau_MPa"] = m.tau(L, theta, mu, ang, t); r["tau_worst_MPa"] = m.tau(L, theta, mu-.6, a+b*(mu-.6), t)
    r["gap_rule_um"] = max(3, t/15)
    lowp = (max(r["V_air"], np.nan_to_num(r["V_air_worst_shipped"])) > com["V_max"]) if pkg == "auto" else pkg == "low"

… (the rest is in the original file)
```

## model/mm4\_results.csv

[Open the file](output/model/mm4_results.csv) · CSV table, 9 KB

| quantity | MM4-A drawn | MM4-A set | MM4-B drawn | MM4-B set | MM4-C drawn | MM4-C set | MM4-D drawn | MM4-D set | MM4-E drawn | MM4-E set |
|---|---|---|---|---|---|---|---|---|---|---|
| L\_um | 1360.0 | 1200.0 | 1670.0 | 1450.0 | 2290.0 | 2120.0 | 1300.0 | 1150.0 | 890.0 | 785.0 |
| f\_mean\_process\_Hz | 1993.2233835904105 | 2121.948330617521 | 1976.8688226353104 | 2121.544211667295 | 2039.5361811764842 | 2119.7333114354205 | 1991.950683960193 | 2117.8799460018513 | 1990.8028256714204 | 2119.7684474928387 |
| f\_lot\_sigma\_Hz | 46.857592757299045 | 49.883716770873605 | 15.841362899407933 | 17.000698973722393 | 28.512210126000006 | 29.633346122776484 | 54.910478350694326 | 58.38186751345714 | 53.78130230500007 | 57.265293288281306 |
| f\_total\_sigma\_Hz | 49.507196931695226 | 52.704435813678344 | 18.21595805074962 | 19.54907676222251 | 30.199322097749523 | 31.386797461196 | 57.61626053214307 | 61.2587067176018 | 56.80937192120342 | 60.489523406135795 |
| Cpk\_R9 | -0.04326446417358476 | 0.7442643490303719 | -0.42287027853089765 | 2.019395397258986 | 0.438496820041479 | 1.2736942512689713 | -0.0434706943407459 | 0.6445301850969616 | -0.05168823983384757 | 0.6602706436993603 |
| yield\_frequency | 0.38586750000000003 | 0.9811675 | 0.03638 | 1.0 | 0.8632625 | 1.0 | 0.3937775 | 0.9491725 | 0.3839175 | 0.95247 |
| yield\_worst\_10pct\_lots | 0.0 | 0.97 | 0.0 | 1.0 | 0.35 | 1.0 | 0.0 | 0.87 | 0.0 | 0.87 |
| V\_air | 118.04353876223684 | 121.79561033841584 | 106.27535003546839 | 110.09552361066622 | 94.11127667270756 | 95.94372376030901 | 85.7804202021917 | 88.45034828116975 | 92.94897254452108 | 95.91238288968258 |
| V\_low\_pressure | 40.34755125504281 | 41.63001789252132 | 36.91268402063349 | 38.23954730584676 | 34.73860105654726 | 35.4149987273046 | 32.466625205271356 | 33.47715364592122 | 34.309010891319645 | 35.40285491158459 |
| Q\_air | 103.78346595608458 | 110.48593657100498 | 60.64472042745791 | 65.08295043043924 | 89.7248181847291 | 93.25291099221701 | 117.53499887705794 | 124.9654517451124 | 87.63960242622699 | 93.31695815293908 |
| Q\_low\_pressure | 888.3380148724443 | 945.7080341327252 | 502.6976283387657 | 539.4871077987206 | 658.5234828230277 | 684.4174551967186 | 820.4823651635243 | 872.3524940754617 | 643.2402174508883 | 684.9097758593763 |
| V\_air\_worst\_shipped | 117.4652686655179 | 126.18743551057274 | 104.4422900611054 | 116.79463777001627 | 95.8447308357876 | 100.01621240342529 | 85.82150021593033 | 89.19186066078957 | 92.81236291429249 | 97.70248695708187 |
| flat\_nm | 67.46371333207223 | 76.45887510968288 | 199.7867751900668 | 230.09925142580002 | 74.86594575849999 | 80.8693470693221 | 31.515183771121592 | 35.62585991518096 | 71.33377247061348 | 80.87523248261023 |
| flat\_worst\_shipped\_nm | 86.93285494424345 | 86.93285494424462 | 265.280633936078 | 265.28063393607687 | 92.13977228745787 | 92.13977228745671 | 40.389520533948584 | 40.38952053394861 | 92.14342321808768 | 92.14342321809208 |
| roc\_m | 6.260959397840808 | 6.260959397840808 | 2.253945383222691 | 2.253945383222691 | 6.260959397840808 | 6.260959397840808 | 14.087158645141818 | 14.087158645141818 | 6.260959397840808 | 6.260959397840808 |
| roc\_worst\_20C\_m | 5.259742547848951 | 5.259742547848951 | 1.8680913997614732 | 1.8680913997614732 | 5.259742547848951 | 5.259742547848951 | 11.914247964982609 | 11.914247964982609 | 5.259742547848951 | 5.259742547848951 |
| roc\_nominal\_cold\_m | 4.072257001457468 | 4.072257001457468 | 1.4660125205246886 | 1.4660125205246886 | 4.072257001457468 | 4.072257001457468 | 9.162578253279305 | 9.162578253279305 | 4.072257001457468 | 4.072257001457468 |
| flat\_plus\_resting\_bow\_nm | 99.80699926199463 | 108.80216103960528 | 289.62923610651796 | 319.94171234225115 | 107.20923168842239 | 113.2126329992445 | 45.88997751775377 | 50.00065366181314 | 103.67705840053588 | 113.21851841253263 |
| tau\_MPa | 241.24438810313453 | 273.4103065168858 | 164.49604836931957 | 189.45406950121628 | 167.19232400809247 | 180.5992556502508 | 259.4203042354641 | 293.2577352226985 | 330.49124128989786 | 374.69707611211345 |
| tau\_worst\_MPa | 246.17585754680536 | 278.9993052197127 | 164.9287612579344 | 189.9524353798279 | 169.13994641648642 | 182.7030553272424 | 267.37600215616857 | 302.2511328721905 | 339.3589264835468 | 384.75088480300207 |
| gap\_rule\_um | 3.3333333333333335 | 3.3333333333333335 | 3 | 3 | 3.3333333333333335 | 3.3333333333333335 | 5.0 | 5.0 | 3.3333333333333335 | 3.3333333333333335 |
| package | 5 mbar | 5 mbar | air | 5 mbar | air | air | air | air | air | air |
| V\_as\_packaged | 40.34755125504281 | 41.63001789252132 | 106.27535003546839 | 38.23954730584676 | 94.11127667270756 | 95.94372376030901 | 85.7804202021917 | 88.45034828116975 | 92.94897254452108 | 95.91238288968258 |
| sideways\_derated\_over\_scan | 1.1396936775938358 | 1.2891941822303268 | 1.343024626896836 | 1.574755504129322 | 0.6909383047357941 | 0.7571450729410688 | 1.075726540495559 | 1.2218505977620784 | 1.6732415019909939 | 1.8980985432048372 |
| mode\_piston\_Hz | 5071.145004730544 | 6118.465597545756 | 2603.323101928114 | 3217.738713779176 | 2619.319742229569 | 2940.613511653235 | 7830.814102914629 | 9411.854012979316 | 8805.289057630827 | 10629.776722133545 |
| mode\_piston\_over\_scan | 2.5441930124238494 | 2.883418747413696 | 1.3168921843067434 | 1.5166965157188008 | 1.2842722607248098 | 1.3872563571036862 | 3.9312289033914256 | 4.443997890790307 | 4.4229840062946195 | 5.0145933319773395 |
| mode\_sideways\_Hz | 2327.8481412463716 | 2808.6080668646855 | 2784.1295107062147 | 3441.217613034434 | 1558.3310222196842 | 1749.480670758818 | 2249.813916993967 | 2704.0509281448876 | 3479.0521652319744 | 4199.924327188584 |
| mode\_sideways\_over\_scan | 1.1678812121164255 | 1.3235987070652824 | 1.4083531890572116 | 1.6220343625693403 | 0.7640614746637041 | 0.8253305551791897 | 1.129452619038297 | 1.276772525869379 | 1.7475624006403676 | 1.981312785439398 |
| mode\_inplane\_rot\_Hz | 5610.660930224963 | 6423.364083264085 | 7280.206239432633 | 8418.795672376287 | 4830.772649459543 | 5192.407234918517 | 5257.573011348143 | 6010.87039306785 | 7052.019662719052 | 8183.496861951849 |
| mode\_inplane\_rot\_over\_scan | 2.814868105810815 | 3.0271067351554137 | 3.6826956629967924 | 3.968239561578621 | 2.368564330480749 | 2.44955684137566 | 2.6394092251799997 | 2.8381544498852325 | 3.542299403930512 | 3.86056169089171 |
| mode\_rocking\_Hz | 17328.411144630667 | 19838.42815502145 | 9703.074435525139 | 11220.588865200913 | 11556.087770443832 | 12421.183545725147 | 26025.158766513767 | 29754.00550156415 | 25401.63225661064 | 29477.25443242423 |
| mode\_rocking\_over\_scan | 8.693662379886819 | 9.34915703119319 | 4.908304650477634 | 5.288878168785742 | 5.666037149572816 | 5.859785982847951 | 13.065162193058518 | 14.04895757086419 | 12.759491763351129 | 13.90588413903817 |
| R4\_problem |   |   |   |   | sideways below scan | sideways below scan | sideways within 10 % of scan |   |   | sideways within 10 % of drive |
| comb\_snap\_index | 0.24639137728411808 | 0.20012774681809056 | 2.439664801278169 | 0.23619896138439492 | 3.5561117691908923 | 3.1990491894440525 | 1.475874224937659 | 1.2005161350996558 | 1.627748965533372 | 1.287054068037004 |
| gross\_die\_per\_wafer | 758 | 758 | 666 | 666 | 547 | 547 | 745 | 745 | 875 | 875 |
| die\_started | 6122.448979591837 | 6122.448979591837 | 5680.622764569746 | 6122.448979591837 | 5680.622764569746 | 5680.622764569746 | 5680.622764569746 | 5680.622764569746 | 5680.622764569746 | 5680.622764569746 |
| good\_die\_per\_lot\_before\_frequency | 7731.599999999999 | 7731.599999999999 | 6793.2 | 6793.2 | 5579.4 | 5579.4 | 7599.0 | 7599.0 | 8925.0 | 8925.0 |
| lots\_expected | 2.8635 | 1.03725 | 26.9325 | 1.0 | 2.0785 | 2.0 | 2.715 | 1.07225 | 2.60825 | 1.054 |
| p\_one\_lot\_enough | 0.27825 | 0.96275 | 0.0 | 1.0 | 0.0 | 0.0 | 0.30675 | 0.928 | 0.3255 | 0.946 |
| cost\_nre | 14.722222222222221 | 14.722222222222221 | 12.037037037037036 | 14.722222222222221 | 12.037037037037036 | 12.037037037037036 | 12.037037037037036 | 12.037037037037036 | 12.037037037037036 | 12.037037037037036 |
| cost\_wafers | 13.999333333333334 | 5.071000000000001 | 135.261 | 5.022222222222222 | 10.161555555555555 | 9.777777777777779 | 16.410666666666664 | 6.481155555555556 | 12.751444444444445 | 5.1528888888888895 |
| cost\_assembly | 49.65986394557823 | 49.65986394557823 | 15.358720807910794 | 49.65986394557823 | 15.358720807910794 | 15.358720807910794 | 15.358720807910794 | 15.358720807910794 | 15.358720807910794 | 15.358720807910794 |
| cost\_test | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 | 6.224489795918367 |
| cost\_per\_module | 84.60590929705216 | 75.67757596371882 | 168.8812476408662 | 75.62879818594104 | 43.78180319642175 | 43.39802541864397 | 50.030914307532875 | 40.10140319642176 | 46.37169208531064 | 38.77313652975509 |
| cost\_p90 | 95.05102040816325 | 75.4954648526077 | 264.6424698630884 | 75.62879818594104 | 43.398025418643975 | 43.398025418643975 | 63.842469863088425 | 39.66469208531064 | 58.06469208531065 | 38.50913652975509 |
| R1 | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg | pass at 11.55 deg |
| R2 | FAIL | pass | FAIL | pass | pass | pass | FAIL | pass | FAIL | pass |
| R3 | FAIL: mean outside range | pass with 100 % screen | FAIL: mean outside range | pass with 100 % screen | pass with 100 % screen | pass with 100 % screen | FAIL: mean outside range | pass with 100 % screen | FAIL: mean outside range | pass with 100 % screen |
| R4 | pass | pass | pass | pass | FAIL | FAIL | FAIL | pass | pass | FAIL |
| R5 | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| R6 | pass | pass | FAIL | FAIL | pass | pass | pass | pass | pass | pass |
| R7 | pass | pass | FAIL | FAIL | pass | pass | pass | pass | pass | pass |
| R8 | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| R9 | FAIL | FAIL | FAIL | pass | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| R10 | FAIL | FAIL | FAIL | FAIL | pass | pass | FAIL | pass | pass | pass |
| L\_change\_um | 0.0 | -160.0 | 0.0 | -220.0 | 0.0 | -170.0 | 0.0 | -150.0 | 0.0 | -105.0 |
| L\_within\_outline\_limit | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |

## model/mm4\_run1\_check.csv

[Open the file](output/model/mm4_run1_check.csv) · CSV table, 1 KB

| hinge\_drawn\_um | die | f\_measured\_Hz | f\_model\_no\_factor\_Hz | f\_ratio | f\_ratio\_ROMv7 | Q\_measured | Q\_from\_CFD\_alone | b\_measured\_Nms | b\_ratio\_to\_CFD\_at\_etched\_gap | V\_measured | V\_model | V\_ratio | V\_ROMv7 | comb\_snap\_index | predicted\_mode\_piston\_Hz |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 22 | 6 | 1848.5 | 1832.5 | 1.0087 | 0.99839 | 91.717 | 120.19 | 1.2565e-11 | 1.4013 | 89.783 | 90.665 | 0.99028 | 71.517 | 2.8066 | 5385.8 |
| 26 | 5 | 2285.1 | 2269.3 | 1.007 | 0.99513 | 113.66 | 148.58 | 1.2534e-11 | 1.3978 | 100.54 | 100.68 | 0.99858 | 79.516 | 2.0912 | 5874.1 |
| 30 | 6 | 2720.1 | 2699.3 | 1.0077 | 0.9919 | 134.98 | 176.86 | 1.2563e-11 | 1.401 | 108.93 | 109.97 | 0.99054 | 86.754 | 1.5756 | 6324.9 |
| 34 | 6 | 3140.5 | 3116.3 | 1.0078 | 0.98684 | 155.83 | 204.2 | 1.2564e-11 | 1.4012 | 116.98 | 118.17 | 0.9899 | 93.219 | 1.2348 | 6745.5 |

… (more columns in the original file)

## model/mm4\_sensitivity.csv

[Open the file](output/model/mm4_sensitivity.csv) · CSV table, 6 KB

| concept | case | L\_um | f\_mean\_process\_Hz | Cpk\_R9 | yield\_frequency | p\_one\_lot\_enough | lots\_expected | V\_air | V\_air\_worst\_shipped | V\_low\_pressure | mode\_sideways\_over\_scan | sideways\_derated\_over\_scan | R4 | package | cost\_per\_module |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MM4-D | base | 1150 | 2117.9 | 0.64453 | 0.94917 | 0.928 | 1.0722 | 88.45 | 89.192 | 33.477 | 1.2768 | 1.2219 | pass | air | 40.101 |
| MM4-D | lot-to-lot etch spread x 1.5 | 1150 | 2117.9 | 0.4483 | 0.88739 | 0.83575 | 1.1783 | 88.45 | 89.209 | 33.477 | 1.2768 | 1.2219 | pass | air | 40.742 |
| MM4-D | lot-to-lot etch spread x 2 | 1150 | 2117.9 | 0.35195 | 0.85443 | 0.791 | 1.2292 | 88.45 | 89.212 | 33.477 | 1.2768 | 1.2219 | pass | air | 41.05 |
| MM4-D | mean etch loss -0.4 um from the eight-lot mean | 1150 | 2173.6 | 0.36456 | 0.8859 | 0.82925 | 1.1843 | 88.011 | 89.119 | 32.803 | 1.2849 | 1.2256 | pass | air | 40.778 |
| MM4-D | mean etch loss -0.2 um from the eight-lot mean | 1150 | 2145.8 | 0.51192 | 0.93121 | 0.90075 | 1.1025 | 88.242 | 89.159 | 33.149 | 1.2808 | 1.2238 | pass | air | 40.284 |
| MM4-D | mean etch loss +0.2 um from the eight-lot mean | 1150 | 2090 | 0.49197 | 0.92787 | 0.9045 | 1.0985 | 88.637 | 89.213 | 33.788 | 1.2727 | 1.2197 | pass | air | 40.26 |
| MM4-D | mean etch loss +0.4 um from the eight-lot mean | 1150 | 2062 | 0.34017 | 0.87474 | 0.81675 | 1.198 | 88.803 | 89.23 | 34.081 | 1.2687 | 1.2175 | pass | air | 40.861 |
| MM4-D | mean etch loss of the four 50 um lots only | 1150 | 2089.9 | 0.49178 | 0.92778 | 0.90525 | 1.0973 | 88.638 | 89.213 | 33.788 | 1.2727 | 1.2197 | pass | air | 40.253 |
| MM4-D | mean etch loss of the two 75 um lots only | 1150 | 2128.4 | 0.60486 | 0.94643 | 0.9185 | 1.0833 | 88.374 | 89.182 | 33.356 | 1.2783 | 1.2226 | pass | air | 40.168 |
| MM4-D | lot acceptance tightened to +/- 0.5 um | 1150 | 2117.9 | 0.64453 | 0.99927 | 1 | 1 | 88.45 | 89.129 | 33.477 | 1.2768 | 1.2219 | pass | air | 39.665 |
| MM4-D | DRIE-1 etch (withdrawn) | 1150 | 2300.5 | -0.98072 | 0.0003875 | 0 |   | 86.791 | 87.964 | 31.059 | 1.3031 | 1.23 | pass | air |   |
| MM4-D | hinge length -50 um | 1100 | 2165.5 | 0.39349 | 0.85538 | 0.81275 | 1.2152 | 89.439 | 90.301 | 33.851 | 1.3348 | 1.2788 | pass | air | 40.966 |
| MM4-D | hinge length +50 um | 1200 | 2073.3 | 0.41046 | 0.87162 | 0.83475 | 1.1845 | 87.514 | 88.072 | 33.123 | 1.2236 | 1.1694 | pass | air | 40.78 |
| MM4-D | no guard band at wafer test | 1150 | 2117.9 | 0.64453 | 0.96705 | 0.948 | 1.0525 | 88.45 | 89.217 | 33.477 | 1.2768 | 1.2219 | pass | air | 39.982 |
| MM4-D | no wafer-level test; bad die found at final test | 1150 | 2117.9 | 0.64453 | 0.94917 | 0.928 | 1.0722 | 88.45 | 89.192 | 33.477 | 1.2768 | 1.2219 | pass | air | 40.34 |
| MM4-D | all extra damping put on the plate, none on the comb | 1150 | 2117.9 | 0.64453 | 0.94917 | 0.928 | 1.0722 | 85.475 | 86.7 | 33.477 | 1.2768 | 1.2235 | pass | air | 40.101 |
| MM4-D | air damping +10 % (hot air and larger swing) | 1150 | 2117.9 | 0.64453 | 0.94917 | 0.928 | 1.0722 | 92.768 | 93.545 | 35.111 | 1.2768 | 1.2193 | pass | air | 40.101 |
| MM4-D | sealed in air | 1150 | 2117.9 | 0.64453 | 0.94917 | 0.928 | 1.0722 | 88.45 | 89.192 | 33.477 | 1.2768 | 1.2219 | pass | air | 40.101 |
| MM4-D | sealed at 5 mbar | 1150 | 2117.9 | 0.64453 | 0.94917 | 0.9155 | 1.0873 | 88.45 | 89.192 | 33.477 | 1.2768 | 1.2437 | pass | 5 mbar | 77.178 |
| MM4-A | base | 1200 | 2121.9 | 0.74426 | 0.98117 | 0.96275 | 1.0373 | 121.8 | 126.19 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 75.678 |
| MM4-A | lot-to-lot etch spread x 1.5 | 1200 | 2121.9 | 0.52136 | 0.95135 | 0.90975 | 1.0905 | 121.8 | 126.24 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 75.938 |
| MM4-A | lot-to-lot etch spread x 2 | 1200 | 2121.9 | 0.41702 | 0.9354 | 0.8795 | 1.1213 | 121.8 | 126.26 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 76.088 |
| MM4-A | mean etch loss -0.4 um from the eight-lot mean | 1200 | 2169.5 | 0.45252 | 0.94187 | 0.89025 | 1.1107 | 119.62 | 125.89 | 40.501 | 1.333 | 1.2973 | pass | 5 mbar | 76.037 |
| MM4-A | mean etch loss -0.2 um from the eight-lot mean | 1200 | 2145.8 | 0.5972 | 0.96744 | 0.94125 | 1.059 | 120.73 | 126.1 | 41.078 | 1.3283 | 1.2932 | pass | 5 mbar | 75.784 |
| MM4-A | mean etch loss +0.2 um from the eight-lot mean | 1200 | 2098.1 | 0.62078 | 0.97506 | 0.9595 | 1.0405 | 122.81 | 126.25 | 42.157 | 1.319 | 1.2852 | pass | 5 mbar | 75.693 |
| MM4-A | mean etch loss +0.4 um from the eight-lot mean | 1200 | 2074.1 | 0.46912 | 0.95587 | 0.92075 | 1.0795 | 123.77 | 126.28 | 42.659 | 1.3144 | 1.2811 | pass | 5 mbar | 75.884 |
| MM4-A | mean etch loss of the four 50 um lots only | 1200 | 2098 | 0.62059 | 0.97502 | 0.9595 | 1.0405 | 122.81 | 126.25 | 42.157 | 1.319 | 1.2851 | pass | 5 mbar | 75.693 |
| MM4-A | mean etch loss of the two 75 um lots only | 1200 | 2130.9 | 0.68863 | 0.97793 | 0.95975 | 1.0402 | 121.4 | 126.14 | 41.425 | 1.3254 | 1.2907 | pass | 5 mbar | 75.692 |
| MM4-A | lot acceptance tightened to +/- 0.5 um | 1200 | 2121.9 | 0.74426 | 0.99994 | 1 | 1 | 121.8 | 125.48 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 75.495 |
| MM4-A | DRIE-1 etch (withdrawn) | 1200 | 2264.2 | -0.43449 | 0.035855 | 0 | 23.391 | 114.8 | 118.94 | 37.98 | 1.3516 | 1.3131 | pass | 5 mbar | 184.96 |
| MM4-A | hinge length -50 um | 1150 | 2167.6 | 0.44598 | 0.88614 | 0.83225 | 1.1867 | 123.1 | 128.34 | 42.075 | 1.3811 | 1.3442 | pass | 5 mbar | 76.408 |
| MM4-A | hinge length +50 um | 1250 | 2079.1 | 0.5128 | 0.92527 | 0.8845 | 1.1215 | 120.56 | 123.53 | 41.207 | 1.2707 | 1.2385 | pass | 5 mbar | 76.089 |
| MM4-A | no guard band at wafer test | 1200 | 2121.9 | 0.74426 | 0.99077 | 0.9825 | 1.0175 | 121.8 | 126.41 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 75.581 |
| MM4-A | no wafer-level test; bad die found at final test | 1200 | 2121.9 | 0.74426 | 0.98117 | 0.96275 | 1.0373 | 121.8 | 126.19 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 75.863 |
| MM4-A | all extra damping put on the plate, none on the comb | 1200 | 2121.9 | 0.74426 | 0.98117 | 0.96275 | 1.0373 | 122.98 | 128.1 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 75.678 |
| MM4-A | air damping +10 % (hot air and larger swing) | 1200 | 2121.9 | 0.74426 | 0.98117 | 0.96275 | 1.0373 | 127.74 | 132.35 | 43.662 | 1.3236 | 1.2889 | pass | 5 mbar | 75.678 |
| MM4-A | sealed in air | 1200 | 2121.9 | 0.74426 | 0.98117 | 0.97425 | 1.0257 | 121.8 | 126.19 | 41.63 | 1.3236 | 1.265 | pass | air | 38.635 |
| MM4-A | sealed at 5 mbar | 1200 | 2121.9 | 0.74426 | 0.98117 | 0.96275 | 1.0373 | 121.8 | 126.19 | 41.63 | 1.3236 | 1.2892 | pass | 5 mbar | 75.678 |
| MM4-E | E at 785 um | 785 | 2119.8 | 0.66027 | 0.95247 | 0.946 | 1.054 | 95.912 | 97.702 | 35.403 | 1.9813 | 1.8981 | FAIL | air | 38.773 |
| MM4-E | E at 825 um | 825 | 2067.7 | 0.38497 | 0.85376 | 0.8435 | 1.1743 | 94.728 | 95.859 | 34.966 | 1.8852 | 1.8061 | FAIL | air | 39.361 |
| MM4-E | E at 865 um | 865 | 2019.4 | 0.11431 | 0.58593 | 0.536 | 1.7372 | 93.613 | 93.985 | 34.554 | 1.7981 | 1.7221 | FAIL | air | 42.113 |
| MM4-E | E at 890 um | 890 | 1990.8 | -0.051688 | 0.38392 | 0.3255 | 2.6082 | 92.949 | 92.812 | 34.309 | 1.7476 | 1.6732 | pass | air | 46.372 |

… (more columns in the original file)
