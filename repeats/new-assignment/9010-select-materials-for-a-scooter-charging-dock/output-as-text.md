# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RD-1\_Material\_Recommendations.docx

[Open the file](output/RD-1_Material_Recommendations.docx) · Word document, 220 KB

For Pedro Rojas, Sandhill Mobility \| From Agnieszka Marshall, Pinecastle Materials \| Design review, March 19, 2026

All four open parts have a material on your lists that meets every limit in section 4. Together they weigh **3.45 kg** and cost **\$28.48 a dock**, which is **\$5.22 under** the \$33.70 target. None of the four penciled materials meets its limits. The post alloy was right, but it needs the 1/4 in wall.

| **Part**               | **My pick**                                       | **Penciled**            | **Why the penciled one is out**                          | **Weight, kg (limit)** | **Cost (target)**     |
|------------------------|---------------------------------------------------|-------------------------|----------------------------------------------------------|------------------------|-----------------------|
| **Cover**              | **AP-320**, PC/PBT                                | PC, AP-205              | No 5V rating, brittle at −20 °C, cracks in the wipe test | 0.90 (1.0)             | \$6.19 (\$7.00)       |
| **Contact carrier**    | **AP-425H**, 30% glass PBT, hydrolysis-stabilized | Nylon 66, AP-415        | Grows 0.45% with moisture, limit 0.20%                   | 0.10 (none)            | \$0.77 (\$1.00)       |
| **Contact finger** (2) | **C70250 TM02**, copper-nickel-silicon            | C17200 beryllium copper | 1.19 W of heating, limit 0.55 W. Over on cost            | 0.01 (none)            | \$0.37 (\$0.70)       |
| **Post tube**          | **6061-T6, 1/4 in wall**                          | 6061-T6, 1/8 in wall    | Safety factor 1.23 at the weld, limit 2.0                | 2.45 (3.0)             | \$21.15 (\$25.00)     |
| **Four parts**         |                                                   |                         |                                                          | **3.45**               | **\$28.48 (\$33.70)** |

##### Needs a decision at the review

1.  **Base weld size (Aaron).** The tube passes with the 1/4 in wall, but the 3/16 fillet on the drawing does not keep up with it. By hand calculation the weld has a factor of only about 1.7 against breaking at the 2,700 N bump. The usual aluminum practice is at least 1.95. A 1/4 in fillet brings it to about 2.3. I recommend the change. It is the same joint in the same fixture.

2.  **Base plate thickness (Aaron).** At 3/8 in, an aluminum plate works out to about 18 ksi next to the weld, where as-welded yield is 15 ksi. Please run it in FEA before the callout is frozen. My estimate is that it needs 5/8 in, which adds 0.53 kg to the dock.

3.  **Supplier paperwork (Nathan, Yolanda).** None of the lists shows RoHS or REACH status, and you allow no exceptions. I would not release tooling on March 30 without the declarations, or without a UL card showing 5VA and f1 for AP-320 in green.

The calculation behind every number is in RD-1_Material_Selection_Data.xlsx, with all 20 resins, 9 strips and 12 tubes checked.

#### Weight and cost against target

| **Part**           | **Weight, kg** | **Limit, kg** | **Under** | **Cost**    | **Target**  | **Under**  |
|--------------------|----------------|---------------|-----------|-------------|-------------|------------|
| Cover              | 0.897          | 1.0           | 0.103     | \$6.19      | \$7.00      | \$0.81     |
| Contact carrier    | 0.097          | none set      |           | \$0.77      | \$1.00      | \$0.23     |
| Contact fingers, 2 | 0.014          | none set      |           | \$0.37      | \$0.70      | \$0.33     |
| Post tube          | 2.445          | 3.0           | 0.555     | \$21.15     | \$25.00     | \$3.85     |
| **Four parts**     | **3.453**      |               |           | **\$28.48** | **\$33.70** | **\$5.22** |

- **Spend.** At quoted prices this is about \$34,200 in year 1 (1,200 docks) and \$57,000 a year at 2,000 docks.

- **Against the penciled materials.** Those add up to \$17.46 a dock, so my picks cost \$11.02 more. Most of that is the thicker post wall.

- **14 kg dock.** The four parts, the 4.1 kg charger and a 3/8 in aluminum base plate come to 8.3 kg. That leaves 5.7 kg for the chassis plate, anchors, cord set, gasket and packing, or 5.1 kg with a 5/8 in plate. Your files give no weights for those, so I can’t confirm the total.

- **Minimum buys.** The carrier needs about 256 lb in year 1 and the minimum is 500 lb (\$1,800). The fingers need about 37 lb against a 50 lb minimum (\$595). Both carry into year 2.

- **Price dates.** The tube quote runs out April 2. The resin prices are good through April 30. Both lapse before first articles in June.

These are material costs only, on the basis in section 6: net weight for molded parts, gross strip for fingers. The cover includes \$0.18/lb for the RAL 6005 color match. Coating, plating, stamping, molding and welding are not included.

#### Cover, RD1-101: AP-320

**Pick: AP-320, PC/PBT, impact modified, flame retardant, UV stabilized.** It is the only resin on Nathan’s list that meets all eight limits. The flame retardant is non-halogen, so it also suits the resort groups.

| **Requirement**       | **Limit**                | **AP-320 (pick)** | **AP-216 (next best)** | **AP-205 PC (penciled)** |
|-----------------------|--------------------------|-------------------|------------------------|--------------------------|
| 5V flammability       | 5VA at 3.0 mm or thinner | 5VA at 2.5        | 5VA at 3.0             | **None**                 |
| UL 746C outdoor       | f1                       | f1                | f1                     | f1                       |
| HDT at 1.82 MPa       | 90 °C min                | 98                | 121                    | 129                      |
| Notched Izod, −20 °C  | 400 J/m min              | 560               | 690                    | **170**                  |
| Flexural modulus      | 1,900 MPa min            | 2,150             | 2,200                  | 2,350                    |
| Sunscreen, DEET, quat | A or B                   | B, marks only     | **C, crazes**          | **D, cracks**            |
| Weight                | 1.0 kg max               | 0.90              | 0.82                   | 0.83                     |
| Resin cost in green   | \$7.00 max               | \$6.19            | **\$7.30**             | \$4.67                   |

##### Why it beat the others

- **Cold impact removes nearly everything.** Only AP-320 and AP-216 clear 400 J/m at −20 °C. The rest are at 330 or below, including the flame-retardant PC (AP-210, 160 J/m).

- **Sunscreen and DEET remove the PC and ABS family.** PC, PC/ABS, ABS and ASA all cracked in Nathan’s wipe test. The PBT in AP-320 is what protects it.

- **PVC (AP-131) is cheap and resists the chemicals**, but it softens at 69 °C and your panel measured 78 °C. It also contains chlorine.

##### Next best

AP-216, the PC-siloxane. It is tougher in the cold and has more heat margin, but it crazes in the wipe test and comes to \$7.30 once the green is added. It would need a protective coating, so it is not a drop-in backup. There is no true second source on this list. I would ask Nathan now whether he can qualify a second PC/PBT.

##### Watch out for

- **Heat margin is 8 °C on the limit.** 98 °C is a typical value, not a guarantee. Ask Nathan for the supplier’s minimum, and ask Aaron whether the FEA used stiffness at room temperature or at 78 °C. This resin is softer hot.

- **Get the UL card for the green.** Color can change a 5VA or f1 listing. The lab will also want the resin maker’s name, grade and UL file number, and Nathan’s list gives only his own codes.

- **Wipe test on real parts.** The B rating came at 40 °C on test bars. Repeat it at 78 °C on first articles, around the gate, the slot corners and the bosses.

- **Brass inserts.** Heat-stake them after molding rather than molding them in cold. Trapped stress around an insert is where this material would crack first. Have them cleaned of oil.

- **Press size.** It fits press 5 on shot size, about 41% of capacity. At 3 to 4 tons per square inch it needs roughly 387 to 516 tons and that press is 500. Nathan should confirm with a fill study before the tool is cut.

- **Drying and melt temperature.** PC/PBT loses toughness if it is molded wet or overheated. Nathan has run it before, on meter covers.

- **Rating label (item 18).** Check that its adhesive is UL 969 listed for a PC/PBT surface.

#### Contact carrier, RD1-102: AP-425H

**Pick: AP-425H, PBT with 30% glass, non-halogen flame retardant, high CTI, hydrolysis-stabilized, black.** AP-425 and AP-425H are the only entries that meet every limit. I chose the H version because this part sits hot and wet for 10 years, which slowly breaks down ordinary PBT. It costs 5 cents more per part.

