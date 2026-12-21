# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 0231\_rotor\_material\_calcs.xlsx

[Open the file](output/0231_rotor_material_calcs.xlsx) · Excel workbook, 144 KB

**Sheet: Summary**

| KMS-4524 and KMS-1540 rotor materials: results side by side |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All numbers are live from the case sheets. Limits are in the first row of each table. Red = misses the limit. Cage loss and cost are targets; the rest are firm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| KMS-4524 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Cage loss (W) | Rotor temp (°C) | End ring yield / stress | Retaining ring yield / stress | Retaining ring fit left (mm) | Balance ring fit left (mm) | Core yield / stress | First bending (rpm) | Critical speed margin | Rotor mass (kg) | Material cost (\$) | Survives F-3? | Gap and stock OK? | Here for March? | Firm requirements |
| Limit | 620 | 170 | 1.25 | 1.25 | &gt; 0 | &gt; 0 | 1.25 | 28800 | 0.2 | 21.5 | 900 | PASS | PASS | info | MEETS ALL |
| RECOMMENDED, production (round) | 609.318 | 161.921 | 1.4199 | 1.9147 | 0.1016 | 0.0247 | 1.3523 | 29080.9 | 0.2117 | 21.4192 | 865.183 | PASS | PASS | NO | MEETS ALL |
| RECOMMENDED, March prototypes (plate) | 609.318 | 161.921 | 1.5086 | 1.9147 | 0.1016 | 0.0247 | 1.3523 | 29080.9 | 0.2117 | 21.4192 | 1145.76 | PASS | PASS | YES | MEETS ALL |
| Dylan BOM Rev B, mill values | 666.051 | 172.7 | 2.0991 | 1.9295 | 0.1056 | -0.1186 | 1.4254 | 28018.6 | 0.1674 | 21.3857 | 2022.13 | FAIL | PASS | YES | FAILS |
| Dylan BOM Rev B, as it leaves F-3 | 676.771 | 174.737 | 0.6812 | 1.9215 | 0.1056 | -0.1205 | 1.348 | 28018.6 | 0.1674 | 21.3857 | 2022.13 | FAIL | PASS | YES | FAILS |
| Recommended, ring left at 16 mm | 644.111 | 168.531 | 1.4199 | 1.9147 | 0.1016 | 0.0247 | 1.3523 | 29379.1 | 0.2241 | 20.9865 | 785.063 | PASS | PASS | NO | MEETS ALL |
| Recommended, A-286 retaining ring | 609.318 | 161.921 | 1.3481 | 1.6297 | 0.0965 | 0.0247 | 1.3523 | 28881.7 | 0.2034 | 21.7156 | 873.388 | PASS | PASS | NO | FAILS |
| Recommended, 4340 retaining ring | 609.318 | 161.921 | 1.5871 | 1.9725 | 0.1037 | 0.0247 | 1.3523 | 28886.8 | 0.2036 | 21.708 | 724.057 | PASS | PASS | NO | FAILS |
| Option B, C15715 LOX | 590.291 | 158.305 | 0.7896 | none | none | 0.0247 | 1.3523 | 29170 | 0.2154 | 21.2885 | 679.001 | PASS | FAIL | NO | FAILS |
| Option B, C15725 LOX | 594.727 | 159.148 | 0.9631 | none | none | 0.0247 | 1.3523 | 29174.8 | 0.2156 | 21.2816 | 724.584 | PASS | FAIL | NO | FAILS |
| Option B, C18150 as it leaves F-3 | 609.066 | 161.873 | 0.3535 | none | none | 0.0247 | 1.3523 | 29171.2 | 0.2155 | 21.2867 | 565.742 | FAIL | FAIL | YES | FAILS |
| Option B, C17510 as it leaves F-3 | 670.908 | 173.623 | 0.6192 | none | none | 0.0247 | 1.349 | 29181.9 | 0.2159 | 21.2712 | 768.875 | FAIL | FAIL | YES | FAILS |
| KMS-1540 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Cage loss (W) | Rotor temp (°C) | End ring yield / stress | Retaining ring yield / stress | Retaining ring fit left (mm) | Balance ring fit left (mm) | Core yield / stress | First bending (rpm) | Critical speed margin | Rotor mass (kg) | Material cost (\$) | Survives F-3? | Gap and stock OK? | Here for March? | Firm requirements |
| Limit | 300 | 155 | 1.25 | 1.25 | &gt; 0 | &gt; 0 | 1.25 | 48000 | 0.2 | 5 | 160 | PASS | PASS | info | MEETS ALL |
| RECOMMENDED, prototype and production | 290.851 | 150.907 | 1.2939 | none | none | 0.014 | 1.403 | 50559.1 | 0.264 | 4.5711 | 149.095 | PASS | PASS | YES | MEETS ALL |
| Dylan BOM Rev B, mill values | 326.626 | 163.785 | 2.1286 | 2.3152 | 0.0562 | -0.0467 | 1.464 | 50816.5 | 0.2704 | 4.5249 | 98.1105 | FAIL | PASS | YES | FAILS |
| Dylan BOM Rev B, as it leaves F-3 | 331.142 | 165.411 | 0.5647 | 2.3073 | 0.0562 | -0.0474 | 1.3932 | 50816.5 | 0.2704 | 4.5249 | 98.1105 | FAIL | PASS | YES | FAILS |
| Option A, C15715 LOX, 11 mm | 316.969 | 160.309 | 1.8401 | 2.2432 | 0.0547 | 0.014 | 1.398 | 50925.3 | 0.2731 | 4.5056 | 177.798 | PASS | PASS | YES | FAILS |
| Option A, C15715 LOX, 12 mm | 310.917 | 158.13 | 1.8585 | 2.2608 | 0.0547 | 0.014 | 1.4 | 50754.1 | 0.2689 | 4.536 | 183.931 | PASS | PASS | YES | FAILS |
| Option B, ring cut from plate | 290.851 | 150.907 | 1.15 | none | none | 0.014 | 1.403 | 50559.1 | 0.264 | 4.5711 | 678.105 | PASS | PASS | YES | FAILS |
| Option B, C15725 LOX | 292.577 | 151.528 | 1.5328 | none | none | 0.014 | 1.403 | 50566.2 | 0.2642 | 4.5698 | 156.727 | PASS | PASS | NO | MEETS ALL |
| Option B, C18150 as it leaves F-3 | 298.153 | 153.535 | 0.4781 | none | none | 0.014 | 1.403 | 50560.9 | 0.264 | 4.5708 | 121.217 | FAIL | PASS | YES | FAILS |
| Recommended, ring at 12 mm | 287.178 | 149.584 | 1.2939 | none | none | 0.014 | 1.403 | 50359 | 0.259 | 4.6075 | 153.435 | PASS | PASS | YES | MEETS ALL |
| Sheets: Orders, BOM\_proposed, Inputs (requirements, geometry, circuit), Materials (properties, prices), Calc\_ (each case, with drop-downs), Fits\_ (shrink fits), Ring\_options (ring materials compared), Checks\_estimates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Dylan BOM Rev B, mill values" uses data sheet strength for C18150 and M-19 as bought. "As it leaves F-3" uses their strength after the 815 °C braze, which is what DS-014 has to be checked against. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan losses here are a little below the circuit summary (682 W and 333 W) because the temperature coefficient is scaled to each alloy. Set the method switch on Inputs to 0 and the mill value row returns those numbers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| March column: every production round for the KMS-4524 ring is 22 weeks out, so the March rotors use the plate. Both forms are C15715 LOX. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mass follows the BOM method, which counts the bar ends inside the end rings twice. The true figure is lower; both are on the case sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Orders**

| Orders |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Prices, minimums and lead times from the December 11 quotes. Quantities are a proposal; change them in the yellow cells. Arrival = order date plus quoted weeks; dates that fall in the December 24 to January 3 shutdown really mean the week of January 4. |   |   |   |   |   |   |   |   |
| Order date |   | 2026-12-18 | Last day the quoted lead times hold |   |   |   |   |   |
| C15715 LOX plate, weight |   | 92.6 | lb, sold whole |   |   |   |   |   |
| KMS-4524 rings per plate |   | 10 | 4.75 in pitch both ways, 12 x 24 in |   |   |   |   |   |
| Material needed for prototype braze by |   | 2027-02-22 | ESTIMATE: two weeks before March 8 for cutting, turning and plating |   |   |   |   |   |
| Material needed for production braze by |   | 2027-06-07 | ESTIMATE: two weeks before June 21 |   |   |   |   |   |
| Item | Supplier and quote | Quantity (lb) | \$/lb | Cost (\$) | Lead (weeks) | Arrives | Days before need | What it covers |
| Order Friday, December 18, for the March prototypes |   |   |   |   |   |   |   |   |
| C10100 H04 profile bar, 62 mm² (KMS-4524) | Great Lakes, GL-26-1188 | 200 | 14.5 | 2900 | 7 | 2027-02-05 | 17 | 200 lb minimum makes 25 rotors: prototypes, a spare set and production into the fall |
| C10100 H04 profile bar, 26 mm² (KMS-1540) | Great Lakes, GL-26-1188 | 150 | 14.9 | 2235 | 7 | 2027-02-05 | 17 | 150 lb minimum makes 93 rotors |
| C15715 LOX plate, 1.0 x 12 x 24 in (KMS-4524 rings) | Midland, MCA-77431 | 92.6 | 32 | 2963.2 | 2 | 2027-01-01 | 52 | Whole plate, 10 rings: 4 for prototypes, 2 spare, 4 for the first June rotors. Ring cores are the braze coupons. Only plate in stock; hold ends December 21 |
| C15715 LOX round, 2.5 in, 2 bars x 24 in (KMS-1540 rings) | Midland, MCA-77430 | 75.7593 | 32 | 2424.3 | 1 | 2026-12-25 | 59 | Both stock bars, 76 rings: prototypes, coupons and about 30 production rotors. Hold ends December 21 |
| M-19, 0.35 mm, C-5 sheet | Norvik, NV-1106 | 500 | 2.45 | 1225 | 3 | 2027-01-08 | 45 | 500 lb minimum. Prototypes use about 110 lb; the rest goes to June production |
| Ti-6Al-4V AMS 4928, 4.75 in round | Stateline, ST-5093 | 16.7484 | 29 | 485.704 | 1 | 2026-12-25 | 59 | 6 retaining ring blanks: 4 for KMS-4524 prototypes, 2 spare |
| Ti-6Al-4V AMS 4928, 3.75 in round | Stateline, ST-5093 | 7.9335 | 29 | 230.07 | 1 | 2026-12-25 | 59 | 6 balance ring blanks, KMS-4524 |
| Ti-6Al-4V AMS 4928, 2.125 in round | Stateline, ST-5093 | 2.6816 | 29 | 77.7664 | 1 | 2026-12-25 | 59 | 8 balance ring blanks, KMS-1540 |
| 8620H round, 3.625 in, 3 pieces x 20.5 in | Blackhawk, BH-30455 | 180.005 | 1.55 | 279.008 | 0 | 2026-12-18 | 66 | 2 shafts plus 1 spare. Carburizing lead time is not quoted; Heather to get it |
| 8620H round, 2.25 in, 4 pieces x 13 in | Blackhawk, BH-30455 | 58.6358 | 1.55 | 90.8855 | 0 | 2026-12-18 | 66 | 3 shafts plus 1 spare |
| Total |   |   |   | 12910.9 |   |   |   |   |
| Order Friday, December 18, for June production |   |   |   |   |   |   |   |   |
| C15715 LOX round, 4.5 in (KMS-4524 rings) | Midland, MCA-77430 | 300 | 31 | 9300 | 22 | 2027-05-21 | 17 | 300 lb minimum, makes 29 rotors, about half a year. The only June item that cannot wait. Ask Midland for a no-cost cancel date after the braze trial (late January) |
| Total |   |   |   | 9300 |   |   |   |   |
| Total, all orders this week |   |   |   | 22210.9 |   |   |   |   |
| Order later | Quantity | Order by | Lead (weeks) |   |   | Arrives |   | Why then |
| Ti-6Al-4V and 8620H rounds for production | Monthly | 2027-04-30 | 1 |   |   | 2027-05-07 |   | Short lead. Date leaves about five weeks for shaft machining and carburizing (estimate) |
| C15715 LOX round, 2.5 in, restock | 250 lb | 2027-04-30 | 16 |   |   | 2027-08-20 |   | Stock bars cover about 30 production rotors, 11 weeks from June 21. Order once the prototypes have passed overspeed |
| M-19 C-5 sheet | 2,000 lb | 2027-05-28 | 3 |   |   | 2027-06-18 |   | The first 500 lb leaves about five weeks of production. 60 + 140 rotors a year need about 3,700 lb |
| C15715 LOX round, 4.5 in, second release | 300 lb | 2027-06-18 | 22 |   |   | 2027-11-19 |   | First 300 lb is used up around mid December 2027 |
| C10100 bar, 62 mm² | 200 lb or more | 2027-09-03 | 7 |   |   | 2027-10-22 |   | First 200 lb is used up around early November 2027 |
| C11000 on the shelf |   |   |   |   |   |   |   |   |
| Weight on hand (lb) |   | 900 |   |   |   |   |   |   |
| Book value (\$/lb) |   | 7.8 |   |   |   |   |   |   |
| Scrap credit (\$/lb) |   | 3.6 |   |   |   |   |   |   |
| Cash back (\$) |   | 3240 |   |   |   |   |   |   |
| Write-down (\$) |   | 3780 |   |   |   |   |   |   |

