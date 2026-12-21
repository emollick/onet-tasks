# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_wood\_smoke\_data\_pulls.eml

[Open the file](inputs/RE_wood_smoke_data_pulls.eml) · email, 3 KB

```
From: Mei Hawkins <mei.hawkins@tablerockpower.com>
To: Joseph Gomez <joseph.gomez@tablerockpower.com>, <>
Cc: Bradley Perry <bradley.perry@tablerockpower.com>
Date: Fri, 07 Aug 2026 16:48:00 -0700
Subject: RE: FW: wood smoke - data pulls

Thank you all, this is everything I hoped for. I'm putting it in a ticket Monday.
Bradley, Vernon has us on the September 10 agenda, 20 minutes including questions.

Mei

-----Original Message-----
From: Hassan Taylor
Sent: Thursday, August 6, 2026 9:52 AM
To: Mei Hawkins
Subject: RE: FW: wood smoke - data pulls

Rebate export attached. It's every residential measure, not only heating. The
premise ID is the same one Joseph uses. Heat pumps opened in April 2021 and we
ran the bigger West amounts through the end of 2024 while rates were converging.

Hassan Taylor
Energy Efficiency Programs

-----Original Message-----
From: Joseph Gomez
Sent: Wednesday, August 5, 2026 2:30 PM
To: Mei Hawkins
Subject: RE: FW: wood smoke - data pulls

Winter bills for the load research panel are in the CSV, 1,200 premises, four
reads a winter back to 2016-17. Premise file has the read me, strata and
weights. Rates put together the tariff history for the last case, so use that
for prices rather than trying to back them out. CPI, firewood and gas prices are
from the same case file.

The two survey waves went to the same panel, so the IDs match. Joshua at Pear
Blossom sent the final file last summer.

Joe

-----Original Message-----
From: Leilani Porter <lporter@jacksoncountyeph.org>
Sent: Wednesday, July 29, 2026 4:31 PM
To: Mei Hawkins
Subject: FW: wood smoke - data pulls

Hi Mei,

Daily PM2.5 for the Medford site is attached, November through February, along
with the emission inventory. A few notes on the columns:

- POC 1 is the filter sampler, method 145. POC 3 is the continuous monitor,
  method 236 (Teledyne T640). The continuous went in on November 3, 2021. The
  filter sampler went to every third day then and was pulled after February 2022.
- Qualifier is the standard AQS code. RT is wildfire, IM is prescribed fire.
- burn_advisory is what we called that morning. We use the monitor and the
  Weather Service ventilation forecast.
- Concentrations are exactly as reported to the state.

The weather file has the ventilation index and airport temperatures. Kyle George
at the forest products council sent mill volumes and the permit emissions, and I
passed those along.

Leilani

-----Original Message-----
From: Vernon Salazar <vsalazar@rvairadvisory.org>
Sent: Monday, June 15, 2026 8:17 AM
To: Bradley Perry; Leilani Porter
Subject: wood smoke

Bradley, Leilani,

Walter's handout got the committee's attention on Thursday. Several members asked
me whether Table Rock agrees with it. I'd like a straight answer from the company
in September, with the work behind it. Two members represent the Illinois Valley
and they will want to know what it means for their end of the territory as well.

Vernon Salazar
Chair, Air Quality Advisory Committee
```

## aqma\_pm25\_emission\_inventory.xlsx

[Open the file](inputs/aqma_pm25_emission_inventory.xlsx) · Excel workbook, 8 KB

**Sheet: Inventory**

| Medford-Ashland AQMA, primary PM2.5 (filterable + condensable) |   |   |   |   |
|---|---|---|---|---|
| Winter = typical November-February day. Fire events are carried in the annual column only. |   |   |   |   |
| Source category | 2017 annual (tons) | 2017 winter (lb/day) | 2023 annual (tons) | 2023 winter (lb/day) |
| Residential wood combustion | 338 | 4380 | 305 | 4100 |
| Forest products manufacturing | 246 | 1348 | 158 | 866 |
| Other industrial and commercial fuel | 66 | 410 | 61 | 380 |
| On-road vehicles (exhaust, brake, tire) | 151 | 830 | 118 | 650 |
| Nonroad equipment and rail | 73 | 345 | 64 | 300 |
| Paved road dust incl. winter sanding | 198 | 1010 | 205 | 1050 |
| Unpaved roads, construction, tilling | 402 | 600 | 410 | 620 |
| Agricultural and orchard burning | 121 | 260 | 96 | 210 |
| Gas heating, cooking, other area sources | 86 | 520 | 92 | 560 |
| Prescribed fire and wildfire | 3120 | 0 | 2650 | 0 |
| Total | 4801 | 9703 | 4159 | 8736 |

**Sheet: RWC detail 2023**

| Residential wood combustion by device, 2023 winter day |   |
|---|---|
| Device | Winter (lb/day) |
| Uncertified stoves and inserts | 2110 |
| Certified stoves and inserts | 1150 |
| Fireplaces | 610 |
| Pellet stoves | 230 |
| Total | 4100 |

**Sheet: Boundary**

| ZIP codes and the AQMA |   |   |
|---|---|---|
| ZIP | Community | AQMA |
| 97501 | Medford (west) | In |
| 97502 | Central Point | In |
| 97503 | White City | In |
| 97504 | Medford (east) | In |
| 97520 | Ashland | In |
| 97522 | Butte Falls | Out |
| 97523 | Cave Junction | Out |
| 97524 | Eagle Point | In |
| 97525 | Gold Hill | Out |
| 97526 | Grants Pass (north) | Out |
| 97527 | Grants Pass (south) | Out |
| 97530 | Jacksonville | In |
| 97532 | Merlin | Out |
| 97535 | Phoenix | In |
| 97536 | Prospect | Out |
| 97537 | Rogue River | Out |
| 97538 | Selma | Out |
| 97539 | Shady Cove | Out |
| 97540 | Talent | In |
| 97541 | Trail | Out |
| 97543 | Wilderville | Out |
| 97544 | Williams | Out |

**Sheet: Notes**

- Inventory notes
- Prepared by Jackson County Environmental Public Health from state inventory files. Contact: Leilani Porter.
- 2017 values restated 2024 to the same methods as 2023.
- The AQMA covers the Bear Creek valley floor from Ashland to Eagle Point. Sources outside it, including all of Josephine County, are not in this inventory.
- Site 41-029-0147 (Medford) is the regulatory PM2.5 site for the AQMA. This office holds no monitor data for Josephine County.
- Winter lb/day is meant for a day with no fire event. Residential wood is at the average winter day, not a curtailment day.

## forest\_products\_activity\_2016-2025.xlsx

[Open the file](inputs/forest_products_activity_2016-2025.xlsx) · Excel workbook, 16 KB

**Sheet: Mills**

| Forest products mills, Jackson and Josephine counties |   |   |   |   |   |
|---|---|---|---|---|---|
| Southern Oregon Forest Products Council. Contact: Kyle George. |   |   |   |   |   |
| Mill | Location | In AQMA | Product | Volume unit | Note |
| Bear Creek Veneer | White City | Yes | Softwood veneer and plywood | MSF 3/8" | Curtailed and closed February 2022 |
| Antelope Road Plywood | White City | Yes | Plywood and LVL | MSF 3/8" |   |
| Agate Fiberboard | Medford | Yes | MDF | MSF 3/4" | New dryer controls in service January 2023 |
| Rogue Stud | Central Point | Yes | Dimension lumber | MMBF |   |
| Crater Millwork | Medford | Yes | Moulding and millwork | MMBF |   |
| Kerby Stud | Kerby (Josephine Co.) | No | Dimension lumber | MMBF |   |

**Sheet: Quarterly**

