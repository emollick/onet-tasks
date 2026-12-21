# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TF1\_memo\_Quality\_Scheduling.docx

[Open the file](output/TF1_memo_Quality_Scheduling.docx) · Word document, 38 KB

Sawtooth-Hale Sterilization Group, Inc. \| Twin Falls Gamma Center

**Memo**

**To:** Andrew Mensah, Quality; Virginia Peterson, Customer Scheduling

**Cc:** Alexis Dean, QA Release

**From:** Rebecca Murray, Irradiation Operations

**Date:** 13 December 2026

**Subject:** TF-1 before the holiday shutdown: what runs, what does not, what I need from you

**Eleven of the fourteen lots run** between 06:00 Monday 14 December and 18:26 Tuesday 22 December, and all eleven make their trucks. That leaves 5.6 hours spare before the shutdown. One of the eleven, the ground beef, runs only if Andrew releases it first. **Three lots do not run:**

| **Lot**                                     | **Why not**                                                                                                                                                      | **Late charge to 5 Jan**     |
|---------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| **26-3213 Hansen Butte, bag-in-box liners** | We are 17 hours short of fitting every lot that can run. This is the cheapest one to move (next is black pepper, \$16,100). It goes first in January.            | \$13,000                     |
| **26-3204 Ketchum, arthroplasty kits**      | No timer works. On the new source the kits get 1.50 times as much dose at the high point as at the low. Their 25 to 40 kGy limits, with our margins, allow 1.46. | \$49,000, then \$3,500 a day |
| **26-3212 Rock Creek, whey protein**        | The FDA food irradiation rule (21 CFR 179.26) does not list whey for human food.                                                                                 | Up to \$14,300               |

Only the \$13,000 is our choice. No schedule avoids the other two.

#### Lot 26-3187, Perrine canister liners: no, do not release

After the power cut on 9 December the controller restarted at 2.60 minutes instead of 5.15 and ran that way for 28 minutes. Carriers 043 to 079, 37 of the 120, fell below our 26.25 kGy planning minimum. Of those, 049 to 073 are under the 25 kGy specification, the lowest at 21.4. The four dosimeters rode on carriers that missed the worst of it. The other 83 carriers are within limits, but orders ship complete, so the whole lot stays and Tuesday's truck is off.

#### Quoted timers: stop using them

Virginia, your curies are right but the timers are not. The new cobalt went into the centre of the rack. Curies rose 24 %, but the lowest dose in the product rose only 13 to 20 %. All 14 quoted timers are too short, by 4 to 8 %, and 11 would leave the lot under its specification minimum. Use the last column of the "Quoted timers" tab in the run plan. Do not scale timers by curies across a reload.

#### Andrew, I need you to

1\. **By 18:00 Wednesday 16 December, release or refuse 26-3211, Snake Canyon ground beef.** PS-174 covers frozen patties up to 7.0 kGy. This lot is fresh, and the limit for fresh meat is 4.5. Our timer gives 2.1 to 4.1 kGy. I need a written release for fresh product at a 4.5 kGy maximum, agreed with the customer. It loads at 00:34 Thursday. Without the release we skip it, at \$4,000 a day.

2\. **On 26-3187,** have carriers 043 to 079 tagged and moved to the hold cage on Monday, then decide what happens to them. A 1.2-hour top-up pass would bring them within limits on paper, and fits in our spare time, but only with your written approval.

3\. **On 26-3204,** work with Ketchum on a way back: test data supporting a maximum just over 41 kGy, or a new pack with its own qualification.

4\. **On 26-3212,** confirm the FDA position and withdraw PS-246.

#### Virginia, I need you to

1\. **Perrine:** cancel Tuesday's 08:00 truck for 26-3187. Give no new date until Andrew decides.

2\. **Hansen Butte:** rebook 26-3213 for Tuesday 5 January, after 11:00.

3\. **Ketchum:** tell them now that 26-3204 will miss 22 December, and do not promise 5 January.

4\. **Rock Creek:** cancel 26-3212, arrange its return and settle whether the late charge applies.

5\. **Snake Canyon:** tell them first thing Monday that the beef depends on Andrew's release.

## TF1\_run\_plan\_2026-12-14.xlsx

[Open the file](output/TF1_run_plan_2026-12-14.xlsx) · Excel workbook, 206 KB

**Sheet: Run sheet**

| TF-1 RUN SHEET, pre-shutdown block, Mon 14 to Tue 22 December 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source in rack Mon 14 Dec 2026 06:00: 3,928,714 Ci     Dose map in use: OQ 2026-12     All times local |   |   |   |   |   |   |   |   |   |   |   |
| Prepared: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Checked: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Date: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |
| Block | TIMER min | Lot | Product | Carriers | Dummies | First carrier in | Last carrier out | Calc Dmin kGy | Calc Dmax kGy | Block must start by | At the console |
| 1 | 4.79 | Block 1 |   | 790 | 5 | 2026-12-14 06:00 | 2026-12-17 00:34 |   |   | 2026-12-14 07:33 |   |
|   |   | 26-3201 | Surgical drape packs | 290 |   | 2026-12-14 06:00 | 2026-12-15 08:15 | 27.7408 | 36.164 |   | Keep cartons upright |
|   |   | 26-3202 | IV extension sets | 275 |   | 2026-12-15 05:09 | 2026-12-16 06:13 | 26.2833 | 35.4828 |   |   |
|   |   | 5 DUMMIES | Between unlike densities |   | 5 |   |   |   |   |   |   |
|   |   | 26-3206 | Black pepper, whole | 225 |   | 2026-12-16 03:30 | 2026-12-17 00:34 | 12.9027 | 22.0534 |   | Keep off floor |
| 2 | 1.03 | Block 2 |   | 94 | 0 | 2026-12-17 00:34 | 2026-12-17 02:51 |   |   | 2026-12-17 02:08 |   |
|   |   | 26-3211 | Ground beef patties | 94 |   | 2026-12-17 00:34 | 2026-12-17 02:51 | 2.1095 | 4.0859 |   | DO NOT LOAD without Quality's written release for fresh product. Cold store to cell under 30 min. In cell 41 min (limit 75). |
| 3 | 1.44 | Block 3 |   | 110 | 0 | 2026-12-17 02:51 | 2026-12-17 06:26 |   |   | 2026-12-17 04:25 |   |
|   |   | 26-3210 | Frozen chicken thighs | 110 |   | 2026-12-17 02:51 | 2026-12-17 06:26 | 3.1658 | 5.9083 |   | Freezer to cell under 30 min. All out before rack goes down Thu 08:00. |
| 4 | 9.52 | Block 4 |   | 140 | 0 | 2026-12-17 06:26 | 2026-12-18 18:50 |   |   | 2026-12-17 20:00 |   |
|   |   | 26-3209 | Laboratory rodent diet | 140 |   | 2026-12-17 06:26 | 2026-12-18 18:50 | 26.2641 | 44.4578 |   | Stays in cell through source-down Thu 08:00 to 16:00. Timer holds and resumes. Report torn bags. |
| 5 | 6.86 | Block 5 |   | 215 | 0 | 2026-12-18 18:50 | 2026-12-19 23:52 |   |   | 2026-12-19 00:24 |   |
|   |   | 26-3203 | Hydrogel wound dressings | 215 |   | 2026-12-18 18:50 | 2026-12-19 23:52 | 26.2724 | 40.1299 |   | Do not freeze |
| 6 | 2.37 | Block 6 |   | 604 | 5 | 2026-12-19 23:52 | 2026-12-21 01:28 |   |   | 2026-12-20 05:26 |   |
|   |   | 26-3205 | Petri dishes, 100 mm | 260 |   | 2026-12-19 23:52 | 2026-12-20 11:41 | 13.3193 | 17.5294 |   | Fragile |
|   |   | 26-3208 | Rawhide chews | 174 |   | 2026-12-20 10:09 | 2026-12-20 18:33 | 10.5329 | 15.546 |   |   |
|   |   | 5 DUMMIES | Between unlike densities |   | 5 |   |   |   |   |   |   |
|   |   | 26-3207 | Dehydrated onion, minced | 170 |   | 2026-12-20 17:13 | 2026-12-21 01:28 | 6.3592 | 10.8773 |   | Odour. Last bay on dock. |
| 7 | 5.24 | Block 7 |   | 430 | 0 | 2026-12-21 01:28 | 2026-12-22 18:26 |   |   | 2026-12-21 07:02 |   |
|   |   | 26-3214 | Syringes, 10 mL | 430 |   | 2026-12-21 01:28 | 2026-12-22 18:26 | 26.2606 | 36.6021 |   | Cell must be empty by 00:00 Wed 23 Dec |
|   |   | TOTAL |   | 2383 | 10 |   |   |   |   |   |   |
| DO NOT LOAD:  26-3204 arthroplasty kits,  26-3212 whey protein,  26-3213 bag-in-box liners (January),  26-3187 canister liners (on hold, Cage 4) |   |   |   |   |   |   |   |   |   |   |   |
| 1. Key the timer in by hand at the start of each block, with no product in the cell. Do not call up a stored recipe. Those timers are for the old source. |   |   |   |   |   |   |   |   |   |   |   |
| 2. After any power loss or reboot the controller comes up on recipe R-07, 2.60 min. Put the block timer back and have a second person read it before the next index. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Block 2: no written release from Quality at the console by the time Block 1 is out, skip it. Load Block 3 straight away. The blocks after it start that much earlier. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Block 3: if the first chicken carrier is not in by 04:25 Thu, keep it in the freezer, leave the cell empty, and run it at 16:00 when the rack is back up. Then load Block 4. |   |   |   |   |   |   |   |   |   |   |   |
| 5. If a block will miss its "must start by" time, call Rebecca Murray before loading it. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Timers**

