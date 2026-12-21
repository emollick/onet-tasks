# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KS-40R\_cost\_study\_report.docx

[Open the file](output/KS-40R_cost_study_report.docx) · Word document, 207 KB

Work order ME-26-0038, for the design review of January 22, 2026  
To: Beverly Adams, Product Management \| Requested by: Priya Garza \| Prepared by: Process Lab

#### Result

**KS-40R meets the \$6.00 limit once the crews are qualified. We recommend going ahead.** On the 12 qualified pairs it costs \$4.32 more per unit than KS-40, one-time cost included. The 95% confidence interval is \$3.38 to \$5.26, all of it under \$6.00.

Over all 18 pairs the difference is \$5.90, but the interval is \$4.51 to \$7.28. It crosses \$6.00, so **on all 18 pairs the data does not settle it**. The first six pairs were the crews’ qualification lots. They carried extra labor that is now mostly gone.

Table 1. Unit production cost and the difference (n = lots, or pairs for a difference)

| **\$ per good unit**                            | **n**  | **Mean**    | **SD**   | **95% confidence interval** | **\$6.00 limit** |
|-------------------------------------------------|--------|-------------|----------|-----------------------------|------------------|
| All 18 pairs: KS-40                             | 18     | \$260.57    | 1.29     | \$259.93 to \$261.22        |                  |
| All 18 pairs: KS-40R                            | 18     | \$265.14    | 2.59     | \$263.85 to \$266.42        |                  |
| All 18: difference before one-time cost         | 18     | +\$4.56     | 2.78     | +\$3.18 to +\$5.94          |                  |
| **All 18: difference with one-time cost**       | **18** | **+\$5.90** | **2.78** | **+\$4.51 to +\$7.28**      | **Not settled**  |
| 12 qualified pairs: KS-40                       | 12     | \$260.63    | 1.36     | \$259.77 to \$261.49        |                  |
| 12 qualified pairs: KS-40R                      | 12     | \$263.62    | 0.89     | \$263.05 to \$264.18        |                  |
| 12 qualified: difference before one-time cost   | 12     | +\$2.98     | 1.48     | +\$2.05 to +\$3.92          |                  |
| **12 qualified: difference with one-time cost** | **12** | **+\$4.32** | **1.48** | **+\$3.38 to +\$5.26**      | **Meets**        |

#### Recommendation

Go ahead with KS-40R, based on the 12 qualified pairs. Production will be built by qualified crews, and the split was set in the build plan before the first lot. The plan does not say which set decides, so **Product Management should confirm this basis at the review**. Three conditions go with it:

- **Hold the recycled extrusion price.** It is the main risk. The upper end of the interval has \$0.74 of room, which a 2.7% rise in the price of the recycled back plate and cover would use up. Get a firm price before release.

- **Build it with crews signed off on WI-40R-50.** All six qualification pairs came out over the limit.

- **Recheck scrap early in production.** The scrap saving is likely but not firm. KS-40R meets the limit without it.

At 9,600 units a year the change costs about **\$41,500 a year** for three years, then about \$28,700 a year.

Figure 1. Cost of every lot, and the difference within each pair

(picture: Left: unit cost of each lot by pair for both designs. Right: KS-40R minus KS-40 with one-time cost by pair, with means, 95% intervals and the \$6.00 limit.)

#### Where the difference comes from

On qualified pairs, material is the main reason KS-40R costs more: +\$5.47 per unit. Energy, waste and scrap give back about \$2.93 of it, and extra direct labor adds \$0.60.

Table 2. Difference by cost element, KS-40R minus KS-40, \$ per unit

| **Element**                    | **KS-40**  | **KS-40R** | **Diff., qual.** | **SD**   | **95% CI**             | **Diff., all 18** | **SD**   | **95% CI**             | **Differs?** |
|--------------------------------|------------|------------|------------------|----------|------------------------|-------------------|----------|------------------------|--------------|
| Material                       | 237.51     | 242.98     | +\$5.47          | 0.00     | fixed by BOM           | +\$5.47           | 0.00     | fixed by BOM           | Yes          |
| Direct labor                   | 19.56      | 20.16      | +\$0.60          | 0.44     | +\$0.32 to +\$0.88     | +\$1.86           | 2.19     | +\$0.77 to +\$2.95     | Yes          |
| Rework labor                   | 0.39       | 0.23       | −\$0.16          | 0.39     | −\$0.41 to +\$0.08     | −\$0.15           | 0.37     | −\$0.34 to +\$0.04     | Not shown    |
| Scrap                          | 1.43       | 0.34       | −\$1.09          | 1.38     | −\$1.96 to −\$0.21     | −\$0.76           | 1.37     | −\$1.44 to −\$0.07     | Likely       |
| Process energy                 | 1.20       | 0.14       | −\$1.06          | 0.05     | −\$1.09 to −\$1.03     | −\$1.07           | 0.06     | −\$1.10 to −\$1.04     | Yes          |
| Waste                          | 0.54       | −0.24      | −\$0.78          | 0.07     | −\$0.83 to −\$0.73     | −\$0.80           | 0.09     | −\$0.84 to −\$0.75     | Yes          |
| **Total before one-time cost** | **260.63** | **263.62** | **+\$2.98**      | **1.48** | **+\$2.05 to +\$3.92** | **+\$4.56**       | **2.78** | **+\$3.18 to +\$5.94** | **Yes**      |

Columns 2 to 6 are the 12 qualified pairs. Columns 7 to 9 are all 18 pairs. Negative means KS-40R costs less. Values may not add because of rounding.

**Elements that really differ:** material, direct labor, process energy and waste. They differ in both sets of pairs.

**Scrap: likely lower on KS-40R, not firm.** Its interval stays below zero in both sets, but only just (p = 0.02 qualified, 0.03 all 18). With five elements tested at once we look for p under 0.01. The saving is mostly control boards: 10 of 432 were scrapped on KS-40, all for potting faults, against 1 of 428 on KS-40R.

**Rework labor:** no difference shown.

Table 3. What each design change does to material and labor, \$ per unit (labor: 12 qualified pairs)

| **Design change**                  | **Material** | **Operation it affects**    | **Labor** | **SD** | **95% CI**         |
|------------------------------------|--------------|-----------------------------|-----------|--------|--------------------|
| Recycled, anodized extrusions      | +\$5.45      | Op 10, cut, drill and tap   | +\$0.20   | 0.11   | +\$0.13 to +\$0.26 |
| No wash and powder coat            | −\$1.06      | Op 20, wash and powder coat | −\$1.73   | 0.08   | −\$1.78 to −\$1.68 |
| Conformal coat replaces potting    | −\$2.07      | Op 40, board protection     | −\$0.40   | 0.07   | −\$0.45 to −\$0.36 |
| Gasket, inserts and captive screws | +\$2.54      | Op 50, final assembly       | +\$2.42   | 0.31   | +\$2.22 to +\$2.62 |
| Pulp trays                         | +\$0.26      | Op 70, pack                 | +\$0.14   | 0.05   | +\$0.11 to +\$0.17 |
| End caps and take-apart label      | +\$0.35      | None assigned               |           |        |                    |

Material is exact. It comes from the two bills of material and has no lot-to-lot spread. Ops 30 and 60 showed no difference in labor; their figures are in the workbook.

#### Did the extra labor level off?

**Yes, though not to zero.** Extra direct labor fell from about \$6.93 per unit on each crew’s first lot to \$2.33 on the third and \$1.08 on the fourth. After sign-off it averages \$0.60 (SD 0.44, 95% CI \$0.32 to \$0.88, 12 pairs). On the six qualification pairs it averaged \$4.38 (SD 2.10, 95% CI \$2.18 to \$6.58).

Figure 2. Extra KS-40R labor by crew build number (shaded: qualification lots)

(picture: Extra direct labor in dollars and extra op 50 minutes per unit, by crew, for KS-40R lots 1 to 9. Both fall over the first three to four lots and then stay level.)

After sign-off the trend is −\$0.10 per further lot (95% CI −\$0.25 to +\$0.06, p = 0.21), which is not distinguishable from flat. Final assembly, where the new work is, is flat at 4.2 extra minutes per unit (SD 0.54, 95% CI 3.9 to 4.5). That work is permanent. The labor saved by dropping the powder coat covers most of it. A small further fall is still possible and would favor KS-40R.

#### How firm is the limit result?

MEP-114 counts the limit as met only when the whole interval, one-time cost included, is under it. Table 4 repeats the test on the qualified pairs under other choices.

Table 4. Difference with one-time cost, qualified pairs, \$ per unit

| **Case**                            | **Pairs** | **Mean**    | **SD**   | **95% confidence interval** | **\$6.00 limit** |
|-------------------------------------|-----------|-------------|----------|-----------------------------|------------------|
| **As measured**                     | **12**    | **+\$4.32** | **1.48** | **+\$3.38 to +\$5.26**      | **Meets**        |
| No credit for lower scrap           | 12        | +\$5.41     | 0.43     | +\$5.13 to +\$5.68          | Meets            |
| No credit for lower scrap or rework | 12        | +\$5.57     | 0.41     | +\$5.31 to +\$5.83          | Meets            |
| Short lot of 20 (pair 12) left out  | 11        | +\$4.18     | 1.46     | +\$3.19 to +\$5.16          | Meets            |
| Adjusted for crew and build order   | 12        | +\$4.32     | 1.36     | +\$3.43 to +\$5.21          | Meets            |
| Last eight pairs only (11 to 18)    | 8         | +\$4.71     | 0.77     | +\$4.06 to +\$5.36          | Meets            |
| Crew 1 only                         | 6         | +\$3.62     | 1.34     | +\$2.21 to +\$5.02          | Meets            |
| Crew 2 only                         | 6         | +\$5.02     | 1.35     | +\$3.60 to +\$6.44          | Not settled      |
| Recycled extrusion price up 2.5%    | 12        | +\$5.01     | 1.48     | +\$4.08 to +\$5.95          | Meets            |
| Recycled extrusion price up 5.0%    | 12        | +\$5.71     | 1.48     | +\$4.77 to +\$6.65          | Not settled      |

**Crew 2 alone is not settled.** It has only six pairs, and its mean of \$5.02 is under the limit. It ran \$1.40 above crew 1 (95% CI −\$0.33 to +\$3.13, p = 0.10, 12 pairs), which could be chance. The gap is almost entirely scrap.

**Other room.** At the upper end of the interval, the limit still holds if one-time cost runs up to \$21,000 over the quotes, or if total volume falls to about 18,500 units instead of 28,800. Qualifying both crews again would cost about \$680 in all, or 2 cents per unit over the program.

#### Yearly cost at plan volume

Table 5. Added cost per year at 9,600 units

| **Per year, 2026 to 2028**               | **12 qualified** | **95% CI**               | **All 18 pairs** | **95% CI**               |
|------------------------------------------|------------------|--------------------------|------------------|--------------------------|
| Recurring production cost                | \$28,700         | \$19,600 to \$37,700     | \$43,800         | \$30,500 to \$57,100     |
| One-time cost, \$38,400 over three years | \$12,800         |                          | \$12,800         |                          |
| **Total**                                | **\$41,500**     | **\$32,400 to \$50,500** | **\$56,600**     | **\$43,300 to \$69,900** |

For scale, \$6.00 per unit would be \$57,600 a year. The \$38,400 is paid up front, so the first full year takes about \$67,100 in cash and later years about \$28,700.

#### Method

The pilot built 18 pairs of lots on Line 3 from October 6 to December 11, 2025. Each pair is one KS-40 and one KS-40R lot, built back to back by the same crew. We used a **paired t analysis**: subtract within each pair, then work with the 18 or 12 differences. The lot is one observation. Costs follow MEP-114, with FY2026 rates and standard costs throughout. Factory burden, engineering time, freight and selling cost are out.

