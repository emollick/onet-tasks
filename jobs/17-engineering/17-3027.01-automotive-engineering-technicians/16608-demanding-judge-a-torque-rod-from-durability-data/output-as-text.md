# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-4410N\_life\_report.docx

[Open the file](output/TR-4410N_life_report.docx) · Word document, 294 KB

To: Bruce Knight, Chief Engineer From: Tunde Elliott Copy: Anita Perez  
August 14, 2026 Job TP-4410-26 For the launch review on August 19, 2026

#### Answer

**TR-4410N does not meet the life requirement on Harpeth's trucks, and we expect it to fail sooner than the TR-4410 it would replace.** On this evidence I recommend we do not ship it to Harpeth in place of TR-4410.

The test plan asks for a B10 life of at least 60,000 miles at 90% confidence. B10 is the mileage by which one rod in ten has failed. It has to hold on the 90th percentile truck, the one that is harder on rods than 90% of the fleet. That is unit 2614, for both rods.

Table 1. Life on unit 2614

|                                                      | **TR-4410N**         | **TR-4410**              |
|------------------------------------------------------|----------------------|--------------------------|
| **B10, best estimate**                               | **49,000 miles**     | **78,000 miles**         |
| **B10, 90% lower bound (the figure the plan tests)** | **27,000 miles**     | **57,000 miles**         |
| Half the rods failed by                              | 84,000 miles         | 127,000 miles            |
| Rods failed by 60,000 miles                          | 19%                  | 4%                       |
| What fails first on Harpeth's loads                  | Weld: tube separates | Rubber bushing wears out |

Figure 1. B10 life. Dot: best estimate. Left end of bar: 90% lower bound.

(picture: B10 life and lower bound for both rods against 60,000 miles)

**How sure we are.** The rig data put about 72% confidence on TR-4410N's B10 being under 60,000 miles, and about 87% on it being shorter than TR-4410's. The best estimate is 0.62 of TR-4410's life, with a 90% range of about 0.3 to 1.2. The method itself checks out: for TR-4410 it predicts 13.5 bushing failures among Harpeth's 88 rods, and they have had 13. The weakest point is the weld at light loads. No rod was tested below 8,400 lbf, and that is where about 85% of the weld's life is used.

**N-07 stays in.** Leaving it out would raise the best estimate to 63,000 miles, but the lower bound would be 39,000, so the rod would still fall short.

#### Why the rig averages looked better than this

The July averages showed TR-4410N running 1.56 times as long as TR-4410. Corrected to the plan's definition of failure, the ratio is still about 1.56. The trouble is that it counts each rig load equally. The advantage is large at the heavy load, nearly gone at the light load, and Harpeth's trucks do most of their damage at loads lighter still.

Table 2. Average cycles to failure, by the plan's definition

| **Load, +/- lbf**                   | **TR-4410** | **TR-4410N** | **Ratio** | **What ended TR-4410N**                |
|-------------------------------------|-------------|--------------|-----------|----------------------------------------|
| 18,000 (level A)                    | 26,800      | 50,000       | 1.86      | Bushing 5, weld 1                      |
| 12,500 (level B)                    | 158,600     | 266,700      | 1.68      | Bushing 4, weld 1, one fixture failure |
| 9,000 (level C)                     | 691,000     | 793,000      | 1.15      | Weld 5                                 |
| 6,000 (from the curves, not tested) | 4.7 million | 2.9 million  | 0.62      | Weld expected                          |

TR-4410N has two parts that wear. Its bushing is better than TR-4410's at every load. Its weld is better only at the heavier loads, because weld life changes less with load than rubber life does. Below about 8,150 lbf the weld makes TR-4410N the shorter lived rod (Figure 2).

Figure 2. Top: cycles to failure against load. Bottom: where each rod's life is used on unit 2614.

(picture: Life curves crossing near 8,150 lbf, and share of life used by load)

The way it fails matters too. TR-4410 wears out its rubber, and Harpeth's shop hears a clunk or sees the axle walk. Ten of the 17 TR-4410N rods ended on the rig with the tube separated at a weld. In three of the five at the light load (N-07, N-10 and N-16) the rod still had over 90% of its stiffness 10,000 cycles before it broke, so a driver may get little warning.

#### From the rig to miles

1.  **Rig life.** Each rod's life is the earlier of 25% stiffness loss or fracture, as the plan says. The bushing and the weld were fitted separately, so a rod stopped by its bushing still counts as a weld that had survived to that point.

2.  **Road loads.** The three road runs were corrected, converted to lbf and counted as load cycles per mile for residential, transfer and landfill running.

3.  **Fleet.** Each truck's last twelve months of zone miles set its mix. The trucks were ranked by how fast they use up rod life. Unit 2614 ranks 4th of 44 for both rods, so it is harder on rods than 40 other trucks.

Table 3. What uses up the rod on unit 2614

| **Running**            | **Share of miles** | **Share of TR-4410 life used** | **Share of TR-4410N weld life used** |
|------------------------|--------------------|--------------------------------|--------------------------------------|
| Residential collection | 61.8%              | 44%                            | 59%                                  |
| Highway transfer       | 33.5%              | under 1%                       | 1%                                   |
| Landfill               | 4.7%               | 56%                            | 40%                                  |

Unit 2614 is not an extreme case. TR-4410N's B10 is below 60,000 miles on 26 of the 44 trucks and its middle value is 58,000. TR-4410's is above 60,000 on all 44, and its middle value is 99,000. If all 88 positions were run to 60,000 miles, we would expect about 10 failed rods with TR-4410N and between 1 and 2 with TR-4410.

#### Check against Harpeth's own rods

Scott Russell's list covers 88 first rods, all TR-4410. Thirteen were replaced for a bad bushing. The other 75 had not failed and count as survivors: 59 still in service, eight changed only because the rod on the other side was bad, six from collision repairs and two from a suspension rebuild. Averaging the removed rods alone would mislead, because most rods are still running.

Figure 3. TR-4410 on Harpeth's trucks: what we predicted and what happened.

(picture: Predicted and actual share of Harpeth rods failed against miles)

Given each rod's mileage and truck, the rig-based curve predicts 13.5 failures against 13 found. Harpeth's B10 across the whole fleet comes to 96,000 miles against our 95,000. Put as miles, Harpeth's lives are 1.01 times ours, with a 90% range of 0.90 to 1.15. If Harpeth's shop lets a bushing go further than our 25% limit before changing it, their lives run about 12% shorter than ours. Two rods failed near 41,000 miles (units 2715 and 2829), where we would expect fewer than one, so some rods fail earlier than the rig suggests.

This check supports the road loads, the mileage and the method, which both rods share. It cannot test the TR-4410N weld, because Harpeth has never run one. It also helps TR-4410: the rig alone gives it a lower bound of 57,000 miles, and adding Harpeth's rods raises that to 69,000.

#### N-07

Wei Lucas asks us to drop N-07 as a one-off weld defect. He is right about the defect: the lab found 0.9 mm of missing root fusion against a drawing limit of 0.5 mm. It stays in, for these reasons:

- By his own account all 17 rods were taken at random from the first production lot, on the production cell with the released weld program, and nothing has changed since. N-07 is therefore a fair sample of what Harpeth would receive.

- B10 is about the weakest tenth of rods. One weak rod in 17 is what it is meant to count.

- It is not the only weld to fail. All five rods at the light load broke at a weld, two of them with full root fusion.

N-11 is a different case. The rig's clevis bolt sheared and the rod was sound, so it counts as a survivor to 174,857 cycles.

#### How far the answer moves

Table 4. B10 on unit 2614 with one thing changed at a time, miles

| **Change**                                                               | **TR-4410N**     | **TR-4410** |
|--------------------------------------------------------------------------|------------------|-------------|
| **As reported**                                                          | **49,000**       | **78,000**  |
| N-07 left out (lower bound 39,000)                                       | 63,000           | 78,000      |
| Weld curve at the usual slope for welded steel (3.0, our data give 3.15) | 43,000           | 78,000      |
| Weld curve flattens at light loads, two common allowances                | 51,000 to 56,000 | 78,000      |
| All road loads 10% higher                                                | 36,000           | 50,000      |
| All road loads 10% lower                                                 | 68,000           | 128,000     |

The lower bounds cover scatter between rods only. Errors in road load would move both rods the same way, and the Harpeth check argues against an error as big as 10%. The limits to keep in mind are these:

- Road loads come from one truck (unit 2611) at 57,400 lb, about two-thirds of a packer load, and from short runs: 1.7 miles residential, 11.3 transfer and 2.2 landfill.

- Last year's zone mix is taken to stand for each truck's whole life.

- The weld curve is carried in a straight line below the lightest rig load.

#### Corrections made to the records

Table 5. What was wrong in the data and what was done

| **Record**            | **Finding**                                                                                                         | **What was done**                                                         | **Effect**                          |
|-----------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|-------------------------------------|
| Rig, station 3        | Load cell read 7% high when checked June 29. Rig stiffness shows it began June 8, after the station went hard over. | True load for C-09, N-11, N-14 and N-16 taken as 6.5% below the set load. | Lowers both B10s 5%                 |
| Rig log               | Shutdown came 10% to 34% after the plan's failure point on rods stopped by the displacement limit.                  | Life read from the stiffness record.                                      | Shorter lives                       |
| Road run 08, landfill | Second conditioner read 10% low against the calibration shunt.                                                      | Loads scaled up by 1.11.                                                  | TR-4410 down 22%, TR-4410N down 11% |
| Road runs 03 and 08   | 34 one-sample electrical spikes, up to 4.6 mV/V.                                                                    | Removed. Left in, they would use up most of the life.                     | Large                               |
| Road run 03           | Zero drifted about 530 lbf.                                                                                         | Drift taken out.                                                          | None                                |

