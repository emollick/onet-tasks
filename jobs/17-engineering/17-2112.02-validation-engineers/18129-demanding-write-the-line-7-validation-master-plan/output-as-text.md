# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Line7\_Process\_Flow\_Diagram\_11x17.pdf

[Open the file](output/Line7_Process_Flow_Diagram_11x17.pdf) · PDF, 66 KB

```
Raw chile and pecans by forklift
from Building 2, totes and bulk bags
DS-701
Dump station, hood
IN
MG-701
Drawer magnet
DV-701
Diverter valve
DN-701
Destoner, pecans only
SF-701
Raw sifter
VC-701
Vacuum conveyor
chile
pecans
W
Sifter overs to waste tote
W
Stones, shell
dust
DC-701
Raw dust collector
Vent to outdoors
RV-701
Rotary valve
RV-703 / BW-703
Fines airlock, blower
SH-701
Raw surge hopper, 4,500 lb
FL-704
MERV 8
WH-701
Weigh hopper, load cells
WT-701, TT-704
CV-701
Charge valve, ZS-701
FL-701
Steam filter 5 µm
VSP-701  Vacuum steam pasteurizer
Batch, paddle agitated, through-wall mount, max 1,500 lb
Pre-vacuum > steam hold > vacuum cool > vacuum break
PT-701A/B  TT-701A/B  TT-702  TT-703
KC-701 hold timer   ST-701 agitator speed
Recipes R-01 ground, R-02 crushed, R-03 pecan
DV-702
Discharge valve, ZS-702
FB-702
Fluid bed cooler / dryer, 3 zone
TT-710, MT-702, TT-711 (<90 F)
Dries to spec water activity
FL-702
HEPA H13, DPI-702
EF-702
Exhaust fan, cyclone
W
Cyclone fines
VC-702
Vacuum conveyor, RTE
DS-702
Rework dump station
SH-702
Surge hopper, 6,000 lb
Nozzles N1 to N5
N1
N2
N4
SG-722
bypass gate
straight
seasonings
BL-702
Ribbon blender, 120 cu ft
MA-702
Minor add, WT-702
Salt, sugar, dry seasonings in cases from
Building 1 seasoning store
SF-702
Safety sifter, inline
MD-702
Metal detector, gravity
fall, 8 in aperture
RJ-702
Reject, lock
FP-702
Bagger, 1 to 25 lb
BF-702
Bulk filler, WT-703
CW-702
Checkweigher
LB-702 / VS-702
Labeler, code reader
PZ-702
Robot palletizer
Finished goods
Short-weight and torn bags, same lot only
Failed batch, after
one repeat cycle:
out as raw
SG-701
Clean steam gen.
900 lb/h, CT-701
SP-701
Separator and trap
AC-701
Oil-free compressor
DR-701
Desiccant dryer
to FL-705
VP-701
Liquid ring vac. pump
CN-701
Condenser
to drain
Boiler steam 110 psig, softened city water in
AH-702
FB-702 air, 6,000 CFM
CH-701
Glycol chiller
EF-702 exhaust to roof
HV-402
RTE rooms, HEPA
DC-702
RTE dust
collector
W
Fines to drum
HV-401
Raw rooms 411 to 413
ventilation only, no heat
Supply to 421 to 424, >= +0.02 inWC
DPT-421, DPT-422, RHT-421
PLC-701
Line controller
MCC-4
HM-701
Panels
413, 421, 423
RM-701
Recipe manager
server room
HS-701
Historian
server room
CP-702
Parts washer and drying cabinet
Parts return dry
VU-702
Central vacuum, RTE rooms
421 to 424 only
FL-705 (9 ea)
Point-of-use air, 0.01 µm
Rooms 421 to 423
People enter by boot change
and hand wash room
421 positive to 413 (DPT-421)
L-7031, 3 in raw fines return: REMOVE
1
1
W
NEW: fines to waste drum
2
HEPA
H13
3
4
4
5
6
PC-1
PC-2
PC-4
PC-6
PC-5
PC-5
PC-5
PC-3
Pecan to chile changeover clean:
all product contact surfaces,
DS-701 to BF-702
ROOM 411  Raw dump and sift
RAW. Ventilated, not heated
ROOM 412  Raw mezzanine
RAW. Ventilated, not heated
ROOM 413  Pasteurizer charge side
RAW. Ventilated, not heated
ROOM 421  Pasteurizer discharge and cooling
READY TO EAT. HEPA air, positive to 413
ROOM 422  Blending
READY TO EAT
ROOM 423  Packing
READY TO EAT
ROOM 424  Case pack, palletize
READY TO EAT
ROOF  Raw side air
ROOM U4  Utility room
ROOF AND YARD
CONTROLS
ROOM 425 (wet), CENTRAL VAC
LEGEND
Product (arrow = direction)
Rework and failed batch
Waste  (W = waste tote or drum)
Dust and recovered fines
Clean steam
Vacuum and vapor
Filtered, process and room air
Raw / ready-to-eat wall
PC-1
Preventive control (table)
1
Change made by the plan (red)
CHANGES THE VALIDATION MASTER PLAN MAKES TO THE DESIGN (drawn in red)
1
Disconnect L-7031, RV-703 and BW-703. Cap nozzle N4 on SH-702. Raw fines from RV-701 go to a waste
drum. As designed, raw dust enters ready-to-eat product after the kill step.
2
Replace FL-704 (MERV 8, raw mezzanine air) with a stainless HEPA H13 vent housing on the 4 in line to
nozzle N7. This air enters the vessel after the kill step.
3
Replace PT-701A/B (gauge) with absolute transmitters, and enter recipe set points in psia.
Sea-level gauge set points run the vessel about 12 F cold at 3,902 ft.
4
Raise the 160 F vapor low alarm to a limit for each recipe. Start KC-701 only when pressure and both
vapor temperatures are in range. Add a product temperature permissive (TT-704) to CV-701.
5
No ingredient is added at MA-702 until its supplier kill step evidence is approved.
Seasonings join after the kill step.
6
Requalify MD-702 and RJ-702 here for ground chile, crushed chile and pecans. No change to the hardware.
PREVENTIVE CONTROLS (proposed for the food safety plan)
PC-1
Process: vacuum steam kill step
VSP-701, CV-701, DV-702
PC-2
Process: foreign material
MD-702, RJ-702
PC-3
Allergen: pecan to chile changeover clean
All product contact, DS-701 to BF-702
PC-4
Allergen: label check
LB-702, VS-702
PC-5
Sanitation: clean air after the kill step
FL-704 replacement, FL-702, FL-705
PC-6
Supply chain: ingredients added at MA-702
Supplier kill step evidence
KILL STEP SET POINTS
Recipe
As designed
psig
Plan
psia
Vapor
F
R-01
-6.3
8.4
185
R-02
-5.6
9.1
189
R-03
-3.7
11.0*
198*
Pre-vacuum
-13.5
1.2
Band on steam set point: plus or minus 0.2 psi.
Design hold: R-01 and R-02 4.0 min, R-03 1.2 min.
Plan hold: R-01 4.5 min if color is acceptable.
*R-03 is not released for use on this line.
The pecan recipe is reset after the January
2027 laboratory results.
Discharge stays shut on any failed limit.
PICACHO VALLEY FOODS CO.
LINE 7 PROCESS FLOW DIAGRAM
Building 4. Low-moisture ready-to-eat chile and pecans
Attachment
A to the Line 7 validation master plan
Basis
L7-ME-001 Rev C, L7-PD-001 Rev B
Status
Rev 0, for steering approval
Date
November 19, 2026
Drawing no.
To be assigned
Prepared by
Verified on site by
Scale
None. Schematic only
Shows the line as designed, with plan changes marked.
```

## Line7\_Validation\_Master\_Plan.docx

[Open the file](output/Line7_Validation_Master_Plan.docx) · Word document, 961 KB

**Steering summary.** For approval Monday, November 23, 2026, 9:00

**Recommendation:** start Line 7 on chile only, and keep Two Mesas' pecans at Franklin Mountain through April. Both customers can then ship on March 1. Pecans move to Line 7 once their kill step is proven. The target for that is April 28.

| **Customer** | **Dates we stand behind**                                               | **Made at**       | **Working days in hand**                                  |
|--------------|-------------------------------------------------------------------------|-------------------|-----------------------------------------------------------|
| Cumbre       | **March 1**, 60,000 lb chile. Then March 15, March 29 and April 12      | Line 7            | 3 to March 1, if everything below is approved November 23 |
| Two Mesas    | **March 1**, 45,000 lb pecan pieces. Then April 1 and May 3             | Franklin Mountain | 7 to March 1, if the extension is signed                  |
| Two Mesas    | June 1 is a **target** for the first order from Line 7                  | Line 7            | 13\. A fourth toll load can cover this order              |
| Both         | April 29 is a **target** for routine switching between pecans and chile | Line 7            | 13                                                        |

