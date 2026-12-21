# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AG-114\_KD\_guide\_revA.docx

[Open the file](output/AG-114_KD_guide_revA.docx) · Word document, 40 KB

KD detectors are InGaAs photodiodes for 900 to 2,600 nm. KD17 parts reach 1,700 nm, KD22 2,200 nm and KD26 2,600 nm. They come in 0.3 to 3 mm sizes, and some KD26 parts have a built-in cooler. This guide shows what they are good at, which part to start with and how to run it. Full data is in DS-KD.

#### Uses at a glance

| **Use**                     | **Light**                 | **Part**  | **Run it at**                       | **Surroundings** | **Smallest signal**      |
|-----------------------------|---------------------------|-----------|-------------------------------------|------------------|--------------------------|
| Powder moisture             | 1,450, 1,800 and 1,940 nm | KD22-10   | 0 V, transimpedance                 | 5 to 50 °C       | 40 nW (100 Hz, 1,000:1)  |
| Plastic sorting             | 1,200, 1,660 and 1,730 nm | KD22-10   | 0 V, transimpedance                 | 5 to 45 °C       | 140 nW (20 kHz, 200:1)   |
| Plastic film thickness      | 2,240 and 2,310 nm        | KD26-10   | 0 V, transimpedance                 | 5 to 50 °C       | 410 nW (200 Hz, 2,000:1) |
| Metal strip temperature     | 2,000 to 2,400 nm         | KD26-10   | 0 V, transimpedance                 | 5 to 50 °C       | 2.1 nW (20 Hz, 28:1)     |
| Road ice and water          | 1,310, 1,450 and 1,550 nm | KD17-30   | 0 V, transimpedance                 | −35 to 60 °C     | 32 nW/cm² (30 Hz, 450:1) |
| Methane leaks               | 1,654 nm laser            | KD22-10   | 0 V, transimpedance                 | −40 to 50 °C     | 69 nW (10 kHz, 200:1)    |
| Carbon monoxide in flues    | 2,330 nm laser            | KD26-10T  | 0 V, transimpedance, chip at −10 °C | −10 to 55 °C     | 1.1 µW (50 kHz, 2,000:1) |
| Ammonia slip in flues       | 1,512 nm laser            | KD17-10   | 0 V, transimpedance                 | −20 to 55 °C     | 140 nW (20 kHz, 2,000:1) |
| HF gas alarms \*            | 1,278 nm laser            | KD17-10   | 0 V, transimpedance                 | −25 to 55 °C     | 15 nW (10 kHz, 500:1)    |
| Fiber power meters          | 1,250 to 1,650 nm         | KD17-30   | 0 V, transimpedance                 | 0 to 50 °C       | 77 pW (10 Hz, 40:1)      |
| Fiber Bragg grating readers | 1,510 to 1,590 nm         | KD17-03   | 0 V, transimpedance                 | −20 to 60 °C     | 22 nW (50 kHz, 500:1)    |
| Laser pulse monitors        | 1,064 nm, pulsed          | KD17-03   | 5 V into 50 Ω                       | 10 to 45 °C      | 160 µW (175 MHz, 200:1)  |
| Thulium laser power \*      | 1,940 nm                  | KD22-10   | 0 V, transimpedance                 | 10 to 45 °C      | 180 nW (20 kHz, 500:1)   |
| FT-NIR spectrometers \*     | 1,000 to 2,500 nm         | KD26-10T2 | 0 V, transimpedance, chip at −20 °C | 15 to 35 °C      | 4.8 µW (5 kHz, 5,000:1)  |
| Skin moisture \*            | 1,300 and 1,450 nm        | KD17-10   | 0 V, transimpedance                 | 15 to 40 °C      | 6.8 nW (200 Hz, 3,000:1) |

\* Conditional. Read the paragraph for this use before you design it in.

#### Materials and surfaces

**Powder moisture.** Water absorbs strongly at 1,940 nm, and the bands beside it correct for powder color and distance. The KD22-10 reaches all three without a cooler. If a filter wheel also chops the light, dark drift drops out.

**Plastic sorting.** PET, PE and PP differ in their overtone bands near 1,660 and 1,730 nm. KD17 stops at 1,700 nm, so use a KD22-10 behind every filter and all channels share one part.

**Plastic film thickness.** Polyethylene and polypropylene absorb at 2,310 nm, with a quiet reference band at 2,240 nm. The KD26-10 sees both uncooled. Clear film makes interference fringes that look like thickness changes. Wide filters and diffuse light average them out.

**Metal strip temperature.** Metal at 150 °C gives little light below 2,000 nm, so this is a job for KD26. In the table, 28:1 means noise of 1 °C at 150 °C. The shunt resistance can fall to 280 Ω at 50 °C, so use a zero-drift amplifier and chop the light or re-zero often. A KD26-10T makes the amplifier easier to design.

**Road ice and water.** Ice, water and dry road reflect these three bands differently. The light arrives spread out, so chip area counts, and the 3 mm KD17-30 collects nine times as much as a 1 mm part. The smallest signal is per square centimeter at the detector. Modulate your light sources so that daylight drops out.

#### Gas sensing

**Methane leaks.** The KD22-10 sees the 1,654 nm methane line at any temperature down to −40 °C. The KD17 cut-off slides to shorter wavelengths in the cold and passes this line at about −33 °C. If a heater keeps your housing above −25 °C, the KD17-10 is the better choice and sees down to 3.3 nW at the same speed and signal-to-noise.

**Carbon monoxide in flues.** A dusty flue leaves little light, and the one-stage cooler of the KD26-10T keeps noise low enough to use it. Give it a heatsink of 9 °C/W or better. The two-stage parts are rated only to 50 °C surroundings.

**Ammonia slip in flues.** NOx catalysts let a little ammonia through, and a tunable laser at 1,512 nm can measure it across the duct. The KD17-10 covers this line with no cooler. Tilt the detector a few degrees so that reflections from its window do not add fringes to the signal.

**HF gas alarms.** The KD17-10 has signal to spare at 1,278 nm, even at 55 °C and when fog dims the beam. Conditional: in a gas alarm or any other life-safety job, talk to us before you design it in.

#### Lasers and fiber

**Fiber power meters.** With a screw-on adapter the light spreads before it reaches the detector. The KD17-30 takes a spot up to 2.4 mm across and stays linear to 12 mW. Above 1,630 nm the response falls as the part cools, by about 7 % at 1,650 nm and 0 °C, so correct for temperature there.

**Fiber Bragg grating readers.** The KD17-03 reads swept-laser strain and temperature sensors at 0 V. Keep the spot under 0.24 mm. Light from a bare single-mode fiber is wider than that by the time it reaches the chip, so fit a lens or use the KD17-10.

**Laser pulse monitors.** The KD17-03 follows the 2 ns edges of a Q-switched 1,064 nm laser, where silicon is slow. Larger KD17 parts have too much capacitance. The smallest signal is peak power. Keep the leads short and the peak light on the chip under 10 mW.

**Thulium laser power.** The KD22-10 is fast enough to watch a welding laser at 1,940 nm. Conditional: keep the light on the chip under 2 mW. If your pick-off gives more, put a neutral filter in front. One that passes a third or less is enough for 6 mW. Check the filter at 1,940 nm, because many are specified only for visible light.