| Lowest and highest timer for each lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lowest = 1.05 x minimum dose / (lot Dmin factor x decay at last carrier out).  Highest = 0.96 x maximum dose / (lot Dmax factor x decay at first carrier in). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Product | Spec minimum kGy | Spec maximum kGy | Maximum that applies kGy | Planning minimum kGy | Planning maximum kGy | First carrier in | Last carrier out | Decay at first in | Decay at last out | Lowest timer, min | Highest timer, min | Lowest setting, 0.01 min | Highest setting, 0.01 min | Timer works? |
| 26-3201 | Surgical drape packs | 25 | 50 | 50 | 26.25 | 48 | 2026-12-14 06:00 | 2026-12-15 08:15 | 0.9972 | 0.9968 | 4.5326 | 6.3577 | 4.54 | 6.35 | yes |
| 26-3202 | IV extension sets | 25 | 40 | 40 | 26.25 | 38.4 | 2026-12-15 05:09 | 2026-12-16 06:13 | 0.9969 | 0.9965 | 4.7839 | 5.1838 | 4.79 | 5.18 | yes |
| 26-3203 | Hydrogel wound dressings | 25 | 50 | 50 | 26.25 | 48 | 2026-12-18 18:50 | 2026-12-19 23:52 | 0.9956 | 0.9952 | 6.8542 | 8.2053 | 6.86 | 8.2 | yes |
| 26-3204 | Arthroplasty instrument kits | 25 | 40 | 40 | 26.25 | 38.4 | 2026-12-14 06:00 | 2026-12-14 06:00 | 0.9972 | 0.9972 | 6.2566 | 6.1039 | 6.26 | 6.1 | NO |
| 26-3205 | Petri dishes, 100 mm | 12 | 25 | 25 | 12.6 | 24 | 2026-12-19 23:52 | 2026-12-20 11:41 | 0.9952 | 0.995 | 2.242 | 3.2448 | 2.25 | 3.24 | yes |
| 26-3206 | Black pepper, whole | 12 | 30 | 30 | 12.6 | 28.8 | 2026-12-16 03:30 | 2026-12-17 00:34 | 0.9965 | 0.9962 | 4.6776 | 6.2554 | 4.68 | 6.25 | yes |
| 26-3207 | Dehydrated onion, minced | 6 | 15 | 15 | 6.3 | 14.4 | 2026-12-20 17:13 | 2026-12-21 01:28 | 0.9949 | 0.9948 | 2.348 | 3.1376 | 2.35 | 3.13 | yes |
| 26-3208 | Rawhide chews | 10 | 50 | 50 | 10.5 | 48 | 2026-12-20 10:09 | 2026-12-20 18:33 | 0.995 | 0.9949 | 2.3626 | 7.3176 | 2.37 | 7.31 | yes |
| 26-3209 | Laboratory rodent diet | 25 | 50 | 50 | 26.25 | 48 | 2026-12-17 06:26 | 2026-12-18 18:50 | 0.9961 | 0.9956 | 9.5149 | 10.2785 | 9.52 | 10.27 | yes |
| 26-3210 | Frozen chicken thighs | 3 | 7 | 7 | 3.15 | 6.72 | 2026-12-17 02:51 | 2026-12-17 06:26 | 0.9962 | 0.9961 | 1.4328 | 1.6378 | 1.44 | 1.63 | yes |
| 26-3211 | Ground beef patties | 2 | 7 | 4.5 | 2.1 | 4.32 | 2026-12-17 00:34 | 2026-12-17 02:51 | 0.9962 | 0.9962 | 1.0254 | 1.089 | 1.03 | 1.08 | yes |
| 26-3212 | Whey protein concentrate | 5 | 12 | 12 | 5.25 | 11.52 | 2026-12-14 06:00 | 2026-12-14 06:00 | 0.9972 | 0.9972 | 2.2439 | 2.7283 | 2.25 | 2.72 | yes |
| 26-3213 | Aseptic bag-in-box liners | 15 | 35 | 35 | 15.75 | 33.6 | 2027-01-04 06:00 | 2027-01-05 04:59 | 0.9897 | 0.9894 | 4.0661 | 5.664 | 4.07 | 5.66 | yes |
| 26-3214 | Syringes, 10 mL | 25 | 45 | 45 | 26.25 | 43.2 | 2026-12-21 01:28 | 2026-12-22 18:26 | 0.9948 | 0.9942 | 5.2379 | 6.1846 | 5.24 | 6.18 | yes |
| 26-3204 and 26-3212 are worked at Monday 06:00. Decay moves the lowest and highest timers together, so a later date does not open a window for 26-3204. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-3204: Dmax is 1.50 times Dmin on the new source. The most the planning limits allow is 38.40 / 26.25 = 1.46. In November it was 1.43. The new pencils all sit in the centre modules, which lifts Dmax more than Dmin. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-3211: the maximum is 4.5 kGy because the product is fresh this time, not the 7.0 kGy printed on PS-174 for frozen product. At 4.5 kGy it cannot share a timer with the chicken, so it has its own block. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26-3212: a timer exists on the physics, but irradiation of whey protein for human food is not listed in 21 CFR 179.26, so there is no maximum dose that permits it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What it would take to open a window for 26-3204 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest customer maximum at which one timer works with both margins kept, kGy |   |   |   |   |   |   | 41.0231 |   |   |   |   |   |   |   |   |
| Highest Dmax / Dmin the present 25 to 40 kGy limits can take |   |   |   |   |   |   | 1.4629 |   |   |   |   |   |   |   |   |
| Dmax / Dmin of the lot as packed |   |   |   |   |   |   | 1.4994 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Hours**

| Hours: blocks, loading order, release against trucks |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A block ties up the cell for carriers + dummies + 39 timer periods. Where the cell is loaded over the Thursday source-down, 8 h is added. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Blocks |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Carriers | Dummies | Timer periods | Lowest timer the lots allow | Highest timer the lots allow | Timer set, min | Timer check | Cell hours | First carrier in | Last carrier out | Must start by | Slack at start, h |
| 1 | 790 | 5 | 834 | 4.7839 | 5.1838 | 4.79 | ok | 66.581 | 2026-12-14 06:00 | 2026-12-17 00:34 | 2026-12-14 07:33 | 1.5598 |
| 2 | 94 | 0 | 133 | 1.0254 | 1.089 | 1.03 | ok | 2.2832 | 2026-12-17 00:34 | 2026-12-17 02:51 | 2026-12-17 02:08 | 1.5598 |
| 3 | 110 | 0 | 149 | 1.4328 | 1.6378 | 1.44 | ok | 3.576 | 2026-12-17 02:51 | 2026-12-17 06:26 | 2026-12-17 04:25 | 1.5598 |
| 4 | 140 | 0 | 179 | 9.5149 | 10.2785 | 9.52 | ok | 28.4013 | 2026-12-17 06:26 | 2026-12-18 18:50 | 2026-12-17 20:00 | 5.5625 |
| 5 | 215 | 0 | 254 | 6.8542 | 8.2053 | 6.86 | ok | 29.0407 | 2026-12-18 18:50 | 2026-12-19 23:52 | 2026-12-19 00:24 | 5.5625 |
| 6 | 604 | 5 | 648 | 2.3626 | 3.1376 | 2.37 | ok | 25.596 | 2026-12-19 23:52 | 2026-12-21 01:28 | 2026-12-20 05:26 | 5.5625 |
| 7 | 430 | 0 | 469 | 5.2379 | 6.1846 | 5.24 | ok | 40.9593 | 2026-12-21 01:28 | 2026-12-22 18:26 | 2026-12-21 07:02 | 5.5625 |
| Must start by: Blocks 1 to 3 are tied to the frozen chicken being out before the rack goes down Thu 08:00. Blocks 4 to 7 are tied to the cell being empty at 00:00 Wed 23 Dec. Slack does not count the 8 h source-down. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Loading order |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Lot | Product | Carriers | Dummies | Carriers ahead in block | Timer min | First carrier in | Last carrier out | Density g/cm3 | Dummies needed ahead |   |   |
| 1 | 26-3201 | Surgical drape packs | 290 | 0 | 0 | 4.79 | 2026-12-14 06:00 | 2026-12-15 08:15 | 0.11 | – |   |   |
| 1 | 26-3202 | IV extension sets | 275 | 0 | 290 | 4.79 | 2026-12-15 05:09 | 2026-12-16 06:13 | 0.13 | 0 |   |   |
| 1 | DUMMY | Scrap product, not shipped | 0 | 5 | 565 | 4.79 |   |   |   |   |   |   |
| 1 | 26-3206 | Black pepper, whole | 225 | 0 | 570 | 4.79 | 2026-12-16 03:30 | 2026-12-17 00:34 | 0.442 | 5 |   |   |
| 2 | 26-3211 | Ground beef patties | 94 | 0 | 0 | 1.03 | 2026-12-17 00:34 | 2026-12-17 02:51 | 0.554 | – |   |   |
| 3 | 26-3210 | Frozen chicken thighs | 110 | 0 | 0 | 1.44 | 2026-12-17 02:51 | 2026-12-17 06:26 | 0.525 | – |   |   |
| 4 | 26-3209 | Laboratory rodent diet | 140 | 0 | 0 | 9.52 | 2026-12-17 06:26 | 2026-12-18 18:50 | 0.432 | – |   |   |
| 5 | 26-3203 | Hydrogel wound dressings | 215 | 0 | 0 | 6.86 | 2026-12-18 18:50 | 2026-12-19 23:52 | 0.29 | – |   |   |
| 6 | 26-3205 | Petri dishes, 100 mm | 260 | 0 | 0 | 2.37 | 2026-12-19 23:52 | 2026-12-20 11:41 | 0.123 | – |   |   |
| 6 | 26-3208 | Rawhide chews | 174 | 0 | 260 | 2.37 | 2026-12-20 10:09 | 2026-12-20 18:33 | 0.222 | 0 |   |   |
| 6 | DUMMY | Scrap product, not shipped | 0 | 5 | 434 | 2.37 |   |   |   |   |   |   |
| 6 | 26-3207 | Dehydrated onion, minced | 170 | 0 | 439 | 2.37 | 2026-12-20 17:13 | 2026-12-21 01:28 | 0.443 | 5 |   |   |
| 7 | 26-3214 | Syringes, 10 mL | 430 | 0 | 0 | 5.24 | 2026-12-21 01:28 | 2026-12-22 18:26 | 0.17 | – |   |   |
| 3. Ready times, release and trucks |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Lot | Customer | Ready in warehouse | First carrier in | Last carrier out | Release (+6 h) | Truck appointment | Hours in hand | On time | Late charge \$ |   |   |
| 1 | 26-3201 | Perrine Surgical Supply | 2026-12-14 06:00 | 2026-12-14 06:00 | 2026-12-15 08:15 | 2026-12-15 14:15 | 2026-12-18 08:00 | 65.7348 | yes | 0 |   |   |
| 1 | 26-3202 | Minidoka Medical Products | 2026-12-14 06:00 | 2026-12-15 05:09 | 2026-12-16 06:13 | 2026-12-16 12:13 | 2026-12-19 08:00 | 67.7807 | yes | 0 |   |   |
| 1 | 26-3206 | Camas Prairie Seasonings | 2026-12-14 06:00 | 2026-12-16 03:30 | 2026-12-17 00:34 | 2026-12-17 06:34 | 2026-12-22 16:00 | 129.419 | yes | 0 |   |   |
| 2 | 26-3211 | Snake Canyon Meats | 2026-12-15 18:00 | 2026-12-17 00:34 | 2026-12-17 02:51 | 2026-12-17 08:51 | 2026-12-17 20:00 | 11.1358 | yes | 0 |   |   |
| 3 | 26-3210 | Salmon Tract Foods | 2026-12-16 06:00 | 2026-12-17 02:51 | 2026-12-17 06:26 | 2026-12-17 12:26 | 2026-12-18 18:00 | 29.5598 | yes | 0 |   |   |
| 4 | 26-3209 | Jarbidge Laboratory Diets | 2026-12-14 06:00 | 2026-12-17 06:26 | 2026-12-18 18:50 | 2026-12-19 00:50 | 2026-12-23 08:00 | 103.159 | yes | 0 |   |   |
| 5 | 26-3203 | Minidoka Medical Products | 2026-12-15 06:00 | 2026-12-18 18:50 | 2026-12-19 23:52 | 2026-12-20 05:52 | 2026-12-23 16:00 | 82.1178 | yes | 0 |   |   |
| 6 | 26-3205 | Bellevue Labware Co. | 2026-12-14 06:00 | 2026-12-19 23:52 | 2026-12-20 11:41 | 2026-12-20 17:41 | 2026-12-22 08:00 | 38.3073 | yes | 0 |   |   |
| 6 | 26-3208 | Thousand Springs Pet Co. | 2026-12-14 06:00 | 2026-12-20 10:09 | 2026-12-20 18:33 | 2026-12-21 00:33 | 2026-12-22 16:00 | 39.4343 | yes | 0 |   |   |
| 6 | 26-3207 | Magic Valley Dry Ingredients | 2026-12-16 12:00 | 2026-12-20 17:13 | 2026-12-21 01:28 | 2026-12-21 07:28 | 2026-12-23 08:00 | 48.5218 | yes | 0 |   |   |
| 7 | 26-3214 | Minidoka Medical Products | 2026-12-18 06:00 | 2026-12-21 01:28 | 2026-12-22 18:26 | 2026-12-23 00:26 | 2026-12-23 16:00 | 15.5625 | yes | 0 |   |   |
| 4. Hours in the block |   |   |   |   |   |   |   |   |   |   |   |   |
| Block opens to holiday shutdown |   |   |   |   |   |   |   | 210 |   |   |   |   |
| Less Thursday source-down |   |   |   |   |   |   |   | -8 |   |   |   |   |
| Hours the cell can run |   |   |   |   |   |   |   | 202 |   |   |   |   |
| Hours used by Blocks 1 to 7 |   |   |   |   |   |   |   | 196.438 |   |   |   |   |
| Hours spare before shutdown |   |   |   |   |   |   |   | 5.5625 |   |   |   |   |

