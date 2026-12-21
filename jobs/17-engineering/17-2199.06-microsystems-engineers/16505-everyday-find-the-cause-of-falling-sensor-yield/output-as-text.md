# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KP-A100\_yield\_review\_2026-12-15.pptx

[Open the file](output/KP-A100_yield_review_2026-12-15.pptx) · PowerPoint slides, 434 KB

**Slide 1**

KOH-2 has etched wafer edges too thin since its October pump swap. That is the whole 6.5-point yield drop

Source: sort data P26-058 to P26-076, 93 wafers. Dollars: \$4.60 per good die, Q1 plan of 180 wafers.

1

87.9% to 81.5%  
average sort yield, four lots before and four lots after the swap. Goal is 86%.

\$35,500  
lost in Q1 if half the plan keeps going through KOH-2 as it is.

\$9,000  
more lost in Q1 to a bond spot on AB-2. It is in every lot we have data for.

Decisions needed today

1

P26-079: all 12 wafers in KOH-1.  
Two loads, Wednesday and Thursday. No wafers in KOH-2.

2

Keep KP-A100 off KOH-2 until it is fixed.  
Release it on edge thickness, not on center etch rate.

3

Order the AB-2 cathode plate, \$3,850.  
Five-week lead. Pays back in about 5.5 weeks of Q1 volume if it cures the spot.

4

Asteria: no yield reason to hold the Q1 order.  
Their wafers run 87.6% in KOH-1, against 88.3% for Norvane.

*Speaker notes:* Start with the answer. Yield went from 87.9% to 81.5%. Only the wafers etched in KOH-2 dropped. The loss is a ring of high-sensitivity die at the wafer edge, and it started with the first lot after the 10/12 pump replacement. We need four decisions today, and the first is for tomorrow morning.

---

**Slide 2**

Every lot since October 20 is below goal, and only the KOH-2 wafers fell

Source: workbook, Lots and Summary sheets. Highest pass only. P26-065 was etched entirely in KOH-1 while KOH-2 was down. Axis starts at 65%.

2

(chart)

| Wafers | Before | After | Points |
|---|---|---|---|
| All | 87.9% | 81.5% | −6.5 |
| KOH-1 | 88.5% | 87.5% | −1.0 |
| KOH-2 | 86.9% | 75.6% | −11.3 |

What the KOH-2 wafers lose: 89 high-sensitivity die (bin 7) per wafer. Every other wafer averages 4.  
Nothing else moved. Opens, resistance, leakage, offset and no-response counts match the normal wafers.  
It covers the drop: the extra bin 7 is worth 6.5 of the 6.5 points.

*Speaker notes:* Each lot is normally split, six wafers to each tank. Split the lot yield by tank and the drop is all in one half. KOH-1 moved one point; more than half of that point is one poor wafer, P26-076 W04, which has scattered fails and no pattern. The extra high-sensitivity die on KOH-2 wafers account for 6.5 points of the 6.5-point drop.

---

**Slide 3**

Same lot, same box of wafers: all six KOH-2 wafers have a ring of failed die, the six KOH-1 wafers do not

P26-068, etched 10/20, the first lot after the pump swap. Norvane wafers. Device side, flat down. Label: wafer, bonder, sort yield.

3

KOH-1  
87.3%

KOH-2  
76.9%

Good

Sensitivity high, bin 7 (thin diaphragm)

No response, bin 8 (bad seal or broken)

Other fails

*Speaker notes:* This is P26-068, the first lot after the swap. Top row KOH-1, bottom row KOH-2. The wafers are Norvane, not Asteria. Red is sensitivity too high, which means the diaphragm is too thin. All 24 KOH-2 wafers since the swap look like the bottom row. The dark patch at lower right follows the bonder, not the tank: it is on every AB-2 wafer in both rows. We come back to that on slide 6.

---

**Slide 4**

KOH-2 now leaves edges 1.7 µm thinner than the middle, and both release checks look past it

Source: S-045 thickness, 94 wafers; equipment log. Inner = center and 22 mm sites, edge = 42 mm sites. Axis starts at 19 µm.

4

Average diaphragm thickness across the wafer, µm

(chart)

What changed  
The recirculation pump was replaced on 10/12. The substitute is rated 22 L/min; the old one was 14. The very next KOH-2 load shows the ring.  
How sure we are  
Tank: certain. All 24 wafers through KOH-2 since the swap have it. None of the other 70 measured do.  
Pump: likely, not yet proven. It is the only hardware change logged. The fresh bath that day is ruled out: the 11/9 bath change did not help.  
Why we released it  
The tank release checks etch rate at the center only.  
The wafer release checks the nine-site mean, 22.0 ± 1.5 µm. All 24 ring wafers passed.

*Speaker notes:* Thin diaphragms read high: sensitivity goes as one over thickness squared. Center and mid-radius are normal. The edge is 1.7 microns thin, against about 0.2 before. The tank is certain. The pump is the likely cause: it is the only logged hardware change, the timing is exact, and more flow at the wafer edge fits a ring. New KOH went in the same day, but the 11/9 bath change did not help, so it is not the bath. We have not yet run the test that proves it, which is the same tank at 14 and at 22 L/min. Note a short etch-rate monitor will not show this: the edge runs only about 0.3% fast, which only adds up over the full 500 micron etch.

---

**Slide 5**

It is not the Asteria wafers: the drop started on a Norvane lot, and Asteria runs normally in KOH-1

Source: workbook, Asteria check sheet. Wafer averages. The fit holds KOH condition and bonder equal. Axis starts at 65%.

5

Sort yield by vendor, at the same KOH condition

(chart)

Wafers: KOH-1, 35 Norvane and 17 Asteria. KOH-2, 6 Norvane and 18 Asteria.

Why the timing misled us  
The first Asteria box arrived on 10/12, the day KOH-2 was released with the new pump.  
What separates them  
P26-068 was the first bad lot. It is Norvane, from the same box as P26-063 and P26-065, which ran 88% and 89%.  
With tank and bonder held equal, Asteria is 0.7 points lower, with a range of 2.2 lower to 0.9 higher. That is no real difference.  
For purchasing  
Nothing in sort yield says hold the order. This rests on two Asteria lots and 35 wafers. It says nothing about reliability.

*Speaker notes:* George was right that the timing lines up. The first Asteria box arrived on 10/12, the same day the pump was released. So the two have to be separated by comparing like with like. In KOH-1 the two vendors are within a point. In KOH-2 both vendors lose about 11 to 12 points. And P26-068, the first bad lot, came from the last Norvane box, the same box as P26-063 and P26-065, which were fine. Limits: two Asteria lots, 35 wafers, and sort yield only.

---

**Slide 6**

Ranked by value: the KOH-2 ring costs \$35,500 a quarter, the AB-2 bond spot \$9,000 and it has been there all along

Source: workbook, Losses Q1 sheet. Good die × \$4.60, 180 wafers, split evenly between tanks and bonders. AB-2 plate: equipment log, 11/18.

6

|   | Loss | Die lost | Q1 value |
|---|---|---|---|
| 1 | KOH-2 edge ring, since 10/20 | 86 per KOH-2 wafer | \$35,500 |
| 2 | AB-2 bond spot, every lot since at least September | 22 per AB-2 wafer | \$9,000 |
| – | Scattered fails, no tool or pattern behind them | 72 per wafer, all wafers | \$59,200 |

Scattered fails are the largest total, but there is no single thing to fix. They are spread over seven bins and look the same on every tank, bonder, prober and vendor.  
Fixing both tools takes a normal lot to about 89%. Fixing KOH-2 alone gets back to about 88%.  
AB-2 plate: \$3,850. Ordered today, it fits about January 19 and recovers about \$7,200 of Q1 if it cures the spot.

Same place on all 43 AB-2 wafers, 27 mm right and 21 mm below center. On none of the 50 AB-1 wafers.  
Likely the cathode plate. The log has noted pitting since August. The 11/18 cleaning did not change the spot.  
To confirm: do the pits sit under the spot?

