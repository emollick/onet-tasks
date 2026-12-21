# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DC-4710-01\_RevA\_Structural\_Design\_Criteria.docx

[Open the file](output/DC-4710-01_RevA_Structural_Design_Criteria.docx) · Word document, 240 KB

**Medical Equipment Rack, LH Aft Cabin, AW139** P/N 4710-100

DC-4710-01, Revision A. Customer: San Gorgonio Air Rescue (SGAR), purchase order SG-26-0318

|                               | **Name**    | **Signature** | **Date** |
|-------------------------------|-------------|---------------|----------|
| Prepared, Project Engineer    | A. Patel    |               |          |
| Checked, Structures           | L. Dunn     |               |          |
| Approved, Engineering Manager | K. Marshall |               |          |

| **Rev** | **Change**                                                    | **Release date** |
|---------|---------------------------------------------------------------|------------------|
| A       | First release. Supported by loads workbook DC-4710-01L Rev A. | On approval      |

#### Summary

This document fixes the loads, factors, limits and test methods for the 4710 rack. The rack stands on four floor hardpoints and carries three mission fits. The main results are below; the sections give the detail.

| **Question**                             | **Answer**                                                                                                                                                                                                                                     | **Section** |
|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **Design weights**                       | Adult critical care (A) 183 lb, balloon pump (B) 219 lb, neonatal (C) 204 lb. All are under the SGAR limit of 230 lb.                                                                                                                          | 4           |
| **What sets the design?**                | Configuration B at 16 g forward. The aft inboard hardpoint reaches 0.88 of its strength. Our limit at this stage is 0.90.                                                                                                                      | 8           |
| **How heavy can the rack be?**           | **225 lb** installed, with the CG limits in Table 9-1. This is 5 lb below the SGAR limit, because the floor runs out first.                                                                                                                    | 9           |
| **How heavy can the rack structure be?** | **51.9 lb on an estimate**, 5.9 lb more than today's 46 lb, or **59.7 lb on the scale**.                                                                                                                                                       | 9.2         |
| **Will 5,000 lb actuators do?**          | **Not downward.** The floor fitting test needs 5,825 lb, so two actuators must share it. Forward needs 4,660 lb, which one actuator reaches with no useful room. All other directions are well inside.                                         | 16.3        |
| **What is still open?**                  | **The vibration frequency rule cannot be met.** The rule asks for 28.9 Hz. A perfectly rigid rack on this floor would reach at most 28.7 Hz in Configuration B. Structures must decide how to proceed before the frame is sized for stiffness. | 11.1        |

#### 1. Scope and description

The 4710 rack holds the fixed medical equipment in the aft left cabin of the SGAR AW139 air ambulances. It is 34 in long, 17 in deep and 44 in high. It stands on the four LH aft hardpoints of the Rubidoux AMF-2200 floor and touches nothing else. Two flight racks and one spare are on order.

| **Configuration** | **Mission**            | **Equipment that changes**                                           |
|-------------------|------------------------|----------------------------------------------------------------------|
| A                 | Adult critical care    | Adult ventilator (06), infusion pumps (08), blood/fluid cooler (12)  |
| B                 | Balloon pump transfer  | As A, with the balloon pump console (13) in place of the cooler      |
| C                 | Neonatal and pediatric | Neonatal ventilator (07), syringe pumps (09), nitric oxide unit (14) |

The planned construction is a riveted 2024-T3 frame with machined 7075-T7351 feet and corner fittings, and glass/phenolic honeycomb shelves, back panel and doors. Doors cover bays 2B and 2C only.

These criteria cover the rack, the mounts for every item in it, and its attachment to the floor. They do not cover the strength of the medical devices themselves or the electrical and EMI requirements, which are handled in the avionics package under SGAR-ER-011.

#### 2. Reference documents and certification basis

| **Document**              | **Title or use**                                                         |
|---------------------------|--------------------------------------------------------------------------|
| SGAR-ER-026 Rev B         | Customer requirement, 22 May 2026                                        |
| 4710 Equipment List Rev C | Weights and CG positions, 5 June 2026                                    |
| 4710-LAY-01 Rev B         | General layout, 4 June 2026 (preliminary)                                |
| ICD-2200-04 Rev C         | Floor hardpoint geometry, strength and load method; backed by TR-2200-11 |
| EP-210 Rev F              | Rubidoux practice for structural design criteria                         |
| TR-0150                   | Composite panel allowables                                               |
| MMPDS, RTCA DO-160G       | Metal design values; environmental test methods                          |
| DC-4710-01L Rev A         | Loads workbook behind this document (internal)                           |

**Certification basis.** 14 CFR part 29 as applied in the AW139 type certificate, including 29.561 at the 16 g forward level. Rubidoux will hold the supplemental type certificate. The sections used are 29.301, .303, .305, .307, .337, .561, .603, .609, .613, .625, .853 and .1359.

**Which part of 29.561 applies.** The rack and its contents are items of mass inside the cabin that could injure an occupant, so 29.561(b)(3) applies. The lower factors in 29.561(c) are for masses above or behind the occupied compartment, such as engines and transmissions, and are not used.

#### 3. Axes and sign convention

The origin is the forward face, the back (outboard) face and the floor surface. **X is positive aft, Y is positive inboard (toward the aisle), Z is positive up.** A load named "forward" acts forward on the equipment: the equipment tries to move forward. Vertical load on a hardpoint is tension (+) when the foot pulls up on the floor and compression (-) when it pushes down. Dimensions are in inches and loads in pounds.

(picture)

Figure 3-1. Axes, feet and design CG positions. F1 to F4 stand on H1 to H4.

#### 4. Design weights and CG

Growth is added item by item: none on weighed items (W) and placarded contents (P), 5% on vendor data (V), 15% on estimates (E). The configuration total is then rounded up to the next pound. Loads in this document are shown to the nearest pound.

Table 4-1. Item design weights

| **Item** | **Description**                                              | **Listed** | **Basis** | **Growth** | **Design wt, lb** | **X** | **Y** | **Z** | **Config** |
|----------|--------------------------------------------------------------|------------|-----------|------------|-------------------|-------|-------|-------|------------|
| 01       | Rack structure, frame/shelves/doors                          | 46 lb      | E         | 15%        | **52.90**         | 17.0  | 8.2   | 20.5  | A B C      |
| 02       | Electrical distribution panel and harness                    | 6.5 lb     | E         | 15%        | **7.48**          | 6.0   | 5.0   | 41.5  | A B C      |
| 03       | Medical gas outlet panel, manifold, hoses                    | 4.2 lb     | V         | 5%         | **4.41**          | 28.0  | 4.5   | 41.5  | A B C      |
| 04       | Soft goods pouch, top, placarded max contents                | 4 lb       | P         | 0%         | **4.00**          | 17.0  | 8.5   | 41.5  | A B C      |
| 05       | Monitor/defibrillator, transport, w/ battery and mount plate | 6.12 kg    | W         | 0%         | **13.49**         | 19.5  | 11.0  | 34.0  | A B C      |
| 06       | Ventilator, adult/ped transport, w/ battery                  | 6.8 kg     | W         | 0%         | **14.99**         | 7.5   | 10.0  | 33.5  | A B        |
| 07       | Ventilator, neonatal transport, w/ heated humidifier         | 18.3 lb    | W         | 0%         | **18.30**         | 7.5   | 10.0  | 33.5  | C          |
| 08       | Infusion pumps, 3-channel, on common pole clamp              | 10.6 lb    | W         | 0%         | **10.60**         | 29.0  | 10.5  | 33.5  | A B        |
| 09       | Syringe pumps, stack of 4, on common pole clamp              | 12.1 lb    | W         | 0%         | **12.10**         | 29.0  | 10.5  | 33.5  | C          |
| 10       | Drawer 1 (airway), slide + placarded max contents            | 10 lb      | P         | 0%         | **10.00**         | 9.0   | 9.0   | 25.5  | A B C      |
| 11       | Drawer 2 (meds/IV), slide + placarded max contents           | 12 lb      | P         | 0%         | **12.00**         | 25.0  | 9.0   | 25.5  | A B C      |
| 12       | Blood/fluid cooler, packed                                   | 13.2 lb    | W         | 0%         | **13.20**         | 11.0  | 9.0   | 16.0  | A          |
| 13       | Balloon pump console, transport, w/ helium and battery       | 46.5 lb    | V         | 5%         | **48.83**         | 11.0  | 9.5   | 16.5  | B          |
| 14       | Nitric oxide delivery unit, w/ 2 small cylinders             | 27.9 lb    | V         | 5%         | **29.30**         | 11.0  | 9.5   | 16.0  | C          |
| 15       | Suction unit, w/ canister (full)                             | 8.2 lb     | V         | 5%         | **8.61**          | 27.5  | 10.5  | 18.5  | A B C      |
| 16       | Inverter/battery charger, 28 VDC to 115 VAC                  | 10.9 lb    | V         | 5%         | **11.45**         | 27.5  | 7.0   | 12.0  | A B C      |
| 17       | Oxygen cylinder no. 1, full, w/ regulator                    | 9.7 lb     | W         | 0%         | **9.70**          | 15.5  | 12.0  | 6.0   | A B C      |
| 18       | Oxygen cylinder no. 2, full, w/ regulator                    | 9.7 lb     | W         | 0%         | **9.70**          | 15.5  | 5.0   | 6.0   | A B C      |

Table 4-2. Configuration design weight and CG

| **Configuration** | **As listed, lb** | **With growth, lb** | **Design weight, lb** | **CG X, in** | **CG Y, in** | **CG Z, in** | **Below 230 lb by** |
|-------------------|-------------------|---------------------|-----------------------|--------------|--------------|--------------|---------------------|
| A                 | 173.5             | 182.52              | **183**               | 17.6         | 8.7          | 23.3         | 47 lb               |
| B                 | 206.8             | 218.15              | **219**               | 16.5         | 8.9          | 22.2         | 11 lb               |
| C                 | 193.0             | 203.43              | **204**               | 17.0         | 8.8          | 22.9         | 26 lb               |

Items 05 and 06 are listed in kilograms and were converted at 2.2046 lb/kg. Item 15 includes a full canister. Items 04, 10 and 11 are design limits: the placard on each must show the weight in Table 4-1.

#### 5. Load conditions

Table 5-1. Load factors, g

| **Direction of load**      | **Emergency landing, ultimate** | **Flight and ground, limit** | **Flight and ground, ultimate (x 1.5)** | **Design ultimate** |
|----------------------------|---------------------------------|------------------------------|-----------------------------------------|---------------------|
| Forward                    | 16.0                            | 1.0                          | 1.5                                     | **16.0**            |
| Aft                        | 1.5                             | 1.0                          | 1.5                                     | **1.5**             |
| Inboard and outboard, each | 8.0                             | 1.0                          | 1.5                                     | **8.0**             |
| Up                         | 4.0                             | 1.0                          | 1.5                                     | **4.0**             |
| Down                       | 20.0                            | 3.5                          | 5.25                                    | **20.0**            |

- Apply each direction alone, at the CG. Do not add 1 g weight to the other conditions.

- Emergency landing factors are ultimate already. Do not multiply them by 1.5.

- Emergency landing governs strength in every direction (aft is equal). The limit loads still govern permanent set, clearance and working of doors and latches.

#### 6. Factors

| **Factor**                          | **Value** | **Applies to**                                                                                                                             |
|-------------------------------------|-----------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Factor of safety                    | 1.5       | Flight, ground and hand limit loads, to get ultimate                                                                                       |
| Fitting factor, fixed               | 1.15      | Permanently installed fittings and their fasteners: items 02, 03 and 16, frame corner fittings, door hinges                                |
| Fitting factor, released in service | 1.33      | The four floor feet and every quick-release plate, pole clamp, cradle, slide, latch and strap: items 04 to 15, 17 and 18, and door latches |
| No fitting factor                   | 1.00      | Frame, shelves and panels away from fittings                                                                                               |

- 1.33 is used in place of 1.15. Never multiply the two.

- The factor applies to the whole attachment: the fitting, its fasteners, and bearing on the joined parts.

- Avoid castings and free-fit bearings in the load path. If one is needed, agree the special factor with Structures first.

- Write margins of safety against factored ultimate load. They must be zero or positive.

#### 7. Item attachment loads

Design each mount to the loads in Table 7-1. They are ultimate, **already include the fitting factor**, and act at the item CG in Table 4-1. The mount must also carry the moment from the CG to the mount. These are also the item static test loads.