**Sheet: January**

| What moves to January and why it is 26-3213 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost = late charge per day x calendar days from truck appointment to Tue 5 Jan 2027. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. The shortage |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours the cell can run before shutdown |   |   |   |   | 202 |   |   |   |   |   |   |   |
| Hours for the 11 lots in Blocks 1 to 7 |   |   |   |   | 196.438 |   |   |   |   |   |   |   |
| Hours for 26-3213 in a block of its own before shutdown |   |   |   |   | 22.8825 |   |   |   |   |   |   |   |
| Hours short if all 12 lots that can run had to fit |   |   |   |   | 17.32 |   |   |   |   |   |   |   |
| 26-3213 takes least time in its own block (in Block 1 it would take over 24 h). Every allowed grouping of the 12 lots was tried by computer. The best needs 219 h against 202 h. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Every lot that could be moved instead |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Product | Truck appointment | Late charge \$/day | Days to 5 Jan | Cost of moving \$ | Periods in its block now | Timer now | Periods without it | Timer without it | Hours freed | Frees enough on its own? | Rank by cost among those that do |
| 26-3201 | Surgical drape packs | 2026-12-18 08:00 | 1900 | 18 | 34200 | 834 | 4.79 | 544 | 4.79 | 23.1517 | yes | 6 |
| 26-3202 | IV extension sets | 2026-12-19 08:00 | 2600 | 17 | 44200 | 834 | 4.79 | 559 | 4.68 | 22.979 | yes | 7 |
| 26-3203 | Hydrogel wound dressings | 2026-12-23 16:00 | 2200 | 13 | 28600 | 254 | 6.86 | 0 | 0 | 29.0407 | yes | 5 |
| 26-3204 | Arthroplasty instrument kits | 2026-12-22 08:00 | 3500 | 14 | 49000 | – | – | – | – | – | not a choice | – |
| 26-3205 | Petri dishes, 100 mm | 2026-12-22 08:00 | 650 | 14 | 9100 | 648 | 2.37 | 388 | 2.37 | 10.27 | no | – |
| 26-3206 | Black pepper, whole | 2026-12-22 16:00 | 1150 | 14 | 16100 | 834 | 4.79 | 604 | 4.79 | 18.3617 | yes | 2 |
| 26-3207 | Dehydrated onion, minced | 2026-12-23 08:00 | 750 | 13 | 9750 | 648 | 2.37 | 473 | 2.37 | 6.9125 | no | – |
| 26-3208 | Rawhide chews | 2026-12-22 16:00 | 600 | 14 | 8400 | 648 | 2.37 | 474 | 2.35 | 7.031 | no | – |
| 26-3209 | Laboratory rodent diet | 2026-12-23 08:00 | 1450 | 13 | 18850 | 179 | 9.52 | 0 | 0 | 28.4013 | yes | 3 |
| 26-3210 | Frozen chicken thighs | 2026-12-18 18:00 | 2500 | 18 | 45000 | 149 | 1.44 | 0 | 0 | 3.576 | no | – |
| 26-3211 | Ground beef patties | 2026-12-17 20:00 | 4000 | 19 | 76000 | 133 | 1.03 | 0 | 0 | 2.2832 | no | – |
| 26-3212 | Whey protein concentrate | 2026-12-23 16:00 | 1100 | 13 | 14300 | – | – | – | – | – | not a choice | – |
| 26-3213 | Aseptic bag-in-box liners | 2026-12-23 16:00 | 1000 | 13 | 13000 | 339 | 4.05 | 0 | 0 | 22.8825 | yes | 1 |
| 26-3214 | Syringes, 10 mL | 2026-12-23 16:00 | 2100 | 13 | 27300 | 469 | 5.24 | 0 | 0 | 40.9593 | yes | 4 |
| Only three lots cost less than 26-3213 to move: petri dishes, rawhide and onion. None of them frees enough hours alone, and any two of them cost at least \$17,500. Running a lot a day or more late before the shutdown does not free cell hours. So \$13,000 is the least that has to be paid, and with … |   |   |   |   |   |   |   |   |   |   |   |   |
| Rodent diet 26-3209 also costs more (\$18,850) and the order book says the colonies have feed only through 28 Dec with no second source. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Late charges through 5 Jan |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Product | Cost \$ | Why |   |   |   |   |   |   |   |   |   |
| 26-3213 | Aseptic bag-in-box liners | 13000 | Our choice. Lowest cost that makes the block fit. |   |   |   |   |   |   |   |   |   |
| 26-3204 | Arthroplasty instrument kits | 49000 | No timer meets both dose limits on the new source, so no schedule avoids it. Runs on at \$3,500 a day after 5 Jan until solved. |   |   |   |   |   |   |   |   |   |
| 26-3212 | Whey protein concentrate | 14300 | Not a permitted food use. Most it could be if the contract charge is applied to 5 Jan. Scheduling to settle with the customer. |   |   |   |   |   |   |   |   |   |
| Total |   | 76300 |   |   |   |   |   |   |   |   |   |   |
| 4. 26-3213 in January (provisional, first block after restart) |   |   |   |   |   |   |   |   |   |   |   |   |
| First carrier in |   | 2027-01-04 06:00 |   |   |   |   |   |   |   |   |   |   |
| Carriers + 39 periods |   | 339 |   |   |   |   |   |   |   |   |   |   |
| Timer set, min |   | 4.07 |   |   |   |   |   |   |   |   |   |   |
| Last carrier out |   | 2027-01-05 04:59 |   |   |   |   |   |   |   |   |   |   |
| Release (+6 h). Truck on 5 Jan must be after this. |   | 2027-01-05 10:59 |   |   |   |   |   |   |   |   |   |   |
| Timer check |   | ok |   |   |   |   |   |   |   |   |   |   |

**Sheet: Quoted timers**

| Scheduling's quoted timers against the new dose map |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Quoted = November timer x 0.808. The curie ratio is right. The timers are not, because dose did not rise in step with curies. |   |   |   |   |   |   |   |   |   |   |
| Lot | Product | Quoted timer, min | Lowest timer, min | Highest timer, min | Short by | Dmin at quoted timer kGy | Spec minimum kGy | Planning minimum kGy | At the quoted timer | Use for quotes instead, min |
| 26-3201 | Surgical drape packs | 4.36 | 4.5326 | 6.3577 | 0.0381 | 25.2505 | 25 | 26.25 | Below planning minimum | 4.54 |
| 26-3202 | IV extension sets | 4.57 | 4.7839 | 5.1838 | 0.0447 | 25.0762 | 25 | 26.25 | Below planning minimum | 4.79 |
| 26-3203 | Hydrogel wound dressings | 6.41 | 6.8542 | 8.2053 | 0.0648 | 24.549 | 25 | 26.25 | Below spec minimum | 6.86 |
| 26-3204 | Arthroplasty instrument kits | 5.89 | 6.2566 | 6.1039 | 0.0586 | 24.7121 | 25 | 26.25 | Below spec minimum | none, does not run |
| 26-3205 | Petri dishes, 100 mm | 2.15 | 2.242 | 3.2448 | 0.041 | 12.0829 | 12 | 12.6 | Below planning minimum | 2.25 |
| 26-3206 | Black pepper, whole | 4.32 | 4.6776 | 6.2554 | 0.0765 | 11.6367 | 12 | 12.6 | Below spec minimum | 4.68 |
| 26-3207 | Dehydrated onion, minced | 2.17 | 2.348 | 3.1376 | 0.0758 | 5.8225 | 6 | 6.3 | Below spec minimum | 2.35 |
| 26-3208 | Rawhide chews | 2.23 | 2.3626 | 7.3176 | 0.0561 | 9.9107 | 10 | 10.5 | Below spec minimum | 2.37 |
| 26-3209 | Laboratory rodent diet | 8.78 | 9.5149 | 10.2785 | 0.0772 | 24.2225 | 25 | 26.25 | Below spec minimum | 9.52 |
| 26-3210 | Frozen chicken thighs | 1.32 | 1.4328 | 1.6378 | 0.0787 | 2.902 | 3 | 3.15 | Below spec minimum | 1.44 |
| 26-3211 | Ground beef patties | 0.95 | 1.0254 | 1.089 | 0.0735 | 1.9456 | 2 | 2.1 | Below spec minimum | 1.03 |
| 26-3212 | Whey protein concentrate | 2.07 | 2.2439 | 2.7283 | 0.0775 | 4.8431 | 5 | 5.25 | Below spec minimum | none, does not run |
| 26-3213 | Aseptic bag-in-box liners | 3.78 | 4.0661 | 5.664 | 0.0704 | 14.6419 | 15 | 15.75 | Below spec minimum | 4.07 |
| 26-3214 | Syringes, 10 mL | 4.97 | 5.2379 | 6.1846 | 0.0511 | 24.9075 | 25 | 26.25 | Below spec minimum | 5.24 |
| Lots whose quoted timer is below the planning minimum |   |   |   |   |   | 14 |   |   |   |   |
| Of those, lots that would be under the specification minimum |   |   |   |   |   | 11 |   |   |   |   |
| Why the scaling fails |   |   |   |   |   |   |   |   |   |   |
| Density g/cm3 |   | Curies up by, 16 Nov to 6 Dec | Dmin factor up by | Dmax factor up by |   |   |   |   |   |   |
| 0.08 |   | 0.241 | 0.196 | 0.216 |   |   |   |   |   |   |
| 0.16 |   | 0.241 | 0.182 | 0.2214 |   |   |   |   |   |   |
| 0.28 |   | 0.241 | 0.1632 | 0.2305 |   |   |   |   |   |   |
| 0.44 |   | 0.241 | 0.1465 | 0.2357 |   |   |   |   |   |   |
| 0.58 |   | 0.241 | 0.1348 | 0.2349 |   |   |   |   |   |   |
| All 76 new pencils went into centre modules M3 and M4. That raises the dose at the carrier face at mid-height (Dmax zone) almost as much as the curies. The mid-depth bottom edge (Dmin zone) gains less, and in dense product least of all. Dmin sets the lowest timer. Scaling by curies is only good … |   |   |   |   |   |   |   |   |   |   |

