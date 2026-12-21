# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DRR-25-114-03\_R2\_Check\_Calcs.xlsx

[Open the file](output/DRR-25-114-03_R2_Check_Calcs.xlsx) · Excel workbook, 50 KB

**Sheet: Summary**

| Line 14 case packer: check calculations, Tri-Basin Rev B |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Review record |   | DRR-25-114-03, Round 2. Project CP-25-114 |   |   |   |   |   |   |   |
| Package |   | TBA-2417-CALC-001, GA-01 and E01, all Rev B |   |   |   |   |   |   |   |
| Against |   | URS-L14-022 Rev 3, SKU list Issue 9, KM25-DS-04 |   |   |   |   |   |   |   |
| Reviewer |   | Igor Hill |   |   |   |   |   |   |   |
| No. | Check | Governing case | Tri-Basin prints | This check | Limit | Unit | Result | EF-118 comment | Where the difference comes from |
| 1 | J4/J5 static moment | VC-7505 on CP-12 | 40.9 | 49.0055 | 46.8 | Nm | FAIL | B-01 | Tri-Basin used the E01 Rev A tool: 11.69 kg, 260 mm long. Rev B is 13.52 kg, 300 mm. |
| 2 | Total wrist mass | VC-7505 on CP-12 | 15.55 | 17.384 | 22.5 | kg | PASS | B-01 | Same cause. Passes. |
| 3 | J4/J5 inertia | VC-7505 on CP-12 | 1.51 | 1.8947 | 2.16 | kg·m² | PASS | B-01 | Same cause. Passes. |
| 4 | J6 moment | VC-1030 on CP-8 | 0.57 | 0.6264 | 28.8 | Nm | PASS | B-01 | Tri-Basin's 0.57 is for VC-7505. |
| 5 | J6 inertia | VC-7505 on CP-12 | 0.27 | 0.2756 | 1.08 | kg·m² | PASS | B-01 | Passes. |
| 6 | Vacuum safety factor, vertical | VC-7505 on CP-12 | 7.9 | 7.925 | 2 | - | PASS | A-02 | Agrees. |
| 7 | Vacuum safety factor, horizontal | VC-7505 on CP-12 | 3.3 | 3.3267 | 2 | - | PASS | A-02 | Agrees. |
| 8 | Cycle time, CP-12 at 160/min | 50 mL SKUs on CP-12 | 3.95 | 3.95 | 4.05 | s | PASS | B-04 | Agrees. Simulation payload was 15.6 kg; as drawn 16.1 to 16.2 kg here, 17.4 kg with VC-7505. |
| 9 | Cycle time, CP-8 at 120/min | VC-1030, VC-1034 on CP-8 | 3.95 | 3.95 | 3.6 | s | FAIL | B-03 | Tri-Basin checked only 160/min on CP-12. Eight per pick at 120/min gives a shorter takt. |
| 10 | Case indexing inside the robot-clear window | All | 2.78 | 2.78 | 1.85 | s | PASS | - | Agrees. |
| 11 | Reach | R1 reject table | 0.736 | 0.736 | 0.9 | - | PASS | A-07 | Agrees. P1 moves to 64.8% with the 300 mm tool. |
| 12 | Light curtain distance: required against shown | 75 mL SKUs on CP-12 | 824 | 936 | 830 | mm | FAIL | B-02 | Load is 69.5%, so the 100% stop-time column applies: 0.46 s, not 0.39 s. |
| 13 | Compressed air | CP-8 at 15 cycles/min | 12.4 | 12.5338 | 15 | SCFM | PASS | A-08 | Agrees. Tri-Basin used 13.3 cycles/min. |
| 14 | Gap under fence panels | All sides | 150 | 230 | 180 | mm | FAIL | A-06 | 150 is in the response only. Detail A still reads 230. |
| 15 | Fence panel top | All sides | - | 2200 | 2000 | mm | PASS | - |   |
| 16 | E01 mass table against BOM | CP-12 | - | 13.52 | 13.52 | kg | PASS | - | Table and BOM agree. |
| How to read this file |   |   |   |   |   |   |   |   |   |
| Each sheet recalculates from its typed cells, mostly on Inputs and SKU. To trace a number, click it and follow the cell references; the source document is beside each input. |   |   |   |   |   |   |   |   |   |
| Cream cells with blue text are typed in. "Tri-Basin prints" values are copied from CALC-001 Rev B or, for the fence gap, from the A-06 response. |   |   |   |   |   |   |   |   |   |
| To test a lighter or shorter gripper, change the two trial cells in Wrist section 3. |   |   |   |   |   |   |   |   |   |
| Clamp dimensions and the case size on Drawings are scaled off the drawings, not stated on them. They back a question to the vendor (B-06) and are marked ASK, not FAIL. |   |   |   |   |   |   |   |   |   |
| Not checked: pedestal, anchors and seismic (structural engineer). Not in the package: SIM-03 report, GA-02, supplier sheets for cups, curtain and changer. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Inputs with their sources. SKU data, cycle elements and the BOM are typed on their own sheets. Blue on cream = typed in. Everything else is a formula. |   |   |   |   |   |   |
| Acceptance limits (URS-L14-022 Rev 3) |   |   |   |   |   |   |
| Item | Value |   |   |   | Unit | Source |
| Wrist load, share of maker allowable | 0.9 |   |   |   | - | URS 4.2 |
| Vacuum safety factor, minimum | 2 |   |   |   | - | URS 4.3 |
| Friction coefficient, varnished carton | 0.4 |   |   |   | - | URS 4.3 |
| Working vacuum | 60000 |   |   |   | Pa | URS 4.3, no deeper than -60 kPa |
| Reach, share of envelope | 0.9 |   |   |   | - | URS 4.5 |
| Cycle, share of pick takt | 0.9 |   |   |   | - | URS 3.2 |
| Approach speed K, first pass | 2000 |   |   |   | mm/s | URS 5.2 |
| Approach speed K if first S exceeds 500 mm | 1600 |   |   |   | mm/s | URS 5.2 |
| Floor on S when K = 1600 is used | 500 |   |   |   | mm | URS 5.2 |
| Gap under fence panels, maximum | 180 |   |   |   | mm | URS 5.5 |
| Panel top, minimum | 2000 |   |   |   | mm | URS 5.5 |
| Compressed air, maximum average | 15 |   |   |   | SCFM | URS 6.1, includes 20% leakage |
| Leakage allowance | 0.2 |   |   |   | - | URS 6.1 |
| Robot KM-25/18 (data sheet KM25-DS-04) |   |   |   |   |   |   |
| Item | Value |   |   |   | Unit | Source |
| Payload at flange | 25 |   |   |   | kg | Table 1 |
| Distance d, J5 axis to flange face | 100 |   |   |   | mm | Table 1 |
| Allowable static moment J4, J5 | 52 |   |   |   | Nm | Table 2 |
| Allowable static moment J6 | 32 |   |   |   | Nm | Table 2 |
| Allowable inertia J4, J5 | 2.4 |   |   |   | kg·m² | Table 2 |
| Allowable inertia J6 | 1.2 |   |   |   | kg·m² | Table 2 |
| Gravity | 9.81 |   |   |   | m/s² | Same value as CALC-001 |
| Working envelope at the wrist centre (data sheet Table 3) |   |   |   |   |   |   |
| Height above base, mm | Max. horizontal radius, mm |   |   |   | Unit | Source |
| 0 | 1753 |   |   |   | mm | Table 3 |
| 200 | 1803 |   |   |   | mm | Table 3 |
| 400 | 1828 |   |   |   | mm | Table 3 |
| 600 | 1828 |   |   |   | mm | Table 3 |
| 800 | 1805 |   |   |   | mm | Table 3 |
| 1000 | 1756 |   |   |   | mm | Table 3 |
| 1200 | 1681 |   |   |   | mm | Table 3 |
| 1400 | 1573 |   |   |   | mm | Table 3 |
| Category 1 stopping time, 100% speed, maximum extension (data sheet Table 4) |   |   |   |   |   |   |
| Axis | 33% load | 66% load | 100% load |   | Unit | Source |
| Column upper bound, load / 25 kg | 0.33 | 0.66 | 1 |   | - | Next higher column applies. No interpolation. |
| J1 | 0.31 | 0.39 | 0.46 |   | s | Table 4, Category 1 (GA-01: RC1 protective stop is Cat 1, SS1) |
| J2 | 0.27 | 0.33 | 0.4 |   | s | Table 4, Category 1 (GA-01: RC1 protective stop is Cat 1, SS1) |
| J3 | 0.2 | 0.24 | 0.29 |   | s | Table 4, Category 1 (GA-01: RC1 protective stop is Cat 1, SS1) |
| Slowest of J1, J2, J3 | 0.31 | 0.39 | 0.46 |   | s | URS 5.3 |
| Acceleration against payload setting (data sheet Table 5) |   |   |   |   |   |   |
| Payload set, kg | Acceleration, % of max |   |   |   | Unit | Source |
| 12 | 1 |   |   |   | - | Table 5 |
| 16 | 0.96 |   |   |   | - | Table 5 |
| 20 | 0.91 |   |   |   | - | Table 5 |
| 25 | 0.85 |   |   |   | - | Table 5 |
| EOAT mass properties |   |   |   |   |   |   |
| Item | CP-12, E01 Rev B | CP-8, E01 Rev B | CP-12, E01 Rev A | CP-8, E01 Rev A | Unit | Source |
| Tool mass | 13.52 | 12.77 | 11.69 | 10.94 | kg | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| CoG X | 4 | 5 | 5 | 5 | mm | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| CoG Y | 0 | 0 | 0 | 0 | mm | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| CoG Z from flange | 144 | 138 | 125 | 120 | mm | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| Ixx about tool CoG | 0.125 | 0.12 | 0.085 | 0.083 | kg·m² | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| Iyy about tool CoG | 0.276 | 0.25 | 0.236 | 0.213 | kg·m² | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| Izz about tool CoG | 0.201 | 0.187 | 0.196 | 0.182 | kg·m² | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| Tool length, flange to cup face | 300 | 300 | 260 | 260 | mm | Rev B: E01 Rev B mass table and front view. Rev A: values printed in CALC-001 Rev B section 2.1 |
| Cup plates |   |   |   |   |   |   |

