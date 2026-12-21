# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NMR-1131\_RevA\_design\_note\_to\_CDI.docx

[Open the file](output/NMR-1131_RevA_design_note_to_CDI.docx) · Word document, 39 KB

**Nine Mile Run Laser Works, LLC**, Pittsburgh, PA

**To:** Nathan Abebe, Chartiers Downhole Instruments **Cc:** Walter Bradley **Date:** August 20, 2026

**From:** Kathleen Walker

**Subject:** BrineLine 40 laser module: design NMR-1131 Rev A, pump setting, and answers to your August 13 email

Nathan,

The design meets your 1.4 mJ, 3.4 ns and one-pulse lines at every oven point. It will not give 3 mJ, and the 4 mJ we showed you on April 9 was our mistake: it was two pulses added together. Walter’s preset has to change. We also need one answer from Walter about the sleeve before we bond anything to the rail.

##### Pump setting, the same for every well

| Diode current | Pump pulse width | Diode coolant |
|---------------|------------------|---------------|
| **270 A**     | **180 µs**       | **25 °C**     |

These three numbers leave at least 15 % of pump power between the setting and both ways to fail: no pulse at 85 °C, and two pulses at 10 °C. The diode runs at 263 W, inside the 270 W (90 % of rating) we hold pump diodes to.

##### What you will measure in the oven

| **Module, °C** | **Rate, Hz** | **Energy, mJ** | **Pulse, ns** | **Pulses per shot** | **Beam at lens, mm** |
|----------------|--------------|----------------|---------------|---------------------|----------------------|
| 10             | 1            | 1.56           | 2.97          | 1                   | 1.03                 |
| 10             | 10           | 1.46           | 2.97          | 1                   | 1.00                 |
| 25             | 1            | 1.60           | 2.96          | 1                   | 1.03                 |
| 25             | 10           | 1.50           | 2.96          | 1                   | 1.00                 |
| 45             | 1            | 1.67           | 2.95          | 1                   | 1.03                 |
| 45             | 10           | 1.57           | 2.95          | 1                   | 1.00                 |
| 65             | 1            | 1.74           | 2.95          | 1                   | 1.03                 |
| 65             | 10           | 1.63           | 2.95          | 1                   | 1.00                 |
| 85             | 1            | 1.82           | 2.94          | 1                   | 1.03                 |
| 85             | 10           | 1.70           | 2.94          | 1                   | 1.00                 |

These are calculated values. The same calculation matches our March bench runs to 1.2 % on energy (one standard deviation) and 1.5 % on pulse duration. Energy rises with well temperature at a fixed setting, from 1.47 mJ at 12 °C to 1.70 mJ at 84 °C at 10 Hz, so your calibration should carry zone temperature.

##### Your three questions

**1. Can you have 3 mJ? No.** Plan on 1.46 mJ at the coldest point and 1.82 mJ at best. The Q-switch, the mirror and the beam size fix the energy of a pulse. Scaled to 3 mJ, this laser would need about 530 W from a 300 W diode and a 1.5 mm beam at your lens, where you allow 1.2 mm.

On April 9 our power meter was adding two pulses of about 2.05 mJ, 106 µs apart. Your gate stays open 900 µs, so it would take in both plasmas, and your calibration is built on one. A single BB-7 pulse also ran 4.3 to 4.4 ns, over your 3.4 ns limit. I am sorry that number reached your board. For weak strontium, add shots: going from 1 to 10 Hz gives ten times as many for 6 % less energy in each.

**2. What is X, and where do they stop? X is zero, and they stop at 270 A.** Ten percent more current lowers pulse energy by 0.7 %. It only makes the pulse come sooner. Above 274 A the 15 % margin is gone, and near 312 A a second pulse appears in a cold zone. A power meter would then read double, which looks like success and spoils the calibration. Please write the line as: “Do not change the diode current. In a dark zone, raise the repetition rate or stay longer.”

**3. One setting for every well?** Yes, the three numbers above, from 12 to 84 °C and from 1 to 10 Hz.

##### Walter: can the preset stay?

**No. Please replace 235 A, 250 µs, 22 °C with 270 A, 180 µs, 25 °C.** The old preset would probably fire this laser once per shot, but at 10 °C it sits only 4 % below a second pulse. A pump spot 3 % small, which our build tolerance allows, would give two pulses in shallow zones. The longer pump pulse is the cause, so lowering the current alone does not fix it. The other trailer keeps its own numbers, so please label this one for the night crew.

##### The design

- **Laser:** Nd:YAG rod, 10 mm, 1.0 at.%; Cr:YAG Q-switch, 30 % initial transmission; output mirror 40 %, 3 m concave. A more opaque Q-switch gives more energy but overloads its own coating.

- **Cavity:** 144 mm from rod face to mirror. Longer gives slightly more energy but a longer pulse and less tolerance on the pump spot.

- **Pump optics:** 10 mm and 25 mm lenses, which image your 400 µm fiber to a 1.0 mm spot. That size suits the laser mode with the pump power your tether delivers.

- **Fit:** exit face at Z = 194.35 mm, inside your 206.0 limit. The mirror sits beyond the sleeve because a cavity short enough to fit ahead of it gives only 1.1 mJ.

##### Where it stands against CDI-PS-118 Rev C

No shall line fails by calculation, provided the rail can pass the sleeve (3.9, below). Two objectives are missed: energy (3.2) by 1.54 mJ, and 20 Hz (3.5), where energy at 10 °C would be 1.37 mJ. Pulse duration meets the 3 ns objective by only 1 %. Shock (3.10) is not yet shown: we have thermal data on these bonds and no shock data. Wavelength (3.1) and beam quality (3.6) are expected to pass and will be measured on the first article. Where we had to choose, we protected one pulse per shot first and 1.4 mJ second, because a double pulse gives no sign at surface.

##### What we need from you

- **Sleeve, before we bond to the rail.** Our mirrors are held by one continuous Ø27.8 mm, four-rod Invar rail running from Z = -5 to 195. SB-118-04 shows the sleeve closing the bore to Ø12.0 mm from Z = 128 to 142, with no passage for the rods. Walter, please confirm the sleeve can be cut to pass them and can be fitted around the rail. If it cannot, the 1.4 mJ line cannot be met with the parts we have, and October 2 is at risk.

- **Power at the nose ferrule, before the oven test.** At the new setting we expect 167 W peak, or 30.0 mJ per pump shot. T-06 was tested at 850 nm; we calculate 1.98 dB at the diode’s 806 nm, against the 1.74 dB reported. If you read more than 5 % away from 167 W, call me before you change anything.

- **Mounting.** Our rail ends 11 mm short of the nose ring. Walter, please send the screw positions so we can make the adapter.

Layout drawing NMR-1131 Rev A goes with this note.

Kathleen Walker

Nine Mile Run Laser Works, LLC

## NMR-1131\_RevA\_design\_workbook.xlsx

[Open the file](output/NMR-1131_RevA_design_workbook.xlsx) · Excel workbook, 278 KB

**Sheet: Summary**