| **Requirement**            | **Limit**                | **AP-425H (pick)** | **AP-522 PPA** | **AP-415 nylon (penciled)** |
|----------------------------|--------------------------|--------------------|----------------|-----------------------------|
| Flammability               | V-0 at 1.5 mm or thinner | V-0 at 0.8         | V-0 at 0.8     | V-0 at 0.8                  |
| RTI, electrical / strength | 120 °C min               | 130 / 130          | 140 / 140      | 130 / 125                   |
| HDT at 1.82 MPa            | 150 °C min               | 203                | 275            | 240                         |
| CTI                        | 400 V min                | 600                | 600            | 600                         |
| Moisture growth            | 0.20% max                | 0.05               | 0.15           | **0.45**                    |
| Tensile strength           | 90 MPa min               | 112                | 160            | 150 dry, lower in service   |
| Resin cost                 | \$1.00 max               | \$0.77             | **\$1.36**     | \$0.60                      |

##### Why it beat the others

- **Nylon 66 (AP-415) moves too much.** 0.45% on a 50 mm pitch is 0.23 mm, and you have ±0.10. The PBT grows 0.03 mm.

- **AP-422, Nathan’s “old standby” PBT, tracks.** Its CTI is 225 V against Arjun’s 400 V, and its flame retardant is brominated. It looks almost the same on paper, so the AP number on the purchase order matters.

- **PPS (AP-510) has the best heat rating but a CTI of 125 V**, and it costs \$1.20. Glass-filled PC and PEI also fail on tracking.

##### Next best

Standard AP-425, at \$0.71. It meets every limit, with less protection against hot moisture. If PBT is ruled out altogether, use AP-522 PPA. It meets every performance limit but costs \$1.36, and it has to run in Nathan’s hot-oil press 2.

##### Watch out for

- **Confirm the AP-425H data sheet.** Nathan’s list gives it one line: same UL card, \$0.25/lb more. I assumed its strength matches AP-425. It needs at least 90 MPa.

- **Heat moves the pitch too.** Going from 23 to 105 °C, glass-filled PBT grows about 0.11 mm on 50 mm along the glass, and about three times that across it. That uses up the ±0.10 on its own and would for any resin here. Gate the part so the glass runs along the pitch, and have Aaron say whether ±0.10 applies hot. The bars are 20 mm wide and the fingers 12, so contact itself is not at risk.

- **Screw bosses.** This resin is stiff and not very tough (75 J/m). Set a torque limit for the four self-tapping screws with a strip-out test on first articles.

- **Dry the resin well.** Wet PBT breaks down in the barrel and comes out brittle.

#### Contact finger, RD1-103: C70250 TM02

**Pick: C70250 (copper-nickel-silicon), TM02 temper.** This part needs a good spring and a good conductor at once. It is the only strip quoted that is both, inside the cost target, and it has no beryllium.

| **Requirement**                | **Limit**       | **C70250 TM02 (pick)** | **C17410 HT (next best)** | **C17200 (penciled)** |
|--------------------------------|-----------------|------------------------|---------------------------|-----------------------|
| Bending stress, share of yield | 60% max         | 48%                    | 43%                       | 37%                   |
| Contact force, end of life     | 9.0 N min       | 11.3                   | 11.7                      | 11.4                  |
| Bulk heating at 50 A           | 0.55 W max      | 0.51                   | 0.45                      | **1.19**              |
| Bend at R2.0, good way         | R2.0 or tighter | R1.6                   | R0.8                      | R1.6                  |
| Life, 110,000 dockings         | No fatigue      | Clears 10⁸             | Clears 10⁸                | Clears 10⁸            |
| Strip cost per finger          | \$0.35 max      | \$0.18                 | **\$0.42**                | **\$0.45**            |

(picture: Scatter chart of end-of-life contact force against bulk heating for eight copper alloys. C70250 TM02 is inside both limits.)

Green area meets both force and heating. Full-hard 301 stainless is off the chart at 10.1 W.

##### Why it beat the others

- **Beryllium copper C17200 is a better spring than you need and a poor conductor.** At 17% IACS it makes more than twice the allowed heat.

- **C19400 comes close at \$0.13**, but it runs at 70% of yield and would take a set. Its 9.1 N is right on the limit.

- **Copper, brass and phosphor bronze** all fall below 9 N by end of life. Brass and bronze also run too hot.

- **C70250 TM03, the harder temper, makes 0.58 W.** The two tempers look alike on paper, so TM02 must be on the purchase order and the mill cert.

##### Next best

C17410 HT. It meets every technical limit with slightly less heat, but costs \$0.42 a finger, \$0.47 more per dock, and contains beryllium. Use it only if C70250 can’t be had.

##### Watch out for

- **The spring needs enough travel.** 1.60 mm is the maximum deflection. At end of life it needs at least 1.27 mm to hold 9 N, or 1.37 mm with strip at the thin end of tolerance. Aaron should check that the stack-up never falls below 1.4 mm.

- **Test the temperature with the real contact.** The 0.55 W covers the strip only. Heat at the silver contact spot comes on top and could be of similar size. Arjun should run 50 A until it settles and confirm the finger stays under 105 °C, with new fingers and with cycled ones.

- **Silver wear.** 5 µm over 110,000 wipes is worth checking in the same cycle test. I have left the plating as settled.

- **Do not heat treat after forming.** The strip arrives at full properties from the mill.

- **Lead time is 3 weeks**, so order by early May for June first articles.

#### Post tube, RD1-104: 6061-T6, 1/4 in wall

**Pick: 6061-T6 extruded tube, 3 x 2 x 0.250 in wall.** It is the only tube of the 12 quoted that meets every limit. Aaron had the right alloy. The wall has to double because welding takes 6061-T6 from 35 ksi yield down to 15 ksi at the base, where the bump load is highest, and you don’t heat treat afterward.

| **Requirement**          | **Limit**        | **6061-T6, 0.250 (pick)** | **304/304L, 0.120 (next best)** | **6061-T6, 0.125 (penciled)** |
|--------------------------|------------------|---------------------------|---------------------------------|-------------------------------|
| Safety factor, as-welded | 2.0 min          | 2.13                      | 2.37                            | **1.23**                      |
| Deflection at 500 mm     | 4.0 mm max       | 1.5                       | 1.0                             | 2.7                           |
| Corrosion, 10 years      | No rust staining | Meets, coated             | At risk in salt air             | Meets, coated                 |
| Weight                   | 3.0 kg max       | 2.45                      | **3.52**                        | 1.29                          |
| Cost                     | \$25.00 max      | \$21.15                   | **\$28.68**                     | \$11.29                       |

(picture: Chart of safety factor at the weld against tube weight for twelve tubes. Only 6061-T6 with a 0.250 inch wall meets both limits.)

Labels are wall thickness in inches. Only 6061-T6 at 0.250 lands in the green area.

##### Why it beat the others

- **6061-T6 at 0.188 wall reaches only 1.72.** It would be \$4.78 cheaper, but there is no way around the weld.

- **6063-T52 is too weak** at any wall, 1.14 at best.

- **Galvanized A500 is cheapest for its strength**, but it is the RD-0 post that bled rust at the beach, and it weighs 3.5 kg before zinc.

- **Thin stainless (0.083) misses on strength** at 1.71. 316/316L at 0.120 is strong enough but costs \$42.21.

##### Next best

304/304L at 0.120 wall. It passes on strength and stiffness, but is 0.52 kg over the weight limit and \$3.68 over on cost. It can tea-stain in salt air, so the beach sites would really need 316/316L.

##### Watch out for

- **The weld and base plate, covered on page 1.** Specify ER5356 filler. With ER4043 the 3/16 fillet drops to about 1.15 against breaking.

- **Wall tolerance.** The factor is 2.13 at nominal and reaches 2.0 at 0.229 in. Ask Taft to confirm a minimum wall of 0.230 in.

- **Deflection is for the tube alone.** It uses 1.5 mm of the 4.0. Flex in the base plate and anchors comes on top, so include it in the FEA.

- **Wet concrete and stainless anchors attack bare aluminum.** Coat the underside of the base plate, put a thin hard plastic shim under it, and fit insulating sleeves and washers at the four 316 anchors. Seal around the two strike pad screws the same way. These are small additions to the BOM, not changes to settled parts.

- **Let water out.** Pressure washing will get inside the tube. Leave a drain path at the base.

- **Conversion coat must be the hex-chrome-free type.** The older type contains hexavalent chromium, which RoHS restricts. The chassis plate (item 6) also has a conversion coat, so confirm that one with the shop too.