| Quarterly volume and shipments. Volume in thousands of the unit shown for MSF products, MMBF for lumber. Shipments in \$ thousands, as invoiced. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Mill | Year | Qtr | Product | Unit | Volume | Shipments (\$000) |
| Bear Creek Veneer | 2016 | Q1 | Softwood veneer and plywood | MSF 3/8" | 39.3 | 12440 |
| Bear Creek Veneer | 2016 | Q2 | Softwood veneer and plywood | MSF 3/8" | 38 | 11818 |
| Bear Creek Veneer | 2016 | Q3 | Softwood veneer and plywood | MSF 3/8" | 39.2 | 12860 |
| Bear Creek Veneer | 2016 | Q4 | Softwood veneer and plywood | MSF 3/8" | 35.7 | 11623 |
| Bear Creek Veneer | 2017 | Q1 | Softwood veneer and plywood | MSF 3/8" | 36.3 | 13155 |
| Bear Creek Veneer | 2017 | Q2 | Softwood veneer and plywood | MSF 3/8" | 38.3 | 13271 |
| Bear Creek Veneer | 2017 | Q3 | Softwood veneer and plywood | MSF 3/8" | 38.9 | 13388 |
| Bear Creek Veneer | 2017 | Q4 | Softwood veneer and plywood | MSF 3/8" | 35.9 | 11638 |
| Bear Creek Veneer | 2018 | Q1 | Softwood veneer and plywood | MSF 3/8" | 36.2 | 14927 |
| Bear Creek Veneer | 2018 | Q2 | Softwood veneer and plywood | MSF 3/8" | 39 | 16508 |
| Bear Creek Veneer | 2018 | Q3 | Softwood veneer and plywood | MSF 3/8" | 37.3 | 15489 |
| Bear Creek Veneer | 2018 | Q4 | Softwood veneer and plywood | MSF 3/8" | 35.2 | 14187 |
| Bear Creek Veneer | 2019 | Q1 | Softwood veneer and plywood | MSF 3/8" | 35.6 | 13064 |
| Bear Creek Veneer | 2019 | Q2 | Softwood veneer and plywood | MSF 3/8" | 34.7 | 12654 |
| Bear Creek Veneer | 2019 | Q3 | Softwood veneer and plywood | MSF 3/8" | 34.4 | 11589 |
| Bear Creek Veneer | 2019 | Q4 | Softwood veneer and plywood | MSF 3/8" | 34.5 | 11739 |
| Bear Creek Veneer | 2020 | Q1 | Softwood veneer and plywood | MSF 3/8" | 31.4 | 14522 |
| Bear Creek Veneer | 2020 | Q2 | Softwood veneer and plywood | MSF 3/8" | 27.7 | 12524 |
| Bear Creek Veneer | 2020 | Q3 | Softwood veneer and plywood | MSF 3/8" | 32.3 | 14119 |
| Bear Creek Veneer | 2020 | Q4 | Softwood veneer and plywood | MSF 3/8" | 30.5 | 14074 |
| Bear Creek Veneer | 2021 | Q1 | Softwood veneer and plywood | MSF 3/8" | 33 | 23738 |
| Bear Creek Veneer | 2021 | Q2 | Softwood veneer and plywood | MSF 3/8" | 35.7 | 27623 |
| Bear Creek Veneer | 2021 | Q3 | Softwood veneer and plywood | MSF 3/8" | 34.7 | 25266 |
| Bear Creek Veneer | 2021 | Q4 | Softwood veneer and plywood | MSF 3/8" | 32.5 | 23057 |
| Bear Creek Veneer | 2022 | Q1 | Softwood veneer and plywood | MSF 3/8" | 6.4 | 4365 |
| Antelope Road Plywood | 2016 | Q1 | Plywood and LVL | MSF 3/8" | 58.2 | 18951 |
| Antelope Road Plywood | 2016 | Q2 | Plywood and LVL | MSF 3/8" | 61.2 | 19643 |
| Antelope Road Plywood | 2016 | Q3 | Plywood and LVL | MSF 3/8" | 60.2 | 18520 |
| Antelope Road Plywood | 2016 | Q4 | Plywood and LVL | MSF 3/8" | 57.2 | 17767 |
| Antelope Road Plywood | 2017 | Q1 | Plywood and LVL | MSF 3/8" | 56.2 | 18954 |
| Antelope Road Plywood | 2017 | Q2 | Plywood and LVL | MSF 3/8" | 62.2 | 22378 |
| Antelope Road Plywood | 2017 | Q3 | Plywood and LVL | MSF 3/8" | 58.8 | 20483 |
| Antelope Road Plywood | 2017 | Q4 | Plywood and LVL | MSF 3/8" | 57.6 | 20677 |
| Antelope Road Plywood | 2018 | Q1 | Plywood and LVL | MSF 3/8" | 58.4 | 24546 |
| Antelope Road Plywood | 2018 | Q2 | Plywood and LVL | MSF 3/8" | 59.9 | 24977 |
| Antelope Road Plywood | 2018 | Q3 | Plywood and LVL | MSF 3/8" | 58.5 | 24407 |
| Antelope Road Plywood | 2018 | Q4 | Plywood and LVL | MSF 3/8" | 56.6 | 22755 |
| Antelope Road Plywood | 2019 | Q1 | Plywood and LVL | MSF 3/8" | 56.8 | 18956 |
| Antelope Road Plywood | 2019 | Q2 | Plywood and LVL | MSF 3/8" | 60.3 | 20589 |
| Antelope Road Plywood | 2019 | Q3 | Plywood and LVL | MSF 3/8" | 56.9 | 19016 |
| Antelope Road Plywood | 2019 | Q4 | Plywood and LVL | MSF 3/8" | 55.9 | 19977 |
| Antelope Road Plywood | 2020 | Q1 | Plywood and LVL | MSF 3/8" | 55 | 23952 |
| Antelope Road Plywood | 2020 | Q2 | Plywood and LVL | MSF 3/8" | 47.1 | 23322 |
| Antelope Road Plywood | 2020 | Q3 | Plywood and LVL | MSF 3/8" | 56.6 | 26738 |
| Antelope Road Plywood | 2020 | Q4 | Plywood and LVL | MSF 3/8" | 49.8 | 22991 |
| Antelope Road Plywood | 2021 | Q1 | Plywood and LVL | MSF 3/8" | 54.6 | 38706 |
| Antelope Road Plywood | 2021 | Q2 | Plywood and LVL | MSF 3/8" | 60.7 | 46195 |
| Antelope Road Plywood | 2021 | Q3 | Plywood and LVL | MSF 3/8" | 52.8 | 39294 |
| Antelope Road Plywood | 2021 | Q4 | Plywood and LVL | MSF 3/8" | 52.1 | 37483 |
| Antelope Road Plywood | 2022 | Q1 | Plywood and LVL | MSF 3/8" | 53.4 | 36891 |
| Antelope Road Plywood | 2022 | Q2 | Plywood and LVL | MSF 3/8" | 55.1 | 38431 |
| Antelope Road Plywood | 2022 | Q3 | Plywood and LVL | MSF 3/8" | 55.3 | 39857 |
| Antelope Road Plywood | 2022 | Q4 | Plywood and LVL | MSF 3/8" | 54.2 | 37529 |
| Antelope Road Plywood | 2023 | Q1 | Plywood and LVL | MSF 3/8" | 53.5 | 29021 |
| Antelope Road Plywood | 2023 | Q2 | Plywood and LVL | MSF 3/8" | 55.7 | 31822 |
| Antelope Road Plywood | 2023 | Q3 | Plywood and LVL | MSF 3/8" | 53.6 | 29166 |
| Antelope Road Plywood | 2023 | Q4 | Plywood and LVL | MSF 3/8" | 50.6 | 27442 |
| Antelope Road Plywood | 2024 | Q1 | Plywood and LVL | MSF 3/8" | 51.6 | 27279 |

… (167 more rows in the original file)

**Sheet: PM2.5 reported**

| Annual PM2.5 from state permit reports, tons |   |   |
|---|---|---|
| Mill | Year | PM2.5 (tons) |
| Bear Creek Veneer | 2016 | 41.1 |
| Antelope Road Plywood | 2016 | 62.2 |
| Agate Fiberboard | 2016 | 83.9 |
| Rogue Stud | 2016 | 36.1 |
| Crater Millwork | 2016 | 24.9 |
| Kerby Stud | 2016 | 18.9 |
| Bear Creek Veneer | 2017 | 39.8 |
| Antelope Road Plywood | 2017 | 61.2 |
| Agate Fiberboard | 2017 | 83.9 |
| Rogue Stud | 2017 | 35.8 |
| Crater Millwork | 2017 | 24.8 |
| Kerby Stud | 2017 | 18.9 |
| Bear Creek Veneer | 2018 | 39.2 |
| Antelope Road Plywood | 2018 | 60.7 |
| Agate Fiberboard | 2018 | 82 |
| Rogue Stud | 2018 | 35.8 |
| Crater Millwork | 2018 | 25 |
| Kerby Stud | 2018 | 19.1 |
| Bear Creek Veneer | 2019 | 37.3 |
| Antelope Road Plywood | 2019 | 60 |
| Agate Fiberboard | 2019 | 80.8 |
| Rogue Stud | 2019 | 34.9 |
| Crater Millwork | 2019 | 26.2 |
| Kerby Stud | 2019 | 18.1 |
| Bear Creek Veneer | 2020 | 35.3 |
| Antelope Road Plywood | 2020 | 56.9 |
| Agate Fiberboard | 2020 | 77.2 |
| Rogue Stud | 2020 | 32.7 |
| Crater Millwork | 2020 | 23.9 |
| Kerby Stud | 2020 | 16.7 |
| Bear Creek Veneer | 2021 | 36.2 |
| Antelope Road Plywood | 2021 | 56.7 |
| Agate Fiberboard | 2021 | 75.1 |
| Rogue Stud | 2021 | 34 |
| Crater Millwork | 2021 | 24.1 |
| Kerby Stud | 2021 | 17.9 |
| Bear Creek Veneer | 2022 | 2 |
| Antelope Road Plywood | 2022 | 54.9 |
| Agate Fiberboard | 2022 | 74 |
| Rogue Stud | 2022 | 33.1 |
| Crater Millwork | 2022 | 23 |
| Kerby Stud | 2022 | 16.7 |
| Antelope Road Plywood | 2023 | 54.1 |
| Agate Fiberboard | 2023 | 50 |
| Rogue Stud | 2023 | 30.7 |
| Crater Millwork | 2023 | 22.8 |
| Kerby Stud | 2023 | 15.7 |
| Antelope Road Plywood | 2024 | 52 |
| Agate Fiberboard | 2024 | 47.8 |
| Rogue Stud | 2024 | 29.9 |
| Crater Millwork | 2024 | 22.2 |
| Kerby Stud | 2024 | 15.7 |
| Antelope Road Plywood | 2025 | 51 |
| Agate Fiberboard | 2025 | 46.9 |
| Rogue Stud | 2025 | 28.7 |
| Crater Millwork | 2025 | 22 |
| Kerby Stud | 2025 | 15.7 |

## home\_energy\_rebates\_export.xlsx

[Open the file](inputs/home_energy_rebates_export.xlsx) · Excel workbook, 151 KB

**Sheet: Rebates**