**Why we can't start both on Line 7 on March 1**

- **The pasteurizer ran about 12 F cold in the November site test.** The recipes are gauge pressures set in New Jersey at sea level, and Las Cruces is at 3,902 ft. The temperature sensors and the pump are fine. At those settings, product gets an estimated 2.4 to 2.8 log kill, not 5. The fix is quick and cheap but must be in before calibration on December 15.

- **There is no valid proof yet that the pecan recipe works.** At pecan temperatures the test organism dies faster than *Salmonella*, so the factory's good result doesn't count. Our estimate is 5.0 to 5.3 log even at the right temperature, which leaves no margin.

- **Two design faults put raw dust or raw-room air into product after the kill step.** Both are fixed in December.

**What we need you to decide**

|     | **Decision**                                                                                                                                                                                             | **Cost**                           | **By**                                             |
|-----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|----------------------------------------------------|
| 1   | Approve this plan, with chile first and no pecans on Line 7 before March 2                                                                                                                               |                                    | Nov 23                                             |
| 2   | Sign the Franklin Mountain extension for February to April. Chile has no such backup                                                                                                                     | \$19,575 for three 45,000 lb loads | Nov 23. Offer ends Dec 18                          |
| 3   | Approve the design changes in section 5. Order transmitters and air filter housing that day, because they arrive December 11 and must be fitted December 14, before the only calibration visit this year | \$5,610                            | Nov 23                                             |
| 4   | Release the extra laboratory work on pecans and extra-dry chile. Hold money for a pecan *Salmonella* challenge, which we expect to need                                                                  | \$28,500 now. \$41,000 held        | Nov 23 for a Nov 30 order. Jan 22 for the \$41,000 |
| 5   | Agree that the corporate IT Part 11 package is not a condition of release. FDA exempts these records. Waiting for it moves Cumbre to March 12                                                            | None                               | Nov 23                                             |

**What could still move March 1.** A missed December calibration visit moves Cumbre to March 8. A chile product that fails its test runs moves to March 24. Total to approve now is \$61,905, including rented temperature loggers and metal detector test pieces.

**Not covered yet:** extra-dry chile, pequin, pecan meal and the three seasonings. None has an opening order on Line 7. Section 6 says what each one needs.

#### 1. Purpose, scope and exclusions

This plan sets what will be validated on Line 7, to what level, in what order and against what evidence. It follows QP-014 Rev 6. Protocols take their scope and limits from it. It covers project CP-26-031: all 51 tagged systems on L7-ME-001 Rev C, and all 22 SKUs on the sales matrix of November 10, 2026.

**Outside this plan:** laboratory methods (LP-201), shelf life (RD-030), the toll processor's own validation, Buildings 1 and 2, and Line 3 after it gives up MD-702 and PZ-702.

#### 2. Roles and approvals

| **Role**            | **Who**                | **Does**                                                                             |
|---------------------|------------------------|--------------------------------------------------------------------------------------|
| Approve the plan    | Steering committee     | Before the first IQ protocol is executed on December 7                               |
| Sponsor             | Kelly Reid             | Approves changes to this plan and any planned exception to QP-014                    |
| PCQI                | Denise Brooks          | Reviews every report that supports a preventive control. Releases each product group |
| Project             | Ebony Matthews         | Mechanical completion December 4, turnover packages                                  |
| Process engineering | Ethan Coleman          | Design changes, drawings, punch list                                                 |
| Controls            | Frank Wong             | Control changes, recipe and historian tests                                          |
| Micro lab           | Natalie Hamilton       | Surrogate, counts, ELISA, product and room tests                                     |
| Plant               | Wayne Harvey           | Operators, sanitation crew, product for runs                                         |
| Purchasing and toll | Rosemary Clark         | Orders, extension, ingredient supplier evidence                                      |
| Customers           | Marcus Perez           | Cumbre and Two Mesas contacts                                                        |
| Validation          | Validation Engineering | Protocols, execution, reports and schedule                                           |

**Approval of this plan**

| **Role**                            | **Name**      | **Signature** | **Date** |
|-------------------------------------|---------------|---------------|----------|
| Prepared by, Validation Engineering |               |               |          |
| PCQI                                | Denise Brooks |               |          |
| Plant Manager, for steering         | Wayne Harvey  |               |          |
| Director of Food Safety and Quality | Kelly Reid    |               |          |

#### 3. Process description

Dried chile and shelled pecans are dumped, cleaned and sifted in raw Rooms 411 to 413. They get a batch vacuum steam kill step in VSP-701, which sits through the wall to the ready-to-eat side. Product is then cooled and dried in FB-702, blended if it is a seasoning, sifted, metal checked and packed in Rooms 421 to 424. The design rate is 12 batches a shift.

The process flow diagram is Attachment A. It shows the line as designed, with the changes in section 5 in red. It carries product, rework, waste, air, steam and dust paths, room boundaries and six preventive controls:

| **No.** | **Preventive control**                              | **Where**                                               |
|---------|-----------------------------------------------------|---------------------------------------------------------|
| PC-1    | Process: vacuum steam kill step                     | VSP-701, CV-701, DV-702                                 |
| PC-2    | Process: foreign material                           | MD-702, RJ-702. Magnet, destoner and sifters support it |
| PC-3    | Allergen: pecan to chile changeover clean           | All product contact surfaces, DS-701 to BF-702          |
| PC-4    | Allergen: label check                               | LB-702 with VS-702                                      |
| PC-5    | Sanitation: clean air after the kill step           | Vacuum break filter, FL-702, FL-705                     |
| PC-6    | Supply chain: ingredients added after the kill step | MA-702                                                  |

The numbering is proposed. Denise's hazard analysis decides the final list.

#### 4. What the existing data tell us

##### 4.1 The kill step runs cold at our altitude

VSP-701 is controlled on gauge pressure, which reads relative to the air outside. Steam temperature depends on absolute pressure. Air pressure was 14.69 psia at the factory test. It works out at 12.73 psia at our site test, from all three recipe runs separately. The same gauge setting therefore gives lower absolute pressure and cooler steam here.

| **Recipe**   | **Set point, psig** | **Factory vapor, F** | **Site vapor, F** | **Steam tables at 12.73 psia, F** | **Estimated Salmonella kill at site settings, log** |
|--------------|---------------------|----------------------|-------------------|-----------------------------------|-----------------------------------------------------|
| R-01 ground  | -6.3                | 185.0                | 173.1             | 173.0                             | 2.4                                                 |
| R-02 crushed | -5.6                | 188.6                | 177.6             | 177.6                             | 2.8                                                 |
| R-03 pecan   | -3.7                | 197.6                | 188.4             | 188.4                             | 2.7                                                 |

This changes four things on the site test punch list:

- **Item 3** blames TT-701A and TT-701B. They read within 0.2 F of the steam tables. Keep them in place and hold the new ones as spares.

- **Item 5** blames the pump for stopping at -11.8 psig. That is 0.93 psia, a deeper vacuum than the 1.19 psia the factory reached at -13.5 psig. A set point of -13.5 psig is below zero absolute here. Set pre-vacuum to 1.2 psia and cancel the pump visit.

- **Both items** move from Class B to Class A, so they close before OQ.

- **The site test passed** because it only checked pressure. The 160 F low alarm never sounded either. At 160 F the kill is well under 1 log, so that limit has to change too.

##### 4.2 Pecans have no valid kill evidence yet

The surrogate, *E. faecium*, was tougher than *Salmonella* on pecans at 158, 167 and 176 F. But the gap closes as temperature rises. Extending both lines, they cross near 182 F. R-03 runs at 198 F, where the surrogate dies about twice as fast as *Salmonella*. The factory result of "none recovered" therefore says little about *Salmonella*.

| **R-03 at 1.2 min, true set point**                 | **Salmonella, log** | **Surrogate, log** |
|-----------------------------------------------------|---------------------|--------------------|
| At set point (11.0 psia, 197.6 F)                   | 5.3                 | 10.2               |
| At the low end of the band (minus 0.2 psi, 196.8 F) | **5.0**             | 9.2                |
| At the low end, held 1.5 min (the quality limit)    | 6.2                 | 11.6               |