- **Cord clearance.** The inside shrinks from 2.75 x 1.75 to 2.50 x 1.50 in. Check that the cord set’s GFCI plug still passes through.

#### Callouts for the drawings

Aaron, these can be pasted as written, except the two lines in bold that wait on decisions 1 and 2. The same material lines go in the BOM.

| **Drawing**                 | **Block**      | **Text**                                                                                                                                                                |
|-----------------------------|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **RD1-101** Cover           | Material       | PC/PBT, IMPACT MODIFIED, NON-HALOGEN FR, UV STABILIZED. APOPKA AP-320. UL 94 5VA AT 2.5 mm, UL 746C f1, IN COLOR SUPPLIED. NO SUBSTITUTION.                             |
|                             | Finish         | MOLDED COLOR RAL 6005, LIGHT TEXTURE (no change)                                                                                                                        |
| **RD1-102** Contact carrier | Material       | PBT, 30% GLASS, NON-HALOGEN FR, HIGH CTI, HYDROLYSIS STABILIZED. APOPKA AP-425H, BLACK. UL 94 V-0 AT 0.8 mm, CTI 600 V, RTI 130 °C. AP-422 NOT ACCEPTABLE.              |
|                             | Finish         | AS MOLDED, BLACK (no change)                                                                                                                                            |
| **RD1-103** Contact finger  | Material       | COPPER ALLOY UNS C70250, TEMPER TM02 (MILL HARDENED), STRIP 0.80 ±0.02 x 16.0 mm, ASTM B422. MIN YIELD 85 ksi (586 MPa), MIN CONDUCTIVITY 40% IACS. MILL CERT REQUIRED. |
|                             | Finish         | Ag 5 µm OVER Ni 2 µm, AFTER FORM (no change)                                                                                                                            |
|                             | Add note       | DO NOT HEAT TREAT AFTER FORMING.                                                                                                                                        |
| **RD1-104** Post tube       | Material       | ALUMINUM 6061-T6 EXTRUDED RECTANGULAR TUBE, 3.00 x 2.00 x 0.250 in WALL, ASTM B221.                                                                                     |
|                             | Finish         | AFTER WELDING: CHEMICAL CONVERSION COAT, MIL-DTL-5541 TYPE II CLASS 1A (NO HEXAVALENT CHROMIUM), THEN POLYESTER POWDER COAT RAL 6005.                                   |
|                             | Replace note 2 | WALL 0.250 in NOMINAL, 0.230 in MIN. NOTHING INSIDE THE TUBE BUT THE CORD.                                                                                              |
|                             | Replace note 3 | BASE JOINT: 1/4 in FILLET WELD ALL AROUND, ER5356 FILLER, AS-WELDED. NO POST-WELD HEAT TREAT. **(1/4 in is subject to decision 1. The Rev B drawing says 3/16.)**       |
| **RD1-105** Base plate      | Material       | ALUMINUM 6061-T651 PLATE, ASTM B209. THICKNESS PER FEA. **(Rev B is 3/8 in. See decision 2.)**                                                                          |
|                             | Finish         | SAME AS RD1-104, INCLUDING UNDERSIDE.                                                                                                                                   |

#### To close before tool kickoff, week of March 30

| **Who** | **What**                                                                                                                                                    |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Nathan  | Resin maker, grade name and UL card for AP-320 (in RAL 6005) and AP-425H. RoHS and REACH declarations for both. AP-425H data sheet. Clamp check on press 5. |
| Yolanda | RoHS and REACH declarations from Gulfline and Taft, and for the coatings. Minimum wall from Taft. Tube order or extension before April 2.                   |
| Aaron   | Weld size, base plate thickness, finger deflection stack-up (1.4 mm or more), carrier pitch hot, GFCI plug clearance.                                       |
| Arjun   | 50 A temperature-rise and cycle test plan for first articles. Confirm the lab will accept the resins above.                                                 |

#### What these numbers rest on

- Resin values are typical figures from Nathan’s list, not guaranteed minimums. Strip strength and conductivity are quoted minimums. Aluminum weld yield is the as-welded figure on the Taft quote.

- Corrosion ratings for the post are my judgment. Everything else is a list value or a calculation.

- Three inputs are standard reference figures that are not in your files: weld filler strength (17 ksi for ER5356, 11.5 ksi for ER4043), the thermal growth of glass-filled PBT, and clamp tonnage per square inch.

- The weld and base plate results are hand calculations. The anchor hole positions were scaled off the drawing. They are good enough to raise the question, not to release a part.

## RD-1\_Material\_Selection\_Data.xlsx

[Open the file](output/RD-1_Material_Selection_Data.xlsx) · Excel workbook, 55 KB

**Sheet: Summary**

| RD-1 Roost dock: material picks for the four open parts |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Roll-up of the check sheets. Every number is live. For design review, March 19, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Pick | Candidates checked | Meeting every limit | Weight per dock, kg | Weight limit, kg | Under limit, kg | Cost per dock, \$ | Cost target, \$ | Under target, \$ | Next best | Penciled on drawing | Penciled misses on |
| Cover, RD1-101 | AP-320, PC/PBT, impact modified, FR, UV | 21 | 1 | 0.897 | 1 | 0.103 | 6.1897 | 7 | 0.8103 | AP-216 PC-siloxane (crazes, over on cost) | AP-205 PC, UV | 5VA rating. Cold impact. Chemicals. |
| Contact carrier, RD1-102 | AP-425H, PBT 30% glass, FR, high CTI, hydrolysis-stabilized | 21 | 2 | 0.0967 | none set | - | 0.7676 | 1 | 0.2324 | AP-425, then AP-522 PPA (over on cost) | AP-415 PA66, 30% glass | Moisture growth. |
| Contact finger, RD1-103 (2) | C70250 TM02, Cu-Ni-Si strip | 9 | 1 | 0.014 | none set | - | 0.3665 | 0.7 | 0.3335 | C17410 HT (over on cost, has beryllium) | C17200 beryllium copper | Heating. Cost. |
| Post tube, RD1-104 | 6061-T6, 3 x 2 x 0.250 in wall | 12 | 1 | 2.4451 | 3 | 0.5549 | 21.1549 | 25 | 3.8451 | 304/304L x 0.120 (over on weight and cost) | 6061-T6 x 0.125 | Strength at weld. |
| Four parts |   |   |   | 3.4527 |   |   | 28.4787 | 33.7 | 5.2213 |   |   |   |
| Spend on the four parts |   |   |   |   |   |   |   |   |   |   |   |   |
| Year 1, \$ |   | 34174.5 | 1,200 docks, at quoted prices, minimum buys ignored |   |   |   |   |   |   |   |   |   |
| Each year after, \$ |   | 56957.5 | 2,000 docks |   |   |   |   |   |   |   |   |   |
| Penciled materials, \$ per dock |   | 17.46 | Cheaper, but none of the four meets its limits |   |   |   |   |   |   |   |   |   |
| Against the 14 kg dock |   |   |   |   |   |   |   |   |   |   |   |   |
| Four open parts, kg |   | 3.4527 |   |   |   |   |   |   |   |   |   |   |
| Charger, kg |   | 4.1 | BOM item 8 |   |   |   |   |   |   |   |   |   |
| Base plate, 6061, 3/8 in, kg |   | 0.7961 | 0.53 kg more if it goes to 5/8 in. See Extra checks |   |   |   |   |   |   |   |   |   |
| Subtotal, kg |   | 8.3488 |   |   |   |   |   |   |   |   |   |   |
| Left for everything else, kg |   | 5.6512 | Chassis plate, anchors, cord set, gasket, packing. No weights for these in the files |   |   |   |   |   |   |   |   |   |

**Sheet: Limits**