| Home Energy Rebates - application tracking |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Export 8/6/2026, all residential measures, 2018 program year to date. Heat pump measures opened 4/15/2021; enhanced West amounts through 12/2024. |   |   |   |   |   |   |   |   |
| app\_no | premise\_id | sched | app\_date | measure | equipment | install\_date | status | rebate\_usd |
| HE-100234 | 3291963 | 4V | 2017-12-23 | Smart thermostat | Line-voltage/24V thermostat | 2018-03-11 | Paid | 90 |
| HE-100237 | 3653254 | 4W | 2018-01-02 | Weatherization | Duct sealing + attic | 2018-03-29 | Paid | 600 |
| HE-100240 | 3370006 | 4V | 2018-01-15 | Smart thermostat | Line-voltage/24V thermostat | 2018-04-09 | Paid | 90 |
| HE-100243 | 3670516 | 4W | 2018-01-20 | Weatherization | Attic + floor insulation | 2018-04-20 | Paid | 650 |
| HE-100246 | 3430300 | 4W | 2018-02-15 | Smart thermostat | Line-voltage/24V thermostat | 2018-04-21 | Paid | 90 |
| HE-100249 | 3606719 | 4W | 2018-02-18 | Heat pump water heater | 50-80 gal HPWH | 2018-04-23 | Paid | 700 |
| HE-100252 | 3871696 | 4V | 2018-02-23 | Smart thermostat | Line-voltage/24V thermostat | 2018-05-17 | Paid | 90 |
| HE-100255 | 3222242 | 4V | 2018-02-25 | Weatherization | Duct sealing + attic | 2018-04-08 | Paid | 400 |
| HE-100258 | 3612698 | 4W | 2018-03-07 | Smart thermostat | Line-voltage/24V thermostat | 2018-05-17 | Paid | 90 |
| HE-100261 | 3222321 | 4V | 2018-03-15 | Smart thermostat | Line-voltage/24V thermostat | 2018-05-27 | Paid | 90 |
| HE-100264 | 3194909 | 4W | 2018-03-17 | Smart thermostat | Line-voltage/24V thermostat | 2018-06-07 | Paid | 90 |
| HE-100267 | 3395736 | 4W | 2018-03-19 | Smart thermostat | Line-voltage/24V thermostat | 2018-06-21 | Paid | 90 |
| HE-100270 | 3776281 | 4W | 2018-03-26 | Heat pump water heater | 50-80 gal HPWH | 2018-05-17 | Paid | 700 |
| HE-100273 | 3436095 | 4W | 2018-03-26 | Smart thermostat | Line-voltage/24V thermostat | 2018-06-18 | Paid | 90 |
| HE-100276 | 3246259 | 4W | 2018-03-30 | Weatherization | Attic + floor insulation | 2018-04-22 | Paid | 500 |
| HE-100279 | 3629236 | 4W | 2018-04-04 | Weatherization | Attic insulation | 2018-06-21 | Paid | 500 |
| HE-100282 | 3399050 | 4W | 2018-04-06 | Weatherization | Attic insulation | 2018-06-30 | Paid | 650 |
| HE-100285 | 3392410 | 4V | 2018-04-07 | Weatherization | Attic insulation | 2018-06-28 | Paid | 900 |
| HE-100288 | 3762510 | 4V | 2018-04-17 | Smart thermostat | Line-voltage/24V thermostat | 2018-05-15 | Paid | 90 |
| HE-100291 | 3330924 | 4W | 2018-04-20 | Smart thermostat | Line-voltage/24V thermostat | 2018-06-21 | Paid | 90 |
| HE-100294 | 3162567 | 4W | 2018-04-24 | Weatherization | Attic + floor insulation | 2018-06-17 | Paid | 900 |
| HE-100297 | 3566834 | 4W | 2018-04-25 | Heat pump water heater | 50-80 gal HPWH | 2018-05-08 | Paid | 700 |
| HE-100300 | 3464252 | 4W | 2018-05-07 | Smart thermostat | Line-voltage/24V thermostat | 2018-07-20 | Paid | 90 |
| HE-100303 | 3491944 | 4W | 2018-05-08 | Smart thermostat | Line-voltage/24V thermostat | 2018-05-26 | Paid | 90 |
| HE-100306 | 3603435 | 4W | 2018-05-09 | Smart thermostat | Line-voltage/24V thermostat | 2018-07-17 | Paid | 90 |
| HE-100309 | 3640250 | 4V | 2018-05-12 | Weatherization | Duct sealing + attic | 2018-05-28 | Paid | 700 |
| HE-100312 | 3441463 | 4W | 2018-05-12 | Smart thermostat | Line-voltage/24V thermostat | 2018-06-17 | Paid | 90 |
| HE-100315 | 3261284 | 4W | 2018-05-15 | Weatherization | Attic + floor insulation | 2018-06-04 | Paid | 300 |
| HE-100318 | 3760963 | 4V | 2018-05-15 | Heat pump water heater | 50-80 gal HPWH | 2018-07-19 | Paid | 700 |
| HE-100321 | 3589835 | 4V | 2018-05-16 | Weatherization | Duct sealing + attic | 2018-06-30 | Paid | 450 |
| HE-100324 | 3374697 | 4V | 2018-05-17 | Weatherization | Attic insulation | 2018-07-08 | Paid | 750 |
| HE-100327 | 3156146 | 4V | 2018-05-18 | Weatherization | Attic + floor insulation | 2018-06-19 | Paid | 450 |
| HE-100330 | 3457414 | 4W | 2018-05-24 | Smart thermostat | Line-voltage/24V thermostat | 2018-08-11 | Paid | 90 |
| HE-100333 | 3772430 | 4W | 2018-05-25 | Smart thermostat | Line-voltage/24V thermostat | 2018-06-24 | Paid | 90 |
| HE-100336 | 3592322 | 4W | 2018-05-31 | Smart thermostat | Line-voltage/24V thermostat | 2018-08-28 | Paid | 90 |
| HE-100339 | 3132397 | 4W | 2018-05-31 | Weatherization | Attic + floor insulation | 2018-07-07 | Paid | 650 |
| HE-100342 | 3659205 | 4W | 2018-06-01 | Smart thermostat | Line-voltage/24V thermostat | 2018-06-14 | Paid | 90 |
| HE-100345 | 3649199 | 4V | 2018-06-06 | Weatherization | Attic + floor insulation |   | Cancelled | 0 |
| HE-100348 | 3250818 | 4V | 2018-06-08 | Heat pump water heater | 50-80 gal HPWH | 2018-08-22 | Paid | 700 |
| HE-100351 | 3193290 | 4V | 2018-06-10 | Smart thermostat | Line-voltage/24V thermostat | 2018-07-18 | Paid | 90 |
| HE-100354 | 3158598 | 4V | 2018-06-10 | Weatherization | Attic insulation | 2018-07-08 | Paid | 550 |
| HE-100357 | 3483177 | 4W | 2018-06-10 | Smart thermostat | Line-voltage/24V thermostat | 2018-08-05 | Paid | 90 |
| HE-100360 | 3622618 | 4V | 2018-06-17 | Smart thermostat | Line-voltage/24V thermostat | 2018-09-09 | Paid | 90 |
| HE-100363 | 3859241 | 4V | 2018-06-26 | Weatherization | Attic + floor insulation | 2018-09-17 | Paid | 400 |
| HE-100366 | 3631682 | 4V | 2018-06-26 | Smart thermostat | Line-voltage/24V thermostat | 2018-09-21 | Paid | 90 |
| HE-100369 | 3683229 | 4V | 2018-06-27 | Smart thermostat | Line-voltage/24V thermostat | 2018-07-31 | Paid | 90 |
| HE-100372 | 3374310 | 4V | 2018-07-04 | Weatherization | Attic + floor insulation | 2018-09-05 | Paid | 550 |
| HE-100375 | 3352911 | 4V | 2018-07-05 | Smart thermostat | Line-voltage/24V thermostat | 2018-09-01 | Paid | 90 |
| HE-100378 | 3535849 | 4V | 2018-07-12 | Smart thermostat | Line-voltage/24V thermostat | 2018-08-28 | Paid | 90 |
| HE-100381 | 3462507 | 4V | 2018-07-14 | Weatherization | Attic insulation | 2018-09-19 | Paid | 550 |
| HE-100384 | 3242647 | 4V | 2018-07-14 | Weatherization | Duct sealing + attic | 2018-10-07 | Paid | 750 |
| HE-100387 | 3327300 | 4W | 2018-07-20 | Weatherization | Duct sealing + attic | 2018-09-06 | Paid | 650 |
| HE-100390 | 3460958 | 4V | 2018-07-20 | Smart thermostat | Line-voltage/24V thermostat | 2018-09-09 | Paid | 90 |
| HE-100393 | 3583025 | 4W | 2018-07-26 | Weatherization | Duct sealing + attic | 2018-09-26 | Paid | 600 |
| HE-100396 | 3590033 | 4W | 2018-07-27 | Heat pump water heater | 50-80 gal HPWH | 2018-10-28 | Paid | 700 |
| HE-100399 | 3355817 | 4V | 2018-07-27 | Weatherization | Duct sealing + attic | 2018-10-04 | Paid | 350 |
| HE-100402 | 3360805 | 4V | 2018-07-31 | Weatherization | Attic + floor insulation | 2018-09-21 | Paid | 550 |

… (3,097 more rows in the original file)

## home\_heating\_survey\_2019\_2025.xlsx

[Open the file](inputs/home_heating_survey_2019_2025.xlsx) · Excel workbook, 64 KB

**Sheet: Questionnaire**

- Home Heating Survey - questionnaire items and field notes
- Fielded by Pear Blossom Research for Table Rock Power. Project lead: Joshua Cooper. Respondents are load research panel premises.
- 2019 wave: fielded Apr-May 2019, asks about winter 2018-19. Mail with web and phone follow-up. 972 completes.
- 2025 wave: fielded Apr-May 2025, asks about winter 2024-25. Web-first with mail follow-up. 905 completes.
- Q3. Did anyone in your household burn wood or pellets at home last winter? (Y/N)
- Q4. What device do you mainly burn it in?
- Q5 (2019). About how much did you burn last winter? Please convert to full cords (4 x 4 x 8 ft). Pellet users: tons.
- Q5 (2025). About how much did you burn last winter? Give a number and tick the unit you buy or stack it in.
- Q6 (2025 only). What is the main reason you burn wood?
- resp\_wt scales respondents in each wave to residential customers by design stratum.
- Amounts are as reported. No edits or imputation.

