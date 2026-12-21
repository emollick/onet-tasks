# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_LT-04\_TM-0412\_RevD\_Review\_Board.docx

[Open the file](output/Memo_LT-04_TM-0412_RevD_Review_Board.docx) · Word document, 42 KB

**Memo: why LT-04 missed the leaks, and what we change**

**To:** Lori Wong, Validation Manager; Nancy Ferguson, Quality **From:** Validation (name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_)

**Date:** 21 January 2026 **Ticket:** VAL-2291 **For:** review board, Thursday 22 January 2026

LT-04 measured pressure correctly. The method could not have worked with these platens and one limit for every size. Rev D changes the platen facing, the bag handling, the targets and the limits. LT-04 can then test five of the six part numbers. FB-050-TR has to go to helium. The new limits are calculated, not yet proven: LT-04 must not release product until the runs in section 5 pass.

**The board is asked to:** (1) approve the new target defects, 30 µm stored and 20 µm shipped; (2) sign Rev D for qualification runs only; (3) list TM-0450 as the release test for FB-050-TR; (4) have **Nancy decide what happens to bags already released from LT-03, and to LT-03 release from today** (section 4).

#### 1 Why the runs came out as they did

60 bags had a 50 µm hole. The first test caught 14.

• **The platens covered the holes: 25 bags, 0 caught.** Every hole in a front or back panel read like a tight bag. Smooth silicone sealed it. Rosa found the holes open because the bags hung free on the bench.

• **Cold bags hid leaks: 10 bags, 0 caught.** These had weld or port holes but came from the warehouse at about 11 °C. Warming air raised the pressure. The reverse failed 7 good bags still at 30 to 32 °C from the sealer. Each °C moves the reading by about 0.13 mbar.

• **One limit for all sizes: 25 bags, 14 caught.** For the holes that could leak, the expected drop is 6.7, 1.8, 1.0, 0.6 and 0.3 mbar from 1 L to 50 L. The limit is 1.00. January matched: 7 of 7, 5 of 5, 2 of 4, 0 of 4, 0 of 5. The limit was set in 2021 for free-standing 1 L and 5 L bags and carried over twice.

• **Retests let leaks through.** Two leaking 10 L bags failed at 1.04 and 1.02, then passed at 0.97 and 0.99.

The target was also wrong. 50 µm is the smallest hole seen by eye in dye. In MIC-25-084, 50 µm holes let organisms into 7 of 30 stored bags and 19 of 30 shipped bags. The largest sizes with no growth were 30 µm and 20 µm.

#### 2 What changes

| **Part number** | **Target** | **Pressure**    | **Settle / test** | **Fail above** | **Margin**\*    | **Station** |
|-----------------|------------|-----------------|-------------------|----------------|-----------------|-------------|
| FB-001-ST       | 30 µm      | 50 mbar         | 30 / 30 s         | 1.07 mbar      | 40 SD           | LT-04       |
| FB-005-ST       | 30 µm      | 75 mbar         | 30 / 30 s         | 0.44 mbar      | 17 SD           | LT-04       |
| FB-010-ST       | 30 µm      | 75 mbar         | 30 / 60 s         | 0.54 mbar      | 12 SD           | LT-04       |
| FB-020-TR       | 20 µm      | 75 mbar         | 180 / 300 s       | 0.72 mbar      | 4.5 SD          | LT-04       |
| FB-050-ST       | 30 µm      | 50 mbar         | 120 / 480 s       | 1.00 mbar      | 4.3 SD          | LT-04       |
| FB-050-TR       | 20 µm      | Helium, TM-0450 |                   |                | Proven at 10 µm | HL-1        |

\*Distance from the limit to both the average good bag and the average bag with the target hole. QP-118 needs at least 3.3. The two thin ones are the main risk.

Also: vented mesh facing; 16-hour hold in the bag room and a 0.5 °C check; a FAIL is final; a start-pressure limit for large leaks; a check every shift with a panel-hole bag. This uses **62.5 of the 66 hours** a week.

#### 3 The suggestions

| **Suggestion**                      | **Answer**                                                                                                                                                                                                                                    |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Rosa: 0.40 mbar for every size      | **No.** It catches 23 of 60, not 14, but still none of the 25 covered holes, and the 7 warm good bags still fail. Limits cannot be changed once the key is open (QP-118 section 5.2). She is right that the limit was too loose for big bags. |
| Jerry: run everything at 75         | **Yes for 5, 10 and 20 L.** Not for 50 L: 3.5 kN on latches rated 2.8 kN. The Christmas trial was on LT-01. The 1 L does not need it.                                                                                                         |
| Abigail: 100 µm for 50 L            | **No.** 75 µm let organisms into 24 of 30 stored bags. No complaints does not mean no leaks. Wording is in section 6.                                                                                                                         |
| Luis: longer tests, bags rearranged | **Yes, both.** Longer tests fit. The 16-hour hold needs about one of his two days of rack space.                                                                                                                                              |
| Lars: new platen faces; helium      | **Yes, both.** The facing is the key fix. HL-1 can do 35 bags a week: enough for FB-050-TR (28), not for FB-050-ST (36) as well.                                                                                                              |

#### 4 The January runs, and product already released

**January runs:** keep all 193 on file as a failed qualification. Do not re-score or count them. They explain the faults well, and the bags are reused in steps 2 and 3 below. They cannot qualify Rev D: the holes are 50 µm, the facing is changing, and warm and cold bags were not run in random order.

**Released product, for Nancy:** LT-03 has the same platens, facing and method, and has released product on Rev C since March 2024. It has the same blind spots, so the certificate line "no defect of 50 µm or larger" is not supported. I recommend opening a deviation now; holding FB-020-TR and FB-050-TR stock until she decides; stopping that certificate line; and, by a Quality-approved instruction, starting the 16-hour hold and no-retest rule on LT-03 this week. Those two steps help but do not uncover panel holes.

#### 5 Before we run again

| **Step**                                                                                                                                                                                       | **Who**                    | **By**         |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|----------------|
| 1 Fit and measure the vented facing. Confirm recipe logic and HL-1 rate for small bags.                                                                                                        | Lars                       | 30 Jan         |
| 2 Check the facing with the 25 January panel-hole bags, each side in turn.                                                                                                                     | Rosa, Validation           | 3 Feb          |
| 3 Repeat the tight-bag and injection runs on the new facing to confirm the limits (steps 2 and 3: about 22 station hours). **If a limit does not hold, reissue and approve it before step 5.** | Rosa, Validation           | 6 Feb          |
| Before step 5: approve the run plan. List TM-0450 for FB-050-TR, after checking VR-25-117 (I have not seen it).                                                                                | Nancy, Lori                | 6 Feb          |
| 4 Order 124 drilled bags by 23 Jan (30 and 20 µm; lead time not known). Helium-check 130 tight bags.                                                                                           | Validation; Lars           | 11 Feb; 13 Feb |
| 5 Challenge: 240 bags, random order, blind, two or more operators (about 28 hours).                                                                                                            | Luis (people), Rosa        | 20 Feb         |
| 6 Report, then release Rev D and PRS-021 Rev 6 together.                                                                                                                                       | Validation, Nancy, Abigail | 27 Feb         |

**There is no slack before 2 March.** Two things can break the date: the drilled-bag lead time, and HL-1, which needs a second shift in February to do 130 checks on top of 28 FB-050-TR a week. LT-03 is not a safe fallback. Please agree by 13 February what happens if LT-04 is late.

#### 6 Wording for PRS-021 Rev 6 (Abigail)

**4.3** The leak test rejects bags with a defect of the size below or larger. Stored, not moved when full (FB-001-ST, FB-005-ST, FB-010-ST, FB-050-ST): 30 µm. Transported when full (FB-020-TR, FB-050-TR): 20 µm. Sizes are effective diameters, the diameter of a sharp-edged orifice with the same air flow. Basis: largest size with no microbial ingress, MIC-25-084, October 2025. The test method for each part number meets QP-118 section 4.2.

**4.4** The certificate of conformance states the test method and the defect size it rejects. **4.5** A bag leak tested as an -ST part number is not relabelled as -TR.

#### 7 What I have assumed

• **The limits come from December bags on the smooth facing.** Step 3 tests them on the new one. If FB-020-TR needs more room, 180 / 360 s still fits (64.9 hours). FB-050-ST has no clearly better setting; its only other route is helium, which lacks the hours.

• **Nobody has measured the temperature effect in the long recipes.** With thin margins, FB-020-TR and FB-050-ST depend on the 16-hour hold being kept. Step 3 measures it.

• **The December bags were tight.** The file does not say how that was shown, and QP-118 needs a more sensitive method. Rosa to confirm.

• **The 14 hours a week for breaks and start-up checks cover the new station checks** (about 2 hours). If not, spare time falls from 3.5 to 1.4 hours. Luis to confirm.

The full list, the run plan and the workings for every number are in the workbook.

## TM-0412\_RevD\_Pressure\_Decay\_Leak\_Test.docx

[Open the file](output/TM-0412_RevD_Pressure_Decay_Leak_Test.docx) · Word document, 45 KB

**Pressure Decay Leak Test of 2D Bags**

[TABLE]

| **Approval** | **Name**    | **Signature** | **Date** |
|--------------|-------------|---------------|----------|
| Validation   | L. Wong     |               |          |
| Quality      | N. Ferguson |               |          |
| Production   | L. Oliver   |               |          |

#### 1 Purpose

This method finds leaks in finished 2D bags before they are folded, packed and irradiated. Every bag is tested. The method is relied on to reject a bag with a defect of the target size in section 2, or larger. It is set so that, with 95% confidence, at least 99% of good bags are accepted and at least 99% of bags with the target defect are rejected (QP-118 section 4.2).

The certificate for a bag that passes says: "Leak tested by TM-0412 Rev D, qualified to reject defects of 30 µm effective diameter and larger." For FB-020-TR the size is 20 µm.

#### 2 Scope

All part numbers in PRS-021. Five are tested by this method. **FB-050-TR is not tested by this method; it is tested with helium by TM-0450.**

| **Part number** | **Size and use**             | **Target defect** | **Test by**          | **Station** |
|-----------------|------------------------------|-------------------|----------------------|-------------|
| FB-001-ST       | 1 L, stored                  | 30 µm             | TM-0412              | LT-04       |
| FB-005-ST       | 5 L, stored                  | 30 µm             | TM-0412              | LT-04       |
| FB-010-ST       | 10 L, stored                 | 30 µm             | TM-0412              | LT-04       |
| FB-020-TR       | 20 L, stored or shipped full | 20 µm             | TM-0412              | LT-04       |
| FB-050-ST       | 50 L, stored                 | 30 µm             | TM-0412              | LT-04       |
| **FB-050-TR**   | 50 L, stored or shipped full | 20 µm             | **TM-0450 (helium)** | HL-1        |

2.1 Sizes are effective diameters: the diameter of a sharp-edged orifice with the same air flow. The targets are the largest sizes that let no microorganisms in, stored and shipped (MIC-25-084).

