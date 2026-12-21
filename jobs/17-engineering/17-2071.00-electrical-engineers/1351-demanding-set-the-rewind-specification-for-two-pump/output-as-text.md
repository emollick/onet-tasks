# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_note\_to\_Kwame.docx

[Open the file](output/Cover_note_to_Kwame.docx) · Word document, 38 KB

**To:** Kwame Hudson **From:** Sara Vargas **Date:** July 16, 2026

**Subject:** Tarryall rewind, jobs 26-0417 and 26-0418: what has to happen before July 27

Kwame,

The winding is settled: **8 turns, throw 1-10, one circuit wye, two strands of 0.081 x 0.175**, same coil for both motors and the spares. Svetlana can have wire on the looper July 27. **Unit 2 cannot be wound until its core is repaired and passes a new loop test.**

#### Please get these moving

| **What**                                                                              | **Who** | **By**             | **Why**                                                                                                                          |
|---------------------------------------------------------------------------------------|---------|--------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Hold 800 lb of RW-HFSDG-081x175** (bin W3-18) for these two jobs                    | Andrew  | Today              | 1,415 lb is free now. If another job takes it, the mill needs 8 weeks and October 2 is gone                                      |
| **Repair the Unit 2 core**, slots 58 to 65 at mid core. No more filing                | Tyler   | Start Fri. July 17 | Loss went from 2,810 to 3,500 W through burnout, up 24.6 percent. AR100 calls for repair over 20. Hot spot is 17 °C over average |
| **Loop test Unit 2 again** with the camera                                            | Randy   | Fri. July 24       | Pass is 2,630 W or less and hot spot 10 °C or less. Slot 62 was filed after the July 8 test, so we need a new reading anyway     |
| **Gauge slot 62 again**, all three stations                                           | Tyler   | With the repair    | The sheet still says 0.545. The log says 0.555. The coil clears either one, so looping does not wait                             |
| Confirm tapes, G-11, No. 2 EPDM lead wire and 12 RTDs                                 | Andrew  | Mon. July 20       | I only had the wire stock list                                                                                                   |
| Tell Svetlana it is not 9 turns, 1-9                                                  | Sara    | Today              | Her circuit change was right, but 9 turns at 1-9 gives 169 percent breakdown torque. We need 175                                 |
| Check the NEMA, AR100 and IEEE lines on the Inputs and Tests sheets against our books | Sara    | Mon. July 20       | The books were not in the folder. I entered those values from memory                                                             |

#### Your decisions

- **The letter tells Sean the Unit 2 core loss rose during our burnout.** The oven chart shows 680 °F, and Unit 1 went through the same load with only 4 percent. The core was already 22 percent worse than Unit 1 when it arrived. I think he should hear it from us. Please read that paragraph, and decide who pays for the repair, before you sign. It also promises him a call by July 27.

- **If the core does not pass,** it needs a restack and Unit 2 will probably miss October 2. I would wind Unit 1 first in any case. The station needs its first pump by October 9.

- **RTDs.** Jason's design calls for winding temperature protection, but Sean's email does not mention it. I put six in each stator. Please check they are in the price. His bearing sensors are not in this specification.

#### What I am less sure of

- **Starting demand is 3,861 kVA against a firm 4,000.** That is 3.5 percent, by calculation. Randy's reduced-voltage check can catch a mistake but cannot prove the number.

- **Starting time.** Nobody gave us the inertia of the new impellers. Please ask Sean for the WK² from the pump supplier.

- **Temperature rise** is 79 °C against a limit of 85. Our method is good to about 3.

The service factor is what I would give up. The pump tops out at 682 hp, so Sean loses nothing he uses.

Sara

## Letter\_to\_Sean\_West.docx

[Open the file](output/Letter_to_Sean_West.docx) · Word document, 38 KB

**Arapahoe Armature Works, Inc.**

July 16, 2026

Sean West, Operations and Maintenance Engineer  
Tarryall Basin Water Authority, Jefferson, Colorado

**Michigan Creek M-1 and M-2: what the rewound motors will be** (our jobs 26-0417 and 26-0418)

Dear Sean,

You will get your 700 hp, on the new 4,160 V service, with one coil that fits both motors and six spares. Two things on your list cannot go on the new plate: the **1.15 service factor** and the **80 degree Class B rise**.

The reason is altitude. Thin air at 9,600 feet cools less, so the NEMA standard cuts the allowed temperature rise by 19 percent. On a test near sea level, Class B then allows 65 °C. By calculation these motors will show about 79 °C at 700 hp. The new insulation is Class F, one class better, which allows 85 °C, so they fit. At 1.15 service factor they would show 99 °C against a limit of 93. Cool weather does not help: your own log shows the pump room at 38 °C last July with both pumps running.

**I would give up the service factor, and keep the horsepower.** Your pump never asks for more than 682 hp, even with the line broken, so the extra 15 percent would never be used. Please change your maintenance manual to match the new plate.

| **New nameplate, both motors** |               |                    |                                                  |
|--------------------------------|---------------|--------------------|--------------------------------------------------|
| Horsepower                     | 700           | Service factor     | 1.0                                              |
| Volts, wye                     | 4000          | Insulation class   | F                                                |
| Full load amps                 | 97            | Rise by resistance | 105 °C at 9,600 ft (85 °C tested near sea level) |
| Phase / hertz                  | 3 / 60        | Maximum ambient    | 40 °C                                            |
| Full load rpm                  | 889           | Altitude           | 9,600 ft                                         |
| Locked-rotor amps              | 515 at 4000 V | Duty               | Continuous                                       |
| kVA code letter                | F             | Enclosure / frame  | Open dripproof / 5808                            |

**For Jason's relays:** 97 A full load at 4,000 V. Locked rotor 515 A at 4,000 V, 536 A at 4,160 V. Starting demand is calculated at 3,861 kVA at the 4,160 V bus, under High Park's 4,000. Overload settings must be for a 1.0 service factor. Each motor will have six 100 ohm platinum winding RTDs. Please have Jason confirm that type.

**What we will stand behind**

- 700 hp continuous at 9,600 feet and 40 °C, within Class F rise.

- Breakdown torque of 196 percent by calculation. The NEMA minimum is 175 percent.

- Insulation built to run up to 8 hours with one line grounded, as Jason's design allows.

- Full new-winding tests, in writing for your insurer: 9,000 V ac to ground for one minute, 11,400 V peak surge between phases, insulation resistance at 2,500 V dc, and a no-load run. Any later high-voltage test should not go over 7,200 V ac.

**Unit 2.** We found why it has always run hotter. A Pueblo shop rewound it in 2007 with coils one slot too short, which overworks the iron and explains the extra no-load amps. The new coils correct that. Its core also has a hot spot, and the core loss measured 25 percent higher after we burned out the old winding than before. We will repair and retest that core before we wind it, and the plate above applies to Unit 2 only once it passes. I will call you by Monday, July 27, with the result and tell you then if it touches October 2.

The six spares ship dry, without resin. They need a full resin treatment in a shop after they are wound in, so they save the coil-making time but are not a field repair.

Sincerely,

Kwame Hudson  
Engineering Manager

cc: Frances Graham

## Tarryall\_rewind\_calculation.xlsx

[Open the file](output/Tarryall_rewind_calculation.xlsx) · Excel workbook, 104 KB

**Sheet: Summary**

| Michigan Creek M-1 and M-2: rewind calculation, 600 hp 2300 V to 700 hp 4000 V |   |   |   |   |
|---|---|---|---|---|
| Jobs 26-0417 (Unit 1, S/N 41882-1) and 26-0418 (Unit 2, S/N 41882-2). Method: EP-07 Rev 6 and IS-12 Rev 4. July 16, 2026. |   |   |   |   |
| Selected winding, both motors and the spares |   |   |   |   |
| Turns per coil | 8 |   |   |   |
| Circuits per phase, wye | 1 |   |   |   |
| Throw | 1-10 |   |   |   |
| Wire | RW-HFSDG-081x175 |   |   |   |
| Strands per turn | 2 wide x 1 high |   |   |   |
| Finished coil side, in | 0.532 x 1.010 |   |   |   |
| Coils to make | 174 |   |   |   |
| Bare copper to reserve, lb (with 8 percent scrap) | 738.901 |   |   |   |
| Nameplate current at 4,000 V, A | 97.3775 |   |   |   |
| Locked-rotor current at 4,000 V / 4,160 V, A | 515 / 536 |   |   |   |
| Code letter | F |   |   |   |
| Does it meet the requirements? |   |   |   |   |
| Requirement | Limit | This winding | Result | Comment |
| Breakdown torque, % of full load, at least | 175 | 195.562 | PASS | Sean item 5 |
| Starting kVA at the 4,160 V bus, at most | 4000 | 3861.35 | PASS | Taken at 4,160 V, not at the 4,000 V nameplate, which would read 8 percent low |
| Locked-rotor torque, % of full load, at least | 60 | 77.4868 | PASS |   |
| Tooth flux density, kl/sq in, at most | 105 | 93.443 | PASS | Gap and core also pass, see Windings |
| Coil width, in, at most | 0.5425 | 0.532 | PASS | Set by slot 17 of Unit 2 |
| Slot stack, in, at most | 2.402 | 2.395 | PASS | Set by slot 40 of Unit 2 |
| Current density, A/sq in, at most | 3800 | 3646.97 | PASS |   |
| End-turn extension, in, at most | 5.9 | 5.6498 | PASS | Over 5 in, so a surge ring each end |
| Wire free in stock, lb, at least | 738.901 | 1415 | PASS | Mill lead on this size is 8 weeks. Stock is the only way to make October 2 |
| Rise at 700 hp, Class F, 1.0 S.F., °C | 84.9545 | 79.0663 | PASS | Margin is twice the method error of 3 °C |
| Rise at 700 hp, Class B, °C | 64.7273 | 79.0663 | FAIL | Sean item 3. Cannot be given at 9,600 ft |
| Rise at 805 hp, Class F, 1.15 S.F., °C | 93.0455 | 98.7738 | FAIL | Sean item 3. Cannot be given |
| Unit 1 core after burnout |   |   | PASS | Released |
| Unit 2 core after burnout |   |   | FAIL | Loss up 24.6 percent and a 17 °C hot spot. Repair and retest before winding |
| Connection balances |   |   | PASS |   |
| Why this one wins |   |   |   |   |
| 1. The flux has to land in a narrow window. Too little and breakdown torque falls under 175 percent. Too much and starting goes over 4,000 kVA. Eight turns at throw 1-10 sits inside it. |   |   |   |   |
| 2. Nine turns at 1-9 (the pencil note in the strip report) misses breakdown torque. Nine turns at 1-8 fixes the flux but the copper gets too thin: over 3,800 A/sq in and too hot. |   |   |   |   |
| 3. Eight turns at 1-9 goes over the starting limit. Eight turns at 1-11 hits the air baffle. |   |   |   |   |
| 4. Two or four circuits need 16 or more turns. Each turn now carries mica tape, and that many taped turns do not fit the slot. |   |   |   |   |
| 5. The service factor is the thing to give up. The pump never asks for more than 682 hp, even with the line broken. |   |   |   |   |
| Two results read FAIL on purpose for the winding: they are the two nameplate items we cannot give. The third FAIL is the Unit 2 core, which has to be repaired. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = typed input. Change it here and everything else follows. Black = formula. |   |   |   |
| Item | Value | Unit | Source and note |
| SELECTED WINDING (change these to try another) |   |   |   |
| Turns per coil | 8 |   | Selected, see Windings sheet |
| Parallel circuits per phase | 1 |   | Selected |
| Coil throw in slots (throw 1-10 is 9) | 9 | slots | Selected |
| Wire part number | RW-HFSDG-081x175 |   | Selected, see Wire sheet. Must match a part number on the Stock sheet |
| Strands wide | 2 |   | EP-07 5.1: one or two |
| Strands high | 1 |   | EP-07 5.1: one or two |
| NEW RATING |   |   |   |
| Horsepower | 700 | hp | S. West email 7/10/2026 item 1 |
| Winding rated voltage, line to line | 4000 | V | NEMA motor voltage for a 4,160 V nominal system; asked for in basis of design section 3. Not 4,160 |
| Station bus nominal voltage | 4160 | V | Basis of design sections 2 and 4 |
| Service factor asked for | 1.15 |   | S. West email item 3 |
| Site elevation | 9600 | ft | Basis of design section 1 |
| Maximum ambient for rating | 40 | °C | Pump room log peaks near 38 °C in July with both pumps running, so no credit for cool air. See Ambient sheet |
| Maximum starting demand at 4,160 V | 4000 | kVA | Basis of design section 4, firm |
| Largest pump load on the curve (runout, line break) | 682 | hp | S. West email pump table |
| Spare coils | 6 |   | S. West email item 4 |
| Stators | 2 |   | Same coil in both |
| CORE (strip report section 3, both units same drawing) |   |   |   |
| Stator slots | 84 |   | Strip report |
| Poles | 8 |   | Strip report |
| Frequency | 60 | Hz | OEM report |
| Bore D | 33.5 | in | Strip report |
| Core outside diameter OD | 45 | in | Strip report |
| Gross core length Lg | 11.25 | in | Strip report |
| Vent ducts | 3 |   | Strip report |
| Duct width | 0.375 | in | Strip report |
| Slot width, nominal Ws | 0.562 | in | Strip report |
| Slot depth, nominal Ds | 2.41 | in | Strip report |
| End-turn extension limit | 5.9 | in | Strip report: most that clears the air baffle. End bells are not to be cut |
| Slots per pole per phase | 3.5 |   | 84 / 24 = 3.5 = 7/2 |
| n for the distribution factor (numerator in lowest terms) | 7 |   | EP-07 section 3 rule for fractional slots |
| Distribution factor Kd | 0.9558 |   | EP-07 section 3 |
| Core length less ducts Li | 10.125 | in | EP-07 section 2 |
| Net iron length Ln | 9.6188 | in | EP-07 section 2 |
| Tooth width Wt | 0.6909 | in | EP-07 section 3 |
| Core depth behind slots Dc | 3.34 | in | EP-07 section 3 |
| Slot pitch at mid-slot, lambda | 1.343 | in | EP-07 section 6 |
| ORIGINAL WINDING (Unit 1 is the factory winding. Unit 2 is a 2007 rewind and is NOT the baseline) |   |   |   |
| Rated voltage | 2300 | V | OEM report |
| Turns per coil | 10 |   | Strip report |
| Parallel circuits | 2 |   | Strip report |
| Throw, Unit 1 (1-9) | 8 | slots | Strip report |
| Throw, Unit 2 as rewound 2007 (1-8) | 7 | slots | Strip report. Repair tag 07-1188, Pueblo, 3-07 |
| Bare strand thickness | 0.072 | in | Strip report |
| Bare strand width | 0.204 | in | Strip report |
| Strand corner radius | 0.02 | in | Strip report |
| Strands per turn | 2 |   | Strip report |
| Coil side width Wc | 0.524 | in | Strip report, Unit 1 |
| Coil side height Hc | 0.942 | in | Strip report, Unit 1 |
| Groundwall per side, mica plus armor | 0.046 | in | Not dissected. IS-12 section 2: use the 2,400 V row, 0.039 + 0.007 |
| OEM TEST DATA, S/N 41882-1 (T.R. 79-41882, 10/23/1979) |   |   |   |
| Rated horsepower | 600 | hp | OEM sheet 1 |
| Full load speed | 890 | rpm | OEM sheet 1 |
| Full load current at 600 hp | 145.2 | A | OEM sheet 1 load test |
| No-load current | 46.8 | A | OEM sheet 1 |
| Locked-rotor current at 2,300 V | 832 | A | OEM sheet 1 |

