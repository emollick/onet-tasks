# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GNSS\_trial\_report.docx

[Open the file](output/GNSS_trial_report.docx) · Word document, 139 KB

**To:** Ann Bennett, Operations Manager  
**From:** GIS  
**Copies:** Nancy Abernathy, Timothy Murphy, Billy Johnston, Luis Jordan  
**Date:** November 23, 2026

#### Recommendation

**Buy three Halden S9 receivers for underground and nine Corvid RX2 receivers for pole inspection and vegetation.** That is two models in the trucks, and each one met the accuracy its crews need.

- **First year: \$53,327.60.** That is \$2,672.40 under the \$56,000 budget and covers receivers, poles and brackets, shipping and the first year of subscriptions.

- **Each year after: \$6,480**, for 12 logins to the correction network (the RTN) that the S9 and RX2 need to reach this accuracy.

- **The tablets’ own GPS failed for all three kinds of work.** The cheapest receiver, the Trevane Lite 1, is good enough for vegetation but not for poles or underground.

##### What we need from you

1.  **Approve the purchase and take it to the board December 8.** Both quotes expire December 31, so the orders have to go out in the weeks between.

2.  **Confirm the two-model limit.** Without it, vegetation could have the Lite 1. That would save \$3,487.60 in the first year and \$2,160 each year after, but crews would have three models to learn. We kept to your limit.

3.  **Decide on the longer RX2 warranty.** It comes with one year. Three years costs \$2,160 more for all nine and would leave \$512.40 in the budget. We left it out because the subscription price is not yet confirmed by a quote. It costs less than one replacement RX2, so one failure in years two or three would pay for it.

#### Did they pass?

Hannah Mensah and Billy Johnston took about 20 shots with each receiver in each of three sky conditions, over 12 surveyed marks on five days in October. “95% accuracy” is the distance from the true position that about 19 of 20 shots should fall within. A receiver has to meet the need in every sky condition that crew works in, so the figures below are for the worst one. Every shot is in GNSS_trial_workbook.xlsx.

Table 1. 95% accuracy against what each crew needs (feet)

[TABLE]

- **Underground: only the S9 passes.** When the RX2 locks onto the network (a “fixed” solution) it is superb, within 0.15 ft at every open and partly blocked mark. But near houses and cottonwoods it had no lock after three minutes on 9 of 20 shots, and those were off by as much as 2.2 ft.

- **Poles: the RX2 passes with room to spare.** The Lite 1 misses at 4.9 ft against 3.0.

- **Vegetation: all three receivers pass,** so cost and the two-model limit decide it.

Table 2. 95% accuracy by sky condition (feet)

| **Receiver** | **Open** | **Partly blocked** | **Canopy** |
|--------------|----------|--------------------|------------|
| S9           | 0.08     | 0.47               | 4.6        |
| RX2          | 0.11     | 1.8                | 9.5        |
| Lite 1       | 2.3      | 4.9                | 10.9       |
| Tablet today | 12.7     | 21.4               | 41.3       |

#### Can crews trust the number on the screen?

**S9: yes. RX2: no, its real error is about double what it shows where the sky is blocked.** The screen number is also a 95% figure, so the real error should be inside it on about 19 of 20 shots.

Table 3. Real error against the number on the screen

| **Receiver** | **Shots inside the screen number** | **What to make of it**                                                                                                                                 |
|--------------|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| S9           | 59 of 60                           | Trust it.                                                                                                                                              |
| RX2          | 38 of 59                           | Double it. About 2.1 times too low near buildings and trees, 2.2 times under canopy. In the open it misses by less than 0.1 ft, which does not matter. |
| Lite 1       | 59 of 60                           | Trust it.                                                                                                                                              |
| Tablet today | 60 of 60                           | Cautious: it reads 1.6 to 1.9 times the real error. But the error itself is too large to use.                                                          |

Figure 1. Each dot is one shot. In the shaded area the real error was larger than the screen said.

(picture: Two scatter charts of real error against the number on the screen. S9 shots sit on or below the line. Many RX2 shots sit above it, including one false fix with 0.1 ft on the screen and 8.6 ft of real error.)

One RX2 shot matters more than the average. Under Douglas fir at GR-11 it reported a fixed solution with 0.1 ft on the screen and was 8.6 ft off. No accuracy setting can catch that, so it needs a field habit (see below).

#### What to buy and what it costs

Table 4. Recommended purchase by crew

| **Crew**             | **Buy** | **Receiver, each** | **Pole kit, each** | **Login, each per year** | **First year**  | **Each year after** |
|----------------------|---------|--------------------|--------------------|--------------------------|-----------------|---------------------|
| Underground          | 3 S9    | \$6,890.00         | \$345.00           | \$540.00                 | \$23,325.00     | \$1,620.00          |
| Pole and equipment   | 5 RX2   | \$2,571.40         | \$210.00           | \$540.00                 | \$16,607.00     | \$2,700.00          |
| Vegetation           | 4 RX2   | \$2,571.40         | \$210.00           | \$540.00                 | \$13,285.60     | \$2,160.00          |
| Shipping, two orders |         |                    |                    |                          | \$110.00        | \-                  |
| **Total**            | **12**  |                    |                    |                          | **\$53,327.60** | **\$6,480.00**      |

Table 5. The options compared

| **Option**                                   | **First year**  | **Each year after** | **Result**                             |
|----------------------------------------------|-----------------|---------------------|----------------------------------------|
| **S9 underground, RX2 for the rest**         | **\$53,327.60** | **\$6,480**         | **Recommended**                        |
| S9 underground, RX2 poles, Lite 1 vegetation | \$49,840.00     | \$4,320             | Breaks the two-model limit             |
| S9 underground and poles, Lite 1 vegetation  | \$68,169.00     | \$4,320             | Over budget                            |
| S9 for everyone                              | \$89,211.00     | \$6,480             | Over budget                            |
| S9 underground, Lite 1 for the rest          | \$42,850.00     | \$1,620             | Fails poles (4.9 ft against 3.0)       |
| RX2 for everyone                             | \$39,921.80     | \$6,480             | Fails underground (1.8 ft against 1.0) |

Later years assume today’s subscription price. They do not include repairs or replacements once warranties end. There are no spares, as you asked.

#### Orders for Nancy

Table 6. Order quantities by vendor

[TABLE]

- **Put all nine RX2 on one order.** The 8% discount starts at eight and takes the price from \$2,795.00 to \$2,571.40. The S9 discount starts at five, so three pay list price.

- **Order by December 31, 2026.** If 2027 money cannot be committed in December, get both vendors to extend their quotes in writing first. The S9 takes 2 to 3 weeks; the RX2 ships within 5 business days. Both are net 30.

- **Confirm the \$540 login price with the network.** It comes from the trial plan. Ask to start the logins when the receivers arrive, so the paid year is not running while they ship.

- **If Ann wants the longer warranty,** add part RX2-W3, nine at \$240.00, to the Rimrock order.

#### What the crews should do

Table 7. Required accuracy to set in Field Maps (feet, with 95% confidence left on)

| **Crew**           | **Receiver** | **Set to** | **Why**                                                                                   |
|--------------------|--------------|------------|-------------------------------------------------------------------------------------------|
| Underground        | S9           | **1.0 ft** | The S9 number can be taken at face value.                                                 |
| Pole and equipment | RX2          | **1.4 ft** | The RX2 shows about half its real error, so 1.4 on the screen is about 3.0 on the ground. |
| Vegetation         | RX2          | **6.8 ft** | Same reason: 6.8 on the screen is about 15 on the ground.                                 |

At 3.0 ft, the RX2 would have accepted five shots under canopy, the worst 8.6 ft off. At these settings every trial shot in each crew’s own sky conditions would still have been accepted, though two of the 40 RX2 pole shots were right at the limit, so crews may wait a moment now and then.

##### Everyone

- **Set the accuracy on each crew’s map, not by person.** Anyone who swaps crews uses that crew’s map and that crew’s receiver.

- **Shoot the way we tested:** pole plumb on the point, S9 tilt off, up to three minutes for a fixed solution, 30 positions averaged. If the pole slips, take the shot again right away and note which one is bad.

- **Stop mapping with the tablet’s own GPS.**

- **Check the ID before saving.** Two trial shots were saved to the wrong mark, which put them more than 450 ft out, and that cannot be fixed from the tablet.

- **Start the day with the RX2 fully charged, and carry a way to charge it in the cold.** Its battery died on a 29°F morning.

##### Underground (Timothy)

Use the S9 only. Expect it to be blocked under heavy trees: 15 of 20 canopy shots would have been. Shoot from a clear spot and measure over. The five it would have accepted were all within 0.5 ft, but that is too few to lean on, so take a second shot there. We tested horizontal position only, not depth, and a mapped line still does not replace a locate before digging.