**Sheet: BOM\_proposed**

| Proposed rotor BOM, production quantities |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Linked to the first case on each case sheet. KMS-4524 prototype end rings are cut from 1 in plate instead of round; everything else is the same. |   |   |   |   |   |   |   |   |   |   |
| KMS-4524 |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Qty | Material and condition | Finished size (mm) | Blank | Blank wt, each (lb) | Finished mass, total (kg) | Price (\$/lb) | Ext. cost (\$) | Change from BOM Rev B |
| 1 | Shaft | 1 | 8620H, carburized 58-62 HRC | Dwg 4524-401 | 3.625 in dia x 20.5 in round | 60.0018 | 9.3 | 1.55 | 93.0028 | Was maraging C300 |
| 2 | Core laminations | 1 | M-19 C-5 coating, 0.35 mm sheet | Unchanged | 125 mm square sheets | 43.4 | 6.75 | 2.45 | 106.33 | Coating was C-3 |
| 3 | Cage bar | 28 | C10100 H04, 62 mm² bar | 62 mm² x 210 long | Drawn profile bar, cut to 215 mm, 8% scrap | 0.2837 | 3.2592 | 14.5 | 115.2 | Was C11000. Length was 202 mm |
| 4 | End ring | 2 | C15715 LOX, 4.5 in round | OD 106, ID 84, length 20 | 4.5 in dia round x 25 mm | 5.0332 | 1.1687 | 31 | 312.06 | Was C18150. Length was 16 mm |
| 5 | Retaining ring | 2 | Ti-6Al-4V annealed, AMS 4928 | OD 118, ID 106, length 20 | 4.75 in dia round x 25 mm | 2.7914 | 0.3741 | 29 | 161.901 | Was 4340. Length was 16 mm |
| 6 | Balance ring | 2 | Ti-6Al-4V annealed, AMS 4928 | OD 92, ID 70, length 14 | 3.75 in dia round x 19 mm | 1.3222 | 0.3472 | 29 | 76.69 | Was 7075-T651 |
| 7 | Filler metal | a/r | BAg-8 foil and wire | per PR-207 | - | - | - | - | - | None |
| 8 | Balance screws, pins | a/r | Stock | - | - | - | 0.22 | - | - | None |
|   | Total |   |   |   |   |   | 21.4192 |   | 865.183 |   |
| KMS-1540 |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Qty | Material and condition | Finished size (mm) | Blank | Blank wt, each (lb) | Finished mass, total (kg) | Price (\$/lb) | Ext. cost (\$) | Change from BOM Rev B |
| 1 | Shaft | 1 | 8620H, carburized 58-62 HRC | Dwg 1540-401 | 2.25 in dia x 13 in round | 14.6589 | 2.45 | 1.55 | 22.7214 | None |
| 2 | Core laminations | 1 | M-19 C-5 coating, 0.35 mm sheet | Unchanged | 68 mm square sheets | 7.9 | 1.04 | 2.45 | 19.355 | Coating was C-3 |
| 3 | Cage bar | 22 | C10100 H04, 26 mm² bar | 26 mm² x 127 long | Drawn profile bar, cut to 132 mm, 8% scrap | 0.0731 | 0.6494 | 14.9 | 23.947 | Was C11000. No step at the ends |
| 4 | End ring | 2 | C15715 LOX, 2.5 in round | OD 61, ID 43, length 11 | 2.5 in dia round x 16 mm | 0.9942 | 0.2879 | 32 | 63.6299 | Was C18150, Option A. Now full section (Option B) |
| 5 | Retaining ring | 0 | Deleted | - | - | 0 | 0 | - | 0 | Was 4340 |
| 6 | Balance ring | 2 | Ti-6Al-4V annealed, AMS 4928 | OD 50, ID 36, length 10 | 2.125 in dia round x 15 mm | 0.3352 | 0.0838 | 29 | 19.4416 | Was 7075-T651 |
| 7 | Filler metal | a/r | BAg-8 foil and wire | per PR-207 | - | - | - | - | - | None |
| 8 | Balance screws, pins | a/r | Stock | - | - | - | 0.06 | - | - | None |
|   | Total |   |   |   |   |   | 4.5711 |   | 149.095 |   |

**Sheet: Inputs**

| Inputs common to every case |   |   |   |   |
|---|---|---|---|---|
| Blue on yellow = input you can change. Orange = estimate, not in the project folder. Everything else in the workbook is formula. |   |   |   |   |
| Quantity | Unit | KMS-4524 | KMS-1540 | Source |
| Requirements |   |   |   |   |
| R1 maximum rotor temperature | °C | 170 | 155 | PRD-0231 Rev B, R1, firm |
| R2 cage loss target | W | 620 | 300 | PRD-0231 Rev B, R2, target |
| R5 rotor assembly mass, max | kg | 21.5 | 5 | PRD-0231 Rev B, R5, firm |
| R6 material cost target | \$/rotor | 900 | 160 | PRD-0231 Rev B, R6, target |
| Required yield margin at overspeed | - | 1.25 | 1.25 | DS-014 3.1 |
| Overspeed factor | - | 1.2 | 1.2 | DS-014 2.2 |
| Required critical speed margin | - | 0.2 | 0.2 | DS-014 5.1 |
| Maximum speed | rpm | 24000 | 40000 | PRD-0231 Rev B, section 2 |
| Overspeed | rpm | 28800 | 48000 | Calculated |
| Cage circuit |   |   |   |   |
| Number of bars | - | 28 | 22 | Rotor circuit summary, Inputs |
| Pole pairs | - | 2 | 2 | Rotor circuit summary |
| Bar current, rms | A | 500 | 335 | Rotor circuit summary. Set by torque |
| Bar section | mm² | 62 | 26 | Rotor circuit summary, released |
| Core length (bar length carrying current) | mm | 170 | 105 | Rotor circuit summary, released |
| End ring current, rms | A | 1123.49 | 594.535 | Ib / (2 sin(pi p / N)) |
| Other rotor losses | W | 85 | 45 | Rotor circuit summary |
| Thermal resistance, rotor to coolant | K/W | 0.19 | 0.36 | Rotor circuit summary. Scaled from the KMS-2218 thermocouple test |
| Coolant temperature | °C | 30 | 30 | Rotor circuit summary |
| Resistivity at 100% IACS, 20 °C | µΩ·cm | 1.7241 | 1.7241 | Rotor circuit summary |
| Temperature coefficient of pure copper | 1/°C | 0.0039 | 0.0039 | Rotor circuit summary |
| Coefficient method: 1 = scaled with alloy % IACS, 0 = same for all alloys | - | 1 | 1 | Use 1. The resistivity added by alloying does not change with temperature, so a lower conductivity alloy has a lower coefficient. 0 repeats the method in the circuit summary. |
| Geometry (drawing 0231-400 Rev B) |   |   |   |   |
| Core OD = retaining ring OD = Option B end ring OD | mm | 118 | 61 | Drawing |
| End ring OD under the retaining ring (Option A) | mm | 106 | 53.6 | Drawing |
| End ring bore | mm | 84 | 43 | Drawing |
| Shaft OD at core and balance rings | mm | 70 | 36 | Drawing |
| Shaft bore | mm | 40 | 18 | ESTIMATE, scaled off the half section (drawing is not to scale). Dylan to confirm from 4524-401 and 1540-401. Any bore from 0 to 50 mm (4524) or 0 to 24 mm (1540) leaves the balance ring result passing. |
| Balance ring OD | mm | 92 | 50 | Drawing |
| Balance ring length | mm | 14 | 10 | Drawing |
| End ring length on drawing | mm | 16 | 11 | Drawing |
| Gap, end ring to balance ring, on drawing | mm | 8 | 5 | Drawing |
| Gap to keep | mm | 4 | 4 | Drawing note 5 |
| Retaining ring fit, smallest (on diameter) | mm | 0.1 | 0.055 | Drawing. Fixed, tooling is cut |
| Retaining ring fit, largest | mm | 0.13 | 0.075 | Drawing |
| Balance ring fit, smallest | mm | 0.06 | 0.03 | Drawing. Fixed, tooling is cut |
| Balance ring fit, largest | mm | 0.085 | 0.045 | Drawing |
| Core stress and critical speed (DN-0231-3) |   |   |   |   |
| Peak von Mises at slot bridge, at maximum speed | MPa | 152 | 148 | DN-0231-3 section 2. Run at maximum speed, so it is multiplied by overspeed factor squared here |
| First bending speed in the beam model | rpm | 29300 | 50400 | DN-0231-3 section 1. Model used 205 GPa, 7.85 g/cm³ |
| Modulus in that model | GPa | 205 | 205 | DN-0231-3 |
| Total rotor mass in that model | kg | 21.1 | 4.6 | DN-0231-3 |
| Shaft mass in that model, at 7.85 g/cm³ | kg | 9.3 | 2.45 | DN-0231-3 |
| Masses and blanks (rotor BOM Rev B) |   |   |   |   |
| Core mass, M-19 at 7.65 g/cm³ | kg | 6.75 | 1.04 | BOM item 2 |
| Balance screws and pins | kg | 0.22 | 0.06 | BOM item 8 |
| Core sheet weight per rotor | lb | 43.4 | 7.9 | BOM item 2 |
| Shaft blank diameter | in | 3.625 | 2.25 | BOM item 1 |
| Shaft blank length | in | 20.5 | 13 | BOM item 1 |
| Retaining ring blank diameter | in | 4.75 | 2.5 | BOM item 5 |
| Balance ring blank diameter | in | 3.75 | 2.125 | BOM item 6 |
| Blank allowance, kerf plus facing | mm | 5 | 5 | BOM note |
| Bar scrap factor | - | 1.08 | 1.08 | BOM item 3, 8% |

**Sheet: Materials**