These figures extend laboratory data beyond the 176 F tested, so they are a warning and not evidence. The surrogate would need to show more than 9 log to prove 5 log of *Salmonella*, and our method can show 6.6 at most. QP-014 section 6.5 does not allow it here.

##### 4.3 Which existing data we use

| **Data**                                 | **Used for**                                                                                                                  | **Not used for**                                                                                   |
|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Rio Grande FSL study RGFSL-2609          | Surrogate choice for chile at water activity 0.30 (ground) and 0.35 (crushed) and above, 167 to 194 F. Estimates in this plan | Pecans above 176 F. Extra-dry chile. Pequin. Pecan meal                                            |
| Halvorsen factory test, August 2026      | Absolute pressure and temperature targets. Sequence. Early sign that the chile recipes have margin                            | PQ. It was at sea level, with product at 74 to 78 F, smaller loads and warmer conditions than ours |
| Site test, November 4 and 5              | Leak rate, sequence, altitude check                                                                                           | Any lethality claim. Runs were cold and used salt or one pecan load                                |
| IOQ-L3-044, MD-702 on Line 3             | History only                                                                                                                  | Qualification here. It covers ground chile only, in another position                               |
| Franklin Mountain letter and study, 2023 | Two Mesas orders February to April                                                                                            | Line 7                                                                                             |

##### 4.4 Marcus's question on the FDA 90 days

21 CFR 117.160 does allow some validation within 90 days after production starts. It exists for work that needs the running line. It doesn't cover shipping on a kill step that our own data say may fall short. Cumbre's manual (7.1.2) requires validation on our equipment before first shipment, so the factory report can't replace it. We recommend that Kelly does not approve the allowance for either product.

#### 5. Design changes

Each goes through form CC-01. Changes 1 to 4 finish before IQ closes or before OQ, so the line is validated once, in its final state.

| **No.** | **Change**                                                                                                                                                                                                                                                          | **Why**                                                                                                                                                                      | **Owner**           | **In place**  |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|---------------|
| 1       | Disconnect L-7031, RV-703 and BW-703. Cap nozzle N4 on SH-702. Fines from RV-701 go to a waste drum                                                                                                                                                                 | Raw dust, about 95 lb on a full day, is blown into SH-702 after the kill step. It also carries pecan into chile. L7-PD-001 does not say where the fines land; L7-ME-001 does | E. Coleman          | Dec 4         |
| 2       | Replace FL-704 with a stainless HEPA H13 housing in the 4 in line at nozzle N7. Keep the old filter upstream as a prefilter                                                                                                                                         | Room air from the raw mezzanine enters the vessel on product that has had its kill step. A MERV 8 filter is not made to stop bacteria                                        | E. Coleman          | Dec 10        |
| 3       | Replace PT-701A/B with absolute transmitters, 0 to 30 psia. Enter recipes in psia: R-01 8.4, R-02 9.1, R-03 11.0, pre-vacuum 1.2. Tighten the A to B alarm from 0.3 to 0.15 psi                                                                                     | Section 4.1. A fixed gauge correction would still drift with the weather by about 0.15 psi, most of the 0.2 psi band                                                         | E. Coleman, F. Wong | Dec 15        |
| 4       | Raise the vapor low alarm from 160 F to a limit for each recipe: 184 F for R-01 and 188 F for R-02, confirmed in PQ. Start KC-701 only when pressure and both vapor temperatures are in range. Block CV-701 if TT-704 reads below the validated product temperature | The present logic would release the cold batches seen in the site test                                                                                                       | F. Wong             | Dec 15        |
| 5       | Add nothing at MA-702 until the supplier's kill step evidence is approved                                                                                                                                                                                           | Garlic, onion, cumin, oregano and lime powder join after the kill step                                                                                                       | D. Brooks           | Until cleared |
| 6       | Requalify MD-702 and RJ-702 in Room 423                                                                                                                                                                                                                             | Moved from Line 3. Crushed chile and pecans were never tested                                                                                                                | Validation          | Jan           |

**Recipe settings.** We set the R-01 hold at 4.5 minutes instead of 4.0. At the low end of the band, 4.0 minutes gives an estimated 5.3 log on the surrogate, which is too close to the 5.0 limit. At 4.5 it is 6.0. Color is checked on the OQ mapping loads. If color fails, R-01 goes back to 4.0 and the PQ carries more risk. R-02 stays at 4.0 minutes.

**Failed batches.** A second full cycle is allowed for chile, with a color check. It isn't allowed for pecans, because two cycles exceed the 1.5 minute quality limit. A failed pecan batch goes out as raw.

**If the transmitters are late,** calibrate the gauge pair on December 15. Frank then converts their reading to absolute using a calibrated barometer, and that setup stays until after Cumbre's opening orders. Swapping later is a change to the kill step: it needs 30 days' notice to Cumbre and new runs.

**The fines line** can be rebuilt later to return to raw hopper SH-701, if the yield is worth it. Chile fines could then go only into chile.

#### 6. Product groups

The PQ product in each group has the lowest water activity, highest fat, highest density and heaviest load in the group. Drier product is harder to treat, so water activity matters most.

| **Group and recipe**             | **PQ product and condition**                                                    | **SKUs covered**                            | **Status**                                         |
|----------------------------------|---------------------------------------------------------------------------------|---------------------------------------------|----------------------------------------------------|
| **Ground, R-01**                 | **CH-1040** at water activity 0.30, 1,500 lb, product at 40 F or below          | CH-1010, 1020, 1030, 1040, 1050, 1060, 1090 | Release **Feb 5**                                  |
| **Crushed, R-02**                | **CF-2030** at 0.35, 1,150 lb, product at 40 F or below                         | CF-2010, 2020, 2030, 2040                   | Release **Feb 5**                                  |
| **Pecan, R-03 revised**          | **PN-3040** at 0.45, 1,350 lb. Halves are added to mapping as the largest piece | PN-3010, 3020, 3030, 3040                   | Target **Apr 28**                                  |
| **Extra-dry ground, new recipe** | CH-1085 dried to 0.18, 1,450 lb                                                 | CH-1080, 1085                               | **Not yet.** Earliest Apr 27                       |
| **Pequin**                       | None                                                                            | CF-2050                                     | **Not yet.** No work planned                       |
| **Pecan meal**                   | To be set                                                                       | PN-3050                                     | **Not yet.** No date                               |
| **Seasoning blends**             | Chile base is covered by R-01. Added ingredients are not                        | BL-4010, 4020, 4030                         | **Not yet.** No date until supplier evidence is in |

**Why some are "not yet"**

- **CH-1080 and CH-1085** run at water activity 0.18 to 0.26. The study stopped at 0.30. Extending its trend, R-01 gives CH-1080 about 3.5 log at 4.0 minutes. They need a longer or hotter recipe, within the color limits. The new laboratory work covers them.

- **CF-2050** can be 0.26, below the 0.35 tested, and has more fat. At 18,000 lb a year it doesn't justify its own study. Keep selling it as "further processing required".

- **PN-3050** can be 0.42, below the pecan range, it clumps, and its recipe isn't set. It is the third product in the laboratory work. We revisit it once PN-3040 is released.

- **Blends** need, for each dry ingredient, the supplier's validated kill step or a treated source, plus lot tests. Cumin also needs a peanut test, given that spice's recall history. Rosemary collects this by January 29. The other route is to blend before VSP-701, which would need its own PQ.

**Fat in the PQ products.** CH-1040 and CF-2030 are 14% fat. The study covered 9.4% and 13.1%, and the surrogate was tougher than *Salmonella* on both. We ask the process authority at Rio Grande FSL to agree in writing by December 9. If not agreed by December 11, ground PQ uses CH-1010 dried to 0.30, and CH-1040 becomes "not yet". Crushed would use CF-2010 dried to 0.35, and CF-2030 becomes "not yet". Cumbre's date holds either way.

#### 7. Systems and validation levels

Appendix A lists all 51 systems with a level and reason. 12 are Level 1, 29 are Level 2, 8 are Level 3 and 2 are removed. We changed 15 of Ethan's first-pass levels. The ones that matter most:

- **MD-702 and RJ-702, "already qualified", to Level 1.** Relocated equipment is assessed where it now sits.

- **FL-704, FL-702 and FL-705 to Level 1.** Air through these touches product after the kill step, and nothing later corrects it.

- **LB-702 to Level 1.** A wrong allergen label reaches the customer.

- **WH-701 to Level 1.** Batch load is a kill step limit.

- **Raw product contact equipment from Level 3 to Level 2.** The kill step doesn't remove pecan protein, so these surfaces are part of the allergen clean.

