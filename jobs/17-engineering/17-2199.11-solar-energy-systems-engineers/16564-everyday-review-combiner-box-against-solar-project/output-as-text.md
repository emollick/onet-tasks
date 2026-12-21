# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Hinkston\_Creek\_Deviation\_Request\_2.3.B.docx

[Open the file](output/Hinkston_Creek_Deviation_Request_2.3.B.docx) · Word document, 39 KB

| **To**         | Ingrid Cox, PE, Palisades Engineering Group, Owner's Engineer         |
|----------------|-----------------------------------------------------------------------|
| **From**       | Yuki Mitchell, Applications Engineering, Elkhorn Enclosure & Controls |
| **Through**    | Teresa Edwards, Rolling Fork Energy Constructors                      |
| **Project**    | Hinkston Creek Solar, Bourbon County, Kentucky                        |
| **Clause**     | Section 26 31 23, DC Combiner Boxes, Rev 2 (5 Jun 2026), clause 2.3.B |
| **Applies to** | All 17 boxes, CB-01 to CB-17, drawing E-602 Rev C                     |
| **Date**       | June 18, 2026. **Reply needed by June 26, 2026.**                     |

We ask you to approve one fuse per string, in the positive conductor, in place of the two fuses required by 2.3.B. A second fuse in the negative would bring the air inside the box to 72 °C. The limit is 65 °C, both in clause 1.3.D and in the box's UL 1741 listing. This is the only exception we take to the Section.

#### 1. Wording

**2.3.B now reads:** "Provide a fuse in both the positive and the negative conductor of each string."

**Requested:** "Provide a fuse in the positive conductor of each string. Do not fuse the negative conductor; land it on a negative terminal in the box. All string fuses shall be in the same polarity."

#### 2. Why dual-pole fusing cannot be built

The boxes are Elkhorn SB-24-1500 combiners. Dual-pole fusing is a factory option in the larger (Size 2) enclosure only, and the listing adds 12 °C of internal rise for it. At the 40 °C design ambient:

| **Size 2 enclosure**          | **Positive pole only** | **Both poles** | **Weight with both poles, 22-string box** | **Result with both poles**                  |
|-------------------------------|------------------------|----------------|-------------------------------------------|---------------------------------------------|
| Reinforced polyester, Type 4X | 40 + 20 = 60 °C        | **72 °C**      | 155 lb                                    | Over 65 °C and over 150 lb (2.1.B)          |
| 304 stainless, Type 4X        | 40 + 15 = 55 °C        | **67 °C**      | 205 lb                                    | Over 65 °C and over 150 lb                  |
| Painted steel, Type 3R        | 40 + 15 = 55 °C        | **67 °C**      | 186 lb                                    | Over 65 °C and 150 lb; not allowed by 2.2.A |

The 16-string boxes (CB-08, CB-16, CB-17) get no relief, because the listing does not allow the rise to be reduced for lighter loading. Relaxing 1.3.D would not help either: 65 °C is also the listed limit, and 1.5.A requires the box to stay within its listing. No SB-24 enclosure meets 2.3.B together with 1.3.D and 1.5.A.

As proposed, all 17 boxes are Type 4X reinforced polyester with positive-pole fusing, and run at 60 °C.

#### 3. Technical and code basis

- **Code.** NEC 2023, 690.9(C) permits a single overcurrent device to protect each PV source circuit, provided all such devices in the PV system are in the same polarity. Fuses in both poles are not a code requirement.

- **Grounding.** E-602 shows a functionally grounded array, with the negative referenced to ground at the inverter through its ground-fault protection. The positive is therefore the pole that stands at voltage to ground, and it is the pole we fuse. A ground fault on a negative conductor is detected and interrupted by the inverter's ground-fault protection (NEC 690.41(B)), not by a string fuse.

- **Fault in a string.** Reverse current from the parallel strings enters the faulted string at one pole and leaves at the other, so one fuse in that path interrupts it. The other 21 strings on a 22-string box can supply about 333 A at BNPI (21 x 15.84 A), plus backfeed from other boxes. The fuse is rated to interrupt 30 kA dc.

- **Fuse rating.** 25 A gPV, 1,500 Vdc, UL 248-19. String maximum current is 1.25 x 15.84 = 19.80 A and the minimum fuse is 1.25 x 19.80 = 24.75 A. The module limit is 30 A. At 60 °C the fuse factor is 0.90, giving 22.5 A against 19.80 A. Clause 2.3.C is met.

- **Condition.** The inverter input fuses must also be in the positive pole to keep one polarity throughout. E-602 gives their ratings but not their pole. This is to be confirmed from the inverter submittal before the order is released.

#### 4. Effect of the change

| **Safety**   | String overcurrent protection meets the NEC with one fuse. The box runs 12 °C cooler than with two and stays within its listing. The disconnect still opens both poles. One working practice follows: opening a string's fuse holder isolates its positive only. To isolate a string, open the box disconnect, open the fuse holder, unplug the string at its module connectors, and test both conductors before touching them. |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Cost**     | No added cost. Dual-pole fusing is not in the box price. At Option Book prices it would have added \$10,157 for the lot: \$8,840 for the second set of fuses and holders, \$1,005 for larger enclosures on three boxes, and \$312 for spare fuses.                                                                                                                                                                              |
| **Schedule** | None if approved by June 26. The order must be released by June 29, 2026 for boxes to be on site by September 21, 2026. If the request is refused, the SB-24 cannot be supplied to this Section and a different box would have to be sourced. We have no date for that.                                                                                                                                                         |

#### 5. Owner's Engineer response

| ☐ Approved ☐ Approved as noted ☐ Not approved |       |
|-----------------------------------------------|-------|
| Notes:                                        |       |
| Name and signature:                           | Date: |

## Hinkston\_Creek\_SB-24\_Submittal.xlsx

[Open the file](output/Hinkston_Creek_SB-24_Submittal.xlsx) · Excel workbook, 42 KB

**Sheet: Summary**