##### Pole and equipment inspection (Billy)

Double the number on the RX2. Under trees, do not trust “fixed”. Let the receiver lose its fix, start again and take a second shot. If the two differ by more than 1 ft, shoot from a clear spot and measure over. The trial did not test this check, but it is the usual way to catch a false fix.

##### Vegetation (Luis)

Double the number here too. Expect to be within about 10 ft under canopy. That gets a crew close, but it will not settle which of two neighboring trees is meant, or which side of a right-of-way line a tree is on. Add a photo or a description. Treat a “fixed” reading in the trees like any other shot.

#### How sure we are

- **The data needed four fixes, all from the field log.** We dropped a test shot and a shot where the pole slipped, and moved two RX2 shots to the marks they were really on. One RX2 shot was never taken because of the dead battery. That leaves 239 of the 240 planned shots.

- **No single mark or day decides a result.** Leaving out any one of them changes no pass or fail in Table 1.

- **It was one loaner of each model, in October.** The cottonwoods were already dropping leaves. In full leaf the S9 and RX2 may lock less often, so we should repeat the four Feeder 412 marks in June with the new receivers.

- **Old points stay as they are.** Anything already mapped with a tablet can still be 13 to 41 ft off, depending on the sky. Underground lines are the first we would re-shoot.

## GNSS\_trial\_workbook.xlsx

[Open the file](output/GNSS_trial_workbook.xlsx) · Excel workbook, 175 KB

**Sheet: Read me**

| GNSS receiver trial: workbook behind the report |   |
|---|---|
| Garnet Range Electric Cooperative, GIS. Trial visits October 19 to 29, 2026. |   |
| Sheet | What is in it |
| Summary | Accuracy by receiver and sky class, pass or fail against each crew's need, and how the screen figure compares. |
| Field Maps settings | Required accuracy for each crew and what it would have let through. |
| Cost comparison | Six ways to equip the crews, first year and each year after. |
| Purchase orders | Quantities and prices by vendor. |
| Shots | Every record with its error from the control mark. |
| Corrections | The four records moved or dropped, from the field log. |
| Checks | Record count and whether the results hold up. |
| Inputs | Needs, prices, budget and constants, with sources. |
| Control | Surveyed marks. |
| Raw\_export | gnss\_trial\_shots\_export.csv as received, unchanged. |
| How to read it |   |
| Blue figures are typed in. Black figures are formulas. Yellow cells are the figures quoted in the report. |   |
| To undo or add a correction, edit the table on Corrections. To test another purchase, change a blue receiver name on Cost comparison. |   |
| MAXIFS is used, which needs Excel 2019 or later, or Microsoft 365. |   |
| Assumptions and judgment calls |   |
| Screen figure. The export stores the receiver's RMS estimate in meters. Crews see it in feet at 95%. We rebuild that as RMS ÷ 0.3048 x 1.7308, on the averaged position (AVG\_H\_RMS). |   |
| A receiver is judged on its worse sky class when the work lists two, as the trial plan says. |   |
| Shots without a fix are kept. The plan says to take the shot after 3 minutes with whatever the receiver has. |   |
| The RX2 false fix at GR-11 is kept. Leaving it out would move RX2 under canopy from 9.5 ft to about 9.2 ft and change no result. |   |
| RX2 required accuracy: the need divided by the worst real ÷ screen ratio in that work's sky classes, rounded down to a tenth. |   |
| RTN logins are \$540 a year from the trial plan. No quote is on file. Later years assume the same price and no other recurring cost. |   |
| Coordinates. Checked outside this workbook by projecting the export latitude and longitude: S9 and RX2 went into the layer with no shift, LITE1 and the tablet with the same 4.5 ft datum shift on every shot, as the plan describes. |   |
| When the S9 or RX2 falls back to SBAS its position may be on the WGS84 side of that 4.5 ft shift. The 12 SBAS shots show no consistent offset of that kind, so nothing was adjusted. |   |
| Marks were visited five times each, so these are not 20 independent points per class. Good enough to choose with, not a certified accuracy statement. |   |

**Sheet: Summary**

| Summary by receiver and sky class |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 95% accuracy by NSSDA: 1.7308 x RMSE, in feet. Used shots only. |   |   |   |   |   |   |   |   |   |   |
| Receiver | Sky | Shots | RMSE (ft) | 95% ACCURACY (ft) | Largest error (ft) | 95% figure on screen, RMS of shots (ft) | Real ÷ screen | Shots inside screen figure | Share inside (should be about 95%) |   |
| S9 | Open | 20 | 0.048 | 0.083 | 0.0716 | 0.093 | 0.8927 | 19 | 0.95 |   |
| S9 | Partial | 20 | 0.2698 | 0.467 | 0.518 | 0.4867 | 0.9594 | 20 | 1 |   |
| S9 | Canopy | 20 | 2.6751 | 4.6301 | 5.841 | 4.7545 | 0.9738 | 20 | 1 |   |
| RX2 | Open | 20 | 0.0659 | 0.114 | 0.1387 | 0.077 | 1.4802 | 15 | 0.75 |   |
| RX2 | Partial | 20 | 1.0302 | 1.783 | 2.1668 | 0.8423 | 2.1168 | 13 | 0.65 |   |
| RX2 | Canopy | 19 | 5.5099 | 9.5366 | 9.2644 | 4.3421 | 2.1963 | 10 | 0.5263 |   |
| LITE1 | Open | 20 | 1.356 | 2.347 | 2.0588 | 2.5114 | 0.9346 | 20 | 1 |   |
| LITE1 | Partial | 20 | 2.8101 | 4.8637 | 5.1446 | 5.197 | 0.9359 | 19 | 0.95 |   |
| LITE1 | Canopy | 20 | 6.3208 | 10.9401 | 11.5718 | 11.8605 | 0.9224 | 20 | 1 |   |
| INT | Open | 20 | 7.3551 | 12.7302 | 14.9422 | 23.96 | 0.5313 | 20 | 1 |   |
| INT | Partial | 20 | 12.3528 | 21.3802 | 26.5518 | 40.9146 | 0.5226 | 20 | 1 |   |
| INT | Canopy | 20 | 23.8387 | 41.26 | 44.8072 | 65.5334 | 0.6296 | 20 | 1 |   |
| Against what each crew needs (worst of the sky conditions listed for that work) |   |   |   |   |   |   |   |   |   |   |
| Work |   | Needs (ft) | S9 95% (ft) | S9 result | RX2 95% (ft) | RX2 result | LITE1 95% (ft) | LITE1 result | INT 95% (ft) | INT result |
| Underground |   | 1 | 0.467 | PASS | 1.783 | FAIL | 4.8637 | FAIL | 21.3802 | FAIL |
| Pole and equipment inspection |   | 3 | 0.467 | PASS | 1.783 | PASS | 4.8637 | FAIL | 21.3802 | FAIL |
| Vegetation and hazard trees |   | 15 | 4.6301 | PASS | 9.5366 | PASS | 10.9401 | PASS | 41.26 | FAIL |
| What kind of solution the S9 and RX2 had after waiting up to 3 minutes |   |   |   |   |   |   |   |   |   |   |
| Receiver | Sky | Shots | Fixed | Float | SBAS only | 95%, fixed shots (ft) | 95%, float shots (ft) | 95%, SBAS shots (ft) |   |   |
| S9 | Open | 20 | 20 | 0 | 0 | 0.083 | - | - |   |   |
| S9 | Partial | 20 | 17 | 3 | 0 | 0.3669 | 0.8312 | - |   |   |
| S9 | Canopy | 20 | 5 | 10 | 5 | 0.4588 | 4.3153 | 6.9495 |   |   |
| RX2 | Open | 20 | 20 | 0 | 0 | 0.114 | - | - |   |   |
| RX2 | Partial | 20 | 11 | 9 | 0 | 0.1257 | 2.6543 | - |   |   |
| RX2 | Canopy | 19 | 1 | 11 | 7 | 14.8192 | 7.6609 | 11.1021 |   |   |
| RX2 under canopy: the single "fixed" shot (OBJECTID 1318) was a false fix, 8.6 ft off with 0.12 ft on the screen. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Field Maps settings**

