# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-13\_Collins\_disposal\_data\_handoff.eml

[Open the file](inputs/2026-07-13_Collins_disposal_data_handoff.eml) · email, 2 KB

```
From: Peter Collins <pcollins@shademountainrp.org>
To: Kwame Mensah <kmensah@shademountainrp.org>
Cc: Jennifer Nunez <jnunez@shademountainrp.org>, Michelle Martin <mmartin@shademountainrp.org>
Date: Mon, 13 Jul 2026 10:31:08 -0400
Subject: Cohort 3 disposal file, final through June

Kwame,

The Cohort 3 disposal file is final. June tickets from all four haulers
closed on Friday, so you have the full 36 months, July 2023 through June
2026, for every plant that was still running. One row per plant per month.
Tons are short tons to landfill. Hours are production hours as the plants
report them to us, all shifts, no office staff.

Things to know:

1. Non-routine loads. These are in the monthly tons and need to come out
under the plan. I confirmed each one with the plant. Tons are off the
scale ticket, or for LCSW plants their own container conversion:

  NC-03   Feb 2025   22.7 tons   dust collector and ductwork tear-out
  NC-07   Jan 2024   28.3 tons   old racking and obsolete inventory cleared out
  NC-14   Oct 2025   14.5 tons   concrete and debris from pit removal
  R3-05   Mar 2026   41.6 tons   roof tear-off
  R3-16   Aug 2023   19.4 tons   water-damaged stock after the Aug storm

2. Blank cells are months we could not get. Three kinds: no ticket file
from the hauler, hours not reported, and R3-23, which shared a dumpster
with the tenant next door until December 2023. I have asked twice for all
of them and we are not going to get them. The remark column says which is
which.

3. NC-19 closed on November 14, 2025. Rows stop there.

4. LCSW does not weigh at the truck. Their tons are converted from
container volume (basis V in the file). They used the same factors all
three years.

Jennifer's recommendations log is current through last Thursday and
Michelle's cost sheet has the June close in it.

Peter

Peter Collins
Data Coordinator
Shade Mountain Resource Partnership
Middleburg, PA
```

## RRP\_C3\_Evaluation\_Plan\_rev2.docx

[Open the file](inputs/RRP_C3_Evaluation_Plan_rev2.docx) · Word document, 40 KB

Residuals Reuse Program (RRP), Cohort 3  
Shade Mountain Resource Partnership, Middleburg, Pennsylvania  
Blue Juniata Foundation Grant 24-117

| **Rev.** | **Date**          | **Change**                                                                               | **By**               |
|----------|-------------------|------------------------------------------------------------------------------------------|----------------------|
| 0        | August 12, 2024   | Issued with grant agreement                                                              | N. Griffin           |
| 1        | February 21, 2025 | Comparison group fixed at 24 plants                                                      | K. Mensah            |
| 2        | September 9, 2025 | Part-year rule added for recommendations implemented in FY26; agreed with the Foundation | K. Mensah, A. Oliver |

#### 1. Program

RRP helps small manufacturers in Juniata, Mifflin, Montour, Northumberland, Snyder and Union counties send less production waste to landfill. Cohort 3 enrolled 26 plants. Each chose one of two service tiers with our field staff, depending partly on whether it had a by-product a receiver would take.

- Assessment (A), 12 plants: an on-site waste assessment, written recommendations and follow-up visits.

- Assessment + Match (A+M), 14 plants: the same, plus lab characterization of the by-product and a brokered match with a receiver.

Fiscal years run July 1 to June 30. FY24 is the baseline year. Services were delivered in FY25. FY26 is the evaluation year.

#### 2. Questions

1.  Did participating plants cut landfill disposal per production hour by more than similar plants that did not enroll?

2.  Does the result differ between the two tiers?

3.  How many tons did the program keep out of landfill in FY26, and how does that compare with the engineering estimates in the recommendations log?

4.  What did each ton cost?

#### 3. Groups

The comparison group is 24 plants in the same counties and sectors that asked about the program in 2024, did not enroll, and agreed to share disposal and hours data. Plants were not assigned at random. Before reporting results, check how alike the two groups were in FY24: sector mix, size, disposal intensity, and whether intensity was already moving differently between the first and second halves of the year.

A plant is analyzed in the group and tier it enrolled in, whether or not it acted on any recommendation.

#### 4. Measure

Disposal intensity is landfill tons per 1,000 production hours. It is calculated for each plant and year as total tons over total hours for that year's complete months. Hours are used because output is not comparable across sectors.

#### 5. Data rules

- A month is complete when both tons and hours are present. Incomplete months are left out. Do not fill them in.

- A plant needs at least 9 complete months in FY24 and at least 9 in FY26. Plants that fall short are left out of the analysis and listed in the results.

- Confirmed non-routine loads (demolition, construction, one-time clear-outs, storm damage) are subtracted from that month's tons.

- Tons converted from container volume are used as reported.

#### 6. Analysis