| Hinkston Creek Solar: SB-24 combiner boxes to Section 26 31 23 Rev 2 |   |   |   |   |
|---|---|---|---|---|
| Elkhorn Enclosure &amp; Controls. For Rolling Fork Energy Constructors, Attn: Teresa Edwards. June 18, 2026. Basis: spec Rev 2 (5 Jun 2026), E-602 Rev C, TVN72BG-585 module. |   |   |   |   |
| Result |   |   |   |   |
|   | Type A | Type B | Lot | Note |
| Connected strings | 22 | 16 | 356 | Two builds. Type B is CB-08, CB-16 and CB-17. |
| Boxes | 14 | 3 | 17 |   |
| Price per box | 5086 | 3871 |   | Excludes the two lot charges: witnessed test \$1,800 and spare fuses \$390. |
| Lot total |   |   | 85007 | Boxes plus lot charges. Sales tax not included. |
| Q-26-0318 | 2180 | 2180 | 37060 | 17 standard boxes |
| Difference from Q-26-0318 | 2906 | 1691 | 47947 | 129% over the March lot total |
| Latest order release |   |   | 2026-06-29 | For boxes on site Sep 21, 2026. No float. 12 weeks, set by the 600 A disconnect. |
| Clauses: C / CM / E | 18 / 19 / 1 | 20 / 17 / 1 |   | One exception: 2.3.B, dual-pole fusing. See the Deviation Request. |
| What changes on the box |   |   |   |   |
| Part | Standard SB-24 | Type A | Type B | Why |
| Enclosure | Size 1 painted steel, 3R | Size 2 polyester, 4X | Size 1 polyester, 4X | 2.2.A rules out painted steel. The 600 A disconnect needs Size 2. |
| String fuses | 20 A | 25 A | 25 A | 24.75 A minimum at BNPI current (2.3.C) |
| Disconnect and bus | 400 A | 600 A | 400 A, no change | 544.5 A needed at 22 strings, 396.0 A at 16 (2.4.B) |
| Output lugs | 1 barrel per pole | 2 barrels per pole | 2 barrels per pole | Two feeder conductors per pole on every box (2.5.B) |
| String monitoring | None | 24 ch., 32 A | 24 ch., 32 A | Required by 2.7. The 20 A version is below the 23.76 A minimum range. |
| Surge protection | Visual flag | Remote contact | Remote contact | 2.6.B |
| Gland plate and drain | Blank, no drain | Drilled, glands, drain | Drilled, glands, drain | 2.2.B, 2.2.E |
| Label, records, warranty | Catalog plate, 2 years | Engraved, records, 5 years | Engraved, records, 5 years | 2.8.B, 2.9.B, 1.5.B |
| String fusing | Positive pole | Positive pole, no change | Positive pole, no change | Exception to 2.3.B. Dual-pole fusing runs at 72 °C against a 65 °C limit. |
| To settle before release |   |   |   |   |
| Item | Who |   |   | What is needed |
| Deviation Request, 2.3.B | Ingrid Cox |   |   | Approval by Fri June 26. If it is refused, no SB-24 version meets the spec. |
| Inverter input fuse polarity | Teresa Edwards |   |   | Confirm the fuses are in the positive pole. E-602 does not say, and the code basis for the deviation needs one polarity throughout. |
| Revised quotation | John Harris |   |   | Reissue before the PO. Q-26-0318 covers standard boxes only. Confirm the July 17 price validity carries over to the options. |
| Individual crating and tags | John Harris |   |   | Confirm there is no charge. No option or price is published, so \$0 is carried. |
| Label text | Teresa Edwards |   |   | Approve the text on Boxes and Labels at release. |
| Feeder, ground and RS-485 entries | Teresa Edwards |   |   | Not in the drilled gland plate option. Field-cut by Rolling Fork with Type 4X fittings. |
| Witnessed test date | Ingrid Cox |   |   | Week of Sep 7, 2026 if the order is released June 29. |

**Sheet: Compliance**