| NMR-1131 Rev A: CDI downhole laser module, optical design |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Passively Q-switched Nd:YAG at 1064 nm for CDI-PS-118 Rev C. Status cells are live: change a part on Inputs and they follow. |   |   |   |   |   |   |   |   |   |
| Design |   |   |   |   |   |   |   |   |   |
| Rod / Q-switch / output coupler |   | NY-1010  /  CR-02  /  OC-40-300 |   |   |   |   |   |   |   |
| Pump relay |   | LN-010  /  LN-025 |   |   |   |   |   |   |   |
| Cavity length, mm |   | 144 |   |   |   |   |   |   |   |
| Pump setting |   | 270 A,  180 µs,  coolant 25 °C |   |   |   |   |   |   |   |
| Performance at the oven points |   |   |   |   |   |   |   |   |   |
| Module, °C | Rate, Hz | Energy, mJ | Pulse, ns | Pulses per shot | Beam at lens, mm | Beam at exit face, mm | First pulse, µs | First threshold margin | Second threshold margin |
| 10 | 1 | 1.5567 | 2.9677 | 1 | 1.0345 | 0.9421 | 120.494 | 1.3311 | 1.1701 |
| 10 | 10 | 1.4595 | 2.9677 | 1 | 1.0016 | 0.909 | 120.494 | 1.3311 | 1.1701 |
| 25 | 1 | 1.6032 | 2.9615 | 1 | 1.0344 | 0.9421 | 124.316 | 1.2999 | 1.1983 |
| 25 | 10 | 1.5027 | 2.9615 | 1 | 1.0015 | 0.9088 | 124.316 | 1.2999 | 1.1983 |
| 45 | 1 | 1.6716 | 2.953 | 1 | 1.0344 | 0.9421 | 130.105 | 1.2564 | 1.2401 |
| 45 | 10 | 1.5663 | 2.953 | 1 | 1.0013 | 0.9086 | 130.105 | 1.2564 | 1.2401 |
| 65 | 1 | 1.7389 | 2.9454 | 1 | 1.0344 | 0.9421 | 136.6 | 1.212 | 1.2858 |
| 65 | 10 | 1.6292 | 2.9454 | 1 | 1.0012 | 0.9086 | 136.6 | 1.212 | 1.2858 |
| 85 | 1 | 1.8193 | 2.9372 | 1 | 1.0344 | 0.9421 | 144.638 | 1.1628 | 1.3405 |
| 85 | 10 | 1.7043 | 2.9372 | 1 | 1.0011 | 0.9085 | 144.638 | 1.1628 | 1.3405 |
| Line-by-line compliance |   |   |   |   |   |   |   |   |   |
| Line | Requirement | Limit | Worst value | Unit | Margin | Status | Where it comes from |   |   |
| CDI 3.1 | Wavelength, ±1 nm of 1064 |   | 1064.0 to 1064.5 | nm |   | VERIFY | Nd:YAG line, about +0.005 nm/°C (handbook value, not in the folder). Measure on first article. |   |   |
| CDI 3.2 | Pulse energy, every pulse, shall | 1.4 | 1.4595 | mJ | 0.0425 | PASS | Lowest at 10 °C, 10 Hz |   |   |
| CDI 3.2 | Pulse energy, objective | 3 | 1.4595 | mJ | -0.5135 | NOT MET | Not met. See Options for what 3 mJ would take |   |   |
| CDI 3.3 | Pulse duration, shall | 3.4 | 2.9677 | ns | -0.1271 | PASS | Longest at 10 °C |   |   |
| CDI 3.3 | Pulse duration, objective | 3 | 2.9677 | ns | -0.0108 | MET | Margin is about the BB-7 scatter, so treat as likely, not assured |   |   |
| CDI 3.4 | Laser pulses per pump shot, fewest | 1 | 1 |   |   | PASS |   |   |   |
| CDI 3.4 | Laser pulses per pump shot, most | 1 | 1 |   |   | PASS |   |   |   |
| CDI 3.5 | Energy at 20 Hz, objective rate | 1.4 | 1.3717 | mJ | -0.0202 | NOT MET | 1 to 10 Hz is met. 20 Hz would pass on count and pulse, but not on energy at 10 °C |   |   |
| CDI 3.6 | M² at most 1.3 |   | 1.1 on BB-7 |   |   | VERIFY | Image/mode ratio on BB-7 was 1.09; this design sits at 1.09 to 1.13. Measure on first article. |   |   |
| CDI 3.7 | Beam at CDI lens, smallest | 0.9 | 1.0011 | mm | 0.1124 | PASS |   |   |   |
| CDI 3.7 | Beam at CDI lens, largest (first shot) | 1.2 | 1.0385 | mm | -0.1346 | PASS | Stays under 1.2 mm even at M² 1.3 (Tolerances) |   |   |
| CDI 3.8 | 10 to 85 °C, no heater or cooler |   | All columns |   |   | MET | Evaluated at every oven point |   |   |
| CDI 3.9 | Exit face Z | 206 | 194.35 | mm | -0.0566 | PASS | Layout |   |   |
| CDI 3.9 | Optics and cells clear of the sleeve |   | clear |   |   | PASS | Layout |   |   |
| CDI 3.9 | Rail through the sleeve, Ø27.8 against Ø12.0 |   | Not shown on SB-118-04 |   |   | HOLD | CDI to confirm passages for four rail rods before the rail is bonded |   |   |
| CDI 3.10 | Shock 50 g, 11 ms |   | No data |   |   | VERIFY | DR-07 test data is thermal only. Needs a shock test on the bonded rail. |   |   |
| CDI 3.11 | No adjustment after closing |   | None |   |   | MET | All cells bonded |   |   |
| DR-07 4.1 | Image / mode, lowest | 1.05 | 1.0843 | x | 0.0327 | PASS | First shot, no thermal lens |   |   |
| DR-07 4.1 | Image / mode, highest | 1.25 | 1.1247 | x | -0.1002 | PASS | 10 Hz |   |   |
| DR-07 4.2 | First threshold margin | 1.15 | 1.1628 | x | 0.0111 | PASS | 85 °C |   |   |
| DR-07 4.2 | Second threshold margin | 1.15 | 1.1701 | x | 0.0175 | PASS | 10 °C |   |   |
| DR-07 4.3 | Diode peak power | 270 | 262.667 | W | -0.0272 | PASS |   |   |   |
| DR-07 4.4 | Q-switch fluence / allowed | 1 | 0.9455 | x | -0.0545 | PASS | Both passes added; threshold scaled by √(pulse/10 ns). Tightest surface |   |   |
| DR-07 4.4 | Rod and OC coatings, highest / allowed | 1 | 0.5909 | x | -0.4091 | PASS |   |   |   |
| DR-07 4.5 | Axis shift at 30 µrad | 0.1 | 0.09 | mm | -0.1 | PASS | Leaves the difference for setting error at bonding |   |   |
| DR-07 4.6 | All face and cell gaps |   | clear |   |   | PASS | Layout |   |   |
| DR-07 4.7 | Thermal lens carried in the mode |   | 17.4 m at 10 Hz |   |   | MET | Placed at rod S1 |   |   |
| Diode | Duty cycle, at most 1 % | 0.01 | 0.0018 |   | -0.82 | PASS | Lakemont sheet |   |   |
| Sheet guide: Inputs (change here), Chain (every number), Layout (Z stations), Parts, Options, Current sweep, Preset, Tolerances, BB-7 check, Calls. The last six are working and source data. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: change the yellow cells |   |   |   |
|---|---|---|---|
| Pick parts by stock number from the lists. Every sheet follows, except the parts typed into Options 2 to 21 and the BB-7 bench set-up. |   |   |   |
| Choice | Value | Unit | Why this one |
| Rod | NY-1010 | stock no. | 1.0 at.% x 10 mm absorbs the most pump of the free rods, so it needs the least diode power. |
| Q-switch | CR-02 | stock no. | T0 0.30 is the highest energy that stays inside both the 270 W diode limit and DR-07 4.4. |
| Output coupler | OC-40-300 | stock no. | 40 % holds energy above 1.4 mJ within the pump we have; 3 m holds the axis within 0.10 mm at 30 µrad. |
| Pump lens 1 (collimator) | LN-010 | stock no. | With LN-025 gives a 1.00 mm image. LN-008 with LN-020 gives the same ratio, but LN-020 is shared with job 2238. |
| Pump lens 2 (focus) | LN-025 | stock no. | Ratio 2.5 is the only cage ratio that keeps the image 1.05 to 1.25 times the mode at the pump power we have. |
| Cavity length, rod S1 to OC curved face | 144 | mm | Longest cavity that keeps pulse duration under the 3 ns objective and 4.1 in rule with the image 3 % small. |
| Lens 1 to lens 2, principal planes | 10.1 | mm | Leaves 4.1 mm between cells so lens 2 can be reached; light is collimated here so length does not matter. |
| Rod S2 to Q-switch, face to face | 8 | mm | Same as BB-7, so the bench data carries over directly. |
| Diode current | 270 | A | Middle of the 267 to 274 A window that keeps 15 % to both thresholds at every temperature. |
| Pump pulse width | 180 | µs | Short pulse spreads the two thresholds apart; shorter still runs the diode over 270 W. |
| Diode coolant | 25 | °C | Absorption is nearly the same from 10 to 85 °C, and 25 °C is a measured column on the diode sheet. |
| Live result at the worst condition |   |   |   |
| Lowest energy, mJ (need 1.4) | 1.4595 |   |   |
| Longest pulse, ns (need 3.4) | 2.9677 |   |   |
| First threshold margin (need 1.15) | 1.1628 |   |   |
| Second threshold margin (need 1.15) | 1.1701 |   |   |
| Diode peak, W (limit 270) | 262.667 |   |   |
| Q-switch fluence / allowed (limit 1) | 0.9455 |   |   |
| Lines failing on Summary | 0 |   |   |
| After a change, also read Layout for Z stations. If margins leave 1.15, move the current first. |   |   |   |

**Sheet: Chain**

