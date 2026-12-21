# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2509-PHS\_hatch\_seal\_technical\_note.docx

[Open the file](output/2509-PHS_hatch_seal_technical_note.docx) · Word document, 397 KB

Technical note, job 2509-PHS. Ellington Vacuum & Leak, LLC. 20 February 2026  
**To:** Judy Khoury, Palacios Habitat Systems **From:** Keoni Bennett  
**Replaces:** EVL-L-2025-118, our letter of 30 October 2025, which is withdrawn

#### 1. Answers

| **Your question**                  | **Answer**                                                                                                                                                                                                                                                                                                           |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Which compound?                | **B70 (butyl) in both grooves. Do not fit the silicone rings.** One silicone ring leaks up to 1.7 × 10⁻³ scc/s, 17 times the limit, mostly cabin humidity passing through the rubber. Vikram is right that two in series halve it, but half is still 8 times the limit, and spec 3.3.3 lets you count only one ring. |
| 2\. Is the groove depth right?     | **No. Change 5.24 to 5.54 mm, tolerance still ± 0.10.** At 5.24 the worst-case latch force is 49.6 kN; you have 36.0. At 5.54 it is 35.4 kN, and the loosest spot still has the squeeze B70 needs at −30 °C.                                                                                                         |
| 3\. What helium reading, and when? | **Each ring: not more than 3 × 10⁻⁵ scc/s helium, read 30 minutes after the fill is complete.** This replaces both bracketed numbers (2.7 × 10⁻⁴ and 15).                                                                                                                                                            |
| What must you give up?             | **Nothing, for new rings.** One B70 ring leaks at most 2.7 × 10⁻⁵ scc/s, about a quarter of the limit. **The five-year life in spec 3.5.2 is not shown.** No aged ring has been tested, and the cold squeeze has little to spare. We recommend one short test before you machine on March 9 (section 7).             |

**Order the B70 rings now.** GEP quotes 9 weeks. An order placed March 16 arrives May 18, the day you need them.

#### 2. What changes from the October letter

The letter said all three compounds were acceptable. Only B70 is. These are its errors:

| **The letter**                     | **What the full set of runs shows**                                                                                                                                          |
|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Read helium at 15 minutes          | Too soon. Silicone had reached about 70 % of its final reading. Helium had not yet come through F75 or B70, so "none detected" meant "not arrived".                          |
| Multiplied by cord size, 6.99/5.33 | No such effect. A fatter cord is taller but equally wider. Our 3.53 and 5.33 mm cords leaked the same.                                                                       |
| Air = 0.37 × helium                | That holds for gas slipping through a fine gap, not for gas passing through rubber. In silicone, dry air leaks as fast as helium; in butyl, at about 6 % of the helium rate. |
| Counted dry air only               | Your spec counts everything in the cabin, including water vapor. In silicone, water vapor leaks more than ten times as much as all the dry air.                              |
| Helium limit 2.7 × 10⁻⁴ scc/s      | Would have passed both silicone rings, and would have passed our scratched ring S‑07, which by itself leaks more air than the spec allows.                                   |

#### 3. The law

**Through sound rubber,** each gas dissolves in the cord, spreads through it and leaves the other side. It is driven by its own partial pressure and takes no notice of the other gases. The steady leak of one ring is

![Q = 4 D (1-s)^2 sum K_i(T) p_i; K_i(T) = K_i,ref exp\[-(E_i/R)(1/T - 1/T_ref)\]](media/image1.png) (1)

where Q is in scc/s, D the ring mean diameter (mm), s the squeeze as a fraction, p_(i) the partial pressure of gas i (kPa), T the seal temperature (K), R the gas constant and T_(ref) 296 K (23 °C) unless marked. Cord diameter cancels. Our constants:

|     | **Helium**  | **Nitrogen** | **Oxygen**  | **Water vapor**   |
|-----|-------------|--------------|-------------|-------------------|
| S70 | 240 (14.9)  | 200 (11.6)   | 407 (8.8)   | 224,000 (flat)    |
| F75 | 104 (28.5)  | 2.40 (44.7)  | 11.0 (41.3) | 2,660 at 38 °C \* |
| B70 | 63.6 (24.2) | 2.14 (54.1)  | 9.89 (44.9) | 1,210 at 38 °C \* |

K at 23 °C in 10⁻¹² scc·mm/(mm²·s·kPa), with E in kJ/mol in brackets. \* GEP slab test, not our rings. Above 38 °C we raise it with E of nitrogen, the steepest we measured, so the B70 and F75 water numbers are high on purpose.

**The gas takes time to arrive.** The lag is w²/(6δ), where w = πd/\[4(1−s)\] is the squeezed width of a cord of diameter d, and δ the diffusion constant. For helium at 23 °C δ is 6.0 × 10⁻³ (S70), 5.9 × 10⁻⁴ (B70) and 1.6 × 10⁻⁴ (F75) mm²/s. On your cord the helium lag is about 20 minutes for S70 and 4 hours for B70.

**Through an open path** (a scratch, a hair, or rubber that has lifted off the metal) gas flows at once, and the law is different:

(picture) (2)

with p in kPa, gas viscosity μ in µPa·s and molar mass M in g/mol. For the scratch on ring S‑07, a = 1.23 × 10⁻⁴ and b = 1.75 × 10⁻⁵. Another scratch has other values, but the form holds.

(picture)

**Figure 1.** Left: 78 readings against equations 1 and 2. Right: one full-size outer ring at 5.54 mm groove depth.

**The runs set aside as bad were useful.** The scratched ring gave equation 2. The shop-air runs were not a rig leak: the air was damp, and the extra leak followed the water pressure. Doubling the total pressure at the same dew point did not change it. Those three runs give the same water constant as GEP's slab test within 3 %, which is why we trust the slab number for B70.

**How far to trust it.** Equation 1 fits 56 settled runs to about 3 %. It also predicts what it was not fitted to: six of seven dry-air runs within 5 % (the seventh, close to the detection limit, within 20 %), and the October 15-minute silicone readings within 4 %. It covers −30 to +70 °C, 12 to 30 % squeeze, 51 to 304 kPa and cords of 3.5 to 5.4 mm. Three limits:

- **Size.** Our rings were 305 mm across; yours are 1310 and 1380. We take leak as proportional to ring length and cord size as having no effect. The data support the second over a 1.5-to-1 range.

- **Water through B70** rests on GEP's slab. It would have to be 5 times our already high figure before a B70 ring reached the limit.

- **Cold.** Equation 1 assumes the rubber touches the metal. F75 lifted off at −20 °C and below, even at 25 % squeeze at −30 °C. B70 stayed tight at −30 °C at 15 and 20 % squeeze, and leaked at 12 %. The edge lies between 12 and 15 %, so we design to 15 %.

#### 4. Each ring on your hatch

Leak of the outer ring alone, in scc/s. The limit is 1.0 × 10⁻⁴. Cabin at 101.3 kPa, dew point 15.6 °C, groove 5.54 mm, with the squeeze taken at its lowest all the way round. The inner ring is 5 % lower. The workbook sent with this note lets Vikram change any of these.

| **Compound** | **−30 °C**         | **+23 °C** | **+50 °C** | **Worst latch force** | **Result**                        |
|--------------|--------------------|------------|------------|-----------------------|-----------------------------------|
| S70 silicone | 7.3 × 10⁻⁵         | 1.7 × 10⁻³ | 1.7 × 10⁻³ | 34.8 kN               | **Fails** above about −25 °C      |
| F75          | 7.0 × 10⁻⁴ or more | 2.0 × 10⁻⁵ | 4.3 × 10⁻⁵ | 47.0 kN               | **Fails** cold, and on force      |
| B70 butyl    | 2 × 10⁻⁷           | 1.0 × 10⁻⁵ | 2.7 × 10⁻⁵ | 35.4 kN               | **Meets** leak, force and squeeze |

Dry air alone takes a silicone ring over the limit at +50 °C (1.4 × 10⁻⁴), so drying the cabin would not rescue it. A silicone ring paired with a butyl ring fails too, because spec 3.3.3 assumes the butyl ring is the one lost. B70 also meets the outgassing limits in spec 3.5.1 (0.58 and 0.07 %).

#### 5. Groove depth

Two limits close in on the depth. Too shallow, and a fat cord in a shallow groove needs more than 36.0 kN. Too deep, and a thin cord in a deep groove, where the hatch lifts 0.15 mm midway between latches, drops below 15 % squeeze. With your tolerances both are met only from 5.53 to 5.56 mm.

(picture)

**Figure 2.** B70 in both grooves, worst-case cord, groove and gap; force at 30 °C. The green band meets both limits.

**For PHS-DWG-2231:** groove depth **5.54 ± 0.10** mm, both grooves. Groove width 8.60 ± 0.10 and the finish callout stay. Replace note 5 with: "Nominal squeeze 20.7 %. Force to compress both rings, B70: 26.3 kN nominal and 35.4 kN worst case, against 36.0 kN available." Hold the ± 0.10: there is no slack in it. If a groove must err, shallow costs latch force and deep costs cold sealing. A shallow groove can be recut.

**A free gain.** Measure each cord on arrival and fit rings of 6.99 mm or more. Least squeeze rises from 15.4 to 17.2 %, and the worst-case force does not change because it already assumes the fattest cord.

#### 6. Acceptance test, PHS-ATP-0093

At 30 minutes helium has not yet come through butyl, so any reading is an open path. A good ring reads under 2 × 10⁻⁷ scc/s. By then a silicone ring fitted by mistake reads at least 4 × 10⁻⁵ and fails. At 15 minutes it could pass.

(picture)

**Figure 3.** What the leak detector will show on the outer ring. Silicone and scratch curves at 23 °C.