#### Laboratory and clinic

**FT-NIR spectrometers.** The KD26-10T2 covers 10,000 to 4,000 cm⁻¹ in one part. Conditional: response is down to 0.16 A/W at 10,000 cm⁻¹, so you need 4.8 µW at that end. With less light, fit a brighter lamp or start at 9,000 cm⁻¹, where 2.6 µW is enough. All wavelengths land on the detector at once, so add the shot noise of the total light to your noise budget. Use a heatsink of 7 °C/W or better.

**Skin moisture.** Water in the skin absorbs at 1,450 nm and much less at 1,300 nm. The KD17-10 reads both with low noise at 40 °C. Conditional: in any medical device, talk to us before you design it in.

#### Look elsewhere

- Wavelengths past 2,600 nm, such as the carbon dioxide band at 4,260 nm. Use a thermopile or pyroelectric detector.

- Glows below a picowatt, such as singlet oxygen at 1,270 nm. Use a cooled infrared photomultiplier or an InGaAs single-photon avalanche diode.

- Single-pulse range finding on nanowatt echoes. Use an InGaAs avalanche photodiode, which has gain of its own.

- Visible light and the near infrared up to 950 nm, pulse oximeters included. Use silicon. See AG-097 for our KS series.

#### Getting started

Send us your wavelengths, least and most light, bandwidth, spot size and surroundings, and we will suggest a part: oem@kingsessing-inst.com. Cooled parts come with a thermistor. You supply the cooler drive and the heatsink.

## KD\_fit\_screen\_2026.xlsx

[Open the file](output/KD_fit_screen_2026.xlsx) · Excel workbook, 221 KB

**Sheet: Front sheet**

| KD detector uses: fit screen |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 12 of 15 live requests pass: 8 Fit and 4 Conditional, worth \$695,120 a year at list. 3 we turn down. |   |   |   |   |   |   |   |   |
| Fit = our name goes on it. Conditional = our name goes on it with the condition shown. No = we point them elsewhere. Screened to CN-12 rev D on worst-case datasheet values. |   |   |   |   |   |   |   |   |
| Requests from the log |   |   |   |   |   |   |   |   |
|   | Use | Asked by | Ref | Part | Verdict | Reason or condition | Qty per year | Yearly value at list |
| 1 | Plastic flake sorting | Conshohocken Recovery Systems | OE-26-016 | KD22-10 | Fit | Covers all three bands with one part, as they asked. KD17 stops at 1700 nm, short of the 1730 nm band. 900 is read as detectors, not machines. | 900 | 127800 |
| 2 | Road ice and water sensor | Pocono Road Sensors | OE-26-028 | KD17-30 | Fit | Light floods the can, so the 3 mm chip is needed. The 1 mm KD17-10 falls short at 60 °C (margin 0.9). | 1200 | 117600 |
| 3 | Fiber power meter, handheld | Perkiomen Fiber Test | OE-26-011 | KD17-30 | Fit | Only a 3 mm chip takes their 2.0 mm spot. It stays linear to 12 mW, above their 10 mW. | 600 | 74400 |
| 4 | Skin hydration for dialysis patients | Wynnefield Renal Devices | OE-26-031 | KD17-10 | Conditional | Plenty of signal. Conditional only because it is medical: needs Stephen Kim's sign-off. | 2000 | 68000 |
| 5 | FT-NIR, bench top | Lansdale Spectroscopy | OE-26-030 | KD26-10T2 | Conditional | Reaches 4,000 cm-1, but is short of light at the 10,000 cm-1 end. Becomes a Fit with their bigger lamp (margin 2.2) or if the range starts at 9,000 cm-1 (2.6). Ask for their total light first, see Notes. | 150 | 65700 |
| 6 | Methane leak finder, drive-by | Dakota Line Survey | OE-26-018 | KD22-10 | Fit | Unheated roof box. At −40 °C the cheaper KD17 only sees to 1648 nm and misses the 1654 nm methane line. | 400 | 56800 |
| 7 | Pharma powder moisture | Brandywine Dryer Works | OE-26-015 | KD22-10 | Fit | The cheapest part that reaches the 1940 nm water band with enough signal at 50 °C. | 350 | 49700 |
| 8 | Carbon monoxide in a boiler flue | Marcus Hook Stack Services | OE-26-019 | KD26-10T | Fit | Needs the one-stage cooler. Uncooled KD26-10 is marginal at 55 °C (1.4); two-stage parts are only rated to 50 °C. | 120 | 40080 |
| 9 | Thulium laser welding, power monitor | Pottstown Polymer Joining | OE-26-027 | KD22-10 | Conditional | Needs a filter in front that passes no more than a third. Their brightest light, 6 mW, is 3 times what the part handles linearly. | 250 | 35500 |
| 10 | Laser marking, pulse monitor | Holmesburg Marking Systems | OE-26-012 | KD17-03 | Fit | Only the 0.3 mm chip is fast enough: 455 MHz, against 175 MHz for their 2 ns edges. | 1500 | 31500 |
| 11 | Brass strip temperature | Bridesburg Strip &amp; Tube | OE-26-022 | KD26-10 | Fit | Sees better than 1 °C at 150 °C without a cooler. Amplifier offset needs care (see Notes); one-stage cooler would raise margin to 17. | 80 | 17920 |
| 12 | Open-path HF alarm | Eddystone Gas Safety | OE-26-033 | KD17-10 | Conditional | Plenty of signal in fog. Conditional only because it is life safety: needs Stephen Kim's sign-off. | 220 | 10120 |
| 13 | Room CO2 sensor | Cheltenham Air Controls | OE-26-021 | none | No | 4.26 µm is far past our longest cut-off (2.6 µm). They should stay with a thermopile or pyroelectric detector. | 20000 | 0 |
| 14 | Singlet oxygen glow in light therapy | Spruce Street Photomedicine | OE-26-024 | none | No | Far too faint: best usable part reaches 0.14 of what they need. They should keep the cooled photomultiplier. | 25 | 0 |
| 15 | Drone range finder, single pulse | Allegheny Ranging | OE-26-025 | none | No | A plain PIN cannot do it: signal is about 390 times too weak at 100 MHz. They need the gain of an avalanche photodiode. | 3000 | 0 |
|   |   |   |   |   |   | Total, Fit |   | 515800 |
|   |   |   |   |   |   | Total, Conditional |   | 179320 |
| Our own ideas: nobody has asked for these yet. Quantities are guesses at one typical customer, so leave them out of any total. |   |   |   |   |   |   |   |   |
|   | Use | Asked by | Ref | Part | Verdict | Reason or condition | Qty per year | Yearly value at list |
| 1 | Plastic film thickness | Ours | OURS-1 | KD26-10 | Fit | KD26 reaches the 2310 nm plastic band without a cooler. | 150 | 27150 |
| 2 | Ammonia slip after NOx catalysts | Ours | OURS-2 | KD17-10 | Fit | The 1512 nm ammonia line sits well inside KD17, even at −20 °C. | 200 | 9200 |
| 3 | Fiber Bragg grating strain readers | Ours | OURS-3 | KD17-03 | Fit | Our cheapest part. The fiber needs a lens to fill only 0.2 mm of the chip. | 300 | 8700 |
| Worth knowing |   |   |   |   |   |   |   |   |
| • | The 20,000-a-year CO2 sensor is a firm No. It needs 4.26 µm and nothing in the KD line sees past 2.6 µm. |   |   |   |   |   |   |   |
| • | Plastic flake sorting: the price list falls at 1,000 a year, so 1,000 detectors cost \$112,000 and the 900 they want cost \$127,800. Expect them to notice. |   |   |   |   |   |   |   |
| • | The skin hydration and HF alarm requests, \$78,120 a year together, go ahead only after Stephen Kim signs them off. |   |   |   |   |   |   |   |
| • | Three log lines are left out: OE-26-009 (replaced by 011), OE-26-014 (withdrawn) and OE-26-020 (passed to the KS team). |   |   |   |   |   |   |   |