| Compliance statement, Section 26 31 23 Rev 2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Spec 1.4.A. Each lettered clause of 1.3, 1.5, 1.6 and Part 2. |   |   |   |   |   |   |
| C: standard SB-24 complies as built. CM: complies with the modification stated. E: exception taken. Type A = 14 boxes with 22 strings. Type B = 3 boxes with 16 strings (CB-08, CB-16, CB-17). |   |   |   |   |   |   |
| Clause | Requirement | Type A | Type B | Standard SB-24 as built | Modification, or how it complies | Option |
| 1.3 | DESIGN CRITERIA |   |   |   |   |   |
| 1.3.A | 1,500 Vdc maximum. String voltage calculated at -20 °C. | C | C | Rated 1,500 Vdc. | No change. Calculated maximum is 1,485.6 V for 26 modules. |   |
| 1.3.B | Size on module Isc at BNPI (15.84 A). String maximum 125% of Isc, box maximum 125% of the sum. | CM | CM | Quoted for the old module (11.60 A). The 20 A fuse is too small at 15.84 A. | Resized: 25 A fuses and 32 A monitor channels on both types, 600 A disconnect and bus on Type A. Type B stays at 400 A. | F25, MON32, D600 |
| 1.3.C | Outdoors, -30 to +40 °C, full sun, 930 ft. | C | C | -40 to +50 °C outdoors. Published temperature rise includes solar gain. | No change. |   |
| 1.3.D | Internal air at 40 °C ambient not over 65 °C or the listed limit. | C | C | 55 °C. Listed limit is 65 °C. | 60 °C in the polyester enclosure, with positive-pole fusing. Dual-pole fusing would make it 72 °C: see 2.3.B. |   |
| 1.5 | QUALITY ASSURANCE |   |   |   |   |   |
| 1.5.A | Listed to UL 1741 for 1,500 Vdc, with mark. Modifications stay within the listing. | C | C | UL 1741 PV combiner, 1,500 Vdc. | Every change is a factory option covered by the listing. |   |
| 1.5.B | Warranty 5 years from delivery, parts and labor. | CM | CM | 2 years. | Extend warranty to 5 years. | W5 |
| 1.6 | DELIVERY |   |   |   |   |   |
| 1.6.A | On site by the E-602 date (Sep 21, 2026). Crated individually, tagged with box number. | CM | CM | Individual crating and box-number tags are not described in the data sheet. | Crate each box on its own and tag it with its box number. Date is met if the order is released by June 29, 2026. Price for crating to be confirmed. | None published |
| 2.1 | GENERAL |   |   |   |   |   |
| 2.1.A | At least 2 spare positions beyond connected strings, each with holder and fuse. | C | C | 24 positions, all with holder and fuse. | No change. Type A has 2 spares, Type B has 8. |   |
| 2.1.B | Outline not over 50 x 38 x 14 in. Weight not over 150 lb. | C | C | 38 x 30 x 10 in., 78 lb. | Still complies as modified. Type A: 50 x 36 x 12 in., 144 lb. Type B: 38 x 30 x 10 in., 76 lb. |   |
| 2.2 | ENCLOSURE |   |   |   |   |   |
| 2.2.A | Type 4X, glass-reinforced polyester or 304 stainless. No painted steel. | CM | CM | Painted steel, Type 3R. | Type 4X reinforced polyester. Type A in Size 2, because the 600 A disconnect fits Size 2 only. Type B in Size 1. | E2-FRP (A), E1-FRP (B) |
| 2.2.B | Type 4X breather/drain at low point. | CM | CM | No drain. | Add breather/drain. | BD |
| 2.2.C | Hinged, padlockable door with inner dead front. | C | C | Continuous hinge, padlock hasp, clear polycarbonate dead front over all live parts. | No change in function. |   |
| 2.2.D | External stainless mounting feet for strut. | C | C | Four external 304 stainless feet, slotted for 1-5/8 in. strut. | No change. |   |
| 2.2.E | Bottom entry only. Factory glands for both conductors of every position, 10 AWG 2 kV PV wire. Plug unused holes. | CM | CM | Bottom entry, blank plate, no glands. | Drilled gland plate with 12 four-cable glands (24 positive, 24 negative) and plugs. Feeder, ground and RS-485 entries are not in this option and remain field-cut. | GK24 |
| 2.3 | STRING OVERCURRENT PROTECTION |   |   |   |   |   |
| 2.3.A | gPV fuses, 1,500 Vdc, UL 248-19, at least 10 kA dc. | C | C | gPV, 1,500 Vdc, UL 248-19, 30 kA dc. | Same fuse family at 25 A. |   |
| 2.3.B | Fuse in both the positive and the negative of each string. | E | E | Positive pole only. | Exception. Dual-pole fusing puts the internal air at 72 °C, over the 65 °C limit in 1.3.D and in the listing. We propose positive-pole fusing only. See Deviation Request 1. | 2F not used |
| 2.3.C | Fuse at least 125% of string maximum and not over the module limit. Rating at temperature not below string maximum. | CM | CM | 20 A. Below the 24.75 A minimum. | 25 A fuses. 24.75 A minimum, 30 A module limit. At 60 °C: 22.5 A against 19.80 A. | F25 |
| 2.3.D | Touch-safe holders, UL 4248-19, 1,500 Vdc. | C | C | Touch-safe, UL 4248-19, 1,500 Vdc, 32 A. | No change. |   |
| 2.3.E | Loose spare fuses, at least 10% of fuses installed in the lot. | CM | CM | None included. | 50 spare 25 A fuses with the lot. 408 installed, so 41 required. | FS25 x 5 |
| 2.4 | DISCONNECT |   |   |   |   |   |
| 2.4.A | Load-break, UL 98B, 1,500 Vdc, both poles. | C | C | Two-pole load-break, UL 98B, 1,500 Vdc. | No change in type. |   |
| 2.4.B | Rating at least 125% of box maximum. Rating at temperature not below box maximum. | CM | C | 400 A. | Type A: 600 A (544.5 A needed). 540 A at 60 °C against 435.6 A.<br>Type B: 400 A is enough (396.0 A needed). 360 A at 60 °C against 316.8 A. | D600 (A) |
| 2.4.C | External handle, door interlock, lockable open. | C | C | Through-door rotary, interlocked with defeater, three-padlock lock-off. | Same handle type on the 600 A disconnect. |   |
| 2.4.D | Assembly short-circuit rating at least 10 kA dc. | C | C | 10 kA dc with either disconnect. | No change. |   |
| 2.5 | BUS AND TERMINATIONS |   |   |   |   |   |
| 2.5.A | Tin-plated copper bus, rated not less than the disconnect. | CM | C | 400 A, tin-plated copper. | Type A: 600 A bus, part of D600. Type B: standard 400 A bus. | D600 (A) |
| 2.5.B | AL/CU output lugs, 75 °C or higher, one barrel per feeder conductor. | CM | CM | One barrel per pole. E-602 has two conductors per pole on every box. | Two-barrel lugs, 2/0 AWG to 600 kcmil, 90 °C. Takes (2) 500 kcmil (A) and (2) 250 kcmil (B). | LUG2 |
| 2.5.C | String terminals accept 10 AWG stranded copper. | C | C | 14 to 6 AWG copper. | No change. |   |
| 2.5.D | Copper ground bar with lug for the scheduled ground. | C | C | Copper bar, lug 6 AWG to 1/0 AWG. | No change. Takes 1 AWG (A) and 3 AWG (B). |   |
| 2.6 | SURGE PROTECTION |   |   |   |   |   |
| 2.6.A | Type 2, UL 1449, MCOV at least 1,500 Vdc, In at least 20 kA, replaceable modules. | C | C | Type 2, UL 1449, MCOV 1,500 Vdc, In 20 kA, plug-in modules. | No change. |   |
| 2.6.B | Remote status contact, wired to the monitor. | CM | CM | Visual flag only. | SPD base with remote contact, wired to a monitor digital input. | SPD-RC, MON32 |
| 2.7 | STRING MONITORING |   |   |   |   |   |
| 2.7.A | Measure each string position. | CM | CM | None. | 24-channel string monitor. | MON32 |
| 2.7.B | Channel range at least 150% of Isc (23.76 A). ±1% of full scale. | CM | CM | None. | 32 A range, ±1% of full scale. The 20 A monitor is too small. | MON32 |
| 2.7.C | Modbus RTU over RS-485, powered from the array. | CM | CM | None. | Modbus RTU, RS-485, with array-fed power supply. | MON32 |
| 2.7.D | Report SPD status and internal temperature. | CM | CM | None. | SPD contact on a digital input. Internal temperature is built in. | MON32, SPD-RC |
| 2.8 | LABELS |   |   |   |   |   |
| 2.8.A | NEC Article 690 labels, including line/load energized warning. | C | C | NEC 690 warning set with line/load energized warning. | No change. |   |
| 2.8.B | Engraved door label: box number, string voltage, box current, fuse type and rating. | CM | CM | Rating plate with catalog ratings only. | Add engraved label. Text for all 17 is on Boxes and Labels. | CL |
| 2.9 | SOURCE QUALITY CONTROL |   |   |   |   |   |
| 2.9.A | Continuity, polarity, and 4,000 Vac for one minute with SPD disconnected, every box. | C | C | Same tests on each unit, SPD out. | No change. |   |
| 2.9.B | Torque to component value, witness mark, test and torque record by serial number. | CM | CM | Torqued, but no witness marks or record. | Add witness marks and a record by serial number. | QA2 |
| 2.9.C | Owner's Engineer witnesses 2.9.A tests on one finished box of each configuration. | CM | CM | Not included. | One witnessed visit covering one Type A and one Type B. | FAT |

**Sheet: Sizing**