**Effect on intensity.** For each plant take the change in the natural log of intensity, FY24 to FY26. The program effect is the mean change among participants minus the mean change among comparison plants, expressed as a percentage. Each plant counts once. Report a 90% confidence interval and p-value from a two-sample t procedure with unequal variances.

**Tiers.** Repeat for A against the comparison group, A+M against the comparison group, and A+M against A. These are secondary results and are not adjusted for multiple comparisons.

**Tons avoided.** For each participant i in the analysis:

> *Expected tons = FY24 intensity × exp(mean log change of comparison plants) × FY26 hours ÷ 1,000*
>
> *Avoided tons = (Expected tons − actual FY26 tons) × 12 ÷ number of complete months in FY26*

Sum over plants, keeping negative values, for the program and for each tier. Give a 90% percentile bootstrap interval from at least 5,000 resamples of plants, drawn separately within each tier and the comparison group.

**Realization rate.** Avoided tons divided by claimed tons. Claimed tons are the log estimates for recommendations with status Implemented. A recommendation implemented during FY26 counts for the full calendar months left in FY26 after the month of implementation, divided by 12. Earlier ones count in full. Leave out claims from plants that are not in the analysis.

**Cost per ton.** All Cohort 3 costs for FY25 and FY26 except evaluation and data collection, divided by avoided tons over an assumed five-year life (annual tons × 5, no discounting). For tier figures, divide shared costs by number of plants enrolled.

**Robustness.** Report at least these three alongside the main result:

- a monthly panel regression of log intensity on FY24 and FY26 data, with plant and month fixed effects and standard errors clustered by plant;

- a rank-based test of the plant-level changes;

- the main estimate with foundries left out of both groups, since they are few and heavy.

#### 7. Grant targets

| **Target**                                                  | **Value**     |
|-------------------------------------------------------------|---------------|
| Reduction in disposal intensity attributable to the program | 15% or more   |
| Landfill tons avoided in FY26                               | 2,500 or more |
| Realization rate                                            | 0.75 or more  |
| Cost per ton avoided, five-year life                        | \$35 or less  |

Score each target on the point estimate, and say where the target falls relative to the 90% interval when there is one.

#### 8. Results package

The Foundation receives two files.

- A results memo of two to three pages: the answer to each question in section 2, results against the targets, at least one figure showing plant-level results, how far the findings can be trusted, and what they mean for the next cohort.

- An analysis workbook that lets a reader trace every number in the memo back to the plant-level data, including adjustments and exclusions.

Under the data-sharing agreement, plants appear by facility ID only in anything that leaves our office. Names stay in the roster.

## RRP\_C3\_facility\_roster.xlsx

[Open the file](inputs/RRP_C3_facility_roster.xlsx) · Excel workbook, 10 KB

**Sheet: Roster**

