# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cost\_study\_ground\_rules\_2026-07-24.docx

[Open the file](inputs/Cost_study_ground_rules_2026-07-24.docx) · Word document, 37 KB

#### QS-8 Gen 2 cost study: ground rules

Lispenard Product Engineering, New York, NY. Project 26-1147. Agreed with Quiet Set Power at the 23 July 2026 working session in Long Island City. Issued 24 July 2026.

Present: Crystal Kowalski and Marcus Jenkins (Quiet Set Power); Roger Yang (ryang@lispenardpe.com) and Soo-ah Bailey (sbailey@lispenardpe.com), Lispenard.

##### What is being costed

1.  Two complete QS-8 Gen 2 systems. Design A uses the molded graphite stack and Design B uses the stamped metal stack. The balance of plant, enclosure, system assembly and system test are common to both.

2.  Three volumes: 100, 1,000 and 5,000 systems per year, held constant for a three-year program.

3.  Manufactured cost only, in 2026 US dollars: materials, purchased parts, direct labor, equipment and tooling. Selling and administrative cost, engineering, warranty, outbound freight and margin are left out.

4.  Cost per kW uses net AC power at the rated point, beginning of life, worked out from the design pack. It does not use the 8 kW nameplate.

5.  Quiet Set Power’s target is \$1,600 per net kW at 1,000 systems per year, compared with the total including contingency.

##### Rates and factors

| Item                                  | Value for this study                                                                                                       |
|---------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Platinum                              | \$2,000 per troy ounce. Fixed study price, not a spot price.                                                               |
| Euro                                  | 1 EUR = 1.14 USD                                                                                                           |
| Direct labor                          | \$48.00 per operator hour, fully burdened. Includes supervision, building and shop overhead.                               |
| Equipment life and cost of capital    | 7 years, 10% per year, no salvage value. Spread as a level annual payment.                                                 |
| Maintenance and power for equipment   | 6% of installed capital per year                                                                                           |
| Working time                          | One shift, 1,840 hours per year. Stations are available 85% of that time.                                                  |
| Supplier tooling and one-time charges | Straight-line over all systems built in the three-year program, with no interest. Buy enough tool sets to cover tool life. |
| Contingency                           | 10% of the total of everything else, shown on its own line                                                                 |

##### Conventions

- Order quantities include process losses. Use that annual quantity to pick the price break in each supplier quote.

- Whole stations only. The QS-8 line is dedicated, so the full annual cost of each station is carried even when it is not busy. Labor is charged for hours worked only.

- An MEA that fails step 10 takes the CCM, its platinum, both gas diffusion layers and the seal set with it. A joint that fails step 20 takes both half plates and the adhesive with it. No credit is taken for platinum recovered from scrap.

- Where a supplier has not quoted the 5,000 volume (n/q), carry the 1,000 price down a 90% learning curve: the price falls 10% for each doubling of volume.

- For volumes between 100 and 1,000, use Line L and the price breaks in the stack supplier quotes. The common parts are the same for both designs, so they do not affect the comparison.

## QS-8\_Gen2\_BOM\_and\_prices\_revC.xlsx

[Open the file](inputs/QS-8_Gen2_BOM_and_prices_revC.xlsx) · Excel workbook, 56 KB

**Sheet: Stack repeat parts**