HS-701 stays at Level 2. It records the kill step but does not control it, and its records are checked against the panel in OQ.

#### 8. Validation approach and acceptance criteria

##### 8.1 Kill step (PC-1)

| **Stage**                       | **What is done**                                                                                                                                                                                               | **Plan-level acceptance**                                                                                                                                                                                       |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Engineering check, Dec 17       | Salt loads, R-01 and R-02 at the new set points                                                                                                                                                                | Vapor within 2 F of 185 F and 189 F                                                                                                                                                                             |
| OQ, Jan 4 to 13                 | Alarms, interlocks, timer, recipe download, access, power loss, clock, backup. Steam quality. Mapping with 20 loggers for ground and crushed chile at full load and at part load                               | CV-701 and DV-702 can never be open together. DV-702 stays shut on every simulated failure. Pressure within 0.2 psi. Both vapor sensors within 1 F of each other and 2 F of steam tables. Cold spots identified |
| PQ chile, Jan 14 to 21          | Three consecutive runs each on CH-1040 and CF-2030. Low end of the pressure band, shortest hold, heaviest load, cold product. At least 10 inoculated packets per run, including the cold spots, and 20 loggers | **At least 5.0 log on every packet in every run.** Start count about 7.6 log. Every logger and both vapor sensors at or above the limit for the whole hold                                                      |
| Pecan evidence, Dec 1 to Apr 16 | Heat resistance at 158 to 212 F. Gate January 22. Then a *Salmonella* challenge at the recipe's low end, off site                                                                                              | **At least 5.0 log of Salmonella** in each replicate, at conditions Line 7 can hold                                                                                                                             |
| PQ pecan, Mar 2 to 9            | Mapping, then three consecutive runs on PN-3040 with 20 loggers                                                                                                                                                | Every logger meets or beats the time and temperature proven in the challenge. Calculated *Salmonella* kill at least 5.0 log at the coldest point                                                                |

**The January 22 gate.** If the new data show the surrogate is at least as tough as *Salmonella* at R-03 conditions, pecan PQ uses inoculated packets as for chile, the \$41,000 is not spent, and pecans could be released March 24. If not, which we expect, the challenge goes ahead. The site runs then have no inoculated product, which is a planned exception to QP-014 section 6.4. Denise and Kelly approve it at the gate. *Salmonella* never enters Building 4. Inoculated chile loads are bagged, tagged and destroyed.

##### 8.2 The other preventive controls

| **Control**                    | **Approach**                                                                                                                                       | **Plan-level acceptance**                                                                                                                                                 |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PC-2 Foreign material          | IQ, OQ, PQ with test pieces in ground chile, crushed chile and pecans. Pieces dropped at center and edge of the aperture. Pecans are done in March | Bulk limits from Cumbre 7.3: 1.5 mm ferrous, 2.0 mm non-ferrous, 2.5 mm stainless 316. Every piece detected and rejected in three runs per product type. Bin stays locked |
| PC-3 First clean, Dec 18 to 23 | Full dry teardown, WH-701 to SH-702. Pecan went through in site test run 4, and that area was only swept                                           | Visibly clean. Pecan ELISA below the detection limit on every swab. Below 5 ppm on the first chile                                                                        |
| PC-3 Changeover, Mar 10 to 24  | Three consecutive pecan to chile changeovers on S-714, whole line from DS-701 to BF-702                                                            | As above, all three times. No chile for Cumbre between the first pecans and this report                                                                                   |
| PC-4 Label check               | IQ, OQ, PQ. Wrong, missing and unreadable labels for a chile and a pecan SKU                                                                       | Every wrong label rejected, line stops, three runs                                                                                                                        |
| PC-5 Clean air                 | Leak test of the new vent filter and FL-702 in place. Filter certificates and air samples for FL-705. Room pressure with doors in use              | No leak beyond the filter certificate limit. Rooms 421 to 424 at least +0.02 inWC, alarm proven. Air samples on three PQ days meet the limits in the protocol             |
| PC-6 Ingredients               | Document review, supplier approval, lot tests                                                                                                      | Validated 5-log kill step or equivalent for each dry ingredient                                                                                                           |

**One risk to check early.** An 8 in aperture may not find 1.5 mm ferrous in pecans or dense chile. Try it in IQ week, when the test pieces are on site. If it can't, PC-2 needs a detector after packing, where Cumbre's limits for bags over 5 lb are looser.

##### 8.3 Level 1 and 2 systems that support them

| **System**                                                             | **OQ acceptance**                                                                                                                                                                                                                          |
|------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| WH-701, WT-701                                                         | Within 2 lb after calibration. Overload blocked. Punch item 16 closed                                                                                                                                                                      |
| PLC-701, HM-701, RM-701, HS-701                                        | Frank's list, all passed: recipe version, access levels, hold timer against a traceable stopwatch, every alarm and interlock, power loss mid-cycle, historian against panel, clock sync, backup and restore. No operator can edit a recipe |
| SG-701, SP-701, FL-701                                                 | Dry, air-free steam at full demand. Conductivity alarm proven. Filter integrity certificate                                                                                                                                                |
| VP-701, CN-701                                                         | 1.2 psia reached in the recipe time, repeatable over three cycles. Leak rate under 0.05 psi/min                                                                                                                                            |
| FB-702, AH-702                                                         | Outlet under 90 F and water activity inside SKU limits for ground and crushed chile. Air flow corrected for altitude. Thin air carries less heat, so check this first                                                                      |
| SH-702, VC-702, BL-702, MA-702, DS-702, SF-702, FP-702, BF-702, CW-702 | Runs at rate. Screens intact and correct for the product. Scales in tolerance. Blend uniformity when blends are cleared. Rework stays in its own lot                                                                                       |
| MG-701, DN-701, SF-701, other raw contact                              | Magnet pull test. Destoner removes seeded stones and shell. Surfaces can be opened and cleaned                                                                                                                                             |
| HV-402, DR-701, CP-702, VU-702                                         | Pressure cascade holds. Dew point -40 F. Parts come back dry. Vacuum stays on its own side                                                                                                                                                 |

##### 8.4 Electronic records

Corporate IT asks for a full Part 11 package: 30 working days after OQ. We don't include it as a condition of release. 21 CFR 117.305(g) exempts records kept under the preventive controls rule from Part 11, unless another regulation also requires them. Nothing here does. The records still have to be accurate and secure, and Frank's OQ tests show that. If IT wants the package for its own reasons it can follow release.

#### 9. Prerequisites and open items

| **Item**                                                                                                                        | **Owner**            | **Due**                  |
|---------------------------------------------------------------------------------------------------------------------------------|----------------------|--------------------------|
| Steering approves the plan; CC-01 forms raised for changes 1 to 4                                                               | Steering, E. Coleman | Nov 23                   |
| Order transmitters, vent housing and test pieces                                                                                | R. Clark             | Nov 23                   |
| Own logger set to the maker. Its calibration ends January 8, during OQ                                                          | Validation           | Nov 24                   |
| Revise calibration work order WO-88213: new transmitters, DPI-702, an absolute pressure reference, vessel instruments on day 1  | Validation           | Nov 25                   |
| Order the added heat resistance work. Ask if a second surrogate for pecans could be tried in the same study                     | D. Brooks, R. Clark  | Nov 30                   |
| Ask Halvorsen to confirm recipe set points in psia. No pump visit                                                               | E. Coleman           | Dec 4                    |
| Franklin Mountain extension signed. Ask for a current validation letter that covers PN-3020, since the one on file is from 2023 | R. Clark, D. Brooks  | Dec 2; offer ends Dec 18 |
| Process authority agrees the chile PQ products                                                                                  | Validation           | Dec 9                    |
| Cumbre (Lorna Tafoya) comments on the chile PQ protocol before we run it                                                        | M. Perez, D. Brooks  | Dec 11                   |
| Recipe edit locked (punch item 10), clock fixed (14), drip leg, seal purge and drain (7, 8, 12)                                 | F. Wong, Contractor  | Dec 11                   |
| Confirm how pecans were loaded for site test run 4. If DS-701 or VC-701 were used, add them to the first clean                  | E. Coleman           | Dec 11                   |
| Product for OQ and PQ, held at 40 F or below: about 7,500 lb CH-1040 and 5,750 lb CF-2030. None of it can be sold               | W. Harvey            | Jan 6                    |
| Book the sanitation crew for December 18, January 22 and March 10                                                               | Validation           | 3 working days before    |
| Incoming raw chile tested for pecan. It comes through Building 2, and the kill step does not remove allergen                    | N. Hamilton          | From Jan 8               |
| SF-702 overs: L7-PD-001 does not say where they go. Add to the description and the diagram                                      | E. Coleman           | Dec 4                    |
| Blend ingredient evidence. Base and blend order for BL-4020                                                                     | R. Clark, R&D        | Jan 29                   |
| About 10,800 lb of pecans for March mapping, PQ and changeovers. Off-grade is fine except for PQ                                | W. Harvey            | Feb 26                   |