**Assumptions checked.** On the qualified pairs the differences are close to normal (normal-plot correlation 0.992, above the critical 0.928). There is no significant trend (p = 0.35), crew effect (p = 0.10) or build-order effect (p = 0.45). All 18 pairs do have a trend (p = 0.003), because of the learning in pairs 1 to 6. Read the 18-pair interval as the average of this pilot, not as a forecast of production.

**Records.** All 36 lots stay in. One voided ticket (missed clock-off on L3-2413) and three down-time tickets (92 minutes) are out. The board-cure meter was changed during L3-2419, so its two readings are added. Lot L3-2427 had 20 units and is costed on 20.

#### What this study cannot tell

- Whether KS-40R works and lasts as well as KS-40. Function and cycle life are tested separately under ECR‑2291.

- Whether prices will hold. Material is at FY2026 standard cost and one-time cost is at supplier quotes. The intervals cover lot-to-lot variation only.

- How other crews, other lines or larger lots would do. Two crews built lots of 24 over ten weeks.

- Any saving after the sale. KS-40R boards can be repaired, and that value is not counted here.

- The material used in recoats and refills. It is not logged. It should be small, and there was more of that work on KS-40.

Every figure is in the companion workbook, KS-40R_cost_study_workbook.xlsx. Changing a rate there updates its results; this report is fixed at the January 2026 rates.

## KS-40R\_cost\_study\_workbook.xlsx

[Open the file](output/KS-40R_cost_study_workbook.xlsx) · Excel workbook, 162 KB

**Sheet: Summary**

| KS-40 vs. KS-40R production cost study: results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Work order ME-26-0038, ECR-2291, per MEP-114 Rev C. Everything on this sheet is a formula. Change the yellow cells on Rates or BOM and it updates. |   |   |   |   |   |   |   |
| 1. Unit production cost, \$ per good unit |   |   |   |   |   |   |   |
|   | Lots | Mean | SD | 95% low | 95% high |   |   |
| KS-40, all 18 pairs | 18 | 260.574 | 1.2916 | 259.932 | 261.216 |   |   |
| KS-40R, all 18 pairs | 18 | 265.136 | 2.5887 | 263.849 | 266.423 |   |   |
| KS-40, 12 qualified pairs | 12 | 260.631 | 1.3562 | 259.77 | 261.493 |   |   |
| KS-40R, 12 qualified pairs | 12 | 263.616 | 0.8914 | 263.05 | 264.182 |   |   |
| Difference, KS-40R minus KS-40, \$ per unit, and the limit check |   |   |   |   |   |   |   |
|   | Pairs | Mean | SD | 95% low | 95% high | Limit | Result |
| All 18, before one-time cost | 18 | 4.562 | 2.7779 | 3.1806 | 5.9434 |   |   |
| All 18, with one-time cost | 18 | 5.8953 | 2.7779 | 4.5139 | 7.2767 | 6 | Not settled |
| 12 qualified, before one-time cost | 12 | 2.9845 | 1.4777 | 2.0456 | 3.9234 |   |   |
| 12 qualified, with one-time cost | 12 | 4.3178 | 1.4777 | 3.379 | 5.2567 | 6 | Meets the limit |
| 2. Difference by element, \$ per unit |   |   |   |   |   |   |   |
| Element | All 18: mean | 95% low | 95% high | Qualified: mean | 95% low | 95% high | Differs? (qualified) |
| Material | 5.472 | 5.472 | 5.472 | 5.472 | 5.472 | 5.472 | Yes, by BOM |
| Direct labor | 1.8617 | 0.7749 | 2.9485 | 0.6022 | 0.3245 | 0.8799 | Yes |
| Rework labor | -0.1495 | -0.3356 | 0.0367 | -0.1639 | -0.4125 | 0.0846 | Not shown |
| Scrap | -0.7562 | -1.4393 | -0.073 | -1.0879 | -1.9629 | -0.213 | Likely, not firm |
| Process energy | -1.0701 | -1.0996 | -1.0407 | -1.0564 | -1.0857 | -1.027 | Yes |
| Waste | -0.7959 | -0.842 | -0.7499 | -0.7815 | -0.828 | -0.7349 | Yes |
| Total | 4.562 | 3.1806 | 5.9434 | 2.9845 | 2.0456 | 3.9234 | Yes |
| 3. Extra direct labor on KS-40R |   |   |   |   |   |   |   |
|   | Pairs | Mean | SD | 95% low | 95% high | p value |   |
| Qualification pairs, \$ per unit | 6 | 4.3808 | 2.0967 | 2.1804 | 6.5812 | 0.0037 |   |
| Qualified pairs, \$ per unit | 12 | 0.6022 | 0.437 | 0.3245 | 0.8799 | 0.0006 |   |
| Trend after sign-off, \$ per crew build | 12 | -0.0953 | 0.0714 | -0.2543 | 0.0637 | 0.2113 |   |
| Reading: the extra labor fell during qualification, with no significant trend after it. |   |   |   |   |   |   |   |
| 5. Yearly cost of the change at plan volume |   |   |   |   |   |   |   |
|   | Mean | 95% low | 95% high | At the limit |   |   |   |
| All 18: recurring | 43795.3 | 30533.8 | 57056.8 |   |   |   |   |
| All 18: one-time cost, spread | 12800 | 12800 | 12800 |   |   |   |   |
| All 18: total per year | 56595.3 | 43333.8 | 69856.8 | 57600 |   |   |   |
| 12 qualified: recurring | 28651.2 | 19638.1 | 37664.3 |   |   |   |   |
| 12 qualified: one-time cost, spread | 12800 | 12800 | 12800 |   |   |   |   |
| 12 qualified: total per year | 41451.2 | 32438.1 | 50464.3 | 57600 |   |   |   |
| Question 4 (limit check) is answered by the green rows in the difference table above. The spread one-time cost ends after three years. |   |   |   |   |   |   |   |
| Tie-outs on Checks: all 12 agree |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Rates**

| Rates and program inputs |   |   |   |
|---|---|---|---|
| FY2026 rates from Cost Accounting, effective 01/01/2026. Yellow cells with blue type are inputs. Part costs are on BOM. |   |   |   |
| Labor grade | Rate | Unit | Source |
| G1 | 27.4 | \$ / hr | FY2026\_cost\_rates, Labor. Wage plus fringe, no burden. |
| G2 | 30.85 | \$ / hr | FY2026\_cost\_rates, Labor. Wage plus fringe, no burden. |
| G3 | 34.6 | \$ / hr | FY2026\_cost\_rates, Labor. Wage plus fringe, no burden. |
| G4 | 38.95 | \$ / hr | FY2026\_cost\_rates, Labor. Wage plus fringe, no burden. |
| Operation | Op no. | Labor grade | Work center |
| Cut/drill/tap back plate &amp; cover | 10 | G2 | WC 310 |
| Wash &amp; powder coat (KS-40 only) | 20 | G2 | WC 320 |
| Gearmotor subassembly | 30 | G3 | WC 330 |
| Board protection and cure | 40 | G3 | WC 340 |
| Final assembly | 50 | G3 | WC 350 |
| Run-in &amp; closing force test | 60 | G4 | WC 360 |
| Pack | 70 | G1 | WC 370 |
| Energy and waste | Rate | Unit | Remark |
| Electricity | 0.121 | \$ / kWh | Plant all-in average |
| Special waste | 2.35 | \$ / lb | Coating sludge, filters, uncured resin |
| General trash | 0.14 | \$ / lb | Includes foam offcuts |
| Aluminum chips &amp; cutoffs | -0.68 | \$ / lb | Credit from recycler |
| One-time cost, KS-40R | Cost | Unit | Supplier quote |
| Extrusion dies, back plate and cover | 17800 | \$ | Q-11873 |
| Insert and screw fixture with DC driver, WC 350 | 9650 | \$ | Q-11902 |
| UV cure head and shield, WC 340 | 6300 | \$ | Q-11866 |
| Pulp tray mold | 4650 | \$ | Q-11915 |
| Total one-time cost | 38400 | \$ | PB-25-017 section 6 shows \$38,400 |
| Program input | Value | Unit | Source |
| Plan volume | 9600 | units / yr | PB-25-017 section 6, 2026 to 2028 |
| Years to spread one-time cost | 3 | years | MEP-114 section 5, no interest |
| Cost limit over KS-40, one-time cost included | 6 | \$ / unit | PB-25-017 section 7, Product Management |
| Confidence level | 0.95 |   | MEP-114 section 4, two-sided |
| One-time cost per unit | 1.3333 | \$ / unit | Total one-time cost / (plan volume x years) |

**Sheet: BOM**