| QS-8 Gen 2: stack repeat parts |   |   |   |   |   |
|---|---|---|---|---|---|
| Good parts in one finished stack, before any losses. Prices are in the supplier quotes packet. |   |   |   |   |   |
| Part no. | Description | Spec | Qty per stack, Design A | Qty per stack, Design B | Supplier quote |
| QS8-1101 | CCM, 15 um reinforced membrane | Cut piece 130 x 230 mm, 0.40 mg Pt/cm2 total | 76 |   | MMP-26-0719 |
| QS8-1102 | CCM, 15 um reinforced membrane | Cut piece 130 x 230 mm, 0.20 mg Pt/cm2 total |   | 80 | MMP-26-0719 |
| QS8-1110 | Gas diffusion layer with MPL | Cut piece 105 x 205 mm, 2 per cell | 152 | 160 | TCP-4471 |
| QS8-1115 | Seal frame set | 1 set per cell, both sides of the MEA | 76 | 80 | SSG-Q-10382 |
| QS8-1121 | Half plate, anode, molded graphite | 160 x 280 mm | 76 |   | AC-2026-188 |
| QS8-1122 | Half plate, cathode, molded graphite | 160 x 280 mm | 76 |   | AC-2026-188 |
| QS8-1125 | Plate bond adhesive | 1 bead per bonded joint | 75 |   | AC-2026-188 |
| QS8-1131 | Half plate, anode, stamped 316L | 160 x 280 mm, 0.10 mm foil, carbon coated |   | 80 | BFS-7713 / NSC-0526 |
| QS8-1132 | Half plate, cathode, stamped 316L | 160 x 280 mm, 0.10 mm foil, carbon coated |   | 80 | BFS-7713 / NSC-0526 |

**Sheet: Stack hardware**

| QS-8 Gen 2: stack hardware (non-repeat) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Per stack. Same parts for Design A and Design B. |   |   |   |   |   |   |   |   |
| Part no. | Description | Spec | Qty | Unit price at 100/yr | Unit price at 1,000/yr | Unit price at 5,000/yr | Currency | Log ref |
| QS8-2101 | End plate, dry end | 6061-T6, 170 x 290 x 22, hard anodized | 1 | 118 | 67 | 49 | USD | MJ-0614 |
| QS8-2102 | End plate, wet end, ported | 6061-T6, 170 x 290 x 25, hard anodized, 6 ports | 1 | 164 | 93 | 68 | USD | MJ-0614 |
| QS8-2105 | Current collector | C110 Cu 2.0 mm, Ni/Au flash | 2 | 46 | 28.5 | 21 | USD | MJ-0617 |
| QS8-2107 | Insulator plate | PPS GF40, 8 mm | 2 | 21 | 12.4 | 8.2 | USD | MJ-0617 |
| QS8-2110 | Compression band set | 301 SS, 4 bands with saddles | 1 | 72 | 44 | 32 | USD | MJ-0622 |
| QS8-2112 | Disc spring pack | DIN 2093, 8 stacks | 1 | 38 | 24 | n/q | USD | MJ-0622 |
| QS8-2115 | Port fitting and O-ring kit | PPS / EPDM | 1 | 57 | 34 | 25 | USD | MJ-0625 |
| QS8-2118 | Cell voltage tap harness | Every 2nd cell, 48-way max, fits A or B | 1 | 83 | 49 | 35 | USD | MJ-0631 |

**Sheet: Balance of plant**