2.2 A 20 µm hole in a 50 L bag cannot be told from normal drift on LT-04 within the pressure and time limits for the bag. FB-050-TR bags wait until TM-0450 is listed by DCN as the release test for FB-050-TR. Do not test them on LT-04 instead.

2.3 FB-050-ST and FB-050-TR are the same bag. A bag tested here as FB-050-ST must not be relabelled FB-050-TR.

2.4 This method does not cover 3D bags, tubing sets or filter assemblies.

#### 3 Principle

The bag is held between two flat platens and filled with clean dry air. The fill valve closes. After a settling period the station records the gauge pressure, waits for the test time, and records it again. The fall in pressure is the drop. A large drop means air has left the bag.

Three things can spoil the reading, and the method controls each one:

a\) **A platen that covers the hole.** A smooth facing seals a hole in the front or back of the bag. The facing is therefore an open mesh that lets air out to the room.

b\) **A bag warmer or colder than the platen.** A warm bag loses pressure as it cools and looks like a leak. A cold bag gains pressure and hides one. Bags are held in the station room first.

c\) **Size.** The same hole lowers the pressure about 28 times more slowly in a 50 L bag than in a 1 L bag. New film also stretches a little under pressure. Each size has its own times and limit.

#### 4 Equipment

| **Item**                 | **Requirement**                                                                                                                                                                                                                                                                                   |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Leak test station**    | LT-04, within calibration date                                                                                                                                                                                                                                                                    |
| **Vented platen facing** | On both platens: 2 mm silicone sheet, 40 Shore A, with about 1 mm of woven polyester monofilament mesh on top. Mesh opening about 1 mm, open area at least 40%, open to the room on all four sides. Gap between facings 25.0 ± 0.2 mm. Accepted after the facing check in the qualification plan. |
| **Air supply**           | Oil free, 0.2 µm filtered, dew point below −20 °C                                                                                                                                                                                                                                                 |
| **Fill connector**       | FC-12 with silicone O-ring, changed monthly                                                                                                                                                                                                                                                       |
| **Hand thermometer**     | IR-09, ±0.5 °C, for bag temperature                                                                                                                                                                                                                                                               |
| **Calibrated leak CL-A** | Serial PLM-7719, 1.00 sccm at 50 mbar, within calibration date. Fits at valve V3.                                                                                                                                                                                                                 |
| **Check bag K-01**       | FB-001 bag, shown tight by helium                                                                                                                                                                                                                                                                 |
| **Check bag K-02**       | FB-001 bag with one certified 30 µm hole in the middle of a panel                                                                                                                                                                                                                                 |
| **Check bag K-03**       | FB-020 bag with one certified 20 µm hole in the middle of a panel                                                                                                                                                                                                                                 |
| **Racks**                | In Bag Room 2, away from roll-up door RD-2                                                                                                                                                                                                                                                        |
| **Barcode scanner**      | Linked to the batch record                                                                                                                                                                                                                                                                        |

Replace K-01 every month. Measure the flow of K-02 and K-03 on FM-03 every month with the bag hanging free, and replace a bag whose flow has changed by more than 10%.

#### 5 Sample handling

5.1 Handle bags by the edges with clean gloves. Keep them flat.

5.2 **Hold every bag in Bag Room 2 for at least 16 hours before the test.** This applies to bags from the sealers and bags from the warehouse. Open the cartons. Stack no more than 10 bags high. Write the time in on the rack card.

5.3 Keep roll-up door RD-2 shut while a test is running.

5.4 Do not test a bag that has visible creases across a weld, a bent port or loose film tails.

5.5 A bag may be under air pressure for no more than **15 minutes in total before sale**, all tests added together (PRS-021 section 3). Sections 7.10 and 7.11 keep within this.

#### 6 Station settings

The barcode calls up the recipe. Check that the screen shows these values. "Drop" is start pressure minus end pressure; a minus sign means the pressure rose.

| **Part number** | **Test pressure (mbar)**                  | **Fill time limit (s)** | **Settle (s)** | **Test (s)** | **FAIL if drop is above (mbar)** | **INVALID if drop is below (mbar)** | **FAIL if start pressure is below (mbar)** |
|-----------------|-------------------------------------------|-------------------------|----------------|--------------|----------------------------------|-------------------------------------|--------------------------------------------|
| **FB-001-ST**   | 50                                        | 20                      | 30             | 30           | **1.07**                         | −0.15                               | 45                                         |
| **FB-005-ST**   | 75                                        | 30                      | 30             | 30           | **0.44**                         | −0.10                               | 67                                         |
| **FB-010-ST**   | 75                                        | 45                      | 30             | 60           | **0.54**                         | −0.10                               | 67                                         |
| **FB-020-TR**   | 75                                        | 65                      | 180            | 300          | **0.72**                         | −0.30                               | 67                                         |
| **FB-050-ST**   | 50                                        | 90                      | 120            | 480          | **1.00**                         | −0.20                               | 45                                         |
| **FB-050-TR**   | Not tested on LT-04. Use TM-0450 on HL-1. |                         |                |              |                                  |                                     |                                            |

6.1 "Start pressure" is the pressure at the end of settling, when the test time begins. A large hole can empty the bag during settling and then show almost no drop. The start pressure catches it.

6.2 **Never run a 50 L bag above 50 mbar.** At 75 mbar it would push on the latches with 3.5 kN. They are rated at 2.8 kN.

6.3 Only Validation may change a recipe, under QP-118 section 7. The workings for every limit are in TM-0412 Rev D Settings and Limits (.xlsx), kept with this method.

#### 7 Procedure

7.1 At the start of the shift, wipe both facings with 70% IPA. Wait at least 10 minutes, until the mesh is fully dry. Look for film, dirt or flattened mesh. Then do the station check in section 8.

7.2 Read the rack card. If the bag has been in the room less than 16 hours, put it back.

7.3 Measure the bag with IR-09 at its center, on the rack. Do this while the bag before it is on test. Compare with the platen temperature on the screen. **If they differ by more than 0.5 °C, put the bag back for at least 1 hour and measure again.** Record both temperatures.

7.4 Scan the batch and the bag serial number. Check the part number and settings on screen against section 6.

7.5 Lay the bag on the lower platen, centered, with the ports in the cut-out.

7.6 Connect the fill line to the longest port tube. Clamp all other tubes within 50 mm of the port.

7.7 Close the upper platen and latch both sides.

7.8 Press START. The station fills, settles and tests without further action. Do not touch the frame, the bag or the fill line until the result shows.

7.9 Read the result **and the start pressure**. Use the table in section 9.

7.10 **A FAIL is final. Do not retest.** If you think the connector was the cause, write "connector?" on the reject tag and tell Validation. The bag stays rejected.

7.11 **An INVALID may be repeated once.** Find and correct the cause first. If the cause was temperature, put the bag back on the rack for at least 1 hour. Then repeat from 7.3, only if this table allows it. A second INVALID is a reject.

| **Part number**                     | **Repeat after INVALID**                                                                            |
|-------------------------------------|-----------------------------------------------------------------------------------------------------|
| **FB-001-ST, FB-005-ST, FB-010-ST** | One repeat                                                                                          |
| **FB-020-TR**                       | One repeat, only if the first try was stopped and vented within 5 minutes of START. If not, reject. |
| **FB-050-ST**                       | One repeat, only if the first try was stopped and vented within 3 minutes of START. If not, reject. |

7.12 If the bag does not reach test pressure within the fill time limit, or you can hear air at the connector, stop the test and vent. Treat it as INVALID: re-seat the connector and check the clamps. If it does not fill on the repeat, it is a FAIL.

7.13 Accepted bags go in the green tote. Rejected bags go in the red tote with a reject tag.

#### 8 Station check

Do this at the start of every shift, and again after any repair, facing change or O-ring change. K-01, K-02 and K-03 are kept in the station room. Record the values in logbook LB-31.

| **Check**             | **How**                                                                                         | **Must show**                       |
|-----------------------|-------------------------------------------------------------------------------------------------|-------------------------------------|
| **1 Tight bag**       | K-01, recipe CHECK (50 mbar, settle 60 s, test 60 s), valve V3 shut                             | Drop between −0.10 and 0.15 mbar    |
| **2 Known leak**      | K-01, recipe CHECK, CL-A fitted, valve V3 open from the start                                   | Drop between 1.25 and 1.65 mbar     |
| **3 Facing, upper**   | K-02, recipe FB-001-ST, hole facing up                                                          | FAIL                                |
| **4 Facing, lower**   | K-02, recipe FB-001-ST, hole facing down                                                        | FAIL                                |
| **5 Smallest target** | First shift of the week only: K-03, recipe FB-020-TR, hole facing up one week and down the next | FAIL                                |
| **6 Thermometer**     | IR-09 on K-01 before check 1                                                                    | Within 0.5 °C of the platen reading |

8.1 Checks 1 and 2 show that the station measures pressure correctly. Checks 3 to 5 show that the facing is not covering holes, which a leak in the fill line cannot show. For checks 1 and 2, read the drop and ignore PASS or FAIL on the screen.

8.2 If a check is out, repeat it once. If it is out again, stop. Do not test product. Set aside all bags tested since the last good check and tell Validation and Quality.

#### 9 Acceptance

A bag is accepted only when the station shows PASS **and** the start pressure is at or above the value in section 6.

| **What you see**                                             | **Result**                            | **What to do**       |
|--------------------------------------------------------------|---------------------------------------|----------------------|
| PASS, start pressure at or above the value in section 6      | Accepted                              | Green tote           |
| PASS or INVALID, start pressure below the value in section 6 | FAIL: large leak                      | Red tote             |
| FAIL (drop above the limit)                                  | FAIL                                  | Red tote. No retest. |
| INVALID (drop below the low limit: pressure rose)            | No result. The bag was probably cold. | 7.11                 |
| Test stopped, or test pressure not reached                   | No result                             | 7.12                 |

#### 10 Records

The station writes serial number, part number, start pressure, end pressure, drop, result and operator to the batch record. The operator adds the time into the room, the bag and platen temperatures, and the cause of any INVALID. All runs on a bag are recorded, including stopped runs. Before release, the batch record is checked for any bag with a start pressure below the value in section 6. Keep records for 7 years.

#### 11 Reference documents

| **Number**                      | **Title**                                                               |
|---------------------------------|-------------------------------------------------------------------------|
| **PRS-021**                     | 2D Bag Product Requirements (section 4, revision to follow this method) |
| **QP-118**                      | Qualification of Test Methods                                           |
| **TM-0450**                     | Helium leak test on HL-1 (FB-050-TR)                                    |
| **WI-233**                      | Cleaning and Handling in the Bag Room                                   |
| **LT04-DS**                     | LT-04 Station Data Sheet                                                |
| **MIC-25-084**                  | Microbial Ingress Study, EV-9 2D Bags                                   |
| **PLM-25-3360**                 | Certificate of Air Flow                                                 |
| **VR-25-117**                   | Qualification report for TM-0450                                        |
| **Settings and Limits (.xlsx)** | Workings for the limits in section 6                                    |

#### 12 Revision history