#### 10. Schedule

The workbook Line7_Validation_Schedule.xlsx has every step with its links, resources and bar chart. The main dates:

| **Dates**        | **Step**                                                                     | **What it waits for or ties up**                                                  |
|------------------|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| Nov 24 to Dec 9  | IQ, OQ, chile PQ and cleaning protocols                                      | Both writers                                                                      |
| Dec 4            | Mechanical completion                                                        | Contractor                                                                        |
| Dec 7 to 14      | IQ. Transmitters fitted on the last day                                      | Transmitters arrive Dec 11                                                        |
| Dec 15 to 17     | Calibration. Steam check on Dec 17                                           | Only open contractor visit before Jan 12. Last steam before the boiler inspection |
| Dec 18 to 23     | First allergen clean and ELISA                                               | Uses the days without steam                                                       |
| Dec 14 to Jan 12 | Surrogate campaign 1                                                         | Micro lab. Product must be used by Jan 26                                         |

… (the rest is in the original file)

## Line7\_Validation\_Schedule.xlsx

[Open the file](output/Line7_Validation_Schedule.xlsx) · Excel workbook, 89 KB

**Sheet: Summary**

| Line 7 validation schedule: summary |   |   |   |
|---|---|---|---|
| Picacho Valley Foods Co., Building 4. Issued November 19, 2026 for the November 23 steering meeting. Supports the Line 7 validation master plan. |   |   |   |
| Dates by customer |   |   |   |
| What | Date | Float, working days | Where it is made and what it depends on |
| Cumbre, PO 4471-A, 60,000 lb chile | 2027-03-01 | 3 | Line 7. Every step from the November 23 approval to Cumbre's written acceptance |
| Cumbre, PO 4471-B, C and D | Mar 15, Mar 29, Apr 12, 2027 | 7 | Line 7, packed in February before any pecans go on the line |
| Two Mesas, TM-0926, 45,000 lb pecans | 2027-03-01 | 7 | Franklin Mountain. Extension signed by December 18 |
| Two Mesas, April and May orders | Apr 1 and May 3, 2027 | 10 | Franklin Mountain |
| Pecans released on Line 7 (target) | 2027-04-28 | 13 | Salmonella challenge result due in April. Earliest case is in the What if sheet |
| Routine switching between pecans and chile (target) | 2027-04-29 | 13 | Pecan release plus three validated changeovers |
| Two Mesas, first order from Line 7 (target) | 2027-06-01 | 13 | Toll run 4 is the cover if pecans are not released by then |
| Critical path to March 1 |   |   |   |
| Order transmitters Nov 23 &gt; IQ Dec 7 to 14 &gt; calibration Dec 15 to 17 &gt; steam returns Jan 4 &gt; OQ &gt; six chile PQ runs &gt; counts &gt; report &gt; PCQI release &gt; Cumbre receives the report &gt; Cumbre review &gt; ship. The calibration visit has no spare days. From January on the … |   |   |   |
| If something slips |   |   |   |
| Case | New date | Effect | Detail |
| December calibration visit is missed | 2027-03-08 | Cumbre 7 days late | At the limit for the shelf slot |
| One chile group fails PQ | 2027-03-24 | That group 23 days late | The other group still ships March 1 |
| Release waits for the Part 11 package | 2027-03-12 | Cumbre 11 days late | Past the limit for the shelf slot |
| Pecan challenge ordered November 30 | 2027-03-25 | Routine switching | \$41,000 committed before it is known to be needed |
| January data clear the pecan surrogate | 2027-03-25 | Routine switching | \$41,000 not needed. Unlikely on current data |
| Money to approve |   |   |   |
| Item | Quantity | Unit price | Cost |
| Absolute pressure transmitters | 2 | 1480 | 2960 |
| HEPA H13 vent housing | 1 | 2650 | 2650 |
| Metal detector wands | 1 | 420 | 420 |
| Rental loggers, January and March (months) | 2 | 3900 | 7800 |
| Added heat resistance work, Rio Grande FSL | 1 | 28500 | 28500 |
| Franklin Mountain, three loads of 45,000 lb (price per lb) | 135000 | 0.145 | 19575 |
| Approve November 23 |   |   | 61905 |
| If needed: Salmonella challenge, pecans (decide January 22) | 1 | 41000 | 41000 |
| If needed: toll run 4 for the June order (decide April 16) | 45000 | 0.145 | 6525 |
| If wanted: rental loggers for extra-dry chile, April | 1 | 3900 | 3900 |
| Most that could be spent |   |   | 113330 |
| Not priced in the inputs: logger recalibration, ELISA and micro testing, product destroyed in OQ and PQ, freight to El Paso. |   |   |   |

**Sheet: Schedule**