| Sizing calculations |   |   |   |   |   |
|---|---|---|---|---|---|
| Spec 1.4.B. Blue = input from the source named. Black = calculated. |   |   |   |   |   |
| Inputs |   |   |   |   |   |
| Item | Value |   |   | Source | Note |
| Module open-circuit voltage, STC (V) | 51.36 |   |   | Module sheet, 585 W | Same value at BNPI |
| Module Isc at BNPI (A) | 15.84 |   |   | Module sheet, 585 W | Required basis, 1.3.B. The STC value (14.30 A) is not used. |
| Voc temperature coefficient (per °C) | -0.0025 |   |   | Module sheet |   |
| Modules per string | 26 |   |   | E-602 Rev C |   |
| Site design low temperature (°C) | -20 |   |   | Spec 1.3.A |   |
| Design ambient (°C) | 40 |   |   | Spec 1.3.C |   |
| Internal temperature limit (°C) | 65 |   |   | Spec 1.3.D and DS-SB24 Rev F | Spec limit and listed limit are the same |
| Module maximum series fuse (A) | 30 |   |   | Module sheet |   |
| Dual-pole fusing, added rise (°C) | 12 |   |   | DS-SB24 Rev F, page 2 |   |
| Maximum weight (lb) | 150 |   |   | Spec 2.1.B | Outline limit 50 x 38 x 14 in. |
| Maximum string voltage (1.3.A) |   |   |   |   |   |
| Calculation | Result | Limit | Check | Formula | Note |
| String voltage at design low (V) | 1485.59 | 1500 | OK | 26 x 51.36 x (1 + 0.0025 x 45) | Same for both box types and every box |
| Box configurations |   |   |   |   |   |
| Calculation | Type A | Type B | Box as quoted in March, at 22 strings | Requirement | Note |
| Boxes | 14 | 3 | - | E-602 Rev C | B: CB-08, CB-16, CB-17. A: all others. |
| Connected strings | 22 | 16 | 22 | E-602 Rev C |   |
| Enclosure | Size 2 polyester, 4X | Size 1 polyester, 4X | Size 1 steel, 3R | Type 4X, polyester or 304 SS (2.2.A) |   |
| Internal air rise, positive-pole fusing (°C) | 20 | 20 | 15 | DS-SB24 Rev F table | Listed value, includes solar gain. May not be prorated for lighter loading. |
| Internal air temperature (°C) | 60 | 60 | 55 | &lt;= 65 °C (1.3.D) | 40 °C ambient plus rise |
| Check | OK | OK | OK |   |   |
| String maximum circuit current (A) | 19.8 | 19.8 | 19.8 | 125% of Isc (1.3.B) | 1.25 x 15.84 |
| Minimum string fuse (A) | 24.75 | 24.75 | 24.75 | 125% of string max (2.3.C) | 1.25 x 19.80 |
| String fuse selected (A) | 25 | 25 | 20 | &lt;= 30 A module limit | 25 A is the smallest rating offered that passes. 30 A also passes but costs more and protects the module less closely. |
| Check, rating between minimum and module limit | OK | OK | FAILS |   |   |
| Fuse temperature factor | 0.9 | 0.9 | 0.93 | DS-SB24 Rev F table |   |
| Fuse rating at internal temperature (A) | 22.5 | 22.5 | 18.6 | &gt;= string max, 19.80 A (2.3.C) |   |
| Check | OK | OK | FAILS |   |   |
| Box maximum circuit current (A) | 435.6 | 316.8 | 435.6 | 125% of sum of Isc (1.3.B) | Connected strings only, spares not counted (2.4.B) |
| Minimum disconnect and bus (A) | 544.5 | 396 | 544.5 | 125% of box max (2.4.B, 2.5.A) |   |
| Disconnect and bus selected (A) | 600 | 400 | 400 | 400 A or 600 A available | Type B passes on the standard 400 A, with 4 A to spare |
| Check | OK | OK | FAILS |   |   |
| Disconnect temperature factor | 0.9 | 0.9 | 0.95 | DS-SB24 Rev F table |   |
| Disconnect rating at internal temperature (A) | 540 | 360 | 380 | &gt;= box maximum (2.4.B) |   |
| Check | OK | OK | FAILS |   |   |
| Feeder per pole | (2) 500 kcmil AL | (2) 250 kcmil AL | (2) 500 kcmil AL | E-602 Rev C |   |
| Output lug, per pole | 2 barrels | 2 barrels | 1 barrel | One barrel per conductor (2.5.B) | LUG2: 2/0 AWG to 600 kcmil per barrel, AL/CU, 90 °C |
| Check | OK | OK | FAILS |   |   |
| Equipment ground | 1 AWG CU | 3 AWG CU | 1 AWG CU | Standard lug takes 6 to 1/0 AWG (2.5.D) | OK on the standard ground lug |
| Minimum monitor full scale (A) | 23.76 | 23.76 | 23.76 | 150% of Isc (2.7.B) | 1.5 x 15.84. The 20 A monitor (MON20) fails, so MON32 is used. |
| Monitor full scale selected (A) | 32 | 32 | 0 | 20 A or 32 A available | The standard box has no monitor |
| Check | OK | OK | FAILS |   |   |
| Spare string positions | 2 | 8 | 2 | &gt;= 2 (2.1.A) |   |
| Assembled weight (lb) | 144 | 76 | 78 | &lt;= 150 lb (2.1.B) | Enclosure with standard internals, plus GK24 2, D600 22 (Type A only), LUG2 3, MON32 9 |
| Check | OK | OK | OK |   |   |
| Tolerance check: the 590 W bin (Isc 15.90 A at BNPI, Voc 51.54 V) also passes on the same parts: minimum fuse 24.84 A, minimum disconnect 546.6 A (Type A) and 397.5 A (Type B), string voltage 1,490.8 V. |   |   |   |   |   |
| Enclosure and fusing choices |   |   |   |   |   |
| Column F is the basis of the Deviation Request. With dual-pole fusing (2.3.B) every enclosure is over 65 °C. Dual-pole fusing is offered in Size 2 only. |   |   |   |   |   |
| Enclosure (DS-SB24 Rev F) | Type | Outline with feet (in.) | Weight, standard internals (lb) | Internal rise, positive-pole fusing (°C) | Result at 40 °C ambient |
| Size 1 steel, 3R | 3R | 38 x 30 x 10 | 78 | 15 | Positive-pole 55 °C. Dual-pole not offered. Painted steel not acceptable (2.2.A). |
| Size 1 polyester, 4X | 4X | 38 x 30 x 10 | 62 | 20 | Positive-pole 60 °C. Dual-pole not offered. Selected for Type B. Lowest-cost Type 4X. |
| Size 1 SS, 4X | 4X | 38 x 30 x 10 | 84 | 15 | Positive-pole 55 °C. Dual-pole not offered. Passes, but costs \$280 more than polyester. |
| Size 2 steel, 3R | 3R | 50 x 36 x 12 | 139 | 15 | Positive-pole 55 °C. Dual-pole 67 °C, over limit. Painted steel not acceptable (2.2.A). |
| Size 2 polyester, 4X | 4X | 50 x 36 x 12 | 108 | 20 | Positive-pole 60 °C. Dual-pole 72 °C, over limit. Selected for Type A. With dual-pole fusing it would also be 155 lb. |
| Size 2 SS, 4X | 4X | 50 x 36 x 12 | 158 | 15 | Positive-pole 55 °C. Dual-pole 67 °C, over limit. Over 150 lb even with no options fitted. |
| Temperature factors, DS-SB24 Rev F |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: BOM Type A**