| Material data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Minimum values from the two data files; prices and lead times from the December 11 quotes. Orange = estimate. Names in column A feed the drop-down lists on the case sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Material, condition and form | Used for | Density (g/cm³) | Modulus (GPa) | Poisson | CTE 20-200 °C (1e-6/°C) | % IACS at 20 °C | Yield 20 °C (MPa) | Yield 150 °C (MPa) | Yield 200 °C (MPa) | Stock size (in; 0 = plate) | Price (\$/lb) | Lead (weeks) | OK through F-3 braze? | Reason or source |
| 8620H, carburized 58-62 HRC | Shaft | 7.85 | 205 | 0.29 | 11.9 |   | 690 | 650 | 620 |   | 1.55 | 0 | n/a | Fitted after braze. Core yield shown; case 0.9 to 1.2 mm deep |
| Maraging C300, aged | Shaft | 8.1 | 190 | 0.3 | 10.1 |   | 1930 | 1790 | 1740 |   | 27 | 4 | n/a | Fitted after braze. Core 52-54 HRC; only a 0.1 mm nitrided layer reaches 58 HRC |
| M-19 C-3, as delivered | Core | 7.65 | 200 | 0.29 | 12 |   | 358 | 312 | 312 |   | 2.35 | 1 | NO | As-delivered yield does not apply after the braze, and C-3 is an organic coating that burns off at 815 °C. 200 °C value not given, 150 °C value used |
| M-19 C-3, after F-3 | Core | 7.65 | 200 | 0.29 | 12 |   | 345 | 300 | 290 |   | 2.35 | 1 | NO | Steel is fine. C-3 is an organic coating that burns off at 815 °C (ASTM A976 coating class; not stated in the data file) |
| M-19 C-5, after F-3 | Core | 7.65 | 200 | 0.29 | 12 |   | 345 | 300 | 290 |   | 2.45 | 3 | OK | Yield after 1 h at 815 °C, Norvik. C-5 is an inorganic type coating; confirm at 815 °C in the braze trial |
| NK-560 HS, as delivered | Core | 7.65 | 200 | 0.29 | 12 |   | 560 | 505 | 505 |   | 6.4 | 10 | NO | 560 MPa comes from an unrecrystallized structure (final anneal 620 °C). The braze is 815 °C. 200 °C value not given |
| NK-560 HS, after F-3 (est.) | Core | 7.65 | 200 | 0.29 | 12 |   | 345 | 300 | 290 |   | 6.4 | 10 | UNTESTED | ESTIMATE: recrystallized 3.2% Si steel, taken equal to M-19 after braze. Norvik has not tested it |
| C10100 H04, 62 mm² bar | Bar | 8.94 | 117 | 0.34 | 17 | 101 | 69 | 62 | 58 |   | 14.5 | 7 | OK | Oxygen free. Braze anneals it, so O60 yield is shown. Bars sit in slots and do not rely on yield |
| C10100 H04, 26 mm² bar | Bar | 8.94 | 117 | 0.34 | 17 | 101 | 69 | 62 | 58 |   | 14.9 | 7 | OK | As above |
| C11000 H04, 62 mm² bar | Bar | 8.94 | 117 | 0.34 | 17 | 100 | 69 | 62 | 58 |   | 7.8 | 0 | NO | Contains 0.02 to 0.04% oxygen. Hydrogen in the F-3 atmosphere reacts with the oxide to form steam and opens the grain boundaries. O60 yield from C10100 row |
| C11000 H04, 26 mm² bar | Bar | 8.94 | 117 | 0.34 | 17 | 100 | 69 | 62 | 58 |   | 9.1 | 3 | NO | As above. Redraw price from quote line 4; BOM Rev B used \$7.80 |
| C18150 TH04, 4.5 in round, mill values | End ring | 8.89 | 128 | 0.34 | 17 | 80 | 310 | 285 | 272 | 4.5 | 19 | 1 | NO | Mill values, before braze. Minimum is 310 MPa over 2.5 in, not 380 |
| C18150 TH04, 2.5 in round, mill values | End ring | 8.89 | 128 | 0.34 | 17 | 80 | 380 | 345 | 330 | 2.5 | 18 | 1 | NO | Mill values, before braze |
| C18150, 4.5 in, after F-3 (est.) | End ring | 8.89 | 128 | 0.34 | 17 | 74 | 101 | 93 | 89 | 4.5 | 19 | 1 | NO | ESTIMATE: lowest yield (T8) and conductivity next to the joint in TR-23-041; hot values scaled by the mill ratio. 815 °C is 315 °C over its softening point and F-3 has no quench |
| C18150, 2.5 in, after F-3 (est.) | End ring | 8.89 | 128 | 0.34 | 17 | 74 | 101 | 92 | 88 | 2.5 | 18 | 1 | NO | ESTIMATE, as above |
| C17510, 4.5 in, after F-3 (est.) | End ring | 8.8 | 132 | 0.3 | 17.6 | 45 | 170 | 160 | 155 | 4.5 | 41 | 3 | NO | ESTIMATE: annealed condition. Aged at 480 °C, so 815 °C removes its strength. Also contains beryllium |
| C15715 LOX, 4.5 in round | End ring | 8.9 | 130 | 0.34 | 16.6 | 92 | 240 | 210 | 196 | 4.5 | 31 | 22 | OK | Dispersion strengthened. Minimums hold after 1 h at 900 °C (CU-26 section 3). Low oxygen grade, so no hydrogen damage |
| C15715 LOX, 2.5 in round | End ring | 8.9 | 130 | 0.34 | 16.6 | 92 | 290 | 250 | 232 | 2.5 | 32 | 1 | OK | Dispersion strengthened. Minimums hold after 1 h at 900 °C (CU-26 section 3). Low oxygen grade, so no hydrogen damage. Stock is 2 bars x 24 in; restock 16 weeks, 250 lb |
| C15715 LOX, 1 in plate | End ring | 8.9 | 130 | 0.34 | 16.6 | 92 | 255 | 222 | 208 | 0 | 32 | 2 | OK | Dispersion strengthened. Minimums hold after 1 h at 900 °C (CU-26 section 3). Low oxygen grade, so no hydrogen damage. 10 rings per plate at 4.75 in pitch. In-plane yield |
| C15715 (not LOX), 4.5 in round | End ring | 8.9 | 130 | 0.34 | 16.6 | 92 | 240 | 210 | 196 | 4.5 | 28 | 1 | NO | Free oxygen up to 0.04%, same as C11000. Same hydrogen damage in F-3. The strength table does not show this |
| C15725 LOX, 4.5 in round | End ring | 8.86 | 130 | 0.34 | 16.6 | 87 | 290 | 255 | 238 | 4.5 | 36 | 22 | OK | Dispersion strengthened. Minimums hold after 1 h at 900 °C (CU-26 section 3). Low oxygen grade, so no hydrogen damage. 300 lb per size |
| C15725 LOX, 2.5 in round | End ring | 8.86 | 130 | 0.34 | 16.6 | 87 | 340 | 295 | 272 | 2.5 | 36 | 22 | OK | Dispersion strengthened. Minimums hold after 1 h at 900 °C (CU-26 section 3). Low oxygen grade, so no hydrogen damage. 300 lb per size |
| C15760 LOX, 2.5 in round | End ring | 8.81 | 130 | 0.34 | 16.6 | 78 | 400 | 350 | 325 | 2.5 | 52 | 26 | OK | Dispersion strengthened. Minimums hold after 1 h at 900 °C (CU-26 section 3). Low oxygen grade, so no hydrogen damage. Not made over 2.5 in, so it cannot make a KMS-4524 ring |
| 4340 Q&amp;T 38-42 HRC | Outer ring | 7.85 | 205 | 0.29 | 12.3 |   | 1030 | 940 | 900 |   | 2.1 | 0 | n/a | Fitted after braze. Magnetic |
| A-286, AMS 5732 | Outer ring | 7.94 | 201 | 0.31 | 16.8 |   | 655 | 630 | 620 |   | 17 | 3 | n/a | Fitted after braze. Non-magnetic |
| 18Mn-18Cr-N, cold expanded | Outer ring | 7.85 | 200 | 0.29 | 16.5 |   | 1070 | 930 | 880 |   | 24 | 30 | n/a | 500 lb per size, 30 weeks |
| Alloy 718, AMS 5663 | Outer ring | 8.19 | 200 | 0.29 | 13.2 |   | 1034 | 980 | 965 |   | 34 | 2 | n/a | Fitted after braze. Non-magnetic |
| Ti-6Al-4V annealed, AMS 4928 | Outer ring | 4.43 | 114 | 0.33 | 8.9 |   | 828 | 650 | 600 |   | 29 | 1 | n/a | Fitted after braze. Non-magnetic. Must never go through F-3 (hydrogen pick-up) |
| 304, annealed | Outer ring | 8 | 193 | 0.29 | 17.2 |   | 205 | 155 | 145 |   | 2.6 | 0 | n/a | Fitted after braze |
| 7075-T651 | Outer ring | 2.81 | 71.7 | 0.33 | 23.6 |   | 440 | 345 | 180 |   | 6.5 | 0 | n/a | Hot yield is after 0.5 h only; it keeps dropping over 20,000 h. \$6.80 in 2.125 in |
| M-19 core with bars, smeared (est.) | Estimate | 7.79 | 200 | 0.29 | 12 |   | 345 | 300 | 290 |   | 0 | 0 | n/a | ESTIMATE: plain ring with the bar weight spread over it. Used only for the core to shaft fit check |
| Estimated for costing only: C15715 LOX and C15725 LOX are not quoted in a round large enough for a KMS-4524 Option B ring (OD 118 mm needs 4.75 in). Those cases are priced as 4.75 in round at the 4.5 in price. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc\_4524**

| KMS-4524: every case side by side |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a material with the drop-down, or the option (A or B) and ring length. Everything below, and the Summary, follows. PASS/FAIL is against PRD-0231 Rev B and DS-014 Rev D. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Unit | RECOMMENDED, production (round) | RECOMMENDED, March prototypes (plate) | Dylan BOM Rev B, mill values | Dylan BOM Rev B, as it leaves F-3 | Recommended, ring left at 16 mm | Recommended, A-286 retaining ring | Recommended, 4340 retaining ring | Option B, C15715 LOX | Option B, C15725 LOX | Option B, C18150 as it leaves F-3 | Option B, C17510 as it leaves F-3 |
| Choices |   |   |   |   |   |   |   |   |   |   |   |   |
| End ring option | A/B | A | A | A | A | A | A | A | B | B | B | B |
| End ring length | mm | 20 | 20 | 16 | 16 | 16 | 20 | 20 | 16 | 16 | 16 | 16 |
| Shaft |   | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | Maraging C300, aged | Maraging C300, aged | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC |
| Core laminations |   | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-3, as delivered | M-19 C-3, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 |
| Bars |   | C10100 H04, 62 mm² bar | C10100 H04, 62 mm² bar | C11000 H04, 62 mm² bar | C11000 H04, 62 mm² bar | C10100 H04, 62 mm² bar | C10100 H04, 62 mm² bar | C10100 H04, 62 mm² bar | C10100 H04, 62 mm² bar | C10100 H04, 62 mm² bar | C10100 H04, 62 mm² bar | C10100 H04, 62 mm² bar |
| End rings |   | C15715 LOX, 4.5 in round | C15715 LOX, 1 in plate | C18150 TH04, 4.5 in round, mill values | C18150, 4.5 in, after F-3 (est.) | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15725 LOX, 4.5 in round | C18150, 4.5 in, after F-3 (est.) | C17510, 4.5 in, after F-3 (est.) |
| Retaining rings (ignored in Option B) |   | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | 4340 Q&amp;T 38-42 HRC | 4340 Q&amp;T 38-42 HRC | Ti-6Al-4V annealed, AMS 4928 | A-286, AMS 5732 | 4340 Q&amp;T 38-42 HRC | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 |
| Balance rings |   | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | 7075-T651 | 7075-T651 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 |
| Cage loss and rotor temperature (R1, R2) |   |   |   |   |   |   |   |   |   |   |   |   |
| Copper ring OD | mm | 106 | 106 | 106 | 106 | 106 | 106 | 106 | 118 | 118 | 118 | 118 |
| Gap left to balance ring | mm | 4 | 4 | 8 | 8 | 8 | 4 | 4 | 8 | 8 | 8 | 8 |
| Copper ring section | mm² | 220 | 220 | 176 | 176 | 176 | 220 | 220 | 272 | 272 | 272 | 272 |
| Bars: temperature coefficient at 20 °C | 1/°C | 0.004 | 0.004 | 0.0039 | 0.0039 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 |
| End rings: temperature coefficient at 20 °C | 1/°C | 0.0036 | 0.0036 | 0.0031 | 0.0029 | 0.0036 | 0.0036 | 0.0036 | 0.0036 | 0.0034 | 0.0029 | 0.0018 |
| Bar loss at 20 °C | W | 327.64 | 327.64 | 330.916 | 330.916 | 327.64 | 327.64 | 327.64 | 327.64 | 327.64 | 327.64 | 327.64 |
| End ring loss at 20 °C, both rings | W | 64.1791 | 64.1791 | 92.2575 | 99.7378 | 80.2239 | 64.1791 | 64.1791 | 55.1881 | 58.3598 | 68.6122 | 112.829 |
| Rotor temperature | °C | 161.921 | 161.921 | 172.7 | 174.737 | 168.531 | 161.921 | 161.921 | 158.305 | 159.148 | 161.873 | 173.623 |
| Bar loss, hot | W | 512.207 | 512.207 | 529.502 | 532.151 | 520.804 | 512.207 | 512.207 | 507.505 | 508.602 | 512.145 | 527.426 |
| End ring loss, hot, both rings | W | 97.1112 | 97.1112 | 136.549 | 144.62 | 123.306 | 97.1112 | 97.1112 | 82.7852 | 86.1251 | 96.9212 | 143.482 |
| Cage loss, hot | W | 609.318 | 609.318 | 666.051 | 676.771 | 644.111 | 609.318 | 609.318 | 590.291 | 594.727 | 609.066 | 670.908 |
| Temperature used for hot strength checks | °C | 170 | 170 | 172.7 | 174.737 | 170 | 170 | 170 | 170 | 170 | 170 | 173.623 |
| End ring stress at overspeed (R3) |   |   |   |   |   |   |   |   |   |   |   |   |
| Hoop stress at bore as a plain ring | MPa | 213.438 | 213.438 | 213.198 | 213.198 | 213.438 | 213.438 | 213.438 | 258.863 | 257.699 | 258.572 | 254.58 |
| End ring yield at 20 °C | MPa | 240 | 255 | 310 | 101 | 240 | 240 | 240 | 240 | 290 | 101 | 170 |
| End ring yield at hot check temperature | MPa | 204.4 | 216.4 | 279.098 | 91.0211 | 204.4 | 204.4 | 204.4 | 204.4 | 248.2 | 91.4 | 157.638 |
| End ring yield / stress, lowest of cold and hot, rest and overspeed | - | 1.4199 | 1.5086 | 2.0991 | 0.6812 | 1.4199 | 1.3481 | 1.5871 | 0.7896 | 0.9631 | 0.3535 | 0.6192 |
| Retaining ring yield / stress, lowest | - | 1.9147 | 1.9147 | 1.9295 | 1.9215 | 1.9147 | 1.6297 | 1.9725 | none | none | none | none |
| Retaining ring: smallest interference at overspeed | mm | 0.1016 | 0.1016 | 0.1056 | 0.1056 | 0.1016 | 0.0965 | 0.1037 | none | none | none | none |
| Balance rings on shaft (R3, DS-014 4.3) |   |   |   |   |   |   |   |   |   |   |   |   |
| Balance ring yield / stress, lowest | - | 3.5373 | 3.5373 | 4.8028 | 4.8028 | 3.5373 | 3.5373 | 3.5373 | 3.5373 | 3.5373 | 3.5373 | 3.4988 |
| Balance ring: smallest interference at overspeed | mm | 0.0247 | 0.0247 | -0.1186 | -0.1205 | 0.0247 | 0.0247 | 0.0247 | 0.0247 | 0.0247 | 0.0247 | 0.0247 |
| Assembly clearance, ring at 200 °C, largest fit (PR-207 op 110) | mm | 0.0271 | 0.0271 | 0.2124 | 0.2124 | 0.0271 | 0.0271 | 0.0271 | 0.0271 | 0.0271 | 0.0271 | 0.0271 |
| Assembly clearance, ring at 300 °C, largest fit | mm | 0.0894 | 0.0894 | 0.3776 | 0.3776 | 0.0894 | 0.0894 | 0.0894 | 0.0894 | 0.0894 | 0.0894 | 0.0894 |
| Core laminations (R3) |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak von Mises at overspeed | MPa | 218.88 | 218.88 | 218.88 | 218.88 | 218.88 | 218.88 | 218.88 | 218.88 | 218.88 | 218.88 | 218.88 |
| Core yield / stress, lowest of cold and hot | - | 1.3523 | 1.3523 | 1.4254 | 1.348 | 1.3523 | 1.3523 | 1.3523 | 1.3523 | 1.3523 | 1.3523 | 1.349 |
| Rotor mass (R5), finished |   |   |   |   |   |   |   |   |   |   |   |   |
| Shaft | kg | 9.3 | 9.3 | 9.5962 | 9.5962 | 9.3 | 9.3 | 9.3 | 9.3 | 9.3 | 9.3 | 9.3 |
| Core | kg | 6.75 | 6.75 | 6.75 | 6.75 | 6.75 | 6.75 | 6.75 | 6.75 | 6.75 | 6.75 | 6.75 |
| Bars, full length through both rings | kg | 3.2592 | 3.2592 | 3.135 | 3.135 | 3.135 | 3.2592 | 3.2592 | 3.135 | 3.135 | 3.135 | 3.135 |
| End rings, both | kg | 1.1687 | 1.1687 | 0.9339 | 0.9339 | 0.935 | 1.1687 | 1.1687 | 1.5362 | 1.5293 | 1.5345 | 1.519 |
| Retaining rings, both | kg | 0.3741 | 0.3741 | 0.5303 | 0.5303 | 0.2993 | 0.6705 | 0.6629 | 0 | 0 | 0 | 0 |
| Balance rings, both | kg | 0.3472 | 0.3472 | 0.2202 | 0.2202 | 0.3472 | 0.3472 | 0.3472 | 0.3472 | 0.3472 | 0.3472 | 0.3472 |
| Balance screws and pins | kg | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 |
| Rotor assembly mass, BOM method (used for R5) | kg | 21.4192 | 21.4192 | 21.3857 | 21.3857 | 20.9865 | 21.7156 | 21.708 | 21.2885 | 21.2816 | 21.2867 | 21.2712 |
| For information: mass with bar ends counted once | kg | 20.7984 | 20.7984 | 20.889 | 20.889 | 20.4898 | 21.0948 | 21.0872 | 20.7918 | 20.7849 | 20.7901 | 20.7746 |
| First bending critical speed (R4) |   |   |   |   |   |   |   |   |   |   |   |   |
| First bending critical speed | rpm | 29080.9 | 29080.9 | 28018.6 | 28018.6 | 29379.1 | 28881.7 | 28886.8 | 29170 | 29174.8 | 29171.2 | 29181.9 |
| Margin over maximum speed | - | 0.2117 | 0.2117 | 0.1674 | 0.1674 | 0.2241 | 0.2034 | 0.2036 | 0.2154 | 0.2156 | 0.2155 | 0.2159 |
| Material cost per rotor (R6) |   |   |   |   |   |   |   |   |   |   |   |   |
| Shaft | \$ | 93.0028 | 93.0028 | 1671.64 | 1671.64 | 93.0028 | 93.0028 | 93.0028 | 93.0028 | 93.0028 | 93.0028 | 93.0028 |
| Core laminations | \$ | 106.33 | 106.33 | 101.99 | 101.99 | 106.33 | 106.33 | 106.33 | 106.33 | 106.33 | 106.33 | 106.33 |
| Bars, blank weight per rotor | lb | 7.9448 | 7.9448 | 7.6492 | 7.6492 | 7.6492 | 7.9448 | 7.9448 | 7.6492 | 7.6492 | 7.6492 | 7.6492 |
| Bars | \$ | 115.2 | 115.2 | 59.6636 | 59.6636 | 110.913 | 115.2 | 115.2 | 110.913 | 110.913 | 110.913 | 110.913 |
| End ring stock diameter (0 = plate) | in | 4.5 | 0 | 4.5 | 4.5 | 4.5 | 4.5 | 4.5 | 4.75 | 4.75 | 4.75 | 4.75 |
| End ring, blank weight each | lb | 5.0332 | 9.26 | 4.2232 | 4.2232 | 4.2279 | 5.0332 | 5.0332 | 4.7107 | 4.6896 | 4.7054 | 4.6578 |