*Speaker notes:* The second item has nothing to do with the drop. Every AB-2 wafer has a patch of dead die at the same place, 27 mm right and 21 mm below center. No AB-1 wafer does. It was already there in our first lot, bonded 9/8, and the August PM noted light pitting on the cathode plate. The November cleaning did not change it. Someone should confirm the pits sit where the spot is when the bonder is next open. Scattered fails are bigger in total, about \$59,000, but they are spread over every bin and every tool. They rise a little toward the edge, worth about 15 die a wafer, the same on all tools. That is the next place to look after these two. The three scrapped wafers had three different causes and count against line yield.

---

**Slide 7**

P26-079: run all 12 wafers in KOH-1, in two loads, Wednesday and Thursday. Put none in KOH-2

Source: workbook, Losses Q1 sheet; lot history; equipment log. Expected yields use the average AB-1 / AB-2 split.

7

| Option | Expected yield | Good die | What it means |
|---|---|---|---|
| KOH-1 only, two loads (recommended) | 87.8% | 7,120 | One extra KOH day. Done before on P26-065: 88.8% |
| Both tanks, as normal | 81.5% | 6,610 | Six wafers get the ring. Loses about 510 die, \$2,400 |
| Six in KOH-1, hold six for the KOH-2 fix | About 88% if fixed | Same if fixed | Splits the lot, and the repair date is unknown |

Run card  
Wed 12/16: W01 to W06, KOH-1.  
Thu 12/17: W07 to W12, KOH-1.  
At S-045: compare edge and inner thickness on all 12. Hold any wafer more than 0.5 µm apart.  
Bond: use AB-1 where slots allow. Each wafer moved off AB-2 saves about 22 die.

Watch for  
If KOH-1 goes down, hold the wafers. Do not move them to KOH-2.  
The 12/7 KOH-2 bath change does not clear it. The 11/9 change made no difference.  
KOH-1 bath age: 23 days on Wednesday, 24 on Thursday. P26-063 etched normally at 23. Run both loads before the next change, due about 12/21.

*Speaker notes:* Straight answer: not both tanks. KOH-1 only, two loads. We have done exactly this before, on P26-065 in October, and that was the best lot of the eight at 88.8%. It took one extra day at KOH and it still bonded six days after the first etch, the same gap as P26-068. The 12/7 bath change on KOH-2 does not clear it; the 11/9 change did not either. If KOH-1 goes down, hold the wafers. Moving AB-2 wafers to AB-1 is a bonus, not a condition.

---

**Slide 8**

Fix KOH-2 by restoring the old flow, prove it at the edge, and close the gap in both release checks

Owners and dates are proposed and not yet agreed. Edge check of 0.5 µm: normal wafers run 0.03 to 0.32 µm, ring wafers 1.38 to 1.86 µm.

8

|   | Action | Proposed owner | When |
|---|---|---|---|
| 1 | Throttle the KOH-2 pump to 14 L/min, measured with a flow meter. Run full-depth monitors at 14 and at 22 L/min and read all nine sites. | D. Brown, M. Arnold | Start this week |
| 2 | Return KOH-2 to KP-A100 only when edge and inner thickness agree within 0.5 µm. First product load is six wafers, checked before bond. | M. Arnold | After step 1 passes |
| 3 | Change both release checks. Tank: full-depth, nine-site monitor after any hardware work. Wafer: add the 0.5 µm edge check to TS-0412, section 6. | S. Wright | Use now on P26-079, then issue the revision |
| 4 | Order the AB-2 cathode plate and check that the pits match the spot. | D. Brown | Order today, fit about 1/19 |
| 5 | Check other products run through KOH-2 since 10/12 for thin edges. | M. Arnold | This week |
| 6 | Confirm KOH-1 can carry Q1 if KOH-2 stays out: 10 loads a month for KP-A100. | Ops | Before the first January lot |

If KOH-2 stays as it is, each split lot loses about 510 die, or \$2,400. Five lots a month is \$11,800.

*Speaker notes:* Step 1 is the test and the fix in one. If the ring goes away at 14 L/min and comes back at 22, the pump is proven. If it does not go away, look at what else moved when the tank was drained: baffles, fixture position, plumbing. Until KOH-2 is back, KOH-1 carries ten loads a month. At one load a day, which is what we have shown, that is about half its working days. I do not know what other products need from KOH-1, so that needs checking. Fallback we have not tested: cut KOH-2 etch time by about 40 seconds, which leaves the whole diaphragm about 0.9 micron thicker. On paper that puts about 98% of the tested die on ring wafers inside the sensitivity limits, against 85% now. It hides the ring rather than fixing it, so try it only on a test load.

## KP-A100\_yield\_workbook.xlsx

[Open the file](output/KP-A100_yield_workbook.xlsx) · Excel workbook, 2.5 MB

**Sheet: Start here**

| KP-A100 sort yield workbook |   |   |
|---|---|---|
| Lots P26-058 to P26-076. Backs the December 15, 2026 yield review. |   |   |
|   | Checks: all 7 OK |   |
| To add a lot |   |   |
| 1 | SortData | Paste the new die-level rows under the last row. Same ten columns as the prober file. Leave earlier passes in; the workbook uses the highest pass. |
| 2 | Thickness | Paste the new rows in columns A to N. Columns O to R are already filled to row 241. |
| 3 | Wafers | Paste the lot history rows in columns A to O. Everything from column P on fills in. |
| 4 | Lots | Type the lot number in the next blue cell in column A. Charts show the last 12 lots. |
| 5 | Inputs | Only if needed: a new substrate lot, the KOH-2 fix date, or the AB-2 plate date. |
| 6 | Checks | Confirm all read OK. |
| What is here |   |   |
|   | Summary | Before and after by tank and bonder, bins, thickness, charts |
|   | Losses Q1 | Ranked losses in dollars, plate payback, P26-079 comparison |
|   | Asteria check | Vendor comparison at equal KOH condition |
|   | Lots | One row per lot |
|   | Wafers | One row per wafer: history, bins, yield, thickness |
|   | Thickness / SortData | The source files as received |
|   | Inputs | Price, plan, limits, dates |
| Notes |   |   |
|   |   | Sort yield is bin 1 over 676 gross die, highest pass only. P26-060 W09 was sorted twice; pass 1 (bad contact) is ignored. |
|   |   | Three wafers never reached sort: P26-058 W12, P26-063 W02, P26-070 W11. They count against line yield, not sort yield. |
|   |   | A KOH-2 ring wafer is any wafer etched in KOH-2 on or after 10/12/2026 and before the fix date in Inputs. |
|   |   | Room for 240 wafers and 20 lots. Recalculation may take a few seconds because the bin counts read every die row. |
|   |   | Text boxes marked fixed do not update when lots are added. |

**Sheet: Summary**

| KP-A100 sort yield: what dropped |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sort yield = bin 1 / 676 gross die, highest pass only (TS-0412 Rev F). Averages are by wafer. |   |   |   |   |   |   |
| Before and after the KOH-2 pump swap |   |   |   |   |   |   |
| Wafers | Before | After pump | Change (pts) | Wafers before | Wafers after |   |
| All wafers | 0.8793 | 0.8145 | -6.4819 | 46 | 47 |   |
| KOH-1 wafers | 0.8854 | 0.8754 | -1.0078 | 29 | 23 |   |
| KOH-2 wafers | 0.869 | 0.7562 | -11.2727 | 17 | 24 |   |
| AB-1 wafers | 0.894 | 0.8275 | -6.6568 | 25 | 25 |   |
| AB-2 wafers | 0.8619 | 0.7998 | -6.2037 | 21 | 22 |   |
| Drop explained by extra bin 7 on KOH-2 (pts) |   |   | -6.4736 |   |   |   |
| Die lost per wafer, by bin |   |   |   |   |   |   |
| Bin | KOH-1 or before pump | KOH-2 after pump | AB-1 | AB-2 (old plate) |   |   |
| 2 Open / short | 15.5942 | 15.8333 | 15.3 | 16.0698 |   |   |
| 3 Bridge R | 10.5217 | 10.2917 | 10.04 | 10.9535 |   |   |
| 4 Leakage | 13.4638 | 12.7083 | 13.04 | 13.5349 |   |   |
| 5 Offset | 15.1594 | 14.375 | 14.96 | 14.9535 |   |   |
| 6 Sens low | 3.971 | 2.5833 | 3.62 | 3.6047 |   |   |
| 7 Sens high | 3.5507 | 89.25 | 27.18 | 23.907 |   |   |
| 8 No response | 20.2029 | 19.75 | 10 | 31.814 |   |   |
| Thickness after KOH (um) |   |   |   |   |   |   |
| Group | Inner mean | Edge mean | Edge minus inner | Passed today's release | Held by proposed edge check | Wafers measured |
| KOH-1, or KOH-2 before pump | 21.9577 | 21.7939 | -0.1638 | 70 | 0 | 70 |
| KOH-2 after pump | 21.8571 | 20.1773 | -1.6798 | 24 | 24 | 24 |