**Text for Kimberly:**

- Steps 3.4 and 4, last line: "Read the leak detector at **30** minutes (28 to 35) after the fill is complete."

- Section 5: "Reading less background, each ring: not more than **3 × 10⁻⁵** scc/s helium." The number is the same for both rings, because a scratch leaks the same on either.

- Add: "Use the 30-minute reading only. Later readings climb to about 2 to 3 × 10⁻⁵ as helium comes through the rubber. Before a retest, wait for the background to fall below 1 × 10⁻⁷."

- Add: "Check that the lot number on the record is B70." An F75 ring would pass this test.

**Why 3 × 10⁻⁵** (for spec 3.3.4). The limit less what comes through the rubber leaves 7 to 10 × 10⁻⁵ scc/s of cabin air for an open path. On the least favorable reckoning, warm helium in the test against cold air on orbit, that is 6.4 × 10⁻⁵ of helium. We halved it and rounded down, because the ground test is warm and does not open the 0.15 mm gap. For the same reason a pass does not prove cold sealing. That rests on the groove depth and the cold runs.

#### 7. What is still open

| **Open point**                | **Why it matters**                                                                                                                                                                                                                                                    | **What to do**                                                                                                                    |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| **Aged B70 at −30 °C**        | GEP gives B70 22 % compression set after 22 h at 70 °C. Lose that share of 15.4 % squeeze and the loosest spot acts like 12 %, where a new ring leaked. That leak, scaled to your hatch, is 6 × 10⁻⁵ scc/s: still inside the limit, but rising fast as squeeze falls. | Clamp a 12-inch B70 ring we already have at 15 %, hold 22 h at 70 °C, then run helium and nitrogen at −30 °C. **Before March 9.** |
| **B70 force at 15 and 30 °C** | GEP measured at 23 °C only. We added 2.4 % for 30 °C, which leaves 0.6 kN. Cold rubber may be stiffer.                                                                                                                                                                | Ask GEP for both, near 24 % squeeze. **Before March 9.**                                                                          |
| **Damp air through B70**      | The largest part of the B70 leak, and the one part not run on a ring.                                                                                                                                                                                                 | One damp-air run at 50 °C. We expect 3 to 5 × 10⁻⁶ scc/s on a 12-inch ring at 15.6 °C dew point and 20 % squeeze. Before May 18.  |
| **Test port cap**             | If the inner ring is lost, the cap holds cabin air too. The draft test does not check it.                                                                                                                                                                             | Add a leak check of the cap to the ATP.                                                                                           |

**If the aged ring leaks,** give up latch force, not the leak limit. The present 5.24 mm groove would keep 15.4 % squeeze even after that set, but needs about 50 kN. Keeping the seals warmer than −30 °C is the other way out. A groove can be cut deeper later but not shallower, so settle this before machining.

Keoni Bennett, Principal Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## 2509-PHS\_hatch\_seal\_workbook.xlsx

[Open the file](output/2509-PHS_hatch_seal_workbook.xlsx) · Excel workbook, 235 KB

**Sheet: Hatch**

| Hatch seal calculator   job 2509-PHS |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change a yellow cell; everything follows. Delivered at the recommended build: B70 in both grooves, 5.54 mm deep. |   |   |   |   |   |   |
| VERDICT (leak, force and squeeze) | MEETS THE SPEC |   | Worst ring leak 2.7E-05 scc/s.  Worst latch force 35.4 of 36.0 kN.  Least squeeze 15.4 %. |   |   |   |
| Input | Value | Unit | Source or note |   |   |   |
| Inner ring compound | B70 |   | S70, F75 or B70 |   |   |   |
| Outer ring compound | B70 |   | S70, F75 or B70 |   |   |   |
| Groove depth, nominal | 5.54 | mm | drawing Rev B says 5.24; allowed range 4.80 to 5.80 |   |   |   |
| Groove depth tolerance, +/- | 0.1 | mm | drawing note 3 |   |   |   |
| Cord diameter, nominal | 6.99 | mm | drawing note 2 |   |   |   |
| Cord tolerance, +/- | 0.15 | mm | drawing note 2, GEP |   |   |   |
| Gap at the rings midway between latches | 0.15 | mm | drawing note 4, cabin at 101.3 kPa |   |   |   |
| Inner ring mean diameter | 1310 | mm | spec 3.1 |   |   |   |
| Outer ring mean diameter | 1380 | mm | spec 3.1 |   |   |   |
| Seal temperature, your choice | 23 | C | what-if column in the leak table |   |   |   |
| Seal temperature, lowest | -30 | C | spec Table 1 |   |   |   |
| Seal temperature, highest | 50 | C | spec Table 1 |   |   |   |
| Cabin pressure | 101.3 | kPa | spec Table 1 |   |   |   |
| Oxygen | 21.5 | % of dry gas | spec Table 2, high end |   |   |   |
| Carbon dioxide | 0.4 | kPa | spec Table 2 |   |   |   |
| Cabin dew point | 15.6 | C | spec Table 2, high end |   |   |   |
| Latching temperature, highest | 30 | C | spec Table 1 |   |   |   |
| Latching temperature, lowest | 15 | C | spec Table 1; GEP gives force at 23 C only |   |   |   |
| Latch force available | 36 | kN | spec 3.4.1 |   |   |   |
| Leak limit, one ring alone | 0.0001 | scc/s | spec 3.3.2 and 3.3.3 |   |   |   |
| Largest squeeze allowed | 30 | % | spec 3.4.3 |   |   |   |
| Rubber stiffens with absolute temperature (1 yes, 0 no) | 1 |   | rubber elasticity; adds 2.4 % at 30 C |   |   |   |
|   |   |   | Five-year life (spec 3.5.2) is not covered: no aged ring has been run. |   |   |   |
| Squeeze and latch force |   |   |   |   |   |   |
| Result | Value | Unit | How |   |   |   |
| Nominal squeeze | 20.7439 | % | nominal cord, nominal groove, latched solid |   |   |   |
| Least squeeze | 15.3509 | % | thin cord, deep groove, midway between latches |   |   |   |
| Greatest squeeze at 20 C | 23.8095 | % | fat cord, shallow groove, latched solid |   |   |   |
| Greatest squeeze, hottest | 24.1425 | % | same, at the highest seal temperature |   |   |   |
| Groove fill, worst | 87.4734 | % | fat cord, smallest groove (8.50 wide), hottest; must stay under 100 |   |   |   |
| Force, nominal, both rings, 23 C | 26.2679 | kN | GEP table |   |   |   |
| Force, worst case, 23 C | 34.2412 | kN | GEP table at greatest squeeze; force scales with cord diameter |   |   |   |
| Force, worst case, hottest latching | 35.3861 | kN | adds cord swelling and stiffening |   |   |   |
| Margin on force | 0.6139 | kN |   |   |   |   |
| Force verdict | OK |   |   |   |   |   |
| Greatest-squeeze verdict | OK |   |   |   |   |   |
| Leak of cabin air through each ring alone (scc/s), least squeeze all the way round |   |   |   |   |   |   |
|   | Inner, your temp | Inner, coldest | Inner, hottest | Outer, your temp | Outer, coldest | Outer, hottest |
| Compound | B70 | B70 | B70 | B70 | B70 | B70 |
| Ring diameter (mm) | 1310 | 1310 | 1310 | 1380 | 1380 | 1380 |
| Seal temperature (C) | 23 | -30 | 50 | 23 | -30 | 50 |
| Water pressure at the seal (kPa) | 1.7722 | 0.038 | 1.7722 | 1.7722 | 0.038 | 1.7722 |
| Dry gas pressure (kPa) | 99.1278 | 99.1278 | 99.1278 | 99.1278 | 99.1278 | 99.1278 |
| Nitrogen | 0 | 0 | 0 | 0 | 0 | 0 |
| Oxygen | 0 | 0 | 0 | 0 | 0 | 0 |
| Argon | 0 | 0 | 0 | 0 | 0 | 0 |
| Carbon dioxide | 0 | 0 | 0 | 0 | 0 | 0 |
| Water vapor | 0 | 0 | 0 | 0 | 0 | 0 |
| Gap leak (cold, loss of contact) | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 0 | 0 | 0 | 0 | 0 | 0 |
| Share of limit | 0.0955 | 0.0019 | 0.2546 | 0.1006 | 0.002 | 0.2682 |
| Squeeze needed, shown gap-tight (%) | 12 | 15 | 12 | 12 | 15 | 12 |
| Contact verdict | OK | OK | OK | OK | OK | OK |
| Leak verdict | OK | OK | OK | OK | OK | OK |
| Both rings good, in series (no credit under spec 3.3.3) | 0 | 0 | 0 |   |   |   |

**Sheet: ATP**