Table 7-1. Ultimate attachment loads, lb, fitting factor included

| **Item** | **Description**       | **Bay** | **Attachment**               | **Factor** | **Fwd** | **Aft** | **Inbd** | **Outbd** | **Up** | **Down** |
|----------|-----------------------|---------|------------------------------|------------|---------|---------|----------|-----------|--------|----------|
| 02       | Electrical panel      | 5A      | 4x screws to frame           | 1.15       | 138     | 13      | 69       | 69        | 34     | 172      |
| 03       | Medical gas panel     | 5C      | 4x screws to frame           | 1.15       | 81      | 8       | 41       | 41        | 20     | 101      |
| 04       | Soft goods pouch      | 5B      | Strap and snap hooks         | 1.33       | 85      | 8       | 43       | 43        | 21     | 106      |
| 05       | Monitor/defibrillator | 4B      | Quick-release plate          | 1.33       | 287     | 27      | 144      | 144       | 72     | 359      |
| 06       | Ventilator, adult     | 4A      | Quick-release plate          | 1.33       | 319     | 30      | 160      | 160       | 80     | 399      |
| 07       | Ventilator, neonatal  | 4A      | Quick-release plate          | 1.33       | 389     | 37      | 195      | 195       | 97     | 487      |
| 08       | Infusion pumps        | 4C      | Pole clamp                   | 1.33       | 226     | 21      | 113      | 113       | 56     | 282      |
| 09       | Syringe pumps         | 4C      | Pole clamp                   | 1.33       | 257     | 24      | 129      | 129       | 64     | 322      |
| 10       | Drawer 1              | 3A      | Slides and paddle latch      | 1.33       | 213     | 20      | 106      | 106       | 53     | 266      |
| 11       | Drawer 2              | 3B      | Slides and paddle latch      | 1.33       | 255     | 24      | 128      | 128       | 64     | 319      |
| 12       | Blood/fluid cooler    | 2A      | Bay latch bar                | 1.33       | 281     | 26      | 140      | 140       | 70     | 351      |
| 13       | Balloon pump console  | 2A      | Roll-in rails and latch bar  | 1.33       | 1,039   | 97      | 519      | 519       | 260    | 1,299    |
| 14       | Nitric oxide unit     | 2A      | Bay latch bar                | 1.33       | 623     | 58      | 312      | 312       | 156    | 779      |
| 15       | Suction unit          | 2C      | Quick-release plate          | 1.33       | 183     | 17      | 92       | 92        | 46     | 229      |
| 16       | Inverter/charger      | 2B      | 4x bolts to shelf            | 1.15       | 211     | 20      | 105      | 105       | 53     | 263      |
| 17       | Oxygen cylinder 1     | 1A      | Cradle and over-center clamp | 1.33       | 206     | 19      | 103      | 103       | 52     | 258      |
| 18       | Oxygen cylinder 2     | 1B      | Cradle and over-center clamp | 1.33       | 206     | 19      | 103      | 103       | 52     | 258      |

Table 7-2. Mounts shared between configurations, lb: design to the heaviest user

| **Bay** | **Mount**                                | **Set by** | **Fwd** | **Aft** | **Inbd** | **Outbd** | **Up** | **Down** |
|---------|------------------------------------------|------------|---------|---------|----------|-----------|--------|----------|
| 4A      | Quick-release plate for items 06 and 07  | 07         | 389     | 37      | 195      | 195       | 97     | 487      |
| 4C      | Pole clamp for items 08 and 09           | 09         | 257     | 24      | 129      | 129       | 64     | 322      |
| 2A      | Bay 2A restraint for items 12, 13 and 14 | 13         | 1,039   | 97      | 519      | 519       | 260    | 1,299    |

Table 7-3. Ultimate loads on shelves, panels and frame away from fittings, lb, no fitting factor

| **Item** | **Fwd** | **Aft** | **Inbd** | **Outbd** | **Up** | **Down** | **Item** | **Fwd** | **Aft** | **Inbd** | **Outbd** | **Up** | **Down** |
|----------|---------|---------|----------|-----------|--------|----------|----------|---------|---------|----------|-----------|--------|----------|
| 01       | 846     | 79      | 423      | 423       | 212    | 1,058    | 10       | 160     | 15      | 80       | 80        | 40     | 200      |
| 02       | 120     | 11      | 60       | 60        | 30     | 150      | 11       | 192     | 18      | 96       | 96        | 48     | 240      |
| 03       | 71      | 7       | 35       | 35        | 18     | 88       | 12       | 211     | 20      | 106      | 106       | 53     | 264      |
| 04       | 64      | 6       | 32       | 32        | 16     | 80       | 13       | 781     | 73      | 391      | 391       | 195    | 977      |
| 05       | 216     | 20      | 108      | 108       | 54     | 270      | 14       | 469     | 44      | 234      | 234       | 117    | 586      |
| 06       | 240     | 22      | 120      | 120       | 60     | 300      | 15       | 138     | 13      | 69       | 69        | 34     | 172      |
| 07       | 293     | 27      | 146      | 146       | 73     | 366      | 16       | 183     | 17      | 92       | 92        | 46     | 229      |
| 08       | 170     | 16      | 85       | 85        | 42     | 212      | 17       | 155     | 15      | 78       | 78        | 39     | 194      |
| 09       | 194     | 18      | 97       | 97        | 48     | 242      | 18       | 155     | 15      | 78       | 78        | 39     | 194      |

Item 01 is the frame's own inertia. For flight and ground **limit** loads, use the Table 4-1 weight times 3.5 down and times 1.0 in every other direction, with no fitting factor.

##### Rules for the mounts

- Each item is held by its own mount, in all six directions. Take no credit for doors, foam, friction or a neighboring item.

- The oxygen cylinders lie fore and aft, so the 16 g load acts along them. Give each cradle a positive stop at both ends. Clamp friction alone is not accepted.

- All latches and slides are in the closed, flight position for inertia loads.

- No mount may release under any load in this document.

#### 8. Hardpoint loads

Loads are found by the method of ICD-2200-04, section 4: the rack is a rigid body on four equal hardpoints, at the design weight and CG of Table 4-2, with the 1.33 fitting factor included. No credit is taken for friction, the sidewall or weight holding the rack down.

**Hardpoint strength, ultimate:** tension 2,600 lb, shear 2,300 lb, compression 4,200 lb. With tension, utilization is the square root of (T / 2,600)² + (V / 2,300)². Compression is checked alone, and so is shear on a hardpoint in compression.

Table 8-1. Configuration A, 183 lb: ultimate load on each hardpoint, lb (N vertical, + tension; V shear)

| **Direction** | **F1 N** | **F1 V** | **F2 N** | **F2 V** | **F3 N** | **F3 V** | **F4 N** | **F4 V** | **Highest utilization** | **At** |
|---------------|----------|----------|----------|----------|----------|----------|----------|----------|-------------------------|--------|
| Forward       | −1,617   | 968      | −1,617   | 979      | +1,617   | 968      | +1,617   | 979      | **0.754**               | F4     |
| Aft           | +152     | 91       | +152     | 92       | −152     | 91       | −152     | 92       | **0.071**               | F2     |
| Inboard       | +1,617   | 471      | −1,617   | 471      | +1,617   | 503      | −1,617   | 503      | **0.659**               | F3     |
| Outboard      | −1,617   | 471      | +1,617   | 471      | −1,617   | 503      | +1,617   | 503      | **0.659**               | F4     |
| Up            | +227     | 0        | +240     | 0        | +246     | 0        | +260     | 0        | **0.100**               | F4     |
| Down          | −1,134   | 0        | −1,202   | 0        | −1,232   | 0        | −1,300   | 0        | **0.309**               | F4     |

Table 8-2. Configuration B, 219 lb: ultimate load on each hardpoint, lb (N vertical, + tension; V shear)

| **Direction** | **F1 N** | **F1 V** | **F2 N** | **F2 V** | **F3 N** | **F3 V** | **F4 N** | **F4 V** | **Highest utilization** | **At** |
|---------------|----------|----------|----------|----------|----------|----------|----------|----------|-------------------------|--------|
| Forward       | −1,846   | 1,153    | −1,846   | 1,177    | +1,846   | 1,153    | +1,846   | 1,177    | **0.875**               | F4     |
| Aft           | +173     | 108      | +173     | 110      | −173     | 108      | −173     | 110      | **0.082**               | F2     |
| Inboard       | +1,846   | 599      | −1,846   | 599      | +1,846   | 566      | −1,846   | 566      | **0.756**               | F1     |
| Outboard      | −1,846   | 599      | +1,846   | 599      | −1,846   | 566      | +1,846   | 566      | **0.756**               | F2     |
| Up            | +287     | 0        | +317     | 0        | +266     | 0        | +296     | 0        | **0.122**               | F2     |
| Down          | −1,435   | 0        | −1,583   | 0        | −1,330   | 0        | −1,478   | 0        | **0.377**               | F2     |

Table 8-3. Configuration C, 204 lb: ultimate load on each hardpoint, lb (N vertical, + tension; V shear)

| **Direction** | **F1 N** | **F1 V** | **F2 N** | **F2 V** | **F3 N** | **F3 V** | **F4 N** | **F4 V** | **Highest utilization** | **At** |
|---------------|----------|----------|----------|----------|----------|----------|----------|----------|-------------------------|--------|
| Forward       | −1,777   | 1,075    | −1,777   | 1,096    | +1,777   | 1,075    | +1,777   | 1,096    | **0.833**               | F4     |
| Aft           | +167     | 101      | +167     | 103      | −167     | 101      | −167     | 103      | **0.078**               | F2     |
| Inboard       | +1,777   | 544      | −1,777   | 544      | +1,777   | 542      | −1,777   | 542      | **0.723**               | F1     |
| Outboard      | −1,777   | 544      | +1,777   | 544      | −1,777   | 542      | +1,777   | 542      | **0.723**               | F2     |
| Up            | +259     | 0        | +285     | 0        | +258     | 0        | +283     | 0        | **0.109**               | F2     |
| Down          | −1,297   | 0        | −1,423   | 0        | −1,290   | 0        | −1,416   | 0        | **0.339**               | F2     |

**Result.** Configuration B governs in every direction. Its highest utilization is 0.875, forward, at F4. All three configurations are within the 0.90 limit.

**Worked check, Configuration B, forward, F4.** Load 219 x 16 x 1.33 = 4,660 lb. Tension 4,660 x 22.18 / (2 x 28) = 1,846 lb. The CG is 0.36 in inboard of the pattern center, so yaw adds a little to the equal share of 1,165 lb, giving V = 1,177 lb. Utilization = √((1,846/2,600)² + (1,177/2,300)²) = 0.875.

##### Design loads for the feet

Size the feet, studs and adjacent frame fittings to the 225 lb columns. They allow the structure to grow to its limit without redoing the feet. All are ultimate with 1.33 included.

Table 8-4. Foot design loads, lb. Vertical and shear act together

| **Feet** | **Case**                        | **Vertical at 219 lb** | **Shear at 219 lb** | **Vertical at 225 lb** | **Shear at 225 lb** | **Utilization at 225 lb** |
|----------|---------------------------------|------------------------|---------------------|------------------------|---------------------|---------------------------|
| F3, F4   | Forward: tension with shear     | +1,846                 | 1,177               | **+1,892**             | **1,209**           | 0.898                     |
| F1, F2   | Forward: compression with shear | −1,846                 | 1,177               | **−1,892**             | **1,209**           | 0.526                     |
| F3, F4   | Inboard or outboard             | ±1,846                 | 566                 | **±1,892**             | **582**             | 0.771                     |
| F1, F2   | Inboard or outboard             | ±1,846                 | 599                 | **±1,892**             | **615**             | 0.775                     |
| Any foot | Down                            | −1,583                 | 0                   | **−1,621**             | **0**               | 0.386                     |

- Each foot is a single load path. Use A-basis values (section 12).

- Each foot needs a flat bearing face at least 2.0 in in diameter, because the compression allowable was tested on that size. Download goes through the foot, not the stud.

- Keep the 0.03 in stud float so that the rack can be installed by hand.

- The latch handles need 4.0 in clear above the floor on the inboard side of H2 and H4. The layout shows the lowest shelf at Z = 3.0 in, so this clearance has to be designed in (item 6, section 17).

#### 9. Weight and CG limits

##### 9.1 Not-to-exceed weight

**The installed weight may not exceed 225 lb in any configuration.** This is the rack with its equipment and contents. The CG must stay inside X 16.0 to 18.0 in and Y 8.1 to 8.9 in, and no higher than Table 9-1. Any configuration inside these limits keeps every hardpoint at or below 0.90.