| Limits and inputs |   |   |   |   |
|---|---|---|---|---|
| Every check in this file reads from here. Blue = typed in from your files. Change a value and the checks follow. |   |   |   |   |
| Part | Item | Value | Unit | Source |
| Cover | 5VA rating at this thickness or thinner | 3 | mm | Plan 4.1 |
| Cover | UL 746C outdoor rating | f1 |   | Plan 4.1 |
| Cover | HDT at 1.82 MPa, min | 90 | °C | Plan 4.1 |
| Cover | Notched Izod at −20 °C, min | 400 | J/m | Plan 4.1 |
| Cover | Flexural modulus, min | 1900 | MPa | Plan 4.1 |
| Cover | Chemical rating, worst allowed (A or B) | B |   | Plan 4.1: no crazing or cracking, marking OK. Key on resin list |
| Cover | Weight, max | 1 | kg | Plan 4.1 |
| Cover | Resin cost, max | 7 | \$/part | Plan 4.1, in RAL 6005 |
| Cover | Net part volume | 690 | cm³ | RD1-101 note 2 |
| Cover | Custom color match adder | 0.18 | \$/lb | Resin list, footnote |
| Carrier | V-0 rating at this thickness or thinner | 1.5 | mm | Plan 4.2 |
| Carrier | RTI, electrical and strength, min | 120 | °C | Plan 4.2 |
| Carrier | HDT at 1.82 MPa, min | 150 | °C | Plan 4.2 |
| Carrier | CTI, min | 400 | V | Plan 4.2 |
| Carrier | Moisture growth, max | 0.2 | % | Plan 4.2 |
| Carrier | Tensile strength, min | 90 | MPa | Plan 4.2 |
| Carrier | Resin cost, max | 1 | \$/part | Plan 4.2, black (no color adder) |
| Carrier | Net part volume | 62 | cm³ | RD1-102 note 1 |
| Carrier | AP-425H adder over AP-425 | 0.25 | \$/lb | Resin list, AP-425 note |
| Finger | Thickness | 0.8 | mm | Plan 4.3, RD1-103 |
| Finger | Width | 12 | mm | Plan 4.3, RD1-103 |
| Finger | Free length | 30 | mm | Plan 4.3, RD1-103 |
| Finger | Working deflection | 1.6 | mm | Plan 4.3, RD1-103 |
| Finger | Conducting length | 45 | mm | Plan 4.3, RD1-103 note 5 |
| Finger | Current per finger | 50 | A | Plan 4.3, Rev B |
| Finger | Bending stress, max share of minimum yield | 0.6 |   | Plan 4.3 |
| Finger | Contact force after relaxation, min | 9 | N | Plan 4.3 |
| Finger | Bulk resistance heating, max | 0.55 | W | Plan 4.3 |
| Finger | Inside bend radius, good way | 2 | mm | Plan 4.3, RD1-103 |
| Finger | Strip cost, max | 0.35 | \$/finger | Plan 4.3 |
| Finger | Strip width, gross | 16 | mm | Plan 6 |
| Finger | Progression, gross | 62 | mm | Plan 6 |
| Post | Outside size across travel | 2 | in | Plan 4.4, frozen |
| Post | Outside size fore-aft | 3 | in | Plan 4.4, frozen |
| Post | Wall, max | 0.25 | in | Plan 4.4 |
| Post | Bump load | 2700 | N | Plan 4.4 |
| Post | Load height above base plate | 500 | mm | Plan 4.4 |
| Post | Safety factor on as-welded yield, min | 2 |   | Plan 4.4 |
| Post | Deflection at load point, max | 4 | mm | Plan 4.4 |
| Post | Weight, max | 3 | kg | Plan 4.4 |
| Post | Material cost, max | 25 | \$/tube | Plan 4.4, with galvanizing if used |
| Post | Cut length | 620 | mm | Plan 4.4 |
| Post | Galvanizing adder, on black weight | 0.7 | \$/lb | Taft quote, A500 rows and note 4 |
| Program | Docks, year 1 | 1200 |   | Plan 3 |
| Program | Docks per year after that | 2000 |   | Plan 3 |
| Conversion | Pounds per kilogram | 2.2046 |   |   |
| Conversion | MPa per ksi | 6.8948 |   |   |
| Conversion | Resistivity at 100% IACS, 20 °C | 0.0172 | Ω·mm²/m | Standard copper value |

**Sheet: Cover**

| Cover, RD1-101: all resins against section 4.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limits in row 5 come from the Limits sheet. Weight = sp. gr. x 690 cm³. Cost = weight x (list price + \$0.18/lb color match). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | Description | 5V rating | at mm | UL 746C outdoor | HDT, °C | Izod −20 °C, J/m | Flex modulus, MPa | Chemical rating | Weight, kg | Resin cost in RAL 6005, \$ | Resort preference: no Br or Cl flame retardant | Limits missed | Misses on | Verdict | Where it landed |
| Limit |   |   | 5VA at ≤ 3.0 | f1 | ≥ 90 | ≥ 400 | ≥ 1,900 | A or B | ≤ 1.00 | ≤ 7.00 | preference |   |   |   |   |
| AP-104 | PP copolymer, UV | - | - | f2 | 54 | 60 | 1200 | A | 0.621 | 1.725 | Yes | 5 | 5VA rating. f1 outdoor rating. HDT. Cold impact. Stiffness. | OUT |   |
| AP-110 | ABS, FR | 5VA | 3 | not listed | 80 | 95 | 2400 | D | 0.8211 | 3.8014 | No | 4 | f1 outdoor rating. HDT. Cold impact. Chemicals. | OUT |   |
| AP-118 | ASA, UV | - | - | f1 | 88 | 70 | 2200 | D | 0.7383 | 3.5158 | Yes | 4 | 5VA rating. HDT. Cold impact. Chemicals. | OUT |   |
| AP-131 | PVC, rigid, UV | 5VA | 2.5 | f1 | 69 | 85 | 2500 | B | 0.9384 | 2.8963 | No | 2 | HDT. Cold impact. | OUT |   |
| AP-205 | PC, UV, med flow | - | - | f1 | 129 | 170 | 2350 | D | 0.828 | 4.6731 | Yes | 3 | 5VA rating. Cold impact. Chemicals. | OUT | Penciled on drawing |
| AP-210 | PC, FR, UV | 5VA | 3 | f1 | 127 | 160 | 2400 | D | 0.8349 | 5.117 | Yes | 2 | Cold impact. Chemicals. | OUT |   |
| AP-216 | PC-siloxane copolymer, FR, UV | 5VA | 3 | f1 | 121 | 690 | 2200 | C | 0.8211 | 7.2952 | Yes | 2 | Chemicals. Cost. | OUT | Next best (not a drop-in) |
| AP-305 | PC/ABS, FR | 5VA | 2.5 | not listed | 86 | 330 | 2600 | D | 0.8142 | 4.4516 | Yes | 4 | f1 outdoor rating. HDT. Cold impact. Chemicals. | OUT |   |
| AP-312 | PC/ASA, FR, UV | 5VB | 2.5 | f1 | 97 | 110 | 2500 | C | 0.828 | 5.1112 | Yes | 3 | 5VA rating. Cold impact. Chemicals. | OUT |   |
| AP-320 | PC/PBT, impact mod., FR, UV | 5VA | 2.5 | f1 | 98 | 560 | 2150 | B | 0.897 | 6.1897 | Yes | 0 | none | MEETS ALL | PICK |
| AP-402 | Acetal copolymer | - | - | not listed | 101 | 55 | 2600 | A | 0.9729 | 4.1396 | Yes | 3 | 5VA rating. f1 outdoor rating. Cold impact. | OUT |   |
| AP-408 | PA6, unfilled, impact mod. | - | - | not listed | 55 | 220 | 1700 | A | 0.7452 | 3.7458 | Yes | 5 | 5VA rating. f1 outdoor rating. HDT. Cold impact. Stiffness. | OUT |   |
| AP-415 | PA66, 30% glass, FR | 5VA | 3 | not listed | 240 | 65 | 9000 | A | 0.966 | 7.0918 | Yes | 3 | f1 outdoor rating. Cold impact. Cost. | OUT |   |
| AP-422 | PBT, 30% glass, FR | 5VA | 2 | not listed | 205 | 60 | 9500 | A | 1.1247 | 7.1411 | No | 4 | f1 outdoor rating. Cold impact. Weight. Cost. | OUT |   |
| AP-425 | PBT, 30% glass, FR, high CTI | 5VA | 2.5 | not listed | 203 | 55 | 9800 | A | 1.0764 | 8.3769 | Yes | 4 | f1 outdoor rating. Cold impact. Weight. Cost. | OUT |   |
| AP-425H | PBT, 30% glass, FR, high CTI, hydrolysis-stabilized | 5VA | 2.5 | not listed | 203 | 55 | 9800 | A | 1.0764 | 8.9701 | Yes | 4 | f1 outdoor rating. Cold impact. Weight. Cost. | OUT |   |
| AP-433 | PC, 20% glass, FR | 5VA | 3 | f2 | 142 | 80 | 5600 | D | 0.9315 | 6.4278 | Yes | 3 | f1 outdoor rating. Cold impact. Chemicals. | OUT |   |
| AP-510 | PPS, 40% glass | 5VA | 3 | not listed | 265 | 80 | 14000 | A | 1.1454 | 13.8379 | Yes | 4 | f1 outdoor rating. Cold impact. Weight. Cost. | OUT |   |
| AP-522 | PPA, 33% glass, FR | - | - | not listed | 275 | 70 | 11500 | A | 1.0695 | 15.5146 | Yes | 5 | 5VA rating. f1 outdoor rating. Cold impact. Weight. Cost. | OUT |   |
| AP-530 | PEI, unfilled | 5VA | 2 | f2 | 200 | 45 | 3300 | C | 0.8763 | 19.1839 | Yes | 4 | f1 outdoor rating. Cold impact. Chemicals. Cost. | OUT |   |
| AP-702 | TPE, 65 Shore A, UV | - | - | f1 | n/a | n/a | n/a | B | 0.759 | 4.5681 | Yes | 4 | 5VA rating. HDT. Cold impact. Stiffness. | OUT |   |
| Red cell = misses that limit. Green row = pick. Blue row = next best. Preference column is a preference in the plan, so it is not counted as a miss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RoHS and REACH: the source lists do not say. A supplier declaration is needed for any candidate before release. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Carrier**