| Facility ID | Facility | County | NAICS | Sector | Production employees | Group | Service tier | Enrolled / data agreement signed | On-site assessment | Hauler | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R3-01 | Penns Creek Cabinetry | Snyder | 337110 | Wood | 64 | Participant | A+M | 2025-01-24 | 2025-03-17 | RWS |   |
| R3-02 | Hartleton Millwork Co. | Union | 321918 | Wood | 28 | Participant | A+M | 2025-02-24 | 2025-03-19 | RWS |   |
| R3-03 | Kratzer Run Pallet &amp; Crate | Snyder | 321920 | Wood | 22 | Participant | A | 2024-09-23 | 2024-10-18 | MDS |   |
| R3-04 | Beavertown Snack Foods | Snyder | 311919 | Food | 88 | Participant | A+M | 2024-08-12 | 2024-09-11 | CVH |   |
| R3-05 | Dry Valley Sheet Metal | Union | 332322 | Metal fab | 31 | Participant | A | 2025-02-24 | 2025-03-24 | RWS |   |
| R3-06 | Jacks Mountain Iron Works | Mifflin | 331511 | Foundry | 47 | Participant | A+M | 2024-11-29 | 2025-01-20 | RWS |   |
| R3-07 | Swift Run Molded Products | Snyder | 326199 | Plastics | 52 | Participant | A+M | 2024-12-09 | 2025-01-31 | RWS |   |
| R3-08 | Milroy Hardwoods | Mifflin | 321113 | Wood | 19 | Participant | A | 2024-09-25 | 2024-11-07 | MDS |   |
| R3-09 | Turbot Valley Bakery | Northumberland | 311812 | Food | 73 | Participant | A+M | 2025-02-17 | 2025-03-10 | RWS |   |
| R3-10 | Limestone Ridge Machine | Montour | 332710 | Metal fab | 24 | Participant | A | 2025-01-13 | 2025-02-05 | MDS |   |
| R3-11 | Cocolamus Furniture Makers | Juniata | 337122 | Wood | 41 | Participant | A+M | 2024-08-28 | 2024-09-30 | CVH |   |
| R3-12 | Shikellamy Carton | Northumberland | 322211 | Paper/print | 58 | Participant | A | 2024-11-18 | 2024-12-24 | MDS | Was Shikellamy Box Co. before 2024 |
| R3-13 | Tuscarora Creek Provisions | Juniata | 311612 | Food | 66 | Participant | A+M | 2024-11-26 | 2025-01-10 | MDS |   |
| R3-14 | East Salem Truss &amp; Panel | Juniata | 321918 | Wood | 35 | Participant | A+M | 2024-09-26 | 2024-11-04 | MDS |   |
| R3-15 | Mahantongo Structural Steel | Northumberland | 332312 | Metal fab | 44 | Participant | A | 2024-07-26 | 2024-08-26 | LCSW | Declined all recs. Still reporting. |
| R3-16 | Richfield Kitchens | Juniata | 337110 | Wood | 37 | Participant | A+M | 2024-09-17 | 2024-10-14 | LCSW |   |
| R3-17 | Chillisquaque Film &amp; Bag | Northumberland | 326113 | Plastics | 39 | Participant | A | 2024-10-03 | 2024-11-19 | RWS |   |
| R3-18 | Kishacoquillas Creamery | Mifflin | 311513 | Food | 33 | Participant | A+M | 2024-09-03 | 2024-10-22 | RWS |   |
| R3-19 | Weikert Block &amp; Paver | Union | 327331 | Stone/concrete | 21 | Participant | A+M | 2024-12-19 | 2025-01-10 | RWS |   |
| R3-20 | Montour Finishing | Montour | 332812 | Metal fab | 29 | Participant | A | 2024-08-12 | 2024-09-04 | MDS |   |
| R3-21 | New Berlin Print House | Union | 323111 | Paper/print | 26 | Participant | A | 2024-11-29 | 2025-01-06 | LCSW |   |
| R3-22 | Port Trevorton Casting | Snyder | 331524 | Foundry | 34 | Participant | A+M | 2024-09-30 | 2024-11-04 | RWS |   |
| R3-23 | Laurelton Wood Turning | Union | 321918 | Wood | 17 | Participant | A | 2024-12-06 | 2025-01-30 | MDS | Shared dumpster with next-door tenant until Dec 2023 |
| R3-24 | Paxinos Pickle &amp; Relish | Northumberland | 311421 | Food | 48 | Participant | A | 2024-07-16 | 2024-08-26 | CVH |   |
| R3-25 | Granville Precision Fab | Mifflin | 332710 | Metal fab | 56 | Participant | A | 2024-11-25 | 2024-12-30 | MDS |   |
| R3-26 | Freeburg Closure Co. | Snyder | 326199 | Plastics | 45 | Participant | A+M | 2024-09-30 | 2024-11-04 | MDS |   |
| NC-01 | White Deer Cabinet Shop | Union | 337110 | Wood | 46 | Comparison |   | 2024-07-09 |   | RWS |   |
| NC-02 | Middlecreek Sawmill | Snyder | 321113 | Wood | 20 | Comparison |   | 2024-06-28 |   | CVH |   |
| NC-03 | Reedsville Stair &amp; Rail | Mifflin | 321918 | Wood | 25 | Comparison |   | 2024-04-26 |   | LCSW |   |
| NC-04 | McClure Bedroom Furniture | Snyder | 337122 | Wood | 54 | Comparison |   | 2024-07-22 |   | MDS |   |
| NC-05 | Mount Pleasant Mills Pallet | Snyder | 321920 | Wood | 16 | Comparison |   | 2024-07-23 |   | LCSW |   |
| NC-06 | Allenwood Custom Kitchens | Union | 337110 | Wood | 32 | Comparison |   | 2024-08-22 |   | LCSW |   |
| NC-07 | Thompsontown Moulding | Juniata | 321918 | Wood | 38 | Comparison |   | 2024-07-29 |   | MDS |   |
| NC-08 | Danville Potato Products | Montour | 311919 | Food | 79 | Comparison |   | 2024-05-13 |   | CVH |   |
| NC-09 | Burnham Baking Co. | Mifflin | 311812 | Food | 51 | Comparison |   | 2024-05-20 |   | LCSW |   |
| NC-10 | Dalmatia Meats | Northumberland | 311612 | Food | 42 | Comparison |   | 2024-07-08 |   | CVH |   |
| NC-11 | Mifflintown Poultry Kitchen | Juniata | 311612 | Food | 92 | Comparison |   | 2024-07-08 |   | RWS | Two sites, one hauler account |
| NC-12 | Vicksburg Dairy Foods | Union | 311511 | Food | 36 | Comparison |   | 2024-07-15 |   | RWS |   |
| NC-13 | Winfield Welding &amp; Fab | Union | 332312 | Metal fab | 30 | Comparison |   | 2024-08-09 |   | CVH |   |
| NC-14 | Derry Street Machine | Mifflin | 332710 | Metal fab | 22 | Comparison |   | 2024-05-14 |   | LCSW |   |
| NC-15 | Trevorton Sheet Metal | Northumberland | 332322 | Metal fab | 40 | Comparison |   | 2024-08-19 |   | RWS |   |
| NC-16 | Washingtonville Powder Coat | Montour | 332812 | Metal fab | 27 | Comparison |   | 2024-04-01 |   | CVH |   |
| NC-17 | Selinsgrove Tool &amp; Die | Snyder | 332710 | Metal fab | 48 | Comparison |   | 2024-04-12 |   | CVH |   |
| NC-18 | Yeagertown Gray Iron | Mifflin | 331511 | Foundry | 38 | Comparison |   | 2024-08-26 |   | MDS |   |
| NC-19 | Millmont Injection Molding | Union | 326199 | Plastics | 34 | Comparison |   | 2024-08-20 |   | LCSW | Closed 11/14/2025 |
| NC-20 | Herndon Plastics | Northumberland | 326199 | Plastics | 61 | Comparison |   | 2024-05-15 |   | RWS |   |
| NC-21 | Port Royal Bottle | Juniata | 326160 | Plastics | 43 | Comparison |   | 2024-04-22 |   | MDS |   |
| NC-22 | Sunbury Road Printing | Northumberland | 323111 | Paper/print | 24 | Comparison |   | 2024-05-20 |   | LCSW | Asked about Cohort 4 |
| NC-23 | Kreamer Paper Converting | Snyder | 322220 | Paper/print | 49 | Comparison |   | 2024-04-08 |   | MDS |   |
| NC-24 | Alfarata Cut Stone | Mifflin | 327991 | Stone/concrete | 18 | Comparison |   | 2024-08-12 |   | MDS |   |

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| Service tier | A | Assessment: on-site waste assessment, written recommendations, follow-up visits |
| Service tier | A+M | Assessment + Match: everything in A, plus a brokered by-product match with a receiver |
| Group | Participant | Enrolled in Cohort 3 (ID starts R3) |
| Group | Comparison | Asked about the program in 2024, did not enroll, signed the data-sharing agreement (ID starts NC) |
| Hauler | CVH | Central Valley Hauling |
| Hauler | MDS | Mid-Penn Disposal Services |
| Hauler | RWS | Ridge Waste Services |
| Hauler | LCSW | Lower Creek Sanitation &amp; Waste |
| Weight basis | S | Landfill or transfer station scale ticket |
| Weight basis | V | Container volume converted to tons by the hauler |

