# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Residual\_Table\_and\_Book\_retest\_2026Q3.xlsx

[Open the file](output/Residual_Table_and_Book_retest_2026Q3.xlsx) · Excel workbook, 415 KB

**Sheet: Read me**

| Accelerated servers: Table reset for 1 September 2026 and Book re-test |   |   |   |   |   |
|---|---|---|---|---|---|
| Working file behind the Q3 2026 technology watch note to the Residual Value Committee, 17 August 2026. Policy: RV-07 rev. 4. Data to 31 July 2026. |   |   |   |   |   |
| Results |   |   |   |   | Where |
| Recommended K400 (24 / 36 / 48) | 0.12 | 0.04 | 0.02 |   | Table. Needs the Technology Event |
| Recommended K500 (24 / 36 / 48 / 60) | 0.34 | 0.22 | 0.12 | 0.05 | Table. At the 6-point limit, with a guarantee condition |
| Expected value K500 (24 / 36 / 48 / 60) | 0.2687 | 0.088 | 0.0527 | 0.0182 | Table. The most that may be booked unguaranteed |
| Book shortfall, undiscounted USD | 50,655,597.86 |   |   |   | Book re-test, after guarantees, no netting |
| Schedules with a shortfall / tested | 178 | 192 |   |   | Book re-test |
| Q3 pre-tax charge, my view USD | 37,618,019.62 |   |   |   | Controller |
| Q3 charge if active operating leases pass USD | 22,529,841.48 |   |   |   | Controller. Needs documented holdover or renewal rent |
| Sheet | What it does |   |   |   |   |
| Table | Recommended Table, fallback Table, and each cell built step by step. Precedents from K300 |   |   |   |   |
| Book re-test | All 211 schedules: expected net value at own maturity, shortfall, and accounting treatment |   |   |   |   |
| Controller | Q3 effect by lease class and model, reasoning, reliance on guarantors |   |   |   |   |
| Deals | The four deals: what RV-07 allows, the gap, the rent effect, verdicts |   |   |   |   |
| Inputs | Every assumption. Change blue cells here. Yellow marks a judgment call |   |   |   |   |
| Price model | Regression on completed sales, three tests, the paper set beside it |   |   |   |   |
| Part-outs | How often old servers fail to sell whole |   |   |   |   |
| Event test | RV-07 5.3 evidence for K400 |   |   |   |   |
| Rent check | Running cost, break-even rent, and whether rents support the Table |   |   |   |   |
| Scenarios | Launch slips and bigger or smaller steps |   |   |   |   |
| Performance | OpenInfer ratios |   |   |   |   |
| Evidence | Class, producer, independence of each source |   |   |   |   |
| Watch | Q2 items closed, Q3 items |   |   |   |   |
| Checks | Ties to the source files |   |   |   |   |
| Sales data | Redline completed sales behind the price model |   |   |   |   |
| How a residual is calculated |   |   |   |   |   |
| 1. Start from the launch price of the model. Apply the fall since launch, the age of the unit, and a step down for each newer model shipping by the sale date (Price model). |   |   |   |   |   |
| 2. That gives the hammer price of a reference unit: standard memory, Grade B, no fabric, no warranty. K400X schedules carry their own premium. |   |   |   |   |   |
| 3. Allow for the share of servers broken for parts. Take off 8% commission and 6,800 return cost. Floor at zero. |   |   |   |   |   |
| 4. Divide by hardware cost at the price in force when the lease is booked. For K400 that is 168,000, not the 300,000 launch price. |   |   |   |   |   |
| To roll this forward next quarter |   |   |   |   |   |
| Paste new Redline completed sales above the no-bid and parts block on Sales data, and extend the ranges in the LINEST formulas on Price model (array formulas: select the block, edit, Ctrl+Shift+Enter). |   |   |   |   |   |
| Replace columns A to U on Book re-test with the new extract and copy columns V to AV down. |   |   |   |   |   |
| Update Inputs: dates, prices, Table in force, launch dates. Then read Checks. |   |   |   |   |   |

**Sheet: Table**