| Contact carrier, RD1-102: all resins against section 4.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weight = sp. gr. x 62 cm³. Cost = weight x list price (black is standard, no color adder). AP-425H = AP-425 + \$0.25/lb. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | Description | UL 94 rating | at mm | RTI elec, °C | RTI strength, °C | HDT, °C | CTI, V | Moisture growth, % | Tensile, MPa | Resin cost, black, \$ | Weight, kg (no limit) | Resort preference: no Br or Cl flame retardant | Limits missed | Misses on | Verdict |
| Limit |   |   | V-0 at ≤ 1.5 | ≥ 120 | ≥ 120 | ≥ 150 | ≥ 400 | ≤ 0.20 | ≥ 90 | ≤ 1.00 | info | preference |   |   |   |
| AP-104 | PP copolymer, UV | HB | 1.5 | 65 | 65 | 54 | 600 | 0.01 | 26 | 0.1329 | 0.0558 | Yes | 5 | V-0 rating. RTI electrical. RTI strength. HDT. Tensile. | OUT |
| AP-110 | ABS, FR | V-0 | 1.5 | 60 | 60 | 80 | 600 | 0.15 | 42 | 0.3123 | 0.0738 | No | 4 | RTI electrical. RTI strength. HDT. Tensile. | OUT |
| AP-118 | ASA, UV | HB | 1.5 | 50 | 50 | 88 | 600 | 0.15 | 44 | 0.2896 | 0.0663 | Yes | 5 | V-0 rating. RTI electrical. RTI strength. HDT. Tensile. | OUT |
| AP-131 | PVC, rigid, UV | V-0 | 1.5 | 50 | 50 | 69 | 600 | 0.03 | 45 | 0.2268 | 0.0843 | No | 4 | RTI electrical. RTI strength. HDT. Tensile. | OUT |
| AP-205 | PC, UV, med flow | V-2 | 1.5 | 80 | 80 | 129 | 250 | 0.07 | 62 | 0.3904 | 0.0744 | Yes | 6 | V-0 rating. RTI electrical. RTI strength. HDT. Tracking (CTI). Tensile. | OUT |
| AP-210 | PC, FR, UV | V-0 | 1.5 | 130 | 125 | 127 | 225 | 0.07 | 63 | 0.43 | 0.075 | Yes | 3 | HDT. Tracking (CTI). Tensile. | OUT |
| AP-216 | PC-siloxane copolymer, FR, UV | V-0 | 1.5 | 130 | 130 | 121 | 225 | 0.07 | 58 | 0.6262 | 0.0738 | Yes | 3 | HDT. Tracking (CTI). Tensile. | OUT |
| AP-305 | PC/ABS, FR | V-0 | 1.5 | 90 | 90 | 86 | 350 | 0.1 | 58 | 0.371 | 0.0732 | Yes | 5 | RTI electrical. RTI strength. HDT. Tracking (CTI). Tensile. | OUT |
| AP-312 | PC/ASA, FR, UV | V-0 | 1.5 | 90 | 90 | 97 | 250 | 0.1 | 57 | 0.4297 | 0.0744 | Yes | 5 | RTI electrical. RTI strength. HDT. Tracking (CTI). Tensile. | OUT |
| AP-320 | PC/PBT, impact mod., FR, UV | V-0 | 1.5 | 120 | 120 | 98 | 250 | 0.06 | 52 | 0.5242 | 0.0806 | Yes | 3 | HDT. Tracking (CTI). Tensile. | OUT |
| AP-402 | Acetal copolymer | HB | 1.5 | 105 | 95 | 101 | 600 | 0.22 | 61 | 0.3373 | 0.0874 | Yes | 6 | V-0 rating. RTI electrical. RTI strength. HDT. Moisture growth. Tensile. | OUT |
| AP-408 | PA6, unfilled, impact mod. | HB | 1.5 | 105 | 85 | 55 | 600 | 1.6 | 48 | 0.31 | 0.067 | Yes | 6 | V-0 rating. RTI electrical. RTI strength. HDT. Moisture growth. Tensile. | OUT |
| AP-415 | PA66, 30% glass, FR | V-0 | 0.8 | 130 | 125 | 240 | 600 | 0.45 | 150 | 0.6028 | 0.0868 | Yes | 1 | Moisture growth. | OUT |
| AP-422 | PBT, 30% glass, FR | V-0 | 0.8 | 140 | 140 | 205 | 225 | 0.05 | 125 | 0.6016 | 0.1011 | No | 1 | Tracking (CTI). | OUT |
| AP-425 | PBT, 30% glass, FR, high CTI | V-0 | 0.8 | 130 | 130 | 203 | 600 | 0.05 | 112 | 0.7143 | 0.0967 | Yes | 0 | none | MEETS ALL |
| AP-425H | PBT, 30% glass, FR, high CTI, hydrolysis-stabilized | V-0 | 0.8 | 130 | 130 | 203 | 600 | 0.05 | 112 | 0.7676 | 0.0967 | Yes | 0 | none | MEETS ALL |
| AP-433 | PC, 20% glass, FR | V-0 | 1.5 | 130 | 130 | 142 | 175 | 0.04 | 95 | 0.5444 | 0.0837 | Yes | 2 | HDT. Tracking (CTI). | OUT |
| AP-510 | PPS, 40% glass | V-0 | 0.8 | 220 | 200 | 265 | 125 | 0.02 | 180 | 1.2026 | 0.1029 | Yes | 2 | Tracking (CTI). Cost. | OUT |
| AP-522 | PPA, 33% glass, FR | V-0 | 0.8 | 140 | 140 | 275 | 600 | 0.15 | 160 | 1.3559 | 0.0961 | Yes | 1 | Cost. | OUT |
| AP-530 | PEI, unfilled | V-0 | 0.8 | 170 | 170 | 200 | 150 | 0.1 | 105 | 1.6925 | 0.0787 | Yes | 2 | Tracking (CTI). Cost. | OUT |
| AP-702 | TPE, 65 Shore A, UV | HB | 1.5 | 50 | 50 | n/a | 600 | 0.05 | 7 | 0.3834 | 0.0682 | Yes | 5 | V-0 rating. RTI electrical. RTI strength. HDT. Tensile. | OUT |
| Red cell = misses that limit. Green row = pick. Blue row = next best. Preference column is a preference in the plan, so it is not counted as a miss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RoHS and REACH: the source lists do not say. A supplier declaration is needed for any candidate before release. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AP-415 strengths are dry-as-molded on the list. They drop once nylon takes up water. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Finger**