| Bill of materials, Type A (22-string boxes) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Spec 1.4.C. Part numbers are Elkhorn part numbers from BOM-SB24 Rev F and the April 2026 Option Book. |   |   |   |   |   |   |
| Quantity for lot is for 14 boxes. Options: E2-FRP, BD, GK24, F25, D600, LUG2, SPD-RC, MON32, CL, QA2, W5. |   |   |   |   |   |   |
| Item | Part no. | Description | Qty per box | Unit | Qty, all Type A | Source |
| 1 | ENC-S2-4XP | Enclosure, Size 2, reinforced polyester, Type 4X, hinged door, hasp | 1 | ea | 14 | E2-FRP |
| 2 | PNL-S2 | Back panel, Size 2 | 1 | ea | 14 | E2-FRP |
| 3 | DF-S2 | Dead front, Size 2 | 1 | ea | 14 | E2-FRP |
| 4 | GP-S2-24 | Gland plate, Size 2, drilled for 24 positive and 24 negative | 1 | ea | 14 | GK24 |
| 5 | GL-4X10 | Cable gland, four-cable, for 10 AWG PV wire | 12 | ea | 168 | GK24 |
| 6 | GL-PLUG | Hole plug (fit to unused holes, ship rest loose) | 48 | ea | 672 | GK24 |
| 7 | BD-4X | Breather/drain, Type 4X, at low point | 1 | ea | 14 | BD |
| 8 | MF-304-4 | Mounting feet, 304 stainless, set of 4 | 1 | set | 14 | Standard |
| 9 | FH-1085-32 | Fuse holder, 10 x 85 mm, 1,500 Vdc, 32 A, touch-safe | 24 | ea | 336 | Standard |
| 10 | FU-1085-25 | Fuse, gPV, 25 A, 1,500 Vdc, 10 x 85 mm | 24 | ea | 336 | F25 |
| 11 | NT-6-1500 | Negative string terminal, 14-6 AWG, 1,500 Vdc | 24 | ea | 336 | Standard |
| 12 | SW-600-2P15 | Disconnect, 600 A, 1,500 Vdc, two-pole, UL 98B | 1 | ea | 14 | D600 |
| 13 | HD-600-INT | Through-door handle, interlocked, for 600 A | 1 | ea | 14 | D600 |
| 14 | BUS-P-600 | Positive bus, tin-plated copper, 600 A | 1 | ea | 14 | D600 |
| 15 | BUS-N-600 | Negative bus, tin-plated copper, 600 A | 1 | ea | 14 | D600 |
| 16 | LG-2-600 | Output lug, two barrels, 2/0-600 kcmil AL/CU | 2 | ea | 28 | LUG2 |
| 17 | GB-14 | Ground bar, copper, 14 positions | 1 | ea | 14 | Standard |
| 18 | LG-G-1/0 | Ground lug, 6 AWG-1/0 AWG | 1 | ea | 14 | Standard |
| 19 | SPD-15-T2R | SPD, Type 2, MCOV 1,500 Vdc, In 20 kA, base with remote contact | 1 | ea | 14 | SPD-RC |
| 20 | SM-24-32 | String monitor, 24 channels, 32 A full scale, Modbus RTU RS-485 | 1 | ea | 14 | MON32 |
| 21 | PS-1500-24 | Power supply for monitor, array-fed | 1 | ea | 14 | MON32 |
| 22 | CBL-485 | RS-485 and SPD contact harness | 1 | ea | 14 | MON32 |
| 23 | WR-10-2KV | Internal jumper wire, 10 AWG, 2 kV, red and black | 60 | ft | 840 | Standard |
| 24 | WD-2X3 | Wire duct, slotted, 2 x 3 in. | 9 | ft | 126 | Standard |
| 25 | LB-690-STD | Label set, NEC Article 690 warnings | 1 | set | 14 | Standard |
| 26 | LB-RATE | Rating plate, serialized | 1 | ea | 14 | Standard |
| 27 | LB-ENG | Engraved project label, text per box (see Boxes and Labels) | 1 | ea | 14 | CL |
| 28 | QR-SB24 | Test and torque record, by serial number | 1 | ea | 14 | QA2 |
| 29 | HW-SB24 | Hardware kit, stainless | 1 | kit | 14 | Standard |
| 30 | DOC-SB24 | Installation manual and packing list | 1 | ea | 14 | Standard |
| Shaded = changed or added against the standard SB-24. All 24 positions are fused, spares included. Spare fuses ship loose with the lot: see BOM Lot Total. |   |   |   |   |   |   |
| Standard parts removed |   |   |   |   |   |   |
| Std item | Part no. | Description | Qty per box | Unit |   |   |
| 1 | ENC-S1-3R | Enclosure, Size 1, painted steel, Type 3R, hinged door, hasp | 1 | ea |   |   |
| 2 | PNL-S1 | Back panel, Size 1, galvanized | 1 | ea |   |   |
| 3 | DF-S1 | Dead front, clear polycarbonate, Size 1 | 1 | ea |   |   |
| 4 | GP-S1-BLK | Gland plate, Size 1, blank | 1 | ea |   |   |
| 7 | FU-1085-20 | Fuse, gPV, 20 A, 1,500 Vdc, 10 x 85 mm | 24 | ea |   |   |
| 9 | SW-400-2P15 | Disconnect, 400 A, 1,500 Vdc, two-pole, UL 98B | 1 | ea |   |   |
| 10 | HD-400-INT | Through-door handle, interlocked, for 400 A | 1 | ea |   |   |
| 11 | BUS-P-400 | Positive bus, tin-plated copper, 400 A | 1 | ea |   |   |
| 12 | BUS-N-400 | Negative bus, tin-plated copper, 400 A | 1 | ea |   |   |
| 13 | LG-1-600 | Output lug, one barrel, 4/0-600 kcmil AL/CU | 2 | ea |   |   |
| 16 | SPD-15-T2 | SPD, Type 2, MCOV 1,500 Vdc, In 20 kA, with base | 1 | ea |   |   |