**Sheet: Wave 2019**

| premise\_id | mode | q3\_burned | q4\_device | q5\_amount | q5\_unit | resp\_wt |
|---|---|---|---|---|---|---|
| 3100348 | Phone | Y | Uncertified stove | 3 | full cords | 62.2 |
| 3100967 | Phone | Y | Uncertified stove | 4.5 | full cords | 72.86 |
| 3100972 | Mail | N | None |   |   | 200.87 |
| 3101150 | Web | N | None |   |   | 420 |
| 3101543 | Mail | Y | Uncertified stove | 1.25 | full cords | 87.1 |
| 3104074 | Phone | Y | Pellet stove | 0.5 | tons pellets | 87.1 |
| 3106211 | Mail | Y | Certified stove | 1.75 | full cords | 62.2 |
| 3107144 | Web | Y | Pellet stove | 2 | tons pellets | 63 |
| 3107261 | Phone | Y | Pellet stove | 3 | tons pellets | 207 |
| 3108123 | Mail | Y | Certified stove | 0.75 | full cords | 62.2 |
| 3110891 | Mail | Y | Certified stove | 1.25 | full cords | 54.74 |
| 3110910 | Mail | N | None |   |   | 200.87 |
| 3110981 | Mail | Y | Certified stove | 0.25 | full cords | 173.79 |
| 3111047 | Mail | N | None |   |   | 200.91 |
| 3111357 | Mail | Y | Certified stove | 2 | full cords | 62.2 |
| 3111384 | Mail | N | None |   |   | 226.9 |
| 3113472 | Mail | N | None |   |   | 420 |
| 3115377 | Mail | N | None |   |   | 420 |
| 3115431 | Mail | Y | Uncertified stove | 1 | full cords | 62.2 |
| 3119543 | Web | Y | Certified stove | 0.25 | full cords | 63 |
| 3120327 | Web | N | None |   |   | 200.87 |
| 3120365 | Mail | Y | Uncertified stove | 1.75 | full cords | 62.2 |
| 3120885 | Web | N | None |   |   | 420 |
| 3121335 | Web | Y | Certified stove | 1.25 | full cords | 62.2 |
| 3122639 | Mail | Y | Certified stove | 1.5 | full cords | 62.2 |
| 3123638 | Mail | Y | Uncertified stove | 0.75 | full cords | 63 |
| 3124633 | Mail | N | None |   |   | 162.92 |
| 3124840 | Phone | N | Uncertified stove |   |   | 54.64 |
| 3126056 | Web | N | None |   |   | 200.87 |
| 3126657 | Mail | N | None |   |   | 200.87 |
| 3126999 | Web | Y | Certified stove | 1.75 | full cords | 100.8 |
| 3127898 | Web | N | None |   |   | 226.9 |
| 3129257 | Mail | N | None |   |   | 226.9 |
| 3129749 | Mail | Y | Uncertified stove | 2 | full cords | 87.1 |
| 3130316 | Web | Y | Certified stove | 4 | full cords | 72.86 |
| 3130596 | Mail | N | None |   |   | 420 |
| 3132020 | Mail | N | None |   |   | 226.9 |
| 3134069 | Mail | Y | Uncertified stove | 1.75 | full cords | 62.2 |
| 3134821 | Phone | N | None |   |   | 115.12 |
| 3135820 | Mail | Y | Pellet stove | 2 | tons pellets | 62.2 |
| 3136503 | Mail | N | None |   |   | 200.87 |
| 3137040 | Mail | Y | Pellet stove | 0.5 | tons pellets | 54.74 |
| 3138094 | Mail | N | None |   |   | 212.5 |
| 3140499 | Mail | N | None |   |   | 102.27 |
| 3140985 | Mail | N | None |   |   | 200.87 |
| 3143893 | Mail | N | None |   |   | 115.12 |
| 3146258 | Mail | N | None |   |   | 119 |
| 3146981 | Mail | Y | Certified stove | 0.25 | full cords | 63 |
| 3148600 | Mail | Y | Fireplace/insert | 0.5 | full cords | 112.5 |
| 3149838 | Mail | Y | Uncertified stove | 1.25 | full cords | 62.2 |
| 3151287 | Web | Y | Certified stove | 4 | full cords | 62.2 |
| 3153373 | Mail | N | None |   |   | 420 |
| 3153973 | Mail | N | None |   |   | 115.12 |
| 3154160 | Web | N | None |   |   | 212.5 |
| 3154589 | Mail | N | None |   |   | 115.12 |
| 3155345 | Mail | Y | Uncertified stove | 1.25 | full cords | 62.2 |
| 3155912 | Mail | Y | Pellet stove | 2.5 | tons pellets | 54.64 |
| 3156023 | Mail | Y | Fireplace/insert | 0.5 | full cords | 112.5 |
| 3156148 | Mail | N | None |   |   | 420 |

… (913 more rows in the original file)

**Sheet: Wave 2025**

| premise\_id | mode | q3\_burned | q4\_device | q5\_amount | q5\_unit | q6\_reason | resp\_wt |
|---|---|---|---|---|---|---|---|
| 3100348 | Web | Y | Uncertified stove | 2.75 | cords | Cost of electricity | 59.3 |
| 3100967 | Web | Y | Certified stove | 7 | cords | Backup for outages | 78.46 |
| 3101543 | Web | Y | Uncertified stove | 2.25 | cords | Cost of electricity | 72.97 |
| 3104816 | Web | N | None |   |   |   | 266.54 |
| 3105390 | Mail | Y | Uncertified stove | 11 | ricks/face cords | Cost of electricity | 105 |
| 3106211 | Phone | Y | Certified stove | 8.5 | ricks/face cords | Backup for outages | 59.3 |
| 3107144 | Web | Y | Pellet stove | 2 | tons pellets | Cost of electricity | 78.21 |
| 3107261 | Mail | Y | Pellet stove | 4.5 | tons pellets | Cost of electricity | 178.45 |
| 3108123 | Web | Y | Certified stove | 1 | cords | Backup for outages | 59.3 |
| 3110070 | Web | Y | Certified stove | 1.25 | cords | Low-cost or free wood | 55.36 |
| 3110891 | Mail | Y | Certified stove | 1.25 | cords | Prefer the heat / ambiance | 55.36 |
| 3110910 | Mail | N | None |   |   |   | 266.54 |
| 3110981 | Web | Y | Certified stove | 0.25 | cords | Prefer the heat / ambiance | 265.26 |
| 3111357 | Web | Y | Certified stove | 1 | cords | Cost of electricity | 59.3 |
| 3112558 | Web | N | None |   |   |   | 239.06 |
| 3113472 | Web | N | None |   |   |   | 435.37 |
| 3115377 | Web | N | None |   |   |   | 435.37 |
| 3115431 | Web | Y | Uncertified stove | 3 | ricks/face cords | Low-cost or free wood | 59.3 |
| 3119543 | Web | Y | Certified stove | 0.5 | cords | Backup for outages | 78.21 |
| 3120885 | Web | N | None |   |   |   | 435.37 |
| 3121335 | Phone | Y | Certified stove | 2.5 | cords | Cost of electricity | 59.3 |
| 3122639 | Web | Y | Certified stove | 6 | pickup loads | Prefer the heat / ambiance | 59.3 |
| 3123638 | Web | Y | Uncertified stove | 4 | ricks/face cords | Cost of electricity | 78.21 |
| 3124266 | Web | N | None |   |   |   | 282 |
| 3124633 | Web | N | None |   |   |   | 195.5 |
| 3124840 | Phone | Y | Uncertified stove | 1.75 | cords | Cost of electricity | 69.55 |
| 3126056 | Web | N | None |   |   |   | 266.54 |
| 3126999 | Web | Y | Certified stove | 8 | ricks/face cords | Prefer the heat / ambiance | 105 |
| 3127514 | Web | Y | Certified stove | 1.5 | cords | Cost of electricity | 178.45 |
| 3128131 | Web | N | None |   |   |   | 195.5 |
| 3129257 | Web | N | None |   |   |   | 282 |
| 3129749 | Web | Y | Uncertified stove | 2.5 | cords | Cost of electricity | 72.97 |
| 3130316 | Mail | N | Certified stove |   |   |   | 78.46 |
| 3130596 | Mail | N | None |   |   |   | 435.37 |
| 3133883 | Web | Y | Uncertified stove | 2.25 | cords | Cost of electricity | 178.45 |
| 3134069 | Web | Y | Uncertified stove | 2.75 | cords | Cost of electricity | 59.3 |
| 3134821 | Web | N | None |   |   |   | 111.24 |
| 3135789 | Web | Y | Fireplace/insert | 1 | pickup loads | Other | 265.26 |
| 3135820 | Web | Y | Pellet stove | 1.5 | tons pellets | Backup for outages | 59.3 |
| 3136503 | Web | N | None |   |   |   | 266.54 |
| 3136560 | Mail | N | None |   |   |   | 111.24 |
| 3138094 | Mail | N | None |   |   |   | 239.06 |
| 3143461 | Web | Y | Uncertified stove | 1 | cords | Cost of electricity | 59.3 |
| 3143733 | Phone | Y | Uncertified stove | 1.25 | cords | Cost of electricity | 59.3 |
| 3143893 | Web | N | None |   |   |   | 111.24 |
| 3145207 | Web | Y | Fireplace/insert | 0.5 | cords | Low-cost or free wood | 78.46 |
| 3146166 | Web | Y | Certified stove | 3.5 | ricks/face cords | Other | 55.36 |
| 3146981 | Mail | Y | Certified stove | 0.75 | cords | Cost of electricity | 78.21 |
| 3148600 | Web | Y | Fireplace/insert | 0.75 | cords | Cost of electricity | 140.62 |
| 3149838 | Phone | Y | Certified stove | 1.25 | cords | Prefer the heat / ambiance | 59.3 |
| 3151287 | Web | Y | Certified stove | 13 | ricks/face cords | Cost of electricity | 59.3 |
| 3153373 | Web | N | None |   |   |   | 435.37 |
| 3153853 | Mail | Y | Fireplace/insert | 0.75 | cords | Low-cost or free wood | 55.36 |
| 3153973 | Mail | N | None |   |   |   | 111.24 |
| 3154160 | Web | N | None |   |   |   | 239.06 |
| 3154589 | Web | N | None |   |   |   | 111.24 |
| 3155345 | Web | Y | Uncertified stove | 1 | cords | Cost of electricity | 59.3 |
| 3156148 | Mail | N | None |   |   |   | 435.37 |
| 3156450 | Web | Y | Pellet stove | 0.5 | tons pellets | Low-cost or free wood | 265.26 |