Table 9-1. Highest CG allowed

| **Installed weight, lb** | **190** | **200** | **204** | **210** | **215** | **219** | **222** | **225** |
|--------------------------|---------|---------|---------|---------|---------|---------|---------|---------|
| **CG Z limit, in**       | 28.17   | 26.29   | 25.58   | 24.56   | 23.74   | 23.11   | 22.65   | 22.19   |

For a weight between two columns, use the lower height.

(picture)

Figure 9-1. Weight and CG height limit, with the three configurations.

**Against the customer limit.** SGAR-ER-026 para 3.3 allows 230 lb. The floor limit of 225 lb is lower, so it applies. The full 230 lb would be usable only if the CG came down to 21.45 in; Configuration B is at 22.2 in.

##### 9.2 Weight left for the rack structure

Table 9-2. Rack structure (item 01), CG at Z = 20.5 in

| **How the weight is known**                                     | **Now, lb** | **Limit, lb** | **Room, lb** |
|-----------------------------------------------------------------|-------------|---------------|--------------|
| **Estimate, including a CAD weight (15% growth is then added)** | **46.0**    | **51.9**      | **5.9**      |
| Same, with the growth added                                     | 52.9        | **59.7**      | 6.8          |
| Weighed on a calibrated scale (no growth)                       | \-          | **59.7**      | \-           |

Compare a drawing or CAD weight with **51.9 lb**. Configuration B sets this figure. Configuration C on its own would allow 61.2 lb, and Configuration A more than that.

- **Height matters as much as weight.** If the structure CG rises from 20.5 in to 22.5 in, the estimate limit falls from 51.9 lb to 49.3 lb. At 24.5 in it is 45.8 lb, below today's estimate.

- **Keep added weight low,** for example in the feet. It loads the hardpoints less, but it still counts toward the 225 lb limit. If the final CG comes out lower, the limit can be reviewed in a later revision.

- **The room is shared.** Every design pound added to another Configuration B item comes off the structure.

- **The balloon pump is the figure to watch.** It carries 2.3 lb of growth because SGAR cannot release a unit for weighing until July. If it weighs the 46.5 lb on the data sheet, the structure limit rises to 53.9 lb.

#### 10. Hand loads

Hand loads are limit loads with a factor of safety of 1.5. Apply them alone, not with inertia loads. On fittings, also apply the fitting factor from section 6.

| **Where**                               | **Limit, lb** | **Ultimate, lb** | **Ultimate on fixed / released fitting, lb** | **How applied**                                    |
|-----------------------------------------|---------------|------------------|----------------------------------------------|----------------------------------------------------|
| Handholds, top frame, shelf front edges | 250           | 375              | 431 / 499                                    | Any direction a person can pull or lean, over 4 in |
| Doors and drawers, open, front edge     | 75            | 112.5            | 129 / 150                                    | Down, over 2 in                                    |
| Doors and drawers, closed, handle       | 50            | 75               | 86 / 100                                     | Outward                                            |
| Knobs, latches, small brackets          | 50            | 75               | 86 / 100                                     | Any direction                                      |

A 250 lb pull at the top corner uses 0.32 of the hardpoint, so hand loads do not govern the feet. They may govern the top frame, doors and drawers.

#### 11. Stiffness and deflection

##### 11.1 Natural frequency: requirement and open finding

**Requirement.** The main rotor has five blades and turns at 296 rpm, so blade passage is 24.7 Hz at 100% NR and 25.2 Hz at 102% NR. EP-210 asks for a first natural frequency at least 15% above the higher figure: **28.9 Hz**, for the loaded rack on its hardpoints, in every configuration.

**Finding.** This cannot be met on the AMF-2200 floor at the stiffness given in ICD-2200-04. The hardpoints flex (60,000 lb/in vertical, 45,000 lb/in in plane) and the rack rocks in and out on a 14 in base. Even a rack with no flexibility at all falls short in B and C as an upper bound, and in all three once the size of the items is counted:

Table 11-1. First frequency of a perfectly rigid rack, rocking in and out, Hz

| **Case**                                             | **A** | **B** | **C** | **Required** |
|------------------------------------------------------|-------|-------|-------|--------------|
| Upper bound: each item as a point mass               | 30.01 | 28.70 | 28.82 | 28.93        |
| With the size of each item estimated from the layout | 28.85 | 27.60 | 27.75 | 28.93        |

A real frame will be lower still. As an estimate, a frame that has 30 Hz on a rigid base would give about 20 Hz installed, and one of 60 Hz about 25 Hz, which is on blade passage. **Stiffening the frame in this range moves the rack toward the rotor frequency, not away from it.**

**What happens next.** EP-210 section 9.1 sends this to Structures before another placement is chosen, so this document does not choose one. The options to weigh are:

- place the first frequency below blade passage with an agreed margin, and cover the response by analysis and vibration test;

- raise the support stiffness, which means changing the floor interface, since SGAR-ER-026 para 3.1 rules out the sidewall and ceiling;

- lower the weight or CG. This alone is unlikely to be enough: A, the lightest fit, also falls just short once item sizes are counted.

**Until that decision, size the frame for strength, hand loads and deflection only. Do not add gauge to raise frequency:** it uses up the weight in section 9.2 and may make the response worse.

##### 11.2 Deflection

- **At limit load:** no contact with the sidewall trim or any adjacent structure, no permanent set, and all doors, drawers and latches still work.

- **At any certification load, including ultimate:** the rack and its contents move no more than 3.0 in forward or into the aisle, and nothing comes loose. The aisle leads to the left rear emergency exit. Permanent set is allowed at ultimate.

- **Share used by the floor:** hardpoint flexibility alone moves the top of the rack 0.09 in forward and 0.16 in sideward at ultimate. The rest of the 3.0 in is for the frame and the item mounts together.

#### 12. Materials and design values

| **Part**                   | **Planned material**                                          | **Design values**                                            | **Notes**                                                                                           |
|----------------------------|---------------------------------------------------------------|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Floor feet                 | 7075-T7351, machined                                          | MMPDS A-basis                                                | Single load path. Use the grain direction of the load. Isolate from the stainless floor receptacle. |
| Corner fittings            | 7075-T7351, machined                                          | MMPDS A-basis, or B-basis where redundancy is shown          | Fitting factor 1.15                                                                                 |
| Frame sheet and channels   | 2024-T3                                                       | MMPDS B-basis where load can redistribute, otherwise A-basis | Riveted                                                                                             |
| Shelves, back panel, doors | Glass/phenolic skins on Nomex honeycomb, 0.50 in, Tedlar face | TR-0150 B-basis, hot/wet at 160 F                            | Check inserts and edges as fittings                                                                 |
| Drawers                    | 5052 aluminum                                                 | MMPDS, basis as for the frame                                | Polycarbonate bezel takes no structural credit                                                      |

- **Temperature.** Cabin soak reaches 70 C (158 F). Reduce metal properties for that temperature. The 160 F panel data covers it by only 2 F, so check the local temperature in bay 2B, where the inverter sits behind a closed door.

- **Protection.** Anodize, or conversion coat and prime, all aluminum. Isolate it from carbon and stainless.

- **Fasteners.** Use a locking feature on every threaded fastener. No tapped threads in aluminum without inserts.

- **Service life.** The rack is for 10 years at about 900 flight hours and 400 mission changes a year: 9,000 flight hours and 4,000 release cycles on each foot. Fatigue of the feet must be addressed, since each is a single load path. The load spectrum is to be agreed (item 8, section 17).

#### 13. Flammability

| **Part**                                                                                                       | **Rule**     | **Test**             | **Pass limits**                  |
|----------------------------------------------------------------------------------------------------------------|--------------|----------------------|----------------------------------|
| Shelves, back panel and doors, as built-up panels; drawer bezels (polycarbonate)                               | 29.853(a)(1) | Vertical, 60 s flame | Burn 6 in, flame 15 s, drips 3 s |
| Top pouch (coated nylon); foam in bay 2A and cylinder cradles; door edge trim (silicone); conduit and sleeving | 29.853(a)(2) | Vertical, 12 s flame | Burn 8 in, flame 15 s, drips 5 s |
| Straps and tiedowns; other elastomeric parts                                                                   | 29.853(a)(3) | Horizontal           | 2.5 in per minute                |
| Other non-metallic parts, unless small and accepted as not contributing                                        | 29.853(a)(4) | Horizontal           | 4 in per minute                  |
| Wire, MIL-spec 22759                                                                                           | 29.1359(c)   | 60 degree            | Self-extinguishing               |
| Aluminum parts                                                                                                 | \-           | None needed          | \-                               |

Test the panels in the production build, with the Tedlar face and adhesive. The silicone trim is elastomeric but is also edge covering, which 29.853(a)(2) names, so the stricter vertical test is used. The drawer bezel is treated as part of a stowage compartment, so it takes the 60 s test. Choose the polycarbonate grade with that in mind.

#### 14. Environment

These RTCA DO-160G categories from SGAR-ER-026 section 5 apply to the installed rack and to items 02 and 16. The medical devices are outside this table. Electrical and EMI sections 16 to 21 and 25 are outside these criteria.

| **Section** | **Test**                           | **Category** | **Design note**                      |
|-------------|------------------------------------|--------------|--------------------------------------|
| 4           | Temperature and altitude           | B1           | To 25,000 ft; cabin soak 70 C        |

… (the rest is in the original file)

## DC-4710-01L\_RevA\_Loads\_Workbook.xlsx

[Open the file](output/DC-4710-01L_RevA_Loads_Workbook.xlsx) · Excel workbook, 257 KB

**Sheet: Cover**

| DC-4710-01L  Rev A |   |   |
|---|---|---|
| Loads workbook, P/N 4710-100 medical equipment rack, LH aft cabin, AW139 |   |   |
| Rubidoux Aeromedical, Inc.   Supports DC-4710-01 Rev A. Internal document, not for customer distribution (EP-210 s.12). |   |   |
| Main results |   |   |
| Result | Value | Where |
| Design weight A / B / C, lb | 183 / 219 / 204 | Weights |
| Highest hardpoint utilization | 0.8753 | HP\_Summary: Configuration B, 16 g forward, foot F4 |
| Not-to-exceed weight, lb | 225 | StructureLimit, CG\_Limits |
| Structure limit, estimate, lb | 51.9 | StructureLimit: figure to compare with a drawing or CAD estimate |
| Structure limit, weighed, lb | 59.7 | StructureLimit: figure to compare with a scale weight |
| Required first frequency, Hz | 28.934 | Frequency |
| Best possible, Config B, Hz | 28.6951 | Frequency: rigid rack, upper bound. Below the requirement, open with Structures |
| Largest fitting test load, lb | 5825.4 | StaticTests: down, Configuration B |
| Arithmetic checks not OK | 0 | Checks: should be 0 |
| Sheets |   |   |
| Inputs | Factors, allowables, geometry, load conditions |   |
| Weights | Item weights, growth, configuration totals and CG |   |
| ItemLoads | Attachment loads by item and direction; shared mounts; loads without fitting factor; limit loads |   |
| Hardpoints | All 72 foot loads |   |
| HP\_Summary | Highest utilization; foot design loads |   |
| StructureLimit | Structure weight scan and not-to-exceed weight |   |
| CG\_Limits | CG height limit against weight |   |
| Frequency | Blade passage requirement and rigid rack frequency |   |
| StaticTests | Rack test loads and actuator check |   |
| Hand\_Deflection | Hand loads; floor spring movement |   |
| Checks | Balance and limit checks |   |
| To rerun |   |   |
| When a weight changes, edit only As recorded, Unit, Basis and CG on Weights (pale yellow). Change Basis to W when an item has been weighed; its growth drops to zero. |   |   |
| Then read Checks first, StructureLimit and CG\_Limits next. |   |   |
| Sources |   |   |
| Equipment List 4710-100 Rev C, 5 June 2026 |   |   |
| 4710-LAY-01 Rev B, 4 June 2026 |   |   |
| ICD-2200-04 Rev C, 17 March 2025 |   |   |
| SGAR-ER-026 Rev B, 22 May 2026 |   |   |
| Regulatory extracts, 14 CFR part 29, compiled 14 January 2026 |   |   |
| EP-210 Rev F, 6 October 2025 |   |   |
| C. Stewart e-mail, 5 June 2026 |   |   |
| Prepared | Checked, Structures | Approved |
| A. Patel     date: | L. Dunn     date: | K. Marshall     date: |