| **Rev** | **Date**      | **Change**                                                                                                                           |
|---------|---------------|--------------------------------------------------------------------------------------------------------------------------------------|
| A       | 9 June 2021   | First issue. Free-standing 1 L and 5 L bags, 30 mbar, settle 30 s, test 30 s, limit 1.0 mbar.                                        |
| B       | 14 Nov 2022   | Pressure raised to 50 mbar. 10 L added. Limit carried over.                                                                          |
| C       | 18 Mar 2024   | Platen frame LT-03 introduced. 20 L and 50 L added. Limit carried over. LT-04 listed by DCN-1187, October 2025, no change to method. |
| D       | To be entered | Reworked after the January 2026 challenge runs on LT-04. Each change and its reason is listed below.                                 |

| **Section** | **Change in Rev D**                                                                                                                                   | **Reason**                                                                                                                                                                                 |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1, 2        | Target defect 50 µm in every size becomes 30 µm (stored) and 20 µm (shipped full). Certificate wording follows.                                       | 50 µm was the smallest hole seen by eye in dye. MIC-25-084 found growth in 7 of 30 stored bags and 19 of 30 shipped bags at 50 µm, and none at 30 µm and 20 µm. QP-118 sections 2 and 4.1. |
| 2           | FB-050-TR moved to TM-0450, helium.                                                                                                                   | LT-04 cannot find 20 µm in a 50 L bag within the latch rating and 15 minutes.                                                                                                              |
| 2           | LT-03 removed.                                                                                                                                        | Limits must come from the station used for release (QP-118 section 4.3). LT-03 retires on 27 February 2026.                                                                                |
| 4           | Smooth silicone facing replaced by a vented mesh facing.                                                                                              | None of 25 bags with a panel hole was caught. The smooth facing sealed the hole.                                                                                                           |
| 5, 7        | 16-hour hold in the room, temperature check before test. Rev C let bags be tested straight from the sealer or stock.                                  | All 10 cold bags with a weld or port hole passed. All 7 warm good bags failed on first test.                                                                                               |
| 6           | One recipe and limit for each part number, worked out from tight-bag and leak data. (1.00 mbar for FB-050-ST is over 480 s; it is not the old limit.) | One limit, set in 2021 for small bags, could not work for all sizes. QP-118 sections 4.2 to 4.4.                                                                                           |
| 6, 9        | Start pressure limit and INVALID limit added.                                                                                                         | A large leak could empty a small bag in the settle time and pass. A rise in pressure is not a pass.                                                                                        |
| 7           | No retest on FAIL. One repeat on INVALID, within the 15-minute limit.                                                                                 | "Accept if any run passes" let through two of the 14 leaking bags that had been caught.                                                                                                    |
| 8           | Check every shift, with numerical limits and panel-hole bags. It was weekly, and any drop was accepted.                                               | The old check could not show that leaks were being missed.                                                                                                                                 |
| 10          | Temperatures, hold time, causes of INVALID and start pressure check added.                                                                            | To show that the new controls were followed.                                                                                                                                               |

## TM-0412\_RevD\_Settings\_and\_Limits.xlsx

[Open the file](output/TM-0412_RevD_Settings_and_Limits.xlsx) · Excel workbook, 156 KB

**Sheet: Settings and limits**

| TM-0412 Rev D: settings and limits for each part number |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number on this page is linked to the workings on the sheets that follow. Blue = typed input with its source. Black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part number | Use | Target defect (µm) | Test | Pressure (mbar) | Fill limit (s) | Settle (s) | Test (s) | REJECT if drop above (mbar) | INVALID if drop below (mbar) | FAIL if start pressure below (mbar) | Bag within of platen (°C) | Margin to limit, tight bag (SD) | Margin to limit, leaking bag (SD) |
| FB-001-ST | Stored | 30 | TM-0412, LT-04 | 50 | 20 | 30 | 30 | 1.07 | -0.15 | 45 | 0.5 | 40.2828 | 40.0224 |
| FB-005-ST | Stored | 30 | TM-0412, LT-04 | 75 | 30 | 30 | 30 | 0.44 | -0.1 | 67 | 0.5 | 17.0158 | 16.8596 |
| FB-010-ST | Stored | 30 | TM-0412, LT-04 | 75 | 45 | 30 | 60 | 0.54 | -0.1 | 67 | 0.5 | 11.5646 | 11.5694 |
| FB-020-TR | Shipped full | 20 | TM-0412, LT-04 | 75 | 65 | 180 | 300 | 0.72 | -0.3 | 67 | 0.5 | 4.5389 | 4.5656 |
| FB-050-ST | Stored | 30 | TM-0412, LT-04 | 50 | 90 | 120 | 480 | 1 | -0.2 | 45 | 0.5 | 4.3412 | 4.3381 |
| FB-050-TR | Shipped full | 20 | TM-0450, HL-1 | Helium. No LT-04 recipe. Report VR-25-117 met QP-118 section 4 for 10 µm in this bag. |   |   |   |   |   |   |   |   |   |
| Status of these numbers |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calculated from December 2025 bags on the smooth facing. To be confirmed on the new facing (Run plan, step 3) before the challenge runs. FB-001, FB-005 and FB-010 have wide margins. FB-020-TR and FB-050-ST are thin: about 4.5 and 4.3 SDs, where 3.3 is the least allowed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where to find the workings |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limits |   |   | Every step from traces and flow certificate to limit. Start here. |   |   |   |   |   |   |   |   |   |   |
| Tight drops |   |   | The 20 bags behind each limit |   |   |   |   |   |   |   |   |   |   |
| Leak response |   |   | The 90 injection runs: mbar lost for each sccm |   |   |   |   |   |   |   |   |   |   |
| Time choice |   |   | Other settle and test times, and why they were not chosen |   |   |   |   |   |   |   |   |   |   |
| Station constraints |   |   | Latch force, 15-minute air time, why FB-050-TR cannot be tested here |   |   |   |   |   |   |   |   |   |   |
| Weekly hours |   |   | 62.5 h of the 66 h, and what-ifs |   |   |   |   |   |   |   |   |   |   |
| Temperature |   |   | Sensitivity, hold time |   |   |   |   |   |   |   |   |   |   |
| Station check |   |   | Limits for K-01, K-02, K-03 |   |   |   |   |   |   |   |   |   |   |
| January review |   |   | What was caught, what was missed, and why; re-score at 0.40 mbar |   |   |   |   |   |   |   |   |   |   |
| Run plan |   |   | Runs, sample numbers and pass rules before release use |   |   |   |   |   |   |   |   |   |   |
| Assumptions |   |   | What was assumed, what follows if wrong, who confirms |   |   |   |   |   |   |   |   |   |   |
| Source values, Jan runs, Traces |   |   | Source data |   |   |   |   |   |   |   |   |   |   |

**Sheet: Limits**

| How each limit is worked out |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One column for each LT-04 recipe. Change a blue setting here and the bag-by-bag drops, limit, air time and weekly hours all follow. |   |   |   |   |   |   |
| Step | FB-001-ST | FB-005-ST | FB-010-ST | FB-020-TR | FB-050-ST | Where it comes from |
| Settings |   |   |   |   |   |   |
| Bag family | FB-001 | FB-005 | FB-010 | FB-020 | FB-050 | PRS-021 section 1 |
| Target defect (µm effective diameter) | 30 | 30 | 30 | 20 | 30 | MIC-25-084: largest size with no growth. 30 µm stored, 20 µm shipped full. QP-118 sections 2 and 4.1. |
| Test pressure (mbar) | 50 | 75 | 75 | 75 | 50 | 75 mbar raises the signal by about 30% where hours or separation are tight. 50 mbar is enough for the 1 L and is the most the latches allow for the 50 L (sheet Station constraints). |
| Settle time (s) | 30 | 30 | 30 | 180 | 120 | Sheet Time choice |
| Test time (s) | 30 | 30 | 60 | 300 | 480 | Sheet Time choice |
| Tight bags |   |   |   |   |   |   |
| Tight bags, n | 20 | 20 | 20 | 20 | 20 | Sheet Tight drops. QP-118 section 4.3 asks for at least 15. |
| Mean drop, tight bags (mbar) | 0.0381 | 0.0637 | 0.1323 | 0.219 | 0.4092 | Sheet Tight drops |
| SD of drop, tight bags (mbar) | 0.0256 | 0.0221 | 0.0353 | 0.1104 | 0.1361 | Sheet Tight drops |
| Largest drop seen (mbar) | 0.087 | 0.114 | 0.186 | 0.38 | 0.617 | Sheet Tight drops |
| Highest tight bag: mean + 3.295 SD | 0.1225 | 0.1366 | 0.2485 | 0.5827 | 0.8576 | 99% of tight bags are below this, with 95% confidence (QP-118 section 4.2) |
| Bag with one hole at the target size |   |   |   |   |   |   |
| Certified flow at target size (sccm) | 3.16 | 3.92 | 3.92 | 1.74 | 3.16 | PLM-25-3360 at the test pressure |
| Response, lower 95% bound (mbar/min per sccm) | 1.473 | 0.416 | 0.2258 | 0.1263 | 0.0515 | Sheet Leak response |
| Allowance for pressure falling during the test | 0.9494 | 0.9868 | 0.9896 | 0.982 | 0.9739 | (Pressure at mid-test / set pressure)^0.75. The hole leaks less as the bag loses pressure. |
| Drop caused by the hole (mbar) | 2.0571 | 0.7491 | 0.8156 | 1.0048 | 1.1813 | Flow × 0.95 (smallest hole supplied) × 0.98 (certificate) × response × test time × pressure allowance |
| Lowest leaking bag: mean + hole - 3.295 SD | 2.0108 | 0.74 | 0.8317 | 0.8602 | 1.1419 | 99% of bags with the target hole are above this, with 95% confidence. Assumes the same bag-to-bag spread as tight bags. |
| Limit |   |   |   |   |   |   |
| Separation (mbar) | 1.8883 | 0.6034 | 0.5832 | 0.2775 | 0.2843 | Must be above zero for QP-118 section 4.2 to be met |
| REJECT LIMIT: drop greater than (mbar) | 1.07 | 0.44 | 0.54 | 0.72 | 1 | Half way between the two lines above, so the margin is the same for wrongly failing a good bag and wrongly passing a leaking one |
| Margin, tight bags to limit (SDs) | 40.2828 | 17.0158 | 11.5646 | 4.5389 | 4.3412 | 3.295 is the least allowed at n = 20 |
| Margin, leaking bags to limit (SDs) | 40.0224 | 16.8596 | 11.5694 | 4.5656 | 4.3381 | 3.295 is the least allowed at n = 20. FB-020-TR and FB-050-ST are the thin ones. |
| INVALID LIMIT: drop less than (mbar) | -0.15 | -0.1 | -0.1 | -0.3 | -0.2 | Mean - 3.617 SD - 0.07 mbar (0.5 °C at the January sensitivity, sheet Temperature), rounded down to 0.05 |
| LOWEST START PRESSURE (mbar) | 45 | 67 | 67 | 67 | 45 | 90% of set, rounded down. A large hole can empty a bag during settling and then show almost no drop. Any hole that takes 10% in the settle time would take far more than the limit in the test time; a bag at target size stays above this. |
| Checks |   |   |   |   |   |   |
| Shapiro-Wilk p for normality | 0.568 | 0.847 | 0.244 | 0.326 | 0.035 | Calculated outside this workbook. FB-050-ST is below 0.05, with the long tail on the low side; all 20 bags are far below the limit. To be looked at again with 30 bags. |
| QP-118 4.2 met on December data? | Yes | Yes | Yes | Yes | Yes | Separation above zero and both margins at least 3.295. December bags were run on the smooth facing, so this must be repeated on the new facing. |
| FB-050-TR has no column because no recipe on LT-04 can find a 20 µm hole in a 50 L bag (sheet Station constraints). It goes to helium, TM-0450 on HL-1. |   |   |   |   |   |   |
| These limits are calculated from bags tested on the smooth silicone facing, which is being replaced. The sheet Run plan, step 3, repeats the tight-bag and injection runs on the new facing before the challenge runs. The limits stand if each limit still lies between the two bold lines; if not, they … |   |   |   |   |   |   |