… (20 more rows in the original file)

**Sheet: Fits\_4524**

| KMS-4524: shrink fits, DS-014 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two rotating rings with a common pressure. Columns match the case sheet, so change materials there. Room temperature modulus is used throughout. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Unit | RECOMMENDED, production (round) | RECOMMENDED, March prototypes (plate) | Dylan BOM Rev B, mill values | Dylan BOM Rev B, as it leaves F-3 | Recommended, ring left at 16 mm | Recommended, A-286 retaining ring | Recommended, 4340 retaining ring | Option B, C15715 LOX | Option B, C15725 LOX | Option B, C18150 as it leaves F-3 | Option B, C17510 as it leaves F-3 |
| Retaining ring (outer) on end ring (inner) |   |   |   |   |   |   |   |   |   |   |   |   |
| Inner part |   | C15715 LOX, 4.5 in round | C15715 LOX, 1 in plate | C18150 TH04, 4.5 in round, mill values | C18150, 4.5 in, after F-3 (est.) | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15725 LOX, 4.5 in round | C18150, 4.5 in, after F-3 (est.) | C17510, 4.5 in, after F-3 (est.) |
| Outer part |   | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | 4340 Q&amp;T 38-42 HRC | 4340 Q&amp;T 38-42 HRC | Ti-6Al-4V annealed, AMS 4928 | A-286, AMS 5732 | 4340 Q&amp;T 38-42 HRC | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 |
| Inner radius of inner part | mm | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 42 | 42 |
| Fit radius | mm | 53 | 53 | 53 | 53 | 53 | 53 | 53 | 53 | 53 | 53 | 53 |
| Outer radius of outer part | mm | 59 | 59 | 59 | 59 | 59 | 59 | 59 | 59 | 59 | 59 | 59 |
| Smallest fit on diameter | mm | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 |
| Largest fit on diameter | mm | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |
| Hot check temperature | °C | 170 | 170 | 172.7 | 174.737 | 170 | 170 | 170 | 170 | 170 | 170 | 173.623 |
| Overspeed | rad/s | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 |
| Density, inner | g/cm³ | 8.9 | 8.9 | 8.89 | 8.89 | 8.9 | 8.9 | 8.9 | - | - | - | - |
| Modulus, inner | GPa | 130 | 130 | 128 | 128 | 130 | 130 | 130 | - | - | - | - |
| Poisson, inner | - | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | - | - | - | - |
| CTE, inner | 1e-6/°C | 16.6 | 16.6 | 17 | 17 | 16.6 | 16.6 | 16.6 | - | - | - | - |
| Yield at 20 °C, inner | MPa | 240 | 255 | 310 | 101 | 240 | 240 | 240 | - | - | - | - |
| Yield at hot temperature, inner | MPa | 204.4 | 216.4 | 279.098 | 91.0211 | 204.4 | 204.4 | 204.4 | - | - | - | - |
| Density, outer | g/cm³ | 4.43 | 4.43 | 7.85 | 7.85 | 4.43 | 7.94 | 7.85 | - | - | - | - |
| Modulus, outer | GPa | 114 | 114 | 205 | 205 | 114 | 201 | 205 | - | - | - | - |
| Poisson, outer | - | 0.33 | 0.33 | 0.29 | 0.29 | 0.33 | 0.31 | 0.29 | - | - | - | - |
| CTE, outer | 1e-6/°C | 8.9 | 8.9 | 12.3 | 12.3 | 8.9 | 16.8 | 12.3 | - | - | - | - |
| Yield at 20 °C, outer | MPa | 828 | 828 | 1030 | 1030 | 828 | 655 | 1030 | - | - | - | - |
| Yield at hot temperature, outer | MPa | 630 | 630 | 921.84 | 920.211 | 630 | 626 | 924 | - | - | - | - |
| Growth from overspeed, inner part at fit (radius) | mm | 0.0639 | 0.0639 | 0.0648 | 0.0648 | 0.0639 | 0.0639 | 0.0639 | - | - | - | - |
| Growth from overspeed, outer part at fit (radius) | mm | 0.0631 | 0.0631 | 0.0621 | 0.0621 | 0.0631 | 0.0641 | 0.0621 | - | - | - | - |
| Interference per unit pressure (diameter) | mm/MPa | 0.0123 | 0.0123 | 0.0083 | 0.0083 | 0.0123 | 0.0084 | 0.0083 | - | - | - | - |
| Speed stress at inner bore, no fit | MPa | 213.438 | 213.438 | 213.198 | 213.198 | 213.438 | 213.438 | 213.438 | - | - | - | - |
| Speed stress at inner outside, no fit | MPa | 156.759 | 156.759 | 156.583 | 156.583 | 156.759 | 156.759 | 156.759 | - | - | - | - |
| Speed stress at outer bore, no fit | MPa | 135.73 | 135.73 | 240.034 | 240.034 | 135.73 | 243.029 | 240.034 | - | - | - | - |
| Interference: 20 °C, at rest, smallest fit | mm | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | - | - | - | - |
| Interference: 20 °C, at rest, largest fit | mm | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | - | - | - | - |
| Interference: 20 °C, overspeed, smallest fit | mm | 0.1016 | 0.1016 | 0.1056 | 0.1056 | 0.1016 | 0.0997 | 0.1037 | - | - | - | - |
| Interference: 20 °C, overspeed, largest fit | mm | 0.1316 | 0.1316 | 0.1356 | 0.1356 | 0.1316 | 0.1297 | 0.1337 | - | - | - | - |
| Interference: hot, at rest, smallest fit | mm | 0.2224 | 0.2224 | 0.1761 | 0.1771 | 0.2224 | 0.0968 | 0.1684 | - | - | - | - |
| Interference: hot, at rest, largest fit | mm | 0.2524 | 0.2524 | 0.2061 | 0.2071 | 0.2524 | 0.1268 | 0.1984 | - | - | - | - |
| Interference: hot, overspeed, smallest fit | mm | 0.224 | 0.224 | 0.1816 | 0.1826 | 0.224 | 0.0965 | 0.1721 | - | - | - | - |
| Interference: hot, overspeed, largest fit | mm | 0.254 | 0.254 | 0.2116 | 0.2126 | 0.254 | 0.1265 | 0.2021 | - | - | - | - |
| Pressure: 20 °C, at rest, smallest fit | MPa | 8.1294 | 8.1294 | 12.0016 | 12.0016 | 8.1294 | 11.9181 | 12.0762 | - | - | - | - |
| Pressure: 20 °C, at rest, largest fit | MPa | 10.5682 | 10.5682 | 15.6021 | 15.6021 | 10.5682 | 15.4935 | 15.699 | - | - | - | - |
| Pressure: 20 °C, overspeed, smallest fit | MPa | 8.2606 | 8.2606 | 12.6683 | 12.6683 | 8.2606 | 11.8769 | 12.5234 | - | - | - | - |
| Pressure: 20 °C, overspeed, largest fit | MPa | 10.6994 | 10.6994 | 16.2688 | 16.2688 | 10.6994 | 15.4523 | 16.1463 | - | - | - | - |
| Pressure: hot, at rest, smallest fit | MPa | 18.0822 | 18.0822 | 21.1319 | 21.2537 | 18.0822 | 11.5391 | 20.3326 | - | - | - | - |
| Pressure: hot, at rest, largest fit | MPa | 20.521 | 20.521 | 24.7324 | 24.8542 | 20.521 | 15.1145 | 23.9555 | - | - | - | - |
| Pressure: hot, overspeed, smallest fit | MPa | 18.2134 | 18.2134 | 21.7986 | 21.9204 | 18.2134 | 11.4979 | 20.7799 | - | - | - | - |
| Pressure: hot, overspeed, largest fit | MPa | 20.6522 | 20.6522 | 25.3991 | 25.5209 | 20.6522 | 15.0733 | 24.4028 | - | - | - | - |
| Inner part, highest hoop: 20 °C, at rest, smallest fit | MPa | -43.7042 | -43.7042 | -64.5217 | -64.5217 | -43.7042 | -64.0725 | -64.9224 | - | - | - | - |
| Inner part, highest hoop: 20 °C, at rest, largest fit | MPa | -56.8154 | -56.8154 | -83.8783 | -83.8783 | -56.8154 | -83.2942 | -84.3991 | - | - | - | - |
| Inner part, highest hoop: 20 °C, overspeed, smallest fit | MPa | 169.029 | 169.029 | 145.093 | 145.093 | 169.029 | 149.587 | 146.111 | - | - | - | - |
| Inner part, highest hoop: 20 °C, overspeed, largest fit | MPa | 155.917 | 155.917 | 125.736 | 125.736 | 155.917 | 130.365 | 126.635 | - | - | - | - |
| Inner part, highest hoop: hot, at rest, smallest fit | MPa | -97.2111 | -97.2111 | -113.607 | -114.261 | -97.2111 | -62.035 | -109.31 | - | - | - | - |
| Inner part, highest hoop: hot, at rest, largest fit | MPa | -110.322 | -110.322 | -132.963 | -133.618 | -110.322 | -81.2567 | -128.787 | - | - | - | - |
| Inner part, highest hoop: hot, overspeed, smallest fit | MPa | 115.522 | 115.522 | 96.0077 | 95.3529 | 115.522 | 151.625 | 101.724 | - | - | - | - |
| Inner part, highest hoop: hot, overspeed, largest fit | MPa | 102.41 | 102.41 | 76.6511 | 75.9964 | 102.41 | 132.403 | 82.2472 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, at rest, smallest fit | MPa | 76.0919 | 76.0919 | 112.337 | 112.337 | 76.0919 | 111.555 | 113.034 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, at rest, largest fit | MPa | 98.9195 | 98.9195 | 146.038 | 146.038 | 98.9195 | 145.021 | 146.945 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, overspeed, smallest fit | MPa | 213.05 | 213.05 | 358.611 | 358.611 | 213.05 | 354.198 | 357.255 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, overspeed, largest fit | MPa | 235.877 | 235.877 | 392.312 | 392.312 | 235.877 | 387.664 | 391.166 | - | - | - | - |
| Outer part, hoop at bore: hot, at rest, smallest fit | MPa | 169.251 | 169.251 | 197.797 | 198.937 | 169.251 | 108.007 | 190.316 | - | - | - | - |