**Sheet: All parts**

| All nine parts against every use |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Number = margin, the signal-to-noise we give over what they want, at the worse temperature end. 2 or more is a Fit. "No" lists every check that fails. Arrow = part named. |   |   |   |   |   |   |   |   |   |   |
| Ref | Use | KD17-03 | KD17-10 | KD17-30 | KD22-10 | KD26-05 | KD26-10 | KD26-10T | KD26-10T2 | KD26-30T2 |
| OE-26-011 | Fiber power meter, handheld | No: spot | No: spot | ► Fit 2.6 | No: spot, signal 0.06 | No: spot, signal 0.01 | No: spot, signal under 0.01 | No: spot, signal 0.04 | No: spot, signal 0.06 | No: signal 0.02 |
| OE-26-012 | Laser marking, pulse monitor | ► Fit 5.8 | No: speed | No: speed | No: speed | No: speed, signal 0.85 | No: speed, signal 0.79 | No: speed, signal 0.87 | No: speed, signal 0.87 | No: speed |
| OE-26-015 | Pharma powder moisture | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | ► Fit 2.5 | No: spot, signal 0.77 | No: signal 0.42 | Fit 2.7 | Fit 3.6 | Conditional 1.3 |
| OE-26-016 | Plastic flake sorting | No: wavelength, spot | No: wavelength | No: wavelength | ► Fit 3.0 | No: spot, signal 0.77 | No: signal 0.42 | Fit 2.3 | Fit 3.1 | Conditional 1.1 |
| OE-26-018 | Methane leak finder, drive-by | No: wavelength, spot | No: wavelength | No: wavelength | ► Fit 2.6 | No: spot, signal 0.83 | No: signal 0.45 | Fit 2.9 | Fit 3.9 | Conditional 1.4 |
| OE-26-019 | Carbon monoxide in a boiler flue | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal 0.11 | No: spot | Conditional 1.4 | ► Fit 7.0 | No: surroundings | No: surroundings |
| OE-26-021 | Room CO2 sensor | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) |
| OE-26-022 | Brass strip temperature | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: spot | ► Fit 2.7 | Fit 17 | Fit 23 | Fit 8.2 |
| OE-26-024 | Singlet oxygen glow in light therapy | No: spot, signal 0.44 | No: signal 0.14 | No: signal 0.04 | No: signal under 0.01 | No: spot, signal under 0.01 | No: signal under 0.01 | No: signal under 0.01 | No: signal under 0.01 | No: signal under 0.01 |
| OE-26-025 | Drone range finder, single pulse | No: signal under 0.01 | No: speed, signal under 0.01 | No: speed, signal under 0.01 | No: speed, signal under 0.01 | No: speed, signal under 0.01 | No: speed, signal under 0.01 | No: surroundings, speed, signal under 0.01 | No: surroundings, speed, signal under 0.01 | No: surroundings, speed, signal under 0.01 |
| OE-26-027 | Thulium laser welding, power monitor | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | ► Conditional 203, filter 3.0× | No: spot | Conditional 87, filter 4.0× | Conditional 166, filter 4.0× | Conditional 169, filter 4.0× | Conditional 164, filter 3.3× |
| OE-26-028 | Road ice and water sensor | No: signal 0.25 | No: signal 0.88 | ► Fit 2.5 | No: signal 0.03 | No: signal under 0.01 | No: signal under 0.01 | No: signal 0.05 | No: surroundings, signal 0.07 | No: surroundings, signal 0.24 |
| OE-26-030 | FT-NIR, bench top | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: spot, signal 0.56 | No: signal 0.30 | Conditional 1.2 | ► Conditional 1.5 | No: signal 0.59 |
| OE-26-031 | Skin hydration for dialysis patients | No: spot | ► Fit 5.6 | Fit 3.3 | No: signal 0.43 | No: spot, signal 0.11 | No: signal 0.06 | No: signal 0.30 | No: signal 0.40 | No: signal 0.14 |
| OE-26-033 | Open-path HF alarm | No: spot | ► Fit 5.4 | Fit 2.5 | No: signal 0.34 | No: spot, signal 0.10 | No: signal 0.05 | No: signal 0.40 | No: surroundings, signal 0.54 | No: surroundings, signal 0.19 |
| OURS-1 | Plastic film thickness | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal 0.88 | No: spot | ► Fit 4.9 | Fit 28 | Fit 36 | Fit 15 |
| OURS-2 | Ammonia slip after NOx catalysts | No: spot | ► Fit 8.3 | Fit 7.9 | Fit 2.9 | No: spot, signal 0.99 | No: signal 0.54 | Fit 3.6 | No: surroundings | No: surroundings |
| OURS-3 | Fiber Bragg grating strain readers | ► Fit 4.6 | Fit 4.0 | Fit 2.1 | No: signal 0.33 | No: signal 0.10 | No: signal 0.05 | No: signal 0.51 | No: surroundings, signal 0.68 | No: surroundings, signal 0.25 |
| W-018 | Methane finder, roof box kept above −25 °C | No: spot | ► Fit 21 | Fit 15 | Fit 2.6 | No: spot, signal 0.83 | No: signal 0.45 | Fit 2.9 | Fit 3.9 | Conditional 1.4 |
| W-030a | FT-NIR, 50 % more light | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: spot, signal 0.83 | No: signal 0.46 | Conditional 1.7 | ► Fit 2.2 | No: signal 0.89 |
| W-030b | FT-NIR, from 9,000 cm-1 down | No: wavelength, spot, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: wavelength, signal (none) | No: spot | No: signal 0.56 | ► Fit 2.1 | Fit 2.6 | Conditional 1.1 |
| OURS rows are our own ideas. W rows are what-ifs on a request and are not counted on the front sheet. "filter 3.0×" = light must be cut that many times to stay linear; the margin shown already allows for it. Medical and life-safety caps are applied on Decisions, not here. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Uses**