**Sheet: BOM Type B**

| Bill of materials, Type B (16-string boxes) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Spec 1.4.C. Part numbers are Elkhorn part numbers from BOM-SB24 Rev F and the April 2026 Option Book. |   |   |   |   |   |   |
| Quantity for lot is for 3 boxes. Options: E1-FRP, BD, GK24, F25, LUG2, SPD-RC, MON32, CL, QA2, W5. |   |   |   |   |   |   |
| Item | Part no. | Description | Qty per box | Unit | Qty, all Type B | Source |
| 1 | ENC-S1-4XP | Enclosure, Size 1, reinforced polyester, Type 4X, hinged door, hasp | 1 | ea | 3 | E1-FRP |
| 2 | PNL-S1 | Back panel, Size 1, galvanized | 1 | ea | 3 | Standard |
| 3 | DF-S1 | Dead front, clear polycarbonate, Size 1 | 1 | ea | 3 | Standard |
| 4 | GP-S1-24 | Gland plate, Size 1, drilled for 24 positive and 24 negative | 1 | ea | 3 | GK24 |
| 5 | GL-4X10 | Cable gland, four-cable, for 10 AWG PV wire | 12 | ea | 36 | GK24 |
| 6 | GL-PLUG | Hole plug (fit to unused holes, ship rest loose) | 48 | ea | 144 | GK24 |
| 7 | BD-4X | Breather/drain, Type 4X, at low point | 1 | ea | 3 | BD |
| 8 | MF-304-4 | Mounting feet, 304 stainless, set of 4 | 1 | set | 3 | Standard |
| 9 | FH-1085-32 | Fuse holder, 10 x 85 mm, 1,500 Vdc, 32 A, touch-safe | 24 | ea | 72 | Standard |
| 10 | FU-1085-25 | Fuse, gPV, 25 A, 1,500 Vdc, 10 x 85 mm | 24 | ea | 72 | F25 |
| 11 | NT-6-1500 | Negative string terminal, 14-6 AWG, 1,500 Vdc | 24 | ea | 72 | Standard |
| 12 | SW-400-2P15 | Disconnect, 400 A, 1,500 Vdc, two-pole, UL 98B | 1 | ea | 3 | Standard |
| 13 | HD-400-INT | Through-door handle, interlocked, for 400 A | 1 | ea | 3 | Standard |
| 14 | BUS-P-400 | Positive bus, tin-plated copper, 400 A | 1 | ea | 3 | Standard |
| 15 | BUS-N-400 | Negative bus, tin-plated copper, 400 A | 1 | ea | 3 | Standard |
| 16 | LG-2-600 | Output lug, two barrels, 2/0-600 kcmil AL/CU | 2 | ea | 6 | LUG2 |
| 17 | GB-14 | Ground bar, copper, 14 positions | 1 | ea | 3 | Standard |
| 18 | LG-G-1/0 | Ground lug, 6 AWG-1/0 AWG | 1 | ea | 3 | Standard |
| 19 | SPD-15-T2R | SPD, Type 2, MCOV 1,500 Vdc, In 20 kA, base with remote contact | 1 | ea | 3 | SPD-RC |
| 20 | SM-24-32 | String monitor, 24 channels, 32 A full scale, Modbus RTU RS-485 | 1 | ea | 3 | MON32 |
| 21 | PS-1500-24 | Power supply for monitor, array-fed | 1 | ea | 3 | MON32 |
| 22 | CBL-485 | RS-485 and SPD contact harness | 1 | ea | 3 | MON32 |
| 23 | WR-10-2KV | Internal jumper wire, 10 AWG, 2 kV, red and black | 60 | ft | 180 | Standard |
| 24 | WD-2X3 | Wire duct, slotted, 2 x 3 in. | 9 | ft | 27 | Standard |
| 25 | LB-690-STD | Label set, NEC Article 690 warnings | 1 | set | 3 | Standard |
| 26 | LB-RATE | Rating plate, serialized | 1 | ea | 3 | Standard |
| 27 | LB-ENG | Engraved project label, text per box (see Boxes and Labels) | 1 | ea | 3 | CL |
| 28 | QR-SB24 | Test and torque record, by serial number | 1 | ea | 3 | QA2 |
| 29 | HW-SB24 | Hardware kit, stainless | 1 | kit | 3 | Standard |
| 30 | DOC-SB24 | Installation manual and packing list | 1 | ea | 3 | Standard |
| Shaded = changed or added against the standard SB-24. All 24 positions are fused, spares included. Spare fuses ship loose with the lot: see BOM Lot Total. |   |   |   |   |   |   |
| Standard parts removed |   |   |   |   |   |   |
| Std item | Part no. | Description | Qty per box | Unit |   |   |
| 1 | ENC-S1-3R | Enclosure, Size 1, painted steel, Type 3R, hinged door, hasp | 1 | ea |   |   |
| 4 | GP-S1-BLK | Gland plate, Size 1, blank | 1 | ea |   |   |
| 7 | FU-1085-20 | Fuse, gPV, 20 A, 1,500 Vdc, 10 x 85 mm | 24 | ea |   |   |
| 13 | LG-1-600 | Output lug, one barrel, 4/0-600 kcmil AL/CU | 2 | ea |   |   |
| 16 | SPD-15-T2 | SPD, Type 2, MCOV 1,500 Vdc, In 20 kA, with base | 1 | ea |   |   |

**Sheet: BOM Lot Total**