… (846 more rows in the original file)

## kaplan\_handout\_rates\_and\_smoke.pdf

[Open the file](inputs/kaplan_handout_rates_and_smoke.pdf) · PDF, 60 KB

```
Higher rates, dirtier winters
Walter Kaplan, Rogue Valley Clean Winter Air Coalition. Handed out at the Air Quality Advisory
Committee, June 11, 2026.
When electricity costs more, people go back to the wood stove. The numbers from the last ten winters
show it.
•  Table Rock's winter heating rate averaged 11.3 cents in the first three winters and 16.4 cents in the
last three. That is up 45 percent.
•  Winter PM2.5 at the Medford monitor averaged 9.8 in the first three winters and 14.3 in the last
three. That is up 45 percent.
•  The two move together. The correlation is 0.96. Each extra cent on the rate goes with 0.9 µg/m³
more smoke.
•  The utility's own survey shows the average wood burner went from 1.6 cords in 2019 to 2.7 in 2025.
•  57 percent of wood burners in the 2025 survey say the main reason is the cost of electricity.
•  Yellow and Red burn advisory days went from 5 over the first three winters to 31 over the last three.
The mills are not the cause. One has closed and the rest report less pollution every year. What changed
is the price of heat.
Sources: Table Rock tariff sheets (Schedule 4V, over 1,000 kWh), county monitor data, Table Rock home heating survey.
```

## lr\_panel\_premises.xlsx

[Open the file](inputs/lr_panel_premises.xlsx) · Excel workbook, 61 KB

**Sheet: Read me**

- Residential Load Research Panel, 2016 cohort
- Contact: J. Gomez, Load Research. Extract LR-2026-31, pulled 8/5/2026.
- 1,200 premises, stratified random sample from the residential customer file. Primary heat and wood device come from the recruitment interview in fall 2016 (or at replacement).
- expansion\_wt = residential customers in the stratum / sampled premises in the stratum. Customer counts are year-end 2025.
- 4V = Valley rate area. 4W = West rate area (the former Siskiyou Valley Electric Cooperative territory, acquired 2015).
- Bills are the four reads each winter that fall in December, January, February and March, so they cover usage from about early November to mid March. days = days of service up to the read date. read\_type A = actual, E = estimated (trued up on the next bill). kwh is net of any solar export.
- nem\_date = date net metering began, if any.

**Sheet: Premises**

| premise\_id | sched | zip | stratum | dwelling | sqft | primary\_heat | wood\_device | nem\_date | expansion\_wt | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 3100348 | 4W | 97527 | S17 | Single family | 1520 | Electric - resistance | Uncertified stove |   | 51 |   |
| 3100967 | 4V | 97525 | S14 | Single family | 1820 | Wood/pellet | Uncertified stove |   | 63.75 |   |
| 3100972 | 4V | 97504 | S02 | Manufactured | 1750 | Electric - heat pump | None |   | 173.25 |   |
| 3101150 | 4V | 97504 | S05 | Manufactured | 2520 | Natural gas | None |   | 324.55 |   |
| 3101543 | 4W | 97527 | S18 | Single family | 1650 | Electric - heat pump | Uncertified stove |   | 64.29 |   |
| 3104074 | 4W | 97526 | S18 | Single family | 1540 | Electric - heat pump | Pellet stove |   | 64.29 |   |
| 3104816 | 4V | 97501 | S02 | Manufactured | 1710 | Electric - heat pump | None |   | 173.25 |   |
| 3105390 | 4V | 97503 | S07 | Single family | 1520 | Wood/pellet | Uncertified stove |   | 74.12 |   |
| 3106211 | 4W | 97544 | S17 | Manufactured | 1960 | Electric - resistance | Certified stove |   | 51 |   |
| 3107144 | 4V | 97520 | S04 | Manufactured | 2080 | Electric - heat pump | Pellet stove |   | 51.55 |   |
| 3107261 | 4W | 97523 | S21 | Single family | 860 | Wood/pellet | Pellet stove |   | 147.86 |   |
| 3108123 | 4W | 97527 | S17 | Single family | 2430 | Electric - resistance | Certified stove |   | 51 |   |
| 3110070 | 4V | 97520 | S03 | Manufactured | 2570 | Electric - resistance | Certified stove |   | 43.5 |   |
| 3110891 | 4V | 97501 | S03 | Manufactured | 1910 | Electric - resistance | Certified stove | 2021-03-05 | 43.5 |   |
| 3110910 | 4V | 97501 | S02 | Manufactured | 1620 | Electric - heat pump | None |   | 173.25 |   |
| 3110981 | 4V | 97501 | S06 | Duplex/4-plex | 1820 | Natural gas | Certified stove |   | 148.24 |   |
| 3111047 | 4V | 97537 | S12 | Single family | 1950 | Natural gas | None |   | 147.33 |   |
| 3111357 | 4W | 97527 | S17 | Single family | 1390 | Electric - resistance | Certified stove |   | 51 |   |
| 3111384 | 4V | 97501 | S01 | Duplex/4-plex | 890 | Electric - resistance | None |   | 179.45 |   |
| 3112558 | 4W | 97526 | S19 | Duplex/4-plex | 1450 | Natural gas | None |   | 191.25 |   |
| 3113472 | 4V | 97501 | S05 | Manufactured | 2020 | Natural gas | None |   | 324.55 |   |
| 3115377 | 4V | 97501 | S05 | Manufactured | 1380 | Natural gas | None |   | 324.55 |   |
| 3115431 | 4W | 97526 | S17 | Single family | 1950 | Electric - resistance | Uncertified stove |   | 51 |   |
| 3119543 | 4V | 97535 | S04 | Manufactured | 1800 | Electric - heat pump | Certified stove |   | 51.55 |   |
| 3120327 | 4V | 97501 | S02 | Duplex/4-plex | 1580 | Electric - heat pump | None |   | 173.25 |   |
| 3120365 | 4W | 97523 | S17 | Single family | 1970 | Electric - resistance | Uncertified stove | 2020-01-09 | 51 |   |
| 3120885 | 4V | 97501 | S05 | Duplex/4-plex | 1790 | Natural gas | None |   | 324.55 |   |
| 3121335 | 4W | 97527 | S17 | Single family | 1920 | Electric - resistance | Certified stove |   | 51 |   |
| 3122639 | 4W | 97526 | S17 | Manufactured | 1060 | Electric - resistance | Certified stove |   | 51 |   |
| 3123638 | 4V | 97501 | S04 | Manufactured | 2510 | Electric - heat pump | Uncertified stove |   | 51.55 |   |
| 3124266 | 4V | 97501 | S01 | Single family | 1470 | Electric - resistance | None |   | 179.45 |   |
| 3124633 | 4V | 97541 | S08 | Manufactured | 850 | Electric - resistance | None |   | 130.33 |   |
| 3124840 | 4V | 97539 | S10 | Single family | 2140 | Electric - resistance | Uncertified stove |   | 47.81 |   |
| 3126056 | 4V | 97502 | S02 | Single family | 1420 | Electric - heat pump | None |   | 173.25 |   |
| 3126657 | 4V | 97504 | S02 | Single family | 1280 | Electric - heat pump | None |   | 173.25 |   |
| 3126999 | 4V | 97502 | S07 | Single family | 2070 | Wood/pellet | Certified stove |   | 74.12 |   |
| 3127514 | 4W | 97527 | S21 | Single family | 1290 | Wood/pellet | Certified stove |   | 147.86 |   |
| 3127898 | 4V | 97504 | S01 | Duplex/4-plex | 1460 | Electric - resistance | None | 2018-12-19 | 179.45 |   |
| 3128131 | 4V | 97541 | S08 | Duplex/4-plex | 870 | Electric - resistance | None |   | 130.33 |   |
| 3129257 | 4V | 97502 | S01 | Single family | 1770 | Electric - resistance | None |   | 179.45 |   |
| 3129749 | 4W | 97526 | S18 | Manufactured | 1880 | Electric - heat pump | Uncertified stove |   | 64.29 |   |
| 3130316 | 4V | 97539 | S14 | Single family | 1230 | Wood/pellet | Certified stove |   | 63.75 |   |
| 3130596 | 4V | 97501 | S05 | Single family | 2160 | Natural gas | None |   | 324.55 |   |
| 3132020 | 4V | 97520 | S01 | Single family | 1460 | Electric - resistance | None |   | 179.45 |   |
| 3133883 | 4W | 97526 | S21 | Single family | 1070 | Wood/pellet | Uncertified stove |   | 147.86 |   |
| 3134069 | 4W | 97526 | S17 | Single family | 1160 | Electric - resistance | Uncertified stove |   | 51 |   |
| 3134821 | 4W | 97523 | S15 | Single family | 1700 | Electric - resistance | None |   | 95.19 |   |
| 3135789 | 4V | 97520 | S06 | Duplex/4-plex | 1560 | Natural gas | Fireplace/insert |   | 148.24 |   |
| 3135820 | 4W | 97526 | S17 | Manufactured | 1350 | Electric - resistance | Pellet stove |   | 51 |   |
| 3136503 | 4V | 97502 | S02 | Duplex/4-plex | 2430 | Electric - heat pump | None |   | 173.25 |   |
| 3136560 | 4W | 97523 | S15 | Manufactured | 1620 | Electric - resistance | None |   | 95.19 |   |
| 3137040 | 4V | 97535 | S03 | Duplex/4-plex | 1850 | Electric - resistance | Pellet stove |   | 43.5 |   |
| 3138094 | 4W | 97527 | S19 | Single family | 1670 | Natural gas | None |   | 191.25 |   |
| 3140499 | 4W | 97527 | S16 | Single family | 1180 | Electric - heat pump | None |   | 86.54 |   |
| 3140985 | 4V | 97504 | S02 | Single family | 1820 | Electric - heat pump | None |   | 173.25 |   |
| 3143461 | 4W | 97527 | S17 | Single family | 1910 | Electric - resistance | Uncertified stove |   | 51 |   |
| 3143733 | 4W | 97527 | S17 | Manufactured | 1930 | Electric - resistance | Uncertified stove |   | 51 |   |
| 3143893 | 4W | 97527 | S15 | Single family | 2150 | Electric - resistance | None |   | 95.19 |   |
| 3145207 | 4V | 97539 | S13 | Single family | 2680 | Natural gas | Fireplace/insert |   | 72.86 | Replacement recruit, in panel from fall 2019 |