| Helium acceptance test: where 3E-5 scc/s at 30 minutes comes from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Uses the groove and cord on the Hatch sheet. |   |   |   |   |   |   |   |
| Input | Value | Unit | Note |   |   |   |   |
| Helium pressure | 101.3 | kPa | ATP steps 3.3 and 4.3 |   |   |   |   |
| Coldest test temperature | 18 | C | ATP section 2 |   |   |   |   |
| Hottest test temperature | 28 | C | ATP section 2 |   |   |   |   |
| Reading time after fill is complete | 30 | min | recommended; the draft says 15 |   |   |   |   |
| Fill time | 4 | min | ATP step 3.3 |   |   |   |   |
| Safety factor on an open path | 2 |   | the ground test is warm and does not open the 0.15 mm gap |   |   |   |   |
| Step 1. How much open path can a ring have and still meet the limit? |   |   |   |   |   |   |   |
|   | Coldest on orbit | Hottest on orbit | How |   |   |   |   |
| Seal temperature (C) | -30 | 50 | spec Table 1 |   |   |   |   |
| Rubber leak, outer ring (scc/s) | 0 | 0 | Hatch sheet; the larger ring |   |   |   |   |
| Left over for an open path (scc/s) | 0.0001 | 0.0001 | limit less rubber leak |   |   |   |   |
| Air viscosity (uPa s) | 15.8179 | 19.3028 |   |   |   |   |   |
| Helium viscosity at hottest test (uPa s) | 19.8907 | 19.8907 |   |   |   |   |   |
| Helium in the test / cabin air on orbit | 0.6421 | 1.0413 | viscous flow, the case least kind to helium. Molecular flow gives 2.7 |   |   |   |   |
| Helium reading that uses it all (scc/s) | 0.0001 | 0.0001 |   |   |   |   |   |
| Helium limit, worst of the two, divided by the safety factor | 0 |   |   |   |   |   |   |
| ACCEPTANCE LIMIT, either ring, rounded down (scc/s helium) | 0 |   |   |   |   |   |   |
| Step 2. What will a good ring and a wrong ring read? (outer ring for highest, inner ring for lowest) |   |   |   |   |   |   |   |
| Minutes after fill | B70, highest | S70, lowest | S70, typical 23 C | F75, highest | Limit | Good B70 passes? | S70 caught? |
| 30 | 0 | 0 | 0.0001 | 0 | 0 | yes, clearly | yes |
| 15 | 0 | 0 | 0 | 0 | 0 | yes, clearly | NO |
| 30 | 0 | 0 | 0.0001 | 0 | 0 | yes, clearly | yes |
| 45 | 0 | 0.0001 | 0.0001 | 0 | 0 | yes, clearly | yes |
| 60 | 0 | 0.0001 | 0.0001 | 0 | 0 | yes, clearly | yes |
| 120 | 0 | 0.0001 | 0.0001 | 0 | 0 | too close to tell | yes |
| 240 | 0 | 0.0001 | 0.0001 | 0 | 0 | too close to tell | yes |
| 480 | 0 | 0.0001 | 0.0001 | 0 | 0 | too close to tell | yes |
| 720 | 0 | 0.0001 | 0.0001 | 0 | 0 | too close to tell | yes |
| 1440 | 0 | 0.0001 | 0.0001 | 0 | 0 | too close to tell | yes |
| Read at 30 minutes: helium has not yet come through butyl, so anything on the meter is an open path. By then silicone is well on its way, so a wrong ring off the shelf fails. |   |   |   |   |   |   |   |
| An F75 ring would not be caught by this test. The lot number on the record sheet has to do that. |   |   |   |   |   |   |   |
| Step 3. The scratched test ring S-07, put on the hatch (same scratch, 6.99 mm cord not corrected for) |   |   |   |   |   |   |   |
| Helium through the scratch at 23 C, 101.3 kPa (scc/s) | 0.0002 |   |   |   |   |   |   |
| Cabin air through it at the coldest (scc/s) | 0.0002 |   |   |   |   |   |   |
| October limit 2.7E-4 would | pass it |   |   |   |   |   |   |
| New limit would | fail it |   |   |   |   |   |   |
| Cabin air at the coldest for a scratch reading exactly 2.7E-4 helium (scc/s) | 0.0003 |   |   |   |   |   |   |

**Sheet: Depth**

| Groove depth window |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Uses the compounds, tolerances and limits on the Hatch sheet. Each row is one nominal depth. |   |   |   |   |   |   |   |   |
| Shallowest depth that keeps the latch force |   |   |   |   |   | 5.53 |   |   |
| Deepest depth that keeps cold squeeze |   |   |   |   |   | 5.564 |   |   |
| Middle of the window |   |   |   |   |   | 5.545 |   |   |
| Depth in use on the Hatch sheet |   |   |   |   |   | 5.54 |   |   |
| Least squeeze at that depth if only cord of 6.99 mm or more is fitted (%) |   |   |   |   |   | 17.1674 |   |   |
| Worst-case force at the drawing depth of 5.24 (kN) |   |   |   |   |   | 49.646 |   |   |
| Nominal depth (mm) | Nominal squeeze (%) | Least squeeze (%) | Worst force (kN) | Force limit (kN) | Force OK? | Squeeze OK cold? | Depth if both OK | Least squeeze if datasheet compression set is lost (%) |
| 5.2 | 25.608 | 20.3216 | 51.7256 | 36 | no | yes |   | 15.8509 |
| 5.21 | 25.4649 | 20.1754 | 51.2057 | 36 | no | yes |   | 15.7368 |
| 5.22 | 25.3219 | 20.0292 | 50.6858 | 36 | no | yes |   | 15.6228 |
| 5.23 | 25.1788 | 19.883 | 50.1659 | 36 | no | yes |   | 15.5088 |
| 5.24 | 25.0358 | 19.7368 | 49.646 | 36 | no | yes |   | 15.3947 |
| 5.25 | 24.8927 | 19.5906 | 49.1261 | 36 | no | yes |   | 15.2807 |
| 5.26 | 24.7496 | 19.4444 | 48.6062 | 36 | no | yes |   | 15.1667 |
| 5.27 | 24.6066 | 19.2982 | 48.0863 | 36 | no | yes |   | 15.0526 |
| 5.28 | 24.4635 | 19.152 | 47.5664 | 36 | no | yes |   | 14.9386 |
| 5.29 | 24.3205 | 19.0058 | 47.0465 | 36 | no | yes |   | 14.8246 |
| 5.3 | 24.1774 | 18.8596 | 46.5266 | 36 | no | yes |   | 14.7105 |
| 5.31 | 24.0343 | 18.7135 | 46.0066 | 36 | no | yes |   | 14.5965 |
| 5.32 | 23.8913 | 18.5673 | 45.4867 | 36 | no | yes |   | 14.4825 |
| 5.33 | 23.7482 | 18.4211 | 44.9668 | 36 | no | yes |   | 14.3684 |
| 5.34 | 23.6052 | 18.2749 | 44.4469 | 36 | no | yes |   | 14.2544 |
| 5.35 | 23.4621 | 18.1287 | 43.927 | 36 | no | yes |   | 14.1404 |
| 5.36 | 23.319 | 17.9825 | 43.4071 | 36 | no | yes |   | 14.0263 |
| 5.37 | 23.176 | 17.8363 | 42.8872 | 36 | no | yes |   | 13.9123 |
| 5.38 | 23.0329 | 17.6901 | 42.3673 | 36 | no | yes |   | 13.7982 |
| 5.39 | 22.8898 | 17.5439 | 41.8474 | 36 | no | yes |   | 13.6842 |
| 5.4 | 22.7468 | 17.3977 | 41.3275 | 36 | no | yes |   | 13.5702 |
| 5.41 | 22.6037 | 17.2515 | 40.8076 | 36 | no | yes |   | 13.4561 |
| 5.42 | 22.4607 | 17.1053 | 40.2877 | 36 | no | yes |   | 13.3421 |
| 5.43 | 22.3176 | 16.9591 | 39.7678 | 36 | no | yes |   | 13.2281 |
| 5.44 | 22.1745 | 16.8129 | 39.2479 | 36 | no | yes |   | 13.114 |
| 5.45 | 22.0315 | 16.6667 | 38.728 | 36 | no | yes |   | 13 |
| 5.46 | 21.8884 | 16.5205 | 38.2081 | 36 | no | yes |   | 12.886 |
| 5.47 | 21.7454 | 16.3743 | 37.8123 | 36 | no | yes |   | 12.7719 |
| 5.48 | 21.6023 | 16.2281 | 37.4657 | 36 | no | yes |   | 12.6579 |
| 5.49 | 21.4592 | 16.0819 | 37.1191 | 36 | no | yes |   | 12.5439 |
| 5.5 | 21.3162 | 15.9357 | 36.7725 | 36 | no | yes |   | 12.4298 |
| 5.51 | 21.1731 | 15.7895 | 36.4259 | 36 | no | yes |   | 12.3158 |
| 5.52 | 21.03 | 15.6433 | 36.0793 | 36 | no | yes |   | 12.2018 |
| 5.53 | 20.887 | 15.4971 | 35.7327 | 36 | yes | yes | 5.53 | 12.0877 |
| 5.54 | 20.7439 | 15.3509 | 35.3861 | 36 | yes | yes | 5.54 | 11.9737 |
| 5.55 | 20.6009 | 15.2047 | 35.0395 | 36 | yes | yes | 5.55 | 11.8596 |
| 5.56 | 20.4578 | 15.0585 | 34.6929 | 36 | yes | yes | 5.56 | 11.7456 |
| 5.57 | 20.3147 | 14.9123 | 34.3463 | 36 | yes | no |   | 11.6316 |
| 5.58 | 20.1717 | 14.7661 | 33.9997 | 36 | yes | no |   | 11.5175 |
| 5.59 | 20.0286 | 14.6199 | 33.6531 | 36 | yes | no |   | 11.4035 |
| 5.6 | 19.8856 | 14.4737 | 33.3065 | 36 | yes | no |   | 11.2895 |
| 5.61 | 19.7425 | 14.3275 | 32.9599 | 36 | yes | no |   | 11.1754 |
| 5.62 | 19.5994 | 14.1813 | 32.6133 | 36 | yes | no |   | 11.0614 |
| 5.63 | 19.4564 | 14.0351 | 32.2667 | 36 | yes | no |   | 10.9474 |
| 5.64 | 19.3133 | 13.8889 | 31.9201 | 36 | yes | no |   | 10.8333 |
| 5.65 | 19.1702 | 13.7427 | 31.5735 | 36 | yes | no |   | 10.7193 |
| 5.66 | 19.0272 | 13.5965 | 31.2269 | 36 | yes | no |   | 10.6053 |
| 5.67 | 18.8841 | 13.4503 | 30.8803 | 36 | yes | no |   | 10.4912 |
| 5.68 | 18.7411 | 13.3041 | 30.5337 | 36 | yes | no |   | 10.3772 |
| 5.69 | 18.598 | 13.1579 | 30.1871 | 36 | yes | no |   | 10.2632 |
| 5.7 | 18.4549 | 13.0117 | 29.8405 | 36 | yes | no |   | 10.1491 |