| QS-8 Gen 2: balance of plant and enclosure |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Per system. Same parts for Design A and Design B. |   |   |   |   |   |   |   |   |   |
| Group | Part no. | Description | Spec | Qty | Unit price at 100/yr | Unit price at 1,000/yr | Unit price at 5,000/yr | Currency | Log ref |
| AIR | QS8-3101 | Cathode air blower with controller | 48 V, 620 slpm at 30 kPa | 1 | 1180 | 760 | 540 | USD | MJ-0588 |
| AIR | QS8-3102 | Intake filter, particulate + chemical |   | 1 | 86 | 52 | 38 | USD | MJ-0590 |
| AIR | QS8-3104 | Membrane humidifier | Hollow fiber, 12 kW class | 1 | 560 | 342 | 233 | EUR | MJ-0593 |
| AIR | QS8-3106 | Mass air flow sensor |   | 1 | 74 | 46 | 33 | USD | MJ-0590 |
| AIR | QS8-3108 | Back pressure valve, motorized |   | 1 | 165 | 104 | 78 | USD | MJ-0596 |
| AIR | QS8-3110 | Air hose and clamp kit |   | 1 | 95 | 58 | 41 | USD | MJ-0590 |
| FUEL | QS8-3201 | Inlet pressure regulator | 350 psi in, 8 psi out, H2 rated | 1 | 285 | 188 | n/q | USD | MJ-0601 |
| FUEL | QS8-3202 | Solenoid shutoff valve, NC | H2 rated, 24 V | 2 | 92 | 61 | 44 | USD | MJ-0601 |
| FUEL | QS8-3204 | H2 recirculation blower |   | 1 | 780 | 478 | 326 | EUR | MJ-0603 |
| FUEL | QS8-3205 | Anode purge valve |   | 1 | 78 | 50 | 36 | USD | MJ-0601 |
| FUEL | QS8-3207 | Water knock-out with auto drain |   | 1 | 64 | 38 | 27 | USD | MJ-0604 |
| FUEL | QS8-3208 | Pressure transducer | 0-15 psig (2), 0-500 psig (1) | 3 | 58 | 36 | 26 | USD | MJ-0606 |
| FUEL | QS8-3210 | Pressure relief valve | Set 12 psig | 1 | 96 | 66 | n/q | USD | MJ-0601 |
| FUEL | QS8-3212 | Tubing and fitting kit, 316L | Pre-bent | 1 | 310 | 205 | 158 | USD | MJ-0608 |
| FUEL | QS8-3214 | Inlet quick connect with check |   | 1 | 142 | 96 | 74 | USD | MJ-0608 |
| THERMAL | QS8-3301 | Coolant pump | 48 V, 30 L/min | 1 | 265 | 168 | 121 | USD | MJ-0611 |
| THERMAL | QS8-3302 | Radiator | Al, 14 kW at 35 C ambient | 1 | 330 | 205 | 142 | USD | MJ-0611 |
| THERMAL | QS8-3303 | Radiator fan, low noise | 305 mm, 48 V | 2 | 118 | 74 | 53 | USD | MJ-0611 |
| THERMAL | QS8-3305 | DI cartridge |   | 1 | 72 | 44 | 31 | USD | MJ-0613 |
| THERMAL | QS8-3306 | 3-way thermostatic valve |   | 1 | 110 | 68 | 49 | USD | MJ-0613 |
| THERMAL | QS8-3308 | Coolant reservoir |   | 1 | 38 | 21 | 14 | USD | MJ-0613 |
| THERMAL | QS8-3309 | Coolant hose kit | Low-leach EPDM | 1 | 88 | 54 | 39 | USD | MJ-0613 |
| THERMAL | QS8-3311 | Temperature sensor | NTC, M8 | 5 | 19 | 11 | 8 | USD | MJ-0606 |
| THERMAL | QS8-3312 | Fuel cell coolant, per liter |   | 4 | 9 | 6.5 | 5.2 | USD | MJ-0613 |
| POWER | QS8-3401 | DC/DC converter, 10 kW | Stack bus to 48 V bus | 1 | 1450 | 880 | 610 | USD | MJ-0619 |
| POWER | QS8-3402 | Inverter, 120/240 V split phase | 8.5 kW continuous | 1 | 1980 | 1240 | 905 | USD | MJ-0619 |
| POWER | QS8-3404 | Buffer battery, LFP | 48 V, 2.0 kWh, with BMS | 1 | 820 | 560 | 430 | USD | MJ-0623 |
| POWER | QS8-3406 | DC contactor |   | 2 | 88 | 58 | 43 | USD | MJ-0619 |
| POWER | QS8-3407 | Fuse and busbar kit |   | 1 | 145 | 92 | 68 | USD | MJ-0619 |
| POWER | QS8-3409 | Outlet panel | 2x 50 A CA6364, 4x 20 A GFCI duplex | 1 | 390 | 270 | n/q | USD | MJ-0626 |
| POWER | QS8-3410 | Wiring harness set |   | 1 | 480 | 285 | 198 | USD | MJ-0626 |
| CONTROLS | QS8-3501 | System controller |   | 1 | 620 | 345 | 215 | USD | MJ-0628 |
| CONTROLS | QS8-3502 | Cell voltage monitor board | 48 ch | 1 | 340 | 190 | 122 | USD | MJ-0628 |
| CONTROLS | QS8-3504 | Display panel, 5 in | Sunlight readable | 1 | 210 | 128 | 92 | USD | MJ-0628 |
| CONTROLS | QS8-3505 | LTE modem |   | 1 | 135 | 88 | 67 | USD | MJ-0628 |
| CONTROLS | QS8-3507 | Hydrogen leak detector | 0-100 % LFL | 2 | 165 | 98 | 71 | USD | MJ-0629 |
| CONTROLS | QS8-3509 | E-stop and key switch |   | 1 | 46 | 31 | 24 | USD | MJ-0629 |
| ENCLOSURE | QS8-3601 | Frame weldment |   | 1 | 720 | 430 | 310 | USD | MJ-0633 |
| ENCLOSURE | QS8-3602 | Acoustic panel set | Target 52 dBA at 7 m | 1 | 890 | 520 | 365 | USD | MJ-0633 |
| ENCLOSURE | QS8-3604 | Caster, lift eye and fork pocket kit |   | 1 | 160 | 105 | 80 | USD | MJ-0633 |
| ENCLOSURE | QS8-3605 | Ventilation fan, non-sparking |   | 1 | 125 | 82 | 61 | USD | MJ-0633 |
| ENCLOSURE | QS8-3607 | Label and fastener kit |   | 1 | 85 | 55 | 42 | USD | MJ-0633 |