| Pump diode to output beam |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ten oven points of CDI-PS-118 sec. 5, then first shot with no thermal lens, the 20 Hz objective, and the Sardis zone ends. Newton steps are folded; unfold with the outline. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Unit | Basis | 10 °C<br>1 Hz | 10 °C<br>10 Hz | 25 °C<br>1 Hz | 25 °C<br>10 Hz | 45 °C<br>1 Hz | 45 °C<br>10 Hz | 65 °C<br>1 Hz | 65 °C<br>10 Hz | 85 °C<br>1 Hz | 85 °C<br>10 Hz | 10 °C<br>first shot | 85 °C<br>first shot | 10 °C<br>20 Hz |
| Condition and settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module temperature | °C | CDI 3.8 | 10 | 10 | 25 | 25 | 45 | 45 | 65 | 65 | 85 | 85 | 10 | 85 | 10 |
| Repetition rate | Hz | CDI 3.5 | 1 | 10 | 1 | 10 | 1 | 10 | 1 | 10 | 1 | 10 | 0 | 0 | 20 |
| Diode current | A |   | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 |
| Pump pulse width | µs |   | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |
| Coolant | °C |   | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Rod |   |   | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 |
| Q-switch |   |   | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 |
| Output coupler |   |   | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 |
| Lens 1 |   |   | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 |
| Lens 2 |   |   | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 |
| Cavity length, S1 to OC | mm |   | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 |
| Pump image size factor |   | 1.00 = drawing | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Pump power factor |   | 1.00 = test sheet | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Pump at rod, if typed instead of diode | W | blank = use diode |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump center, if typed instead of diode | nm | blank = use diode |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rod length | mm | Stock | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Rod doping | at.% | Stock | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Upper-level lifetime | µs | Stock | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 |
| Q-switch length | mm | Stock | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Q-switch T0, inside crystal |   | Stock | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 |
| OC reflectance |   | Stock | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |
| OC curvature 1/ROC | 1/m | Stock | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 |
| Lens 1 EFL | mm | Stock | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Lens 2 EFL | mm | Stock | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Nd:YAG cross-section at T | cm² | Supplier, linear between points | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Diode to rod |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump center wavelength | nm | Lakemont | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 |
| Pump spectrum width, FWHM | nm | Lakemont | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Diode peak power at fiber port | W | Lakemont, linear in current and coolant | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 |
| Tether fiber loss at pump wavelength | dB/km | Data: A/λ⁴ + B | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 |
| Tether loss, end to end | dB | 500 m and two joints | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 |
| Tether transmission |   |   | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 |
| Peak power out of the nose ferrule | W |   | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 |
| Peak power in the rod | W | DR-07 sec. 3 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 | 161.649 |
| Absorbed fraction, crystal at 10 °C |   | Scan weighted by Gaussian diode line | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 |
| Absorbed fraction, crystal at 45 °C |   | Scan weighted by Gaussian diode line | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 |
| Absorbed fraction, crystal at 85 °C |   | Scan weighted by Gaussian diode line | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 |
| Absorbed fraction at T |   | Linear between scans | 0.8281 | 0.8281 | 0.8319 | 0.8319 | 0.8369 | 0.8369 | 0.8385 | 0.8385 | 0.8401 | 0.8401 | 0.8281 | 0.8401 | 0.8281 |
| Pump image radius at rod | mm | Core x f2/f1 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| Absorbed peak power | W |   | 133.867 | 133.867 | 134.473 | 134.473 | 135.282 | 135.282 | 135.543 | 135.543 | 135.804 | 135.804 | 133.867 | 135.804 | 133.867 |
| Absorbed average power | W | Heat load for the thermal lens | 0.0241 | 0.241 | 0.0242 | 0.2421 | 0.0244 | 0.2435 | 0.0244 | 0.244 | 0.0244 | 0.2444 | 0 | 0 | 0.4819 |
| Thresholds |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2·ln(1/T0), Q-switch round trip |   |   | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 |
| Threshold gain 2·σ·n·l |   | Degnan | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 |
| Inversion x length at threshold | 1/cm² |   | 5.83483178780144e+18 | 5.83483178780144e+18 | 6.00154126745291e+18 | 6.00154126745291e+18 | 6.24695745311084e+18 | 6.24695745311084e+18 | 6.48815272157071e+18 | 6.48815272157071e+18 | 6.77593368905974e+18 | 6.77593368905974e+18 | 5.83483178780144e+18 | 6.77593368905974e+18 | 5.83483178780144e+18 |
| Alpha = σ\_gs(Cr)/σ(Nd) |   | Degnan | 24.3056 | 24.3056 | 25 | 25 | 26.0223 | 26.0223 | 27.027 | 27.027 | 28.2258 | 28.2258 | 24.3056 | 28.2258 | 24.3056 |
| Saturated loss |   | Xiao and Bass | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 |
| Switched loss / alpha |   |   | 0.0707 | 0.0707 | 0.0687 | 0.0687 | 0.066 | 0.066 | 0.0635 | 0.0635 | 0.0609 | 0.0609 | 0.0707 | 0.0609 | 0.0707 |
| Final/initial inversion, start |   | Newton start | 0.135 | 0.135 | 0.1349 | 0.1349 | 0.1347 | 0.1347 | 0.1345 | 0.1345 | 0.1342 | 0.1342 | 0.135 | 0.1342 | 0.135 |
| Newton step 1 |   |   | 0.1866 | 0.1866 | 0.1863 | 0.1863 | 0.1858 | 0.1858 | 0.1855 | 0.1855 | 0.185 | 0.185 | 0.1866 | 0.185 | 0.1866 |
| Newton step 2 |   |   | 0.2042 | 0.2042 | 0.2038 | 0.2038 | 0.2032 | 0.2032 | 0.2027 | 0.2027 | 0.2021 | 0.2021 | 0.2042 | 0.2021 | 0.2042 |
| Newton step 3 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 | 0.2056 | 0.2035 | 0.2056 |
| Newton step 4 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 | 0.2056 | 0.2035 | 0.2056 |
| Newton step 5 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 | 0.2056 | 0.2035 | 0.2056 |
| Newton step 6 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 | 0.2056 | 0.2035 | 0.2056 |

… (64 more rows and more columns in the original file)

**Sheet: Layout**

| Z stations, mm from the pump ferrule tip |   |   |   |   |
|---|---|---|---|---|
| These are the numbers on NMR-1131. They move if you change a part or a length on Inputs; the drawing does not. |   |   |   |   |
| Station | Z, mm | How it is set |   |   |
| Ferrule tip | 0 | CDI origin |   |   |
| Lens 1, entrance vertex | 8.4 | Centered in cell |   |   |
| Lens 1, principal plane | 10 | One focal length from the ferrule |   |   |
| Lens 1, exit vertex | 11.6 |   |   |   |
| Lens 2, entrance vertex | 18.85 |   |   |   |
| Lens 2, principal plane | 20.1 | Collimated space |   |   |
| Lens 2, exit vertex | 21.35 |   |   |   |
| Pump focus, in air with rod out | 45.1 | Set the pump image here |   |   |
| Rod S1, HR 1064 | 44 | Focus 2 mm inside YAG |   |   |
| Rod S2, AR 1064 | 54 |   |   |   |
| Q-switch, entrance face | 62 |   |   |   |
| Q-switch, exit face | 66 |   |   |   |
| OC, curved face (R) | 188 | Cavity length from S1 |   |   |
| OC, flat face = module exit face | 194.35 |   |   |   |
| CDI lens plane | 344.35 | CDI-PS-118 3.7 |   |   |
| Cell | Z start, mm | Z end, mm | Cell stock no. |   |
| Ferrule receiver | -5 | 0 | CL-FR |   |
| Lens 1 cell | 7 | 13 | CL-LN |   |
| Lens 2 cell | 17.1 | 23.1 | CL-LN |   |
| Rod cell | 44 | 54 | CL-RD |   |
| Q-switch cell | 61 | 67 | CL-QS |   |
| OC cell | 186 | 194.35 | CL-OC |   |
| Invar rail | -5 | 195 | CL-BR |   |
| Clearance check | Value, mm | Limit, mm | Result |   |
| Lens 1 to lens 2, faces | 7.25 | 2 | PASS |   |
| Lens 2 to rod, faces | 22.65 | 2 | PASS |   |
| Rod to Q-switch, faces | 8 | 2 | PASS |   |
| Q-switch to OC, faces | 122 | 2 | PASS |   |
| Ferrule receiver to lens 1 cell | 7 | 1 | PASS |   |
| Lens 1 cell to lens 2 cell | 4.1 | 1 | PASS |   |
| Lens 2 cell to rod cell | 20.9 | 1 | PASS |   |
| Rod cell to Q-switch cell | 7 | 1 | PASS |   |
| Q-switch cell to OC cell | 119 | 1 | PASS |   |
| Last cell before the sleeve ends at | 67 | 128 | PASS |   |
| OC cell starts after the sleeve at | 186 | 142 | PASS |   |
| Exit face, not beyond | 194.35 | 206 | PASS |   |
| Rail end, not beyond | 195 | 206 | PASS |   |
| Rail outside diameter against sleeve bore | 27.8 | 12 | HOLD | The continuous rail crosses Z 128 to 142. SB-118-04 shows no passage for its four rods. CDI must confirm before any cell is bonded to the rail. |
| Aperture check | Beam or pump dia., mm | Clear aperture, mm | Fill |   |
| Pump at lens 1 | 4.9105 | 11 | 0.4464 |   |
| Pump at lens 2 | 5.3145 | 11 | 0.4831 |   |
| Pump image at rod | 1 | 4.5 | 0.2222 |   |
| Laser at rod, 1/e², largest | 0.9186 | 4.5 | 0.2041 |   |
| Laser at OC, 1/e², largest | 0.9401 | 11 | 0.0855 |   |

**Sheet: Parts**

| Parts list, NMR-1131 Rev A, one module |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stock numbers follow Inputs. Counts from the cage on 7 August 2026. |   |   |   |   |   |   |
| Item | Stock no. | Description | Qty | Free in cage | Spares left | Note |
| 1 | LN-010 | Pump lens 1, collimator | 1 | 5 | 4 | Curved side toward lens 2 |
| 2 | LN-025 | Pump lens 2, focus | 1 | 3 | 2 | Curved side toward lens 1 |
| 3 | NY-1010 | Nd:YAG rod, S1 (HR 1064 / HT 808) toward the pump | 1 | 2 | 1 |   |
| 4 | CR-02 | Cr:YAG Q-switch | 1 | 1 | 0 | No spare: CR-04 is in quarantine. Inspect at 20x before bonding; it ran on BB-7 |
| 5 | OC-40-300 | Output coupler, concave face toward the rod | 1 | 2 | 1 |   |
| 6 | CL-FR | Ferrule receiver, NMR-1105 | 1 | 3 | 2 |   |
| 7 | CL-LN | Lens cell, NMR-1107 | 2 | 12 | 10 |   |
| 8 | CL-RD | Rod heat-sink cell, NMR-1112 | 1 | 5 | 4 | Cut to the rod length |
| 9 | CL-QS | Crystal cell, NMR-1113 | 1 | 4 | 3 | Length = crystal + 2 mm |
| 10 | CL-OC | Mirror cell, NMR-1109 | 1 | 6 | 5 |   |
| 11 | CL-BR | Invar bore rail, NMR-1120 | 1 | 2 | 1 | HOLD until CDI confirms it can pass the sleeve |
| Not in the cage list, needed to close: WI-12 bonding supplies, and whatever joins the rail (ends Z = 195) to the two M2.5 screws at CDI's nose ring. |   |   |   |   |   |   |

**Sheet: Options**