… (10 more rows in the original file)

(1 chart on this sheet)

**Sheet: Temperature**

| Leak of one outer ring against seal temperature, cabin air (scc/s) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| At the groove depth and cabin air set on the Hatch sheet. Gap leak is added for F75 in the cold, and for B70 if its squeeze is below 15 %. |   |   |   |   |   |   |
| Seal temp (C) | Water pressure at seal (kPa) | S70, dry part | S70, total | F75, total | B70, total | Limit |
| -30 | 0.038 | 0 | 0.0001 | 0.0007 | 0 | 0.0001 |
| -25 | 0.0633 | 0 | 0.0001 | 0.0002 | 0 | 0.0001 |
| -20 | 0.1033 | 0 | 0.0001 | 0.0001 | 0 | 0.0001 |
| -15 | 0.1653 | 0.0001 | 0.0002 | 0 | 0 | 0.0001 |
| -10 | 0.2599 | 0.0001 | 0.0003 | 0 | 0 | 0.0001 |
| -5 | 0.4018 | 0.0001 | 0.0004 | 0 | 0 | 0.0001 |
| 0 | 0.6112 | 0.0001 | 0.0006 | 0 | 0 | 0.0001 |
| 5 | 0.8724 | 0.0001 | 0.0008 | 0 | 0 | 0.0001 |
| 10 | 1.2279 | 0.0001 | 0.0012 | 0 | 0 | 0.0001 |
| 15 | 1.7052 | 0.0001 | 0.0016 | 0 | 0 | 0.0001 |
| 20 | 1.7722 | 0.0001 | 0.0017 | 0 | 0 | 0.0001 |
| 25 | 1.7722 | 0.0001 | 0.0017 | 0 | 0 | 0.0001 |
| 30 | 1.7722 | 0.0001 | 0.0017 | 0 | 0 | 0.0001 |
| 35 | 1.7722 | 0.0001 | 0.0017 | 0 | 0 | 0.0001 |
| 40 | 1.7722 | 0.0001 | 0.0017 | 0 | 0 | 0.0001 |
| 45 | 1.7722 | 0.0001 | 0.0017 | 0 | 0 | 0.0001 |
| 50 | 1.7722 | 0.0001 | 0.0017 | 0 | 0 | 0.0001 |
| F75 between -20 and 0 C is drawn as a straight line on a log scale through the -20 and -30 C runs. R055 at 0 C showed no gap leak. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Constants**

| The law and its constants |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Q = 4 D (1-s)^2 \* sum over gases of K(T) p    +  any open path.   K(T) = Kref exp\[-(E/R)(1/T - 1/Tref)\].  Q in scc/s, D in mm, p in kPa, K in scc mm / (mm2 s kPa). |   |   |   |   |   |   |   |   |   |
| Green = live from the fit sheets. Yellow = typed in; change here if a better number turns up. |   |   |   |   |   |   |   |   |   |
| Key | Compound | Gas | Kref | Tref (C) | E (kJ/mol) | Floor (1 = no credit below Tref) | D diffusion, 23 C (mm2/s) | E of D (kJ/mol) | Where it comes from |
| S70\|He | S70 | He | 0 | 23 | 14.9166 | 0 | 0.006 | 14.9166 | fitted, 13 ring runs |
| S70\|N2 | S70 | N2 | 0 | 23 | 11.5826 | 0 |   |   | fitted, 11 ring runs |
| S70\|O2 | S70 | O2 | 0 | 23 | 8.769 | 0 |   |   | fitted, 4 ring runs |
| S70\|Ar | S70 | Ar | 0 | 23 | 8.769 | 0 |   |   | fitted, 1 ring run |
| S70\|CO2 | S70 | CO2 | 0 | 23 | 8.769 | 0 |   |   | not run; taken as 5 times O2. Cabin has only 0.4 kPa, so it adds about 1 to 5 % |
| S70\|H2O | S70 | H2O | 0 | 23 | 0 | 0 |   |   | fitted, 3 ring runs at 23 C; flat with temperature, since slab at 38 C agrees |
| F75\|He | F75 | He | 0 | 23 | 28.5242 | 0 | 0.0002 | 28.5242 | fitted, 6 ring runs |
| F75\|N2 | F75 | N2 | 0 | 23 | 44.7301 | 0 | 0 | 51.9733 | fitted, 2 ring runs |
| F75\|O2 | F75 | O2 | 0 | 23 | 41.3499 | 0 | 0 | 51.9733 | fitted, 2 ring runs |
| F75\|Ar | F75 | Ar | 0 | 23 | 41.3499 | 0 |   |   | not run; set equal to O2 (true of S70 within 2 %) |
| F75\|CO2 | F75 | CO2 | 0 | 23 | 41.3499 | 0 |   |   | not run; taken as 5 times O2. Cabin has only 0.4 kPa, so it adds about 1 to 5 % |
| F75\|H2O | F75 | H2O | 0 | 38 | 44.7301 | 1 |   |   | supplier slab at 38 C, no ring run. Above 38 C it rises at the nitrogen rate, the steepest seen: a high guess on purpose |
| B70\|He | B70 | He | 0 | 23 | 24.2107 | 0 | 0.0006 | 24.2107 | fitted, 13 ring runs |
| B70\|N2 | B70 | N2 | 0 | 23 | 54.099 | 0 | 0 | 51.3248 | fitted, 2 ring runs |
| B70\|O2 | B70 | O2 | 0 | 23 | 44.8908 | 0 | 0 | 47.7995 | fitted, 2 ring runs |
| B70\|Ar | B70 | Ar | 0 | 23 | 44.8908 | 0 |   |   | not run; set equal to O2 (true of S70 within 2 %) |
| B70\|CO2 | B70 | CO2 | 0 | 23 | 44.8908 | 0 |   |   | not run; taken as 5 times O2. Cabin has only 0.4 kPa, so it adds about 1 to 5 % |
| B70\|H2O | B70 | H2O | 0 | 38 | 54.099 | 1 |   |   | supplier slab at 38 C, no ring run. Above 38 C it rises at the nitrogen rate, the steepest seen: a high guess on purpose |
| Compression force, N per mm of ring, 6.99 cord, 23 C, first closure (GEP data sheet) |   |   |   |   |   |   |   |   |   |
| Squeeze (%) | S70 | F75 | B70 |   |   |   |   |   |   |
| 10 | 1.1 | 1.5 | 1.1 |   |   |   |   |   |   |
| 15 | 1.9 | 2.6 | 1.9 |   |   |   |   |   |   |
| 20 | 2.9 | 3.9 | 2.9 |   |   |   |   |   |   |
| 25 | 4.2 | 5.7 | 4.3 |   |   |   |   |   |   |
| 30 | 6.1 | 8.4 | 6.4 |   |   |   |   |   |   |
| Other properties |   |   |   |   |   |   |   |   |   |
| Property | S70 | F75 | B70 | Aluminum | Source |   |   |   |   |
| Linear expansion (1e-6/C) | 215 | 160 | 170 | 23.6 | GEP sheet; 7075 handbook |   |   |   |   |
| Least squeeze shown gap-tight at -30 C (%) | 12 | 99 | 15 |   | run log: S70 R050/R054; B70 R087/R089/R091. F75 leaked at 20 and 25 %, so none (99) |   |   |   |   |
| Least squeeze shown gap-tight at 23 C and above (%) | 12 | 20 | 12 |   | run log; not tried lower |   |   |   |   |
| Compression set, 22 h at 70 C (%) | 8 | 11 | 22 |   | GEP sheet |   |   |   |   |
| Gap leak, cabin air, 12-in ring at -20 C (scc/s) | 0 | 0 | 0 |   | R063, 20 % squeeze |   |   |   |   |
| Gap leak, cabin air, 12-in ring at -30 C (scc/s) | 0 | 0.0002 | 0 |   | F75 R067 at 20 %; B70 R093 at 12 %, applied only if squeeze is below the gap-tight value |   |   |   |   |

**Sheet: Runs**