| Contact finger, RD1-103: all strip against section 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked on the Rev B geometry: 0.80 x 12.0 mm, 30.0 mm free length, 1.60 mm deflection, 50 A over 45 mm. Two fingers per dock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | Description | Peak bending stress, MPa | Share of min. yield | Contact force, new, N | Contact force after 1,000 h at 105 °C, N | Bulk heating at 50 A, W | Fatigue factor (see note) | Tightest good-way bend, mm inside | Strip cost per finger, \$ | Gross strip weight, kg | Resort preference: no beryllium | Limits missed | Misses on | Verdict | Where it landed |
| Limit |   |   | ≤ 60% |   | ≥ 9.0 | ≤ 0.55 | ≥ 1.0 clears 10⁸ cycles | ≤ 2.0 | ≤ 0.35 |   | preference |   |   |   |   |
| C11000 H04 | ETP copper, hard | 250.05 | 0.9067 | 10.6688 | 6.1879 | 0.202 | 0.5505 | 0.8 | 0.1185 | 0.0071 | Yes | 2 | Spring stress. Contact force. | OUT |   |
| C19400 H04 | Copper-iron (2.4Fe) | 257.404 | 0.7044 | 10.9826 | 9.1155 | 0.3367 | 0.8333 | 0.8 | 0.1286 | 0.0071 | Yes | 1 | Spring stress. | OUT |   |
| C26000 H04 | Cartridge brass, hard | 235.341 | 0.5418 | 10.0412 | 7.2297 | 0.7216 | 0.9496 | 0.8 | 0.091 | 0.0068 | Yes | 2 | Contact force. Heating. | OUT |   |
| C51000 H08 | Phosphor bronze 5% Sn, spring | 235.341 | 0.3879 | 10.0412 | 8.6354 | 1.347 | 1.3695 | 2 | 0.1612 | 0.007 | Yes | 2 | Contact force. Heating. | OUT |   |
| C70250 TM02 | Cu-Ni-Si, mill hardened | 279.467 | 0.4769 | 11.9239 | 11.3277 | 0.5051 | 1.125 | 1.6 | 0.1833 | 0.007 | Yes | 0 | none | MEETS ALL | PICK |
| C70250 TM03 | Cu-Ni-Si, mill hardened | 279.467 | 0.4267 | 11.9239 | 11.2085 | 0.5773 | 1.1676 | 2 | 0.1863 | 0.007 | Yes | 1 | Heating. | OUT |   |
| C17410 HT | Beryllium copper, high cond. | 294.176 | 0.4267 | 12.5515 | 11.6729 | 0.449 | 1.375 | 0.8 | 0.4158 | 0.007 | No | 1 | Cost. | OUT | Next best |
| C17200 TM04 (HM) | Beryllium copper, high strength | 279.467 | 0.3685 | 11.9239 | 11.447 | 1.1885 | 1.5806 | 1.6 | 0.4474 | 0.0065 | No | 2 | Heating. Cost. | OUT | Penciled on drawing |
| S30100 Full hard | 301 stainless | 411.847 | 0.4267 | 17.5721 | 17.3964 | 10.1021 | 1.8699 | 2.4 | 0.0637 | 0.0063 | Yes | 2 | Heating. Bend radius. | OUT |   |
| Red cell = misses that limit. Green row = pick. Blue row = next best. Preference column is a preference in the plan, so it is not counted as a miss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RoHS and REACH: the source lists do not say. A supplier declaration is needed for any candidate before release. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stress = 3·E·t·δ / 2L².  Force = E·w·t³·δ / 4L³.  Heating = I²·ρ·length / (w·t), at minimum conductivity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fatigue: stress swings from zero to peak, Goodman line against the quoted 10⁸-cycle reversed strength. The need is 110,000 cycles, so 1.0 or better is comfortably safe. Below 1.0 (amber) means not shown here, not failed; all three also miss a hard limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C11000 sits above 75% of yield, outside the range the relaxation figure is good for, so its real end-of-life force is lower than shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Post**

| Post tube, RD1-104: all tube against section 4.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 x 2 in outside, 3 in side fore-aft, 620 mm long. 2,700 N at 500 mm above the base plate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | Description | Wall, in | Moment of inertia, in⁴ | Bending stress at base, MPa | Safety factor, base-metal yield | Safety factor, as-welded yield | Deflection at load point, mm | Corrosion, 10 years, wet base (my judgment) | Weight, kg | Cost, \$ (with galvanizing on A500) | Limits missed | Misses on | Verdict | Where it landed |
| Limit |   | ≤ 0.25 |   |   | info only | ≥ 2.0 | ≤ 4.0 | no rust staining | ≤ 3.0 | ≤ 25.00 |   |   |   |   |
| 6061-T6 x 0.125 | ASTM B221 | 0.125 | 1.4671 | 84.2282 | 2.865 | 1.2279 | 2.672 | Meets (coated) | 1.2917 | 11.2894 | 1 | Strength at weld. | OUT | Penciled on drawing |
| 6061-T6 x 0.188 | ASTM B221 | 0.188 | 2.0549 | 60.1358 | 4.0129 | 1.7198 | 1.9077 | Meets (coated) | 1.8822 | 16.3747 | 1 | Strength at weld. | OUT |   |
| 6061-T6 x 0.250 | ASTM B221 | 0.25 | 2.5469 | 48.5195 | 4.9736 | 2.1315 | 1.5392 | Meets (coated) | 2.4451 | 21.1549 | 0 | none | MEETS ALL | PICK |
| 6063-T52 x 0.125 | ASTM B221 | 0.125 | 1.4671 | 84.2282 | 1.3097 | 0.6549 | 2.672 | Meets (coated) | 1.2917 | 9.5604 | 1 | Strength at weld. | OUT |   |
| 6063-T52 x 0.188 | ASTM B221 | 0.188 | 2.0549 | 60.1358 | 1.8345 | 0.9172 | 1.9077 | Meets (coated) | 1.8822 | 13.9337 | 1 | Strength at weld. | OUT |   |
| 6063-T52 x 0.250 | ASTM B221 | 0.25 | 2.5469 | 48.5195 | 2.2736 | 1.1368 | 1.5392 | Meets (coated) | 2.4451 | 18.1037 | 1 | Strength at weld. | OUT |   |
| A500 Gr B x 0.120 | Black tube, galvanized after fab | 0.12 | 1.4164 | 87.2448 | 3.6353 | 3.6353 | 0.9544 | Misses | 3.46 | 13.3743 | 2 | Corrosion. Weight. | OUT |   |
| A500 Gr B x 0.188 | Black tube, galvanized after fab | 0.188 | 2.0549 | 60.1358 | 5.274 | 5.274 | 0.6578 | Misses | 5.1577 | 19.6557 | 2 | Corrosion. Weight. | OUT |   |
| 304/304L x 0.083 | ASTM A554, mill finish | 0.083 | 1.0213 | 120.996 | 1.7095 | 1.7095 | 1.3708 | At risk by salt air | 2.5373 | 22.1719 | 1 | Strength at weld. | OUT |   |
| 304/304L x 0.120 | ASTM A554, mill finish | 0.12 | 1.4164 | 87.2448 | 2.3708 | 2.3708 | 0.9885 | At risk by salt air | 3.5246 | 28.6811 | 2 | Weight. Cost. | OUT | Next best |
| 316/316L x 0.083 | ASTM A554, mill finish | 0.083 | 1.0213 | 120.996 | 1.7095 | 1.7095 | 1.3708 | Meets | 2.565 | 31.7323 | 2 | Strength at weld. Cost. | OUT |   |
| 316/316L x 0.120 | ASTM A554, mill finish | 0.12 | 1.4164 | 87.2448 | 2.3708 | 2.3708 | 0.9885 | Meets | 3.5615 | 42.208 | 2 | Weight. Cost. | OUT |   |
| Red cell = misses that limit. Green row = pick. Blue row = next best. Preference column is a preference in the plan, so it is not counted as a miss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RoHS and REACH: the source lists do not say. A supplier declaration is needed for any candidate before release. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stress = F·a·c / I.  Deflection = F·a³ / 3EI, tube only. Square corners assumed; steel and stainless tube has rounded corners, so true safety factors there are about 3 to 5% lower. No verdict changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weight uses the quoted lb/ft. A500 weight is black; zinc adds a little more. Galvanized A500 misses corrosion on your RD-0 beach history. 304 is flagged, not counted as a miss. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Extra checks**