| Line 7 validation schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dates are live. Change a blue cell (working days, not before, must finish by) and everything after it moves. The links between steps are in the Start formulas; "Depends on" lists them in words. Float is the working days a step can slip before a promised ship date or a fixed window is missed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Schedule ends | 2027-06-01 |   |   |   |   |   |   |
| ID | Step | Owner | Depends on | Working days | Not before | Start | Finish | Must finish by | Latest finish | Float, wd | Type | Ties up | Line 7 | Steam | Logger run |
| 1 Approvals and orders |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Steering approves the plan and the orders below | Steering committee | Fixed date | 1 | 2026-11-23 | 2026-11-23 | 2026-11-23 |   | 2026-11-23 | 0 | Critical |   |   |   |   |
| A2 | Change forms CC-01 approved: fines line, vacuum break HEPA, absolute pressure control, alarm and timer logic | E. Coleman / K. Reid | A1 | 3 |   | 2026-11-24 | 2026-11-30 |   | 2026-12-09 | 7 | Work |   |   |   |   |
| A3 | Absolute pressure transmitters delivered (2) | R. Clark | A1 | 12 |   | 2026-11-24 | 2026-12-11 |   | 2026-12-11 | 0 | Critical |   |   |   |   |
| A4 | HEPA H13 vent housing delivered | R. Clark | A1 | 10 |   | 2026-11-24 | 2026-12-09 |   | 2026-12-10 | 1 | Work |   |   |   |   |
| A5 | Sanitary blanks, caps and gaskets; metal detector wands delivered | R. Clark | A1 | 5 |   | 2026-11-24 | 2026-12-02 |   | 2026-12-09 | 5 | Work |   |   |   |   |
| A6 | Own logger set at the maker for recalibration | Validation | A1 | 10 |   | 2026-11-24 | 2026-12-09 | 2026-12-23 | 2026-12-23 | 10 | Work |   |   |   |   |
| A7 | Process authority agrees PQ products CH-1040 and CF-2030 in writing | Validation / Rio Grande FSL | A1 | 10 |   | 2026-11-24 | 2026-12-09 |   | 2026-12-17 | 6 | Work |   |   |   |   |
| A8 | Calibration work order WO-88213 revised | Validation | A1 | 2 |   | 2026-11-24 | 2026-11-25 |   | 2026-12-14 | 11 | Work |   |   |   |   |
| A9 | Franklin Mountain extension signed | R. Clark / W. Harvey | A1 | 5 |   | 2026-11-24 | 2026-12-02 | 2026-12-18 | 2026-12-18 | 12 | Work |   |   |   |   |
| A10 | Rental logger set 1: notice and delivery | Validation | Fixed date | 5 | 2026-12-15 | 2026-12-15 | 2026-12-21 |   | 2027-01-12 | 9 | Work |   |   |   |   |
| 2 Protocols |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | IQ protocol, whole line | Validation, writer 1 | A1 | 5 |   | 2026-11-24 | 2026-12-02 |   | 2026-12-04 | 2 | Work | writer 1 |   |   |   |
| B2 | Chile PQ protocol, including MD-702, labels and clean air | Validation, writer 2 | A1 | 5 |   | 2026-11-24 | 2026-12-02 |   | 2026-12-16 | 10 | Work | writer 2 |   |   |   |
| B3 | OQ protocol, whole line, with temperature mapping | Validation, writer 1 | B1 | 5 |   | 2026-12-03 | 2026-12-09 | 2026-12-23 | 2026-12-23 | 10 | Work | writer 1 |   |   |   |
| B4 | Allergen clean protocol (first clean) and review of SOP S-714 | Validation, writer 2 | B2 | 5 |   | 2026-12-03 | 2026-12-09 |   | 2026-12-23 | 10 | Work | writer 2 |   |   |   |
| 3 Installation and calibration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C1 | Mechanical completion, whole line | E. Matthews | Fixed date | 1 | 2026-12-04 | 2026-12-04 | 2026-12-04 |   | 2026-12-04 | 0 | Critical |   |   |   |   |
| C2 | Remove L-7031, RV-703 and BW-703; cap N4; fines drum at RV-701 | Contractor / Maintenance | A2, A5 | 2 |   | 2026-12-03 | 2026-12-04 |   | 2026-12-11 | 5 | Work |   |   |   |   |
| C3 | IQ, days 1 to 5 | Validation + Maintenance | C1, B1 | 5 |   | 2026-12-07 | 2026-12-11 |   | 2026-12-11 | 0 | Critical | Line 7 (shared) |   |   |   |
| C4 | Fit HEPA vent housing at VSP-701 nozzle N7 | Maintenance | A4, A2 | 1 |   | 2026-12-10 | 2026-12-10 |   | 2026-12-11 | 1 | Work |   |   |   |   |
| C5 | IQ, day 6: fit and verify absolute transmitters, verify design changes, close IQ | Validation + Maintenance | C3, C4, C2, A3 | 1 |   | 2026-12-14 | 2026-12-14 |   | 2026-12-14 | 0 | Critical | Line 7 (shared) |   |   |   |
| C6 | Calibrate Line 7 instruments | Southwest Metrology | C5, A8 | 3 | 2026-12-15 | 2026-12-15 | 2026-12-17 | 2026-12-17 | 2026-12-17 | 0 | Critical | Line 7 (shared) |   |   |   |
| C7 | Change pressure scaling, set points, alarm limits, timer start and load permissive | F. Wong | C5, A2 | 1 |   | 2026-12-15 | 2026-12-15 |   | 2026-12-16 | 1 | Work | Line 7 (shared) |   |   |   |
| C8 | Engineering steam check with salt: R-01 and R-02 at new set points | E. Coleman / F. Wong | C7 | 1 | 2026-12-17 | 2026-12-17 | 2026-12-17 | 2026-12-17 | 2026-12-17 | 0 | Critical | Line 7, steam | x | x |   |
| C9 | Full teardown dry clean to remove pecan from SAT run 4 | Sanitation | C6, C8, B4 | 2 |   | 2026-12-18 | 2026-12-21 |   | 2027-01-05 | 4 | Work | Line 7, sanitation crew | x |   |   |
| C10 | Surface swabs and pecan ELISA, first clean | N. Hamilton | C9 | 2 |   | 2026-12-22 | 2026-12-23 | 2027-01-07 | 2027-01-07 | 4 | Work |   |   |   |   |
| 4 OQ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | OQ part 1: controls, alarms, interlocks, recipes, records, empty and salt runs | Validation + F. Wong | C6, C7, B3, C8 | 4 | 2027-01-04 | 2027-01-04 | 2027-01-07 |   | 2027-01-12 | 3 | Critical | Line 7, steam | x | x |   |
| D2 | OQ part 2: temperature mapping with ground and crushed chile; downstream equipment | Validation + F. Wong | D1, C10, A6, A10 | 4 |   | 2027-01-08 | 2027-01-13 |   | 2027-01-18 | 3 | Critical | Line 7, steam, 20 loggers | x | x | x |
| 5 Chile PQ and release |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E1 | Surrogate campaign 1: CH-1040 at aw 0.30, CF-2030 at aw 0.35 | N. Hamilton | A7, B2 | 15 | 2026-12-14 | 2026-12-14 | 2027-01-12 |   | 2027-01-18 | 4 | Work | surrogate bench |   |   |   |
| E2 | PQ runs 1 to 3, ground chile (CH-1040) | Validation | D2, E1 | 3 |   | 2027-01-14 | 2027-01-18 | 2027-01-26 | 2027-01-21 | 3 | Critical | Line 7, steam, 20 loggers | x | x | x |
| E3 | PQ runs 1 to 3, crushed chile (CF-2030) | Validation | E2 | 3 |   | 2027-01-19 | 2027-01-21 | 2027-01-26 | 2027-01-26 | 3 | Critical | Line 7, steam, 20 loggers | x | x | x |
| E4 | Clean the line after inoculated runs; baseline Salmonella swabs | Sanitation | E3 | 1 |   | 2027-01-22 | 2027-01-22 |   | 2027-02-05 | 10 | Work | Line 7, sanitation crew | x |   |   |
| E5 | Surrogate counts | N. Hamilton | E3 | 3 |   | 2027-01-22 | 2027-01-26 |   | 2027-01-29 | 3 | Critical | surrogate bench |   |   |   |
| E6 | PQ report, chile | Validation | E5 | 5 |   | 2027-01-27 | 2027-02-02 |   | 2027-02-05 | 3 | Critical | writer 1, writer 2 |   |   |   |
| E7 | PCQI review, food safety plan reanalysis and release for chile | D. Brooks | E6, E4 | 3 |   | 2027-02-03 | 2027-02-05 |   | 2027-02-10 | 3 | Critical |   |   |   |   |
| 6 Cumbre |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F1 | Signed report received by Cumbre | D. Brooks / M. Perez | E7 | 1 |   | 2027-02-08 | 2027-02-08 | 2027-02-11 | 2027-02-11 | 3 | Critical |   |   |   |   |
| F2 | Cumbre review and written acceptance | Cumbre Supplier Quality | F1 | 11 |   | 2027-02-09 | 2027-02-23 |   | 2027-02-26 | 3 | Critical |   |   |   |   |
| F3 | Pack PO 4471-A, 60,000 lb (CH-1010, CH-1020, CF-2010) | Operations | E7 | 5 |   | 2027-02-08 | 2027-02-12 |   | 2027-02-19 | 5 | Work | Line 7, steam | x | x |   |
| F4 | Test and hold, PO 4471-A, including the first three commercial lots | N. Hamilton | F3 | 5 |   | 2027-02-15 | 2027-02-19 |   | 2027-02-26 | 5 | Work |   |   |   |   |
| F5 | SHIP PO 4471-A to Cumbre | Operations | F2, F4 | 1 | 2027-03-01 | 2027-03-01 | 2027-03-01 | 2027-03-01 | 2027-03-01 | 0 | Ship |   |   |   |   |
| F6 | Pack POs 4471-B, C and D, 90,000 lb, before pecans go on the line | Operations | F3 | 8 |   | 2027-02-15 | 2027-02-24 |   | 2027-03-05 | 7 | Work | Line 7, steam | x | x |   |
| F7 | Test and hold, POs 4471-B, C and D | N. Hamilton | F6 | 5 |   | 2027-02-25 | 2027-03-03 | 2027-03-12 | 2027-03-12 | 7 | Work |   |   |   |   |
| F8 | SHIP PO 4471-B | Operations | F7, F5 | 1 | 2027-03-15 | 2027-03-15 | 2027-03-15 | 2027-03-15 | 2027-03-15 | 0 | Ship |   |   |   |   |
| F9 | SHIP PO 4471-C | Operations | F7, F5 | 1 | 2027-03-29 | 2027-03-29 | 2027-03-29 | 2027-03-29 | 2027-03-29 | 0 | Ship |   |   |   |   |
| F10 | SHIP PO 4471-D | Operations | F7, F5 | 1 | 2027-04-12 | 2027-04-12 | 2027-04-12 | 2027-04-12 | 2027-04-12 | 0 | Ship |   |   |   |   |
| 7 Two Mesas from the toll processor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G1 | Toll run 1, PN-3020, 45,000 lb out and back | R. Clark / Franklin Mountain | A9 | 8 | 2027-02-08 | 2027-02-08 | 2027-02-17 | 2027-02-26 | 2027-02-26 | 7 | Toll |   |   |   |   |
| G2 | SHIP TM-0926 to Two Mesas, 45,000 lb | Operations | G1 | 1 | 2027-03-01 | 2027-03-01 | 2027-03-01 | 2027-03-01 | 2027-03-01 | 0 | Ship |   |   |   |   |
| G3 | Toll run 2, PN-3020, 45,000 lb | R. Clark / Franklin Mountain | A9 | 8 | 2027-03-08 | 2027-03-08 | 2027-03-17 | 2027-03-31 | 2027-03-31 | 10 | Toll |   |   |   |   |
| G4 | SHIP TM-0927 to Two Mesas, 45,000 lb | Operations | G3 | 1 | 2027-04-01 | 2027-04-01 | 2027-04-01 | 2027-04-01 | 2027-04-01 | 0 | Ship |   |   |   |   |
| G5 | Toll run 3, PN-3020, 45,000 lb | R. Clark / Franklin Mountain | A9 | 8 | 2027-04-05 | 2027-04-05 | 2027-04-14 | 2027-04-30 | 2027-04-30 | 12 | Toll |   |   |   |   |
| G6 | SHIP May order to Two Mesas, 45,000 lb | Operations | G5 | 1 | 2027-05-03 | 2027-05-03 | 2027-05-03 | 2027-05-03 | 2027-05-03 | 0 | Ship |   |   |   |   |