| Uses: what each one needs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = as the customer gave it (or our typical figure). Black = converted by formula. Source "Ours" = nobody has asked yet. "What-if" rows are screened but not counted on the front sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Use | Company | Source | Special rule | Wave-length, short end | Wave-length, long end | Unit | Least light | Unit | Most light | Unit | Band-width | Unit | Signal-to-noise wanted | Form |
| OE-26-011 | Fiber power meter, handheld | Perkiomen Fiber Test | Request |   | 1250 | 1650 | nm | -70 | dBm | 10 | dBm | 10 | Hz | 40 | :1 |
| OE-26-012 | Laser marking, pulse monitor | Holmesburg Marking Systems | Request |   | 1064 | 1064 | nm | 0.5 | mW | 4 | mW | 2 | ns edge | 46 | dB |
| OE-26-015 | Pharma powder moisture | Brandywine Dryer Works | Request |   | 1450 | 1940 | nm | 50 | nW | 4 | µW | 100 | Hz | 0.1 | % noise |
| OE-26-016 | Plastic flake sorting | Conshohocken Recovery Systems | Request |   | 1200 | 1730 | nm | 200 | nW | 5 | µW | 20 | kHz | 200 | :1 |
| OE-26-018 | Methane leak finder, drive-by | Dakota Line Survey | Request |   | 1653.7 | 1653.7 | nm | 90 | nW | 50 | µW | 10 | kHz | 200 | :1 |
| OE-26-019 | Carbon monoxide in a boiler flue | Marcus Hook Stack Services | Request |   | 2330 | 2330 | nm | 5 | µW | 400 | µW | 50 | kHz | 0.05 | % noise |
| OE-26-021 | Room CO2 sensor | Cheltenham Air Controls | Request |   | 4260 | 4260 | nm | 2 | µW | 2 | µW | 10 | Hz | 1000 | :1 |
| OE-26-022 | Brass strip temperature | Bridesburg Strip &amp; Tube | Request |   | 2000 | 2400 | nm | 0 | W | 0 | W | 20 | Hz | 28.0465 | :1 |
| OE-26-024 | Singlet oxygen glow in light therapy | Spruce Street Photomedicine | Request | Medical | 1270 | 1270 | nm | 0.05 | pW | 5 | pW | 1 | Hz | 10 | :1 |
| OE-26-025 | Drone range finder, single pulse | Allegheny Ranging | Request |   | 1550 | 1550 | nm | 4 | nW | 1 | mW | 100 | MHz | 8 | :1 |
| OE-26-027 | Thulium laser welding, power monitor | Pottstown Polymer Joining | Request |   | 1940 | 1940 | nm | 0.2 | mW | 6 | mW | 20 | kHz | 500 | :1 |
| OE-26-028 | Road ice and water sensor | Pocono Road Sensors | Request |   | 1310 | 1550 | nm | 40 | nW/cm² | 40 | µW/cm² | 30 | Hz | 450 | :1 |
| OE-26-030 | FT-NIR, bench top | Lansdale Spectroscopy | Request |   | 10000 | 4000 | cm-1 | 3.5 | µW | 200 | µW | 5 | kHz | 5000 | :1 |
| OE-26-031 | Skin hydration for dialysis patients | Wynnefield Renal Devices | Request | Medical | 1300 | 1450 | nm | 30 | nW | 1 | µW | 200 | Hz | 3000 | :1 |
| OE-26-033 | Open-path HF alarm | Eddystone Gas Safety | Request | Life safety | 1278 | 1278 | nm | -43 | dBm | 1 | mW | 10 | kHz | 0.2 | % noise |
| OURS-1 | Plastic film thickness | Ours | Ours |   | 2240 | 2310 | nm | 1 | µW | 50 | µW | 200 | Hz | 2000 | :1 |
| OURS-2 | Ammonia slip after NOx catalysts | Ours | Ours |   | 1512 | 1512 | nm | 2 | µW | 1 | mW | 20 | kHz | 2000 | :1 |
| OURS-3 | Fiber Bragg grating strain readers | Ours | Ours |   | 1510 | 1590 | nm | 100 | nW | 50 | µW | 50 | kHz | 500 | :1 |
| W-018 | Methane finder, roof box kept above −25 °C | Dakota Line Survey | What-if |   | 1653.7 | 1653.7 | nm | 90 | nW | 50 | µW | 10 | kHz | 200 | :1 |
| W-030a | FT-NIR, 50 % more light | Lansdale Spectroscopy | What-if |   | 10000 | 4000 | cm-1 | 5.25 | µW | 300 | µW | 5 | kHz | 5000 | :1 |
| W-030b | FT-NIR, from 9,000 cm-1 down | Lansdale Spectroscopy | What-if |   | 9000 | 4000 | cm-1 | 3.5 | µW | 200 | µW | 5 | kHz | 5000 | :1 |
| CN-12 takes the wavelength with the lowest response. Each KD curve has a single peak, so over any list or range that is always the shortest or the longest wavelength, and those two are all the screen needs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Screen**