**Sheet: Notes**

- Notes
- Rev C, 28 July 2026. M. Jenkins, Purchasing.
- Volumes are complete QS-8 systems per year. One stack per system.
- Unit prices are per each in the currency shown, from my quote log (MJ numbers). Delivered to our dock in Long Island City.
- n/q = supplier did not quote that volume. Handle per the ground rules from 23 July.
- Humidifier and H2 recirculation blower are quoted in euros. Everything else is US dollars.
- Fuel cell coolant is priced per liter, 4 L per system.
- Hydrogen cylinders and the cylinder rack stay with the gas supplier and are not part of the QS-8.
- QS8-3402 inverter: changed from 10 kW to 8.5 kW continuous at Rev B. Price shown is for the 8.5 kW unit.
- QS8-3103 and QS8-3403 deleted at Rev B (intercooler, separate 24 V supply). Numbers not reused.

## QS-8\_Gen2\_design\_pack\_revC.pdf

[Open the file](inputs/QS-8_Gen2_design_pack_revC.pdf) · PDF, 169 KB

```
--- page 1 of 3 ---
QS-8 Gen 2 design pack, Rev C. Confidential to Quiet Set Power and Lispenard
Page 1
QS-8 Gen 2 design pack
Quiet Set Power Co., Long Island City, NY. Rev C, 27 July 2026. Prepared by Dakota Taylor, Stack Engineering. Approved
by Crystal Kowalski.
1. Product
The QS-8 is a wheeled, silent generator for film sets, street events and night work. It runs on compressed
hydrogen from cylinders supplied with the job and delivers 120/240 V AC. Nameplate is 8 kW. Gen 2 keeps
one balance of plant and offers two candidate stacks. Both stacks fit the same bay, ports and mounts.
2. The two stacks
Design A
Design B
Bipolar plates
Molded graphite, bonded
Stamped 316L, welded
Plate surface
Uncoated
PVD carbon, both faces
Cells in series
76
80
Active area per cell
200 cm²
200 cm²
Pt loading, anode
0.10 mg/cm²
0.05 mg/cm²
Pt loading, cathode
0.30 mg/cm²
0.15 mg/cm²
Membrane
15 µm reinforced PFSA
15 µm reinforced PFSA
Joints per stack
75
79
Stack mass, estimated
34 kg
21 kg
Stack life target
6,000 h
6,000 h
Life status: Design A short stack has passed 3,100 h with 2% voltage loss at the rated point. Design B short
stack is at 1,200 h with 1% loss. Its plate corrosion test finishes in October. As either stack ages, the controller
raises the current to hold 8 kW. The blower and inverter are sized for this.
3. Cell layout
Dimensions in mm. Same outline for both designs. Manifold ports shown at each end.

--- page 2 of 3 ---
QS-8 Gen 2 design pack, Rev C. Confidential to Quiet Set Power and Lispenard
Page 2
4. Stack build
Not to scale. Every joint carries coolant. The half plate at each end of the stack is used on its own.
5. Cell performance
10-cell short stack averages at rated conditions: 75 °C, 30 kPa(g) air inlet, air stoichiometry 2.0, beginning of
life after conditioning.
A/cm²
0.1
0.2
0.4
0.6
0.8
1.0
1.2
1.4
A, V
0.842
0.806
0.760
0.724
0.692
0.660
0.624
0.582
B, V
0.822
0.784
0.735
0.697
0.663
0.628
0.589
0.541

--- page 3 of 3 ---
QS-8 Gen 2 design pack, Rev C. Confidential to Quiet Set Power and Lispenard
Page 3
6. Rated point and internal loads
Rated point is 1.0 A/cm² (200 A) for both stacks. Internal loads are measured on the Gen 2 test bench at the
rated point and taken from the DC side, before conversion. Design B needs more blower power because the
stamped channels have a higher pressure drop.
Load at rated point, W
Design A
Design B
Cathode air blower
640
690
Coolant pump
95
95
Radiator fans (2)
210
210
H2 recirculation blower
110
110
Controller, valves, sensors, vent fan
65
65
The DC/DC converter and inverter together are 92% efficient at the rated point. The buffer battery covers
start-up and load steps and gives no net power at the rated point.
7. Outside the QS-8
Hydrogen cylinders, cylinder rack, hoses up to the inlet quick connect, and distribution cable.
8. Revision record
Rev
Date
Change
A
11 May 2026
First issue, Design A only, 78 cells
B
19 June 2026
Design B added. Intercooler removed. 8.5 kW inverter. Design A now 76
cells
C
27 July 2026
Short stack data updated. Design B now 80 cells, was 82
```