… (26 more rows and more columns in the original file)

**Sheet: Bar chart**

| Line 7 validation schedule, bar chart |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns are working weeks. Bars follow the Schedule sheet. |   |   |   |   |   |   |   |   | Critical to Cumbre March 1 |   |   |   |   |   |   |
| ID | Step | Start | Finish | Float | 2026-11-23 |   |   |   |   | 2026-11-30 |   |   |   |   | 2026-12-07 |
|   |   |   |   |   | 46349 | 46350 | 46351 | 46352 | 46353 | 46356 | 46357 | 46358 | 46359 | 46360 | 46363 |
| 1 Approvals and orders |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Steering approves the plan and the orders below | 2026-11-23 | 2026-11-23 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| A2 | Change forms CC-01 approved: fines line, vacuum break HEPA, absolute pressure control, alarm and timer logic | 2026-11-24 | 2026-11-30 | 7 |   |   |   |   |   |   |   |   |   |   |   |
| A3 | Absolute pressure transmitters delivered (2) | 2026-11-24 | 2026-12-11 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| A4 | HEPA H13 vent housing delivered | 2026-11-24 | 2026-12-09 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| A5 | Sanitary blanks, caps and gaskets; metal detector wands delivered | 2026-11-24 | 2026-12-02 | 5 |   |   |   |   |   |   |   |   |   |   |   |
| A6 | Own logger set at the maker for recalibration | 2026-11-24 | 2026-12-09 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| A7 | Process authority agrees PQ products CH-1040 and CF-2030 in writing | 2026-11-24 | 2026-12-09 | 6 |   |   |   |   |   |   |   |   |   |   |   |
| A8 | Calibration work order WO-88213 revised | 2026-11-24 | 2026-11-25 | 11 |   |   |   |   |   |   |   |   |   |   |   |
| A9 | Franklin Mountain extension signed | 2026-11-24 | 2026-12-02 | 12 |   |   |   |   |   |   |   |   |   |   |   |
| A10 | Rental logger set 1: notice and delivery | 2026-12-15 | 2026-12-21 | 9 |   |   |   |   |   |   |   |   |   |   |   |
| 2 Protocols |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | IQ protocol, whole line | 2026-11-24 | 2026-12-02 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| B2 | Chile PQ protocol, including MD-702, labels and clean air | 2026-11-24 | 2026-12-02 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| B3 | OQ protocol, whole line, with temperature mapping | 2026-12-03 | 2026-12-09 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| B4 | Allergen clean protocol (first clean) and review of SOP S-714 | 2026-12-03 | 2026-12-09 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| 3 Installation and calibration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C1 | Mechanical completion, whole line | 2026-12-04 | 2026-12-04 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| C2 | Remove L-7031, RV-703 and BW-703; cap N4; fines drum at RV-701 | 2026-12-03 | 2026-12-04 | 5 |   |   |   |   |   |   |   |   |   |   |   |
| C3 | IQ, days 1 to 5 | 2026-12-07 | 2026-12-11 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| C4 | Fit HEPA vent housing at VSP-701 nozzle N7 | 2026-12-10 | 2026-12-10 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| C5 | IQ, day 6: fit and verify absolute transmitters, verify design changes, close IQ | 2026-12-14 | 2026-12-14 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| C6 | Calibrate Line 7 instruments | 2026-12-15 | 2026-12-17 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| C7 | Change pressure scaling, set points, alarm limits, timer start and load permissive | 2026-12-15 | 2026-12-15 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| C8 | Engineering steam check with salt: R-01 and R-02 at new set points | 2026-12-17 | 2026-12-17 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| C9 | Full teardown dry clean to remove pecan from SAT run 4 | 2026-12-18 | 2026-12-21 | 4 |   |   |   |   |   |   |   |   |   |   |   |
| C10 | Surface swabs and pecan ELISA, first clean | 2026-12-22 | 2026-12-23 | 4 |   |   |   |   |   |   |   |   |   |   |   |
| 4 OQ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | OQ part 1: controls, alarms, interlocks, recipes, records, empty and salt runs | 2027-01-04 | 2027-01-07 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| D2 | OQ part 2: temperature mapping with ground and crushed chile; downstream equipment | 2027-01-08 | 2027-01-13 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| 5 Chile PQ and release |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E1 | Surrogate campaign 1: CH-1040 at aw 0.30, CF-2030 at aw 0.35 | 2026-12-14 | 2027-01-12 | 4 |   |   |   |   |   |   |   |   |   |   |   |
| E2 | PQ runs 1 to 3, ground chile (CH-1040) | 2027-01-14 | 2027-01-18 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| E3 | PQ runs 1 to 3, crushed chile (CF-2030) | 2027-01-19 | 2027-01-21 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| E4 | Clean the line after inoculated runs; baseline Salmonella swabs | 2027-01-22 | 2027-01-22 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| E5 | Surrogate counts | 2027-01-22 | 2027-01-26 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| E6 | PQ report, chile | 2027-01-27 | 2027-02-02 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| E7 | PCQI review, food safety plan reanalysis and release for chile | 2027-02-03 | 2027-02-05 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| 6 Cumbre |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F1 | Signed report received by Cumbre | 2027-02-08 | 2027-02-08 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| F2 | Cumbre review and written acceptance | 2027-02-09 | 2027-02-23 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| F3 | Pack PO 4471-A, 60,000 lb (CH-1010, CH-1020, CF-2010) | 2027-02-08 | 2027-02-12 | 5 |   |   |   |   |   |   |   |   |   |   |   |
| F4 | Test and hold, PO 4471-A, including the first three commercial lots | 2027-02-15 | 2027-02-19 | 5 |   |   |   |   |   |   |   |   |   |   |   |
| F5 | SHIP PO 4471-A to Cumbre | 2027-03-01 | 2027-03-01 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| F6 | Pack POs 4471-B, C and D, 90,000 lb, before pecans go on the line | 2027-02-15 | 2027-02-24 | 7 |   |   |   |   |   |   |   |   |   |   |   |
| F7 | Test and hold, POs 4471-B, C and D | 2027-02-25 | 2027-03-03 | 7 |   |   |   |   |   |   |   |   |   |   |   |
| F8 | SHIP PO 4471-B | 2027-03-15 | 2027-03-15 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| F9 | SHIP PO 4471-C | 2027-03-29 | 2027-03-29 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| F10 | SHIP PO 4471-D | 2027-04-12 | 2027-04-12 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 7 Two Mesas from the toll processor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G1 | Toll run 1, PN-3020, 45,000 lb out and back | 2027-02-08 | 2027-02-17 | 7 |   |   |   |   |   |   |   |   |   |   |   |
| G2 | SHIP TM-0926 to Two Mesas, 45,000 lb | 2027-03-01 | 2027-03-01 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| G3 | Toll run 2, PN-3020, 45,000 lb | 2027-03-08 | 2027-03-17 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| G4 | SHIP TM-0927 to Two Mesas, 45,000 lb | 2027-04-01 | 2027-04-01 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| G5 | Toll run 3, PN-3020, 45,000 lb | 2027-04-05 | 2027-04-14 | 12 |   |   |   |   |   |   |   |   |   |   |   |
| G6 | SHIP May order to Two Mesas, 45,000 lb | 2027-05-03 | 2027-05-03 | 0 |   |   |   |   |   |   |   |   |   |   |   |

… (26 more rows and more columns in the original file)

**Sheet: Resources**

