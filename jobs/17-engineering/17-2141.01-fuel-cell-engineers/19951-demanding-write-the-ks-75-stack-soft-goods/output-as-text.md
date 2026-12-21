# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-014\_RevD\_basis\_workbook.xlsx

[Open the file](output/MS-014_RevD_basis_workbook.xlsx) · Excel workbook, 232 KB

**Sheet: Limits**

| MS-014 Rev D: every limit and where it comes from |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| IN-HOUSE ONLY. Holds bidders' data under nondisclosure. Yellow cells with blue text are entered values, everything else is a live formula. 'Calculated' is the raw result, 'Issued' is the rounded number printed in Rev D. |   |   |   |   |   |   |   |   |
| Limits |   |   |   |   |   |   |   |   |
| Rev D clause | Requirement | Calculated | Issued | Unit | Safe side? | Basis | Worked on | Standing |
| 4.1 | GDL average thickness at 0.72 MPa, at least | 191.5 | 191.5 | µm | OK | Must still fill the widest gap at the least pressure that holds contact after the hold | GDL window 1 and 2 | Bench, one lot a grade |
| 4.1 | GDL average thickness at 1.32 MPa, at most | 180.5 | 180.5 | µm | OK | Must not need more than the clamp can give at the narrowest gap | GDL window 1 and 2 | Bench, one lot a grade |
| 4.2 | One-side resistance after hold, at most | 12 | 12 | mΩ·cm² | OK | SR-075 section 7, half of 24 | Inputs | Q1 not yet run from 0.72 MPa |
| 4.5 | Sulfur, chlorine, each, at most | 73.4609 | 50 | ppm | OK | Would cover a tenth of anode platinum if all released | GDL window 6 | Judgment, outside lab |
| 5.1 | Step, item A | 67 | 67 | µm | OK | Frame minus CCM sets the gap. Suppliers can trade one against the other | Inputs, GDL window 1 | Plate data |
| 5.1 | Step, item B | 92 | 92 | µm | OK | 25 µm more, to give back what the second lap took | Inputs, GDL window 1 | Plate data |
| 5.2 | CCM growth when wet, at most | 3.45 | 4 | µm | OK | Swelling takes gap from the GDLs | CCM offers | Supplier data |
| 5.3 | New voltage, at least | 0.66 | 0.66 | V | OK | SR-075. Rev C had 0.650, which is below it | Inputs | Q3 |
| 5.4 | Voltage loss to 10 ppm CO, 48 h, at most | 25 | 25 | mV | OK | What is left after corrosion and resistance. 10 ppm is the contract limit, 48 h covers the 41.1 h outage | CCM life 1 | Supplier, then Q4 |
| 5.5 | Support cycle loss, at most | 30 | 30 | mV | OK | What is left after CO and resistance. Screening only: the link to real starts is not proven | CCM life 1 | Supplier, then Q4 |
| 5.6 | Voltage after 1,310 starts and 48 h CO, at least | 0.605 | 0.605 | V | OK | End-of-life requirement plus 5 mV for contact growth | CCM life 1 | Q4 not yet run |
| 5.6 | Start/stop cycles | 1310 | 1310 | cycles | OK | Stony Creek, 131 a year for ten years | Duty | Log count |
| 5.7 | Short resistance, at least | 1000 | 1000 | Ω·cm² | OK | Damaged cells on 0148 read below 150. 1,000 is the published DOE vehicle target and keeps the leak near 0.5 mA/cm² at 0.5 V | TD-25-07 | Q2 not yet run |
| 6.1 | Bead height, smallest | 0.5893 | 0.59 | mm | OK | 16 % squeeze in the deepest groove | Clamp and seal 1 | Plate data, TR-131 |
| 6.2 | Bead closing force at 0.468 mm, at most | 5 | 4.9 | N/mm | OK | What the clamp has left after GDL, gas and stop | Clamp and seal 4 | Bench, Q7 on first articles |
| 6.3 | Bead section, at most | 0.6832 | 0.68 | mm² | OK | Must fit the smallest groove when hot and swollen | Clamp and seal 5 | Supplier drawing |
| 6.5 | TR10, at or below | -39 | -40 | °C | OK | Rubber at TR10 has recovered only a tenth, so keep about 10 °C clear of −29 °C | Inputs | Judgment, Q8 proves it |
| 6.6 | Compression set 1,000 h at 90 °C, at most | 25 | 25 | % | OK | Leaves 12 of the 16 points of squeeze. The silicone took about 45 % | Clamp and seal 1 | Judgment, Q8 proves it |
| 6.8 | Water extract, at most | 5 | 5 | µS/cm | OK | Same as the coolant loop limit, SR-075 | Inputs | Supplier, outside lab |
| Q8 | Aged bead leak, at most | 0.0469 | 0.05 | std cm³/min per m | OK | Half the stack limit shared over all beads | Clamp and seal 6 | Not yet run |
| Headline checks |   |   |   |   |   |   |   |   |
|   | Force left on the stop with everything at its limit, kN | 2.648 |   |   |   | Need 2.5 |   |   |
|   | Highest average pressure, MPa | 1.32 |   |   |   | SR-075 allows 1.7 |   |   |
|   | Lots passing, first grade taken forward, of ten | 10 |   |   |   |   |   |   |
|   | Lots passing, second grade taken forward, of ten | 10 |   |   |   |   |   |   |
|   | Estimated voltage after ten years at the busiest site, best membrane offer, V | 0.5802 |   |   |   | Estimate only. Need 0.600. Q4 decides |   |   |
|   | Sites short of ten years on that estimate | 4 |   |   |   | Of 34 |   |   |

**Sheet: GDL offers**

| GDL offers against Rev D |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bench values from LAB-26-011. One lot per grade tested. |   |   |   |   |   |   |   |   |   |   |   |
| Rev D requirement | Limit | Brandywine BCP 232-M | Against Rev D | Nordfaser NFT H24-BX | Against Rev D | Lindqvist CW-285 | Against Rev D | Sable River SR-170T | Against Rev D | Kitano KP-210S | Against Rev D |
| Average thickness at 0.72 MPa, µm | 191.5 or more | 194.22 | Meets | 194.736 | Meets | 214.948 | Meets | 148.264 | Fails | 190.612 | Fails |
| Average thickness at 1.32 MPa, µm | 180.5 or less | 177.227 | Meets | 176.04 | Meets | 184.054 | Fails | 137.124 | Meets | 181.416 | Fails |
| One-side resistance after 1,000 h from 0.72 MPa, mΩ·cm² | 12.0 or less | 11.8414 | Meets, Q1 to prove | 11.7601 | Meets, Q1 to prove | 15.866 | Fails | 10.9429 | Meets, Q1 to prove | 10.5638 | Meets, Q1 to prove |
| Last ten lots inside both thickness limits | All shipped lots | 10 | Meets | 10 | Meets | 2 | Fails 8 lots | 0 | Fails | 0 | Fails |
| Sulfur and chlorine, ppm each | 50 or less | Not stated (ash 0.04 %) | No data | below 20 | Meets | Not stated | No data | Not stated | No data | Not stated (ash 0.03 %) | No data |
| PTFE in substrate, % | Report | 5 | Reported | 5 | Reported | 10 | Reported | 5 | Reported | 5 | Reported |
| Short test on the membrane, Q2 | 1,000 Ω·cm² or more | Not tested | Open, Kenilworth | Not tested | Open, Kenilworth | Not tested | Open, Kenilworth | Not tested | Open, Kenilworth | Not tested | Open, Kenilworth |
| Catalog tolerance on thickness, µm | Information | ±20 | Too wide by itself | ±15 | Too wide by itself | ±25 | Too wide by itself | ±12 | Too wide by itself | ±8 | Too wide by itself |
| Supplier resistance, gold platens, mΩ·cm² | Not used | 5.4 | Not comparable | 6 | Not comparable | 6.9 | Not comparable | 4.6 | Not comparable | 3.9 | Not comparable |
| Price each at 10,000, \$ | Information | 2.85 | - | 3.1 | - | 4.4 | - | 2.2 | - | 2.7 | - |
| Lead time, weeks | Information | 9 | - | 12 sea, 6 air | - | 8 | - | 5 | - | 10 | - |
| Decision |   | TAKE FORWARD. All ten lots fit but the thinnest clears by about 0.2 µm, so buy the tighter lot band (6 % more). Resistance clears by about 1 %. |   | TAKE FORWARD. Best fit. Agreed lot windows are free above 20,000 a year. Ask for air freight on the first lot. |   | DROP. Cloth relaxes: 38 % of pressure gone after 1,000 h. Fails contact at end of life. |   | DROP. About 43 µm too thin. It would barely touch the plates. |   | DROP. Too stiff for our plate spread. Its usable range is about the same as the gap range, leaving nothing for lot variation. The 186 µm is at 1.0 MPa, so it is not a thin paper. |   |

**Sheet: CCM offers**

| Framed membrane offers against Rev D |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Supplier figures. Voltage verdicts allow about 8 mV for our lower air pressure. |   |   |   |   |   |   |   |   |   |
| Rev D requirement | Limit | Meridian MX-12L | Against Rev D | Rowan RE-360-S | Against Rev D | Rowan RE-360-R | Against Rev D | Haldane HM-25D | Against Rev D |
| Voltage, new, our conditions, V | 0.660 or more | 0.701 | Meets, Q3 to prove | 0.682 | Meets, Q3 to prove | 0.678 | Meets, Q3 to prove | 0.664 | Margin, likely short |
| CO loss, 10 ppm, 65 °C, 48 h, no air bleed, mV | 25 or less | Not stated, 0.05 Pt anode | No data | Not stated, Pt-only anode | No data | 24 | Meets, new sample | 21 at 70 °C, 24 h | Not to conditions |
| Support loss, 5,000 cycles 1.0 to 1.5 V, mV | 30 or less | Not stated | No data | 19 | Meets | 19 | Meets | 71 | Fails |
| New voltage less CO and support loss, V | 0.605 or more | Cannot be worked out | No data | Cannot be worked out | No data | 0.635 | Meets | 0.572 | Fails |
| After 1,310 starts then 48 h CO, V | 0.605 or more | Not run | Open, Kenilworth Q4 | Not run | Open, Kenilworth Q4 | Not run, estimate on CCM life sheet | Open, Kenilworth Q4 | Not run | Open, Kenilworth Q4 |
| Reinforced membrane, µm | 15 or more | 12 | Fails | 15 | Meets | 15 | Meets | 25 | Meets |
| Hydrogen crossover, mA/cm² | 3 or less | 2.1 | Meets | 1.7 | Meets | 1.7 | Meets | 0.9 | Meets |
| Humidity cycling | 10,000 cycles | Not stated | No data | 20,000 | Meets | 20,000 | Meets | Not stated | No data |
| CCM thickness, µm | See step | 26 | - | 32 | - | 33 | - | 48 | - |
| Step with offered 0.100 frame, µm | 67 ±4 | 74 | Fails | 68 | Meets | 67 | Meets | 52 | Fails |
| Frame item B, 0.125 | Step 92 ±4 | 99 | Fails | 93 | Meets | 92 | Meets | Not offered | Fails |
| CCM growth when wet, µm | 4 or less | 2.52 | Meets | 3.45 | Meets | 3.45 | Meets | 6 | Fails |
| Frame adhesive | No silicone | Acrylic | Meets | Thermoset polyolefin | Meets | Thermoset polyolefin | Meets | Silicone | Fails |
| Old Rev C cycle test, 0.6 to 0.95 V, mV | Dropped | 11 | Not used | 16 | Not used | 16 | Not used | 14 | Not used |
| Price each at 5,000, \$ | Information | 31.5 | - | 46.2 | - | 52.9 | - | 49 | - |
| Lead time, weeks | Information | 8 | - | 11, first article 5 | - | 11, first article 5 | - | 10 | - |
| Decision |   | DROP. Vehicle product. Thin membrane, very low anode platinum, no CO or support data. |   | DROP. Same cathode as -R but a platinum-only anode cannot ride out CO for 41 h without air bleed. Saves \$509 a stack and loses the long outages. |   | TAKE FORWARD, subject to Q4. Only offer that meets the screening limits. My estimate is that it falls short of ten years at the busiest sites. |   | DROP. Ordinary carbon loses 71 mV in the support test. Silicone adhesive. No frame thick enough. CO figure was taken hotter and for half the time. |   |

**Sheet: Seal offers**