| Run log with the law beside every run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to S are the log as received. Columns T on are live. Ratio = measured / law. Nothing was dropped; "Used for" says where each run went. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Start | Rig | Ring | Compound | Cord dia (mm) | Squeeze (%) | Seal temp (C) | Gas | Gas dew point (C) | Upstream (kPa abs) | Method | Dwell (h) | Reading (scc/s) | Det. limit (scc/s) | Type |
| R001 | 2025-10-13 08:40 | B | S-01 | S70 | 5.34 | 20 | 23 | He | &lt; -60 | 101.3 | MSLD | 0.25 | 0 | 0 | screen |
| R002 | 2025-10-13 11:55 | B | F-01 | F75 | 5.36 | 20 | 23.1 | He | &lt; -60 | 101.3 | MSLD | 0.25 | &lt; DL | 0 | screen |
| R003 | 2025-10-13 12:46 | B | B-01 | B70 | 5.32 | 20 | 22.7 | He | &lt; -60 | 101.3 | MSLD | 0.25 | &lt; DL | 0 | screen |
| R004 | 2025-10-13 13:37 | B | S-02 | S70 | 5.31 | 20 | 22.8 | He | &lt; -60 | 101.3 | MSLD | 0.25 | 0 | 0 | screen |
| R005 | 2025-10-13 15:52 | B | F-02 | F75 | 5.33 | 20 | 23 | He | &lt; -60 | 101.3 | MSLD | 0.25 | &lt; DL | 0 | screen |
| R006 | 2025-10-14 08:05 | B | B-02 | B70 | 5.35 | 20 | 22.8 | He | &lt; -60 | 101.3 | MSLD | 0.25 | &lt; DL | 0 | screen |
| R007 | 2025-10-14 09:50 | B | S-01 | S70 | 5.34 | 20 | 23 | He | &lt; -60 | 101.3 | MSLD | 6 | 0 | 0 | soak |
| R008 | 2025-10-14 16:26 | B | S-01 | S70 | 5.34 | 20 | 22.9 | He | &lt; -60 | 50.7 | MSLD | 6 | 0 | 0 | soak |
| R009 | 2025-10-15 08:05 | B | S-01 | S70 | 5.34 | 20 | 22.8 | He | &lt; -60 | 202.6 | MSLD | 6 | 0 | 0 | soak |
| R010 | 2025-10-15 16:05 | B | S-01 | S70 | 5.34 | 20 | 23 | He | &lt; -60 | 304 | MSLD | 6 | 0.0001 | 0 | soak |
| R011 | 2025-10-16 08:05 | B | S-01 | S70 | 5.34 | 20 | 23 | N2 | &lt; -60 | 101.3 | ACC | 8 | 0 | 0 | soak |
| R012 | 2025-10-17 08:50 | B | S-01 | S70 | 5.34 | 20 | 23 | N2 | &lt; -60 | 202.6 | ACC | 8 | 0 | 0 | soak |
| R013 | 2025-10-20 08:35 | B | S-01 | S70 | 5.34 | 20 | 23 | N2 | &lt; -60 | 50.7 | ACC | 8 | 0 | 0 | soak |
| R014 | 2025-10-20 09:10 | A | S-03 | S70 | 5.35 | 20 | 50.2 | He | &lt; -60 | 101.3 | MSLD | 5 | 0 | 0 | soak |
| R015 | 2025-10-21 08:05 | B | S-02 | S70 | 5.31 | 20 | 23.3 | O2 | &lt; -60 | 101.3 | ACC | 8 | 0 | 0 | soak |
| R016 | 2025-10-21 08:05 | A | S-03 | S70 | 5.35 | 20 | 50.2 | N2 | &lt; -60 | 101.3 | ACC | 6 | 0 | 0 | soak |
| R017 | 2025-10-21 14:41 | A | S-03 | S70 | 5.35 | 20 | 50 | O2 | &lt; -60 | 101.3 | ACC | 6 | 0 | 0 | soak |
| R018 | 2025-10-22 08:20 | A | S-03 | S70 | 5.35 | 20 | 50.2 | dry air | &lt; -60 | 101.3 | ACC | 6 | 0 | 0 | soak |
| R019 | 2025-10-22 08:50 | B | S-02 | S70 | 5.31 | 20 | 22.7 | Ar | &lt; -60 | 101.3 | ACC | 8 | 0 | 0 | soak |
| R020 | 2025-10-22 14:56 | A | S-03 | S70 | 5.35 | 20 | 70.2 | He | &lt; -60 | 101.3 | MSLD | 4 | 0 | 0 | soak |
| R021 | 2025-10-23 08:20 | A | S-03 | S70 | 5.35 | 20 | 70 | N2 | &lt; -60 | 101.3 | ACC | 5 | 0 | 0 | soak |
| R022 | 2025-10-23 08:50 | B | S-02 | S70 | 5.31 | 20 | 22.7 | dry air | &lt; -60 | 101.3 | ACC | 8 | 0 | 0 | soak |
| R023 | 2025-10-23 14:50 | A | S-03 | S70 | 5.35 | 20 | 70.2 | O2 | &lt; -60 | 101.3 | ACC | 5 | 0.0001 | 0 | soak |
| R024 | 2025-10-24 08:05 | B | S-02 | S70 | 5.31 | 12 | 23.3 | He | &lt; -60 | 101.3 | MSLD | 6 | 0 | 0 | soak |
| R025 | 2025-10-24 08:50 | A | S-04 | S70 | 5.32 | 20 | 49.7 | dry air | &lt; -60 | 101.3 | ACC | 6 | 0 | 0 | soak |
| R026 | 2025-10-24 16:50 | A | B-03 | B70 | 5.33 | 20 | 50 | He | &lt; -60 | 101.3 | MSLD | 16 | 0 | 0 | soak |
| R027 | 2025-10-27 08:50 | B | S-02 | S70 | 5.31 | 25 | 23 | He | &lt; -60 | 101.3 | MSLD | 6 | 0 | 0 | soak |
| R028 | 2025-10-27 08:50 | A | B-03 | B70 | 5.33 | 20 | 69.9 | He | &lt; -60 | 101.3 | MSLD | 8 | 0 | 0 | soak |
| R029 | 2025-10-27 16:20 | B | S-02 | S70 | 5.31 | 30 | 23 | He | &lt; -60 | 101.3 | MSLD | 6 | 0 | 0 | soak |
| R030 | 2025-10-28 08:20 | B | S-03 | S70 | 5.35 | 12 | 23 | N2 | &lt; -60 | 101.3 | ACC | 8 | 0 | 0 | soak |
| R031 | 2025-10-28 08:35 | A | B-03 | B70 | 5.33 | 20 | 50.3 | N2 | &lt; -60 | 101.3 | ACC | 264 | 0 | 0 | soak |
| R034 | 2025-10-29 08:50 | B | S-03 | S70 | 5.35 | 30 | 22.7 | N2 | &lt; -60 | 101.3 | ACC | 10 | 0 | 0 | soak |
| R035 | 2025-10-30 08:50 | B | S-05 | S70 | 3.53 | 20 | 23 | He | &lt; -60 | 101.3 | MSLD | 6 | 0 | 0 | soak |
| R036 | 2025-10-31 08:35 | B | S-05 | S70 | 3.53 | 20 | 22.9 | N2 | &lt; -60 | 101.3 | ACC | 8 | 0 | 0 | soak |
| R037 | 2025-11-03 08:35 | B | F-01 | F75 | 5.36 | 20 | 22.9 | He | &lt; -60 | 101.3 | MSLD | 72 | 0 | 0 | soak |
| R038 | 2025-11-06 09:35 | B | F-01 | F75 | 5.36 | 20 | 22.9 | He | &lt; -60 | 202.6 | MSLD | 72 | 0 | 0 | soak |
| R039 | 2025-11-10 08:20 | B | B-01 | B70 | 5.32 | 20 | 23 | He | &lt; -60 | 101.3 | MSLD | 24 | 0 | 0 | soak |
| R040 | 2025-11-10 08:50 | A | B-03 | B70 | 5.33 | 20 | 49.8 | O2 | &lt; -60 | 101.3 | ACC | 168 | 0 | 0 | soak |
| R041 | 2025-11-10 10:00 | C | S-03 | S70 | 5.35 | 20 | -0.3 | He | &lt; -60 | 101.3 | MSLD | 8 | 0 | 0 | soak |
| R042 | 2025-11-11 08:50 | C | S-03 | S70 | 5.35 | 20 | -0.2 | N2 | &lt; -60 | 101.3 | ACC | 12 | 0 | 0 | soak |
| R043 | 2025-11-11 08:56 | B | B-01 | B70 | 5.32 | 20 | 22.8 | He | &lt; -60 | 202.6 | MSLD | 24 | 0 | 0 | soak |
| R044 | 2025-11-12 08:05 | C | S-03 | S70 | 5.35 | 20 | -29.9 | He | &lt; -60 | 101.3 | MSLD | 12 | 0 | 0 | soak |
| R045 | 2025-11-12 11:56 | B | B-01 | B70 | 5.32 | 20 | 22.8 | He | &lt; -60 | 50.7 | MSLD | 24 | 0 | 0 | soak |
| R046 | 2025-11-13 08:35 | C | S-03 | S70 | 5.35 | 20 | -30.2 | N2 | &lt; -60 | 101.3 | ACC | 24 | 0 | 0 | soak |
| R047 | 2025-11-13 12:32 | B | B-02 | B70 | 5.35 | 12 | 23 | He | &lt; -60 | 101.3 | MSLD | 24 | 0 | 0 | soak |
| R048 | 2025-11-14 09:35 | C | S-03 | S70 | 5.35 | 20 | -30 | O2 | &lt; -60 | 101.3 | ACC | 24 | 0 | 0 | soak |
| R049 | 2025-11-14 15:32 | B | B-02 | B70 | 5.35 | 30 | 22.9 | He | &lt; -60 | 101.3 | MSLD | 24 | 0 | 0 | soak |
| R050 | 2025-11-17 08:05 | C | S-04 | S70 | 5.32 | 12 | -29.9 | He | &lt; -60 | 101.3 | MSLD | 12 | 0 | 0 | soak |
| R051 | 2025-11-17 08:35 | B | B-05 | B70 | 3.52 | 20 | 23 | He | &lt; -60 | 101.3 | MSLD | 20 | 0 | 0 | soak |
| R052 | 2025-11-17 09:50 | A | B-03 | B70 | 5.33 | 20 | 69.8 | N2 | &lt; -60 | 101.3 | ACC | 96 | 0 | 0 | soak |
| R053 | 2025-11-18 08:05 | B | B-01 | B70 | 5.32 | 20 | 23.2 | N2 | &lt; -60 | 101.3 | ACC | 72 | &lt; DL | 0 | soak |
| R054 | 2025-11-18 08:50 | C | S-04 | S70 | 5.32 | 12 | -30 | N2 | &lt; -60 | 101.3 | ACC | 24 | 0 | 0 | soak |
| R055 | 2025-11-19 10:20 | C | F-02 | F75 | 5.33 | 20 | -0.2 | He | &lt; -60 | 101.3 | MSLD | 168 | 0 | 0 | soak |
| R056 | 2025-11-21 10:05 | B | B-02 | B70 | 5.35 | 20 | 23.2 | dry air | &lt; -60 | 101.3 | ACC | 72 | 0 | 0 | soak |
| R057 | 2025-11-21 10:26 | A | B-03 | B70 | 5.33 | 20 | 70.3 | O2 | &lt; -60 | 101.3 | ACC | 66 | 0 | 0 | soak |
| R058 | 2025-11-24 08:05 | A | B-04 | B70 | 5.34 | 20 | 69.8 | dry air | &lt; -60 | 101.3 | ACC | 96 | 0 | 0 | soak |
| R059 | 2025-11-24 11:35 | B | F-01 | F75 | 5.36 | 20 | 23.3 | N2 | &lt; -60 | 101.3 | ACC | 72 | &lt; DL | 0 | soak |