| Options, and the number that ruled each one out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each option is given the least pump that meets DR-07 4.2 at 85 °C. Red = outside a limit. Cavity lengths give each option its best case. Full working on OptCalc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Option | Rod | Q-switch | OC | Relay | Cavity, mm | Energy, mJ, 10 °C 10 Hz | Pulse, ns, 10 °C | Diode peak needed, W | Second/first threshold | Image/mode, 85 °C unloaded | Image/mode, 10 °C loaded | Beam at lens, mm, largest | Axis shift, mm | Q-switch fluence / allowed |
| Limit |   |   |   |   |   |   | 1.4 | 3.4 | 270 | 1.3225 | 1.05 | 1.25 | 1.2 | 0.1 | 1 |
| 1 | This design | NY-1010 | CR-02 | OC-40-300 | LN-010 / 025 | 144 | 1.4606 | 2.9677 | 259.779 | 1.3606 | 1.0843 | 1.1238 | 1.0385 | 0.09 | 0.9455 |
| 2 | BB-7 as built | NY-1010 | CR-02 | OC-50-500 | LN-010 / 030 | 210 | 1.8995 | 4.3346 | 349.245 | 1.3805 | 1.037 | 1.0945 | 1.247 | 0.15 | 0.8609 |
| 3 | BB-7 mirror, short cavity | NY-1010 | CR-02 | OC-50-500 | LN-010 / 025 | 144 | 1.5675 | 3.0429 | 242.531 | 1.3805 | 0.9498 | 1.0041 | 1.1325 | 0.15 | 1.0275 |
| 4 | OC-40-500 | NY-1010 | CR-02 | OC-40-500 | LN-010 / 025 | 144 | 1.8169 | 2.9677 | 259.779 | 1.3606 | 0.9498 | 1.0076 | 1.1325 | 0.15 | 0.9455 |
| 5 | OC-50-300, longest cavity for 3.4 ns | NY-1010 | CR-02 | OC-50-300 | LN-008 / 020 | 161 | 1.3293 | 3.3756 | 242.531 | 1.3805 | 1.0548 | 1.0903 | 1.0679 | 0.09 | 0.9756 |
| 6 | OC-40-200, longest cavity for 3.4 ns | NY-1010 | CR-02 | OC-40-200 | LN-008 / 020 | 162 | 1.2796 | 3.3113 | 259.779 | 1.3606 | 1.1737 | 1.2006 | 1.0143 | 0.06 | 0.8951 |
| 7 | OC-40-100 | NY-1010 | CR-02 | OC-40-100 | LN-010 / 025 | 144 | 0.844 | 2.9677 | 259.779 | 1.3606 | 1.4636 | 1.4783 | 0.9443 | 0.03 | 0.9455 |
| 8 | OC-25-300, same Q-switch | NY-1010 | CR-02 | OC-25-300 | LN-010 / 025 | 144 | 1.7589 | 2.869 | 296.108 | 1.3216 | 1.0843 | 1.1289 | 1.0385 | 0.09 | 0.8366 |
| 9 | OC-25-300 with CR-01, the most energy in the cage | NY-1010 | CR-01 | OC-25-300 | LN-008 / 020 | 163 | 2.0483 | 2.7543 | 331.029 | 1.3398 | 1.052 | 1.0993 | 1.0709 | 0.09 | 0.9417 |
| 10 | CR-01 (T0 0.24) with OC-40-300, longest cavity in rule 4.1 | NY-1010 | CR-01 | OC-40-300 | LN-008 / 020 | 163 | 1.6725 | 2.856 | 294.699 | 1.374 | 1.052 | 1.0944 | 1.0709 | 0.09 | 1.0461 |
| 11 | CR-03 (T0 0.36) with OC-40-300 | NY-1010 | CR-03 | OC-40-300 | LN-010 / 025 | 142 | 1.3433 | 3.3885 | 231.842 | 1.346 | 1.0877 | 1.1233 | 1.0353 | 0.09 | 0.8137 |
| 12 | CR-05 (T0 0.42) with OC-40-300 | NY-1010 | CR-05 | OC-40-300 | LN-010 / 025 | 121 | 1.1368 | 3.3951 | 207.653 | 1.3293 | 1.1317 | 1.1656 | 0.9957 | 0.09 | 0.7414 |
| 13 | CR-06 (T0 0.50) with OC-25-300 | NY-1010 | CR-06 | OC-25-300 | LN-010 / 025 | 122 | 1.1461 | 4.132 | 217.029 | 1.2502 | 1.1288 | 1.164 | 0.9982 | 0.09 | 0.4856 |
| 14 | OC-60-300 | NY-1010 | CR-02 | OC-60-300 | LN-010 / 025 | 120 | 0.9512 | 2.644 | 228.438 | 1.3972 | 1.1352 | 1.1724 | 0.9928 | 0.09 | 1.2151 |
| 15 | Rod NY-1008 (8 mm) | NY-1008 | CR-02 | OC-40-300 | LN-010 / 025 | 144 | 1.465 | 2.9364 | 279.688 | 1.3578 | 1.0827 | 1.1221 | 1.0401 | 0.09 | 0.9505 |
| 16 | Rod NY-0610 (0.6 at.%) | NY-0610 | CR-02 | OC-40-300 | LN-010 / 025 | 144 | 1.4618 | 2.9677 | 308.555 | 1.3597 | 1.0843 | 1.1233 | 1.0385 | 0.09 | 0.9455 |
| 17 | Relay LN-010 / LN-030, BB-7 ratio 3.0 | NY-1010 | CR-02 | OC-40-300 | LN-010 / 030 | 144 | 1.4606 | 2.9677 | 374.082 | 1.3606 | 1.3012 | 1.3486 | 1.0385 | 0.09 | 0.9455 |
| 18 | Relay LN-015 / LN-040, ratio 2.67 | NY-1010 | CR-02 | OC-40-300 | LN-015 / 040 | 136 | 1.4189 | 2.815 | 295.571 | 1.3606 | 1.1733 | 1.2162 | 1.0239 | 0.09 | 0.9708 |
| 19 | Relay LN-010 / LN-020, ratio 2.0 | NY-1010 | CR-02 | OC-40-300 | LN-010 / 020 | 144 | 1.4606 | 2.9677 | 166.259 | 1.3606 | 0.8675 | 0.899 | 1.0385 | 0.09 | 0.9455 |
| 20 | Cavity all ahead of the sleeve | NY-1010 | CR-02 | OC-40-300 | LN-008 / 020 | 87.7 | 1.1306 | 1.8931 | 259.779 | 1.3606 | 1.2306 | 1.2773 | 0.921 | 0.09 | 1.1838 |
| 21 | Cavity 170 mm, rest as design | NY-1010 | CR-02 | OC-40-300 | LN-008 / 020 | 170 | 1.5875 | 3.464 | 259.779 | 1.3606 | 1.0408 | 1.0779 | 1.0827 | 0.09 | 0.8752 |
| Ruled out without a chain |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item |   |   |   |   |   | Why |   |   |   |   |   |   |   |   |
|   | CR-04 |   |   |   |   |   | Chipped into the clear aperture, in quarantine, 0 on hand. |   |   |   |   |   |   |   |   |
|   | NY-0615 |   |   |   |   |   | 2 on hand, 2 allocated to job 2238: 0 free. |   |   |   |   |   |   |   |   |
|   | NY-1010A |   |   |   |   |   | 3 on hand, 3 allocated to job 2226, and no HR face. |   |   |   |   |   |   |   |   |
|   | NV-0505 / NV-0307 (Nd:YVO4) |   |   |   |   |   | Cross-section about 25e-19 cm² (handbook), nine times YAG, so stored energy is about a ninth: roughly 0.2 mJ. |   |   |   |   |   |   |   |   |
|   | AO-80 (active Q-switch) |   |   |   |   |   | Needs 20 W of RF. CDI-PS-118 sec. 1 allows no electrical connection. |   |   |   |   |   |   |   |   |
|   | VY-30 (V:YAG) |   |   |   |   |   | Coated and specified for 1342 nm. |   |   |   |   |   |   |   |   |
|   | OC-70, OC-80, OC-90, OC-95 |   |   |   |   |   | Output falls with ln(1/R). OC-60-300 already gives too little (option 14). |   |   |   |   |   |   |   |   |
|   | Plane OCs |   |   |   |   |   | Cavity has no fixed axis without the thermal lens, so 4.5 cannot be met at 1 Hz. |   |   |   |   |   |   |   |   |
|   | New coating |   |   |   |   |   | Ten weeks from 14 August is 23 October, three weeks after the ship date. |   |   |   |   |   |   |   |   |
| What 3 mJ in one pulse would take |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Beam area and pump scaled up from this design: diode peak needed, W |   |   |   |   |   | 533.58 |   |   |   |   |   |   |   |   |
|   | Beam diameter at CDI lens then, mm (limit 1.2), scaled with the mode |   |   |   |   |   | 1.4883 |   |   |   |   |   |   |   |   |
|   | Most energy any cage set gives with the diode limit waived (option 9), mJ |   |   |   |   |   | 2.0483 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Current sweep**

| What the current knob does |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| At the chosen pulse width and coolant. Energy at 10 °C, 10 Hz. A laser pulse takes what the Q-switch lets it take, so more current does not make a stronger one. |   |   |   |   |   |   |   |   |   |   |   |
| Current, A | Diode peak, W | % of 300 W rating | Pump at rod, W | First threshold margin, 85 °C | Second threshold margin, 10 °C | Pulses per shot, 10 °C | Pulses per shot, 85 °C | Mode radius, mm | Energy in each pulse, mJ | Total on a power meter, mJ | Within DR-07 4.2 and 4.3 |
| 270 | 262.667 | 0.8756 | 161.649 | 1.1628 | 1.1701 | 1 | 1 | 0.4448 | 1.4595 | 1.4595 | yes |
| 297 | 291.467 | 0.9716 | 179.373 | 1.2903 | 1.0545 | 1 | 1 | 0.4431 | 1.449 | 1.449 | no |
| 200 | 189 | 0.63 | 116.314 | 0.8367 | 1.6262 | 0 | 0 | 0.449 | 0 | 0 | no |
| 210 | 199.333 | 0.6644 | 122.673 | 0.8824 | 1.5419 | 1 | 0 | 0.4484 | 1.4836 | 1.4836 | no |
| 220 | 209.667 | 0.6989 | 129.032 | 0.9282 | 1.4659 | 1 | 0 | 0.4478 | 1.4796 | 1.4796 | no |
| 230 | 220 | 0.7333 | 135.392 | 0.9739 | 1.397 | 1 | 0 | 0.4472 | 1.4756 | 1.4756 | no |
| 240 | 230.667 | 0.7689 | 141.956 | 1.0211 | 1.3324 | 1 | 1 | 0.4466 | 1.4715 | 1.4715 | no |
| 250 | 241.333 | 0.8044 | 148.52 | 1.0683 | 1.2735 | 1 | 1 | 0.446 | 1.4675 | 1.4675 | no |
| 260 | 252 | 0.84 | 155.085 | 1.1156 | 1.2196 | 1 | 1 | 0.4454 | 1.4635 | 1.4635 | no |
| 270 | 262.667 | 0.8756 | 161.649 | 1.1628 | 1.1701 | 1 | 1 | 0.4448 | 1.4595 | 1.4595 | yes |
| 280 | 273.333 | 0.9111 | 168.214 | 1.21 | 1.1244 | 1 | 1 | 0.4442 | 1.4556 | 1.4556 | no |
| 290 | 284 | 0.9467 | 174.778 | 1.2572 | 1.0822 | 1 | 1 | 0.4436 | 1.4517 | 1.4517 | no |
| 300 | 294.667 | 0.9822 | 181.343 | 1.3044 | 1.043 | 1 | 1 | 0.443 | 1.4478 | 1.4478 | no |
| 310 | 305.333 | 1.0178 | 187.907 | 1.3517 | 1.0066 | 1 | 1 | 0.4424 | 1.444 | 1.444 | no |
| 320 | 316 | 1.0533 | 194.471 | 1.3989 | 0.9726 | 2 | 1 | 0.4418 | 1.4402 | 2.8804 | no |
| Change in pulse energy for 10 % more current |   |   |   |   |   |   |   |   | -0.0072 |   |   |
| Pulse energy, 85 °C against 10 °C, at 10 Hz |   |   |   |   |   |   |   |   | 0.1677 |   |   |
| Pulse energy, 10 Hz against 1 Hz, at 10 °C |   |   |   |   |   |   |   |   | -0.0624 |   |   |
| Current where a second pulse starts at 10 °C, A (25 °C coolant column) |   |   |   |   |   |   |   |   | 311.886 |   |   |
| Highest current with 15 % to the second pulse, A |   |   |   |   |   |   |   |   | 274.303 |   |   |
| Lowest current with 15 % over threshold at 85 °C, A |   |   |   |   |   |   |   |   | 267.293 |   |   |
| Current at 90 % of diode rating, A |   |   |   |   |   |   |   |   | 276.875 |   |   |
| Energy each 10 % step adds: none. Past the second threshold the meter doubles because there are two pulses, each no stronger than the one before. |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Preset 235-250-22**