| Who and what is tied up, day by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each cell counts the steps using that resource on that day. Blue = in use. Red = more steps than the resource can carry, or use inside a blackout. Grey = closed or not available. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Resource | Limit | Most in use on one day | Check | Note | 2026-11-23 |   |   |   |   | 2026-11-30 |   |   |   |   | 2026-12-07 |
|   |   |   |   |   | 46349 | 46350 | 46351 | 46352 | 46353 | 46356 | 46357 | 46358 | 46359 | 46360 | 46363 |
| Line 7, product, test or cleaning on the line | 1 | 1 | OK | IQ, calibration and control changes share the line on Dec 7 to 17 and are not counted | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Process steam | 1 | 1 | OK | Not available Dec 18 to 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Temperature logger runs (two sets in January and from March) | 1 | 1 | OK | One run a day. The second set is downloaded and verified meanwhile | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Micro lab, surrogate bench | 1 | 1 | OK | One campaign at a time, until final counts | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Writer 1, protocols and reports | 1 | 1 | OK | Field work overlaps writing, as agreed in the planning inputs | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| Writer 2, protocols and reports | 1 | 1 | OK |   | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| Sanitation crew, teardown | 1 | 1 | OK | 3 wd notice each time | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Fixed windows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Window |   |   | Check | Detail |   |   |   |   |   |   |   |   |   |   |   |
| Calibration visit Dec 15 to 17 |   |   | OK | Starts the day after IQ closes. No spare day |   |   |   |   |   |   |   |   |   |   |   |
| Inoculated product used within 14 calendar days |   |   | OK | Released Jan 12, use by Jan 26, last run Jan 21 |   |   |   |   |   |   |   |   |   |   |   |
| Cumbre has the signed report 10 business days ahead |   |   | OK | 14 Cumbre business days between receipt and shipment |   |   |   |   |   |   |   |   |   |   |   |
| Extension signed by Dec 18 |   |   | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| No pecans on Line 7 before PO 4471-A ships |   |   | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Toll minimum of 40,000 lb a month |   |   | OK | 45,000 lb in each of February, March and April |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: What if**

| What moves the dates |   |   |   |   |
|---|---|---|---|---|
| Each case is worked from the durations in the planning inputs. Blue cells can be changed. |   |   |   |   |
| 1. The December calibration visit is missed |   |   |   |   |
| Transmitters arrive late or IQ overruns. OQ cannot start without certificates. Surrogate campaign 1 would expire, so it is restarted January 4. |   |   |   |   |
| Step | Working days | Start | Finish | Note |
| Calibration, next open visit | 3 | 2027-01-12 | 2027-01-14 | Jan 12 to 14 |
| OQ | 8 | 2027-01-15 | 2027-01-26 |   |
| PQ, 6 runs | 6 | 2027-01-27 | 2027-02-03 | Restarted campaign is released Jan 22 and good to Feb 5 |
| Surrogate counts | 3 | 2027-02-04 | 2027-02-08 |   |
| PQ report | 5 | 2027-02-09 | 2027-02-15 |   |
| PCQI review and release | 3 | 2027-02-16 | 2027-02-18 |   |
| Report received by Cumbre | 1 | 2027-02-19 | 2027-02-19 |   |
| Cumbre review | 10 | 2027-02-22 | 2027-03-05 | 10 business days from the day after receipt |
| Earliest shipment to Cumbre | 1 | 2027-03-08 | 2027-03-08 |   |
| Calendar days late against March 1 |   |   | 7 |   |
| Late fee at 2% of the PO per day |   |   | 0.14 |   |
| Shelf slot (lost if more than 7 days late) |   |   | Kept |   |
| 2. One chile product fails its surrogate counts |   |   |   |   |
| Known January 26. A new campaign is needed for that product. The other chile group is reported on its own and still ships March 1. |   |   |   |   |
| Step | Working days | Start | Finish | Note |
| New surrogate campaign | 15 | 2027-01-27 | 2027-02-16 | One product |
| PQ, 3 runs | 3 | 2027-02-17 | 2027-02-19 |   |
| Surrogate counts | 3 | 2027-02-22 | 2027-02-24 |   |
| PQ report | 5 | 2027-02-25 | 2027-03-03 |   |
| PCQI review and release | 3 | 2027-03-04 | 2027-03-08 |   |
| Report received by Cumbre | 1 | 2027-03-09 | 2027-03-09 |   |
| Cumbre review | 10 | 2027-03-10 | 2027-03-23 | 10 business days from the day after receipt |
| Earliest shipment to Cumbre | 1 | 2027-03-24 | 2027-03-24 |   |
| Calendar days late against March 1 |   |   | 23 |   |
| Late fee at 2% of the PO per day |   |   | 0.46 |   |
| Shelf slot (lost if more than 7 days late) |   |   | Lost |   |
| 3. Release waits for the corporate Part 11 package |   |   |   |   |
| Corporate IT needs 30 wd after OQ and says no kill step record counts until it is signed. |   |   |   |   |
| Step | Working days | Start | Finish | Note |
| Part 11 package | 30 | 2027-01-14 | 2027-02-24 | From configuration freeze at end of OQ |
| Report received by Cumbre | 1 | 2027-02-25 | 2027-02-25 |   |
| Cumbre review | 10 | 2027-02-26 | 2027-03-11 | 10 business days from the day after receipt |
| Earliest shipment to Cumbre | 1 | 2027-03-12 | 2027-03-12 |   |
| Calendar days late against March 1 |   |   | 11 |   |
| Late fee at 2% of the PO per day |   |   | 0.22 |   |
| Shelf slot (lost if more than 7 days late) |   |   | Lost |   |
| 4. Pecan Salmonella challenge is ordered November 30, with the heat resistance work |   |   |   |   |
| Spends \$41,000 before the January data show whether it is needed, and before the recipe is set. |   |   |   |   |
| Step | Working days | Start | Finish | Note |
| Salmonella challenge | 60 | 2026-12-01 | 2027-03-03 |   |
| Pecan PQ report | 5 | 2027-03-10 | 2027-03-16 |   |
| PCQI review and release | 3 | 2027-03-17 | 2027-03-19 |   |
| Routine switching begins | 1 | 2027-03-25 | 2027-03-25 | Also needs the changeover report |
| 5. The January data show the surrogate is suitable for pecans after all |   |   |   |   |
| Surrogate runs replace the \$41,000 challenge. The current data make this unlikely. |   |   |   |   |
| Step | Working days | Start | Finish | Note |
| Surrogate campaign, PN-3040 | 15 | 2027-02-08 | 2027-02-26 | Timed so product is in date for the March runs |
| PQ, 3 runs | 3 | 2027-03-05 | 2027-03-09 | As base plan |
| Surrogate counts | 3 | 2027-03-10 | 2027-03-12 |   |
| PQ report | 5 | 2027-03-15 | 2027-03-19 |   |
| PCQI review and release | 3 | 2027-03-22 | 2027-03-24 |   |
| Routine switching begins | 1 | 2027-03-25 | 2027-03-25 | Also needs the changeover report |

**Sheet: Calendar**

| Calendar used by every date in this workbook |   |   |   |
|---|---|---|---|
| Working days are Monday to Friday. Add a closed day to the first list and all dates move. MLK Day and Presidents Day are working days at the plant. |   |   |   |
| Plant and labs closed | Why | Also closed at Cumbre (assumed) | Why |
| 2026-11-26 | Thanksgiving | 2026-11-26 | As plant |
| 2026-11-27 | Thanksgiving | 2026-11-27 | As plant |
| 2026-12-24 | Year-end shutdown | 2026-12-24 | As plant |
| 2026-12-25 | Year-end shutdown | 2026-12-25 | As plant |
| 2026-12-26 | Year-end shutdown | 2026-12-26 | As plant |
| 2026-12-27 | Year-end shutdown | 2026-12-27 | As plant |
| 2026-12-28 | Year-end shutdown | 2026-12-28 | As plant |
| 2026-12-29 | Year-end shutdown | 2026-12-29 | As plant |
| 2026-12-30 | Year-end shutdown | 2026-12-30 | As plant |
| 2026-12-31 | Year-end shutdown | 2026-12-31 | As plant |
| 2027-01-01 | Year-end shutdown | 2027-01-01 | As plant |
|   |   | 2027-02-15 | Presidents Day |
| Other fixed dates |   |   |   |
| Dec 15 to 17, 2026 | Southwest Metrology on site. Next open visit Jan 12 to 14, 2027 |   |   |
| Dec 18 to 23, 2026 | No process steam in Building 4 (boiler B-2 inspection). Steam is back Jan 4, 2027 |   |   |
| Dec 18, 2026 | Last day to sign the Franklin Mountain extension |   |   |
| Jan 8, 2027 | Calibration lapses on our own logger set unless it is renewed first |   |   |