| Costed bills of material, side by side |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| KS-40 Rev H and KS-40R Rev B. FY2026 standard cost, frozen 01/05/2026. Each part is priced once, so a change reaches both designs and the scrap cost. |   |   |   |   |   |   |   |   |   |
| Part no. | Description | UOM | Std cost, \$ / UOM | Qty per KS-40 | Qty per KS-40R | KS-40, \$ | KS-40R, \$ | Difference, \$ | Design change |
| KM-10401 | Back plate, extr. 6063-T5, primary, mill finish | EA | 9.8 | 1 | 0 | 9.8 | 0 | -9.8 | Recycled, anodized extrusions |
| KM-10402 | Cover, extr. 6063-T5, primary, mill finish | EA | 12.6 | 1 | 0 | 12.6 | 0 | -12.6 | Recycled, anodized extrusions |
| KM-10451 | Back plate, extr. 6063-T5, 75% recycled, clear anod. | EA | 11.95 | 0 | 1 | 0 | 11.95 | 11.95 | Recycled, anodized extrusions |
| KM-10452 | Cover, extr. 6063-T5, 75% recycled, clear anod. | EA | 15.9 | 0 | 1 | 0 | 15.9 | 15.9 | Recycled, anodized extrusions |
| KL-90401 | Powder, polyester TGIC-free, dark bronze | KG | 7.9 | 0.11 | 0 | 0.869 | 0 | -0.869 | Powder and pretreat dropped |
| KL-90420 | Pretreat, zirconium, concentrate | L | 6.4 | 0.03 | 0 | 0.192 | 0 | -0.192 | Powder and pretreat dropped |
| KE-31520 | Potting tray, control board | EA | 0.85 | 1 | 0 | 0.85 | 0 | -0.85 | Board protection |
| KL-90510 | Potting compound, 2-part epoxy | KG | 14.6 | 0.145 | 0 | 2.117 | 0 | -2.117 | Board protection |
| KL-90515 | Conformal coat, acrylic, UV-cure | KG | 64 | 0 | 0.014 | 0 | 0.896 | 0.896 | Board protection |
| KH-00455 | Screw, captive, M4 x 14, SS | EA | 0.162 | 0 | 8 | 0 | 1.296 | 1.296 | Gear cover |
| KH-00460 | Insert, threaded, M4, brass | EA | 0.088 | 0 | 8 | 0 | 0.704 | 0.704 | Gear cover |
| KL-90530 | Adhesive, structural acrylic (gear cover) | KG | 52 | 0.018 | 0 | 0.936 | 0 | -0.936 | Gear cover |
| KM-10470 | Gasket, gear cover, EPDM | EA | 1.48 | 0 | 1 | 0 | 1.48 | 1.48 | Gear cover |
| KM-10410 | End cap, ABS, black | EA | 1.24 | 2 | 0 | 2.48 | 0 | -2.48 | End caps |
| KM-10460 | End cap, PP, post-consumer, black | EA | 1.36 | 0 | 2 | 0 | 2.72 | 2.72 | End caps |
| KP-70120 | Foam set, EPE, 2-pc | SET | 2.42 | 1 | 0 | 2.42 | 0 | -2.42 | Packaging |
| KP-70140 | Tray set, molded pulp, 2-pc | SET | 2.68 | 0 | 1 | 0 | 2.68 | 2.68 | Packaging |
| KL-90215 | Label, material ID / take-apart | EA | 0.11 | 0 | 1 | 0 | 0.11 | 0.11 | Take-apart label |
| KE-20118 | Gearmotor, 24 VDC brushless, 50:1 | EA | 64.2 | 1 | 1 | 64.2 | 64.2 | 0 | Common part |
| KE-20240 | Encoder, incremental, 2-ch, 500 PPR | EA | 9.85 | 1 | 1 | 9.85 | 9.85 | 0 | Common part |
| KE-31077 | Power supply, 120 VAC / 24 VDC, 150 W | EA | 21.4 | 1 | 1 | 21.4 | 21.4 | 0 | Common part |
| KE-31502 | Control board assy, operator logic | EA | 38.65 | 1 | 1 | 38.65 | 38.65 | 0 | Common part |
| KE-31610 | Harness, main | EA | 7.45 | 1 | 1 | 7.45 | 7.45 | 0 | Common part |
| KE-31614 | Harness, motor/encoder | EA | 4.1 | 1 | 1 | 4.1 | 4.1 | 0 | Common part |
| KE-31620 | Switch, ON/OFF/HOLD-OPEN, rocker | EA | 2.35 | 1 | 1 | 2.35 | 2.35 | 0 | Common part |
| KE-31640 | Terminal block, 8-pos, pluggable | EA | 1.9 | 1 | 1 | 1.9 | 1.9 | 0 | Common part |
| KE-31655 | Fuse holder w/ 3 A slow-blow | EA | 1.12 | 1 | 1 | 1.12 | 1.12 | 0 | Common part |
| KH-00412 | Screw, PHMS M5 x 12, zinc | EA | 0.043 | 14 | 14 | 0.602 | 0.602 | 0 | Common part |
| KH-00418 | Screw, PHMS M4 x 10, zinc | EA | 0.031 | 10 | 10 | 0.31 | 0.31 | 0 | Common part |
| KH-00430 | Nut, flange M5, zinc | EA | 0.024 | 6 | 6 | 0.144 | 0.144 | 0 | Common part |
| KL-90110 | Grease, synthetic, NLGI 2 | KG | 18.5 | 0.012 | 0.012 | 0.222 | 0.222 | 0 | Common part |
| KL-90200 | Label set, UL / rating / serial | SET | 0.64 | 1 | 1 | 0.64 | 0.64 | 0 | Common part |
| KL-90310 | Installation manual, EN/ES/FR | EA | 0.88 | 1 | 1 | 0.88 | 0.88 | 0 | Common part |
| KM-11210 | Spring cartridge, closing | EA | 14.3 | 1 | 1 | 14.3 | 14.3 | 0 | Common part |
| KM-11215 | Screw, spring preload adj. | EA | 0.92 | 1 | 1 | 0.92 | 0.92 | 0 | Common part |
| KM-11302 | Output spindle, 4140, hardened | EA | 11.75 | 1 | 1 | 11.75 | 11.75 | 0 | Common part |
| KM-11310 | Bearing, flanged, 20 mm | EA | 2.18 | 2 | 2 | 4.36 | 4.36 | 0 | Common part |
| KM-11324 | Belt, timing, HTD 5M x 15 | EA | 4.05 | 1 | 1 | 4.05 | 4.05 | 0 | Common part |
| KM-11326 | Pulley, 24T, motor side | EA | 3.12 | 1 | 1 | 3.12 | 3.12 | 0 | Common part |
| KM-11327 | Pulley, 48T, spindle side | EA | 4.86 | 1 | 1 | 4.86 | 4.86 | 0 | Common part |
| KM-12007 | Bracket, motor mount, CRS zinc | EA | 3.4 | 1 | 1 | 3.4 | 3.4 | 0 | Common part |
| KM-12011 | Isolator, vibration, M5 | EA | 0.38 | 4 | 4 | 1.52 | 1.52 | 0 | Common part |
| KP-70010 | Carton, RSC, 275# C-flute | EA | 3.15 | 1 | 1 | 3.15 | 3.15 | 0 | Common part |
| Total material per unit |   |   |   |   |   | 237.512 | 242.984 | 5.472 |   |
| Material difference by design change |   |   |   |   |   |   |   |   |   |
| Design change |   |   |   |   |   | KS-40, \$ | KS-40R, \$ | Difference, \$ |   |
| Recycled, anodized extrusions |   |   |   |   |   | 22.4 | 27.85 | 5.45 |   |
| Powder and pretreat dropped |   |   |   |   |   | 1.061 | 0 | -1.061 |   |
| Board protection |   |   |   |   |   | 2.967 | 0.896 | -2.071 |   |
| Gear cover |   |   |   |   |   | 0.936 | 3.48 | 2.544 |   |
| End caps |   |   |   |   |   | 2.48 | 2.72 | 0.24 |   |
| Packaging |   |   |   |   |   | 2.42 | 2.68 | 0.26 |   |
| Take-apart label |   |   |   |   |   | 0 | 0.11 | 0.11 |   |
| Total of changes |   |   |   |   |   |   |   | 5.472 |   |

**Sheet: Results**

| Cost by element, with paired t statistics |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Difference = KS-40R minus KS-40 within each pair. n is the number of pairs; the lot is the observation. Rounded values may not add. |   |   |   |   |   |   |   |   |   |   |
| All 18 pairs |   |   |   |   |   |   |   |   |   |   |
| Element | Pairs | KS-40, \$ | KS-40R, \$ | Difference, \$ | SD, \$ | 95% low, \$ | 95% high, \$ | p value | Share of diff. | Differs between designs? |
| Material | 18 | 237.512 | 242.984 | 5.472 | 0 | 5.472 | 5.472 | exact | 1.1995 | Yes, by BOM |
| Direct labor | 18 | 19.7067 | 21.5684 | 1.8617 | 2.1854 | 0.7749 | 2.9485 | 0.0021 | 0.4081 | Yes |
| Rework labor | 18 | 0.4063 | 0.2568 | -0.1495 | 0.3743 | -0.3356 | 0.0367 | 0.1085 | -0.0328 | Not shown |
| Scrap | 18 | 1.175 | 0.4189 | -0.7562 | 1.3737 | -1.4393 | -0.073 | 0.032 | -0.1658 | Likely, not firm |
| Process energy | 18 | 1.2127 | 0.1426 | -1.0701 | 0.0591 | -1.0996 | -1.0407 | 0 | -0.2346 | Yes |
| Waste | 18 | 0.5612 | -0.2347 | -0.7959 | 0.0925 | -0.842 | -0.7499 | 0 | -0.1745 | Yes |
| Total before one-time cost | 18 | 260.574 | 265.136 | 4.562 | 2.7779 | 3.1806 | 5.9434 | 0 | 1 | Yes |
| One-time cost per unit |   |   |   | 1.3333 |   |   |   |   |   |   |
| Total with one-time cost | 18 |   |   | 5.8953 | 2.7779 | 4.5139 | 7.2767 |   |   | Not settled |
| 12 qualified pairs (7 to 18) |   |   |   |   |   |   |   |   |   |   |
| Element | Pairs | KS-40, \$ | KS-40R, \$ | Difference, \$ | SD, \$ | 95% low, \$ | 95% high, \$ | p value | Share of diff. | Differs between designs? |
| Material | 12 | 237.512 | 242.984 | 5.472 | 0 | 5.472 | 5.472 | exact | 1.8335 | Yes, by BOM |
| Direct labor | 12 | 19.5622 | 20.1644 | 0.6022 | 0.437 | 0.3245 | 0.8799 | 0.0006 | 0.2018 | Yes |
| Rework labor | 12 | 0.389 | 0.2251 | -0.1639 | 0.3912 | -0.4125 | 0.0846 | 0.1745 | -0.0549 | Not shown |
| Scrap | 12 | 1.4261 | 0.3382 | -1.0879 | 1.3771 | -1.9629 | -0.213 | 0.0193 | -0.3645 | Likely, not firm |
| Process energy | 12 | 1.2 | 0.1436 | -1.0564 | 0.0463 | -1.0857 | -1.027 | 0 | -0.3539 | Yes |
| Waste | 12 | 0.5421 | -0.2394 | -0.7815 | 0.0732 | -0.828 | -0.7349 | 0 | -0.2618 | Yes |
| Total before one-time cost | 12 | 260.631 | 263.616 | 2.9845 | 1.4777 | 2.0456 | 3.9234 | 0 | 1 | Yes |
| One-time cost per unit |   |   |   | 1.3333 |   |   |   |   |   |   |
| Total with one-time cost | 12 |   |   | 4.3178 | 1.4777 | 3.379 | 5.2567 |   |   | Meets the limit |
| 6 qualification pairs (1 to 6), for reference |   |   |   |   |   |   |   |   |   |   |
| Element | Pairs | KS-40, \$ | KS-40R, \$ | Difference, \$ | SD, \$ | 95% low, \$ | 95% high, \$ | p value | Share of diff. | Differs between designs? |
| Material | 6 | 237.512 | 242.984 | 5.472 | 0 | 5.472 | 5.472 | exact | 0.7091 | Yes, by BOM |
| Direct labor | 6 | 19.9955 | 24.3763 | 4.3808 | 2.0967 | 2.1804 | 6.5812 | 0.0037 | 0.5677 | Yes |
| Rework labor | 6 | 0.4409 | 0.3204 | -0.1205 | 0.3717 | -0.5106 | 0.2696 | 0.4632 | -0.0156 | Not shown |
| Scrap | 6 | 0.6728 | 0.5802 | -0.0926 | 1.2047 | -1.3569 | 1.1717 | 0.858 | -0.012 | Not shown |
| Process energy | 6 | 1.2382 | 0.1405 | -1.0977 | 0.0762 | -1.1778 | -1.0177 | 0 | -0.1422 | Yes |
| Waste | 6 | 0.5996 | -0.2253 | -0.8249 | 0.1257 | -0.9568 | -0.6929 | 0 | -0.1069 | Yes |
| Total before one-time cost | 6 | 260.459 | 268.176 | 7.717 | 1.8749 | 5.7495 | 9.6846 | 0.0002 | 1 | Yes |
| One-time cost per unit |   |   |   | 1.3333 |   |   |   |   |   |   |
| Total with one-time cost | 6 |   |   | 9.0504 | 1.8749 | 7.0828 | 11.0179 |   |   | Does not meet |
| Unit cost of each design (one-sample t interval on lot unit costs) |   |   |   |   |   |   |   |   |   |   |
| Set and design | Lots | Mean, \$ | SD, \$ | 95% low, \$ | 95% high, \$ |   |   |   |   |   |
| KS-40, all 18 | 18 | 260.574 | 1.2916 | 259.932 | 261.216 |   |   |   |   |   |
| KS-40R, all 18 | 18 | 265.136 | 2.5887 | 263.849 | 266.423 |   |   |   |   |   |
| KS-40, qualified 12 | 12 | 260.631 | 1.3562 | 259.77 | 261.493 |   |   |   |   |   |
| KS-40R, qualified 12 | 12 | 263.616 | 0.8914 | 263.05 | 264.182 |   |   |   |   |   |
| Material is standard cost times quantity, so its difference is fixed by the BOM. It has no lot-to-lot spread and no p value. |   |   |   |   |   |   |   |   |   |   |
| "Yes" means p is under 0.01, which allows for five elements being tested at once (0.05 / 5). "Likely, not firm" means p is between 0.01 and 0.05. |   |   |   |   |   |   |   |   |   |   |
| Use the Difference rows to compare designs. The separate unit-cost intervals include day and crew effects that pairing removes. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pairs**