**Sheet: Tight drops**

| Tight bags: drop inside the test window, bag by bag |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pressures are looked up from the sheet Traces at the settle and test times set on the sheet Limits. Drop = P at end of settle minus P at end of test (mbar). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | FB-001-ST, 50 mbar, settle 30 s, test 30 s |   |   |   |   | FB-005-ST, 75 mbar, settle 30 s, test 30 s |   |   |   |   | FB-010-ST, 75 mbar, settle 30 s, test 60 s |   |   |   |   |
|   | First row in Traces |   |   |   | 21 | First row in Traces |   |   |   | 101 | First row in Traces |   |   |   | 161 |
| Bag | Run | Serial | P at end of settle | P at end of test | Drop | Run | Serial | P at end of settle | P at end of test | Drop | Run | Serial | P at end of settle | P at end of test | Drop |
| 1 | CH-102 | 25L4147 | 49.905 | 49.899 | 0.006 | CH-223 | 25L5275 | 74.948 | 74.926 | 0.022 | CH-244 | 25L6381 | 74.835 | 74.668 | 0.167 |
| 2 | CH-103 | 25L4150 | 49.788 | 49.746 | 0.042 | CH-224 | 25L5277 | 74.898 | 74.831 | 0.067 | CH-245 | 25L6383 | 74.883 | 74.804 | 0.079 |
| 3 | CH-104 | 25L4151 | 49.847 | 49.801 | 0.046 | CH-225 | 25L5278 | 74.865 | 74.79 | 0.075 | CH-246 | 25L6385 | 74.861 | 74.765 | 0.096 |
| 4 | CH-105 | 25L4152 | 49.935 | 49.891 | 0.044 | CH-226 | 25L5281 | 74.919 | 74.87 | 0.049 | CH-247 | 25L6388 | 74.913 | 74.813 | 0.1 |
| 5 | CH-106 | 25L4155 | 50.008 | 49.957 | 0.051 | CH-227 | 25L5284 | 74.715 | 74.652 | 0.063 | CH-248 | 25L6390 | 74.872 | 74.748 | 0.124 |
| 6 | CH-107 | 25L4156 | 49.958 | 49.908 | 0.05 | CH-228 | 25L5286 | 75.014 | 74.9 | 0.114 | CH-249 | 25L6391 | 74.793 | 74.633 | 0.16 |
| 7 | CH-108 | 25L4158 | 50.072 | 49.985 | 0.087 | CH-229 | 25L5287 | 74.953 | 74.914 | 0.039 | CH-250 | 25L6394 | 74.96 | 74.895 | 0.065 |
| 8 | CH-109 | 25L4161 | 50.031 | 49.993 | 0.038 | CH-231 | 25L5291 | 74.955 | 74.871 | 0.084 | CH-251 | 25L6397 | 74.739 | 74.563 | 0.176 |
| 9 | CH-110 | 25L4162 | 49.989 | 50.012 | -0.023 | CH-232 | 25L5293 | 74.817 | 74.749 | 0.068 | CH-252 | 25L6398 | 74.867 | 74.748 | 0.119 |
| 10 | CH-111 | 25L4165 | 49.954 | 49.902 | 0.052 | CH-233 | 25L5295 | 74.778 | 74.701 | 0.077 | CH-253 | 25L6400 | 74.932 | 74.769 | 0.163 |
| 11 | CH-112 | 25L4166 | 49.859 | 49.794 | 0.065 | CH-234 | 25L5296 | 74.95 | 74.876 | 0.074 | CH-254 | 25L6402 | 74.837 | 74.672 | 0.165 |
| 12 | CH-113 | 25L4168 | 49.858 | 49.809 | 0.049 | CH-235 | 25L5299 | 74.624 | 74.567 | 0.057 | CH-255 | 25L6403 | 74.833 | 74.678 | 0.155 |
| 13 | CH-114 | 25L4170 | 49.94 | 49.895 | 0.045 | CH-236 | 25L5302 | 74.959 | 74.882 | 0.077 | CH-256 | 25L6405 | 74.882 | 74.761 | 0.121 |
| 14 | CH-115 | 25L4172 | 49.995 | 49.977 | 0.018 | CH-237 | 25L5304 | 74.974 | 74.919 | 0.055 | CH-257 | 25L6408 | 74.886 | 74.735 | 0.151 |
| 15 | CH-116 | 25L4174 | 49.924 | 49.927 | -0.003 | CH-238 | 25L5306 | 74.872 | 74.81 | 0.062 | CH-258 | 25L6409 | 74.939 | 74.844 | 0.095 |
| 16 | CH-117 | 25L4177 | 49.868 | 49.828 | 0.04 | CH-239 | 25L5308 | 75.047 | 74.993 | 0.054 | CH-259 | 25L6410 | 74.849 | 74.663 | 0.186 |
| 17 | CH-118 | 25L4179 | 49.911 | 49.887 | 0.024 | CH-240 | 25L5311 | 74.909 | 74.864 | 0.045 | CH-260 | 25L6413 | 74.84 | 74.72 | 0.12 |
| 18 | CH-119 | 25L4182 | 49.974 | 49.95 | 0.024 | CH-241 | 25L5314 | 74.987 | 74.933 | 0.054 | CH-261 | 25L6414 | 74.872 | 74.728 | 0.144 |
| 19 | CH-120 | 25L4184 | 50.075 | 50.042 | 0.033 | CH-242 | 25L5315 | 74.986 | 74.952 | 0.034 | CH-262 | 25L6416 | 74.775 | 74.612 | 0.163 |
| 20 | CH-121 | 25L4186 | 49.949 | 49.875 | 0.074 | CH-243 | 25L5316 | 74.855 | 74.751 | 0.104 | CH-263 | 25L6417 | 74.836 | 74.739 | 0.097 |
|   |   |   |   | Mean | 0.0381 |   |   |   | Mean | 0.0637 |   |   |   | Mean | 0.1323 |
|   |   |   |   | SD | 0.0256 |   |   |   | SD | 0.0221 |   |   |   | SD | 0.0353 |
|   |   |   |   | Mean fall, start to mid-test | 0.0949 |   |   |   | Mean fall, start to mid-test | 0.1795 |   |   |   | Mean fall, start to mid-test | 0.2147 |

… (more columns in the original file)

**Sheet: Leak response**