… (1,141 more rows in the original file)

**Sheet: Strata**

| Sample design |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| stratum | zip\_group | sched | primary\_heat | wood\_device\_present | customers | sampled |
| S01 | 1 | 4V | Electric - resistance | No | 19740 | 110 |
| S02 | 1 | 4V | Electric - heat pump | No | 13860 | 80 |
| S03 | 1 | 4V | Electric - resistance | Yes | 4872 | 112 |
| S04 | 1 | 4V | Electric - heat pump | Yes | 2268 | 44 |
| S05 | 1 | 4V | Natural gas | No | 35700 | 110 |
| S06 | 1 | 4V | Natural gas | Yes | 5040 | 34 |
| S07 | 1 | 4V | Wood/pellet | Yes | 2520 | 34 |
| S08 | 2 | 4V | Electric - resistance | No | 3910 | 30 |
| S09 | 2 | 4V | Electric - heat pump | No | 2380 | 24 |
| S10 | 2 | 4V | Electric - resistance | Yes | 2295 | 48 |
| S11 | 2 | 4V | Electric - heat pump | Yes | 935 | 18 |
| S12 | 2 | 4V | Natural gas | No | 4420 | 30 |
| S13 | 2 | 4V | Natural gas | Yes | 1020 | 14 |
| S14 | 2 | 4V | Wood/pellet | Yes | 2040 | 32 |
| S15 | 3 | 4W | Electric - resistance | No | 9900 | 104 |
| S16 | 3 | 4W | Electric - heat pump | No | 4500 | 52 |
| S17 | 3 | 4W | Electric - resistance | Yes | 7650 | 150 |
| S18 | 3 | 4W | Electric - heat pump | Yes | 2700 | 42 |
| S19 | 3 | 4W | Natural gas | No | 7650 | 40 |
| S20 | 3 | 4W | Natural gas | Yes | 2250 | 22 |
| S21 | 3 | 4W | Wood/pellet | Yes | 10350 | 70 |

**Sheet: Zip groups**

| Zip groups used in the design |   |   |
|---|---|---|
| zip\_group | ZIP codes | customers |
| 1 | 97501, 97502, 97503, 97504, 97520, 97524, 97530, 97535, 97540 | 84000 |
| 2 | 97522, 97525, 97536, 97537, 97539, 97541 | 17000 |
| 3 | 97523, 97526, 97527, 97532, 97538, 97543, 97544 | 45000 |

## lr\_panel\_winter\_bills\_2016-2026.csv

[Open the file](inputs/lr_panel_winter_bills_2016-2026.csv) · CSV table, 1.7 MB

| premise\_id | sched | read\_date | days | kwh | read\_type | bill\_amt |
|---|---|---|---|---|---|---|
| 3100348 | 4W | 2016-12-26 | 30 | 1657 | A | 146.18 |
| 3100348 | 4W | 2017-01-24 | 29 | 1364 | A | 122.88 |
| 3100348 | 4W | 2017-02-25 | 32 | 1073 | A | 99.74 |
| 3100348 | 4W | 2017-03-25 | 28 | 719 | A | 71.59 |
| 3100348 | 4W | 2017-12-26 | 30 | 1087 | A | 102.2 |
| 3100348 | 4W | 2018-01-25 | 30 | 1212 | A | 114.59 |
| 3100348 | 4W | 2018-02-24 | 30 | 1161 | A | 110.92 |
| 3100348 | 4W | 2018-03-26 | 30 | 864 | A | 86.24 |
| 3100348 | 4W | 2018-12-27 | 32 | 1049 | A | 101.61 |
| 3100348 | 4W | 2019-01-25 | 29 | 1171 | A | 109.76 |
| 3100348 | 4W | 2019-02-25 | 31 | 1070 | A | 101.16 |
| 3100348 | 4W | 2019-03-26 | 29 | 621 | A | 64.76 |
| 3100348 | 4W | 2019-12-25 | 33 | 1005 | A | 95.89 |
| 3100348 | 4W | 2020-01-27 | 33 | 1302 | A | 124.93 |
| 3100348 | 4W | 2020-02-27 | 31 | 1072 | A | 105.58 |
| 3100348 | 4W | 2020-03-24 | 26 | 738 | A | 76.98 |
| 3100348 | 4W | 2020-12-25 | 31 | 1093 | A | 109.54 |
| 3100348 | 4W | 2021-01-27 | 33 | 896 | A | 94.64 |
| 3100348 | 4W | 2021-02-26 | 30 | 768 | A | 83.63 |
| 3100348 | 4W | 2021-03-24 | 26 | 794 | A | 86.01 |
| 3100348 | 4W | 2021-12-27 | 29 | 840 | A | 90.22 |
| 3100348 | 4W | 2022-01-24 | 28 | 822 | A | 91.49 |
| 3100348 | 4W | 2022-02-25 | 32 | 956 | A | 104.97 |
| 3100348 | 4W | 2022-03-27 | 30 | 792 | A | 89.26 |
| 3100348 | 4W | 2022-12-25 | 32 | 1216 | A | 134.34 |
| 3100348 | 4W | 2023-01-26 | 32 | 1199 | A | 146.94 |
| 3100348 | 4W | 2023-02-24 | 29 | 829 | A | 105.09 |
| 3100348 | 4W | 2023-03-26 | 30 | 815 | A | 103.52 |
| 3100348 | 4W | 2023-12-27 | 33 | 1106 | A | 135.6 |
| 3100348 | 4W | 2024-01-26 | 30 | 855 | A | 119.82 |
| 3100348 | 4W | 2024-02-25 | 30 | 723 | A | 105.16 |
| 3100348 | 4W | 2024-03-24 | 28 | 554 | A | 83.23 |
| 3100348 | 4W | 2024-12-24 | 30 | 778 | A | 112.3 |
| 3100348 | 4W | 2025-01-24 | 31 | 919 | A | 138.81 |
| 3100348 | 4W | 2025-02-27 | 34 | 896 | A | 138.43 |
| 3100348 | 4W | 2025-03-24 | 25 | 540 | A | 88.34 |
| 3100348 | 4W | 2025-12-25 | 29 | 925 | A | 143.27 |
| 3100348 | 4W | 2026-01-24 | 30 | 806 | A | 128.21 |
| 3100348 | 4W | 2026-02-24 | 31 | 669 | A | 108.97 |
| 3100348 | 4W | 2026-03-26 | 30 | 716 | A | 115.75 |
| 3100967 | 4V | 2016-12-17 | 31 | 1296 | A | 120.26 |
| 3100967 | 4V | 2017-01-20 | 34 | 1359 | A | 123.85 |
| 3100967 | 4V | 2017-02-17 | 28 | 961 | A | 85.72 |
| 3100967 | 4V | 2017-03-17 | 28 | 944 | A | 83.78 |
| 3100967 | 4V | 2017-12-20 | 31 | 1155 | A | 106.39 |
| 3100967 | 4V | 2018-01-20 | 31 | 1224 | A | 116.48 |
| 3100967 | 4V | 2018-02-19 | 30 | 963 | A | 89.43 |
| 3100967 | 4V | 2018-03-18 | 27 | 730 | A | 70.16 |
| 3100967 | 4V | 2018-12-19 | 30 | 924 | A | 86.21 |
| 3100967 | 4V | 2019-01-19 | 31 | 1265 | A | 121.19 |
| 3100967 | 4V | 2019-02-20 | 32 | 1390 | A | 133.43 |
| 3100967 | 4V | 2019-03-19 | 27 | 904 | A | 82.83 |
| 3100967 | 4V | 2019-12-18 | 32 | 1282 | A | 121.63 |
| 3100967 | 4V | 2020-01-20 | 33 | 1332 | A | 129.08 |
| 3100967 | 4V | 2020-02-18 | 29 | 1020 | A | 98.25 |
| 3100967 | 4V | 2020-03-18 | 29 | 803 | A | 77.94 |
| 3100967 | 4V | 2020-12-19 | 31 | 1287 | A | 130.48 |
| 3100967 | 4V | 2021-01-17 | 29 | 1145 | A | 116.52 |
| 3100967 | 4V | 2021-02-18 | 32 | 944 | A | 93.34 |