## RRP\_C3\_monthly\_disposal\_FY24-FY26.csv

[Open the file](inputs/RRP_C3_monthly_disposal_FY24-FY26.csv) · CSV table, 65 KB

| facility\_id | month | fiscal\_year | landfill\_tons | production\_hours | hauler | weight\_basis | remark |
|---|---|---|---|---|---|---|---|
| R3-01 | 2023-07 | FY24 | 52.48 | 9252 | RWS | S |   |
| R3-01 | 2023-08 | FY24 | 61.64 | 11790 | RWS | S |   |
| R3-01 | 2023-09 | FY24 | 53.86 | 9544 | RWS | S |   |
| R3-01 | 2023-10 | FY24 | 56.55 | 10824 | RWS | S |   |
| R3-01 | 2023-11 | FY24 | 46.79 | 9366 | RWS | S |   |
| R3-01 | 2023-12 | FY24 | 37.75 | 8890 | RWS | S |   |
| R3-01 | 2024-01 | FY24 | 41.43 | 10398 | RWS | S |   |
| R3-01 | 2024-02 | FY24 | 38.98 | 9594 | RWS | S |   |
| R3-01 | 2024-03 | FY24 | 44.0 | 9926 | RWS | S |   |
| R3-01 | 2024-04 | FY24 | 56.16 | 10543 | RWS | S |   |
| R3-01 | 2024-05 | FY24 | 41.94 | 10334 | RWS | S |   |
| R3-01 | 2024-06 | FY24 | 49.71 | 9242 | RWS | S |   |
| R3-01 | 2024-07 | FY25 | 46.02 | 10126 | RWS | S |   |
| R3-01 | 2024-08 | FY25 | 47.81 | 10107 | RWS | S |   |
| R3-01 | 2024-09 | FY25 | 51.87 | 9044 | RWS | S |   |
| R3-01 | 2024-10 | FY25 | 50.87 | 10359 | RWS | S |   |
| R3-01 | 2024-11 | FY25 | 40.56 | 9042 | RWS | S |   |
| R3-01 | 2024-12 | FY25 | 41.38 | 8701 | RWS | S |   |
| R3-01 | 2025-01 | FY25 | 41.36 | 10096 | RWS | S |   |
| R3-01 | 2025-02 | FY25 | 50.43 | 9145 | RWS | S |   |
| R3-01 | 2025-03 | FY25 | 48.22 | 9021 | RWS | S |   |
| R3-01 | 2025-04 | FY25 | 46.53 | 9992 | RWS | S |   |
| R3-01 | 2025-05 | FY25 | 56.23 | 10121 | RWS | S |   |
| R3-01 | 2025-06 | FY25 | 41.08 | 9024 | RWS | S |   |
| R3-01 | 2025-07 | FY26 | 37.77 | 9797 | RWS | S |   |
| R3-01 | 2025-08 | FY26 | 34.17 | 9564 | RWS | S |   |
| R3-01 | 2025-09 | FY26 | 38.89 | 9519 | RWS | S |   |
| R3-01 | 2025-10 | FY26 | 34.11 | 9905 | RWS | S |   |
| R3-01 | 2025-11 | FY26 | 25.78 | 7777 | RWS | S |   |
| R3-01 | 2025-12 | FY26 | 25.25 | 8383 | RWS | S |   |
| R3-01 | 2026-01 | FY26 | 32.11 | 9082 | RWS | S |   |
| R3-01 | 2026-02 | FY26 | 25.3 | 9019 | RWS | S |   |
| R3-01 | 2026-03 | FY26 | 32.95 | 9234 | RWS | S |   |
| R3-01 | 2026-04 | FY26 | 28.55 | 8797 | RWS | S |   |
| R3-01 | 2026-05 | FY26 | 34.19 | 8531 | RWS | S |   |
| R3-01 | 2026-06 | FY26 | 32.66 | 9601 | RWS | S |   |
| R3-02 | 2023-07 | FY24 | 28.04 | 4245 | RWS | S |   |
| R3-02 | 2023-08 | FY24 | 28.47 | 4901 | RWS | S |   |
| R3-02 | 2023-09 | FY24 | 26.57 | 4280 | RWS | S |   |
| R3-02 | 2023-10 | FY24 | 34.56 | 4891 | RWS | S |   |
| R3-02 | 2023-11 | FY24 | 30.87 | 4258 | RWS | S |   |
| R3-02 | 2023-12 | FY24 | 29.6 | 3781 | RWS | S |   |
| R3-02 | 2024-01 | FY24 | 36.01 | 4666 | RWS | S |   |
| R3-02 | 2024-02 | FY24 | 32.96 | 4244 | RWS | S |   |
| R3-02 | 2024-03 | FY24 | 25.45 | 4172 | RWS | S |   |
| R3-02 | 2024-04 | FY24 | 31.83 | 4585 | RWS | S |   |
| R3-02 | 2024-05 | FY24 | 45.15 | 4651 | RWS | S |   |
| R3-02 | 2024-06 | FY24 | 28.23 | 4072 | RWS | S |   |
| R3-02 | 2024-07 | FY25 | 34.65 | 4530 | RWS | S |   |
| R3-02 | 2024-08 | FY25 | 31.71 | 4564 | RWS | S |   |
| R3-02 | 2024-09 | FY25 | 31.89 | 4267 | RWS | S |   |
| R3-02 | 2024-10 | FY25 | 32.5 | 4605 | RWS | S |   |
| R3-02 | 2024-11 | FY25 | 25.59 | 3943 | RWS | S |   |
| R3-02 | 2024-12 | FY25 | 27.22 | 3965 | RWS | S |   |
| R3-02 | 2025-01 | FY25 | 37.55 | 4693 | RWS | S |   |
| R3-02 | 2025-02 | FY25 | 31.31 | 4129 | RWS | S |   |
| R3-02 | 2025-03 | FY25 | 28.47 | 4294 | RWS | S |   |
| R3-02 | 2025-04 | FY25 | 37.37 | 4328 | RWS | S |   |
| R3-02 | 2025-05 | FY25 | 35.78 | 3972 | RWS | S |   |