| Walter's preset on this laser: 235 A, 250 µs, 22 °C |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same parts as Inputs, preset typed in the yellow rows. Read the two margin rows: both must be at least 1.15. |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Unit | Basis | 10 °C<br>1 Hz | 10 °C<br>10 Hz | 25 °C<br>1 Hz | 25 °C<br>10 Hz | 45 °C<br>1 Hz | 45 °C<br>10 Hz | 65 °C<br>1 Hz | 65 °C<br>10 Hz | 85 °C<br>1 Hz | 85 °C<br>10 Hz |
| Condition and settings |   |   |   |   |   |   |   |   |   |   |   |   |
| Module temperature | °C | CDI 3.8 | 10 | 10 | 25 | 25 | 45 | 45 | 65 | 65 | 85 | 85 |
| Repetition rate | Hz | CDI 3.5 | 1 | 10 | 1 | 10 | 1 | 10 | 1 | 10 | 1 | 10 |
| Diode current | A |   | 235 | 235 | 235 | 235 | 235 | 235 | 235 | 235 | 235 | 235 |
| Pump pulse width | µs |   | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 |
| Coolant | °C |   | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
| Rod |   |   | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 |
| Q-switch |   |   | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 |
| Output coupler |   |   | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 | OC-40-300 |
| Lens 1 |   |   | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 |
| Lens 2 |   |   | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 | LN-025 |
| Cavity length, S1 to OC | mm |   | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 | 144 |
| Pump image size factor |   | 1.00 = drawing | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Pump power factor |   | 1.00 = test sheet | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Pump at rod, if typed instead of diode | W | blank = use diode |   |   |   |   |   |   |   |   |   |   |
| Pump center, if typed instead of diode | nm | blank = use diode |   |   |   |   |   |   |   |   |   |   |
| Parts data |   |   |   |   |   |   |   |   |   |   |   |   |
| Rod length | mm | Stock | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Rod doping | at.% | Stock | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Upper-level lifetime | µs | Stock | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 |
| Q-switch length | mm | Stock | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Q-switch T0, inside crystal |   | Stock | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 |
| OC reflectance |   | Stock | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |
| OC curvature 1/ROC | 1/m | Stock | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 | 0.3333 |
| Lens 1 EFL | mm | Stock | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Lens 2 EFL | mm | Stock | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Nd:YAG cross-section at T | cm² | Supplier, linear between points | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Diode to rod |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump center wavelength | nm | Lakemont | 804.76 | 804.76 | 804.76 | 804.76 | 804.76 | 804.76 | 804.76 | 804.76 | 804.76 | 804.76 |
| Pump spectrum width, FWHM | nm | Lakemont | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Diode peak power at fiber port | W | Lakemont, linear in current and coolant | 228.683 | 228.683 | 228.683 | 228.683 | 228.683 | 228.683 | 228.683 | 228.683 | 228.683 | 228.683 |
| Tether fiber loss at pump wavelength | dB/km | Data: A/λ⁴ + B | 2.8027 | 2.8027 | 2.8027 | 2.8027 | 2.8027 | 2.8027 | 2.8027 | 2.8027 | 2.8027 | 2.8027 |
| Tether loss, end to end | dB | 500 m and two joints | 1.9814 | 1.9814 | 1.9814 | 1.9814 | 1.9814 | 1.9814 | 1.9814 | 1.9814 | 1.9814 | 1.9814 |
| Tether transmission |   |   | 0.6337 | 0.6337 | 0.6337 | 0.6337 | 0.6337 | 0.6337 | 0.6337 | 0.6337 | 0.6337 | 0.6337 |
| Peak power out of the nose ferrule | W |   | 144.91 | 144.91 | 144.91 | 144.91 | 144.91 | 144.91 | 144.91 | 144.91 | 144.91 | 144.91 |
| Peak power in the rod | W | DR-07 sec. 3 | 140.563 | 140.563 | 140.563 | 140.563 | 140.563 | 140.563 | 140.563 | 140.563 | 140.563 | 140.563 |
| Absorbed fraction, crystal at 10 °C |   | Scan weighted by Gaussian diode line | 0.8373 | 0.8373 | 0.8373 | 0.8373 | 0.8373 | 0.8373 | 0.8373 | 0.8373 | 0.8373 | 0.8373 |
| Absorbed fraction, crystal at 45 °C |   | Scan weighted by Gaussian diode line | 0.8399 | 0.8399 | 0.8399 | 0.8399 | 0.8399 | 0.8399 | 0.8399 | 0.8399 | 0.8399 | 0.8399 |
| Absorbed fraction, crystal at 85 °C |   | Scan weighted by Gaussian diode line | 0.8359 | 0.8359 | 0.8359 | 0.8359 | 0.8359 | 0.8359 | 0.8359 | 0.8359 | 0.8359 | 0.8359 |
| Absorbed fraction at T |   | Linear between scans | 0.8373 | 0.8373 | 0.8384 | 0.8384 | 0.8399 | 0.8399 | 0.8379 | 0.8379 | 0.8359 | 0.8359 |
| Pump image radius at rod | mm | Core x f2/f1 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| Absorbed peak power | W |   | 117.698 | 117.698 | 117.85 | 117.85 | 118.053 | 118.053 | 117.774 | 117.774 | 117.494 | 117.494 |
| Absorbed average power | W | Heat load for the thermal lens | 0.0294 | 0.2942 | 0.0295 | 0.2946 | 0.0295 | 0.2951 | 0.0294 | 0.2944 | 0.0294 | 0.2937 |
| Thresholds |   |   |   |   |   |   |   |   |   |   |   |   |
| 2·ln(1/T0), Q-switch round trip |   |   | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 |
| Threshold gain 2·σ·n·l |   | Degnan | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 | 3.3609 |
| Inversion x length at threshold | 1/cm² |   | 5.83483178780144e+18 | 5.83483178780144e+18 | 6.00154126745291e+18 | 6.00154126745291e+18 | 6.24695745311084e+18 | 6.24695745311084e+18 | 6.48815272157071e+18 | 6.48815272157071e+18 | 6.77593368905974e+18 | 6.77593368905974e+18 |
| Alpha = σ\_gs(Cr)/σ(Nd) |   | Degnan | 24.3056 | 24.3056 | 25 | 25 | 26.0223 | 26.0223 | 27.027 | 27.027 | 28.2258 | 28.2258 |
| Saturated loss |   | Xiao and Bass | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 | 1.6433 |
| Switched loss / alpha |   |   | 0.0707 | 0.0707 | 0.0687 | 0.0687 | 0.066 | 0.066 | 0.0635 | 0.0635 | 0.0609 | 0.0609 |
| Final/initial inversion, start |   | Newton start | 0.135 | 0.135 | 0.1349 | 0.1349 | 0.1347 | 0.1347 | 0.1345 | 0.1345 | 0.1342 | 0.1342 |
| Newton step 1 |   |   | 0.1866 | 0.1866 | 0.1863 | 0.1863 | 0.1858 | 0.1858 | 0.1855 | 0.1855 | 0.185 | 0.185 |
| Newton step 2 |   |   | 0.2042 | 0.2042 | 0.2038 | 0.2038 | 0.2032 | 0.2032 | 0.2027 | 0.2027 | 0.2021 | 0.2021 |
| Newton step 3 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 |
| Newton step 4 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 |
| Newton step 5 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 |
| Newton step 6 |   |   | 0.2056 | 0.2056 | 0.2052 | 0.2052 | 0.2046 | 0.2046 | 0.2041 | 0.2041 | 0.2035 | 0.2035 |

… (64 more rows in the original file)

**Sheet: Tolerances**