| Screen: every use against every part, one line each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CN-12 rev D. Cold and hot are the two ends of the surroundings for uncooled parts; for cooled parts both are the chip set temperature. The worse end counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair |   |   | What the use needs |   |   |   |   |   | Light on the chip |   |   |   | Chip temperature |   | Checks |
| Ref | Use | Part | Shortest, nm | Longest, nm | Bandwidth, Hz | Signal-to-noise wanted | Surr. low, °C | Surr. high, °C | Scale to chip (cm² if flooded, else 1) | Most light on chip, W | Attenuator needed, times | Least light on chip after attenuator, W | Chip cold, °C | Chip hot, °C | Cut-off, chip cold, nm |
| OE-26-011 | Fiber power meter, handheld | KD17-03 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 1 | 0 | 0 | 50 | 1680 |
| OE-26-011 | Fiber power meter, handheld | KD17-10 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 1 | 0 | 0 | 50 | 1680 |
| OE-26-011 | Fiber power meter, handheld | KD17-30 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 1 | 0 | 0 | 50 | 1680 |
| OE-26-011 | Fiber power meter, handheld | KD22-10 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 5 | 0 | 0 | 50 | 2175 |
| OE-26-011 | Fiber power meter, handheld | KD26-05 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 6.6667 | 0 | 0 | 50 | 2575 |
| OE-26-011 | Fiber power meter, handheld | KD26-10 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 6.6667 | 0 | 0 | 50 | 2575 |
| OE-26-011 | Fiber power meter, handheld | KD26-10T | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 6.6667 | 0 | -10 | -10 | 2565 |
| OE-26-011 | Fiber power meter, handheld | KD26-10T2 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 6.6667 | 0 | -20 | -20 | 2555 |
| OE-26-011 | Fiber power meter, handheld | KD26-30T2 | 1250 | 1650 | 10 | 40 | 0 | 50 | 1 | 0.01 | 5.5556 | 0 | -20 | -20 | 2555 |
| OE-26-012 | Laser marking, pulse monitor | KD17-03 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 1 | 0.0005 | 10 | 45 | 1688 |
| OE-26-012 | Laser marking, pulse monitor | KD17-10 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 1 | 0.0005 | 10 | 45 | 1688 |
| OE-26-012 | Laser marking, pulse monitor | KD17-30 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 1 | 0.0005 | 10 | 45 | 1688 |
| OE-26-012 | Laser marking, pulse monitor | KD22-10 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 2 | 0.0003 | 10 | 45 | 2185 |
| OE-26-012 | Laser marking, pulse monitor | KD26-05 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 2.6667 | 0.0002 | 10 | 45 | 2585 |
| OE-26-012 | Laser marking, pulse monitor | KD26-10 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 2.6667 | 0.0002 | 10 | 45 | 2585 |
| OE-26-012 | Laser marking, pulse monitor | KD26-10T | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 2.6667 | 0.0002 | -10 | -10 | 2565 |
| OE-26-012 | Laser marking, pulse monitor | KD26-10T2 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 2.6667 | 0.0002 | -20 | -20 | 2555 |
| OE-26-012 | Laser marking, pulse monitor | KD26-30T2 | 1064 | 1064 | 175000000 | 199.526 | 10 | 45 | 1 | 0.004 | 2.2222 | 0.0002 | -20 | -20 | 2555 |
| OE-26-015 | Pharma powder moisture | KD17-03 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | 5 | 50 | 1684 |
| OE-26-015 | Pharma powder moisture | KD17-10 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | 5 | 50 | 1684 |
| OE-26-015 | Pharma powder moisture | KD17-30 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | 5 | 50 | 1684 |
| OE-26-015 | Pharma powder moisture | KD22-10 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | 5 | 50 | 2180 |
| OE-26-015 | Pharma powder moisture | KD26-05 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | 5 | 50 | 2580 |
| OE-26-015 | Pharma powder moisture | KD26-10 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | 5 | 50 | 2580 |
| OE-26-015 | Pharma powder moisture | KD26-10T | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | -10 | -10 | 2565 |
| OE-26-015 | Pharma powder moisture | KD26-10T2 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-015 | Pharma powder moisture | KD26-30T2 | 1450 | 1940 | 100 | 1000 | 5 | 50 | 1 | 0 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-016 | Plastic flake sorting | KD17-03 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | 5 | 45 | 1684 |
| OE-26-016 | Plastic flake sorting | KD17-10 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | 5 | 45 | 1684 |
| OE-26-016 | Plastic flake sorting | KD17-30 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | 5 | 45 | 1684 |
| OE-26-016 | Plastic flake sorting | KD22-10 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | 5 | 45 | 2180 |
| OE-26-016 | Plastic flake sorting | KD26-05 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | 5 | 45 | 2580 |
| OE-26-016 | Plastic flake sorting | KD26-10 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | 5 | 45 | 2580 |
| OE-26-016 | Plastic flake sorting | KD26-10T | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | -10 | -10 | 2565 |
| OE-26-016 | Plastic flake sorting | KD26-10T2 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-016 | Plastic flake sorting | KD26-30T2 | 1200 | 1730 | 20000 | 200 | 5 | 45 | 1 | 0 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-018 | Methane leak finder, drive-by | KD17-03 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -40 | 50 | 1648 |
| OE-26-018 | Methane leak finder, drive-by | KD17-10 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -40 | 50 | 1648 |
| OE-26-018 | Methane leak finder, drive-by | KD17-30 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -40 | 50 | 1648 |
| OE-26-018 | Methane leak finder, drive-by | KD22-10 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -40 | 50 | 2135 |
| OE-26-018 | Methane leak finder, drive-by | KD26-05 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -40 | 50 | 2535 |
| OE-26-018 | Methane leak finder, drive-by | KD26-10 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -40 | 50 | 2535 |
| OE-26-018 | Methane leak finder, drive-by | KD26-10T | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -10 | -10 | 2565 |
| OE-26-018 | Methane leak finder, drive-by | KD26-10T2 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-018 | Methane leak finder, drive-by | KD26-30T2 | 1653.7 | 1653.7 | 10000 | 200 | -40 | 50 | 1 | 0.0001 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD17-03 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -10 | 55 | 1672 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD17-10 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -10 | 55 | 1672 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD17-30 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -10 | 55 | 1672 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD22-10 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -10 | 55 | 2165 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD26-05 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -10 | 55 | 2565 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD26-10 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -10 | 55 | 2565 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD26-10T | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -10 | -10 | 2565 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD26-10T2 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-019 | Carbon monoxide in a boiler flue | KD26-30T2 | 2330 | 2330 | 50000 | 2000 | -10 | 55 | 1 | 0.0004 | 1 | 0 | -20 | -20 | 2555 |
| OE-26-021 | Room CO2 sensor | KD17-03 | 4260 | 4260 | 10 | 1000 | 0 | 50 | 1 | 0 | 1 | 0 | 0 | 50 | 1680 |
| OE-26-021 | Room CO2 sensor | KD17-10 | 4260 | 4260 | 10 | 1000 | 0 | 50 | 1 | 0 | 1 | 0 | 0 | 50 | 1680 |

… (133 more rows and more columns in the original file)

**Sheet: Decisions**

