# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BSRF\_Round4\_Attachment\_C\_Economic\_Analysis.pdf

[Open the file](inputs/BSRF_Round4_Attachment_C_Economic_Analysis.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
BSRF Round 4, Attachment C
Page C-1
Bay Shoreline Resilience Fund
Local Drainage Grants, Round 4 (2026)
Attachment C: Economic Analysis Guidelines
Issued January 12, 2026. Questions to Rosemary Chapman, Program Officer,
rchapman@bayshorelinefund.org.
C-1. Purpose
Every application for construction money must show that the project is worth more than it costs, and that the
alternative chosen is a sound choice among those studied. This attachment sets common rules so that
applications can be compared. A project needs a benefit-cost ratio (BCR) of at least 1.0 at the base discount rate
to be eligible.
C-2. Analysis period, price level and discounting
a. Base year is 2026 (year 0). State all results as 2026 present values in 2026 dollars. Do not add future
inflation.
b. Count 50 years of benefits, O&M and periodic costs, starting with the first full year in service. Take no
salvage value at the end.
c. The base discount rate is 3 percent real. Treat each year's costs and benefits as falling at the end of that
calendar year.
d. Bring costs and values from earlier years to 2026 with the factors in Table C-1. Use the same table for
construction, building values, O&M and response costs.
Table C-1. Multiply by this factor to get 2026 dollars
Year
2014
2015
2016
2017
2018
2019
2020
2021
2022
2023
2024
2025
2026
Factor
1.490
1.450
1.410
1.360
1.310
1.270
1.240
1.180
1.110
1.080
1.055
1.030
1.000
C-3. Benefits that may be counted
Category
How to value it
Building and contents damage
avoided
Depreciated replacement value and a published or locally adopted depth-damage
curve, applied building by building to the modeled peak water surface. Count no
damage to a building in an event whose water surface is at or below its lowest
adjacent grade, even where the curve shows damage below the first floor.
Road closure avoided
Vehicles delayed = daily traffic x hours closed / 24. Use $37.20 per vehicle-hour of
delay and $0.74 per extra vehicle-mile (both 2026 dollars, occupancy already
included).
Emergency response and cleanup
avoided
Local cost records. Do not count routine maintenance here.
Other effects, such as water quality, recreation, lost business income and public safety, may be described in
words. They may not be added to the BCR. Assume no growth in property values, traffic or storm intensity.
C-4. Expected annual damage
a. Work out losses with and without the project for each modeled storm. The yearly chance of a storm is 1
divided by its return period.

--- page 2 of 2 ---
BSRF Round 4, Attachment C
Page C-2
b. Integrate the loss-probability curve by the trapezoid method across the modeled storms. At the frequent end,
run a straight line from the most frequent modeled storm to zero loss at an annual chance of 1.0. At the rare
end, hold the loss of the rarest modeled storm constant down to an annual chance of zero.
c. Annual benefit is expected annual loss without the project minus expected annual loss with it. Losses that
remain with the project in place must be shown.
C-5. Costs
Include design, permitting, land, construction with contingency and construction management, in the years they
will be spent. Include periodic replacements. Count the change in annual O&M from the no-project case on the
cost side, as an addition or a reduction. BCR is present value of benefits divided by present value of net costs.
C-6. Comparing alternatives
Report BCR and net benefits for each alternative. Where there is more than one, put them in order of cost and
report the incremental BCR of each step up. The Fund expects the alternative with the greatest net benefits. A
sponsor may put forward a different one if it explains why.
C-7. Sensitivity
Repeat the results for each of these, one at a time: (1) discount rate of 7 percent; (2) capital cost up 25 percent;
(3) benefits down 25 percent. Say whether the choice of alternative changes.
C-8. What to submit
(1) A memorandum of no more than four pages, with tables of losses by storm, expected annual loss, present
value of costs, BCR and net benefits, incremental results and sensitivity. (2) The working spreadsheet with
formulas intact, so that a reviewer can change the discount rate and other inputs and follow the result. Round
dollars in the memorandum to the nearest thousand and ratios to two decimals.
```

## Depth\_Damage\_Curves.xlsx

[Open the file](inputs/Depth_Damage_Curves.xlsx) · Excel workbook, 8 KB

**Sheet: Curves**

| Depth-damage curves for Larkin Landing |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Depth in feet relative to first floor. Damage in percent. Interpolate between points. |   |   |   |   |   |   |   |   |   |   |   |
| Occ. code | Description | Component | Percent of | -2 | -1 | 0 | 1 | 2 | 3 | 4 | Source |
| R1 | Single family, one story, no basement | Structure | structure value | 0 | 2.5 | 13.4 | 23.3 | 32.1 | 40.1 | 47.1 | USACE EGM 04-01 |
| R1 | Single family, one story, no basement | Contents | structure value | 0 | 2.4 | 8.1 | 13.3 | 17.9 | 22 | 25.7 | USACE EGM 04-01 |
| R2 | Single family, two or more stories, no basement | Structure | structure value | 0 | 3 | 9.3 | 15.2 | 20.9 | 26.3 | 31.4 | USACE EGM 04-01 |
| R2 | Single family, two or more stories, no basement | Contents | structure value | 0 | 1 | 5 | 8.7 | 12.2 | 15.5 | 18.5 | USACE EGM 04-01 |
| MF | Multi-family, two stories | Structure | structure value | 0 | 0 | 6 | 12.5 | 17.5 | 22 | 26 | 2019 MDP App. D |
| MF | Multi-family, two stories | Contents | structure value | 0 | 0 | 3.5 | 7.5 | 11 | 14 | 16.5 | 2019 MDP App. D |
| RET | Retail / service, one story | Structure | structure value | 0 | 0 | 5 | 14 | 21.5 | 28 | 33.5 | 2019 MDP App. D |
| RET | Retail / service, one story | Contents | contents value | 0 | 0 | 4 | 31 | 48 | 61 | 71 | 2019 MDP App. D |
| REST | Restaurant / bar, one story | Structure | structure value | 0 | 0 | 6 | 16 | 24 | 31 | 37 | 2019 MDP App. D |
| REST | Restaurant / bar, one story | Contents | contents value | 0 | 0 | 7 | 36 | 54 | 67 | 76 | 2019 MDP App. D |
| WHS | Warehouse / light industrial | Structure | structure value | 0 | 0 | 3 | 9.5 | 15 | 20 | 24.5 | 2019 MDP App. D |
| WHS | Warehouse / light industrial | Contents | contents value | 0 | 0 | 3 | 21 | 35 | 47 | 57 | 2019 MDP App. D |
| PUB | Public / office, one story | Structure | structure value | 0 | 0 | 5 | 13 | 20 | 26 | 31 | 2019 MDP App. D |
| PUB | Public / office, one story | Contents | contents value | 0 | 0 | 3 | 24 | 39 | 51 | 60 | 2019 MDP App. D |
| Contents value as a ratio of depreciated structure value (non-residential) |   |   |   |   |   |   |   |   |   |   |   |
| Occ. code | Ratio |   |   |   |   |   |   |   |   |   |   |
| RET | 0.85 |   |   |   |   |   |   |   |   |   |   |
| REST | 0.7 |   |   |   |   |   |   |   |   |   |   |
| WHS | 1.1 |   |   |   |   |   |   |   |   |   |   |
| PUB | 0.55 |   |   |   |   |   |   |   |   |   |   |
| R1, R2 and MF contents curves already give contents damage as a percent of structure value, so no contents ratio is used with them. |   |   |   |   |   |   |   |   |   |   |   |
| MF and non-residential curves are from Appendix D of the 2019 Master Drainage Plan. |   |   |   |   |   |   |   |   |   |   |   |
| Below the lowest depth shown, damage is zero. |   |   |   |   |   |   |   |   |   |   |   |

## LSDD\_Storm\_Log\_2014-2024.xlsx

[Open the file](inputs/LSDD_Storm_Log_2014-2024.xlsx) · Excel workbook, 7 KB

**Sheet: Storm log**

| LSDD storm response log - Larkin Landing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Kept by the field crew. Cost = OT, rental pumps, sandbags, debris haul, in dollars of the year. |   |   |   |   |   |   |
| Storm date | Peak 24-hr rain (in) | Approx. return period | Main St closed (hrs) | Bldgs with water over floor | District cost | Crew remarks |
| 2014-12-11 | 4.6 | 10-yr | 10.5 | 10 | 14070 | Main closed from 9 am. Restaurants worst. |
| 2017-02-07 | 3.9 | 5-yr | 7 | 2 | 3930 |   |
| 2019-02-26 | 3.7 | 4-yr | 5.5 | 1 | 3040 | Outfall flap gate stuck w/ debris, cleared by hand |
| 2021-10-24 | 4.8 | 10 to 15-yr | 12.5 | 15 | 23920 | First storm of season, inlets full of leaves |
| 2022-12-31 | 5.5 | 25-yr | 19 | 26 | 47270 | High water marks painted at 12 locations. Bldg count from door to door 1/3 |
| 2023-01-09 | 3.8 | 5-yr | 6 | 2 | 5100 | Ground still saturated |
| 2024-02-04 | 3.3 | 3-yr | 3.5 | 0 | 1280 | Wind, power out 14 hrs |
| 2024-11-22 | 2.9 | 2-yr | 2 | 0 | 600 |   |

## LSDD\_Structure\_Inventory\_2024.xlsx

[Open the file](inputs/LSDD_Structure_Inventory_2024.xlsx) · Excel workbook, 13 KB

**Sheet: Inventory**

| Larkin Slough Drainage District - Structure Inventory, Larkin Landing |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Compiled Aug-Sep 2024 for the drainage model update. Elevations ft NAVD88. Unit costs in 2024 dollars. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | APN | Address | Ponding area | Occ. code | Stories | Bldg area (sf) | Year built | Lowest adj. grade (ft) | First floor elev. (ft) | FFE source | Repl. cost (\$/sf) | Depreciation (%) | Notes |
| S-01 | 031-042-03 | 112 Main St | PA-1 | WHS | 1 | 7200 | 1964 | 9.3 | 9.5 | Survey 8/2024 | 175 | 20 | Remodeled 2021 |
| S-02 | 031-042-04 | 118 Main St | PA-1 | RET | 1 | 3100 | 1951 | 9.6 | 10 | Survey 8/2024 | 310 | 40 |   |
| S-03 | 031-042-06 | 121 Main St | PA-1 | REST | 1 | 2650 | 1948 | 9.9 | 10.2 | Survey 8/2024 | 380 | 40 |   |
| S-04 | 031-042-08 | 126 Main St | PA-1 | RET | 1 | 2400 | 1951 | 9.3 | 9.8 | Elev. cert. | 310 | 40 |   |
| S-05 | 031-042-09 | 129 Main St | PA-1 | RET | 1 | 3850 | 1972 | 9.4 | 9.7 | Survey 8/2024 | 310 | 30 |   |
| S-06 | 031-042-10 | 134 Main St | PA-1 | REST | 1 | 1900 | 1939 | 9.5 | 9.8 | Elev. cert. | 380 | 45 |   |
| S-07 | 031-042-11 | 137 Main St | PA-1 | RET | 1 | 2750 | 1958 | 9.6 | 10.2 | Survey 8/2024 | 300 | 35 |   |
| S-08 | 031-042-12 | 142 Main St | PA-1 | PUB | 1 | 3300 | 1967 | 9.3 | 9.9 | Survey 8/2024 | 440 | 15 | Fire station / community room; Remodeled 2012 |
| S-09 | 031-042-13 | 145 Main St | PA-1 | RET | 1 | 4200 | 1981 | 9.6 | 10 | Elev. cert. | 310 | 25 |   |
| S-10 | 031-042-14 | 150 Main St | PA-1 | MF | 2 | 5600 | 1974 | 9.5 | 10 | Survey 8/2024 | 395 | 30 | 6 units |
| S-11 | 031-042-16 | 153 Main St | PA-1 | RET | 1 | 2250 | 1946 | 9.5 | 10 | Survey 8/2024 | 310 | 45 |   |
| S-12 | 031-042-17 | 202 Main St | PA-2 | RET | 1 | 2900 | 1955 | 10.3 | 10.5 | Survey 8/2024 | 320 | 40 |   |
| S-13 | 031-042-18 | 205 Main St | PA-2 | REST | 1 | 2300 | 1962 | 10.4 | 10.9 | Elev. cert. | 400 | 35 |   |
| S-14 | 031-042-19 | 209 Main St | PA-2 | RET | 1 | 3400 | 1949 | 10.2 | 10.7 | Survey 8/2024 | 310 | 40 |   |
| S-15 | 031-042-21 | 214 Main St | PA-2 | WHS | 1 | 5400 | 1936 | 10.2 | 10.4 | Survey 8/2024 | 185 | 45 | Old feed store |
| S-16 | 031-042-23 | 217 Main St | PA-2 | RET | 1 | 2150 | 1953 | 10.6 | 11.1 | Survey 8/2024 | 320 | 25 | Remodeled 2021 |
| S-17 | 031-042-24 | 222 Main St | PA-2 | PUB | 1 | 4100 | 1988 | 10.2 | 11.2 | Survey 8/2024 | 450 | 20 | Library branch and post office |
| S-18 | 031-042-25 | 226 Main St | PA-2 | MF | 2 | 6200 | 1969 | 10.4 | 10.9 | Elev. cert. | 395 | 30 | 7 units |
| S-19 | 031-042-26 | 231 Main St | PA-2 | WHS | 1 | 6100 | 1978 | 10.2 | 10.4 | Survey 8/2024 | 185 | 25 |   |
| S-20 | 031-055-03 | 11 Willow St | PA-2 | R1 | 1 | 1180 | 1947 | 10.3 | 12.1 | Survey 8/2024 | 385 | 40 |   |
| S-21 | 031-055-04 | 14 Willow St | PA-2 | R1 | 1 | 1240 | 1947 | 10.2 | 11.4 | Survey 8/2024 | 385 | 40 |   |
| S-22 | 031-055-06 | 17 Willow St | PA-2 | R2 | 2 | 1760 | 1962 | 10.6 | 11.4 | Survey 8/2024 | 390 | 35 |   |
| S-23 | 031-048-03 | 22 Egret Ct | PA-3 | R1 | 1 | 1120 | 1954 | 9.9 | 11.7 | Survey 8/2024 | 405 | 40 |   |
| S-24 | 031-048-05 | 25 Egret Ct | PA-3 | R1 | 1 | 1120 | 1954 | 10.3 | 11.3 | Survey 8/2024 | 395 | 40 |   |
| S-25 | 031-048-06 | 28 Egret Ct | PA-3 | R1 | 1 | 1280 | 1954 | 9.8 | 11.4 | Survey 8/2024 | 405 | 25 | Remodeled 2018 |
| S-26 | 031-048-08 | 31 Egret Ct | PA-3 | R1 | 1 | 1340 | 1955 | 9.9 | 10.9 | Survey 8/2024 | 395 | 40 |   |
| S-27 | 031-048-10 | 34 Egret Ct | PA-3 | R2 | 2 | 1820 | 1955 | 9.8 | 10.7 | Survey 8/2024 | 380 | 40 |   |
| S-28 | 031-048-12 | 37 Egret Ct | PA-3 | R1 | 1 | 1120 | 1954 | 10.2 | 11.8 | Survey 8/2024 | 405 | 40 |   |
| S-29 | 031-048-13 | 41 Egret Ct | PA-3 | R1 | 1 | 1390 | 1955 | 9.8 | 11.2 | Elev. cert. | 395 | 40 |   |
| S-30 | 031-048-14 | 44 Egret Ct | PA-3 | R1 | 1 | 1210 | 1956 | 10.1 | 11.1 | Elev. cert. | 395 | 35 |   |
| S-31 | 031-048-15 | 47 Egret Ct | PA-3 | R2 | 2 | 1960 | 1998 | 10.1 | 11.4 | Survey 8/2024 | 380 | 15 |   |
| S-32 | 031-048-17 | 50 Egret Ct | PA-3 | R1 | 1 | 1280 | 1956 | 10.1 | 11.9 | Survey 8/2024 | 395 | 35 |   |
| S-33 | 031-048-18 | 53 Egret Ct | PA-3 | R1 | 1 | 1120 | 1956 | 10.3 | 12.1 | Survey 8/2024 | 385 | 35 |   |
| S-34 | 031-055-08 | 52 Willow St | PA-4 | R1 | 1 | 1310 | 1949 | 11.1 | 12.9 | Elev. cert. | 385 | 40 |   |
| S-35 | 031-055-09 | 55 Willow St | PA-4 | R1 | 1 | 1190 | 1949 | 11.4 | 12.6 | Elev. cert. | 405 | 40 |   |
| S-36 | 031-055-10 | 58 Willow St | PA-4 | R2 | 2 | 1840 | 1961 | 11.3 | 12.6 | Survey 8/2024 | 390 | 35 |   |
| S-37 | 031-055-11 | 61 Willow St | PA-4 | R1 | 1 | 1260 | 1950 | 11.2 | 12 | Survey 8/2024 | 405 | 25 | Remodeled 2021 |
| S-38 | 031-055-13 | 64 Willow St | PA-4 | R1 | 1 | 1260 | 1950 | 11.2 | 12.4 | Survey 8/2024 | 395 | 40 |   |
| S-39 | 031-055-14 | 67 Willow St | PA-4 | R1 | 1 | 1420 | 1952 | 11 | 12.8 | Survey 8/2024 | 405 | 25 | Remodeled 2018 |
| S-40 | 031-055-15 | 70 Willow St | PA-4 | R2 | 2 | 2050 | 2004 | 11.3 | 12.6 | Survey 8/2024 | 390 | 10 |   |
| S-41 | 031-055-16 | 73 Willow St | PA-4 | R1 | 1 | 1330 | 1952 | 11.2 | 12.7 | Survey 8/2024 | 395 | 40 |   |
| S-42 | 031-055-18 | 76 Willow St | PA-4 | R1 | 1 | 1190 | 1950 | 11.2 | 13.1 | Survey 8/2024 | 395 | 40 |   |
| S-43 | 031-055-19 | 80 Willow St | PA-4 | MF | 2 | 4800 | 1971 | 11.4 | 11.9 | Survey 8/2024 | 405 | 30 | 5 units |
| S-44 | 031-071-04 | 303 Cypress Ln | PA-5 | R1 | 1 | 1480 | 1963 | 13.2 | 14 | Survey 8/2024 | 385 | 35 |   |
| S-45 | 031-071-05 | 306 Cypress Ln | PA-5 | R1 | 1 | 1510 | 1963 | 13.4 | 15.2 | Survey 8/2024 | 395 | 35 |   |
| S-46 | 031-071-07 | 309 Cypress Ln | PA-5 | R2 | 2 | 2010 | 1964 | 12.8 | 13.7 | Survey 8/2024 | 380 | 35 |   |
| S-47 | 031-071-08 | 312 Cypress Ln | PA-5 | R1 | 1 | 1480 | 1963 | 13 | 14.2 | Elev. cert. | 395 | 35 |   |
| S-48 | 031-071-09 | 315 Cypress Ln | PA-5 | R1 | 1 | 1560 | 1964 | 13.3 | 14.3 | Survey 8/2024 | 395 | 35 |   |
| S-49 | 031-071-11 | 318 Cypress Ln | PA-5 | R2 | 2 | 2140 | 1979 | 13.1 | 14.1 | Survey 8/2024 | 390 | 25 |   |
| S-50 | 031-071-12 | 321 Cypress Ln | PA-5 | R1 | 1 | 1480 | 1965 | 13.4 | 14.6 | Survey 8/2024 | 395 | 30 |   |
| S-51 | 031-071-13 | 325 Cypress Ln | PA-5 | R2 | 2 | 2260 | 1986 | 12.8 | 13.8 | Survey 8/2024 | 370 | 10 | Remodeled 2021 |
| S-52 | 031-063-03 | 404 Larkin Ave | PA-6 | R1 | 1 | 1370 | 1957 | 12.1 | 13.7 | Elev. cert. | 405 | 35 |   |
| S-53 | 031-063-05 | 407 Larkin Ave | PA-6 | R1 | 1 | 1290 | 1957 | 11.9 | 13.1 | Survey 8/2024 | 395 | 35 |   |
| S-54 | 031-063-06 | 410 Larkin Ave | PA-6 | R2 | 2 | 1890 | 1968 | 11.9 | 12.7 | Survey 8/2024 | 380 | 30 |   |
| S-55 | 031-063-07 | 415 Larkin Ave | PA-6 | R1 | 1 | 1440 | 1958 | 11.9 | 12.7 | Elev. cert. | 395 | 35 |   |
| S-56 | 031-063-08 | 419 Larkin Ave | PA-6 | MF | 2 | 5200 | 1976 | 11.8 | 12.3 | Survey 8/2024 | 405 | 10 | 6 units; Remodeled 2021 |
| S-57 | 031-058-03 | 231 Second St | PA-6 | R1 | 1 | 1250 | 1951 | 12.1 | 13.9 | Survey 8/2024 | 395 | 40 |   |

… (3 more rows in the original file)

**Sheet: Notes**

- Notes
- 1. Occupancy codes match the depth-damage curve file: R1 single family one story; R2 single family two or more stories; MF multi-family; RET retail/service; REST restaurant/bar; WHS warehouse/light industrial; PUB public/office.
- 2. Ponding area is the model area (PA-1 to PA-6) whose peak water surface applies to the building. See the project map.
- 3. Bldg area is total floor area from assessor records, all floors. Garages and sheds not included.
- 4. Repl. cost is full replacement cost new by construction class, 2024 dollars. Depreciated replacement value = area x repl. cost x (1 - depreciation).
- 5. Depreciation is from effective age, so remodeled buildings run lower than year built would suggest.
- 6. Survey 8/2024 = total station shots at front door sill. Elev. cert. = FEMA elevation certificate on file at the District office.
- 7. Lowest adjacent grade is the lowest ground touching the building, not the street or gutter.

## Model\_Results\_LL-2026-02.xlsx

[Open the file](inputs/Model_Results_LL-2026-02.xlsx) · Excel workbook, 11 KB

**Sheet: Peak WSE**

| Larkin Landing storm drain model - peak water surface elevation by ponding area |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PCSWMM 2D-lite, run set LL-2026-02 (12 Feb 2026). 24-hr design storms. Elevations ft NAVD88. |   |   |   |   |   |   |   |   |
| Scenario | Ponding area | Location | 2-yr | 5-yr | 10-yr | 25-yr | 50-yr | 100-yr |
| Existing (no project) | PA-1 | Main St low point, Egret to outfall lateral | 9.29 | 9.69 | 10.07 | 10.67 | 11.05 | 11.42 |
| Existing (no project) | PA-2 | Main St at Willow St | 9.94 | 10.39 | 10.72 | 11.34 | 11.74 | 12.12 |
| Existing (no project) | PA-3 | Egret Ct | 9.69 | 10.09 | 10.54 | 11.02 | 11.49 | 11.82 |
| Existing (no project) | PA-4 | Willow St, Second to Cypress | 10.84 | 11.24 | 11.62 | 12.12 | 12.52 | 12.94 |
| Existing (no project) | PA-5 | Cypress Ln | 12.57 | 12.96 | 13.29 | 13.85 | 14.27 | 14.67 |
| Existing (no project) | PA-6 | Larkin Ave at Second St | 11.53 | 11.91 | 12.25 | 12.8 | 13.19 | 13.59 |
| Alt 1 | PA-1 | Main St low point, Egret to outfall lateral | 7.93 | 8.82 | 9.37 | 9.97 | 10.52 | 10.92 |
| Alt 1 | PA-2 | Main St at Willow St | 8.57 | 9.54 | 10.02 | 10.65 | 11.15 | 11.59 |
| Alt 1 | PA-3 | Egret Ct | 8.49 | 9.42 | 9.9 | 10.57 | 11.02 | 11.52 |
| Alt 1 | PA-4 | Willow St, Second to Cypress | 9.52 | 10.42 | 10.89 | 11.52 | 12.05 | 12.47 |
| Alt 1 | PA-5 | Cypress Ln | 11.45 | 12.35 | 12.85 | 13.52 | 14.04 | 14.45 |
| Alt 1 | PA-6 | Larkin Ave at Second St | 10.37 | 11.27 | 11.77 | 12.45 | 12.94 | 13.44 |
| Alt 2 | PA-1 | Main St low point, Egret to outfall lateral | 7.62 | 8.4 | 9.02 | 9.37 | 9.85 | 10.32 |
| Alt 2 | PA-2 | Main St at Willow St | 8.31 | 9.07 | 9.69 | 10.07 | 10.54 | 11 |
| Alt 2 | PA-3 | Egret Ct | 8.12 | 8.84 | 9.49 | 9.85 | 10.3 | 10.79 |
| Alt 2 | PA-4 | Willow St, Second to Cypress | 9.2 | 9.82 | 10.42 | 10.79 | 11.29 | 11.74 |
| Alt 2 | PA-5 | Cypress Ln | 10.96 | 11.42 | 12.07 | 12.44 | 12.87 | 13.44 |
| Alt 2 | PA-6 | Larkin Ave at Second St | 9.93 | 10.54 | 11.12 | 11.52 | 11.99 | 12.52 |
| Alt 3 | PA-1 | Main St low point, Egret to outfall lateral | 7.1 | 7.8 | 8.37 | 9.05 | 9.42 | 9.77 |
| Alt 3 | PA-2 | Main St at Willow St | 7.82 | 8.54 | 9.15 | 9.8 | 10.14 | 10.55 |
| Alt 3 | PA-3 | Egret Ct | 7.65 | 8.37 | 8.97 | 9.62 | 10.04 | 10.4 |
| Alt 3 | PA-4 | Willow St, Second to Cypress | 8.76 | 9.49 | 10.02 | 10.67 | 11.07 | 11.44 |
| Alt 3 | PA-5 | Cypress Ln | 10.47 | 11.12 | 11.74 | 12.35 | 12.67 | 13.07 |
| Alt 3 | PA-6 | Larkin Ave at Second St | 9.37 | 9.87 | 10.47 | 11.15 | 11.49 | 11.87 |

**Sheet: Main St closure**

| Hours Main St is impassable (ponding over 6 in. on the crown), PA-1 / PA-2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same run set. 0 = stays open. |   |   |   |   |   |   |
| Scenario | 2-yr | 5-yr | 10-yr | 25-yr | 50-yr | 100-yr |
| Existing (no project) | 2 | 6.5 | 11 | 18.5 | 25 | 33 |
| Alt 1 | 0 | 0 | 3.5 | 9 | 14.5 | 21 |
| Alt 2 | 0 | 0 | 0 | 3.5 | 8 | 13.5 |
| Alt 3 | 0 | 0 | 0 | 0 | 3 | 6.5 |

**Sheet: Run notes**

- Run notes
- Scenarios: Alt 1 = new 48/60-in trunk in Willow St and Main St, rebuilt outfall. Alt 2 = Alt 1 plus 6.5 ac-ft detention basin at the school field. Alt 3 = Alt 1 plus 8x5 box culvert bypass down Larkin Ave to a second outfall.
- Tailwater: MHHW at Larkin Slough, 6.4 ft NAVD88, constant, all scenarios. No sea level rise runs in this set.
- Where the water surface is below ground, the value is the hydraulic grade line in the storm drain at that location.
- Existing model checked against high-water marks from the 31 Dec 2022 storm, mean error +0.1 ft.
- Alts sized at concept level (about 15 percent design).
- G. Price, Price Hydraulics

## OPCC\_Larkin\_Landing\_Alts\_1-3.xlsx

[Open the file](inputs/OPCC_Larkin_Landing_Alts_1-3.xlsx) · Excel workbook, 17 KB

**Sheet: Summary**

| Larkin Landing Storm Drain Improvements - cost summary |   |   |   |
|---|---|---|---|
| June 2025 dollars. Prepared by B. Abebe, Tidegate Technical Assistance, 3 Mar 2026. Concept level, 15 percent design. |   |   |   |
|   | Alt 1<br>Trunk | Alt 2<br>Trunk + basin | Alt 3<br>Trunk + bypass |
| Construction cost incl. contingency | 6,564,047.88 | 9,836,660.08 | 15,923,616.80 |
| Engineering design and bid support | 787686 | 1,180,399.21 | 1,910,834.02 |
| Construction management and inspection | 656405 | 983666 | 1,592,361.68 |
| Permitting and CEQA | 140000 | 230000 | 390000 |
| Easements and right of way | 35000 | 190000 | 85000 |
| Total project cost | 8,183,138.41 | 12,420,725.30 | 19,901,812.50 |
| Schedule (same for all three) |   |   |   |
| 2027: design, permitting and CEQA, easements |   |   |   |
| 2028: construction and construction management |   |   |   |
| 2029: first full year in service |   |   |   |

**Sheet: Alt 1**

| Alt 1 - Opinion of Probable Construction Cost (concept level) |   |   |   |   |   |
|---|---|---|---|---|---|
| Larkin Landing Storm Drain Improvements. June 2025 dollars. |   |   |   |   |   |
| Trunk replacement, Willow St and Main St |   |   |   |   |   |
| Item | Description | Qty | Unit | Unit price | Amount |
| 1 | Traffic control and detour | 1 | LS | 165000 | 165000 |
| 2 | Sawcut and remove AC pavement | 2180 | SY | 52 | 113360 |
| 3 | Remove existing 30-in and 36-in RCP | 2150 | LF | 140 | 301000 |
| 4 | 48-in RCP Class III, in street, incl. trench, shoring and backfill | 700 | LF | 1060 | 742000 |
| 5 | 60-in RCP Class III, in street, incl. trench, shoring and backfill | 1000 | LF | 1380 | 1380000 |
| 6 | 60-in RCP Class III, outfall reach, incl. dewatering | 450 | LF | 1520 | 684000 |
| 7 | Storm drain manhole, 96-in | 7 | EA | 32500 | 227500 |
| 8 | Curb inlet, Type GO, with 18-in lateral | 18 | EA | 16800 | 302400 |
| 9 | Outfall structure with 60-in flap gate and rock apron | 1 | LS | 195000 | 195000 |
| 10 | Utility relocation allowance (water, gas, sewer laterals) | 1 | LS | 340000 | 340000 |
| 11 | Trench paving and Main St overlay | 3400 | SY | 78 | 265200 |
| 12 | Erosion control and SWPPP | 1 | LS | 48000 | 48000 |
|   | Subtotal, Trunk replacement, Willow St and Main St |   |   |   | 4763460 |
|   | Direct construction |   |   |   | 4763460 |
|   | Mobilization and bonds |   |   | 0.06 | 285808 |
|   | Construction contingency |   |   | 0.3 | 1,514,780.28 |
|   | CONSTRUCTION COST |   |   |   | 6,564,047.88 |
|   | Engineering design and bid support |   |   | 0.12 | 787686 |
|   | Construction management and inspection |   |   | 0.1 | 656405 |
|   | Permitting and CEQA |   |   |   | 140000 |
|   | Easements and right of way |   |   |   | 35000 |
|   | TOTAL PROJECT COST |   |   |   | 8,183,138.41 |

**Sheet: Alt 2**

| Alt 2 - Opinion of Probable Construction Cost (concept level) |   |   |   |   |   |
|---|---|---|---|---|---|
| Larkin Landing Storm Drain Improvements. June 2025 dollars. |   |   |   |   |   |
| Trunk replacement, Willow St and Main St |   |   |   |   |   |
| Item | Description | Qty | Unit | Unit price | Amount |
| 1 | Traffic control and detour | 1 | LS | 165000 | 165000 |
| 2 | Sawcut and remove AC pavement | 2180 | SY | 52 | 113360 |
| 3 | Remove existing 30-in and 36-in RCP | 2150 | LF | 140 | 301000 |
| 4 | 48-in RCP Class III, in street, incl. trench, shoring and backfill | 700 | LF | 1060 | 742000 |
| 5 | 60-in RCP Class III, in street, incl. trench, shoring and backfill | 1000 | LF | 1380 | 1380000 |
| 6 | 60-in RCP Class III, outfall reach, incl. dewatering | 450 | LF | 1520 | 684000 |
| 7 | Storm drain manhole, 96-in | 7 | EA | 32500 | 227500 |
| 8 | Curb inlet, Type GO, with 18-in lateral | 18 | EA | 16800 | 302400 |
| 9 | Outfall structure with 60-in flap gate and rock apron | 1 | LS | 195000 | 195000 |
| 10 | Utility relocation allowance (water, gas, sewer laterals) | 1 | LS | 340000 | 340000 |
| 11 | Trench paving and Main St overlay | 3400 | SY | 78 | 265200 |
| 12 | Erosion control and SWPPP | 1 | LS | 48000 | 48000 |
|   | Subtotal, Trunk replacement, Willow St and Main St |   |   |   | 4763460 |
| School field detention basin |   |   |   |   |   |
| Item | Description | Qty | Unit | Unit price | Amount |
| 13 | Clear, strip and stockpile topsoil, school field | 3.1 | AC | 21000 | 65100 |
| 14 | Basin excavation and off-haul | 12400 | CY | 74 | 917600 |
| 15 | Berm fill and compaction, on-site material | 1900 | CY | 24 | 45600 |
| 16 | 42-in RCP diversion, Cypress Ln to basin | 620 | LF | 940 | 582800 |
| 17 | Diversion structure with weir and motorized gate | 1 | LS | 128000 | 128000 |
| 18 | Drain-down pumps (2), wet well, electrical and controls | 1 | LS | 360000 | 360000 |
| 19 | Emergency spillway and rock | 1 | LS | 52000 | 52000 |
| 20 | Underdrains, topsoil replacement and turf (field restoration) | 2.6 | AC | 68000 | 176800 |
| 21 | Fencing, access ramp and signage | 1 | LS | 47000 | 47000 |
|   | Subtotal, School field detention basin |   |   |   | 2374900 |
|   | Direct construction |   |   |   | 7138360 |
|   | Mobilization and bonds |   |   | 0.06 | 428302 |
|   | Construction contingency |   |   | 0.3 | 2,269,998.48 |
|   | CONSTRUCTION COST |   |   |   | 9,836,660.08 |
|   | Engineering design and bid support |   |   | 0.12 | 1,180,399.21 |
|   | Construction management and inspection |   |   | 0.1 | 983666 |
|   | Permitting and CEQA |   |   |   | 230000 |
|   | Easements and right of way |   |   |   | 190000 |
|   | TOTAL PROJECT COST |   |   |   | 12,420,725.30 |

**Sheet: Alt 3**

| Alt 3 - Opinion of Probable Construction Cost (concept level) |   |   |   |   |   |
|---|---|---|---|---|---|
| Larkin Landing Storm Drain Improvements. June 2025 dollars. |   |   |   |   |   |
| Trunk replacement, Willow St and Main St |   |   |   |   |   |
| Item | Description | Qty | Unit | Unit price | Amount |
| 1 | Traffic control and detour | 1 | LS | 165000 | 165000 |
| 2 | Sawcut and remove AC pavement | 2180 | SY | 52 | 113360 |
| 3 | Remove existing 30-in and 36-in RCP | 2150 | LF | 140 | 301000 |
| 4 | 48-in RCP Class III, in street, incl. trench, shoring and backfill | 700 | LF | 1060 | 742000 |
| 5 | 60-in RCP Class III, in street, incl. trench, shoring and backfill | 1000 | LF | 1380 | 1380000 |
| 6 | 60-in RCP Class III, outfall reach, incl. dewatering | 450 | LF | 1520 | 684000 |
| 7 | Storm drain manhole, 96-in | 7 | EA | 32500 | 227500 |
| 8 | Curb inlet, Type GO, with 18-in lateral | 18 | EA | 16800 | 302400 |
| 9 | Outfall structure with 60-in flap gate and rock apron | 1 | LS | 195000 | 195000 |
| 10 | Utility relocation allowance (water, gas, sewer laterals) | 1 | LS | 340000 | 340000 |
| 11 | Trench paving and Main St overlay | 3400 | SY | 78 | 265200 |
| 12 | Erosion control and SWPPP | 1 | LS | 48000 | 48000 |
|   | Subtotal, Trunk replacement, Willow St and Main St |   |   |   | 4763460 |
| Larkin Ave box culvert bypass |   |   |   |   |   |
| Item | Description | Qty | Unit | Unit price | Amount |
| 13 | Larkin Ave traffic control | 1 | LS | 140000 | 140000 |
| 14 | Sawcut and remove AC pavement | 2420 | SY | 52 | 125840 |
| 15 | 8 ft x 5 ft precast RCB, in street, incl. trench, shoring and dewatering | 1450 | LF | 3150 | 4567500 |
| 16 | Junction structure, Cypress Ln and Larkin Ave | 2 | EA | 128000 | 256000 |
| 17 | Cast-in-place manhole access riser on RCB | 4 | EA | 26000 | 104000 |
| 18 | Curb inlet, Type GO, with 18-in lateral | 10 | EA | 16800 | 168000 |
| 19 | Larkin Ave outfall: headwall, flap gates, rock, cofferdam | 1 | LS | 540000 | 540000 |
| 20 | Utility relocation allowance (12-in water main, PG&amp;E duct, sewer) | 1 | LS | 610000 | 610000 |
| 21 | Trench paving and Larkin Ave overlay | 3600 | SY | 78 | 280800 |
|   | Subtotal, Larkin Ave box culvert bypass |   |   |   | 6792140 |
|   | Direct construction |   |   |   | 11555600 |
|   | Mobilization and bonds |   |   | 0.06 | 693336 |
|   | Construction contingency |   |   | 0.3 | 3,674,680.80 |
|   | CONSTRUCTION COST |   |   |   | 15,923,616.80 |
|   | Engineering design and bid support |   |   | 0.12 | 1,910,834.02 |
|   | Construction management and inspection |   |   | 0.1 | 1,592,361.68 |
|   | Permitting and CEQA |   |   |   | 390000 |
|   | Easements and right of way |   |   |   | 85000 |
|   | TOTAL PROJECT COST |   |   |   | 19,901,812.50 |

**Sheet: O&amp;M**

| Operation, maintenance and periodic replacement |   |   |   |
|---|---|---|---|
| 2025 dollars. From District crew records and vendor quotes. |   |   |   |
| Annual O&amp;M, whole Larkin Landing system | Per year |   |   |
| Existing system, no project (jetting, root cutting, spot repairs on 1958 trunk) | 48000 |   |   |
| Alt 1 | 24000 |   |   |
| Alt 2 (includes basin mowing, gate and pump checks, power) | 50000 |   |   |
| Alt 3 | 36000 |   |   |
| Periodic items | Cost each time | Alternative | Years in service when it falls due |
| Main St outfall flap gate replacement | 42000 | Alt 1 | 25 |
| Main St outfall flap gate replacement | 42000 | Alt 2 | 25 |
| Basin sediment removal and reseeding | 58000 | Alt 2 | 10, 20, 30, 40 |
| Drain-down pumps, controls and gate actuator replacement | 165000 | Alt 2 | 20, 40 |
| Main St and Larkin Ave outfall flap gate replacement (2 gates) | 96000 | Alt 3 | 25 |
| Annual figures are for the first year in service on. Year in service 1 = 2029. Storm response cost is not in these numbers. |   |   |   |

## Project\_Map\_Alternatives.pdf

[Open the file](inputs/Project_Map_Alternatives.pdf) · PDF, 29 KB

```
LARKIN SLOUGH
Main St outfall
Larkin Ave outfall (new)
N
Larkin Landing Storm Drain Improvements: ponding areas and alternatives
Schematic, not to scale. Tidegate Technical Assistance, Feb 2026. Buildings from the 2024 inventory.
Trunk: 48-in Willow St, 60-in Main St and outfall (Alts 1, 2, 3)
42-in diversion to basin (Alt 2)
8 ft x 5 ft box culvert bypass (Alt 3)
Residential building
Commercial or public building
Main St
Second St
Egret Ct
Willow St
Larkin Ave
Cypress Ln
Slough Rd
School field
Alt 2 basin, 6.5 ac-ft
PA-1
PA-2
PA-3
PA-4
PA-5
PA-6
```

## RE\_Larkin\_Landing\_BC\_numbers.eml

[Open the file](inputs/RE_Larkin_Landing_BC_numbers.eml) · email, 2 KB

```
From: Ann Robinson <arobinson@larkinsloughdd.org>
To: Jerry Castro <jcastro@tidegate-ta.org>
Cc: Susan Richards <srichards@tidegate-ta.org>
Date: Wed, 11 Mar 2026 15:42:18 -0700
Subject: RE: Larkin Landing B/C - numbers you asked for

Hi Jerry,

Answers to your list, in order.

1. Inventory. Two changes since the 2024 survey. 41 Egret Ct was raised last fall, and the new elevation certificate puts the first floor at 13.6 ft NAVD88 (ground is unchanged). 214 Main St, the old feed store, was torn down in January. The county bought the lot for parking, so nothing will be rebuilt there. Please take it off. Everything else stands.

2. Storm response. At last year's rates (call it 2025 dollars) it costs us $340 for every hour Main St is closed, which is two crew plus the rental pump, and $1,600 for every building that gets water over the floor, for sandbags and debris haul. I checked those two numbers against our storm log and they come out about right. The log is in our shared folder if you want to see whether the model looks like real life.

3. Traffic. The county's count on Main St is 8,600 vehicles a day, both directions. When Main is closed everybody goes around by Slough Rd and the highway, which is 3.4 miles and 9 minutes longer than driving through. Second St floods too, so there is no shorter way.

4. Basin. The school district is open to the field idea as long as they get the field back for spring season. Nothing is signed.

The board meets Wednesday, April 8. They will have your memo in the packet and they want to pick one alternative that night, so it goes into the Round 4 application due April 30. Two of the five lean toward the big culvert because it "fixes it for good," so please be ready to say what that extra money buys. None of them are engineers.

Thanks,
Ann

Ann Robinson
General Manager
Larkin Slough Drainage District


> On Mon, Mar 9, 2026 at 10:07 AM, Jerry Castro <jcastro@tidegate-ta.org> wrote:
>
> Hi Ann, I have the model results from Gerald and the costs from Bobby, so
> I'm about ready to start on the benefit-cost. Could you send:
>
> 1. anything that changed in the structure inventory since 2024
> 2. what a storm costs the District in response and cleanup
> 3. traffic count and detour for Main St
> 4. where the school is on the basin
>
> And the date you need it for the board.
>
> Jerry
```