**Sheet: Inputs**

| Inputs and load conditions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pale yellow cells are inputs, blue text. Everything else in the workbook is a formula. |   |   |   |   |   |   |   |   |
| 1. Constants and factors |   |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source |   |   |   |   |   |
| Pounds per kilogram | 2.2046 | lb/kg | EP-210 s.4 |   |   |   |   |   |
| Factor of safety, limit to ultimate | 1.5 | - | 14 CFR 29.303 |   |   |   |   |   |
| Fitting factor, permanently installed | 1.15 | - | EP-210 s.6.1, 14 CFR 29.625(a) |   |   |   |   |   |
| Fitting factor, released in service | 1.33 | - | EP-210 s.6.2 (in place of 1.15) |   |   |   |   |   |
| Growth, basis W (weighed) | 0 | - | EP-210 s.4 |   |   |   |   |   |
| Growth, basis P (placarded maximum) | 0 | - | EP-210 s.4 |   |   |   |   |   |
| Growth, basis V (vendor data) | 0.05 | - | EP-210 s.4 |   |   |   |   |   |
| Growth, basis E (estimate) | 0.15 | - | EP-210 s.4 |   |   |   |   |   |
| Maximum hardpoint utilization at release | 0.9 | - | EP-210 s.7.2 |   |   |   |   |   |
| Customer weight limit, any mission | 230 | lb | SGAR-ER-026 Rev B para 3.3 |   |   |   |   |   |
| Hardpoint tension allowable, ultimate | 2600 | lb | ICD-2200-04 Rev C s.3 |   |   |   |   |   |
| Hardpoint shear allowable, ultimate | 2300 | lb | ICD-2200-04 Rev C s.3 |   |   |   |   |   |
| Hardpoint compression allowable, ultimate | 4200 | lb | ICD-2200-04 Rev C s.3, on a 2.0 in diameter foot |   |   |   |   |   |
| Pattern center X | 17 | in | Layout Rev B: first foot 3.00 in aft of face, pitch 28.00 |   |   |   |   |   |
| Pattern center Y | 8.5 | in | Layout Rev B: first foot 1.50 in inboard of back, pitch 14.00 |   |   |   |   |   |
| Half pitch, fore and aft | 14 | in | ICD-2200-04 s.2 (28.00 / 2) |   |   |   |   |   |
| Half pitch, inboard and outboard | 7 | in | ICD-2200-04 s.2 (14.00 / 2) |   |   |   |   |   |
| Hardpoint stiffness, vertical | 60000 | lb/in | ICD-2200-04 s.5, each hardpoint |   |   |   |   |   |
| Hardpoint stiffness, in plane | 45000 | lb/in | ICD-2200-04 s.5, each hardpoint |   |   |   |   |   |
| Rack overall height | 44 | in | SGAR-ER-026 para 3.2 |   |   |   |   |   |
| Main rotor speed, 100% NR | 296 | rpm | SGAR-ER-026 para 5.2 |   |   |   |   |   |
| Main rotor blades | 5 | - | SGAR-ER-026 para 5.2 |   |   |   |   |   |
| Highest normal rotor speed | 1.02 | x NR | SGAR-ER-026 para 5.2 (takeoff and landing) |   |   |   |   |   |
| Frequency margin over blade passage | 1.15 | - | EP-210 s.9.1 |   |   |   |   |   |
| Acceleration of gravity | 386.09 | in/s2 | Standard |   |   |   |   |   |
| Test actuator capacity, each | 5000 | lb | C. Stewart e-mail, 5 June 2026 |   |   |   |   |   |
| Test load tolerance, high side | 0.05 | - | EP-210 s.11.5 (+5% / -0%) |   |   |   |   |   |
| 2. Load conditions (each direction alone, at the CG, no 1 g weight added: EP-210 s.5.3) |   |   |   |   |   |   |   |   |
| Inertia load acts | x (aft +) | y (inbd +) | z (up +) | Emergency landing, ultimate g | Flight and ground, limit g | Flight and ground, ultimate g | Design ultimate g | Source |
| Forward | -1 | 0 | 0 | 16 | 1 | 1.5 | 16 | 29.561(b)(3)(ii); EP-210 s.5.2 |
| Aft | 1 | 0 | 0 | 1.5 | 1 | 1.5 | 1.5 | 29.561(b)(3)(v); EP-210 s.5.2. The two conditions are equal |
| Inboard | 0 | 1 | 0 | 8 | 1 | 1.5 | 8 | 29.561(b)(3)(iii); EP-210 s.5.2 |
| Outboard | 0 | -1 | 0 | 8 | 1 | 1.5 | 8 | 29.561(b)(3)(iii); EP-210 s.5.2 |
| Up | 0 | 0 | 1 | 4 | 1 | 1.5 | 4 | 29.561(b)(3)(i); 29.337 negative limit -1.0 |
| Down | 0 | 0 | -1 | 20 | 3.5 | 5.25 | 20 | 29.561(b)(3)(iv); 29.337 positive limit 3.5 |
| 3. Feet and hardpoints |   |   |   |   |   |   |   |   |
| Foot / hardpoint | X, in | Y, in | x from center | y from center | Location |   |   |   |
| F1 | 3 | 1.5 | -14 | -7 | Forward outboard |   |   |   |
| F2 | 3 | 15.5 | -14 | 7 | Forward inboard |   |   |   |
| F3 | 31 | 1.5 | 14 | -7 | Aft outboard |   |   |   |
| F4 | 31 | 15.5 | 14 | 7 | Aft inboard |   |   |   |
| Sum of (x² + y²) over the four | 980 |   |   |   |   |   |   |   |

**Sheet: Weights**