(2 charts on this sheet)

**Sheet: Losses Q1**

| What each loss is worth in Q1 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Plan: 180 wafers, 90 through KOH-2 and 90 on AB-2, at \$4.60 per good die |   |   |   |   |   |   |   |   |
| Ranked: losses with one tool behind them |   |   |   |   |   |   |   |   |
| Loss | Die/wafer, affected | Die/wafer, normal | Extra die lost per affected wafer | Affected wafers in Q1 | Good die lost in Q1 | Q1 value | Rank | How it is measured |
| KOH-2 edge ring (bin 7), since the 10/12 pump swap | 89.25 | 3.5507 | 85.6993 | 90 | 7712.93 | 35479.5 | 1 | Bin 7 is the last test, so every extra bin 7 die had passed everything else. |
| AB-2 bond spot (bin 8), in every lot on file | 31.814 | 10 | 21.814 | 90 | 1963.26 | 9030.98 | 2 | Bin 8 on AB-2 wafers less bin 8 on AB-1 wafers. Assumes recovered die pass sensitivity; about 1% would not. |
| Both |   |   |   |   | 9676.19 | 44510.5 |   |   |
| Not ranked: scattered fails with no tool or pattern behind them |   |   |   |   |   |   |   |   |
| Bin | Die/wafer | Q1 good die | Q1 value |   | Larger than either ranked item, but split over seven bins. Bins 2 to 6 show no significant difference by lot, tank, bonder, prober, fixture, substrate lot or operator (Kruskal-Wallis on die lost per wafer, smallest p = 0.16). They do rise toward the edge, the same on every tool: 6.4% of die inside … |   |   |   |
| 2 Open / short | 15.6559 | 2818.06 | 12963.1 |   |   |   |   |   |
| 3 Bridge R | 10.4624 | 1883.23 | 8662.84 |   |   |   |   |   |
| 4 Leakage | 13.2688 | 2388.39 | 10986.6 |   |   |   |   |   |
| 5 Offset | 14.957 | 2692.26 | 12384.4 |   |   |   |   |   |
| 6 Sens low | 3.6129 | 650.323 | 2991.48 |   |   |   |   |   |
| 7 Sens high (normal level) | 3.5507 | 639.13 | 2940 |   |   |   |   |   |
| 8 No response (normal level) | 10 | 1800 | 8280 |   |   |   |   |   |
| All scattered fails | 71.5077 | 12871.4 | 59208.4 |   |   |   |   |   |
| Cross-checks on the KOH-2 figure |   |   |   |   |   |   |   |   |
| Method | Good die lost per KOH-2 wafer | Q1 value |   |   |   |   |   |   |
| Extra bin 7 (used above) | 85.6993 | 35479.5 |   |   |   |   |   |   |
| After pump: KOH-1 wafers less KOH-2 wafers | 80.5308 | 33339.8 |   |   |   |   |   |   |
| KOH-2 before pump less KOH-2 after | 76.2034 | 31548.2 |   |   |   |   |   |   |
| AB-2 cathode plate payback |   |   |   |   |   |   |   |   |
| Plate fitted, earliest | 2027-01-19 |   |   |   |   |   |   |   |
| Share of Q1 left after fitting | 0.8 |   |   |   |   |   |   |   |
| Q1 value recovered if it cures the spot | 7224.78 |   |   |   |   |   |   |   |
| Less plate | -3850 |   |   |   |   |   |   |   |
| Net in Q1 | 3374.78 |   |   |   |   |   |   |   |
| Payback at plan volume (weeks) | 5.4811 |   |   |   |   |   |   |   |
| P26-079: both tanks or KOH-1 only |   |   |   |   |   |   |   |   |
|   | Both tanks, as normal | KOH-1 only | Difference |   |   |   |   |   |
| Expected sort yield | 0.8147 | 0.8781 | 6.3387 |   |   |   |   |   |
| Expected good die, 12 wafers | 6608.83 | 7123.02 | 514.196 |   |   |   |   |   |
| Value | 30400.6 | 32765.9 | 2365.3 |   |   |   |   |   |
| Wafers scrapped before sort (line yield, not in the figures above) |   |   |   |   |   |   |   |   |
| 3 of 96 wafers started. Reasons are in the Wafers sheet, Status and Comment. |   |   |   |   |   |   |   |   |

**Sheet: Asteria check**