… (69 more rows in the original file)

**Sheet: Calc\_1540**

| KMS-1540: every case side by side |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change a material with the drop-down, or the option (A or B) and ring length. Everything below, and the Summary, follows. PASS/FAIL is against PRD-0231 Rev B and DS-014 Rev D. |   |   |   |   |   |   |   |   |   |   |
| Case | Unit | RECOMMENDED, prototype and production | Dylan BOM Rev B, mill values | Dylan BOM Rev B, as it leaves F-3 | Option A, C15715 LOX, 11 mm | Option A, C15715 LOX, 12 mm | Option B, ring cut from plate | Option B, C15725 LOX | Option B, C18150 as it leaves F-3 | Recommended, ring at 12 mm |
| Choices |   |   |   |   |   |   |   |   |   |   |
| End ring option | A/B | B | A | A | A | A | B | B | B | B |
| End ring length | mm | 11 | 11 | 11 | 11 | 12 | 11 | 11 | 11 | 12 |
| Shaft |   | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC |
| Core laminations |   | M-19 C-5, after F-3 | M-19 C-3, as delivered | M-19 C-3, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 | M-19 C-5, after F-3 |
| Bars |   | C10100 H04, 26 mm² bar | C11000 H04, 26 mm² bar | C11000 H04, 26 mm² bar | C10100 H04, 26 mm² bar | C10100 H04, 26 mm² bar | C10100 H04, 26 mm² bar | C10100 H04, 26 mm² bar | C10100 H04, 26 mm² bar | C10100 H04, 26 mm² bar |
| End rings |   | C15715 LOX, 2.5 in round | C18150 TH04, 2.5 in round, mill values | C18150, 2.5 in, after F-3 (est.) | C15715 LOX, 2.5 in round | C15715 LOX, 2.5 in round | C15715 LOX, 1 in plate | C15725 LOX, 2.5 in round | C18150, 2.5 in, after F-3 (est.) | C15715 LOX, 2.5 in round |
| Retaining rings (ignored in Option B) |   | Ti-6Al-4V annealed, AMS 4928 | 4340 Q&amp;T 38-42 HRC | 4340 Q&amp;T 38-42 HRC | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 |
| Balance rings |   | Ti-6Al-4V annealed, AMS 4928 | 7075-T651 | 7075-T651 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 |
| Cage loss and rotor temperature (R1, R2) |   |   |   |   |   |   |   |   |   |   |
| Copper ring OD | mm | 61 | 53.6 | 53.6 | 53.6 | 53.6 | 61 | 61 | 61 | 61 |
| Gap left to balance ring | mm | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 4 |
| Copper ring section | mm² | 99 | 58.3 | 58.3 | 58.3 | 63.6 | 99 | 99 | 99 | 108 |
| Bars: temperature coefficient at 20 °C | 1/°C | 0.004 | 0.0039 | 0.0039 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 |
| End rings: temperature coefficient at 20 °C | 1/°C | 0.0036 | 0.0031 | 0.0029 | 0.0036 | 0.0036 | 0.0036 | 0.0034 | 0.0029 | 0.0036 |
| Bar loss at 20 °C | W | 170.204 | 171.906 | 171.906 | 170.204 | 170.204 | 170.204 | 170.204 | 170.204 | 170.204 |
| End ring loss at 20 °C, both rings | W | 21.8614 | 39.654 | 42.8691 | 34.4817 | 31.6082 | 21.8614 | 23.1178 | 27.1791 | 20.0396 |
| Rotor temperature | °C | 150.907 | 163.785 | 165.411 | 160.309 | 158.13 | 150.907 | 151.528 | 153.535 | 149.584 |
| Bar loss, hot | W | 258.643 | 269.046 | 270.144 | 264.995 | 263.523 | 258.643 | 259.062 | 260.419 | 257.75 |
| End ring loss, hot, both rings | W | 32.2085 | 57.5799 | 60.9978 | 51.9743 | 47.3941 | 32.2085 | 33.514 | 37.7339 | 29.4287 |
| Cage loss, hot | W | 290.851 | 326.626 | 331.142 | 316.969 | 310.917 | 290.851 | 292.577 | 298.153 | 287.178 |
| Temperature used for hot strength checks | °C | 155 | 163.785 | 165.411 | 160.309 | 158.13 | 155 | 155 | 155 | 155 |
| End ring stress at overspeed (R3) |   |   |   |   |   |   |   |   |   |   |
| Hoop stress at bore as a plain ring | MPa | 191.82 | 151.841 | 151.841 | 152.012 | 152.012 | 191.82 | 190.958 | 191.605 | 191.82 |
| End ring yield at 20 °C | MPa | 290 | 380 | 101 | 290 | 290 | 255 | 340 | 101 | 290 |
| End ring yield at hot check temperature | MPa | 248.2 | 340.864 | 90.7671 | 246.289 | 247.073 | 220.6 | 292.7 | 91.6 | 248.2 |
| End ring yield / stress, lowest of cold and hot, rest and overspeed | - | 1.2939 | 2.1286 | 0.5647 | 1.8401 | 1.8585 | 1.15 | 1.5328 | 0.4781 | 1.2939 |
| Retaining ring yield / stress, lowest | - | none | 2.3152 | 2.3073 | 2.2432 | 2.2608 | none | none | none | none |
| Retaining ring: smallest interference at overspeed | mm | none | 0.0562 | 0.0562 | 0.0547 | 0.0547 | none | none | none | none |
| Balance rings on shaft (R3, DS-014 4.3) |   |   |   |   |   |   |   |   |   |   |
| Balance ring yield / stress, lowest | - | 3.8678 | 5.088 | 5.088 | 3.8052 | 3.8308 | 3.8678 | 3.8678 | 3.8678 | 3.8678 |
| Balance ring: smallest interference at overspeed | mm | 0.014 | -0.0467 | -0.0474 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 |
| Assembly clearance, ring at 200 °C, largest fit (PR-207 op 110) | mm | 0.0127 | 0.1079 | 0.1079 | 0.0127 | 0.0127 | 0.0127 | 0.0127 | 0.0127 | 0.0127 |
| Assembly clearance, ring at 300 °C, largest fit | mm | 0.0447 | 0.1929 | 0.1929 | 0.0447 | 0.0447 | 0.0447 | 0.0447 | 0.0447 | 0.0447 |
| Core laminations (R3) |   |   |   |   |   |   |   |   |   |   |
| Peak von Mises at overspeed | MPa | 213.12 | 213.12 | 213.12 | 213.12 | 213.12 | 213.12 | 213.12 | 213.12 | 213.12 |
| Core yield / stress, lowest of cold and hot | - | 1.403 | 1.464 | 1.3932 | 1.398 | 1.4 | 1.403 | 1.403 | 1.403 | 1.403 |
| Rotor mass (R5), finished |   |   |   |   |   |   |   |   |   |   |
| Shaft | kg | 2.45 | 2.45 | 2.45 | 2.45 | 2.45 | 2.45 | 2.45 | 2.45 | 2.45 |
| Core | kg | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 |
| Bars, full length through both rings | kg | 0.6494 | 0.6494 | 0.6494 | 0.6494 | 0.6597 | 0.6494 | 0.6494 | 0.6494 | 0.6597 |
| End rings, both | kg | 0.2879 | 0.1573 | 0.1573 | 0.1575 | 0.1718 | 0.2879 | 0.2866 | 0.2876 | 0.314 |
| Retaining rings, both | kg | 0 | 0.115 | 0.115 | 0.0649 | 0.0708 | 0 | 0 | 0 | 0 |
| Balance rings, both | kg | 0.0838 | 0.0531 | 0.0531 | 0.0838 | 0.0838 | 0.0838 | 0.0838 | 0.0838 | 0.0838 |
| Balance screws and pins | kg | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 |
| Rotor assembly mass, BOM method (used for R5) | kg | 4.5711 | 4.5249 | 4.5249 | 4.5056 | 4.536 | 4.5711 | 4.5698 | 4.5708 | 4.6075 |
| For information: mass with bar ends counted once | kg | 4.4586 | 4.4124 | 4.4124 | 4.3931 | 4.4133 | 4.4586 | 4.4573 | 4.4583 | 4.4848 |
| First bending critical speed (R4) |   |   |   |   |   |   |   |   |   |   |
| First bending critical speed | rpm | 50559.1 | 50816.5 | 50816.5 | 50925.3 | 50754.1 | 50559.1 | 50566.2 | 50560.9 | 50359 |
| Margin over maximum speed | - | 0.264 | 0.2704 | 0.2704 | 0.2731 | 0.2689 | 0.264 | 0.2642 | 0.264 | 0.259 |
| Material cost per rotor (R6) |   |   |   |   |   |   |   |   |   |   |
| Shaft | \$ | 22.7214 | 22.7214 | 22.7214 | 22.7214 | 22.7214 | 22.7214 | 22.7214 | 22.7214 | 22.7214 |
| Core laminations | \$ | 19.355 | 18.565 | 18.565 | 19.355 | 19.355 | 19.355 | 19.355 | 19.355 | 19.355 |
| Bars, blank weight per rotor | lb | 1.6072 | 1.6072 | 1.6072 | 1.6072 | 1.6315 | 1.6072 | 1.6072 | 1.6072 | 1.6315 |
| Bars | \$ | 23.947 | 14.6254 | 14.6254 | 23.947 | 24.3098 | 23.947 | 23.947 | 23.947 | 24.3098 |
| End ring stock diameter (0 = plate) | in | 2.5 | 2.5 | 2.5 | 2.5 | 2.5 | 0 | 2.5 | 2.5 | 2.5 |
| End ring, blank weight each | lb | 0.9942 | 0.9931 | 0.9931 | 0.9942 | 1.0564 | 9.26 | 0.9897 | 0.9931 | 1.0564 |

… (20 more rows in the original file)

**Sheet: Fits\_1540**