… (57 more rows in the original file)

**Sheet: Stock**

| Magnet wire stock, July 13, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from magnet\_wire\_stock\_2026-07-13.csv. Free = on hand less allocated. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Shape | Covering | Bare thk | Bare width | Corner R | Over cov. thk max | Over cov. width max | On hand, lb | Alloc., lb | Free, lb | Mill lead, wk | Bin | Allocation note |
| RW-HFSDG-064x162 | rect | heavy film + single Dacron-glass | 0.064 | 0.162 | 0.02 | 0.076 | 0.174 | 1310 | 400 | 910 | 8 | W3-16 | 26-0409 |
| RW-HFSDG-064x182 | rect | heavy film + single Dacron-glass | 0.064 | 0.182 | 0.02 | 0.076 | 0.194 | 1225 | 350 | 875 | 8 | W2-15 | 26-0411 |
| RW-HFSDG-072x258 | rect | heavy film + single Dacron-glass | 0.072 | 0.258 | 0.02 | 0.084 | 0.27 | 870 | 0 | 870 | 10 | W3-18 |   |
| RW-HFSDG-081x258 | rect | heavy film + single Dacron-glass | 0.081 | 0.258 | 0.031 | 0.093 | 0.27 | 940 | 0 | 940 | 10 | W1-01 |   |
| RW-HFSDG-085x175 | rect | heavy film + single Dacron-glass | 0.085 | 0.175 | 0.031 | 0.097 | 0.187 | 610 | 0 | 610 | 12 | W4-16 |   |
| RW-HFSDG-057x229 | rect | heavy film + single Dacron-glass | 0.057 | 0.229 | 0.016 | 0.069 | 0.241 | 530 | 120 | 410 | 9 | W2-12 | 26-0388 hoist motor |
| RW-HFSDG-064x204 | rect | heavy film + single Dacron-glass | 0.064 | 0.204 | 0.02 | 0.076 | 0.216 | 760 | 0 | 760 | 8 | W3-12 |   |
| RW-HFSDG-114x204 | rect | heavy film + single Dacron-glass | 0.114 | 0.204 | 0.031 | 0.126 | 0.216 | 730 | 0 | 730 | 10 | W2-03 |   |
| RW-HFSDG-081x180 | rect | heavy film + single Dacron-glass | 0.081 | 0.18 | 0.031 | 0.093 | 0.192 | 1020 | 545 | 475 | 11 | W4-04 | 26-0388 hoist motor |
| RW-HFSDG-051x162 | rect | heavy film + single Dacron-glass | 0.051 | 0.162 | 0.016 | 0.063 | 0.174 | 640 | 0 | 640 | 9 | W3-16 |   |
| RW-HFSDG-129x258 | rect | heavy film + single Dacron-glass | 0.129 | 0.258 | 0.031 | 0.141 | 0.27 | 1100 | 200 | 900 | 8 | W4-11 | 26-0402 (2 stators) |
| RW-HFSDG-072x175 | rect | heavy film + single Dacron-glass | 0.072 | 0.175 | 0.02 | 0.084 | 0.187 | 905 | 0 | 905 | 8 | W2-05 |   |
| RW-HFSDG-051x204 | rect | heavy film + single Dacron-glass | 0.051 | 0.204 | 0.016 | 0.063 | 0.216 | 820 | 300 | 520 | 9 | W2-09 | 26-0395 |
| RW-HFSDG-072x180 | rect | heavy film + single Dacron-glass | 0.072 | 0.18 | 0.02 | 0.084 | 0.192 | 1260 | 180 | 1080 | 8 | W1-15 | 26-0388 hoist motor |
| RW-HFSDG-067x190 | rect | heavy film + single Dacron-glass | 0.067 | 0.19 | 0.02 | 0.079 | 0.202 | 690 | 690 | 0 | 9 | W1-11 | 26-0402 (2 stators) |
| RW-HFSDG-067x177 | rect | heavy film + single Dacron-glass | 0.067 | 0.177 | 0.02 | 0.079 | 0.189 | 1140 | 150 | 990 | 9 | W1-15 | 26-0388 hoist motor |
| RW-HFSDG-064x177 | rect | heavy film + single Dacron-glass | 0.064 | 0.177 | 0.02 | 0.076 | 0.189 | 980 | 0 | 980 | 8 | W3-09 |   |
| RW-HFSDG-102x258 | rect | heavy film + single Dacron-glass | 0.102 | 0.258 | 0.031 | 0.114 | 0.27 | 1220 | 760 | 460 | 8 | W1-11 | 26-0388 hoist motor |
| RW-HFSDG-081x129 | rect | heavy film + single Dacron-glass | 0.081 | 0.129 | 0.031 | 0.093 | 0.141 | 560 | 0 | 560 | 8 | W3-04 |   |
| RW-HFSDG-081x175 | rect | heavy film + single Dacron-glass | 0.081 | 0.175 | 0.031 | 0.093 | 0.187 | 1415 | 0 | 1415 | 8 | W3-18 |   |
| RW-HFSDG-081x162 | rect | heavy film + single Dacron-glass | 0.081 | 0.162 | 0.031 | 0.093 | 0.174 | 1870 | 640 | 1230 | 8 | W2-03 | 26-0409 |
| RW-HFSDG-091x177 | rect | heavy film + single Dacron-glass | 0.091 | 0.177 | 0.031 | 0.103 | 0.189 | 1060 | 0 | 1060 | 10 | W4-17 |   |
| RW-HFSDG-091x229 | rect | heavy film + single Dacron-glass | 0.091 | 0.229 | 0.031 | 0.103 | 0.241 | 650 | 0 | 650 | 8 | W1-07 |   |
| RW-HFSDG-091x162 | rect | heavy film + single Dacron-glass | 0.091 | 0.162 | 0.031 | 0.103 | 0.174 | 1390 | 500 | 890 | 8 | W3-02 | 26-0371 cement mill |
| RW-HFSDG-085x190 | rect | heavy film + single Dacron-glass | 0.085 | 0.19 | 0.031 | 0.097 | 0.202 | 1185 | 0 | 1185 | 12 | W2-01 |   |
| RW-HFSDG-081x177 | rect | heavy film + single Dacron-glass | 0.081 | 0.177 | 0.031 | 0.093 | 0.189 | 1290 | 345 | 945 | 11 | W3-15 | 26-0371 cement mill |
| RW-HFSDG-057x182 | rect | heavy film + single Dacron-glass | 0.057 | 0.182 | 0.016 | 0.069 | 0.194 | 410 | 0 | 410 | 10 | W2-14 |   |
| RW-HFSDG-072x204 | rect | heavy film + single Dacron-glass | 0.072 | 0.204 | 0.02 | 0.084 | 0.216 | 1095 | 610 | 485 | 8 | W3-14 | 26-0411 |
| RW-HFSDG-102x182 | rect | heavy film + single Dacron-glass | 0.102 | 0.182 | 0.031 | 0.114 | 0.194 | 840 | 0 | 840 | 8 | W4-05 |   |
| RW-HFSDG-081x204 | rect | heavy film + single Dacron-glass | 0.081 | 0.204 | 0.031 | 0.093 | 0.216 | 1120 | 480 | 640 | 8 | W3-12 | 26-0409 |
| RW-HFSDG-081x190 | rect | heavy film + single Dacron-glass | 0.081 | 0.19 | 0.031 | 0.093 | 0.202 | 1505 | 260 | 1245 | 8 | W1-01 | 26-0411 |
| RW-HFSDG-091x204 | rect | heavy film + single Dacron-glass | 0.091 | 0.204 | 0.031 | 0.103 | 0.216 | 1775 | 920 | 855 | 8 | W4-08 | 26-0402 (2 stators) |
| RW-HFSDG-081x182 | rect | heavy film + single Dacron-glass | 0.081 | 0.182 | 0.031 | 0.093 | 0.194 | 1330 | 310 | 1020 | 8 | W2-06 | 26-0402 (2 stators) |
| RW-HFSDG-102x204 | rect | heavy film + single Dacron-glass | 0.102 | 0.204 | 0.031 | 0.114 | 0.216 | 1510 | 400 | 1110 | 8 | W1-07 | 26-0388 hoist motor |
| RW-HFSDG-072x162 | rect | heavy film + single Dacron-glass | 0.072 | 0.162 | 0.02 | 0.084 | 0.174 | 1480 | 220 | 1260 | 8 | W3-02 | 26-0371 cement mill |
| RW-HF-102x204 | rect | heavy film | 0.102 | 0.204 | 0.031 | 0.107 | 0.209 | 1400 | 220 | 1180 | 6 | W4-15 | 26-0411 |
| RW-HF-081x182 | rect | heavy film | 0.081 | 0.182 | 0.031 | 0.086 | 0.187 | 1650 | 0 | 1650 | 6 | W2-08 |   |
| RW-HF-091x182 | rect | heavy film | 0.091 | 0.182 | 0.031 | 0.096 | 0.187 | 890 | 0 | 890 | 6 | W1-07 |   |
| RW-HF-081x204 | rect | heavy film | 0.081 | 0.204 | 0.031 | 0.086 | 0.209 | 1280 | 300 | 980 | 6 | W4-10 | 26-0409 |
| RW-DDG-081x177 | rect | double Dacron-glass | 0.081 | 0.177 | 0.031 | 0.101 | 0.197 | 720 | 0 | 720 | 14 | W4-11 |   |
| RW-DDG-091x204 | rect | double Dacron-glass | 0.091 | 0.204 | 0.031 | 0.111 | 0.224 | 505 | 0 | 505 | 14 | W3-04 |   |
| RW-DDG-072x182 | rect | double Dacron-glass | 0.072 | 0.182 | 0.02 | 0.092 | 0.202 | 480 | 480 | 0 | 14 | W1-09 | 26-0402 (2 stators) |
| RW-BARE-081x182 | rect | bare | 0.081 | 0.182 | 0.031 | 0.081 | 0.182 | 300 | 0 | 300 | 5 | W1-09 |   |
| RW-BARE-125x500 | rect | bare | 0.125 | 0.5 | 0.031 | 0.125 | 0.5 | 415 | 60 | 355 | 5 | W4-04 | 26-0388 hoist motor |
| RW-BARE-188x750 | rect | bare | 0.188 | 0.75 | 0.031 | 0.188 | 0.75 | 260 | 0 | 260 | 5 | W4-03 |   |
| RD-HIR-14 | round | inverter-duty film | 0.0641 |   |   | 0.0674 |   | 2100 | 300 | 1800 | 3 | W2-04 | 26-0395 |
| RD-HIR-15 | round | inverter-duty film | 0.0571 |   |   | 0.0604 |   | 1850 | 0 | 1850 | 3 | W3-10 |   |
| RD-HIR-16 | round | inverter-duty film | 0.0508 |   |   | 0.0541 |   | 2600 | 900 | 1700 | 3 | W4-12 | 26-0395 |
| RD-HIR-17 | round | inverter-duty film | 0.0453 |   |   | 0.0486 |   | 1900 | 250 | 1650 | 3 | W1-15 | 26-0411 |
| RD-HIR-18 | round | inverter-duty film | 0.0403 |   |   | 0.0436 |   | 3100 | 400 | 2700 | 3 | W3-03 | 26-0411 |
| RD-HIR-19 | round | inverter-duty film | 0.0359 |   |   | 0.0392 |   | 1400 | 0 | 1400 | 3 | W4-13 |   |

**Sheet: Slots**