… (1,734 more rows in the original file)

## RRP\_C3\_program\_costs.xlsx

[Open the file](inputs/RRP_C3_program_costs.xlsx) · Excel workbook, 7 KB

**Sheet: Cohort 3 costs**

| Residuals Reuse Program, Cohort 3: costs by quarter |   |   |   |   |
|---|---|---|---|---|
| Class 24-117. All funding sources. FY26 Q4 closed 07/10/2026. |   |   |   |   |
| Period | Acct | Category | Tier | Amount |
| FY25 Q1 | 5110 | Assessment labor | A | 4226.14 |
| FY25 Q1 | 5110 | Assessment labor | A+M | 5653.52 |
| FY25 Q1 | 5120 | Match brokerage labor | A+M | 2160.85 |
| FY25 Q1 | 5410 | Mileage and travel | Shared | 860.98 |
| FY25 Q1 | 5510 | Outreach and enrollment | Shared | 8160.09 |
| FY25 Q1 | 5610 | Program management | Shared | 6320.32 |
| FY25 Q1 | 5710 | Evaluation and data collection | Evaluation | 1887.38 |
| FY25 Q2 | 5110 | Assessment labor | A | 7544.87 |
| FY25 Q2 | 5110 | Assessment labor | A+M | 8622.82 |
| FY25 Q2 | 5120 | Match brokerage labor | A+M | 9576.97 |
| FY25 Q2 | 5240 | Lab characterization of by-products | A+M | 6245.64 |
| FY25 Q2 | 5310 | Equipment mini-grants | A | 4000 |
| FY25 Q2 | 5310 | Equipment mini-grants | A+M | 12000 |
| FY25 Q2 | 5410 | Mileage and travel | Shared | 1603.25 |
| FY25 Q2 | 5510 | Outreach and enrollment | Shared | 2655.92 |
| FY25 Q2 | 5610 | Program management | Shared | 6408.91 |
| FY25 Q2 | 5710 | Evaluation and data collection | Evaluation | 1964.68 |
| FY25 Q3 | 5110 | Assessment labor | A | 8237.8 |
| FY25 Q3 | 5110 | Assessment labor | A+M | 10379.1 |
| FY25 Q3 | 5120 | Match brokerage labor | A+M | 11479.7 |
| FY25 Q3 | 5130 | Follow-up visits | A | 939.2 |
| FY25 Q3 | 5130 | Follow-up visits | A+M | 1185.49 |
| FY25 Q3 | 5240 | Lab characterization of by-products | A+M | 7847.04 |
| FY25 Q3 | 5310 | Equipment mini-grants | A | 11500 |
| FY25 Q3 | 5310 | Equipment mini-grants | A+M | 31000 |
| FY25 Q3 | 5410 | Mileage and travel | Shared | 1600.7 |
| FY25 Q3 | 5510 | Outreach and enrollment | Shared | 915.59 |
| FY25 Q3 | 5610 | Program management | Shared | 6713.72 |
| FY25 Q3 | 5710 | Evaluation and data collection | Evaluation | 1633.17 |
| FY25 Q4 | 5110 | Assessment labor | A | 2906.39 |
| FY25 Q4 | 5110 | Assessment labor | A+M | 3471.03 |
| FY25 Q4 | 5120 | Match brokerage labor | A+M | 12593.7 |
| FY25 Q4 | 5130 | Follow-up visits | A | 1664.04 |
| FY25 Q4 | 5130 | Follow-up visits | A+M | 2352.53 |
| FY25 Q4 | 5240 | Lab characterization of by-products | A+M | 3332.42 |
| FY25 Q4 | 5310 | Equipment mini-grants | A | 9000 |
| FY25 Q4 | 5310 | Equipment mini-grants | A+M | 27500 |
| FY25 Q4 | 5410 | Mileage and travel | Shared | 1136.74 |
| FY25 Q4 | 5610 | Program management | Shared | 6514.59 |
| FY25 Q4 | 5710 | Evaluation and data collection | Evaluation | 1764.23 |
| FY26 Q1 | 5120 | Match brokerage labor | A+M | 6215.21 |
| FY26 Q1 | 5130 | Follow-up visits | A | 1486.37 |
| FY26 Q1 | 5130 | Follow-up visits | A+M | 2436.65 |
| FY26 Q1 | 5240 | Lab characterization of by-products | A+M | 1147.09 |
| FY26 Q1 | 5310 | Equipment mini-grants | A | 3500 |
| FY26 Q1 | 5310 | Equipment mini-grants | A+M | 8000 |
| FY26 Q1 | 5410 | Mileage and travel | Shared | 680.56 |
| FY26 Q1 | 5610 | Program management | Shared | 5702.5 |
| FY26 Q1 | 5710 | Evaluation and data collection | Evaluation | 2330.47 |
| FY26 Q2 | 5120 | Match brokerage labor | A+M | 2813.04 |
| FY26 Q2 | 5130 | Follow-up visits | A | 1116.71 |
| FY26 Q2 | 5130 | Follow-up visits | A+M | 1853.94 |
| FY26 Q2 | 5410 | Mileage and travel | Shared | 600.56 |
| FY26 Q2 | 5610 | Program management | Shared | 5378.71 |
| FY26 Q2 | 5710 | Evaluation and data collection | Evaluation | 2591.28 |
| FY26 Q3 | 5120 | Match brokerage labor | A+M | 1968.74 |
| FY26 Q3 | 5130 | Follow-up visits | A | 781.12 |