| Extra checks |   |   |   |
|---|---|---|---|
| Things the plan did not ask for that bear on the picks. Blue = my inputs, not from your files unless the source column says so. |   |   |   |
| 1. Base weld, post to base plate (6061-T6, 1/4 wall) |   |   |   |
| Base moment | 11948.5 | lb·in | 2,700 N x 500 mm |
| Weld line section modulus | 9 | in² | Weld treated as a 3 x 2 in line: bd + d²/3 |
| Force per inch of weld, worst face | 1327.61 | lb/in | Bending only. Direct shear adds under 1% |
| Fillet leg as drawn | 0.1875 | in | RD1-104 note 3 |
| Throat stress as drawn | 10.0136 | ksi |   |
| ER5356 fillet shear strength, ultimate | 17 | ksi | Standard Aluminum Design Manual value. Not in your files, so Aaron should confirm against his edition |
| ER4043 fillet shear strength, ultimate | 11.5 | ksi | Same |
| Factor to weld breaking, ER5356, 3/16 fillet | 1.6977 |   | On breaking, not yield. Usual aluminum design practice is 1.95 or better on welds |
| Factor to weld breaking, ER4043, 3/16 fillet | 1.1484 |   | Do not let the shop default to 4043 |
| Fillet leg proposed | 0.25 | in | Same joint, same fixture |
| Factor to weld breaking, ER5356, 1/4 fillet | 2.2636 |   | Extra strength of crosswise-loaded fillets is ignored in all three, so they lean low |
| 2. Base plate, RD1-105, 3/8 in 6061 (rough hand check) |   |   |   |
| Anchor hole to plate edge | 0.75 | in | Scaled off RD1-104. Not dimensioned |
| Pull on the two tension-side anchors, total | 1648.07 | lb | Plate pivots on its far edge. Real lever arm is shorter, so real pull is higher |
| Bending arm, anchor to weld toe | 1.5625 | in |   |
| Plate thickness | 0.375 | in | BOM item 5 |
| Plate bending stress at weld toe | 18.3119 | ksi | Full 6 in width assumed to share the load, which is generous |
| Safety factor on 15 ksi as-welded yield | 0.8191 |   | Below 1: the plate would yield next to the weld |
| Thickness for a factor of 2.0 | 0.586 | in | Next stock size up is 5/8 in |
| Plate weight at 3/8 in | 0.7961 | kg | 0.0975 lb/in³. Anchor holes ignored |
| Plate weight at 5/8 in | 1.3268 | kg |   |
| 3. Post tube margin |   |   |   |
| Wall at which the safety factor falls to 2.0 | 0.229 | in | Solved by trial. Next row shows the factor it gives |
| Safety factor at that wall | 1.9997 |   |   |
| 4. Contact finger, C70250 TM02 |   |   |   |
| End-of-life force at nominal thickness | 11.3277 | N |   |
| Force at 0.78 mm strip (low end of tolerance) | 10.4992 | N | Still above 9 N |
| Share of new force it can lose before dropping under 9 N | 0.2452 |   | Quoted loss at 1,000 h and 105 °C is 5% |
| Least deflection that still gives 9 N at end of life, nominal strip | 1.2712 | mm | 1.60 is the maximum on the drawing. Stack-up has to keep it above this |
| Same, at 0.78 mm strip | 1.3715 | mm |   |
| Heating at 0.78 mm strip | 0.5181 | W | Limit 0.55. Silver plating helps slightly and is ignored |
| Share of yield at 0.82 mm strip | 0.4888 |   | Limit 60% |
| 5. Minimum buys against year 1 |   |   |   |
| Cover, AP-320: needed for year 1 | 2373.05 | lb | Same basis as the cost figures. No runners or setup scrap |
| Cover, AP-320: minimum buy | 1000 | lb |   |
| Carrier, AP-425H: needed for year 1 | 255.877 | lb | Same basis as the cost figures. No runners or setup scrap |
| Carrier, AP-425H: minimum buy | 500 | lb |   |
| Carrier: cost of one minimum buy | 1800 | \$ | Resin bought once covers year 1 and about half of year 2 |
| Finger, C70250 TM02: needed for year 1 | 36.9605 | lb | Same basis as the cost figures. No runners or setup scrap |
| Finger, C70250 TM02: minimum buy | 50 | lb |   |
| Finger: cost of one minimum buy | 595 | \$ |   |
| 6. Carrier pitch, 50.00 ±0.10 mm |   |   |   |
| Moisture growth, AP-425H | 0.025 | mm |   |
| Moisture growth, penciled nylon AP-415 | 0.225 | mm | More than double the ±0.10 allowance |
| Thermal expansion, glass-filled PBT along the flow | 28 | 10⁻⁶/°C | Typical handbook figure, not on the resin list. Across the flow it is about 3 times higher |
| Growth from 23 to 105 °C, along the flow | 0.1148 | mm | Any resin on the list would move. Gate so the glass runs along the pitch |
| 7. Molder press fit, cover in AP-320 |   |   |   |
| Shot needed, as polystyrene ounces | 25.5556 | oz | Part only, no runner |
| Share of press 5 shot (62 oz) | 0.4122 |   | Press 4 (28 oz) would be at over 90% |
| Projected area | 128.96 | in² | Plan view 320 x 260 mm |
| Clamp at 3 tons/in² | 386.881 | tons | Press 5 is 500 tons |
| Clamp at 4 tons/in² | 515.841 | tons | Over press 5. Nathan to confirm with a fill study |

**Sheet: Resin data**

| Resin data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from APM\_Resin\_List\_2026-03.xlsx (Nathan Bell, March 2026). Typical values, not spec limits. Gray columns split the rating text so the checks can read it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| APM code | Resin | Sp. gr. | Tensile, MPa | Flex mod., MPa | Izod 23 °C, J/m | Izod −20 °C, J/m | HDT 1.82 MPa, °C | RTI elec, °C | RTI impact, °C | RTI strength, °C | UL 94 @ mm | UL 94 rating | at mm | 5V rating @ mm | 5V rating |
| AP-104 | PP copolymer, UV | 0.9 | 26 | 1200 | 420 | 60 | 54 | 65 | 65 | 65 | HB @ 1.5 | HB | 1.5 | - | - |
| AP-110 | ABS, FR | 1.19 | 42 | 2400 | 210 | 95 | 80 | 60 | 60 | 60 | V-0 @ 1.5 | V-0 | 1.5 | 5VA @ 3.0 | 5VA |
| AP-118 | ASA, UV | 1.07 | 44 | 2200 | 350 | 70 | 88 | 50 | 50 | 50 | HB @ 1.5 | HB | 1.5 | - | - |
| AP-131 | PVC, rigid, UV | 1.36 | 45 | 2500 | 530 | 85 | 69 | 50 | 50 | 50 | V-0 @ 1.5 | V-0 | 1.5 | 5VA @ 2.5 | 5VA |
| AP-205 | PC, UV, med flow | 1.2 | 62 | 2350 | 800 | 170 | 129 | 80 | 80 | 80 | V-2 @ 1.5 | V-2 | 1.5 | - | - |
| AP-210 | PC, FR, UV | 1.21 | 63 | 2400 | 750 | 160 | 127 | 130 | 120 | 125 | V-0 @ 1.5 | V-0 | 1.5 | 5VA @ 3.0 | 5VA |
| AP-216 | PC-siloxane copolymer, FR, UV | 1.19 | 58 | 2200 | 850 | 690 | 121 | 130 | 120 | 130 | V-0 @ 1.5 | V-0 | 1.5 | 5VA @ 3.0 | 5VA |
| AP-305 | PC/ABS, FR | 1.18 | 58 | 2600 | 560 | 330 | 86 | 90 | 80 | 90 | V-0 @ 1.5 | V-0 | 1.5 | 5VA @ 2.5 | 5VA |
| AP-312 | PC/ASA, FR, UV | 1.2 | 57 | 2500 | 420 | 110 | 97 | 90 | 80 | 90 | V-0 @ 1.5 | V-0 | 1.5 | 5VB @ 2.5 | 5VB |
| AP-320 | PC/PBT, impact mod., FR, UV | 1.3 | 52 | 2150 | 700 | 560 | 98 | 120 | 110 | 120 | V-0 @ 1.5 | V-0 | 1.5 | 5VA @ 2.5 | 5VA |
| AP-402 | Acetal copolymer | 1.41 | 61 | 2600 | 70 | 55 | 101 | 105 | 90 | 95 | HB @ 1.5 | HB | 1.5 | - | - |
| AP-408 | PA6, unfilled, impact mod. | 1.08 | 48 | 1700 | 900 | 220 | 55 | 105 | 75 | 85 | HB @ 1.5 | HB | 1.5 | - | - |
| AP-415 | PA66, 30% glass, FR | 1.4 | 150 | 9000 | 85 | 65 | 240 | 130 | 115 | 125 | V-0 @ 0.8 | V-0 | 0.8 | 5VA @ 3.0 | 5VA |
| AP-422 | PBT, 30% glass, FR | 1.63 | 125 | 9500 | 80 | 60 | 205 | 140 | 130 | 140 | V-0 @ 0.8 | V-0 | 0.8 | 5VA @ 2.0 | 5VA |
| AP-425 | PBT, 30% glass, FR, high CTI | 1.56 | 112 | 9800 | 75 | 55 | 203 | 130 | 130 | 130 | V-0 @ 0.8 | V-0 | 0.8 | 5VA @ 2.5 | 5VA |
| AP-425H | PBT, 30% glass, FR, high CTI, hydrolysis-stabilized | 1.56 | 112 | 9800 | 75 | 55 | 203 | 130 | 130 | 130 | V-0 @ 0.8 | V-0 | 0.8 | 5VA @ 2.5 | 5VA |
| AP-433 | PC, 20% glass, FR | 1.35 | 95 | 5600 | 100 | 80 | 142 | 130 | 120 | 130 | V-0 @ 1.5 | V-0 | 1.5 | 5VA @ 3.0 | 5VA |
| AP-510 | PPS, 40% glass | 1.66 | 180 | 14000 | 85 | 80 | 265 | 220 | 200 | 200 | V-0 @ 0.8 | V-0 | 0.8 | 5VA @ 3.0 | 5VA |
| AP-522 | PPA, 33% glass, FR | 1.55 | 160 | 11500 | 80 | 70 | 275 | 140 | 130 | 140 | V-0 @ 0.8 | V-0 | 0.8 | - | - |
| AP-530 | PEI, unfilled | 1.27 | 105 | 3300 | 50 | 45 | 200 | 170 | 170 | 170 | V-0 @ 0.8 | V-0 | 0.8 | 5VA @ 2.0 | 5VA |
| AP-702 | TPE, 65 Shore A, UV | 1.1 | 7 | n/a | n/a | n/a | n/a | 50 | 50 | 50 | HB @ 1.5 | HB | 1.5 | - | - |
| Chem. rating: our own 7-day wipe test on molded bars at 0.5% strain, 40 °C, with SPF 50 sunscreen, 30% DEET and quat cleaner. Worst of the three is what's listed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A = no change   B = dulls or marks, no cracks   C = crazes   D = cracks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Prices are natural or black, good thru 4/30/2026, truckload not required. Custom color match adds \$0.18/lb. Colors are compounded in by the resin supplier. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5VA is the better 5V rating (no burn-through). “-” means no 5V rating at any thickness. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| UL 94 and 5V ratings hold at the listed thickness and up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Strip data**