… (47,376 more rows in the original file)

## medford\_pm25\_daily\_nov-feb.csv

[Open the file](inputs/medford_pm25_daily_nov-feb.csv) · CSV table, 48 KB

| date | site\_id | poc | method\_code | pm25\_24h\_ugm3 | qualifier | burn\_advisory |
|---|---|---|---|---|---|---|
| 2016-11-01 | 41-029-0147 | 1 | 145 | 8.9 |   | Green |
| 2016-11-02 | 41-029-0147 | 1 | 145 | 6.2 |   | Green |
| 2016-11-03 | 41-029-0147 | 1 | 145 | 11.4 |   | Green |
| 2016-11-04 | 41-029-0147 | 1 | 145 | 7.7 |   | Green |
| 2016-11-05 | 41-029-0147 | 1 | 145 | 9.4 |   | Green |
| 2016-11-06 | 41-029-0147 | 1 | 145 | 7.9 |   | Green |
| 2016-11-07 | 41-029-0147 | 1 | 145 | 6.8 |   | Green |
| 2016-11-08 | 41-029-0147 | 1 | 145 | 6.2 |   | Green |
| 2016-11-09 | 41-029-0147 | 1 | 145 | 6.5 |   | Green |
| 2016-11-10 | 41-029-0147 | 1 | 145 | 8.0 |   | Green |
| 2016-11-11 | 41-029-0147 | 1 | 145 | 9.6 |   | Green |
| 2016-11-12 | 41-029-0147 | 1 | 145 | 10.0 |   | Green |
| 2016-11-13 | 41-029-0147 | 1 | 145 | 16.5 |   | Green |
| 2016-11-14 | 41-029-0147 | 1 | 145 | 13.5 |   | Green |
| 2016-11-15 | 41-029-0147 | 1 | 145 | 19.3 |   | Green |
| 2016-11-16 | 41-029-0147 | 1 | 145 | 15.3 |   | Green |
| 2016-11-17 | 41-029-0147 | 1 | 145 | 11.7 |   | Green |
| 2016-11-18 | 41-029-0147 | 1 | 145 | 7.2 |   | Green |
| 2016-11-19 | 41-029-0147 | 1 | 145 | 6.7 |   | Green |
| 2016-11-20 | 41-029-0147 | 1 | 145 | 6.0 |   | Green |
| 2016-11-21 | 41-029-0147 | 1 | 145 | 6.2 |   | Green |
| 2016-11-22 | 41-029-0147 | 1 | 145 | 11.1 |   | Green |
| 2016-11-23 | 41-029-0147 | 1 | 145 | 11.1 |   | Green |
| 2016-11-24 | 41-029-0147 | 1 | 145 | 13.1 |   | Green |
| 2016-11-25 | 41-029-0147 | 1 | 145 | 7.5 |   | Green |
| 2016-11-26 | 41-029-0147 | 1 | 145 | 8.6 |   | Green |
| 2016-11-27 | 41-029-0147 | 1 | 145 | 11.4 |   | Green |
| 2016-11-28 | 41-029-0147 | 1 | 145 | 9.5 |   | Green |
| 2016-11-29 | 41-029-0147 | 1 | 145 | 8.6 |   | Green |
| 2016-11-30 | 41-029-0147 | 1 | 145 | 8.0 |   | Green |
| 2016-12-01 | 41-029-0147 | 1 | 145 | 5.8 |   | Green |
| 2016-12-02 | 41-029-0147 | 1 | 145 | 7.6 |   | Green |
| 2016-12-03 | 41-029-0147 | 1 | 145 | 7.2 |   | Green |
| 2016-12-04 | 41-029-0147 | 1 | 145 | 9.6 |   | Green |
| 2016-12-05 | 41-029-0147 | 1 | 145 | 11.8 |   | Green |
| 2016-12-06 | 41-029-0147 | 1 | 145 | 10.9 |   | Green |
| 2016-12-07 | 41-029-0147 | 1 | 145 | 8.2 |   | Green |
| 2016-12-08 | 41-029-0147 | 1 | 145 | 7.0 |   | Green |
| 2016-12-09 | 41-029-0147 | 1 | 145 | 10.1 |   | Green |
| 2016-12-10 | 41-029-0147 | 1 | 145 | 16.3 |   | Green |
| 2016-12-11 | 41-029-0147 | 1 | 145 | 14.3 |   | Green |
| 2016-12-12 | 41-029-0147 | 1 | 145 | 6.3 |   | Green |
| 2016-12-13 | 41-029-0147 | 1 | 145 | 5.2 |   | Green |
| 2016-12-14 | 41-029-0147 | 1 | 145 | 6.0 |   | Green |
| 2016-12-15 | 41-029-0147 | 1 | 145 | 7.3 |   | Green |
| 2016-12-16 | 41-029-0147 | 1 | 145 | 11.5 |   | Green |
| 2016-12-17 | 41-029-0147 | 1 | 145 | 14.0 |   | Green |
| 2016-12-18 | 41-029-0147 | 1 | 145 | 11.2 |   | Green |
| 2016-12-19 | 41-029-0147 | 1 | 145 | 12.6 |   | Green |
| 2016-12-20 | 41-029-0147 | 1 | 145 | 13.7 |   | Green |
| 2016-12-21 | 41-029-0147 | 1 | 145 | 9.2 |   | Green |
| 2016-12-22 | 41-029-0147 | 1 | 145 | 11.2 |   | Green |
| 2016-12-23 | 41-029-0147 | 1 | 145 | 5.5 |   | Green |
| 2016-12-24 | 41-029-0147 | 1 | 145 | 6.2 |   | Green |
| 2016-12-25 | 41-029-0147 | 1 | 145 | 8.4 |   | Green |
| 2016-12-26 | 41-029-0147 | 1 | 145 | 9.8 |   | Green |
| 2016-12-27 | 41-029-0147 | 1 | 145 | 8.7 |   | Green |
| 2016-12-28 | 41-029-0147 | 1 | 145 | 5.9 |   | Green |
| 2016-12-29 | 41-029-0147 | 1 | 145 | 7.6 |   | Green |

… (1,154 more rows in the original file)

## price\_series\_monthly.csv

[Open the file](inputs/price_series_monthly.csv) · CSV table, 3 KB

| month | cpi\_u\_west\_1982\_84\_100 | firewood\_usd\_per\_cord\_delivered | residential\_gas\_usd\_per\_therm |
|---|---|---|---|
| 2016-10 | 249.2 | 195 | 0.967 |
| 2016-11 | 249.7 | 200 | 0.952 |
| 2016-12 | 250.1 | 195 | 0.959 |
| 2017-01 | 250.8 | 190 | 0.958 |
| 2017-02 | 251.4 | 190 | 0.959 |
| 2017-03 | 252.0 | 200 | 0.948 |
| 2017-04 | 252.6 | 200 | 0.959 |
| 2017-05 | 253.2 | 190 | 0.972 |
| 2017-06 | 253.8 | 190 | 0.964 |
| 2017-07 | 254.5 | 200 | 0.941 |
| 2017-08 | 255.1 | 195 | 0.951 |
| 2017-09 | 255.7 | 200 | 0.939 |
| 2017-10 | 256.4 | 200 | 0.942 |
| 2017-11 | 257.0 | 195 | 0.932 |
| 2017-12 | 257.6 | 195 | 0.927 |
| 2018-01 | 258.3 | 195 | 0.954 |
| 2018-02 | 258.9 | 200 | 0.939 |
| 2018-03 | 259.5 | 205 | 0.942 |
| 2018-04 | 260.1 | 195 | 0.959 |
| 2018-05 | 260.8 | 200 | 0.936 |
| 2018-06 | 261.4 | 195 | 0.954 |
| 2018-07 | 262.0 | 200 | 0.924 |
| 2018-08 | 262.7 | 200 | 0.907 |
| 2018-09 | 263.3 | 200 | 0.915 |
| 2018-10 | 264.0 | 210 | 0.907 |
| 2018-11 | 264.6 | 210 | 0.923 |
| 2018-12 | 265.2 | 200 | 0.92 |
| 2019-01 | 265.8 | 205 | 0.906 |
| 2019-02 | 266.4 | 210 | 0.931 |
| 2019-03 | 267.0 | 210 | 0.926 |
| 2019-04 | 267.7 | 205 | 0.919 |
| 2019-05 | 268.3 | 210 | 0.924 |
| 2019-06 | 268.9 | 200 | 0.929 |
| 2019-07 | 269.5 | 210 | 0.912 |
| 2019-08 | 270.1 | 220 | 0.906 |
| 2019-09 | 270.8 | 210 | 0.895 |
| 2019-10 | 271.4 | 215 | 0.899 |
| 2019-11 | 272.0 | 215 | 0.909 |
| 2019-12 | 272.6 | 220 | 0.913 |
| 2020-01 | 273.0 | 215 | 0.918 |
| 2020-02 | 273.4 | 215 | 0.912 |
| 2020-03 | 273.8 | 210 | 0.905 |
| 2020-04 | 274.2 | 210 | 0.91 |
| 2020-05 | 274.6 | 220 | 0.908 |
| 2020-06 | 275.0 | 215 | 0.907 |
| 2020-07 | 275.4 | 225 | 0.929 |
| 2020-08 | 275.8 | 235 | 0.941 |
| 2020-09 | 276.2 | 230 | 0.919 |
| 2020-10 | 276.6 | 230 | 0.936 |
| 2020-11 | 277.0 | 230 | 0.914 |
| 2020-12 | 277.6 | 235 | 0.928 |
| 2021-01 | 279.1 | 225 | 0.935 |
| 2021-02 | 280.7 | 225 | 0.942 |
| 2021-03 | 282.2 | 230 | 0.947 |
| 2021-04 | 283.9 | 235 | 0.93 |
| 2021-05 | 285.5 | 225 | 0.928 |
| 2021-06 | 287.1 | 225 | 0.93 |
| 2021-07 | 288.7 | 255 | 1.07 |
| 2021-08 | 290.4 | 260 | 1.079 |