| What moves when a part or a setting is off |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Worst of 10 °C at 10 Hz and 85 °C unloaded. DR-07 4.2 margins are there to absorb these; only the Design row has to show 1.15. |   |   |   |   |   |   |   |   |   |   |
| Case | First threshold margin | Second threshold margin | Pulses, 10 °C | Pulses, 85 °C | Lowest energy, mJ | Longest pulse, ns | Image / mode, lowest | Image / mode, highest | Beam at lens, largest, mm | Q-switch fluence / allowed |
| Design | 1.1628 | 1.1701 | 1 | 1 | 1.4595 | 2.9677 | 1.0843 | 1.1242 | 1.0385 | 0.9455 |
| Pump image 3 % small | 1.2358 | 1.1009 | 1 | 1 | 1.4534 | 2.9677 | 1.0518 | 1.0928 | 1.0385 | 0.9455 |
| Pump image 3 % large | 1.096 | 1.2414 | 1 | 1 | 1.4651 | 2.9677 | 1.1169 | 1.1557 | 1.0385 | 0.9455 |
| Coolant 1 °C low | 1.1707 | 1.1573 | 1 | 1 | 1.4584 | 2.9677 | 1.0843 | 1.1246 | 1.0385 | 0.9455 |
| Coolant 1 °C high | 1.1528 | 1.183 | 1 | 1 | 1.4606 | 2.9677 | 1.0843 | 1.1238 | 1.0385 | 0.9455 |
| Current 3 A low | 1.1486 | 1.1845 | 1 | 1 | 1.4607 | 2.9677 | 1.0843 | 1.1238 | 1.0385 | 0.9455 |
| Current 3 A high | 1.1769 | 1.156 | 1 | 1 | 1.4583 | 2.9677 | 1.0843 | 1.1247 | 1.0385 | 0.9455 |
| Pump power 5 % low | 1.1046 | 1.2317 | 1 | 1 | 1.4644 | 2.9677 | 1.0843 | 1.1223 | 1.0385 | 0.9455 |
| Pump power 5 % high | 1.2209 | 1.1144 | 1 | 1 | 1.4547 | 2.9677 | 1.0843 | 1.1261 | 1.0385 | 0.9455 |
| Cavity 0.3 mm short | 1.1628 | 1.1701 | 1 | 1 | 1.458 | 2.962 | 1.0849 | 1.1248 | 1.0379 | 0.9464 |
| Cavity 0.3 mm long | 1.1628 | 1.1701 | 1 | 1 | 1.461 | 2.9734 | 1.0838 | 1.1236 | 1.039 | 0.9446 |
| Pulse width 5 µs short | 1.1413 | 1.1965 | 1 | 1 | 1.4622 | 2.9677 | 1.0843 | 1.1232 | 1.0385 | 0.9455 |
| Pulse width 5 µs long | 1.1838 | 1.1452 | 1 | 1 | 1.4568 | 2.9677 | 1.0843 | 1.1252 | 1.0385 | 0.9455 |
| Peak power CDI should read at the nose ferrule, W |   |   |   |   | 166.649 |   |   |   |   |   |
| Same, energy per pump shot, mJ |   |   |   |   | 29.9968 |   |   |   |   |   |
| No laser at 85 °C below this ferrule power, W |   |   |   |   | 143.319 |   |   |   |   |   |
| Two pulses at 10 °C above this ferrule power, W |   |   |   |   | 194.995 |   |   |   |   |   |
| Beam at lens if M² were 1.3 (largest TEM00 x √1.3), mm |   |   |   |   | 1.1795 |   |   |   |   |   |

**Sheet: BB-7 check**

| Model against the BB-7 log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| If the model gets the bench right, it can be trusted to size the module. Measured values from BB-7\_run\_log.xlsx, lasing rows only. |   |   |   |   |   |   |   |   |   |   |
| Log row | Oven, °C | Pump at rod, W | Energy per shot logged, mJ | First pulse, µs, logged | Pulses, model | Energy per pulse, model, mJ | Energy per shot, model, mJ | Logged / model | First pulse, µs, model | Pulses read from energy step |
| 5 | 22 | 136.9 | 1.96 | 228 | 1 | 1.9568 | 1.9568 | 1.0017 | 225.009 | 1 |
| 6 | 22 | 143.1 | 1.92 | 212 | 1 | 1.9487 | 1.9487 | 0.9853 | 209.035 | 1 |
| 7 | 22 | 152 | 1.955 | 189 | 1 | 1.9374 | 1.9374 | 1.0091 | 189.903 | 1 |
| 8 | 22 | 159.4 | 1.927 | 176 | 1 | 1.9282 | 1.9282 | 0.9994 | 176.592 | 1 |
| 9 | 22 | 168 | 1.903 | 164 | 1 | 1.9176 | 1.9176 | 0.9924 | 163.38 | 1 |
| 10 | 22 | 176 | 1.939 | 156 | 1 | 1.9079 | 1.9079 | 1.0163 | 152.809 | 1 |
| 11 | 22 | 183.6 | 1.92 | 146 | 1 | 1.8989 | 1.8989 | 1.0111 | 143.999 | 1 |
| 12 | 22 | 192.1 | 1.869 | 137 | 1 | 1.8889 | 1.8889 | 0.9895 | 135.309 | 1 |
| 13 | 22 | 199.1 | 3.809 | 130 | 2 | 1.8808 | 3.7617 | 1.0126 | 128.922 | 2 |
| 14 | 22 | 207.6 | 3.673 | 122 | 2 | 1.8712 | 3.7424 | 0.9815 | 121.951 | 2 |
| 15 | 22 | 215.8 | 3.671 | 115 | 2 | 1.862 | 3.7241 | 0.9857 | 115.919 | 2 |
| 16 | 22 | 224.4 | 3.708 | 111 | 2 | 1.8526 | 3.7052 | 1.0008 | 110.214 | 2 |
| 17 | 22 | 232.4 | 3.766 | 106 | 2 | 1.8439 | 3.6879 | 1.0212 | 105.397 | 2 |
| 23 | 50 | 144 | 2.072 | 229 | 1 | 2.0617 | 2.0617 | 1.005 | 224.96 | 1 |
| 24 | 50 | 152 | 2.045 | 208 | 1 | 2.0509 | 2.0509 | 0.9971 | 205.702 | 1 |
| 25 | 50 | 160.1 | 2.037 | 193 | 1 | 2.0402 | 2.0402 | 0.9984 | 189.465 | 1 |
| 26 | 50 | 168.7 | 2.028 | 177 | 1 | 2.029 | 2.029 | 0.9995 | 174.937 | 1 |
| 27 | 50 | 176 | 2.025 | 166 | 1 | 2.0196 | 2.0196 | 1.0027 | 164.315 | 1 |
| 28 | 50 | 184.1 | 2.041 | 157 | 1 | 2.0094 | 2.0094 | 1.0157 | 153.996 | 1 |
| 29 | 50 | 191.6 | 1.99 | 147 | 1 | 2 | 2 | 0.995 | 145.569 | 1 |
| 30 | 50 | 200.4 | 1.939 | 140 | 1 | 1.9893 | 1.9893 | 0.9747 | 136.819 | 1 |
| 31 | 50 | 208.5 | 3.9 | 131 | 2 | 1.9795 | 3.9591 | 0.9851 | 129.668 | 2 |
| 32 | 50 | 216.4 | 3.942 | 126 | 2 | 1.9702 | 3.9403 | 1.0004 | 123.396 | 2 |
| 33 | 50 | 223.7 | 3.878 | 118 | 2 | 1.9617 | 3.9233 | 0.9885 | 118.128 | 2 |
| 34 | 50 | 231.2 | 3.894 | 113 | 2 | 1.953 | 3.9061 | 0.9969 | 113.173 | 2 |
| 40 | 75 | 144.2 | 2.207 | 248 | 1 | 2.1712 | 2.1712 | 1.0165 | 244.227 | 1 |
| 41 | 75 | 151.9 | 2.111 | 227 | 1 | 2.1602 | 2.1602 | 0.9772 | 223.166 | 1 |
| 42 | 75 | 159.2 | 2.156 | 210 | 1 | 2.15 | 2.15 | 1.0028 | 206.502 | 1 |
| 43 | 75 | 168.1 | 2.099 | 193 | 1 | 2.1377 | 2.1377 | 0.9819 | 189.441 | 1 |
| 44 | 75 | 176.2 | 2.153 | 180 | 1 | 2.1268 | 2.1268 | 1.0123 | 176.303 | 1 |
| 45 | 75 | 184.1 | 2.153 | 168 | 1 | 2.1162 | 2.1162 | 1.0174 | 165.202 | 1 |
| 46 | 75 | 191.1 | 2.122 | 159 | 1 | 2.1071 | 2.1071 | 1.0071 | 156.515 | 1 |
| 47 | 75 | 199.9 | 2.099 | 149 | 1 | 2.0957 | 2.0957 | 1.0016 | 146.85 | 1 |
| 48 | 75 | 208 | 2.091 | 140 | 1 | 2.0854 | 2.0854 | 1.0027 | 138.982 | 1 |
| 49 | 75 | 215.8 | 2.075 | 134 | 2 | 2.0757 | 4.1513 | 0.9997 | 132.185 | 1 |
| 50 | 75 | 224.7 | 4.186 | 129 | 2 | 2.0647 | 4.1295 | 1.0137 | 125.216 | 2 |
| 51 | 75 | 231.3 | 4.104 | 124 | 2 | 2.0567 | 4.1135 | 0.9977 | 120.516 | 2 |
| Logged / model, mean |   |   |   |   |   |   |   | 0.9999 |   |   |
| Logged / model, standard deviation |   |   |   |   |   |   |   | 0.012 |   |   |
| Rows where the pulse count disagrees |   |   |   |   |   |   |   | 1 |   |   |
| The one disagreement is row 49, 1 % above the calculated second threshold. |   |   |   |   |   |   |   |   |   |   |
| Pulse width | Oven, °C | Pump, W | Measured, ns | Model, ns | Measured / model |   |   |   |   |   |
|   | 22 | 152 | 4.38 | 4.3281 | 1.012 |   |   |   |   |   |
|   | 50 | 160 | 4.26 | 4.313 | 0.9877 |   |   |   |   |   |
|   | 75 | 168 | 4.36 | 4.3002 | 1.0139 |   |   |   |   |   |
| Scope trace, row 51 (231.3 W, 75 °C, pump on 0 to 250 µs) |   |   |   |   |   |   |   |   |   |   |
| First laser pulse, µs |   |   |   |   |   |   |   | 122.8 |   |   |
| Second laser pulse, µs |   |   |   |   |   |   |   | 229 |   |   |
| Spacing, µs |   |   |   |   |   |   |   | 106.2 |   |   |
| Spacing, model, µs |   |   |   |   |   |   |   | 104.473 |   |   |
| Energy logged for the shot, mJ |   |   |   |   |   |   |   | 4.104 |   |   |
| Energy in each pulse, mJ |   |   |   |   |   |   |   | 2.052 |   |   |
| The 4 mJ shown to CDI on April 9 was two pulses. The log counter stops on the first edge and the meter adds both, so neither showed it. Both fall inside CDI's 900 µs gate. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calls**