| Pressure lost for each sccm of leak |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Calibrated leak injection, LT-04, 17-18 Dec 2025 (R. Harrison). Response = (drop with V3 open - drop with V3 shut) / certified flow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Station | Bag family | Set (mbar) | Leak | Repeat | Drop in 60 s, V3 shut | Drop in 60 s, V3 open | Flow (sccm) | Net drop | Response (mbar/min per sccm) | Bag family | Set (mbar) | Mean response | SD (n = 6) | Lower 95% bound of mean |
| CL-01 | LT-04 | FB-001 | 30 | CL-A | 1 | 0.052 | 0.749 | 0.594 | 0.697 | 1.1734 | FB-001 | 30 | 1.314 | 0.074 | 1.2531 |
| CL-02 | LT-04 | FB-001 | 30 | CL-A | 2 | -0.036 | 0.764 | 0.594 | 0.8 | 1.3468 | FB-005 | 30 | 0.3544 | 0.0205 | 0.3375 |
| CL-03 | LT-04 | FB-001 | 30 | CL-A | 3 | 0.005 | 0.8 | 0.594 | 0.795 | 1.3384 | FB-010 | 30 | 0.1934 | 0.0156 | 0.1806 |
| CL-04 | LT-04 | FB-001 | 30 | CL-A | 4 | 0.009 | 0.794 | 0.594 | 0.785 | 1.3215 | FB-020 | 30 | 0.1062 | 0.0055 | 0.1017 |
| CL-05 | LT-04 | FB-001 | 30 | CL-A | 5 | 0.006 | 0.786 | 0.594 | 0.78 | 1.3131 | FB-050 | 30 | 0.0486 | 0.0069 | 0.043 |
| CL-06 | LT-04 | FB-001 | 30 | CL-A | 6 | 0 | 0.826 | 0.594 | 0.826 | 1.3906 | FB-001 | 50 | 1.508 | 0.0425 | 1.473 |
| CL-07 | LT-04 | FB-005 | 30 | CL-B | 1 | -0.011 | 1.087 | 2.971 | 1.098 | 0.3696 | FB-005 | 50 | 0.3956 | 0.0099 | 0.3875 |
| CL-08 | LT-04 | FB-005 | 30 | CL-B | 2 | 0.016 | 1.058 | 2.971 | 1.042 | 0.3507 | FB-010 | 50 | 0.2157 | 0.0085 | 0.2087 |
| CL-09 | LT-04 | FB-005 | 30 | CL-B | 3 | -0.043 | 1.065 | 2.971 | 1.108 | 0.3729 | FB-020 | 50 | 0.1207 | 0.004 | 0.1174 |
| CL-10 | LT-04 | FB-005 | 30 | CL-B | 4 | 0.032 | 1.053 | 2.971 | 1.021 | 0.3437 | FB-050 | 50 | 0.0537 | 0.0027 | 0.0515 |
| CL-11 | LT-04 | FB-005 | 30 | CL-B | 5 | 0.082 | 1.033 | 2.971 | 0.951 | 0.3201 | FB-001 | 75 | 1.6018 | 0.0276 | 1.5791 |
| CL-12 | LT-04 | FB-005 | 30 | CL-B | 6 | -0.057 | 1.04 | 2.971 | 1.097 | 0.3692 | FB-005 | 75 | 0.4209 | 0.0059 | 0.416 |
| CL-13 | LT-04 | FB-010 | 30 | CL-B | 1 | -0.049 | 0.491 | 2.971 | 0.54 | 0.1818 | FB-010 | 75 | 0.2314 | 0.0068 | 0.2258 |
| CL-14 | LT-04 | FB-010 | 30 | CL-B | 2 | 0.061 | 0.628 | 2.971 | 0.567 | 0.1908 | FB-020 | 75 | 0.1284 | 0.0025 | 0.1263 |
| CL-15 | LT-04 | FB-010 | 30 | CL-B | 3 | -0.022 | 0.625 | 2.971 | 0.647 | 0.2178 | FB-050 | 75 | 0.0568 | 0.0009 | 0.0561 |
| CL-16 | LT-04 | FB-010 | 30 | CL-B | 4 | 0.001 | 0.578 | 2.971 | 0.577 | 0.1942 |   |   |   |   |   |
| CL-17 | LT-04 | FB-010 | 30 | CL-B | 5 | -0.008 | 0.594 | 2.971 | 0.602 | 0.2026 | The bag bulges as it is filled, so it loses only 55% to 69% of the pressure a rigid vessel of the same volume would lose. Working from bag volume alone would overstate the signal by about half. The measured response is used throughout, at its lower 95% bound.<br>The leak is teed into the fill line, … |   |   |   |   |
| CL-18 | LT-04 | FB-010 | 30 | CL-B | 6 | 0.038 | 0.553 | 2.971 | 0.515 | 0.1733 |   |   |   |   |   |
| CL-19 | LT-04 | FB-020 | 30 | CL-C | 1 | 0.071 | 1.309 | 11.884 | 1.238 | 0.1042 |   |   |   |   |   |
| CL-20 | LT-04 | FB-020 | 30 | CL-C | 2 | 0.161 | 1.322 | 11.884 | 1.161 | 0.0977 |   |   |   |   |   |
| CL-21 | LT-04 | FB-020 | 30 | CL-C | 3 | -0.048 | 1.315 | 11.884 | 1.363 | 0.1147 |   |   |   |   |   |
| CL-22 | LT-04 | FB-020 | 30 | CL-C | 4 | 0.005 | 1.276 | 11.884 | 1.271 | 0.107 |   |   |   |   |   |
| CL-23 | LT-04 | FB-020 | 30 | CL-C | 5 | 0.019 | 1.281 | 11.884 | 1.262 | 0.1062 |   |   |   |   |   |
| CL-24 | LT-04 | FB-020 | 30 | CL-C | 6 | -0.072 | 1.204 | 11.884 | 1.276 | 0.1074 |   |   |   |   |   |
| CL-25 | LT-04 | FB-050 | 30 | CL-C | 1 | 0.003 | 0.677 | 11.884 | 0.674 | 0.0567 |   |   |   |   |   |
| CL-26 | LT-04 | FB-050 | 30 | CL-C | 2 | 0.092 | 0.607 | 11.884 | 0.515 | 0.0433 |   |   |   |   |   |
| CL-27 | LT-04 | FB-050 | 30 | CL-C | 3 | 0.05 | 0.587 | 11.884 | 0.537 | 0.0452 |   |   |   |   |   |
| CL-28 | LT-04 | FB-050 | 30 | CL-C | 4 | -0.064 | 0.626 | 11.884 | 0.69 | 0.0581 |   |   |   |   |   |
| CL-29 | LT-04 | FB-050 | 30 | CL-C | 5 | 0.03 | 0.559 | 11.884 | 0.529 | 0.0445 |   |   |   |   |   |
| CL-30 | LT-04 | FB-050 | 30 | CL-C | 6 | 0.012 | 0.532 | 11.884 | 0.52 | 0.0438 |   |   |   |   |   |
| CL-31 | LT-04 | FB-001 | 50 | CL-A | 1 | -0.025 | 1.504 | 1 | 1.529 | 1.529 |   |   |   |   |   |
| CL-32 | LT-04 | FB-001 | 50 | CL-A | 2 | -0.028 | 1.47 | 1 | 1.498 | 1.498 |   |   |   |   |   |
| CL-33 | LT-04 | FB-001 | 50 | CL-A | 3 | 0.013 | 1.516 | 1 | 1.503 | 1.503 |   |   |   |   |   |
| CL-34 | LT-04 | FB-001 | 50 | CL-A | 4 | 0.057 | 1.488 | 1 | 1.431 | 1.431 |   |   |   |   |   |
| CL-35 | LT-04 | FB-001 | 50 | CL-A | 5 | -0.012 | 1.528 | 1 | 1.54 | 1.54 |   |   |   |   |   |
| CL-36 | LT-04 | FB-001 | 50 | CL-A | 6 | -0.027 | 1.52 | 1 | 1.547 | 1.547 |   |   |   |   |   |
| CL-37 | LT-04 | FB-005 | 50 | CL-B | 1 | -0.007 | 2.014 | 5 | 2.021 | 0.4042 |   |   |   |   |   |
| CL-38 | LT-04 | FB-005 | 50 | CL-B | 2 | 0 | 1.963 | 5 | 1.963 | 0.3926 |   |   |   |   |   |
| CL-39 | LT-04 | FB-005 | 50 | CL-B | 3 | -0.012 | 2.026 | 5 | 2.038 | 0.4076 |   |   |   |   |   |
| CL-40 | LT-04 | FB-005 | 50 | CL-B | 4 | 0.092 | 1.99 | 5 | 1.898 | 0.3796 |   |   |   |   |   |
| CL-41 | LT-04 | FB-005 | 50 | CL-B | 5 | 0.039 | 2.008 | 5 | 1.969 | 0.3938 |   |   |   |   |   |
| CL-42 | LT-04 | FB-005 | 50 | CL-B | 6 | 0.055 | 2.035 | 5 | 1.98 | 0.396 |   |   |   |   |   |
| CL-43 | LT-04 | FB-010 | 50 | CL-B | 1 | 0.051 | 1.169 | 5 | 1.118 | 0.2236 |   |   |   |   |   |
| CL-44 | LT-04 | FB-010 | 50 | CL-B | 2 | 0.01 | 1.119 | 5 | 1.109 | 0.2218 |   |   |   |   |   |
| CL-45 | LT-04 | FB-010 | 50 | CL-B | 3 | 0.051 | 1.058 | 5 | 1.007 | 0.2014 |   |   |   |   |   |
| CL-46 | LT-04 | FB-010 | 50 | CL-B | 4 | 0.018 | 1.106 | 5 | 1.088 | 0.2176 |   |   |   |   |   |
| CL-47 | LT-04 | FB-010 | 50 | CL-B | 5 | 0.052 | 1.102 | 5 | 1.05 | 0.21 |   |   |   |   |   |
| CL-48 | LT-04 | FB-010 | 50 | CL-B | 6 | 0.03 | 1.129 | 5 | 1.099 | 0.2198 |   |   |   |   |   |
| CL-49 | LT-04 | FB-020 | 50 | CL-C | 1 | 0.023 | 2.444 | 20 | 2.421 | 0.1211 |   |   |   |   |   |
| CL-50 | LT-04 | FB-020 | 50 | CL-C | 2 | -0.003 | 2.415 | 20 | 2.418 | 0.1209 |   |   |   |   |   |
| CL-51 | LT-04 | FB-020 | 50 | CL-C | 3 | 0.007 | 2.412 | 20 | 2.405 | 0.1202 |   |   |   |   |   |
| CL-52 | LT-04 | FB-020 | 50 | CL-C | 4 | 0.074 | 2.343 | 20 | 2.269 | 0.1134 |   |   |   |   |   |
| CL-53 | LT-04 | FB-020 | 50 | CL-C | 5 | 0.052 | 2.552 | 20 | 2.5 | 0.125 |   |   |   |   |   |
| CL-54 | LT-04 | FB-020 | 50 | CL-C | 6 | 0.015 | 2.485 | 20 | 2.47 | 0.1235 |   |   |   |   |   |
| CL-55 | LT-04 | FB-050 | 50 | CL-C | 1 | 0.043 | 1.095 | 20 | 1.052 | 0.0526 |   |   |   |   |   |
| CL-56 | LT-04 | FB-050 | 50 | CL-C | 2 | 0.028 | 1.054 | 20 | 1.026 | 0.0513 |   |   |   |   |   |
| CL-57 | LT-04 | FB-050 | 50 | CL-C | 3 | 0.043 | 1.138 | 20 | 1.095 | 0.0548 |   |   |   |   |   |

… (33 more rows and more columns in the original file)

**Sheet: Time choice**