| Required accuracy to set in Field Maps |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Setting = what the crew needs ÷ how far the receiver understates its error, rounded down to a tenth of a foot. Never looser than the need. 95% confidence stays on. |   |   |   |   |   |   |   |   |
| Work | Receiver | Needs (ft) | Real ÷ screen, worst sky class | SET TO (ft) | Trial shots in this work's sky classes | Would pass on averaged figure | Last single position also under setting | Largest error among passed (ft) |
| Underground | S9 | 1 | 0.9594 | 1 | 40 | 40 | 40 | 0.518 |
| Pole and equipment inspection | RX2 | 3 | 2.1168 | 1.4 | 40 | 40 | 38 | 2.1668 |
| Vegetation and hazard trees | RX2 | 15 | 2.1963 | 6.8 | 19 | 19 | 19 | 9.2644 |
| Vegetation and hazard trees (only if a third model is allowed) | LITE1 | 15 | 0.9224 | 15 | 20 | 20 | 18 | 11.5718 |
| Where columns G and H differ, the last single position in the average read slightly over the setting. Expect the crew to wait a moment for it to settle. |   |   |   |   |   |   |   |   |
| Try other settings (change the blue figures) |   |   |   |   |   |   |   |   |
|   | Receiver | Setting (ft) | Open: shots accepted | Open: largest error (ft) | Partial: shots accepted | Partial: largest error (ft) | Canopy: shots accepted | Canopy: largest error (ft) |
|   | S9 | 1 | 20 | 0.0716 | 20 | 0.518 | 5 | 0.4324 |
|   | S9 | 2 | 20 | 0.0716 | 20 | 0.518 | 5 | 0.4324 |
|   | S9 | 4 | 20 | 0.0716 | 20 | 0.518 | 7 | 3.0314 |
|   | RX2 | 1 | 20 | 0.1387 | 11 | 0.1491 | 1 | 8.562 |
|   | RX2 | 1.4 | 20 | 0.1387 | 20 | 2.1668 | 1 | 8.562 |
|   | RX2 | 1.5 | 20 | 0.1387 | 20 | 2.1668 | 1 | 8.562 |
|   | RX2 | 2 | 20 | 0.1387 | 20 | 2.1668 | 1 | 8.562 |
|   | RX2 | 3 | 20 | 0.1387 | 20 | 2.1668 | 5 | 8.562 |
|   | RX2 | 6.8 | 20 | 0.1387 | 20 | 2.1668 | 19 | 9.2644 |
|   | RX2 | 7.5 | 20 | 0.1387 | 20 | 2.1668 | 19 | 9.2644 |
|   | RX2 | 15 | 20 | 0.1387 | 20 | 2.1668 | 19 | 9.2644 |
|   | LITE1 | 3 | 20 | 2.0588 | 0 | - | 0 | - |
|   | LITE1 | 5 | 20 | 2.0588 | 8 | 5.1446 | 0 | - |
|   | LITE1 | 15 | 20 | 2.0588 | 20 | 5.1446 | 20 | 11.5718 |
| RX2 at 3.0 ft lets through five canopy shots, the worst 8.6 ft off. At 1.4 ft only the false fix gets through; no setting can catch that one. |   |   |   |   |   |   |   |   |

**Sheet: Cost comparison**

| Cost comparison |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change the receiver for a crew (blue cells) and quantities, discounts and totals follow. One order per vendor. |   |   |   |   |   |   |   |
|   | A. RECOMMENDED: S9 + RX2 | B. All three models | C. S9 + Lite 1, S9 on poles | D. S9 for everyone | E. S9 + Lite 1, Lite 1 on poles | F. RX2 for everyone |   |
| Underground receiver | S9 | S9 | S9 | S9 | S9 | RX2 |   |
| Pole inspection receiver | RX2 | RX2 | S9 | S9 | LITE1 | RX2 |   |
| Vegetation receiver | RX2 | LITE1 | LITE1 | S9 | LITE1 | RX2 |   |
| S9 quantity | 3 | 3 | 8 | 12 | 3 | 0 |   |
| RX2 quantity | 9 | 5 | 0 | 0 | 0 | 12 |   |
| Lite 1 quantity | 0 | 4 | 4 | 0 | 9 | 0 |   |
| S9 receivers | 20670 | 20670 | 52364 | 78546 | 20670 | 0 |   |
| RX2 receivers | 23142.6 | 13975 | 0 | 0 | 0 | 30856.8 |   |
| Lite 1 receivers | 0 | 7980 | 7980 | 0 | 17955 | 0 |   |
| Poles and brackets | 2925 | 2745 | 3420 | 4140 | 2520 | 2520 |   |
| Shipping | 110 | 150 | 85 | 45 | 85 | 65 |   |
| RTN logins, first year | 6480 | 4320 | 4320 | 6480 | 1620 | 6480 |   |
| FIRST YEAR TOTAL | 53327.6 | 49840 | 68169 | 89211 | 42850 | 39921.8 |   |
| EACH YEAR AFTER | 6480 | 4320 | 4320 | 6480 | 1620 | 6480 |   |
| Budget | 56000 | 56000 | 56000 | 56000 | 56000 | 56000 |   |
| Left in budget (negative = over) | 2672.4 | 6160 | -12169 | -33211 | 13150 | 16078.2 |   |
| Models in the trucks | 2 | 3 | 2 | 1 | 2 | 1 |   |
| Every crew's need met? | PASS | PASS | PASS | PASS | FAIL: poles | FAIL: underground |   |
| Verdict | Meets all conditions | Over model limit | Over budget | Over budget | Does not meet need | Does not meet need |   |
| Five-year total at today's prices | 79247.6 | 67120 | 85449 | 115131 | 49330 | 65841.8 |   |
| What the two-model limit costs (A compared with B) |   |   |   |   |   |   |   |
| First year | 3487.6 |   |   |   |   |   |   |
| Each year after | 2160 |   |   |   |   |   |   |
| Option: extend RX2 warranty from 1 year to 3 (not in the totals above) |   |   |   |   |   |   |   |
| RX2 receivers in option A | 9 |   |   |   |   |   |   |
| Cost, one time | 2160 |   |   |   |   |   |   |
| First-year total with warranty | 55487.6 |   |   |   |   |   |   |
| Left in budget | 512.4 |   |   |   |   |   |   |
| Option A by crew |   |   |   |   |   |   |   |
| Work | Receiver | Quantity | Receiver price after discount | Pole kit | RTN login per year | First year, all units | Each year after |
| Underground | S9 | 3 | 6890 | 345 | 540 | 23325 | 1620 |
| Pole and equipment inspection | RX2 | 5 | 2571.4 | 210 | 540 | 16607 | 2700 |
| Vegetation and hazard trees | RX2 | 4 | 2571.4 | 210 | 540 | 13285.6 | 2160 |
| Shipping, both orders |   |   |   |   |   | 110 | 0 |
| Total |   | 12 |   |   |   | 53327.6 | 6480 |

**Sheet: Purchase orders**

| Order quantities by vendor (option A) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quantities and prices follow the Cost comparison and Inputs sheets. |   |   |   |   |   |   |
| Vendor | Quote | Part | Description | Quantity | Unit price | Amount |
| Palisade Positioning, Spokane WA | PP-26-1177 | HS9-STD | Halden S9 receiver, list price (3 units, under the 5-unit discount) | 3 | 6890 | 20670 |
| Palisade Positioning, Spokane WA | PP-26-1177 | HS9-PK | Pole kit for S9: 2 m pole, tablet bracket, bipod | 3 | 345 | 1035 |
| Palisade Positioning, Spokane WA | PP-26-1177 | FRT | Freight, per order | 1 | 45 | 45 |
|   |   |   | Order total |   |   | 21750 |
| Rimrock Instrument Co., Billings MT | 4482-B | RX2-03 | Corvid RX2 receiver, \$2,795.00 less 8% for 8 or more | 9 | 2571.4 | 23142.6 |
| Rimrock Instrument Co., Billings MT | 4482-B | RX2-POLE | 2 m pole, tablet mount and bipod | 9 | 210 | 1890 |
| Rimrock Instrument Co., Billings MT | 4482-B | SHIP | Shipping and insurance, flat, per order | 1 | 65 | 65 |
|   |   |   | Order total |   |   | 25097.6 |
| Western Montana Real-Time Network | No quote on file | - | RTN login, one year, one per receiver | 12 | 540 | 6480 |
|   |   |   | Order total |   |   | 6480 |
|   |   |   | All orders |   |   | 53327.6 |
|   |   |   | Check: equals first-year total on Cost comparison |   |   | OK |
| Both vendor quotes run through December 31, 2026. |   |   |   |   |   |   |
| Place all nine RX2 on one order. Splitting it loses the 8% discount. |   |   |   |   |   |   |
| Optional, not included: RX2-W3 warranty extension, 9 at \$240.00, on the Rimrock order. |   |   |   |   |   |   |
| The RTN price comes from the trial plan. Confirm it and the start date with the network before issuing the order. |   |   |   |   |   |   |
| This sheet covers S9 and RX2 only. If option A is changed to include the Lite 1, the check above reads CHECK and a Lodgepole order must be added. |   |   |   |   |   |   |