## QS-8\_Gen2\_process\_routing.xlsx

[Open the file](inputs/QS-8_Gen2_process_routing.xlsx) · Excel workbook, 31 KB

**Sheet: Line L**

| QS-8 Gen 2 process routing, Line L |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Use for volumes up to and including 1,000 systems per year. Manual and bench stations. |   |   |   |   |   |   |   |   |
| Step | Design | Operation | Counted per | Station minutes per count | Operators at station | Installed capital per station, \$ | First-pass yield | Test consumables per run, \$ |
| 10 | A, B | Hot-press and trim MEA with seal frame, vision check | cell | 1.6 | 1 | 140000 | 0.97 |   |
| 20 | A | Bond half plates, cure, leak check | joint | 1.1 | 1 | 95000 | 0.98 |   |
| 20 | B | Laser weld half plates, leak check | joint | 0.9 | 1 | 340000 | 0.96 |   |
| 30 | A | Stack, compress, band | stack | 105 | 1 | 60000 |   |   |
| 30 | B | Stack, compress, band | stack | 110 | 1 | 60000 |   |   |
| 40 | A, B | Stack leak test, conditioning, acceptance | stack | 240 | 0.25 | 185000 | see note 3 | 38 |
| 50 | A, B | Install stack, assemble system | system | 540 | 1 | 45000 |   |   |
| 60 | A, B | System end-of-line test | system | 150 | 0.5 | 160000 |   | 22 |
| 1. A joint is one anode half plate and one cathode half plate joined back to back. There is one fewer joint than cells. The half plate at each end of the stack is used on its own and does not go through step 20. |   |   |   |   |   |   |   |   |
| 2. Yields apply to the step they are listed against. Parts that fail step 10 or step 20 are scrapped. |   |   |   |   |   |   |   |   |
| 3. Step 40: 6% of stacks fail first time. Each failed stack gets 210 minutes of bench rework by one technician and then runs step 40 once more. No stacks are scrapped. |   |   |   |   |   |   |   |   |
| 4. Operators below 1.0 means one technician looks after several stations. |   |   |   |   |   |   |   |   |
| 5. Test consumables are hydrogen, nitrogen and DI water. |   |   |   |   |   |   |   |   |

**Sheet: Line H**