| Decisions: which part to name for each use |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cheapest Fit at the list price for the yearly quantity; if there is none, the Conditional part with the most margin. The medical and life-safety cap goes on last. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Use | Company | Source | Parts that Fit | Parts Condi-tional | Position of named part | Part | Verdict from the numbers | Special rule | Verdict | Margin | Attenuator, times | List price, USD | Qty per year | Yearly value, USD |
| OE-26-011 | Fiber power meter, handheld | Perkiomen Fiber Test | Request | 1 | 0 | 3 | KD17-30 | Fit |   | Fit | 2.6034 | 1 | 124 | 600 | 74400 |
| OE-26-012 | Laser marking, pulse monitor | Holmesburg Marking Systems | Request | 1 | 0 | 1 | KD17-03 | Fit |   | Fit | 5.7889 | 1 | 21 | 1500 | 31500 |
| OE-26-015 | Pharma powder moisture | Brandywine Dryer Works | Request | 3 | 1 | 4 | KD22-10 | Fit |   | Fit | 2.519 | 1 | 142 | 350 | 49700 |
| OE-26-016 | Plastic flake sorting | Conshohocken Recovery Systems | Request | 3 | 1 | 4 | KD22-10 | Fit |   | Fit | 2.9738 | 1 | 142 | 900 | 127800 |
| OE-26-018 | Methane leak finder, drive-by | Dakota Line Survey | Request | 3 | 1 | 4 | KD22-10 | Fit |   | Fit | 2.6055 | 1 | 142 | 400 | 56800 |
| OE-26-019 | Carbon monoxide in a boiler flue | Marcus Hook Stack Services | Request | 1 | 1 | 7 | KD26-10T | Fit |   | Fit | 7.012 | 1 | 334 | 120 | 40080 |
| OE-26-021 | Room CO2 sensor | Cheltenham Air Controls | Request | 0 | 0 | 0 | none | No |   | No |   |   |   | 20000 | 0 |
| OE-26-022 | Brass strip temperature | Bridesburg Strip &amp; Tube | Request | 4 | 0 | 6 | KD26-10 | Fit |   | Fit | 2.6637 | 1 | 224 | 80 | 17920 |
| OE-26-024 | Singlet oxygen glow in light therapy | Spruce Street Photomedicine | Request | 0 | 0 | 0 | none | No | Medical | No |   |   |   | 25 | 0 |
| OE-26-025 | Drone range finder, single pulse | Allegheny Ranging | Request | 0 | 0 | 0 | none | No |   | No |   |   |   | 3000 | 0 |
| OE-26-027 | Thulium laser welding, power monitor | Pottstown Polymer Joining | Request | 0 | 5 | 4 | KD22-10 | Conditional |   | Conditional | 202.96 | 3 | 142 | 250 | 35500 |
| OE-26-028 | Road ice and water sensor | Pocono Road Sensors | Request | 1 | 0 | 3 | KD17-30 | Fit |   | Fit | 2.5282 | 1 | 98 | 1200 | 117600 |
| OE-26-030 | FT-NIR, bench top | Lansdale Spectroscopy | Request | 0 | 2 | 8 | KD26-10T2 | Conditional |   | Conditional | 1.5257 | 1 | 438 | 150 | 65700 |
| OE-26-031 | Skin hydration for dialysis patients | Wynnefield Renal Devices | Request | 2 | 0 | 2 | KD17-10 | Fit | Medical | Conditional | 5.6121 | 1 | 34 | 2000 | 68000 |
| OE-26-033 | Open-path HF alarm | Eddystone Gas Safety | Request | 2 | 0 | 2 | KD17-10 | Fit | Life safety | Conditional | 5.3711 | 1 | 46 | 220 | 10120 |
| OURS-1 | Plastic film thickness | Ours | Ours | 4 | 0 | 6 | KD26-10 | Fit |   | Fit | 4.9425 | 1 | 181 | 150 | 27150 |
| OURS-2 | Ammonia slip after NOx catalysts | Ours | Ours | 4 | 0 | 2 | KD17-10 | Fit |   | Fit | 8.3322 | 1 | 46 | 200 | 9200 |
| OURS-3 | Fiber Bragg grating strain readers | Ours | Ours | 3 | 0 | 1 | KD17-03 | Fit |   | Fit | 4.6432 | 1 | 29 | 300 | 8700 |
| W-018 | Methane finder, roof box kept above −25 °C | Dakota Line Survey | What-if | 5 | 1 | 2 | KD17-10 | Fit |   | Fit | 20.5314 | 1 | 46 | 400 | 18400 |
| W-030a | FT-NIR, 50 % more light | Lansdale Spectroscopy | What-if | 1 | 1 | 8 | KD26-10T2 | Fit |   | Fit | 2.1978 | 1 | 438 | 150 | 65700 |
| W-030b | FT-NIR, from 9,000 cm-1 down | Lansdale Spectroscopy | What-if | 2 | 1 | 7 | KD26-10T | Fit |   | Fit | 2.0771 | 1 | 334 | 150 | 50100 |

… (more columns in the original file)

**Sheet: Parts**

| KD parts: limit values and list prices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DS-KD rev C (minimum shunt resistance, maximum dark current and capacitance) and PL-26-KD, April 1, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Cut-off at 25 °C, nm | Active diameter, mm | Chip set temperature, °C (blank = follows surroundings) | Response column (1-5) | Peak of response, nm | Shunt resistance min, Ω | Dark current max at bias, A | Bias, V | Capacitance max at bias, pF | Linear up to, W | Surroundings low, °C | Surroundings high, °C | Shunt / dark current factor per °C | Edge shift, nm/°C | List price at this yearly quantity and up, USD |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| KD17-03 | 1700 | 0.3 |   | 1 | 1630 | 300000000 | 0 | 5 | 7 | 0.01 | -40 | 85 | 1.09 | 0.8 | 46 |
| KD17-10 | 1700 | 1 |   | 1 | 1630 | 30000000 | 0 | 5 | 70 | 0.01 | -40 | 85 | 1.09 | 0.8 | 72 |
| KD17-30 | 1700 | 3 |   | 1 | 1630 | 3000000 | 0 | 5 | 640 | 0.012 | -40 | 85 | 1.09 | 0.8 | 188 |
| KD22-10 | 2200 | 1 |   | 2 | 2080 | 40000 | 0 | 1 | 400 | 0.002 | -40 | 85 | 1.07 | 1 | 214 |
| KD26-05 | 2600 | 0.5 |   | 3 | 2440 | 4000 | 0 | 0.5 | 150 | 0.0015 | -40 | 85 | 1.06 | 1 | 236 |
| KD26-10 | 2600 | 1 |   | 3 | 2440 | 1200 | 0.0001 | 0.5 | 500 | 0.0015 | -40 | 85 | 1.06 | 1 | 268 |
| KD26-10T | 2600 | 1 | -10 | 4 | 2410 | 9200 | 0 | 0.5 | 480 | 0.0015 | -40 | 60 | 1.06 | 1 | 462 |
| KD26-10T2 | 2600 | 1 | -20 | 5 | 2400 | 16000 | 0 | 0.5 | 470 | 0.0015 | -40 | 50 | 1.06 | 1 | 598 |
| KD26-30T2 | 2600 | 3 | -20 | 5 | 2400 | 2100 | 0 | 0.5 | 4300 | 0.0018 | -40 | 50 | 1.06 | 1 | 985 |
| Cooled parts have no chip-temperature correction: their limits are already stated at the set temperature, and edge shift and shunt factor are not applied. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Strip temp**