| Design weights and CG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As recorded values from Equipment List Rev C. Growth by basis, item by item, then totals (EP-210 s.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Bay | A | B | C | As recorded | Unit | Basis | Weight, lb | Growth | Grown weight, lb | X, in | Y, in | Z, in | Attachment |
| 01 | Rack structure, frame/shelves/doors (4710-101) | - | 1 | 1 | 1 | 46 | lb | E | 46 | 0.15 | 52.9 | 17 | 8.2 | 20.5 | Four floor feet |
| 02 | Electrical distribution panel and harness (4710-301) | 5A | 1 | 1 | 1 | 6.5 | lb | E | 6.5 | 0.15 | 7.475 | 6 | 5 | 41.5 | 4x screws to frame |
| 03 | Medical gas outlet panel, manifold, hoses (4710-401) | 5C | 1 | 1 | 1 | 4.2 | lb | V | 4.2 | 0.05 | 4.41 | 28 | 4.5 | 41.5 | 4x screws to frame |
| 04 | Soft goods pouch, top, placarded max contents | 5B | 1 | 1 | 1 | 4 | lb | P | 4 | 0 | 4 | 17 | 8.5 | 41.5 | Strap and snap hooks |
| 05 | Monitor/defibrillator, transport, w/ battery and mount plate | 4B | 1 | 1 | 1 | 6.12 | kg | W | 13.4922 | 0 | 13.4922 | 19.5 | 11 | 34 | Quick-release plate |
| 06 | Ventilator, adult/ped transport, w/ battery | 4A | 1 | 1 | 0 | 6.8 | kg | W | 14.9913 | 0 | 14.9913 | 7.5 | 10 | 33.5 | Quick-release plate |
| 07 | Ventilator, neonatal transport, w/ heated humidifier | 4A | 0 | 0 | 1 | 18.3 | lb | W | 18.3 | 0 | 18.3 | 7.5 | 10 | 33.5 | Quick-release plate |
| 08 | Infusion pumps, 3-channel, on common pole clamp | 4C | 1 | 1 | 0 | 10.6 | lb | W | 10.6 | 0 | 10.6 | 29 | 10.5 | 33.5 | Pole clamp |
| 09 | Syringe pumps, stack of 4, on common pole clamp | 4C | 0 | 0 | 1 | 12.1 | lb | W | 12.1 | 0 | 12.1 | 29 | 10.5 | 33.5 | Pole clamp |
| 10 | Drawer 1 (airway), slide + placarded max contents | 3A | 1 | 1 | 1 | 10 | lb | P | 10 | 0 | 10 | 9 | 9 | 25.5 | Slides and paddle latch |
| 11 | Drawer 2 (meds/IV), slide + placarded max contents | 3B | 1 | 1 | 1 | 12 | lb | P | 12 | 0 | 12 | 25 | 9 | 25.5 | Slides and paddle latch, keyed |
| 12 | Blood/fluid cooler, packed | 2A | 1 | 0 | 0 | 13.2 | lb | W | 13.2 | 0 | 13.2 | 11 | 9 | 16 | Bay latch bar |
| 13 | Balloon pump console, transport, w/ helium and battery | 2A | 0 | 1 | 0 | 46.5 | lb | V | 46.5 | 0.05 | 48.825 | 11 | 9.5 | 16.5 | Roll-in rails and latch bar |
| 14 | Nitric oxide delivery unit, w/ 2 small cylinders | 2A | 0 | 0 | 1 | 27.9 | lb | V | 27.9 | 0.05 | 29.295 | 11 | 9.5 | 16 | Bay latch bar |
| 15 | Suction unit, w/ canister (full) | 2C | 1 | 1 | 1 | 8.2 | lb | V | 8.2 | 0.05 | 8.61 | 27.5 | 10.5 | 18.5 | Quick-release plate |
| 16 | Inverter/battery charger, 28 VDC to 115 VAC | 2B | 1 | 1 | 1 | 10.9 | lb | V | 10.9 | 0.05 | 11.445 | 27.5 | 7 | 12 | 4x bolts to shelf |
| 17 | Oxygen cylinder no. 1, full, w/ regulator | 1A | 1 | 1 | 1 | 9.7 | lb | W | 9.7 | 0 | 9.7 | 15.5 | 12 | 6 | Cradle and over-center clamp |
| 18 | Oxygen cylinder no. 2, full, w/ regulator | 1B | 1 | 1 | 1 | 9.7 | lb | W | 9.7 | 0 | 9.7 | 15.5 | 5 | 6 | Cradle and over-center clamp |
| Totals by configuration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | As recorded, no growth, lb |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Grown total, lb |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | DESIGN WEIGHT, lb (next whole pound up) |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | CG X, in |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | CG Y, in |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | CG Z, in |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Margin to customer 230 lb limit, lb |
| Hardpoint loads use the rounded design weight and the unrounded CG. CGs are shown to 0.1 in. Rack side mount halves, rails, latch bars and cradles are taken to be in item 01 unless the list says otherwise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: ItemLoads**

| Item attachment loads |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Grown weight x design ultimate g (x fitting factor). Load acts at the item CG in the direction named. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Ultimate attachment design loads, fitting factor included (also the item static test loads) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Bay | Grown weight, lb | Fitting factor | Forward, lb | Aft, lb | Inboard, lb | Outboard, lb | Up, lb | Down, lb | Attachment |
| 02 | Electrical distribution panel and harness (4710-301) | 5A | 7.475 | 1.15 | 137.54 | 12.8944 | 68.77 | 68.77 | 34.385 | 171.925 | 4x screws to frame |
| 03 | Medical gas outlet panel, manifold, hoses (4710-401) | 5C | 4.41 | 1.15 | 81.144 | 7.6072 | 40.572 | 40.572 | 20.286 | 101.43 | 4x screws to frame |
| 04 | Soft goods pouch, top, placarded max contents | 5B | 4 | 1.33 | 85.12 | 7.98 | 42.56 | 42.56 | 21.28 | 106.4 | Strap and snap hooks |
| 05 | Monitor/defibrillator, transport, w/ battery and mount plate | 4B | 13.4922 | 1.33 | 287.113 | 26.9168 | 143.556 | 143.556 | 71.7782 | 358.891 | Quick-release plate |
| 06 | Ventilator, adult/ped transport, w/ battery | 4A | 14.9913 | 1.33 | 319.014 | 29.9076 | 159.507 | 159.507 | 79.7536 | 398.768 | Quick-release plate |
| 07 | Ventilator, neonatal transport, w/ heated humidifier | 4A | 18.3 | 1.33 | 389.424 | 36.5085 | 194.712 | 194.712 | 97.356 | 486.78 | Quick-release plate |
| 08 | Infusion pumps, 3-channel, on common pole clamp | 4C | 10.6 | 1.33 | 225.568 | 21.147 | 112.784 | 112.784 | 56.392 | 281.96 | Pole clamp |
| 09 | Syringe pumps, stack of 4, on common pole clamp | 4C | 12.1 | 1.33 | 257.488 | 24.1395 | 128.744 | 128.744 | 64.372 | 321.86 | Pole clamp |
| 10 | Drawer 1 (airway), slide + placarded max contents | 3A | 10 | 1.33 | 212.8 | 19.95 | 106.4 | 106.4 | 53.2 | 266 | Slides and paddle latch |
| 11 | Drawer 2 (meds/IV), slide + placarded max contents | 3B | 12 | 1.33 | 255.36 | 23.94 | 127.68 | 127.68 | 63.84 | 319.2 | Slides and paddle latch, keyed |
| 12 | Blood/fluid cooler, packed | 2A | 13.2 | 1.33 | 280.896 | 26.334 | 140.448 | 140.448 | 70.224 | 351.12 | Bay latch bar |
| 13 | Balloon pump console, transport, w/ helium and battery | 2A | 48.825 | 1.33 | 1039 | 97.4059 | 519.498 | 519.498 | 259.749 | 1298.74 | Roll-in rails and latch bar |
| 14 | Nitric oxide delivery unit, w/ 2 small cylinders | 2A | 29.295 | 1.33 | 623.398 | 58.4435 | 311.699 | 311.699 | 155.849 | 779.247 | Bay latch bar |
| 15 | Suction unit, w/ canister (full) | 2C | 8.61 | 1.33 | 183.221 | 17.177 | 91.6104 | 91.6104 | 45.8052 | 229.026 | Quick-release plate |
| 16 | Inverter/battery charger, 28 VDC to 115 VAC | 2B | 11.445 | 1.15 | 210.588 | 19.7426 | 105.294 | 105.294 | 52.647 | 263.235 | 4x bolts to shelf |
| 17 | Oxygen cylinder no. 1, full, w/ regulator | 1A | 9.7 | 1.33 | 206.416 | 19.3515 | 103.208 | 103.208 | 51.604 | 258.02 | Cradle and over-center clamp |
| 18 | Oxygen cylinder no. 2, full, w/ regulator | 1B | 9.7 | 1.33 | 206.416 | 19.3515 | 103.208 | 103.208 | 51.604 | 258.02 | Cradle and over-center clamp |
| 2. Shared mounts: largest load of the items that use the same mount |   |   |   |   |   |   |   |   |   |   |   |
| Bay | Mount |   | Items |   | Forward, lb | Aft, lb | Inboard, lb | Outboard, lb | Up, lb | Down, lb |   |
| 4A | Quick-release plate (one plate for both ventilators) |   | 06, 07 |   | 389.424 | 36.5085 | 194.712 | 194.712 | 97.356 | 486.78 |   |
| 4C | Pole clamp |   | 08, 09 |   | 257.488 | 24.1395 | 128.744 | 128.744 | 64.372 | 321.86 |   |
| 2A | Bay 2A restraint (cooler, balloon pump, nitric oxide) |   | 12, 13, 14 |   | 1039 | 97.4059 | 519.498 | 519.498 | 259.749 | 1298.74 |   |
| 3. Ultimate loads on shelves, panels and frame away from fittings (no fitting factor, EP-210 s.6.3) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Bay | Grown weight, lb | Factor | Forward, lb | Aft, lb | Inboard, lb | Outboard, lb | Up, lb | Down, lb |   |
| 01 | Rack structure, frame/shelves/doors (4710-101) | - | 52.9 | 1 | 846.4 | 79.35 | 423.2 | 423.2 | 211.6 | 1058 |   |
| 02 | Electrical distribution panel and harness (4710-301) | 5A | 7.475 | 1 | 119.6 | 11.2125 | 59.8 | 59.8 | 29.9 | 149.5 |   |
| 03 | Medical gas outlet panel, manifold, hoses (4710-401) | 5C | 4.41 | 1 | 70.56 | 6.615 | 35.28 | 35.28 | 17.64 | 88.2 |   |
| 04 | Soft goods pouch, top, placarded max contents | 5B | 4 | 1 | 64 | 6 | 32 | 32 | 16 | 80 |   |
| 05 | Monitor/defibrillator, transport, w/ battery and mount plate | 4B | 13.4922 | 1 | 215.874 | 20.2382 | 107.937 | 107.937 | 53.9686 | 269.843 |   |
| 06 | Ventilator, adult/ped transport, w/ battery | 4A | 14.9913 | 1 | 239.861 | 22.4869 | 119.93 | 119.93 | 59.9651 | 299.826 |   |
| 07 | Ventilator, neonatal transport, w/ heated humidifier | 4A | 18.3 | 1 | 292.8 | 27.45 | 146.4 | 146.4 | 73.2 | 366 |   |
| 08 | Infusion pumps, 3-channel, on common pole clamp | 4C | 10.6 | 1 | 169.6 | 15.9 | 84.8 | 84.8 | 42.4 | 212 |   |
| 09 | Syringe pumps, stack of 4, on common pole clamp | 4C | 12.1 | 1 | 193.6 | 18.15 | 96.8 | 96.8 | 48.4 | 242 |   |
| 10 | Drawer 1 (airway), slide + placarded max contents | 3A | 10 | 1 | 160 | 15 | 80 | 80 | 40 | 200 |   |
| 11 | Drawer 2 (meds/IV), slide + placarded max contents | 3B | 12 | 1 | 192 | 18 | 96 | 96 | 48 | 240 |   |
| 12 | Blood/fluid cooler, packed | 2A | 13.2 | 1 | 211.2 | 19.8 | 105.6 | 105.6 | 52.8 | 264 |   |
| 13 | Balloon pump console, transport, w/ helium and battery | 2A | 48.825 | 1 | 781.2 | 73.2375 | 390.6 | 390.6 | 195.3 | 976.5 |   |
| 14 | Nitric oxide delivery unit, w/ 2 small cylinders | 2A | 29.295 | 1 | 468.72 | 43.9425 | 234.36 | 234.36 | 117.18 | 585.9 |   |
| 15 | Suction unit, w/ canister (full) | 2C | 8.61 | 1 | 137.76 | 12.915 | 68.88 | 68.88 | 34.44 | 172.2 |   |
| 16 | Inverter/battery charger, 28 VDC to 115 VAC | 2B | 11.445 | 1 | 183.12 | 17.1675 | 91.56 | 91.56 | 45.78 | 228.9 |   |
| 17 | Oxygen cylinder no. 1, full, w/ regulator | 1A | 9.7 | 1 | 155.2 | 14.55 | 77.6 | 77.6 | 38.8 | 194 |   |
| 18 | Oxygen cylinder no. 2, full, w/ regulator | 1B | 9.7 | 1 | 155.2 | 14.55 | 77.6 | 77.6 | 38.8 | 194 |   |
| 4. Flight and ground limit loads (no fitting factor) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Bay | Grown weight, lb | Factor | Forward, lb | Aft, lb | Inboard, lb | Outboard, lb | Up, lb | Down, lb |   |
| 01 | Rack structure, frame/shelves/doors (4710-101) | - | 52.9 | 1 | 52.9 | 52.9 | 52.9 | 52.9 | 52.9 | 185.15 |   |
| 02 | Electrical distribution panel and harness (4710-301) | 5A | 7.475 | 1 | 7.475 | 7.475 | 7.475 | 7.475 | 7.475 | 26.1625 |   |
| 03 | Medical gas outlet panel, manifold, hoses (4710-401) | 5C | 4.41 | 1 | 4.41 | 4.41 | 4.41 | 4.41 | 4.41 | 15.435 |   |
| 04 | Soft goods pouch, top, placarded max contents | 5B | 4 | 1 | 4 | 4 | 4 | 4 | 4 | 14 |   |
| 05 | Monitor/defibrillator, transport, w/ battery and mount plate | 4B | 13.4922 | 1 | 13.4922 | 13.4922 | 13.4922 | 13.4922 | 13.4922 | 47.2225 |   |
| 06 | Ventilator, adult/ped transport, w/ battery | 4A | 14.9913 | 1 | 14.9913 | 14.9913 | 14.9913 | 14.9913 | 14.9913 | 52.4695 |   |
| 07 | Ventilator, neonatal transport, w/ heated humidifier | 4A | 18.3 | 1 | 18.3 | 18.3 | 18.3 | 18.3 | 18.3 | 64.05 |   |
| 08 | Infusion pumps, 3-channel, on common pole clamp | 4C | 10.6 | 1 | 10.6 | 10.6 | 10.6 | 10.6 | 10.6 | 37.1 |   |
| 09 | Syringe pumps, stack of 4, on common pole clamp | 4C | 12.1 | 1 | 12.1 | 12.1 | 12.1 | 12.1 | 12.1 | 42.35 |   |
| 10 | Drawer 1 (airway), slide + placarded max contents | 3A | 10 | 1 | 10 | 10 | 10 | 10 | 10 | 35 |   |
| 11 | Drawer 2 (meds/IV), slide + placarded max contents | 3B | 12 | 1 | 12 | 12 | 12 | 12 | 12 | 42 |   |
| 12 | Blood/fluid cooler, packed | 2A | 13.2 | 1 | 13.2 | 13.2 | 13.2 | 13.2 | 13.2 | 46.2 |   |

… (6 more rows in the original file)

**Sheet: Hardpoints**

| Hardpoint loads, every configuration, direction and foot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method of ICD-2200-04 s.4. Fitting factor 1.33 is in the loads. N is positive in tension (foot pulls up on the floor). No credit for friction or weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Config | Direction | Foot | Weight, lb | CG dx, in | CG dy, in | CG z, in | Px, lb | Py, lb | Pz, lb | foot x | foot y | Yaw moment, in-lb | Vx, lb | Vy, lb | V, lb |
| A | Forward | F1 | 183 | 0.5647 | 0.1939 | 23.257 | -3894.24 | 0 | 0 | -14 | -7 | 755.221 | -968.166 | -10.7889 | 968.226 |
| A | Forward | F2 | 183 | 0.5647 | 0.1939 | 23.257 | -3894.24 | 0 | 0 | -14 | 7 | 755.221 | -978.954 | -10.7889 | 979.014 |
| A | Forward | F3 | 183 | 0.5647 | 0.1939 | 23.257 | -3894.24 | 0 | 0 | 14 | -7 | 755.221 | -968.166 | 10.7889 | 968.226 |
| A | Forward | F4 | 183 | 0.5647 | 0.1939 | 23.257 | -3894.24 | 0 | 0 | 14 | 7 | 755.221 | -978.954 | 10.7889 | 979.014 |
| A | Aft | F1 | 183 | 0.5647 | 0.1939 | 23.257 | 365.085 | 0 | 0 | -14 | -7 | -70.802 | 90.7655 | 1.0115 | 90.7712 |
| A | Aft | F2 | 183 | 0.5647 | 0.1939 | 23.257 | 365.085 | 0 | 0 | -14 | 7 | -70.802 | 91.777 | 1.0115 | 91.7826 |
| A | Aft | F3 | 183 | 0.5647 | 0.1939 | 23.257 | 365.085 | 0 | 0 | 14 | -7 | -70.802 | 90.7655 | -1.0115 | 90.7712 |
| A | Aft | F4 | 183 | 0.5647 | 0.1939 | 23.257 | 365.085 | 0 | 0 | 14 | 7 | -70.802 | 91.777 | -1.0115 | 91.7826 |
| A | Inboard | F1 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 1947.12 | 0 | -14 | -7 | 1099.59 | 7.8542 | 471.072 | 471.137 |
| A | Inboard | F2 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 1947.12 | 0 | -14 | 7 | 1099.59 | -7.8542 | 471.072 | 471.137 |
| A | Inboard | F3 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 1947.12 | 0 | 14 | -7 | 1099.59 | 7.8542 | 502.488 | 502.55 |
| A | Inboard | F4 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 1947.12 | 0 | 14 | 7 | 1099.59 | -7.8542 | 502.488 | 502.55 |
| A | Outboard | F1 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | -1947.12 | 0 | -14 | -7 | -1099.59 | -7.8542 | -471.072 | 471.137 |
| A | Outboard | F2 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | -1947.12 | 0 | -14 | 7 | -1099.59 | 7.8542 | -471.072 | 471.137 |
| A | Outboard | F3 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | -1947.12 | 0 | 14 | -7 | -1099.59 | -7.8542 | -502.488 | 502.55 |
| A | Outboard | F4 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | -1947.12 | 0 | 14 | 7 | -1099.59 | 7.8542 | -502.488 | 502.55 |
| A | Up | F1 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | 973.56 | -14 | -7 | 0 | 0 | 0 | 0 |
| A | Up | F2 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | 973.56 | -14 | 7 | 0 | 0 | 0 | 0 |
| A | Up | F3 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | 973.56 | 14 | -7 | 0 | 0 | 0 | 0 |
| A | Up | F4 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | 973.56 | 14 | 7 | 0 | 0 | 0 | 0 |
| A | Down | F1 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | -4867.8 | -14 | -7 | 0 | 0 | 0 | 0 |
| A | Down | F2 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | -4867.8 | -14 | 7 | 0 | 0 | 0 | 0 |
| A | Down | F3 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | -4867.8 | 14 | -7 | 0 | 0 | 0 | 0 |
| A | Down | F4 | 183 | 0.5647 | 0.1939 | 23.257 | 0 | 0 | -4867.8 | 14 | 7 | 0 | 0 | 0 | 0 |
| B | Forward | F1 | 219 | -0.5073 | 0.3558 | 22.1838 | -4660.32 | 0 | 0 | -14 | -7 | 1658.25 | -1153.24 | -23.6893 | 1153.48 |
| B | Forward | F2 | 219 | -0.5073 | 0.3558 | 22.1838 | -4660.32 | 0 | 0 | -14 | 7 | 1658.25 | -1176.92 | -23.6893 | 1177.16 |
| B | Forward | F3 | 219 | -0.5073 | 0.3558 | 22.1838 | -4660.32 | 0 | 0 | 14 | -7 | 1658.25 | -1153.24 | 23.6893 | 1153.48 |
| B | Forward | F4 | 219 | -0.5073 | 0.3558 | 22.1838 | -4660.32 | 0 | 0 | 14 | 7 | 1658.25 | -1176.92 | 23.6893 | 1177.16 |
| B | Aft | F1 | 219 | -0.5073 | 0.3558 | 22.1838 | 436.905 | 0 | 0 | -14 | -7 | -155.461 | 108.116 | 2.2209 | 108.139 |
| B | Aft | F2 | 219 | -0.5073 | 0.3558 | 22.1838 | 436.905 | 0 | 0 | -14 | 7 | -155.461 | 110.337 | 2.2209 | 110.359 |
| B | Aft | F3 | 219 | -0.5073 | 0.3558 | 22.1838 | 436.905 | 0 | 0 | 14 | -7 | -155.461 | 108.116 | -2.2209 | 108.139 |
| B | Aft | F4 | 219 | -0.5073 | 0.3558 | 22.1838 | 436.905 | 0 | 0 | 14 | 7 | -155.461 | 110.337 | -2.2209 | 110.359 |
| B | Inboard | F1 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 2330.16 | 0 | -14 | -7 | -1182.17 | -8.4441 | 599.428 | 599.488 |
| B | Inboard | F2 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 2330.16 | 0 | -14 | 7 | -1182.17 | 8.4441 | 599.428 | 599.488 |
| B | Inboard | F3 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 2330.16 | 0 | 14 | -7 | -1182.17 | -8.4441 | 565.652 | 565.715 |
| B | Inboard | F4 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 2330.16 | 0 | 14 | 7 | -1182.17 | 8.4441 | 565.652 | 565.715 |
| B | Outboard | F1 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | -2330.16 | 0 | -14 | -7 | 1182.17 | 8.4441 | -599.428 | 599.488 |
| B | Outboard | F2 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | -2330.16 | 0 | -14 | 7 | 1182.17 | -8.4441 | -599.428 | 599.488 |
| B | Outboard | F3 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | -2330.16 | 0 | 14 | -7 | 1182.17 | 8.4441 | -565.652 | 565.715 |
| B | Outboard | F4 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | -2330.16 | 0 | 14 | 7 | 1182.17 | -8.4441 | -565.652 | 565.715 |
| B | Up | F1 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | 1165.08 | -14 | -7 | 0 | 0 | 0 | 0 |
| B | Up | F2 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | 1165.08 | -14 | 7 | 0 | 0 | 0 | 0 |
| B | Up | F3 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | 1165.08 | 14 | -7 | 0 | 0 | 0 | 0 |
| B | Up | F4 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | 1165.08 | 14 | 7 | 0 | 0 | 0 | 0 |
| B | Down | F1 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | -5825.4 | -14 | -7 | 0 | 0 | 0 | 0 |
| B | Down | F2 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | -5825.4 | -14 | 7 | 0 | 0 | 0 | 0 |
| B | Down | F3 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | -5825.4 | 14 | -7 | 0 | 0 | 0 | 0 |
| B | Down | F4 | 219 | -0.5073 | 0.3558 | 22.1838 | 0 | 0 | -5825.4 | 14 | 7 | 0 | 0 | 0 | 0 |
| C | Forward | F1 | 204 | -0.0341 | 0.3247 | 22.9249 | -4341.12 | 0 | 0 | -14 | -7 | 1409.62 | -1075.21 | -20.1374 | 1075.4 |
| C | Forward | F2 | 204 | -0.0341 | 0.3247 | 22.9249 | -4341.12 | 0 | 0 | -14 | 7 | 1409.62 | -1095.35 | -20.1374 | 1095.53 |
| C | Forward | F3 | 204 | -0.0341 | 0.3247 | 22.9249 | -4341.12 | 0 | 0 | 14 | -7 | 1409.62 | -1075.21 | 20.1374 | 1075.4 |
| C | Forward | F4 | 204 | -0.0341 | 0.3247 | 22.9249 | -4341.12 | 0 | 0 | 14 | 7 | 1409.62 | -1095.35 | 20.1374 | 1095.53 |
| C | Aft | F1 | 204 | -0.0341 | 0.3247 | 22.9249 | 406.98 | 0 | 0 | -14 | -7 | -132.152 | 100.801 | 1.8879 | 100.819 |
| C | Aft | F2 | 204 | -0.0341 | 0.3247 | 22.9249 | 406.98 | 0 | 0 | -14 | 7 | -132.152 | 102.689 | 1.8879 | 102.706 |
| C | Aft | F3 | 204 | -0.0341 | 0.3247 | 22.9249 | 406.98 | 0 | 0 | 14 | -7 | -132.152 | 100.801 | -1.8879 | 100.819 |
| C | Aft | F4 | 204 | -0.0341 | 0.3247 | 22.9249 | 406.98 | 0 | 0 | 14 | 7 | -132.152 | 102.689 | -1.8879 | 102.706 |
| C | Inboard | F1 | 204 | -0.0341 | 0.3247 | 22.9249 | 0 | 2170.56 | 0 | -14 | -7 | -73.9121 | -0.5279 | 543.696 | 543.696 |

… (15 more rows and more columns in the original file)

**Sheet: HP\_Summary**

| Hardpoint summary |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Highest utilization in each direction, and the loads each pair of feet is designed to. |   |   |   |   |   |   |   |
| 1. Highest utilization of the four hardpoints |   |   |   |   |   |   |   |
| Direction | Config A | Config B | Config C | Governing config |   |   |   |
| Forward | 0.7537 | 0.8753 | 0.8331 | B |   |   |   |
| Aft | 0.0707 | 0.0821 | 0.0781 | B |   |   |   |
| Inboard | 0.6593 | 0.7564 | 0.7232 | B |   |   |   |
| Outboard | 0.6593 | 0.7564 | 0.7232 | B |   |   |   |
| Up | 0.1 | 0.1218 | 0.1094 | B |   |   |   |
| Down | 0.3095 | 0.3769 | 0.3388 | B |   |   |   |
| Highest | 0.7537 | 0.8753 | 0.8331 | B |   |   |   |
| 2. Foot design loads, ultimate, 1.33 included |   |   |   |   |   |   |   |
| Feet | Case | At design weight (governing configuration) |   |   | At the not-to-exceed weight (225 lb at Rev A) |   |   |
|   |   | Vertical, lb | Shear, lb | Utilization | Vertical, lb | Shear, lb | Utilization |
| F3, F4 | Forward | 1846.13 | 1177.16 | 0.8753 | 1892.37 | 1208.71 | 0.8977 |
| F3, F4 | Inboard / outbd | 1846.13 | 565.715 | 0.7514 | 1892.37 | 581.733 | 0.7705 |
| F1, F2 | Inboard / outbd | 1846.13 | 599.488 | 0.7564 | 1892.37 | 615.385 | 0.7755 |
| F1, F2 | Forward | -1846.13 | 1177.16 | 0.5118 | -1892.37 | 1208.71 | 0.5255 |
| All, worst | Down | -1583.15 | 0 | 0.3769 | -1620.66 | 0 | 0.3859 |
| Vertical: + is tension, - is compression. Configuration B governs every direction, so the feet rows are read from Configuration B. If section 1 ever shows another governing configuration, re-point these rows. The 225 lb columns come from StructureLimit: Configuration B with the structure raised to … |   |   |   |   |   |   |   |

**Sheet: StructureLimit**

| How heavy can the rack structure get? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row tries a structure estimate (before growth). All three configurations are totalled, rounded up and checked forward and sideward. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Results |   |   |   |   |   |   |   |   |   |   | If the structure CG height changes (Config B) |   |
| Structure CG X | 17 |   | Heaviest structure, as an ESTIMATE (15% growth still to be added), lb |   |   |   |   |   |   |   |   | 51.9 |   | Structure CG Z, in |   |
| Structure CG Y | 8.2 |   | Current estimate, lb |   |   |   |   |   |   |   |   | 46 |   | 16.5 |   |
| Structure CG Z | 20.5 |   | Room left on the estimate, lb |   |   |   |   |   |   |   |   | 5.9 |   | 18.5 |   |
|   |   |   | NOT-TO-EXCEED INSTALLED WEIGHT (governing configuration at that structure), lb |   |   |   |   |   |   |   |   | 225 |   | 20.5 |   |
|   |   |   | Heaviest structure once WEIGHED (no growth), lb, rounded down to 0.1 |   |   |   |   |   |   |   |   | 59.7 |   | 22.5 |   |
|   |   |   | Governing configuration forward utilization at that weight |   |   |   |   |   |   |   |   | 0.8977 |   | 24.5 |   |
|   |   |   | Governing configuration forward utilization 0.1 lb heavier |   |   |   |   |   |   |   |   | 0.9017 |   |   |   |
|   |   |   | CG Z of Configuration B at that weight, in |   |   |   |   |   |   |   |   | 22.133 |   |   |   |
|   |   |   | CG Y of Configuration B at that weight, in |   |   |   |   |   |   |   |   | 8.836 |   |   |   |
|   |   |   | Limit if only Configuration A is looked at, lb estimate (70 = not reached) |   |   |   |   |   |   |   |   | 70 |   |   |   |
|   |   |   | Limit if only Configuration C is looked at, lb estimate |   |   |   |   |   |   |   |   | 61.2 |   |   |   |
| The scan steps the estimate by 0.1 lb from 35 to 70 lb. Forward governs. Sideward is checked in the same row. Change item 01 on the Weights sheet, or any input, and this sheet follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Configuration A |   |   |   |   |   |   | Configuration B |   |   |   |   |   |   |
| Structure estimate, lb | With 15% growth, lb | Total, lb | Design wt, lb | X | Y | Z | Util. fwd | Util. side | Total, lb | Design wt, lb | X | Y | Z | Util. fwd | Util. side |
| 35 | 40.25 | 169.873 | 170 | 17.6068 | 8.7307 | 23.4623 | 0.7046 | 0.6174 | 205.498 | 206 | 16.4614 | 8.8962 | 22.2874 | 0.8262 | 0.7146 |
| 35.1 | 40.365 | 169.988 | 170 | 17.6064 | 8.7304 | 23.4603 | 0.7046 | 0.6174 | 205.613 | 206 | 16.4617 | 8.8958 | 22.2864 | 0.8262 | 0.7145 |
| 35.2 | 40.48 | 170.103 | 171 | 17.606 | 8.73 | 23.4583 | 0.7087 | 0.621 | 205.728 | 206 | 16.462 | 8.8954 | 22.2854 | 0.8261 | 0.7145 |
| 35.3 | 40.595 | 170.218 | 171 | 17.6055 | 8.7296 | 23.4563 | 0.7087 | 0.6209 | 205.843 | 206 | 16.4623 | 8.895 | 22.2844 | 0.8261 | 0.7145 |
| 35.4 | 40.71 | 170.333 | 171 | 17.6051 | 8.7293 | 23.4543 | 0.7086 | 0.6209 | 205.958 | 206 | 16.4626 | 8.8946 | 22.2834 | 0.8261 | 0.7144 |
| 35.5 | 40.825 | 170.448 | 171 | 17.6047 | 8.7289 | 23.4523 | 0.7086 | 0.6208 | 206.073 | 207 | 16.4629 | 8.8943 | 22.2824 | 0.8301 | 0.7179 |
| 35.6 | 40.94 | 170.563 | 171 | 17.6043 | 8.7286 | 23.4503 | 0.7085 | 0.6208 | 206.188 | 207 | 16.4632 | 8.8939 | 22.2814 | 0.83 | 0.7178 |
| 35.7 | 41.055 | 170.678 | 171 | 17.6039 | 8.7282 | 23.4483 | 0.7085 | 0.6207 | 206.303 | 207 | 16.4635 | 8.8935 | 22.2805 | 0.83 | 0.7178 |
| 35.8 | 41.17 | 170.793 | 171 | 17.6035 | 8.7279 | 23.4463 | 0.7084 | 0.6207 | 206.418 | 207 | 16.4638 | 8.8931 | 22.2795 | 0.83 | 0.7178 |
| 35.9 | 41.285 | 170.908 | 171 | 17.6031 | 8.7275 | 23.4443 | 0.7084 | 0.6206 | 206.533 | 207 | 16.4641 | 8.8927 | 22.2785 | 0.83 | 0.7178 |
| 36 | 41.4 | 171.023 | 172 | 17.6027 | 8.7271 | 23.4424 | 0.7125 | 0.6242 | 206.648 | 207 | 16.4644 | 8.8923 | 22.2775 | 0.8299 | 0.7177 |
| 36.1 | 41.515 | 171.138 | 172 | 17.6023 | 8.7268 | 23.4404 | 0.7125 | 0.6242 | 206.763 | 207 | 16.4647 | 8.8919 | 22.2765 | 0.8299 | 0.7177 |
| 36.2 | 41.63 | 171.253 | 172 | 17.6019 | 8.7264 | 23.4384 | 0.7124 | 0.6241 | 206.878 | 207 | 16.465 | 8.8916 | 22.2755 | 0.8299 | 0.7177 |
| 36.3 | 41.745 | 171.368 | 172 | 17.6015 | 8.7261 | 23.4364 | 0.7124 | 0.6241 | 206.993 | 207 | 16.4653 | 8.8912 | 22.2745 | 0.8298 | 0.7176 |
| 36.4 | 41.86 | 171.483 | 172 | 17.6011 | 8.7257 | 23.4345 | 0.7123 | 0.624 | 207.108 | 208 | 16.4656 | 8.8908 | 22.2735 | 0.8338 | 0.7211 |
| 36.5 | 41.975 | 171.598 | 172 | 17.6007 | 8.7254 | 23.4325 | 0.7123 | 0.624 | 207.223 | 208 | 16.4659 | 8.8904 | 22.2725 | 0.8338 | 0.721 |
| 36.6 | 42.09 | 171.713 | 172 | 17.6003 | 8.725 | 23.4305 | 0.7122 | 0.6239 | 207.338 | 208 | 16.4662 | 8.89 | 22.2716 | 0.8338 | 0.721 |
| 36.7 | 42.205 | 171.828 | 172 | 17.5999 | 8.7247 | 23.4286 | 0.7122 | 0.6239 | 207.453 | 208 | 16.4665 | 8.8896 | 22.2706 | 0.8337 | 0.721 |
| 36.8 | 42.32 | 171.943 | 172 | 17.5995 | 8.7243 | 23.4266 | 0.7121 | 0.6238 | 207.568 | 208 | 16.4668 | 8.8893 | 22.2696 | 0.8337 | 0.721 |
| 36.9 | 42.435 | 172.058 | 173 | 17.5991 | 8.724 | 23.4247 | 0.7162 | 0.6274 | 207.683 | 208 | 16.4671 | 8.8889 | 22.2686 | 0.8337 | 0.7209 |
| 37 | 42.55 | 172.173 | 173 | 17.5987 | 8.7236 | 23.4227 | 0.7162 | 0.6274 | 207.798 | 208 | 16.4674 | 8.8885 | 22.2676 | 0.8337 | 0.7209 |
| 37.1 | 42.665 | 172.288 | 173 | 17.5983 | 8.7233 | 23.4208 | 0.7162 | 0.6273 | 207.913 | 208 | 16.4677 | 8.8881 | 22.2667 | 0.8336 | 0.7209 |
| 37.2 | 42.78 | 172.403 | 173 | 17.5979 | 8.7229 | 23.4188 | 0.7161 | 0.6273 | 208.028 | 209 | 16.468 | 8.8877 | 22.2657 | 0.8376 | 0.7243 |
| 37.3 | 42.895 | 172.518 | 173 | 17.5975 | 8.7226 | 23.4169 | 0.7161 | 0.6272 | 208.143 | 209 | 16.4683 | 8.8873 | 22.2647 | 0.8376 | 0.7243 |
| 37.4 | 43.01 | 172.633 | 173 | 17.5971 | 8.7222 | 23.4149 | 0.716 | 0.6272 | 208.258 | 209 | 16.4686 | 8.887 | 22.2637 | 0.8376 | 0.7243 |
| 37.5 | 43.125 | 172.748 | 173 | 17.5967 | 8.7219 | 23.413 | 0.716 | 0.6271 | 208.373 | 209 | 16.4689 | 8.8866 | 22.2628 | 0.8375 | 0.7242 |
| 37.6 | 43.24 | 172.863 | 173 | 17.5963 | 8.7215 | 23.411 | 0.7159 | 0.6271 | 208.488 | 209 | 16.4692 | 8.8862 | 22.2618 | 0.8375 | 0.7242 |
| 37.7 | 43.355 | 172.978 | 173 | 17.5959 | 8.7212 | 23.4091 | 0.7159 | 0.627 | 208.603 | 209 | 16.4695 | 8.8858 | 22.2608 | 0.8375 | 0.7242 |
| 37.8 | 43.47 | 173.093 | 174 | 17.5955 | 8.7208 | 23.4072 | 0.72 | 0.6306 | 208.718 | 209 | 16.4697 | 8.8855 | 22.2599 | 0.8375 | 0.7241 |
| 37.9 | 43.585 | 173.208 | 174 | 17.5951 | 8.7205 | 23.4052 | 0.72 | 0.6305 | 208.833 | 209 | 16.47 | 8.8851 | 22.2589 | 0.8374 | 0.7241 |
| 38 | 43.7 | 173.323 | 174 | 17.5947 | 8.7202 | 23.4033 | 0.7199 | 0.6305 | 208.948 | 209 | 16.4703 | 8.8847 | 22.2579 | 0.8374 | 0.7241 |
| 38.1 | 43.815 | 173.438 | 174 | 17.5943 | 8.7198 | 23.4014 | 0.7199 | 0.6304 | 209.063 | 210 | 16.4706 | 8.8843 | 22.2569 | 0.8414 | 0.7275 |
| 38.2 | 43.93 | 173.553 | 174 | 17.5939 | 8.7195 | 23.3995 | 0.7198 | 0.6304 | 209.178 | 210 | 16.4709 | 8.8839 | 22.256 | 0.8413 | 0.7275 |
| 38.3 | 44.045 | 173.668 | 174 | 17.5935 | 8.7191 | 23.3976 | 0.7198 | 0.6304 | 209.293 | 210 | 16.4712 | 8.8836 | 22.255 | 0.8413 | 0.7275 |
| 38.4 | 44.16 | 173.783 | 174 | 17.5931 | 8.7188 | 23.3956 | 0.7197 | 0.6303 | 209.408 | 210 | 16.4715 | 8.8832 | 22.2541 | 0.8413 | 0.7274 |
| 38.5 | 44.275 | 173.898 | 174 | 17.5927 | 8.7184 | 23.3937 | 0.7197 | 0.6303 | 209.523 | 210 | 16.4718 | 8.8828 | 22.2531 | 0.8413 | 0.7274 |
| 38.6 | 44.39 | 174.013 | 175 | 17.5923 | 8.7181 | 23.3918 | 0.7238 | 0.6338 | 209.638 | 210 | 16.4721 | 8.8824 | 22.2521 | 0.8412 | 0.7274 |
| 38.7 | 44.505 | 174.128 | 175 | 17.592 | 8.7177 | 23.3899 | 0.7237 | 0.6338 | 209.753 | 210 | 16.4724 | 8.8821 | 22.2512 | 0.8412 | 0.7273 |
| 38.8 | 44.62 | 174.243 | 175 | 17.5916 | 8.7174 | 23.388 | 0.7237 | 0.6337 | 209.868 | 210 | 16.4726 | 8.8817 | 22.2502 | 0.8412 | 0.7273 |
| 38.9 | 44.735 | 174.358 | 175 | 17.5912 | 8.7171 | 23.3861 | 0.7237 | 0.6337 | 209.983 | 210 | 16.4729 | 8.8813 | 22.2492 | 0.8412 | 0.7273 |
| 39 | 44.85 | 174.473 | 175 | 17.5908 | 8.7167 | 23.3842 | 0.7236 | 0.6336 | 210.098 | 211 | 16.4732 | 8.881 | 22.2483 | 0.8451 | 0.7307 |
| 39.1 | 44.965 | 174.588 | 175 | 17.5904 | 8.7164 | 23.3823 | 0.7236 | 0.6336 | 210.213 | 211 | 16.4735 | 8.8806 | 22.2473 | 0.8451 | 0.7307 |
| 39.2 | 45.08 | 174.703 | 175 | 17.59 | 8.716 | 23.3804 | 0.7235 | 0.6335 | 210.328 | 211 | 16.4738 | 8.8802 | 22.2464 | 0.8451 | 0.7307 |

… (308 more rows and more columns in the original file)

**Sheet: CG\_Limits**

| Weight and CG limits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Highest CG allowed at each weight so that every hardpoint stays at or below 0.90, with the CG anywhere in the plan box. |   |   |   |   |   |   |
| 1. Plan box |   |   |   |   |   |   |
| X from, in | 16 |   | Largest \|dx\|, in | 1 |   |   |
| X to, in | 18 |   | Largest \|dy\|, in | 0.4 |   |   |
| Y from, in | 8.1 |   |   |   |   |   |
| Y to, in | 8.9 |   |   |   |   |   |
| 2. Highest CG Z by installed weight |   |   |   |   |   |   |
| Installed weight, lb | Z max, forward, in | Z max, sideward, in | Governs | Z LIMIT, in (rounded down to 0.01) | Down: compression utilization |   |
| 183 | 29.5964 | 32.5925 | Forward | 29.59 | 0.327 |   |
| 190 | 28.1789 | 31.311 | Forward | 28.17 | 0.3395 |   |
| 195 | 27.219 | 30.45 | Forward | 27.21 | 0.3484 |   |
| 200 | 26.299 | 29.6305 | Forward | 26.29 | 0.3574 |   |
| 204 | 25.5896 | 29.0026 | Forward | 25.58 | 0.3645 |   |
| 210 | 24.5663 | 28.1039 | Forward | 24.56 | 0.3752 |   |
| 215 | 23.7481 | 27.3916 | Forward | 23.74 | 0.3842 |   |
| 219 | 23.1145 | 26.8441 | Forward | 23.11 | 0.3913 |   |
| 222 | 22.6508 | 26.4459 | Forward | 22.65 | 0.3967 |   |
| 225 | 22.1963 | 26.0577 | Forward | 22.19 | 0.4021 |   |
| 3. The three configurations against the limits |   |   |   |   |   |   |
| Configuration | Design weight, lb | CG X, in | CG Y, in | CG Z, in | Z limit at that weight, in | Inside? |
| A | 183 | 17.5647 | 8.6939 | 23.257 | 29.59 | Yes |
| B | 219 | 16.4927 | 8.8558 | 22.1838 | 23.11 | Yes |
| C | 204 | 16.9659 | 8.8247 | 22.9249 | 25.58 | Yes |
| B at the limit | 225 | 16.508 | 8.836 | 22.133 | 22.19 | Yes |
| At 230 lb, Z limit | 230 |   |   |   | 21.45 |   |
| To use the customer limit of 230 lb in full, Configuration B would have to bring its CG down to this height. |   |   |   |   |   |   |

**Sheet: Frequency**

| First natural frequency with a perfectly rigid rack |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rack treated as rigid on the ICD hardpoint springs. This is the best any frame can do; a real frame gives a lower figure. |   |   |   |   |   |   |   |   |
| 1. Required frequency |   |   |   |   |   |   |   |   |
|   | Blade passage at 100% NR, Hz | 24.6667 |   |   |   |   |   |   |
|   | Blade passage at 102% NR, Hz | 25.16 |   |   |   |   |   |   |
|   | Required first frequency, Hz | 28.934 |   |   |   |   |   |   |
| 2. Inertia about the floor pattern center (item sizes scaled from the layout fronts, depths assumed) |   |   |   |   |   |   |   |   |
| Item | Description | Size X, in | Size Y, in | Size Z, in | Roll, point mass, lb-in² | Pitch, point mass, lb-in² | Own size, roll, lb-in² | Own size, pitch, lb-in² |
| 01 | Rack structure, frame/shelves/doors (4710-101) | 34 | 17 | 43 | 22236 | 22231.2 | 9425.02 | 13247 |
| 02 | Electrical distribution panel and harness (4710-301) | 10 | 12 | 4 | 12965.4 | 13778.3 | 99.6667 | 72.2583 |
| 03 | Medical gas outlet panel, manifold, hoses (4710-401) | 10 | 8 | 4 | 7665.68 | 8128.73 | 29.4 | 42.63 |
| 04 | Soft goods pouch, top, placarded max contents | 10 | 14 | 4 | 6889 | 6889 | 70.6667 | 38.6667 |
| 05 | Monitor/defibrillator, transport, w/ battery and mount plate | 10 | 10 | 10 | 15681.3 | 15681.3 | 224.869 | 224.869 |
| 06 | Ventilator, adult/ped transport, w/ battery | 12 | 10 | 9 | 16857.7 | 18176.9 | 226.119 | 281.087 |
| 07 | Ventilator, neonatal transport, w/ heated humidifier | 12 | 10 | 9 | 20578.3 | 22188.8 | 276.025 | 343.125 |
| 08 | Infusion pumps, 3-channel, on common pole clamp | 7 | 6 | 9 | 11938.2 | 13422.2 | 103.35 | 114.833 |
| 09 | Syringe pumps, stack of 4, on common pole clamp | 7 | 6 | 9 | 13627.6 | 15321.6 | 117.975 | 131.083 |
| 10 | Drawer 1 (airway), slide + placarded max contents | 15 | 15 | 5 | 6505 | 7142.5 | 208.333 | 208.333 |
| 11 | Drawer 2 (meds/IV), slide + placarded max contents | 15 | 15 | 5 | 7806 | 8571 | 250 | 250 |
| 12 | Blood/fluid cooler, packed | 19 | 14 | 12 | 3382.5 | 3854.4 | 374 | 555.5 |
| 13 | Balloon pump console, transport, w/ helium and battery | 19 | 14 | 12 | 13341.4 | 15050.3 | 1383.38 | 2054.72 |
| 14 | Nitric oxide delivery unit, w/ 2 small cylinders | 19 | 14 | 12 | 7528.81 | 8554.14 | 830.025 | 1232.83 |
| 15 | Suction unit, w/ canister (full) | 11 | 10 | 7 | 2981.21 | 3896.03 | 106.907 | 121.975 |
| 16 | Inverter/battery charger, 28 VDC to 115 VAC | 11 | 11 | 4.5 | 1673.83 | 2909.89 | 134.717 | 134.717 |
| 17 | Oxygen cylinder no. 1, full, w/ regulator | 27 | 4.5 | 4.5 | 468.025 | 371.025 | 32.7375 | 605.644 |
| 18 | Oxygen cylinder no. 2, full, w/ regulator | 27 | 4.5 | 4.5 | 468.025 | 371.025 | 32.7375 | 605.644 |
| 3. Rigid rack frequencies, Hz |   |   |   |   |   |   |   |   |
|   | Case | Config A | Config B | Config C |   |   |   |   |
|   | Rocking in and out, items as points (upper bound) | 30.0119 | 28.6951 | 28.824 |   |   |   |   |
|   | Rocking in and out, with estimated item sizes | 28.8518 | 27.5987 | 27.7496 |   |   |   |   |
|   | Rocking fore and aft, items as points | 52.7349 | 49.9221 | 50.4672 |   |   |   |   |
|   | Rocking fore and aft, with item sizes | 50.8305 | 48.1992 | 48.7307 |   |   |   |   |
|   | Meets the requirement even as an upper bound? | Yes | NO | NO |   |   |   |   |
|   | Meets the requirement with item sizes counted? | NO | NO | NO |   |   |   |   |
| 4. What a real frame does to it (Configuration B, estimate: 1/f² = 1/f\_rigid² + 1/f\_frame²) |   |   |   |   |   |   |   |   |
|   | Frame alone, on a rigid base, Hz | Installed, Hz | Over blade passage at 102% |   |   |   |   |   |
|   | 20 | 16.1947 | 0.6437 |   |   |   |   |   |
|   | 30 | 20.3112 | 0.8073 |   |   |   |   |   |
|   | 40 | 22.7163 | 0.9029 |   |   |   |   |   |
|   | 50 | 24.1622 | 0.9603 |   |   |   |   |   |
|   | 60 | 25.0733 | 0.9966 |   |   |   |   |   |
|   | 80 | 26.0898 | 1.037 |   |   |   |   |   |
|   | 120 | 26.8965 | 1.069 |   |   |   |   |   |
| Item 01 is spread as a solid block, which understates its inertia, so the second line is on the high side. Coupling between rocking, yaw and vertical from the small CG offsets is left out; a full six degree of freedom check of the upper bound case gave the same first frequency within 0.1 Hz. |   |   |   |   |   |   |   |   |

**Sheet: StaticTests**

| Static test loads |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ultimate load x configuration chosen by EP-210 s.11.3. Tolerance +5% / -0%, hold at least 3 seconds. |   |   |   |   |   |   |   |   |   |
| 1. Rack ultimate tests |   |   |   |   |   |   |   |   |   |
| Direction | Config | Weight, lb | Ultimate g | Rack body test, lb | Rack-to-floor fitting test (x 1.33), lb | Fitting test, +5%, lb | Share of one actuator at +5% | Fitting test at not-to-exceed weight, lb | One 5,000 lb actuator, fitting test |
| Forward | B | 219 | 16 | 3504 | 4660.32 | 4893.34 | 0.9787 | 4788 | Enough today, no room for growth |
| Aft | B | 219 | 1.5 | 328.5 | 436.905 | 458.75 | 0.0918 | 448.875 | Enough |
| Inboard | B | 219 | 8 | 1752 | 2330.16 | 2446.67 | 0.4893 | 2394 | Enough |
| Outboard | B | 219 | 8 | 1752 | 2330.16 | 2446.67 | 0.4893 | 2394 | Enough |
| Up | B | 219 | 4 | 876 | 1165.08 | 1223.33 | 0.2447 | 1197 | Enough |
| Down | B | 219 | 20 | 4380 | 5825.4 | 6116.67 | 1.2233 | 5985 | Not enough |
| 2. Load point for a single applied load (configuration CG) |   |   |   |   |   |   |   |   |   |
| Config |   | X, in | Y, in | Z, in |   |   |   |   |   |
| B |   | 16.4927 | 8.8558 | 22.1838 |   |   |   |   |   |
| 3. Rack flight and ground limit tests (run first, no permanent set) |   |   |   |   |   |   |   |   |   |
| Direction | Config | Weight, lb | Limit g | Limit load, lb |   |   |   |   |   |
| Forward | B | 219 | 1 | 219 |   |   |   |   |   |
| Aft | B | 219 | 1 | 219 |   |   |   |   |   |
| Inboard | B | 219 | 1 | 219 |   |   |   |   |   |
| Outboard | B | 219 | 1 | 219 |   |   |   |   |   |
| Up | B | 219 | 1 | 219 |   |   |   |   |   |
| Down | B | 219 | 3.5 | 766.5 |   |   |   |   |   |
| Load factor room in one actuator for over-strength correction, forward fitting test |   |   |   |   |   |   |   | 1.0729 |   |
| Largest single item attachment test load, lb |   |   |   |   |   |   |   | 1298.74 |   |
| Item attachment test loads are ItemLoads section 1, unchanged. Over-strength correction belongs in the test plan (EP-210 s.11.6). |   |   |   |   |   |   |   |   |   |

**Sheet: Hand\_Deflection**

| Hand loads and floor deflection |   |   |   |   |   |
|---|---|---|---|---|---|
| Hand loads are limit, not combined with inertia loads (EP-210 s.8). |   |   |   |   |   |
| 1. Hand loads |   |   |   |   |   |
| Where | Limit, lb | Ultimate, lb | Ultimate on fixed fittings (x 1.15), lb | Ultimate on released fittings (x 1.33), lb | Applied |
| Handholds, top frame, shelf front edges | 250 | 375 | 431.25 | 498.75 | Any direction a person can pull or lean, over 4 in |
| Doors and drawers, open, at the front edge | 75 | 112.5 | 129.375 | 149.625 | Down, over 2 in |
| Doors and drawers, closed, at the handle | 50 | 75 | 86.25 | 99.75 | Outward |
| Knobs, latches, small brackets | 50 | 75 | 86.25 | 99.75 | Any direction |
| Feet under a 250 lb pull inboard at the top corner |   | 498.75 | Utilization | 0.3209 | Not critical for the feet |
| 2. Movement at the top of the rack from floor springs alone (rigid rack, Configuration B) |   |   |   |   |   |
| Condition | g | Load, lb | Slide, in | Rocking at top, in | Total at top, in |
| Forward, ultimate | 16 | 3504 | 0.0195 | 0.0727 | 0.0922 |
| Sideward, ultimate | 8 | 1752 | 0.0097 | 0.1454 | 0.1552 |
| Forward, limit | 1 | 219 | 0.0012 | 0.0045 | 0.0058 |
| Sideward, limit | 1 | 219 | 0.0012 | 0.0182 | 0.0194 |
| The customer limit is 3.0 in forward or into the aisle under any certification load. What is left after these figures belongs to the frame and the item mounts. 0.03 in stud float is extra. |   |   |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |
|---|---|---|---|
| Every line should read OK. If one does not, do not use the results until it is understood. |   |   |   |
| Check | Value | Target | Result |
| Config A: forward, four foot shears add up to the applied load | 3894.24 | 3894.24 | OK |
| Config A: down, four foot compressions add up to the applied load | 4867.8 | 4867.8 | OK |
| Config A: forward, foot couple balances the overturning moment, in-lb | 90568.3 | 90568.3 | OK |
| Config B: forward, four foot shears add up to the applied load | 4660.32 | 4660.32 | OK |
| Config B: down, four foot compressions add up to the applied load | 5825.4 | 5825.4 | OK |
| Config B: forward, foot couple balances the overturning moment, in-lb | 103383 | 103383 | OK |
| Config C: forward, four foot shears add up to the applied load | 4341.12 | 4341.12 | OK |
| Config C: down, four foot compressions add up to the applied load | 5426.4 | 5426.4 | OK |
| Config C: forward, foot couple balances the overturning moment, in-lb | 99519.9 | 99519.9 | OK |
| Config A: StructureLimit at the current estimate matches Hardpoints, forward | 0.7537 | 0.7537 | OK |
| Config B: StructureLimit at the current estimate matches Hardpoints, forward | 0.8753 | 0.8753 | OK |
| Config C: StructureLimit at the current estimate matches Hardpoints, forward | 0.8331 | 0.8331 | OK |
| Config A: highest utilization is within the 0.90 cap | 0.7537 | 0.9 | OK |
| Config B: highest utilization is within the 0.90 cap | 0.8753 | 0.9 | OK |
| Config C: highest utilization is within the 0.90 cap | 0.8331 | 0.9 | OK |
| Config A: design weight is within the customer limit, lb | 183 | 230 | OK |
| Config B: design weight is within the customer limit, lb | 219 | 230 | OK |
| Config C: design weight is within the customer limit, lb | 204 | 230 | OK |
| Config A: design weight is within the not-to-exceed weight, lb | 183 | 225 | OK |
| Config B: design weight is within the not-to-exceed weight, lb | 219 | 225 | OK |
| Config C: design weight is within the not-to-exceed weight, lb | 204 | 225 | OK |
| Config B with the structure at its limit is inside the weight and CG limits (1 = yes) | 1 | 1 | OK |
| Emergency landing loads cover flight and ground ultimate loads in every direction (count) | 6 | 6 | OK |
| Configuration B governs every hardpoint direction (count; the foot table relies on it) | 6 | 6 | OK |
| OPEN FINDING, not an arithmetic check: rigid-rack first frequency, Config B upper bound, Hz | 28.6951 | 28.934 | NOT MET |