… (45 more rows in the original file)

**Sheet: SKU**

| Line 14 SKUs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from L14\_SKU\_List\_Issue9.xlsx (01/05/2026). VC-5040 is discontinued: shown, but left out of every governing case. |   |   |   |   |   |   |   |   |   |
| SKU | Description | L, mm | W, mm | H, mm | Carton, kg | Cartons per pick | Rate, cartons/min | Cup plate | Status |
| VC-5010 | Hydra Cream 50 mL, glass jar | 74 | 74 | 64 | 0.218 | 12 | 160 | CP-12 | Active |
| VC-5012 | Hydra Cream Fragrance Free 50 mL, glass jar | 74 | 74 | 64 | 0.218 | 12 | 160 | CP-12 | Active |
| VC-5022 | Overnight Balm 50 mL, dbl-wall jar | 74 | 74 | 70 | 0.24 | 12 | 150 | CP-12 | Active |
| VC-5031 | Vit C Day Cream 50 mL, glass jar | 74 | 74 | 64 | 0.221 | 12 | 160 | CP-12 | Active |
| VC-5040 | Retinol Night Cream 50 mL, glass jar | 74 | 74 | 64 | 0.224 | 12 | 160 | CP-12 | Disc. 11/25 |
| VC-7505 | Firming Cream 75 mL, glass jar | 75 | 75 | 78 | 0.322 | 12 | 120 | CP-12 | Active |
| VC-7511 | Neck + Decollete Cream 75 mL, glass jar | 75 | 75 | 78 | 0.308 | 12 | 120 | CP-12 | Active |
| VC-1030 | Body Creme 100 mL, glass jar | 106 | 106 | 80 | 0.418 | 8 | 120 | CP-8 | Active |
| VC-1034 | Body Creme Unscented 100 mL, glass jar | 106 | 106 | 80 | 0.415 | 8 | 120 | CP-8 | Active |
| VC-2040 | Body Butter 200 mL, PET jar | 106 | 106 | 84 | 0.286 | 8 | 100 | CP-8 | Active |
| VC-2044 | Sugar Scrub 200 mL, PET jar | 106 | 106 | 84 | 0.372 | 8 | 90 | CP-8 | Active |
| VC-2051 | Repair Hair Mask 200 mL, PET jar | 106 | 106 | 84 | 0.279 | 8 | 100 | CP-8 | Active |

**Sheet: Wrist**