| Why these settle and test times |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every candidate uses the same 20 traces and the same method as the sheet Limits. Separation = lowest leaking bag less highest tight bag; it must be above zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part number | Pressure (mbar) | Settle (s) | Test (s) | Mean tight | SD tight | Highest tight bag | Drop from hole | Lowest leaking bag | Separation | Half of separation / SD | Air time for one test (s) | Hours a week at this time | Comment |
| FB-001-ST | 50 | 30 | 30 | 0.0381 | 0.0256 | 0.1225 | 2.0571 | 2.0108 | 1.8883 | 40.1526 | 100 | 12.0833 | CHOSEN. Shortest the data allow. |
| FB-001-ST | 50 | 60 | 30 | 0.026 | 0.0201 | 0.0921 | 1.9842 | 1.9441 | 1.8519 | 49.4422 | 130 | 14.5833 |   |
| FB-005-ST | 50 | 30 | 30 | 0.0404 | 0.0245 | 0.1211 | 0.5616 | 0.5214 | 0.4003 | 11.4702 | 105 | 10 | Works, with two thirds of the separation. |
| FB-005-ST | 50 | 30 | 60 | 0.065 | 0.0304 | 0.1651 | 1.1184 | 1.0831 | 0.918 | 18.3904 | 135 | 12 | Works. Costs 2 h a week more than the chosen setting. |
| FB-005-ST | 75 | 30 | 30 | 0.0637 | 0.0221 | 0.1366 | 0.7491 | 0.74 | 0.6034 | 16.9377 | 107 | 10.1333 | CHOSEN. |
| FB-005-ST | 75 | 30 | 60 | 0.1065 | 0.0364 | 0.2265 | 1.4925 | 1.4791 | 1.2527 | 20.5068 | 137 | 12.1333 |   |
| FB-010-ST | 50 | 30 | 60 | 0.0784 | 0.0453 | 0.2278 | 0.607 | 0.5362 | 0.3084 | 6.6983 | 145 | 9.5 |   |
| FB-010-ST | 50 | 30 | 90 | 0.1118 | 0.0597 | 0.3086 | 0.908 | 0.8229 | 0.5143 | 7.5993 | 175 | 11 | Works. Costs 1.4 h a week more than the chosen setting. |
| FB-010-ST | 75 | 30 | 30 | 0.0727 | 0.0273 | 0.1626 | 0.4086 | 0.3914 | 0.2288 | 7.4895 | 117 | 8.1 | Works, but leaves too little room for a 0.5 °C error. |
| FB-010-ST | 75 | 30 | 60 | 0.1323 | 0.0353 | 0.2485 | 0.8156 | 0.8317 | 0.5832 | 11.567 | 147 | 9.6 | CHOSEN. |
| FB-010-ST | 75 | 60 | 60 | 0.0979 | 0.0326 | 0.2054 | 0.8117 | 0.8021 | 0.5967 | 12.4438 | 177 | 11.1 |   |
| FB-020-TR | 50 | 180 | 360 | 0.1763 | 0.1289 | 0.6011 | 0.9044 | 0.6558 | 0.0547 | 3.5072 | 610 | 25.4722 | 50 mbar: longer, and little separation. |
| FB-020-TR | 50 | 180 | 420 | 0.1975 | 0.1248 | 0.6086 | 1.0534 | 0.8397 | 0.2312 | 4.2216 | 670 | 27.8056 |   |
| FB-020-TR | 75 | 30 | 30 | 0.108 | 0.0484 | 0.2676 | 0.1018 | 0.0502 | -0.2174 | 1.0511 | 132 | 6.8833 | Settings as Rev C but at 75 mbar: no separation. |
| FB-020-TR | 75 | 60 | 300 | 0.3574 | 0.1452 | 0.8358 | 1.0099 | 0.8889 | 0.0531 | 3.4782 | 432 | 18.55 |   |
| FB-020-TR | 75 | 120 | 360 | 0.2966 | 0.1424 | 0.7659 | 1.2072 | 1.0345 | 0.2686 | 4.2384 | 552 | 23.2167 |   |
| FB-020-TR | 75 | 150 | 330 | 0.2515 | 0.1392 | 0.71 | 1.1059 | 0.8988 | 0.1887 | 3.9732 | 552 | 23.2167 |   |
| FB-020-TR | 75 | 180 | 270 | 0.2064 | 0.1234 | 0.613 | 0.9048 | 0.7045 | 0.0915 | 3.6659 | 522 | 22.05 |   |
| FB-020-TR | 75 | 180 | 300 | 0.219 | 0.1104 | 0.5827 | 1.0048 | 0.8602 | 0.2775 | 4.5523 | 552 | 23.2167 | CHOSEN. Best separation at 480 s. |
| FB-020-TR | 75 | 180 | 330 | 0.2438 | 0.1202 | 0.6398 | 1.1045 | 0.9522 | 0.3123 | 4.5945 | 582 | 24.3833 |   |
| FB-020-TR | 75 | 180 | 360 | 0.2531 | 0.1301 | 0.6818 | 1.2043 | 1.0286 | 0.3467 | 4.6276 | 612 | 25.55 | FALLBACK if spread is wider on the new facing. |
| FB-020-TR | 75 | 180 | 420 | 0.2855 | 0.1431 | 0.757 | 1.4033 | 1.2173 | 0.4603 | 4.9036 | 672 | 27.8833 | Does not fit the 66 h. |
| FB-050-ST | 50 | 30 | 30 | 0.1064 | 0.0427 | 0.247 | 0.0753 | 0.041 | -0.206 | 0.8816 | 165 | 2.1 | Rev C settings: no separation at any limit. |
| FB-050-ST | 50 | 120 | 300 | 0.3267 | 0.1227 | 0.7309 | 0.7418 | 0.6643 | -0.0666 | 3.0236 | 525 | 5.7 |   |
| FB-050-ST | 50 | 120 | 450 | 0.3882 | 0.1429 | 0.8591 | 1.1081 | 1.0253 | 0.1661 | 3.8763 | 675 | 7.2 |   |
| FB-050-ST | 50 | 120 | 480 | 0.4092 | 0.1361 | 0.8576 | 1.1813 | 1.1419 | 0.2843 | 4.3396 | 705 | 7.5 | CHOSEN. Best separation at 600 s. |
| FB-050-ST | 50 | 120 | 510 | 0.4188 | 0.1516 | 0.9184 | 1.2539 | 1.1731 | 0.2546 | 4.1349 | 735 | 7.8 | Longer, no gain in SDs. |
| FB-050-ST | 50 | 150 | 450 | 0.3355 | 0.1385 | 0.7919 | 1.1064 | 0.9853 | 0.1934 | 3.9932 | 705 | 7.5 |   |
| FB-050-ST | 50 | 180 | 420 | 0.2941 | 0.1425 | 0.7637 | 1.032 | 0.8565 | 0.0928 | 3.6209 | 705 | 7.5 |   |
| FB-050-ST | 50 | 180 | 480 | 0.3268 | 0.1633 | 0.865 | 1.1778 | 0.9663 | 0.1013 | 3.6052 | 765 | 8.1 |   |
| The spread of the tight bags changes from one window to the next by chance, because each is worked out from the same 20 bags. The chosen FB-020-TR window has the lowest SD of its neighbours (0.110 against 0.12 to 0.14), so the true margin is probably a little thinner than shown. That is why the run … |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Station constraints**

| Pressure, latch force, air time, and why the 50 L transport bag cannot use LT-04 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sources: LT04-DS Rev 2 (latch, contact area), PRS-021 section 3 (80 mbar, 15 min). |   |   |   |   |   |   |   |
| 1  Force on the latches (kN) = pressure × contact area |   |   |   |   |   |   |   |
| Bag family | Contact area (m²) | At 50 mbar | At 75 mbar | Highest pressure for 2.8 kN (mbar) | Rev D pressure | Rev D force (kN) | Result |
| FB-001 | 0.038 | 0.19 | 0.285 | 736.842 | 50 | 0.19 | Within latch rating and 80 mbar |
| FB-005 | 0.107 | 0.535 | 0.8025 | 261.682 | 75 | 0.8025 | Within latch rating and 80 mbar |
| FB-010 | 0.168 | 0.84 | 1.26 | 166.667 | 75 | 1.26 | Within latch rating and 80 mbar |
| FB-020 | 0.264 | 1.32 | 1.98 | 106.061 | 75 | 1.98 | Within latch rating and 80 mbar |
| FB-050 | 0.47 | 2.35 | 3.525 | 59.5745 | 50 | 2.35 | Within latch rating and 80 mbar |
| 75 mbar on the 50 L bag puts 3.5 kN on latches rated at 2.8 kN. The Christmas trial was on LT-01 in the metrology lab, not on LT-04. |   |   |   |   |   |   |   |
| 2  Time under air, one complete test (limit 900 s, all tests added together) |   |   |   |   |   |   |   |
| Recipe | Fill (s) | Settle + test (s) | Vent and unload (s) | One test (s) | Left for a repeat (s) | Full repeat allowed? | Meaning |
| FB-001-ST | 10 | 60 | 30 | 100 | 800 | Yes | One repeat after INVALID |
| FB-005-ST | 17 | 60 | 30 | 107 | 793 | Yes | One repeat after INVALID |
| FB-010-ST | 27 | 90 | 30 | 147 | 753 | Yes | One repeat after INVALID |
| FB-020-TR | 42 | 480 | 30 | 552 | 348 | No | Repeat only if the first try was stopped within 330 s of air going on |
| FB-050-ST | 75 | 600 | 30 | 705 | 195 | No | Repeat only if the first try was stopped within 180 s of air going on |
| All of the vent and unload time is counted as time under air, which is on the safe side. |   |   |   |   |   |   |   |
| 3  FB-050-TR: can LT-04 find 20 µm in a 50 L bag? Best case at 50 mbar, the most the latches allow in practice |   |   |   |   |   |   |   |
| Settle / test (s) | Mean tight | SD tight | Highest tight bag | Drop from 20 µm hole | Lowest leaking bag | Separation | Result |
| 30 / 30 | 0.1064 | 0.0427 | 0.247 | 0.0338 | -0.0004 | -0.2475 | Not possible: tight and leaking bags overlap |
| 120 / 300 | 0.3267 | 0.1227 | 0.7309 | 0.3383 | 0.2607 | -0.4702 | Not possible: tight and leaking bags overlap |
| 120 / 480 | 0.4092 | 0.1361 | 0.8576 | 0.5412 | 0.5019 | -0.3557 | Not possible: tight and leaking bags overlap |
| 120 / 600 | 0.4577 | 0.1621 | 0.9918 | 0.6765 | 0.6001 | -0.3917 | Not possible: tight and leaking bags overlap |
| 120 / 660 | 0.4872 | 0.1776 | 1.0726 | 0.7442 | 0.646 | -0.4265 | Not possible: tight and leaking bags overlap |
| 180 / 600 | 0.3722 | 0.1701 | 0.9328 | 0.6765 | 0.488 | -0.4448 | Not possible: tight and leaking bags overlap |
| No time inside the 15-minute limit separates them (no allowance for falling pressure is taken here, so this is the kindest view). Going to 59 mbar, the latch limit, would add only about 13% to the signal and would not close the gap. FB-050-TR therefore goes to helium: TM-0450 Rev A on HL-1. … |   |   |   |   |   |   |   |

**Sheet: Weekly hours**

| Station hours each week |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From LT04\_weekly\_load\_Q1.xlsx, issue 3, 9 Jan 2026 (L. Oliver). Settle and test times come from the sheet Limits. |   |   |   |   |   |   |   |   |   |   |
| Part number | Description | Bags a week | Load and connect (s) | Fill at 50 mbar (s) | Vent and unload (s) | Fill used (s) | Settle + test (s) | Time per bag (s) | Hours a week | Note |
| FB-001-ST | 1 L, storage | 300 | 45 | 10 | 30 | 10 | 60 | 145 | 12.0833 |   |
| FB-005-ST | 5 L, storage | 240 | 45 | 15 | 30 | 17 | 60 | 152 | 10.1333 | 75 mbar adds about 2 s to the fill |
| FB-010-ST | 10 L, storage | 180 | 45 | 25 | 30 | 27 | 90 | 192 | 9.6 | 75 mbar adds about 2 s to the fill |
| FB-020-TR | 20 L, transport | 140 | 45 | 40 | 30 | 42 | 480 | 597 | 23.2167 | 75 mbar adds about 2 s to the fill |
| FB-050-ST | 50 L, storage | 36 | 45 | 75 | 30 | 75 | 600 | 750 | 7.5 |   |
| FB-050-TR | 50 L, transport | 28 |   |   |   |   |   |   | 0 | On HL-1 by TM-0450: 28 a week of the 35 it can do |
| Total on LT-04 |   |   |   |   |   |   |   |   | 62.5333 |   |
| Hours available for testing |   |   |   |   |   |   |   |   | 66 | 10 shifts × 8 h less 14 h for breaks, changeovers and start-up checks |
| Spare hours |   |   |   |   |   |   |   |   | 3.4667 |   |
| Share of hours used |   |   |   |   |   |   |   |   | 0.9475 |   |
| What if |   |   |   |   |   |   |   |   |   |   |
| Case |   |   |   |   |   |   |   |   | Hours a week | Comment |
| FB-020-TR goes to the fallback (180 s settle, 360 s test) |   |   |   |   |   |   |   |   | 64.8667 | Still inside 66 h, with about 1 h to spare |
| FB-020-TR at 180 / 420 s |   |   |   |   |   |   |   |   | 67.2 | Over 66 h |
| FB-005, FB-010 at 50 mbar with a 60 / 90 s test instead of 75 mbar |   |   |   |   |   |   |   |   | 65.8 | Leaves almost nothing: this is the reason for 75 mbar |
| 2% of bags repeated after INVALID (1, 5 and 10 L only) |   |   |   |   |   |   |   |   | 63.1697 | Absorbed |
| Station checks, if the 14 h does not already cover them |   |   |   |   |   |   |   |   | 64.6436 | Rev D section 8. L. Oliver to confirm the 14 h covers this. |
| All six part numbers at Rev C settings (for comparison) |   |   |   |   |   |   |   |   | 40.6222 |   |
| The bag temperature reading is taken while the bag before it is on test, so it adds no station time. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Temperature**