| Slot gauge record and the one-coil limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T. Richardson, form QA-22, 7/6 and 7/7/2026. The same coil must enter every slot of both stators, so the tightest slot of either one governs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tightest slot, Unit 1 |   |   |   |   |   | 0.557 | slot 29 ODE |   |   |   |   |   |   |   |   |
| Tightest slot, Unit 2, with the later reading of slot 62 |   |   |   |   |   | 0.5525 | slot 17 ODE, flared end laminations, pressed back once. Not nominal 0.562 |   |   |   |   |   |   |   |   |
| Tightest reading of any slot, governs |   |   |   |   |   | 0.5525 | used for EP-07 5.3 |   |   |   |   |   |   |   |   |
| Tightest reading if the 7/7 sheet is used for slot 62 as written |   |   |   |   |   | 0.545 | slot 62 MID before filing. Selected coil also clears this |   |   |   |   |   |   |   |   |
| Shallowest slot reading of either stator |   |   |   |   |   | 2.402 | Unit 2 slot 40 ODE, confirmed true depth |   |   |   |   |   |   |   |   |
| Widest coil allowed |   |   |   |   |   | 0.5425 |   |   |   |   |   |   |   |   |   |
| Tallest coil side allowed |   |   |   |   |   | 1.0135 |   |   |   |   |   |   |   |   |   |
| Unit 1, job 26-0417 |   |   |   |   |   |   |   |   |   | Unit 2, job 26-0418 |   |   |   |   |   |
| Slot | Width DE | Width MID | Width ODE | Depth DE | Depth ODE | Later MID reading | Least width | Least depth | Remarks | Slot | Width DE | Width MID | Width ODE | Depth DE | Depth ODE |
| 1 | 0.5615 | 0.5595 | 0.56 | 2.409 | 2.407 |   | 0.5595 | 2.407 | Slot 1 at 12 o'clock, conn. end | 1 | 0.5615 | 0.5585 | 0.5585 | 2.409 | 2.406 |
| 2 | 0.561 | 0.5605 | 0.56 | 2.406 | 2.41 |   | 0.56 | 2.406 |   | 2 | 0.5595 | 0.5605 | 0.559 | 2.409 | 2.408 |
| 3 | 0.561 | 0.5605 | 0.5605 | 2.41 | 2.409 |   | 0.5605 | 2.409 |   | 3 | 0.561 | 0.5575 | 0.558 | 2.411 | 2.411 |
| 4 | 0.561 | 0.561 | 0.5595 | 2.412 | 2.41 |   | 0.5595 | 2.41 |   | 4 | 0.56 | 0.559 | 0.5605 | 2.408 | 2.413 |
| 5 | 0.56 | 0.56 | 0.559 | 2.409 | 2.409 |   | 0.559 | 2.409 |   | 5 | 0.5595 | 0.5615 | 0.561 | 2.41 | 2.409 |
| 6 | 0.5595 | 0.559 | 0.5605 | 2.411 | 2.409 |   | 0.559 | 2.409 |   | 6 | 0.558 | 0.5575 | 0.559 | 2.41 | 2.409 |
| 7 | 0.559 | 0.5615 | 0.5595 | 2.416 | 2.411 |   | 0.559 | 2.411 |   | 7 | 0.562 | 0.558 | 0.558 | 2.407 | 2.407 |
| 8 | 0.562 | 0.562 | 0.5605 | 2.409 | 2.407 |   | 0.5605 | 2.407 |   | 8 | 0.5595 | 0.56 | 0.5595 | 2.409 | 2.411 |
| 9 | 0.56 | 0.5605 | 0.5595 | 2.412 | 2.41 |   | 0.5595 | 2.41 |   | 9 | 0.559 | 0.561 | 0.5585 | 2.408 | 2.413 |
| 10 | 0.561 | 0.562 | 0.5585 | 2.408 | 2.405 |   | 0.5585 | 2.405 |   | 10 | 0.56 | 0.5585 | 0.5585 | 2.411 | 2.409 |
| 11 | 0.56 | 0.5595 | 0.5615 | 2.411 | 2.408 |   | 0.5595 | 2.408 |   | 11 | 0.5595 | 0.5585 | 0.56 | 2.414 | 2.41 |
| 12 | 0.5625 | 0.56 | 0.5605 | 2.409 | 2.407 |   | 0.56 | 2.407 |   | 12 | 0.559 | 0.5585 | 0.5595 | 2.411 | 2.408 |
| 13 | 0.5605 | 0.56 | 0.56 | 2.411 | 2.408 |   | 0.56 | 2.408 |   | 13 | 0.5595 | 0.558 | 0.559 | 2.409 | 2.414 |
| 14 | 0.5605 | 0.5605 | 0.5605 | 2.409 | 2.409 |   | 0.5605 | 2.409 |   | 14 | 0.5585 | 0.5595 | 0.559 | 2.41 | 2.407 |
| 15 | 0.56 | 0.5605 | 0.5605 | 2.411 | 2.407 |   | 0.56 | 2.407 |   | 15 | 0.559 | 0.562 | 0.5585 | 2.408 | 2.409 |
| 16 | 0.5605 | 0.561 | 0.56 | 2.406 | 2.409 |   | 0.56 | 2.406 |   | 16 | 0.5615 | 0.559 | 0.56 | 2.407 | 2.41 |
| 17 | 0.559 | 0.56 | 0.561 | 2.407 | 2.412 |   | 0.559 | 2.407 |   | 17 | 0.561 | 0.56 | 0.5525 | 2.413 | 2.407 |
| 18 | 0.5605 | 0.56 | 0.5605 | 2.407 | 2.408 |   | 0.56 | 2.407 |   | 18 | 0.559 | 0.5555 | 0.558 | 2.409 | 2.408 |
| 19 | 0.5605 | 0.561 | 0.561 | 2.41 | 2.406 |   | 0.5605 | 2.406 |   | 19 | 0.5585 | 0.558 | 0.559 | 2.409 | 2.409 |
| 20 | 0.56 | 0.5605 | 0.56 | 2.41 | 2.412 |   | 0.56 | 2.41 |   | 20 | 0.5605 | 0.56 | 0.5595 | 2.407 | 2.411 |
| 21 | 0.561 | 0.5605 | 0.5605 | 2.41 | 2.41 |   | 0.5605 | 2.41 |   | 21 | 0.559 | 0.5595 | 0.5595 | 2.413 | 2.409 |
| 22 | 0.56 | 0.559 | 0.5615 | 2.414 | 2.408 |   | 0.559 | 2.408 |   | 22 | 0.558 | 0.5605 | 0.56 | 2.408 | 2.409 |
| 23 | 0.5605 | 0.562 | 0.56 | 2.408 | 2.408 |   | 0.56 | 2.408 |   | 23 | 0.5605 | 0.56 | 0.5595 | 2.413 | 2.414 |
| 24 | 0.5605 | 0.56 | 0.56 | 2.411 | 2.409 |   | 0.56 | 2.409 |   | 24 | 0.558 | 0.56 | 0.5605 | 2.413 | 2.412 |
| 25 | 0.56 | 0.56 | 0.56 | 2.406 | 2.412 |   | 0.56 | 2.406 |   | 25 | 0.5575 | 0.559 | 0.56 | 2.412 | 2.409 |
| 26 | 0.56 | 0.559 | 0.5605 | 2.412 | 2.407 |   | 0.559 | 2.407 |   | 26 | 0.558 | 0.559 | 0.5605 | 2.416 | 2.406 |
| 27 | 0.561 | 0.5615 | 0.5615 | 2.411 | 2.408 |   | 0.561 | 2.408 |   | 27 | 0.5575 | 0.5595 | 0.557 | 2.407 | 2.413 |
| 28 | 0.5615 | 0.56 | 0.56 | 2.41 | 2.407 |   | 0.56 | 2.407 |   | 28 | 0.5615 | 0.5595 | 0.559 | 2.41 | 2.408 |
| 29 | 0.562 | 0.5605 | 0.557 | 2.41 | 2.412 |   | 0.557 | 2.41 | tight, no burr, lams slightly proud | 29 | 0.559 | 0.561 | 0.559 | 2.409 | 2.409 |
| 30 | 0.5585 | 0.5605 | 0.56 | 2.412 | 2.408 |   | 0.5585 | 2.408 |   | 30 | 0.5585 | 0.5615 | 0.558 | 2.407 | 2.409 |
| 31 | 0.5615 | 0.5585 | 0.56 | 2.411 | 2.411 |   | 0.5585 | 2.411 |   | 31 | 0.5615 | 0.5585 | 0.559 | 2.41 | 2.409 |
| 32 | 0.5595 | 0.561 | 0.56 | 2.412 | 2.409 |   | 0.5595 | 2.409 |   | 32 | 0.5585 | 0.5605 | 0.56 | 2.41 | 2.407 |
| 33 | 0.5605 | 0.5605 | 0.5605 | 2.412 | 2.408 |   | 0.5605 | 2.408 |   | 33 | 0.5595 | 0.5615 | 0.559 | 2.412 | 2.411 |
| 34 | 0.56 | 0.5585 | 0.5605 | 2.41 | 2.409 |   | 0.5585 | 2.409 |   | 34 | 0.56 | 0.5585 | 0.559 | 2.409 | 2.41 |
| 35 | 0.5615 | 0.56 | 0.5605 | 2.408 | 2.41 |   | 0.56 | 2.408 |   | 35 | 0.56 | 0.559 | 0.558 | 2.411 | 2.41 |
| 36 | 0.5595 | 0.5605 | 0.5585 | 2.413 | 2.413 |   | 0.5585 | 2.413 |   | 36 | 0.555 | 0.56 | 0.56 | 2.41 | 2.407 |
| 37 | 0.56 | 0.5605 | 0.561 | 2.408 | 2.409 |   | 0.56 | 2.408 |   | 37 | 0.5585 | 0.5585 | 0.558 | 2.411 | 2.413 |
| 38 | 0.559 | 0.5595 | 0.5605 | 2.41 | 2.409 |   | 0.559 | 2.409 |   | 38 | 0.5585 | 0.5585 | 0.5585 | 2.409 | 2.413 |
| 39 | 0.5615 | 0.5605 | 0.5585 | 2.413 | 2.409 |   | 0.5585 | 2.409 |   | 39 | 0.561 | 0.558 | 0.559 | 2.411 | 2.407 |
| 40 | 0.5605 | 0.5585 | 0.5615 | 2.411 | 2.407 |   | 0.5585 | 2.407 |   | 40 | 0.56 | 0.5565 | 0.5595 | 2.409 | 2.402 |
| 41 | 0.56 | 0.558 | 0.559 | 2.407 | 2.411 |   | 0.558 | 2.407 |   | 41 | 0.558 | 0.5605 | 0.5585 | 2.41 | 2.41 |
| 42 | 0.56 | 0.5595 | 0.559 | 2.407 | 2.411 |   | 0.559 | 2.407 |   | 42 | 0.56 | 0.558 | 0.5605 | 2.408 | 2.406 |
| 43 | 0.561 | 0.559 | 0.5605 | 2.408 | 2.406 |   | 0.559 | 2.406 |   | 43 | 0.5595 | 0.559 | 0.559 | 2.409 | 2.413 |
| 44 | 0.5605 | 0.561 | 0.5615 | 2.408 | 2.409 |   | 0.5605 | 2.408 |   | 44 | 0.5575 | 0.5595 | 0.5595 | 2.41 | 2.404 |
| 45 | 0.5595 | 0.56 | 0.56 | 2.41 | 2.41 |   | 0.5595 | 2.41 |   | 45 | 0.5585 | 0.558 | 0.559 | 2.41 | 2.408 |
| 46 | 0.562 | 0.56 | 0.5595 | 2.409 | 2.408 |   | 0.5595 | 2.408 |   | 46 | 0.5585 | 0.558 | 0.559 | 2.408 | 2.408 |
| 47 | 0.56 | 0.561 | 0.5595 | 2.413 | 2.41 |   | 0.5595 | 2.41 |   | 47 | 0.559 | 0.5605 | 0.5605 | 2.41 | 2.409 |
| 48 | 0.561 | 0.561 | 0.5605 | 2.411 | 2.412 |   | 0.5605 | 2.411 |   | 48 | 0.559 | 0.559 | 0.56 | 2.411 | 2.41 |
| 49 | 0.5605 | 0.56 | 0.561 | 2.412 | 2.406 |   | 0.56 | 2.406 |   | 49 | 0.5605 | 0.561 | 0.5595 | 2.408 | 2.409 |

… (35 more rows and more columns in the original file)

**Sheet: Baseline**

| Baseline: the factory winding, and why Unit 2 ran hot |   |   |   |   |
|---|---|---|---|---|
| Checks that EP-07 reproduces the OEM test data before it is trusted for the new winding. |   |   |   |   |
| Quantity | Unit 1, factory 1-9 | Unit 2, 2007 1-8 | Unit | Note |
| Series turns per phase T | 140 | 140 |   | EP-07 section 3 |
| Pitch factor Kp | 0.9309 | 0.866 |   |   |
| Effective turns T Kp Kd | 124.565 | 115.887 |   |   |
| Flux per pole | 4,001,637.38 | 4,301,281.66 | lines | At 2,300 V |
| Flux relative to factory | 1 | 1.0749 |   | The 2007 rewind dropped one slot of throw and kept 10 turns, so the iron works 7.5 percent harder |
| Gap density | 47.1669 | 50.6988 | kl/sq in |   |
| Tooth density | 90.036 | 96.7779 | kl/sq in |   |
| Core density | 62.2791 | 66.9426 | kl/sq in |   |
| No-load amps, straight scaling | 46.8 | 54.0712 | A | Station reads 47 on Unit 1 and 55 to 56 on Unit 2 |
| No-load amps reported by station | 47 | 55.5 | A | S. West email |
| Saturation exponent on flux, from Unit 2 |   | 1.3612 |   | Used only to predict the no-load current of the new winding |
| Turn copper area A | 0.0287 | 0.0287 | sq in | EP-07 5.4 |
| sin alpha | 0.4832 |   |   | EP-07 section 6 |
| Mean length of turn | 53.9285 |   | in |   |
| End-turn extension | 5.1572 |   | in | Measured 5.15 / 5.10 in. Agrees |
| Line-to-line resistance at 25 °C | 0.1821 |   | ohm | OEM measured 0.182. Agrees |
| Slot copper heat w at 600 hp | 1.6146 |   | W/in | EP-07 7.1 |
| Groundwall drop, original | 4.3674 |   | °C | EP-07 7.1 |
| Stator heat Q, original | 14.985 |   | kW | EP-07 7.1 |
| Locked-rotor kVA at 2,300 V | 3314.45 | 3829.41 | kVA | Basis of design says about 3,300. Agrees |