| KMS-1540: shrink fits, DS-014 section 4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Two rotating rings with a common pressure. Columns match the case sheet, so change materials there. Room temperature modulus is used throughout. |   |   |   |   |   |   |   |   |   |   |
| Case | Unit | RECOMMENDED, prototype and production | Dylan BOM Rev B, mill values | Dylan BOM Rev B, as it leaves F-3 | Option A, C15715 LOX, 11 mm | Option A, C15715 LOX, 12 mm | Option B, ring cut from plate | Option B, C15725 LOX | Option B, C18150 as it leaves F-3 | Recommended, ring at 12 mm |
| Retaining ring (outer) on end ring (inner) |   |   |   |   |   |   |   |   |   |   |
| Inner part |   | C15715 LOX, 2.5 in round | C18150 TH04, 2.5 in round, mill values | C18150, 2.5 in, after F-3 (est.) | C15715 LOX, 2.5 in round | C15715 LOX, 2.5 in round | C15715 LOX, 1 in plate | C15725 LOX, 2.5 in round | C18150, 2.5 in, after F-3 (est.) | C15715 LOX, 2.5 in round |
| Outer part |   | Ti-6Al-4V annealed, AMS 4928 | 4340 Q&amp;T 38-42 HRC | 4340 Q&amp;T 38-42 HRC | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 | Ti-6Al-4V annealed, AMS 4928 |
| Inner radius of inner part | mm | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 |
| Fit radius | mm | 26.8 | 26.8 | 26.8 | 26.8 | 26.8 | 26.8 | 26.8 | 26.8 | 26.8 |
| Outer radius of outer part | mm | 30.5 | 30.5 | 30.5 | 30.5 | 30.5 | 30.5 | 30.5 | 30.5 | 30.5 |
| Smallest fit on diameter | mm | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 |
| Largest fit on diameter | mm | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 |
| Hot check temperature | °C | 155 | 163.785 | 165.411 | 160.309 | 158.13 | 155 | 155 | 155 | 155 |
| Overspeed | rad/s | 5026.55 | 5026.55 | 5026.55 | 5026.55 | 5026.55 | 5026.55 | 5026.55 | 5026.55 | 5026.55 |
| Density, inner | g/cm³ | - | 8.89 | 8.89 | 8.9 | 8.9 | - | - | - | - |
| Modulus, inner | GPa | - | 128 | 128 | 130 | 130 | - | - | - | - |
| Poisson, inner | - | - | 0.34 | 0.34 | 0.34 | 0.34 | - | - | - | - |
| CTE, inner | 1e-6/°C | - | 17 | 17 | 16.6 | 16.6 | - | - | - | - |
| Yield at 20 °C, inner | MPa | - | 380 | 101 | 290 | 290 | - | - | - | - |
| Yield at hot temperature, inner | MPa | - | 340.864 | 90.7671 | 246.289 | 247.073 | - | - | - | - |
| Density, outer | g/cm³ | - | 7.85 | 7.85 | 4.43 | 4.43 | - | - | - | - |
| Modulus, outer | GPa | - | 205 | 205 | 114 | 114 | - | - | - | - |
| Poisson, outer | - | - | 0.29 | 0.29 | 0.33 | 0.33 | - | - | - | - |
| CTE, outer | 1e-6/°C | - | 12.3 | 12.3 | 8.9 | 8.9 | - | - | - | - |
| Yield at 20 °C, outer | MPa | - | 1030 | 1030 | 828 | 828 | - | - | - | - |
| Yield at hot temperature, outer | MPa | - | 928.972 | 927.671 | 639.691 | 641.87 | - | - | - | - |
| Growth from overspeed, inner part at fit (radius) | mm | - | 0.0237 | 0.0237 | 0.0234 | 0.0234 | - | - | - | - |
| Growth from overspeed, outer part at fit (radius) | mm | - | 0.0231 | 0.0231 | 0.0235 | 0.0235 | - | - | - | - |
| Interference per unit pressure (diameter) | mm/MPa | - | 0.0039 | 0.0039 | 0.0056 | 0.0056 | - | - | - | - |
| Speed stress at inner bore, no fit | MPa | - | 151.841 | 151.841 | 152.012 | 152.012 | - | - | - | - |
| Speed stress at inner outside, no fit | MPa | - | 113.316 | 113.316 | 113.444 | 113.444 | - | - | - | - |
| Speed stress at outer bore, no fit | MPa | - | 177.042 | 177.042 | 100.147 | 100.147 | - | - | - | - |
| Interference: 20 °C, at rest, smallest fit | mm | - | 0.055 | 0.055 | 0.055 | 0.055 | - | - | - | - |
| Interference: 20 °C, at rest, largest fit | mm | - | 0.075 | 0.075 | 0.075 | 0.075 | - | - | - | - |
| Interference: 20 °C, overspeed, smallest fit | mm | - | 0.0562 | 0.0562 | 0.0547 | 0.0547 | - | - | - | - |
| Interference: 20 °C, overspeed, largest fit | mm | - | 0.0762 | 0.0762 | 0.0747 | 0.0747 | - | - | - | - |
| Interference: hot, at rest, smallest fit | mm | - | 0.0912 | 0.0916 | 0.1129 | 0.112 | - | - | - | - |
| Interference: hot, at rest, largest fit | mm | - | 0.1112 | 0.1116 | 0.1329 | 0.132 | - | - | - | - |
| Interference: hot, overspeed, smallest fit | mm | - | 0.0924 | 0.0928 | 0.1126 | 0.1117 | - | - | - | - |
| Interference: hot, overspeed, largest fit | mm | - | 0.1124 | 0.1128 | 0.1326 | 0.1317 | - | - | - | - |
| Pressure: 20 °C, at rest, smallest fit | MPa | - | 14.1115 | 14.1115 | 9.8705 | 9.8705 | - | - | - | - |
| Pressure: 20 °C, at rest, largest fit | MPa | - | 19.243 | 19.243 | 13.4597 | 13.4597 | - | - | - | - |
| Pressure: 20 °C, overspeed, smallest fit | MPa | - | 14.4095 | 14.4095 | 9.8143 | 9.8143 | - | - | - | - |
| Pressure: 20 °C, overspeed, largest fit | MPa | - | 19.541 | 19.541 | 13.4035 | 13.4035 | - | - | - | - |
| Pressure: hot, at rest, smallest fit | MPa | - | 23.4052 | 23.5103 | 20.2629 | 20.1015 | - | - | - | - |
| Pressure: hot, at rest, largest fit | MPa | - | 28.5367 | 28.6418 | 23.8521 | 23.6907 | - | - | - | - |
| Pressure: hot, overspeed, smallest fit | MPa | - | 23.7032 | 23.8083 | 20.2067 | 20.0453 | - | - | - | - |
| Pressure: hot, overspeed, largest fit | MPa | - | 28.8347 | 28.9398 | 23.7959 | 23.6346 | - | - | - | - |
| Inner part, highest hoop: 20 °C, at rest, smallest fit | MPa | - | -79.1865 | -79.1865 | -55.3878 | -55.3878 | - | - | - | - |
| Inner part, highest hoop: 20 °C, at rest, largest fit | MPa | - | -107.982 | -107.982 | -75.5288 | -75.5288 | - | - | - | - |
| Inner part, highest hoop: 20 °C, overspeed, smallest fit | MPa | - | 70.9825 | 70.9825 | 96.9393 | 96.9393 | - | - | - | - |
| Inner part, highest hoop: 20 °C, overspeed, largest fit | MPa | - | 42.1874 | 42.1874 | 76.7983 | 76.7983 | - | - | - | - |
| Inner part, highest hoop: hot, at rest, smallest fit | MPa | - | -131.338 | -131.928 | -113.704 | -112.799 | - | - | - | - |
| Inner part, highest hoop: hot, at rest, largest fit | MPa | - | -160.133 | -160.723 | -133.845 | -132.94 | - | - | - | - |
| Inner part, highest hoop: hot, overspeed, smallest fit | MPa | - | 18.8312 | 18.2415 | 38.6227 | 39.5283 | - | - | - | - |
| Inner part, highest hoop: hot, overspeed, largest fit | MPa | - | -19.6539 | -20.1385 | 18.4817 | 19.3872 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, at rest, smallest fit | MPa | - | 109.725 | 109.725 | 76.7481 | 76.7481 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, at rest, largest fit | MPa | - | 149.625 | 149.625 | 104.656 | 104.656 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, overspeed, smallest fit | MPa | - | 289.083 | 289.083 | 176.459 | 176.459 | - | - | - | - |
| Outer part, hoop at bore: 20 °C, overspeed, largest fit | MPa | - | 328.983 | 328.983 | 204.367 | 204.367 | - | - | - | - |
| Outer part, hoop at bore: hot, at rest, smallest fit | MPa | - | 181.988 | 182.805 | 157.554 | 156.3 | - | - | - | - |

… (69 more rows in the original file)

**Sheet: Ring\_options**