**Sheet: Shots**

| Every shot with its error from the control mark |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per record in Raw\_export, same order. Error = straight-line horizontal distance from the surveyed mark. Shaded rows were moved or dropped (see Corrections). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OBJECTID | Mark as saved | Receiver | Visit | Operator | Local time (MDT) | Solution | Mark used | Use? | Sky | Control easting (ft) | Control northing (ft) | Shot easting (ft) | Shot northing (ft) | Error east (ft) | Error north (ft) |
| 1180 | TEST | S9 | 1 | hmensah | 2026-10-19 08:34 | Fixed | none | No | - |   |   | 825453 | 1,001,383.60 |   |   |
| 1181 | GR-01 | RX2 | 1 | hmensah | 2026-10-19 08:44 | Fixed | GR-01 | Yes | Open | 825391 | 1,001,422.40 | 825391 | 1,001,422.38 | -0.018 | -0.022 |
| 1182 | GR-01 | LITE1 | 1 | hmensah | 2026-10-19 08:46 | SBAS | GR-01 | Yes | Open | 825391 | 1,001,422.40 | 825392 | 1,001,421.62 | 0.67 | -0.781 |
| 1183 | GR-01 | INT | 1 | hmensah | 2026-10-19 08:47 | Tablet | GR-01 | Yes | Open | 825391 | 1,001,422.40 | 825385 | 1,001,423.21 | -6.347 | 0.813 |
| 1184 | GR-01 | S9 | 1 | hmensah | 2026-10-19 08:49 | Fixed | GR-01 | Yes | Open | 825391 | 1,001,422.40 | 825391 | 1,001,422.40 | -0.02 | 0.001 |
| 1185 | GR-02 | LITE1 | 1 | hmensah | 2026-10-19 08:55 | SBAS | GR-02 | Yes | Open | 825062 | 1,001,131.38 | 825062 | 1,001,129.85 | -0.026 | -1.527 |
| 1186 | GR-02 | INT | 1 | hmensah | 2026-10-19 08:57 | Tablet | GR-02 | Yes | Open | 825062 | 1,001,131.38 | 825061 | 1,001,130.40 | -0.679 | -0.98 |
| 1187 | GR-02 | S9 | 1 | hmensah | 2026-10-19 08:58 | Fixed | GR-02 | Yes | Open | 825062 | 1,001,131.38 | 825062 | 1,001,131.44 | 0.029 | 0.062 |
| 1188 | GR-02 | RX2 | 1 | hmensah | 2026-10-19 09:00 | Fixed | GR-02 | Yes | Open | 825062 | 1,001,131.38 | 825062 | 1,001,131.33 | 0.083 | -0.052 |
| 1189 | GR-03 | INT | 1 | hmensah | 2026-10-19 09:30 | Tablet | GR-03 | Yes | Open | 819207 | 1,004,675.80 | 819204 | 1,004,685.16 | -3.586 | 9.362 |
| 1190 | GR-03 | S9 | 1 | hmensah | 2026-10-19 09:31 | Fixed | GR-03 | Yes | Open | 819207 | 1,004,675.80 | 819207 | 1,004,675.81 | -0.007 | 0.013 |
| 1191 | GR-03 | RX2 | 1 | hmensah | 2026-10-19 09:32 | Fixed | GR-03 | Yes | Open | 819207 | 1,004,675.80 | 819207 | 1,004,675.72 | 0.003 | -0.079 |
| 1192 | GR-03 | LITE1 | 1 | hmensah | 2026-10-19 09:34 | SBAS | GR-03 | Yes | Open | 819207 | 1,004,675.80 | 819207 | 1,004,675.10 | -0.014 | -0.704 |
| 1193 | GR-04 | S9 | 1 | hmensah | 2026-10-19 09:41 | Fixed | GR-04 | Yes | Open | 819426 | 1,004,414.22 | 819426 | 1,004,414.25 | 0.047 | 0.026 |
| 1194 | GR-04 | RX2 | 1 | hmensah | 2026-10-19 09:43 | Fixed | GR-04 | Yes | Open | 819426 | 1,004,414.22 | 819426 | 1,004,414.22 | 0.017 | 0.005 |
| 1195 | GR-04 | LITE1 | 1 | hmensah | 2026-10-19 09:45 | SBAS | GR-04 | Yes | Open | 819426 | 1,004,414.22 | 819425 | 1,004,415.05 | -0.312 | 0.825 |
| 1196 | GR-04 | INT | 1 | hmensah | 2026-10-19 09:46 | Tablet | GR-04 | Yes | Open | 819426 | 1,004,414.22 | 819433 | 1,004,415.45 | 7.01 | 1.232 |
| 1197 | GR-05 | RX2 | 1 | hmensah | 2026-10-19 10:19 | Float | GR-05 | Yes | Partial | 823357 | 978362 | 823357 | 978360 | -0.436 | -1.788 |
| 1198 | GR-05 | LITE1 | 1 | hmensah | 2026-10-19 10:21 | SBAS | GR-05 | Yes | Partial | 823357 | 978362 | 823355 | 978361 | -1.985 | -0.947 |
| 1199 | GR-05 | INT | 1 | hmensah | 2026-10-19 10:22 | Tablet | GR-05 | Yes | Partial | 823357 | 978362 | 823352 | 978355 | -5.373 | -7.235 |
| 1200 | GR-05 | S9 | 1 | hmensah | 2026-10-19 10:24 | Fixed | GR-05 | Yes | Partial | 823357 | 978362 | 823357 | 978362 | -0.137 | 0.039 |
| 1201 | GR-06 | LITE1 | 1 | hmensah | 2026-10-19 10:32 | SBAS | GR-06 | Yes | Partial | 822809 | 978197 | 822813 | 978200 | 3.364 | 2.989 |
| 1202 | GR-06 | INT | 1 | hmensah | 2026-10-19 10:34 | Tablet | GR-06 | Yes | Partial | 822809 | 978197 | 822806 | 978206 | -3.103 | 8.745 |
| 1203 | GR-06 | S9 | 1 | hmensah | 2026-10-19 10:36 | Fixed | GR-06 | Yes | Partial | 822809 | 978197 | 822810 | 978198 | 0.112 | 0.318 |
| 1204 | GR-06 | RX2 | 1 | hmensah | 2026-10-19 10:38 | Fixed | GR-06 | Yes | Partial | 822809 | 978197 | 822809 | 978197 | -0.013 | 0.021 |
| 1205 | GR-07 | INT | 1 | hmensah | 2026-10-19 10:44 | Tablet | GR-07 | Yes | Partial | 822353 | 977831 | 822349 | 977832 | -4.301 | 0.936 |
| 1206 | GR-07 | S9 | 1 | hmensah | 2026-10-19 10:46 | Fixed | GR-07 | Yes | Partial | 822353 | 977831 | 822353 | 977831 | -0.21 | 0.022 |
| 1207 | GR-07 | RX2 | 1 | hmensah | 2026-10-19 10:50 | Float | GR-07 | Yes | Partial | 822353 | 977831 | 822353 | 977833 | -0.49 | 1.652 |
| 1208 | GR-07 | LITE1 | 1 | hmensah | 2026-10-19 10:52 | SBAS | GR-07 | Yes | Partial | 822353 | 977831 | 822353 | 977832 | -0.671 | 1.009 |
| 1209 | GR-08 | S9 | 1 | hmensah | 2026-10-19 10:59 | Fixed | GR-08 | Yes | Partial | 821915 | 977669 | 821915 | 977669 | 0.177 | 0.211 |
| 1210 | GR-08 | RX2 | 1 | hmensah | 2026-10-19 11:03 | Float | GR-08 | Yes | Partial | 821915 | 977669 | 821915 | 977669 | -0.05 | 0.753 |
| 1211 | GR-08 | LITE1 | 1 | hmensah | 2026-10-19 11:05 | SBAS | GR-08 | Yes | Partial | 821915 | 977669 | 821917 | 977668 | 2.236 | -0.324 |
| 1212 | GR-08 | INT | 1 | hmensah | 2026-10-19 11:07 | Tablet | GR-08 | Yes | Partial | 821915 | 977669 | 821922 | 977664 | 6.941 | -4.777 |
| 1213 | GR-09 | RX2 | 1 | hmensah | 2026-10-19 11:39 | SBAS | GR-09 | Yes | Canopy | 859606 | 970479 | 859600 | 970481 | -5.295 | 1.466 |
| 1214 | GR-09 | LITE1 | 1 | hmensah | 2026-10-19 11:40 | SBAS | GR-09 | Yes | Canopy | 859606 | 970479 | 859603 | 970479 | -3.022 | -0.284 |
| 1215 | GR-09 | INT | 1 | hmensah | 2026-10-19 11:41 | Tablet | GR-09 | Yes | Canopy | 859606 | 970479 | 859601 | 970477 | -4.604 | -1.879 |
| 1216 | GR-09 | S9 | 1 | hmensah | 2026-10-19 11:46 | SBAS | GR-09 | Yes | Canopy | 859606 | 970479 | 859611 | 970478 | 5.59 | -1.694 |
| 1217 | GR-10 | LITE1 | 1 | hmensah | 2026-10-19 11:54 | SBAS | GR-10 | Yes | Canopy | 860127 | 970188 | 860126 | 970185 | -0.136 | -2.48 |
| 1218 | GR-10 | INT | 1 | hmensah | 2026-10-19 11:55 | Tablet | GR-10 | Yes | Canopy | 860127 | 970188 | 860133 | 970194 | 6.03 | 6.278 |
| 1219 | GR-10 | S9 | 1 | hmensah | 2026-10-19 12:00 | Float | GR-10 | Yes | Canopy | 860127 | 970188 | 860126 | 970189 | -0.549 | 1.716 |
| 1220 | GR-10 | RX2 | 1 | hmensah | 2026-10-19 12:04 | SBAS | GR-10 | Yes | Canopy | 860127 | 970188 | 860123 | 970182 | -3.679 | -5.551 |
| 1221 | GR-11 | INT | 1 | hmensah | 2026-10-19 12:14 | Tablet | GR-11 | Yes | Canopy | 860675 | 969966 | 860675 | 969942 | 0.247 | -23.71 |
| 1222 | GR-11 | S9 | 1 | hmensah | 2026-10-19 12:16 | Fixed | GR-11 | Yes | Canopy | 860675 | 969966 | 860675 | 969966 | 0.121 | 0.181 |
| 1223 | GR-11 | RX2 | 1 | hmensah | 2026-10-19 12:20 | SBAS | GR-11 | Yes | Canopy | 860675 | 969966 | 860673 | 969962 | -2.269 | -3.824 |
| 1224 | GR-11 | LITE1 | 1 | hmensah | 2026-10-19 12:21 | SBAS | GR-11 | Yes | Canopy | 860675 | 969966 | 860677 | 969959 | 1.552 | -6.533 |
| 1225 | GR-12 | S9 | 1 | hmensah | 2026-10-19 12:30 | Float | GR-12 | Yes | Canopy | 861207 | 969709 | 861205 | 969712 | -1.987 | 2.736 |
| 1226 | GR-12 | RX2 | 1 | hmensah | 2026-10-19 12:35 | Float | GR-12 | Yes | Canopy | 861207 | 969709 | 861205 | 969709 | -2.26 | -0.314 |
| 1227 | GR-12 | LITE1 | 1 | hmensah | 2026-10-19 12:36 | SBAS | GR-12 | Yes | Canopy | 861207 | 969709 | 861209 | 969701 | 1.647 | -8.577 |
| 1228 | GR-12 | INT | 1 | hmensah | 2026-10-19 12:38 | Tablet | GR-12 | Yes | Canopy | 861207 | 969709 | 861236 | 969736 | 29.437 | 26.518 |
| 1229 | GR-09 | LITE1 | 2 | hmensah | 2026-10-21 08:54 | SBAS | GR-09 | Yes | Canopy | 859606 | 970479 | 859606 | 970472 | 0.163 | -7.78 |
| 1230 | GR-09 | INT | 2 | hmensah | 2026-10-21 08:55 | Tablet | GR-09 | Yes | Canopy | 859606 | 970479 | 859609 | 970472 | 3.535 | -7.537 |
| 1231 | GR-09 | S9 | 2 | hmensah | 2026-10-21 09:00 | Float | GR-09 | Yes | Canopy | 859606 | 970479 | 859607 | 970481 | 1.035 | 1.691 |
| 1232 | GR-09 | RX2 | 2 | hmensah | 2026-10-21 09:05 | Float | GR-09 | Yes | Canopy | 859606 | 970479 | 859603 | 970479 | -2.633 | -0.256 |
| 1233 | GR-10 | INT | 2 | hmensah | 2026-10-21 09:12 | Tablet | GR-10 | Yes | Canopy | 860127 | 970188 | 860142 | 970166 | 15.003 | -21.914 |
| 1234 | GR-10 | S9 | 2 | hmensah | 2026-10-21 09:17 | Float | GR-10 | Yes | Canopy | 860127 | 970188 | 860124 | 970189 | -2.82 | 1.479 |
| 1235 | GR-10 | RX2 | 2 | hmensah | 2026-10-21 09:21 | Float | GR-10 | Yes | Canopy | 860127 | 970188 | 860130 | 970183 | 3.382 | -4.936 |
| 1236 | GR-10 | LITE1 | 2 | hmensah | 2026-10-21 09:22 | SBAS | GR-10 | Yes | Canopy | 860127 | 970188 | 860125 | 970179 | -1.561 | -8.948 |