| QS-8 Gen 2 process routing, Line H |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Use for 5,000 systems per year. Semi-automatic stations. |   |   |   |   |   |   |   |   |
| Step | Design | Operation | Counted per | Station minutes per count | Operators at station | Installed capital per station, \$ | First-pass yield | Test consumables per run, \$ |
| 10 | A, B | Hot-press and trim MEA with seal frame, vision check | cell | 0.35 | 1 | 620000 | 0.97 |   |
| 20 | A | Bond half plates, cure, leak check | joint | 0.3 | 1 | 410000 | 0.98 |   |
| 20 | B | Laser weld half plates, leak check | joint | 0.25 | 1 | 890000 | 0.96 |   |
| 30 | A | Stack, compress, band | stack | 45 | 1 | 210000 |   |   |
| 30 | B | Stack, compress, band | stack | 47 | 1 | 210000 |   |   |
| 40 | A, B | Stack leak test, conditioning, acceptance | stack | 120 | 0.15 | 210000 | see note 3 | 38 |
| 50 | A, B | Install stack, assemble system | system | 330 | 1 | 60000 |   |   |
| 60 | A, B | System end-of-line test | system | 70 | 0.5 | 175000 |   | 22 |
| 1. A joint is one anode half plate and one cathode half plate joined back to back. There is one fewer joint than cells. The half plate at each end of the stack is used on its own and does not go through step 20. |   |   |   |   |   |   |   |   |
| 2. Yields apply to the step they are listed against. Parts that fail step 10 or step 20 are scrapped. |   |   |   |   |   |   |   |   |
| 3. Step 40: 6% of stacks fail first time. Each failed stack gets 210 minutes of bench rework by one technician and then runs step 40 once more. No stacks are scrapped. |   |   |   |   |   |   |   |   |
| 4. Operators below 1.0 means one technician looks after several stations. |   |   |   |   |   |   |   |   |
| 5. Test consumables are hydrogen, nitrogen and DI water. |   |   |   |   |   |   |   |   |

## Stack\_supplier\_quotes\_July2026.pdf

[Open the file](inputs/Stack_supplier_quotes_July2026.pdf) · PDF, 12 KB