The workbook holds the result for every rod and the working from road data to miles.

#### Note for Scott Russell

Grace's line, "lab tested to last half again as long as the rod you run today, with better than 60,000 miles in hand," should not go out. The first half is true only of the rig averages. On Harpeth's trucks we expect about six-tenths of the life, and 60,000 miles has not been shown. This can replace it, once Bruce has made his decision:

> Scott, thank you for the rod history. It matched our test results closely: for the rods you run now we predicted 13 or 14 bushing failures by this point, and you have had 13. The new rod, TR-4410N, did not reach the 60,000-mile life we require of it. On one of your harder-working trucks we would expect one new rod in ten to fail by about 49,000 miles, against about 78,000 for your current rod, so it is not the good news I told you to expect.

## TR-4410N\_life\_workbook.xlsx

[Open the file](output/TR-4410N_life_workbook.xlsx) · Excel workbook, 116 KB

**Sheet: Summary**

| TR-4410N torque rod: life in miles on Harpeth Valley trucks |   |   |   |   |
|---|---|---|---|---|
| Job TP-4410-26. Every figure in black is a live formula. Blue figures are source records, fitted values (checked on sheet Fit check) or fixed results. |   |   |   |   |
| B10 is the mileage by which 10% of rods have failed. Lower bounds are 90% confidence, one-sided, as TP-4410-26 3.1 asks. |   |   |   |   |
| On the 90th percentile truck | TR-4410N | TR-4410 | TR-4410N / TR-4410 | Note |
| Truck (unit) | 2614 | 2614 |   | Harder on rods than 40 of the 44 trucks. Same truck for both rods. |
| B10, best estimate (mi) | 48762.4 | 78293.6 | 0.6228 | Rig curves with road data from unit 2611. |
| B10, 90% lower bound (mi) | 27181.7 | 57395.8 |   | Covers scatter between rods only. Road load and mileage uncertainty is judged from the Harpeth rods. |
| Requirement (mi) | 60000 | 60000 |   | TP-4410-26 3.1: B10 at 90% confidence. It applies to TR-4410N. TR-4410 is shown for comparison. |
| Requirement shown? | No | No, on the rig alone |   | With the 88 Harpeth rods added, the TR-4410 bound is 69,109 mi (sheet Harpeth rods). |
| Confidence that B10 is at least 60,000 mi | 0.2766 | 0.8685 |   | Likelihood ratio, rig scatter only. |
| Half-life, best estimate (mi) | 84034.7 | 126618 | 0.6637 | Half the rods failed. |
| Rods failed by 60,000 mi, best estimate | 0.1942 | 0.0365 |   |   |
| Confidence that TR-4410N has the lower B10 | 0.869 |   |   | 2,000 simulated repeats of the rig program from the fitted curves. 90% range of the ratio 0.27 to 1.20. |
| Across the 44 trucks | TR-4410N | TR-4410 | Ratio | Note |
| Median truck B10 (mi) | 57926 | 98642.9 | 0.5872 |   |
| Trucks with B10 below 60,000 mi | 26 | 0 |   |   |
| Check against Harpeth's TR-4410 rods | Value |   |   | Note |
| Bushing failures expected from the rig curve | 13.4543 |   |   | 88 first rods at their own mileage and zone mix |
| Bushing failures found | 13 |   |   |   |
| Harpeth life / rig-based life | 1.0088 |   |   | 90% range 0.90 to 1.15 |
| Working order, road data to miles |   |   |   |   |
| Specimens, Stiffness, Station 3 | Rig life of each rod to the plan's failure definition, at its true load |   |   |   |
| Life curves, Fit check | Load against life for each part of the rod, with a live likelihood check |   |   |   |
| Road runs, Rainflow, Rainflow code | Road signal corrected, converted to lbf, counted |   |   |   |
| Damage per mile | Counts and life curves joined |   |   |   |
| Zone miles, Fleet | Each truck's running mix, its life for each rod, and the 90th percentile truck |   |   |   |
| Harpeth rods | Prediction against field history |   |   |   |
| N-07 and what-ifs, July averages | Tests of the answer |   |   |   |
| Assumptions |   |   |   |   |
| Damage adds linearly (Miner's rule) and cycles are counted by range. Mean load is small in the big cycles, about 500 lbf or less. |   |   |   |   |
| The life curves run straight below the lowest rig load (8,411 lbf true). No rod was tested there. |   |   |   |   |
| Runs 03, 05 and 08 on unit 2611 at 57,400 lb, about two-thirds packer load, stand for all residential, transfer and landfill miles. |   |   |   |   |
| Odometer at removal is the mileage on the first rod. Last year's zone mix stands for each truck's whole life. |   |   |   |   |

**Sheet: Specimens**

| Result for every rig specimen |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Failure per TP-4410-26 section 4: first of 25% stiffness loss from 5,000 cycles, or fracture. Cycles at shutdown are later than failure for every rod the displacement limit stopped. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bushing cycles and weld cycles: how far each part had run when it failed, or had survived when the rod came off. "Failed" = 1, "had not failed" = 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Miles on truck 2614: cycles turned into miles with the fitted curve for that part. Rod miles is the lower of the two. "At least" means that part had not failed when the rod came off. N-11 and the rods stopped by a worn bushing therefore give a floor for the weld. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Specimen | Part | Level | Station | Start | Load set (+/- lbf) | True load (+/- lbf) | Cycles at shutdown | Stiffness at 5,000 cycles (lbf/in) | Cycles at 25% stiffness loss | Rod life (cycles) | Failed? | What ended its life under the plan | Bushing cycles | Bushing failed | Weld cycles |
| C-01 | TR-4410 | A | 1 | 2026-06-01 07:00 | 18000 | 18000 | 39150 | 89390.1 | 34761.3 | 34761.3 | Yes | Bushing | 34761.3 | 1 |   |
| C-02 | TR-4410 | B | 3 | 2026-06-01 19:00 | 12500 | 12500 | 88765 | 94650.8 | 77611.9 | 77611.9 | Yes | Bushing | 77611.9 | 1 |   |
| C-03 | TR-4410 | A | 2 | 2026-06-02 17:05 | 18000 | 18000 | 21564 | 91717.3 | 19540.9 | 19540.9 | Yes | Bushing | 19540.9 | 1 |   |
| C-04 | TR-4410 | C | 2 | 2026-06-03 08:12 | 9000 | 9000 | 841306 | 98096 | 738366 | 738366 | Yes | Bushing | 738366 | 1 |   |
| C-05 | TR-4410 | A | 1 | 2026-06-03 09:02 | 18000 | 18000 | 29421 | 88543.5 | 26490.3 | 26490.3 | Yes | Bushing | 26490.3 | 1 |   |
| C-06 | TR-4410 | B | 1 | 2026-06-04 02:36 | 12500 | 12500 | 220691 | 92479.8 | 192493 | 192493 | Yes | Bushing | 192493 | 1 |   |
| C-07 | TR-4410 | B | 4 | 2026-06-06 17:49 | 12500 | 12500 | 135237 | 93880.7 | 118593 | 118593 | Yes | Bushing | 118593 | 1 |   |
| C-08 | TR-4410 | A | 2 | 2026-06-08 01:18 | 18000 | 18000 | 20392 | 90045 | 18493.6 | 18493.6 | Yes | Bushing | 18493.6 | 1 |   |
| C-09 | TR-4410 | C | 3 | 2026-06-08 08:10 | 9000 | 8411.22 | 501879 | 102988 | 439386 | 439386 | Yes | Bushing | 439386 | 1 |   |
| C-10 | TR-4410 | A | 2 | 2026-06-08 16:02 | 18000 | 18000 | 35991 | 87710.3 | 32132 | 32132 | Yes | Bushing | 32132 | 1 |   |
| C-11 | TR-4410 | B | 2 | 2026-06-09 11:38 | 12500 | 12500 | 211628 | 92360.1 | 185872 | 185872 | Yes | Bushing | 185872 | 1 |   |
| C-12 | TR-4410 | B | 4 | 2026-06-12 07:29 | 12500 | 12500 | 162200 | 93878 | 142511 | 142511 | Yes | Bushing | 142511 | 1 |   |
| C-13 | TR-4410 | C | 2 | 2026-06-13 01:56 | 9000 | 9000 | 1061473 | 94322.3 | 926519 | 926519 | Yes | Bushing | 926519 | 1 |   |
| C-14 | TR-4410 | A | 4 | 2026-06-14 01:31 | 18000 | 18000 | 32985 | 90286.3 | 29571.7 | 29571.7 | Yes | Bushing | 29571.7 | 1 |   |
| C-15 | TR-4410 | C | 4 | 2026-06-15 22:49 | 9000 | 9000 | 848538 | 96307.9 | 745993 | 745993 | Yes | Bushing | 745993 | 1 |   |
| C-16 | TR-4410 | B | 2 | 2026-06-18 22:26 | 12500 | 12500 | 266216 | 92089.8 | 234452 | 234452 | Yes | Bushing | 234452 | 1 |   |
| C-17 | TR-4410 | C | 4 | 2026-06-20 16:49 | 9000 | 9000 | 685591 | 97838.1 | 605068 | 605068 | Yes | Bushing | 605068 | 1 |   |
| N-01 | TR-4410N | A | 2 | 2026-06-01 14:12 | 18000 | 18000 | 59460 | 91710.9 | 47448.5 | 47448.5 | Yes | Bushing | 47448.5 | 1 | 59460 |
| N-02 | TR-4410N | B | 4 | 2026-06-02 02:12 | 12500 | 12500 | 178710 | 94070.7 | 133131 | 133131 | Yes | Bushing | 133131 | 1 | 178710 |
| N-03 | TR-4410N | A | 1 | 2026-06-02 03:34 | 18000 | 18000 | 67715 | 89148.7 | 52476.9 | 52476.9 | Yes | Bushing | 52476.9 | 1 | 67715 |
| N-04 | TR-4410N | C | 3 | 2026-06-02 21:48 | 9000 | 9000 | 791606 | 95805.9 | 786937 | 786937 | Yes | Weld | 780000 | 0 | 786937 |
| N-05 | TR-4410N | B | 4 | 2026-06-03 23:39 | 12500 | 12500 | 152143 | 98545 | 114308 | 114308 | Yes | Bushing | 114308 | 1 | 152143 |
| N-06 | TR-4410N | A | 4 | 2026-06-05 15:37 | 18000 | 18000 | 57235 | 92135.9 | 43947.8 | 43947.8 | Yes | Bushing | 43947.8 | 1 | 57235 |
| N-07 | TR-4410N | C | 1 | 2026-06-06 08:46 | 9000 | 9000 | 355527 | 96227.3 | not reached | 355527 | Yes | Weld | 355527 | 0 | 355527 |
| N-08 | TR-4410N | A | 3 | 2026-06-07 08:43 | 18000 | 18000 | 48396 | 91890.8 | not reached | 48396 | Yes | Weld | 48396 | 0 | 48396 |
| N-09 | TR-4410N | B | 4 | 2026-06-08 06:16 | 12500 | 12500 | 428186 | 95304.4 | 420741 | 420741 | Yes | Bushing | 420741 | 1 | 428186 |
| N-10 | TR-4410N | C | 1 | 2026-06-08 13:24 | 9000 | 9000 | 667731 | 96504.8 | not reached | 667731 | Yes | Weld | 667731 | 0 | 667731 |
| N-11 | TR-4410N | B | 3 | 2026-06-11 07:02 | 12500 | 11682.2 | 174857 | 101516 | not reached | 174857 | No | Did not fail, rig fixture broke | 174857 | 0 | 174857 |
| N-12 | TR-4410N | A | 2 | 2026-06-11 15:56 | 18000 | 18000 | 82296 | 92448.6 | 62955 | 62955 | Yes | Bushing | 62955 | 1 | 82296 |
| N-13 | TR-4410N | C | 1 | 2026-06-12 08:54 | 9000 | 9000 | 1208593 | 98736.4 | 1,196,953.68 | 1,196,953.68 | Yes | Weld | 1190000 | 0 | 1,196,953.68 |
| N-14 | TR-4410N | B | 3 | 2026-06-13 03:42 | 12500 | 11682.2 | 416995 | 103344 | 412108 | 412108 | Yes | Bushing | 412108 | 1 | 416995 |
| N-15 | TR-4410N | A | 4 | 2026-06-14 20:11 | 18000 | 18000 | 58640 | 89037.1 | 44826.7 | 44826.7 | Yes | Bushing | 44826.7 | 1 | 58640 |
| N-16 | TR-4410N | C | 3 | 2026-06-17 02:35 | 9000 | 8411.22 | 959881 | 104455 | not reached | 959881 | Yes | Weld | 959881 | 0 | 959881 |
| N-17 | TR-4410N | B | 1 | 2026-06-18 23:42 | 12500 | 12500 | 253452 | 97067.3 | not reached | 253452 | Yes | Weld | 253452 | 0 | 253452 |

… (more columns in the original file)

**Sheet: Stiffness**

| Cycles at 25% stiffness loss, from rig\_history.csv |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stiffness = (peak - valley load) / (max - min displacement). Crossing is interpolated between the last record above 75% of the 5,000-cycle value and the first record at or below it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load cell gain cancels in the ratio, so the station 3 error does not move these cycle counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Specimen | 5,000 cycles: peak lbf | valley lbf | disp max in | disp min in | Stiffness at 5,000 (lbf/in) | Record before: cycle | peak lbf | valley lbf | disp max in | disp min in | Stiffness / 5,000 value | Record after: cycle | peak lbf | valley lbf | disp max in |
| C-01 | 17907 | -18001 | 0.2054 | -0.1963 | 89390.1 | 34750 | 17995 | -17909 | 0.2702 | -0.2651 | 0.7503 | 35000 | 17981 | -17913 | 0.2737 |
| C-02 | 12557 | -12516 | 0.1364 | -0.1285 | 94650.8 | 76000 | 12527 | -12441 | 0.1742 | -0.1651 | 0.7775 | 78000 | 12499 | -12550 | 0.1822 |
| C-03 | 18036 | -17908 | 0.2011 | -0.1908 | 91717.3 | 19500 | 17850 | -17947 | 0.2637 | -0.255 | 0.7525 | 19750 | 17957 | -17870 | 0.2695 |
| C-04 | 9000 | -8981 | 0.0954 | -0.0879 | 98096 | 730000 | 9019 | -9056 | 0.1256 | -0.1179 | 0.7567 | 740000 | 9015 | -8986 | 0.1265 |
| C-05 | 18054 | -18116 | 0.2075 | -0.201 | 88543.5 | 26250 | 18007 | -17875 | 0.2701 | -0.2628 | 0.7605 | 26500 | 17999 | -17947 | 0.2753 |
| C-06 | 12545 | -12591 | 0.1397 | -0.1321 | 92479.8 | 192000 | 12538 | -12579 | 0.1845 | -0.1769 | 0.7515 | 194000 | 12579 | -12499 | 0.186 |
| C-07 | 12438 | -12431 | 0.1374 | -0.1275 | 93880.7 | 118000 | 12494 | -12448 | 0.1804 | -0.1716 | 0.7548 | 120000 | 12517 | -12504 | 0.184 |
| C-08 | 18088 | -17921 | 0.2052 | -0.1947 | 90045 | 18250 | 18039 | -17974 | 0.2676 | -0.2558 | 0.7641 | 18500 | 18053 | -17945 | 0.2714 |
| C-09 | 9058 | -9037 | 0.0913 | -0.0844 | 102988 | 430000 | 9037 | -9001 | 0.1167 | -0.1096 | 0.774 | 440000 | 8937 | -9038 | 0.1212 |
| C-10 | 18066 | -17904 | 0.2097 | -0.2004 | 87710.3 | 32000 | 17978 | -17988 | 0.276 | -0.2664 | 0.756 | 32250 | 17955 | -17908 | 0.278 |
| C-11 | 12450 | -12478 | 0.1382 | -0.1317 | 92360.1 | 184000 | 12571 | -12493 | 0.1833 | -0.1746 | 0.7582 | 186000 | 12501 | -12556 | 0.1858 |
| C-12 | 12457 | -12477 | 0.1363 | -0.1293 | 93878 | 142000 | 12533 | -12567 | 0.1827 | -0.1724 | 0.7529 | 144000 | 12650 | -12533 | 0.185 |
| C-13 | 9045 | -8980 | 0.0996 | -0.0915 | 94322.3 | 920000 | 8937 | -8951 | 0.1295 | -0.1207 | 0.758 | 930000 | 8982 | -9039 | 0.1321 |
| C-14 | 18051 | -17901 | 0.2021 | -0.1961 | 90286.3 | 29500 | 17957 | -18125 | 0.2692 | -0.2613 | 0.7533 | 29750 | 18058 | -17964 | 0.2728 |
| C-15 | 9053 | -9024 | 0.0979 | -0.0898 | 96307.9 | 740000 | 8951 | -8944 | 0.1272 | -0.1184 | 0.7566 | 750000 | 8968 | -8977 | 0.1287 |
| C-16 | 12498 | -12532 | 0.1406 | -0.1312 | 92089.8 | 234000 | 12508 | -12613 | 0.1843 | -0.1777 | 0.7536 | 236000 | 12522 | -12543 | 0.1891 |
| C-17 | 8989 | -9023 | 0.0962 | -0.0879 | 97838.1 | 600000 | 8945 | -8969 | 0.1261 | -0.1168 | 0.7538 | 610000 | 8995 | -8989 | 0.1279 |
| N-01 | 17919 | -18050 | 0.1998 | -0.1924 | 91710.9 | 47250 | 17838 | -18031 | 0.2594 | -0.2532 | 0.763 | 47500 | 17985 | -18046 | 0.267 |
| N-02 | 12510 | -12494 | 0.1355 | -0.1303 | 94070.7 | 132000 | 12552 | -12474 | 0.1794 | -0.1724 | 0.7562 | 134000 | 12433 | -12454 | 0.1815 |
| N-03 | 17866 | -18159 | 0.2058 | -0.1983 | 89148.7 | 52250 | 18148 | -18104 | 0.2737 | -0.2641 | 0.7561 | 52500 | 18124 | -17871 | 0.2743 |
| N-04 | 9014 | -9055 | 0.0982 | -0.0904 | 95805.9 | 780000 | 8967 | -8975 | 0.1204 | -0.1115 | 0.8076 | 790000 | 8942 | -8989 | 0.1328 |
| N-05 | 12571 | -12489 | 0.1304 | -0.1239 | 98545 | 114000 | 12479 | -12535 | 0.1721 | -0.1658 | 0.7512 | 116000 | 12522 | -12524 | 0.1748 |
| N-06 | 17929 | -18133 | 0.1991 | -0.1923 | 92135.9 | 43750 | 17982 | -17964 | 0.2624 | -0.2537 | 0.7559 | 44000 | 18077 | -18043 | 0.266 |
| N-07 | 8998 | -9035 | 0.0977 | -0.0897 | 96227.3 |   |   |   |   |   |   |   |   |   |   |
| N-08 | 18076 | -17936 | 0.1989 | -0.193 | 91890.8 |   |   |   |   |   |   |   |   |   |   |
| N-09 | 12498 | -12548 | 0.1351 | -0.1277 | 95304.4 | 420000 | 12525 | -12548 | 0.1785 | -0.1711 | 0.7525 | 422000 | 12484 | -12433 | 0.1791 |
| N-10 | 9026 | -9059 | 0.0972 | -0.0902 | 96504.8 |   |   |   |   |   |   |   |   |   |   |
| N-11 | 12410 | -12360 | 0.1268 | -0.1172 | 101516 |   |   |   |   |   |   |   |   |   |   |
| N-12 | 17969 | -18012 | 0.199 | -0.1902 | 92448.6 | 62750 | 17964 | -17898 | 0.2619 | -0.2526 | 0.754 | 63000 | 18024 | -17913 | 0.2641 |
| N-13 | 9094 | -9034 | 0.0953 | -0.0883 | 98736.4 | 1190000 | 8929 | -8976 | 0.1213 | -0.1146 | 0.7687 | 1200000 | 8978 | -9025 | 0.127 |
| N-14 | 12605 | -12518 | 0.1255 | -0.1176 | 103344 | 412000 | 12496 | -12547 | 0.1656 | -0.1571 | 0.7509 | 414000 | 12525 | -12549 | 0.1689 |
| N-15 | 17884 | -18087 | 0.2059 | -0.1981 | 89037.1 | 44750 | 17950 | -17952 | 0.2718 | -0.2637 | 0.753 | 45000 | 18031 | -18029 | 0.2757 |
| N-16 | 9026 | -9003 | 0.0896 | -0.083 | 104455 |   |   |   |   |   |   |   |   |   |   |
| N-17 | 12498 | -12458 | 0.1328 | -0.1243 | 97067.3 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Station 3**

| Load cell LC-B3 read 7% high from June 8 |   |   |   |   |   |
|---|---|---|---|---|---|
| As found June 29 the cell read about 7% high at every point. In load control the rod therefore saw the command divided by 1.07. |   |   |   |   |   |
| Start date: the station went hard over on June 8 at the first start of C-09. Rig stiffness at 5,000 cycles steps up at that rod and stays up; the three earlier station 3 rods read normal. |   |   |   |   |   |
| Applied (lbf) | As found, indicated | Ratio |   |   |   |
| 5000 | 5351 | 1.0702 |   |   |   |
| 10000 | 10706 | 1.0706 |   |   |   |
| 15000 | 16083 | 1.0722 |   |   |   |
| 20000 | 21376 | 1.0688 |   |   |   |
| -5000 | -5350 | 1.07 |   |   |   |
| -10000 | -10692 | 1.0692 |   |   |   |
| -15000 | -16051 | 1.0701 |   |   |   |
| -20000 | -21392 | 1.0696 |   |   |   |
| Mean ratio used |   | 1.07 |   |   |   |
| Stations 1, 2 and 4 were within 0.5% on January 12 and June 29, and station 3 was within 0.2% on January 12. No correction. |   |   |   |   |   |
| Stiffness at 5,000 cycles as indicated (lbf/in), station 3 rods against the other stations |   |   |   |   |   |
| Station 3 rod | Start | Indicated stiffness | Mean of same part and level on stations 1, 2, 4 | Ratio | Reads high? |
| C-02 | 2026-06-01 19:00 | 94650.8 | 92937.7 | 1.0184 | No |
| N-04 | 2026-06-02 21:48 | 95805.9 | 97156.2 | 0.9861 | No |
| N-08 | 2026-06-07 08:43 | 91890.8 | 90896.3 | 1.0109 | No |
| C-09 | 2026-06-08 08:10 | 102988 | 96641.1 | 1.0657 | Yes |
| N-11 | 2026-06-11 07:02 | 101516 | 96246.9 | 1.0548 | Yes |
| N-14 | 2026-06-13 03:42 | 103344 | 96246.9 | 1.0737 | Yes |
| N-16 | 2026-06-17 02:35 | 104455 | 97156.2 | 1.0751 | Yes |

**Sheet: Life curves**

| Fitted life curves |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Model: cycles N at load amplitude S (lbf). Characteristic life = exp(a) x (S/10,000)^-m. Weibull scatter about it with shape b. Maximum likelihood, parts that had not failed counted as survivors. |   |   |   |   |   |   |   |   |   |   |
| Bushing and weld are fitted separately because they wear at different rates with load. A rod fails when the first of them does. |   |   |   |   |   |   |   |   |   |   |
| Bound rows: the parameter set with the lowest B10 on truck 2614 that the data still allow at 90% one-sided confidence (likelihood ratio). |   |   |   |   |   |   |   |   |   |   |
| Curve | a | m | b (shape) | Rods | Failures | Used for | Characteristic cycles at 18,000 lbf | at 12,500 lbf | at 9,000 lbf | at 5,000 lbf |
| TR-4410 bushing, best fit | 13.0702 | 4.6953 | 3.9189 | 17 | 17 | TR-4410 best estimate | 30041.3 | 166448 | 778294 | 12,294,855.45 |
| TR-4410N bushing, best fit | 13.8442 | 5.0428 | 3.8386 | 17 | 9 | TR-4410N best estimate | 53110.5 | 334019 | 1,750,714.70 | 33,923,811.31 |
| TR-4410N weld, best fit | 13.3852 | 3.1547 | 3.4589 | 17 | 10 | TR-4410N best estimate | 101812 | 321651 | 906690 | 5,791,184.13 |
| TR-4410 bushing, 90% bound | 12.9713 | 4.4553 | 3.2311 | 17 | 17 | TR-4410 lower bound | 31337.7 | 159080 | 687444 | 9,430,728.16 |
| TR-4410N weld, 90% bound | 13.3025 | 2.6176 | 2.7624 | 17 | 10 | TR-4410N lower bound | 128530 | 333835 | 788817 | 3,674,281.91 |
| TR-4410N weld without N-07, best fit | 13.4445 | 3.3442 | 4.0761 | 16 | 9 | N-07 comparison only | 96644.5 | 327172 | 981491 | 7,007,650.42 |
| TR-4410N weld without N-07, 90% bound | 13.359 | 2.8794 | 3.2529 | 16 | 9 | N-07 comparison only | 116600 | 333186 | 857992 | 4,661,377.06 |
| Load amplitude where the TR-4410 bushing and TR-4410N weld curves cross (lbf) | 8150.75 |   |   |   |   |   |   |   |   |   |
| Above this load TR-4410N lasts longer. Below it TR-4410 does. Best-fit curves. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fit check**

| Likelihood check of the fitted curves |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each cell is one rod's log-likelihood: failed x (ln b + z) - exp(z), with z = b x (ln N - a + m ln(S/10,000)). Use Solver on the parameters in Life curves to confirm that the sums are at their maximum. |   |   |   |   |   |   |   |
| The drop from best fit to bound should be 0.821 (half of chi-square 1.642, one degree of freedom, 90% one-sided). |   |   |   |   |   |   |   |
| Specimen | TR-4410 bushing, best fit | TR-4410 bushing, bound | TR-4410N bushing, best fit | TR-4410N weld, best fit | TR-4410N weld, bound | TR-4410N weld without N-07, best fit | TR-4410N weld without N-07, bound |
| C-01 | 0.1661 | 0.1099 |   |   |   |   |   |
| C-02 | -1.6744 | -1.2445 |   |   |   |   |   |
| C-03 | -0.5049 | -0.5707 |   |   |   |   |   |
| C-04 | 0.3459 | 0.144 |   |   |   |   |   |
| C-05 | 0.262 | 0.0488 |   |   |   |   |   |
| C-06 | 0.1678 | -0.0627 |   |   |   |   |   |
| C-07 | -0.2275 | -0.1633 |   |   |   |   |   |
| C-08 | -0.6848 | -0.7132 |   |   |   |   |   |
| C-09 | -2.1503 | -1.3363 |   |   |   |   |   |
| C-10 | 0.3278 | 0.1694 |   |   |   |   |   |
| C-11 | 0.2572 | 0.0222 |   |   |   |   |   |
| C-12 | 0.2132 | 0.1165 |   |   |   |   |   |
| C-13 | 0.0688 | -0.4859 |   |   |   |   |   |
| C-14 | 0.3639 | 0.1563 |   |   |   |   |   |
| C-15 | 0.3527 | 0.1347 |   |   |   |   |   |
| C-16 | -1.1203 | -1.0754 |   |   |   |   |   |
| C-17 | 0.0063 | 0.0983 |   |   |   |   |   |
| N-01 |   |   | 0.2636 | -0.775 | -1.2322 | -0.7128 | -1.123 |
| N-02 |   |   | -2.2151 | -0.131 | -0.178 | -0.085 | -0.1318 |
| N-03 |   |   | 0.3441 | -0.244 | -0.1703 | -0.2346 | -0.1707 |
| N-04 |   |   | -0.0449 | 0.1383 | 0.0161 | 0.0983 | 0.1435 |
| N-05 |   |   | -2.7873 | -0.0751 | -0.1141 | -0.0441 | -0.0781 |
| N-06 |   |   | 0.1348 | -0.1364 | -0.107 | -0.1182 | -0.0988 |
| N-07 |   |   | -0.0022 | -2.0365 | -1.296 |   |   |
| N-08 |   |   | -0.6999 | -1.4078 | -1.7494 | -1.4736 | -1.7381 |
| N-09 |   |   | -0.1943 | -0.4595 | -0.2852 | -0.4926 | -0.2659 |
| N-10 |   |   | -0.0247 | -0.1643 | -0.0753 | -0.373 | -0.0784 |
| N-11 |   |   | -0.0225 | -0.058 | -0.1027 | -0.0309 | -0.0652 |
| N-12 |   |   | 0.077 | -0.479 | -0.2918 | -0.5194 | -0.3219 |
| N-13 |   |   | -0.2272 | -0.4118 | -0.9963 | -0.0315 | -0.691 |
| N-14 |   |   | 0.2373 | 0.2275 | 0.0079 | 0.4029 | 0.1748 |
| N-15 |   |   | 0.1726 | -0.1483 | -0.1144 | -0.1305 | -0.1069 |
| N-16 |   |   | -0.0269 | 0.1177 | 0.0147 | 0.029 | 0.1465 |
| N-17 |   |   | -0.3466 | -0.0219 | -0.2121 | 0.0113 | -0.121 |
| Sum | -3.8306 | -4.6518 | -5.3622 | -6.065 | -6.8861 | -3.7048 | -4.526 |
| Drop from best fit |   | 0.8212 |   |   | 0.8212 |   | 0.8212 |

**Sheet: Road runs**

| Road load runs on HVD unit 2611: corrections |   |   |   |   |
|---|---|---|---|---|
| Bridge sensitivity 9,850 lbf per mV/V, found with conditioner SC-03 (shunt step 1.250 mV/V). |   |   |   |   |
| Run 08 was taken on conditioner SC-07, shunt step 1.125 to 1.126 mV/V. Same shunt, smaller reading, so its output is scaled up by the ratio. |   |   |   |   |
| Item | Residential (run 03) | Transfer (run 05) | Landfill (run 08) | Note |
| Conditioner | SC-03 | SC-03 | SC-07 | Run sheet |
| Samples at 50 Hz | 90000 | 42000 | 54000 |   |
| Miles driven | 1.7485 | 11.284 | 2.1587 | Speed channel summed over time |
| Shunt before (mV/V) | 1.251 | 1.25 | 1.125 | Run sheet |
| Shunt after (mV/V) | 1.249 | 1.25 | 1.126 | Run sheet |
| Shunt at calibration (mV/V) | 1.25 | 1.25 | 1.25 | Rod bridge cal 3/30/26 |
| Scale factor | 1 | 1 | 1.1106 | Calibration shunt / run shunt. Runs 03 and 05 match the calibration, so 1. |
| Sensitivity (lbf per mV/V) | 9850 | 9850 | 9850 | Rod bridge cal |
| Load per mV/V used (lbf) | 9850 | 9850 | 10939.6 |   |
| Zero before (mV/V) | 0.012 | 0.015 | -0.021 | Run sheet |
| Zero after (mV/V) | 0.066 | 0.025 | -0.009 | Run sheet. Run 03 drifted about 530 lbf in the sun. Straight-line drift removed, no effect on life. |
| One-sample spikes removed | 4 | 0 | 30 | Single 0.02 s samples 1.1 mV/V or more off both neighbours. The next largest is below 0.2, so the cut is clear. |
| Largest raw reading (mV/V) | 3.1864 | 0.653 | 4.6373 | Bridge calibrated to about 2.03 mV/V |
| Highest load after correction (lbf) | 8034.77 | 6228.82 | 13976.5 | Tension |
| Lowest load after correction (lbf) | -6240.23 | -5146.12 | -14364.4 | Compression |
| Spikes removed, sample by sample |   |   |   |   |
| Run | Sample no. (first = 1) | Raw reading (mV/V) | Replaced with (mV/V) |   |
| 03 | 17959 | -2.4456 | 0.0084 |   |
| 03 | 34568 | -1.662 | 0.0465 |   |
| 03 | 53903 | -3.1864 | 0.0265 |   |
| 03 | 86253 | -1.1942 | 0.0888 |   |
| 08 | 1002 | -4.6373 | -0.1033 |   |
| 08 | 2792 | -1.4948 | -0.0819 |   |
| 08 | 2899 | -4.2615 | -0.2653 |   |
| 08 | 6392 | 1.3316 | -0.1095 |   |
| 08 | 8336 | 2.2195 | -0.4553 |   |
| 08 | 9783 | -1.2021 | 0.2185 |   |
| 08 | 9932 | 4.041 | -0.1089 |   |
| 08 | 13590 | -0.9114 | 0.3019 |   |
| 08 | 15408 | 3.5136 | 0.1046 |   |
| 08 | 17483 | 1.3958 | -0.0305 |   |
| 08 | 17599 | -3.5059 | -0.0236 |   |
| 08 | 19002 | -1.6995 | -0.0225 |   |
| 08 | 22199 | 2.3314 | -0.0152 |   |
| 08 | 25005 | 1.4553 | 0.0002 |   |
| 08 | 27723 | 4.022 | -0.0194 |   |
| 08 | 29011 | -1.2582 | -0.0141 |   |
| 08 | 31485 | 3.9165 | -0.0556 |   |
| 08 | 32113 | 1.0633 | -0.2409 |   |
| 08 | 32353 | -2.3582 | -0.099 |   |
| 08 | 37291 | 1.6809 | 0.0551 |   |
| 08 | 38415 | -3.9024 | 0.26 |   |
| 08 | 41452 | 1.187 | -0.165 |   |
| 08 | 41795 | 3.1719 | 0.0216 |   |
| 08 | 43240 | 1.0733 | -0.4018 |   |
| 08 | 44337 | -2.8006 | -0.0374 |   |
| 08 | 46335 | 0.8758 | -0.3475 |   |
| 08 | 47352 | 3.5875 | 0.4646 |   |
| 08 | 47925 | 1.537 | 0.0259 |   |
| 08 | 52542 | 3.3956 | -0.2641 |   |
| 08 | 52826 | 1.7289 | 0.1661 |   |

**Sheet: Rainflow**

| Rainflow counts, 100 lbf amplitude bins |   |   |   |   |   |
|---|---|---|---|---|---|
| Counted to ASTM E1049 5.4.4 after the corrections on Road runs. Code on sheet Rainflow code. Half cycles count 0.5. |   |   |   |   |   |
| Damage share columns: where the life of each rod is used on truck 2614. |   |   |   |   |   |
| Load amplitude, bin centre (lbf) | Residential cycles in run | Transfer cycles in run | Landfill cycles in run | TR-4410 damage share, truck 2614 | TR-4410N weld damage share, truck 2614 |
| 50 | 4009 | 1199 | 1749 | 0 | 0 |
| 150 | 1777 | 785 | 630.5 | 0 | 0.0002 |
| 250 | 1018 | 716 | 334.5 | 0 | 0.0005 |
| 350 | 480.5 | 612 | 258.5 | 0 | 0.0007 |
| 450 | 281.5 | 575 | 188 | 0 | 0.001 |
| 550 | 185 | 517 | 149.5 | 0 | 0.0013 |
| 650 | 93 | 472 | 141 | 0 | 0.0013 |
| 750 | 75.5 | 360 | 114.5 | 0.0001 | 0.0016 |
| 850 | 48 | 334.5 | 115.5 | 0.0001 | 0.0018 |
| 950 | 38 | 229 | 76 | 0.0001 | 0.0019 |
| 1050 | 26 | 144 | 78 | 0.0001 | 0.0018 |
| 1150 | 21 | 101 | 67.5 | 0.0001 | 0.0019 |
| 1250 | 11 | 66 | 83 | 0.0001 | 0.0016 |
| 1350 | 5 | 27 | 50.5 | 0.0001 | 0.001 |
| 1450 | 1 | 24 | 76 | 0.0001 | 0.0009 |
| 1550 | 1 | 17.5 | 58 | 0.0001 | 0.0009 |
| 1650 | 0 | 9 | 49 | 0.0001 | 0.0007 |
| 1750 | 0 | 7.5 | 46.5 | 0.0001 | 0.0007 |
| 1850 | 0 | 3 | 41 | 0.0001 | 0.0007 |
| 1950 | 0 | 9.5 | 34 | 0.0001 | 0.0008 |
| 2050 | 0 | 3 | 48 | 0.0002 | 0.0011 |
| 2150 | 1.5 | 3 | 53.5 | 0.0004 | 0.002 |
| 2250 | 0 | 2 | 46 | 0.0003 | 0.0014 |
| 2350 | 0 | 8 | 46 | 0.0004 | 0.0018 |
| 2450 | 0 | 3 | 28 | 0.0003 | 0.0012 |
| 2550 | 0 | 1 | 27 | 0.0003 | 0.0012 |
| 2650 | 0 | 2 | 26 | 0.0004 | 0.0014 |
| 2750 | 0 | 1 | 39.5 | 0.0006 | 0.0022 |
| 2850 | 0 | 0 | 32 | 0.0006 | 0.0019 |
| 2950 | 0 | 2 | 34 | 0.0008 | 0.0024 |
| 3050 | 0 | 0 | 34 | 0.0008 | 0.0025 |
| 3150 | 1 | 0 | 25 | 0.0012 | 0.0034 |
| 3250 | 1.5 | 0 | 31 | 0.0018 | 0.005 |
| 3350 | 1 | 0 | 25 | 0.0015 | 0.0041 |
| 3450 | 1 | 0 | 22.5 | 0.0017 | 0.0042 |
| 3550 | 1 | 0 | 19 | 0.0017 | 0.0042 |
| 3650 | 0 | 0 | 17.5 | 0.001 | 0.0023 |
| 3750 | 2 | 0 | 18 | 0.0032 | 0.0072 |
| 3850 | 4 | 0 | 15 | 0.0058 | 0.0123 |
| 3950 | 6 | 0 | 20 | 0.0095 | 0.0196 |
| 4050 | 5 | 0.5 | 19 | 0.0092 | 0.0182 |
| 4150 | 3 | 0 | 17 | 0.0067 | 0.0128 |
| 4250 | 3 | 0 | 8.5 | 0.0066 | 0.012 |
| 4350 | 1 | 0 | 24 | 0.0051 | 0.0091 |
| 4450 | 2 | 0 | 21.5 | 0.0077 | 0.0131 |
| 4550 | 7 | 0 | 13.5 | 0.0201 | 0.0332 |
| 4650 | 5 | 0 | 15.5 | 0.0169 | 0.027 |
| 4750 | 7 | 0 | 19 | 0.0256 | 0.0397 |
| 4850 | 9 | 0 | 12 | 0.0337 | 0.0505 |
| 4950 | 7 | 0 | 17 | 0.0307 | 0.0445 |
| 5050 | 4 | 0 | 16 | 0.0209 | 0.0294 |
| 5150 | 5 | 0 | 11 | 0.026 | 0.0356 |
| 5250 | 1.5 | 0 | 13 | 0.0115 | 0.0153 |
| 5350 | 1 | 0.5 | 8 | 0.0084 | 0.0108 |
| 5450 | 3 | 0 | 8 | 0.0209 | 0.0262 |
| 5550 | 1 | 0 | 10 | 0.0105 | 0.0128 |

… (95 more rows in the original file)

**Sheet: Damage per mile**

| Share of characteristic life used per mile, by kind of running |   |   |   |
|---|---|---|---|
| Sum over bins of counts x (S/10,000)^m / exp(a) / miles in the run (Miner's rule). |   |   |   |
| Curve | Residential | Transfer | Landfill |
| TR-4410 bushing, best fit | 0 | 0 | 0.0001 |
| TR-4410N bushing, best fit | 0 | 0 | 0 |
| TR-4410N weld, best fit | 0 | 0 | 0.0001 |
| TR-4410 bushing, 90% bound | 0 | 0 | 0.0001 |
| TR-4410N weld, 90% bound | 0 | 0 | 0.0001 |
| TR-4410N weld without N-07, best fit | 0 | 0 | 0.0001 |
| TR-4410N weld without N-07, 90% bound | 0 | 0 | 0.0001 |

**Sheet: Fleet**

| Life on each of the 44 Harpeth trucks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zone miles Aug 2025 to Jul 2026. Damage per mile = mix of the three kinds of running. Rank 1 is the truck hardest on the rod. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 90th percentile truck: rank 4 of 44, the first truck that uses rod life faster than at least 90% of the fleet (40 of 44). It is unit 2614 for both rods. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Residential mi | Transfer mi | Landfill mi | Total mi | Residential % | Transfer % | Landfill % | TR-4410 life used per mile | TR-4410N bushing life used per mile | TR-4410N weld life used per mile | TR-4410 B10 (mi) | TR-4410N B10 (mi) | TR-4410N / TR-4410 | Rank, TR-4410 | Rank, TR-4410N |
| 2112 | 11266.3 | 6539.5 | 535 | 18340.8 | 0.6143 | 0.3566 | 0.0292 | 0 | 0 | 0 | 99469.3 | 57735.7 | 0.5804 | 24 | 22 |
| 2130 | 10563.3 | 5323 | 467.6 | 16353.9 | 0.6459 | 0.3255 | 0.0286 | 0 | 0 | 0 | 97539.4 | 56107.3 | 0.5752 | 21 | 18 |
| 2148 | 4621.7 | 7219.3 | 848.4 | 12689.4 | 0.3642 | 0.5689 | 0.0669 | 0 | 0 | 0 | 73947.3 | 52048.8 | 0.7039 | 2 | 11 |
| 2163 | 6435.9 | 8692.7 | 255.7 | 15384.3 | 0.4183 | 0.565 | 0.0166 | 0 | 0 | 0 | 157043 | 88036.6 | 0.5606 | 42 | 43 |
| 2208 | 8358.6 | 6158.7 | 477 | 14994.3 | 0.5575 | 0.4107 | 0.0318 | 0 | 0 | 0 | 100599 | 59874.9 | 0.5952 | 26 | 26 |
| 2303 | 8696.8 | 8009.2 | 201.7 | 16907.7 | 0.5144 | 0.4737 | 0.0119 | 0 | 0 | 0 | 153280 | 80868.6 | 0.5276 | 41 | 41 |
| 2309 | 10412 | 5561.5 | 417.6 | 16391.1 | 0.6352 | 0.3393 | 0.0255 | 0 | 0 | 0 | 103293 | 58588.6 | 0.5672 | 29 | 24 |
| 2321 | 9848 | 5702.6 | 729.9 | 16280.5 | 0.6049 | 0.3503 | 0.0448 | 0 | 0 | 0 | 80957.6 | 50226.5 | 0.6204 | 6 | 7 |
| 2342 | 10020.2 | 6773.3 | 811.9 | 17605.4 | 0.5692 | 0.3847 | 0.0461 | 0 | 0 | 0 | 81808.9 | 51402.9 | 0.6283 | 7 | 8 |
| 2351 | 10515.9 | 4508.5 | 432.6 | 15457 | 0.6803 | 0.2917 | 0.028 | 0 | 0 | 0 | 95492.3 | 54425.7 | 0.5699 | 19 | 14 |
| 2384 | 7232.7 | 8165.5 | 814 | 16212.2 | 0.4461 | 0.5037 | 0.0502 | 0 | 0 | 0 | 85240.8 | 56089.4 | 0.658 | 12 | 17 |
| 2396 | 5475.2 | 7893.4 | 482 | 13850.6 | 0.3953 | 0.5699 | 0.0348 | 0 | 0 | 0 | 112036 | 70760.5 | 0.6316 | 32 | 38 |
| 2417 | 9967.1 | 4784.4 | 410.7 | 15162.2 | 0.6574 | 0.3155 | 0.0271 | 0 | 0 | 0 | 98747.1 | 56256.5 | 0.5697 | 23 | 19 |
| 2506 | 5323.1 | 7947.4 | 632.8 | 13903.3 | 0.3829 | 0.5716 | 0.0455 | 0 | 0 | 0 | 95752.3 | 63330.5 | 0.6614 | 20 | 31 |
| 2566 | 6962.6 | 5174.8 | 480.3 | 12617.7 | 0.5518 | 0.4101 | 0.0381 | 0 | 0 | 0 | 92241.4 | 56499.7 | 0.6125 | 16 | 20 |
| 2569 | 5749.4 | 7385.7 | 405.6 | 13540.7 | 0.4246 | 0.5454 | 0.03 | 0 | 0 | 0 | 118292 | 72281 | 0.611 | 36 | 39 |
| 2572 | 10327.6 | 3817.8 | 442.4 | 14587.8 | 0.708 | 0.2617 | 0.0303 | 0 | 0 | 0 | 90265 | 51773.3 | 0.5736 | 15 | 9 |
| 2581 | 9772 | 4362.2 | 422 | 14556.2 | 0.6713 | 0.2997 | 0.029 | 0 | 0 | 0 | 94847.8 | 54410 | 0.5737 | 17 | 13 |
| 2587 | 6360.9 | 9913.5 | 465.8 | 16740.2 | 0.38 | 0.5922 | 0.0278 | 0 | 0 | 0 | 129446 | 79327.2 | 0.6128 | 40 | 40 |
| 2590 | 5529.8 | 8610.4 | 787.2 | 14927.4 | 0.3704 | 0.5768 | 0.0527 | 0 | 0 | 0 | 87488.8 | 59413.9 | 0.6791 | 13 | 25 |
| 2599 | 10751.5 | 3951.3 | 397 | 15099.8 | 0.712 | 0.2617 | 0.0263 | 0 | 0 | 0 | 95226.7 | 53533.5 | 0.5622 | 18 | 12 |
| 2602 | 12380.7 | 5188.7 | 217.7 | 17787.1 | 0.696 | 0.2917 | 0.0122 | 0 | 0 | 0 | 121688 | 62920.7 | 0.5171 | 39 | 29 |
| 2611 | 6141.3 | 7212.9 | 736.5 | 14090.7 | 0.4358 | 0.5119 | 0.0523 | 0 | 0 | 0 | 83670.3 | 55565.6 | 0.6641 | 10 | 16 |
| 2614 | 10557.3 | 5734.5 | 800.5 | 17092.3 | 0.6177 | 0.3355 | 0.0468 | 0 | 0 | 0 | 78293.6 | 48762.4 | 0.6228 | 4 | 4 |
| 2626 | 10963.5 | 4117.2 | 794.2 | 15874.9 | 0.6906 | 0.2594 | 0.05 | 0 | 0 | 0 | 71839.9 | 44511.5 | 0.6196 | 1 | 1 |
| 2715 | 7170.8 | 7594 | 563.2 | 15328 | 0.4678 | 0.4954 | 0.0367 | 0 | 0 | 0 | 101228 | 63047.7 | 0.6228 | 27 | 30 |
| 2718 | 9636.4 | 4716.3 | 392.9 | 14745.6 | 0.6535 | 0.3198 | 0.0266 | 0 | 0 | 0 | 99753.7 | 56740.8 | 0.5688 | 25 | 21 |
| 2724 | 6403.4 | 7240.2 | 168.8 | 13812.4 | 0.4636 | 0.5242 | 0.0122 | 0 | 0 | 0 | 163714 | 87360.8 | 0.5336 | 43 | 42 |
| 2733 | 7585.3 | 6207 | 459.8 | 14252.1 | 0.5322 | 0.4355 | 0.0323 | 0 | 0 | 0 | 102246 | 61353.6 | 0.6001 | 28 | 28 |
| 2736 | 10192.1 | 4324 | 381.9 | 14898 | 0.6841 | 0.2902 | 0.0256 | 0 | 0 | 0 | 98538.6 | 55461.7 | 0.5628 | 22 | 15 |
| 2739 | 7137.2 | 9032.8 | 843.3 | 17013.3 | 0.4195 | 0.5309 | 0.0496 | 0 | 0 | 0 | 87777 | 58116.3 | 0.6621 | 14 | 23 |
| 2754 | 8477.3 | 3599.6 | 483 | 12559.9 | 0.6749 | 0.2866 | 0.0385 | 0 | 0 | 0 | 83218.9 | 49700 | 0.5972 | 9 | 5 |
| 2757 | 8294.3 | 4822 | 265.5 | 13381.8 | 0.6198 | 0.3603 | 0.0198 | 0 | 0 | 0 | 115158 | 63379 | 0.5504 | 33 | 32 |
| 2760 | 8906.7 | 6345.2 | 386.3 | 15638.2 | 0.5695 | 0.4058 | 0.0247 | 0 | 0 | 0 | 111507 | 63790.9 | 0.5721 | 31 | 33 |
| 2823 | 10669 | 5147.3 | 666.2 | 16482.5 | 0.6473 | 0.3123 | 0.0404 | 0 | 0 | 0 | 82887.3 | 50152.2 | 0.6051 | 8 | 6 |
| 2829 | 8012.5 | 8712.8 | 490.2 | 17215.5 | 0.4654 | 0.5061 | 0.0285 | 0 | 0 | 0 | 116300 | 69670.9 | 0.5991 | 35 | 36 |
| 2900 | 5917.1 | 9888.7 | 187.1 | 15992.9 | 0.37 | 0.6183 | 0.0117 | 0 | 0 | 0 | 193038 | 104544 | 0.5416 | 44 | 44 |
| 2927 | 9071.8 | 5371.2 | 628.2 | 15071.2 | 0.6019 | 0.3564 | 0.0417 | 0 | 0 | 0 | 84418.4 | 51824 | 0.6139 | 11 | 10 |
| 2945 | 11436.1 | 4183.3 | 189.6 | 15809 | 0.7234 | 0.2646 | 0.012 | 0 | 0 | 0 | 118651 | 61079.1 | 0.5148 | 37 | 27 |
| 2978 | 10953.2 | 5215.3 | 795.6 | 16964.1 | 0.6457 | 0.3074 | 0.0469 | 0 | 0 | 0 | 76709.7 | 47496.8 | 0.6192 | 3 | 2 |
| 3005 | 10421.4 | 7303.1 | 401.2 | 18125.7 | 0.575 | 0.4029 | 0.0221 | 0 | 0 | 0 | 115926 | 65249.4 | 0.5629 | 34 | 34 |
| 3175 | 5928.1 | 9327.6 | 621.8 | 15877.5 | 0.3734 | 0.5875 | 0.0392 | 0 | 0 | 0 | 106488 | 69037.6 | 0.6483 | 30 | 35 |
| 3193 | 6677.6 | 6923.2 | 362.7 | 13963.5 | 0.4782 | 0.4958 | 0.026 | 0 | 0 | 0 | 119991 | 70642 | 0.5887 | 38 | 37 |
| 3220 | 8653 | 3331.4 | 522.6 | 12507 | 0.6919 | 0.2664 | 0.0418 | 0 | 0 | 0 | 78887.2 | 47546.3 | 0.6027 | 5 | 3 |
| Fleet median |   |   |   |   |   |   |   |   |   |   | 98642.9 | 57926 |   |   |   |
| Trucks with B10 below 60,000 mi |   |   |   |   |   |   |   |   |   |   | 0 | 26 |   |   |   |
| Interpolated 90th percentile truck, for comparison |   |   |   |   |   |   |   |   |   |   | 79497.1 | 49834.8 |   |   |   |
| Expected failed by 60,000 mi, 88 positions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Harpeth rods**

| Rig-based prediction for TR-4410 against 88 Harpeth rods |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Failed = work order says the bushing was bad. Collision repairs, the suspension rebuild, and rods "changed with other side" had not failed, so they count as survivors to that mileage. So do rods in service. |   |   |   |   |   |   |   |   |   |   |   |
| Expected failures: for each rod, (miles x damage per mile)^b from the rig curve and that truck's zone mix. The sum is compared with the count of failures. |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Model year | Position | Odometer 7/31/26 | Status | Miles on first rod | Reason on work order | Counted as | Failed | TR-4410 life used per mile | Expected failures, rig curve | Rig half-life on this truck (mi) |
| 2112 | 2017 | LH | 166162 | In service | 166162 |   | In service | 0 | 0 | 0.787 | 160864 |
| 2112 | 2017 | RH | 166162 | In service | 166162 |   | In service | 0 | 0 | 0.787 | 160864 |
| 2130 | 2017 | LH | 162014 | Removed | 153093 | Rubber gone at frame eye | Bushing failure | 1 | 0 | 0.6165 | 157743 |
| 2130 | 2017 | RH | 162014 | Removed | 153093 | Changed with other side | Survivor, changed with its pair | 0 | 0 | 0.6165 | 157743 |
| 2148 | 2017 | LH | 121732 | In service | 121732 |   | In service | 0 | 0 | 0.7431 | 119589 |
| 2148 | 2017 | RH | 121732 | In service | 121732 |   | In service | 0 | 0 | 0.7431 | 119589 |
| 2163 | 2017 | LH | 142526 | In service | 142526 |   | In service | 0 | 0 | 0.072 | 253973 |
| 2163 | 2017 | RH | 142526 | In service | 142526 |   | In service | 0 | 0 | 0.072 | 253973 |
| 2208 | 2017 | LH | 135852 | In service | 135852 |   | In service | 0 | 0 | 0.342 | 162691 |
| 2208 | 2017 | RH | 135852 | In service | 135852 |   | In service | 0 | 0 | 0.342 | 162691 |
| 2303 | 2018 | LH | 140625 | Removed | 120637 | Axle walk, bushing bad | Bushing failure | 1 | 0 | 0.0412 | 247889 |
| 2303 | 2018 | RH | 140625 | Removed | 120637 | Changed with other side | Survivor, changed with its pair | 0 | 0 | 0.0412 | 247889 |
| 2309 | 2018 | LH | 128997 | Removed | 93796 | Bushing separated, clunk on braking | Bushing failure | 1 | 0 | 0.0722 | 167048 |
| 2309 | 2018 | RH | 128997 | Removed | 93796 | Changed with other side | Survivor, changed with its pair | 0 | 0 | 0.0722 | 167048 |
| 2321 | 2018 | LH | 139005 | Removed | 111268 | Rear-end collision repair | Survivor, unrelated repair | 0 | 0 | 0.3664 | 130926 |
| 2321 | 2018 | RH | 139005 | Removed | 111268 | Rear-end collision repair | Survivor, unrelated repair | 0 | 0 | 0.3664 | 130926 |
| 2342 | 2018 | LH | 140872 | Removed | 83505 | Axle walk, bushing bad | Bushing failure | 1 | 0 | 0.1142 | 132303 |
| 2342 | 2018 | RH | 140872 | Removed | 80877 | Axle walk, bushing bad | Bushing failure | 1 | 0 | 0.1007 | 132303 |
| 2351 | 2018 | LH | 133958 | Removed | 110112 | Bushing separated, clunk on braking | Bushing failure | 1 | 0 | 0.1841 | 154432 |
| 2351 | 2018 | RH | 133958 | In service | 133958 |   | In service | 0 | 0 | 0.397 | 154432 |
| 2384 | 2018 | LH | 131980 | Removed | 70514 | Rear-end collision repair | Survivor, unrelated repair | 0 | 0 | 0.0501 | 137853 |
| 2384 | 2018 | RH | 131980 | Removed | 70514 | Rear-end collision repair | Survivor, unrelated repair | 0 | 0 | 0.0501 | 137853 |
| 2396 | 2018 | LH | 106640 | In service | 106640 |   | In service | 0 | 0 | 0.0868 | 181188 |
| 2396 | 2018 | RH | 106640 | In service | 106640 |   | In service | 0 | 0 | 0.0868 | 181188 |
| 2417 | 2018 | LH | 128466 | In service | 128466 |   | In service | 0 | 0 | 0.2954 | 159696 |
| 2417 | 2018 | RH | 128466 | Removed | 119380 | Bushing separated, clunk on braking | Bushing failure | 1 | 0 | 0.2216 | 159696 |
| 2506 | 2019 | LH | 102524 | In service | 102524 |   | In service | 0 | 0 | 0.1377 | 154853 |
| 2506 | 2019 | RH | 102524 | In service | 102524 |   | In service | 0 | 0 | 0.1377 | 154853 |
| 2566 | 2019 | LH | 88257 | In service | 88257 |   | In service | 0 | 0 | 0.0886 | 149175 |
| 2566 | 2019 | RH | 88257 | In service | 88257 |   | In service | 0 | 0 | 0.0886 | 149175 |
| 2569 | 2019 | LH | 108688 | In service | 108688 |   | In service | 0 | 0 | 0.0756 | 191304 |
| 2569 | 2019 | RH | 108688 | In service | 108688 |   | In service | 0 | 0 | 0.0756 | 191304 |
| 2572 | 2019 | LH | 108718 | Removed | 98256 | Changed with other side | Survivor, changed with its pair | 0 | 0 | 0.1469 | 145979 |
| 2572 | 2019 | RH | 108718 | Removed | 98256 | Bushing separated, clunk on braking | Bushing failure | 1 | 0 | 0.1469 | 145979 |
| 2581 | 2019 | LH | 99288 | In service | 99288 |   | In service | 0 | 0 | 0.1261 | 153390 |
| 2581 | 2019 | RH | 99288 | In service | 99288 |   | In service | 0 | 0 | 0.1261 | 153390 |
| 2587 | 2019 | LH | 118791 | Removed | 102426 | Bushing worn out | Bushing failure | 1 | 0 | 0.0421 | 209343 |
| 2587 | 2019 | RH | 118791 | Removed | 102426 | Changed with other side | Survivor, changed with its pair | 0 | 0 | 0.0421 | 209343 |
| 2590 | 2019 | LH | 101041 | In service | 101041 |   | In service | 0 | 0 | 0.1853 | 141489 |
| 2590 | 2019 | RH | 101041 | In service | 101041 |   | In service | 0 | 0 | 0.1853 | 141489 |
| 2599 | 2019 | LH | 113997 | In service | 113997 |   | In service | 0 | 0 | 0.2132 | 154003 |
| 2599 | 2019 | RH | 113997 | In service | 113997 |   | In service | 0 | 0 | 0.2132 | 154003 |
| 2602 | 2019 | LH | 133369 | In service | 133369 |   | In service | 0 | 0 | 0.1509 | 196797 |
| 2602 | 2019 | RH | 133369 | In service | 133369 |   | In service | 0 | 0 | 0.1509 | 196797 |
| 2611 | 2019 | LH | 93044 | Removed | 72622 | Changed with other side | Survivor, changed with its pair | 0 | 0 | 0.0605 | 135313 |
| 2611 | 2019 | RH | 93044 | Removed | 72622 | Bushing separated, found at PM | Bushing failure | 1 | 0 | 0.0605 | 135313 |
| 2614 | 2019 | LH | 120928 | Removed | 83427 | Suspension rebuild, walking beam worn, rods renewed | Survivor, unrelated repair | 0 | 0 | 0.1351 | 126618 |
| 2614 | 2019 | RH | 120928 | Removed | 83427 | Suspension rebuild, walking beam worn, rods renewed | Survivor, unrelated repair | 0 | 0 | 0.1351 | 126618 |
| 2626 | 2019 | LH | 108707 | Removed | 87271 | Changed with other side | Survivor, changed with its pair | 0 | 0 | 0.2259 | 116181 |
| 2626 | 2019 | RH | 108707 | Removed | 87271 | Bushing separated, found at PM | Bushing failure | 1 | 0 | 0.2259 | 116181 |
| 2715 | 2020 | LH | 93859 | Removed | 41534 | Axle walk, bushing bad | Bushing failure | 1 | 0 | 0.0032 | 163709 |
| 2715 | 2020 | RH | 93859 | In service | 93859 |   | In service | 0 | 0 | 0.0783 | 163709 |
| 2718 | 2020 | LH | 96387 | In service | 96387 |   | In service | 0 | 0 | 0.0921 | 161324 |
| 2718 | 2020 | RH | 96387 | In service | 96387 |   | In service | 0 | 0 | 0.0921 | 161324 |
| 2724 | 2020 | LH | 84069 | In service | 84069 |   | In service | 0 | 0 | 0.0077 | 264762 |
| 2724 | 2020 | RH | 84069 | In service | 84069 |   | In service | 0 | 0 | 0.0077 | 264762 |

… (45 more rows in the original file)

**Sheet: N-07 and what-ifs**

| N-07 in and out, and what else moves the answer |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B10 in miles on truck 2614. Rows marked live are formulas. The rest are fixed values from re-running the analysis with that one change. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TR-4410N B10 on truck 2614 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Best estimate (mi) | 90% lower bound (mi) | TR-4410 best estimate (mi) | Basis | Comment | solve, start | pass 1 | pass 2 | pass 3 | bound, start | pass 1 | pass 2 | pass 3 |
| All rods (reported) | 48762.4 | 27181.7 | 78293.6 | live | The plan asks for life of the lot as built. | 48841.5 | 48762.4 | 48762.4 | 48762.4 | 27187.5 | 27181.7 | 27181.7 | 27181.7 |
| Without N-07 | 63340.4 | 38663.9 | 78293.6 | live | Best estimate clears 60,000, the 90% bound does not. The plan needs the bound. | 63579.6 | 63340.6 | 63340.4 | 63340.4 | 38691.2 | 38663.9 | 38663.9 | 38663.9 |
| One change at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | TR-4410N best estimate (mi) |   | TR-4410 best estimate (mi) | Basis | Comment |   |   |   |   |   |   |   |   |
| No station 3 load correction | 51337.4 |   | 82375.1 | fixed | Wrong: cell was 7% high. Small effect. |   |   |   |   |   |   |   |   |
| No run 08 shunt correction | 55040.7 |   | 99899.8 | fixed | Wrong: landfill loads come out 10% low. |   |   |   |   |   |   |   |   |
| Spikes left in | 4296.08 |   | 3056.84 | fixed | Wrong: 34 electrical spikes would use up most of the life. |   |   |   |   |   |   |   |   |
| Zero drift left in | 48800.9 |   | 78398.7 | fixed | No effect. |   |   |   |   |   |   |   |   |
| Weld slope fixed at 3, the usual value for welded steel | 42967.7 |   | 78293.6 | fixed | Data give 3.15. Same verdict. |   |   |   |   |   |   |   |   |
| All road loads 10% higher | 36042 |   | 50046.7 | fixed | Harpeth rod history argues against an error this big. |   |   |   |   |   |   |   |   |
| All road loads 10% lower | 68047.4 |   | 128402 | fixed | Would put TR-4410 at 128,000 miles, well above what Harpeth sees. |   |   |   |   |   |   |   |   |
| Weld and bushing failures fitted as one curve | 68269.1 |   |   | fixed | Not valid: mixes two parts with different slopes and hides the weld at light load. |   |   |   |   |   |   |   |   |
| Weld curve flattens below 10 million cycles (4,200 lbf) | 51327.7 |   |   | fixed | Common allowance for welded steel. Same verdict. |   |   |   |   |   |   |   |   |
| Weld curve flattens below 5 million cycles (5,200 lbf) | 56168.7 |   |   | fixed | Same verdict. |   |   |   |   |   |   |   |   |
| Why N-07 stays in |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wei Lucas states all 17 rods were drawn at random from the first production lot, released weld program, no change to the cell since. N-07 is what that process makes. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A part outside the drawing limit that reached us with the lot would reach Harpeth the same way. Lack of root fusion also shows in N-04 (0.3 mm) and N-16 (0.4 mm); five rods were sectioned. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rods at level C broke at the weld in all five cases. N-07 is early but belongs to the same part of the rod. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A B10 requirement is about the weakest tenth of rods. One weak rod in 17 is the kind of rod it is there to count. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N-11 is different: the rig fixture broke, not the rod. It is counted as a survivor, not dropped. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (3 more sheets in the original file: July averages, Zone miles, Rainflow code)