… (184 more rows and more columns in the original file)

**Sheet: Corrections**

| Corrections from the field log |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The Shots sheet looks up this table by OBJECTID. Change a row here and every result follows. Raw\_export is never altered. |   |   |   |   |   |   |
| OBJECTID | Receiver | Visit | Mark as saved | Mark used | Use in results? | Why (field log, Notes sheet) |
| 1180 | S9 | 1 | TEST | none | No | Test shot at the shop door to check the form. Not on a mark. |
| 1254 | RX2 | 2 | GR-08 | GR-07 | Yes | Wrong mark picked on the form. The shot saved as GR-08 was on GR-07. |
| 1257 | RX2 | 2 | GR-07 | GR-08 | Yes | Wrong mark picked on the form. The shot saved as GR-07 was on GR-08. |
| 1315 | LITE1 | 3 | GR-10 | GR-10 | No | Pole slipped off the mark during averaging (11 positions, not 30). Reshot straight after as OBJECTID 1316, which is used. |
| Log notes that needed no change |   |   |   |   |   |   |
| OBJECTID | Receiver | Visit | Mark |   |   | What we did |
| - | RX2 | 4 | GR-12 |   |   | Battery died in the cold. No shot exists, so RX2 under canopy has 19 shots, not 20. |
| 1318 | RX2 | 3 | GR-11 |   |   | Reported a fixed solution under trees with 0.12 ft on the screen. It was 8.6 ft off the mark. Kept, because a crew would have taken it. |
| - | RX2 | 1 | GR-09 to 12 |   |   | No fix after 3 minutes, shot taken with what it had. Kept: that is the plan's procedure. |
| - | all | 2 | GR-11, 12 |   |   | Weak cell service, RTN dropping. Kept: normal conditions for that right-of-way. |
| - | S9, RX2 | 4 | GR-06 |   |   | Truck parked about 15 ft away. Kept: errors that day were 0.12 ft and 0.05 ft, no sign of an effect. |

**Sheet: Checks**

| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Does the answer hold if the scoring or the data shifts a little? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Record count |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Records in the raw export | 241 |   |   |   |   |   |   |   |   |   |   |   |   |
| Dropped (see Corrections) | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Used | 239 |   |   |   |   |   |   |   |   |   |   |   |   |
| Planned: 4 receivers x 3 classes x 20 | 240 |   |   |   |   |   |   |   |   |   |   |   |   |
| Missing shot (RX2, GR-12, visit 4) | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Duplicate mark, receiver and visit among used shots | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| What the log corrections change |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 95% with corrections (ft) | 95% without (ft) |   |   |   |   |   |   |   |   |   |   |   |
| RX2, Partial: two marks swapped back | 1.783 | 255.824 |   |   |   |   |   |   |   |   |   |   |   |
| LITE1, Canopy: slipped-pole shot dropped | 10.9401 | 13.1468 |   |   |   |   |   |   |   |   |   |   |   |
| East and north errors: is the simple 95% formula fair? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receiver and sky | RMSE east (ft) | RMSE north (ft) | Smaller ÷ larger (0.6 or more is fine) | 95%, simple formula (ft) | 95%, east/north formula (ft) |   |   |   |   |   |   |   |   |
| S9, Open | 0.0324 | 0.0353 | 0.919 | 0.083 | 0.0829 |   |   |   |   |   |   |   |   |
| S9, Partial | 0.1831 | 0.1982 | 0.9236 | 0.467 | 0.4666 |   |   |   |   |   |   |   |   |
| S9, Canopy | 1.991 | 1.7867 | 0.8974 | 4.6301 | 4.6233 |   |   |   |   |   |   |   |   |
| RX2, Open | 0.0426 | 0.0503 | 0.8467 | 0.114 | 0.1136 |   |   |   |   |   |   |   |   |
| RX2, Partial | 0.6515 | 0.798 | 0.8165 | 1.783 | 1.774 |   |   |   |   |   |   |   |   |
| RX2, Canopy | 4.047 | 3.7392 | 0.9239 | 9.5366 | 9.5291 |   |   |   |   |   |   |   |   |
| LITE1, Open | 1.0052 | 0.9101 | 0.9054 | 2.347 | 2.3441 |   |   |   |   |   |   |   |   |
| LITE1, Partial | 2.1942 | 1.7556 | 0.8001 | 4.8637 | 4.834 |   |   |   |   |   |   |   |   |
| LITE1, Canopy | 3.9442 | 4.9392 | 0.7985 | 10.9401 | 10.872 |   |   |   |   |   |   |   |   |
| INT, Open | 4.5991 | 5.7398 | 0.8013 | 12.7302 | 12.6533 |   |   |   |   |   |   |   |   |
| INT, Partial | 8.4844 | 8.9781 | 0.945 | 21.3802 | 21.3714 |   |   |   |   |   |   |   |   |
| INT, Canopy | 18.4469 | 15.0995 | 0.8185 | 41.26 | 41.0558 |   |   |   |   |   |   |   |   |
| Leave one out: 95% accuracy with one mark, or one visit, removed |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receiver and sky | Without mark 1 | Without mark 2 | Without mark 3 | Without mark 4 | Without visit 1 | Without visit 2 | Without visit 3 | Without visit 4 | Without visit 5 | Lowest | Highest | Crew need it is judged on (ft) | Same result every time? |
| S9, Partial | 0.5032 | 0.4861 | 0.4518 | 0.4228 | 0.4743 | 0.4534 | 0.4377 | 0.5092 | 0.457 | 0.4228 | 0.5092 | 1 | Yes, passes |
| S9, Partial | 0.5032 | 0.4861 | 0.4518 | 0.4228 | 0.4743 | 0.4534 | 0.4377 | 0.5092 | 0.457 | 0.4228 | 0.5092 | 3 | Yes, passes |
| S9, Canopy | 3.7301 | 4.8124 | 5.1967 | 4.6553 | 4.2014 | 4.5955 | 4.7666 | 4.7447 | 4.815 | 3.7301 | 5.1967 | 15 | Yes, passes |
| LITE1, Partial | 4.7623 | 4.8836 | 5.0761 | 4.7252 | 4.8623 | 5.2584 | 5.1128 | 4.7487 | 4.2772 | 4.2772 | 5.2584 | 1 | Yes, fails |
| INT, Partial | 21.3646 | 20.1851 | 20.9172 | 22.9572 | 22.8723 | 17.2195 | 21.5736 | 22.9151 | 21.8032 | 17.2195 | 22.9572 | 1 | Yes, fails |
| INT, Partial | 21.3646 | 20.1851 | 20.9172 | 22.9572 | 22.8723 | 17.2195 | 21.5736 | 22.9151 | 21.8032 | 17.2195 | 22.9572 | 3 | Yes, fails |
| RX2, Partial | 1.8487 | 2.0583 | 1.3962 | 1.7644 | 1.6362 | 1.7213 | 1.7752 | 1.9242 | 1.8445 | 1.3962 | 2.0583 | 1 | Yes, fails |
| RX2, Partial | 1.8487 | 2.0583 | 1.3962 | 1.7644 | 1.6362 | 1.7213 | 1.7752 | 1.9242 | 1.8445 | 1.3962 | 2.0583 | 3 | Yes, passes |
| LITE1, Partial | 4.7623 | 4.8836 | 5.0761 | 4.7252 | 4.8623 | 5.2584 | 5.1128 | 4.7487 | 4.2772 | 4.2772 | 5.2584 | 3 | Yes, fails |
| RX2, Canopy | 9.6193 | 9.163 | 9.1523 | 10.1336 | 9.7635 | 9.8638 | 8.6841 | 9.9269 | 9.3621 | 8.6841 | 10.1336 | 15 | Yes, passes |
| LITE1, Canopy | 10.6839 | 11.2526 | 11.0318 | 10.783 | 11.1357 | 10.199 | 10.6816 | 11.9472 | 10.6569 | 10.199 | 11.9472 | 15 | Yes, passes |
| INT, Canopy | 46.4793 | 42.0293 | 38.2415 | 37.6877 | 41.3522 | 42.2586 | 35.5388 | 44.2778 | 42.3394 | 35.5388 | 46.4793 | 15 | Yes, fails |
| "Mark 1 to 4" are the four marks of that sky class in order (Partial: GR-05 to GR-08; Canopy: GR-09 to GR-12). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue figures are typed in from the source named beside them. Everything else in the workbook is a formula. |   |   |   |   |   |   |
| What each crew needs |   |   |   |   |   |   |
| Work | Lead | Required horizontal accuracy, 95% (ft) | Sky condition 1 | Sky condition 2 | Crews (one receiver each) | Source |
| Underground | Timothy Murphy | 1 | Open | Partial | 3 | Trial plan (accuracy, sky); Ann Bennett email Nov 10, 2026 (crews) |
| Pole and equipment inspection | Billy Johnston | 3 | Open | Partial | 5 | Trial plan (accuracy, sky); Ann Bennett email Nov 10, 2026 (crews) |
| Vegetation and hazard trees | Luis Jordan | 15 | Canopy | Canopy | 4 | Trial plan (accuracy, sky); Ann Bennett email Nov 10, 2026 (crews) |
| Constants |   |   |   |   |   |   |
| Item | Value | Note |   |   |   |   |
| Meters per international foot | 0.3048 | Exact. The export stores the receiver's own accuracy estimate in meters. |   |   |   |   |
| 95% factor, horizontal | 1.7308 | NSSDA: 95% accuracy = 1.7308 x RMSE when east and north errors are similar. The same factor turns the stored RMS estimate into the 95% figure Field Maps shows with 95% confidence on. |   |   |   |   |
| 95% factor, east and north averaged | 2.4477 | NSSDA form for unequal east and north errors: 2.4477 x 0.5 x (RMSE east + RMSE north). Used only on Checks. |   |   |   |   |
| Hours from UTC to local (MDT) | -6 | Trial plan. Export times are UTC; the field log is local. |   |   |   |   |
| 2027 budget for this purchase | 56000 | Ann Bennett email, Nov 10, 2026. Covers receivers, poles and brackets, shipping and first-year subscription. No sales tax. |   |   |   |   |
| Most models allowed | 2 | Ann Bennett email, Nov 10, 2026 |   |   |   |   |
| Expected shots per receiver per sky class | 20 | Trial plan: 4 marks x 5 visits |   |   |   |   |
| Vendor prices |   |   |   |   |   |   |
| Receiver | S9 | RX2 | LITE1 | Source |   |   |
| Vendor | Palisade Positioning, Spokane WA | Rimrock Instrument Co., Billings MT | Lodgepole Field Tech, Bozeman MT | vendor\_quotes\_Nov2026.pdf |   |   |
| Quote number | PP-26-1177 | 4482-B | 20261105-03 | vendor\_quotes\_Nov2026.pdf |   |   |
| Quote valid through | December 31, 2026 | December 31, 2026 | December 31, 2026 | vendor\_quotes\_Nov2026.pdf |   |   |
| Model | Halden S9 | Corvid RX2 | Trevane Lite 1 | vendor\_quotes\_Nov2026.pdf |   |   |
| Receiver part number | HS9-STD | RX2-03 | (none given) | vendor\_quotes\_Nov2026.pdf |   |   |
| Receiver list price | 6890 | 2795 | 1995 | vendor\_quotes\_Nov2026.pdf |   |   |
| Pole kit part number | HS9-PK | RX2-POLE | (none given) | vendor\_quotes\_Nov2026.pdf |   |   |
| Pole and bracket kit, each (not discounted) | 345 | 210 | 165 | vendor\_quotes\_Nov2026.pdf |   |   |
| Freight, per order | 45 | 65 | 40 | vendor\_quotes\_Nov2026.pdf |   |   |
| Quantity for receiver discount | 5 | 8 | 25 | vendor\_quotes\_Nov2026.pdf |   |   |
| Receiver discount at that quantity | 0.05 | 0.08 | 0 | Lite 1 quote: no discount under 25 units, rate not given |   |   |
| RTN login per receiver per year | 540 | 540 | 0 | Trial plan, "What we are testing". No quote on file. |   |   |
| Optional 3-year warranty, each | 0 | 240 | 0 | vendor\_quotes\_Nov2026.pdf |   |   |
| Warranty included | 3 years | 1 year | 2 years | vendor\_quotes\_Nov2026.pdf |   |   |
| Delivery | 2 to 3 weeks from PO | Ships within 5 business days | 10 business days | vendor\_quotes\_Nov2026.pdf |   |   |