| Wrist load (URS 4.2, CALC-001 section 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M = g·m·√((Z+d)²+X²+Y²) with the combined CoG, per the data sheet. Tool is E01 Rev B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1  All SKUs with the tool as drawn, E01 Rev B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Status | Plate | Product, kg | Tool, kg | Total, kg | Product CoG Z, mm | Combined Z, mm | Combined X, mm | J4/J5 moment, Nm | Share of 90% limit | J6 moment, Nm | J4/J5 inertia, kg·m² | J6 inertia, kg·m² | Load ratio | Mass |
| VC-5010 | Active | CP-12 | 2.616 | 13.52 | 16.136 | 332 | 174.479 | 3.3515 | 43.4517 | 0.9285 | 0.5305 | 1.6156 | 0.2516 | 0.6454 | PASS |
| VC-5012 | Active | CP-12 | 2.616 | 13.52 | 16.136 | 332 | 174.479 | 3.3515 | 43.4517 | 0.9285 | 0.5305 | 1.6156 | 0.2516 | 0.6454 | PASS |
| VC-5022 | Active | CP-12 | 2.88 | 13.52 | 16.4 | 335 | 177.542 | 3.2976 | 44.6551 | 0.9542 | 0.5305 | 1.6772 | 0.2567 | 0.656 | PASS |
| VC-5031 | Active | CP-12 | 2.652 | 13.52 | 16.172 | 332 | 174.83 | 3.3441 | 43.6042 | 0.9317 | 0.5305 | 1.6229 | 0.2523 | 0.6469 | PASS |
| VC-5040 | Disc. 11/25 | CP-12 | 2.688 | 13.52 | 16.208 | 332 | 175.179 | 3.3366 | 43.7568 | 0.935 | 0.5305 | 1.6303 | 0.253 | 0.6483 | PASS |
| VC-7505 | Active | CP-12 | 3.864 | 13.52 | 17.384 | 339 | 187.343 | 3.1109 | 49.0055 | 1.0471 | 0.5305 | 1.8947 | 0.2756 | 0.6954 | PASS |
| VC-7511 | Active | CP-12 | 3.696 | 13.52 | 17.216 | 339 | 185.863 | 3.1413 | 48.2821 | 1.0317 | 0.5305 | 1.8594 | 0.2724 | 0.6886 | PASS |
| VC-1030 | Active | CP-8 | 3.344 | 12.77 | 16.114 | 340 | 179.919 | 3.9624 | 44.2536 | 0.9456 | 0.6264 | 1.6749 | 0.2523 | 0.6446 | PASS |
| VC-1034 | Active | CP-8 | 3.32 | 12.77 | 16.09 | 340 | 179.68 | 3.9683 | 44.15 | 0.9434 | 0.6264 | 1.6698 | 0.2519 | 0.6436 | PASS |
| VC-2040 | Active | CP-8 | 2.288 | 12.77 | 15.058 | 342 | 168.997 | 4.2403 | 39.7409 | 0.8492 | 0.6264 | 1.4576 | 0.2318 | 0.6023 | PASS |
| VC-2044 | Active | CP-8 | 2.976 | 12.77 | 15.746 | 342 | 176.556 | 4.055 | 42.7237 | 0.9129 | 0.6264 | 1.6031 | 0.2452 | 0.6298 | PASS |
| VC-2051 | Active | CP-8 | 2.232 | 12.77 | 15.002 | 342 | 168.351 | 4.2561 | 39.4981 | 0.844 | 0.6264 | 1.4457 | 0.2307 | 0.6001 | PASS |
| Max, Active |   |   | 3.864 | 13.52 | 17.384 |   |   |   | 49.0055 | 1.0471 | 0.6264 | 1.8947 | 0.2756 | 0.6954 |   |
| 90% limit |   |   |   |   | 22.5 |   |   |   | 46.8 |   | 28.8 | 2.16 | 1.08 |   |   |
| 2  Same method with the E01 Rev A tool: reproduces CALC-001 Rev B, so the difference is the tool data, not the method |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   |   | Product, kg | Tool, kg | Total, kg | Product CoG Z, mm | Combined Z, mm | Combined X, mm | J4/J5 moment, Nm | CALC-001 prints, Nm | J6 moment, Nm | J4/J5 inertia, kg·m² | CALC-001 prints, kg·m² | J6 inertia, kg·m² | CALC-001 prints, kg·m² |
| VC-7505 / CP-12 |   |   | 3.864 | 11.69 | 15.554 | 299 | 168.226 | 3.7579 | 40.9312 | 40.9 | 0.5734 | 1.5119 | 1.51 | 0.2707 | 0.27 |
| VC-1030 / CP-8 |   |   | 3.344 | 10.94 | 14.284 | 300 | 162.139 | 3.8295 | 36.7365 | 36.7 | 0.5366 | 1.3313 | 1.33 | 0.2473 | 0.25 |
| 3  What it takes to bring VC-7505 / CP-12 inside the limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity |   |   |   | Value | Unit | Basis |   |   |   |   |   |   |   |   |   |
| Moment over the limit |   |   |   | 2.2055 | Nm | Section 1, VC-7505 |   |   |   |   |   |   |   |   |   |
| Mass to remove at the present tool CoG, length unchanged |   |   |   | 0.9214 | kg | Excess / (g x (tool Z + d)). Ignores the few mm of X offset. |   |   |   |   |   |   |   |   |   |
| Or shortening with mass unchanged |   |   |   | 12.933 | mm | Excess / (g x total mass), everything below the flange moving up together |   |   |   |   |   |   |   |   |   |
| Mass to remove to stay in the 66% stop-time column |   |   |   | 0.884 | kg | Total mass - 0.66 x 25 kg. See Separation. |   |   |   |   |   |   |   |   |   |
| If the changer is deleted: J4/J5 moment |   |   |   | 40.9312 | Nm | Section 2. Without items 2 and 3 the tool is the Rev A tool, 11.69 kg and 260 mm |   |   |   |   |   |   |   |   |   |
| If the changer is deleted: mass left for cup plate latches |   |   |   | 0.946 | kg | Before the total leaves the 66% stop-time column |   |   |   |   |   |   |   |   |   |
| Trial: mass removed at tool CoG |   |   |   | 0.95 | kg | Change this cell to test a redesign |   |   |   |   |   |   |   |   |   |
| Trial: tool shortened by |   |   |   | 0 | mm | Change this cell to test a redesign |   |   |   |   |   |   |   |   |   |
| Trial: total mass |   |   |   | 16.434 | kg |   |   |   |   |   |   |   |   |   |   |
| Trial: J4/J5 moment |   |   |   | 46.7287 | Nm |   |   |   |   |   |   |   |   |   |   |
| Trial: J4/J5 moment check |   |   |   | PASS |   | Against 90% of 52 Nm |   |   |   |   |   |   |   |   |   |
| Trial: stop-time column |   |   |   | 0.66 |   | 66% keeps the 824 mm result. 100% gives 936 mm. |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Vacuum**

| Vacuum holding (URS 4.3, CALC-001 section 3) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One cup per carton, cup above carton. Horizontal: friction μ(F - m·g) must carry m·a, so F = m(g + a/μ). |   |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Status | Plate | Carton, kg | Cup force, N | Vertical demand, N | Horizontal demand, N | Both at once, N | SF vertical | SF horizontal | SF both at once | Horizontal accel. at SF 2.0, m/s² | Result |
| VC-5010 | Active | CP-12 | 0.218 | 48 | 4.1006 | 9.7686 | 11.7306 | 11.7057 | 4.9137 | 4.0919 | 40.1127 | PASS |
| VC-5012 | Active | CP-12 | 0.218 | 48 | 4.1006 | 9.7686 | 11.7306 | 11.7057 | 4.9137 | 4.0919 | 40.1127 | PASS |
| VC-5022 | Active | CP-12 | 0.24 | 48 | 4.5144 | 10.7544 | 12.9144 | 10.6326 | 4.4633 | 3.7168 | 36.076 | PASS |
| VC-5031 | Active | CP-12 | 0.221 | 48 | 4.157 | 9.903 | 11.892 | 11.5468 | 4.847 | 4.0363 | 39.5149 | PASS |
| VC-5040 | Disc. 11/25 | CP-12 | 0.224 | 48 | 4.2134 | 10.0374 | 12.0534 | 11.3921 | 4.7821 | 3.9823 | 38.9331 | n/a |
| VC-7505 | Active | CP-12 | 0.322 | 48 | 6.0568 | 14.4288 | 17.3268 | 7.925 | 3.3267 | 2.7703 | 25.8897 | PASS |
| VC-7511 | Active | CP-12 | 0.308 | 48 | 5.7935 | 13.8015 | 16.5735 | 8.2852 | 3.4779 | 2.8962 | 27.2448 | PASS |
| VC-1030 | Active | CP-8 | 0.418 | 75 | 7.8626 | 18.7306 | 22.4926 | 9.5389 | 4.0041 | 3.3344 | 31.9612 | PASS |
| VC-1034 | Active | CP-8 | 0.415 | 75 | 7.8061 | 18.5962 | 22.3312 | 9.6078 | 4.0331 | 3.3585 | 32.2206 | PASS |
| VC-2040 | Active | CP-8 | 0.286 | 75 | 5.3797 | 12.8157 | 15.3897 | 13.9414 | 5.8522 | 4.8734 | 48.5236 | PASS |
| VC-2044 | Active | CP-8 | 0.372 | 75 | 6.9973 | 16.6693 | 20.0173 | 10.7184 | 4.4993 | 3.7468 | 36.3986 | PASS |
| VC-2051 | Active | CP-8 | 0.279 | 75 | 5.248 | 12.502 | 15.013 | 14.2912 | 5.999 | 4.9957 | 49.8394 | PASS |
| Min, Active |   |   |   |   |   |   |   | 7.925 | 3.3267 | 2.7703 | 25.8897 |   |
| Result: Tri-Basin's method and numbers are confirmed (3.3 minimum, VC-7505). "Both at once" is not a URS case; it is there to show the margin does not depend on the two peaks being apart. The supplier sheet behind the suction areas was not in the package. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cycle**

| Cycle time (URS 3.2 to 3.4, CALC-001 section 4) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pick takt = 60 x cartons per pick / line rate. Cycle must be no more than 90% of it for every Active SKU. |   |   |   |   |   |   |   |   |
| 1  Element times as reported (SIM-03) |   |   |   |   |   |   |   |   |
| No. | Element | Time, s | Cumulative, s | Robot motion? (1 = yes) |   |   |   |   |
| 1 | Descend to pick | 0.32 | 0.32 | 1 |   |   |   |   |
| 2 | Vacuum on, build to -60 kPa | 0.25 | 0.57 | 0 |   |   |   |   |
| 3 | Squaring clamp close | 0.2 | 0.77 | 0 |   |   |   |   |
| 4 | Lift clear of infeed | 0.34 | 1.11 | 1 |   |   |   |   |
| 5 | Transfer to case | 0.78 | 1.89 | 1 |   |   |   |   |
| 6 | Descend into case | 0.42 | 2.31 | 1 |   |   |   |   |
| 7 | Settle, clamp open | 0.15 | 2.46 | 0 |   |   |   |   |
| 8 | Vacuum off, blow-off | 0.2 | 2.66 | 0 |   |   |   |   |
| 9 | Retract from case | 0.4 | 3.06 | 1 |   |   |   |   |
| 10 | Return to infeed | 0.74 | 3.8 | 1 |   |   |   |   |
| 11 | Infeed ready handshake | 0.15 | 3.95 | 0 |   |   |   |   |
|   | Total | 3.95 |   |   |   |   |   |   |
|   | of which motion | 3 |   |   |   |   |   |   |
|   | of which dwell | 0.95 |   |   |   |   |   |   |
|   | Window for case indexing (10, 11, 1 to 5) | 2.78 |   | PASS |   |   |   |   |
| 2  Against takt, every SKU |   |   |   |   |   |   |   |   |
| SKU | Description | Status | Cartons per pick | Rate, cartons/min | Pick takt, s | 90% limit, s | Cycle over limit, s | Result |
| VC-5010 | Hydra Cream 50 mL, glass jar | Active | 12 | 160 | 4.5 | 4.05 | -0.1 | PASS |
| VC-5012 | Hydra Cream Fragrance Free 50 mL, glass jar | Active | 12 | 160 | 4.5 | 4.05 | -0.1 | PASS |
| VC-5022 | Overnight Balm 50 mL, dbl-wall jar | Active | 12 | 150 | 4.8 | 4.32 | -0.37 | PASS |
| VC-5031 | Vit C Day Cream 50 mL, glass jar | Active | 12 | 160 | 4.5 | 4.05 | -0.1 | PASS |
| VC-5040 | Retinol Night Cream 50 mL, glass jar | Disc. 11/25 | 12 | 160 | 4.5 | 4.05 | -0.1 | n/a |
| VC-7505 | Firming Cream 75 mL, glass jar | Active | 12 | 120 | 6 | 5.4 | -1.45 | PASS |
| VC-7511 | Neck + Decollete Cream 75 mL, glass jar | Active | 12 | 120 | 6 | 5.4 | -1.45 | PASS |
| VC-1030 | Body Creme 100 mL, glass jar | Active | 8 | 120 | 4 | 3.6 | 0.35 | FAIL |
| VC-1034 | Body Creme Unscented 100 mL, glass jar | Active | 8 | 120 | 4 | 3.6 | 0.35 | FAIL |
| VC-2040 | Body Butter 200 mL, PET jar | Active | 8 | 100 | 4.8 | 4.32 | -0.37 | PASS |
| VC-2044 | Sugar Scrub 200 mL, PET jar | Active | 8 | 90 | 5.3333 | 4.8 | -0.85 | PASS |
| VC-2051 | Repair Hair Mask 200 mL, PET jar | Active | 8 | 100 | 4.8 | 4.32 | -0.37 | PASS |
| Lowest, Active |   |   |   |   | 4 | 3.6 | 0.35 |   |
| 3  Effect of the payload used in the simulation (estimate only; URS 3.4 still needs the rerun) |   |   |   |   |   |   |   |   |
| Case |   | Payload, kg | Acceleration, % | Cycle if moves scale with √(1/a), s | Cycle if moves scale with 1/a, s | 90% limit for that SKU, s | Within limit? |   |
| SIM-03 as run |   | 15.6 | 0.964 | 3.95 | 3.95 |   |   |   |
| CP-12, VC-5031 (heaviest at 160/min) |   | 16.172 | 0.9578 | 3.9596 | 3.9693 | 4.05 | yes |   |
| CP-12, VC-7505 (heaviest pick) |   | 17.384 | 0.9427 | 3.9837 | 4.0178 | 5.4 | yes |   |
| CP-8, VC-1030 |   | 16.114 | 0.9586 | 3.9585 | 3.967 | 3.6 | no |   |
| Result: 3.95 s meets the 4.05 s limit at 160 cartons/min, but VC-1030 and VC-1034 pick 8 at 120 cartons/min, so their limit is 3.60 s. Tri-Basin took the fastest carton rate as the worst case; with 8 cartons per pick it is not. No separate CP-8 cycle was submitted. The wrong simulation payload adds … |   |   |   |   |   |   |   |   |

**Sheet: Reach**

| Reach (URS 4.5, CALC-001 section 5) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Wrist height above base = carton top + tool length + d - base. Envelope = smaller of the two adjacent rows in data sheet Table 3. |   |   |   |   |   |   |   |   |   |
| Station | Carton | Carton H, mm | Tool length, mm | Carton top above floor, mm | Wrist above base, mm | Radius, mm | Envelope, mm | Use | Result |
| Tool length 300, E01 Rev B |   |   |   |   |   |   |   |   |   |
| P1 pick | VC-7505 | 78 | 300 | 1028 | 828 | 1137.72 | 1756 | 0.6479 | PASS |
| C1 case, lower layer | VC-7505 | 78 | 300 | 858 | 658 | 970.824 | 1805 | 0.5379 | PASS |
| C1 case, upper layer | VC-7505 | 78 | 300 | 936 | 736 | 970.824 | 1805 | 0.5379 | PASS |
| R1 reject table | VC-7505 | 78 | 300 | 978 | 778 | 1328.53 | 1805 | 0.736 | PASS |
| P1 pick | Lowest, Active | 64 | 300 | 1014 | 814 | 1137.72 | 1756 | 0.6479 | PASS |
| C1 case, lower layer | Lowest, Active | 64 | 300 | 844 | 644 | 970.824 | 1805 | 0.5379 | PASS |
| C1 case, upper layer | Lowest, Active | 64 | 300 | 908 | 708 | 970.824 | 1805 | 0.5379 | PASS |
| R1 reject table | Lowest, Active | 64 | 300 | 964 | 764 | 1328.53 | 1805 | 0.736 | PASS |
| P1 pick | Tallest, Active | 84 | 300 | 1034 | 834 | 1137.72 | 1756 | 0.6479 | PASS |
| C1 case, lower layer | Tallest, Active | 84 | 300 | 864 | 664 | 970.824 | 1805 | 0.5379 | PASS |
| C1 case, upper layer | Tallest, Active | 84 | 300 | 948 | 748 | 970.824 | 1805 | 0.5379 | PASS |
| R1 reject table | Tallest, Active | 84 | 300 | 984 | 784 | 1328.53 | 1805 | 0.736 | PASS |
| Highest use |   |   |   |   |   |   |   | 0.736 | PASS |
| Tool length 260 as in CALC-001 (prints 63.0%, 53.8%, 73.6%) |   |   |   |   |   |   |   |   |   |
| P1 pick | VC-7505 | 78 | 260 | 1028 | 788 | 1137.72 | 1805 | 0.6303 | PASS |
| C1 case, lower layer | VC-7505 | 78 | 260 | 858 | 618 | 970.824 | 1805 | 0.5379 | PASS |
| R1 reject table | VC-7505 | 78 | 260 | 978 | 738 | 1328.53 | 1805 | 0.736 | PASS |
| Result: reach passes by a wide margin. The 300 mm tool lifts the wrist at P1 above 800 mm, so the envelope row changes from 1805 to 1756 mm and P1 goes from 63.0% to 64.8%. R1 still governs. |   |   |   |   |   |   |   |   |   |

**Sheet: Separation**

| Light curtain separation (URS 5.2 to 5.4, CALC-001 section 6) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S = K·T + C, C = 8(d - 14). T = curtain + safety controller + robot Category 1 stop, slowest of J1 to J3, load column for tool plus product. |   |   |   |   |   |   |   |   |   |   |   |
| 1  Every SKU with the tool as drawn, E01 Rev B |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Status | Load, kg | Load ratio | Stop-time column | Robot stop, s | Total T, s | S at K = 2000, mm | S required, mm | Shown on GA-01, mm | Margin, mm | Result |
| VC-5010 | Active | 16.136 | 0.6454 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-5012 | Active | 16.136 | 0.6454 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-5022 | Active | 16.4 | 0.656 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-5031 | Active | 16.172 | 0.6469 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-5040 | Disc. 11/25 | 16.208 | 0.6483 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | n/a |
| VC-7505 | Active | 17.384 | 0.6954 | 1 | 0.46 | 0.505 | 1138 | 936 | 830 | -106 | FAIL |
| VC-7511 | Active | 17.216 | 0.6886 | 1 | 0.46 | 0.505 | 1138 | 936 | 830 | -106 | FAIL |
| VC-1030 | Active | 16.114 | 0.6446 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-1034 | Active | 16.09 | 0.6436 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-2040 | Active | 15.058 | 0.6023 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-2044 | Active | 15.746 | 0.6298 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| VC-2051 | Active | 15.002 | 0.6001 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| Max, Active |   | 17.384 | 0.6954 |   |   |   |   | 936 | 830 | -106 | FAIL |
| 2  CALC-001 as submitted (15.55 kg, E01 Rev A): reproduces 824 mm |   |   |   |   |   |   |   |   |   |   |   |
| VC-7505 Rev A | As CALC | 15.554 | 0.6222 | 0.66 | 0.39 | 0.435 | 998 | 824 | 830 | 6 | PASS |
| 3  Ways to close the gap |   |   |   |   |   |   |   |   |   |   |   |
| Option |   |   | Robot stop, s | C, mm | S required, mm | Distance to show, mm | Margin, mm | Result | Remark |   |   |
| a  Curtain or space limit moved to give the full distance |   |   | 0.46 | 128 | 936 | 936 | 0 | PASS | Covers any load to 25 kg, so it does not depend on the gripper redesign. +Y limit would be at most the value in row 32 if the fence stays put. |   |   |
| b  Total kept at 16.5 kg or less, 830 mm unchanged |   |   | 0.39 | 128 | 824 | 830 | 6 | PASS | Passes on paper with almost no margin for the measured stop time, URS 5.7. |   |   |
| c  14 mm resolution curtain, 830 mm unchanged |   |   | 0.46 | 0 | 808 | 830 | 22 | PASS | Only if its response stays near 15 ms; finer curtains are often slower. Limit in row 31. |   |   |
| Added distance needed, option a |   |   |   | 106 | mm |   |   |   |   |   |   |
| Stop-time margin left in option b |   |   |   | 3.75 | ms |   |   |   |   |   |   |
| Slowest curtain response allowed in option c |   |   |   | 28.75 | ms |   |   |   |   |   |   |
| +Y space limit if only the limit moves, option a |   |   |   | 1444 | mm |   |   |   |   |   |   |
| CP-8 tool edge at R1 (plate depth 2 x 108, long side along X) |   |   |   | 1358 | mm |   |   |   |   |   |   |
| Result: with the Rev B tool both 75 mL SKUs load the flange above 66%, so the 100% stop-time column applies and 936 mm is needed. 830 mm is short by 106 mm. The 50 mL and CP-8 SKUs stay in the 66% column, but the guard has to suit the heaviest Active SKU. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Air**

| Compressed air (URS 6.1, CALC-001 section 7) |   |   |   |   |
|---|---|---|---|---|
| CALC-001 uses 13.3 cycles/min (CP-12). The 8-up SKUs run faster, so both are checked. |   |   |   |   |
| Item | CP-12 at 160/min | CP-8 at 120/min | Unit | Basis |
| Cycles per minute | 13.3333 | 15 | 1/min | Rate / cartons per pick |
| Ejectors | 276 | 276 | NL/min | Continuous, worst case |
| Blow-off | 14.6667 | 16.5 | NL/min |   |
| Clamp cylinders, per cycle | 0.2199 | 0.2199 | NL | Swept volume, both strokes, absolute pressure, rod ignored. CALC-001 prints 0.22. |
| Clamp cylinders | 2.9322 | 3.2987 | NL/min |   |
| Subtotal | 293.599 | 295.799 | NL/min |   |
| With leakage | 352.319 | 354.958 | NL/min | URS 6.1 |
| Demand | 12.4406 | 12.5338 | SCFM | CALC-001 prints 12.4 |
| Demand if NL is at 0 °C and SCF at 20 °C | 13.3515 | 13.4516 | SCFM | CALC-001 does not state the reference condition. Passes either way. |
| Result | PASS | PASS |   | Against 15 SCFM, higher of the two figures |

**Sheet: Drawings**

| Drawing checks: E01 and GA-01 |   |   |   |   |   |
|---|---|---|---|---|---|
| Dimension checks, mass tally and agreement between the three documents. |   |   |   |   |   |
| 1  E01 Rev B mass tally |   |   |   |   |   |
| Item | CP-12, kg | CP-8, kg | In Rev A? |   |   |
| 1 Flange adapter plate | 0.92 | 0.92 | 1 |   |   |
| 2 Quick changer, robot side | 1.05 | 1.05 | 0 |   |   |
| 3 Quick changer, tool side | 0.78 | 0.78 | 0 |   |   |
| 4 Main frame | 3.1 | 3.1 | 1 |   |   |
| 5 Ejector module | 1.45 | 1.45 | 1 |   |   |
| 6 Manifold and hose | 0.72 | 0.72 | 1 |   |   |
| 7 Squaring clamp | 1.6 | 1.6 | 1 |   |   |
| 8A / 8B Cup plate | 3.35 | 2.6 | 1 |   |   |
| 9 Hardware, sensor, dress | 0.55 | 0.55 | 1 |   |   |
| Sum of BOM | 13.52 | 12.77 |   |   |   |
| E01 mass table | 13.52 | 12.77 | PASS |   |   |
| Sum without the changer (Rev A items) | 11.69 | 10.94 |   |   |   |
| Tool mass used in CALC-001 Rev B | 11.69 | 10.94 | = Rev A tool |   |   |
| 2  Dimension checks |   |   |   |   |   |
| Check | Found | Limit | Result | Unit | Basis |
| Gap under fence panels | 230 | 180 | FAIL | mm | GA-01 Detail A against URS 5.5. The response to A-06 says 150 mm, the drawing does not show it. |
| Fence panel top | 2200 | 2000 | PASS | mm | GA-01 Detail A against URS 5.5 |
| Rear fence to -Y space limit | 350 | 200 | PASS | mm | Fence at Y = 1550 + 830 - 4080 = -1700. 200 mm is the ISO 13857:2019 Table 4 distance for square mesh over 30 up to 40 mm. Mesh size is not on GA-01; over 40 mm would need 850 mm. |
| Clamp pads, inner faces, open | 496 |   |   | mm | Scaled from E01 front view (1:3): 520 overall less two 12 mm pads |
| Clamp pads, inner faces, closed | 446 |   |   | mm | One 25 mm cylinder per side |
| 12-up row length, 75 mm cartons | 450 | 446 | PASS | mm | Row must be at least the closed gap for the pads to touch it |
| 8-up row length, at cup pitch | 430 | 446 | ASK | mm | Pads stop short of the cartons, so CP-8 picks are not squared, if the scaled 496 mm is right |
| Closed pads, outside width, 75 mm cartons | 474 |   |   | mm | Pads closed on a 450 mm row |
| Case length as drawn on GA-01 | 470 |   | ASK | mm | Scaled from GA-01 plan (1:20), outside size. Pads are closed during descent (element 6), and on the lower layer they go below the case rim. |
| Clamp pad bottom above cup face | 15 |   |   | mm | Scaled from E01 front view, cups uncompressed |
| 3  Do the three documents agree? (URS 7.3) |   |   |   |   |   |
| Item | CALC-001 Rev B | Drawing / list | Agree? |   | Comment |
| E01 revision used | A, 11/19/2025 | B, 01/07/2026 | NO |   | CALC-001 section 1.1 against E01 title block |
| Tool length, mm | 260 | 300 | NO |   | E01 Rev B front view |
| Tool mass CP-12, kg | 11.69 | 13.52 | NO |   | E01 Rev B mass table |
| Payload in SIM-03 against tool + VC-7505, kg | 15.6 | 17.4 | NO |   | URS 3.4: simulation at the payload as designed |
| Station P1, C1, R1 | (1120, 200) (200, -950) (-450, 1250) | (1120, 200) (200, -950) (-450, 1250) | yes |   | GA-01 plan |
| Surfaces: infeed, case, table, mm | 950 / 780 / 900 | 950 / 780 / 900 | yes |   | Back-calculated from CALC-001 carton tops, GA-01 note 2 |
| Curtain distance, mm | 830 | 830 | yes |   | GA-01 plan and Section B-B |
| Curtain and controller response, ms | 15 / 30 | 15 / 30 | yes |   | GA-01 device table |
| VC-7505 and VC-1030 weight, kg | 0.322 / 0.418 | 0.322 / 0.418 | yes |   | SKU list Issue 9 |

## EF-118\_DRR-25-114-03.xlsx

[Open the file](output/EF-118_DRR-25-114-03.xlsx) · Excel workbook, 15 KB

**Sheet: Cover**

| Verdugo Personal Care Manufacturing, Inc. |   |   |   |
|---|---|---|---|
| EF-118 Vendor Design Review Record |   |   |   |
| Review record no. | DRR-25-114-03 |   |   |
| Project | CP-25-114, Line 14 Robotic Jar Case Packer |   |   |
| Vendor / PO | Tri-Basin Automation  /  4500071836 |   |   |
| Vendor contact | Jerry Henderson (PM), Cheyenne Webb (mechanical) |   |   |
| Specification | URS-L14-022 Rev 3 |   |   |
|   | Round 1 (Rev A) | Round 2 (Rev B) | Round 3 |
| Calculations | TBA-2417-CALC-001 Rev A | TBA-2417-CALC-001 Rev B |   |
| Layout | TBA-2417-GA-01 Rev A | TBA-2417-GA-01 Rev B |   |
| EOAT drawing | TBA-2417-E01 Rev A | TBA-2417-E01 Rev B |   |
| Date received | 11/21/2025 | 01/09/2026 |   |
| Reviewer | Albert Mendoza | Igor Hill |   |
| Date returned | 12/05/2025 | 01/15/2026 |   |
| Return code (A/B/C/D) | C | C |   |
| Open Cat 1 / Cat 2 / Cat 3 | 7 / 3 / 1 | 7 / 5 / 0 |   |
| Basis for return code | Wrist load, vacuum and separation distance cannot be verified from the Rev A package. Address all comments and resubmit. | Seven Cat 1 comments are open, so code B is not permitted. CALC-001 Rev B was run with the E01 Rev A tool. With the tool as drawn in Rev B:<br>- J4/J5 moment is 49.0 Nm, limit 46.8 (B-01).<br>- LC1 needs 936 mm, GA-01 shows 830 (B-02).<br>- Simulation payload is too low (B-04).<br>Also:<br>- … |   |
| Released for fabrication / purchase | None | None. Do not cut metal or buy parts for the gripper (E01) or the guarding (GA-01). |   |
| Reviewer sign-off | A. Mendoza 12/05/25 | I. Hill 01/13/26 |   |
| Manager approval | M. Nakamura 12/05/25 |   |   |

**Sheet: Comments**

| DRR-25-114-03  Comment log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Round | Document | Section / location | Cat | Verdugo comment | By | Date | Vendor response | Resp. by | Date | Verdugo verification | Verified by | Status |
| A-01 | 1 | CALC-001 | 2 | 1 | Only total mass is compared with the robot rating. Provide J4/J5 and J6 static moment and inertia checks per URS 4.2, worst-case SKU. | A. Mendoza | 12/05/25 | Section 2 rewritten. Moments and inertias added for both cup plates. All within 90%. | C. Webb | 01/09/26 | Method, worst-case SKU (VC-7505) and limits are right. The tool data are not: Section 2 uses E01 Rev A (11.69 kg, 260 mm). With the E01 Rev B tool, J4/J5 moment is 49.0 Nm against 46.8, so "all within 90%" is not correct. Replaced by B-01. | I. Hill | Superseded |
| A-02 | 1 | CALC-001 | 3 | 1 | Vacuum check covers vertical lift only. Add horizontal transfer with friction 0.40 per URS 4.3. | A. Mendoza | 12/05/25 | Added, see Section 3. Horizontal case governs. SF 3.3 minimum. | C. Webb | 01/09/26 | Verified in Section 3. We get the same result for every Active SKU: lowest horizontal SF 3.3 and vertical SF 7.9, both VC-7505. Limit 2.0. | I. Hill | Closed |
| A-03 | 1 | E01 | Assembly | 1 | Cup plate is fastened with 8 SHCS. Does not meet tool-less 5 min format change, URS 4.6. | A. Mendoza | 12/05/25 | Manual lever-lock quick changer added to E01, items 2 and 3. Estimated changeover 3 min. | C. Webb | 01/09/26 | Not resolved. E01 Rev B shows the lever-lock changer (items 2, 3) between the adapter plate and the main frame. Releasing it takes off the whole tool, not the cup plate. The BOM has one frame, one ejector module and one clamp, so there is no second tool to swap in, and E01 does not show how 8A or … | I. Hill | Open |
| A-04 | 1 | CALC-001 | 6 | 1 | Robot stop time is taken from the Cat 0 table. The curtain initiates a Cat 1 stop. Use the Cat 1 table. | A. Mendoza | 12/05/25 | Agreed. Cat 1 values used in Rev B. | C. Webb | 01/09/26 | Verified in Section 6. Category 1 table and slowest axis (J1) are used, and GA-01 shows RC1 as Category 1. The load column is now wrong for the Rev B tool; that is a new comment, B-02. | I. Hill | Closed |
| A-05 | 1 | CALC-001 | 6 | 1 | Distance omits the resolution term. C = 8(30 - 14) = 128 mm for the 30 mm curtain. | A. Mendoza | 12/05/25 | Added. | C. Webb | 01/09/26 | Verified in Section 6. C = 8 x (30 - 14) = 128 mm is included and matches LC1 resolution on GA-01. | I. Hill | Closed |
| A-06 | 1 | GA-01 | Detail A | 1 | Gap under fence panels shown as 230 mm. URS 5.5 limit is 180 mm. | A. Mendoza | 12/05/25 | Revised to 150 mm, see GA-01 Rev B Detail A. | C. Webb | 01/09/26 | Not resolved. The response says 150 mm, but GA-01 Rev B Detail A still reads 230 GAP, and note 6 applies Detail A to all sides. Limit is 180 mm (URS 5.5).<br>To close: correct Detail A to 150 mm and list the change in the GA-01 revision block. Do not cut panels or posts to Rev B. | I. Hill | Open |
| A-07 | 1 | CALC-001 | - | 2 | No reach check. Add for pick, case and reject stations against the envelope, URS 4.5. | A. Mendoza | 12/05/25 | New Section 5 added. | C. Webb | 01/09/26 | Verified in Section 5. P1, C1 and R1 match GA-01. With the 300 mm tool the highest use is still 73.6% at R1, limit 90%. Section 5 still uses 260 mm; correct under B-09. | I. Hill | Closed |
| A-08 | 1 | CALC-001 | 7 | 2 | Air demand is given in NL/min with no leakage. Show SCFM with 20% leakage against URS 6.1. | A. Mendoza | 12/05/25 | Corrected. 12.4 SCFM. | C. Webb | 01/09/26 | Verified in Section 7. SCFM and 20% leakage are shown. We get 12.4 SCFM for CP-12 and 12.5 for CP-8, limit 15. Small correction under B-09. | I. Hill | Closed |
| A-09 | 1 | E01 | Item 8 | 2 | Confirm how loss of one carton is isolated from the other cups, URS 4.4. | A. Mendoza | 12/05/25 | Cups are supplied with integral check valves. BOM description updated. | C. Webb | 01/09/26 | Verified on E01 Rev B: items 8A and 8B list check valves and note 5 calls for a check valve in every cup. | I. Hill | Closed |
| A-10 | 1 | CALC-001 | 4 | 1 | Cycle time is a single total. List each element and compare with 90% of pick takt per URS 3.2. | A. Mendoza | 12/05/25 | Element table added in Section 4. 3.95 s against 4.05 s. | C. Webb | 01/09/26 | Element table is in Section 4 and adds up to 3.95 s. The comparison with takt covers only 160 cartons/min on CP-12. VC-1030 and VC-1034 on CP-8 have a lower limit, 3.60 s, and fail. Replaced by B-03. | I. Hill | Superseded |
| A-11 | 1 | GA-01 | Plan | 3 | Show E-stop locations. | A. Mendoza | 12/05/25 | E-stops shown at HMI and at gate. | C. Webb | 01/09/26 | Verified on GA-01 Rev B: ES1 at the HMI and ES2 at gate G1, as URS 5.6 requires. | I. Hill | Closed |
| B-01 | 2 | CALC-001<br>E01 | 1.1, 2 | 1 | Wrist moment exceeds the limit with the tool as drawn.<br>Required: J4/J5 moment no more than 90% of 52 Nm = 46.8 Nm (URS 4.2), drawings and calculations in agreement (URS 7.3).<br>Found: CALC-001 uses E01 Rev A (11.69 kg, CoG Z 125, length 260). E01 Rev B, with the changer, is 13.52 kg, Z 144, … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-02 | 2 | CALC-001<br>GA-01 | 6<br>Plan, Section B-B | 1 | Light curtain LC1 is too close.<br>Required: stop time from the load column that covers tool plus product (URS 5.3); distance shown not less than S (URS 5.4).<br>Found: 17.38 kg / 25 kg = 69.5%. That is above 66%, so the data sheet 100% column applies: J1 Category 1 stop 0.46 s, not 0.39 s. T = … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-03 | 2 | CALC-001 | 4 | 1 | Cycle time fails for the 8-up 100 mL SKUs.<br>Required: cycle no more than 90% of pick takt for every Active SKU (URS 3.2).<br>Found: Section 4 checks only 160 cartons/min with 12 per pick. VC-1030 and VC-1034 run 120 cartons/min with 8 per pick: takt 60 x 8 / 120 = 4.00 s, limit 3.60 s. The only … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-04 | 2 | CALC-001 | 4, SIM-03 | 1 | Simulation was run with the wrong payload.<br>Required: simulation with the payload as designed, tool plus product (URS 3.4).<br>Found: SIM-03 (12/18/2025) is set to 15.6 kg and predates E01 Rev B. As drawn, the load is 17.4 kg with VC-7505 and 16.1 to 16.4 kg with the 50 mL SKUs and VC-1030. The … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-05 | 2 | GA-01 | Plan, Section B-B, device table | 1 | A person can stand undetected inside LC1.<br>Required: safeguarding to R15.06 (URS 2.1). The robot must not be able to restart with a person in the safeguarded space.<br>Found: the opening is 1200 wide x 1500 high with its sill at 300 mm. Someone can step through and stand in the 830 mm between LC1 … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-06 | 2 | E01 | Item 7, front view | 2 | Squaring clamp may not suit CP-8 or the case.<br>Found, scaled from E01 and GA-01, so please confirm: pads are about 496 mm apart when open and 446 mm when closed (25 mm stroke per side). The CP-8 row is 430 mm long, so the pads would not reach it. On CP-12 the closed pads are about 474 mm outside, … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-07 | 2 | E01 | Items 2, 3 | 2 | Changer rating is not given.<br>Found: the MQC-40 carries the whole tool below it, but no payload or moment rating is in the package and nothing shows how the lever is held locked.<br>Correction: if the changer stays, send the maker's data sheet. Show that it is rated for the final tool plus … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-08 | 2 | GA-01 | Note 4 | 2 | Tunnel guards cannot be reviewed.<br>Found: note 4 refers to GA-02 for the conveyor opening guards. GA-02 is not in the package.<br>Correction: submit GA-02 with opening sizes and the distance from each opening to the space limit. Tunnel guards are not released until it is reviewed. | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-09 | 2 | CALC-001 | 1.1, 5, 7 | 2 | Other sections to bring into line with E01 Rev B and CP-8. None of these changes a pass.<br>Section 1.1: cite the current E01 revision.<br>Section 5: use tool length 300, or the new length. P1 wrist height becomes 828 mm, envelope 1756 mm, use 64.8%. Add the upper layer at C1.<br>Section 7: CP-8 … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-10 | 2 | GA-01 | Detail A, plan | 2 | Fence mesh opening is not stated.<br>Required: safety distance through openings to ISO 13857:2019 (URS 2.3).<br>Found: the rear fence is 350 mm from the space limit (fence at Y = -1700, limit at Y = -1350). Detail A gives no mesh size, so reach-through cannot be checked.<br>Correction: state the … | I. Hill | 01/13/26 |   |   |   |   |   | Open |
| B-11 | 2 |   |   |   | Not used. |   |   |   |   |   |   |   |   |
| B-12 | 2 |   |   |   | Not used. |   |   |   |   |   |   |   |   |

**Sheet: Codes**

| Return code | Meaning |
|---|---|
| A | Approved. Vendor may proceed with fabrication and purchase. |
| B | Approved as noted. Vendor may proceed on condition that noted comments are incorporated. Not permitted while any Cat 1 comment is open. |
| C | Revise and resubmit. Do not fabricate or purchase the reviewed items, except items listed on the Cover as released. |
| D | Rejected. Design concept does not meet the specification. |
| Category | Meaning |
| 1 | Safety issue or URS non-compliance. Must be resolved before release. |
| 2 | Error or missing information that does not by itself prevent release. Correct at next revision. |
| 3 | Editorial or suggestion. |
| Status | Meaning |
| Open | Not resolved. State what the vendor must do. |
| Closed | Response verified in the submitted documents. |
| Superseded | Replaced by a later comment. Give its number. |
| Form rules |   |
| 1 | Every open comment from the previous round gets an entry in Verdugo verification. |
| 2 | State the requirement, the value found, and the correction needed. The vendor gets this workbook as the only return. |
| 3 | Reviewer check calculations are kept in the project file as a separate workbook. |