**Sheet: Windings**

| Windings considered |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All at 4,000 V wye and the Inputs sheet horsepower. Change turns, circuits, throw or wire in the cream cells. The first column is the selected winding from the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | A | B | C | D | E | F | G | H | I | J | K | Limit |
| Winding | Selected | Pencil note in strip report | 9 turns, short throw | 8 turns, original throw | 8 turns, longer throw | 7 turns, longest throw | Old coil, circuits in series | 2 circuits, 17 turns | 2 circuits, 16 turns | 2 circuits, 18 turns | 4 circuits, 34 turns |   |
| Turns per coil N | 8 | 9 | 9 | 8 | 8 | 7 | 10 | 17 | 16 | 18 | 34 |   |
| Circuits a | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 4 |   |
| Throw y, slots | 9 | 8 | 7 | 8 | 10 | 10 | 8 | 8 | 9 | 7 | 8 |   |
| Wire (best stock size tried) | RW-HFSDG-081x175 | RW-HFSDG-067x177 | RW-HFSDG-067x177 | RW-HFSDG-081x175 | RW-HFSDG-081x175 | RW-HFSDG-091x177 | RW-HFSDG-057x182 | RW-HFSDG-051x162 | RW-HFSDG-051x162 | RW-HFSDG-051x162 | RW-HFSDG-051x162 |   |
| Strands wide | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |   |
| Strands high | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| Series turns per phase T | 224 | 252 | 252 | 224 | 224 | 196 | 280 | 238 | 224 | 252 | 238 |   |
| Pitch factor Kp | 0.9749 | 0.9309 | 0.866 | 0.9309 | 0.9972 | 0.9972 | 0.9309 | 0.9309 | 0.9749 | 0.866 | 0.9309 |   |
| Effective turns T Kp Kd | 208.736 | 224.217 | 208.597 | 199.304 | 213.505 | 186.817 | 249.13 | 211.76 | 208.736 | 208.597 | 211.76 |   |
| Flux per pole, lines | 4,153,059.78 | 3,866,316.31 | 4,155,827.69 | 4,349,605.85 | 4,060,287.29 | 4,640,328.33 | 3,479,684.68 | 4,093,746.68 | 4,153,059.78 | 4,155,827.69 | 4,093,746.68 |   |
| Flux ratio r to factory winding | 1.0378 | 0.9662 | 1.0385 | 1.087 | 1.0147 | 1.1596 | 0.8696 | 1.023 | 1.0378 | 1.0385 | 1.023 |   |
| Gap density, kl/sq in | 48.9517 | 45.5719 | 48.9844 | 51.2684 | 47.8582 | 54.6951 | 41.0147 | 48.2526 | 48.9517 | 48.9844 | 48.2526 |   |
| Tooth density, kl/sq in | 93.443 | 86.9913 | 93.5052 | 97.8652 | 91.3556 | 104.406 | 78.2922 | 92.1084 | 93.443 | 93.5052 | 92.1084 |   |
| Core density, kl/sq in | 64.6358 | 60.1731 | 64.6789 | 67.6947 | 63.1919 | 72.2194 | 54.1558 | 63.7127 | 64.6358 | 64.6789 | 63.7127 |   |
| Performance (EP-07 section 4) |   |   |   |   |   |   |   |   |   |   |   |   |
| Equivalent load on OEM curve hp / r², hp | 649.886 | 749.857 | 649.02 | 592.48 | 679.923 | 520.566 | 925.75 | 668.854 | 649.886 | 649.02 | 668.854 |   |
| Full load current, A | 97.3775 | 97.8868 | 97.378 | 97.5651 | 97.3629 | 99.3294 | 101.006 | 97.3682 | 97.3775 | 97.378 | 97.3682 |   |
| Full load speed, rpm | 889.169 | 887.502 | 889.183 | 890.125 | 888.668 | 891.324 | 884.571 | 888.852 | 889.169 | 889.183 | 888.852 |   |
| Full load torque, lb-ft | 4134.65 | 4142.41 | 4134.58 | 4130.2 | 4136.98 | 4124.65 | 4156.14 | 4136.12 | 4134.65 | 4134.58 | 4136.12 |   |
| Breakdown torque, % of new full load | 195.562 | 169.172 | 195.826 | 214.741 | 186.817 | 244.735 | 136.577 | 189.948 | 195.562 | 195.826 | 189.948 |   |
| Locked-rotor torque, % of new full load | 77.4868 | 67.0303 | 77.5913 | 85.086 | 74.0219 | 96.9706 | 54.1152 | 75.2625 | 77.4868 | 77.5913 | 75.2625 |   |
| Starting kVA at 4,160 V bus | 3861.35 | 3346.55 | 3866.5 | 4235.48 | 3690.77 | 4820.59 | 2710.71 | 3751.85 | 3861.35 | 3866.5 | 3751.85 |   |
| Coil (EP-07 sections 5 and 6) |   |   |   |   |   |   |   |   |   |   |   |   |
| Bare strand thickness, in | 0.081 | 0.067 | 0.067 | 0.081 | 0.081 | 0.091 | 0.057 | 0.051 | 0.051 | 0.051 | 0.051 |   |
| Bare strand width, in | 0.175 | 0.177 | 0.177 | 0.175 | 0.175 | 0.177 | 0.182 | 0.162 | 0.162 | 0.162 | 0.162 |   |
| Coil side width Wc, in | 0.532 | 0.536 | 0.536 | 0.532 | 0.532 | 0.536 | 0.546 | 0.506 | 0.506 | 0.506 | 0.506 |   |
| Coil side height Hc, in | 1.01 | 0.991 | 0.991 | 1.01 | 1.01 | 0.973 | 0.984 | 1.463 | 1.386 | 1.54 | 2.772 |   |
| Slot stack, in | 2.395 | 2.357 | 2.357 | 2.395 | 2.395 | 2.321 | 2.343 | 3.301 | 3.147 | 3.455 | 5.919 |   |
| Turn copper area A, sq in | 0.0267 | 0.023 | 0.023 | 0.0267 | 0.0267 | 0.0306 | 0.0203 | 0.0161 | 0.0161 | 0.0161 | 0.0161 |   |
| Current density, A/sq in | 3646.97 | 4250.11 | 4228.02 | 3654 | 3646.43 | 3249.78 | 4973.52 | 3026.73 | 3027.02 | 3027.04 | 1513.37 |   |
| sin alpha | 0.4892 | 0.4922 | 0.4922 | 0.4892 | 0.4892 | 0.4922 | 0.4996 | 0.4698 | 0.4698 | 0.4698 | 0.4698 |   |
| Mean length of turn, in | 57.2375 | 54.1673 | 51.0816 | 54.1578 | 60.3172 | 60.3026 | 54.2744 | 54.7685 | 57.6573 | 51.8797 | 57.3865 |   |
| End-turn extension, in | 5.6498 | 5.2783 | 4.8987 | 5.2732 | 6.0264 | 6.0197 | 5.3324 | 5.5722 | 5.8526 | 5.2918 | 6.8812 |   |
| Line-to-line ohms at 25 °C | 0.6647 | 0.8204 | 0.7737 | 0.6289 | 0.7005 | 0.5353 | 1.0358 | 0.5609 | 0.5558 | 0.5626 | 0.2939 |   |
| Temperature rise (EP-07 section 7) |   |   |   |   |   |   |   |   |   |   |   |   |
| Stator I²R at 95 °C, kW | 12.0047 | 14.9724 | 13.9731 | 11.4026 | 12.6468 | 10.059 | 20.1277 | 10.1281 | 10.0371 | 10.1603 | 5.3061 |   |
| Core loss, kW | 6.0318 | 5.2277 | 6.0399 | 6.6163 | 5.7654 | 7.5303 | 4.2344 | 5.8608 | 6.0318 | 6.0399 | 5.8608 |   |
| Stray load loss, kW | 4.7783 | 6.1109 | 6.0476 | 4.7967 | 4.7769 | 3.8065 | 8.0328 | 5.3932 | 4.7783 | 6.0476 | 5.3932 |   |
| Stator heat Q, kW | 20.4257 | 23.2556 | 23.0368 | 20.4172 | 20.8006 | 19.4925 | 28.3785 | 18.6855 | 18.4581 | 19.224 | 13.8635 |   |
| Groundwall drop, °C | 10.0503 | 13.3756 | 13.2369 | 10.0891 | 10.0473 | 8.1682 | 17.9103 | 6.9398 | 6.7987 | 7.0729 | 2.0843 |   |
| Rise by resistance near sea level, °C | 79.0663 | 91.9535 | 91.0755 | 79.0763 | 80.3302 | 74.0312 | 113.798 | 70.076 | 69.1664 | 72.0285 | 48.9275 |   |
| Bare copper with scrap, lb | 738.901 | 678.567 | 639.912 | 699.143 | 778.658 | 779.734 | 666.142 | 905.07 | 896.761 | 907.762 | 1896.67 |   |
| Free stock, lb | 1415 | 990 | 990 | 1415 | 1415 | 1060 | 410 | 640 | 640 | 640 | 640 |   |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |
| Breakdown torque | PASS | FAIL | PASS | PASS | PASS | PASS | FAIL | PASS | PASS | PASS | PASS | 175 |
| Starting kVA | PASS | PASS | PASS | FAIL | PASS | FAIL | PASS | PASS | PASS | PASS | PASS | 4000 |
| Flux densities | PASS | PASS | PASS | PASS | PASS | FAIL | PASS | PASS | PASS | PASS | PASS | 3 limits |
| Slot width | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | PASS | PASS | PASS | PASS | 0.5425 |
| Slot depth | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | FAIL | FAIL | 2.402 |
| Current density | PASS | FAIL | FAIL | PASS | PASS | PASS | FAIL | PASS | PASS | PASS | PASS | 3800 |
| End-turn extension | PASS | PASS | PASS | PASS | FAIL | FAIL | PASS | PASS | PASS | PASS | FAIL | 5.9 |
| Class F rise at altitude, 1.0 S.F. | PASS | FAIL | FAIL | PASS | PASS | PASS | FAIL | PASS | PASS | PASS | PASS | 84.9545 |
| Wire in stock | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | free lb |
| Result | PASS | FAIL 3 | FAIL 2 | FAIL 1 | FAIL 1 | FAIL 3 | FAIL 5 | FAIL 2 | FAIL 2 | FAIL 2 | FAIL 3 |   |
| Why | The only one that passes every check | Breakdown torque is under the NEMA minimum: not enough flux. Copper too thin | Flux is right, but nine turns leave room only for thin copper: too many amps per sq in and too hot | Too much flux: over the utility starting limit | Good flux, but the end turns hit the air baffle | Far over the starting limit | Flux 13 percent low: breakdown torque far short | Right flux, but turn tape on 17 turns will not fit the slot in any stocked wire | Same flux as selected, will not fit | Same flux as 9 turns 1-8, will not fit | Not close to fitting |   |
| Flux must land between the two torque and starting limits. Window for r: |   |   |   |   |   |   |   |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Wire**