| Bag temperature: what it does to the test and how long bags need |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sources: January run log; logger TL-17, 15 Dec 2025. |   |   |   |   |   |   |
| 1  Drop for each degree, January runs (50 mbar, window 30 to 60 s) |   |   |   |   |   |   |
| Tight bags from | Runs | Mean bag - platen (°C) | Mean drop (mbar) | Mean drop, room bags, same sizes (mbar) | mbar per °C | Reading |
| Sealer HS-2, first test | 7 | 9.9857 | 1.35 | 0.0274 | 0.1324 | All 7 failed at 1.00 mbar though tight. The air and film cool, so pressure falls. |
| Sealer HS-2, retest about 4 min later | 7 | 3.0286 | 0.4329 | 0.0274 | 0.1339 | Still 3 °C warm, still reading 0.4 mbar. |
| Warehouse WH-B, first test | 12 | -10.025 | -1.2542 | 0.0801 | 0.1331 | Pressure rises as the bag warms. This hides a leak. |
| Used |   |   |   |   | 0.13 | mbar per °C in a 30 s test after 30 s settle |
| 10 °C of temperature difference moves the reading by about 1.3 mbar, more than the whole Rev C limit and several times the signal from a target hole. |   |   |   |   |   |   |
| 2  Allowance used in the INVALID limit |   |   |   |   |   |   |
| Largest bag - platen difference allowed (°C) | 0.5 | 131 | room-kept bags in January: none was more than 0.5 °C from the platen, so the 0.5 °C check is workable |   |   |   |
| Allowance (mbar) | 0.07 | 0.5 | °C, the largest difference seen among them |   |   |   |
| 3  How much true temperature difference each limit can take (estimate) |   |   |   |   |   |   |
| Recipe | Settle (s) | Test (s) | Half of separation (mbar) | mbar per °C if bag settles fast (80 s) | mbar per °C if bag settles slowly (200 s) | Degrees the margin can take, slow to fast |
| FB-001-ST | 30 | 30 | 0.9442 | 0.13 | 0.13 | 7.3 to 7.3 °C |
| FB-005-ST | 30 | 30 | 0.3017 | 0.13 | 0.13 | 2.3 to 2.3 °C |
| FB-010-ST | 30 | 60 | 0.2916 | 0.2193 | 0.2419 | 1.2 to 1.3 °C |
| FB-020-TR | 180 | 300 | 0.1387 | 0.0623 | 0.3425 | 0.4 to 2.2 °C |
| FB-050-ST | 120 | 480 | 0.1422 | 0.1346 | 0.5411 | 0.3 to 1.1 °C |
| Nobody has measured the temperature effect in the long recipes. The estimate scales the January figure with a bag time constant between 80 s and 200 s, the range that fits the bags that cooled from 32 to 24 °C between test and retest. The hand IR thermometer reads only to ±0.5 °C, so it catches a … |   |   |   |   |   |   |
| 4  How long bags need (logger TL-17, 15 Dec 2025) |   |   |   |   |   |   |
| Minutes until the bags stay within | Carton from WH-B (start 8.6 °C) | Stack off sealer HS-2 (start 31.6 °C) |   |   |   | Meaning |
| 2 | 125 | 80 |   |   |   |   |
| 1 | 170 | 110 |   |   |   |   |
| 0.5 | 210 | 145 |   |   |   | 3.5 h for a carton of ten 20 L bags |
| 0.3 | 230 | 160 |   |   |   | 16 h is about four times this, and matches the December bags, which were in the room since the day before |
| Logger record |   |   |   |   |   |   |
| Minutes | Room (°C) | Carton from WH-B (°C) | Stack off HS-2 (°C) |   |   |   |
| 0 | 20.97 | 8.61 | 31.61 |   |   |   |
| 5 | 20.96 | 9.5 | 30.61 |   |   |   |
| 10 | 21.01 | 10.35 | 29.61 |   |   |   |
| 15 | 21.05 | 11.13 | 28.72 |   |   |   |
| 20 | 21.09 | 11.87 | 27.96 |   |   |   |
| 25 | 21.06 | 12.56 | 27.34 |   |   |   |
| 30 | 21.04 | 13.17 | 26.66 |   |   |   |
| 35 | 21.04 | 13.77 | 26.05 |   |   |   |
| 40 | 21.11 | 14.36 | 25.59 |   |   |   |
| 45 | 21.16 | 14.81 | 25.15 |   |   |   |
| 50 | 21.11 | 15.21 | 24.78 |   |   |   |
| 55 | 21.06 | 15.73 | 24.34 |   |   |   |
| 60 | 21.08 | 16.08 | 24.06 |   |   |   |
| 65 | 21.18 | 16.41 | 23.76 |   |   |   |
| 70 | 21.13 | 16.8 | 23.44 |   |   |   |
| 75 | 21.06 | 17.09 | 23.22 |   |   |   |
| 80 | 21.13 | 17.36 | 23.06 |   |   |   |
| 85 | 21.09 | 17.63 | 22.86 |   |   |   |
| 90 | 21.12 | 17.86 | 22.65 |   |   |   |
| 95 | 21.13 | 18.13 | 22.47 |   |   |   |
| 100 | 21.12 | 18.37 | 22.35 |   |   |   |
| 105 | 21.17 | 18.52 | 22.19 |   |   |   |
| 110 | 21.15 | 18.73 | 22.07 |   |   |   |
| 115 | 21.13 | 18.94 | 21.94 |   |   |   |
| 120 | 21.16 | 19.01 | 21.87 |   |   |   |
| 125 | 21.18 | 19.2 | 21.78 |   |   |   |
| 130 | 21.08 | 19.31 | 21.79 |   |   |   |
| 135 | 21.13 | 19.41 | 21.63 |   |   |   |
| 140 | 21.1 | 19.53 | 21.61 |   |   |   |
| 145 | 21.12 | 19.67 | 21.56 |   |   |   |
| 150 | 21.07 | 19.78 | 21.46 |   |   |   |
| 155 | 21.12 | 19.84 | 21.45 |   |   |   |

… (65 more rows in the original file)

**Sheet: Station check**

| Limits for the start-of-shift station check |   |   |
|---|---|---|
| Replaces "the station must show a drop" (Rev C section 8). |   |   |
| Item | Value | Basis |
| K-01: tight FB-001 bag with leak CL-A, 50 mbar, settle 60 s, test 60 s (own recipe, "CHECK") |   |   |
| Mean drop, tight FB-001, 60 to 120 s (mbar) | 0.0397 | Sheet Traces, 20 bags |
| SD (mbar) | 0.0257 |   |
| V3 shut, highest allowed (mbar) | 0.15 | Mean + 3.617 SD, rounded up to 0.05 |
| V3 shut, lowest allowed (mbar) | -0.1 | Mean - 3.617 SD, rounded down to 0.05 |
| CL-A flow at 50 mbar (sccm) | 1 | PLM-25-3360, PLM-7719 |
| Response, FB-001 at 50 mbar (mbar/min per sccm) | 1.508 | Mean. Sheet Leak response |
| Allowance for pressure falling with V3 open from the start | 0.9438 | A capillary falls in step with pressure (exponent 1) and the response adds about 0.25 |
| V3 open, expected drop (mbar) | 1.4629 |   |
| Pooled SD of net drop, injection runs at 50 mbar (mbar) | 0.0552 | 25 degrees of freedom, all five sizes |
| Allowed either side of expected (mbar) | 0.2 | Two-sided 95%/99% factor for 25 degrees of freedom, rounded up |
| V3 open, lowest allowed (mbar) | 1.25 | Rounded to 0.05 |
| V3 open, highest allowed (mbar) | 1.65 | Rounded to 0.05 |
| K-02: FB-001 bag with a certified 30 µm hole in one panel, normal FB-001-ST recipe |   |   |
| Expected drop, hole held clear of the facing (mbar) | 2.3002 | Must FAIL with the hole facing up and again with it facing down. A line-fitted leak cannot see a facing that covers holes; this can. |
| Time for the checks |   |   |
| K-01, two runs a shift (s) | 410 | Load, fill, settle + test, vent |
| K-02, two runs a shift (s) | 290 |   |
| K-03, once a week: FB-020 bag with 20 µm panel hole (s) | 597 | Checks the recipe with the smallest target |
| Hours a week, 10 shifts | 2.1103 | Taken to be inside the 14 h for start-up checks. L. Oliver to confirm. |
| Rev C ran CL-A on FB-001 at 30 s and asked only for "a drop". The expected drop was about 0.75 mbar, which the 1.00 mbar limit would have passed. The check could not show that the method was missing leaks. |   |   |

**Sheet: January review**