| Strip data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from RD-1\_Metals\_Quotes.xlsx, Strip sheet. Gulfline Strip &amp; Coil quote 11947, 2026-03-03. 0.80 mm x 16 mm slit. Strength and conductivity are minimums, the rest typical. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alloy (UNS) | Temper | Description | Density, lb/in³ | Modulus, Msi | Min. yield, 0.2%, ksi | Min. tensile, ksi | Min. conductivity, % IACS | Stress remaining, 1,000 h @ 105 °C, % | Fatigue strength, 10⁸ cycles reversed, ksi | Min. bend R/t, good way | Min. bend R/t, bad way | Price, \$/lb | Min. buy, lb | Lead | Notes |
| C11000 | H04 | ETP copper, hard | 0.322 | 17 | 40 | 43 | 100 | 58 | 13 | 1 | 1.5 | 7.6 | 50 | stock |   |
| C19400 | H04 | Copper-iron (2.4Fe) | 0.322 | 17.5 | 53 | 60 | 60 | 83 | 21 | 1 | 1.5 | 8.25 | 50 | stock |   |
| C26000 | H04 | Cartridge brass, hard | 0.308 | 16 | 63 | 71 | 28 | 72 | 21 | 1 | 2 | 6.1 | 50 | stock |   |
| C51000 | H08 | Phosphor bronze 5% Sn, spring | 0.32 | 16 | 88 | 95 | 15 | 86 | 31 | 2.5 | 5 | 10.4 | 50 | stock |   |
| C70250 | TM02 | Cu-Ni-Si, mill hardened | 0.318 | 19 | 85 | 95 | 40 | 95 | 30 | 2 | 2 | 11.9 | 50 | 3 wk |   |
| C70250 | TM03 | Cu-Ni-Si, mill hardened | 0.318 | 19 | 95 | 100 | 35 | 94 | 31 | 2.5 | 3 | 12.1 | 50 | 5 wk |   |
| C17410 | HT | Beryllium copper, high cond. | 0.318 | 20 | 100 | 110 | 45 | 93 | 40 | 1 | 1.5 | 27 | 25 | 4 wk | contains Be, SDS on request |
| C17200 | TM04 (HM) | Beryllium copper, high strength | 0.298 | 19 | 110 | 135 | 17 | 96 | 42 | 2 | 2.5 | 31 | 25 | stock | contains Be, SDS on request |
| S30100 | Full hard | 301 stainless | 0.286 | 28 | 140 | 185 | 2 | 99 | 80 | 3 | 6 | 4.6 | 50 | stock | quoted by mistake, left it in - YE |
| Stress relaxation is from an initial stress of 75% of yield or less. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All of it solders and plates with normal prep. Stainless needs a Wood's nickel strike. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tube data**

| Tube data |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied from RD-1\_Metals\_Quotes.xlsx, Tube sheet. Taft Metals Supply quote TQ-26-0388, 2026-03-03, good 30 days. |   |   |   |   |   |   |   |   |
| Size, in | Alloy / grade | Wall, in | Weight, lb/ft | Modulus, Msi | Min. yield, base metal, ksi | Min. yield, as welded, ksi (note 1) | Price, \$/ft | Spec / notes |
| 3 x 2 | 6061-T6 | 0.125 | 1.4 | 10 | 35 | 15 | 5.55 | ASTM B221 |
| 3 x 2 | 6061-T6 | 0.188 | 2.04 | 10 | 35 | 15 | 8.05 | ASTM B221 |
| 3 x 2 | 6061-T6 | 0.25 | 2.65 | 10 | 35 | 15 | 10.4 | ASTM B221 |
| 3 x 2 | 6063-T52 | 0.125 | 1.4 | 10 | 16 | 8 | 4.7 | ASTM B221 |
| 3 x 2 | 6063-T52 | 0.188 | 2.04 | 10 | 16 | 8 | 6.85 | ASTM B221 |
| 3 x 2 | 6063-T52 | 0.25 | 2.65 | 10 | 16 | 8 | 8.9 | ASTM B221 |
| 3 x 2 | A500 Gr B | 0.12 | 3.75 | 29 | 46 | 46 | 3.95 | black; galvanize after fab +\$0.70/lb, 10-day turn |
| 3 x 2 | A500 Gr B | 0.188 | 5.59 | 29 | 46 | 46 | 5.75 | black; galvanize after fab +\$0.70/lb, 10-day turn |
| 3 x 2 | 304/304L | 0.083 | 2.75 | 28 | 30 | 30 | 10.9 | ASTM A554, mill finish |
| 3 x 2 | 304/304L | 0.12 | 3.82 | 28 | 30 | 30 | 14.1 | ASTM A554, mill finish |
| 3 x 2 | 316/316L | 0.083 | 2.78 | 28 | 30 | 30 | 15.6 | ASTM A554, mill finish |
| 3 x 2 | 316/316L | 0.12 | 3.86 | 28 | 30 | 30 | 20.75 | ASTM A554, mill finish |
| 1. Aluminum: Aluminum Design Manual values for metal within 1 in of a weld. Stainless and A500: same as base metal minimum. |   |   |   |   |   |   |   |   |
| 2. Nothing thinner than 0.120 in A500 in this size. No 1/4 wall stainless in this size without a mill run. |   |   |   |   |   |   |   |   |
| 3. Price per foot applies to finished cut length, no charge for drops. |   |   |   |   |   |   |   |   |
| 4. Galvanizing is priced on black weight, no minimum at 100+ pieces. |   |   |   |   |   |   |   |   |

**Sheet: Notes**

- Notes
- Where the numbers come from and what I assumed.
- Limits are from RD-1\_Product\_Plan\_RevB section 4, geometry from RD-1\_Drawings\_RevB, candidates from Apopka and the two metals quotes. Nothing outside those lists was considered.
- Resin values are typical, not guaranteed. A pass here means the typical value clears the limit.
- AP-425H is one line in a note on the resin list. I treated it as AP-425 with the same values at \$0.25/lb more. The list says it shares the UL card. Nathan needs to confirm strength.
- Apopka lists 20 resins. With AP-425H broken out there are 21 rows. All 21 are checked for both molded parts, including ones nobody would use, because you asked for every candidate.
- Cover cost includes the \$0.18/lb color match for RAL 6005. Without it AP-216 would look like it meets the \$7.00 target.
- Powder coat, conversion coat, plating, stamping, molding and welding are not in the material costs, matching how section 6 sets the targets.
- Corrosion on the Post sheet is judgment, not calculation. Aluminum does not rust but can pit, so it depends on the coating and on isolating the base.
- RoHS and REACH status is not on any of the source lists. Declarations have to come from the suppliers.
- On Extra checks: weld filler strengths and PBT expansion are standard reference figures that are not in your files. The weld and base plate checks are hand calculations.
- Price validity: Taft tube quote is good 30 days from March 3 (April 2). Apopka resin prices are good through April 30. Gulfline gives no expiry.