| Is it the Asteria wafers? |   |   |   |   |   |
|---|---|---|---|---|---|
| Compare vendors only where the KOH condition is the same. |   |   |   |   |   |
| KOH condition | Norvane Silicon | Asteria Wafer Corp. | Asteria less Norvane (pts) | Norvane wafers | Asteria wafers |
| KOH-1 wafers | 0.8833 | 0.8762 | -0.713 | 35 | 17 |
| KOH-2 wafers, before pump | 0.869 | none |   | 17 | 0 |
| KOH-2 wafers, after pump | 0.7692 | 0.7519 | -1.7341 | 6 | 18 |
| All wafers (misleading: mixes the two) | 0.8673 | 0.8123 | -5.5041 | 58 | 35 |
| The drop started on P26-068, etched 10/20. That lot is Norvane, from the same substrate lot (SL-2219) as P26-063 and P26-065, which ran at 88% and 89%.<br>Asteria wafers etched in KOH-1 yield within a point of Norvane wafers etched in KOH-1. With KOH condition and bonder held equal (least-squares … |   |   |   |   |   |

**Sheet: Lots**

| By lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| To add a lot, type its number in the next blue cell in column A. The rest fills in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | First KOH date | Period | Substrate lot | Vendor | Wafers started | Wafers sorted | Sort yield | vs goal (pts) | KOH-1 wafers | KOH-2 wafers | AB-1 wafers | AB-2 wafers | Bin 7 per KOH-2 wafer | Bin 8 per AB-2 wafer | Bin 8 per AB-1 wafer |
| P26-058 | 2026-09-02 | 1 Before | SL-2207 | Norvane Silicon | 12 | 11 | 0.8813 | 2.1253 | 0.8826 | 0.8796 | 0.8923 | 0.868 | 2.4 | 33.2 | 9.8333 |
| P26-060 | 2026-09-11 | 1 Before | SL-2207 | Norvane Silicon | 12 | 12 | 0.8718 | 1.1795 | 0.8883 | 0.8553 | 0.8888 | 0.8548 | 4.6667 | 31.3333 | 11.8333 |
| P26-063 | 2026-09-23 | 1 Before | SL-2219 | Norvane Silicon | 12 | 11 | 0.8759 | 1.5874 | 0.8784 | 0.8738 | 0.8922 | 0.8473 | 3.3333 | 31 | 9 |
| P26-065 | 2026-10-08 | 1 Before | SL-2219 | Norvane Silicon | 12 | 12 | 0.8883 | 2.8314 | 0.8883 | none | 0.9031 | 0.8735 | none | 34 | 10 |
| P26-068 | 2026-10-20 | 2 After pump | SL-2219 | Norvane Silicon | 12 | 12 | 0.8211 | -3.8871 | 0.873 | 0.7692 | 0.8343 | 0.8079 | 85.5 | 29.6667 | 8.8333 |
| P26-070 | 2026-11-02 | 2 After pump | SL-2231 | Asteria Wafer Corp. | 12 | 11 | 0.8156 | -4.4373 | 0.8808 | 0.7613 | 0.838 | 0.7888 | 83.6667 | 31.2 | 8.6667 |
| P26-073 | 2026-11-12 | 2 After pump | SL-2231 | Asteria Wafer Corp. | 12 | 12 | 0.812 | -4.7993 | 0.894 | 0.73 | 0.8071 | 0.8189 | 109.5 | 31.2 | 11.8571 |
| P26-076 | 2026-11-24 | 2 After pump | SL-2240 | Asteria Wafer Corp. | 12 | 12 | 0.8094 | -5.0582 | 0.8545 | 0.7643 | 0.8338 | 0.785 | 78.3333 | 32.6667 | 9.8333 |
| Chart feed: last 12 lots. #N/A is deliberate, it keeps empty points off the charts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Lot yield | KOH-1 wafers | KOH-2 wafers | Goal | Edge-inner KOH-1 | Edge-inner KOH-2 |   |   |   |   |   |   |   |   |   |
| P26-058 | 0.8813 | 0.8826 | 0.8796 | 0.86 | -0.0953 | -0.1708 |   |   |   |   |   |   |   |   |   |
| P26-060 | 0.8718 | 0.8883 | 0.8553 | 0.86 | -0.1807 | -0.2083 |   |   |   |   |   |   |   |   |   |
| P26-063 | 0.8759 | 0.8784 | 0.8738 | 0.86 | -0.204 | -0.1757 |   |   |   |   |   |   |   |   |   |
| P26-065 | 0.8883 | 0.8883 | #N/A | 0.86 | -0.1667 | #N/A |   |   |   |   |   |   |   |   |   |
| P26-068 | 0.8211 | 0.873 | 0.7692 | 0.86 | -0.1492 | -1.6338 |   |   |   |   |   |   |   |   |   |
| P26-070 | 0.8156 | 0.8808 | 0.7613 | 0.86 | -0.1524 | -1.7308 |   |   |   |   |   |   |   |   |   |
| P26-073 | 0.812 | 0.894 | 0.73 | 0.86 | -0.1497 | -1.7143 |   |   |   |   |   |   |   |   |   |
| P26-076 | 0.8094 | 0.8545 | 0.7643 | 0.86 | -0.1534 | -1.6402 |   |   |   |   |   |   |   |   |   |
|   | #N/A | #N/A | #N/A | 0.86 | #N/A | #N/A |   |   |   |   |   |   |   |   |   |
|   | #N/A | #N/A | #N/A | 0.86 | #N/A | #N/A |   |   |   |   |   |   |   |   |   |
|   | #N/A | #N/A | #N/A | 0.86 | #N/A | #N/A |   |   |   |   |   |   |   |   |   |
|   | #N/A | #N/A | #N/A | 0.86 | #N/A | #N/A |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Wafers**

| By wafer |   |   |   | Blue headers: paste from the lot history, same column order. Dark headers: formulas, already filled to row 243. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot history (paste) |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Grouping |
| Lot | Wafer | Substrate lot | KOH fixture | KOH tank | KOH load | KOH date | KOH oper | Bonder | Bond date | Prober | Sort date | Sort oper | Status | Comment | Vendor |
| P26-058 | 1 | SL-2207 | F01 | KOH-1 | 1 | 2026-09-02 | WW | AB-1 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 2 | SL-2207 | F08 | KOH-1 | 1 | 2026-09-02 | WW | AB-2 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 3 | SL-2207 | F05 | KOH-1 | 1 | 2026-09-02 | WW | AB-1 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 4 | SL-2207 | F03 | KOH-1 | 1 | 2026-09-02 | WW | AB-2 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 5 | SL-2207 | F04 | KOH-1 | 1 | 2026-09-02 | WW | AB-1 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 6 | SL-2207 | F07 | KOH-1 | 1 | 2026-09-02 | WW | AB-2 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 7 | SL-2207 | F09 | KOH-2 | 1 | 2026-09-02 | MA | AB-1 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 8 | SL-2207 | F11 | KOH-2 | 1 | 2026-09-02 | MA | AB-2 | 2026-09-08 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 9 | SL-2207 | F06 | KOH-2 | 1 | 2026-09-02 | MA | AB-1 | 2026-09-09 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 10 | SL-2207 | F12 | KOH-2 | 1 | 2026-09-02 | MA | AB-2 | 2026-09-09 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 11 | SL-2207 | F10 | KOH-2 | 1 | 2026-09-02 | MA | AB-1 | 2026-09-09 | WP-1 | 2026-09-11 | DB | Sorted |   | Norvane Silicon |
| P26-058 | 12 | SL-2207 |   |   |   |   |   |   |   |   |   |   | Scrapped S-030 BS litho | Pulled for nitride SEM, not returned. | Norvane Silicon |
| P26-060 | 1 | SL-2207 | F12 | KOH-2 | 1 | 2026-09-11 | DB | AB-1 | 2026-09-16 | WP-2 | 2026-09-21 | SW | Sorted |   | Norvane Silicon |
| P26-060 | 2 | SL-2207 | F11 | KOH-2 | 1 | 2026-09-11 | DB | AB-2 | 2026-09-16 | WP-2 | 2026-09-21 | SW | Sorted |   | Norvane Silicon |
| P26-060 | 3 | SL-2207 | F04 | KOH-2 | 1 | 2026-09-11 | DB | AB-1 | 2026-09-16 | WP-1 | 2026-09-21 | WW | Sorted |   | Norvane Silicon |
| P26-060 | 4 | SL-2207 | F05 | KOH-2 | 1 | 2026-09-11 | DB | AB-2 | 2026-09-16 | WP-1 | 2026-09-21 | WW | Sorted |   | Norvane Silicon |
| P26-060 | 5 | SL-2207 | F06 | KOH-2 | 1 | 2026-09-11 | DB | AB-1 | 2026-09-16 | WP-2 | 2026-09-21 | SW | Sorted |   | Norvane Silicon |
| P26-060 | 6 | SL-2207 | F10 | KOH-2 | 1 | 2026-09-11 | DB | AB-2 | 2026-09-16 | WP-2 | 2026-09-21 | SW | Sorted |   | Norvane Silicon |
| P26-060 | 7 | SL-2207 | F09 | KOH-1 | 1 | 2026-09-11 | WW | AB-1 | 2026-09-16 | WP-2 | 2026-09-22 | SW | Sorted |   | Norvane Silicon |
| P26-060 | 8 | SL-2207 | F01 | KOH-1 | 1 | 2026-09-11 | WW | AB-2 | 2026-09-16 | WP-2 | 2026-09-22 | SW | Sorted |   | Norvane Silicon |
| P26-060 | 9 | SL-2207 | F03 | KOH-1 | 1 | 2026-09-11 | WW | AB-1 | 2026-09-17 | WP-1 | 2026-09-22 | DB | Sorted | Sorted twice. Pass 1 bad contact, card cleaned, re-sorted same shift. | Norvane Silicon |
| P26-060 | 10 | SL-2207 | F02 | KOH-1 | 1 | 2026-09-11 | WW | AB-2 | 2026-09-17 | WP-1 | 2026-09-22 | DB | Sorted |   | Norvane Silicon |
| P26-060 | 11 | SL-2207 | F07 | KOH-1 | 1 | 2026-09-11 | WW | AB-1 | 2026-09-17 | WP-1 | 2026-09-22 | DB | Sorted |   | Norvane Silicon |
| P26-060 | 12 | SL-2207 | F08 | KOH-1 | 1 | 2026-09-11 | WW | AB-2 | 2026-09-17 | WP-2 | 2026-09-22 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 1 | SL-2219 | F09 | KOH-1 | 1 | 2026-09-23 | MA | AB-1 | 2026-09-28 | WP-1 | 2026-10-01 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 2 | SL-2219 | F05 | KOH-1 | 1 | 2026-09-23 | MA |   |   |   |   |   | Scrapped S-040 KOH | Fixture F05 O-ring leak, front side attacked. Scrap. | Norvane Silicon |
| P26-063 | 3 | SL-2219 | F10 | KOH-1 | 1 | 2026-09-23 | MA | AB-1 | 2026-09-28 | WP-1 | 2026-10-01 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 4 | SL-2219 | F11 | KOH-1 | 1 | 2026-09-23 | MA | AB-2 | 2026-09-28 | WP-2 | 2026-10-01 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 5 | SL-2219 | F02 | KOH-1 | 1 | 2026-09-23 | MA | AB-1 | 2026-09-28 | WP-1 | 2026-10-01 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 6 | SL-2219 | F03 | KOH-1 | 1 | 2026-09-23 | MA | AB-1 | 2026-09-28 | WP-2 | 2026-10-01 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 7 | SL-2219 | F12 | KOH-2 | 1 | 2026-09-23 | WW | AB-1 | 2026-09-28 | WP-1 | 2026-10-02 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 8 | SL-2219 | F04 | KOH-2 | 1 | 2026-09-23 | WW | AB-2 | 2026-09-28 | WP-2 | 2026-10-02 | MA | Sorted |   | Norvane Silicon |
| P26-063 | 9 | SL-2219 | F07 | KOH-2 | 1 | 2026-09-23 | WW | AB-1 | 2026-09-29 | WP-2 | 2026-10-02 | MA | Sorted |   | Norvane Silicon |
| P26-063 | 10 | SL-2219 | F01 | KOH-2 | 1 | 2026-09-23 | WW | AB-2 | 2026-09-29 | WP-1 | 2026-10-02 | SW | Sorted |   | Norvane Silicon |
| P26-063 | 11 | SL-2219 | F06 | KOH-2 | 1 | 2026-09-23 | WW | AB-1 | 2026-09-29 | WP-2 | 2026-10-02 | MA | Sorted |   | Norvane Silicon |
| P26-063 | 12 | SL-2219 | F08 | KOH-2 | 1 | 2026-09-23 | WW | AB-2 | 2026-09-29 | WP-2 | 2026-10-02 | MA | Sorted |   | Norvane Silicon |
| P26-065 | 1 | SL-2219 | F04 | KOH-1 | 1 | 2026-10-08 | MA | AB-1 | 2026-10-14 | WP-2 | 2026-10-19 | MA | Sorted |   | Norvane Silicon |
| P26-065 | 2 | SL-2219 | F06 | KOH-1 | 1 | 2026-10-08 | MA | AB-2 | 2026-10-14 | WP-1 | 2026-10-19 | MA | Sorted |   | Norvane Silicon |
| P26-065 | 3 | SL-2219 | F12 | KOH-1 | 1 | 2026-10-08 | MA | AB-1 | 2026-10-14 | WP-2 | 2026-10-19 | MA | Sorted |   | Norvane Silicon |
| P26-065 | 4 | SL-2219 | F09 | KOH-1 | 1 | 2026-10-08 | MA | AB-2 | 2026-10-14 | WP-1 | 2026-10-19 | MA | Sorted |   | Norvane Silicon |
| P26-065 | 5 | SL-2219 | F08 | KOH-1 | 1 | 2026-10-08 | MA | AB-1 | 2026-10-14 | WP-1 | 2026-10-19 | MA | Sorted |   | Norvane Silicon |
| P26-065 | 6 | SL-2219 | F10 | KOH-1 | 1 | 2026-10-08 | MA | AB-2 | 2026-10-14 | WP-1 | 2026-10-19 | MA | Sorted |   | Norvane Silicon |
| P26-065 | 7 | SL-2219 | F11 | KOH-1 | 2 | 2026-10-09 | MA | AB-1 | 2026-10-14 | WP-2 | 2026-10-20 | DB | Sorted | 2nd KOH-1 load, KOH-2 down. | Norvane Silicon |
| P26-065 | 8 | SL-2219 | F01 | KOH-1 | 2 | 2026-10-09 | MA | AB-2 | 2026-10-14 | WP-2 | 2026-10-20 | DB | Sorted | 2nd KOH-1 load, KOH-2 down. | Norvane Silicon |
| P26-065 | 9 | SL-2219 | F03 | KOH-1 | 2 | 2026-10-09 | MA | AB-1 | 2026-10-15 | WP-2 | 2026-10-20 | DB | Sorted | 2nd KOH-1 load, KOH-2 down. | Norvane Silicon |
| P26-065 | 10 | SL-2219 | F02 | KOH-1 | 2 | 2026-10-09 | MA | AB-2 | 2026-10-15 | WP-2 | 2026-10-20 | DB | Sorted | 2nd KOH-1 load, KOH-2 down. | Norvane Silicon |
| P26-065 | 11 | SL-2219 | F05 | KOH-1 | 2 | 2026-10-09 | MA | AB-1 | 2026-10-15 | WP-1 | 2026-10-20 | MA | Sorted | 2nd KOH-1 load, KOH-2 down. | Norvane Silicon |
| P26-065 | 12 | SL-2219 | F07 | KOH-1 | 2 | 2026-10-09 | MA | AB-2 | 2026-10-15 | WP-1 | 2026-10-20 | MA | Sorted | 2nd KOH-1 load, KOH-2 down. | Norvane Silicon |
| P26-068 | 1 | SL-2219 | F09 | KOH-1 | 1 | 2026-10-20 | WW | AB-1 | 2026-10-26 | WP-2 | 2026-10-29 | DB | Sorted |   | Norvane Silicon |
| P26-068 | 2 | SL-2219 | F02 | KOH-1 | 1 | 2026-10-20 | WW | AB-2 | 2026-10-26 | WP-1 | 2026-10-29 | MA | Sorted |   | Norvane Silicon |
| P26-068 | 3 | SL-2219 | F01 | KOH-1 | 1 | 2026-10-20 | WW | AB-1 | 2026-10-26 | WP-2 | 2026-10-29 | DB | Sorted |   | Norvane Silicon |
| P26-068 | 4 | SL-2219 | F07 | KOH-1 | 1 | 2026-10-20 | WW | AB-2 | 2026-10-26 | WP-1 | 2026-10-29 | MA | Sorted |   | Norvane Silicon |
| P26-068 | 5 | SL-2219 | F05 | KOH-1 | 1 | 2026-10-20 | WW | AB-1 | 2026-10-26 | WP-1 | 2026-10-29 | MA | Sorted |   | Norvane Silicon |
| P26-068 | 6 | SL-2219 | F10 | KOH-1 | 1 | 2026-10-20 | WW | AB-2 | 2026-10-26 | WP-2 | 2026-10-29 | DB | Sorted |   | Norvane Silicon |
| P26-068 | 7 | SL-2219 | F06 | KOH-2 | 1 | 2026-10-20 | SW | AB-1 | 2026-10-26 | WP-2 | 2026-10-30 | SW | Sorted |   | Norvane Silicon |
| P26-068 | 8 | SL-2219 | F08 | KOH-2 | 1 | 2026-10-20 | SW | AB-2 | 2026-10-26 | WP-2 | 2026-10-30 | SW | Sorted |   | Norvane Silicon |
| P26-068 | 9 | SL-2219 | F03 | KOH-2 | 1 | 2026-10-20 | SW | AB-1 | 2026-10-27 | WP-1 | 2026-10-30 | SW | Sorted |   | Norvane Silicon |

… (162 more rows and more columns in the original file)

**Sheet: Thickness**

| LOT | WAFER | ETCH\_DATE | TANK | C | MID\_R | MID\_T | MID\_L | MID\_B | EDGE\_R | EDGE\_T | EDGE\_L | EDGE\_B | MEAN | Nine-site mean, recalculated | Inner mean (C + 4 MID) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P26-058 | 1 | 2026-09-02 | KOH-1 | 21.9 | 21.79 | 21.89 | 21.89 | 21.88 | 21.64 | 21.87 | 21.93 | 21.77 | 21.84 | 21.84 | 21.87 |
| P26-058 | 2 | 2026-09-02 | KOH-1 | 21.8 | 21.73 | 21.98 | 21.88 | 21.77 | 21.45 | 21.86 | 21.88 | 21.62 | 21.77 | 21.7744 | 21.832 |
| P26-058 | 3 | 2026-09-02 | KOH-1 | 21.51 | 21.37 | 21.49 | 21.26 | 21.24 | 21.26 | 21.52 | 21.26 | 21.12 | 21.34 | 21.3367 | 21.374 |
| P26-058 | 4 | 2026-09-02 | KOH-1 | 21.91 | 21.83 | 21.83 | 21.83 | 22 | 21.51 | 21.69 | 21.99 | 21.86 | 21.83 | 21.8278 | 21.88 |
| P26-058 | 5 | 2026-09-02 | KOH-1 | 21.87 | 21.75 | 22 | 21.75 | 22.01 | 21.91 | 21.82 | 21.8 | 21.84 | 21.86 | 21.8611 | 21.876 |
| P26-058 | 6 | 2026-09-02 | KOH-1 | 21.88 | 21.9 | 21.88 | 21.88 | 21.86 | 21.69 | 21.76 | 21.69 | 21.82 | 21.82 | 21.8178 | 21.88 |
| P26-058 | 7 | 2026-09-02 | KOH-2 | 21.79 | 21.61 | 22 | 21.86 | 21.52 | 21.26 | 21.88 | 21.71 | 21.23 | 21.65 | 21.6511 | 21.756 |
| P26-058 | 8 | 2026-09-02 | KOH-2 | 22.02 | 21.71 | 21.84 | 21.94 | 21.89 | 21.55 | 21.66 | 21.89 | 21.76 | 21.81 | 21.8067 | 21.88 |
| P26-058 | 9 | 2026-09-02 | KOH-2 | 21.42 | 21.48 | 21.38 | 21.38 | 21.5 | 21.64 | 21.34 | 21.19 | 21.37 | 21.41 | 21.4111 | 21.432 |
| P26-058 | 10 | 2026-09-02 | KOH-2 | 21.62 | 21.49 | 21.53 | 21.6 | 21.39 | 21.13 | 21.35 | 21.57 | 21 | 21.41 | 21.4089 | 21.526 |
| P26-058 | 11 | 2026-09-02 | KOH-2 | 21.67 | 21.39 | 21.54 | 21.58 | 21.47 | 21.44 | 21.5 | 21.43 | 21.18 | 21.47 | 21.4667 | 21.53 |
| P26-060 | 1 | 2026-09-11 | KOH-2 | 21.78 | 21.9 | 21.82 | 21.85 | 21.89 | 21.68 | 21.62 | 21.65 | 21.86 | 21.78 | 21.7833 | 21.848 |
| P26-060 | 2 | 2026-09-11 | KOH-2 | 21.86 | 21.77 | 21.8 | 21.88 | 21.7 | 21.45 | 21.72 | 21.65 | 21.52 | 21.7 | 21.7056 | 21.802 |
| P26-060 | 3 | 2026-09-11 | KOH-2 | 22.03 | 22.03 | 22.01 | 21.88 | 21.93 | 21.92 | 21.99 | 21.65 | 21.5 | 21.88 | 21.8822 | 21.976 |
| P26-060 | 4 | 2026-09-11 | KOH-2 | 21.72 | 21.67 | 21.7 | 21.63 | 21.7 | 21.55 | 21.39 | 21.28 | 21.45 | 21.57 | 21.5656 | 21.684 |
| P26-060 | 5 | 2026-09-11 | KOH-2 | 22.12 | 22.08 | 22.16 | 21.9 | 21.82 | 21.88 | 22.02 | 21.67 | 21.63 | 21.92 | 21.92 | 22.016 |
| P26-060 | 6 | 2026-09-11 | KOH-2 | 21.54 | 21.68 | 21.63 | 21.51 | 21.51 | 21.59 | 21.46 | 21.16 | 21.31 | 21.48 | 21.4878 | 21.574 |
| P26-060 | 7 | 2026-09-11 | KOH-1 | 21.78 | 21.68 | 21.71 | 21.81 | 21.7 | 21.5 | 21.42 | 21.59 | 21.73 | 21.66 | 21.6578 | 21.736 |
| P26-060 | 8 | 2026-09-11 | KOH-1 | 21.93 | 22.05 | 21.86 | 21.93 | 21.96 | 21.69 | 21.79 | 21.91 | 21.76 | 21.88 | 21.8756 | 21.946 |
| P26-060 | 9 | 2026-09-11 | KOH-1 | 21.48 | 21.58 | 21.57 | 21.38 | 21.58 | 21.49 | 21.43 | 21.22 | 21.29 | 21.45 | 21.4467 | 21.518 |
| P26-060 | 10 | 2026-09-11 | KOH-1 | 21.72 | 21.63 | 21.57 | 21.62 | 21.8 | 21.44 | 21.31 | 21.67 | 21.6 | 21.6 | 21.5956 | 21.668 |
| P26-060 | 11 | 2026-09-11 | KOH-1 | 21.95 | 21.98 | 21.92 | 21.9 | 21.93 | 21.94 | 21.91 | 21.54 | 21.58 | 21.85 | 21.85 | 21.936 |
| P26-060 | 12 | 2026-09-11 | KOH-1 | 22.03 | 21.85 | 21.92 | 21.91 | 21.99 | 21.61 | 21.65 | 21.9 | 21.67 | 21.84 | 21.8367 | 21.94 |
| P26-063 | 1 | 2026-09-23 | KOH-1 | 21.99 | 21.93 | 21.87 | 22.17 | 22.18 | 21.64 | 21.51 | 22 | 22.13 | 21.94 | 21.9356 | 22.028 |
| P26-063 | 3 | 2026-09-23 | KOH-1 | 22.12 | 21.86 | 21.88 | 22.13 | 22.02 | 21.63 | 21.65 | 21.7 | 21.75 | 21.86 | 21.86 | 22.002 |
| P26-063 | 4 | 2026-09-23 | KOH-1 | 22.11 | 21.93 | 21.94 | 21.92 | 21.96 | 21.85 | 21.81 | 21.79 | 21.64 | 21.88 | 21.8833 | 21.972 |
| P26-063 | 5 | 2026-09-23 | KOH-1 | 22.01 | 21.81 | 21.98 | 21.88 | 21.83 | 21.53 | 21.82 | 21.94 | 21.73 | 21.84 | 21.8367 | 21.902 |
| P26-063 | 6 | 2026-09-23 | KOH-1 | 22.03 | 21.99 | 22.02 | 22.23 | 22.11 | 21.7 | 21.91 | 22.3 | 21.81 | 22.01 | 22.0111 | 22.076 |
| P26-063 | 7 | 2026-09-23 | KOH-2 | 21.81 | 21.69 | 21.79 | 21.76 | 21.65 | 21.51 | 21.61 | 21.63 | 21.66 | 21.68 | 21.6789 | 21.74 |
| P26-063 | 8 | 2026-09-23 | KOH-2 | 22.13 | 22.17 | 22.07 | 22.09 | 22.18 | 22.12 | 21.85 | 21.84 | 21.97 | 22.05 | 22.0467 | 22.128 |
| P26-063 | 9 | 2026-09-23 | KOH-2 | 21.86 | 21.94 | 21.92 | 21.73 | 21.77 | 21.89 | 21.8 | 21.56 | 21.48 | 21.77 | 21.7722 | 21.844 |
| P26-063 | 10 | 2026-09-23 | KOH-2 | 21.82 | 21.81 | 21.9 | 21.75 | 21.81 | 21.75 | 21.6 | 21.48 | 21.64 | 21.73 | 21.7289 | 21.818 |
| P26-063 | 11 | 2026-09-23 | KOH-2 | 21.93 | 21.92 | 21.88 | 21.67 | 21.75 | 21.76 | 21.49 | 21.33 | 21.78 | 21.72 | 21.7233 | 21.83 |
| P26-063 | 12 | 2026-09-23 | KOH-2 | 21.85 | 21.65 | 21.47 | 21.87 | 21.83 | 21.5 | 21.33 | 21.76 | 21.82 | 21.67 | 21.6756 | 21.734 |
| P26-065 | 1 | 2026-10-08 | KOH-1 | 22.27 | 22.27 | 22.28 | 21.93 | 22.18 | 22.2 | 22.07 | 21.95 | 21.92 | 22.12 | 22.1189 | 22.186 |
| P26-065 | 2 | 2026-10-08 | KOH-1 | 22.2 | 22.17 | 22.12 | 21.98 | 22.13 | 22.24 | 22.16 | 21.88 | 21.96 | 22.09 | 22.0933 | 22.12 |
| P26-065 | 3 | 2026-10-08 | KOH-1 | 22.14 | 21.99 | 21.9 | 22.08 | 22.07 | 21.93 | 21.69 | 21.89 | 22.14 | 21.98 | 21.9811 | 22.036 |
| P26-065 | 4 | 2026-10-08 | KOH-1 | 21.99 | 21.83 | 22.03 | 21.9 | 21.94 | 21.66 | 21.73 | 21.72 | 21.86 | 21.85 | 21.8511 | 21.938 |
| P26-065 | 5 | 2026-10-08 | KOH-1 | 22.17 | 22.02 | 22.08 | 22.25 | 22.15 | 21.78 | 21.86 | 22.29 | 22.21 | 22.09 | 22.09 | 22.134 |
| P26-065 | 6 | 2026-10-08 | KOH-1 | 22.31 | 22.19 | 22.29 | 22.31 | 22.28 | 22.01 | 22.14 | 22.18 | 22.23 | 22.21 | 22.2156 | 22.276 |
| P26-065 | 7 | 2026-10-09 | KOH-1 | 22.03 | 21.9 | 22.16 | 22.24 | 21.93 | 21.83 | 22.14 | 22.03 | 21.77 | 22 | 22.0033 | 22.052 |
| P26-065 | 8 | 2026-10-09 | KOH-1 | 22.11 | 21.84 | 22.33 | 22.12 | 22.09 | 21.85 | 21.98 | 22.07 | 21.94 | 22.04 | 22.0367 | 22.098 |
| P26-065 | 9 | 2026-10-09 | KOH-1 | 22.1 | 21.93 | 22.03 | 22.31 | 21.95 | 21.81 | 22.03 | 22.05 | 21.82 | 22.01 | 22.0033 | 22.064 |
| P26-065 | 10 | 2026-10-09 | KOH-1 | 22.05 | 21.73 | 21.92 | 22.02 | 21.94 | 21.33 | 21.62 | 21.94 | 21.8 | 21.82 | 21.8167 | 21.932 |
| P26-065 | 11 | 2026-10-09 | KOH-1 | 22.08 | 22.02 | 21.97 | 22.13 | 22.13 | 21.58 | 21.81 | 21.87 | 21.84 | 21.94 | 21.9367 | 22.066 |
| P26-065 | 12 | 2026-10-09 | KOH-1 | 22.45 | 22.39 | 22.38 | 22.39 | 22.51 | 22.1 | 21.89 | 22.13 | 22.37 | 22.29 | 22.29 | 22.424 |
| P26-068 | 1 | 2026-10-20 | KOH-1 | 22.07 | 21.97 | 22.14 | 21.81 | 21.94 | 21.83 | 22.14 | 21.79 | 21.68 | 21.93 | 21.93 | 21.986 |
| P26-068 | 2 | 2026-10-20 | KOH-1 | 21.95 | 21.81 | 22.11 | 22.02 | 21.82 | 21.82 | 22.06 | 21.95 | 21.76 | 21.92 | 21.9222 | 21.942 |
| P26-068 | 3 | 2026-10-20 | KOH-1 | 22.1 | 21.8 | 22.01 | 22.1 | 22.02 | 21.59 | 21.97 | 21.89 | 21.64 | 21.9 | 21.9022 | 22.006 |
| P26-068 | 4 | 2026-10-20 | KOH-1 | 21.97 | 22.03 | 22.11 | 21.92 | 21.95 | 21.78 | 21.81 | 21.88 | 21.97 | 21.94 | 21.9356 | 21.996 |
| P26-068 | 5 | 2026-10-20 | KOH-1 | 22.17 | 22.23 | 22.27 | 22.25 | 22.43 | 21.84 | 21.85 | 22.41 | 22.22 | 22.19 | 22.1856 | 22.27 |
| P26-068 | 6 | 2026-10-20 | KOH-1 | 22.09 | 21.92 | 21.86 | 22.21 | 22.07 | 21.61 | 21.79 | 22.08 | 21.98 | 21.96 | 21.9567 | 22.03 |
| P26-068 | 7 | 2026-10-20 | KOH-2 | 22.08 | 22.07 | 22.02 | 21.88 | 21.94 | 20.48 | 20.41 | 20.24 | 20.24 | 21.26 | 21.2622 | 21.998 |
| P26-068 | 8 | 2026-10-20 | KOH-2 | 22.2 | 21.76 | 22.03 | 22.12 | 22 | 20.14 | 20.3 | 20.39 | 20.28 | 21.24 | 21.2467 | 22.022 |
| P26-068 | 9 | 2026-10-20 | KOH-2 | 22.03 | 21.78 | 21.68 | 21.79 | 21.91 | 20.09 | 19.87 | 20.2 | 20.27 | 21.07 | 21.0689 | 21.838 |
| P26-068 | 10 | 2026-10-20 | KOH-2 | 21.8 | 21.85 | 21.91 | 21.8 | 21.75 | 20.27 | 20.43 | 20.33 | 20.14 | 21.14 | 21.1422 | 21.822 |
| P26-068 | 11 | 2026-10-20 | KOH-2 | 22.14 | 21.74 | 22.04 | 21.85 | 21.73 | 20.27 | 20.29 | 20.08 | 19.91 | 21.12 | 21.1167 | 21.9 |
| P26-068 | 12 | 2026-10-20 | KOH-2 | 21.71 | 21.62 | 21.5 | 21.49 | 21.62 | 20.34 | 19.98 | 20.22 | 20.29 | 20.98 | 20.9744 | 21.588 |
| P26-070 | 1 | 2026-11-02 | KOH-2 | 22.09 | 21.93 | 21.89 | 22.07 | 22.05 | 20.12 | 20.21 | 20.35 | 20.42 | 21.24 | 21.2367 | 22.006 |

… (156 more rows and more columns in the original file)

**Sheet: SortData**

| LOT | WAFER | PASS | X | Y | BIN | RB\_KOHM | ILEAK\_NA | VOS\_MVV | SENS\_UVVPSI |
|---|---|---|---|---|---|---|---|---|---|
| P26-058 | 1 | 1 | -4 | 14 | 1 | 5.14 | 6 | -2.16 | 148.8 |
| P26-058 | 1 | 1 | -3 | 14 | 1 | 5.09 | 6 | 4 | 156.3 |
| P26-058 | 1 | 1 | -2 | 14 | 1 | 4.95 | 24 | 0.22 | 154.1 |
| P26-058 | 1 | 1 | -1 | 14 | 1 | 5.04 | 5 | -3.86 | 156.3 |
| P26-058 | 1 | 1 | 0 | 14 | 1 | 5.08 | 8 | 0.51 | 153.4 |
| P26-058 | 1 | 1 | 1 | 14 | 1 | 5.04 | 7 | 1.25 | 151.5 |
| P26-058 | 1 | 1 | 2 | 14 | 1 | 4.89 | 9 | -1.32 | 147.7 |
| P26-058 | 1 | 1 | 3 | 14 | 1 | 5.22 | 11 | -0.85 | 151.9 |
| P26-058 | 1 | 1 | 4 | 14 | 2 |   |   |   |   |
| P26-058 | 1 | 1 | 7 | 13 | 1 | 4.91 | 16 | -1 | 151.3 |
| P26-058 | 1 | 1 | 6 | 13 | 5 | 5.13 | 20 | 9.81 |   |
| P26-058 | 1 | 1 | 5 | 13 | 1 | 5.41 | 8 | 0.93 | 152.1 |
| P26-058 | 1 | 1 | 4 | 13 | 1 | 5.1 | 10 | -2.33 | 159.3 |
| P26-058 | 1 | 1 | 3 | 13 | 1 | 5.12 | 11 | 0.27 | 157.4 |
| P26-058 | 1 | 1 | 2 | 13 | 1 | 5.07 | 7 | 1.48 | 147 |
| P26-058 | 1 | 1 | 1 | 13 | 1 | 4.84 | 6 | -0.5 | 146.5 |
| P26-058 | 1 | 1 | 0 | 13 | 1 | 5.11 | 27 | 1.97 | 147.5 |
| P26-058 | 1 | 1 | -1 | 13 | 1 | 5.04 | 9 | 0.62 | 151.1 |
| P26-058 | 1 | 1 | -2 | 13 | 1 | 5.04 | 9 | 2.24 | 152 |
| P26-058 | 1 | 1 | -3 | 13 | 1 | 4.97 | 14 | 1.01 | 154.6 |
| P26-058 | 1 | 1 | -4 | 13 | 2 |   |   |   |   |
| P26-058 | 1 | 1 | -5 | 13 | 5 | 4.9 | 11 | -8.93 |   |
| P26-058 | 1 | 1 | -6 | 13 | 1 | 5.14 | 23 | -0.92 | 155.8 |
| P26-058 | 1 | 1 | -7 | 13 | 1 | 5.19 | 6 | 5.87 | 155.2 |
| P26-058 | 1 | 1 | -8 | 12 | 1 | 4.88 | 7 | 2.39 | 146.8 |
| P26-058 | 1 | 1 | -7 | 12 | 1 | 5.02 | 7 | -3.43 | 152.6 |
| P26-058 | 1 | 1 | -6 | 12 | 1 | 5.1 | 20 | -0.58 | 151.6 |
| P26-058 | 1 | 1 | -5 | 12 | 1 | 5.35 | 13 | 2.36 | 149.2 |
| P26-058 | 1 | 1 | -4 | 12 | 1 | 5.07 | 17 | -1.2 | 150.4 |
| P26-058 | 1 | 1 | -3 | 12 | 1 | 5.2 | 5 | -0.62 | 148 |
| P26-058 | 1 | 1 | -2 | 12 | 1 | 5.11 | 7 | -1.51 | 145.3 |
| P26-058 | 1 | 1 | -1 | 12 | 1 | 5.12 | 7 | 1.51 | 155.3 |
| P26-058 | 1 | 1 | 0 | 12 | 3 | 6.47 |   |   |   |
| P26-058 | 1 | 1 | 1 | 12 | 1 | 4.89 | 14 | -3.28 | 152.4 |
| P26-058 | 1 | 1 | 2 | 12 | 1 | 5.34 | 11 | 0.38 | 153.6 |
| P26-058 | 1 | 1 | 3 | 12 | 1 | 5.04 | 11 | -0.06 | 156.4 |
| P26-058 | 1 | 1 | 4 | 12 | 1 | 4.98 | 12 | 1.92 | 154.1 |
| P26-058 | 1 | 1 | 5 | 12 | 1 | 5.1 | 6 | 1.21 | 154.3 |
| P26-058 | 1 | 1 | 6 | 12 | 1 | 5.23 | 34 | 3.08 | 150.5 |
| P26-058 | 1 | 1 | 7 | 12 | 1 | 5.14 | 8 | 3.16 | 156.2 |
| P26-058 | 1 | 1 | 8 | 12 | 1 | 5.16 | 22 | 2.55 | 152.1 |
| P26-058 | 1 | 1 | 9 | 11 | 1 | 5.15 | 9 | 2.08 | 150.6 |
| P26-058 | 1 | 1 | 8 | 11 | 1 | 5.14 | 4 | 4.14 | 151.1 |
| P26-058 | 1 | 1 | 7 | 11 | 1 | 5.12 | 10 | -0.04 | 148.2 |
| P26-058 | 1 | 1 | 6 | 11 | 1 | 5.06 | 19 | 1.01 | 159.3 |
| P26-058 | 1 | 1 | 5 | 11 | 1 | 4.99 | 4 | 2.68 | 154.5 |
| P26-058 | 1 | 1 | 4 | 11 | 1 | 4.93 | 8 | 2.78 | 156.4 |
| P26-058 | 1 | 1 | 3 | 11 | 1 | 5.02 | 6 | 1.42 | 155.7 |
| P26-058 | 1 | 1 | 2 | 11 | 2 |   |   |   |   |
| P26-058 | 1 | 1 | 1 | 11 | 5 | 5.09 | 3 | 9.9 |   |
| P26-058 | 1 | 1 | 0 | 11 | 1 | 5.01 | 13 | 0.25 | 150.6 |
| P26-058 | 1 | 1 | -1 | 11 | 1 | 5.15 | 16 | 2.26 | 155.4 |
| P26-058 | 1 | 1 | -2 | 11 | 1 | 5.2 | 14 | 0.11 | 149.5 |
| P26-058 | 1 | 1 | -3 | 11 | 1 | 4.99 | 9 | 0.2 | 156.7 |
| P26-058 | 1 | 1 | -4 | 11 | 1 | 4.87 | 10 | -3.48 | 151.9 |
| P26-058 | 1 | 1 | -5 | 11 | 1 | 5.2 | 11 | 2.87 | 148.2 |
| P26-058 | 1 | 1 | -6 | 11 | 1 | 5.22 | 10 | -2.27 | 151.5 |
| P26-058 | 1 | 1 | -7 | 11 | 1 | 5.13 | 5 | 5.45 | 142.6 |
| P26-058 | 1 | 1 | -8 | 11 | 1 | 4.97 | 20 | -1.23 | 152 |

… (63,485 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Blue cells are typed in. Everything else in the workbook follows from them and from the three data sheets. |   |   |
| Item | Value | Source / note |
| Value per good die (\$) | 4.6 | Abigail, Dec 11 |
| Q1 lots per month | 5 | Abigail, Dec 11 |
| Months in plan | 3 | Q1 2027 |
| Wafers per lot | 12 | Abigail, Dec 11. No allowance taken for wafers scrapped before sort. |
| Share of wafers etched in KOH-2 | 0.5 | Plan: split evenly between tanks |
| Share of wafers bonded on AB-2 | 0.5 | Plan: split evenly between bonders |
| Gross die per wafer | 676 | TS-0412 Rev F, section 3 |
| Sort yield goal, by lot | 0.86 | TS-0412 Rev F, section 5 |
| Engineering hold, wafer yield under | 0.5 | TS-0412 Rev F, section 5 |
| Thickness release target (um) | 22 | TS-0412 Rev F, section 6 |
| Thickness release tolerance, nine-site mean (um) | 1.5 | TS-0412 Rev F, section 6 |
| Proposed edge check: edge mean within this of inner mean (um) | 0.5 | PROPOSED, not in TS-0412. Normal wafers run 0.03 to 0.32 thin at the edge; post-pump KOH-2 wafers run 1.38 to 1.86. |
| KOH-2 released with substitute pump | 2026-10-12 | Equipment log, 10/12/2026 |
| KOH-2 fixed (leave blank until it is) |   | Type the first KOH date after the fix. Later KOH-2 wafers then stop counting as ring wafers. |
| AB-2 new cathode plate fitted (leave blank until it is) |   | Type the first bond date on the new plate. Later AB-2 wafers then stop counting as old-plate wafers. |
| AB-2 cathode plate, quoted (\$) | 3850 | Equipment log, 11/18/2026 |
| AB-2 cathode plate lead time (weeks) | 5 | Equipment log, 11/18/2026 |
| Plate order date assumed | 2026-12-15 | Assumes the order is approved at the Tuesday review |
| Quarter start | 2027-01-01 |   |
| Quarter end | 2027-03-31 |   |
| Substrate lots (add new receipts here so the vendor lookup works) |   |   |
| Substrate lot | Vendor | Received / remarks |
| SL-2207 | Norvane Silicon | 2026-07-14 |
| SL-2219 | Norvane Silicon | 2026-08-27. Last Norvane box, vendor lead time went to 22 wk |
| SL-2231 | Asteria Wafer Corp. | 2026-10-12. First receipt from new vendor. Incoming inspection OK |
| SL-2240 | Asteria Wafer Corp. | 2026-11-09 |

**Sheet: Checks**

| Checks |   |   |   |
|---|---|---|---|
| All should read OK. After adding a lot, look here first. |   |   |   |
| Check | This | Should equal | Result |
| Die rows in SortData = rows matched to a wafer | 63544 | 63544 | OK |
| Wafers with sort data = wafers marked Sorted | 93 | 93 | OK |
| Every sorted wafer has the full gross die count | 93 | 93 | OK |
| Every etched wafer not scrapped at KOH has thickness | 94 | 94 | OK |
| Thickness means add up to the file's own MEAN column (1 = yes) | 1 | 1 | OK |
| Wafers belonging to a lot listed in Lots | 96 | 96 | OK |
| Every substrate lot is in Inputs (count missing) | 0 | 0 | OK |