**Sheet: Lot factors**

| Density and dose rate factors for each lot, at the OQ date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Density from carton weight and size. The log of the factor is interpolated between the two mapped densities, then multiplied by the Kmin and Kmax on the specification. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Product | Spec | Carton L in | Carton W in | Carton H in | Gross lb / carton | Cartons / carrier | Cartons | Carriers | Density g/cm3 | Approved from | Approved to | In range | Mapped density below | Mapped density above |
| 26-3201 | Surgical drape packs | PS-118 | 24 | 16 | 12 | 18.3 | 14 | 4060 | 290 | 0.11 | 0.08 | 0.12 | yes | 0.08 | 0.16 |
| 26-3202 | IV extension sets | PS-204 | 20 | 16 | 12 | 18.1 | 16 | 4400 | 275 | 0.13 | 0.11 | 0.15 | yes | 0.08 | 0.16 |
| 26-3203 | Hydrogel wound dressings | PS-211 | 16 | 12 | 10 | 20.1 | 32 | 6880 | 215 | 0.29 | 0.26 | 0.32 | yes | 0.28 | 0.44 |
| 26-3204 | Arthroplasty instrument kits | PS-231 | 24 | 20 | 12 | 52 | 10 | 1120 | 112 | 0.25 | 0.22 | 0.27 | yes | 0.16 | 0.28 |
| 26-3205 | Petri dishes, 100 mm | PS-087 | 22 | 18 | 14 | 24.6 | 10 | 2600 | 260 | 0.123 | 0.1 | 0.14 | yes | 0.08 | 0.16 |
| 26-3206 | Black pepper, whole | PS-142 | 18 | 14 | 12 | 48.3 | 20 | 4500 | 225 | 0.442 | 0.4 | 0.48 | yes | 0.44 | 0.58 |
| 26-3207 | Dehydrated onion, minced | PS-139 | 20 | 15 | 12 | 57.6 | 16 | 2720 | 170 | 0.443 | 0.4 | 0.48 | yes | 0.44 | 0.58 |
| 26-3208 | Rawhide chews | PS-156 | 24 | 18 | 14 | 48.4 | 10 | 1740 | 174 | 0.222 | 0.19 | 0.25 | yes | 0.16 | 0.28 |
| 26-3209 | Laboratory rodent diet | PS-160 | 24 | 16 | 6 | 36 | 26 | 3640 | 140 | 0.432 | 0.4 | 0.46 | yes | 0.28 | 0.44 |
| 26-3210 | Frozen chicken thighs | PS-171 | 20 | 14 | 8 | 42.5 | 26 | 2860 | 110 | 0.525 | 0.5 | 0.56 | yes | 0.44 | 0.58 |
| 26-3211 | Ground beef patties | PS-174 | 16 | 12 | 9 | 34.6 | 34 | 3196 | 94 | 0.554 | 0.5 | 0.58 | yes | 0.44 | 0.58 |
| 26-3212 | Whey protein concentrate | PS-246 | 22 | 16 | 7 | 44.5 | 24 | 2880 | 120 | 0.5 | 0.46 | 0.54 | yes | 0.44 | 0.58 |
| 26-3213 | Aseptic bag-in-box liners | PS-193 | 24 | 20 | 10 | 49 | 12 | 3600 | 300 | 0.283 | 0.26 | 0.31 | yes | 0.28 | 0.44 |
| 26-3214 | Syringes, 10 mL | PS-209 | 22 | 16 | 14 | 30.2 | 12 | 5160 | 430 | 0.17 | 0.15 | 0.19 | yes | 0.16 | 0.28 |
| 26-3187 | Suction canister liners | PS-121 | 22 | 16 | 12 | 23.2 | 14 | 1680 | 120 | 0.152 | 0.13 | 0.17 | yes | 0.08 | 0.16 |

… (more columns in the original file)

**Sheet: Dose factors**