… (11 more rows in the original file)

## RRP\_C3\_recommendations\_log.xlsx

[Open the file](inputs/RRP_C3_recommendations_log.xlsx) · Excel workbook, 10 KB

**Sheet: Log**

| Rec no. | Facility ID | Report date | Recommendation | Waste stream | Type | Receiver | Est. tons/yr kept out of landfill | Status | Date implemented |
|---|---|---|---|---|---|---|---|---|---|
| R3-01-1 | R3-01 | 2025-03-31 | Hardwood offcuts to pellet feedstock | Wood offcuts | Match | Juniata Pellet Fuel | 215 | Implemented | 2025-07-18 |
| R3-01-2 | R3-01 | 2025-03-31 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 25 | Implemented | 2025-05-28 |
| R3-02-1 | R3-02 | 2025-04-02 | Hardwood offcuts to pellet feedstock | Wood offcuts | Match | Juniata Pellet Fuel | 155 | Implemented | 2025-06-23 |
| R3-02-2 | R3-02 | 2025-04-02 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 25 | Implemented | 2025-06-18 |
| R3-02-3 | R3-02 | 2025-04-02 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 12 | Implemented | 2025-06-02 |
| R3-03-1 | R3-03 | 2024-11-08 | Bale corrugated from hardware deliveries | OCC | Reduce/segregate |   | 18 | Implemented | 2024-12-16 |
| R3-03-2 | R3-03 | 2024-11-08 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 33 | Implemented | 2024-12-02 |
| R3-03-3 | R3-03 | 2024-11-08 | Re-nest panel cut lists to cut offcuts | Panel trim | Reduce/segregate |   | 33 | Implemented | 2025-11-10 |
| R3-04-1 | R3-04 | 2024-09-30 | Process organics to farm digester | Organics | Match | Stony Lane Farm Digester | 215 | Implemented | 2024-12-30 |
| R3-04-2 | R3-04 | 2024-09-30 | Bale corrugated at receiving dock | OCC | Reduce/segregate |   | 34 | Implemented | 2024-12-02 |
| R3-04-3 | R3-04 | 2024-09-30 | Switch ingredient bags to returnable totes | Bags/packaging | Reduce/segregate |   | 35 | Implemented | 2025-10-30 |
| R3-05-1 | R3-05 | 2025-04-08 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 8 | Implemented | 2025-05-26 |
| R3-05-2 | R3-05 | 2025-04-08 | Return steel banding and dunnage to supplier | Dunnage | Reduce/segregate |   | 13 | Implemented | 2025-05-26 |
| R3-06-1 | R3-06 | 2025-02-04 | Spent sand to block plant aggregate | Spent sand | Match | Kelly Crossroads Block | 410 | Implemented | 2025-03-17 |
| R3-06-2 | R3-06 | 2025-02-04 | Separate core butts from general trash | Core sand | Reduce/segregate |   | 53 | Implemented | 2025-04-14 |
| R3-06-3 | R3-06 | 2025-02-04 | Tune sand reclaim to cut new sand additions | Spent sand | Reduce/segregate |   | 70 | Declined |   |
| R3-07-1 | R3-07 | 2025-02-14 | Purge and off-color scrap to regrinder | Plastic purge | Match | Northern Tier Regrind | 105 | Implemented | 2025-04-21 |
| R3-07-2 | R3-07 | 2025-02-14 | Gaylord reuse loop with customers | OCC | Reduce/segregate |   | 16 | Declined |   |
| R3-07-3 | R3-07 | 2025-02-14 | Schedule color changes light to dark | Purge | Reduce/segregate |   | 14 | Implemented | 2025-10-27 |
| R3-08-1 | R3-08 | 2024-11-26 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 13 | Declined |   |
| R3-08-2 | R3-08 | 2024-11-26 | Bale corrugated from hardware deliveries | OCC | Reduce/segregate |   | 17 | Implemented | 2025-01-21 |
| R3-08-3 | R3-08 | 2024-11-26 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 22 | Implemented | 2025-01-29 |
| R3-09-1 | R3-09 | 2025-03-31 | Process organics to farm digester | Organics | Match | Stony Lane Farm Digester | 255 | Implemented | 2025-06-16 |
| R3-09-2 | R3-09 | 2025-03-31 | Switch ingredient bags to returnable totes | Bags/packaging | Reduce/segregate |   | 51 | Declined |   |
| R3-09-3 | R3-09 | 2025-03-31 | Bale corrugated at receiving dock | OCC | Reduce/segregate |   | 32 | In progress |   |
| R3-10-1 | R3-10 | 2025-03-03 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 8 | Declined |   |
| R3-10-2 | R3-10 | 2025-03-03 | Evaporate rinse sludge water before haul-off | Sludge | Reduce/segregate |   | 6 | Implemented | 2025-04-25 |
| R3-11-1 | R3-11 | 2024-10-18 | Hardwood offcuts to pellet feedstock | Wood offcuts | Match | Juniata Pellet Fuel | 180 | Implemented | 2025-01-29 |
| R3-11-2 | R3-11 | 2024-10-18 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 12 | In progress |   |
| R3-12-1 | R3-12 | 2025-01-08 | Segregate core stock and trim by grade | Trim | Reduce/segregate |   | 36 | Declined |   |
| R3-12-2 | R3-12 | 2025-01-08 | Returnable cores with mill | Cores | Reduce/segregate |   | 32 | Implemented | 2025-02-11 |
| R3-12-3 | R3-12 | 2025-01-08 | Make-ready waste tracking by press | Make-ready | Reduce/segregate |   | 28 | Implemented | 2025-03-31 |
| R3-12-4 | R3-12 | 2025-01-08 | Bale film wrap | Film | Reduce/segregate |   | 31 | Implemented | 2025-03-04 |
| R3-13-1 | R3-13 | 2025-01-29 | Process organics to farm digester | Organics | Match | Stony Lane Farm Digester | 380 | Implemented | 2025-03-11 |
| R3-13-2 | R3-13 | 2025-01-29 | Switch ingredient bags to returnable totes | Bags/packaging | Reduce/segregate |   | 46 | Implemented | 2025-02-20 |
| R3-13-3 | R3-13 | 2025-01-29 | Dewater sludge before haul-off | Sludge | Reduce/segregate |   | 31 | In progress |   |
| R3-14-1 | R3-14 | 2024-11-20 | Clean sawdust and shavings to poultry bedding | Sawdust/shavings | Match | Shade Gap Bedding Supply | 135 | Implemented | 2025-01-20 |
| R3-14-2 | R3-14 | 2024-11-20 | Re-nest panel cut lists to cut offcuts | Panel trim | Reduce/segregate |   | 14 | Deferred |   |
| R3-14-3 | R3-14 | 2024-11-20 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 19 | Implemented | 2025-01-21 |
| R3-15-1 | R3-15 | 2024-09-09 | Return steel banding and dunnage to supplier | Dunnage | Reduce/segregate |   | 18 | Declined |   |
| R3-15-2 | R3-15 | 2024-09-09 | Segregate OCC and film from shop trash | OCC/film | Reduce/segregate |   | 18 | Declined |   |
| R3-16-1 | R3-16 | 2024-10-31 | Clean sawdust and shavings to poultry bedding | Sawdust/shavings | Match | Shade Gap Bedding Supply | 40 | Implemented | 2024-12-16 |
| R3-16-2 | R3-16 | 2024-10-31 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 22 | Implemented | 2025-08-25 |
| R3-17-1 | R3-17 | 2024-12-09 | Regrind runners in-house at the press | Runners | Reduce/segregate |   | 18 | Implemented | 2025-01-09 |
| R3-17-2 | R3-17 | 2024-12-09 | Segregate film from mixed trash | Film | Reduce/segregate |   | 35 | Implemented | 2025-01-13 |
| R3-18-1 | R3-18 | 2024-11-11 | Process organics to farm digester | Organics | Match | Stony Lane Farm Digester | 170 | Implemented | 2024-12-18 |
| R3-18-2 | R3-18 | 2024-11-11 | Meter ingredient dumps at changeover | Organics | Reduce/segregate |   | 29 | Implemented | 2025-01-30 |
| R3-18-3 | R3-18 | 2024-11-11 | Dewater sludge before haul-off | Sludge | Reduce/segregate |   | 20 | Declined |   |
| R3-19-1 | R3-19 | 2025-01-29 | Cull block crushed to road base | Cull block | Match | Union Stone &amp; Aggregate | 225 | Implemented | 2025-03-11 |
| R3-19-2 | R3-19 | 2025-01-29 | Reclaim wash-out fines into mix | Fines | Reduce/segregate |   | 18 | Implemented | 2025-11-14 |
| R3-20-1 | R3-20 | 2024-09-19 | Screen and reuse blast media | Spent media | Reduce/segregate |   | 8 | Implemented | 2024-12-17 |
| R3-20-2 | R3-20 | 2024-09-19 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 15 | Declined |   |
| R3-20-3 | R3-20 | 2024-09-19 | Evaporate rinse sludge water before haul-off | Sludge | Reduce/segregate |   | 10 | Implemented | 2025-08-18 |
| R3-20-4 | R3-20 | 2024-09-19 | Return steel banding and dunnage to supplier | Dunnage | Reduce/segregate |   | 19 | Implemented | 2024-12-02 |
| R3-21-1 | R3-21 | 2025-01-20 | Make-ready waste tracking by press | Make-ready | Reduce/segregate |   | 14 | Implemented | 2025-03-17 |
| R3-21-2 | R3-21 | 2025-01-20 | Returnable cores with mill | Cores | Reduce/segregate |   | 10 | In progress |   |
| R3-21-3 | R3-21 | 2025-01-20 | Segregate core stock and trim by grade | Trim | Reduce/segregate |   | 7 | Implemented | 2025-03-03 |
| R3-21-4 | R3-21 | 2025-01-20 | Bale film wrap | Film | Reduce/segregate |   | 7 | Deferred |   |
| R3-22-1 | R3-22 | 2024-11-22 | Spent green sand to flowable fill | Spent sand | Match | Susquehanna Ready-Mix | 280 | Implemented | 2025-02-04 |

… (14 more rows in the original file)

**Sheet: Totals by status**

| Status | Recommendations | Est. tons/yr |
|---|---|---|
| Implemented | 49 | 3594 |
| In progress | 8 | 137 |
| Deferred | 2 | 21 |
| Declined | 14 | 393 |
| All | 73 | 4145 |