| OE-26-022: light on the detector from the strip |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Planck radiation in the filter band, through the lens. Feeds row OE-26-022 of Uses. Blue cells are from the March 10 e-mail. |   |   |   |   |   |   |   |
| Input | Value | Note | Wavelength, µm | Half step colder | Coldest | Half step hotter | Hottest |
| Emissivity in band | 0.3 |   | Radiance, W/m²/sr/µm, at: | 149.5 | 150 | 150.5 | 450 |
| Filter and lens transmission | 0.65 |   | 2 | 0.1509 | 0.154 | 0.1571 | 178.01 |
| Band, short edge, µm | 2 |   | 2.01 | 0.1602 | 0.1634 | 0.1667 | 182.435 |
| Band, long edge, µm | 2.4 |   | 2.02 | 0.1699 | 0.1733 | 0.1768 | 186.902 |
| Spot on strip, diameter, mm | 8 |   | 2.03 | 0.1801 | 0.1837 | 0.1874 | 191.41 |
| Distance to lens, mm | 600 |   | 2.04 | 0.1908 | 0.1946 | 0.1985 | 195.957 |
| Lens clear aperture, mm | 25 |   | 2.05 | 0.202 | 0.206 | 0.2101 | 200.542 |
| Coldest strip, °C | 150 | the hard end | 2.06 | 0.2137 | 0.2179 | 0.2222 | 205.164 |
| Hottest strip, °C | 450 |   | 2.07 | 0.2259 | 0.2304 | 0.2349 | 209.821 |
| Temperature change to see, °C | 1 | noise no more than this, rms | 2.08 | 0.2387 | 0.2434 | 0.2481 | 214.513 |
| Planck constant, J s | 0 |   | 2.09 | 0.252 | 0.2569 | 0.2619 | 219.239 |
| Speed of light, m/s | 299792458 |   | 2.1 | 0.2659 | 0.2711 | 0.2763 | 223.996 |
|   |   |   | 2.11 | 0.2804 | 0.2858 | 0.2913 | 228.785 |
| Result | Value | Note | 2.12 | 0.2955 | 0.3012 | 0.3069 | 233.603 |
| Spot area, m² | 0.0001 |   | 2.13 | 0.3112 | 0.3172 | 0.3232 | 238.45 |
| Solid angle of lens, projected, sr | 0.0014 | strip square on | 2.14 | 0.3276 | 0.3338 | 0.3402 | 243.323 |
| Collected per unit band radiance, m² sr | 0 |   | 2.15 | 0.3446 | 0.3512 | 0.3578 | 248.223 |
| Light at coldest strip, W | 0 | to Uses, least light | 2.16 | 0.3624 | 0.3692 | 0.3761 | 253.148 |
| Light at hottest strip, W | 0 | to Uses, most light | 2.17 | 0.3808 | 0.3879 | 0.3951 | 258.096 |
| Change in light for that temperature step, W | 0 | taken half a step either side of the coldest strip | 2.18 | 0.3999 | 0.4073 | 0.4149 | 263.066 |
| Signal-to-noise wanted | 28.0465 | to Uses. Light at the cold end over the change we must see | 2.19 | 0.4197 | 0.4275 | 0.4354 | 268.057 |
|   |   |   | 2.2 | 0.4403 | 0.4484 | 0.4567 | 273.068 |
|   |   |   | 2.21 | 0.4616 | 0.4701 | 0.4787 | 278.097 |
|   |   |   | 2.22 | 0.4838 | 0.4926 | 0.5016 | 283.144 |
|   |   |   | 2.23 | 0.5067 | 0.5159 | 0.5253 | 288.207 |
|   |   |   | 2.24 | 0.5304 | 0.54 | 0.5498 | 293.284 |
|   |   |   | 2.25 | 0.555 | 0.565 | 0.5752 | 298.375 |
|   |   |   | 2.26 | 0.5804 | 0.5908 | 0.6014 | 303.478 |
|   |   |   | 2.27 | 0.6067 | 0.6175 | 0.6285 | 308.593 |
|   |   |   | 2.28 | 0.6338 | 0.6451 | 0.6566 | 313.718 |
|   |   |   | 2.29 | 0.6619 | 0.6736 | 0.6855 | 318.851 |
|   |   |   | 2.3 | 0.6909 | 0.703 | 0.7154 | 323.992 |
|   |   |   | 2.31 | 0.7208 | 0.7334 | 0.7463 | 329.139 |
|   |   |   | 2.32 | 0.7516 | 0.7648 | 0.7781 | 334.292 |
|   |   |   | 2.33 | 0.7835 | 0.7971 | 0.8109 | 339.449 |
|   |   |   | 2.34 | 0.8163 | 0.8304 | 0.8448 | 344.608 |
|   |   |   | 2.35 | 0.8501 | 0.8647 | 0.8796 | 349.77 |
|   |   |   | 2.36 | 0.8849 | 0.9001 | 0.9155 | 354.932 |
|   |   |   | 2.37 | 0.9207 | 0.9365 | 0.9525 | 360.093 |
|   |   |   | 2.38 | 0.9577 | 0.974 | 0.9905 | 365.253 |
|   |   |   | 2.39 | 0.9956 | 1.0125 | 1.0297 | 370.411 |
|   |   |   | 2.4 | 1.0347 | 1.0522 | 1.0699 | 375.565 |
|   |   |   | Band radiance, W/m²/sr | 0.1965 | 0.2 | 0.2036 | 109.723 |

**Sheet: Response**

| Minimum responsivity, A/W |   |   |   |   |   |
|---|---|---|---|---|---|
| KD\_response\_min.csv as issued with DS-KD rev C, window included. Screen interpolates between rows. |   |   |   |   |   |
| Wavelength, nm | KD17, 25 °C | KD22, 25 °C | KD26, 25 °C | KD26, −10 °C | KD26, −20 °C |
| 800 | 0.001 | 0.026 | 0.036 | 0.036 | 0.036 |
| 810 | 0.001 | 0.029 | 0.039 | 0.039 | 0.039 |
| 820 | 0.002 | 0.032 | 0.043 | 0.043 | 0.043 |
| 830 | 0.003 | 0.036 | 0.046 | 0.046 | 0.046 |
| 840 | 0.006 | 0.041 | 0.05 | 0.05 | 0.05 |
| 850 | 0.009 | 0.046 | 0.054 | 0.054 | 0.054 |
| 860 | 0.015 | 0.051 | 0.059 | 0.059 | 0.059 |
| 870 | 0.025 | 0.057 | 0.063 | 0.063 | 0.063 |
| 880 | 0.04 | 0.063 | 0.068 | 0.068 | 0.068 |
| 890 | 0.063 | 0.071 | 0.074 | 0.074 | 0.074 |
| 900 | 0.098 | 0.078 | 0.08 | 0.08 | 0.08 |
| 910 | 0.146 | 0.087 | 0.086 | 0.086 | 0.086 |
| 920 | 0.207 | 0.096 | 0.092 | 0.092 | 0.092 |
| 930 | 0.278 | 0.106 | 0.099 | 0.099 | 0.099 |
| 940 | 0.349 | 0.117 | 0.106 | 0.106 | 0.106 |
| 950 | 0.415 | 0.129 | 0.114 | 0.114 | 0.114 |
| 960 | 0.468 | 0.142 | 0.122 | 0.122 | 0.122 |
| 970 | 0.51 | 0.155 | 0.13 | 0.13 | 0.13 |
| 980 | 0.541 | 0.169 | 0.139 | 0.139 | 0.139 |
| 990 | 0.563 | 0.184 | 0.149 | 0.149 | 0.149 |
| 1000 | 0.579 | 0.2 | 0.158 | 0.158 | 0.158 |
| 1010 | 0.592 | 0.216 | 0.168 | 0.168 | 0.168 |
| 1020 | 0.602 | 0.234 | 0.179 | 0.179 | 0.179 |
| 1030 | 0.611 | 0.251 | 0.19 | 0.19 | 0.19 |
| 1040 | 0.618 | 0.269 | 0.201 | 0.201 | 0.201 |
| 1050 | 0.625 | 0.288 | 0.213 | 0.213 | 0.213 |
| 1060 | 0.632 | 0.307 | 0.225 | 0.225 | 0.225 |
| 1070 | 0.638 | 0.326 | 0.237 | 0.237 | 0.237 |
| 1080 | 0.644 | 0.345 | 0.249 | 0.249 | 0.249 |
| 1090 | 0.65 | 0.364 | 0.262 | 0.262 | 0.262 |
| 1100 | 0.656 | 0.383 | 0.275 | 0.275 | 0.275 |
| 1110 | 0.662 | 0.402 | 0.288 | 0.288 | 0.288 |
| 1120 | 0.668 | 0.421 | 0.302 | 0.302 | 0.302 |
| 1130 | 0.674 | 0.439 | 0.315 | 0.315 | 0.315 |
| 1140 | 0.68 | 0.457 | 0.329 | 0.329 | 0.329 |
| 1150 | 0.686 | 0.475 | 0.342 | 0.342 | 0.342 |
| 1160 | 0.692 | 0.491 | 0.356 | 0.356 | 0.356 |
| 1170 | 0.698 | 0.508 | 0.369 | 0.369 | 0.369 |
| 1180 | 0.704 | 0.524 | 0.383 | 0.383 | 0.383 |
| 1190 | 0.71 | 0.539 | 0.397 | 0.397 | 0.397 |
| 1200 | 0.716 | 0.554 | 0.41 | 0.41 | 0.41 |
| 1210 | 0.722 | 0.568 | 0.423 | 0.423 | 0.423 |
| 1220 | 0.728 | 0.581 | 0.437 | 0.437 | 0.437 |
| 1230 | 0.734 | 0.594 | 0.45 | 0.45 | 0.45 |
| 1240 | 0.74 | 0.607 | 0.463 | 0.463 | 0.463 |
| 1250 | 0.746 | 0.619 | 0.475 | 0.475 | 0.475 |
| 1260 | 0.752 | 0.63 | 0.488 | 0.488 | 0.488 |
| 1270 | 0.758 | 0.641 | 0.5 | 0.5 | 0.5 |
| 1280 | 0.764 | 0.651 | 0.512 | 0.512 | 0.512 |
| 1290 | 0.77 | 0.662 | 0.524 | 0.524 | 0.524 |
| 1300 | 0.776 | 0.671 | 0.535 | 0.535 | 0.535 |
| 1310 | 0.782 | 0.681 | 0.546 | 0.546 | 0.546 |
| 1320 | 0.788 | 0.69 | 0.557 | 0.557 | 0.557 |
| 1330 | 0.794 | 0.698 | 0.568 | 0.568 | 0.568 |
| 1340 | 0.8 | 0.707 | 0.579 | 0.579 | 0.579 |
| 1350 | 0.806 | 0.715 | 0.589 | 0.589 | 0.589 |
| 1360 | 0.812 | 0.723 | 0.599 | 0.599 | 0.599 |