| Dose rate factors by mapped density, uniform load, at the OQ date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Position means come from OQ readings. Lowest mean is the Dmin zone, highest is the Dmax zone. Factor = mean / 4.80 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Effective temperature of each run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Density g/cm3 | Load | Carrier low C | Carrier high C | Effective C | Temperature divisor |   |   |   |   |   |   |   |   |
| OQ26-1 | 0.08 | Foam board | 13.5 | 38 | 29.8333 | 1.0068 |   |   |   |   |   |   |   |   |
| OQ26-2 | 0.16 | Corrugated stack | 13 | 40.5 | 31.3333 | 1.0089 |   |   |   |   |   |   |   |   |
| OQ26-3 | 0.28 | Particle board, spaced | 14 | 43.5 | 33.6667 | 1.0121 |   |   |   |   |   |   |   |   |
| OQ26-4 | 0.44 | Particle board | 13.5 | 46 | 35.1667 | 1.0142 |   |   |   |   |   |   |   |   |
| OQ26-5 | 0.58 | Particle board, dense | 14 | 48.5 | 37 | 1.0168 |   |   |   |   |   |   |   |   |
| 2. Factors at each mapped density, 6 Dec 2026 12:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Density g/cm3 | Dmin zone | Dmin mean kGy | Dmax zone | Dmax mean kGy | Dmin factor kGy/min | Dmax factor kGy/min | ln Dmin factor | ln Dmax factor | Dmax / Dmin | Nov Dmin factor | Nov Dmax factor | Nov Dmax / Dmin | Dmin change | Dmax change |
| 0.08 | X2Y1Z1 | 30.3699 | X1Y2Z2 | 37.1801 | 6.3271 | 7.7459 | 1.8448 | 2.0472 | 1.2242 | 5.29 | 6.37 | 1.2042 | 0.196 | 0.216 |
| 0.16 | X2Y1Z1 | 25.5317 | X1Y2Z2 | 33.1843 | 5.3191 | 6.9134 | 1.6713 | 1.9335 | 1.2997 | 4.5 | 5.66 | 1.2578 | 0.182 | 0.2214 |
| 0.28 | X2Y1Z1 | 19.3181 | X1Y2Z2 | 28.0548 | 4.0246 | 5.8447 | 1.3924 | 1.7655 | 1.4523 | 3.46 | 4.75 | 1.3728 | 0.1632 | 0.2305 |
| 0.44 | X2Y1Z1 | 13.0424 | X1Y2Z2 | 22.2431 | 2.7172 | 4.634 | 0.9996 | 1.5334 | 1.7054 | 2.37 | 3.75 | 1.5823 | 0.1465 | 0.2357 |
| 0.58 | X2Y1Z1 | 9.26 | X1Y2Z2 | 18.0203 | 1.9292 | 3.7542 | 0.6571 | 1.3229 | 1.946 | 1.7 | 3.04 | 1.7882 | 0.1348 | 0.2349 |
| November factors are at 16 Nov 2026 from the November timer sheet. The reload raised Dmax by 22 to 24 % at every density but Dmin by only 13 to 20 %, least in dense product. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Mean corrected dose at each grid position, kGy (three carriers, void pellet left out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grid position | OQ26-1 | OQ26-2 | OQ26-3 | OQ26-4 | OQ26-5 |   |   |   |   |   |   |   |   |   |
| X1Y1Z1 | 35.1843 | 30.9779 | 25.5876 | 19.4961 | 15.5121 |   |   |   |   |   |   |   |   |   |
| X1Y1Z2 | 35.9636 | 31.6065 | 26.2614 | 20.138 | 16.2871 |   |   |   |   |   |   |   |   |   |
| X1Y1Z3 | 35.2436 | 30.7662 | 25.3659 | 19.459 | 15.5809 |   |   |   |   |   |   |   |   |   |
| X1Y2Z1 | 36.0481 | 31.6687 | 26.3783 | 20.5606 | 16.4914 |   |   |   |   |   |   |   |   |   |
| X1Y2Z2 | 37.1801 | 33.1843 | 28.0548 | 22.2431 | 18.0203 |   |   |   |   |   |   |   |   |   |
| X1Y2Z3 | 36.3432 | 32.1543 | 26.78 | 20.7275 | 16.7298 |   |   |   |   |   |   |   |   |   |
| X1Y3Z1 | 35.5134 | 31.0441 | 25.4792 | 19.6679 | 15.6603 |   |   |   |   |   |   |   |   |   |
| X1Y3Z2 | 36.2277 | 32.0891 | 26.5921 | 20.8298 | 16.8165 |   |   |   |   |   |   |   |   |   |
| X1Y3Z3 | 35.6468 | 31.5465 | 26.2308 | 20.0118 | 16.1152 |   |   |   |   |   |   |   |   |   |
| X2Y1Z1 | 30.3699 | 25.5317 | 19.3181 | 13.0424 | 9.26 |   |   |   |   |   |   |   |   |   |
| X2Y1Z2 | 31.8799 | 26.9606 | 20.8672 | 14.7936 | 11.1008 |   |   |   |   |   |   |   |   |   |
| X2Y1Z3 | 31.1726 | 26.5113 | 20.1251 | 14.1204 | 10.2566 |   |   |   |   |   |   |   |   |   |
| X2Y2Z1 | 32.2331 | 27.7847 | 21.8344 | 15.6036 | 11.801 |   |   |   |   |   |   |   |   |   |
| X2Y2Z2 | 32.8178 | 28.3909 | 22.3999 | 16.4706 | 12.5345 |   |   |   |   |   |   |   |   |   |
| X2Y2Z3 | 32.3994 | 27.7767 | 21.8662 | 15.6839 | 11.8929 |   |   |   |   |   |   |   |   |   |
| X2Y3Z1 | 31.4984 | 26.6377 | 20.4818 | 14.3821 | 10.555 |   |   |   |   |   |   |   |   |   |
| X2Y3Z2 | 32.9232 | 28.2275 | 22.1868 | 16.0179 | 12.1051 |   |   |   |   |   |   |   |   |   |
| X2Y3Z3 | 32.1156 | 27.1654 | 21.2874 | 15.3289 | 11.2817 |   |   |   |   |   |   |   |   |   |
| X3Y1Z1 | 34.9636 | 30.5165 | 25.0659 | 19.0777 | 15.0483 |   |   |   |   |   |   |   |   |   |
| X3Y1Z2 | 35.4423 | 31.3033 | 25.9408 | 19.9261 | 16.0285 |   |   |   |   |   |   |   |   |   |
| X3Y1Z3 | 34.762 | 30.3671 | 24.9981 | 18.9818 | 14.8489 |   |   |   |   |   |   |   |   |   |
| X3Y2Z1 | 35.6289 | 31.6855 | 26.2912 | 20.1737 | 16.115 |   |   |   |   |   |   |   |   |   |
| X3Y2Z2 | 36.0663 | 32.0024 | 26.9883 | 20.9945 | 16.947 |   |   |   |   |   |   |   |   |   |
| X3Y2Z3 | 35.6451 | 31.3158 | 26.0366 | 20 | 16.0828 |   |   |   |   |   |   |   |   |   |
| X3Y3Z1 | 35.1014 | 30.5936 | 25.2671 | 19.2886 | 15.3924 |   |   |   |   |   |   |   |   |   |
| X3Y3Z2 | 35.7868 | 31.4525 | 26.1766 | 20.3883 | 16.2501 |   |   |   |   |   |   |   |   |   |
| X3Y3Z3 | 35.1399 | 31.0599 | 25.563 | 19.4433 | 15.5675 |   |   |   |   |   |   |   |   |   |

**Sheet: OQ readings**

| OQ 2026-12 alanine readings worked up to dose |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R = signal / mass.  Dose at 25 C = 4.100 R + 0.0520 R2.  Corrected dose = dose / (1 + 0.0014 x (effective temperature - 25)). |   |   |   |   |   |   |   |   |   |   |   |
| Run | Density g/cm3 | Carrier replicate | Grid position | Pellet | Mass mg | EPR signal mV | R mV/mg | Dose at 25 C kGy | Temperature divisor | Corrected dose kGy | Comment |
| OQ26-1 | 0.08 | 1 | X1Y1Z1 | AL-40211 | 64.6 | 507.4 | 7.8545 | 35.4114 | 1.0068 | 35.1734 |   |
| OQ26-1 | 0.08 | 1 | X1Y1Z2 | AL-40212 | 64.7 | 521 | 8.0526 | 36.3873 | 1.0068 | 36.1428 |   |
| OQ26-1 | 0.08 | 1 | X1Y1Z3 | AL-40213 | 64.9 | 509.9 | 7.8567 | 35.4223 | 1.0068 | 35.1842 |   |
| OQ26-1 | 0.08 | 1 | X1Y2Z1 | AL-40214 | 64.2 | 517.3 | 8.0576 | 36.4124 | 1.0068 | 36.1677 |   |
| OQ26-1 | 0.08 | 1 | X1Y2Z2 | AL-40215 | 65.1 | 534.7 | 8.2135 | 37.1834 | 1.0068 | 36.9335 |   |
| OQ26-1 | 0.08 | 1 | X1Y2Z3 | AL-40216 | 64.7 | 522.3 | 8.0726 | 36.4865 | 1.0068 | 36.2413 |   |
| OQ26-1 | 0.08 | 1 | X1Y3Z1 | AL-40217 | 64.1 | 506.8 | 7.9064 | 35.6668 | 1.0068 | 35.4271 |   |
| OQ26-1 | 0.08 | 1 | X1Y3Z2 | AL-40218 | 64.8 | 520.8 | 8.037 | 36.3107 | 1.0068 | 36.0667 |   |
| OQ26-1 | 0.08 | 1 | X1Y3Z3 | AL-40219 | 64.3 | 509.9 | 7.93 | 35.7831 | 1.0068 | 35.5426 |   |
| OQ26-1 | 0.08 | 1 | X2Y1Z1 | AL-40220 | 64.6 | 442.7 | 6.8529 | 30.5391 | 1.0068 | 30.3339 |   |
| OQ26-1 | 0.08 | 1 | X2Y1Z2 | AL-40221 | 65.1 | 468.2 | 7.192 | 32.177 | 1.0068 | 31.9607 |   |
| OQ26-1 | 0.08 | 1 | X2Y1Z3 | AL-40222 | 64.4 | 451.1 | 7.0047 | 31.2705 | 1.0068 | 31.0603 |   |
| OQ26-1 | 0.08 | 1 | X2Y2Z1 | AL-40223 | 64.7 | 468.3 | 7.238 | 32.4001 | 1.0068 | 32.1823 |   |
| OQ26-1 | 0.08 | 1 | X2Y2Z2 | AL-40224 | 64.4 | 472.2 | 7.3323 | 32.8581 | 1.0068 | 32.6372 |   |
| OQ26-1 | 0.08 | 1 | X2Y2Z3 | AL-40225 | 65.2 | 480.4 | 7.3681 | 33.0322 | 1.0068 | 32.8102 |   |
| OQ26-1 | 0.08 | 1 | X2Y3Z1 | AL-40226 | 63.9 | 454.3 | 7.1095 | 31.7775 | 1.0068 | 31.5639 |   |
| OQ26-1 | 0.08 | 1 | X2Y3Z2 | AL-40227 | 64.9 | 480.3 | 7.4006 | 33.1905 | 1.0068 | 32.9674 |   |
| OQ26-1 | 0.08 | 1 | X2Y3Z3 | AL-40228 | 64.3 | 464 | 7.2162 | 32.2941 | 1.0068 | 32.0771 |   |
| OQ26-1 | 0.08 | 1 | X3Y1Z1 | AL-40229 | 63.9 | 496 | 7.7621 | 34.9578 | 1.0068 | 34.7228 |   |
| OQ26-1 | 0.08 | 1 | X3Y1Z2 | AL-40230 | 65 | 517.1 | 7.9554 | 35.9081 | 1.0068 | 35.6667 |   |
| OQ26-1 | 0.08 | 1 | X3Y1Z3 | AL-40231 | 64.2 | 502.8 | 7.8318 | 35.2998 | 1.0068 | 35.0625 |   |
| OQ26-1 | 0.08 | 1 | X3Y2Z1 | AL-40232 | 64.4 | 514.4 | 7.9876 | 36.0667 | 1.0068 | 35.8243 |   |
| OQ26-1 | 0.08 | 1 | X3Y2Z2 | AL-40233 | 65.1 | 523.6 | 8.043 | 36.3402 | 1.0068 | 36.096 |   |
| OQ26-1 | 0.08 | 1 | X3Y2Z3 | AL-40234 | 65.6 | 518.8 | 7.9085 | 35.6773 | 1.0068 | 35.4375 |   |
| OQ26-1 | 0.08 | 1 | X3Y3Z1 | AL-40235 | 64.2 | 504.7 | 7.8614 | 35.4453 | 1.0068 | 35.207 |   |
| OQ26-1 | 0.08 | 1 | X3Y3Z2 | AL-40236 | 64.5 | 515.7 | 7.9953 | 36.1051 | 1.0068 | 35.8624 |   |
| OQ26-1 | 0.08 | 1 | X3Y3Z3 | AL-40237 | 63.9 | 502 | 7.856 | 35.419 | 1.0068 | 35.1809 |   |
| OQ26-1 | 0.08 | 2 | X1Y1Z1 | AL-40238 | 64.7 | 506.1 | 7.8223 | 35.253 | 1.0068 | 35.0161 |   |
| OQ26-1 | 0.08 | 2 | X1Y1Z2 | AL-40239 | 64.2 | 514.4 | 8.0125 | 36.1895 | 1.0068 | 35.9462 |   |
| OQ26-1 | 0.08 | 2 | X1Y1Z3 | AL-40240 | 64.8 | 509.3 | 7.8596 | 35.4364 | 1.0068 | 35.1982 |   |
| OQ26-1 | 0.08 | 2 | X1Y2Z1 | AL-40241 | 64.2 | 516.7 | 8.0483 | 36.3663 | 1.0068 | 36.1218 |   |
| OQ26-1 | 0.08 | 2 | X1Y2Z2 | AL-40242 | 64.1 | 533 | 8.3151 | 37.6874 | 1.0068 | 37.4341 |   |
| OQ26-1 | 0.08 | 2 | X1Y2Z3 | AL-40243 | 64.7 | 526.4 | 8.136 | 36.7998 | 1.0068 | 36.5524 |   |
| OQ26-1 | 0.08 | 2 | X1Y3Z1 | AL-40244 | 64.6 | 511.6 | 7.9195 | 35.7313 | 1.0068 | 35.4912 |   |
| OQ26-1 | 0.08 | 2 | X1Y3Z2 | AL-40245 | 64.1 | 514 | 8.0187 | 36.2203 | 1.0068 | 35.9769 |   |
| OQ26-1 | 0.08 | 2 | X1Y3Z3 | AL-40246 | 64.5 | 512.8 | 7.9504 | 35.8834 | 1.0068 | 35.6423 |   |
| OQ26-1 | 0.08 | 2 | X2Y1Z1 | AL-40247 | 64.7 | 445.8 | 6.8903 | 30.7188 | 1.0068 | 30.5123 |   |
| OQ26-1 | 0.08 | 2 | X2Y1Z2 | AL-40248 | 64.5 | 460.3 | 7.1364 | 31.9077 | 1.0068 | 31.6932 |   |
| OQ26-1 | 0.08 | 2 | X2Y1Z3 | AL-40249 | 64.3 | 451.4 | 7.0202 | 31.3456 | 1.0068 | 31.135 |   |
| OQ26-1 | 0.08 | 2 | X2Y2Z1 | AL-40250 | 64.1 | 464.2 | 7.2418 | 32.4185 | 1.0068 | 32.2006 |   |
| OQ26-1 | 0.08 | 2 | X2Y2Z2 | AL-40251 | 64.2 | 474.5 | 7.391 | 33.1435 | 1.0068 | 32.9208 |   |
| OQ26-1 | 0.08 | 2 | X2Y2Z3 | AL-40252 | 64.3 | 468.1 | 7.2799 | 32.6036 | 1.0068 | 32.3845 |   |
| OQ26-1 | 0.08 | 2 | X2Y3Z1 | AL-40253 | 65.1 | 461.4 | 7.0876 | 31.6711 | 1.0068 | 31.4583 |   |
| OQ26-1 | 0.08 | 2 | X2Y3Z2 | AL-40254 | 64.4 | 477.8 | 7.4193 | 33.2813 | 1.0068 | 33.0576 |   |
| OQ26-1 | 0.08 | 2 | X2Y3Z3 | AL-40255 | 64.7 | 469.1 | 7.2504 | 32.4601 | 1.0068 | 32.242 |   |
| OQ26-1 | 0.08 | 2 | X3Y1Z1 | AL-40256 | 64.7 | 506.3 | 7.8253 | 35.2682 | 1.0068 | 35.0312 |   |
| OQ26-1 | 0.08 | 2 | X3Y1Z2 | AL-40257 | 65.2 | 515.5 | 7.9064 | 35.667 | 1.0068 | 35.4273 |   |
| OQ26-1 | 0.08 | 2 | X3Y1Z3 | AL-40258 | 64.5 | 498.2 | 7.724 | 34.7709 | 1.0068 | 34.5372 |   |
| OQ26-1 | 0.08 | 2 | X3Y2Z1 | AL-40259 | 64.2 | 507.3 | 7.9019 | 35.6445 | 1.0068 | 35.4049 |   |
| OQ26-1 | 0.08 | 2 | X3Y2Z2 | AL-40260 | 64.8 | 522.2 | 8.0586 | 36.4174 | 1.0068 | 36.1726 |   |
| OQ26-1 | 0.08 | 2 | X3Y2Z3 | AL-40261 | 64.7 | 514.6 | 7.9536 | 35.8994 | 1.0068 | 35.6581 |   |
| OQ26-1 | 0.08 | 2 | X3Y3Z1 | AL-40262 | 63 | 491.4 | 7.8 | 35.1437 | 1.0068 | 34.9075 |   |
| OQ26-1 | 0.08 | 2 | X3Y3Z2 | AL-40263 | 64.7 | 513.9 | 7.9428 | 35.8461 | 1.0068 | 35.6052 |   |
| OQ26-1 | 0.08 | 2 | X3Y3Z3 | AL-40264 | 64.5 | 506.2 | 7.8481 | 35.3798 | 1.0068 | 35.142 |   |
| OQ26-1 | 0.08 | 3 | X1Y1Z1 | AL-40265 | 64.7 | 510.7 | 7.8934 | 35.6026 | 1.0068 | 35.3633 |   |
| OQ26-1 | 0.08 | 3 | X1Y1Z2 | AL-40266 | 64.6 | 515.7 | 7.983 | 36.044 | 1.0068 | 35.8018 |   |
| OQ26-1 | 0.08 | 3 | X1Y1Z3 | AL-40267 | 64.7 | 510.5 | 7.8903 | 35.5874 | 1.0068 | 35.3482 |   |

… (348 more rows in the original file)

**Sheet: Curies**

| Cobalt-60 in the rack |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each pencil decayed from noon on its certificate date. Only pencils with status "In rack" count. |   |   |   |   |   |   |   |   |   |
| Series | Pencils in rack | Pencils in pool basket | Curies in rack, Mon 14 Dec 06:00 | Curies in basket, not counted |   |   |   |   |   |
| N | 32 | 0 | 54487.6 | 0 |   |   |   |   |   |
| R | 132 | 4 | 423685 | 12804.5 |   |   |   |   |   |
| T | 160 | 0 | 890901 | 0 |   |   |   |   |   |
| V | 186 | 0 | 1,651,468.02 | 0 |   |   |   |   |   |
| X | 76 | 4 | 908173 | 48058.6 |   |   |   |   |   |
| In rack, Monday 06:00 | 586 | 8 | 3,928,713.80 | 60863.1 |   |   |   |   |   |
| Check: same method on the November rack |   |   | 3,174,731.82 | The 72 removed pencils put back, X-series left out, at 16 Nov 2026 12:00 |   |   |   |   |   |
| November timer sheet says |   |   | 3174732 |   |   |   |   |   |   |
| Ratio November / Monday |   |   | 0.8081 | Scheduling used 0.808 |   |   |   |   |   |
| Rack time for the run |   |   | 2026-12-14 06:00 |   |   |   |   |   |   |
| Time of the November total |   |   | 2026-11-16 12:00 |   |   |   |   |   |   |
| Serial | Capsule | Certificate date | Certified activity | Unit | Rack-Module-Slot | Status | Certified Ci | Ci on Mon 14 Dec 06:00 | Ci in rack 16 Nov 12:00 |
| N3102 | C-188 | 2012-05-15 | 11637 | Ci |   | Removed 3 Dec 2026 | 11637 | 0 | 1727.67 |
| N3105 | C-188 | 2012-05-15 | 11599 | Ci |   | Removed 3 Dec 2026 | 11599 | 0 | 1722.02 |
| N3106 | C-188 | 2012-05-15 | 11415 | Ci |   | Removed 3 Dec 2026 | 11415 | 0 | 1694.71 |
| N3109 | C-188 | 2012-05-15 | 11754 | Ci |   | Removed 3 Dec 2026 | 11754 | 0 | 1745.04 |
| N3112 | C-188 | 2012-05-15 | 11437 | Ci |   | Removed 3 Dec 2026 | 11437 | 0 | 1697.97 |
| N3114 | C-188 | 2012-05-15 | 11411 | Ci |   | Removed 3 Dec 2026 | 11411 | 0 | 1694.11 |
| N3116 | C-188 | 2012-05-15 | 11500 | Ci |   | Removed 3 Dec 2026 | 11500 | 0 | 1707.33 |
| N3118 | C-188 | 2012-05-15 | 11765 | Ci |   | Removed 3 Dec 2026 | 11765 | 0 | 1746.67 |
| N3120 | C-188 | 2012-05-15 | 11524 | Ci |   | Removed 3 Dec 2026 | 11524 | 0 | 1710.89 |
| N3122 | C-188 | 2012-05-15 | 11524 | Ci |   | Removed 3 Dec 2026 | 11524 | 0 | 1710.89 |
| N3125 | C-188 | 2012-05-15 | 11726 | Ci |   | Removed 3 Dec 2026 | 11726 | 0 | 1740.88 |
| N3128 | C-188 | 2012-05-15 | 11488 | Ci |   | Removed 3 Dec 2026 | 11488 | 0 | 1705.55 |
| N3131 | C-188 | 2012-05-15 | 11540 | Ci |   | Removed 3 Dec 2026 | 11540 | 0 | 1713.27 |
| N3134 | C-188 | 2012-05-15 | 11621 | Ci |   | Removed 3 Dec 2026 | 11621 | 0 | 1725.29 |
| N3137 | C-188 | 2012-05-15 | 11562 | Ci |   | Removed 3 Dec 2026 | 11562 | 0 | 1716.53 |
| N3139 | C-188 | 2012-05-15 | 11651 | Ci |   | Removed 3 Dec 2026 | 11651 | 0 | 1729.74 |
| N3140 | C-188 | 2012-05-15 | 11709 | Ci |   | Removed 3 Dec 2026 | 11709 | 0 | 1738.36 |
| N3143 | C-188 | 2012-05-15 | 11512 | Ci |   | Removed 3 Dec 2026 | 11512 | 0 | 1709.11 |
| N3144 | C-188 | 2012-05-15 | 11875 | Ci |   | Removed 3 Dec 2026 | 11875 | 0 | 1763 |
| N3147 | C-188 | 2012-05-15 | 11574 | Ci |   | Removed 3 Dec 2026 | 11574 | 0 | 1718.31 |
| N3149 | C-188 | 2012-05-15 | 11661 | Ci |   | Removed 3 Dec 2026 | 11661 | 0 | 1731.23 |
| N3152 | C-188 | 2012-05-15 | 11520 | Ci |   | Removed 3 Dec 2026 | 11520 | 0 | 1710.3 |
| N3155 | C-188 | 2012-05-15 | 11476 | Ci |   | Removed 3 Dec 2026 | 11476 | 0 | 1703.76 |
| N3158 | C-188 | 2012-05-15 | 11834 | Ci |   | Removed 3 Dec 2026 | 11834 | 0 | 1756.91 |
| N3159 | C-188 | 2012-05-15 | 11446 | Ci |   | Removed 3 Dec 2026 | 11446 | 0 | 1699.31 |
| N3161 | C-188 | 2012-05-15 | 11609 | Ci |   | Removed 3 Dec 2026 | 11609 | 0 | 1723.51 |
| N3162 | C-188 | 2012-05-15 | 11387 | Ci |   | Removed 3 Dec 2026 | 11387 | 0 | 1690.55 |
| N3163 | C-188 | 2012-05-15 | 11600 | Ci |   | Removed 3 Dec 2026 | 11600 | 0 | 1722.17 |
| N3165 | C-188 | 2012-05-15 | 11589 | Ci |   | Removed 3 Dec 2026 | 11589 | 0 | 1720.54 |
| N3168 | C-188 | 2012-05-15 | 11805 | Ci |   | Removed 3 Dec 2026 | 11805 | 0 | 1752.61 |
| N3169 | C-188 | 2012-05-15 | 11619 | Ci |   | Removed 3 Dec 2026 | 11619 | 0 | 1724.99 |
| N3171 | C-188 | 2012-05-15 | 11611 | Ci |   | Removed 3 Dec 2026 | 11611 | 0 | 1723.81 |
| N3174 | C-188 | 2012-05-15 | 11738 | Ci |   | Removed 3 Dec 2026 | 11738 | 0 | 1742.66 |
| N3177 | C-188 | 2012-05-15 | 11680 | Ci |   | Removed 3 Dec 2026 | 11680 | 0 | 1734.05 |
| N3178 | C-188 | 2012-05-15 | 11412 | Ci |   | Removed 3 Dec 2026 | 11412 | 0 | 1694.26 |
| N3181 | C-188 | 2012-05-15 | 11523 | Ci |   | Removed 3 Dec 2026 | 11523 | 0 | 1710.74 |
| N3182 | C-188 | 2012-05-15 | 11523 | Ci |   | Removed 3 Dec 2026 | 11523 | 0 | 1710.74 |
| N3183 | C-188 | 2012-05-15 | 11388 | Ci |   | Removed 3 Dec 2026 | 11388 | 0 | 1690.7 |
| N3185 | C-188 | 2012-05-15 | 11713 | Ci |   | Removed 3 Dec 2026 | 11713 | 0 | 1738.95 |
| N3188 | C-188 | 2012-05-15 | 11636 | Ci |   | Removed 3 Dec 2026 | 11636 | 0 | 1727.52 |
| N3189 | C-188 | 2012-05-15 | 11661 | Ci |   | Removed 3 Dec 2026 | 11661 | 0 | 1731.23 |
| N3192 | C-188 | 2012-05-15 | 11669 | Ci |   | Removed 3 Dec 2026 | 11669 | 0 | 1732.42 |
| N3193 | C-188 | 2012-05-15 | 11541 | Ci |   | Removed 3 Dec 2026 | 11541 | 0 | 1713.41 |
| N3196 | C-188 | 2012-05-15 | 11760 | Ci |   | Removed 3 Dec 2026 | 11760 | 0 | 1745.93 |
| N3197 | C-188 | 2012-05-15 | 11799 | Ci |   | Removed 3 Dec 2026 | 11799 | 0 | 1751.72 |

… (621 more rows in the original file)

**Sheet: Lot 3187**

| Lot 26-3187, dose to each of the 120 carriers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Equivalent timer = sum over 40 positions of share x minutes with the rack up there.  Dose = equivalent timer x lot factor x decay. |   |   |   |   |   |   |   |   |   |   |
| Lot Dmin factor at the OQ date, kGy/min |   |   |   | 5.2498 |   |   |   |   |   |   |
| Lot Dmax factor at the OQ date, kGy/min |   |   |   | 7.2022 |   |   |   |   |   |   |
| Decay to 9 Dec 2026 02:00 |   |   |   | 0.9991 |   |   |   |   |   |   |
| PS-121 minimum, kGy |   |   |   | 25 |   |   |   |   |   |   |
| PS-121 maximum, kGy |   |   |   | 45 |   |   |   |   |   |   |
| Planning minimum (x 1.05) |   |   |   | 26.25 |   |   |   |   |   |   |
| Planning maximum (x 0.96) |   |   |   | 43.2 |   |   |   |   |   |   |
| Carriers below the planning minimum |   |   |   | 37 |   |   |   |   |   |   |
| first and last of them |   |   |   | 3187-043 to 3187-079 |   |   |   |   |   |   |
| Carriers below 25 kGy |   |   |   | 25 |   |   |   |   |   |   |
| first and last of them |   |   |   | 3187-049 to 3187-073 |   |   |   |   |   |   |
| Lowest Dmin, kGy |   |   |   | 21.3634 |   |   |   |   |   |   |
| in carrier |   |   |   | 3187-061 |   |   |   |   |   |   |
| Highest Dmax, kGy |   |   |   | 37.0809 |   |   |   |   |   |   |
| What the logs show. The rack was down 34 min from 02:10:49, as the shift note says. Dose loss did not come from that. |   |   |   |   |   |   |   |   |   |   |
| It came from the restart. The controller came back on recipe R-07, 2.60 min, and ran at that setting from 02:45:00 to 03:13:34, eleven indexes, before 5.15 min was put back. |   |   |   |   |   |   |   |   |   |   |
| Carriers passing the high-dose middle of the cell lost up to about a fifth of their dose. Carriers 001 and 120 missed it and 040 and 080 caught only the edge of it, so the four dosimeters could not show it. |   |   |   |   |   |   |   |   |   |   |
| Check against the routine dosimeters (A. Dean email, 10 Dec) |   |   |   |   |   |   |   |   |   |   |
| Carrier | Read Dmin | Read Dmax | Calc Dmin | Calc Dmax | Dmin calc / read | Dmax calc / read |   |   |   |   |
| 3187-001 | 27.1 | 37.2 | 27.0045 | 37.0473 | 0.9965 | 0.9959 |   |   |   |   |
| 3187-040 | 26.5 | 36.4 | 26.6014 | 36.4943 | 1.0038 | 1.0026 |   |   |   |   |
| 3187-080 | 26.4 | 36.2 | 26.2695 | 36.039 | 0.9951 | 0.9956 |   |   |   |   |
| 3187-120 | 26.9 | 36.9 | 27.0054 | 37.0485 | 1.0039 | 1.004 |   |   |   |   |
| If Quality considers a top-up pass for the low carriers (needs Quality's written approval, the SOP does not provide for it) |   |   |   |   |   |   |   |   |   |   |
| Extra Dmin the lowest carrier needs, kGy |   |   |   | 4.8866 |   |   |   |   |   |   |
| Timer for that, at 22 Dec, min (fastest index is 0.90) |   |   |   | 0.94 |   |   |   |   |   |   |
| Highest Dmax after the pass, kGy (planning maximum 43.20) |   |   |   | 42.5773 |   |   |   |   |   |   |
| Cell hours, 37 carriers |   |   |   | 1.1907 |   |   |   |   |   |   |
| Carrier | Index row of entry | Equivalent timer min | Dmin kGy | Dmax kGy | Result |   | No. | Planning min 26.25 | Spec min 25 | Dosimeter |
| 3187-001 | 8 | 5.1487 | 27.0045 | 37.0473 | meets SOP 4.1 |   | 1 | 26.25 | 25 | 27.1 |
| 3187-002 | 9 | 5.1489 | 27.0055 | 37.0487 | meets SOP 4.1 |   | 2 | 26.25 | 25 |   |
| 3187-003 | 10 | 5.1487 | 27.0049 | 37.0479 | meets SOP 4.1 |   | 3 | 26.25 | 25 |   |
| 3187-004 | 11 | 5.1484 | 27.003 | 37.0452 | meets SOP 4.1 |   | 4 | 26.25 | 25 |   |
| 3187-005 | 12 | 5.1489 | 27.0058 | 37.0491 | meets SOP 4.1 |   | 5 | 26.25 | 25 |   |
| 3187-006 | 13 | 5.1495 | 27.0091 | 37.0537 | meets SOP 4.1 |   | 6 | 26.25 | 25 |   |
| 3187-007 | 14 | 5.1503 | 27.013 | 37.0591 | meets SOP 4.1 |   | 7 | 26.25 | 25 |   |
| 3187-008 | 15 | 5.1507 | 27.0153 | 37.0622 | meets SOP 4.1 |   | 8 | 26.25 | 25 |   |
| 3187-009 | 16 | 5.1512 | 27.0177 | 37.0654 | meets SOP 4.1 |   | 9 | 26.25 | 25 |   |
| 3187-010 | 17 | 5.1515 | 27.0196 | 37.0681 | meets SOP 4.1 |   | 10 | 26.25 | 25 |   |
| 3187-011 | 18 | 5.1516 | 27.0197 | 37.0682 | meets SOP 4.1 |   | 11 | 26.25 | 25 |   |
| 3187-012 | 19 | 5.1511 | 27.0174 | 37.0651 | meets SOP 4.1 |   | 12 | 26.25 | 25 |   |
| 3187-013 | 20 | 5.151 | 27.017 | 37.0645 | meets SOP 4.1 |   | 13 | 26.25 | 25 |   |
| 3187-014 | 21 | 5.1505 | 27.0142 | 37.0607 | meets SOP 4.1 |   | 14 | 26.25 | 25 |   |
| 3187-015 | 22 | 5.1501 | 27.0122 | 37.0579 | meets SOP 4.1 |   | 15 | 26.25 | 25 |   |
| 3187-016 | 23 | 5.1503 | 27.0133 | 37.0594 | meets SOP 4.1 |   | 16 | 26.25 | 25 |   |
| 3187-017 | 24 | 5.1509 | 27.0162 | 37.0634 | meets SOP 4.1 |   | 17 | 26.25 | 25 |   |
| 3187-018 | 25 | 5.1509 | 27.0163 | 37.0635 | meets SOP 4.1 |   | 18 | 26.25 | 25 |   |
| 3187-019 | 26 | 5.1508 | 27.0157 | 37.0627 | meets SOP 4.1 |   | 19 | 26.25 | 25 |   |
| 3187-020 | 27 | 5.151 | 27.0167 | 37.0641 | meets SOP 4.1 |   | 20 | 26.25 | 25 |   |
| 3187-021 | 28 | 5.1514 | 27.0188 | 37.067 | meets SOP 4.1 |   | 21 | 26.25 | 25 |   |
| 3187-022 | 29 | 5.1513 | 27.0185 | 37.0665 | meets SOP 4.1 |   | 22 | 26.25 | 25 |   |
| 3187-023 | 30 | 5.1512 | 27.018 | 37.0659 | meets SOP 4.1 |   | 23 | 26.25 | 25 |   |
| 3187-024 | 31 | 5.1509 | 27.0163 | 37.0635 | meets SOP 4.1 |   | 24 | 26.25 | 25 |   |
| 3187-025 | 32 | 5.1506 | 27.0149 | 37.0616 | meets SOP 4.1 |   | 25 | 26.25 | 25 |   |
| 3187-026 | 33 | 5.1507 | 27.0153 | 37.0622 | meets SOP 4.1 |   | 26 | 26.25 | 25 |   |
| 3187-027 | 34 | 5.1511 | 27.0173 | 37.0649 | meets SOP 4.1 |   | 27 | 26.25 | 25 |   |
| 3187-028 | 35 | 5.1514 | 27.0187 | 37.0668 | meets SOP 4.1 |   | 28 | 26.25 | 25 |   |
| 3187-029 | 36 | 5.1508 | 27.0159 | 37.063 | meets SOP 4.1 |   | 29 | 26.25 | 25 |   |

… (91 more rows in the original file)

(1 chart on this sheet)

**Sheet: 3187 logs**

| Logs behind lot 26-3187 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Minutes with rack up = time to the next index, less any time the rack was down in between. |   |   |   |   |   |   |   |   |   |
| Index no | Local time | Carrier in | Carrier out | Minutes to next index | Minutes rack down | Minutes with rack up | Rack down while the lot was in the cell (rack log) |   |   |
| 41201 | 2026-12-08 19:04 | DUM-01 | DUM-11 | 5.1667 | 0 | 5.1667 | Cause | Rack down | Rack up |
| 41202 | 2026-12-08 19:09 | DUM-08 | DUM-18 | 5.1667 | 0 | 5.1667 | Trip, carrier position switch PS-17 | 2026-12-08 22:21 | 2026-12-08 22:27 |
| 41203 | 2026-12-08 19:14 | DUM-15 | DUM-25 | 5.1333 | 0 | 5.1333 | Utility power loss | 2026-12-09 02:10 | 2026-12-09 02:45 |
| 41204 | 2026-12-08 19:19 | DUM-22 | DUM-32 | 5.1667 | 0 | 5.1667 |   |   |   |
| 41205 | 2026-12-08 19:24 | DUM-29 | DUM-39 | 5.15 | 0 | 5.15 |   |   |   |
| 41206 | 2026-12-08 19:29 | DUM-36 | DUM-46 | 5.15 | 0 | 5.15 | Position contributions, OQ 2026-12 section 3 |   |   |
| 41207 | 2026-12-08 19:35 | DUM-43 | DUM-53 | 5.15 | 0 | 5.15 | Position | Share % |   |
| 41208 | 2026-12-08 19:40 | 3187-001 | DUM-02 | 5.1333 | 0 | 5.1333 | 1 | 0.59 |   |
| 41209 | 2026-12-08 19:45 | 3187-002 | DUM-09 | 5.1667 | 0 | 5.1667 | 2 | 0.75 |   |
| 41210 | 2026-12-08 19:50 | 3187-003 | DUM-16 | 5.1333 | 0 | 5.1333 | 3 | 0.91 |   |
| 41211 | 2026-12-08 19:55 | 3187-004 | DUM-23 | 5.1333 | 0 | 5.1333 | 4 | 1.05 |   |
| 41212 | 2026-12-08 20:00 | 3187-005 | DUM-30 | 5.15 | 0 | 5.15 | 5 | 1.16 |   |
| 41213 | 2026-12-08 20:06 | 3187-006 | DUM-37 | 5.15 | 0 | 5.15 | 6 | 1.2 |   |
| 41214 | 2026-12-08 20:11 | 3187-007 | DUM-44 | 5.15 | 0 | 5.15 | 7 | 1.18 |   |
| 41215 | 2026-12-08 20:16 | 3187-008 | DUM-51 | 5.1333 | 0 | 5.1333 | 8 | 1.09 |   |
| 41216 | 2026-12-08 20:21 | 3187-009 | DUM-58 | 5.1333 | 0 | 5.1333 | 9 | 0.96 |   |
| 41217 | 2026-12-08 20:26 | 3187-010 | DUM-07 | 5.1333 | 0 | 5.1333 | 10 | 0.83 |   |
| 41218 | 2026-12-08 20:31 | 3187-011 | DUM-14 | 5.1333 | 0 | 5.1333 | 11 | 2.25 |   |
| 41219 | 2026-12-08 20:36 | 3187-012 | DUM-21 | 5.1333 | 0 | 5.1333 | 12 | 3.05 |   |
| 41220 | 2026-12-08 20:41 | 3187-013 | DUM-28 | 5.1667 | 0 | 5.1667 | 13 | 3.85 |   |
| 41221 | 2026-12-08 20:47 | 3187-014 | DUM-35 | 5.1333 | 0 | 5.1333 | 14 | 4.49 |   |
| 41222 | 2026-12-08 20:52 | 3187-015 | DUM-42 | 5.15 | 0 | 5.15 | 15 | 4.94 |   |
| 41223 | 2026-12-08 20:57 | 3187-016 | DUM-49 | 5.1667 | 0 | 5.1667 | 16 | 5.11 |   |
| 41224 | 2026-12-08 21:02 | 3187-017 | DUM-56 | 5.1333 | 0 | 5.1333 | 17 | 4.98 |   |
| 41225 | 2026-12-08 21:07 | 3187-018 | DUM-05 | 5.1333 | 0 | 5.1333 | 18 | 4.58 |   |
| 41226 | 2026-12-08 21:12 | 3187-019 | DUM-12 | 5.15 | 0 | 5.15 | 19 | 3.91 |   |
| 41227 | 2026-12-08 21:18 | 3187-020 | DUM-19 | 5.1333 | 0 | 5.1333 | 20 | 3.12 |   |
| 41228 | 2026-12-08 21:23 | 3187-021 | DUM-26 | 5.1667 | 0 | 5.1667 | 21 | 3.12 |   |
| 41229 | 2026-12-08 21:28 | 3187-022 | DUM-33 | 5.1333 | 0 | 5.1333 | 22 | 3.91 |   |
| 41230 | 2026-12-08 21:33 | 3187-023 | DUM-40 | 5.1667 | 0 | 5.1667 | 23 | 4.58 |   |
| 41231 | 2026-12-08 21:38 | 3187-024 | DUM-47 | 5.1667 | 0 | 5.1667 | 24 | 4.98 |   |
| 41232 | 2026-12-08 21:43 | 3187-025 | DUM-54 | 5.1667 | 0 | 5.1667 | 25 | 5.11 |   |
| 41233 | 2026-12-08 21:48 | 3187-026 | DUM-03 | 5.1333 | 0 | 5.1333 | 26 | 4.94 |   |
| 41234 | 2026-12-08 21:54 | 3187-027 | DUM-10 | 5.15 | 0 | 5.15 | 27 | 4.49 |   |
| 41235 | 2026-12-08 21:59 | 3187-028 | DUM-17 | 5.15 | 0 | 5.15 | 28 | 3.85 |   |
| 41236 | 2026-12-08 22:04 | 3187-029 | DUM-24 | 5.15 | 0 | 5.15 | 29 | 3.05 |   |
| 41237 | 2026-12-08 22:09 | 3187-030 | DUM-31 | 5.15 | 0 | 5.15 | 30 | 2.25 |   |
| 41238 | 2026-12-08 22:14 | 3187-031 | DUM-38 | 5.1667 | 0 | 5.1667 | 31 | 0.83 |   |
| 41239 | 2026-12-08 22:19 | 3187-032 | DUM-45 | 11.55 | 6.4 | 5.15 | 32 | 0.96 |   |
| 41240 | 2026-12-08 22:31 | 3187-033 | DUM-52 | 5.1333 | 0 | 5.1333 | 33 | 1.09 |   |
| 41241 | 2026-12-08 22:36 | 3187-034 | DUM-01 | 5.1667 | 0 | 5.1667 | 34 | 1.18 |   |
| 41242 | 2026-12-08 22:41 | 3187-035 | DUM-08 | 5.15 | 0 | 5.15 | 35 | 1.2 |   |
| 41243 | 2026-12-08 22:46 | 3187-036 | DUM-15 | 5.1667 | 0 | 5.1667 | 36 | 1.16 |   |
| 41244 | 2026-12-08 22:52 | 3187-037 | DUM-22 | 5.1333 | 0 | 5.1333 | 37 | 1.05 |   |
| 41245 | 2026-12-08 22:57 | 3187-038 | DUM-29 | 5.15 | 0 | 5.15 | 38 | 0.91 |   |
| 41246 | 2026-12-08 23:02 | 3187-039 | DUM-36 | 5.1667 | 0 | 5.1667 | 39 | 0.75 |   |
| 41247 | 2026-12-08 23:07 | 3187-040 | DUM-43 | 5.1333 | 0 | 5.1333 | 40 | 0.59 |   |
| 41248 | 2026-12-08 23:12 | 3187-041 | 3187-001 | 5.1333 | 0 | 5.1333 | Total | 100 |   |
| 41249 | 2026-12-08 23:17 | 3187-042 | 3187-002 | 5.15 | 0 | 5.15 |   |   |   |
| 41250 | 2026-12-08 23:22 | 3187-043 | 3187-003 | 5.1667 | 0 | 5.1667 |   |   |   |
| 41251 | 2026-12-08 23:28 | 3187-044 | 3187-004 | 5.1333 | 0 | 5.1333 |   |   |   |
| 41252 | 2026-12-08 23:33 | 3187-045 | 3187-005 | 5.1667 | 0 | 5.1667 |   |   |   |
| 41253 | 2026-12-08 23:38 | 3187-046 | 3187-006 | 5.15 | 0 | 5.15 |   |   |   |
| 41254 | 2026-12-08 23:43 | 3187-047 | 3187-007 | 5.1333 | 0 | 5.1333 |   |   |   |
| 41255 | 2026-12-08 23:48 | 3187-048 | 3187-008 | 5.15 | 0 | 5.15 |   |   |   |
| 41256 | 2026-12-08 23:53 | 3187-049 | 3187-009 | 5.1667 | 0 | 5.1667 |   |   |   |
| 41257 | 2026-12-08 23:58 | 3187-050 | 3187-010 | 5.1667 | 0 | 5.1667 |   |   |   |

… (116 more rows in the original file)

**Sheet: Inputs**

| Constants, dates and assumptions |   |   |   |   |
|---|---|---|---|---|
| Blue figures are typed in from the source shown. Every other tab reads them from here by name. |   |   |   |   |
| Item | Value | Unit | Name used in formulas | Source |
| Cobalt-60 half-life | 5.2711 | years | HalfLife\_y | Not stated in our files. This value reproduces the November sheet total of 3,174,732 Ci (see Curies). |
| Half-life in days | 1925.27 | days | HalfLife\_d | 365.25 days a year |
| Curies per TBq | 27.027 | Ci/TBq | CiPerTBq | Definition, 1 Ci = 37 GBq. The X-series certificates are in TBq. |
| OQ date for decay | 2026-12-06 12:00 |   | OQ\_date | OQ 2026-12 |
| OQ timer | 4.8 | min | OQ\_timer | OQ 2026-12, section 2 |
| Calibration, linear term | 4.1 |   | Cal\_a | Certificate IML-26-20714, D = 4.100 R + 0.0520 R2 |
| Calibration, square term | 0.052 |   | Cal\_b | Certificate IML-26-20714 |
| Temperature effect on response | 0.0014 | per C | TempCoef | Certificate IML-26-20714, reads high by 0.14 % per C above 25 C |
| Calibration temperature | 25 | C | TempRef | Certificate IML-26-20714 |
| Effective temperature fraction | 0.6667 |   | TeffFrac | Assumption 1 below |
| Margin on minimum dose | 1.05 | x | MarginMin | SOP-TF-114, 4.1 |
| Margin on maximum dose | 0.96 | x | MarginMax | SOP-TF-114, 4.1 |
| Carrier positions | 40 |   | Positions | SOP-TF-114, 1 |
| Fastest conveyor index | 0.9 | min | FastestIndex | SOP-TF-114, 2 |
| Dummies between unlike lots | 5 | carriers | Dummies | SOP-TF-114, 5.4 |
| Density step that needs dummies | 0.1 | g/cm3 | DensityStep | SOP-TF-114, 5.4 |
| Last carrier out to release | 6 | h | ReleaseHours | SOP-TF-114, 5.7 |
| Grams per pound | 453.592 | g/lb | GramsPerLb | Definition |
| Cubic cm per cubic inch | 16.3871 | cm3/in3 | CcPerIn3 | Definition |
| Block opens | 2026-12-14 06:00 |   | BlockOpens | J. Clark email, 9 Dec |
| Source down, start | 2026-12-17 08:00 |   | DownStart | J. Clark email, 9 Dec |
| Source down, end | 2026-12-17 16:00 |   | DownEnd | J. Clark email, 9 Dec |
| Holiday shutdown, cell empty | 2026-12-23 |   | Shutdown | J. Clark email, 9 Dec |
| January restart | 2027-01-04 06:00 |   | JanRestart | J. Clark email, 9 Dec |
| Ship date for lots not run before shutdown | 2027-01-05 |   | JanShip | Order book, Terms |
| Assumptions and judgments |   |   |   |   |
| 1. Effective irradiation temperature. SOP 3.1 asks for it but neither the SOP nor the certificate says how to get it from the logger low and high. I used the usual rule for alanine: low + 2/3 x (high - low). It can be checked: with it, calculated doses for lot 26-3187 carriers 001, 040, 080 and 120 … |   |   |   |   |
| 2. Lowest timer uses the decayed factor when the lot's last carrier leaves. Highest timer uses the factor when its first carrier goes in. That covers every carrier in between. |   |   |   |   |
| 3. Ground beef 26-3211 is shipping fresh at 1 C. PS-174 covers frozen product only and its 7.0 kGy maximum is the frozen limit. For refrigerated meat 21 CFR 179.26 allows 4.5 kGy, so 4.5 is the maximum used here. |   |   |   |   |
| 4. Whey protein 26-3212 is a human food ingredient. 21 CFR 179.26 has no listing that allows irradiation of whey or other dry dairy protein, and PS-246 gives no regulatory basis. It is not planned. The CFR points here are from working knowledge, not from a copy in the files. Quality should confirm … |   |   |   |   |
| 5. January cost runs from the truck appointment date to Tue 5 Jan 2027, per the order book Terms. |   |   |   |   |
| 6. Single trips of the rack add their own length to the schedule. No allowance is built in, the spare hours on the Hours tab are the allowance. |   |   |   |   |