| Residual Table for 1 September 2026: recommended |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Percent of hardware cost at the price in force when the lease is booked. Reference condition, net of commission and return cost (RV-07 section 2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended | 24 months | 36 months | 48 months | 60 months | Basis |   |   |   |   |   |   |   |   |   |   |
| K400 | 0.12 | 0.04 | 0.02 | n/a | Set at expected net value. Needs the Technology Event (RV-07 5.3). |   |   |   |   |   |   |   |   |   |   |
| K500 | 0.34 | 0.22 | 0.12 | 0.05 | Stopped by the 6-point limit (5.2) above expected value. Condition under 5.4: any residual above the expected value shown below must be guaranteed in full by Haldane or Meridian. |   |   |   |   |   |   |   |   |   |   |
| K300 stays closed. K600: no residual until it ships and completed sales exist. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected net value | 24 months | 36 months | 48 months | 60 months | Meaning |   |   |   |   |   |   |   |   |   |   |
| K400 | 0.1216 | 0.0417 | 0.0181 | n/a | What BFS expects to bank at maturity. Originations may book up to these figures, rounded, with no guarantee. |   |   |   |   |   |   |   |   |   |   |
| K500 | 0.2687 | 0.088 | 0.0527 | 0.0182 |   |   |   |   |   |   |   |   |   |   |   |
| In force today | 24 months | 36 months | 48 months | 60 months |   |   |   |   |   |   |   |   |   |   |   |
| K400 | 0.31 | 0.2 | 0.12 | n/a |   |   |   |   |   |   |   |   |   |   |   |
| K500 | 0.4 | 0.28 | 0.18 | 0.11 |   |   |   |   |   |   |   |   |   |   |   |
| Fallback: no Technology Event | 24 months | 36 months | 48 months | 60 months | Meaning |   |   |   |   |   |   |   |   |   |   |
| K400 | 0.25 | 0.14 | 0.06 | n/a | If the Committee does not declare the Event, K400 takes the same 5.4 condition as K500. |   |   |   |   |   |   |   |   |   |   |
| K500 | 0.34 | 0.22 | 0.12 | 0.05 |   |   |   |   |   |   |   |   |   |   |   |
| K500 will need further cuts at later resets to reach expected value. On these numbers the 36-month cell takes four resets in all (22, 16, 10, 9), so the condition has to be renewed each quarter (5.4 lasts only "until the next reset"). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How each cell is built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model and term | Maturity | Years since model launch at maturity | Unit age, years | Successors in full effect | Launch price USD | Effect of time since launch | Effect of unit age | Effect of successors | Hammer, % of launch price | Hammer price USD | Share parted out | Net cash expected USD | Hardware cost now USD | Expected net value % | Rounded |
| K400 24 months | 2028-09-01 | 4.6297 | 2 | 2 | 300000 | -0.6509 | -0.2058 | -0.5677 | 0.1198 | 35954.6 | 0.2 | 20436.2 | 168000 | 0.1216 | 0.12 |
| K400 36 months | 2029-09-01 | 5.629 | 3 | 3 | 300000 | -0.7272 | -0.2922 | -0.6943 | 0.059 | 17703 | 0.2 | 7003.03 | 168000 | 0.0417 | 0.04 |
| K400 48 months | 2030-09-01 | 6.6283 | 4 | 3 | 300000 | -0.7868 | -0.3693 | -0.6943 | 0.0411 | 12329 | 0.2 | 3047.74 | 168000 | 0.0181 | 0.02 |
| K500 24 months | 2028-09-01 | 2.883 | 2 | 1 | 410000 | -0.4629 | -0.2058 | -0.293 | 0.3016 | 123648 | 0 | 106956 | 398000 | 0.2687 | 0.27 |
| K500 36 months | 2029-09-01 | 3.8823 | 3 | 2 | 410000 | -0.5803 | -0.2922 | -0.5677 | 0.1284 | 52658.4 | 0.1489 | 35006.2 | 398000 | 0.088 | 0.09 |
| K500 48 months | 2030-09-01 | 4.8816 | 4 | 2 | 410000 | -0.672 | -0.3693 | -0.5677 | 0.0894 | 36673.1 | 0.2 | 20965 | 398000 | 0.0527 | 0.05 |
| K500 60 months | 2031-09-01 | 5.8809 | 5 | 3 | 410000 | -0.7437 | -0.4379 | -0.6943 | 0.044 | 18056.8 | 0.2 | 7263.41 | 398000 | 0.0182 | 0.02 |
| K400X 24 months (memo) | 2028-09-01 | 4.6297 | 2 | 2 | 300000 | -0.6509 | -0.2058 | -0.5677 | 0.1475 | 44251.3 | 0.2 | 26542.5 | 189336 | 0.1402 | 0.14 |
| K400X 36 months (memo) | 2029-09-01 | 5.629 | 3 | 3 | 300000 | -0.7272 | -0.2922 | -0.6943 | 0.0726 | 21788.1 | 0.2 | 10009.6 | 189336 | 0.0529 | 0.05 |
| K400X 48 months (memo) | 2030-09-01 | 6.6283 | 4 | 3 | 300000 | -0.7868 | -0.3693 | -0.6943 | 0.0506 | 15174 | 0.2 | 5141.64 | 189336 | 0.0272 | 0.03 |
| Memo rows: the 144 GB K400X resells about 23% higher than the 80 GB unit and costs 13% more new, so its own value is a little higher than the Table cell. No separate cell is proposed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Has this happened before? | Bought | Sold | Cost then USD | Hammer USD | Net if sold whole USD | Net, % of cost | Same, allowing for parted lots | Compare with |   |   |   |   |   |   |   |
| K300 at run-out price, 24 months | 2024-06-01 | 2026-06-01 | 162000 | 30523.6 | 21281.7 | 0.1314 | 0.1015 | K400 24 months: same position, bought cheap after the successor shipped |   |   |   |   |   |   |   |
| K300 bought 11 months after launch, 24 months | 2023-09-01 | 2025-09-01 | 199000 | 60005.2 | 48404.8 | 0.2432 | 0.2175 | K500 24 months: same point in its life |   |   |   |   |   |   |   |
| K300 bought about 9 months after launch, 36 months | 2023-07-31 | 2026-07-31 | 199000 | 26115 | 17225.8 | 0.0866 | 0.0663 | K500 36 months: two successors shipped before sale |   |   |   |   |   |   |   |
| K400 bought 5 months after launch, 24 months | 2024-06-15 | 2026-06-15 | 300000 | 101569 | 86643.3 | 0.2888 | 0.2888 | For reference: one successor shipped |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Book re-test**

| Book re-test at 31 July 2026, schedule by schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each booked residual against expected net value at that lease's own maturity (RV-07 section 6). Columns A to U are LeaseCore extract LC-0731-ACC, unchanged. No netting between schedules. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LEASE BOOK EXTRACT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Schedule | Lessee | Industry | Model | Config | Servers | Commence | Term, months | Maturity | Hardware cost | Soft cost | Monthly rent | Implicit rate | Lease class | End of term | Booked residual |
| BFS-20320-03 | Caprock Regional Health | Healthcare | K300 | PX8-K300 | 4 | 2022-11-01 | 60 | 2027-11-01 | 796000 | 77800 | 15080 | 0.0748 | Sales-type | FMV | 55720 |
| BFS-20331-01 | Caprock Regional Health | Healthcare | K300 | PX8-K300 | 8 | 2022-11-01 | 48 | 2026-11-01 | 1592000 | 206100 | 34810.9 | 0.0745 | Sales-type | FMV | 191040 |
| BFS-20351-01 | Helios Weather Analytics | Software | K300 | PX8-K300 | 20 | 2022-11-01 | 60 | 2027-11-01 | 3980000 | 313000 | 75357.6 | 0.074 | Sales-type | FMV | 270526 |
| BFS-20367-02 | Marlowe Semiconductor Design | Semiconductor design | K300 | PX8-K300 | 10 | 2022-11-01 | 48 | 2026-11-01 | 1990000 | 126700 | 43864.6 | 0.0781 | Sales-type | FMV | 238800 |
| BFS-20370-02 | Quarry Lane Games | Media | K300 | PX8-K300 | 12 | 2022-11-01 | 60 | 2027-11-01 | 2388000 | 313900 | 46803.6 | 0.0883 | Sales-type | FMV | 167160 |
| BFS-20384-02 | Marlowe Semiconductor Design | Semiconductor design | K300 | PX8-K300 | 3 | 2022-12-01 | 48 | 2026-12-01 | 597000 | 75600 | 13323.8 | 0.0837 | Sales-type | FMV | 71640 |
| BFS-20391-01 | Tidewater Genomics | Life sciences | K300 | PX8-K300 | 6 | 2022-12-01 | 48 | 2026-12-01 | 1194000 | 159500 | 29405.5 | 0.0884 | Sales-type | \$1 buyout | 0 |
| BFS-20395-03 | Bexar Imaging Partners | Healthcare | K300 | PX8-K300 | 6 | 2023-01-01 | 48 | 2027-01-01 | 1194000 | 158300 | 26441.9 | 0.0802 | Sales-type | FMV | 143280 |
| BFS-20414-03 | Ardmore Seismic | Energy | K300 | PX8-K300 | 8 | 2023-02-01 | 48 | 2027-02-01 | 1592000 | 147900 | 35702.8 | 0.0859 | Sales-type | FMV | 191040 |
| BFS-20423-03 | Comal Valley Bancshares | Banking | K300 | PX8-K300 | 3 | 2023-02-01 | 60 | 2028-02-01 | 597000 | 43400 | 11361.8 | 0.0766 | Sales-type | FMV | 41790 |
| BFS-20440-04 | Southmark Retail Group | Retail | K300 | PX8-K300 | 2 | 2023-02-01 | 48 | 2027-02-01 | 398000 | 45000 | 8884.47 | 0.0838 | Sales-type | FMV | 47760 |
| BFS-20447-02 | Southmark Retail Group | Retail | K300 | PX8-K300 | 24 | 2023-02-01 | 60 | 2028-02-01 | 4776000 | 641600 | 92652.4 | 0.0832 | Sales-type | FMV | 316994 |
| BFS-20453-04 | Caprock Regional Health | Healthcare | K300 | PX8-K300 | 8 | 2023-03-01 | 36 | 2026-03-01 | 1592000 | 190100 | 41175.9 | 0.0777 | Sales-type | FMV | 334320 |
| BFS-20468-04 | Lakeshore Quant Partners | Asset management | K300 | PX8-K300 | 20 | 2023-03-01 | 48 | 2027-03-01 | 3980000 | 355800 | 88609.5 | 0.0826 | Sales-type | FMV | 477600 |
| BFS-20482-03 | Sundance Diagnostics | Healthcare | K300 | PX8-K300 | 3 | 2023-03-01 | 60 | 2028-03-01 | 597000 | 49200 | 11485.9 | 0.0809 | Sales-type | FMV | 41790 |
| BFS-20504-01 | Edwards Plateau University | Higher education | K300 | PX8-K300 | 16 | 2023-04-01 | 60 | 2028-04-01 | 3184000 | 339300 | 65248 | 0.0876 | Sales-type | \$1 buyout | 0 |
| BFS-20520-02 | Redwater Robotics | Manufacturing | K300 | PX8-K300 | 10 | 2023-05-01 | 48 | 2027-05-01 | 1990000 | 129300 | 43532 | 0.0719 | Sales-type | FMV | 223678 |
| BFS-20540-01 | Northline Freight | Logistics | K300 | PX8-K300 | 4 | 2023-06-01 | 48 | 2027-06-01 | 796000 | 102300 | 17310.5 | 0.0716 | Sales-type | FMV | 94527 |
| BFS-20547-02 | Bexar Imaging Partners | Healthcare | K300 | PX8-K300 | 10 | 2023-07-01 | 60 | 2028-07-01 | 1990000 | 241000 | 37795.8 | 0.0758 | Sales-type | FMV | 139300 |
| BFS-20560-04 | Copano Offshore | Energy | K300 | PX8-K300 | 3 | 2023-07-01 | 60 | 2028-07-01 | 597000 | 41900 | 11387.7 | 0.0775 | Sales-type | FMV | 41790 |
| BFS-20575-02 | Southmark Retail Group | Retail | K300 | PX8-K300 | 3 | 2023-07-01 | 48 | 2027-07-01 | 597000 | 44200 | 13297.9 | 0.082 | Sales-type | FMV | 70266 |
| BFS-20596-02 | Trinity Basin Utilities | Utilities | K300 | PX8-K300 | 6 | 2023-07-01 | 48 | 2027-07-01 | 1194000 | 154300 | 26254.3 | 0.077 | Sales-type | FMV | 143280 |
| BFS-20614-04 | Comal Valley Bancshares | Banking | K300 | PX8-K300 | 2 | 2023-08-01 | 48 | 2027-08-01 | 398000 | 25300 | 8757.3 | 0.0773 | Sales-type | FMV | 47760 |
| BFS-20616-04 | Corrigan Motor Systems | Automotive | K300 | PX8-K300 | 20 | 2023-08-01 | 60 | 2028-08-01 | 3980000 | 353400 | 78431.5 | 0.0889 | Sales-type | FMV | 255207 |
| BFS-20635-02 | Redwater Robotics | Manufacturing | K300 | PX8-K300 | 2 | 2023-08-01 | 36 | 2026-08-01 | 398000 | 55200 | 10406.6 | 0.0832 | Operating | FMV | 83580 |
| BFS-20654-04 | Sabine Petrochem | Energy | K300 | PX8-K300 | 4 | 2023-09-01 | 36 | 2026-09-01 | 796000 | 102200 | 20747.6 | 0.0816 | Operating | FMV | 167160 |
| BFS-20663-02 | Alder &amp; Finch Reinsurance | Insurance | K300 | PX8-K300 | 16 | 2023-11-01 | 36 | 2026-11-01 | 3184000 | 308600 | 99665.9 | 0.084 | Sales-type | \$1 buyout | 0 |
| BFS-20668-01 | Menard State University | Higher education | K300 | PX8-K300 | 6 | 2023-11-01 | 36 | 2026-11-01 | 1194000 | 89200 | 31453.7 | 0.087 | Operating | FMV | 250740 |
| BFS-20680-02 | Pelican Marine Survey | Engineering | K300 | PX8-K300 | 8 | 2023-11-01 | 60 | 2028-11-01 | 1592000 | 206600 | 30459.5 | 0.0787 | Sales-type | FMV | 111440 |
| BFS-20700-01 | Sabine Petrochem | Energy | K300 | PX8-K300 | 2 | 2023-11-01 | 36 | 2026-11-01 | 398000 | 45000 | 10507.2 | 0.0881 | Operating | FMV | 83580 |
| BFS-20720-02 | Cypress Fork Studios | Media | K300 | PX8-K300 | 8 | 2023-12-01 | 36 | 2026-12-01 | 1592000 | 185300 | 41599.7 | 0.073 | Sales-type | FMV | 301721 |
| BFS-20725-02 | Bexar Imaging Partners | Healthcare | K300 | PX8-K300 | 6 | 2024-01-01 | 60 | 2029-01-01 | 1194000 | 152600 | 22677.5 | 0.0758 | Sales-type | FMV | 83580 |
| BFS-20745-04 | Tallgrass Agronomics | Agriculture | K300 | PX8-K300 | 2 | 2024-01-01 | 48 | 2028-01-01 | 398000 | 46400 | 8821.78 | 0.0806 | Sales-type | FMV | 47760 |
| BFS-20765-03 | Corrigan Motor Systems | Automotive | K300 | PX8-K300 | 6 | 2024-02-01 | 48 | 2028-02-01 | 972000 | 80300 | 21192.1 | 0.0732 | Sales-type | FMV | 116640 |
| BFS-20787-04 | Granite Shoals Research Institute | Nonprofit research | K300 | PX8-K300 | 4 | 2024-02-01 | 48 | 2028-02-01 | 648000 | 95200 | 14612.4 | 0.0884 | Sales-type | FMV | 77760 |
| BFS-20791-01 | Granite Shoals Research Institute | Nonprofit research | K400 | PX8-K400 | 6 | 2024-02-01 | 36 | 2027-02-01 | 1800000 | 235700 | 44337.1 | 0.0747 | Operating | FMV | 456551 |
| BFS-20808-01 | Granite Shoals Research Institute | Nonprofit research | K400 | PX8-K400 | 16 | 2024-02-01 | 60 | 2029-02-01 | 4800000 | 710000 | 92221.8 | 0.0885 | Sales-type | FMV | 480000 |
| BFS-20813-04 | Ironbridge Defense Systems | Defense | K400 | PX8-K400 | 6 | 2024-02-01 | 36 | 2027-02-01 | 1800000 | 171100 | 42911.6 | 0.0721 | Operating | FMV | 504000 |
| BFS-20817-01 | Sabine Petrochem | Energy | K300 | PX8-K300 | 4 | 2024-02-01 | 48 | 2028-02-01 | 648000 | 59700 | 14371.5 | 0.0767 | Sales-type | FMV | 70302 |
| BFS-20835-02 | Caprock Regional Health | Healthcare | K400 | PX8-K400 | 4 | 2024-03-01 | 60 | 2029-03-01 | 1200000 | 147500 | 21998.4 | 0.0707 | Sales-type | FMV | 120000 |
| BFS-20840-04 | Corrigan Motor Systems | Automotive | K300 | PX8-K300 | 16 | 2024-03-01 | 48 | 2028-03-01 | 2592000 | 243900 | 56297.2 | 0.0715 | Sales-type | FMV | 311040 |
| BFS-20841-04 | Corrigan Motor Systems | Automotive | K300 | PX8-K300 | 10 | 2024-03-01 | 48 | 2028-03-01 | 1620000 | 128100 | 35264.8 | 0.0725 | Sales-type | FMV | 194400 |
| BFS-20862-03 | Fenwick Compute | AI cloud | K300 | PX8-K300 | 4 | 2024-03-01 | 48 | 2028-03-01 | 648000 | 54900 | 14405.2 | 0.0785 | Sales-type | FMV | 71602 |
| BFS-20881-02 | Helios Weather Analytics | Software | K300 | PX8-K300 | 20 | 2024-03-01 | 48 | 2028-03-01 | 3240000 | 386000 | 73045.7 | 0.0883 | Sales-type | FMV | 388800 |
| BFS-20882-04 | Lavaca Energy | Energy | K300 | PX8-K300 | 2 | 2024-03-01 | 36 | 2027-03-01 | 324000 | 20800 | 8483.39 | 0.0839 | Sales-type | FMV | 68040 |
| BFS-20883-02 | Menard State University | Higher education | K400 | PX8-K400 | 20 | 2024-03-01 | 36 | 2027-03-01 | 6000000 | 513600 | 145927 | 0.081 | Sales-type | FMV | 1680000 |
| BFS-20900-01 | Northline Freight | Logistics | K300 | PX8-K300 | 4 | 2024-03-01 | 48 | 2028-03-01 | 648000 | 56800 | 14017.4 | 0.0697 | Sales-type | FMV | 77760 |
| BFS-20915-04 | Quarry Lane Games | Media | K400 | PX8-K400 | 12 | 2024-03-01 | 24 | 2026-03-01 | 3600000 | 387500 | 108414 | 0.0888 | Operating | FMV | 1440000 |
| BFS-20922-01 | Sabine Petrochem | Energy | K400 | PX8-K400 | 6 | 2024-03-01 | 48 | 2028-03-01 | 1800000 | 268700 | 38782.3 | 0.0857 | Sales-type | FMV | 306000 |
| BFS-20924-03 | Tidewater Genomics | Life sciences | K400 | PX8-K400 | 8 | 2024-03-01 | 36 | 2027-03-01 | 2400000 | 182900 | 57332.2 | 0.073 | Operating | FMV | 672000 |
| BFS-20933-03 | Trinity Basin Utilities | Utilities | K400 | PX8-K400 | 10 | 2024-03-01 | 36 | 2027-03-01 | 3000000 | 190400 | 72167.9 | 0.0761 | Operating | FMV | 840000 |
| BFS-20938-01 | Brindle Software | Software | K400 | PX8-K400 | 6 | 2024-04-01 | 36 | 2027-04-01 | 1800000 | 153200 | 43680.7 | 0.08 | Operating | FMV | 504000 |
| BFS-20961-03 | Comal Valley Bancshares | Banking | K400 | PX8-K400 | 2 | 2024-04-01 | 36 | 2027-04-01 | 600000 | 50300 | 14326.6 | 0.0728 | Operating | FMV | 168000 |
| BFS-20972-04 | Ironbridge Defense Systems | Defense | K400 | PX8-K400 | 6 | 2024-04-01 | 36 | 2027-04-01 | 1800000 | 241900 | 42746.4 | 0.0704 | Operating | FMV | 504000 |
| BFS-20993-04 | Sabine Petrochem | Energy | K300 | PX8-K300 | 8 | 2024-04-01 | 36 | 2027-04-01 | 1296000 | 186500 | 33906.8 | 0.0835 | Operating | FMV | 272160 |
| BFS-21014-02 | Southmark Retail Group | Retail | K300 | PX8-K300 | 8 | 2024-04-01 | 36 | 2027-04-01 | 1296000 | 183300 | 33840.1 | 0.0825 | Operating | FMV | 272160 |

… (157 more rows and more columns in the original file)

**Sheet: Controller**

| For the Controller: what goes through earnings in Q3 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| By lease class, with the schedules behind it on Book re-test (filter column AV). View only: the Controller decides the accounting (RV-07 6.4). USD, pre-tax. |   |   |   |   |   |   |   |   |   |   |   |
| Lease class and status | Schedules tested | With a shortfall | Booked residual | Expected net value | Shortfall, undiscounted | Shortfall, present value | Impairment now | Extra depreciation a month | Q3 charge, my view | Q3 charge if active operating passes | Shortfall not charged in Q3 |
| Sales-type, active | 109 | 96 | 56433283 | 20,799,322.51 | 22,063,068.58 | 18,264,868.40 | 0 | 0 | 18,264,868.40 | 18,264,868.40 | 3,798,200.19 |
| Sales-type, past maturity | 1 | 1 | 334320 | 98355.1 | 133728 | 133728 | 0 | 0 | 133728 | 133728 | 0 |
| Operating, past maturity | 4 | 4 | 3680593 | 2,487,899.35 | 1,192,693.65 | 1,192,693.65 | 1,192,693.65 | 0 | 1,192,693.65 | 1,192,693.65 | 0 |
| Operating, active | 78 | 77 | 57050608 | 29,809,140.06 | 27,266,107.62 | 23,206,710.28 | 17,158,711.45 | 435476 | 18,026,729.57 | 2,938,551.43 | 9,239,378.06 |
| Total | 192 | 178 | 117498804 | 53,194,717.05 | 50,655,597.86 | 42,798,000.33 | 18,351,405.10 | 435476 | 37,618,019.62 | 22,529,841.48 | 13,037,578.24 |
| By model | Schedules tested | With a shortfall | Booked residual | Expected net value | Shortfall, undiscounted | Shortfall, present value | Impairment now | Extra depreciation a month | Q3 charge, my view | Q3 charge if active operating passes | Shortfall not charged in Q3 |
| Sales-type, K300 | 41 | 38 | 5921648 | 1,305,521.62 | 3,802,989.77 | 3,411,772.69 | 0 | 0 | 3,411,772.69 | 3,411,772.69 | 391217 |
| Sales-type, K400 | 52 | 45 | 35710601 | 11,822,592.62 | 15,395,477.64 | 12,736,548.07 | 0 | 0 | 12,736,548.07 | 12,736,548.07 | 2,658,929.57 |
| Sales-type, K500 | 17 | 14 | 15135354 | 7,769,563.40 | 2,998,329.17 | 2,250,275.64 | 0 | 0 | 2,250,275.64 | 2,250,275.64 | 748054 |
| Operating, K300 | 7 | 7 | 1401540 | 420375 | 981165 | 946161 | 867086 | 20598.2 | 905348 | 474445 | 75816.5 |
| Operating, K400 | 52 | 52 | 34822454 | 15,828,153.33 | 18,994,300.67 | 16,592,182.86 | 14,685,975.32 | 230976 | 15,147,926.58 | 3,082,760.03 | 3,846,374.09 |
| Operating, K500 | 23 | 22 | 24507207 | 16,048,511.02 | 8,483,335.66 | 6,861,059.64 | 2,798,343.52 | 183902 | 3,166,148.23 | 574040 | 5,317,187.43 |
| Total | 192 | 178 | 117498804 | 53,194,717.05 | 50,655,597.86 | 42,798,000.33 | 18,351,405.10 | 435476 | 37,618,019.62 | 22,529,841.48 | 13,037,578.24 |
| View and reasoning |   |   |   |   |   |   |   |   |   |   |   |
| Sales-type leases. The unguaranteed residual is part of the net investment. A fall in what it will fetch goes through the credit loss allowance in the quarter it is identified (ASC 842-30-35-3, ASC 326-20). The charge is the shortfall discounted at the lease's implicit rate, because the carrying … |   |   |   |   |   |   |   |   |   |   |   |
| Operating leases, past maturity. The server is carried at the booked residual with no contracted rent left. Carrying amount above expected net cash is an impairment now (ASC 360-10-35). |   |   |   |   |   |   |   |   |   |   |   |
| Operating leases, active. The default is a change in estimate: depreciate to the new residual over the remaining term, with no catch-up (ASC 250-10-45-17). But a large fall in market price is a trigger to test recoverability first (ASC 360-10-35-21). On contracted rent plus expected net value, the … |   |   |   |   |   |   |   |   |   |   |   |
| What moves the active operating number. The test uses contracted rents only. If Crystal accepts documented holdover or renewal rent as expected cash flow, a few months' rent per schedule clears it (lines below), the write-down falls away and column K applies. RV-07 2.1 bars holdover rent from the … |   |   |   |   |   |   |   |   |   |   |   |
| Fair value proxy. Contract rents and expected net value discounted at the implicit rate. A valuation for the accounts would refine the rate and treat selling costs separately. |   |   |   |   |   |   |   |   |   |   |   |
| Guarantees. Measured so that BFS recovers the higher of expected net value and the guaranteed amount. Guaranteed amounts are taken at face. Reliance on each guarantor is shown below; whether Fenwick is good for its share is a credit question not answered here. |   |   |   |   |   |   |   |   |   |   |   |
| Column L. For sales-type leases it is the discount, which comes through as lower interest income over the remaining terms. For operating leases it is depreciation in later periods and discount. Not in these figures: soft costs (billed and recorded separately), tax, disposal cost on servers worth … |   |   |   |   |   |   |   |   |   |   |   |
| Recoverability test, active operating leases | Value |   |   |   |   |   |   |   |   |   |   |
| Schedules that fail | 60 |   |   |   |   |   |   |   |   |   |   |
| Schedules that pass | 18 |   |   |   |   |   |   |   |   |   |   |
| Average months of extra rent that would clear a failure | 2.4926 |   |   |   |   |   |   |   |   |   |   |
| Most months needed on any one schedule | 5.4342 |   |   |   |   |   |   |   |   |   |   |
| Extra depreciation a month if all active pass | 1,527,289.24 |   |   |   |   |   |   |   |   |   |   |
| Sales-type PV shortfall under the other guarantee reading | 13,996,992.70 |   |   |   |   |   |   |   |   |   |   |
| Who we are relying on | Type | Schedules | Booked residual | Guaranteed | Expected payment to us |   |   |   |   |   |   |
| Haldane Specialty | Third party | 10 | 6281242 | 5717524 | 2,800,310.51 |   |   |   |   |   |   |
| Meridian Surety RV | Third party | 15 | 7679190 | 7246840 | 3,662,858.00 |   |   |   |   |   |   |
| Caprock Regional Health | Lessee | 2 | 454320 | 272592 | 137104 |   |   |   |   |   |   |
| Fenwick Compute | Lessee | 4 | 14309836 | 11229102 | 4,158,283.12 |   |   |   |   |   |   |
| Guadalupe Mutual Insurance | Lessee | 1 | 229600 | 172200 | 10852.7 |   |   |   |   |   |   |
| Lakeshore Quant Partners | Lessee | 1 | 1812216 | 1087330 | 549405 |   |   |   |   |   |   |
| Larkspur Telecom | Lessee | 1 | 1004197 | 602518 | 175567 |   |   |   |   |   |   |
| Lavaca Energy | Lessee | 1 | 68040 | 40824 | 19576.6 |   |   |   |   |   |   |
| Orrin &amp; Pell Asset Management | Lessee | 2 | 686640 | 583920 | 369306 |   |   |   |   |   |   |
| Redwater Robotics | Lessee | 1 | 223678 | 134207 | 52113.8 |   |   |   |   |   |   |
| Sundance Diagnostics | Lessee | 1 | 41790 | 25074 | 21260.8 |   |   |   |   |   |   |
| Tallgrass Agronomics | Lessee | 1 | 1344000 | 1008000 | 686049 |   |   |   |   |   |   |
| Trinity Basin Utilities | Lessee | 1 | 1344000 | 1344000 | 1,030,442.02 |   |   |   |   |   |   |
| Total |   | 41 | 35478749 | 29464131 | 13,673,128.78 |   |   |   |   |   |   |

**Sheet: Deals**

| Ingrid's four deals against the recommended Table |   |   |   |   |
|---|---|---|---|---|
| All commence in September 2026, so the 1 September Table applies. Hardware only. |   |   |   |   |
|   | 1. Caprock | 2. Fenwick | 3. Edwards Plateau | 4. Lavaca |
| Lessee | Caprock Regional Health | Fenwick Compute | Edwards Plateau University | Lavaca Energy |
| Model | K500 | K500 | K500 | K400 |
| Servers | 22 | 60 | 16 | 30 |
| Hardware cost USD | 8756000 | 23880000 | 6368000 | 5040000 |
| Term, months | 24 | 36 | 36 | 48 |
| Residual asked | 0.42 | 0.4 | 0.4 | 0.18 |
| Guaranteed share | 0 | 0.25 | 0.28 | 0 |
| Guarantor | None | Lessee | Haldane Specialty | None |
| Price per server (check to list) | 398000 | 398000 | 398000 | 168000 |
| Expected net value % | 0.2687 | 0.088 | 0.088 | 0.0181 |
| Table today | 0.4 | 0.28 | 0.28 | 0.12 |
| Recommended Table cell | 0.34 | 0.22 | 0.22 | 0.02 |
| Most allowed by RV-07 4.1 with no 5.4 condition | 0.34 | 0.25 | 0.28 | 0.02 |
| Most allowed with the condition (third-party guarantee only) | 0.27 | 0.09 | 0.28 | 0.02 |
| Residual asked USD | 3677520 | 9552000 | 2547200 | 907200 |
| Most allowed USD | 2364120 | 2149200 | 1783040 | 100800 |
| Expected net value USD | 2,353,040.29 | 2,100,370.18 | 560099 | 91432.1 |
| Ask above expected value USD | 1,324,479.71 | 7,451,629.82 | 1,987,101.28 | 815768 |
| Expected loss to BFS at the ask, guarantee paid | 1,324,479.71 | 3582000 | 764160 | 815768 |
| Rent a month at the ask USD | 252519 | 509272 | 135806 | 106234 |
| Rent a month at the most allowed USD | 302829 | 690688 | 154533 | 120449 |
| Rent increase | 0.1992 | 0.3562 | 0.1379 | 0.1338 |
| VERDICT | No at 42% | No | Yes, if | No |
| What would make it a yes | Book at 27% or less unguaranteed, or bring a Haldane or Meridian guarantee for the full residual above that. | An approved third-party guarantee for the full residual, or 9% unguaranteed, with Credit clearing Fenwick after its covenant waiver. | Residual is 28%, every dollar guaranteed by Haldane, bound in writing before commencement. Nothing unguaranteed on top. | A 24-month lease at 12% or less, or a third-party guarantee for the full residual. |
| Existing exposure to the four lessees | Servers | Carrying amount | Booked residual | Re-test shortfall |
| Caprock Regional Health | 27 | 2157446 | 850248 | 288802 |
| Fenwick Compute | 218 | 48190943 | 18642985 | 4,925,668.98 |
| Edwards Plateau University | 54 | 9242530 | 2172761 | 1,441,561.88 |
| Lavaca Energy | 62 | 17429151 | 5251822 | 2,814,979.63 |
| Fenwick: guaranteed amount above expected value on the new deal (rides on Fenwick's credit) |   | 3,869,629.82 |   |   |
| Haldane: expected claim on the new deal |   |   | 1,222,941.28 |   |
| All four asks also exceed the Table in force today, so booking before 1 September does not rescue them. Deal 3 at 28% fully guaranteed passes today and after 1 September. |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = typed input, change here and everything recalculates. Black = formula. Yellow = judgment call. |   |   |   |   |   |   |   |
| Dates and costs | Value |   |   |   |   |   | Source or reason |
| Table effective date | 2026-09-01 |   |   |   |   |   | Residual\_Table\_2026-07-01, next reset |
| Review date (book date) | 2026-07-31 |   |   |   |   |   | Lease book extract LC-0731-ACC. Leases past maturity are tested at this date (RV-07 6.1) |
| First month not yet closed | 2026-08-01 |   |   |   |   |   | Carrying amounts are after the 31 July close |
| Redline commission, share of hammer | 0.08 |   |   |   |   |   | Noah Ford, 7 Aug 2026 |
| Cost to bring one server back, USD | 6800 |   |   |   |   |   | Noah Ford, 7 Aug 2026 (was 4,900 last year) |
| Quarterly movement limit, points | 0.06 |   |   |   |   |   | RV-07 5.2 |
| Months of depreciation left in Q3 (Aug, Sep) | 2 |   |   |   |   |   | Judgment: revised estimate applied from 1 August because July is closed. Set to 1 to apply from 1 September |
| Guarantee reading (1 = floor, 2 = top-up) | 1 |   |   |   |   |   | Judgment. 1: guarantor makes proceeds up to the guaranteed amount (matches RV-07 4.1). 2: guarantor pays up to that amount on top of proceeds. Check the contracts |
| Technology Event declared for K400? (Yes / No) | Yes |   |   |   |   |   | Recommended, Decision 1. Set to No to see the fallback Table |
| Years for a successor to take full effect | 0.55 |   |   |   |   |   | Best fit to the completed sales of values tried from 0.40 to 0.80 (about 6.5 months) |
| Third and later successor steps (log points) | -0.3467 |   |   |   |   |   | Judgment. No model has three successors yet. Set equal to the first step, the smaller of the two we have measured |
| Broken-for-parts price per server, USD | 4204.29 |   |   |   |   |   | Average of 35 Redline PARTS records |
| Part-out share starts below hammer price of, USD | 75000 |   |   |   |   |   | Fitted to the K300 record, see Part-outs |
| Part-out share reaches its maximum at, USD | 45000 |   |   |   |   |   | Fitted to the K300 record, see Part-outs |
| Maximum part-out share | 0.2 |   |   |   |   |   | Fitted to the K300 record, see Part-outs |
| Rate for indicative rents on new deals | 0.08 |   |   |   |   |   | Average implicit rate on K500 schedules in the Book |
| Models | Launch price USD | Price now USD | Volume start | 1st successor | 2nd successor | 3rd successor | Source or reason |
| K300 | 199000 |   | 2022-10-14 | 2024-01-15 | 2025-10-14 | 2027-07-14 | Price list and Model facts, current Table file. Closed to new leases |
| K400 | 300000 | 168000 | 2024-01-15 | 2025-10-14 | 2027-07-14 | 2029-01-14 | Run-out price from 1 Jul 2026. Last factory build Q4 2026 |
| K500 | 410000 | 398000 | 2025-10-14 | 2027-07-14 | 2029-01-14 | 2031-01-14 | Price from 1 Apr 2026 |
| K600 |   |   | 2027-07-14 |   |   |   | JUDGMENT. Brief says HX server volume in Q2 2027. K300, K400 and K500 each arrived about two weeks after the promised quarter; same slip assumed |
| K700 |   |   | 2029-01-14 |   |   |   | JUDGMENT. Brief says H2 2028, same slip assumed |
| K800 |   |   | 2031-01-14 |   |   |   | JUDGMENT. Brief says 2030, same slip assumed |
| All later launches by model | 1st | 2nd | 3rd | 4th | 5th |   |   |
| K300 | 2024-01-15 | 2025-10-14 | 2027-07-14 | 2029-01-14 | 2031-01-14 |   | 1 Jan 2099 means no such launch is on the roadmap. |
| K400 | 2025-10-14 | 2027-07-14 | 2029-01-14 | 2031-01-14 | 2099-01-01 |   |   |
| K500 | 2027-07-14 | 2029-01-14 | 2031-01-14 | 2099-01-01 | 2099-01-01 |   |   |
| Table in force 1 July 2026 | 24 months | 36 months | 48 months | 60 months |   |   | Source or reason |
| K400 | 0.31 | 0.2 | 0.12 | n/a |   |   | Residual\_Table\_2026-07-01.xlsx |
| K500 | 0.4 | 0.28 | 0.18 | 0.11 |   |   | Residual\_Table\_2026-07-01.xlsx |
| Price model coefficients are estimated live on the Price model sheet and feed every forecast in this workbook. |   |   |   |   |   |   |   |

**Sheet: Price model**

| Price model: what moves the hammer price |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ordinary least squares on 735 completed Redline sales (Class A). Dependent variable: ln(hammer price / launch price). Live LINEST on Sales data. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | LINEST output, base model (coefficients run right to left) |   |   |   |   |   |   |   |   |   |
| Driver | Log points | Std. error | t | Effect on price | Reading | -0.1589 | 0.0565 | 0.0254 | 0.0951 | 0.2076 | -0.4918 | -0.3467 | -0.1152 | -0.2467 | 0.0898 |
| Constant | 0.0898 | 0.0109 | 8.2335 | 0.0939 |   | 0.0077 | 0.0068 | 0.0035 | 0.0066 | 0.013 | 0.0174 | 0.0135 | 0.008 | 0.011 | 0.0109 |
| Time since model launch, per year | -0.2467 | 0.011 | -22.4035 | -0.2186 | The part the paper calls "quarter effects" and sets aside. A lessor bears it | 0.9795 | 0.0773 |   |   |   |   |   |   |   |   |
| Age of the unit, per year | -0.1152 | 0.008 | -14.344 | -0.1088 | Holding the calendar fixed. This is the 12.6% a year in the Bluebonnet paper | 3856.84 | 725 |   |   |   |   |   |   |   |   |
| 1st successor in volume | -0.3467 | 0.0135 | -25.6252 | -0.293 | K300 after January 2024 and K400 after October 2025 | 207.185 | 4.3273 |   |   |   |   |   |   |   |   |
| 2nd successor in volume (K300 after K500) | -0.4918 | 0.0174 | -28.2794 | -0.3885 | One observation so far: K300 after October 2025 |   |   |   |   |   |   |   |   |   |   |
| High memory (144 GB) | 0.2076 | 0.013 | 15.9397 | 0.2308 | Premium applied to K400X schedules only (RV-07 2.2) |   |   |   |   |   |   |   |   |   |   |
| Network fabric included | 0.0951 | 0.0066 | 14.4261 | 0.0998 | Not in the reference unit | LINEST output, test model with the BFS and K600 flags added |   |   |   |   |   |   |   |   |   |
| Warranty, per year | 0.0254 | 0.0035 | 7.294 | 0.0257 |   | -0.0146 | -0.0179 | 0.0063 | -0.1591 | 0.0568 | 0.0253 | 0.0957 | 0.2131 | -0.5014 | -0.3652 |
| Grade A | 0.0565 | 0.0068 | 8.3652 | 0.0581 |   | 0.0108 | 0.0149 | 0.0061 | 0.0077 | 0.0068 | 0.0035 | 0.0066 | 0.0134 | 0.0204 | 0.0195 |
| Grade C | -0.1589 | 0.0077 | -20.565 | -0.1469 |   | 0.9797 | 0.0772 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | 2900.09 | 722 |   |   |   |   |   |   |   |   |
| R squared | 0.9795 |   |   |   |   | 207.213 | 4.2989 |   |   |   |   |   |   |   |   |
| Typical error on one sale | 0.0773 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sales used | 735 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Three tests | Log points | Std. error | t | Effect on price | Reading |   |   |   |   |   |   |   |   |   |   |
| Lot consigned by BFS (C-1187) | 0.0063 | 0.0061 | 1.0176 | 0.0063 | No measurable difference. Our own lots do not distort the price level, although we are most of the K400 volume |   |   |   |   |   |   |   |   |   |   |
| Sold after the K600 show, 9 June 2026 | -0.0179 | 0.0149 | -1.2022 | -0.0178 | Within noise. Remarketing is right that the show has not moved prices |   |   |   |   |   |   |   |   |   |   |
| Sold after the K500 show, 18 March 2025 | -0.0146 | 0.0108 | -1.3548 | -0.0145 | Within noise too. K400 and K300 fell when K500 shipped in October 2025, not when it was shown. A quiet market after a show tells us nothing |   |   |   |   |   |   |   |   |   |   |
| Reading the paper beside this | Paper | This model |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss from unit age alone, a year | 0.1263 | 0.1088 |   |   | Paper Table 2, column 3: asking prices, calendar held fixed |   |   |   |   |   |   |   |   |   |   |
| Loss from calendar time, a year | 0.2815 | 0.2186 |   |   | Paper Appendix A: -0.909 over 2023 Q1 to 2025 Q4. This model shows the trend between successor launches only; launches come on top |   |   |   |   |   |   |   |   |   |   |
| What an owner loses, a year | 0.3722 |   |   |   | Both together. The paper itself implies this; it reports only the first line as "depreciation" |   |   |   |   |   |   |   |   |   |   |
| Left after three years, gross asking price | 0.2474 |   |   |   | Against the "two thirds" quoted in the paper and by Originations |   |   |   |   |   |   |   |   |   |   |
| Reference-unit price today | % of launch price | Hammer USD | Net USD |   |   |   |   |   |   |   |   |   |   |   |   |
| K400, unit 24 months old, at review date | 0.3282 | 98445.7 | 83770 |   | Redline headline index for K400 in Q2 was 60%. It mixes asking prices, 144 GB units and fabric |   |   |   |   |   |   |   |   |   |   |
| K300, unit 36 months old, at review date | 0.1312 | 26117.1 | 17227.7 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Part-outs**

| Lots that do not sell whole |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Servers broken for parts bring less than the cost of getting them back. Leaving them out would overstate what BFS expects to receive. |   |   |   |   |   |   |   |
| K300 and K400 parts records | 35 |   |   |   |   |   |   |
| Average price when broken for parts, USD | 4204.29 |   |   |   |   |   |   |
| Net cash after commission and return cost | -2932.06 |   | Negative: parting out costs money. Booked residuals are floored at zero |   |   |   |   |
| K300 lots by model price of a reference unit | Sold whole | Parted | No bid | Parted share, observed | Share used (mid-point) | Parted lots implied | Note |
| Under 30,000 | 26 | 6 | 6 | 0.1875 | 0.2 | 6.4 |   |
| 30,000 to 35,000 | 18 | 5 | 1 | 0.2174 | 0.2 | 4.6 |   |
| 35,000 to 40,000 | 13 | 5 | 1 | 0.2778 | 0.2 | 3.6 |   |
| 40,000 to 50,000 | 33 | 5 | 1 | 0.1316 | 0.2 | 7.6 |   |
| 50,000 to 60,000 | 40 | 7 | 7 | 0.1489 | 0.1333 | 6.2667 |   |
| 60,000 to 75,000 | 101 | 7 | 5 | 0.0648 | 0.05 | 5.4 |   |
| 75,000 and over | 213 | 0 | 17 | 0 | 0 | 0 |   |
| Total | 444 | 35 | 38 | 0.0731 |   | 33.8667 |   |
| No-bid lots are treated as delayed, not lost, because we cannot see whether they were relisted. No K400 has been parted yet: none has sold below 75,000 in reference condition. The rule assumes K400 and K500 follow K300 once they fall into the same price range, because the cost to bring a server … |   |   |   |   |   |   |   |

**Sheet: Event test**

| Technology Event test for K400 (RV-07 5.3): has K500 pushed prices down by 10% beyond trend? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two independent sources. Left: Redline completed K400 sales with every BFS lot (C-1187) removed. Right: Rackwire realised rents, which contain no BFS equipment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition |   |   |   |   |   | Result |   |   |   |   |   |   |   |   |   |
| (a) K500 in volume since |   |   |   |   |   | 2025-10-14 |   |   |   |   |   |   |   |   |   |
| Full calendar quarters since then (Q1 and Q2 2026) |   |   |   |   |   | 2 |   |   |   |   |   |   |   |   |   |
| (b) Redline without BFS lots: gap to earlier trend, Apr to Jul 2026 |   |   |   |   |   | -0.2891 |   |   |   |   |   |   |   |   |   |
| Same, Jan to Mar 2026 |   |   |   |   |   | -0.1978 |   |   |   |   |   |   |   |   |   |
| Sales in the Apr to Jul average |   |   |   |   |   | 16 |   |   |   |   |   |   |   |   |   |
| (b) Rackwire rents: gap to earlier trend, Apr to Jul 2026 |   |   |   |   |   | -0.1739 |   |   |   |   |   |   |   |   |   |
| Both at least 10% below trend? |   |   |   |   |   | Yes |   |   |   |   |   |   |   |   |   |
| K600 superseding K500: available for a full quarter? |   |   |   |   |   | No, volume starts in 2027 |   |   |   |   |   |   |   |   |   |
| The point to argue: 5.3(b) speaks of "completed-sale prices". Only Redline shows sale prices. Rackwire shows what the same machines earn. I read the clause as asking for independent confirmation of the fall, which rents give. If the Committee wants two sale-price sources, the Event cannot be … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trend before 14 October 2025, Redline without BFS lots (LINEST, right to left: Grade C, Grade A, warranty, fabric, high memory, unit age, time since launch, constant) |   |   |   |   |   |   |   |   |   |   | Trend before October 2025, rents (slope per year, constant) |   |   |   |   |
| -0.1811 | 0.0693 | 0.0226 | 0.0968 | 0.214 | -0.0733 | -0.2787 | 0.0937 |   |   |   | -0.159 | 1.3297 |   |   |   |
| 0.0174 | 0.0151 | 0.0065 | 0.0153 | 0.0286 | 0.0276 | 0.0263 | 0.0214 |   |   |   | 0.0086 | 0.0083 |   |   |   |
| 0.808 | 0.077 |   |   |   |   |   |   |   |   |   | 0.9503 | 0.0184 |   |   |   |
| 87.1634 | 145 |   |   |   |   |   |   |   |   |   | 344.028 | 18 |   |   |   |
| 3.6156 | 0.8592 |   |   |   |   |   |   |   |   |   | 0.1167 | 0.0061 |   |   |   |
| Sale date | ln(price / launch) | Years since launch | Unit age | High memory | Fabric | Warranty yrs | Grade A | Grade C | Trend fit | Gap (log) | Month | Rent USD per accel-hr | ln(rent) | Years since launch | Gap (log) |
| 2024-06-04 | 0.1056 | 0.386 | 0.3012 | 0 | 0 | 0 | 0 | 0 | -0.036 |   | 2024-02-01 | 3.83 | 1.3429 | 0.0465 |   |
| 2024-06-13 | 0.0743 | 0.4107 | 0.3258 | 0 | 1 | 0 | 0 | 0 | 0.0521 |   | 2024-03-01 | 3.74 | 1.3191 | 0.1259 |   |
| 2024-06-16 | -0.0559 | 0.4189 | 0.4189 | 0 | 0 | 2.5833 | 0 | 0 | 0.0046 |   | 2024-04-01 | 3.61 | 1.2837 | 0.2108 |   |
| 2024-06-22 | -0.048 | 0.4353 | 0.3504 | 0 | 0 | 2.6667 | 0 | 0 | 0.007 |   | 2024-05-01 | 3.6 | 1.2809 | 0.293 |   |
| 2024-06-25 | -0.1441 | 0.4435 | 0.4435 | 0 | 0 | 0 | 0 | 0 | -0.0624 |   | 2024-06-01 | 3.6 | 1.2809 | 0.3778 |   |
| 2024-07-20 | -0.0202 | 0.512 | 0.3477 | 0 | 0 | 0 | 1 | 0 | -0.0052 |   | 2024-07-01 | 3.46 | 1.2413 | 0.46 |   |
| 2024-07-20 | -0.0028 | 0.512 | 0.4271 | 0 | 1 | 0 | 0 | 0 | 0.0164 |   | 2024-08-01 | 3.36 | 1.2119 | 0.5448 |   |
| 2024-07-22 | 0.1902 | 0.5175 | 0.2683 | 0 | 0 | 2.75 | 1 | 0 | 0.0613 |   | 2024-09-01 | 3.48 | 1.247 | 0.6297 |   |
| 2024-08-03 | -0.1841 | 0.5503 | 0.3012 | 0 | 1 | 0 | 0 | 1 | -0.1661 |   | 2024-10-01 | 3.28 | 1.1878 | 0.7118 |   |
| 2024-08-04 | -0.0173 | 0.553 | 0.3039 | 0 | 0 | 0 | 1 | 0 | -0.0134 |   | 2024-11-01 | 3.26 | 1.1817 | 0.7967 |   |
| 2024-08-10 | -0.04 | 0.5695 | 0.5695 | 0 | 0 | 0 | 0 | 0 | -0.1068 |   | 2024-12-01 | 3.28 | 1.1878 | 0.8789 |   |
| 2024-08-19 | -0.0672 | 0.5941 | 0.5092 | 0 | 0 | 2.5 | 0 | 0 | -0.0527 |   | 2025-01-01 | 3.26 | 1.1817 | 0.9637 |   |
| 2024-08-20 | 0.0078 | 0.5969 | 0.4326 | 0 | 0 | 0 | 1 | 0 | -0.0351 |   | 2025-02-01 | 3.34 | 1.206 | 1.0486 |   |
| 2024-08-24 | -0.2118 | 0.6078 | 0.6078 | 0 | 0 | 0 | 0 | 0 | -0.1203 |   | 2025-03-01 | 3.18 | 1.1569 | 1.1253 |   |
| 2024-08-24 | -0.0899 | 0.6078 | 0.3587 | 0 | 0 | 0 | 0 | 0 | -0.102 |   | 2025-04-01 | 3.15 | 1.1474 | 1.2101 |   |
| 2024-08-25 | -0.1332 | 0.6105 | 0.2793 | 0 | 0 | 0 | 0 | 0 | -0.0969 |   | 2025-05-01 | 3.11 | 1.1346 | 1.2923 |   |
| 2024-08-28 | -0.1373 | 0.6188 | 0.6188 | 0 | 0 | 0 | 0 | 0 | -0.1241 |   | 2025-06-01 | 3.06 | 1.1184 | 1.3771 |   |
| 2024-09-02 | -0.0087 | 0.6324 | 0.3012 | 0 | 1 | 0 | 0 | 0 | -0.0079 |   | 2025-07-01 | 2.98 | 1.0919 | 1.4593 |   |
| 2024-09-07 | -0.0495 | 0.6461 | 0.397 | 0 | 0 | 0 | 0 | 0 | -0.1155 |   | 2025-08-01 | 2.94 | 1.0784 | 1.5441 |   |
| 2024-09-13 | -0.0823 | 0.6626 | 0.4134 | 0 | 0 | 0 | 1 | 0 | -0.052 |   | 2025-09-01 | 2.87 | 1.0543 | 1.629 |   |
| 2024-09-13 | -0.0274 | 0.6626 | 0.4134 | 0 | 0 | 0 | 0 | 0 | -0.1213 |   | 2025-10-01 | 2.9 | 1.0647 | 1.7112 | 0.0071 |
| 2024-09-14 | -0.0043 | 0.6653 | 0.334 | 0 | 0 | 0 | 1 | 0 | -0.0469 |   | 2025-11-01 | 2.75 | 1.0116 | 1.796 | -0.0325 |
| 2024-09-17 | -0.1006 | 0.6735 | 0.4244 | 0 | 0 | 0 | 1 | 0 | -0.0558 |   | 2025-12-01 | 2.58 | 0.9478 | 1.8782 | -0.0833 |
| 2024-09-27 | -0.1326 | 0.7009 | 0.3696 | 0 | 0 | 0 | 0 | 0 | -0.1287 |   | 2026-01-01 | 2.49 | 0.9123 | 1.963 | -0.1053 |
| 2024-09-27 | -0.1087 | 0.7009 | 0.616 | 0 | 0 | 0 | 0 | 0 | -0.1468 |   | 2026-02-01 | 2.36 | 0.8587 | 2.0479 | -0.1454 |
| 2024-10-02 | -0.1859 | 0.7146 | 0.5503 | 0 | 0 | 0 | 1 | 0 | -0.0765 |   | 2026-03-01 | 2.27 | 0.8198 | 2.1246 | -0.1721 |
| 2024-10-03 | -0.2808 | 0.7173 | 0.7173 | 0 | 0 | 2.3333 | 0 | 1 | -0.2871 |   | 2026-04-01 | 2.23 | 0.802 | 2.2094 | -0.1764 |
| 2024-10-04 | -0.3655 | 0.7201 | 0.3888 | 0 | 0 | 0 | 0 | 1 | -0.3165 |   | 2026-05-01 | 2.14 | 0.7608 | 2.2916 | -0.2045 |
| 2024-10-08 | -0.2664 | 0.731 | 0.6461 | 0 | 0 | 0 | 0 | 0 | -0.1574 |   | 2026-06-01 | 2.16 | 0.7701 | 2.3765 | -0.1817 |
| 2024-10-09 | -0.049 | 0.7337 | 0.4025 | 0 | 0 | 0 | 0 | 0 | -0.1403 |   | 2026-07-01 | 2.09 | 0.7372 | 2.4586 | -0.2016 |
| 2024-10-12 | -0.2292 | 0.742 | 0.4107 | 0 | 0 | 0 | 0 | 1 | -0.3243 |   |   |   |   |   |   |
| 2024-10-15 | 0.0047 | 0.7502 | 0.501 | 0 | 0 | 0 | 1 | 0 | -0.0828 |   |   |   |   |   |   |
| 2024-10-16 | -0.0452 | 0.7529 | 0.3368 | 0 | 0 | 0 | 1 | 0 | -0.0715 |   |   |   |   |   |   |
| 2024-10-20 | -0.1124 | 0.7639 | 0.4326 | 0 | 0 | 0 | 1 | 0 | -0.0816 |   |   |   |   |   |   |
| 2024-10-28 | -0.2538 | 0.7858 | 0.5366 | 0 | 0 | 0 | 0 | 0 | -0.1646 |   |   |   |   |   |   |
| 2024-11-05 | -0.3161 | 0.8077 | 0.5585 | 0 | 0 | 0 | 0 | 1 | -0.3534 |   |   |   |   |   |   |
| 2024-11-05 | -0.1481 | 0.8077 | 0.3094 | 0 | 0 | 0 | 1 | 0 | -0.0848 |   |   |   |   |   |   |
| 2024-11-08 | -0.1278 | 0.8159 | 0.3997 | 0 | 1 | 0 | 0 | 0 | -0.0662 |   |   |   |   |   |   |
| 2024-11-12 | -0.083 | 0.8268 | 0.5777 | 0 | 0 | 0 | 0 | 0 | -0.1791 |   |   |   |   |   |   |
| 2024-11-17 | -0.1193 | 0.8405 | 0.5914 | 0 | 0 | 0 | 0 | 0 | -0.1839 |   |   |   |   |   |   |
| 2024-11-20 | -0.1177 | 0.8487 | 0.7639 | 0 | 0 | 0 | 1 | 0 | -0.1295 |   |   |   |   |   |   |

… (168 more rows in the original file)

**Sheet: Rent check**

| Plausibility: do the rents support the Table? (Class B) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rents and running costs cannot set a residual alone (RV-07 3.1). They test it: a used server is worth a limited number of years of net margin. |   |   |   |   |   |   |   |   |
| Running cost per 8-accelerator server | K300 | K400 | K500 |   |   |   |   | Source |
| Contracted power, kW | 6.5 | 10.2 | 14.3 |   |   |   |   | Fenwick Q2 letter; matches Model facts |
| Colocation, USD per kW per month | 150 | 150 | 150 |   |   |   |   | Fenwick average. Texas renewals in Q2 averaged 163: see lines below |
| Measured draw, kW | 5.099 | 8.123 | 11.627 |   |   |   |   | OpenInfer v7.0 average wall power, assumed for all hours |
| Facility factor (PUE) | 1.32 | 1.32 | 1.32 |   |   |   |   | Fenwick |
| Electricity, USD per kWh | 0.066 | 0.066 | 0.066 |   |   |   |   | Fenwick |
| Hardware support, USD per month | 310 | 540 | 860 |   |   |   |   | Fenwick |
| Network, monitoring, hands, USD per month | 280 | 280 | 280 |   |   |   |   | Fenwick |
| Share of hours sold | 0.71 | 0.78 | 0.84 |   |   |   |   | Fenwick |
| Running cost, USD per month | 1889.28 | 2866.6 | 4024.45 |   |   |   |   |   |
| Break-even rent, USD per accelerator-hour | 0.4556 | 0.6293 | 0.8204 |   |   |   |   |   |
| Break-even rent at 163 per kW | 0.476 | 0.6584 | 0.8583 |   |   |   |   |   |
| Reserved rent, July 2026 | 1.03 | 2.09 | 4.44 |   |   |   |   |   |
| Rent above break-even | 1.2605 | 2.3211 | 4.4121 |   |   |   |   | Watch item W4 triggers at 25% |
| Net margin a year per server, USD | 28578.1 | 79845.2 | 213077 |   |   |   |   |   |
| Hammer price now, reference unit (K300 36 mo, K400 24 mo, K500 recent sales) | 26117.1 | 98445.7 | 394217 |   |   |   |   | K500: average of the three Grade B, bare, completed sales |
| Years of net margin needed to earn back the hammer price | 0.9139 | 1.233 | 1.8501 |   |   |   |   |   |
| Rent model: live LINEST on the monitor. Right to left: 2nd successor, 1st successor, years since launch, K500, K400, constant |   |   |   |   |   |   |   |   |
| -0.1924 | -0.2003 | -0.1659 | 0.5666 | 0.3047 | 1.0291 |   |   |   |
| 0.0136 | 0.0117 | 0.0061 | 0.0086 | 0.0056 | 0.0066 |   |   |   |
| 0.9978 | 0.0205 |   |   |   |   |   |   |   |
| 6851 | 76 |   |   |   |   |   |   |   |
| 14.3398 | 0.0318 |   |   |   |   |   |   |   |
| At Table maturity | Rent expected | Break-even | Rent above break-even | Net margin a year USD | Hammer in Table USD | Years of margin to earn it back |   | Reading |
| K400 24 months | 1.2008 | 0.6584 | 0.8238 | 29650.4 | 35954.6 | 1.2126 |   | Today buyers pay 0.9 to 1.9 years of current net margin (row 20). Cells in that range are supported by rents |
| K400 36 months | 0.8327 | 0.6584 | 0.2647 | 9528.01 | 17703 | 1.858 |   |   |
| K400 48 months | 0.7055 | 0.6584 | 0.0715 | 2573.39 | 12329 | 4.791 |   | More than rents support. Even 2% may be generous |
| K500 24 months | 2.5511 | 0.8583 | 1.9723 | 99650.1 | 123648 | 1.2408 |   |   |
| K500 36 months | 1.769 | 0.8583 | 1.0611 | 53613.7 | 52658.4 | 0.9822 |   |   |
| K500 48 months | 1.4987 | 0.8583 | 0.7462 | 37702.8 | 36673.1 | 0.9727 |   |   |
| K500 60 months | 1.0393 | 0.8583 | 0.2109 | 10656.6 | 18056.8 | 1.6944 |   |   |
| Each later successor is assumed to cut rents by the first-successor step. Break-even at maturity uses the 163 renewal rate. |   |   |   |   |   |   |   |   |
| Month | Model | ln(rent) | K400 | K500 | Years since launch | 1st successor | 2nd successor | Rent USD per accel-hr |
| 2023-01-01 | K300 | 0.9746 | 0 | 0 | 0.2163 | 0 | 0 | 2.65 |
| 2023-02-01 | K300 | 0.9594 | 0 | 0 | 0.3012 | 0 | 0 | 2.61 |
| 2023-03-01 | K300 | 0.9708 | 0 | 0 | 0.3778 | 0 | 0 | 2.64 |
| 2023-04-01 | K300 | 0.9594 | 0 | 0 | 0.4627 | 0 | 0 | 2.61 |
| 2023-05-01 | K300 | 0.9123 | 0 | 0 | 0.5448 | 0 | 0 | 2.49 |
| 2023-06-01 | K300 | 0.94 | 0 | 0 | 0.6297 | 0 | 0 | 2.56 |
| 2023-07-01 | K300 | 0.9002 | 0 | 0 | 0.7118 | 0 | 0 | 2.46 |
| 2023-08-01 | K300 | 0.9203 | 0 | 0 | 0.7967 | 0 | 0 | 2.51 |
| 2023-09-01 | K300 | 0.9083 | 0 | 0 | 0.8816 | 0 | 0 | 2.48 |
| 2023-10-01 | K300 | 0.8755 | 0 | 0 | 0.9637 | 0 | 0 | 2.4 |
| 2023-11-01 | K300 | 0.8755 | 0 | 0 | 1.0486 | 0 | 0 | 2.4 |
| 2023-12-01 | K300 | 0.8629 | 0 | 0 | 1.1307 | 0 | 0 | 2.37 |
| 2024-01-01 | K300 | 0.8587 | 0 | 0 | 1.2156 | 0 | 0 | 2.36 |
| 2024-02-01 | K300 | 0.793 | 0 | 0 | 1.3005 | 0.0846 | 0 | 2.21 |
| 2024-02-01 | K400 | 1.3429 | 1 | 0 | 0.0465 | 0 | 0 | 3.83 |
| 2024-03-01 | K300 | 0.7227 | 0 | 0 | 1.3799 | 0.229 | 0 | 2.06 |
| 2024-03-01 | K400 | 1.3191 | 1 | 0 | 0.1259 | 0 | 0 | 3.74 |
| 2024-04-01 | K300 | 0.6419 | 0 | 0 | 1.4648 | 0.3833 | 0 | 1.9 |
| 2024-04-01 | K400 | 1.2837 | 1 | 0 | 0.2108 | 0 | 0 | 3.61 |
| 2024-05-01 | K300 | 0.6678 | 0 | 0 | 1.5469 | 0.5326 | 0 | 1.95 |
| 2024-05-01 | K400 | 1.2809 | 1 | 0 | 0.293 | 0 | 0 | 3.6 |
| 2024-06-01 | K300 | 0.6098 | 0 | 0 | 1.6318 | 0.687 | 0 | 1.84 |
| 2024-06-01 | K400 | 1.2809 | 1 | 0 | 0.3778 | 0 | 0 | 3.6 |
| 2024-07-01 | K300 | 0.571 | 0 | 0 | 1.7139 | 0.8363 | 0 | 1.77 |
| 2024-07-01 | K400 | 1.2413 | 1 | 0 | 0.46 | 0 | 0 | 3.46 |

… (57 more rows in the original file)

**Sheet: Scenarios**

| How far the Table cells could move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row changes one assumption. Cells recalculate live. The last three columns are results of running the whole Book and are typed values (USD millions). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | Trend a year | Unit age a year | Step 1 | Step 2 | Step 3+ | K600 ships | K700 ships | K800 ships | K400 24 | K400 36 | K400 48 | K500 24 | K500 36 | K500 48 | K500 60 |
| Base | -0.2467 | -0.1152 | -0.3467 | -0.4918 | -0.3467 | 2027-07-14 | 2029-01-14 | 2031-01-14 | 0.1216 | 0.0417 | 0.0181 | 0.2687 | 0.088 | 0.0527 | 0.0182 |
| K600, K700 and K800 each a year late | -0.2467 | -0.1152 | -0.3467 | -0.4918 | -0.3467 | 2028-07-14 | 2030-01-14 | 2032-01-14 | 0.2051 | 0.0738 | 0.0181 | 0.3544 | 0.182 | 0.0527 | 0.0321 |
| K700 alone a year late | -0.2467 | -0.1152 | -0.3467 | -0.4918 | -0.3467 | 2027-07-14 | 2030-01-14 | 2031-01-14 | 0.1216 | 0.0738 | 0.0181 | 0.2687 | 0.182 | 0.0527 | 0.0182 |
| Successor steps 25% larger | -0.2467 | -0.1152 | -0.4334 | -0.6148 | -0.4334 | 2027-07-14 | 2029-01-14 | 2031-01-14 | 0.0919 | 0.0218 | 0.0043 | 0.245 | 0.0638 | 0.0398 | 0.0097 |
| Successor steps 25% smaller | -0.2467 | -0.1152 | -0.2601 | -0.3689 | -0.2601 | 2027-07-14 | 2029-01-14 | 2031-01-14 | 0.1584 | 0.0684 | 0.0368 | 0.2946 | 0.1236 | 0.0686 | 0.0298 |
| No effect from a third successor | -0.2467 | -0.1152 | -0.3467 | -0.4918 | 0 | 2027-07-14 | 2029-01-14 | 2031-01-14 | 0.1216 | 0.0738 | 0.0405 | 0.2687 | 0.088 | 0.0527 | 0.0321 |
| No further launches at all (test, not a forecast) | -0.2467 | -0.1152 | -0.3467 | -0.4918 | -0.3467 | 2099-01-01 | 2099-01-01 | 2099-01-01 | 0.2492 | 0.1435 | 0.0891 | 0.3872 | 0.2645 | 0.179 | 0.106 |
| Every launch slip raises values; nothing on the roadmap can plausibly come earlier. That is the main upside to these numbers. If the Committee gives a one-year slip a 10% chance, the K500 36-month cell rises by about one point. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The last row shows how much of the result rests on launches that have not happened. Even with no further launches, every cell sits below the Table in force. Nothing here supports raising a residual. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Performance**

| OpenInfer v7.0: how much faster is each generation, measured? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reviewed closed-division results (Class B). Average of submitters per 8-accelerator server. |   |   |   |   |   |   |
| Workload | Unit | K300 | K400 | K500 | K400 / K300 | K500 / K400 |
| Image generation | images/s | 11.103 | 27.307 | 60.54 | 2.4594 | 2.217 |
| LLM-70B chat, server | tokens/s | 5253.33 | 14275 | 36603.3 | 2.7173 | 2.5642 |
| LLM-70B, offline | tokens/s | 6807 | 18487.5 | 46590 | 2.716 | 2.5201 |
| LLM-8B chat, server | tokens/s | 41280 | 96190 | 197733 | 2.3302 | 2.0557 |
| Recommender | queries/s | 601767 | 1382500 | 3052000 | 2.2974 | 2.2076 |
| Speech to text | hours/s | 3.14 | 7.442 | 17.043 | 2.3701 | 2.2901 |
| LLM-1.2T mixture, offline | tokens/s |   | 2132.5 | 11536.7 |   | 5.4099 |
| Six workloads that fit one server (geometric mean) |   |   |   |   | 2.4758 | 2.3022 |
| Kestrion launch headline |   |   |   |   | up to 9x | up to 15x |
| K600 against K500 |   |   |   |   | 28x headline | 2.3x in note 2, same precision, projected (Class C) |
| The 1.2T mixture result (5.4x) is a memory effect: the model does not fit in one K400 server. |   |   |   |   |   |   |
| Balcones Systems and Kestrion submitted some results. Dropping both leaves the ratios at 2.49 and 2.29. |   |   |   |   |   |   |
| Average wall power, kW |   | 5.099 | 8.123 | 11.627 |   |   |
| Price for the same work, new |   |   |   |   |   |   |
| K600 server price / K500-equivalents, USD |   |   |   | 243478 |   |   |
| K500 price now, USD |   |   |   | 398000 |   |   |
| K500 price / K400-equivalents, USD |   |   | 172878 |   |   |   |
| K400 price now, USD |   |   | 168000 |   |   |   |
| Today's K400 run-out price is what K500 makes it worth. The same arithmetic puts a new K500 at about 243,000 once the K600 server ships. Projection, not used in the Table. |   |   |   |   |   |   |

… (4 more sheets in the original file: Evidence, Watch, Checks, Sales data)

## Technology\_watch\_2026Q3.docx

[Open the file](output/Technology_watch_2026Q3.docx) · Word document, 154 KB

To: Residual Value Committee (V. Khoury, Chair) \| From: Malia Stevens, Asset & Residual Risk \| 12 August 2026, for 17 August

**Used servers will bring in much less than our Table assumes, and nothing this quarter supports raising a residual.** Since K500 started shipping, K400 sale prices have fallen about 29% below their earlier trend. K500 should take the same step when K600 ships, planned for mid-2027, and every K500 lease we write now matures after that. The cuts below are large because the old settings were checked against an index that hid the fall.

#### 1. Decisions for 17 August

1.  **Declare a Technology Event for K400** under RV-07 5.3, so its cells can move by more than 6 points.

2.  **Approve the Table below** from 1 September.

3.  **Put a 5.4 condition on every K500 cell** until the next reset: any residual above expected value must be guaranteed in full by Haldane or Meridian. The 6-point limit leaves K500 well above what we expect to receive. At 36 months it takes four resets to close the gap, so this condition needs renewing each quarter.

4.  **Decline deals 1, 2 and 4 as asked. Approve deal 3 at 28%, not 40%**, with all of it guaranteed by Haldane.

5.  **Send the Controller a Book shortfall of \$50.7 million** on 178 of 192 schedules tested. My view is a Q3 pre-tax charge of **\$37.6 million**, or \$22.5 million on one accounting point (section 5).

| **% of hardware cost at booking**                               | **K400 24 mo** | **36 mo** | **48 mo** | **K500 24 mo** | **36 mo** | **48 mo** | **60 mo** |
|-----------------------------------------------------------------|----------------|-----------|-----------|----------------|-----------|-----------|-----------|
| In force today                                                  | 31%            | 20%       | 12%       | 40%            | 28%       | 18%       | 11%       |
| Expected net value: the most we should book without a guarantee | 12%            | 4%        | 2%        | 27%            | 9%        | 5%        | 2%        |
| **Recommended Table, 1 September**                              | **12%**        | **4%**    | **2%**    | **34%**        | **22%**   | **12%**   | **5%**    |
| Fallback if no Event (K400 then needs the 5.4 condition too)    | 25%            | 14%       | 6%        | 34%            | 22%       | 12%       | 5%        |

K300 stays closed. K600 gets no residual until it has shipped and completed sales exist.

#### 2. Why these numbers

We set each cell from 735 completed Redline sales (Class A), adjusted to our reference unit. Three things move the price: the calendar (about 22% a year), the age of the unit (about 11% a year), and a step down of 29% when a successor ships, then 39% when a second one does. We carry that forward to each maturity, allow for servers that end up broken for parts, then deduct 8% commission and the \$6,800 return cost.

For example, a K500 leased in September for 24 months: launch price \$410,000, worth 30% of that by September 2028, or \$123,600. After selling costs we keep \$107,000, which is 27% of today’s \$398,000 price. At 36 months K700 is out as well, the server sells for \$52,700, and we keep 9%.

(picture)

**Prices step down when a successor ships, not when it is shown.** Completed sales, reference unit, before selling costs. Squares are Table maturities.

- **It has happened before.** A reference K300 bought at its run-out price in June 2024 netted 13% of cost two years later, or 10% after the same allowance for parted servers. K400 is now at its own run-out price, \$168,000, and we expect 12%. A K300 bought 11 months into its life netted 24% after two years. For K500 at the same point we expect 27%.

- **The Event.** K500 has been shipping for two full quarters. Redline sales with all our own lots removed are 29% below earlier trend. Rackwire rents, which contain nothing of ours, are 17% below. Both pass the 10% test. K500 itself does not qualify: K600 has not shipped.

- **Rents agree (Class B).** Buyers today pay 0.9 to 1.9 years of a server’s net rental margin. Our forecasts fall in that range, except K400 at 48 months, where rents barely cover running cost and even 2% may be generous.

- **Range.** If K600 and K700 each ship a year late, K500 rises to 35% at 24 months and 18% at 36. If the steps are a quarter larger, it falls to 25% and 6%. If Kestrion never shipped anything again, every cell would still be below today’s Table.

#### 3. What the quarter’s developments tell us

| **Development**                                              | **Class, source, independent?**                                                     | **What to believe**                                                                                                                                                                                                                                                                                                                                                                          |
|--------------------------------------------------------------|-------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| K600: “28 times K500”                                        | C. Kestrion. No                                                                     | Like for like, Kestrion’s own note says 2.3 times, and that is a projection. The 28 compares a rack with one server at lower precision. K500 was billed at 15 times K400 and measured 2.3 (OpenInfer, Class B, reviewed; Kestrion and Balcones Systems submitted some results, and leaving them out changes nothing). So expect a normal step, not a collapse. Planned server date: Q2 2027. |
| No price move since the K600 show                            | A. Redline; we tested it. 65% of K400 lots in H1 were ours, with no effect on price | True, and it tells us nothing. The K500 show in March 2025 moved nothing either. Prices fell when K500 shipped.                                                                                                                                                                                                                                                                              |
| Redline index: K400 “near 60”                                | C. Redline. Same records as our Class A data                                        | Not a two-year-old K400. It averages asking prices with sales, and 144 GB and fabric units with standard ones. A reference K400 at 24 months sells for 33% of launch price.                                                                                                                                                                                                                  |
| Bluebonnet paper: 12.6% a year                               | C. Two academics. Asking prices; may overlap Redline                                | Right for age alone with the calendar frozen. We own machines while time passes. Adding the paper’s own quarter effects gives 37% a year, so about a quarter is left after three years, not two thirds. It also drops unsold and parted lots.                                                                                                                                                |
| Stratocline to six years; Meridian to five                   | D. Company accounts. Neither is a price                                             | They cancel out, and neither is about resale. Stratocline scraps its old servers; Meridian sells “a few”. No change to residuals.                                                                                                                                                                                                                                                            |
| Harrow Street: lessor residuals to rise 5 to 10 points       | D. Not independent: built on Stratocline and the Redline index                      | No new evidence. The same goes for Rackwire’s “doorstop” article, which repeats the 28 times claim.                                                                                                                                                                                                                                                                                          |
| Fenwick: K400 rents down 29%; colocation renewals \$163 a kW | B, Fenwick (a lessee and applicant). C, trade brief, independent                    | Old servers earn less and cost more to run. Fenwick also needed a covenant waiver to 31 December, which weakens any guarantee it gives us.                                                                                                                                                                                                                                                   |

#### 4. Ingrid’s four deals

Ingrid asks for K500 at 42 / 40 / 28. We expect to receive 27 / 9 / 5. Expected losses below are at maturity, if we booked what she asks.

| **Deal**                                 | **Asked**                   | **Expected** | **Answer**  | **Why, and what would make it a yes**                                                                                                                                                                                                                                                   |
|------------------------------------------|-----------------------------|--------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Caprock, K500, 24 mo, \$8.8m         | 42%, no guarantee           | 27%          | **No**      | We would expect to lose \$1.3 million. Yes at 27% or less, or with a Haldane or Meridian guarantee for the full residual. Rent rises about 20%.                                                                                                                                         |
| 2\. Fenwick, K500, 36 mo, \$23.9m        | 40%, Fenwick guarantees 25% | 9%           | **No**      | Fenwick’s 25% already exceeds the 22% cell, so 4.1 allows nothing on top: 25% at most. Even that puts \$3.9 million on Fenwick’s credit, when we already carry \$48.2 million with it. Yes with a third-party guarantee for the full residual, or at 9%, once Credit clears the waiver. |
| 3\. Edwards Plateau, K500, 36 mo, \$6.4m | 40%, Haldane quotes 28%     | 9%           | **Yes, if** | the residual is 28% (\$1,783,040), Haldane guarantees every dollar, and the cover is bound before commencement. Haldane would expect to pay about \$1.2 million of that, so have the quote reconfirmed.                                                                                 |
| 4\. Lavaca, K400, 48 mo, \$5.0m          | 18%, no guarantee           | 2%           | **No**      | We would expect to lose \$0.8 million. It matures nine months after Kestrion drops K400 from its main software branch. Yes at 2%, or for 24 months at 12%.                                                                                                                              |

All four asks exceed today’s Table too, so booking before 1 September does not help. Ostrander’s 38 to 40% is a competitor’s price (Class D), not evidence of value. At 40% for 36 months, we would expect to lose 31 points of hardware cost.

#### 5. Book re-test, and the answer to Crystal

We tested each schedule at its own maturity, after guarantees, with no netting. Booked residuals total \$117.5 million. We expect \$53.2 million, and guarantees cover part of the gap. The other 19 schedules are \$1 buyouts with no residual. The result does not depend on Decision 1 (RV-07 6.2). Last quarter’s “no shortfall” came from the index and from netting. K400 is \$34.4 million of the gap, K500 \$11.5 million and K300 \$4.8 million.

| **\$ million**            | **Short / tested** | **Booked residual** | **Shortfall** | **In Q3** | **Not in Q3** | **How it reaches earnings (my view)**                                                                                                                                         |
|---------------------------|--------------------|---------------------|---------------|-----------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sales-type, active        | 96 of 109          | 56.4                | 22.1          | 18.3      | 3.8           | Credit loss allowance, all in Q3, at present value (ASC 842-30-35, 326-20). The rest is discount                                                                              |
| Sales-type, past maturity | 1 of 1             | 0.3                 | 0.1           | 0.1       | 0.0           | Same. Caprock BFS-20453-04                                                                                                                                                    |
| Operating, past maturity  | 4 of 4             | 3.7                 | 1.2           | 1.2       | 0.0           | Impairment now (ASC 360): carried at the booked residual with no contract rent left                                                                                           |
| Operating, active         | 77 of 78           | 57.1                | 27.3          | 18.0      | 9.2           | 60 of 78 schedules fail the recoverability test: \$17.2 million impairment now, and \$0.9 million more depreciation for August and September. The rest falls in later periods |
| **Total**                 | **178 of 192**     | **117.5**           | **50.7**      | **37.6**  | **13.0**      | **Schedules: workbook, Book re-test, column AV**                                                                                                                              |

**Not a charge at all:** the \$13.7 million we expect guarantors to pay, unless one of them fails, and the one schedule with a surplus, which we do not net. **Largest items:** sales-type BFS-21061-04 (Vantor, \$1.3 million), BFS-21629-02 and BFS-21261-04 (Fenwick, \$1.3 million and \$1.2 million); operating BFS-22150-04 (Guadalupe, \$1.1 million).

**Crystal, the point for you to decide is the active operating leases.** Normally a lower residual is spread over the remaining term: \$1.53 million a month, or \$2.9 million in Q3. But a price fall this large calls for an impairment test first, and on contracted rent plus expected sale value 60 schedules fail. They fail narrowly: 2.5 more months of rent on average would clear them. Five schedules are paying holdover rent today. If you can support that much for these, the Q3 total is \$22.5 million, not \$37.6 million. I applied the new residuals from 1 August, because July is closed; from 1 September, the Q3 depreciation halves.

Expect two audit questions. **Why now?** K400 was already 20% below trend in Q1, so they may ask whether some of this belongs to earlier quarters. **Are the guarantees good?** We rely on \$4.2 million from Fenwick, \$3.7 million from Meridian and \$2.8 million from Haldane. We took all three at face value. Fenwick’s lenders also hold security over “substantially all” its installed systems, so Legal should confirm that our 218 servers there are excluded.

#### 6. Where the Committee may push back

- **“5.3 asks for sale prices from two sources.”** Only Redline has sale prices; Rackwire has rents. I read the clause as asking for independent confirmation of the fall, and rents give it. If you read it strictly, use the fallback Table. Either way, no unguaranteed K400 residual goes above 12 / 4 / 2.

- **“You are betting on launch dates.”** Yes. I assumed K600 servers in July 2027 and K700 in January 2029, two weeks after plan, as with the last three models. Each 10% chance of a one-year slip adds about a point to K500 at 36 months.

- **“One generation is thin evidence for the second step.”** Agreed. Only K300 has lived through two successors. If the second step were no bigger than the first, K500 at 36 months would be 11%.

- **“Why count parted servers?”** 35 K300 lots were broken for parts and cost more to bring back than they earned. Without this allowance K400 at 24 months would be 16%.

- **Guarantee wording.** I assumed a guarantor makes proceeds up to the guaranteed amount. If it pays on top of proceeds, the sales-type charge falls by \$4.4 million. Someone should check the contracts.

- **Our own supply, which I have not priced.** We sold 59% of the K400 servers that cleared Redline in H1. In two quarters of 2028 we get back 162 and 170, against 265 sold there by everyone last quarter. Noah’s 86 K400s due by March include 30 already in holdover and 4 on \$1 buyouts.

**What would change my mind:** K600 servers slipping past 2027; a reviewed K600 result under 1.8 times K500; or 30 completed K500 sales in a quarter running 10% above our curve.

#### 7. Watch items

| **Q2 item**                                 | **Result**                                 | **Closed**                                                      |
|---------------------------------------------|--------------------------------------------|-----------------------------------------------------------------|
| W1 K400 at 24 months, below 40% of launch   | **Reached:** 33%                           | K400 reset (Decisions 1 and 2)                                  |
| W2 Server life at a top-five cloud operator | **Reached twice,** in opposite directions  | Reviewed, no change. Retired: an accounting life is not a price |
| W3 Reviewed K600 results                    | Not reached: entry not accepted            | Carried below                                                   |
| W4 K300 rent within 25% of break-even       | Not reached: \$1.03 against \$0.46 an hour | Carried below. Rising colocation costs bring it closer          |
| W5 30 completed K500 sales in a quarter     | Not reached: 5 in Q2, 2 in July            | Carried below                                                   |

| **Watch next**                              | **Source**                    | **Level**                         | **Action**                                                   |
|---------------------------------------------|-------------------------------|-----------------------------------|--------------------------------------------------------------|
| K600 server ships, or its date moves        | Kestrion; partner order dates | Ships, or moves by a quarter      | Ships: start the 5.3 clock for K500. Moves: re-run the Table |
| Reviewed K600 speed against K500            | OpenInfer v7.1, January 2027  | Above 3.0 or below 1.8 times      | Re-estimate the K600 step                                    |
| Completed K500 sales                        | Redline extract               | 30 in a quarter                   | Set K500 from its own sales                                  |
| K300 reserved rent                          | Rackwire, monthly             | \$0.57 an hour                    | Take remaining K300 to parts value                           |
| Fenwick waiver; March 2027 contract renewal | Fenwick filings               | Extended, breached or not renewed | Credit review; tell the Controller                           |
| Our share of K400 sales                     | Redline extract, quarterly    | Above 60%                         | Phase our sales; open a second outlet                        |