| Unit cost by pair |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dollars per good unit. Each row is one KS-40 lot and one KS-40R lot built back to back by the same crew. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | KS-40, \$ per unit |   |   |   |   |   |   | KS-40R, \$ per unit |   |   |   |   |
| Pair | Crew | Stage | KS-40 built | Material | Direct labor | Rework labor | Scrap | Process energy | Waste | Total | Material | Direct labor | Rework labor | Scrap | Process energy |
| 1 | 1 | Qualification | First | 237.512 | 19.6572 | 0.698 | 0.2204 | 1.1974 | 0.6669 | 259.952 | 242.984 | 26.3976 | 0.2403 | 0.8313 | 0.1417 |
| 2 | 2 | Qualification | First | 237.512 | 19.3657 | 0 | 1.6458 | 1.1646 | 0.673 | 260.361 | 242.984 | 26.4791 | 0.4565 | 0 | 0.1472 |
| 3 | 1 | Qualification | Second | 237.512 | 20.1724 | 0.4091 | 1.6458 | 1.265 | 0.7154 | 261.72 | 242.984 | 24.1212 | 0.4085 | 0 | 0.1397 |
| 4 | 2 | Qualification | Second | 237.512 | 21.2678 | 0.9927 | 0.525 | 1.1676 | 0.4314 | 261.897 | 242.984 | 25.095 | 0.4085 | 1.325 | 0.1381 |
| 5 | 1 | Qualification | First | 237.512 | 19.1595 | 0 | 0 | 1.2856 | 0.4813 | 258.438 | 242.984 | 21.5865 | 0 | 0.6625 | 0.1391 |
| 6 | 2 | Qualification | First | 237.512 | 20.3507 | 0.5454 | 0 | 1.3492 | 0.6298 | 260.387 | 242.984 | 22.5783 | 0.4085 | 0.6625 | 0.1371 |
| 7 | 1 | Qualified | Second | 237.512 | 19.5577 | 0.548 | 3.2917 | 1.21 | 0.5033 | 262.623 | 242.984 | 20.4486 | 0.1442 | 0 | 0.1437 |
| 8 | 2 | Qualified | Second | 237.512 | 19.1443 | 0.3642 | 0.525 | 1.276 | 0.6098 | 259.431 | 242.984 | 20.414 | 0.1442 | 1.6104 | 0.1437 |
| 9 | 1 | Qualified | First | 237.512 | 17.724 | 1.0077 | 4.8667 | 1.2211 | 0.5891 | 262.921 | 242.984 | 18.8719 | 0.2643 | 1.4937 | 0.1477 |
| 10 | 2 | Qualified | First | 237.512 | 19.4144 | 0.5046 | 1.8146 | 1.21 | 0.6153 | 261.071 | 242.984 | 19.9169 | 0 | 0 | 0.1482 |
| 11 | 1 | Qualified | Second | 237.512 | 19.3866 | 0.2403 | 1.6458 | 1.1314 | 0.4412 | 260.357 | 242.984 | 19.843 | 0.3604 | 0 | 0.1356 |
| 12 | 2 | Qualified | Second | 237.512 | 19.7837 | 0.2883 | 0 | 1.2347 | 0.4264 | 259.245 | 242.984 | 20.3938 | 0.4902 | 0 | 0.1452 |
| 13 | 1 | Qualified | First | 237.512 | 20.1715 | 0 | 0.5767 | 1.1692 | 0.5028 | 259.932 | 242.984 | 19.8041 | 0.3364 | 0.1688 | 0.1447 |
| 14 | 2 | Qualified | First | 237.512 | 18.8107 | 0.8213 | 0 | 1.205 | 0.5345 | 258.883 | 242.984 | 19.1339 | 0.1442 | 0.0617 | 0.1452 |
| 15 | 1 | Qualified | Second | 237.512 | 19.9488 | 0.1928 | 1.6458 | 1.1989 | 0.6146 | 261.113 | 242.984 | 20.2608 | 0.1922 | 0 | 0.1477 |
| 16 | 2 | Qualified | Second | 237.512 | 20.9384 | 0.3364 | 0.5767 | 1.145 | 0.5575 | 261.066 | 242.984 | 21.5122 | 0 | 0.6625 | 0.1482 |
| 17 | 1 | Qualified | First | 237.512 | 19.3108 | 0 | 0.525 | 1.2634 | 0.5562 | 259.168 | 242.984 | 19.8473 | 0.4565 | 0 | 0.1381 |
| 18 | 2 | Qualified | First | 237.512 | 20.5559 | 0.3642 | 1.6458 | 1.1349 | 0.5537 | 261.767 | 242.984 | 21.5265 | 0.1682 | 0.0617 | 0.1351 |
| Mean, all 18 |   |   |   | 237.512 | 19.7067 | 0.4063 | 1.175 | 1.2127 | 0.5612 | 260.574 | 242.984 | 21.5684 | 0.2568 | 0.4189 | 0.1426 |
| Mean, qualified |   |   |   | 237.512 | 19.5622 | 0.389 | 1.4261 | 1.2 | 0.5421 | 260.631 | 242.984 | 20.1644 | 0.2251 | 0.3382 | 0.1436 |

… (more columns in the original file)

**Sheet: Lots**