… (55 more rows in the original file)

## residential\_tariff\_history.pdf

[Open the file](inputs/residential_tariff_history.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
Table Rock Power   Residential rate history, Oregon   Compiled by Rates, January 2026
Page 1
Residential rate history, Schedules 4V and 4W, with adjustment schedules
Covers rates in effect from July 2016 to July 2026. Compiled from canceled and current tariff sheets. All energy
charges are in cents per kWh.
Schedule 4V. Residential service, Valley rate area
Available to single-family and individually metered multi-family dwellings in the Valley rate area.
Effective
Advice No.
Basic charge
($/month)
First 1,000 kWh
(cents/kWh)
Over 1,000 kWh
(cents/kWh)
01/01/2016
15-019
9.50
8.35
11.05
01/01/2018
17-022
9.50
8.62
11.38
01/01/2020
19-017
9.50
8.96
11.79
01/01/2021
20-020
10.00
9.08
11.92
01/01/2022
21-024
10.00
9.64
12.55
01/01/2023
22-026
11.00
10.87
13.94
01/01/2024
23-021
11.00
12.31
15.42
01/01/2025
24-019
12.00
13.72
16.71
01/01/2026
25-023
12.00
14.18
17.06
Block size. The 1,000 kWh block is for a 30-day billing month. It is prorated by days of service.
Minimum charge. The basic charge.
Adjustments. Schedules 91, 95 and 98 apply in addition to the charges above.
Rate changes within a billing period. Charges are prorated by days of service before and after the effective
date.

--- page 2 of 3 ---
Table Rock Power   Residential rate history, Oregon   Compiled by Rates, January 2026
Page 2
Schedule 4W. Residential service, West rate area
Available to single-family and individually metered multi-family dwellings in the territory of the former Siskiyou
Valley Electric Cooperative.
Effective
Advice No.
Basic charge
($/month)
First 1,000 kWh
(cents/kWh)
Over 1,000 kWh
(cents/kWh)
01/01/2016
15-020
14.00
7.72
7.72
01/01/2018
17-023
14.00
7.95
7.95
01/01/2020
19-018
14.00
8.31
9.02
01/01/2021
20-021
13.00
8.78
10.14
01/01/2022
21-025
13.00
9.55
11.86
01/01/2023
22-027
12.00
10.74
13.52
01/01/2024
23-021
11.00
12.31
15.42
01/01/2025
24-019
12.00
13.72
16.71
01/01/2026
25-023
12.00
14.18
17.06
Transition. Under the 2015 acquisition order, West rates moved to the Valley schedule in steps from 2020. The
two schedules have been identical since January 1, 2024. The schedule codes are kept for billing.
Block size, minimum charge, adjustments and proration are as in Schedule 4V, except as noted in Schedule 98.

--- page 3 of 3 ---
Table Rock Power   Residential rate history, Oregon   Compiled by Rates, January 2026
Page 3
Schedule 91. Public purpose charge
3.0 percent of the total of the basic charge, energy charges and Schedules 95 and 98. Unchanged over the period.
Schedule 95. Power cost adjustment
Applies to every kWh under Schedules 4V and 4W.
Effective
Cents/kWh
07/01/2016
0.00
07/01/2017
+0.12
01/01/2019
-0.08
07/01/2020
+0.10
01/01/2022
+0.35
01/01/2023
+0.72
01/01/2024
+0.95
01/01/2025
+0.60
01/01/2026
+0.42
Schedule 98. Residential exchange credit
Credit on the first 1,000 kWh of each 30-day billing month, prorated by days of service. Schedule 4V throughout.
Schedule 4W from January 1, 2022. West load was served under a preference contract and was not eligible before
that date.
Effective
Cents/kWh
10/01/2015
-0.78
10/01/2017
-0.71
10/01/2019
-0.64
10/01/2021
-0.60
10/01/2023
-0.66
10/01/2025
-0.58
```

## weather\_daily\_nov-mar.csv

[Open the file](inputs/weather_daily_nov-mar.csv) · CSV table, 44 KB

| date | tavg\_f\_medford | tavg\_f\_cave\_junction | medford\_ventilation\_index | medford\_wind\_mph |
|---|---|---|---|---|
| 2016-11-01 | 46.3 | 46.4 | 990 | 2.1 |
| 2016-11-02 | 51.3 | 53.4 | 1280 | 2.6 |
| 2016-11-03 | 44.6 | 47.2 | 1130 | 2.5 |
| 2016-11-04 | 42.9 | 43.1 | 1120 | 3.3 |
| 2016-11-05 | 38.5 | 39.9 | 1130 | 2.2 |
| 2016-11-06 | 41.0 | 41.7 | 1830 | 4.9 |
| 2016-11-07 | 43.1 | 42.3 | 1730 | 3.0 |
| 2016-11-08 | 38.8 | 39.9 | 2930 | 5.6 |
| 2016-11-09 | 34.4 | 35.2 | 2720 | 6.0 |
| 2016-11-10 | 36.1 | 34.6 | 1360 | 2.5 |
| 2016-11-11 | 36.3 | 38.7 | 940 | 3.7 |
| 2016-11-12 | 39.5 | 37.9 | 930 | 4.9 |
| 2016-11-13 | 45.2 | 46.3 | 520 | 2.0 |
| 2016-11-14 | 44.7 | 43.8 | 490 | 2.5 |
| 2016-11-15 | 46.6 | 46.1 | 320 | 1.7 |
| 2016-11-16 | 44.5 | 44.2 | 520 | 2.2 |
| 2016-11-17 | 39.4 | 41.1 | 910 | 2.7 |
| 2016-11-18 | 40.8 | 39.6 | 1330 | 3.0 |
| 2016-11-19 | 44.1 | 44.6 | 870 | 3.3 |
| 2016-11-20 | 41.0 | 44.1 | 840 | 3.4 |
| 2016-11-21 | 43.5 | 43.2 | 1210 | 3.2 |
| 2016-11-22 | 40.8 | 41.5 | 900 | 4.2 |
| 2016-11-23 | 38.4 | 40.2 | 760 | 3.5 |
| 2016-11-24 | 38.5 | 38.3 | 800 | 3.2 |
| 2016-11-25 | 45.5 | 47.0 | 760 | 2.2 |
| 2016-11-26 | 43.3 | 43.0 | 980 | 4.8 |
| 2016-11-27 | 39.5 | 41.3 | 850 | 3.9 |
| 2016-11-28 | 39.8 | 40.6 | 1180 | 1.9 |
| 2016-11-29 | 35.8 | 35.1 | 1720 | 2.9 |
| 2016-11-30 | 35.9 | 38.7 | 1460 | 3.2 |
| 2016-12-01 | 39.6 | 40.1 | 1600 | 4.7 |
| 2016-12-02 | 42.8 | 43.2 | 1450 | 4.8 |
| 2016-12-03 | 41.8 | 41.2 | 1400 | 3.2 |
| 2016-12-04 | 38.0 | 38.0 | 1820 | 4.2 |
| 2016-12-05 | 35.9 | 36.5 | 930 | 3.5 |
| 2016-12-06 | 43.1 | 44.1 | 940 | 2.1 |
| 2016-12-07 | 38.3 | 40.6 | 1770 | 4.5 |
| 2016-12-08 | 37.3 | 36.1 | 2030 | 3.8 |
| 2016-12-09 | 35.1 | 35.3 | 1400 | 3.7 |
| 2016-12-10 | 30.8 | 33.3 | 620 | 2.4 |
| 2016-12-11 | 29.9 | 30.8 | 710 | 1.9 |
| 2016-12-12 | 34.7 | 36.0 | 1850 | 3.1 |
| 2016-12-13 | 32.4 | 35.5 | 2020 | 4.2 |
| 2016-12-14 | 32.1 | 33.3 | 1440 | 3.7 |
| 2016-12-15 | 29.1 | 30.6 | 730 | 2.5 |
| 2016-12-16 | 29.2 | 29.8 | 540 | 3.0 |
| 2016-12-17 | 31.6 | 34.9 | 530 | 2.1 |
| 2016-12-18 | 37.2 | 39.5 | 720 | 1.9 |
| 2016-12-19 | 37.8 | 37.5 | 1210 | 3.0 |
| 2016-12-20 | 39.4 | 40.9 | 1120 | 3.0 |
| 2016-12-21 | 38.6 | 37.6 | 1030 | 3.0 |
| 2016-12-22 | 41.7 | 44.0 | 1350 | 4.6 |
| 2016-12-23 | 41.6 | 43.4 | 1590 | 4.2 |
| 2016-12-24 | 38.8 | 39.3 | 1570 | 4.8 |
| 2016-12-25 | 34.1 | 34.2 | 2030 | 4.9 |
| 2016-12-26 | 35.4 | 33.4 | 1650 | 3.6 |
| 2016-12-27 | 37.9 | 39.7 | 1370 | 4.5 |
| 2016-12-28 | 37.0 | 37.6 | 1810 | 3.7 |
| 2016-12-29 | 37.6 | 37.8 | 1060 | 3.3 |

… (1,453 more rows in the original file)