| What the January runs show |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts are live formulas on the sheet Jan runs. First test on each bag only (160 bags), unless stated. |   |   |   |   |   |   |   |
| 1  Who was caught, first test, limit 1.00 mbar (caught / tested) |   |   |   |   |   |   |   |
| Bags | FB-001 | FB-005 | FB-010 | FB-020 | FB-050 | All | What happened |
| Hole at a seam or port, bag from room | 7 / 7 | 5 / 5 | 2 / 4 | 0 / 4 | 0 / 5 | 14 / 25 | Air gets out. Whether it is caught depends on bag size (table 2). |
| Hole at a seam or port, bag from warehouse | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 | 0 / 2 | 0 / 10 | Warming air pushed the pressure up and hid the leak. |
| Hole in a front or back panel, bag from room | 0 / 5 | 0 / 5 | 0 / 5 | 0 / 5 | 0 / 5 | 0 / 25 | Smooth silicone sealed the hole. Every one read like a tight bag. |
| Tight bag, from room | 0 / 16 | 0 / 14 | 0 / 17 | 0 / 17 | 0 / 17 | 0 / 81 | No false rejects when bag and platen are at the same temperature. |
| Tight bag, off sealer HS-2 | 4 / 4 | 3 / 3 | 0 / 0 | 0 / 0 | 0 / 0 | 7 / 7 | Cooling air looked like a leak: 7 of 7 wrongly failed. |
| Tight bag, from warehouse | 0 / 0 | 0 / 3 | 0 / 3 | 0 / 3 | 0 / 3 | 0 / 12 | Passed, but for the wrong reason: pressure rose. |
| 2  Holes that could leak, bags from the room: expected and seen (50 µm, 50 mbar, 30 s / 30 s) |   |   |   |   |   |   |   |
| mbar | FB-001 | FB-005 | FB-010 | FB-020 | FB-050 |   | Meaning |
| Tight bag, December mean | 0.0381 | 0.0404 | 0.0477 | 0.0901 | 0.1064 |   |   |
| Added by a 50 µm hole (8.78 sccm × response × 0.5 min) | 6.6201 | 1.7368 | 0.9469 | 0.5298 | 0.2359 |   | Bigger bag, more air, smaller fall for the same hole |
| Expected drop | 6.6582 | 1.7772 | 0.9946 | 0.6199 | 0.3423 |   | At 10 L the expected reading is the limit itself, so it is a coin toss. At 20 and 50 L it can never reach 1.00. |
| Seen in January, mean | 6.5571 | 1.794 | 1.015 | 0.5975 | 0.376 |   | The model built from December data predicts January |
| Same, for a 30 µm hole | 2.4207 | 0.6655 | 0.3885 | 0.2808 | 0.1913 |   | At the size that matters, only the 1 L would exceed 1.00 mbar |
| 3  Retests |   |   |   |   |   |   |   |
| Item | Count |   |   |   |   |   | Meaning |
| Leaking bags failed on first test, then accepted on retest | 2 |   |   |   |   |   | P187 (1.04 then 0.97) and P176 (1.02 then 0.99). "Accept if any run passes" lets leaking bags through: 14 caught became 12. |
| Tight bags failed on first test, then accepted on retest | 7 |   |   |   |   |   | All seven had come off the sealer at 30 to 32 °C and cooled to about 24 °C before the retest. The cure is the hold, not the retest. |
| 4  Re-scoring the log at 0.40 mbar for every size (suggestion of 9 January) |   |   |   |   |   |   |   |
| First test, drop above 0.40 | FB-001 | FB-005 | FB-010 | FB-020 | FB-050 | All | Meaning |
| Edge holes, room | 7 / 7 | 5 / 5 | 4 / 4 | 4 / 4 | 1 / 5 | 21 / 25 | Picks up 10 and 20 L. 50 L still missed. |
| Edge holes, warehouse | 0 / 0 | 2 / 2 | 0 / 3 | 0 / 3 | 0 / 2 | 2 / 10 | Cold bags still hide leaks. |
| Panel holes | 0 / 5 | 0 / 5 | 0 / 5 | 0 / 5 | 0 / 5 | 0 / 25 | None gained. No limit can find a hole that is covered. |
| Tight bags, sealer | 4 / 4 | 3 / 3 | 0 / 0 | 0 / 0 | 0 / 0 | 7 / 7 | Still all wrongly failed, and 5 of the 7 would now fail the retest too. |
| All leaking bags |   |   |   |   |   | 23 / 60 | From 14 to 23 of 60, at 50 µm, which is itself larger than the new targets. Changing a limit after the key is open also breaks QP-118 section 5.2. |
| 5  Order of the runs |   |   |   |   |   |   |   |
| Bags from | 6 Jan | 7 Jan | 8 Jan |   |   |   |   |
| Room | 74 | 44 | 13 |   |   |   |   |
| HS-2 | 0 | 7 | 0 |   |   |   |   |
| WH-B | 0 | 0 | 22 |   |   |   |   |
| Warm bags were all run on 7 January and cold bags all on 8 January, so temperature, day and operator are mixed together. QP-118 section 5.1 asks for random order. The new plan randomises across all bags. |   |   |   |   |   |   |   |

**Sheet: Run plan**

| Runs needed before LT-04 is used for release |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Draft for approval under QP-118 section 5.2. Sample numbers and limits to be approved before the runs start. |   |   |   |   |   |   |   |   |
| Step | What | FB-001-ST | FB-005-ST | FB-010-ST | FB-020-TR | FB-050-ST | Total bags | Pass rule and notes |
| 1 | Fit the vented facing. Measure the gap. |   |   |   |   |   |   | Gap 25.0 ± 0.2 mm between the two facings at four corners and the middle. Mesh open to the room on all four sides. |
| 2 | Facing check: January panel-hole bags (50 µm, flow known), hole facing as drilled, then bag turned over | 5 | 5 | 5 | 5 | 5 | 25 | On hand. Each net drop at least 90% of (its January flow × response × test time), allowing for falling pressure. If a hole reads low, the facing is changed and step 2 repeated. |
| 3 | Limit check: tight January panel bags (helium checked), rested at least 3 weeks, at Rev D settings | 20 | 20 | 20 | 20 | 20 | 100 | On hand. Recalculate sheet Limits. Limits stand if each lies between the two new lines. If not, the limits are reissued and approved before step 5. Rule fixed now, before any run. |
| 3a | Same, with fresh helium-checked bags, for the two thin recipes |   |   |   | 5 | 5 | 10 | The January bags have already been stretched once and may creep less. These show whether that matters. |
| 3b | Injection repeat with CL-A, CL-B or CL-C as in December, 6 runs each on step 3 bags |   |   |   |   |   |   | Response within 5% of December, or the limits are recalculated. No extra bags. |
| 3c | Temperature effect: 3 tight bags each, 2 °C cooler than the platen |   |   |   |   |   |   | Use step 3 bags, after step 3. Gives the mbar per °C for each recipe. Information only. |
| 4 | Order and receive defect bags, flow certified |   |   |   |   |   |   | Placer Laser Metrology: 90 bags at 30 µm, 30 bags at 20 µm, plus check bags K-02 (30 µm, panel) and K-03 (20 µm, panel) with one spare each. |
| 5 | Challenge runs: tight bags, fresh, helium checked | 20 | 20 | 20 | 30 | 30 | 120 | 95%/99% upper line below the limit. No bag reads FAIL. |
| 5 | Challenge runs: bags with one hole at the target size (40% panel, half each face; 30% side seam; 30% port weld) | 20 | 20 | 20 | 30 | 30 | 120 | 95%/99% lower line above the limit. Every bag reads FAIL. Report panel, seam and port results separately. |
| 6 | Report every run. Release Rev D for production use. |   |   |   |   |   |   | QP-118 section 5.3. Rev D goes live only when the report is approved. |
| Rules for step 5 |   |   |   |   |   |   |   |   |
| 1.  One random order across all 240 bags. At least two operators, each with about half of every group, who do not know which bags leak. The key is held by Quality. |   |   |   |   |   |   |   |   |
| 2.  All bags held 16 h and within 0.5 °C, as Rev D section 5. No retest on FAIL. Every INVALID is reported. |   |   |   |   |   |   |   |   |
| 3.  k values: 3.295 for 20 bags, 3.064 for 30 bags. With 30 bags FB-020-TR and FB-050-ST have about a 96% to 97% chance of passing if the true spread is a little wider than December showed (0.13 and 0.15 mbar); with 20 bags it would be 81% to 85%. |   |   |   |   |   |   |   |   |
| 4.  Re-running the 160 January bags as they are would not do: the holes are 50 µm and the targets are now 30 and 20 µm. |   |   |   |   |   |   |   |   |
| 5.  FB-050-TR needs no runs on LT-04. VR-25-117 covers it, at 10 µm in the same bag. |   |   |   |   |   |   |   |   |
| Station time |   |   |   |   |   |   |   |   |
|   | Step | FB-001-ST | FB-005-ST | FB-010-ST | FB-020-TR | FB-050-ST | Hours | Note |
|   | Steps 2 and 3 (two runs a bag in step 2) | 1.2083 | 1.2667 | 1.6 | 5.8042 | 7.2917 | 17.1708 | LT-04 carries no production until 2 March |
|   | Step 3b, 6 injection runs each | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 4.75 |   |
|   | Step 5 | 1.6111 | 1.6889 | 2.1333 | 9.95 | 12.5 | 27.8833 |   |
|   | Helium checks needed on HL-1 (bags) | 20 | 20 | 20 | 35 | 35 | 130 | At 35 bags a week (the 50 L rate) this is 3.7 weeks of day shift. FB-050-TR needs 28 of those 35 places once it moves to helium. HL-1 needs a second shift in February, or a faster rate for small bags. L. Freeman to confirm. |

**Sheet: Assumptions**

| Assumptions and open points |   |   |   |
|---|---|---|---|
| Each one needs a yes or a correction from the person named. |   |   |   |
| No. | Assumption | If it is wrong | Who confirms |
| 1 | The facing becomes 2 mm silicone with about 1 mm of woven polyester mesh on each platen, so the 25 mm gap, bag volume and contact area stay as they are. | Volume and drift change. Limits are recalculated at step 3. | L. Freeman |
| 2 | The December drift and response figures hold on the new facing. They were measured on smooth silicone. | FB-020-TR has a fallback of 180 / 360 s, which fits the hours. FB-050-ST has no longer setting that clearly helps; it would go to helium if HL-1 had the hours. | Step 3 runs |
| 3 | The December "tight" bags were proved tight by a more sensitive method. The file does not say how. QP-118 section 2 requires it. | The December limits have no standing until step 3. | R. Harrison |
| 4 | Drops are normally distributed, and a leaking bag has the same spread as a tight one. | Margins are wrong. Step 5 measures the leaking bags directly. | Step 5 runs |
| 5 | 0 of 30 bags with growth is accepted as "no failure", as QP-118 section 2 words it. Statistically it still allows a true rate up to 9.5%. The ingress study used 5 L and 50 L bags; the laboratory extends it to the other sizes. | Targets would need to be smaller. | M. Wang, N. Ferguson |
| 6 | p\_0 in the trace file is the moment the fill valve shuts, which is where settling starts. | Settle times shift by the difference. | R. Harrison |
| 7 | A pressure change below the low limit shows INVALID, and a fill that times out shows FAIL or INVALID. The data sheet lists the outputs but not the logic. | Recipe texts are changed. The operator step is the same. | L. Freeman |
| 8 | The recipe cannot test the start pressure, so the operator reads it and the batch record checks it. The data sheet lists no such setting. | If the controller can do it, the operator step goes. | L. Freeman |
| 9 | Fill time limits of 20, 30, 45, 65 and 90 s: about 1.5 times normal fill, and the Rev C value for 50 L. | Nuisance stops. Adjust at step 3. | R. Harrison |
| 10 | The 14 h a week for breaks, changeovers and start-up checks covers the new station checks (about 2 h). | Spare time falls from 3.5 h to about 1.4 h. | L. Oliver |
| 11 | The bag room rack space (two days of work) can take the 16 h hold with cartons open. | The hold cannot be kept and the test cannot run. | L. Oliver |
| 12 | VR-25-117 and TM-0450 say what the 9 January email says. Neither is in the folder. It is also not known whether the helium test counts toward the 15-minute air limit. | FB-050-TR has no valid test. | N. Ferguson, L. Freeman |
| 13 | LT-03 stays on Rev C until it retires on 27 February. Rev D is for LT-04 only, because limits must come from the station used (QP-118 section 4.3). | If LT-03 must carry on, it needs the same facing and its own runs. | N. Ferguson, L. Wong |
| 14 | Placer can deliver 124 drilled bags by 11 February. No lead time is given in the folder. | LT-04 will not be qualified by 2 March. | Validation |
| 15 | K-01, K-02 and K-03 do not exist yet. They are new check bags, not for sale, so the 15-minute air limit does not apply to them. | The station check cannot be run. | Validation |
| 16 | Pressure up to 75 mbar leaves no mesh mark on the film that matters, and mesh can be kept clean under WI-233. | Facing is changed. | L. Freeman, N. Ferguson |

… (3 more sheets in the original file: Source values, Jan runs, Traces)