| Retaining ring and balance ring materials compared on the recommended copper and shaft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Retaining rings sit on C15715 LOX at the drawing fits. Balance rings sit on an 8620H shaft. The last two columns are an estimate for the core to shaft fit, which is not on the drawing: the fit entered is a trial value. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Unit | KMS-4524<br>Retaining ring | KMS-4524<br>Retaining ring | KMS-4524<br>Retaining ring | KMS-4524<br>Retaining ring | KMS-4524<br>Retaining ring | KMS-1540<br>Retaining ring | KMS-1540<br>Retaining ring | KMS-1540<br>Retaining ring | KMS-1540<br>Retaining ring | KMS-1540<br>Retaining ring | KMS-4524<br>Balance ring | KMS-4524<br>Balance ring | KMS-4524<br>Balance ring | KMS-4524<br>Balance ring |
| Result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outer part |   | 4340 Q&amp;T 38-42 HRC | A-286, AMS 5732 | 18Mn-18Cr-N, cold expanded | Alloy 718, AMS 5663 | Ti-6Al-4V annealed, AMS 4928 | 4340 Q&amp;T 38-42 HRC | A-286, AMS 5732 | 18Mn-18Cr-N, cold expanded | Alloy 718, AMS 5663 | Ti-6Al-4V annealed, AMS 4928 | 7075-T651 | 304, annealed | A-286, AMS 5732 | Alloy 718, AMS 5663 |
| Inner part: lowest yield / stress | - | 1.5871 | 1.3481 | 1.3804 | 1.5725 | 1.4199 | 1.6131 | 2.3557 | 2.2913 | 1.742 | 1.8855 | 8.2844 | 5.5729 | 5.4325 | 5.4327 |
| Outer part: lowest yield / stress | - | 1.9725 | 1.6297 | 2.35 | 2.1648 | 1.9147 | 2.3925 | 1.946 | 2.8391 | 2.5973 | 2.2863 | 4.8461 | 0.8981 | 2.7978 | 4.3992 |
| Smallest interference left at overspeed | mm | 0.1037 | 0.0965 | 0.1006 | 0.0951 | 0.1016 | 0.0555 | 0.0525 | 0.0543 | 0.0523 | 0.0547 | -0.0986 | -0.034 | -0.0275 | 0.0086 |
| Interference lost to speed and temperature | mm | -0.0037 | 0.0035 | -0.0006 | 0.0049 | -0.0016 | -0.0005 | 0.0025 | 0.0007 | 0.0027 | 0.0003 | 0.1586 | 0.094 | 0.0875 | 0.0514 |
| Mass of the pair of rings, finished | kg | 0.6629 | 0.6705 | 0.6629 | 0.6916 | 0.3741 | 0.115 | 0.1163 | 0.115 | 0.12 | 0.0649 | 0.2202 | 0.627 | 0.6223 | 0.6419 |
| Cost of the pair of rings, blank weight | \$ | 20.7748 | 170.105 | 237.427 | 350.922 | 161.901 | 3.6831 | 30.1572 | 42.0922 | 62.2134 | 28.7027 | 10.9033 | 12.4165 | 80.5762 | 166.226 |
| Lead time | weeks | 0 | 3 | 30 | 2 | 1 | 0 | 3 | 30 | 2 | 1 | 0 | 0 | 3 | 2 |
| DS-014 sections 3 and 4 |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | FAIL | PASS |
| Ring length | mm | 20 | 20 | 20 | 20 | 20 | 11 | 11 | 11 | 11 | 11 | 14 | 14 | 14 | 14 |
| Pair calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inner part |   | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 4.5 in round | C15715 LOX, 2.5 in round | C15715 LOX, 2.5 in round | C15715 LOX, 2.5 in round | C15715 LOX, 2.5 in round | C15715 LOX, 2.5 in round | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC | 8620H, carburized 58-62 HRC |
| Outer part |   | 4340 Q&amp;T 38-42 HRC | A-286, AMS 5732 | 18Mn-18Cr-N, cold expanded | Alloy 718, AMS 5663 | Ti-6Al-4V annealed, AMS 4928 | 4340 Q&amp;T 38-42 HRC | A-286, AMS 5732 | 18Mn-18Cr-N, cold expanded | Alloy 718, AMS 5663 | Ti-6Al-4V annealed, AMS 4928 | 7075-T651 | 304, annealed | A-286, AMS 5732 | Alloy 718, AMS 5663 |
| Inner radius of inner part | mm | 42 | 42 | 42 | 42 | 42 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 20 | 20 | 20 | 20 |
| Fit radius | mm | 53 | 53 | 53 | 53 | 53 | 26.8 | 26.8 | 26.8 | 26.8 | 26.8 | 35 | 35 | 35 | 35 |
| Outer radius of outer part | mm | 59 | 59 | 59 | 59 | 59 | 30.5 | 30.5 | 30.5 | 30.5 | 30.5 | 46 | 46 | 46 | 46 |
| Smallest fit on diameter | mm | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 | 0.06 | 0.06 | 0.06 | 0.06 |
| Largest fit on diameter | mm | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.085 | 0.085 | 0.085 | 0.085 |
| Hot check temperature | °C | 170 | 170 | 170 | 170 | 170 | 155 | 155 | 155 | 155 | 155 | 170 | 170 | 170 | 170 |
| Overspeed | rad/s | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 3015.93 | 5026.55 | 5026.55 | 5026.55 | 5026.55 | 5026.55 | 3015.93 | 3015.93 | 3015.93 | 3015.93 |
| Density, inner | g/cm³ | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 7.85 | 7.85 | 7.85 | 7.85 |
| Modulus, inner | GPa | 130 | 130 | 130 | 130 | 130 | 130 | 130 | 130 | 130 | 130 | 205 | 205 | 205 | 205 |
| Poisson, inner | - | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.29 | 0.29 | 0.29 | 0.29 |
| CTE, inner | 1e-6/°C | 16.6 | 16.6 | 16.6 | 16.6 | 16.6 | 16.6 | 16.6 | 16.6 | 16.6 | 16.6 | 11.9 | 11.9 | 11.9 | 11.9 |
| Yield at 20 °C, inner | MPa | 240 | 240 | 240 | 240 | 240 | 290 | 290 | 290 | 290 | 290 | 690 | 690 | 690 | 690 |
| Yield at hot temperature, inner | MPa | 204.4 | 204.4 | 204.4 | 204.4 | 204.4 | 248.2 | 248.2 | 248.2 | 248.2 | 248.2 | 638 | 638 | 638 | 638 |
| Density, outer | g/cm³ | 7.85 | 7.94 | 7.85 | 8.19 | 4.43 | 7.85 | 7.94 | 7.85 | 8.19 | 4.43 | 2.81 | 8 | 7.94 | 8.19 |
| Modulus, outer | GPa | 205 | 201 | 200 | 200 | 114 | 205 | 201 | 200 | 200 | 114 | 71.7 | 193 | 201 | 200 |
| Poisson, outer | - | 0.29 | 0.31 | 0.29 | 0.29 | 0.33 | 0.29 | 0.31 | 0.29 | 0.29 | 0.33 | 0.33 | 0.29 | 0.31 | 0.29 |
| CTE, outer | 1e-6/°C | 12.3 | 16.8 | 16.5 | 13.2 | 8.9 | 12.3 | 16.8 | 16.5 | 13.2 | 8.9 | 23.6 | 17.2 | 16.8 | 13.2 |
| Yield at 20 °C, outer | MPa | 1030 | 655 | 1070 | 1034 | 828 | 1030 | 655 | 1070 | 1034 | 828 | 440 | 205 | 655 | 1034 |
| Yield at hot temperature, outer | MPa | 924 | 626 | 910 | 974 | 630 | 936 | 629 | 925 | 978.5 | 645 | 279 | 151 | 626 | 974 |
| Growth from overspeed, inner part at fit (radius) | mm | 0.0639 | 0.0639 | 0.0639 | 0.0639 | 0.0639 | 0.0234 | 0.0234 | 0.0234 | 0.0234 | 0.0234 | 0.0067 | 0.0067 | 0.0067 | 0.0067 |
| Growth from overspeed, outer part at fit (radius) | mm | 0.0621 | 0.0641 | 0.0636 | 0.0664 | 0.0631 | 0.0231 | 0.0239 | 0.0237 | 0.0248 | 0.0235 | 0.0245 | 0.0258 | 0.0247 | 0.0255 |
| Interference per unit pressure (diameter) | mm/MPa | 0.0083 | 0.0084 | 0.0084 | 0.0084 | 0.0123 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0056 | 0.0046 | 0.002 | 0.002 | 0.002 |
| Speed stress at inner bore, no fit | MPa | 213.438 | 213.438 | 213.438 | 213.438 | 213.438 | 152.012 | 152.012 | 152.012 | 152.012 | 152.012 | 77.0118 | 77.0118 | 77.0118 | 77.0118 |
| Speed stress at inner outside, no fit | MPa | 156.759 | 156.759 | 156.759 | 156.759 | 156.759 | 113.444 | 113.444 | 113.444 | 113.444 | 113.444 | 39.0169 | 39.0169 | 39.0169 | 39.0169 |
| Speed stress at outer bore, no fit | MPa | 240.034 | 243.029 | 240.034 | 250.431 | 135.73 | 177.042 | 179.284 | 177.042 | 184.71 | 100.147 | 50.2689 | 142.466 | 141.719 | 145.85 |
| Interference: 20 °C, at rest, smallest fit | mm | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.055 | 0.055 | 0.055 | 0.055 | 0.055 | 0.06 | 0.06 | 0.06 | 0.06 |
| Interference: 20 °C, at rest, largest fit | mm | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.085 | 0.085 | 0.085 | 0.085 |
| Interference: 20 °C, overspeed, smallest fit | mm | 0.1037 | 0.0997 | 0.1006 | 0.0951 | 0.1016 | 0.0555 | 0.054 | 0.0543 | 0.0523 | 0.0547 | 0.0242 | 0.0217 | 0.024 | 0.0223 |
| Interference: 20 °C, overspeed, largest fit | mm | 0.1337 | 0.1297 | 0.1306 | 0.1251 | 0.1316 | 0.0755 | 0.074 | 0.0743 | 0.0723 | 0.0747 | 0.0492 | 0.0467 | 0.049 | 0.0473 |
| Interference: hot, at rest, smallest fit | mm | 0.1684 | 0.0968 | 0.1016 | 0.1541 | 0.2224 | 0.0861 | 0.0536 | 0.0557 | 0.0796 | 0.1107 | -0.0629 | 0.0044 | 0.0086 | 0.0464 |
| Interference: hot, at rest, largest fit | mm | 0.1984 | 0.1268 | 0.1316 | 0.1841 | 0.2524 | 0.1061 | 0.0736 | 0.0757 | 0.0996 | 0.1307 | -0.0379 | 0.0294 | 0.0336 | 0.0713 |
| Interference: hot, overspeed, smallest fit | mm | 0.1721 | 0.0965 | 0.1022 | 0.1492 | 0.224 | 0.0866 | 0.0525 | 0.0551 | 0.0769 | 0.1104 | -0.0986 | -0.034 | -0.0275 | 0.0086 |
| Interference: hot, overspeed, largest fit | mm | 0.2021 | 0.1265 | 0.1322 | 0.1792 | 0.254 | 0.1066 | 0.0725 | 0.0751 | 0.0969 | 0.1304 | -0.0736 | -0.009 | -0.0025 | 0.0336 |
| Pressure: 20 °C, at rest, smallest fit | MPa | 12.0762 | 11.9181 | 11.8969 | 11.8969 | 8.1294 | 14.2119 | 14.0403 | 14.0209 | 14.0209 | 9.8705 | 13.1679 | 29.43 | 30.1904 | 30.1893 |
| Pressure: 20 °C, at rest, largest fit | MPa | 15.699 | 15.4935 | 15.466 | 15.466 | 10.5682 | 19.3798 | 19.1458 | 19.1194 | 19.1194 | 13.4597 | 18.6545 | 41.6925 | 42.7697 | 42.7682 |
| Pressure: 20 °C, overspeed, smallest fit | MPa | 12.5234 | 11.8769 | 11.9684 | 11.3129 | 8.2606 | 14.3369 | 13.776 | 13.8492 | 13.3253 | 9.8143 | 5.3211 | 10.6199 | 12.06 | 11.208 |
| Pressure: 20 °C, overspeed, largest fit | MPa | 16.1463 | 15.4523 | 15.5375 | 14.882 | 10.6994 | 19.5049 | 18.8815 | 18.9477 | 18.4238 | 13.4035 | 10.8077 | 22.8824 | 24.6393 | 23.7869 |
| Pressure: hot, at rest, smallest fit | MPa | 20.3326 | 11.5391 | 12.0861 | 18.3284 | 18.0822 | 22.2519 | 13.6708 | 14.2053 | 20.2926 | 19.8696 | 0 | 2.1337 | 4.3021 | 23.3213 |
| Pressure: hot, at rest, largest fit | MPa | 23.9555 | 15.1145 | 15.6552 | 21.8975 | 20.521 | 27.4198 | 18.7764 | 19.3038 | 25.3911 | 23.4589 | 0 | 14.3962 | 16.8815 | 35.9002 |
| Pressure: hot, overspeed, smallest fit | MPa | 20.7799 | 11.4979 | 12.1576 | 17.7444 | 18.2134 | 22.3769 | 13.4066 | 14.0337 | 19.5971 | 19.8135 | 0 | 0 | 0 | 4.34 |
| Pressure: hot, overspeed, largest fit | MPa | 24.4028 | 15.0733 | 15.7267 | 21.3135 | 20.6522 | 27.5449 | 18.5121 | 19.1322 | 24.6956 | 23.4027 | 0 | 0 | 0 | 16.9189 |
| Inner part, highest hoop: 20 °C, at rest, smallest fit | MPa | -64.9224 | -64.0725 | -63.9589 | -63.9589 | -43.7042 | -79.7496 | -78.7866 | -78.6777 | -78.6777 | -55.3878 | -39.1046 | -87.3981 | -89.6563 | -89.6532 |
| Inner part, highest hoop: 20 °C, at rest, largest fit | MPa | -84.3991 | -83.2942 | -83.1466 | -83.1466 | -56.8154 | -108.749 | -107.436 | -107.288 | -107.288 | -75.5288 | -55.3982 | -123.814 | -127.013 | -127.009 |

… (17 more rows and more columns in the original file)

**Sheet: Checks\_estimates**

| Does the workbook reproduce the numbers in the folder? |   |   |   |   |
|---|---|---|---|---|
| Check | Folder value | This workbook | Difference | How |
| KMS-4524 plan cage loss (W) | 682 | 682.239 | 0.0004 | One coefficient for both alloys, as in the circuit summary |
| KMS-4524 plan rotor temperature (°C) | 176 | 175.775 | -0.0013 | Same |
| KMS-1540 plan cage loss (W) | 333 | 333.022 | 0.0001 | Same |
| KMS-1540 plan rotor temperature (°C) | 166 | 166.088 | 0.0005 | Same |
| KMS-4524 plan BOM cost (\$) | 2021.62 | 2022.13 | 0.0003 | BOM Rev B total. Small difference is rounding of blank weights |
| KMS-1540 plan BOM cost (\$) | 96.09 | 98.1105 | 0.021 | BOM Rev B total. Difference is the bar redraw price: quoted at \$9.10, BOM used \$7.80 |
| KMS-4524 plan mass (kg) | 21.39 | 21.3857 | -0.0002 | BOM Rev B total |
| KMS-1540 plan mass (kg) | 4.53 | 4.5249 | -0.0011 | BOM Rev B total |
| KMS-4524 first bending, steel at 205 GPa and 21.1 kg (rpm) | 29300 | 29300 | 0 | DN-0231-3. Case C taken back to the model mass |
| Estimates used, and what happens if they are wrong |   |   |   |   |
| Estimate | KMS-4524 | KMS-1540 |   | Basis and effect |
| Shaft bore (mm) | 40 | 18 |   | Scaled from the half section. Only used for the balance ring fit. A solid shaft still keeps 0.017 mm (4524) and 0.012 mm (1540) of interference with titanium rings. |
| C18150 yield after F-3 (MPa) | 101 | 101 |   | Lowest result next to the joint in TR-23-041. Even twice this value fails DS-014 in Option B on either size. |
| C18150 conductivity after F-3 (% IACS) | 74 | 74 |   | TR-23-041 Table 3, 2 mm from the joint. At the mill value of 80 the plan still misses R1 and R2 on both sizes. |
| C17510 after F-3 (MPa, % IACS) | 170, 45 |   |   | General knowledge of the annealed alloy. Not a close call: Option B needs about 320 MPa. |
| NK-560 HS yield after F-3 (MPa) | 345 | 345 |   | Set equal to M-19. Does not matter to the choice: the rotor core passes with M-19. |
| C-3 burns off at 815 °C, C-5 survives | yes | yes |   | ASTM A976 coating classes. C-3 is 3.0 µm a side on about 470 sheets in the KMS-4524, so about 2.8 mm of stack height would be organic coating. Prove C-5 in the braze trial. |
| Copper plate on C15715 LOX braze faces, 10 to 25 µm | yes | yes |   | Usual practice, not in the folder. Silver moves into this copper along grain boundaries and can leave a weak joint. QR-26-014 qualified BAg-8 on plain copper only. |
| Steel modulus at running temperature (GPa) | 197 | 197 |   | About 4% below room temperature. DS-014 5.1 uses the tabulated modulus, which is how R4 is judged. See the next row for the effect. |
| Critical speed margin with that modulus | 0.1878 | 0.2391 |   | KMS-4524 drops slightly under 20% when hot. Measure the first bending mode on the first prototype. |
| 8620H taper and bearing seat stay well below core temperature | yes | yes |   | Case is tempered at 175 °C. If the taper really ran at core temperature for 20,000 h it would lose roughly 2 to 4 HRC. Measure taper temperature on the prototype run. |
| Core to shaft interference lost at overspeed, hot (mm) | 0.0641 | 0.0253 |   | Plain ring estimate, so a low figure: real slotted laminations open more. The fit is not on the drawing and DS-014 4.3 applies to it. Too much fit is also a risk, because it adds stress to a core with 1.35 in hand. Dylan to set both limits in the finite element model. |
| Lead from material arrival to braze | 2 weeks | 2 weeks |   | Sets the need dates on the Orders sheet. |

## 0231\_rotor\_materials\_memo.docx

[Open the file](output/0231_rotor_materials_memo.docx) · Word document, 43 KB

**MEMO**

**To:** Cynthia Pruitt, Frances Hughes

**From:** Emily Henderson