| Cost by lot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot cost by element from the data sheets, divided by good units (MEP-114 section 2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Lot cost, \$ |   |   |   |   |   |
| Lot no. | Pair | Design | Crew | Shift | Build date | Order in pair | Qty started | Qty good | Stage | Material | Direct labor | Rework labor | Scrap | Process energy | Waste |
| L3-2384 | 1 | KS-40 | 1 | 1 | 2025-10-06 | 1 | 24 | 24 | Qualification | 5700.29 | 471.772 | 16.7517 | 5.29 | 28.7375 | 16.006 |
| L3-2385 | 1 | KS-40R | 1 | 1 | 2025-10-07 | 2 | 24 | 24 | Qualification | 5831.62 | 633.543 | 5.7667 | 19.95 | 3.4001 | -6.122 |
| L3-2389 | 2 | KS-40 | 2 | 2 | 2025-10-08 | 1 | 24 | 24 | Qualification | 5700.29 | 464.777 | 0 | 39.5 | 27.951 | 16.151 |
| L3-2390 | 2 | KS-40R | 2 | 2 | 2025-10-09 | 2 | 24 | 24 | Qualification | 5831.62 | 635.499 | 10.9567 | 0 | 3.5332 | -5.758 |
| L3-2392 | 3 | KS-40R | 1 | 1 | 2025-10-13 | 1 | 24 | 24 | Qualification | 5831.62 | 578.91 | 9.8033 | 0 | 3.3517 | -5.54 |
| L3-2393 | 3 | KS-40 | 1 | 1 | 2025-10-14 | 2 | 24 | 24 | Qualification | 5700.29 | 484.137 | 9.8175 | 39.5 | 30.3589 | 17.169 |
| L3-2396 | 4 | KS-40R | 2 | 2 | 2025-10-15 | 1 | 24 | 24 | Qualification | 5831.62 | 602.28 | 9.8033 | 31.8 | 3.3154 | -5.389 |
| L3-2397 | 4 | KS-40 | 2 | 2 | 2025-10-16 | 2 | 24 | 24 | Qualification | 5700.29 | 510.427 | 23.825 | 12.6 | 28.0236 | 10.353 |
| L3-2399 | 5 | KS-40 | 1 | 1 | 2025-10-20 | 1 | 24 | 24 | Qualification | 5700.29 | 459.828 | 0 | 0 | 30.855 | 11.55 |
| L3-2400 | 5 | KS-40R | 1 | 1 | 2025-10-21 | 2 | 24 | 24 | Qualification | 5831.62 | 518.077 | 0 | 15.9 | 3.3396 | -4.974 |
| L3-2403 | 6 | KS-40 | 2 | 2 | 2025-10-22 | 1 | 24 | 24 | Qualification | 5700.29 | 488.416 | 13.09 | 0 | 32.3796 | 15.114 |
| L3-2404 | 6 | KS-40R | 2 | 2 | 2025-10-23 | 2 | 24 | 24 | Qualification | 5831.62 | 541.88 | 9.8033 | 15.9 | 3.2912 | -4.655 |
| L3-2407 | 7 | KS-40R | 1 | 1 | 2025-10-27 | 1 | 24 | 24 | Qualified | 5831.62 | 490.766 | 3.46 | 0 | 3.4485 | -5.586 |
| L3-2408 | 7 | KS-40 | 1 | 1 | 2025-10-28 | 2 | 24 | 24 | Qualified | 5700.29 | 469.384 | 13.1525 | 79 | 29.04 | 12.08 |
| L3-2412 | 8 | KS-40R | 2 | 2 | 2025-10-29 | 1 | 24 | 24 | Qualified | 5831.62 | 489.935 | 3.46 | 38.65 | 3.4485 | -6.089 |
| L3-2413 | 8 | KS-40 | 2 | 2 | 2025-10-30 | 2 | 24 | 24 | Qualified | 5700.29 | 459.464 | 8.7408 | 12.6 | 30.6251 | 14.635 |
| L3-2416 | 9 | KS-40 | 1 | 1 | 2025-11-03 | 1 | 24 | 24 | Qualified | 5700.29 | 425.375 | 24.1858 | 116.8 | 29.3062 | 14.138 |
| L3-2417 | 9 | KS-40R | 1 | 1 | 2025-11-04 | 2 | 24 | 24 | Qualified | 5831.62 | 452.926 | 6.3433 | 35.85 | 3.5453 | -5.401 |
| L3-2419 | 10 | KS-40 | 2 | 2 | 2025-11-05 | 1 | 24 | 24 | Qualified | 5700.29 | 465.946 | 12.11 | 43.55 | 29.04 | 14.768 |
| L3-2420 | 10 | KS-40R | 2 | 2 | 2025-11-06 | 2 | 24 | 24 | Qualified | 5831.62 | 478.007 | 0 | 0 | 3.5574 | -6.226 |
| L3-2422 | 11 | KS-40R | 1 | 1 | 2025-11-10 | 1 | 24 | 24 | Qualified | 5831.62 | 476.232 | 8.65 | 0 | 3.2549 | -6.015 |
| L3-2423 | 11 | KS-40 | 1 | 1 | 2025-11-11 | 2 | 24 | 24 | Qualified | 5700.29 | 465.277 | 5.7667 | 39.5 | 27.1524 | 10.59 |
| L3-2427 | 12 | KS-40R | 2 | 2 | 2025-11-12 | 1 | 20 | 20 | Qualified | 4859.68 | 407.875 | 9.8033 | 0 | 2.904 | -4.632 |
| L3-2428 | 12 | KS-40 | 2 | 2 | 2025-11-13 | 2 | 24 | 24 | Qualified | 5700.29 | 474.808 | 6.92 | 0 | 29.6329 | 10.234 |
| L3-2431 | 13 | KS-40 | 1 | 1 | 2025-11-17 | 1 | 24 | 24 | Qualified | 5700.29 | 484.116 | 0 | 13.84 | 28.0599 | 12.067 |
| L3-2432 | 13 | KS-40R | 1 | 1 | 2025-11-18 | 2 | 24 | 24 | Qualified | 5831.62 | 475.299 | 8.0733 | 4.05 | 3.4727 | -4.994 |
| L3-2434 | 14 | KS-40 | 2 | 2 | 2025-11-19 | 1 | 24 | 24 | Qualified | 5700.29 | 451.456 | 19.7117 | 0 | 28.919 | 12.828 |
| L3-2435 | 14 | KS-40R | 2 | 2 | 2025-11-20 | 2 | 24 | 24 | Qualified | 5831.62 | 459.212 | 3.46 | 1.48 | 3.4848 | -6.185 |
| L3-2439 | 15 | KS-40R | 1 | 1 | 2025-12-01 | 1 | 24 | 24 | Qualified | 5831.62 | 486.26 | 4.6133 | 0 | 3.5453 | -6.47 |
| L3-2440 | 15 | KS-40 | 1 | 1 | 2025-12-02 | 2 | 24 | 24 | Qualified | 5700.29 | 478.771 | 4.6275 | 39.5 | 28.7738 | 14.751 |
| L3-2442 | 16 | KS-40R | 2 | 2 | 2025-12-03 | 1 | 24 | 24 | Qualified | 5831.62 | 516.293 | 0 | 15.9 | 3.5574 | -5.387 |
| L3-2443 | 16 | KS-40 | 2 | 2 | 2025-12-04 | 2 | 24 | 24 | Qualified | 5700.29 | 502.522 | 8.0733 | 13.84 | 27.4791 | 13.381 |
| L3-2447 | 17 | KS-40 | 1 | 1 | 2025-12-08 | 1 | 24 | 24 | Qualified | 5700.29 | 463.46 | 0 | 12.6 | 30.3226 | 13.349 |
| L3-2448 | 17 | KS-40R | 1 | 1 | 2025-12-09 | 2 | 24 | 24 | Qualified | 5831.62 | 476.335 | 10.9567 | 0 | 3.3154 | -6.151 |
| L3-2451 | 18 | KS-40 | 2 | 2 | 2025-12-10 | 1 | 24 | 24 | Qualified | 5700.29 | 493.342 | 8.7408 | 39.5 | 27.2371 | 13.29 |
| L3-2452 | 18 | KS-40R | 2 | 2 | 2025-12-11 | 2 | 24 | 24 | Qualified | 5831.62 | 516.636 | 4.0367 | 1.48 | 3.2428 | -4.894 |

… (more columns in the original file)

**Sheet: Labor by op**

| Direct labor by operation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Setup and run only, per good unit. Minutes by design, then the difference in minutes and dollars. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | KS-40, minutes per unit |   |   |   |   |   |   |   | KS-40R, minutes per unit |   |   |   |   |   |
| Pair | Crew | Op 10 | Op 20 | Op 30 | Op 40 | Op 50 | Op 60 | Op 70 | Total | Op 10 | Op 20 | Op 30 | Op 40 | Op 50 | Op 60 |
| 1 | 1 | 3.625 | 3.4583 | 7.0417 | 3.25 | 9.375 | 5.5 | 2.4167 | 34.6667 | 4.3333 | 0 | 7.0833 | 4 | 22.6667 | 5.375 |
| 2 | 2 | 3.875 | 3.2917 | 6.8333 | 3.0417 | 8.9583 | 5.6667 | 2.5 | 34.1667 | 4.375 | 0 | 7.2083 | 4 | 22.5 | 5.4167 |
| 3 | 1 | 4.3333 | 3.3333 | 7.2917 | 3.375 | 9.1667 | 5.625 | 2.5 | 35.625 | 4.3333 | 0 | 7.125 | 3.2917 | 18.5833 | 6 |
| 4 | 2 | 4.1667 | 3.7083 | 7.5833 | 3.4167 | 10.1667 | 5.875 | 2.625 | 37.5417 | 4.7083 | 0 | 7.2083 | 3.2917 | 19.7083 | 6.0417 |
| 5 | 1 | 4.0833 | 3.2083 | 6.5833 | 3.0833 | 9.125 | 5.375 | 2.375 | 33.8333 | 4.375 | 0 | 6.9583 | 2.7083 | 15.4167 | 5.5417 |
| 6 | 2 | 4.3333 | 3.5417 | 7.2083 | 3.25 | 9.2917 | 5.75 | 2.5833 | 35.9583 | 4.125 | 0 | 7.25 | 2.8333 | 16.75 | 5.625 |
| 7 | 1 | 3.7917 | 3.375 | 6.9583 | 3.125 | 9.7917 | 5.125 | 2.375 | 34.5417 | 4.2083 | 0 | 6.6667 | 2.4583 | 14.2083 | 5.4167 |
| 8 | 2 | 3.9583 | 3.2083 | 6.75 | 3.1667 | 8.8333 | 5.4583 | 2.4167 | 33.7917 | 4.4583 | 0 | 7.0833 | 2.3333 | 13.625 | 5.5417 |
| 9 | 1 | 3.5417 | 3.0417 | 6.125 | 2.75 | 8.4583 | 5.1667 | 2.1667 | 31.25 | 4.25 | 0 | 6.375 | 2.2917 | 12.7083 | 4.9583 |
| 10 | 2 | 4.1667 | 3.2917 | 6.9167 | 3.0833 | 9 | 5.3333 | 2.5417 | 34.3333 | 4.2083 | 0 | 6.875 | 2.4583 | 13.125 | 5.375 |
| 11 | 1 | 3.7917 | 3.375 | 6.8333 | 3.1667 | 9.2917 | 5.2917 | 2.5 | 34.25 | 4.3333 | 0 | 6.7083 | 2.4167 | 13.3333 | 5.25 |
| 12 | 2 | 4.125 | 3.4167 | 6.8333 | 3.2917 | 9.3333 | 5.4583 | 2.5 | 34.9583 | 4.25 | 0 | 6.85 | 2.7 | 13.6 | 5.55 |
| 13 | 1 | 3.9583 | 3.2917 | 7.2083 | 3.1667 | 9.5417 | 5.7917 | 2.625 | 35.5833 | 4.3333 | 0 | 6.8333 | 2.375 | 12.6667 | 5.7083 |
| 14 | 2 | 3.7083 | 3.3333 | 6.4583 | 3.1667 | 8.9583 | 5.25 | 2.3333 | 33.2083 | 4.2917 | 0 | 6.5417 | 2.2917 | 12.25 | 5.5 |
| 15 | 1 | 4.0833 | 3.5417 | 7.125 | 3.1667 | 9.0833 | 5.75 | 2.4583 | 35.2083 | 4.25 | 0 | 6.7917 | 2.5417 | 13.4167 | 5.5833 |
| 16 | 2 | 4 | 3.4583 | 7.5833 | 3.375 | 10.0417 | 5.875 | 2.5833 | 36.9167 | 4.5417 | 0 | 7.25 | 2.5833 | 14.5833 | 5.9167 |
| 17 | 1 | 4.0417 | 3.375 | 6.875 | 3.2083 | 9 | 5.25 | 2.375 | 34.125 | 4.25 | 0 | 6.6667 | 2.4167 | 13.2083 | 5.5 |
| 18 | 2 | 4.2083 | 3.6667 | 7.25 | 3.25 | 9.625 | 5.7917 | 2.5 | 36.2917 | 4.5833 | 0 | 7.3333 | 2.6667 | 14.6667 | 5.625 |
| Mean, all 18 |   | 3.9884 | 3.3843 | 6.9699 | 3.1852 | 9.2801 | 5.5185 | 2.4653 | 34.7917 | 4.3449 | 0 | 6.9338 | 2.7588 | 15.3898 | 5.5514 |
| SD, all 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low, all 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high, all 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean, qualified |   | 3.9479 | 3.3646 | 6.9097 | 3.1597 | 9.2465 | 5.4618 | 2.4479 | 34.5382 | 4.3299 | 0 | 6.8312 | 2.4611 | 13.4493 | 5.4938 |
| SD, qualified |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% low, qualified |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% high, qualified |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Leveling**

| Did the extra KS-40R labor level off? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Extra direct labor by pair, followed by crew build number. Build 1 to 3 are qualification lots. |   |   |   |   |   |   |   |   |   |   |
| Pair | Crew | Crew build no. | Extra direct labor, \$ / unit | Extra op 50 labor, min / unit | KS-40 direct labor, \$ / unit | KS-40R direct labor, \$ / unit | Crew 1 build | Crew 1, \$ | Crew 2 build | Crew 2, \$ |
| 1 | 1 | 1 | 6.7405 | 13.2917 | 19.6572 | 26.3976 | 1 | 6.7405 | 1 | 7.1134 |
| 2 | 2 | 1 | 7.1134 | 13.5417 | 19.3657 | 26.4791 | 2 | 3.9489 | 2 | 3.8272 |
| 3 | 1 | 2 | 3.9489 | 9.4167 | 20.1724 | 24.1212 | 3 | 2.427 | 3 | 2.2277 |
| 4 | 2 | 2 | 3.8272 | 9.5417 | 21.2678 | 25.095 | 4 | 0.8909 | 4 | 1.2696 |
| 5 | 1 | 3 | 2.427 | 6.2917 | 19.1595 | 21.5865 | 5 | 1.148 | 5 | 0.5025 |
| 6 | 2 | 3 | 2.2277 | 7.4583 | 20.3507 | 22.5783 | 6 | 0.4564 | 6 | 0.6101 |
| 7 | 1 | 4 | 0.8909 | 4.4167 | 19.5577 | 20.4486 | 7 | -0.3674 | 7 | 0.3232 |
| 8 | 2 | 4 | 1.2696 | 4.7917 | 19.1443 | 20.414 | 8 | 0.312 | 8 | 0.5738 |
| 9 | 1 | 5 | 1.148 | 4.25 | 17.724 | 18.8719 | 9 | 0.5365 | 9 | 0.9706 |
| 10 | 2 | 5 | 0.5025 | 4.125 | 19.4144 | 19.9169 |   |   |   |   |
| 11 | 1 | 6 | 0.4564 | 4.0417 | 19.3866 | 19.843 |   |   |   |   |
| 12 | 2 | 6 | 0.6101 | 4.2667 | 19.7837 | 20.3938 |   |   |   |   |
| 13 | 1 | 7 | -0.3674 | 3.125 | 20.1715 | 19.8041 |   |   |   |   |
| 14 | 2 | 7 | 0.3232 | 3.2917 | 18.8107 | 19.1339 |   |   |   |   |
| 15 | 1 | 8 | 0.312 | 4.3333 | 19.9488 | 20.2608 |   |   |   |   |
| 16 | 2 | 8 | 0.5738 | 4.5417 | 20.9384 | 21.5122 |   |   |   |   |
| 17 | 1 | 9 | 0.5365 | 4.2083 | 19.3108 | 19.8473 |   |   |   |   |
| 18 | 2 | 9 | 0.9706 | 5.0417 | 20.5559 | 21.5265 |   |   |   |   |
| Average extra labor by stage |   |   |   |   |   |   |   |   |   |   |
| Stage | Pairs | Mean | SD | 95% low | 95% high | p value |   |   |   |   |
| Extra labor, \$: qualification | 6 | 4.3808 | 2.0967 | 2.1804 | 6.5812 | 0.0037 |   |   |   |   |
| Extra labor, \$: qualified | 12 | 0.6022 | 0.437 | 0.3245 | 0.8799 | 0.0006 |   |   |   |   |
| Extra op 50, min: qualification | 6 | 9.9236 | 2.97 | 6.8067 | 13.0405 | 0.0004 |   |   |   |   |
| Extra op 50, min: qualified | 12 | 4.2028 | 0.5442 | 3.857 | 4.5486 | 0 |   |   |   |   |
| Slope: change per additional KS-40R lot built by a crew |   |   |   |   |   |   |   |   |   |   |
| Series and stage | Pairs | Slope | Std error | 95% low | 95% high | p value |   |   |   |   |
| Extra labor, \$: builds 1 to 3 | 6 | -2.2998 | 0.2271 | -2.9303 | -1.6693 | 0.0005 |   |   |   |   |
| Extra labor, \$: builds 4 to 9 | 12 | -0.0953 | 0.0714 | -0.2543 | 0.0637 | 0.2113 |   |   |   |   |
| Extra op 50, min: builds 1 to 3 | 6 | -3.2708 | 0.2864 | -4.066 | -2.4757 | 0.0003 |   |   |   |   |
| Extra op 50, min: builds 4 to 9 | 12 | -0.0026 | 0.0965 | -0.2176 | 0.2124 | 0.9789 |   |   |   |   |
| Average of both crews by build number |   |   |   |   |   |   |   |   |   |   |
| Crew build no. |   |   | Extra labor, \$ / unit | Extra op 50, min / unit |   |   |   |   |   |   |
| 1 |   |   | 6.9269 | 13.4167 |   |   |   |   |   |   |
| 2 |   |   | 3.888 | 9.4792 |   |   |   |   |   |   |
| 3 |   |   | 2.3273 | 6.875 |   |   |   |   |   |   |
| 4 |   |   | 1.0803 | 4.6042 |   |   |   |   |   |   |
| 5 |   |   | 0.8252 | 4.1875 |   |   |   |   |   |   |
| 6 |   |   | 0.5332 | 4.1542 |   |   |   |   |   |   |
| 7 |   |   | -0.0221 | 3.2083 |   |   |   |   |   |   |
| 8 |   |   | 0.4429 | 4.4375 |   |   |   |   |   |   |
| 9 |   |   | 0.7535 | 4.625 |   |   |   |   |   |   |
| Reading: the extra labor fell during qualification, with no significant trend after it. |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Checks**

| Assumption checks and tie-outs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Checks that the paired t analysis suits the data, and that nothing was dropped between sheets. |   |   |   |   |   |   |   |
| Trend, crew and build-order checks on the total difference per unit (\$) |   |   |   |   |   |   |   |
| Check | Pairs | Effect, \$ | Std error | 95% low | 95% high | p value | Finding |
| All 18: trend per pair number | 18 | -0.3437 | 0.0977 | -0.5507 | -0.1367 | 0.0028 | Present |
| All 18: crew 2 minus crew 1 | 18 | 1.0094 | 1.326 | -1.8016 | 3.8204 | 0.4576 | Not detected |
| All 18: KS-40R first minus KS-40 first | 18 | -0.6789 | 1.3476 | -3.5356 | 2.1778 | 0.6213 | Not detected |
| Qualified: trend per pair number | 12 | 0.1216 | 0.1238 | -0.1542 | 0.3974 | 0.349 | Not detected |
| Qualified: crew 2 minus crew 1 | 12 | 1.4029 | 0.7771 | -0.3285 | 3.1343 | 0.1012 | Not detected |
| Qualified: KS-40R first minus KS-40 first | 12 | 0.6798 | 0.8686 | -1.2555 | 2.6151 | 0.452 | Not detected |
| Normal shape (normal-plot correlation, Ryan-Joiner; 5% critical value) |   |   |   |   |   |   |   |
| Series | Pairs | Correlation | Critical value | Finding |   |   |   |
| All 18: total difference | 18 | 0.9807 | 0.9461 | OK |   |   |   |
| All 18: direct labor difference | 18 | 0.8822 | 0.9461 | Not normal |   |   |   |
| Qualified: total difference | 12 | 0.9918 | 0.9275 | OK |   |   |   |
| Qualified: direct labor difference | 12 | 0.9641 | 0.9275 | OK |   |   |   |
| Qualified: scrap difference | 12 | 0.9696 | 0.9275 | OK |   |   |   |
| Tie-outs |   |   |   |   |   |   |   |
| Item | Value | Expected | Result |   |   |   |   |
| Tickets in export | 493 | 493 | OK |   |   |   |   |
| Tickets left out: voided | 1 | 1 | OK |   |   |   |   |
| Tickets left out: down time | 3 | 3 | OK |   |   |   |   |
| Labor \$: lots vs. tickets | 18033.7 | 18033.7 | OK |   |   |   |   |
| Scrap \$: lots vs. scrap log | 688.58 | 688.58 | OK |   |   |   |   |
| Energy \$: lots vs. meters | 584.902 | 584.902 | OK |   |   |   |   |
| Waste \$: lots vs. weights | 141.986 | 141.986 | OK |   |   |   |   |
| Scrapped parts not on that design's BOM | 0 | 0 | OK |   |   |   |   |
| Lots | 36 | 36 | OK |   |   |   |   |
| Labor difference: by op vs. Pairs, sum of 18 | 33.5109 | 33.5109 | OK |   |   |   |   |
| Material difference: changes vs. BOM total | 5.472 | 5.472 | OK |   |   |   |   |
| Units started less units good | 0 | 0 | OK |   |   |   |   |
| A trend or non-normal shape in all 18 pairs is expected, because pairs 1 to 6 include learning. That is why the 18-pair interval describes the pilot average, not steady production. |   |   |   |   |   |   |   |
| Working columns for the checks |   |   |   |   |   |   |   |
| Pair | Crew code (-0.5 = 1, +0.5 = 2) | Order code (-0.5 = KS-40 first) | Total difference | Labor difference | Normal score, 18 | Sorted total, 18 | Sorted labor, 18 |
| 1 | -0.5 | -0.5 | 10.3879 | 6.7405 | -1.8217 | 0.6161 | -0.3674 |
| 2 | 0.5 | -0.5 | 9.4658 | 7.1134 | -1.3467 | 0.865 | 0.312 |
| 3 | -0.5 | 0.5 | 5.7029 | 3.9489 | -1.0632 | 1.7188 | 0.3232 |
| 4 | 0.5 | 0.5 | 7.8296 | 3.8272 | -0.8465 | 2.2022 | 0.4564 |
| 5 | -0.5 | -0.5 | 6.7265 | 2.427 | -0.6638 | 2.7151 | 0.5025 |
| 6 | 0.5 | -0.5 | 6.1895 | 2.2277 | -0.5009 | 2.905 | 0.5365 |
| 7 | -0.5 | 0.5 | 0.865 | 0.8909 | -0.3504 | 3.2978 | 0.5738 |
| 8 | 0.5 | 0.5 | 5.6111 | 1.2696 | -0.2075 | 3.3277 | 0.6101 |
| 9 | -0.5 | -0.5 | 0.6161 | 1.148 | -0.0687 | 4.0022 | 0.8909 |
| 10 | 0.5 | -0.5 | 1.7188 | 0.5025 | 0.0687 | 4.0165 | 0.9706 |
| 11 | -0.5 | 0.5 | 2.7151 | 0.4564 | 0.2075 | 4.5364 | 1.148 |
| 12 | 0.5 | 0.5 | 4.5364 | 0.6101 | 0.3504 | 5.6111 | 1.2696 |
| 13 | -0.5 | -0.5 | 3.2978 | -0.3674 | 0.5009 | 5.7029 | 2.2277 |
| 14 | 0.5 | -0.5 | 3.3277 | 0.3232 | 0.6638 | 6.1895 | 2.427 |
| 15 | -0.5 | 0.5 | 2.2022 | 0.312 | 0.8465 | 6.7265 | 3.8272 |
| 16 | 0.5 | 0.5 | 4.0165 | 0.5738 | 1.0632 | 7.8296 | 3.9489 |
| 17 | -0.5 | -0.5 | 4.0022 | 0.5365 | 1.3467 | 9.4658 | 6.7405 |
| 18 | 0.5 | -0.5 | 2.905 | 0.9706 | 1.8217 | 10.3879 | 7.1134 |
| Rank | Normal score, 12 | Sorted total, 12 | Sorted labor, 12 | Sorted scrap, 12 |   |   |   |
| 1 | -1.635 | 0.6161 | -0.3674 | -3.3729 |   |   |   |
| 2 | -1.1139 | 0.865 | 0.312 | -3.2917 |   |   |   |
| 3 | -0.7916 | 1.7188 | 0.3232 | -1.8146 |   |   |   |
| 4 | -0.5362 | 2.2022 | 0.4564 | -1.6458 |   |   |   |
| 5 | -0.3119 | 2.7151 | 0.5025 | -1.6458 |   |   |   |
| 6 | -0.1025 | 2.905 | 0.5365 | -1.5842 |   |   |   |
| 7 | 0.1025 | 3.2978 | 0.5738 | -0.525 |   |   |   |

… (5 more rows in the original file)

**Sheet: Sensitivity**

| How firm is the answer? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Difference per unit with one-time cost included, recalculated under other choices. Compare with the cost limit. |   |   |   |   |   |   |   |   |   |
| Case | Pairs | Mean, \$ | SD, \$ | 95% low, \$ | 95% high, \$ | Against limit |   |   |   |
| All 18 pairs, as measured | 18 | 5.8953 | 2.7779 | 4.5139 | 7.2767 | Not settled |   |   |   |
| Qualified pairs, as measured | 12 | 4.3178 | 1.4777 | 3.379 | 5.2567 | Meets |   |   |   |
| Qualified, no scrap difference counted | 12 | 5.4057 | 0.4311 | 5.1319 | 5.6796 | Meets |   |   |   |
| Qualified, no scrap or rework difference counted | 12 | 5.5697 | 0.4131 | 5.3072 | 5.8322 | Meets |   |   |   |
| Qualified, short lot (pair 12) left out | 11 | 4.1768 | 1.4626 | 3.1942 | 5.1593 | Meets |   |   |   |
| Qualified, pair 12 setup spread over 24 units | 12 | 4.2958 | 1.4542 | 3.3718 | 5.2198 | Meets |   |   |   |
| Qualified, crew 1 only | 6 | 3.6164 | 1.3392 | 2.2109 | 5.0219 | Meets |   |   |   |
| Qualified, crew 2 only | 6 | 5.0193 | 1.3525 | 3.5999 | 6.4386 | Not settled |   |   |   |
| Last eight pairs only (11 to 18) | 8 | 4.7087 | 0.774 | 4.0616 | 5.3558 | Meets |   |   |   |
| Qualified, adjusted for crew and build order | 12 | 4.3178 | 1.3633 | 3.4275 | 5.2081 | Meets |   |   |   |
| Room left on the qualified pairs |   |   |   |   |   |   |   |   |   |
| What would have to change | At the mean | At the 95% high | Unit |   |   |   |   |   |   |
| Room under the limit | 1.6822 | 0.7433 | \$ / unit |   |   |   |   |   |   |
| Cost of recycled extrusions per unit now | 27.85 | 27.85 | \$ / unit |   |   |   |   |   |   |
| Extrusion price rise that uses up the room | 0.0604 | 0.0267 | of price |   |   |   |   |   |   |
| One-time cost increase that uses up the room | 48446.4 | 21407.1 | \$ |   |   |   |   |   |   |
| Lowest total volume that still meets the limit | 12734.2 | 18491.5 | units over the program |   |   |   |   |   |   |
| Same, as a share of plan volume | 0.4422 | 0.6421 | of plan |   |   |   |   |   |   |
| Extrusion price what-if, qualified pairs |   |   |   |   |   |   |   |   |   |
| Rise in recycled extrusion price | Rise | Mean, \$ |   | 95% low, \$ | 95% high, \$ | Against limit |   |   |   |
| KM-10451 and KM-10452, purchase price | 0.025 | 5.0141 |   | 4.0752 | 5.9529 | Meets |   |   |   |
| KM-10451 and KM-10452, purchase price | 0.05 | 5.7103 |   | 4.7715 | 6.6492 | Not settled |   |   |   |
| KM-10451 and KM-10452, purchase price | 0.1 | 7.1028 |   | 6.164 | 8.0417 | Does not meet |   |   |   |
| If both crews had to qualify again in production |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |   |   |   |
| Extra cost per unit on qualification pairs vs. qualified pairs | 4.7325 | \$ / unit |   |   |   |   |   |   |   |
| Units built while qualifying (6 lots of 24) | 144 | units |   |   |   |   |   |   |   |
| Extra cost, total | 681.486 | \$ |   |   |   |   |   |   |   |
| Spread over the program | 0.0237 | \$ / unit |   |   |   |   |   |   |   |
| Working columns: difference with one-time cost, \$ per unit |   |   |   |   |   |   |   |   |   |
| Pair | All 18 pairs, as measured | Qualified pairs, as measured | Qualified, no scrap difference counted | Qualified, no scrap or rework difference counted | Qualified, short lot (pair 12) left out | Qualified, pair 12 setup spread over 24 units | Qualified, crew 1 only | Qualified, crew 2 only | Last eight pairs only (11 to 18) |
| 1 | 11.7212 |   |   |   |   |   |   |   |   |
| 2 | 10.7992 |   |   |   |   |   |   |   |   |
| 3 | 7.0363 |   |   |   |   |   |   |   |   |
| 4 | 9.1629 |   |   |   |   |   |   |   |   |
| 5 | 8.0599 |   |   |   |   |   |   |   |   |
| 6 | 7.5228 |   |   |   |   |   |   |   |   |
| 7 | 2.1983 | 2.1983 | 5.49 | 5.8938 | 2.1983 | 2.1983 | 2.1983 |   |   |
| 8 | 6.9445 | 6.9445 | 5.8591 | 6.0791 | 6.9445 | 6.9445 |   | 6.9445 |   |
| 9 | 1.9494 | 1.9494 | 5.3224 | 6.0658 | 1.9494 | 1.9494 | 1.9494 |   |   |
| 10 | 3.0522 | 3.0522 | 4.8668 | 5.3713 | 3.0522 | 3.0522 |   | 3.0522 |   |
| 11 | 4.0485 | 4.0485 | 5.6943 | 5.5742 | 4.0485 | 4.0485 | 4.0485 |   | 4.0485 |
| 12 | 5.8697 | 5.8697 | 5.8697 | 5.6679 |   | 5.6055 |   | 5.8697 | 5.8697 |
| 13 | 4.6311 | 4.6311 | 5.039 | 4.7026 | 4.6311 | 4.6311 | 4.6311 |   | 4.6311 |
| 14 | 4.6611 | 4.6611 | 4.5994 | 5.2766 | 4.6611 | 4.6611 |   | 4.6611 | 4.6611 |
| 15 | 3.5356 | 3.5356 | 5.1814 | 5.182 | 3.5356 | 3.5356 | 3.5356 |   | 3.5356 |
| 16 | 5.3498 | 5.3498 | 5.264 | 5.6004 | 5.3498 | 5.3498 |   | 5.3498 | 5.3498 |
| 17 | 5.3355 | 5.3355 | 5.8605 | 5.404 | 5.3355 | 5.3355 | 5.3355 |   | 5.3355 |
| 18 | 4.2383 | 4.2383 | 5.8225 | 6.0185 | 4.2383 | 4.2383 |   | 4.2383 | 4.2383 |

**Sheet: Tickets**

| Labor tickets, as recorded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to L are the raw export. Columns M to Q are formulas. The op sets the grade, whoever did the work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Lot no. | Op | Operation | Work ctr | Emp no. | Type | Clock on | Clock off | Meal, min | Status | Remark | Minutes | Class | Grade | Rate, \$/hr |
| 418207 | L3-2384 | 30 | Gearmotor subassembly | 330 | 3982 | SET | 2025-10-06 06:32 | 2025-10-06 06:40 | 0 | P |   | 8 | Direct | G3 | 34.6 |
| 418208 | L3-2384 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4417 | SET | 2025-10-06 06:31 | 2025-10-06 06:46 | 0 | P |   | 15 | Direct | G2 | 30.85 |
| 418211 | L3-2384 | 40 | Pot control board | 340 | 5106 | SET | 2025-10-06 06:33 | 2025-10-06 06:46 | 0 | P |   | 13 | Direct | G3 | 34.6 |
| 418213 | L3-2384 | 40 | Pot control board | 340 | 5106 | RUN | 2025-10-06 06:46 | 2025-10-06 07:51 | 0 | P |   | 65 | Direct | G3 | 34.6 |
| 418214 | L3-2384 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4417 | RUN | 2025-10-06 06:46 | 2025-10-06 07:58 | 0 | P |   | 72 | Direct | G2 | 30.85 |
| 418217 | L3-2384 | 20 | Wash &amp; powder coat | 320 | 4417 | SET | 2025-10-06 08:00 | 2025-10-06 08:17 | 0 | P |   | 17 | Direct | G2 | 30.85 |
| 418220 | L3-2384 | 30 | Gearmotor subassembly | 330 | 3982 | RUN | 2025-10-06 06:40 | 2025-10-06 09:21 | 0 | P |   | 161 | Direct | G3 | 34.6 |
| 418222 | L3-2384 | 20 | Wash &amp; powder coat | 320 | 4417 | RUN | 2025-10-06 08:17 | 2025-10-06 09:23 | 0 | P |   | 66 | Direct | G2 | 30.85 |
| 418224 | L3-2384 | 60 | Run-in &amp; closing force test | 360 | 4263 | SET | 2025-10-06 11:30 | 2025-10-06 11:41 | 0 | P |   | 11 | Direct | G4 | 38.95 |
| 418227 | L3-2384 | 50 | Final assembly (bonded gear cover) | 350 | 5106 | RUN | 2025-10-06 10:13 | 2025-10-06 12:23 | 30 | P |   | 100 | Direct | G3 | 34.6 |
| 418230 | L3-2384 | 50 | Final assembly (bonded gear cover) | 350 | 3982 | RUN | 2025-10-06 10:11 | 2025-10-06 12:46 | 30 | P |   | 125 | Direct | G3 | 34.6 |
| 418233 | L3-2384 | 20 | Wash &amp; powder coat | 320 | 5106 | RWK | 2025-10-06 12:53 | 2025-10-06 13:11 | 0 | P | recoat, light spot | 18 | Rework | G2 | 30.85 |
| 418234 | L3-2384 | 40 | Pot control board | 340 | 5106 | RWK | 2025-10-06 13:12 | 2025-10-06 13:25 | 0 | P | top off potting | 13 | Rework | G3 | 34.6 |
| 418235 | L3-2384 | 60 | Run-in &amp; closing force test | 360 | 4263 | RUN | 2025-10-06 11:41 | 2025-10-06 13:42 | 0 | P |   | 121 | Direct | G4 | 38.95 |
| 418237 | L3-2384 | 70 | Pack | 370 | 4263 | RUN | 2025-10-06 13:47 | 2025-10-06 14:45 | 0 | P |   | 58 | Direct | G1 | 27.4 |
| 418239 | L3-2385 | 30 | Gearmotor subassembly | 330 | 3982 | SET | 2025-10-07 06:32 | 2025-10-07 06:41 | 0 | P |   | 9 | Direct | G3 | 34.6 |
| 418242 | L3-2385 | 40 | Conformal coat board &amp; UV cure | 340 | 5106 | SET | 2025-10-07 06:32 | 2025-10-07 06:42 | 0 | P |   | 10 | Direct | G3 | 34.6 |
| 418244 | L3-2385 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4417 | SET | 2025-10-07 06:30 | 2025-10-07 06:47 | 0 | P |   | 17 | Direct | G2 | 30.85 |
| 418246 | L3-2385 | 40 | Conformal coat board &amp; UV cure | 340 | 5106 | RUN | 2025-10-07 06:42 | 2025-10-07 08:08 | 0 | P |   | 86 | Direct | G3 | 34.6 |
| 418248 | L3-2385 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4417 | RUN | 2025-10-07 06:47 | 2025-10-07 08:14 | 0 | P |   | 87 | Direct | G2 | 30.85 |
| 418251 | L3-2385 | 50 | Final assembly (screwed gear cover) | 350 | 5106 | SET | 2025-10-07 08:22 | 2025-10-07 08:28 | 0 | P |   | 6 | Direct | G3 | 34.6 |
| 418254 | L3-2385 | 30 | Gearmotor subassembly | 330 | 3982 | RUN | 2025-10-07 06:41 | 2025-10-07 09:22 | 0 | P |   | 161 | Direct | G3 | 34.6 |
| 418255 | L3-2385 | 60 | Run-in &amp; closing force test | 360 | 4263 | SET | 2025-10-07 12:14 | 2025-10-07 12:27 | 0 | P |   | 13 | Direct | G4 | 38.95 |
| 418257 | L3-2385 | 50 | Final assembly (screwed gear cover) | 350 | 5106 | RUN | 2025-10-07 08:28 | 2025-10-07 13:34 | 30 | P |   | 276 | Direct | G3 | 34.6 |
| 418258 | L3-2385 | 50 | Final assembly (screwed gear cover) | 350 | 3982 | RUN | 2025-10-07 09:27 | 2025-10-07 14:19 | 30 | P |   | 262 | Direct | G3 | 34.6 |
| 418260 | L3-2385 | 60 | Run-in &amp; closing force test | 360 | 4263 | RUN | 2025-10-07 12:27 | 2025-10-07 14:23 | 0 | P |   | 116 | Direct | G4 | 38.95 |
| 418261 | L3-2385 | 50 | Final assembly (screwed gear cover) | 350 | 5106 | RWK | 2025-10-07 14:26 | 2025-10-07 14:36 | 0 | P | gasket reseat | 10 | Rework | G3 | 34.6 |
| 418263 | L3-2385 | 70 | Pack | 370 | 4263 | RUN | 2025-10-07 14:28 | 2025-10-07 15:32 | 0 | P |   | 64 | Direct | G1 | 27.4 |
| 418266 | L3-2389 | 40 | Pot control board | 340 | 4655 | SET | 2025-10-08 14:31 | 2025-10-08 14:39 | 0 | P |   | 8 | Direct | G3 | 34.6 |
| 418268 | L3-2389 | 30 | Gearmotor subassembly | 330 | 5230 | SET | 2025-10-08 14:33 | 2025-10-08 14:41 | 0 | P |   | 8 | Direct | G3 | 34.6 |
| 418271 | L3-2389 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4871 | SET | 2025-10-08 14:30 | 2025-10-08 14:47 | 0 | P |   | 17 | Direct | G2 | 30.85 |
| 418274 | L3-2389 | 40 | Pot control board | 340 | 4655 | RUN | 2025-10-08 14:39 | 2025-10-08 15:44 | 0 | P |   | 65 | Direct | G3 | 34.6 |
| 418276 | L3-2389 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4871 | RUN | 2025-10-08 14:47 | 2025-10-08 16:03 | 0 | P |   | 76 | Direct | G2 | 30.85 |
| 418277 | L3-2389 | 20 | Wash &amp; powder coat | 320 | 4871 | SET | 2025-10-08 16:06 | 2025-10-08 16:19 | 0 | P |   | 13 | Direct | G2 | 30.85 |
| 418280 | L3-2389 | 30 | Gearmotor subassembly | 330 | 5230 | RUN | 2025-10-08 14:41 | 2025-10-08 17:17 | 0 | P |   | 156 | Direct | G3 | 34.6 |
| 418283 | L3-2389 | 20 | Wash &amp; powder coat | 320 | 4871 | RUN | 2025-10-08 16:19 | 2025-10-08 17:25 | 0 | P |   | 66 | Direct | G2 | 30.85 |
| 418284 | L3-2389 | 60 | Run-in &amp; closing force test | 360 | 5318 | SET | 2025-10-08 19:30 | 2025-10-08 19:42 | 0 | P |   | 12 | Direct | G4 | 38.95 |
| 418285 | L3-2389 | 50 | Final assembly (bonded gear cover) | 350 | 4655 | RUN | 2025-10-08 18:11 | 2025-10-08 20:26 | 30 | P |   | 105 | Direct | G3 | 34.6 |
| 418288 | L3-2389 | 50 | Final assembly (bonded gear cover) | 350 | 5230 | RUN | 2025-10-08 18:11 | 2025-10-08 20:31 | 30 | P |   | 110 | Direct | G3 | 34.6 |
| 418289 | L3-2389 | 60 | Run-in &amp; closing force test | 360 | 5318 | RUN | 2025-10-08 19:42 | 2025-10-08 21:46 | 0 | P |   | 124 | Direct | G4 | 38.95 |
| 418292 | L3-2389 | 70 | Pack | 370 | 5318 | RUN | 2025-10-08 21:49 | 2025-10-08 22:49 | 0 | P |   | 60 | Direct | G1 | 27.4 |
| 418293 | L3-2390 | 30 | Gearmotor subassembly | 330 | 5230 | SET | 2025-10-09 14:32 | 2025-10-09 14:40 | 0 | P |   | 8 | Direct | G3 | 34.6 |
| 418294 | L3-2390 | 40 | Conformal coat board &amp; UV cure | 340 | 4655 | SET | 2025-10-09 14:30 | 2025-10-09 14:41 | 0 | P |   | 11 | Direct | G3 | 34.6 |
| 418297 | L3-2390 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4871 | SET | 2025-10-09 14:30 | 2025-10-09 14:47 | 0 | P |   | 17 | Direct | G2 | 30.85 |
| 418299 | L3-2390 | 40 | Conformal coat board &amp; UV cure | 340 | 4655 | RUN | 2025-10-09 14:41 | 2025-10-09 16:06 | 0 | P |   | 85 | Direct | G3 | 34.6 |
| 418301 | L3-2390 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4871 | RUN | 2025-10-09 14:47 | 2025-10-09 16:15 | 0 | P |   | 88 | Direct | G2 | 30.85 |
| 418303 | L3-2390 | 50 | Final assembly (screwed gear cover) | 350 | 4655 | SET | 2025-10-09 16:17 | 2025-10-09 16:23 | 0 | P |   | 6 | Direct | G3 | 34.6 |
| 418306 | L3-2390 | 30 | Gearmotor subassembly | 330 | 5230 | RUN | 2025-10-09 14:40 | 2025-10-09 17:25 | 0 | P |   | 165 | Direct | G3 | 34.6 |
| 418308 | L3-2390 | 60 | Run-in &amp; closing force test | 360 | 5318 | SET | 2025-10-09 20:09 | 2025-10-09 20:19 | 0 | P |   | 10 | Direct | G4 | 38.95 |
| 418311 | L3-2390 | 50 | Final assembly (screwed gear cover) | 350 | 4655 | RUN | 2025-10-09 16:23 | 2025-10-09 21:23 | 30 | P |   | 270 | Direct | G3 | 34.6 |
| 418314 | L3-2390 | 60 | Run-in &amp; closing force test | 360 | 5318 | RUN | 2025-10-09 20:19 | 2025-10-09 22:19 | 0 | P |   | 120 | Direct | G4 | 38.95 |
| 418315 | L3-2390 | 50 | Final assembly (screwed gear cover) | 350 | 5230 | RUN | 2025-10-09 17:29 | 2025-10-09 22:23 | 30 | P |   | 264 | Direct | G3 | 34.6 |
| 418316 | L3-2390 | 50 | Final assembly (screwed gear cover) | 350 | 4655 | RWK | 2025-10-09 22:26 | 2025-10-09 22:45 | 0 | P | reseat gear cover gasket | 19 | Rework | G3 | 34.6 |
| 418318 | L3-2390 | 70 | Pack | 370 | 5318 | RUN | 2025-10-09 22:22 | 2025-10-09 23:29 | 0 | P |   | 67 | Direct | G1 | 27.4 |
| 418321 | L3-2392 | 30 | Gearmotor subassembly | 330 | 3982 | SET | 2025-10-13 06:33 | 2025-10-13 06:39 | 0 | P |   | 6 | Direct | G3 | 34.6 |
| 418322 | L3-2392 | 40 | Conformal coat board &amp; UV cure | 340 | 5106 | SET | 2025-10-13 06:31 | 2025-10-13 06:42 | 0 | P |   | 11 | Direct | G3 | 34.6 |
| 418323 | L3-2392 | 10 | Cut/drill/tap back plate &amp; cover | 310 | 4417 | SET | 2025-10-13 06:33 | 2025-10-13 06:50 | 0 | P |   | 17 | Direct | G2 | 30.85 |

… (436 more rows and more columns in the original file)

**Sheet: Meters**

| Submeter readings, as recorded |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| kWh = (end - start) x multiplier. Two M-34 rows on L3-2419 cover the meter change. |   |   |   |   |   |   |   |
| Lot no. | Build date | Meter | Start | End | Multiplier | Remark | kWh |
| L3-2384 | 2025-10-06 | M-31 | 8871.3 | 8881.2 | 1 |   | 9.9 |
| L3-2384 | 2025-10-06 | M-32 | 1217.32 | 1222.17 | 40 |   | 194 |
| L3-2384 | 2025-10-06 | M-34 | 5616 | 5636.6 | 1 |   | 20.6 |
| L3-2384 | 2025-10-06 | M-36 | 3321.2 | 3322.5 | 10 |   | 13 |
| L3-2385 | 2025-10-07 | M-31 | 8946.5 | 8956.9 | 1 |   | 10.4 |
| L3-2385 | 2025-10-07 | M-34 | 5657.9 | 5663 | 1 |   | 5.1 |
| L3-2385 | 2025-10-07 | M-36 | 3327.78 | 3329.04 | 10 |   | 12.6 |
| L3-2389 | 2025-10-08 | M-31 | 8989.1 | 8998.7 | 1 |   | 9.6 |
| L3-2389 | 2025-10-08 | M-32 | 1230.08 | 1234.69 | 40 |   | 184.4 |
| L3-2389 | 2025-10-08 | M-34 | 5750.7 | 5773.9 | 1 |   | 23.2 |
| L3-2389 | 2025-10-08 | M-36 | 3335.64 | 3337.02 | 10 |   | 13.8 |
| L3-2390 | 2025-10-09 | M-31 | 9028.8 | 9039 | 1 |   | 10.2 |
| L3-2390 | 2025-10-09 | M-34 | 5804.7 | 5810.1 | 1 |   | 5.4 |
| L3-2390 | 2025-10-09 | M-36 | 3341.48 | 3342.84 | 10 |   | 13.6 |
| L3-2392 | 2025-10-13 | M-31 | 9069.9 | 9080.5 | 1 |   | 10.6 |
| L3-2392 | 2025-10-13 | M-34 | 5822 | 5826.9 | 1 |   | 4.9 |
| L3-2392 | 2025-10-13 | M-36 | 3349.42 | 3350.64 | 10 |   | 12.2 |
| L3-2393 | 2025-10-14 | M-31 | 9128 | 9138.9 | 1 |   | 10.9 |
| L3-2393 | 2025-10-14 | M-32 | 1267.64 | 1272.79 | 40 |   | 206 |
| L3-2393 | 2025-10-14 | M-34 | 5857.1 | 5877.9 | 1 |   | 20.8 |
| L3-2393 | 2025-10-14 | M-36 | 3358.04 | 3359.36 | 10 |   | 13.2 |
| L3-2396 | 2025-10-15 | M-31 | 9174.2 | 9184 | 1 |   | 9.8 |
| L3-2396 | 2025-10-15 | M-34 | 5902.9 | 5908 | 1 |   | 5.1 |
| L3-2396 | 2025-10-15 | M-36 | 3362.51 | 3363.76 | 10 |   | 12.5 |
| L3-2397 | 2025-10-16 | M-31 | 9251.9 | 9262.8 | 1 |   | 10.9 |
| L3-2397 | 2025-10-16 | M-32 | 1291.15 | 1295.82 | 40 |   | 186.8 |
| L3-2397 | 2025-10-16 | M-34 | 5959.5 | 5980.9 | 1 |   | 21.4 |
| L3-2397 | 2025-10-16 | M-36 | 3366.34 | 3367.59 | 10 |   | 12.5 |
| L3-2399 | 2025-10-20 | M-31 | 9292.5 | 9302.3 | 1 |   | 9.8 |
| L3-2399 | 2025-10-20 | M-32 | 1309.15 | 1314.35 | 40 |   | 208 |
| L3-2399 | 2025-10-20 | M-34 | 6109.1 | 6132.5 | 1 |   | 23.4 |
| L3-2399 | 2025-10-20 | M-36 | 3373.36 | 3374.74 | 10 |   | 13.8 |
| L3-2400 | 2025-10-21 | M-31 | 9335 | 9344.8 | 1 |   | 9.8 |
| L3-2400 | 2025-10-21 | M-34 | 6154.5 | 6159.4 | 1 |   | 4.9 |
| L3-2400 | 2025-10-21 | M-36 | 3379.6 | 3380.89 | 10 |   | 12.9 |
| L3-2403 | 2025-10-22 | M-31 | 9373.3 | 9384.1 | 1 |   | 10.8 |
| L3-2403 | 2025-10-22 | M-32 | 1330.52 | 1336.03 | 40 |   | 220.4 |
| L3-2403 | 2025-10-22 | M-34 | 6225.2 | 6247.6 | 1 |   | 22.4 |
| L3-2403 | 2025-10-22 | M-36 | 3384.6 | 3386 | 10 |   | 14 |
| L3-2404 | 2025-10-23 | M-31 | 9437 | 9446.3 | 1 |   | 9.3 |
| L3-2404 | 2025-10-23 | M-34 | 6257.2 | 6261.9 | 1 |   | 4.7 |
| L3-2404 | 2025-10-23 | M-36 | 3390.96 | 3392.28 | 10 |   | 13.2 |
| L3-2407 | 2025-10-27 | M-31 | 9515.3 | 9526.1 | 1 |   | 10.8 |
| L3-2407 | 2025-10-27 | M-34 | 6274.9 | 6279.8 | 1 |   | 4.9 |
| L3-2407 | 2025-10-27 | M-36 | 3396.19 | 3397.47 | 10 |   | 12.8 |
| L3-2408 | 2025-10-28 | M-31 | 9549.8 | 9561 | 1 |   | 11.2 |
| L3-2408 | 2025-10-28 | M-32 | 1358.48 | 1363.32 | 40 |   | 193.6 |
| L3-2408 | 2025-10-28 | M-34 | 6351.2 | 6373.1 | 1 |   | 21.9 |
| L3-2408 | 2025-10-28 | M-36 | 3404.09 | 3405.42 | 10 |   | 13.3 |
| L3-2412 | 2025-10-29 | M-31 | 9578.9 | 9589 | 1 |   | 10.1 |
| L3-2412 | 2025-10-29 | M-34 | 6395.4 | 6401 | 1 |   | 5.6 |
| L3-2412 | 2025-10-29 | M-36 | 3413.16 | 3414.44 | 10 |   | 12.8 |
| L3-2413 | 2025-10-30 | M-31 | 9607.3 | 9618.3 | 1 |   | 11 |
| L3-2413 | 2025-10-30 | M-32 | 1388.99 | 1394.1 | 40 |   | 204.4 |
| L3-2413 | 2025-10-30 | M-34 | 6465.5 | 6488.5 | 1 |   | 23 |
| L3-2413 | 2025-10-30 | M-36 | 3423.46 | 3424.93 | 10 |   | 14.7 |
| L3-2416 | 2025-11-03 | M-31 | 9661.9 | 9671.9 | 1 |   | 10 |

… (70 more rows in the original file)

… (3 more sheets in the original file: Scrap, Waste, Data notes)