| Wire selection for the selected turns, circuits and throw |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every rectangular wire in stock, laid as set on the Inputs sheet (strands wide and high). Same formulas as the Windings sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Covering | Bare thk | Bare width | Glass over film? | Wc | Clear to tightest slot | Hc | Stack | A, sq in | A/sq in | Mean turn | Extension | Rise, °C | Need, lb | Free, lb |
| RW-HFSDG-064x162 | heavy film + single Dacron-glass | 0.064 | 0.162 | yes | 0.506 | 0.0465 | 0.874 | 2.123 | 0.02 | 4856.83 | 56.6333 | 5.3406 | 96.8578 | 548.981 | 910 |
| RW-HFSDG-064x182 | heavy film + single Dacron-glass | 0.064 | 0.182 | yes | 0.546 | 0.0065 | 0.874 | 2.123 | 0.0226 | 4306.91 | 57.1552 | 5.6097 | 89.1758 | 624.781 | 875 |
| RW-HFSDG-072x258 | heavy film + single Dacron-glass | 0.072 | 0.258 | yes | 0.698 | -0.1455 | 0.938 | 2.251 | 0.0365 | 2670.39 | 59.9673 | 6.8745 | 66.507 | 1057.25 | 870 |
| RW-HFSDG-081x258 | heavy film + single Dacron-glass | 0.081 | 0.258 | yes | 0.698 | -0.1455 | 1.01 | 2.395 | 0.0401 | 2425.53 | 60.1113 | 6.9465 | 62.8199 | 1166.78 | 940 |
| RW-HFSDG-085x175 | heavy film + single Dacron-glass | 0.085 | 0.175 | yes | 0.532 | 0.0205 | 1.042 | 2.459 | 0.0281 | 3465.28 | 57.3015 | 5.6818 | 76.3937 | 778.513 | 610 |
| RW-HFSDG-057x229 | heavy film + single Dacron-glass | 0.057 | 0.229 | yes | 0.64 | -0.0875 | 0.818 | 2.011 | 0.0257 | 3793.92 | 58.5484 | 6.2564 | 82.6745 | 726.548 | 410 |
| RW-HFSDG-064x204 | heavy film + single Dacron-glass | 0.064 | 0.204 | yes | 0.59 | -0.0375 | 0.874 | 2.123 | 0.0254 | 3829.9 | 57.806 | 5.9249 | 82.5904 | 710.597 | 760 |
| RW-HFSDG-114x204 | heavy film + single Dacron-glass | 0.114 | 0.204 | yes | 0.59 | -0.0375 | 1.274 | 2.923 | 0.0449 | 2170.56 | 58.606 | 6.3249 | 58.1204 | 1271.19 | 730 |
| RW-HFSDG-081x180 | heavy film + single Dacron-glass | 0.081 | 0.18 | yes | 0.542 | 0.0105 | 1.01 | 2.395 | 0.0275 | 3539.6 | 57.3722 | 5.7181 | 77.6059 | 763.108 | 475 |
| RW-HFSDG-051x162 | heavy film + single Dacron-glass | 0.051 | 0.162 | yes | 0.506 | 0.0465 | 0.77 | 1.915 | 0.0161 | 6054.05 | 56.4253 | 5.2366 | 114.994 | 438.8 | 640 |
| RW-HFSDG-129x258 | heavy film + single Dacron-glass | 0.129 | 0.258 | yes | 0.698 | -0.1455 | 1.394 | 3.163 | 0.0649 | 1500.08 | 60.8793 | 7.3305 | 49.2463 | 1910.7 | 900 |
| RW-HFSDG-072x175 | heavy film + single Dacron-glass | 0.072 | 0.175 | yes | 0.532 | 0.0205 | 0.938 | 2.251 | 0.0245 | 3972.39 | 57.0935 | 5.5778 | 84.0074 | 676.664 | 905 |
| RW-HFSDG-051x204 | heavy film + single Dacron-glass | 0.051 | 0.204 | yes | 0.59 | -0.0375 | 0.77 | 1.915 | 0.0204 | 4780.74 | 57.598 | 5.8209 | 96.8988 | 567.218 | 520 |
| RW-HFSDG-072x180 | heavy film + single Dacron-glass | 0.072 | 0.18 | yes | 0.542 | 0.0105 | 0.938 | 2.251 | 0.0252 | 3859.04 | 57.2282 | 5.6461 | 82.4479 | 698.182 | 1080 |
| RW-HFSDG-067x190 | heavy film + single Dacron-glass | 0.067 | 0.19 | yes | 0.562 | -0.0095 | 0.898 | 2.171 | 0.0248 | 3930.7 | 57.43 | 5.7458 | 83.7592 | 687.871 | 0 |
| RW-HFSDG-067x177 | heavy film + single Dacron-glass | 0.067 | 0.177 | yes | 0.536 | 0.0165 | 0.898 | 2.171 | 0.023 | 4228 | 57.0669 | 5.565 | 87.8671 | 635.459 | 990 |
| RW-HFSDG-064x177 | heavy film + single Dacron-glass | 0.064 | 0.177 | yes | 0.536 | 0.0165 | 0.874 | 2.123 | 0.022 | 4432.38 | 57.0189 | 5.541 | 90.9214 | 605.648 | 980 |
| RW-HFSDG-102x258 | heavy film + single Dacron-glass | 0.102 | 0.258 | yes | 0.698 | -0.1455 | 1.178 | 2.731 | 0.051 | 1910 | 60.4473 | 7.1145 | 55.2147 | 1489.98 | 460 |
| RW-HFSDG-081x129 | heavy film + single Dacron-glass | 0.081 | 0.129 | yes | 0.44 | 0.1125 | 1.01 | 2.395 | 0.0192 | 5058.86 | 56.1673 | 5.0626 | 98.493 | 522.72 | 560 |
| RW-HFSDG-081x175 | heavy film + single Dacron-glass | 0.081 | 0.175 | yes | 0.532 | 0.0205 | 1.01 | 2.395 | 0.0267 | 3646.97 | 57.2375 | 5.6498 | 79.0663 | 738.901 | 1415 |
| RW-HFSDG-081x162 | heavy film + single Dacron-glass | 0.081 | 0.162 | yes | 0.506 | 0.0465 | 1.01 | 2.395 | 0.0246 | 3959.25 | 56.9053 | 5.4766 | 83.3317 | 676.671 | 1230 |
| RW-HFSDG-091x177 | heavy film + single Dacron-glass | 0.091 | 0.177 | yes | 0.536 | 0.0165 | 1.09 | 2.555 | 0.0306 | 3185.92 | 57.4509 | 5.757 | 72.3464 | 848.984 | 1060 |
| RW-HFSDG-091x229 | heavy film + single Dacron-glass | 0.091 | 0.229 | yes | 0.64 | -0.0875 | 1.09 | 2.555 | 0.04 | 2432.68 | 59.0924 | 6.5284 | 62.3626 | 1143.63 | 650 |
| RW-HFSDG-091x162 | heavy film + single Dacron-glass | 0.091 | 0.162 | yes | 0.506 | 0.0465 | 1.09 | 2.555 | 0.0278 | 3498.39 | 57.0653 | 5.5566 | 76.5611 | 767.965 | 890 |
| RW-HFSDG-085x190 | heavy film + single Dacron-glass | 0.085 | 0.19 | yes | 0.562 | -0.0095 | 1.042 | 2.459 | 0.0307 | 3176.99 | 57.718 | 5.8898 | 72.502 | 855.33 | 1185 |
| RW-HFSDG-081x177 | heavy film + single Dacron-glass | 0.081 | 0.177 | yes | 0.536 | 0.0165 | 1.01 | 2.395 | 0.027 | 3603.25 | 57.2909 | 5.677 | 78.4712 | 748.565 | 945 |
| RW-HFSDG-057x182 | heavy film + single Dacron-glass | 0.057 | 0.182 | yes | 0.546 | 0.0065 | 0.818 | 2.011 | 0.0203 | 4794.87 | 57.0432 | 5.5537 | 96.5402 | 560.1 | 410 |
| RW-HFSDG-072x204 | heavy film + single Dacron-glass | 0.072 | 0.204 | yes | 0.59 | -0.0375 | 0.938 | 2.251 | 0.0287 | 3394.18 | 57.934 | 5.9889 | 76.103 | 803.595 | 485 |
| RW-HFSDG-102x182 | heavy film + single Dacron-glass | 0.102 | 0.182 | yes | 0.546 | 0.0065 | 1.178 | 2.731 | 0.0355 | 2744.66 | 57.7632 | 5.9137 | 66.0258 | 990.834 | 840 |
| RW-HFSDG-081x204 | heavy film + single Dacron-glass | 0.081 | 0.204 | yes | 0.59 | -0.0375 | 1.01 | 2.395 | 0.0314 | 3101.3 | 58.078 | 6.0609 | 71.6902 | 881.669 | 640 |
| RW-HFSDG-081x190 | heavy film + single Dacron-glass | 0.081 | 0.19 | yes | 0.562 | -0.0095 | 1.01 | 2.395 | 0.0291 | 3342.75 | 57.654 | 5.8578 | 74.9391 | 812.012 | 1245 |
| RW-HFSDG-091x204 | heavy film + single Dacron-glass | 0.091 | 0.204 | yes | 0.59 | -0.0375 | 1.09 | 2.555 | 0.0355 | 2744.66 | 58.238 | 6.1409 | 66.4562 | 998.978 | 855 |
| RW-HFSDG-081x182 | heavy film + single Dacron-glass | 0.081 | 0.182 | yes | 0.546 | 0.0065 | 1.01 | 2.395 | 0.0278 | 3498.39 | 57.4272 | 5.7457 | 77.0465 | 772.835 | 1020 |
| RW-HFSDG-102x204 | heavy film + single Dacron-glass | 0.102 | 0.204 | yes | 0.59 | -0.0375 | 1.178 | 2.731 | 0.04 | 2436.45 | 58.414 | 6.2289 | 61.9654 | 1128.75 | 1110 |
| RW-HFSDG-072x162 | heavy film + single Dacron-glass | 0.072 | 0.162 | yes | 0.506 | 0.0465 | 0.938 | 2.251 | 0.0226 | 4300.82 | 56.7613 | 5.4046 | 88.5469 | 621.354 | 1260 |
| RW-HF-102x204 | heavy film | 0.102 | 0.204 | no | 0.576 | -0.0235 | 1.122 | 2.619 | 0.04 | 2436.45 | 58.0855 | 6.0702 | 62.0513 | 1122.4 | 1180 |
| RW-HF-081x182 | heavy film | 0.081 | 0.182 | no | 0.532 | 0.0205 | 0.954 | 2.283 | 0.0278 | 3498.39 | 57.1255 | 5.5938 | 77.2915 | 768.775 | 1650 |
| RW-HF-091x182 | heavy film | 0.091 | 0.182 | no | 0.532 | 0.0205 | 1.034 | 2.443 | 0.0315 | 3093.81 | 57.2855 | 5.6738 | 71.2877 | 871.743 | 890 |
| RW-HF-081x204 | heavy film | 0.081 | 0.204 | no | 0.576 | -0.0235 | 0.954 | 2.283 | 0.0314 | 3101.3 | 57.7495 | 5.9022 | 71.869 | 876.682 | 980 |
| RW-DDG-081x177 | double Dacron-glass | 0.081 | 0.177 | no | 0.552 | 0.0005 | 1.074 | 2.523 | 0.027 | 3603.25 | 57.639 | 5.8515 | 78.2276 | 753.113 | 720 |
| RW-DDG-091x204 | double Dacron-glass | 0.091 | 0.204 | no | 0.606 | -0.0535 | 1.154 | 2.683 | 0.0355 | 2744.66 | 58.6251 | 6.3252 | 66.3471 | 1005.62 | 505 |
| RW-DDG-072x182 | double Dacron-glass | 0.072 | 0.182 | no | 0.562 | -0.0095 | 1.002 | 2.379 | 0.0255 | 3815.49 | 57.638 | 5.8498 | 81.554 | 711.206 | 0 |
| RW-BARE-081x182 | bare | 0.081 | 0.182 | no | 0.522 | 0.0305 | 0.914 | 2.203 | 0.0278 | 3498.39 | 56.9147 | 5.4865 | 77.4965 | 765.938 | 300 |
| RW-BARE-125x500 | bare | 0.125 | 0.5 | no | 1.158 | -0.6055 | 1.266 | 2.907 | 0.1234 | 789.435 | 111.805 | 22.0454 | 46.9883 | 6667.77 | 355 |
| RW-BARE-188x750 | bare | 0.188 | 0.75 | no | 1.658 | -1.1055 | 1.77 | 3.915 | 0.2804 | 347.342 |   |   |   |   | 260 |
| Two sizes pass. 0.081 x 0.177 has about 1 percent more copper and runs about half a degree cooler. 0.081 x 0.175 is selected because its coil is 0.004 in narrower: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| it clears slot 62 of Unit 2 even at the 0.545 the gauge sheet still shows, so the coil size does not depend on the core repair or the re-gauge. It also has 1,415 lb free with no other job on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0.081 x 0.182 would fit Unit 1 but not slot 17 of Unit 2. 0.081 x 0.180 fits both but there is not enough of it, and one job is wound from one wire size (EP-07 5.6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rating**

| Selected winding: performance and temperature rise by load |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same method as the Windings sheet. Rise is the value near sea level (EP-07 7.4), so the limit is the NEMA limit times the altitude factor. |   |   |   |   |   |   |   |   |   |   |
| Load | Margin check | Old rating | Pump, low forebay | Pump, normal | Pump, full | Pump, runout | New rating | Margin check | Margin check | At 1.15 S.F. |
| Load, hp | 550 | 600 | 629 | 651 | 664 | 682 | 700 | 725 | 750 | 805 |
| Load / r², hp | 510.625 | 557.045 | 583.969 | 604.394 | 616.463 | 633.175 | 649.886 | 673.096 | 696.306 | 747.369 |
| Line current at 4,000 V, A | 78.2669 | 84.3236 | 87.8364 | 90.5842 | 92.3865 | 94.882 | 97.3775 | 100.844 | 104.377 | 112.546 |
| Full load speed, rpm | 891.49 | 890.716 | 890.267 | 889.927 | 889.726 | 889.447 | 889.169 | 888.782 | 888.395 | 887.544 |
| Current density, A/sq in | 2931.24 | 3158.08 | 3289.64 | 3392.55 | 3460.05 | 3553.51 | 3646.97 | 3776.78 | 3909.11 | 4215.08 |
| Stator I²R at 95 °C, kW | 7.7551 | 9.0018 | 9.7675 | 10.3882 | 10.8056 | 11.3973 | 12.0047 | 12.8745 | 13.7924 | 16.0361 |
| Core loss, kW | 6.0318 | 6.0318 | 6.0318 | 6.0318 | 6.0318 | 6.0318 | 6.0318 | 6.0318 | 6.0318 | 6.0318 |
| Stray load loss, kW | 3.0868 | 3.5831 | 3.8878 | 4.1349 | 4.301 | 4.5365 | 4.7783 | 5.1245 | 5.4899 | 6.3829 |
| Stator heat Q, kW | 15.3304 | 16.8252 | 17.7432 | 18.4874 | 18.988 | 19.6974 | 20.4257 | 21.4685 | 22.5692 | 25.2593 |
| Groundwall drop, °C | 6.4926 | 7.5364 | 8.1774 | 8.697 | 9.0465 | 9.5418 | 10.0503 | 10.7785 | 11.547 | 13.4254 |
| Rise by resistance near sea level, °C | 58.2922 | 64.3867 | 68.1296 | 71.1638 | 73.2047 | 76.097 | 79.0663 | 83.3182 | 87.8057 | 98.7738 |
| Expected rise at site, °C | 72.0465 | 79.5791 | 84.2052 | 87.9553 | 90.4777 | 94.0524 | 97.7224 | 102.978 | 108.524 | 122.08 |
| Expected average winding temperature at max ambient, °C | 112.046 | 119.579 | 124.205 | 127.955 | 130.478 | 134.052 | 137.722 | 142.978 | 148.524 | 162.08 |
| What can go on the nameplate |   |   |   |   |   |   |   |   |   |   |
| Nameplate claim | Table limit | Limit tested near sea level | Calculated rise | Margin | Result |   |   |   |   |   |
| Class B, 80 °C, 1.0 S.F. at the new horsepower | 80 | 64.7273 | 79.0663 | -14.339 | FAIL |   |   |   |   |   |
| Class B at 1.15 S.F. load | 90 | 72.8182 | 98.7738 | -25.9556 | FAIL |   |   |   |   |   |
| Class F, 105 °C, 1.0 S.F. at the new horsepower | 105 | 84.9545 | 79.0663 | 5.8883 | PASS |   |   |   |   |   |
| Class F at 1.15 S.F. load | 115 | 93.0455 | 98.7738 | -5.7284 | FAIL |   |   |   |   |   |
| Most horsepower with Class F rise at this site, 1.0 S.F. | 734.621 | Straight line between the neighbouring columns above. Margin over the 700 hp rating, not a rating offered. |   |   |   |   |   |   |   |   |
| Most horsepower with Class B rise at this site, 1.0 S.F. | 602.638 | To keep Class B at 9,600 ft the motor would have to stay at about its old horsepower. |   |   |   |   |   |   |   |   |
| Nameplate and relay data |   |   |   |   |   |   |   |   |   |   |
| Full load current at 4,000 V, A | 97.3775 |   |   |   |   |   |   |   |   |   |
| Full load speed, rpm | 889.169 |   |   |   |   |   |   |   |   |   |
| Locked-rotor current at 4,000 V, A | 515.29 |   |   |   |   |   |   |   |   |   |
| Locked-rotor current at 4,160 V bus, A | 535.902 |   |   |   |   |   |   |   |   |   |
| Locked-rotor kVA at 4,000 V | 3570.04 |   |   |   |   |   |   |   |   |   |
| Starting kVA at 4,160 V bus | 3861.35 |   |   |   |   |   |   |   |   |   |
| Margin under the utility limit | 0.0347 |   |   |   |   |   |   |   |   |   |
| Locked-rotor kVA per hp | 5.1001 |   |   |   |   |   |   |   |   |   |
| Code letter (NEMA MG 1: E 4.5 to 5.0, F 5.0 to 5.6, G 5.6 to 6.3) | F |   |   |   |   |   |   |   |   |   |
| Rotor I²R, kW | 6.6974 |   |   |   |   |   |   |   |   |   |
| Total losses, kW | 34.7122 |   |   |   |   |   |   |   |   |   |
| Efficiency, calculated, % | 93.767 |   |   |   |   |   |   |   |   |   |
| Power factor, calculated, % | 82.5482 |   |   |   |   |   |   |   |   |   |
| No-load current at 4,000 V, A | 29.3765 |   |   |   |   |   |   |   |   |   |
| No-load watts at 4,000 V, kW (winding near 25 °C) | 12.0923 |   |   |   |   |   |   |   |   |   |
| Chart: Class F limit, 1.0 S.F., at 9,600 ft | 84.9545 | 84.9545 | 84.9545 | 84.9545 | 84.9545 | 84.9545 | 84.9545 | 84.9545 | 84.9545 | 84.9545 |
| Chart: Class B limit, 1.0 S.F., at 9,600 ft | 64.7273 | 64.7273 | 64.7273 | 64.7273 | 64.7273 | 64.7273 | 64.7273 | 64.7273 | 64.7273 | 64.7273 |

(1 chart on this sheet)

**Sheet: Core**

| Core loop tests and release limit for Unit 2 |   |   |   |   |   |
|---|---|---|---|---|---|
| R. Rivera, form TB-07. Back iron at 85 kl/sq in, 45 minutes. |   |   |   |   |   |
|   | Unit 1 before | Unit 1 after | Unit 2 before | Unit 2 after | Note |
| Date | 6/29/2026 | 7/8/2026 | 6/30/2026 | 7/8/2026 |   |
| Watts | 2310 | 2405 | 2810 | 3500 |   |
| Back iron weight, lb | 1190 | 1190 | 1190 | 1190 |   |
| Core temperature at start, °F | 71 | 74 | 72 | 75 | Start is in °F, end readings are in °C |
| Average back iron at end, °C | 36 | 37 | 39 | 43 |   |
| Hottest point at end, °C | 41 | 42 | 47 | 60 | Unit 2 hottest at slots 60 to 63, mid: the area of the lip in slot 62 |
| Watts per lb | 1.9412 | 2.021 | 2.3613 | 2.9412 | Same steel, same drawing: the two should match |
| Average rise in test, °C | 14.3333 | 13.6667 | 16.7778 | 19.1111 |   |
| Hot spot above average, °C | 5 | 5 | 8 | 17 | Limit set for this job: 10 |
| Change in watts through burnout |   | 0.0411 |   | 0.2456 | AR100: repair when over 20 percent. Oven was 680 °F on both, same load |
| Result |   | PASS |   | FAIL | Unit 2 core must be repaired and retested before any coil goes in |
| Watts against sound core (Unit 1 before burnout) | 1 | 1.0411 | 1.2165 | 1.5152 |   |
| Rise at 700 hp with this core, near sea level, °C | 79.0663 | 79.9045 | 83.4777 | 89.5655 | Core loss carried in proportion to loop watts. The heat run and the 5.60 kW belong to a sound core (EP-07 7.2) |
| Release limit for the Unit 2 loop test after repair |   |   |   |   |   |
| Core factor that keeps the full 3 °C method margin under the Class F limit | 1.1417 |   |   |   |   |
| Watts at that factor | 2637.36 |   |   |   |   |
| RELEASE: watts at or below (rounded down to 10) | 2630 |   |   |   |   |
| Core factor that puts the rise on the limit with no margin | 1.2889 |   |   |   |   |
| REJECT: watts above (rounded down to 10) | 2970 |   |   |   |   |
| AR100 limit by itself, 20 percent over the before-burnout reading | 3372 |   |   |   |   |
| The AR100 figure alone is too loose here. Its starting point, 2,810 W, was already 22 percent worse than Unit 1. |   |   |   |   |   |
| Between release and reject: hold, and bring the readings to engineering. Above reject: the 700 hp Class F plate cannot be supported on that core. |   |   |   |   |   |
| Slot 62 was filed on 7/9, after the 7/8 test. Filing can bridge laminations, so the 3,500 W reading no longer describes the core as it stands. A new test is needed either way. |   |   |   |   |   |

**Sheet: Connection**

| Connection check: 84 slots, 8 poles, 1 circuit wye |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each coil side is a vector at its slot angle. The three phases must come out equal and 120 degrees apart, and the winding factor must equal Kp x Kd. |   |   |   |   |   |   |   |   |   |   |   |
| Coil | Group | Phase | Polarity | Top slot | Bottom slot | cos part | sin part | Check | Phase A (T1) | Phase B (T2) | Phase C (T3) |
| 1 | 1 | A | 1 | 1 | 10 | 1.901 | -0.4339 | Coils | 28 | 28 | 28 |
| 2 | 1 | A | 1 | 2 | 11 | 1.9444 | 0.1457 | cos sum | 50.8756 | -35.4941 | -15.3815 |
| 3 | 1 | A | 1 | 3 | 12 | 1.8151 | 0.7124 | sin sum | 11.612 | 38.2535 | -49.8656 |
| 4 | 1 | A | 1 | 4 | 13 | 1.5245 | 1.2157 | Winding factor | 0.9319 | 0.9319 | 0.9319 |
| 5 | 2 | C | -1 | 5 | 14 | -1.0984 | -1.611 | Angle, electrical degrees | 12.8571 | 132.857 | -107.143 |
| 6 | 2 | C | -1 | 6 | 15 | -0.5747 | -1.8632 | Angle from phase A | 0 | 120 | 240 |
| 7 | 2 | C | -1 | 7 | 16 | -0 | -1.9499 | Kp x Kd from EP-07 | 0.9319 |   |   |
| 8 | 3 | B | 1 | 8 | 17 | -0.5747 | 1.8632 | Balanced and matches? | PASS |   |   |
| 9 | 3 | B | 1 | 9 | 18 | -1.0984 | 1.611 |   |   |   |   |
| 10 | 3 | B | 1 | 10 | 19 | -1.5245 | 1.2157 | Coil ends to join, per stator |   |   |   |
| 11 | 3 | B | 1 | 11 | 20 | -1.8151 | 0.7124 | All coil ends | 168 |   |   |
| 12 | 4 | A | -1 | 12 | 21 | 1.9444 | -0.1457 | Series joints inside groups | 60 |   |   |
| 13 | 4 | A | -1 | 13 | 22 | 1.901 | 0.4339 | Group jumpers | 21 |   |   |
| 14 | 4 | A | -1 | 14 | 23 | 1.6886 | 0.9749 | Leads plus neutral ends | 6 |   |   |
| 15 | 5 | C | 1 | 15 | 24 | -1.3262 | -1.4293 | Ends accounted for | 168 |   |   |
| 16 | 5 | C | 1 | 16 | 25 | -0.846 | -1.7568 | Agrees? | PASS |   |   |
| 17 | 5 | C | 1 | 17 | 26 | -0.2906 | -1.9281 |   |   |   |   |
| 18 | 5 | C | 1 | 18 | 27 | 0.2906 | -1.9281 |   |   |   |   |
| 19 | 6 | B | -1 | 19 | 28 | -0.846 | 1.7568 |   |   |   |   |
| 20 | 6 | B | -1 | 20 | 29 | -1.3262 | 1.4293 |   |   |   |   |
| 21 | 6 | B | -1 | 21 | 30 | -1.6886 | 0.9749 |   |   |   |   |
| 22 | 7 | A | 1 | 22 | 31 | 1.901 | -0.4339 |   |   |   |   |
| 23 | 7 | A | 1 | 23 | 32 | 1.9444 | 0.1457 |   |   |   |   |
| 24 | 7 | A | 1 | 24 | 33 | 1.8151 | 0.7124 |   |   |   |   |
| 25 | 7 | A | 1 | 25 | 34 | 1.5245 | 1.2157 |   |   |   |   |
| 26 | 8 | C | -1 | 26 | 35 | -1.0984 | -1.611 |   |   |   |   |
| 27 | 8 | C | -1 | 27 | 36 | -0.5747 | -1.8632 |   |   |   |   |
| 28 | 8 | C | -1 | 28 | 37 | 0 | -1.9499 |   |   |   |   |
| 29 | 9 | B | 1 | 29 | 38 | -0.5747 | 1.8632 |   |   |   |   |
| 30 | 9 | B | 1 | 30 | 39 | -1.0984 | 1.611 |   |   |   |   |
| 31 | 9 | B | 1 | 31 | 40 | -1.5245 | 1.2157 |   |   |   |   |
| 32 | 9 | B | 1 | 32 | 41 | -1.8151 | 0.7124 |   |   |   |   |
| 33 | 10 | A | -1 | 33 | 42 | 1.9444 | -0.1457 |   |   |   |   |
| 34 | 10 | A | -1 | 34 | 43 | 1.901 | 0.4339 |   |   |   |   |
| 35 | 10 | A | -1 | 35 | 44 | 1.6886 | 0.9749 |   |   |   |   |
| 36 | 11 | C | 1 | 36 | 45 | -1.3262 | -1.4293 |   |   |   |   |
| 37 | 11 | C | 1 | 37 | 46 | -0.846 | -1.7568 |   |   |   |   |
| 38 | 11 | C | 1 | 38 | 47 | -0.2906 | -1.9281 |   |   |   |   |
| 39 | 11 | C | 1 | 39 | 48 | 0.2906 | -1.9281 |   |   |   |   |
| 40 | 12 | B | -1 | 40 | 49 | -0.846 | 1.7568 |   |   |   |   |
| 41 | 12 | B | -1 | 41 | 50 | -1.3262 | 1.4293 |   |   |   |   |
| 42 | 12 | B | -1 | 42 | 51 | -1.6886 | 0.9749 |   |   |   |   |
| 43 | 13 | A | 1 | 43 | 52 | 1.901 | -0.4339 |   |   |   |   |
| 44 | 13 | A | 1 | 44 | 53 | 1.9444 | 0.1457 |   |   |   |   |
| 45 | 13 | A | 1 | 45 | 54 | 1.8151 | 0.7124 |   |   |   |   |
| 46 | 13 | A | 1 | 46 | 55 | 1.5245 | 1.2157 |   |   |   |   |
| 47 | 14 | C | -1 | 47 | 56 | -1.0984 | -1.611 |   |   |   |   |
| 48 | 14 | C | -1 | 48 | 57 | -0.5747 | -1.8632 |   |   |   |   |
| 49 | 14 | C | -1 | 49 | 58 | -0 | -1.9499 |   |   |   |   |
| 50 | 15 | B | 1 | 50 | 59 | -0.5747 | 1.8632 |   |   |   |   |
| 51 | 15 | B | 1 | 51 | 60 | -1.0984 | 1.611 |   |   |   |   |
| 52 | 15 | B | 1 | 52 | 61 | -1.5245 | 1.2157 |   |   |   |   |
| 53 | 15 | B | 1 | 53 | 62 | -1.8151 | 0.7124 |   |   |   |   |
| 54 | 16 | A | -1 | 54 | 63 | 1.9444 | -0.1457 |   |   |   |   |
| 55 | 16 | A | -1 | 55 | 64 | 1.901 | 0.4339 |   |   |   |   |
| 56 | 16 | A | -1 | 56 | 65 | 1.6886 | 0.9749 |   |   |   |   |
| 57 | 17 | C | 1 | 57 | 66 | -1.3262 | -1.4293 |   |   |   |   |

… (27 more rows in the original file)

**Sheet: Tests**

| Test values and limits carried to the specification |   |   |   |
|---|---|---|---|
| Values marked "shop" are set by engineering for this job. They are reduced because dry mica has no resin in it yet. |   |   |   |
| Item | Value | Unit | Basis |
| Coil surge, dry, before and after it goes in the core | 6900 | V peak | Shop: 60 percent of the IEEE 522 new-winding level, dry VPI coil |
| Coils to ground, wound and wedged, before connection | 6750 | V ac, 1 min | Shop: 75 percent of final |
| Connected winding to ground, before VPI | 5400 | V ac, 1 min | Shop: 60 percent of final |
| Surge, cured winding, rotor out | 11400 | V peak | IEEE 522: 3.5 per unit, 0.1 to 0.2 µs front |
| Final high potential, assembled, once | 9000 | V ac, 1 min | NEMA MG 1 / AR100 new winding: 2E + 1000 |
| dc alternative to the final test, not in addition | 15300 | V dc, 1 min | 1.7 x ac |
| Any repeat of the final test, shop or site | 7200 | V ac, 1 min | 80 percent of the first test |
| Insulation resistance test voltage | 2500 | V dc | IEEE 43: 1,000 to 2,500 V dc for 2,501 to 5,000 V windings |
| Insulation resistance, minimum at 40 °C | 100 | megohm | IEEE 43, form-wound coils |
| Polarization index, minimum | 2 |   | IEEE 43, Class B and higher. Waived when the 1-minute value is over 5,000 megohm |
| Line-to-line resistance at 25 °C, target | 0.6647 | ohm | EP-07 section 6 |
| low limit | 0.6448 | ohm | 3 percent, shop |
| high limit | 0.6846 | ohm | 3 percent, shop |
| each pair from the average of three | 1 % |   | AR100, form coils |
| No-load current at 4,000 V, expected | 29.3765 | A | Rating sheet |
| low limit | 26 | A | 10 percent, shop |
| high limit | 32 | A | 10 percent, shop |
| No-load watts at 4,000 V, expected | 12.0923 | kW | Friction and windage + core + no-load copper |
| call engineering above | 14 | kW | Allows for a core at the release limit plus 1 kW |
| Line-to-line resistance against winding temperature |   |   |   |
| Winding temperature, °C | Target, ohm | Low, ohm | High, ohm |
| 15 | 0.6391 | 0.6199 | 0.6583 |
| 18 | 0.6468 | 0.6274 | 0.6662 |
| 20 | 0.6519 | 0.6323 | 0.6714 |
| 22 | 0.657 | 0.6373 | 0.6767 |
| 25 | 0.6647 | 0.6448 | 0.6846 |
| 28 | 0.6724 | 0.6522 | 0.6926 |
| 30 | 0.6775 | 0.6572 | 0.6978 |
| 35 | 0.6903 | 0.6696 | 0.711 |
| Looper setting and locked-rotor check |   |   |   |
| Mean length of turn, in | 57.2375 |   | EP-07 section 6 |
| Around the inside of the taped loop, in | 54.5483 |   | Inside face of turn 1 sits half the turn stack inside the mean. 2 x pi x half the stack |
| Turn stack before groundwall, in | 0.856 |   | Maximum |
| Straight part of coil side, in | 13.75 |   | EP-07 section 6 |
| Span between coil sides on the mid-slot circle, in (arc) | 12.0873 |   |   |
| Span, straight line, in | 11.8603 |   |   |
| Finished bare copper in one coil, lb | 3.932 |   |   |
| Locked-rotor check: line volts at full load amps, expected | 755.904 |   | Call engineering below this. A reduced-voltage reading has little saturation, so it should come in above. It can show trouble but cannot prove the kVA |
| for reference: volts at which starting is 4,000 kVA with no saturation | 729.703 |   | Below this the limit is exceeded for certain |

**Sheet: Ambient**

| Pump room temperature, 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| SCADA TT-101, daily low and high at the motor air inlets. |   |   |   |   |   |
| Date | Low, °C | High, °C | Pumps running |   |   |
| 2025-01-01 | 8.7 | 12.8 | 1 | Highest of the year, °C | 38.1 |
| 2025-01-02 | 6.8 | 14.2 | 1 | On | 2025-07-19 |
| 2025-01-03 | 7.7 | 15.3 | 1 | Pumps running that day | 2 |
| 2025-01-04 | 10 | 13.9 | 1 | Days over 35 °C | 34 |
| 2025-01-05 | 8.5 | 12.2 | 1 | Days over 40 °C | 0 |
| 2025-01-06 | 8 | 13.2 | 1 | Days with no reading | 2 |
| 2025-01-07 | 6.6 | 13.3 | 1 |   |   |
| 2025-01-08 | 8.2 | 12.4 | 1 |   |   |
| 2025-01-09 | 7.9 | 13.7 | 1 | Month | Highest, °C |
| 2025-01-10 | 6.5 | 14.2 | 1 | 1 | 15.6 |
| 2025-01-11 | 6.6 | 11.9 | 1 | 2 | 18.3 |
| 2025-01-12 | 5.6 | 12.5 | 1 | 3 | 21.1 |
| 2025-01-13 | 7.8 | 14.4 | 1 | 4 | 25.8 |
| 2025-01-14 | 7.4 | 14.1 | 1 | 5 | 28.6 |
| 2025-01-15 | 8.4 | 13.1 | 1 | 6 | 36.3 |
| 2025-01-16 | 9.3 | 13.8 | 1 | 7 | 38.1 |
| 2025-01-17 | 8.7 | 13.1 | 1 | 8 | 36.9 |
| 2025-01-18 | 8.2 | 15.6 | 1 | 9 | 35.2 |
| 2025-01-19 | 8.6 | 13.8 | 1 | 10 | 26.8 |
| 2025-01-20 | 7.5 | 13.2 | 1 | 11 | 23.2 |
| 2025-01-21 | 7.2 | 14.8 | 1 | 12 | 17.2 |
| 2025-01-22 | 9.7 | 13.7 | 1 |   |   |
| 2025-01-23 | 6.9 | 13 | 1 | The cool months do not help. The pumps work hardest in June through August, |   |
| 2025-01-24 | 5.6 | 13.2 | 1 | when the room runs 36 to 38 °C. The 40 °C rating ambient stands. |   |
| 2025-01-25 | 9.7 | 13.6 | 1 |   |   |
| 2025-01-26 | 7.8 | 13.7 | 1 |   |   |
| 2025-01-27 | 8.3 | 14.1 | 1 |   |   |
| 2025-01-28 | 6 | 13.6 | 1 |   |   |
| 2025-01-29 | 6.2 | 12.6 | 1 |   |   |
| 2025-01-30 | 10.3 | 14.2 | 1 |   |   |
| 2025-01-31 | 6.8 | 13 | 1 |   |   |
| 2025-02-01 | 5.5 | 13.3 | 1 |   |   |
| 2025-02-02 | 8.9 | 15.2 | 1 |   |   |
| 2025-02-03 | 10.1 | 14.3 | 1 |   |   |
| 2025-02-04 | 5.4 | 13.4 | 1 |   |   |
| 2025-02-05 | 13.7 | 17.7 | 1 |   |   |
| 2025-02-06 | 8.5 | 13.1 | 1 |   |   |
| 2025-02-07 | 4.9 | 11.1 | 1 |   |   |
| 2025-02-08 | 8.6 | 15.1 | 1 |   |   |
| 2025-02-09 | 8.2 | 14.3 | 1 |   |   |
| 2025-02-10 | 9.1 | 14.2 | 1 |   |   |
| 2025-02-11 | 6.3 | 13.6 | 1 |   |   |
| 2025-02-12 | 7.8 | 13.1 | 1 |   |   |
| 2025-02-13 | 5.7 | 13.6 | 1 |   |   |
| 2025-02-14 | 7 | 14.1 | 1 |   |   |
| 2025-02-15 | 9.3 | 14.3 | 1 |   |   |
| 2025-02-16 | 8.2 | 13.7 | 1 |   |   |
| 2025-02-17 | 9.9 | 14.9 | 1 |   |   |
| 2025-02-18 | 12.1 | 16.1 | 1 |   |   |
| 2025-02-19 | 8.6 | 15.6 | 1 |   |   |
| 2025-02-20 | 9.7 | 16.8 | 1 |   |   |
| 2025-02-21 | 9.4 | 15.2 | 1 |   |   |
| 2025-02-22 | 7.9 | 14.7 | 1 |   |   |
| 2025-02-23 | 8.7 | 14.1 | 1 |   |   |
| 2025-02-24 | 10.2 | 15.5 | 1 |   |   |
| 2025-02-25 | 13.1 | 18.3 | 1 |   |   |
| 2025-02-26 | 9.5 | 16 | 1 |   |   |

… (308 more rows in the original file)

… (1 more sheets in the original file: Records)

## Tarryall\_winding\_and\_coil\_specification.docx

[Open the file](output/Tarryall_winding_and_coil_specification.docx) · Word document, 391 KB

ARAPAHOE ARMATURE WORKS, INC.

Winding and Coil Specification

| **Jobs**        | 26-0417 (Unit 1, S/N 41882-1) and 26-0418 (Unit 2, S/N 41882-2), plus 6 spare coils                                            |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------|
| **Customer**    | Tarryall Basin Water Authority, Michigan Creek Pumping Station                                                                 |
| **Motor**       | Menomonee Electric, frame 5808, 8 pole, 60 Hz, open dripproof. Was 600 hp, 2300 V. **Becomes 700 hp, 4000 V**                  |
| **Issue**       | Rev 0, July 16, 2026. Engineer: S. Vargas                                                                                      |
| **Released by** | Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ |

#### 1. Read this first

| **Work**                          | **Status**                                                                                |
|-----------------------------------|-------------------------------------------------------------------------------------------|
| Loop, tape and test all 174 coils | **GO** when wire is at the looper and the first two coils are tried in Unit 1 (section 4) |
| Wind Unit 1                       | **GO.** Core passed July 8: 2,405 W, hot spot 5 °C over average                           |
| Put any coil in Unit 2            | **HOLD.** Core failed July 8. Repair and pass the loop test in section 2 first            |

- One coil for both motors and the spares: **8 turns, throw 1-10, one circuit, wye.**

- The pencil note in the strip report (9 turns, throw 1-9) is **not** released. Do not use it.

- The saved old coils are throw 1-9 and 1-8. **Do not set the looper or spreader from them.**

- All dimensions are in inches. If a reading is outside a limit, stop and call engineering.

#### 2. Core and slots, before winding

##### Unit 2 core repair (Tyler, Randy)

1\. No more filing in slot 62. Filing smears the laminations together, and the last core test was run before it was filed.

2\. Open up slots 58 to 65 at mid core, both sides of duct 2. Find the bridged laminations in the teeth and slot bottoms.

3\. Separate them, clear the smeared metal, insulate between laminations with mica and Class F varnish, and press back.

4\. Gauge slot 62 and its neighbors at DE, MID and ODE. Fill in a new line on form QA-22.

5\. Repeat the loop test with the infrared camera: 85 kl/sq in back iron, 6 loop turns, 45 minutes.

| **Unit 2 loop test result**                                                          | **What to do**                                                                    |
|--------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| **2,630 W or less, and hottest point no more than 10 °C over the back iron average** | **PASS.** Release Unit 2 for winding                                              |
| 2,631 to 2,970 W, or hot spot over 10 °C                                             | HOLD. Take the readings to engineering                                            |
| Over 2,970 W                                                                         | REJECT. The core cannot carry the new nameplate. Engineering decides on a restack |

##### Slots, both stators

- A **0.545** blade must pass the full depth of every slot at DE, MID and ODE.

- Every slot must be at least **2.402** deep. Shallowest on record: Unit 2 slot 40 ODE, 2.402.

- Tightest on record: Unit 2 slot 17 ODE, 0.5525. Take care there.

#### 3. Wire and material (Andrew)

| **Item**              | **Pull**                                                                                                                                                                                      |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Magnet wire**       | **RW-HFSDG-081x175**, heavy film + single Dacron-glass, bin W3-18. Bare 0.081 x 0.175, corner radius 0.031                                                                                    |
| **Quantity**          | **800 lb on the scale** for all 174 coils. This is 739 lb of bare copper with 8 percent scrap, plus the weight of the covering. About 13,300 ft finished length. 1,415 lb is on hand and free |
| **Check each spool**  | Bare 0.081 x 0.175. **Over covering no more than 0.093 x 0.187.** Measure at three places                                                                                                     |
| **Do not substitute** | Not 0.072 x 0.258 (same bin). Not 081x177, 081x180 or 081x182. Not RW-HF (film only) or RW-DDG. One wire size for both motors and the spares                                                  |
| **Turn tape**         | Mica-glass, one layer half lapped, adds 0.014 to each turn both ways                                                                                                                          |
| **Groundwall tape**   | Mica paper, 0.0065 thick                                                                                                                                                                      |
| **Armor tape**        | Woven glass, 0.0035 thick                                                                                                                                                                     |
| **Slot parts**        | G-11 wedge 0.188, 168 sets. G-11 separator 0.125, 156. Filler 0.031, 336 plus extra. Filler 0.015 for fitting                                                                                 |
| **RTDs**              | 12 total, 6 per stator. 100 ohm platinum, three-wire, in a 0.125 strip                                                                                                                        |
| **Leads**             | EPDM 5 kV motor lead wire, No. 2 AWG, 3 per stator                                                                                                                                            |
| **Resin**             | Solventless epoxy EP-190                                                                                                                                                                      |

#### 4. Coil (Svetlana)

| **Coil data**                           | **Value**                                                                         | **Limit**           |
|-----------------------------------------|-----------------------------------------------------------------------------------|---------------------|
| **Coils to make**                       | 174 (84 + 84 + 6 spare)                                                           |                     |
| **Turns per coil**                      | 8                                                                                 | Exact               |
| **Throw**                               | 1-10 (9 slots)                                                                    | Exact               |
| **Each turn**                           | 2 strands side by side, 1 high, laid flat                                         |                     |
| **Turn insulation**                     | 1 layer mica-glass, half lapped, on every turn, full length                       |                     |
| **Groundwall**                          | **5 layers** mica paper, half lapped, 0.065 per side, all the way around the coil | Exact count         |
| **Armor**                               | 1 layer woven glass, half lapped, 0.007 per side, slot and end turns              |                     |
| **Finished width of coil side**         | 0.532                                                                             | **0.520 to 0.535**  |
| **Finished height of coil side**        | 1.010                                                                             | **0.970 to 1.013**  |
| **Go gauge opening**                    | 0.535 x 1.013, full straight length                                               | Must pass, no force |
| **Around the inside of the taped loop** | 54.55 (mean turn 57.24)                                                           | ± 0.25              |
| **Straight part**                       | 13.75, so 1.25 past the core each end                                             | ± 0.12              |
| **End-turn extension past the core**    | 5.65 each end                                                                     | **5.50 to 5.80**    |
| **Lead tails**                          | 8 beyond the knuckle, S and F tagged                                              |                     |

(picture)

*Figure 1. Coil outline, dimensions in inches. Not to scale.*

1\. **First two coils.** Loop, spread, size and tape two coils. Try them in Unit 1, in slots 1/10 and 2/11. Check the throw, the extension at both ends and about 1/8 between coil arms. Engineering signs the first coil before the run starts.

2\. **Order of work.** Loop, tape turns, spread, size, tape groundwall, tape armor, gauge.

3\. **Gauge.** Every lot of 20: gauge 3 coils on both sides. If one fails, gauge the whole lot. Gauge all 6 spares.

4\. **Under the low limit** usually means a missing tape layer. Count layers before going on. Do not pad the coil.

5\. **Test** every coil before it goes in a core (section 8, test 2). Tag it with job, coil number and test date.

#### 5. Slot assembly

(picture)

*Figure 2. One slot, both coil sides. Dimensions in inches.*

- Stack at full size: 0.031 + 1.010 + 0.125 + 1.010 + 0.031 + 0.188 = **2.395**. It goes in the shallowest slot with 0.007 to spare.

- **Filling:** measure what is left under the wedge. 0.015 or more: add a 0.015 strip. 0.031 or more: add a 0.031 strip. Finish with **less than 0.015** left. Never drive a wedge on a stack that is too tall.

- **Wedges** flush with the bore or up to 0.010 below. **Nothing above the bore.** The air gap is only 0.050.

- **RTD strips** take the place of the separator in slots **5, 19, 33, 47, 61 and 75**, sensing part at mid core, leads out the connection end. Both coil sides in these slots are the same phase.

| **RTD** | **1** | **2** | **3** | **4** | **5** | **6** |
|---------|-------|-------|-------|-------|-------|-------|
| Slot    | 5     | 19    | 33    | 47    | 61    | 75    |
| Phase   | C     | B     | A     | C     | B     | A     |

#### 6. Winding and connection

- Use the slot numbers on the core: slot 1 at 12 o'clock, connection end. They match the gauge sheet.

- **Coil n: top side in slot n, bottom side in slot n + 9.** Coil 1 is slots 1 and 10. Coil 84 is slots 84 and 9.

- Wind in rising slot order. Leave the top sides of coils 1 to 9 up until coils 76 to 84 have their bottom sides in.

- S is the start lead, from the top side. F is the finish lead, from the bottom side. All coils alike, none turned over.

- Groups go **4, 3, 4, 3** all the way around: 12 groups of 4 coils and 12 groups of 3.

- Inside a group join F of each coil to S of the next. Group S is the S of its first coil. Group F is the F of its last coil.

| **Group** | **Phase** | **Coils and top slots** | **Bottom slots** | **Group** | **Phase** | **Coils and top slots** | **Bottom slots** |
|-----------|-----------|-------------------------|------------------|-----------|-----------|-------------------------|------------------|
| 1         | A         | 1 to 4                  | 10 to 13         | 13        | A         | 43 to 46                | 52 to 55         |
| 2         | C         | 5 to 7                  | 14 to 16         | 14        | C         | 47 to 49                | 56 to 58         |
| 3         | B         | 8 to 11                 | 17 to 20         | 15        | B         | 50 to 53                | 59 to 62         |
| 4         | A         | 12 to 14                | 21 to 23         | 16        | A         | 54 to 56                | 63 to 65         |
| 5         | C         | 15 to 18                | 24 to 27         | 17        | C         | 57 to 60                | 66 to 69         |
| 6         | B         | 19 to 21                | 28 to 30         | 18        | B         | 61 to 63                | 70 to 72         |
| 7         | A         | 22 to 25                | 31 to 34         | 19        | A         | 64 to 67                | 73 to 76         |
| 8         | C         | 26 to 28                | 35 to 37         | 20        | C         | 68 to 70                | 77 to 79         |
| 9         | B         | 29 to 32                | 38 to 41         | 21        | B         | 71 to 74                | 80 to 83         |
| 10        | A         | 33 to 35                | 42 to 44         | 22        | A         | 75 to 77                | 84 to 2          |
| 11        | C         | 36 to 39                | 45 to 48         | 23        | C         | 78 to 81                | 3 to 6           |
| 12        | B         | 40 to 42                | 49 to 51         | 24        | B         | 82 to 84                | 7 to 9           |

(picture)

*Figure 3. Connection, one circuit wye. Large number is the group, small numbers are its coils.*

| **Phase** | **Lead** | **Join in this order**                                    | **To neutral** |
|-----------|----------|-----------------------------------------------------------|----------------|
| A         | T1 to S1 | F1-F4, S4-S7, F7-F10, S10-S13, F13-F16, S16-S19, F19-F22  | S22            |
| B         | T2 to S3 | F3-F6, S6-S9, F9-F12, S12-S15, F15-F18, S18-S21, F21-F24  | S24            |
| C         | T3 to S5 | F5-F8, S8-S11, F11-F14, S14-S17, F17-F20, S20-S23, F23-F2 | S2             |

- Count before brazing. Per stator: **60** series joints, **21** group jumpers, **3** leads, **1** neutral joining three ends.

- Group jumpers and neutral: at least the copper of one turn (two strands of the job wire). Braze with silver-phosphorus-copper alloy. No soft solder.

- Tape every series joint, jumper and the neutral with **6 layers** of half-lapped mica tape plus armor. The neutral gets the full build too. It rises to 2,400 V during a ground fault.

- One fully insulated surge ring at each end, laced to every coil. Block between coil arms.

- **Nothing past 5.90** from the core at either end, jumpers and ring included. That is all that clears the air baffle. Do not cut the end bells.

#### 7. VPI

Dry tests 3 to 5 must pass first. Resin EP-190, cycle V-4, **two dips**. Keep bore, wedge faces, RTD leads and motor leads clean. Cure to cycle V-4. After cure check the bore for resin, and check 5.90 again at both ends.

#### 8. Tests (Randy)

Do them in this order. Write the reading and the winding temperature for each unit. Tie RTD leads to the frame for every high-voltage test. A breakdown, or a trace that changes shape as voltage rises, is a fail.

| **No.** | **Test**                                                                                                                            | **Pass limit**                                                                                                                    | **Unit 1** | **Unit 2** |
|---------|-------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|------------|------------|
| 1       | **Core loop test**, section 2                                                                                                       | Unit 1 passed 7/8, 2,405 W. Unit 2: 2,630 W or less, hot spot 10 °C or less                                                       | 2,405 W    |            |
| 2       | **Each coil, before the core.** Surge, turn to turn, **6,900 V peak**, 0.1 to 0.2 µs front                                          | No breakdown. Trace matches the first good coil                                                                                   |            |            |
| 3       | **Wound and wedged, before connecting.** Surge every coil again at 6,900 V peak. Then each coil to ground, **6,750 V ac, 1 minute** | No breakdown                                                                                                                      |            |            |
| 4       | **Connected, dry.** Resistance line to line, polarity, and 6,900 V peak surge between phases                                        | Resistance as test 6. 8 poles alternate N-S in each phase. Traces match                                                           |            |            |
| 5       | **Connected, dry.** Winding to ground, **5,400 V ac, 1 minute**                                                                     | No breakdown                                                                                                                      |            |            |
|         | **After VPI and cure**                                                                                                              |                                                                                                                                   |            |            |
| 6       | Resistance line to line, T1-T2, T2-T3, T3-T1, corrected to 25 °C                                                                    | Target **0.665 ohm**. Each 0.645 to 0.685. Each within 1 percent of the average of the three                                      |            |            |
| 7       | Insulation resistance, 2,500 V dc, at 1 and 10 minutes                                                                              | **100 megohm or more** at 40 °C after 1 minute. Polarization index 2.0 or more, waived if the 1-minute value is over 5,000 megohm |            |            |
| 8       | Surge between phases, rotor out, **11,400 V peak**, 0.1 to 0.2 µs front                                                             | Three traces match, no change of shape from low voltage to full                                                                   |            |            |
| 9       | RTDs: resistance, and 500 V dc to ground                                                                                            | 107 to 110 ohm at 18 to 25 °C. 10 megohm or more                                                                                  |            |            |
|         | **Assembled motor**                                                                                                                 |                                                                                                                                   |            |            |
| 10      | Repeat test 7                                                                                                                       | Same limits                                                                                                                       |            |            |
| 11      | **Final high potential. Leads tied together, to frame. 9,000 V ac, 60 Hz, 1 minute. ONCE**                                          | No breakdown. Do not repeat. If a repeat is ever needed, here or at site, use 7,200 V ac                                          |            |            |
| 12      | Locked rotor, reduced voltage: raise to 97 A, read volts and watts quickly                                                          | 756 V or more between lines. The two motors within 3 percent of each other. Write down both readings                              |            |            |
| 13      | No-load run, 4,000 V, 60 Hz, until bearings are steady                                                                              | **26 to 32 A** (29 expected), phases within 5 percent. 14 kW or less (12.1 expected). The two motors should read alike            |            |            |
| 14      | Vibration and bearings during test 13                                                                                               | 0.15 in/s peak or less. Bearing rise 35 °C or less, steady                                                                        |            |            |
| 15      | Rotation with A-B-C on T1-T2-T3                                                                                                     | Write down direction seen from the drive end. Stamp it on the lead tag                                                            |            |            |

- **dc in place of test 11:** 15,300 V dc for 1 minute. One or the other, not both.

- **Insulation resistance to 40 °C:** halve the reading for each 10 °C the winding is below 40. At 20 °C, divide by 4.

- **Line-to-line resistance** at other winding temperatures:

| **Winding °C**  | **15** | **18** | **20** | **22** | **25** | **28** | **30** | **35** |
|-----------------|--------|--------|--------|--------|--------|--------|--------|--------|
| Low, ohm        | 0.620  | 0.627  | 0.632  | 0.637  | 0.645  | 0.652  | 0.657  | 0.670  |
| **Target, ohm** | 0.639  | 0.647  | 0.652  | 0.657  | 0.665  | 0.672  | 0.678  | 0.690  |
| High, ohm       | 0.658  | 0.666  | 0.671  | 0.677  | 0.685  | 0.693  | 0.698  | 0.711  |

Tests 2, 3 and 5 are reduced because dry mica has no resin in it yet. Tests 6 to 11 are full new-winding tests. The insurer wants the voltages in writing, so fill in every box.

#### 9. Spare coils

Six coils, same as the rest, all gauged and surge tested (test 2). Ship them **taped and dry, with no resin**. They get their resin when the rewound stator goes through VPI. Support them flat, seal in a dry bag with desiccant, and tag each one:

**Michigan Creek M-1 or M-2. 8 turns, throw 1-10, 4000 V, 5-layer groundwall. Dry coil: needs full VPI after winding. Jobs 26-0417 / 26-0418. Test date \_\_\_\_\_\_**

#### 10. Nameplate to stamp, both motors

| Horsepower        | 700           | Service factor     | 1.0                   |
|-------------------|---------------|--------------------|-----------------------|
| Volts, wye        | 4000          | Insulation class   | F                     |
| Full load amps    | 97            | Rise by resistance | 105 °C at 9,600 ft    |
| Phase / hertz     | 3 / 60        | Maximum ambient    | 40 °C                 |
| Full load rpm     | 889           | Altitude           | 9,600 ft              |
| Locked-rotor amps | 515 at 4000 V | Duty               | Continuous            |
| kVA code letter   | F             | Enclosure / frame  | Open dripproof / 5808 |

Also stamp: serial number as original, "Rewound 2026, Arapahoe Armature Works", and the job number (26-0417 or 26-0418). Take the old 600 hp plates off. Do not stamp Unit 2 until its core has passed.