**Copy:** Dylan Wood

**Date:** December 14, 2026

**Subject:** Rotor materials for the KMS-4524 and KMS-1540 (PRD-0231 Rev B)

#### Recommendation

Build both rotors from the same five materials, listed below. Use end ring Option A on the KMS-4524, with the rings lengthened from 16 to 20 mm, and Option B on the KMS-1540. Both rotors then meet every firm requirement, both cage loss targets and both cost targets. Dylan's BOM Rev B does not: the furnace braze would soften its end rings and damage its bars, the balance rings come loose when hot, and the KMS-4524 shaft misses the critical speed rule.

For Friday I need three things from you: approval of these materials, release of **\$22,211** in orders the same day (\$9,300 of it for June production), and acceptance that the 900 lb of C11000 bar on the shelf cannot be used here. Scrapping it returns \$3,240 and writes off \$3,780.

| **Part**             | **KMS-4524**                                                                           | **KMS-1540**                                                    | **Dylan's BOM Rev B**                                     |
|----------------------|----------------------------------------------------------------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------|
| **Shaft**            | 8620H, carburized, 58-62 HRC. 3.625 in round                                           | Same. 2.25 in round                                             | Agree on KMS-1540. Change the KMS-4524 from maraging C300 |
| **Core laminations** | M-19, 0.35 mm sheet, C-5 coating                                                       | Same                                                            | Agree on the steel. Change the coating from C-3           |
| **Cage bars**        | C10100, H04. Drawn profile bar, 62 mm²                                                 | Same. 26 mm²                                                    | Change from C11000                                        |
| **End rings**        | C15715 LOX, as extruded. 4.5 in round for production, 1 in plate for March. 20 mm long | C15715 LOX, as extruded. 2.5 in round. Full section, 11 mm long | Change from C18150 TH04                                   |
| **Retaining rings**  | Ti-6Al-4V, annealed, AMS 4928. 4.75 in round. 20 mm long                               | None (Option B)                                                 | Change from 4340                                          |
| **Balance rings**    | Ti-6Al-4V, annealed, AMS 4928. 3.75 in round                                           | Same. 2.125 in round                                            | Change from 7075-T651                                     |

**Results.** Dylan's plan is judged on its strength after the furnace, which is when DS-014 applies. Red misses the limit. (Jesse's 682 W and 333 W used one temperature coefficient for every alloy; mine is set per alloy.)

|                                            | **4524 limit** | **4524 recommended** | **4524 Dylan's plan** | **1540 limit** | **1540 recommended** | **1540 Dylan's plan** |
|--------------------------------------------|----------------|----------------------|-----------------------|----------------|----------------------|-----------------------|
| **Cage loss, W (target)**                  | 620            | **609**              | **677**               | 300            | **291**              | **331**               |
| **Rotor temperature, °C**                  | 170            | **162**              | **175**               | 155            | **151**              | **165**               |
| **End ring yield / stress**                | 1.25           | **1.42**             | **0.68**              | 1.25           | **1.29**             | **0.56**              |
| **Retaining ring yield / stress**          | 1.25           | **1.91**             | 1.92                  | 1.25           | **none**             | 2.31                  |
| **Balance ring fit left at overspeed, mm** | \> 0           | **0.025**            | **loose**             | \> 0           | **0.014**            | **loose**             |
| **Core yield / stress**                    | 1.25           | **1.35**             | 1.35                  | 1.25           | **1.40**             | 1.39                  |
| **Critical speed margin**                  | 20%            | **21.2%**            | **16.7%**             | 20%            | **26.4%**            | 27.0%                 |
| **Rotor mass, kg**                         | 21.5           | **21.42**            | 21.39                 | 5.0            | **4.57**             | 4.52                  |
| **Material cost (target)**                 | \$900          | **\$865**            | **\$2,022**           | \$160          | **\$149**            | \$98                  |

#### Why these parts change

**End rings.** C18150 gets its strength from aging at 475 °C. F-3 holds it at 815 °C and cools it slowly, with no quench. TR-23-041 measured 45-second hand brazing, and even there the metal next to the joint fell to 101 to 108 MPa; those two results were left out of the 380 MPa average. In F-3 the whole ring gets hot, so I used 101 MPa. C17510 loses its strength the same way. C15715 is hardened by fine alumina, not by heat treatment, and its minimums hold after an hour at 900 °C.

**Bars.** C11000 contains oxygen. The hydrogen in F-3 turns it to steam inside the metal and opens cracks along the grain boundaries. The C15715 that Heather found in stock in 4.5 inch round has the same problem: up to 0.04% free oxygen. Its strength and conductivity match the LOX grade, but **please do not hold or buy it**. C10100 and C15715 LOX are safe in hydrogen.

**Retaining rings.** 4340 passes on stress. It is magnetic, though, which adds leakage and loss that Jesse's numbers do not include, and with the longer rings it puts the rotor at 21.7 kg against the 21.5 kg limit, by the BOM's mass method. A-286 is non-magnetic and strong enough but just as heavy. Titanium passes at 21.4 kg, has a one-week lead, and is the same alloy as the balance rings.

**Balance rings.** Aluminum grows twice as much as steel. At running temperature 7075 loses all its interference from heat alone on both sizes, even at the largest fit on the drawing. The KMS-2218 got away with it at 95 °C and 18,000 rpm. 304 and A-286 also come loose. Titanium tightens as it warms.

**KMS-4524 shaft.** C300 is stronger but less stiff than ordinary steel (190 against 205 GPa) and heavier. DN-0231-3 ran the model with ordinary steel values. With C300's own values the margin is 16.7%, below the 20% rule. 8620H gives 21.2%, meets the 58 HRC surface, and saves \$1,579 a rotor.

**Core.** The design note checked stress at maximum speed against as-delivered yield. At overspeed, with yield after the braze, M-19 has 1.35 and 1.40, not 2.4. That still passes. C-3 is an organic coating and will burn off at 815 °C, which would loosen the stack and foul the braze; C-5 should survive.

#### The questions you asked

**Option A or B.** KMS-4524: Option A. A full-section ring sees 259 MPa at overspeed. C15715 LOX is allowed 163 MPa hot and C15725 LOX 198 MPa, and the stronger C15760 is not made in this size. KMS-1540: Option B. With Option A it runs at 160 °C against the firm 155 °C limit, and lengthening the ring to the 12 mm that fits only brings it to 158 °C. Option B has more copper, runs at 151 °C, and passes on stress because the smaller ring can be cut from stronger 2.5 inch round.

**One bill of materials.** Frances can have one list of alloys but not one ring option. Both sizes share all five materials. They differ in two places: the KMS-4524 has retaining rings and the KMS-1540 does not, and the ring copper is a different stock size. The crib gains four copper items (two bar profiles, two ring rounds) and loses the C11000. Forcing Option A on both overheats the KMS-1540; forcing Option B on both breaks DS-014 on the KMS-4524.

**Norvik NK-560 HS.** No, not for the rotor. Its 560 MPa comes from cold work that a 620 °C final anneal leaves in place. Our braze at 815 °C would remove it, and Norvik has not tested that. Its lower core loss does nothing in the rotor, which sees only 4 to 12 Hz. It would add \$171 to a KMS-4524 and \$31 to a KMS-1540, needs a 1,000 lb buy, and arrives February 26, ten days before the March braze. The stator is never brazed, so Jesse could consider it there separately.

#### What you give up

- **KMS-4524 cage loss meets 620 W only with the 20 mm rings.** At 16 mm it is 644 W and 169 °C: inside the temperature limit, 24 W over the chiller allocation. The extra length costs \$80 a rotor and 0.4 kg, uses all the spare axial gap and leaves the rotor 0.08 kg under its mass limit. With it, Jesse can size the chiller on the original 620 W and 300 W.

- **One ring option for both sizes** cannot be met, as above.

- **Prototype cost.** The two March KMS-4524 rotors cost about \$1,146 each in material because their rings come from plate. The target is for production, where the figure is \$865.

- **Cost against the plan.** At 60 rotors a year the KMS-4524 saves about \$69,000. At 140 a year the KMS-1540 costs about \$7,000 more.

- KMS-1540 margins are thin: 4 °C on temperature, and 1.29 against 1.25 on ring stress.

**Estimates.** These are not in the folder: strength of C18150, C17510 and NK-560 after F-3, coating behavior at 815 °C, plating thickness, hot steel stiffness, and shaft bores (40 and 18 mm, scaled from the drawing; the result holds for any likely bore). They are marked in the workbook, 0231_rotor_material_calcs.xlsx. Its Summary sheet compares all 20 cases I ran, and BOM_proposed has the new BOM lines.

#### What Heather should order

Orders need to go out Friday, December 18. After that the supplier shutdowns add to the lead times, and Midland's hold on the LOX plate and 2.5 inch round ends Monday, December 21. Because of the shutdowns, expect the one and two week items in the week of January 4.

| **Order Friday for the March 8 prototype braze**           | **Quantity**                      | **Cost** | **Lead time**    |
|------------------------------------------------------------|-----------------------------------|----------|------------------|
| **C10100 H04 profile bar, 62 and 26 mm², Great Lakes**     | 200 lb and 150 lb (minimums)      | \$5,135  | 7 weeks, Feb 5   |
| **C15715 LOX plate, 1 x 12 x 24 in, Midland (4524 rings)** | 1 plate, makes 10 rings; 4 needed | \$2,963  | 2 weeks          |
| **C15715 LOX 2.5 in round, Midland (1540 rings)**          | Both stock bars, 76 lb            | \$2,424  | 1 week           |
| **M-19 sheet, C-5 coating, Norvik**                        | 500 lb (minimum)                  | \$1,225  | 3 weeks, Jan 8   |
| **Ti-6Al-4V round, 4.75, 3.75 and 2.125 in, Stateline**    | 17, 8 and 3 lb, with spares       | \$794    | 1 week           |
| **8620H round, 3.625 and 2.25 in, Blackhawk**              | 3 and 4 blanks, one spare each    | \$370    | In stock         |
| **Order Friday for June production**                       |                                   |          |                  |
| **C15715 LOX 4.5 in round, Midland (4524 rings)**          | 300 lb (minimum), makes 29 rotors | \$9,300  | 22 weeks, May 21 |

The 4.5 inch round takes 22 weeks, so it cannot wait for the braze trial. Heather should ask Midland for a cancellation date in early February. The bars and sheet above also start June production. By April 30 she should order 250 lb more of the 2.5 inch LOX round (16 weeks) and the production titanium and 8620H, and by May 28 more M-19 C-5. She also needs a carburizing lead time, which is not in the quotes.

#### Changes to the drawing and BOM (Dylan)

- **Sheet 1, KMS-4524:** Option A. Items 4 and 5 to 20 mm, +0/−0.5, with 4 mm kept to item 6. Bars 210 mm long, with the end step lengthened to match.

- **Sheet 2, KMS-1540:** Option B. Delete item 5 and the bar end step. End ring OD 61. Cut only from round of 2.5 in or smaller; plate gives a yield to stress ratio of 1.15 and fails DS-014.

- **Bars and end rings:** "C10100" and "C15715 LOX, 0.002% maximum oxygen outside the alumina. No substitutes." Certificate and an ASTM B577 hydrogen embrittlement test for each lot.

- **End ring braze faces:** copper plate 10 to 25 µm before op 40. Silver filler can penetrate this alloy and weaken the joint. The plating is extra labor, not in the material cost, and Joe has to add it to PR-207.

- **Laminations:** M-19, C-5 only. Check stack length after braze.

- **Titanium rings:** fit after the braze, and remove before any return to F-3, because titanium absorbs hydrogen. Fits stay as drawn. Heat the balance rings to 300 °C at op 110; 200 °C leaves only 0.03 and 0.01 mm of clearance.

- **Shaft:** 58 HRC minimum at the taper and front bearing seat after final grind; 690 MPa minimum core yield.

- **Core to shaft fit:** it is missing from the drawing, and DS-014 4.3 applies. My rough estimate is that overspeed takes up at least 0.064 mm (KMS-4524) and 0.025 mm (KMS-1540). Please set both limits from your stress model.

- **Overspeed:** measure end ring or retaining ring OD before and after.

#### Still to prove

- **The braze joint.** BAg-8 was qualified on plain copper (QR-26-014), not on C15715. Joe should run plated coupons through F-3 in January with C-5 laminations in the load. The discs cut from the plate rings will serve. This is the main risk to March. I want the result by January 29, so there is time to try nickel plate if copper plate fails, and to cancel the 4.5 inch round if neither works.

- **Round against plate.** The March rotors do not prove the production round, which is weaker (240 against 255 MPa) though it passes at 1.42. Measure the first production rotor closely at overspeed.

- **Temperature and speed.** Put thermocouples on the KMS-1540 core and both shaft tapers: the thermal resistance is scaled from the KMS-2218, and long running near the 175 °C temper would soften the taper. Also measure the KMS-4524 first bending speed. Steel is about 4% less stiff hot, which would put the margin near 19%; DS-014 uses the tabulated value.

- **KMS-2230.** PR-207 covers it too. If it uses C11000 or C18150, it has the same problem. Joe should check before the next load.