| Seal offers against Rev D |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Force from LAB-26-011 at the largest squeeze. Castleton TR10 is quoted as below −60 °C, and its lead time is for the existing 0.70 tool. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev D requirement | Limit | Passaic PX-6021 | Against Rev D | Passaic PX-7014 | Against Rev D | Tri-Rivers TR-55E | Against Rev D | Gulfline GL-601 | Against Rev D | Vantor V-75F | Against Rev D | Castleton CS-50 | Against Rev D |
| Closing force at 0.468 mm, N/mm | 4.9 or less | 4.4 | At limit | 6.5062 | Fails | 3.7437 | Meets | 4.1813 | At limit | 8.0563 | Fails | 2.65 | Meets |
| Cure | No sulfur or sulfur-bearing accelerators | Peroxide, TAIC | Meets | Peroxide, TAIC | Meets | Bis-peroxide | Meets | Sulfur, TMTD, ZDBC | Fails | Bisphenol AF | Meets | Addition | Meets |
| Silicone | None | EPDM | Meets | EPDM | Meets | EPDM | Meets | EPDM | Meets | FKM | Meets | VMQ | Fails |
| TR10, °C | −40 or lower | -46 | Meets | -43 | Meets | -48 | Meets | -47 | Meets | -17 | Fails | -60 | Meets |
| Compression set, 1,000 h at 90 °C, % | 25 or less | 19 | Meets | 16 | Meets | 11 at 22 h, 100 °C only | No data | 17 | Meets | 12 | Meets | 9 at 22 h, 150 °C dry only | No data |
| Volume change in glycol-water, 1,000 h at 90 °C, % | 3 or less | 1.1 | Meets | 0.9 | Meets | 1.4 at 70 h only | No data | 0.8 | Meets | 3.8 in water | Fails | Not stated | No data |
| Water extract, 168 h at 90 °C, µS/cm | 5 or less | 3.2 | Meets | 3.5 | Meets | Not stated | No data | Not stated | No data | Not stated | No data | Not stated | No data |
| Height tolerance, mm | ±0.025 | 0.025 | Meets | 0.025 | Meets | 0.025 | Meets | 0.025 | Meets | 0.025 | Meets | 0.03 | Fails |
| Aged cold leak, Q8 | 0.05 std cm³/min per m | Not run | Open, outside lab | Not run | Open, outside lab | Not run | Open, outside lab | Not run | Open, outside lab | Not run | Open, outside lab | Not run | Open, outside lab |
| Price each at 5,000, \$ | Information | 3.35 | - | 3.35 | - | 3.6 | - | 2.1 | - | 6.9 | - | 2.45 | - |
| Tool, \$ | Information | 14800 | - | 14800 | - | 12200 | - | 9500 | - | 16000 | - | 3900 | - |
| First article, weeks | Information | 10 | - | 10 | - | 8 | - | 6 | - | 11 | - | 3 | - |
| Decision |   | TAKE FORWARD. Meets everything on paper. Top of hardness band uses the whole force allowance, so ask for 63 Shore A maximum. |   | DROP. Good compound, too stiff. About 9.6 kN a cell. Same company as PX-6021, so not a second source anyway. |   | TAKE FORWARD, conditional. Softest EPDM. Needs the 1,000 h set, swell and extract results before approval. Until then we have one seal source. |   | DROP. Cheapest and fastest, but sulfur cure. Sulfur poisons platinum, zinc salts foul the membrane and the coolant. |   | DROP. TR10 of −17 °C cannot hold the −29 °C leak check. Also far too stiff. |   | DROP. Silicone is the white film on the returned cathodes and took 45 % set. Looser height. |   |

**Sheet: Inputs**

| Inputs and design choices |   |   |   |   |
|---|---|---|---|---|
| Change a yellow cell and every sheet follows. Names in column D are used in the formulas. |   |   |   |   |
| Requirements (SR-075 Rev 4) |   |   |   |   |
| Item | Value | Unit | Name | Source or reason |
| Active area | 200 | cm² | Area | SR-075 section 2 |
| Cells per stack | 72 | - | Cells | SR-075 section 2 |
| Clamp force to size on | 37.5 | kN | Clamp | SR-075 section 6 (39.0 -1.5) |
| Force to stay on the hard stop | 2.5 | kN | StopMin | SR-075 section 6, every cell, soft goods new and stiffest |
| Gas separating force | 1.2 | kN | Gas | SR-075 section 6 |
| Clamp force upper limit | 41 | kN | ClampMax | SR-075 section 6 |
| Average active-area pressure, upper limit | 1.7 | MPa | PCap | SR-075 section 6, TR-118 |
| Contact budget, one side | 12 | mΩ·cm² | RSide | SR-075 section 7: 24 per cell, half each side, every cell at end of life |
| Seal length per cell | 1480 | mm | SealL | SR-075 section 2 |
| Smallest bead squeeze that seals | 0.16 | - | SqMin | SR-075 section 8, TR-131 |
| Stack external leak limit | 10 | std cm³/min | Leak | SR-075 section 8, 75 kPa gauge |
| Rated current density | 0.8 | A/cm² | J | SR-075 section 2 |
| Cell voltage, new, pure hydrogen | 0.66 | V | VNew | SR-075 section 2 |
| Cell voltage, end of life, site hydrogen | 0.6 | V | VEnd | SR-075 section 2 |
| Life between rebuilds | 10 | years | Life | SR-075 section 3, any site |
| Hydrogen contract limit for CO | 10 | ppm | COlim | CoA 26-0214 product limit. Highest pack 6.8 ppm; the contract allows 10 through December 2029 |
| Cold soak temperature | -29 | °C | Cold | SR-075 section 4 |
| Plates (DWG-2207 Rev F, concession RC-31) |   |   |   |   |
| Item | Value | Unit | Name | Source or reason |
| Land recess, RC-31 minimum | 138 | µm | RecMin | RC-31, quoted on the CMM report |
| Groove depth, RC-31 minimum | 468 | µm | GrvMin | RC-31, quoted on the CMM report |
| Groove width, nominal | 1.6 | mm | GrvW | DWG-2207 |
| Groove width, tolerance | 0.05 | mm | GrvWt | DWG-2207 |
| Design choices made for Rev D |   |   |   |   |
| Item | Value | Unit | Name | Source or reason |
| Frame A, plate pair sum, low | 302 | µm | SAlo | Facing anode recess + cathode recess. Covers first-lap pairs in PL-2602 |
| Frame A, plate pair sum, high | 312 | µm | SAhi |   |
| Frame B, plate pair sum, low | 277 | µm | SBlo | 25 µm below A, the same as the step between frames, so both give the same gap |
| Frame B, plate pair sum, high | 287 | µm | SBhi |   |
| Reference CCM thickness, active area | 33 | µm | Tccm | Mid-range for a 15 µm reinforced membrane. Other thicknesses are allowed if the step is held |
| Frame A thickness for that CCM | 100 | µm | FA | Stock film build-up |
| Frame B thickness for that CCM | 125 | µm | FB | Stock film build-up |
| Step (frame minus CCM), item A | 67 | µm | StepA | What the gap depends on |
| Step (frame minus CCM), item B | 92 | µm | StepB |   |
| Step tolerance, lot average | 4 | µm | StepTol | Root-sum-square of ±3 frame and ±2 CCM is 3.6 |
| CCM growth, 50 % RH to liquid water 80 °C | 4 | µm | Swell | 15 µm membrane × 23 % = 3.5 |
| Low check pressure, new | 0.72 | MPa | Plo | Least pressure that still holds the contact budget after 1,000 h with two grades |
| High check pressure, new | 1.32 | MPa | Phi | Most the clamp can give the GDL after seal, gas and stop (Clamp and seal sheet) |
| Bead height, nominal | 0.615 | mm | BeadH | Clamp and seal sheet |
| Bead height, tolerance | 0.025 | mm | BeadT | Best molded tolerance offered by the trade |
| Deepest groove the bead is sized for | 0.495 | mm | GrvMax | PL-2602 deepest single reading is 0.4923 |
| Bead closing force limit | 4.9 | N/mm | FbeadMax | Clamp and seal sheet |
| Voltage allowance: CO | 25 | mV | dCO | CCM life sheet |
| Voltage allowance: start/stop corrosion | 30 | mV | dSup | CCM life sheet |
| Voltage allowance: contact resistance growth | 5 | mV | dRes | CCM life sheet |

**Sheet: Plates**