| Lot parts total, 17 boxes plus loose spare fuses |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sum of both box types and the spare fuses required by 2.3.E. |   |   |   |   |   |   |
| Part no. | Description | Type A boxes | Type B boxes | Loose, with lot | Total | Unit |
| ENC-S1-4XP | Enclosure, Size 1, reinforced polyester, Type 4X, hinged door, hasp | 0 | 3 | 0 | 3 | ea |
| ENC-S2-4XP | Enclosure, Size 2, reinforced polyester, Type 4X, hinged door, hasp | 14 | 0 | 0 | 14 | ea |
| PNL-S1 | Back panel, Size 1, galvanized | 0 | 3 | 0 | 3 | ea |
| PNL-S2 | Back panel, Size 2 | 14 | 0 | 0 | 14 | ea |
| DF-S1 | Dead front, clear polycarbonate, Size 1 | 0 | 3 | 0 | 3 | ea |
| DF-S2 | Dead front, Size 2 | 14 | 0 | 0 | 14 | ea |
| GP-S1-24 | Gland plate, Size 1, drilled for 24 positive and 24 negative | 0 | 3 | 0 | 3 | ea |
| GP-S2-24 | Gland plate, Size 2, drilled for 24 positive and 24 negative | 14 | 0 | 0 | 14 | ea |
| GL-4X10 | Cable gland, four-cable, for 10 AWG PV wire | 168 | 36 | 0 | 204 | ea |
| GL-PLUG | Hole plug (fit to unused holes, ship rest loose) | 672 | 144 | 0 | 816 | ea |
| BD-4X | Breather/drain, Type 4X, at low point | 14 | 3 | 0 | 17 | ea |
| MF-304-4 | Mounting feet, 304 stainless, set of 4 | 14 | 3 | 0 | 17 | set |
| FH-1085-32 | Fuse holder, 10 x 85 mm, 1,500 Vdc, 32 A, touch-safe | 336 | 72 | 0 | 408 | ea |
| FU-1085-25 | Fuse, gPV, 25 A, 1,500 Vdc, 10 x 85 mm | 336 | 72 | 50 | 458 | ea |
| NT-6-1500 | Negative string terminal, 14-6 AWG, 1,500 Vdc | 336 | 72 | 0 | 408 | ea |
| SW-400-2P15 | Disconnect, 400 A, 1,500 Vdc, two-pole, UL 98B | 0 | 3 | 0 | 3 | ea |
| SW-600-2P15 | Disconnect, 600 A, 1,500 Vdc, two-pole, UL 98B | 14 | 0 | 0 | 14 | ea |
| HD-400-INT | Through-door handle, interlocked, for 400 A | 0 | 3 | 0 | 3 | ea |
| HD-600-INT | Through-door handle, interlocked, for 600 A | 14 | 0 | 0 | 14 | ea |
| BUS-N-400 | Negative bus, tin-plated copper, 400 A | 0 | 3 | 0 | 3 | ea |
| BUS-N-600 | Negative bus, tin-plated copper, 600 A | 14 | 0 | 0 | 14 | ea |
| BUS-P-400 | Positive bus, tin-plated copper, 400 A | 0 | 3 | 0 | 3 | ea |
| BUS-P-600 | Positive bus, tin-plated copper, 600 A | 14 | 0 | 0 | 14 | ea |
| LG-2-600 | Output lug, two barrels, 2/0-600 kcmil AL/CU | 28 | 6 | 0 | 34 | ea |
| LG-G-1/0 | Ground lug, 6 AWG-1/0 AWG | 14 | 3 | 0 | 17 | ea |
| GB-14 | Ground bar, copper, 14 positions | 14 | 3 | 0 | 17 | ea |
| SPD-15-T2R | SPD, Type 2, MCOV 1,500 Vdc, In 20 kA, base with remote contact | 14 | 3 | 0 | 17 | ea |
| SM-24-32 | String monitor, 24 channels, 32 A full scale, Modbus RTU RS-485 | 14 | 3 | 0 | 17 | ea |
| PS-1500-24 | Power supply for monitor, array-fed | 14 | 3 | 0 | 17 | ea |
| CBL-485 | RS-485 and SPD contact harness | 14 | 3 | 0 | 17 | ea |
| WR-10-2KV | Internal jumper wire, 10 AWG, 2 kV, red and black | 840 | 180 | 0 | 1020 | ft |
| WD-2X3 | Wire duct, slotted, 2 x 3 in. | 126 | 27 | 0 | 153 | ft |
| LB-690-STD | Label set, NEC Article 690 warnings | 14 | 3 | 0 | 17 | set |
| LB-ENG | Engraved project label, text per box (see Boxes and Labels) | 14 | 3 | 0 | 17 | ea |
| LB-RATE | Rating plate, serialized | 14 | 3 | 0 | 17 | ea |
| QR-SB24 | Test and torque record, by serial number | 14 | 3 | 0 | 17 | ea |
| HW-SB24 | Hardware kit, stainless | 14 | 3 | 0 | 17 | kit |
| DOC-SB24 | Installation manual and packing list | 14 | 3 | 0 | 17 | ea |

**Sheet: Price**

| Price |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Net US dollars. SB-24 Option Book effective April 1, 2026. FOB Lexington, freight allowed within Kentucky. Sales tax not included. |   |   |   |   |   |   |
| Option | Description | Net price | Type A | Type B | Type A, per box | Type B, per box |
| SB-24-1500 | Standard SB-24-1500, 24 positions, 400 A, 20 A, Type 3R | 2180 | 1 | 1 | 2180 | 2180 |
| E2-FRP | Size 2, reinforced polyester, Type 4X | 745 | 1 | 0 | 745 | 0 |
| E1-FRP | Size 1, reinforced polyester, Type 4X | 410 | 0 | 1 | 0 | 410 |
| BD | Breather/drain, Type 4X, fitted at low point | 38 | 1 | 1 | 38 | 38 |
| GK24 | Drilled gland plate, multi-cable glands for 24 positive and 24 negative 10 AWG PV wires, with hole plugs | 135 | 1 | 1 | 135 | 135 |
| F25 | 25 A gPV fuses in place of 20 A, set of 24 | 24 | 1 | 1 | 24 | 24 |
| D600 | 600 A two-pole disconnect, UL 98B, with 600 A bus and handle | 880 | 1 | 0 | 880 | 0 |
| LUG2 | Two-barrel output lugs, each barrel 2/0 AWG to 600 kcmil AL/CU, 90 °C, both poles | 96 | 1 | 1 | 96 | 96 |
| SPD-RC | SPD base with remote status contact, otherwise as standard | 58 | 1 | 1 | 58 | 58 |
| MON32 | 24-channel string monitor, 32 A full scale per channel, otherwise as MON20 | 715 | 1 | 1 | 715 | 715 |
| CL | Engraved project label, text per box | 45 | 1 | 1 | 45 | 45 |
| QA2 | Torque witness marks, test and torque record by serial number | 60 | 1 | 1 | 60 | 60 |
| W5 | Warranty extended to 5 years | 110 | 1 | 1 | 110 | 110 |
| Net price per box |   |   |   |   | 5086 | 3871 |
| Q-26-0318 price per box |   |   |   |   | 2180 | 2180 |
| Difference per box |   |   |   |   | 2906 | 1691 |
| Lot total |   |   |   |   |   |   |
| Item | Description | Unit price | Qty |   | Extended |   |
| Type A | 22-string boxes | 5086 | 14 |   | 71204 |   |
| Type B | 16-string boxes: CB-08, CB-16, CB-17 | 3871 | 3 |   | 11613 |   |
| FAT | Witnessed factory acceptance test, one visit, up to 3 boxes. Covers one box of each type (2.9.C). | 1800 | 1 |   | 1800 |   |
| FS25 | Spare 25 A fuses, box of 10. 10% of the 408 fuses installed is 41, so 5 boxes (2.3.E). | 78 | 5 |   | 390 |   |
| Lot total, net |   |   | 17 |   | 85007 |   |
| Q-26-0318 lot total: 17 standard SB-24-1500 |   | 2180 | 17 |   | 37060 |   |
| Difference from Q-26-0318 |   |   |   |   | 47947 |   |
| Difference, % |   |   |   |   | 1.2938 |   |
| Building Type B instead of the big box on three boxes saves \$3,645. |   |   |   |   |   |   |
| Crating and tagging each box individually (1.6.A) has no Option Book price. It is carried at \$0 and needs John Harris to confirm. |   |   |   |   |   |   |
| This is a price build from the Option Book, not a quotation. Q-26-0318 covers standard boxes only, so a revised quotation is needed before the PO. |   |   |   |   |   |   |
| Cost effect of the deviation (reference only, not in the price above) |   |   |   |   |   |   |
| Item | Description | Unit price | Qty |   | Extended |   |
| 2F | Dual-pole fusing, 24 holders and 24 fuses per box | 520 | 17 |   | 8840 |   |
| E2-FRP less E1-FRP | Type B boxes would need Size 2 (2F is Size 2 only) | 335 | 3 |   | 1005 |   |
| FS25 | More spare fuses: 82 needed instead of 41, so 9 boxes of 10, not 5 | 78 | 4 |   | 312 |   |
| Dual-pole fusing would have added, if it could be built |   |   |   |   | 10157 |   |