```
--- page 1 of 6 ---
QS-8 Gen 2 stack supplier quotes, collected by M. Jenkins
Page 1
Merrow Membrane Products
Danbury, Connecticut
Quotation
MMP-26-0719
Date
14 July 2026
To
Marcus Jenkins, Purchasing, Quiet Set Power Co., Long Island City, NY
Valid until
30 October 2026
Catalyst coated membrane, 15 micron reinforced PFSA, supplied as finished cut pieces 130 x 230 mm with a
100 x 200 mm coated active area. Parts QS8-1101 (0.10 anode / 0.30 cathode mg Pt/cm²) and QS8-1102
(0.05 anode / 0.15 cathode mg Pt/cm²). Both are priced the same before platinum.
CCM conversion price per m² of cut piece (130 x 230 mm), platinum not included
Annual quantity, m² of cut piece
Price
100 to 1,499
$545.00
1,500 to 4,999
$318.00
5,000 to 9,999
$205.00
10,000 and up
$168.00
Platinum
Item
Basis
Platinum in the coating
At cost on the day of order, billed as its own line
Coating process loss
4% on top of the platinum in the coating
Terms
• Delivered Long Island City. Net 45 days.
• Minimum release 25 m².
• Coating is applied to the active area only.
• Lead time 8 weeks for first release, 4 weeks after.
Inside Sales, Fuel Cell Materials

--- page 2 of 6 ---
QS-8 Gen 2 stack supplier quotes, collected by M. Jenkins
Page 2
Tolland Carbon Papers, Inc.
Tolland, Connecticut
Quotation
TCP-4471
Date
9 July 2026
To
Marcus Jenkins, Purchasing, Quiet Set Power Co., Long Island City, NY
Valid until
30 October 2026
Carbon paper gas diffusion layer with microporous layer, 190 micron, 5% PTFE. Supplied kiss-cut to 105 x 205
mm for part QS8-1110. Price is charged on the roll area used. At this cut size our nest uses 88% of the roll,
and the rest is edge trim.
Price per m² of roll
Annual quantity, m² of roll
Price
100 to 1,999
$92.00
2,000 to 9,999
$47.00
10,000 and up
$28.50
Terms
• Delivered Long Island City. Net 30 days.
• Minimum order 100 m² of roll.
• Same grade for anode and cathode sides.
Customer Service

--- page 3 of 6 ---
QS-8 Gen 2 stack supplier quotes, collected by M. Jenkins
Page 3
Seneca Seal and Gasket
Geneva, New York
Quotation
SSG-Q-10382
Date
16 July 2026
To
Marcus Jenkins, Purchasing, Quiet Set Power Co., Long Island City, NY
Valid until
30 October 2026
Seal frame set QS8-1115, one set per cell: two PEN frames 160 x 280 mm with molded silicone beads,
bonded to the MEA at the customer’s hot press.
Price per set
Annual quantity, sets
Price
5,000 to 39,999
$3.10
40,000 to 249,999
$1.72
250,000 and up
$1.08
One-time charge
Item
Price
Mold and steel rule die, one set
$26,000
Terms
• Delivered Long Island City. Net 30 days.
• We maintain and replace the tooling for the life of the part at no further charge.
Estimating

--- page 4 of 6 ---
QS-8 Gen 2 stack supplier quotes, collected by M. Jenkins
Page 4
Ashgrove Composites LLC
Erie, Pennsylvania
Quotation
AC-2026-188
Date
10 July 2026
To
Marcus Jenkins, Purchasing, Quiet Set Power Co., Long Island City, NY
Valid until
30 October 2026
Compression molded graphite and vinyl ester half plates, 160 x 280 mm, post-mold machining of sealing faces
included. Parts QS8-1121 (anode) and QS8-1122 (cathode). Anode and cathode half plates are the same
price and count together toward the price break.
Price per half plate
Annual quantity, half plates
Price
10,000 to 99,999
$7.45
100,000 to 399,999
$5.40
400,000 and up
$3.60
Tooling and adhesive
Item
Price
Mold set (one anode, one cathode mold)
$68,000 per set
Mold life
350,000 shots per mold, one plate per shot
Plate bond adhesive, QS8-1125
$0.24 per joint
Terms
• Delivered Long Island City. Net 30 days. Tooling 50% with order.
• Plates are helium leak checked before shipment.
Sales Engineering

--- page 5 of 6 ---
QS-8 Gen 2 stack supplier quotes, collected by M. Jenkins
Page 5
Bridgewater Fine Stamping Co.
Bridgewater, Massachusetts
Quotation
BFS-7713
Date
15 July 2026
To
Marcus Jenkins, Purchasing, Quiet Set Power Co., Long Island City, NY
Valid until
30 October 2026
Stamped and trimmed half plates from 0.10 mm 316L foil, 160 x 280 mm. Parts QS8-1131 (anode) and
QS8-1132 (cathode), uncoated. Foil is included. Anode and cathode half plates are the same price and count
together toward the price break. Plates ship from us to your coater.
Price per half plate, uncoated
Annual quantity, half plates
Price
10,000 to 99,999
$2.70
100,000 to 399,999
$1.38
400,000 and up
$0.93
Tooling
Item
Price
Progressive die set (one anode, one cathode
die)
$415,000 per set
Die life
1,500,000 strokes per die, one plate per stroke
Terms
• Delivered to coater. Net 30 days. Tooling 40% with order, 60% on sample approval.
• Die sharpening is included in the piece price.
Quotations

--- page 6 of 6 ---
QS-8 Gen 2 stack supplier quotes, collected by M. Jenkins
Page 6
Norwick Surface Coatings
Norwich, Connecticut
Quotation
NSC-0526
Date
20 July 2026
To
Marcus Jenkins, Purchasing, Quiet Set Power Co., Long Island City, NY
Valid until
30 October 2026
Conductive carbon PVD coating on stamped 316L half plates, parts QS8-1131 and QS8-1132. Both faces are
coated in one run. Price is per m² of plate outline (160 x 280 mm), counted once per plate and covering both
faces.
Coating price per m² of plate outline
Annual quantity, m² of plate outline
Price
500 to 4,999
$52.00
5,000 to 19,999
$31.00
20,000 and up
$21.50
Terms
• Delivered Long Island City. Net 30 days.
• Plates received clean and flat from the stamper.
• Contact resistance checked on each lot.
Coatings Desk
```