… (42 more rows and more columns in the original file)

**Sheet: Fit\_permeation**

| Permeation constants, fitted from the settled readings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K = Q / \[4 D (1-s)^2 p\]. ln K against 1/T gives K at 23 C and the activation energy E. All live from the Runs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| S70  He   (13 runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R007 | 23 | 20 | 101.3 | 0 | 0 | 0 | -22.1332 | 0 | 0.0156 | K at 23 C | 0 | 0.0066 |
| R008 | 22.9 | 20 | 50.7 | 0 | 0 | 0 | -22.131 | 0 | 0.0199 | E (kJ/mol) | 14.9166 | 0.1645 |
| R009 | 22.8 | 20 | 202.6 | 0 | 0 | 0 | -22.1228 | 0 | 0.0304 |   |   |   |
| R010 | 23 | 20 | 304 | 0.0001 | 0 | 0 | -22.1369 | 0 | 0.0118 |   |   |   |
| R014 | 50.2 | 20 | 101.3 | 0 | -0.0003 | 0 | -21.6496 | 0 | -0.0106 |   |   |   |
| R020 | 70.2 | 20 | 101.3 | 0 | -0.0005 | 0 | -21.3159 | 0 | -0.0001 |   |   |   |
| R024 | 23.3 | 12 | 101.3 | 0 | -0 | 0 | -22.1704 | 0 | -0.0275 |   |   |   |
| R027 | 23 | 25 | 101.3 | 0 | 0 | 0 | -22.1792 | 0 | -0.0301 |   |   |   |
| R029 | 23 | 30 | 101.3 | 0 | 0 | 0 | -22.1659 | 0 | -0.0171 |   |   |   |
| R035 | 23 | 20 | 101.3 | 0 | 0 | 0 | -22.1332 | 0 | 0.0156 |   |   |   |
| R041 | -0.3 | 20 | 101.3 | 0 | 0.0003 | 0 | -22.6685 | 0 | -0.0025 |   |   |   |
| R044 | -29.9 | 20 | 101.3 | 0 | 0.0007 | 0 | -23.4369 | 0 | 0.0296 |   |   |   |
| R050 | -29.9 | 12 | 101.3 | 0 | 0.0007 | 0 | -23.4988 | 0 | -0.0321 |   |   |   |
| S70  N2   (11 runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R011 | 23 | 20 | 101.3 | 0 | 0 | 0 | -22.3082 | 0 | 0.0254 | K at 23 C | 0 | 0.0076 |
| R012 | 23 | 20 | 202.6 | 0 | 0 | 0 | -22.3269 | 0 | 0.0064 | E (kJ/mol) | 11.5826 | 0.174 |
| R013 | 23 | 20 | 50.7 | 0 | 0 | 0 | -22.3043 | 0 | 0.0295 |   |   |   |
| R016 | 50.2 | 20 | 101.3 | 0 | -0.0003 | 0 | -21.932 | 0 | 0.0056 |   |   |   |
| R021 | 70 | 20 | 101.3 | 0 | -0.0005 | 0 | -21.7123 | 0 | -0.023 |   |   |   |
| R030 | 23 | 12 | 101.3 | 0 | 0 | 0 | -22.3394 | 0 | -0.0061 |   |   |   |
| R034 | 22.7 | 30 | 101.3 | 0 | 0 | 0 | -22.3413 | 0 | -0.0032 |   |   |   |
| R036 | 22.9 | 20 | 101.3 | 0 | 0 | 0 | -22.3269 | 0 | 0.008 |   |   |   |
| R042 | -0.2 | 20 | 101.3 | 0 | 0.0003 | 0 | -22.7807 | 0 | -0.0464 |   |   |   |
| R046 | -30.2 | 20 | 101.3 | 0 | 0.0007 | 0 | -23.3389 | 0 | 0.0249 |   |   |   |
| R054 | -30 | 12 | 101.3 | 0 | 0.0007 | 0 | -23.3773 | 0 | -0.0184 |   |   |   |
| S70  O2   (4 runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R015 | 23.3 | 20 | 101.3 | 0 | -0 | 0 | -21.5968 | 0 | 0.0214 | K at 23 C | 0 | 0.0088 |
| R017 | 50 | 20 | 101.3 | 0 | -0.0003 | 0 | -21.3274 | 0 | -0.0035 | E (kJ/mol) | 8.769 | 0.1599 |
| R023 | 70.2 | 20 | 101.3 | 0.0001 | -0.0005 | 0 | -21.142 | 0 | -0.01 |   |   |   |
| R048 | -30 | 20 | 101.3 | 0 | 0.0007 | 0 | -22.4054 | 0 | -0.0076 |   |   |   |
| S70  Ar   (1 run) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R019 | 22.7 | 20 | 101.3 | 0 | 0 | 0 | -21.6369 | 0 | 0 | K at 23 C | 0 |   |
|   |   |   |   |   |   |   |   |   |   | E (kJ/mol) | 8.769 | one run: E taken from O2 |
| F75  He   (6 runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R037 | 22.9 | 20 | 101.3 | 0 | 0 | 0 | -22.9591 | 0 | 0.0327 | K at 23 C | 0 | 0.0095 |
| R038 | 22.9 | 20 | 202.6 | 0 | 0 | 0 | -22.9952 | 0 | -0.0039 | E (kJ/mol) | 28.5242 | 0.3165 |
| R055 | -0.2 | 20 | 101.3 | 0 | 0.0003 | 0 | -23.9748 | 0 | -0.0028 |   |   |   |
| R061 | 50.1 | 20 | 101.3 | 0 | -0.0003 | 0 | -22.0393 | 0 | -0.0228 |   |   |   |
| R070 | 69.7 | 20 | 101.3 | 0 | -0.0005 | 0 | -21.3969 | 0 | 0.0126 |   |   |   |
| R076 | 22.8 | 20 | 101.3 | 0 | 0 | 0 | -23.0101 | 0 | -0.0148 |   |   |   |
| F75  N2   (2 runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R072 | 50 | 20 | 101.3 | 0 | -0.0003 | 0 | -25.2394 | 0 | 0 | K at 23 C | 0 | two runs: exact line |
| R088 | 70 | 20 | 101.3 | 0 | -0.0005 | 0 | -24.2691 | 0 | 0 | E (kJ/mol) | 44.7301 | about +/- 2 from 3 % readings |
| F75  O2   (2 runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R085 | 50.1 | 20 | 101.3 | 0 | -0.0003 | 0 | -23.8291 | 0 | 0 | K at 23 C | 0 | two runs: exact line |
| R090 | 70.3 | 20 | 101.3 | 0 | -0.0005 | 0 | -22.9242 | 0 | 0 | E (kJ/mol) | 41.3499 | about +/- 2 from 3 % readings |
| B70  He   (13 runs) |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Seal temp (C) | Squeeze (%) | Upstream (kPa) | Reading (scc/s) | 1/T - 1/296.15 | K (scc mm / mm2 s kPa) | ln K | Law | Residual |   |   |   |
| R026 | 50 | 20 | 101.3 | 0 | -0.0003 | 0 | -22.6337 | 0 | 0.0239 | K at 23 C | 0 | 0.0088 |
| R028 | 69.9 | 20 | 101.3 | 0 | -0.0005 | 0 | -22.1436 | 0 | -0.009 | E (kJ/mol) | 24.2107 | 0.1868 |

… (19 more rows in the original file)

**Sheet: Fit\_shape**

| Is the shape right? Let the data choose the powers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ln Q fitted to pressure, (1-s), cord diameter and 1/T together. Slab law expects 1, 2 and 0. |   |   |   |   |   |   |   |   |   |
| Fixture ring mean diameter (mm) | 304.8 |   |   |   |   |   |   |   |   |
| S70  He |   |   |   |   |   |   |   |   |   |
| Run | ln(p/101.3) | ln(1-s) | ln(cord/5.33) | 1/T - 1/296.15 | ln Q | Power on | Fitted | Std. error | Slab law |
| R007 | 0 | -0.2231 | 0.0019 | 0 | -10.8554 | pressure | 1.0105 | 0.0182 | 1 |
| R008 | -0.6922 | -0.2231 | 0.0019 | 0 | -11.5454 | (1 - s) | 1.9561 | 0.1363 | 2 |
| R009 | 0.6931 | -0.2231 | 0.0019 | 0 | -10.1519 | cord diameter | -0.0402 | 0.066 | 0 |
| R010 | 1.0989 | -0.2231 | 0.0019 | 0 | -9.7603 | rms scatter | 0.0261 |   |   |
| R014 | 0 | -0.2231 | 0.0037 | -0.0003 | -10.3719 |   |   |   |   |
| R020 | 0 | -0.2231 | 0.0037 | -0.0005 | -10.0382 |   |   |   |   |
| R024 | 0 | -0.1278 | -0.0038 | -0 | -10.702 |   |   |   |   |
| R027 | 0 | -0.2877 | -0.0038 | 0 | -11.0305 |   |   |   |   |
| R029 | 0 | -0.3567 | -0.0038 | 0 | -11.1553 |   |   |   |   |
| R035 | 0 | -0.2231 | -0.4121 | 0 | -10.8554 |   |   |   |   |
| R041 | 0 | -0.2231 | 0.0037 | 0.0003 | -11.3907 |   |   |   |   |
| R044 | 0 | -0.2231 | 0.0037 | 0.0007 | -12.1592 |   |   |   |   |
| R050 | 0 | -0.1278 | -0.0019 | 0.0007 | -12.0304 |   |   |   |   |
| S70  N2 |   |   |   |   |   |   |   |   |   |
| Run | ln(p/101.3) | ln(1-s) | ln(cord/5.33) | 1/T - 1/296.15 | ln Q | Power on | Fitted | Std. error | Slab law |
| R011 | 0 | -0.2231 | 0.0019 | 0 | -11.0305 | pressure | 0.9837 | 0.0294 | 1 |
| R012 | 0.6931 | -0.2231 | 0.0019 | 0 | -10.356 | (1 - s) | 1.941 | 0.1591 | 2 |
| R013 | -0.6922 | -0.2231 | 0.0019 | 0 | -11.7187 | cord diameter | -0.0214 | 0.073 | 0 |
| R016 | 0 | -0.2231 | 0.0037 | -0.0003 | -10.6543 | rms scatter | 0.0288 |   |   |
| R021 | 0 | -0.2231 | 0.0037 | -0.0005 | -10.4345 |   |   |   |   |
| R030 | 0 | -0.1278 | 0.0037 | 0 | -10.8711 |   |   |   |   |
| R034 | 0 | -0.3567 | 0.0037 | 0 | -11.3306 |   |   |   |   |
| R036 | 0 | -0.2231 | -0.4121 | 0 | -11.0492 |   |   |   |   |
| R042 | 0 | -0.2231 | 0.0037 | 0.0003 | -11.503 |   |   |   |   |
| R046 | 0 | -0.2231 | 0.0037 | 0.0007 | -12.0611 |   |   |   |   |
| R054 | 0 | -0.1278 | -0.0019 | 0.0007 | -11.9089 |   |   |   |   |
| B70  He |   |   |   |   |   |   |   |   |   |
| Run | ln(p/101.3) | ln(1-s) | ln(cord/5.33) | 1/T - 1/296.15 | ln Q | Power on | Fitted | Std. error | Slab law |
| R026 | 0 | -0.2231 | 0 | -0.0003 | -11.3559 | pressure | 0.9964 | 0.0316 | 1 |
| R028 | 0 | -0.2231 | 0 | -0.0005 | -10.8658 | (1 - s) | 1.8393 | 0.1579 | 2 |
| R039 | 0 | -0.2231 | -0.0019 | 0 | -12.2181 | cord diameter | -0.0803 | 0.078 | 0 |
| R043 | 0.6931 | -0.2231 | -0.0019 | 0 | -11.5189 | rms scatter | 0.031 |   |   |
| R045 | -0.6922 | -0.2231 | -0.0019 | 0 | -12.8992 |   |   |   |   |
| R047 | 0 | -0.1278 | 0.0037 | 0 | -12.0007 |   |   |   |   |
| R049 | 0 | -0.3567 | 0.0037 | 0 | -12.4418 |   |   |   |   |
| R051 | 0 | -0.2231 | -0.4149 | 0 | -12.1688 |   |   |   |   |
| R080 | 0 | -0.2231 | 0.0019 | 0.0003 | -13.0736 |   |   |   |   |
| R084 | 0 | -0.2231 | 0.0019 | 0.0007 | -14.3482 |   |   |   |   |
| R087 | 0 | -0.1625 | 0.0019 | 0.0007 | -14.2478 |   |   |   |   |
| R089 | 0 | -0.1625 | 0.0037 | 0.0007 | -14.1736 |   |   |   |   |
| R095 | 0 | -0.1278 | 0.0019 | 0 | -12.0594 |   |   |   |   |
| Why: a round cord squeezed to height h = d(1-s) keeps its area, so its mean width is w = pi d / \[4(1-s)\]. Flow through it per unit length is K p h/w = K p (4/pi)(1-s)^2. Cord diameter cancels. |   |   |   |   |   |   |   |   |   |

**Sheet: Fit\_water**

| Water vapor: the house-air runs on ring S-06 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Upstream air had water in it. Take off the dry-air leak; what is left follows the water pressure, not the total pressure. |   |   |   |   |   |   |   |
| Run | Dew point (C) | Water pressure (kPa) | Upstream total (kPa) | Reading (scc/s) | Dry-air part, law (scc/s) | Water part (scc/s) | K water (scc mm / mm2 s kPa) |
| R079 | 2 | 0.7059 | 101.3 | 0.0001 | 0 | 0.0001 | 0 |
| R081 | 9 | 1.148 | 101.3 | 0.0002 | 0 | 0.0002 | 0 |
| R083 | 9 | 1.148 | 202.6 | 0.0002 | 0 | 0.0002 | 0 |
| K water, S70, 23 C, mean of three |   |   |   |   |   |   | 0 |
| Supplier slab test (ASTM E96) turned into the same units |   |   |   |   |   |   |   |
| Compound | WVTR (g mm / m2 day) | Slab temp (C) | Humidity (%) | Water pressure (kPa) | K water at 38 C (scc mm / mm2 s kPa) | Ring / slab |   |
| S70 | 90 | 38 | 90 | 5.9673 | 0 | 1.0298 |   |
| F75 | 1.1 | 38 | 90 | 5.9673 | 0 |   |   |
| B70 | 0.5 | 38 | 90 | 5.9673 | 0 |   |   |
| The silicone ring and the silicone slab agree, with nothing adjusted. That is the ground for using the slab numbers for F75 and B70, which were never run with wet air. |   |   |   |   |   |   |   |
| At 2 atm the dew point was read at test pressure, so the water pressure was the same as at 1 atm and so was the water leak. A bad fitting would have leaked two to four times more. |   |   |   |   |   |   |   |

**Sheet: Fit\_channel**

| Flow through an open path: the scratched ring S-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q = a p^2 / (2 mu T) + b p / sqrt(M T).  First term viscous, second molecular. p in kPa, T in K, M in g/mol, mu in uPa s. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Gas | Seal temp (C) | Upstream (kPa) | Reading (scc/s) | Rubber part, law | Scratch part | Viscosity (uPa s) | Viscous term / a | Molecular term / b | x1 = viscous/Q | x2 = molecular/Q | One | Law, scratch part | Measured / law | Viscous share |
| R062 | He | 22.7 | 101.3 | 0.0002 | 0 | 0.0002 | 19.659 | 0.8822 | 2.9438 | 5408.38 | 18047.4 | 1 | 0.0002 | 1.0223 | 0.6772 |
| R064 | N2 | 22.7 | 101.3 | 0.0002 | 0 | 0.0001 | 17.5858 | 0.9862 | 1.1127 | 6931.43 | 7820.97 | 1 | 0.0001 | 1.0144 | 0.8612 |
| R065 | N2 | 23 | 50.7 | 0 | 0 | 0 | 17.5983 | 0.2466 | 0.5566 | 6181.72 | 13953.3 | 1 | 0 | 0.9987 | 0.7562 |
| R069 | He | 23 | 50.7 | 0.0001 | 0 | 0.0001 | 19.6721 | 0.2206 | 1.4726 | 4243.37 | 28325 | 1 | 0.0001 | 0.9849 | 0.5119 |
| R071 | N2 | 23 | 202.6 | 0.0005 | 0 | 0.0005 | 17.5983 | 3.9379 | 2.2244 | 7670.25 | 4332.57 | 1 | 0.0005 | 0.9849 | 0.9253 |
| R074 | He | 23.3 | 202.6 | 0.0006 | 0 | 0.0005 | 19.6853 | 3.5169 | 5.8816 | 6467.68 | 10816.5 | 1 | 0.0005 | 1.0189 | 0.8072 |
| R075 | N2 | 22.9 | 304 | 0.0012 | 0 | 0.0012 | 17.5941 | 8.8713 | 3.3382 | 7630.11 | 2871.16 | 1 | 0.0011 | 1.0154 | 0.949 |
| R077 | He | 23.1 | 304 | 0.0012 | 0.0001 | 0.0011 | 19.6765 | 7.927 | 8.8282 | 7123.14 | 7932.95 | 1 | 0.0011 | 0.9889 | 0.8628 |
| R094 | N2 | 50 | 101.3 | 0.0001 | 0 | 0.0001 | 18.7066 | 0.8488 | 1.0647 | 6867.38 | 8614.47 | 1 | 0.0001 | 1.0082 | 0.8481 |
| R096 | N2 | -30.1 | 101.3 | 0.0002 | 0 | 0.0002 | 15.3249 | 1.3775 | 1.2277 | 7472.38 | 6659.56 | 1 | 0.0002 | 0.9692 | 0.8871 |
| Fitted constants (relative least squares, live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| a, viscous | 0.0001 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| b, molecular | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depth implied (um) | 4.8004 | slit with first-order slip, good to perhaps a factor of 1.5; about 3 um seen under the scope |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas properties |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas | Viscosity at 0 C (uPa s) | Temperature power | Molar mass (g/mol) |   |   |   |   |   |   |   |   |   |   |   |   |
| He | 18.65 | 0.66 | 4.0026 |   |   |   |   |   |   |   |   |   |   |   |   |
| N2 | 16.63 | 0.7 | 28.013 |   |   |   |   |   |   |   |   |   |   |   |   |
| Air | 17.16 | 0.7 | 28.96 |   |   |   |   |   |   |   |   |   |   |   |   |
| Cold runs: which kind of flow? Molecular flow gives He/N2 = 2.65. Rubber gives other ratios. (rubber part taken off) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compound | Temp (C) | Squeeze (%) | He run | N2 run | He gap leak | N2 gap leak | He / N2 |   |   |   |   |   |   |   |   |
| F75 | -20 | 20 | R060 | R063 | 0 | 0 | 2.4489 |   |   |   |   |   |   |   |   |
| F75 | -30 | 20 | R066 | R067 | 0.0004 | 0.0002 | 2.5309 |   |   |   |   |   |   |   |   |
| B70 | -30 | 12 | R092 | R093 | 0 | 0 | 2.6295 |   |   |   |   |   |   |   |   |
| Same squeeze set at room temperature seals again when warm (R076, R095). B70 at 15 % and 20 % squeeze at -30 C showed no gap leak on two rings (R084, R086, R087, R089, R091). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fit\_lag**

| How long the gas takes: diffusion constants from the time series |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reading/plateau = 1 + 2 sum (-1)^n exp(-n^2 pi^2 D t / w^2), with w the squeezed cord width. Same slab picture as the steady law. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Compound | Gas | Seal temp (C) | Squeeze (%) | Path w (mm) | Plateau (scc/s) | D (mm2/s) | rms misfit, % of plateau | Time lag w^2/6D (h) | Half-time from data (h) | D from half-time (mm2/s) | Half-time D / fitted D |
| R007 | S70 | He | 23 | 20 | 5.2425 | 0 | 0.006 | 0.0084 | 0.2117 | 0.1778 | 0.006 | 0.9919 |
| R037 | F75 | He | 22.9 | 20 | 5.2622 | 0 | 0.0002 | 0.0082 | 8.0273 | 6.7342 | 0.0002 | 0.9927 |
| R039 | B70 | He | 23 | 20 | 5.2229 | 0 | 0.0006 | 0.0086 | 2.1441 | 1.7894 | 0.0006 | 0.9979 |
| R031 | B70 | N2 | 50.3 | 20 | 5.2327 | 0 | 0 | 0.0077 | 51.6566 | 43.4386 | 0 | 0.9904 |
| R052 | B70 | N2 | 69.8 | 20 | 5.2327 | 0 | 0.0001 | 0.0079 | 17.4512 | 14.5352 | 0.0001 | 0.9999 |
| R040 | B70 | O2 | 49.8 | 20 | 5.2327 | 0 | 0 | 0.0077 | 29.6319 | 24.6777 | 0 | 1 |
| R057 | B70 | O2 | 70.3 | 20 | 5.2327 | 0 | 0.0001 | 0.0083 | 10.2395 | 8.5232 | 0.0001 | 1.0005 |
| R072 | F75 | N2 | 50 | 20 | 5.2425 | 0 | 0 | 0.0084 | 68.1894 | 57.2424 | 0 | 0.9921 |
| R088 | F75 | N2 | 70 | 20 | 5.2425 | 0 | 0.0001 | 0.0078 | 22.0829 | 18.462 | 0.0001 | 0.9961 |
| Columns G and H were found by least squares outside the workbook and typed in. Column I is live: change G or H (or run Solver on I) and it responds. Columns K to M are an independent live check. |   |   |   |   |   |   |   |   |   |   |   |   |
| Diffusion at 23 C and its activation energy |   |   |   |   |   |   |   |   |   |   |   |   |
| Compound | Gas | D at 23 C (mm2/s) | E of D (kJ/mol) | How |   |   |   |   |   |   |   |   |
| S70 | He | 0.006 | 14.9166 | one temperature; E assumed equal to that of K |   |   |   |   |   |   |   |   |
| F75 | He | 0.0002 | 28.5242 | one temperature; E assumed equal to that of K |   |   |   |   |   |   |   |   |
| B70 | He | 0.0006 | 24.2107 | one temperature; E assumed equal to that of K |   |   |   |   |   |   |   |   |
| F75 | N2 | 0 | 51.9733 | two temperatures, carried down to 23 C |   |   |   |   |   |   |   |   |
| B70 | N2 | 0 | 51.3248 | two temperatures, carried down to 23 C |   |   |   |   |   |   |   |   |
| B70 | O2 | 0 | 47.7995 | two temperatures, carried down to 23 C |   |   |   |   |   |   |   |   |
| F75 | O2 | 0 | 51.9733 | no time series; B70 ratio O2/N2 assumed. Only used to show the dwell was long enough |   |   |   |   |   |   |   |   |

**Sheet: Series**

| Time series with the slab breakthrough curve |   |   |   |   |   |
|---|---|---|---|---|---|
| Columns E and F are live from the diffusion constants on Fit\_lag. |   |   |   |   |   |
| Run | Elapsed (h) | Reading (scc/s) | Seal temp (C) | Law (scc/s) | (Reading - law) / plateau |
| R007 | 0.04 | 0 | 22.8 | 0 | 0 |
| R007 | 0.08 | 0 | 23 | 0 | -0.0007 |
| R007 | 0.12 | 0 | 23.2 | 0 | 0.0027 |
| R007 | 0.16 | 0 | 23 | 0 | 0.0024 |
| R007 | 0.2 | 0 | 23.1 | 0 | -0.0051 |
| R007 | 0.24 | 0 | 23.2 | 0 | 0.002 |
| R007 | 0.28 | 0 | 23 | 0 | -0.0036 |
| R007 | 0.32 | 0 | 23.1 | 0 | -0.0137 |
| R007 | 0.36 | 0 | 22.9 | 0 | -0.0016 |
| R007 | 0.4 | 0 | 22.9 | 0 | 0.0121 |
| R007 | 0.44 | 0 | 23.1 | 0 | 0.0074 |
| R007 | 0.48 | 0 | 22.9 | 0 | -0.0013 |
| R007 | 0.52 | 0 | 23.2 | 0 | 0.0134 |
| R007 | 0.56 | 0 | 23 | 0 | 0.0149 |
| R007 | 0.6 | 0 | 23 | 0 | -0.0076 |
| R007 | 0.64 | 0 | 23.3 | 0 | 0.003 |
| R007 | 0.68 | 0 | 22.9 | 0 | -0.007 |
| R007 | 0.72 | 0 | 23.1 | 0 | -0.0102 |
| R007 | 0.76 | 0 | 23.1 | 0 | 0.0034 |
| R007 | 0.8 | 0 | 23 | 0 | -0.0022 |
| R007 | 0.84 | 0 | 23.1 | 0 | -0.0064 |
| R007 | 0.88 | 0 | 23.1 | 0 | -0.0056 |
| R007 | 0.92 | 0 | 23 | 0 | -0.0031 |
| R007 | 0.96 | 0 | 23 | 0 | 0.0084 |
| R007 | 1 | 0 | 23 | 0 | -0.0012 |
| R007 | 1.04 | 0 | 23 | 0 | 0.0063 |
| R007 | 1.08 | 0 | 23 | 0 | -0.0089 |
| R007 | 1.12 | 0 | 23 | 0 | 0.0169 |
| R007 | 1.16 | 0 | 22.8 | 0 | -0.0013 |
| R007 | 1.2 | 0 | 22.9 | 0 | -0.0019 |
| R007 | 1.24 | 0 | 23.2 | 0 | -0.0061 |
| R007 | 1.28 | 0 | 22.9 | 0 | -0.0015 |
| R007 | 1.32 | 0 | 23.1 | 0 | 0.0042 |
| R007 | 1.36 | 0 | 22.9 | 0 | 0.0089 |
| R007 | 1.4 | 0 | 22.9 | 0 | -0.002 |
| R007 | 1.44 | 0 | 22.9 | 0 | 0.0005 |
| R007 | 1.48 | 0 | 23 | 0 | -0.0072 |
| R007 | 1.52 | 0 | 23.1 | 0 | -0.0031 |
| R007 | 1.56 | 0 | 23.1 | 0 | 0.0036 |
| R007 | 1.6 | 0 | 23 | 0 | 0 |
| R007 | 1.64 | 0 | 22.9 | 0 | 0.0166 |
| R007 | 1.68 | 0 | 22.9 | 0 | 0.0119 |
| R007 | 1.72 | 0 | 23.1 | 0 | -0.001 |
| R007 | 1.76 | 0 | 23.2 | 0 | 0.0021 |
| R007 | 1.8 | 0 | 23.1 | 0 | -0.0083 |
| R007 | 1.84 | 0 | 22.9 | 0 | 0.0145 |
| R007 | 1.88 | 0 | 23.1 | 0 | 0 |
| R007 | 1.92 | 0 | 23 | 0 | -0.0026 |
| R007 | 1.96 | 0 | 22.8 | 0 | 0.0109 |
| R007 | 2 | 0 | 22.8 | 0 | -0.014 |
| R007 | 2.04 | 0 | 23.2 | 0 | -0.0083 |
| R007 | 2.08 | 0 | 23 | 0 | 0.0031 |
| R007 | 2.12 | 0 | 23.2 | 0 | -0.0042 |
| R007 | 2.16 | 0 | 23 | 0 | -0.0021 |
| R007 | 2.2 | 0 | 22.9 | 0 | -0.0036 |
| R007 | 2.24 | 0 | 23.2 | 0 | -0.0093 |
| R007 | 2.28 | 0 | 23 | 0 | -0.0042 |

… (1,443 more rows in the original file)

… (2 more sheets in the original file: October, Notes)