**Sheet: Control**

| Control marks GR-01 to GR-12 |   |   |   |   |
|---|---|---|---|---|
| Sapphire Line Surveying, job 26-184, issued Oct 6, 2026. NAD83(2011) State Plane Montana, international feet. Largest horizontal uncertainty 0.05 ft at 95%. |   |   |   |   |
| Mark | Northing (ft) | Easting (ft) | Sky | Location |
| GR-01 | 1,001,422.40 | 825391 | Open | HQ yard, NE corner of truck apron |
| GR-02 | 1,001,131.38 | 825062 | Open | HQ pole yard, 12 ft W of gate post |
| GR-03 | 1,004,675.80 | 819207 | Open | Mullan substation, S of fence, gravel pad |
| GR-04 | 1,004,414.22 | 819426 | Open | Mullan substation, approach at county road |
| GR-05 | 978362 | 823357 | Partial | Feeder 412, pole 412-037, road shoulder |
| GR-06 | 978197 | 822809 | Partial | Feeder 412, pole 412-041, under cottonwood edge |
| GR-07 | 977831 | 822353 | Partial | Feeder 412, pole 412-046, N side of two-story house |
| GR-08 | 977669 | 821915 | Partial | Feeder 412, padmount 412-P3, cottonwood row to S |
| GR-09 | 970479 | 859606 | Canopy | Feeder 407 ROW, span 407-112/113, W edge, ponderosa |
| GR-10 | 970188 | 860127 | Canopy | Feeder 407 ROW, span 407-115/116, mixed conifer |
| GR-11 | 969966 | 860675 | Canopy | Feeder 407 ROW, draw below pole 407-119, Doug-fir |
| GR-12 | 969709 | 861207 | Canopy | Feeder 407 ROW, pole 407-123, Doug-fir, N aspect |

**Sheet: Raw\_export**