… (144 more rows in the original file)

**Sheet: Rules**

| Rules and constants |   |   |   |
|---|---|---|---|
| From CN-12 rev D. Blue cells are inputs. Every sheet reads from here. |   |   |   |
| Item | Name in formulas | Value | Unit / note |
| Boltzmann constant | k\_B | 0 | J/K |
| Electron charge | q\_e | 0 | C |
| 0 °C in kelvin | T\_zero | 273.15 | K |
| Datasheet reference temperature | T\_ref | 25 | °C |
| Spot limit, share of active diameter | SpotShare | 0.8 |   |
| Slow / fast split | SpeedSplit | 100000 | Hz. At or below: 0 V, transimpedance. Above: datasheet bias into 50 Ω |
| Load above the split | LoadR | 50 | Ω |
| Load temperature | LoadT | 25 | °C |
| Margin needed to pass | PassMargin | 1 |   |
| Margin needed for a Fit | FitMargin | 2 | also used for "smallest signal" |
| Bandwidth from a 10-90 % edge | EdgeK | 0.35 | bandwidth = 0.35 / edge time. Our reading; CN-12 does not give one |
| Light unit |   | W or W/cm² per unit | dBm is converted with 10^(dBm/10) / 1000 |
| pW |   | 0 |   |
| nW |   | 0 |   |
| µW |   | 0 |   |
| mW |   | 0.001 |   |
| W |   | 1 |   |
| nW/cm² |   | 0 |   |
| µW/cm² |   | 0 |   |
| Check: CN-12 worked example, KS-36 in a turbidity meter |   | Value | CN-12 says |
| Responsivity, A/W |   | 0.4 |   |
| Least light, W |   | 0 |   |
| Bandwidth, Hz |   | 100 |   |
| Signal-to-noise wanted |   | 1000 |   |
| Surroundings up to, °C |   | 40 |   |
| Shunt resistance at 25 °C, Ω |   | 200000000 |   |
| Factor per °C |   | 1.1 |   |
| Shunt resistance hot, Ω |   | 47,878,409.87 | 47.9 MΩ |
| Johnson noise, A/√Hz |   | 0 | 19.0 fA/√Hz |
| Shot noise, A/√Hz |   | 0 | 16.0 fA/√Hz |
| Both, A/√Hz |   | 0 | 24.9 fA/√Hz |
| Signal-to-noise |   | 3219.23 | 3,220 |
| Margin |   | 3.2192 | 3.2, a Fit |

**Sheet: Notes**

| Notes |   |
|---|---|
| Assumptions, what to raise at design review, and log lines not screened. |   |
| How we read the method |   |
| Response near the edge | DS-KD says the curve beyond the peak slides with chip temperature and the rest stays put. For uncooled parts a wavelength beyond the (slid) peak is looked up that much further along the 25 °C curve. The files for −10 and −20 °C chips are used as they stand. |
| Attenuators | An attenuator dims the least light as well as the most, so margins are worked out with it in place. |
| Amplifier noise | Not added, as CN-12 says. The factor of two is there to cover it. |
| Yearly value | Quantity times the list price in that quantity band. Cooler drives and evaluation work are not included. |
| Our own ideas | Light levels, speeds and quantities are typical figures, not customer data. The quantities are the weakest numbers in this workbook. |
| To settle before quoting |   |
| OE-26-030 FT-NIR | CN-12 counts shot noise from the 3.5 µW only. In an FT instrument light of all wavelengths lands at once and all of it makes noise. If the whole 200 µW open-beam light were there, shot noise alone would hold the margin to about 0.2 (taking 0.8 A/W on average). With a real sample in, the total will … |
| OE-26-022 strip temperature | The KD26-10 passes on noise, but at 50 °C its shunt resistance is down to 280 Ω. One degree of strip is then only 27 nV across it. Amplifier offset drift has to stay below that between shutter closings, so use a zero-drift amplifier or chop the light. If that worries them, the KD26-10T costs \$398 … |
| OE-26-018 methane | A heater that keeps the roof box above −25 °C would let the KD17-10 do this at margin 21. That is \$46 a part in place of \$142, and yearly value drops to \$18,400. The response at 1654 nm would still move with temperature near the edge, so warmer is better. |
| OE-26-016 plastics | Check that 900 is detectors and not machines. At 64 channels a machine, 900 machines would be 57,600 detectors. |
| OE-26-022 quantity | 80 a year is the customer's own estimate ("probably the same again each year"). |
| Log lines not screened |   |
| OE-26-009 | Perkiomen Fiber Test, power meter. Superseded by OE-26-011. |
| OE-26-014 | Manayunk Bike Electronics, car detector. Withdrawn, went with radar. |
| OE-26-020 | Fishtown Wearables, pulse oximeter. Passed to the KS team March 3. |
| Changing things |   |
| What to edit | Blue cells on Uses, Parts, Rules and Strip temp. Everything else follows, including the order of the front sheet. |
| If a verdict or part changes | The reason text was written for today's answer. The front sheet then shows \[NUMBERS CHANGED, REWORD\] beside it; edit column X of Decisions and the matching entry in column U. |
| Sources |   |
| Documents | DS-KD rev C (March 2026), KD\_response\_min.csv, PL-26-KD (April 1, 2026), CN-12 rev D (January 12, 2026), KD use request log January to April 2026, e-mails of March 10 (OE-26-022) and April 9 (OE-26-030). |