| Plates: what the February inspection says about the gap |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw readings from CMM\_PL-2602 (µm below stop face). Laps counted from the plate traveller. Group A/B is set by measured recess, not by lap count. The chipped plate is left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Group | Plates |   | Anode mean |   | Cathode mean |   | Groove mean |   | Groove min |   | Groove max |   |   |   |
|   | A | 71 |   | 153.989 |   | 153.916 |   | 488.045 |   | 484.625 |   | 491.525 |   |   |   |
|   | B | 46 |   | 141.924 |   | 141.869 |   | 476.453 |   | 472.3 |   | 479.9 |   |   |   |
|   | Between | 2 |   | 147.912 |   | 147.975 |   | 482.325 |   | 482.175 |   | 482.475 |   |   |   |
| Pair sums: anode recess of one plate + cathode recess of the next (µm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Pairing | Lowest |   | Average |   | Highest |   | Band low |   | Band high |   | Pairs in band |   |   |   |
|   | A with A | 303.525 |   | 307.904 |   | 312.25 |   | 302 |   | 312 |   | 0.9996 |   |   |   |
|   | B with B | 280.45 |   | 283.792 |   | 288.1 |   | 277 |   | 287 |   | 0.9896 |   |   |   |
|   | A with B | 291.925 |   | 295.848 |   | 300.25 |   | none |   | none |   | 0 |   |   |   |
| Extremes used elsewhere |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Deepest single groove reading, µm |   |   |   |   |   |   | 492.3 |   |   |   |   |   |   |   |
|   | Shallowest single groove reading, µm |   |   |   |   |   |   | 471.5 |   |   |   |   |   |   |   |
|   | Reading: the lot is two populations about 12 µm apart per face. One frame cannot serve both. Pairs of unlike plates fall between the bands and fit neither frame. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Two plates (BP-3366, BP-5190) have one lap on the traveller but extra stock was taken off scored faces. They measure about 148 µm, so frame choice must follow the measured sum, not the lap count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | They can be used with frame A if the facing plate is deep enough to bring the sum to 302. Column U shows how many neighbors do that. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | No unlapped plates are in this lot. Rev D does not cover them: a 0.165 + 0.165 pair would need a 0.075 frame and their grooves reach 0.515. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Sorted, this lot gives 71 plates for frame A and 46 for frame B. A 72-cell stack needs at least 72, so neither group fills a stack alone. Sorted plates have to be pooled across lots. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seq | Plate | A Q1 | A Q2 | A Q3 | A Q4 | C Q1 | C Q2 | C Q3 | C Q4 | G Q1 | G Q2 | G Q3 | G Q4 | Laps | Use |
| 1 | BP-3639 | 141.6 | 141.5 | 142.9 | 142.3 | 140.9 | 142 | 141.4 | 142.1 | 474 | 472.8 | 473.5 | 474.5 | 2 | Yes |
| 2 | BP-5069 | 140.6 | 141.4 | 140.9 | 139.9 | 142.2 | 141.1 | 140.6 | 141.9 | 474.9 | 477.1 | 473.8 | 475.5 | 2 | Yes |
| 3 | BP-3539 | 152.2 | 152.4 | 152.8 | 152.3 | 155.1 | 153.5 | 153.8 | 153.2 | 486.2 | 486.1 | 486.8 | 487.2 | 1 | Yes |
| 4 | BP-2848 | 141.2 | 141.1 | 141.8 | 140.6 | 142.1 | 141.5 | 141.9 | 142.3 | 475.2 | 475.8 | 475.2 | 476.3 | 2 | Yes |
| 5 | BP-5095 | 141.3 | 140.2 | 141.7 | 139.7 | 141.4 | 141.2 | 140.4 | 141.6 | 475.2 | 473.1 | 473.1 | 473.1 | 2 | Yes |
| 6 | BP-4612 | 152.7 | 152.5 | 152.5 | 152.9 | 153.6 | 152.7 | 152.8 | 153.6 | 486.9 | 487.3 | 484.9 | 487.9 | 1 | Yes |
| 7 | BP-2926 | 153.9 | 154.4 | 155.3 | 153.7 | 154 | 155.4 | 154.5 | 154.4 | 485.8 | 486.9 | 488.3 | 486.5 | 1 | Yes |
| 8 | BP-5039 | 140.5 | 140 | 141 | 139.8 | 140.2 | 140.6 | 139.3 | 140.4 | 476 | 477.7 | 476.9 | 477.8 | 2 | Yes |
| 9 | BP-2633 | 142.4 | 143.2 | 143.6 | 142.7 | 143.1 | 143.1 | 143 | 143.3 | 471.5 | 472 | 472.5 | 473.2 | 2 | Yes |
| 10 | BP-2722 | 142 | 142.2 | 142.1 | 142 | 141.8 | 141.7 | 142.1 | 142.6 | 474.6 | 474.5 | 474.8 | 475.9 | 2 | Yes |
| 11 | BP-2437 | 152.2 | 153 | 152.9 | 152.9 | 154.1 | 154.2 | 153.9 | 153.6 | 489.2 | 489.7 | 490 | 489.2 | 1 | Yes |
| 12 | BP-3286 | 154.5 | 153.9 | 154.2 | 154.8 | 154.8 | 153.9 | 154.1 | 153.7 | 487.8 | 487.7 | 488.6 | 487.9 | 1 | Yes |
| 13 | BP-2282 | 154.1 | 154.3 | 154 | 153.3 | 153.1 | 154.2 | 153.5 | 154.1 | 490.4 | 490.2 | 489.7 | 488.4 | 1 | Yes |
| 14 | BP-2687 | 141.2 | 140.4 | 140.4 | 139.5 | 141.8 | 140.4 | 142.1 | 143 | 478.2 | 478.2 | 477.2 | 478.3 | 2 | Yes |
| 15 | BP-3222 | 144.1 | 144 | 143.8 | 143.4 | 143.3 | 142.7 | 141.9 | 143.2 | 477.3 | 477.5 | 478.8 | 478.8 | 2 | Yes |
| 16 | BP-5360 | 154.3 | 154.8 | 152.7 | 153.9 | 153.5 | 154.3 | 154 | 154.2 | 487 | 487.9 | 488.2 | 488.5 | 1 | Yes |
| 17 | BP-3064 | 151.8 | 151.7 | 151.6 | 152.7 | 153 | 153.1 | 153.2 | 153 | 489.4 | 489.1 | 487.9 | 488.4 | 1 | Yes |
| 18 | BP-5418 | 141.2 | 142.8 | 142.9 | 142.9 | 140.8 | 142 | 141.2 | 141.9 | 475 | 474.6 | 475.3 | 474.1 | 2 | Yes |
| 19 | BP-3655 | 153.1 | 153.4 | 153.7 | 153.7 | 152.9 | 152.5 | 152.2 | 152.8 | 488.3 | 487.5 | 487 | 486 | 1 | Yes |
| 20 | BP-2498 | 142.3 | 142.7 | 141.9 | 141.4 | 142.1 | 142 | 141.7 | 143 | 474.9 | 473.8 | 475.1 | 475.5 | 2 | Yes |
| 21 | BP-4451 | 152.7 | 152.9 | 153.8 | 153.4 | 153.9 | 152.7 | 153.2 | 153.8 | 488 | 486.2 | 487.7 | 487.2 | 1 | Yes |
| 22 | BP-3738 | 153 | 154.6 | 153.9 | 154.6 | 153.1 | 154.7 | 155 | 154.5 | 486.9 | 488.3 | 488.3 | 488.2 | 1 | Yes |
| 23 | BP-3773 | 153.8 | 153.3 | 153.3 | 154.5 | 155.1 | 153.8 | 154.7 | 154.5 | 485.9 | 486.6 | 486.5 | 486.5 | 1 | Yes |
| 24 | BP-5357 | 140.8 | 141.4 | 140.6 | 140.7 | 142.3 | 141.9 | 142.4 | 142 | 476.3 | 477.5 | 478.5 | 476.9 | 2 | Yes |
| 25 | BP-4808 | 141.3 | 141.6 | 142.5 | 142.6 | 142.2 | 140.5 | 142.1 | 140.9 | 477.6 | 477.2 | 478.4 | 477.7 | 2 | Yes |
| 26 | BP-4113 | 152.7 | 152.9 | 152.6 | 152.7 | 154.9 | 155.6 | 155.8 | 155.9 | 487.9 | 488.2 | 489 | 489 | 1 | Yes |
| 27 | BP-5212 | 154.3 | 154.6 | 154.9 | 155.2 | 154.3 | 154.2 | 155.2 | 154.8 | 489.8 | 487.1 | 488.5 | 490.7 | 1 | Yes |
| 28 | BP-2368 | 141.8 | 141.9 | 142 | 141.2 | 141 | 141.2 | 141.2 | 141.2 | 478 | 475.9 | 479.6 | 478.7 | 2 | Yes |
| 29 | BP-3797 | 153.2 | 152.9 | 153.6 | 154 | 153 | 153.6 | 153.5 | 153 | 488.1 | 487.9 | 489.9 | 489.2 | 1 | Yes |
| 30 | BP-3985 | 155 | 155.2 | 154.5 | 155.2 | 154 | 154.5 | 154.8 | 154.9 | 489 | 488.2 | 488.6 | 488.6 | 1 | Yes |
| 31 | BP-2672 | 142.1 | 142.8 | 142.1 | 140.8 | 142.3 | 142.5 | 141.9 | 141.9 | 477.3 | 478.6 | 478.2 | 478.3 | 2 | Yes |
| 32 | BP-2915 | 141.5 | 142.8 | 141.9 | 141.6 | 140.6 | 140.4 | 139.6 | 140.5 | 480.5 | 479.3 | 479.1 | 478.7 | 2 | Yes |
| 33 | BP-5190 | 147.9 | 147.4 | 148.2 | 149.3 | 148.2 | 147.8 | 147.5 | 147.8 | 482.7 | 482.2 | 484.1 | 480.9 | 1 | Yes |
| 34 | BP-2825 | 141.5 | 141.6 | 141.5 | 140.7 | 142 | 141.9 | 141.9 | 140.8 | 475.9 | 475.8 | 474.2 | 475 | 2 | Yes |
| 35 | BP-4224 | 154.8 | 154.6 | 155.3 | 154 | 153.9 | 153.2 | 152.1 | 151.7 | 490.4 | 491.4 | 489.4 | 488.8 | 1 | Yes |
| 36 | BP-5448 | 153.9 | 155.1 | 154.5 | 154.8 | 151.9 | 153 | 152.5 | 152.3 | 485 | 485.9 | 485.7 | 483.9 | 1 | Yes |
| 37 | BP-3096 | 154.3 | 154.1 | 154.5 | 154.7 | 155.5 | 155.1 | 154.9 | 155.7 | 488.8 | 488.6 | 488.5 | 488 | 1 | Yes |
| 38 | BP-4495 | 143 | 142.5 | 143 | 142.4 | 140.3 | 140.5 | 140 | 139.7 | 477.5 | 478.9 | 478 | 479 | 2 | Yes |
| 39 | BP-4473 | 156.6 | 155.7 | 156.1 | 155.4 | 154.6 | 153.9 | 154.5 | 154.9 | 489.3 | 489.3 | 488 | 489 | 1 | Yes |

… (81 more rows and more columns in the original file)

**Sheet: GDL window**

| GDL: from plate gap to thickness limits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Once the stop closes, the gap is fixed by plates and frame. The GDL must push hard enough at the widest gap after ten years, and not too hard at the narrowest gap when new. |   |   |   |   |   |   |
| 1. Gap left for each GDL, µm |   |   |   |   |   |   |
|   | Item A | Item B |   |   |   | How |
| Widest gap per GDL (dry, deepest plates, step high) | 191.5 | 191.5 |   |   |   | (plate sum + step) / 2 |
| Narrowest gap per GDL (wet, shallowest plates, step low) | 180.5 | 180.5 |   |   |   | Swollen CCM takes gap from the GDLs |
| Middle of the gap | 186 | 186 |   |   |   | A and B match, so one GDL serves both |
| 2. What each grade does at that gap (tested lot) |   |   |   |   |   |   |
| Grade | BCP 232-M | NFT H24-BX | CW-285 | SR-170T | KP-210S | How |
| Fraction of pressure left after the hold | 0.8 | 0.78 | 0.62 | 0.82 | 0.88 | GDL hold sheet |
| Pressure where one side reads 12 mΩ·cm², MPa | 0.5644 | 0.543 | 0.7203 | 0.5129 | 0.5328 | Bench curve, straight line between points |
| New pressure needed so it still does after the hold, MPa | 0.7055 | 0.6962 | 1.1617 | 0.6255 | 0.6055 | Contact pressure / fraction left |
| Thickness at that pressure = widest gap the grade can fill, µm | 194.675 | 195.653 | 191.511 | 150.293 | 192.49 |   |
| Thickness at the high check pressure = narrowest gap it can take, µm | 177.227 | 176.04 | 184.054 | 137.124 | 181.416 | Clamp limit, not the 1.7 MPa membrane limit, governs |
| Usable range of the grade, µm | 17.4483 | 19.6132 | 7.4577 | 13.1688 | 11.0739 |   |
| Range the hardware needs, µm | 11 | 11 | 11 | 11 | 11 |   |
| Left over for lot-to-lot variation, µm | 6.4483 | 8.6132 | -3.5423 | 2.1688 | 0.0739 |   |
| Thickness at low check pressure 0.72 MPa, µm | 194.22 | 194.736 | 214.948 | 148.264 | 190.612 | Rev D limit: not below 191.5 |
| One-side resistance after the hold from 0.72 MPa, mΩ·cm² | 11.8414 | 11.7601 | 15.866 | 10.9429 | 10.5638 | Rev D limit: not above 12.0. Uses the 1.00 MPa fraction |
| Average pressure at middle gap, new, MPa | 0.992 | 0.9811 | 1.2772 | no contact | 1.0066 |   |
| SECOND loading: pressure at middle gap, MPa | 0.4148 | 0.41 | 0.9916 | no contact | 0.4464 | Why a used GDL cannot go back in |
| SECOND loading: one-side resistance there, mΩ·cm² (before any ageing) | 14.5796 | 14.356 | 10.243 | no data | 13.8033 | First-loading resistance curve used, so approximate |
| 3. Last ten lots, supplier gauge figures carried to the two check pressures |   |   |   |   |   |   |
| Supplier lot average, µm, at the supplier's own gauge pressure | BCP 232-M | NFT H24-BX | CW-285 | SR-170T | KP-210S | How |
| Gauge pressure the supplier used, kPa | 5 | 50 | 25 | 25 | 1000 | Why catalog thicknesses cannot be compared side by side |
| Supplier average of the lot we tested, µm | 226.6 | 228.8 | 274.5 | 169.1 | 186.2 |   |
| Lot 1 in the offer | 230.3 | 231.8 | 281.6 | 170.5 | 185.3 |   |
| Lot 2 in the offer | 228.1 | 226.1 | 279.5 | 170.7 | 186.6 |   |
| Lot 3 in the offer | 225.2 | 232.3 | 274.2 | 166.8 | 186.6 |   |
| Lot 4 in the offer | 226 | 225.5 | 282.3 | 167.9 | 189.4 |   |
| Lot 5 in the offer | 225.9 | 229.4 | 280.4 | 168.2 | 186.5 |   |
| Lot 6 in the offer | 223.7 | 226.2 | 270.3 | 170.9 | 184.5 |   |
| Lot 7 in the offer | 230.5 | 225.7 | 268.2 | 169.4 | 186.1 |   |
| Lot 8 in the offer | 226.6 | 228.8 | 274.5 | 169.1 | 186.2 |   |
| Lot 9 in the offer | 226.4 | 227.2 | 268.3 | 170 | 185.8 |   |
| Lot 10 in the offer | 230.4 | 232.3 | 277.3 | 168.9 | 184.7 |   |
| Lots out of ten that would pass both thickness limits | 10 | 10 | 2 | 0 | 0 | Scales each lot in proportion to the tested lot |
| Lowest lot average that passes, at supplier gauge, µm | 223.427 | 224.998 | 244.556 | 218.412 | 187.067 | Tell the two suppliers privately |
| Highest lot average that passes, at supplier gauge, µm | 230.785 | 234.597 | 269.2 | 222.591 | 185.26 | If low is above high, no lot can pass |
| 4. Does the gap model match the pressure film in TD-25-07? |   |   |   |   |   |   |
| Rev C build: 0.075 frame, GDL as first grade | First lap | Second lap |   |   |   | How |
| Average plate pair sum, µm | 307.904 | 283.792 |   |   |   |   |
| Gap per GDL, µm | 174.952 | 162.896 |   |   |   | The 0.075 frame leaves too little room |
| Predicted pressure, MPa | 1.4109 | 1.9189 |   |   |   | Agrees, so the model is good enough to set limits |
| Pressure film, MPa | 1.4 to 1.6 | 1.9 to 2.1 |   |   |   | TD-25-07, stacks 0171 and 0148 |
| Silicone bead 0.70 mm: squeeze | 0.3028 | 0.3194 |   |   |   |   |
| Silicone bead force, N/mm | 3.1531 | 3.4677 |   |   |   | LAB-26-011, stock compound, average |
| Closing force needed, kN, no gas | 32.8837 | 43.5111 |   |   |   | Second lap needs more than the 41 kN end-plate limit. This is why those stacks would not close |
| Left on the stop at 39 kN, kN | 6.1163 | -4.5111 |   |   |   | Below zero means it does not close |
| 5. Worst case against likely case |   |   |   |   |   |   |
| Piece-to-piece spread inside a lot, µm (one standard deviation) | 1.7 |   |   |   |   | Largest lot figure from the two grades taken forward, rounded |
| Likely half-range per GDL including piece spread, µm | 4.8223 |   |   |   |   | Root-sum-square: plate sum, step, pair of GDLs at three sigma |
| Worst-case half-range used for the limits, µm | 5.5 |   |   |   |   | Larger than or equal to the likely case, so piece spread is covered |
| 6. Sulfur and chlorine in the GDL |   |   |   |   |   |   |
| GDL areal weight, mg/cm² | 11.5 |   |   |   |   | 115 g/m² |
| Anode Pt, mg/cm² | 0.2 |   |   |   |   | Lowest likely loading for a CO-tolerant anode |
| Pt surface, m²/g | 60 |   |   |   |   | Typical for supported catalyst. My assumption |
| Surface Pt, nmol per cm² of cell | 264 |   |   |   |   | 2.2 nmol Pt atoms per cm² of Pt |
| Share of anode sites allowed to be lost | 0.1 |   |   |   |   | My judgment |
| Sulfur that would do it, ppm by weight | 73.4609 |   |   |   |   | All of it reaching the anode. Issued value 50 |

**Sheet: GDL bench**

| GDL bench data, LAB-26-011 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coupon readings as recorded, five per grade, one lot per grade, first loading. Averages feed the GDL window sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thickness, µm, against pressure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grade | Coupon | 0.005 | 0.025 | 0.05 | 0.1 | 0.25 | 0.5 | 0.6 | 0.75 | 1 | 1.25 | 1.5 | 1.75 | 2 |
| BCP 232-M | 1 | 228.1 | 225.3 | 223.1 | 219.9 | 212 | 201.7 | 198.3 | 193.6 | 186.1 | 179.4 | 173.2 | 167 | 161.3 |
| BCP 232-M | 2 | 226.4 | 224.2 | 221.9 | 218.4 | 211.1 | 200.7 | 197.1 | 192.5 | 185.2 | 178.3 | 172.1 | 166.1 | 160.3 |
| BCP 232-M | 3 | 227.9 | 225.3 | 223 | 219.6 | 211.9 | 202 | 198.5 | 193.8 | 186.1 | 179.1 | 173 | 166.9 | 161.6 |
| BCP 232-M | 4 | 227.6 | 225.1 | 222.9 | 219.2 | 211.4 | 201.5 | 198.1 | 193.4 | 185.5 | 179.4 | 172.6 | 166.4 | 161.1 |
| BCP 232-M | 5 | 227.3 | 224.9 | 223.2 | 219.4 | 211.7 | 201.7 | 197.9 | 193.1 | 185.9 | 178.7 | 172.7 | 166.8 | 161.2 |
| NFT H24-BX | 1 | 234.4 | 231 | 228.1 | 224 | 214.5 | 202.7 | 199.1 | 193.4 | 184.9 | 177.4 | 170.7 | 164.2 | 157.7 |
| NFT H24-BX | 2 | 235.9 | 232.5 | 230 | 225.9 | 216.4 | 204.8 | 200.6 | 194.8 | 186.5 | 179.1 | 172 | 165.2 | 159 |
| NFT H24-BX | 3 | 232.9 | 229.6 | 227.1 | 222.9 | 213.5 | 201.9 | 197.9 | 192.4 | 184.1 | 177 | 169.9 | 162.9 | 157.1 |
| NFT H24-BX | 4 | 236.2 | 233 | 230.3 | 225.6 | 216.4 | 205.1 | 200.7 | 194.8 | 186.7 | 179.2 | 171.9 | 165.3 | 159 |
| NFT H24-BX | 5 | 233.8 | 230.3 | 227.6 | 223.4 | 213.9 | 202.3 | 198.5 | 192.5 | 184.7 | 177.3 | 170.5 | 163.8 | 157.1 |
| CW-285 | 1 | 281.5 | 275.5 | 270.7 | 263.3 | 247.5 | 228.4 | 222.2 | 213.1 | 199.3 | 187.3 | 176 | 165.1 | 155.2 |
| CW-285 | 2 | 281.8 | 276.2 | 271 | 263.8 | 248.3 | 228.5 | 222.1 | 213.5 | 199.5 | 187.4 | 176.3 | 165.8 | 155.7 |
| CW-285 | 3 | 281.1 | 275.6 | 270.8 | 263.2 | 247.6 | 228.4 | 221.9 | 212.7 | 199.2 | 187 | 175.4 | 165.1 | 155.3 |
| CW-285 | 4 | 281.7 | 275.7 | 271.2 | 263.7 | 247.7 | 228.6 | 222.2 | 213.6 | 199.7 | 187.5 | 175.8 | 165.8 | 155.6 |
| CW-285 | 5 | 280.9 | 275.1 | 270.5 | 263.2 | 247.3 | 228.2 | 222.1 | 212.9 | 199 | 187 | 175.8 | 165.3 | 155.4 |
| SR-170T | 1 | 172.3 | 170.8 | 169.1 | 166.4 | 160.8 | 154.6 | 152 | 148.7 | 143.7 | 139.4 | 135.2 | 131.1 | 127.5 |
| SR-170T | 2 | 171.4 | 169.5 | 167.9 | 165.5 | 160.4 | 153.5 | 151.1 | 147.5 | 142.7 | 138.4 | 134.1 | 130.2 | 126.7 |
| SR-170T | 3 | 170.2 | 168.5 | 167 | 164.7 | 159.6 | 152.9 | 150.3 | 147.4 | 142.1 | 137.5 | 133.6 | 129.9 | 125.7 |
| SR-170T | 4 | 170.9 | 169.1 | 167.2 | 165.2 | 159.6 | 152.9 | 150.6 | 147.3 | 142.5 | 138.4 | 133.9 | 130 | 126.5 |
| SR-170T | 5 | 170 | 168.2 | 167.1 | 164.5 | 159.4 | 152.6 | 150.2 | 147.2 | 142 | 137.8 | 133.7 | 129.4 | 126.3 |
| KP-210S | 1 | 208.5 | 207 | 206 | 204.5 | 200.8 | 195.4 | 193.6 | 191 | 186.9 | 183 | 179.9 | 176.6 | 172.9 |
| KP-210S | 2 | 207.8 | 206.5 | 205.2 | 203.5 | 199.7 | 194.6 | 192.6 | 190.3 | 186.1 | 182.1 | 179.4 | 175.3 | 172.6 |
| KP-210S | 3 | 207 | 205.7 | 204.5 | 203 | 198.9 | 193.7 | 191.9 | 189.3 | 185.2 | 181.8 | 178.3 | 175.4 | 172 |
| KP-210S | 4 | 207.7 | 206.9 | 205.7 | 203.8 | 200.1 | 194.9 | 192.3 | 190.4 | 186.5 | 182.6 | 179 | 176 | 172.9 |
| KP-210S | 5 | 206.8 | 206 | 204.5 | 202.9 | 198.9 | 194 | 192.5 | 189.6 | 185.8 | 182.2 | 178.6 | 175.2 | 172.1 |
| BCP 232-M | Average | 227.46 | 224.96 | 222.82 | 219.3 | 211.62 | 201.52 | 197.98 | 193.28 | 185.76 | 178.98 | 172.72 | 166.64 | 161.1 |
| NFT H24-BX | Average | 234.64 | 231.28 | 228.62 | 224.36 | 214.94 | 203.36 | 199.36 | 193.58 | 185.38 | 178 | 171 | 164.28 | 157.98 |
| CW-285 | Average | 281.4 | 275.62 | 270.84 | 263.44 | 247.68 | 228.42 | 222.1 | 213.16 | 199.34 | 187.24 | 175.86 | 165.42 | 155.44 |
| SR-170T | Average | 170.96 | 169.22 | 167.66 | 165.26 | 159.96 | 153.3 | 150.84 | 147.62 | 142.6 | 138.3 | 134.1 | 130.12 | 126.54 |
| KP-210S | Average | 207.56 | 206.42 | 205.18 | 203.54 | 199.68 | 194.52 | 192.58 | 190.12 | 186.1 | 182.34 | 179.04 | 175.7 | 172.5 |
| Resistance of ONE side, mΩ·cm², against pressure (reconditioned plate on GDL face, catalyst film on MPL face) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grade | Coupon | 0.25 | 0.4 | 0.5 | 0.6 | 0.75 | 1 | 1.25 | 1.5 | 2 |   |   |   |   |
| BCP 232-M | 1 | 20.36 | 14.82 | 12.84 | 11.4 | 9.94 | 8.55 | 7.59 | 7.05 | 6.08 |   |   |   |   |
| BCP 232-M | 2 | 20.31 | 14.7 | 12.72 | 11.54 | 10.03 | 8.45 | 7.57 | 6.89 | 6.14 |   |   |   |   |
| BCP 232-M | 3 | 20.62 | 14.91 | 12.83 | 11.56 | 10.15 | 8.67 | 7.7 | 6.95 | 6.18 |   |   |   |   |
| BCP 232-M | 4 | 20.79 | 15.18 | 13.27 | 11.79 | 10.3 | 8.81 | 7.82 | 7.26 | 6.27 |   |   |   |   |
| BCP 232-M | 5 | 20.29 | 14.77 | 12.73 | 11.28 | 10.01 | 8.39 | 7.56 | 6.97 | 6.06 |   |   |   |   |
| NFT H24-BX | 1 | 20.14 | 14.65 | 12.58 | 11.23 | 9.84 | 8.37 | 7.45 | 6.9 | 6.08 |   |   |   |   |
| NFT H24-BX | 2 | 19.96 | 14.5 | 12.52 | 11.23 | 9.82 | 8.28 | 7.47 | 6.76 | 6.04 |   |   |   |   |
| NFT H24-BX | 3 | 20.17 | 14.62 | 12.6 | 11.33 | 9.87 | 8.45 | 7.45 | 6.89 | 6.12 |   |   |   |   |
| NFT H24-BX | 4 | 19.88 | 14.38 | 12.44 | 11.18 | 9.71 | 8.32 | 7.38 | 6.86 | 6 |   |   |   |   |
| NFT H24-BX | 5 | 20.27 | 14.63 | 12.64 | 11.35 | 9.98 | 8.47 | 7.61 | 6.93 | 6.17 |   |   |   |   |
| CW-285 | 1 | 23.3 | 17 | 14.78 | 13.35 | 11.84 | 10.24 | 9.39 | 8.66 | 7.88 |   |   |   |   |
| CW-285 | 2 | 22.71 | 16.48 | 14.44 | 12.94 | 11.51 | 10.03 | 9.12 | 8.42 | 7.68 |   |   |   |   |
| CW-285 | 3 | 23.15 | 16.8 | 14.82 | 13.13 | 11.69 | 10.18 | 9.24 | 8.61 | 7.85 |   |   |   |   |
| CW-285 | 4 | 23.02 | 16.83 | 14.66 | 13.1 | 11.68 | 10.22 | 9.26 | 8.53 | 7.8 |   |   |   |   |
| CW-285 | 5 | 23.39 | 17.12 | 14.97 | 13.39 | 11.82 | 10.29 | 9.45 | 8.84 | 7.97 |   |   |   |   |
| SR-170T | 1 | 19.35 | 13.97 | 12.11 | 10.79 | 9.34 | 7.96 | 7 | 6.34 | 5.48 |   |   |   |   |
| SR-170T | 2 | 19.19 | 14.02 | 12.06 | 10.7 | 9.48 | 7.9 | 7.04 | 6.35 | 5.53 |   |   |   |   |
| SR-170T | 3 | 19.48 | 14.18 | 12.2 | 10.91 | 9.49 | 8.02 | 7.1 | 6.44 | 5.72 |   |   |   |   |
| SR-170T | 4 | 19.31 | 13.99 | 12.11 | 10.74 | 9.38 | 7.94 | 7.09 | 6.41 | 5.6 |   |   |   |   |
| SR-170T | 5 | 19.76 | 14.2 | 12.4 | 10.92 | 9.6 | 8.15 | 7.21 | 6.56 | 5.75 |   |   |   |   |
| KP-210S | 1 | 21.64 | 15 | 12.48 | 10.85 | 9.33 | 7.59 | 6.51 | 5.79 | 4.98 |   |   |   |   |
| KP-210S | 2 | 21.7 | 14.91 | 12.51 | 11.02 | 9.31 | 7.64 | 6.54 | 5.79 | 4.89 |   |   |   |   |
| KP-210S | 3 | 21.5 | 14.79 | 12.44 | 10.86 | 9.22 | 7.47 | 6.5 | 5.78 | 4.88 |   |   |   |   |
| KP-210S | 4 | 21.54 | 14.8 | 12.45 | 10.84 | 9.26 | 7.53 | 6.51 | 5.78 | 4.88 |   |   |   |   |

… (32 more rows in the original file)

**Sheet: Clamp and seal**

| Clamp budget, bead height and bead force |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bench bead data from LAB-26-011. One bead height has to seal the deepest groove and still close in the shallowest. |   |   |   |   |   |   |   |   |
| 1. Bead height |   |   |   |   |   |   |   |   |
|   | Value |   |   |   |   |   |   | How |
| Least bead height to reach 16 % squeeze in the deepest groove, mm | 0.5893 |   |   |   |   |   |   | Bead closes on the frame face, so closed height = groove depth |
| Issued minimum height, mm | 0.59 |   |   |   |   |   |   |   |
| Squeeze, lowest bead in deepest groove | 0.161 |   |   |   |   |   |   | Must be 16 % or more |
| Squeeze, tallest bead in RC-31 minimum groove | 0.2687 |   |   |   |   |   |   | Sets the closing force |
| Rev C bead, tallest, in the same groove | 0.3589 |   |   |   |   |   |   | For comparison |
| Rubber linear expansion, per °C | 0.0002 |   |   |   |   |   |   | Typical for EPDM. My assumption |
| Squeeze lost by shrinkage at −29 °C, part of free height | 0.0094 |   |   |   |   |   |   | Small beside the 16 %. Cold leak test Q8 proves it |
| 2. Bead closing force, N per mm (average of three) |   |   |   |   |   |   |   |   |
| Compound, sample | 0.1 | 0.15 | 0.2 | 0.25 | 0.3 | 0.35 | 0.4 | Shore A measured |
| PX-6021, 1 | 1.34 | 2.08 | 2.92 | 3.91 | 5.1 | 6.73 | 9.01 | 61 |
| PX-6021, 2 | 1.35 | 2.1 | 2.95 | 3.95 | 5.15 | 6.8 | 9.1 | 62 |
| PX-6021, 3 | 1.36 | 2.12 | 2.98 | 3.99 | 5.2 | 6.87 | 9.19 | 61 |
| TR-55E, 1 | 1.14 | 1.78 | 2.48 | 3.32 | 4.36 | 5.74 | 7.62 | 56 |
| TR-55E, 2 | 1.15 | 1.8 | 2.5 | 3.35 | 4.4 | 5.8 | 7.7 | 57 |
| TR-55E, 3 | 1.16 | 1.82 | 2.52 | 3.38 | 4.44 | 5.86 | 7.78 | 56 |
| GL-601, 1 | 1.29 | 1.98 | 2.77 | 3.71 | 4.85 | 6.39 | 8.51 | 60 |
| GL-601, 2 | 1.3 | 2 | 2.8 | 3.75 | 4.9 | 6.45 | 8.6 | 61 |
| GL-601, 3 | 1.31 | 2.02 | 2.83 | 3.79 | 4.95 | 6.51 | 8.69 | 60 |
| V-75F, 1 | 2.52 | 3.91 | 5.4 | 7.18 | 9.31 | 12.18 | 16.04 | 76 |
| V-75F, 2 | 2.55 | 3.95 | 5.45 | 7.25 | 9.4 | 12.3 | 16.2 | 77 |
| V-75F, 3 | 2.58 | 3.99 | 5.5 | 7.32 | 9.49 | 12.42 | 16.36 | 76 |
| PX-7014, 1 | 2.03 | 3.12 | 4.36 | 5.79 | 7.52 | 9.85 | 12.97 | 71 |
| PX-7014, 2 | 2.05 | 3.15 | 4.4 | 5.85 | 7.6 | 9.95 | 13.1 | 72 |
| PX-7014, 3 | 2.07 | 3.18 | 4.44 | 5.91 | 7.68 | 10.05 | 13.23 | 71 |
| CS-50 silicone (stock), 1 | 0.81 | 1.27 | 1.76 | 2.36 | 3.07 | 4.01 | 5.35 | 50 |
| CS-50 silicone (stock), 2 | 0.82 | 1.28 | 1.78 | 2.38 | 3.1 | 4.05 | 5.4 | 51 |
| CS-50 silicone (stock), 3 | 0.83 | 1.29 | 1.8 | 2.4 | 3.13 | 4.09 | 5.45 | 50 |
| PX-6021, average | 1.35 | 2.1 | 2.95 | 3.95 | 5.15 | 6.8 | 9.1 | 61.3333 |
| PX-7014, average | 2.05 | 3.15 | 4.4 | 5.85 | 7.6 | 9.95 | 13.1 | 71.3333 |
| TR-55E, average | 1.15 | 1.8 | 2.5 | 3.35 | 4.4 | 5.8 | 7.7 | 56.3333 |
| GL-601, average | 1.3 | 2 | 2.8 | 3.75 | 4.9 | 6.45 | 8.6 | 60.3333 |
| V-75F, average | 2.55 | 3.95 | 5.45 | 7.25 | 9.4 | 12.3 | 16.2 | 76.3333 |
| CS-50 silicone (stock), average | 0.82 | 1.28 | 1.78 | 2.38 | 3.1 | 4.05 | 5.4 | 50.3333 |
| 3. Force at the largest squeeze |   |   |   |   |   |   |   |   |
| Compound | N/mm at largest squeeze | Upper hardness quoted | N/mm at upper hardness | Cell, kN, measured | Cell, kN, upper | Limit N/mm | Result | Note |
| Slope of ln(force) with Shore A, per point, all compounds | 0.0414 |   |   |   |   |   |   |   |
| PX-6021 | 4.4 | 64 | 4.9141 | 6.512 | 7.2728 | 4.9 | At limit | Top of its hardness band uses the whole allowance. Supplier should hold 63 or below |
| PX-7014 | 6.5062 | 74 | 7.2664 | 9.6293 | 10.7543 | 4.9 | Fails |   |
| TR-55E | 3.7437 | 59 | 4.1811 | 5.5408 | 6.1881 | 4.9 | Meets | Comfortable |
| GL-601 | 4.1813 | 65 | 5.0732 | 6.1883 | 7.5084 | 4.9 | At limit |   |
| V-75F | 8.0563 | 80 | 9.3782 | 11.9232 | 13.8797 | 4.9 | Fails |   |
| CS-50 silicone (stock) | 2.65 | 55 | 3.2153 | 3.922 | 4.7587 | 4.9 | Meets |   |
| The bench beads are described only as 'KS-75 profile'. Their height is not recorded. A 0.615 bead on the same base is a little stiffer at equal squeeze, so test Q7 repeats the force on first articles. |   |   |   |   |   |   |   |   |
| 4. Clamp budget, worst cell, kN |   |   |   |   |   |   |   |   |
| Clamp force to size on | 37.5 |   |   |   |   |   |   |   |
| Less gas separating force | -1.2 |   |   |   |   |   |   |   |
| Less force kept on the stop | -2.5 |   |   |   |   |   |   |   |
| Left for GDL and seal | 33.8 |   |   |   |   |   |   |   |
| Seal at the issued limit | 7.252 |   |   |   |   |   |   |   |
| Left for the GDL | 26.548 |   |   |   |   |   |   |   |
| As pressure on the active area, MPa | 1.3274 |   |   |   |   |   |   |   |
| Issued high check pressure, MPa | 1.32 |   |   |   |   |   |   |   |
| Force on the stop with everything at its limit | 2.648 |   |   |   |   |   |   |   |
| Margin to the 1.7 MPa membrane limit, MPa | 0.38 |   |   |   |   |   |   |   |
| 5. Groove fill |   |   |   |   |   |   |   |   |
| Smallest groove section, mm² | 0.7254 |   |   |   |   |   |   | Narrowest width, RC-31 minimum depth |

… (9 more rows in the original file)

**Sheet: Duty**

| Duty: starts, hours and longest outage by site |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counted from the PJR 2025 log (Event log sheet). Every outage, self-test and restart is one start and one stop. Columns I and J are my estimate for the best membrane offer, not a measured life. |   |   |   |   |   |   |   |   |   |
| Starts in ten years, busiest site |   |   |   | 1310 | Average over the 34 sites, starts in 2025 |   |   |   | 75.7941 |
| Longest outage, h |   |   |   | 41.1333 | Stony Creek, 22 January 2025 |   |   |   |   |
| Run hours in ten years, most-used site |   |   |   | 2466.17 | The old 4,000 h figure plays no part |   |   |   |   |
| Sites below ten years on the estimate |   |   |   | 4 | Three outages are logged at exactly 1,500 min. Ask PJR if the logger capped them |   |   |   |   |
| Site | Outages | Self-tests | Restarts | Starts in 2025 | Run hours 2025 | Longest run, h | Starts in ten years | Years to 0.600 V, estimate | Same, monthly self-tests |
| Stony Creek | 77 | 51 | 3 | 131 | 246.617 | 41.1333 | 1310 | 6.7418 | 9.5998 |
| Selma | 64 | 50 | 8 | 122 | 242 | 22.6833 | 1220 | 7.2392 | 10.514 |
| Quantico North | 51 | 51 | 0 | 102 | 158.933 | 16.85 | 1020 | 8.6586 | 14.0187 |
| Moncks Corner | 39 | 50 | 6 | 95 | 117.4 | 8.0167 | 950 | 9.2966 | 15.4943 |
| Culpeper | 28 | 52 | 4 | 84 | 98.5333 | 11.3 | 840 | 10.514 | 20.0722 |
| Gordonsville | 27 | 51 | 5 | 83 | 89.0833 | 12.95 | 830 | 10.6407 | 20.0722 |
| Fredericksburg Yard | 30 | 51 | 1 | 82 | 104.4 | 11.7333 | 820 | 10.7705 | 20.539 |
| Rocky Mount | 28 | 49 | 4 | 81 | 122.367 | 25 | 810 | 10.9034 | 20.0722 |
| Weldon | 25 | 49 | 7 | 81 | 68.7333 | 7.4667 | 810 | 10.9034 | 20.0722 |
| Pembroke | 24 | 51 | 5 | 80 | 75.45 | 8.6 | 800 | 11.0397 | 21.5409 |
| Altavista | 28 | 51 | 1 | 80 | 77.1333 | 12.6833 | 800 | 11.0397 | 21.5409 |
| Elkton | 25 | 50 | 5 | 80 | 100.55 | 25 | 800 | 11.0397 | 21.028 |
| Odenton | 25 | 51 | 3 | 79 | 106.933 | 9.8667 | 790 | 11.1795 | 22.0794 |
| Aberdeen | 26 | 51 | 1 | 78 | 78.1833 | 13.6833 | 780 | 11.3228 | 22.6456 |
| Lynchburg | 24 | 49 | 3 | 76 | 76.8667 | 10.35 | 760 | 11.6208 | 22.6456 |
| Orange | 26 | 50 | 0 | 76 | 96.2 | 11.1 | 760 | 11.6208 | 23.2415 |
| Fayetteville | 19 | 50 | 3 | 72 | 80.2 | 16.8333 | 720 | 12.2664 | 25.9758 |
| Florence | 19 | 50 | 2 | 71 | 61 | 8.4167 | 710 | 12.4391 | 26.763 |
| Alexandria Jct | 12 | 53 | 4 | 69 | 55.4667 | 9.65 | 690 | 12.7997 | 31.5421 |
| Acca Yard | 19 | 48 | 2 | 69 | 68.9833 | 7.4167 | 690 | 12.7997 | 26.763 |
| Bowie | 19 | 48 | 2 | 69 | 119.417 | 25 | 690 | 12.7997 | 26.763 |
| Doswell | 17 | 50 | 1 | 68 | 60.3667 | 12.6 | 680 | 12.9879 | 29.4393 |
| Manassas | 15 | 49 | 3 | 67 | 54.6167 | 10.3 | 670 | 13.1818 | 29.4393 |
| Halethorpe | 14 | 51 | 1 | 66 | 44.9667 | 11.8167 | 660 | 13.3815 | 32.7103 |
| Petersburg | 13 | 51 | 1 | 65 | 68.4667 | 18.3333 | 650 | 13.5874 | 33.9684 |
| Emporia | 13 | 49 | 2 | 64 | 41.4833 | 6.6833 | 640 | 13.7997 | 32.7103 |
| Landover | 12 | 51 | 1 | 64 | 63.8667 | 20.9333 | 640 | 13.7997 | 35.3271 |
| Ivy City | 13 | 50 | 0 | 63 | 54.8333 | 8.2167 | 630 | 14.0187 | 35.3271 |
| Monroe | 12 | 49 | 2 | 63 | 34.5167 | 3.9667 | 630 | 14.0187 | 33.9684 |
| Perryville | 12 | 50 | 1 | 63 | 37.5 | 7.0333 | 630 | 14.0187 | 35.3271 |
| Ashland | 8 | 53 | 0 | 61 | 42.0833 | 8.9333 | 610 | 14.4783 | 44.1589 |
| Lane | 8 | 50 | 2 | 60 | 40.1667 | 12.4667 | 600 | 14.7196 | 40.1445 |
| Dillon | 8 | 49 | 1 | 58 | 34.7167 | 6.15 | 580 | 15.2272 | 42.0561 |
| Charlottesville | 3 | 50 | 2 | 55 | 25.95 | 6.45 | 550 | 16.0578 | 51.9516 |

**Sheet: CCM life**

| Membrane: voltage budget over ten years |   |   |   |   |
|---|---|---|---|---|
| What kills these stacks is cathode carbon loss at each start and stop, and what sags them on long outages is CO. The budget covers both. The projection is an estimate and is marked as one. |   |   |   |   |
| 1. Budget, mV at 0.8 A/cm² |   |   |   |   |
| New to end-of-life allowance | 60 |   |   | SR-075 |
| CO at 10 ppm, end of a 48 h outage | 25 |   |   | Allowance chosen so the other two fit |
| Contact resistance growth | 5 |   |   | Checked below |
| Start and stop corrosion | 30 |   |   | Also the published DOE vehicle target for the 1.0 to 1.5 V cycle test |
| Left over | 0 |   |   | Zero: no spare |
| End-of-life test limit, V | 0.605 |   |   | After the starts, with CO in the gas. Resistance growth is not in the test, so it is added |
| Resistance growth check: worst gap aged against middle gap new, mV | 5.1506 |   |   | Two sides, first grade. Supports the 5 mV |
| CO test length, h | 48 |   |   | Longest outage on the Duty sheet is 41.1 h, rounded up to two days |
| Start/stop cycles in the test | 1310 |   |   | Ten years at the busiest site |
| 2. What the two returned stacks lost (TD-25-07) |   |   |   |   |
|   | KS75-0148 | KS75-0171 | Average | Reading |
| Average cell voltage at rebuild, V | 0.661 | 0.664 |   |   |
| On return, lab hydrogen, V | 0.588 | 0.629 |   |   |
| Starts | 398 | 214 |   |   |
| Load hours | 702 | 188 |   |   |
| Loss, mV | 73 | 35 |   |   |
| Loss per start, mV | 0.1834 | 0.1636 | 0.1735 | Nearly the same for both stacks: loss follows starts |
| Loss per load hour, mV | 0.104 | 0.1862 |   | Differs by almost two to one: loss does not follow hours |
| Starts the Rev C membrane can take before 0.600 V on pure hydrogen |   |   | 360.263 | About 2.7 years at the busiest site |
| Cathode thickness left at the hydrogen outlet | 0.4746 | 0.7241 |   | Outlet thins most, platinum stays, particle size unchanged. That is carbon loss from air in the anode, not voltage cycling |
| 3. Estimate for the best offer (RE-360-R). Not a limit, a warning |   |   |   |   |
| Offered voltage, 50 kPa, V | 0.678 |   |   | RE-0926-B |
| Air at 15 kPa instead of 50, mV | 7.9981 |   |   | 70 mV per tenfold pressure, if the offer used 50 kPa on the air side. My assumption |
| Expected new voltage at our conditions, V | 0.67 |   |   |   |
| CO loss offered, mV | 24 |   |   | 10 ppm, 65 °C, 48 h, new sample |
| Support cycle loss offered, mV | 19 |   |   | 5,000 cycles, 1.0 to 1.5 V |
| Same test, conventional carbon in another offer, mV | 71 |   |   | HMP-2088, stands in for the Rev C cathode carbon. My assumption |
| Expected loss per start, mV | 0.0464 |   |   | Field loss per start × ratio of the two |
| Starts until 0.600 V with CO and resistance growth | 883.178 |   |   | Needed: 1,310 |
| Voltage after ten years at the busiest site, V | 0.5802 |   |   | Below 0.600 |
| Loss per start the membrane would need, mV | 0.0313 |   |   |   |
| Why this may be too harsh: the field loss also holds silicone film on the catalyst and crushed cells, both removed by Rev D. Why it may be too kind: ruthenium can leave the anode over repeated starts, and the CO figure is for a new sample. Nobody has run either. |   |   |   |   |
| Test Q4 settles it: the real shutdown sequence, 1,310 times, then 48 h on 10 ppm CO, same cell. A control run on today's membrane to 400 cycles ties the rig to stack 0148. |   |   |   |   |
| CO note: at stoichiometry 1.2 the gas leaving the cell carries up to six times the inlet CO. Q4 therefore runs at 1.2. The recirculation purge rate is not in SR-075 and should be confirmed. |   |   |   |   |

**Sheet: Lot inspection**

| Receiving inspection: does it fit half a day, and what does it catch? |   |   |   |   |
|---|---|---|---|---|
| Accept on zero: one failed result rejects the lot. Minutes are my estimates except the ten minutes a press coupon quoted by Quality. |   |   |   |   |
| GDL lot (about 25 stacks, 3,800 pieces) |   |   |   |   |
| Check | Samples | Min each | Minutes | Note |
| Papers, label, appearance | 1 | 20 | 20 |   |
| Thickness at 50 kPa, dead-weight gauge | 13 | 1 | 13 | Evenness only. The two grades read differently at 50 kPa for the same stack fit |
| Press thickness, one first loading to 1.32 MPa | 5 | 10 | 50 | Lot average against the two limits |
| One-side resistance at the retained pressure | 3 | 10 | 30 | Fresh coupons |
| Areal weight | 5 | 2 | 10 |   |
| Total, hours |   |   | 2.05 | OK, inside half a day |
| Framed membrane lot |   |   |   |   |
| Check | Samples | Min each | Minutes | Note |
| Papers, label, appearance | 1 | 20 | 20 |   |
| Frame and CCM at 1.0 MPa for the step | 5 | 20 | 100 | Two readings a piece |
| Short resistance at 1.7 MPa, dry | 2 | 15 | 30 |   |
| Hand over piece to test lab | 1 | 10 | 10 | Test lab runs the cell: voltage, and CO hold on the first three lots |
| Total, hours |   |   | 2.6667 | OK, inside half a day |
| Seal lot |   |   |   |   |
| Check | Samples | Min each | Minutes | Note |
| Papers, label, appearance at 5x | 5 | 5 | 25 |   |
| Bead height, 8 places each, and base width | 5 | 15 | 75 | Optical profiler |
| Closing force on witness beads | 2 | 40 | 80 | 30 min dwell, mostly unattended |
| Shore A on slab | 1 | 5 | 5 |   |
| Total, hours |   |   | 3.0833 | OK, inside half a day |
| Chance that a bad lot gets through |   |   |   |   |
| Share of pieces outside the limit | n = 5 | n = 13 |   | Reading |
| 0.05 | 0.7738 | 0.5133 |   | Small samples catch a shifted lot, not a few odd pieces. The lot average carries the GDL decision |
| 0.1 | 0.5905 | 0.2542 |   |   |
| 0.15 | 0.4437 | 0.1209 |   |   |
| 0.25 | 0.2373 | 0.0238 |   |   |
| 0.4 | 0.0778 | 0.0013 |   |   |

… (3 more sheets in the original file: Tests and dates, Rev C to Rev D, Event log)

## MS-014\_RevD\_cover\_memo.docx

[Open the file](output/MS-014_RevD_cover_memo.docx) · Word document, 38 KB

**To:** Cheryl Khoury **From:** Latoya Guerrero **Date:** March 20, 2026

**Subject:** MS-014 Rev D, KS-75 soft goods: for your signature

Rev D is ready to issue on Monday once you sign it. It is written to cure the stacks that will not close and the voltage sag on long outages. One thing it cannot promise yet: **my estimate is that the best membrane offered lasts about 7 of the 10 years at Stony Creek.** A test due June 17 will settle it.

**What people will notice**

- **Two membrane item numbers.** Lapping takes about 12 µm off each face. A 0.100 frame suits most first-lap plates and a 0.125 frame second-lap plates. One frame cannot do both. GDL and seal stay at one number each.

- **Plates get sorted.** Ravi picks the frame from measured recess and stops mixing laps. Lot PL-2602 sorts into 71 and 46 plates, so neither group fills a 72-cell stack without plates from other lots.

- **GDLs are used once.** Opening a stack unloads every cell, so all GDLs and seals are replaced. That is about \$650 a time, and the four-cell spare kit does not cover it.

- **Silicone is gone.** It left the white film on the returned cathodes. The new bead is EPDM, 0.615 mm high instead of 0.70.

- **Receiving presses the GDL** at stack load instead of gauging it. Each lot takes Duane’s inspector about two to three hours.

**Offers**

| **Item** | **Take forward**                                                                                                                     | **Leave**                                                                                                                             |
|----------|--------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| GDL      | **Nordfaser H24-BX** and **Brandywine 232-M**. All ten recent lots of each fit. Brandywine only just, so buy its tighter band (+6 %) | Lindqvist relaxes too much, Sable River is too thin, Kitano is too stiff for our plate spread                                         |
| Membrane | **Rowan RE-360-R**, \$52.90, subject to the June test                                                                                | Rowan -S and Meridian give no CO data. Haldane’s cathode carbon corrodes                                                              |
| Seal     | **Passaic PX-6021**, and **Tri-Rivers TR-55E** once its 1,000 h data arrive (May 29). Until then we have one source                  | Gulfline is sulfur-cured, which poisons platinum. It would save \$95 a stack. PX-7014 and Vantor are too stiff. Castleton is silicone |

**What I need you to decide**

1.  **Life at the busiest sites.** Stony Creek makes 131 starts a year, and starts are what wear the cathode. I estimate about 880 starts from the Rowan part, against 1,310 needed. That rests on two returned stacks and supplier cycle data, so it is rough. Selma, Quantico North and Moncks Corner also fall short. If the test agrees, do we plan earlier rebuilds there, or ask PJR for fewer self-tests? I recommend asking now.

2.  **Membranes at risk.** Ordering 20 stacks’ worth on April 10 (about \$80,000) gives kits around June 26. Waiting for the test gives them around September 2. I recommend ordering. Even then the first Rev D stacks are not proven until about July 17, so please also decide whether anything ships on Rev C parts before then.

3.  **Last GDL buy.** I recommend the 4,000 pieces (26 stacks) only if Brian’s press test of current stock, March 23 to 27, meets Rev D.

4.  **The four second-lap stacks.** The two that closed at 41 kN are probably over-pressed, as 0148 was, and it had two punctured membranes. I recommend holding them and rebuilding all four with the thicker frame.

**What to raise with the railway**

- **Hydrogen.** Carbon monoxide is the likely cause of the Stony Creek sag, and PJR has asked twice. It builds up on the catalyst over hours and clears once air enters after shutdown. Rev D is set to their contract limit of 10 ppm. Ask them to hold that limit past December 2029, and to add a sulfur limit and test. Sulfur is not measured now and we cannot design around it.

- **Self-tests.** Going from weekly to monthly would cut Stony Creek to about 92 starts a year, or roughly 9.6 years on the same estimate, and bring the other three past ten.

DWG-2207 still shows the 0.075 frame and needs a revision. Until then Rev D says it governs. The workbook holds bid data and stays in-house.

## MS-014\_RevD\_soft\_goods.docx

[Open the file](output/MS-014_RevD_soft_goods.docx) · Word document, 49 KB

**MS-014 Material specification**

KS-75 stack soft goods: gas diffusion layer, framed catalyst-coated membrane, seal

| Document   | MS-014                     | Revision             | D                                 |
|------------|----------------------------|----------------------|-----------------------------------|
| Issue date | 23 March 2026, on approval | Status               | Current when approved             |
| Prepared   | L. Guerrero                | Approved (C. Khoury) | Signature and date:               |
| Used on    | KS-75 stack, DWG-2207      | Replaces             | Rev C, 18 September 2017, in full |

##### Revision history

| **Rev** | **Date**    | **Change**                                                                                                                                                                                                                                                                                             |
|---------|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A       | 11 Nov 2015 | First issue, values carried from original manufacturer parts list                                                                                                                                                                                                                                      |
| B       | 2 May 2016  | Seal bead height 0.75 changed to 0.70 mm                                                                                                                                                                                                                                                               |
| C       | 18 Sep 2017 | Seal compound changed to silicone for closing force. Packaging section added                                                                                                                                                                                                                           |
| D       | 23 Mar 2026 | Rewritten. GDL specified by thickness under load and aged contact resistance. Framed membrane split into two items by frame step. Start/stop, carbon monoxide and end-of-life tests added. Silicone and sulfur cure excluded. Bead height 0.615 mm. Qualification tests and receiving inspection added |

#### 1. Scope and use

This specification covers the gas diffusion layer (GDL), the framed catalyst-coated membrane (CCM) and the molded seal used to rebuild KS-75 stacks on reconditioned plates. The KS-75 is a 72-cell hydrogen/air stack for trackside standby power, with an active area of 100 × 200 mm per cell.

Suppliers quote and ship against this document and DWG-2207. Where the two differ, this document governs. In particular, the 0.075 frame on DWG-2207 Rev F is replaced by clause 5.1.

The requirements state what the part has to do. No brand is called for. Any product that meets every clause for its item can be approved.

Two levels of proof apply. **Qualification** (section 7) is done once for each product and repeated after any change. **Lot acceptance** (section 8) is done on every delivery. Production lots ship only after Kenilworth has issued a written approval record for the product.

#### 2. Terms and reference conditions

| **Term**            | **Meaning**                                                                                                                                  |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Pressure on a GDL   | Force divided by the whole area pressed, channels included                                                                                   |
| First loading       | The sample has never been pressed before. GDL flattens permanently, so a second reading on the same sample is not valid                      |
| One-side resistance | GDL bulk, plus contact to the plate, plus contact to the catalyst layer, for one side of the cell                                            |
| Step                | Total frame thickness less total CCM thickness in the active area, both measured at 1.0 MPa                                                  |
| Lot                 | One supplier production lot: one run, one set of raw material lots                                                                           |
| Approval record     | Kenilworth's written approval of one product. It lists the reference values that lots are compared with, including the GDL retained pressure |
| Room conditions     | 23 ±2 °C, 50 ±5 % relative humidity, samples held there for 24 h                                                                             |
| Rated point         | 0.80 A/cm², 65 °C. Hydrogen at 50 kPa gauge, stoichiometry 1.2. Air at 15 kPa gauge, stoichiometry 2.0, 60 % relative humidity               |

#### 3. Reference documents

DWG-2207, unit cell. ASTM D646, areal weight. ASTM D2240, hardness. ASTM D395 Method B, compression set. ASTM D1329, temperature retraction. ASTM D471, volume change. ISO 14687 Grade D, test hydrogen. Use the edition current on the order date.

QP-09 is Kenilworth's receiving procedure and is applied by Kenilworth only. Sample sizes for these items are in section 8.

#### 4. Gas diffusion layer (item 2)

| **Clause** | **Property**           | **Requirement**                                                                                                                                                                 | **Method**                                             |
|------------|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| 4.1        | Thickness under load   | Lot average **not below 0.1915 mm at 0.72 MPa** and **not above 0.1805 mm at 1.32 MPa**, first loading. Each coupon within ±0.005 mm of the lot average at both pressures       | A1                                                     |
| 4.2        | One-side resistance    | **Not above 12.0 mΩ·cm²** after 1,000 h at locked gap (test Q1). On new lots, not above 12.0 mΩ·cm² at the retained pressure in the approval record                             | A2, A3                                                 |
| 4.3        | Evenness               | 13 pieces at 50 kPa, each within ±0.006 mm of their average. The 50 kPa figure is not used to judge fit                                                                         | 16 mm foot, dead weight                                |
| 4.4        | Construction           | Carbon fiber sheet, water-repellent treated, microporous layer on one face only. Supplier declares areal weight and PTFE content. Lots within ±8 % of the approved areal weight | ASTM D646                                              |
| 4.5        | Sulfur and chlorine    | Each not above 50 ppm by weight                                                                                                                                                 | Combustion ion chromatography, supplier or outside lab |
| 4.6        | Silicone               | None in the product, process aids, interleaves or packaging                                                                                                                     | Supplier statement                                     |
| 4.7        | Damage to the membrane | Short resistance not below 1,000 Ω·cm² at 1.7 MPa with an approved CCM (test Q2)                                                                                                | A7                                                     |
| 4.8        | Cut size               | 102 × 202 mm, ±0.3 mm                                                                                                                                                           | Template T-2207-2                                      |
| 4.9        | Appearance             | No folds, creases, holes or loose fiber bundles. No bare spots in the microporous layer above 1 mm                                                                              | Visual                                                 |

The two limits in 4.1 are the widest and narrowest gap the plates leave for each GDL. Resistance measured between gold-plated or flat platens leaves out the plate contact and is not accepted for 4.2. Thickness quoted at any other pressure is for information.

Catalog tolerance bands will usually be wider than 4.1 allows. Suppliers shall say how lots will be held or selected to meet it.

#### 5. Framed catalyst-coated membrane (items 3 and 4)

Two items are bought. They are the same CCM in two frames. The frame makes up for metal removed when plates are lapped.

| **Clause** | **Property**      | **Requirement**                                                                                                                                                                                                                       | **Method**                   |
|------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| 5.1        | Step, lot average | Item **-03A: 0.067 ±0.004 mm**. Item **-03B: 0.092 ±0.004 mm**. For a CCM 0.033 mm thick this is a 0.100 and a 0.125 mm frame. For another CCM thickness the frame changes to hold the step. Total frame thickness not above 0.150 mm | A4                           |
| 5.2        | Growth when wet   | Total CCM thickness grows not more than 0.004 mm from 50 % relative humidity at 23 °C to liquid water at 80 °C                                                                                                                        | Supplier                     |
| 5.3        | Cell voltage, new | **Not below 0.660 V** at the rated point on Grade D hydrogen, with an approved GDL                                                                                                                                                    | A5, test Q3                  |
| 5.4        | Carbon monoxide   | **Not more than 25 mV loss** at the rated point at the end of 48 h on hydrogen with 10 ppm CO, 65 °C, no air bleed, hydrogen stoichiometry 1.2                                                                                        | A5                           |
| 5.5        | Cathode support   | **Not more than 30 mV loss** at 0.8 A/cm² after 5,000 triangle cycles, 1.0 to 1.5 V at 500 mV/s, 80 °C                                                                                                                                | Supplier                     |
| 5.6        | End of life       | **Not below 0.605 V** at the rated point after 1,310 start/stop cycles followed by 48 h on 10 ppm CO, same cell, no recovery step between (test Q4)                                                                                   | A6                           |
| 5.7        | Short resistance  | Not below 1,000 Ω·cm², dry, 0.5 V, 1.7 MPa                                                                                                                                                                                            | A7                           |
| 5.8        | Membrane          | Perfluorosulfonic acid, reinforced, nominal 15 µm or thicker. Hydrogen crossover not above 3 mA/cm² at 80 °C, 101 kPa hydrogen                                                                                                        | Supplier                     |
| 5.9        | Humidity cycling  | Crossover still within 5.8 after 10,000 wet/dry cycles at 80 °C                                                                                                                                                                       | Supplier                     |
| 5.10       | Frame             | PEN film or equal. No silicone in the adhesive, film or release liners. No lifting and no adhesive in the active area after test Q4                                                                                                   | Supplier statement, visual   |
| 5.11       | Catalyst          | Supplier declares metals, loadings and type of carbon for each electrode. Each metal within ±10 % of the approved value, every lot                                                                                                    | X-ray fluorescence, supplier |
| 5.12       | Outline           | To DWG-2207. Active window 100 × 200 mm                                                                                                                                                                                               | Supplier                     |
| 5.13       | Appearance        | No pinholes, wrinkles, bare catalyst spots or contamination                                                                                                                                                                           | Visual                       |

Clauses 5.4 and 5.5 share out the voltage that may be lost in service. If the new voltage is above 0.660 V at the rated point, the supplier may ask to use the excess in either clause. Clause 5.6 does not move.

In service there is no air bleed and no inert purge. The anode fills with air after every stop. A test of cycling between 0.6 and 0.95 V does not represent this duty and is not accepted in place of 5.5 or 5.6.

#### 6. Seal (item 5)

One molded piece per cell, anode side, developed length 1,480 mm, including the rings around all six ports.

| **Clause** | **Property**      | **Requirement**                                                                                                                                                                                                                                                                                     | **Method**                 |
|------------|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| 6.1        | Bead size, free   | Height **0.615 ±0.025 mm** at every place measured. Base width 1.15 ±0.05 mm                                                                                                                                                                                                                        | Optical profiler           |
| 6.2        | Closing force     | **Not above 4.9 N per mm** of bead, closed to 0.468 mm, read 30 min after closing at 23 °C                                                                                                                                                                                                          | A8                         |
| 6.3        | Bead section      | Not above 0.68 mm² at largest tolerance. Profile drawing with the quotation                                                                                                                                                                                                                         | Supplier drawing, profiler |
| 6.4        | Compound and cure | Peroxide-cured and post-cured EPDM, or another elastomer that meets every clause. **No silicone. No sulfur, sulfur donors, thiurams, dithiocarbamates or thiazoles.** No silicone mold release. Supplier declares polymer type, cure system, post-cure and any zinc, calcium or magnesium compounds | Supplier statement         |
| 6.5        | Low temperature   | TR10 at or below −40 °C                                                                                                                                                                                                                                                                             | ASTM D1329                 |
| 6.6        | Compression set   | Not above 25 % after 1,000 h at 90 °C, 25 % deflection                                                                                                                                                                                                                                              | ASTM D395 B                |
| 6.7        | Volume change     | Not above +3 %, no shrinkage beyond −1 %, after 1,000 h at 90 °C in 50/50 ethylene glycol and deionized water, no inhibitor                                                                                                                                                                         | ASTM D471                  |
| 6.8        | Water extract     | Not above 5 µS/cm after 168 h at 90 °C in deionized water. Report surface area and water volume                                                                                                                                                                                                     | Supplier or outside lab    |
| 6.9        | Aged leak, cold   | Not above 0.05 standard cm³/min per meter of bead at 75 kPa gauge hydrogen, at 23 °C and at −29 °C, after ageing (test Q8)                                                                                                                                                                          | A9                         |
| 6.10       | Hardness          | Declared. Lots within ±4 Shore A of the approved value. The force limit in 6.2 still applies                                                                                                                                                                                                        | ASTM D2240                 |
| 6.11       | Appearance        | One piece. No flash above 0.1 mm, no voids, splits or talc                                                                                                                                                                                                                                          | Visual, 5x                 |

Short compression set tests, for example 22 h, are useful as a lot check but do not show compliance with 6.6.

#### 7. Qualification tests

Some limits above have never been tested on the products now offered. Approval waits for the result. 'First round' is the target date for products quoted to the March 2026 inquiries. For later products the 'When' column applies.

| **Test** | **What is run**                                                                                              | **Proves**     | **Who runs it**                                     | **When**                                        | **First round**    |
|----------|--------------------------------------------------------------------------------------------------------------|----------------|-----------------------------------------------------|-------------------------------------------------|--------------------|
| Q1       | 1,000 h at 80 °C, humid, gap locked at 0.72 MPa, then one-side resistance                                    | 4.1, 4.2       | Kenilworth test lab                                 | Start within 5 working days of samples          | 13 May 2026        |
| Q2       | Short resistance, GDL against CCM at 1.7 MPa                                                                 | 4.7, 5.7       | Kenilworth test lab                                 | Within 5 working days of CCM first article      | 20 May 2026        |
| Q3       | New cell voltage with each approved GDL                                                                      | 5.3            | Kenilworth test lab                                 | After Q2                                        | 27 May 2026        |
| Q4       | 1,310 start/stop cycles, then 48 h on 10 ppm CO                                                              | 5.4, 5.6, 5.10 | Kenilworth test lab                                 | After Q3, about 3 weeks                         | 17 June 2026       |
| Q5       | Support cycling, CO hold and humidity cycling on new samples                                                 | 5.4, 5.5, 5.9  | CCM supplier                                        | Report with first article                       | With first article |
| Q6       | 1,000 h set, 1,000 h volume change, 168 h extract                                                            | 6.6 to 6.8     | Seal supplier or outside lab                        | Start on molded slabs, do not wait for the tool | 29 May 2026        |
| Q7       | Bead size, section and closing force on parts from the production tool                                       | 6.1 to 6.3     | Kenilworth Quality and test lab                     | Within 5 working days of seal first article     | 26 June 2026       |
| Q8       | Leak of aged bead at 23 °C and −29 °C                                                                        | 6.9            | Outside lab, arranged and paid for by seal supplier | Start on prototype beads                        | 19 June 2026       |
| Q9       | First stack with item -03A and first with -03B: closure at 37.5 kN, pressure film in three cells, leak check | 4.1, 5.1, 6.2  | Kenilworth Stack Assembly and test lab              | First full kits                                 | 17 July 2026       |

A failed test means no approval. A supplier may correct the product and submit it again.

**Samples, free of charge.** GDL: 30 cut pieces from one lot. CCM: 10 of item -03A, 5 of item -03B, with 10 frame coupons and 10 unframed CCM coupons, each 50 × 50 mm. Seal: 10 pieces, 6 straight beads 100 mm long in the same profile, 1 hardness slab. Seal slabs and prototype beads may come before the tool is made.

#### 8. Receiving inspection

Plans accept on zero: one result outside a limit rejects the lot. Where the limit is on a lot average, the average counts as one result. A rejected lot goes back at the supplier's cost. A supplier may ask for one repeat on twice the samples if the method was at fault.

| **Item** | **Check on every lot**                                                                   | **Samples**             | **Reject if**                         |
|----------|------------------------------------------------------------------------------------------|-------------------------|---------------------------------------|
| GDL      | Certificate, label, appearance                                                           | All packs, 13 pieces    | Missing or wrong, or 4.9 not met      |
| GDL      | Evenness at 50 kPa                                                                       | 13 pieces               | Any piece outside 4.3                 |
| GDL      | Press thickness at 0.72 and 1.32 MPa, one first loading each                             | 5 coupons from 5 pieces | Lot average or any coupon outside 4.1 |
| GDL      | One-side resistance at the retained pressure                                             | 3 fresh coupons         | Average above 12.0 mΩ·cm²             |
| GDL      | Areal weight                                                                             | 5 pieces                | Average outside 4.4                   |
| CCM      | Certificate, label, appearance                                                           | All boxes, 5 pieces     | Missing or wrong, or 5.13 not met     |
| CCM      | Step, from supplied frame and CCM coupons                                                | 5 and 5                 | Average outside 5.1                   |
| CCM      | Short resistance                                                                         | 2 coupons               | Either below 1,000 Ω·cm²              |
| CCM      | Cell voltage, new, test lab. For the first three lots of a product, add the 48 h CO hold | 1 piece                 | Outside 5.3, or 5.4                   |
| Seal     | Certificate, label, appearance at 5x                                                     | 5 pieces                | Missing or wrong, or 6.11 not met     |
| Seal     | Bead height at 8 places each, and base width                                             | 5 pieces                | Any reading outside 6.1               |
| Seal     | Closing force on straight beads from the lot                                             | 2 beads                 | Either above 4.9 N/mm                 |
| Seal     | Hardness                                                                                 | 1 slab                  | Outside 6.10                          |

#### 9. Supplier documents and changes

Kenilworth cannot check chemistry or long ageing. These come from the supplier or an independent lab, and a lot without them is rejected.

| **Item** | **With every lot**                                                                                                                                                    | **Once a year, independent lab or supplier's accredited lab**                                                   |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| GDL      | Press thickness at 0.72 and 1.32 MPa (average, spread, number of pieces), areal weight, PTFE content, statement to 4.6                                                | Sulfur and chlorine (4.5)                                                                                       |
| CCM      | Metal loading of each electrode, CCM and frame thickness, crossover, statement to 5.10                                                                                | Support cycling (5.5) and CO hold (5.4)                                                                         |
| Seal     | Hardness, compression set 22 h at 100 °C within 5 points of the approved value, cure batch and date, statement to 6.4, two straight beads and one slab from the batch | Set, volume change and extract (6.6 to 6.8), TR10, sulfur, zinc and silicon content against the approved sample |

Each lot also carries a certificate of conformance to MS-014 Rev D, with actual values. 'Conforms' alone is not enough.

Any change of material, process, tool or site needs Kenilworth's written agreement before shipment. Kenilworth decides which qualification tests are repeated. Supplier keeps lot records and retained samples for ten years.

#### 10. Packaging and storage

- GDL flat between interleaves with no silicone coating, microporous layer up, not more than 100 per pack. Do not roll or fold.

- Framed membranes in sealed bags at 35 to 60 % relative humidity, flat, in rigid boxes. Store at 15 to 25 °C. Use within 12 months of manufacture. Items -03A and -03B never in the same box.

- Seals flat, undusted, in clean polyethylene bags. No talc. Store dark, below 25 °C. Use within 5 years of cure.

- Each pack marked with Kenilworth item number, 'MS-014 Rev D', supplier lot, quantity and date of manufacture. One lot per pack.

#### 11. Item numbers

| **Item number** | **Description**                                        | **Per stack, with spare kit**     |
|-----------------|--------------------------------------------------------|-----------------------------------|
| KSR-2207-02     | GDL, cut. One number for every approved source         | 152                               |
| KSR-2207-03A    | Framed CCM, step 0.067                                 | 76 of the one the plates call for |
| KSR-2207-03B    | Framed CCM, step 0.092                                 |                                   |
| KSR-2207-05     | Seal, 0.615 bead. One number for every approved source | 76                                |

KSR-2207-03 is withdrawn. Seals and membranes made to Rev C shall be quarantined at Kenilworth and not used with Rev D parts.

#### 12. Kit selection and assembly (Kenilworth)

These rules make the limits above valid. They are not supplier requirements.

| **Rule**                 | **What to do**                                                                                                                                                                                                                                                                              |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **12.1 Frame choice**    | For each cell, add the anode land recess of one plate to the cathode land recess of the plate facing it, using measured averages. **Sum 0.302 to 0.312 mm: item -03A. Sum 0.277 to 0.287 mm: item -03B.** Any other sum: change the pairing. Do not build it. The lap count does not decide |
| **12.2 Mixed plates**    | A first-lap plate facing a second-lap plate normally falls between the bands and is not allowed. Each stack uses plates sorted so that every cell falls in a band                                                                                                                           |
| **12.3 Limits of cover** | Land recess not below 0.138 mm, groove depth 0.468 to 0.495 mm. Unlapped plates are not covered                                                                                                                                                                                             |
| **12.4 Lots**            | One GDL lot and one seal lot in a stack. Sources are not mixed inside a stack                                                                                                                                                                                                               |
| **12.5 GDL used once**   | When clamp force on a stack has been released, replace **every GDL and every seal** in it, not only those in the repaired cell. Between press pulls on a new build, do not release the load fully                                                                                           |
| **12.6 Closing**         | The cell is closed when a 0.02 mm feeler will not enter at eight places at 37.5 to 40.5 kN. Never press above 41 kN. If it does not close, take it apart and check rule 12.1                                                                                                                |

#### Annex A. Test methods

**A1 GDL thickness under load.** Press with 25 cm² flat platens, displacement read to 1 µm, machine stretch removed. Fresh coupon at room conditions. Load from zero through 0.05, 0.25, 0.50, 0.72, 1.00 and 1.32 MPa, 60 s at each, then read. One loading per coupon.

**A2 One-side resistance.** Fresh 25 cm² coupon between a coupon cut from reconditioned KS-75 plate on the GDL face, channels aligned, and a catalyst-coated film on the microporous face. Four-wire, 60 s at pressure. Take off plate and film bulk. Average of three. Suppliers without plate coupons may send samples to Kenilworth.

**A3 Locked-gap hold (Q1).** Three coupons set up as A2. First loading to 0.72 MPa, lock the gap, 80 °C, humid gas, 1,000 h. Read pressure at 0, 1, 10, 100, 500 and 1,000 h. Read resistance at the end without opening the gap. Retained pressure is the average at 1,000 h.

**A4 Step.** Frame coupons and CCM coupons, 50 × 50 mm, room conditions, between 25 cm² platens at 1.0 MPa. Stack five CCM coupons and divide by five. Step = average frame less average CCM.

**A5 Cell voltage and CO hold.** 50 cm² single cell, approved GDL on both sides, gap set to give 0.186 mm per GDL. Supplier's break-in. Voltage is the 30 min average at the rated point. For the CO hold, change to hydrogen with 10 ppm CO at the same stoichiometry 1.2, once through, 48 h at constant current, no air bleed, no pause. Loss is start voltage less the average of the last hour. Report hourly.

**A6 Start/stop and end of life (Q4).** Same cell. One cycle: open hydrogen, vent open 8 s, vent closed, load on at 20 s, hold 0.24 A/cm² for 2 min, load off, hydrogen closed, anode vent opened to air and left open, air blower off. Admit air at the anode outlet so that the front takes at least 60 s to cross the cell. Next start only when oxygen at the anode outlet is 19 % or more. No inert gas, no shunt resistor. Read voltage at the rated point on Grade D hydrogen at 0, 100, 200, 400, 800 and 1,310 cycles. Then run the CO hold of A5 at once. Result is the average of the last hour. Afterward report voltage after one normal stop and start on Grade D hydrogen. A control cell is run first to 400 cycles with the membrane now in service, to tie the rig to field results.

**A7 Short resistance.** 25 cm² CCM between two approved GDLs, dry nitrogen or air, 1.7 MPa, 0.5 V, read at 60 s.

**A8 Bead closing force.** Straight bead 100 mm long in a steel groove 1.60 mm wide and 0.468 mm deep, closed by a flat face onto the groove stop. Force at 30 min divided by length.

**A9 Aged leak (Q8).** Closed loop of bead, at least 0.3 m, in a groove 1.60 mm wide and 0.495 mm deep, closed on a face of frame film. Age 1,000 h at 90 °C closed. Leak test with hydrogen at 75 kPa gauge at 23 °C, then after 16 h at −29 °C, still cold. Helium may be used if the result is converted and the conversion shown.

#### Annex B. Supplier response sheet

Fill in for each product and return with the quotation. Give a number and the test condition. Write 'not tested' where that is so. State every deviation.

Supplier: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Product: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_

**GDL**

| **Clause**                      | **Limit**            | **Your value** | **Test condition, or date it will be available** |
|---------------------------------|----------------------|----------------|--------------------------------------------------|
| 4.1 Thickness at 0.72 MPa       | 0.1915 mm or more    |                |                                                  |
| 4.1 Thickness at 1.32 MPa       | 0.1805 mm or less    |                |                                                  |
| 4.1 Lot averages, last ten lots | All inside 4.1       |                |                                                  |
| 4.5 Sulfur / chlorine           | 50 ppm or less, each |                |                                                  |
| 4.6 Silicone                    | None                 |                |                                                  |

**Framed CCM**

| **Clause**                           | **Limit**                    | **Your value** | **Test condition, or date it will be available** |
|--------------------------------------|------------------------------|----------------|--------------------------------------------------|
| 5.1 CCM and frame thickness, A / B   | Step 0.067 / 0.092 ±0.004 mm |                |                                                  |
| 5.2 Growth when wet                  | 0.004 mm or less             |                |                                                  |
| 5.3 New voltage, air at 15 kPa       | 0.660 V or more              |                |                                                  |
| 5.4 CO loss, 48 h, stoichiometry 1.2 | 25 mV or less                |                |                                                  |
| 5.5 Support loss                     | 30 mV or less                |                |                                                  |
| 5.8 Crossover                        | 3 mA/cm² or less             |                |                                                  |
| 5.9 Humidity cycling                 | 10,000 cycles                |                |                                                  |
| 5.10 Adhesive type                   | No silicone                  |                |                                                  |
| 5.11 Metals and carbon type          | Declare                      |                |                                                  |

**Seal**

| **Clause**                     | **Limit**              | **Your value** | **Test condition, or date it will be available** |
|--------------------------------|------------------------|----------------|--------------------------------------------------|
| 6.1 Height and width tolerance | ±0.025 / ±0.05 mm      |                |                                                  |
| 6.2 Closing force at 0.468 mm  | 4.9 N/mm or less       |                |                                                  |
| 6.3 Bead section               | 0.68 mm² or less       |                |                                                  |
| 6.4 Polymer, cure, post-cure   | No silicone, no sulfur |                |                                                  |
| 6.5 TR10                       | −40 °C or lower        |                |                                                  |
| 6.6 Set, 1,000 h at 90 °C      | 25 % or less           |                |                                                  |
| 6.7 Volume change              | +3 % or less           |                |                                                  |
| 6.8 Water extract              | 5 µS/cm or less        |                |                                                  |
| 6.10 Hardness                  | Declare                |                |                                                  |