| Calls made, with the reason for each |   |   |
|---|---|---|
| Subject | Call | Reason |
| Q-switch T0 | 0.30 for CR-02, not 25.2 % | The reading was taken uncoated against an open beam, so it includes two bare YAG faces; BB-7 energies agree only with 0.30. |
| Tether loss | 2.79 dB/km at 805.6 nm, not 2.30 | The report is at 850 nm; Rayleigh scatter rises as 1/λ⁴ and the 1300 nm reading fixes the rest. |
| Connector loss | 0.58 dB, unchanged with wavelength | 850 and 1300 nm readings agree within 0.01 dB. |
| Launch condition | OTDR-type (mode-filtered) loss taken as it stands | We have nothing better; a full-NA launch may lose more, so CDI should read ferrule power once before the oven test. |
| Damage thresholds | Scaled by √(pulse/10 ns) | The thresholds are for 10 ns and our pulse is near 3 ns, so the unscaled values would flatter us by 1.8 times. |
| Intracavity fluence | Both passes added | The same face sees both directions within one pulse; counting one direction would admit CR-01 and about 10 % more energy. |
| CR-02 rather than CR-01 | CR-02 | CR-01 gives about 0.2 mJ more but is over DR-07 4.4 at every cavity length that meets 4.1, and at this setting needs more than the 270 W diode limit. |
| Cavity length | 144 mm | Each 2 mm more adds 0.01 mJ and costs 0.04 ns; 144 mm is where 4.1 still holds with the image 3 % small. |
| Cavity across the sleeve | OC beyond Z = 142, rail continuous | A cavity that fits ahead of the sleeve gives too little energy (option 20); note 3 forbids a rail joint in the sleeve, not a rail. |
| Rail position | Z = -5 to 195 | It then carries the ferrule receiver and the OC cell on one piece, which is what holds pump and cavity on one axis. |
| First shot | Checked with no thermal lens | At switch-on the rod is at oven temperature; beam and image/mode ratio are at their limits there. |
| Rod temperature | Equal to module temperature | Absorbed pump is under 0.25 W at 10 Hz; no heat path data is in the folder to do better. |
| Thermal lens | App. A fit, scaled by pump area, same at all temperatures | App. A is at one disk radius and bench temperature; BB-7 at 22 to 75 °C agrees within its scatter. |
| Pump spectrum at the rod | Same as at the diode | Loss changes by less than 0.02 dB/km across the 3 nm line. |
| What was protected | One pulse per shot first, then 1.4 mJ, then pulse duration | Two plasmas in one gate spoil the calibration without any sign at surface; low energy is at least visible. |

**Sheet: OptCalc**

| Options, full chain |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as Chain. Pump is set to 15 % over the 85 °C threshold of each option, at the pulse width and coolant on Inputs. Parts are fixed; only option 1 follows Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Unit | Basis | 1: 10 °C<br>10 Hz | 1: 85 °C<br>0 Hz | 2: 10 °C<br>10 Hz | 2: 85 °C<br>0 Hz | 3: 10 °C<br>10 Hz | 3: 85 °C<br>0 Hz | 4: 10 °C<br>10 Hz | 4: 85 °C<br>0 Hz | 5: 10 °C<br>10 Hz | 5: 85 °C<br>0 Hz | 6: 10 °C<br>10 Hz | 6: 85 °C<br>0 Hz | 7: 10 °C<br>10 Hz |
| Condition and settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module temperature | °C | CDI 3.8 | 10 | 85 | 10 | 85 | 10 | 85 | 10 | 85 | 10 | 85 | 10 | 85 | 10 |
| Repetition rate | Hz | CDI 3.5 | 10 | 0 | 10 | 0 | 10 | 0 | 10 | 0 | 10 | 0 | 10 | 0 | 10 |
| Diode current | A |   | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 | 270 |
| Pump pulse width | µs |   | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |
| Coolant | °C |   | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Rod |   |   | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 | NY-1010 |
| Q-switch |   |   | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 | CR-02 |
| Output coupler |   |   | OC-40-300 | OC-40-300 | OC-50-500 | OC-50-500 | OC-50-500 | OC-50-500 | OC-40-500 | OC-40-500 | OC-50-300 | OC-50-300 | OC-40-200 | OC-40-200 | OC-40-100 |
| Lens 1 |   |   | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-010 | LN-008 | LN-008 | LN-008 | LN-008 | LN-010 |
| Lens 2 |   |   | LN-025 | LN-025 | LN-030 | LN-030 | LN-025 | LN-025 | LN-025 | LN-025 | LN-020 | LN-020 | LN-020 | LN-020 | LN-025 |
| Cavity length, S1 to OC | mm |   | 144 | 144 | 210 | 210 | 144 | 144 | 144 | 144 | 161 | 161 | 162 | 162 | 144 |
| Pump image size factor |   | 1.00 = drawing | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Pump power factor |   | 1.00 = test sheet | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Pump at rod, if typed instead of diode | W | blank = use diode | 159.872 | 159.872 | 214.931 | 214.931 | 149.257 | 149.257 | 159.872 | 159.872 | 149.257 | 149.257 | 159.872 | 159.872 | 159.872 |
| Pump center, if typed instead of diode | nm | blank = use diode |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parts data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rod length | mm | Stock | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Rod doping | at.% | Stock | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Upper-level lifetime | µs | Stock | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 |
| Q-switch length | mm | Stock | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Q-switch T0, inside crystal |   | Stock | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 | 0.3005 |
| OC reflectance |   | Stock | 0.4 | 0.4 | 0.5 | 0.5 | 0.5 | 0.5 | 0.4 | 0.4 | 0.5 | 0.5 | 0.4 | 0.4 | 0.4 |
| OC curvature 1/ROC | 1/m | Stock | 0.3333 | 0.3333 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.3333 | 0.3333 | 0.5 | 0.5 | 1 |
| Lens 1 EFL | mm | Stock | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 8 | 8 | 8 | 8 | 10 |
| Lens 2 EFL | mm | Stock | 25 | 25 | 30 | 30 | 25 | 25 | 25 | 25 | 20 | 20 | 20 | 20 | 25 |
| Nd:YAG cross-section at T | cm² | Supplier, linear between points | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Diode to rod |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump center wavelength | nm | Lakemont | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 | 805.6 |
| Pump spectrum width, FWHM | nm | Lakemont | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Diode peak power at fiber port | W | Lakemont, linear in current and coolant | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 | 262.667 |
| Tether fiber loss at pump wavelength | dB/km | Data: A/λ⁴ + B | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 | 2.7921 |
| Tether loss, end to end | dB | 500 m and two joints | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 | 1.976 |
| Tether transmission |   |   | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 | 0.6344 |
| Peak power out of the nose ferrule | W |   | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 | 166.649 |
| Peak power in the rod | W | DR-07 sec. 3 | 159.872 | 159.872 | 214.931 | 214.931 | 149.257 | 149.257 | 159.872 | 159.872 | 149.257 | 149.257 | 159.872 | 159.872 | 159.872 |
| Absorbed fraction, crystal at 10 °C |   | Scan weighted by Gaussian diode line | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 | 0.8281 |
| Absorbed fraction, crystal at 45 °C |   | Scan weighted by Gaussian diode line | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 | 0.8369 |
| Absorbed fraction, crystal at 85 °C |   | Scan weighted by Gaussian diode line | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 | 0.8401 |
| Absorbed fraction at T |   | Linear between scans | 0.8281 | 0.8401 | 0.8281 | 0.8401 | 0.8281 | 0.8401 | 0.8281 | 0.8401 | 0.8281 | 0.8401 | 0.8281 | 0.8401 | 0.8281 |
| Pump image radius at rod | mm | Core x f2/f1 | 0.5 | 0.5 | 0.6 | 0.6 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| Absorbed peak power | W |   | 132.395 | 134.311 | 177.99 | 180.567 | 123.605 | 125.394 | 132.395 | 134.311 | 123.605 | 125.394 | 132.395 | 134.311 | 132.395 |
| Absorbed average power | W | Heat load for the thermal lens | 0.2383 | 0 | 0.3204 | 0 | 0.2225 | 0 | 0.2383 | 0 | 0.2225 | 0 | 0.2383 | 0 | 0.2383 |
| Thresholds |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2·ln(1/T0), Q-switch round trip |   |   | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 | 2.4046 |
| Threshold gain 2·σ·n·l |   | Degnan | 3.3609 | 3.3609 | 3.1377 | 3.1377 | 3.1377 | 3.1377 | 3.3609 | 3.3609 | 3.1377 | 3.1377 | 3.3609 | 3.3609 | 3.3609 |
| Inversion x length at threshold | 1/cm² |   | 5.83483178780144e+18 | 6.77593368905974e+18 | 5.44742978899205e+18 | 6.32604749689399e+18 | 5.44742978899205e+18 | 6.32604749689399e+18 | 5.83483178780144e+18 | 6.77593368905974e+18 | 5.44742978899205e+18 | 6.32604749689399e+18 | 5.83483178780144e+18 | 6.77593368905974e+18 | 5.83483178780144e+18 |
| Alpha = σ\_gs(Cr)/σ(Nd) |   | Degnan | 24.3056 | 28.2258 | 24.3056 | 28.2258 | 24.3056 | 28.2258 | 24.3056 | 28.2258 | 24.3056 | 28.2258 | 24.3056 | 28.2258 | 24.3056 |
| Saturated loss |   | Xiao and Bass | 1.6433 | 1.6433 | 1.4202 | 1.4202 | 1.4202 | 1.4202 | 1.6433 | 1.6433 | 1.4202 | 1.4202 | 1.6433 | 1.6433 | 1.6433 |
| Switched loss / alpha |   |   | 0.0707 | 0.0609 | 0.0707 | 0.0609 | 0.0707 | 0.0609 | 0.0707 | 0.0609 | 0.0707 | 0.0609 | 0.0707 | 0.0609 | 0.0707 |
| Final/initial inversion, start |   | Newton start | 0.135 | 0.1342 | 0.1154 | 0.1146 | 0.1154 | 0.1146 | 0.135 | 0.1342 | 0.1154 | 0.1146 | 0.135 | 0.1342 | 0.135 |
| Newton step 1 |   |   | 0.1866 | 0.185 | 0.1548 | 0.1534 | 0.1548 | 0.1534 | 0.1866 | 0.185 | 0.1548 | 0.1534 | 0.1866 | 0.185 | 0.1866 |
| Newton step 2 |   |   | 0.2042 | 0.2021 | 0.1661 | 0.1643 | 0.1661 | 0.1643 | 0.2042 | 0.2021 | 0.1661 | 0.1643 | 0.2042 | 0.2021 | 0.2042 |
| Newton step 3 |   |   | 0.2056 | 0.2035 | 0.1668 | 0.1649 | 0.1668 | 0.1649 | 0.2056 | 0.2035 | 0.1668 | 0.1649 | 0.2056 | 0.2035 | 0.2056 |
| Newton step 4 |   |   | 0.2056 | 0.2035 | 0.1668 | 0.165 | 0.1668 | 0.165 | 0.2056 | 0.2035 | 0.1668 | 0.165 | 0.2056 | 0.2035 | 0.2056 |
| Newton step 5 |   |   | 0.2056 | 0.2035 | 0.1668 | 0.165 | 0.1668 | 0.165 | 0.2056 | 0.2035 | 0.1668 | 0.165 | 0.2056 | 0.2035 | 0.2056 |
| Newton step 6 |   |   | 0.2056 | 0.2035 | 0.1668 | 0.165 | 0.1668 | 0.165 | 0.2056 | 0.2035 | 0.1668 | 0.165 | 0.2056 | 0.2035 | 0.2056 |