**Sheet: Schedule**

| Order release and delivery |   |   |   |
|---|---|---|---|
| Option Book lead times. Calculated back from the E-602 site date. |   |   |   |
| Latest order release |   |   |   |
| Step | Date | Weeks | Basis |
| Boxes required on site | 2026-09-21 |   | E-602 Rev C, Design Basis sheet |
| Ship from Lexington | 2026-09-14 | 1 | Freight within Kentucky, 1 week |
| Witnessed FAT begins, by | 2026-09-07 | 1 | FAT adds 1 week. Palisades needs to attend. Labor Day is Sep 7. |
| Build and test begins | 2026-08-24 | 2 | 2 weeks to build and test |
| Latest order release | 2026-06-29 | 8 | Longest component lead: 600 A disconnect (D600). Leads run together, not added. |
| Total, release to site |   | 12 | No float is included. June 26 or earlier is safer. |
| Component lead times in this order |   |   |   |
| Option | Lead (weeks) | Used on | Latest date this part can be ordered if the rest of the order holds |
| D600: 600 A two-pole disconnect, UL 98B, with 600 A bus and handle | 8 | A | 2026-06-29 |
| E2-FRP: Size 2, reinforced polyester, Type 4X | 7 | A | 2026-07-06 |
| MON32: 24-channel string monitor, 32 A full scale per channel, otherwise as MON20 | 6 | A and B | 2026-07-13 |
| E1-FRP: Size 1, reinforced polyester, Type 4X | 5 | B | 2026-07-20 |
| GK24: Drilled gland plate, multi-cable glands for 24 positive and 24 negative 10 AWG PV wires, with hole plugs | 3 | A and B | 2026-08-03 |
| SPD-RC: SPD base with remote status contact, otherwise as standard | 3 | A and B | 2026-08-03 |
| SB-24-1500: Standard SB-24-1500, 24 positions, 400 A, 20 A, Type 3R | 2 | A and B | 2026-08-10 |
| BD: Breather/drain, Type 4X, fitted at low point | 2 | A and B | 2026-08-10 |
| F25: 25 A gPV fuses in place of 20 A, set of 24 | 2 | A and B | 2026-08-10 |
| LUG2: Two-barrel output lugs, each barrel 2/0 AWG to 600 kcmil AL/CU, 90 °C, both poles | 2 | A and B | 2026-08-10 |
| CL: Engraved project label, text per box | 1 | A and B | 2026-08-17 |
| Palisades review against the release date |   |   |   |
| Step | Date |   | Basis |
| Submittal and Deviation Request sent | 2026-06-18 |   | Assumes you forward it the day you receive it |
| Reply due, 5 business days | 2026-06-26 |   | Spec 1.4.E. June 19 counted as a holiday (Juneteenth). June 25 if Palisades works that day. |
| Calendar days from reply to latest release | 3 |   | Over a weekend: one business day. |
| If the reply runs late |   |   |   |
| Only the 600 A disconnects need a June 29 release. Releasing those alone would hold the site date and move the deadline for the rest of the order to July 6 (the Size 2 enclosures). This split release is a suggestion and needs John Harris to agree terms. |   |   |   |
| The July 17 date on Q-26-0318 is price validity only. An order released on July 17 would reach site on October 9, 18 days late. |   |   |   |

**Sheet: Boxes and Labels**

| Box assignment and door label text |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| E-602 Rev C. Label text is needed at order release (option CL, spec 2.8.B). |   |   |   |   |   |   |   |   |   |
| Box no. | Array block | Strings | Type | Spare positions | String Voc at -20 °C (V) | Box max circuit current (A) | Feeder per pole | Equipment ground | Engraved label text |
| CB-01 | North 1 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-01. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-02 | North 2 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-02. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-03 | North 3 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-03. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-04 | North 4 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-04. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-05 | North 5 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-05. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-06 | North 6 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-06. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-07 | North 7 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-07. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-08 | North 8 | 16 | B | 8 | 1485.59 | 316.8 | (2) 250 kcmil AL | 3 AWG CU | CB-08. Max string voltage 1,486 Vdc. Box max circuit current 316.8 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-09 | North 9 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-09. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-10 | South 1 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-10. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-11 | South 2 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-11. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-12 | South 3 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-12. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-13 | South 4 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-13. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-14 | South 5 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-14. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-15 | South 6 | 22 | A | 2 | 1485.59 | 435.6 | (2) 500 kcmil AL | 1 AWG CU | CB-15. Max string voltage 1,486 Vdc. Box max circuit current 435.6 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-16 | South 7 | 16 | B | 8 | 1485.59 | 316.8 | (2) 250 kcmil AL | 3 AWG CU | CB-16. Max string voltage 1,486 Vdc. Box max circuit current 316.8 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| CB-17 | South 8 | 16 | B | 8 | 1485.59 | 316.8 | (2) 250 kcmil AL | 3 AWG CU | CB-17. Max string voltage 1,486 Vdc. Box max circuit current 316.8 A. String fuses: gPV, 25 A, 1,500 Vdc. |
| Total |   | 356 |   |   |   |   |   |   | Type A: 14 boxes. Type B: 3 boxes (CB-08, CB-16, CB-17). |