| OBJECTID | GlobalID | point\_id | receiver | visit | operator | shot\_note | ESRIGNSS\_RECEIVER | ESRIGNSS\_LATITUDE | ESRIGNSS\_LONGITUDE | ESRIGNSS\_ALTITUDE | ESRIGNSS\_H\_RMS | ESRIGNSS\_V\_RMS | ESRIGNSS\_FIXDATETIME | ESRIGNSS\_FIXTYPE | ESRIGNSS\_CORRECTIONAGE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1180 | {21636369-8B52-4B4A-97B7-50923CEB3FFD} | TEST | S9 | 1 | hmensah | office test | Halden S9 40217 | 46.9051 | -114.078 | 974.256 | 0.015 | 0.038 | 10/19/2026 14:34:00 | 4 | 2.4 |
| 1181 | {795B929E-9A9A-40FD-AA7B-5BF55EB561A4} | GR-01 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.9052 | -114.078 | 974.234 | 0.014 | 0.047 | 10/19/2026 14:44:43 | 4 | 2.3 |
| 1182 | {9B08923D-10C6-4FD9-94B2-B8FDA02F34A6} | GR-01 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.9052 | -114.078 | 975.032 | 0.495 | 1.165 | 10/19/2026 14:46:06 | 2 | 9 |
| 1183 | {781F9C58-D664-4FA9-A8A8-529F035EFA25} | GR-01 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.9052 | -114.078 | 979.061 | 5.368 | 10.175 | 10/19/2026 14:47:58 |   |   |
| 1184 | {31162427-3BFD-4D33-8D00-38EC42650644} | GR-01 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.9052 | -114.078 | 974.308 | 0.018 | 0.041 | 10/19/2026 14:49:24 | 4 | 1.6 |
| 1185 | {8A7D43B5-7863-4074-B797-0386FEE29476} | GR-02 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.9044 | -114.08 | 975.597 | 0.385 | 1.09 | 10/19/2026 14:55:47 | 2 | 8 |
| 1186 | {65AA9C82-79F2-48B0-8CB4-A0D7D6225675} | GR-02 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.9044 | -114.08 | 982.907 | 3.828 | 8.55 | 10/19/2026 14:57:15 |   |   |
| 1187 | {3B5F3D86-268E-4C45-9C6B-F1E1A399F82A} | GR-02 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.9044 | -114.08 | 974.089 | 0.021 | 0.044 | 10/19/2026 14:58:44 | 4 | 1.7 |
| 1188 | {ED038DB4-DE38-4784-A6D0-B944A2863A7F} | GR-02 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.9044 | -114.08 | 974.087 | 0.015 | 0.049 | 10/19/2026 15:00:18 | 4 | 1.6 |
| 1189 | {03E0A813-BDC2-4E99-A3D2-E49085EF3430} | GR-03 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.9132 | -114.104 | 956.53 | 4.794 | 10.175 | 10/19/2026 15:30:11 |   |   |
| 1190 | {28CE6F24-1064-4D51-86F8-DA3EABE19F58} | GR-03 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.9131 | -114.104 | 970.231 | 0.015 | 0.039 | 10/19/2026 15:31:40 | 4 | 1.4 |
| 1191 | {0AF438D2-9752-4D6A-B51E-8722C21B6092} | GR-03 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.9131 | -114.104 | 970.289 | 0.014 | 0.046 | 10/19/2026 15:32:50 | 4 | 2 |
| 1192 | {D2D58443-07F0-42CE-87B3-17D94D1FE09F} | GR-03 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.9131 | -114.104 | 970.507 | 0.455 | 1.205 | 10/19/2026 15:34:28 | 2 | 9 |
| 1193 | {98418117-7906-4596-84F9-794CDD933160} | GR-04 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.9125 | -114.103 | 970.057 | 0.018 | 0.041 | 10/19/2026 15:41:52 | 4 | 1.5 |
| 1194 | {633A50EE-E0F9-4038-AB8F-624FB804D820} | GR-04 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.9125 | -114.103 | 970.061 | 0.017 | 0.051 | 10/19/2026 15:43:41 | 4 | 2.1 |
| 1195 | {6D4B9ADB-EBCD-4F5E-89C1-8070B6D13089} | GR-04 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.9125 | -114.103 | 969.374 | 0.519 | 1.222 | 10/19/2026 15:45:41 | 2 | 3 |
| 1196 | {93B05A04-CD08-4B71-BA66-76B3651C5253} | GR-04 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.9125 | -114.103 | 960.016 | 3.877 | 8.55 | 10/19/2026 15:46:55 |   |   |
| 1197 | {2257989F-EF82-4C88-B6CE-D90A71D2AF72} | GR-05 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.8417 | -114.081 | 953.137 | 0.249 | 0.347 | 10/19/2026 16:19:33 | 5 | 2.4 |
| 1198 | {092FDDDF-18F2-441C-9D92-B243E0FD67DD} | GR-05 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8417 | -114.081 | 954.811 | 0.826 | 1.598 | 10/19/2026 16:21:03 | 2 | 5 |
| 1199 | {420B0EBE-378C-44DC-BEB0-ADF422CEDAFB} | GR-05 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8417 | -114.081 | 956.612 | 7.322 | 12.32 | 10/19/2026 16:22:41 |   |   |
| 1200 | {C76ABF43-6FA8-4DCA-AC0A-E4E2F729B4C8} | GR-05 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.8417 | -114.081 | 953.689 | 0.077 | 0.12 | 10/19/2026 16:24:09 | 4 | 2.3 |
| 1201 | {6BD0638B-4D10-4D8F-9AF0-105BA06C05A1} | GR-06 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8412 | -114.083 | 954.883 | 0.98 | 1.861 | 10/19/2026 16:32:53 | 2 | 3 |
| 1202 | {92F3277B-62C8-4185-955E-C1A581DAAD10} | GR-06 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8412 | -114.083 | 952.797 | 8.007 | 14.27 | 10/19/2026 16:34:50 |   |   |
| 1203 | {6856E45B-95C7-4AB4-88BA-FAD959D54505} | GR-06 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.8412 | -114.083 | 953.576 | 0.082 | 0.125 | 10/19/2026 16:36:48 | 4 | 2.4 |
| 1204 | {56363B4B-E779-4470-BB7D-AE0495918694} | GR-06 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.8412 | -114.083 | 953.703 | 0.028 | 0.062 | 10/19/2026 16:38:30 | 4 | 1.4 |
| 1205 | {07564931-EDCF-4109-AA6D-5547AE966193} | GR-07 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8401 | -114.085 | 938.177 | 5.211 | 10.11 | 10/19/2026 16:44:52 |   |   |
| 1206 | {9B16F809-FDB1-4F54-8799-7B6BDB3D1150} | GR-07 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.8401 | -114.085 | 953.492 | 0.071 | 0.108 | 10/19/2026 16:46:53 | 4 | 1 |
| 1207 | {B2D87D5E-29C0-4596-B210-9307ABD8952C} | GR-07 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.8401 | -114.085 | 953.684 | 0.215 | 0.303 | 10/19/2026 16:50:55 | 5 | 2.1 |
| 1208 | {8AB12C32-F6F2-4F41-938E-504EDC52BDCA} | GR-07 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8401 | -114.085 | 954.695 | 1.02 | 1.908 | 10/19/2026 16:52:46 | 2 | 10 |
| 1209 | {1AA4B640-91B1-478E-926B-AEAFE79A27E6} | GR-08 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.8396 | -114.087 | 953.143 | 0.074 | 0.116 | 10/19/2026 16:59:35 | 4 | 1.9 |
| 1210 | {A20AB57C-360C-4979-A7CF-94D7B6BCB64F} | GR-08 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.8396 | -114.087 | 953.207 | 0.248 | 0.331 | 10/19/2026 17:03:55 | 5 | 1.7 |
| 1211 | {445FAD2A-92D3-443A-BCF2-49F3D4E441C3} | GR-08 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8396 | -114.087 | 953.542 | 1.06 | 1.852 | 10/19/2026 17:05:40 | 2 | 10 |
| 1212 | {7B6471E2-103E-43C2-9FDA-F62548F2F8ED} | GR-08 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8396 | -114.087 | 950.947 | 6.68 | 12.32 | 10/19/2026 17:07:02 |   |   |
| 1213 | {7BC73A83-FD63-4D5B-A385-AC4BDA9BF98C} | GR-09 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.8259 | -113.935 | 1194.81 | 1.182 | 1.528 | 10/19/2026 17:39:14 | 2 | 8 |
| 1214 | {110D7C25-CCF3-40B3-9815-A3D516A91F39} | GR-09 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8259 | -113.935 | 1193.1 | 2.009 | 3.026 | 10/19/2026 17:40:35 | 2 | 4 |
| 1215 | {0526EF70-2698-4F4F-A5A8-181B691406BE} | GR-09 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8259 | -113.935 | 1199.68 | 10.337 | 16.48 | 10/19/2026 17:41:54 |   |   |
| 1216 | {6A4A5ED7-C4CF-4B96-AD59-298C4B3C74F7} | GR-09 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.8259 | -113.935 | 1196.44 | 1.222 | 1.49 | 10/19/2026 17:46:14 | 2 | 3 |
| 1217 | {9AE085BF-0B50-4A3F-9E71-5C0BDF6DA8E1} | GR-10 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8252 | -113.933 | 1210.57 | 2 | 3.205 | 10/19/2026 17:54:06 | 2 | 10 |
| 1218 | {60B7D02B-0B81-4439-82FA-7B1F9D5200EF} | GR-10 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8252 | -113.933 | 1209.13 | 10.652 | 16.48 | 10/19/2026 17:55:43 |   |   |
| 1219 | {8D04999D-54B9-493C-961C-ADBCB7EBB70C} | GR-10 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.8252 | -113.933 | 1209.08 | 0.79 | 0.923 | 10/19/2026 18:00:47 | 5 | 1.7 |
| 1220 | {47715C45-FB0A-41E3-AC00-7B1BE1830294} | GR-10 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.8251 | -113.933 | 1210.25 | 0.88 | 1.104 | 10/19/2026 18:04:58 | 2 | 9 |
| 1221 | {0938233C-FF9E-4840-BC67-523F81633ACF} | GR-11 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8246 | -113.93 | 1213.07 | 15.601 | 22.46 | 10/19/2026 18:14:10 |   |   |
| 1222 | {1BADB4F5-13B4-4A39-81DA-01354F468977} | GR-11 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.8246 | -113.93 | 1226.07 | 0.097 | 0.131 | 10/19/2026 18:16:14 | 4 | 2.3 |
| 1223 | {F2EAD0A8-0808-4F68-891B-A6AD998A0E31} | GR-11 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.8246 | -113.93 | 1225.9 | 1 | 1.186 | 10/19/2026 18:20:31 | 2 | 9 |
| 1224 | {4AA71C38-686E-40A9-B8AF-8C793287D050} | GR-11 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8246 | -113.93 | 1228.48 | 2.564 | 3.565 | 10/19/2026 18:21:45 | 2 | 4 |
| 1225 | {B09258CE-27FC-4832-836C-6D2A9C4792DA} | GR-12 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.824 | -113.928 | 1237.45 | 0.968 | 1.135 | 10/19/2026 18:30:41 | 5 | 1.3 |
| 1226 | {56FE09F7-DE26-445B-BAD9-D3A90ADD12E3} | GR-12 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.824 | -113.928 | 1236.76 | 0.515 | 0.68 | 10/19/2026 18:35:01 | 5 | 1.3 |
| 1227 | {236955E7-F56A-444E-9C35-D7ED5057326C} | GR-12 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.824 | -113.928 | 1239.12 | 1.895 | 2.883 | 10/19/2026 18:36:58 | 2 | 7 |
| 1228 | {6072C48F-60B6-4BB1-9C98-DA8AE58B7C6A} | GR-12 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.8241 | -113.928 | 1227.05 | 14.524 | 22.46 | 10/19/2026 18:38:52 |   |   |
| 1229 | {62DD8A70-8523-40C4-9EB1-35FA75DD67DE} | GR-09 | LITE1 | 2 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8259 | -113.935 | 1198.65 | 2.63 | 3.585 | 10/21/2026 14:54:00 | 2 | 8 |
| 1230 | {AE541AD6-987C-48BB-9DE8-BCB9A4D5E415} | GR-09 | INT | 2 | hmensah |   | Integrated (System) Location Provider | 46.8259 | -113.935 | 1187.89 | 8.273 | 14.27 | 10/21/2026 14:55:34 |   |   |
| 1231 | {F90EE1F2-9EC0-4609-9A42-36678F2BBBA3} | GR-09 | S9 | 2 | hmensah |   | Halden S9 40217 | 46.8259 | -113.935 | 1194.39 | 0.921 | 1.068 | 10/21/2026 15:00:22 | 5 | 1.5 |
| 1232 | {4573F541-81CC-4265-8FBF-40B8F0CC8DE3} | GR-09 | RX2 | 2 | hmensah |   | Corvid RX2-03318 | 46.8259 | -113.935 | 1194.82 | 0.543 | 0.671 | 10/21/2026 15:05:01 | 5 | 1.7 |
| 1233 | {B732F694-B866-417E-A260-DB3C6E6291D2} | GR-10 | INT | 2 | hmensah |   | Integrated (System) Location Provider | 46.8251 | -113.933 | 1200.64 | 8.81 | 14.27 | 10/21/2026 15:12:23 |   |   |
| 1234 | {6FFC71E4-4D14-475D-AFBA-436B3CD5B001} | GR-10 | S9 | 2 | hmensah |   | Halden S9 40217 | 46.8252 | -113.933 | 1208.13 | 0.807 | 1.094 | 10/21/2026 15:17:15 | 5 | 1.4 |
| 1235 | {4D90F551-8568-4935-821B-8CB9FA50ECD7} | GR-10 | RX2 | 2 | hmensah |   | Corvid RX2-03318 | 46.8251 | -113.933 | 1209.05 | 0.768 | 0.913 | 10/21/2026 15:21:06 | 5 | 2.3 |
| 1236 | {C9D459C5-02EE-40AB-96C2-ADC08C65F067} | GR-10 | LITE1 | 2 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.8251 | -113.933 | 1205.27 | 2.296 | 3.396 | 10/21/2026 15:22:39 | 2 | 6 |
| 1237 | {509BBD4D-9478-49A4-BCC9-E97F6A4B3989} | GR-11 | S9 | 2 | hmensah |   | Halden S9 40217 | 46.8246 | -113.93 | 1224.82 | 0.783 | 0.944 | 10/21/2026 15:35:24 | 5 | 1.6 |
| 1238 | {96D60464-9DA4-4F01-A063-63AB05222FB2} | GR-11 | RX2 | 2 | hmensah |   | Corvid RX2-03318 | 46.8246 | -113.93 | 1226.96 | 0.624 | 0.864 | 10/21/2026 15:39:46 | 5 | 1.1 |

… (182 more rows and more columns in the original file)