… (64 more rows and more columns in the original file)

… (5 more sheets in the original file: TolCalc, BB7Calc, Stock, Data, Absorption)

## NMR-1131\_RevA\_optical\_layout.dxf

[Open the file](output/NMR-1131_RevA_optical_layout.dxf) · CAD drawing (DXF), 132 KB

```
Drawing with 407 objects on the layers 0, Defpoints, OUTLINE, HATCH, CENTER, DIM, TEXT, KEEPOUT, TITLE, OPTIC, CELL, RAIL, MODE, PUMP, STATION, TABLE, HOLD, BORDER
Text in the drawing:
VIEW A   SECTION ON TOOL AXIS, SCALE 1:1
1
2
3
4
5
6
7
7
8
9
10
11
CDI SLEEVE, CLEAR BORE %%c12.0
1
HOLD 1: RAIL THROUGH SLEEVE NOT CONFIRMED BY CDI
Z 0.00  FERRULE TIP
Z 8.40  LENS 1 IN
Z 10.00  LENS 1 PRINCIPAL PLANE
Z 11.60  LENS 1 OUT
Z 18.85  LENS 2 IN
Z 20.10  LENS 2 PRINCIPAL PLANE
Z 21.35  LENS 2 OUT
Z 44.00  ROD S1
Z 54.00  ROD S2
Z 62.00  Q-SWITCH IN
Z 66.00  Q-SWITCH OUT
Z 128.00  SLEEVE
Z 142.00  SLEEVE
Z 188.00  OC CURVED FACE
Z 194.35  OC FLAT = EXIT FACE
Z 206.00  LIMIT
VIEW B   PUMP AND MODE ENVELOPES. Z SCALE 1:1, RADIAL SCALE STRETCHED 10:1
ROD
Q-SW
OC
CLEAR APERTURE %%c4.5
PUMP, NA 0.22
EDGE
TEM00 1/e² RADIUS, FIRST SHOT: 0.461 AT ROD, 0.472 AT OC
TEM00 1/e² RADIUS, 10 Hz (DASHED): 0.445 AT ROD, 0.453 AT OC
PUMP IMAGE RADIUS 0.500, FOCUS 2 mm INSIDE S1
CLEAR APERTURES OFF THIS SCALE: LENS AND OC CELLS %%c11, SLEEVE %%c12, NOSE RING %%c18
PARTS
ITEM
STOCK NO.
DESCRIPTION
QTY
NOTE
1
LN-010
ASPHERE, EFL 10
1
CURVED SIDE TO LENS 2
2
LN-025
PLANO-CONVEX, EFL 25
1
CURVED SIDE TO LENS 1
3
NY-1010
Nd:YAG %%c5 x 10, 1.0 at.%
1
S1 TOWARD PUMP
4
CR-02
Cr:YAG 5 x 5 x 4.00, T0 0.30
1
NO SPARE. SEE NOTE 8
5
OC-40-300
OC %%c12.7 x 6.35, R 40 %, ROC 3 m
1
CONCAVE SIDE TO ROD
6
CL-FR
FERRULE RECEIVER
1
NMR-1105
7
CL-LN
LENS CELL, 6.00 LONG
2
NMR-1107
8
CL-RD
ROD CELL, CUT TO 10.00
1
NMR-1112
9
CL-QS
CRYSTAL CELL, 6.00 LONG
1
NMR-1113
10
CL-OC
MIRROR CELL, 8.35 LONG
1
NMR-1109
11
CL-BR
INVAR BORE RAIL, 200 LONG
1
NMR-1120. HOLD 1
CELLS
CELL (ALL %%c25 OD)
Z START
Z END
CLEAR APER.
GAP TO NEXT CELL
FERRULE RECEIVER
-5.00
0.00
-
7.00
LENS 1 CELL
7.00
13.00
%%c11
4.10
LENS 2 CELL
17.10
23.10
%%c11
20.90
ROD CELL
44.00
54.00
%%c4.5
7.00
Q-SWITCH CELL
61.00
67.00
%%c4.5
119.00
OC CELL
186.00
194.35
%%c11
-
RAIL, %%c27.8
-5.00
195.00
-
11.00 TO Z 206
OPTICAL FACES
OPTICAL FACE
Z STATION
SET TO
HOW
LENS 1 IN / OUT
8.40 / 11.60
NOTE 4
BY COLLIMATION
LENS 2 IN / OUT
18.85 / 21.35
NOTE 4
BY PUMP IMAGE
ROD S1 (HR 1064)
44.00
±0.10
1.10 AHEAD OF AIR FOCUS Z 45.10
ROD S2 (AR)
54.00
REF
ROD LENGTH
Q-SWITCH IN / OUT
62.00 / 66.00
±0.50
CELL AT Z 61.00
OC CURVED FACE (R)
188.00
±0.30
144.00 FROM ROD S1
OC FLAT (EXIT FACE)
194.35
REF
FLUSH WITH CELL
NOTES
1. DIMENSIONS IN MM AT 20 °C. ORIGIN AT PUMP FERRULE TIP, Z ALONG THE BEAM. BAY PER CDI SB-118-04 REV B.
2. HOLD 1: THE RAIL IS %%c27.8 AND CROSSES Z 128 TO 142, WHERE SB-118-04 SHOWS A %%c12.0 BORE. DO NOT BOND ANY CELL TO THE RAIL UNTIL CDI
    CONFIRMS PASSAGES FOR THE FOUR RAIL RODS. OPTICS MAY BE BONDED INTO THEIR CELLS. NO RAIL JOINT BETWEEN Z 128 AND 142.
3. BOND PER WI-12. NO ADJUSTMENT AFTER BONDING.
4. PUMP IMAGE: ROD CELL OUT, CAMERA AT Z 45.10. SET LENS 1 CELL FOR COLLIMATED LIGHT, THEN LENS 2 CELL FOR A SHARP DISK %%c1.00 ±0.03.
    CELLS MAY MOVE ±0.30 FROM THE TABLE (PRINCIPAL PLANE TOLERANCE OF CL-LN). RECORD FINAL Z. THEN SET ROD S1 1.10 AHEAD OF THE FOCUS FOUND.
5. KEEP 144.00 FROM ROD S1 TO OC CURVED FACE. IF S1 MOVES, MOVE THE OC WITH IT.
6. CAVITY AXIS ON CENTER OF PUMP IMAGE AT ROD S1: WITHIN 0.01 WHEN BONDED. MIRROR DRIFT OF 30 µrad CAN MOVE IT 0.09 OVER 0 TO 100 °C; LIMIT IS 0.10.
7. GAPS: AT LEAST 2.0 BETWEEN FACES, 1.0 BETWEEN CELLS. ALL MET WITH NOTE 4 TRAVEL.
8. INSPECT CR-02 AT 20x, BOTH FACES, BEFORE BONDING. IT RAN ON BB-7 IN MARCH. CR-04 IS IN QUARANTINE AND MUST NOT BE USED.
9. LENS PROFILES ARE SCHEMATIC. PUMP SETTING FOR THIS HEAD: 270 A, 180 µs, COOLANT 25 °C.
NINE MILE RUN LASER WORKS, LLC
CDI DOWNHOLE LASER MODULE, OPTICAL LAYOUT
DWG  NMR-1131
REV  A
SCALE 1:1 (VIEW B RADIAL 10:1)
DATE  2026-08-19
DRAWN BY
CHECKED
A3, SHEET 1 OF 1
```

## NMR-1131\_RevA\_optical\_layout.pdf

[Open the file](output/NMR-1131_RevA_optical_layout.pdf) · PDF, 489 KB

1 drawn or scanned page (489 KB).
