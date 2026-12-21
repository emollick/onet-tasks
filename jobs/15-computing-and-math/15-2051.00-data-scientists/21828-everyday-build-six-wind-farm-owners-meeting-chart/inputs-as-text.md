# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-01-15\_GWest\_owners\_meeting\_charts.eml

[Open the file](inputs/2026-01-15_GWest_owners_meeting_charts.eml) · email, 2 KB

```
From: Glenda West <gwest@tresnoriasenergy.com>
To: Svetlana Gibson <svetlana@anacuawind.com>
Cc: Duane Nakamura <dnakamura@tresnoriasenergy.com>
Date: Thu, 15 Jan 2026 10:42:17 -0600
Subject: Palo Blanco: charts for the owners meeting 1/22

Svetlana,

Annual owners meeting is Thursday January 22, 2:00 pm, our conference room. Eleven partners. Most are ranchers and a couple of doctors, so they know what a megawatt-hour is worth but not what a P50 is. I get about 25 minutes for operations and I'd like your charts to carry it. I'll do the talking.

These are the questions they will ask, in the order I want to take them:

1. Did we make our number in 2025? Month by month against budget, and where we ended the year.
2. Why not? How much was the wind, and how much was us or the grid.
3. Which turbines were down, and when. They all know T12 sat waiting on a crane in the spring. I want them to see the rest of the fleet too.
4. What broke? Lost energy by cause for the year, biggest first. Keep the substation and utility outages on there but make it plain those are not turbine problems.
5. Did the T07 repair work? Duane says it's a different machine since they corrected the blade B pitch in September. Show me before and after.
6. How does 2025 sit next to the last four years, and was the wind really that poor?

One slide for each, please. I'll drop them in behind my opening slides, so no cover page and no closing page.

Two practical things. The projector washes out pale colors. And Dwight Soto prints everything on the black and white laser at the ranch and reads from that, so it has to make sense without color.

Could I have them by end of day Wednesday the 21st?

Thank you,
Glenda

Glenda West
Asset Manager, Tres Norias Energy Partners
Palo Blanco Wind Project
```

## AWA\_chart\_standards\_rev4.docx

[Open the file](inputs/AWA_chart_standards_rev4.docx) · Word document, 37 KB

Anacua Wind Analytics, McAllen TX. Rev 4, August 2025. Owner: Melissa Oliver. Applies to anything with a chart that leaves the office.

#### Slide

- Use AWA_chart_template.pptx, layout "Chart". 16:9. Do not move the placeholders.

- Headline: one full sentence that says what the chart shows, with the number in it. Two lines at most.

- Subtitle: what is plotted, units, period.

- Source line: file or system the data came from, and any note a reader needs to read the chart correctly.

- Nothing else on the slide except the chart and its labels.

#### Colors

- A color means the same thing on every slide in a set.

| **Use**                    | **Name**   | **Hex**  | **Swatch** |
|----------------------------|------------|----------|------------|
| Actual / after / this year | Navy       | \#1F3A5F |            |
| Budget, reference          | Mid gray   | \#7A7A7A |            |
| Loss, below budget, before | Rust       | \#C0502E |            |
| Gain, above budget         | Teal       | \#2A8C82 |            |
| Site and grid causes       | Amber      | \#D9962B |            |
| Background context         | Light gray | \#BFC5CC |            |

#### Axes and labels

- Bars start at zero. A bridge (waterfall) may have a cut axis if the cut is marked on the chart and every step has its value printed.

- No second y-axis. Two measures get two panels on a shared x-axis.

- Four series or fewer: label them directly, no legend box.

- Smallest text in a chart is 12 pt at slide size. Source line may be 10 pt.

- Arial. Light horizontal gridlines only where a reader needs them.

- Heat maps print the value in the cell.

#### Units and rounding

- Site annual energy in GWh, one decimal. Months, turbines and events in MWh, no decimals, comma separator.

- Percent and availability to one decimal on slides. Whole percent is fine inside heat map cells.

- Differences between two percentages are "points".

- Losses are shown as negative against budget in a bridge, and as positive MWh in a ranking of causes.

- Round for display only. Work from the unrounded tables.

#### Power curves

- 0.5 m/s bins centered on whole and half m/s. Show a bin only if it has at least 10 records in the period.

- Show the 10-minute points behind the bin means, light enough that the means read first.

- Always include the reference curve.

- State the shortfall as energy: sum of actual power over sum of reference power at the same wind speeds, minus one, all records in the period.

#### Files

- Name: Client-site_topic_yyyy-mm-dd, date of issue.

- Pictures placed at 200 dpi or better at final size. Native charts are fine too.

- Every picture gets alt text.

- PDF copy goes with every deck.

## AWA\_chart\_template.pptx

[Open the file](inputs/AWA_chart_template.pptx) · PowerPoint slides, 23 KB

**Slide 1**

Anacua Wind Analytics

‹#›

## PaloBlanco\_2025\_annual\_tables.xlsx

[Open the file](inputs/PaloBlanco_2025_annual_tables.xlsx) · Excel workbook, 21 KB

**Sheet: Notes**

| Palo Blanco Wind Project: 2025 annual tables |   |
|---|---|
| Prepared by | Matthew Murphy, Anacua Wind Analytics |
| Version | Final, 14 Jan 2026. Settlement statements through 31 Dec 2025 |
| Site | 18 turbines (T01–T18), 2.2 MW each, 39.6 MW, Starr County TX. COD Nov 2018 |
| Time | All times Central Standard, no daylight shift. 8,760 period hours in 2025 |
| Sheet | What is in it |
| Monthly | Site totals by month. Net MWh is at the revenue meter. Wind index is the energy in the wind relative to the long-term month (1.000 = normal). Curtailed is output ERCOT told the site to hold back because the transmission lines were full |
| Bridge | P50 budget to actual net, MWh, by month. Each step is the difference from what the budget already assumed. Minus = lost against budget |
| Turbine\_Month | 216 rows. Down hours are turbine outages only, scheduled service included. Site outages (utility line, substation) do not count against a turbine |
| Annual\_History | 2021–2025, same definitions every year |
| Ref\_Power\_Curve | Manufacturer curve at 1.225 kg/m3, 0.5 m/s steps |
| Codes | System codes used in the downtime log |
| Budget allowance | The P50 budget already allows for these losses, as % of the energy available at the actual wind: |
| Turbine downtime | 3.0% |
| Site outages | 0.5% |
| Curtailment | 2.0% |
| Electrical and other | 2.5% |
| Downtime log | Separate csv (site CMMS export, lost MWh added by us). Lost MWh there is the full loss for the event, not the loss beyond the budget allowance. Turbine = ALL is a site outage; its MWh is the whole-site loss |
| Month ends | Events that run over a month end are split at midnight in the Monthly and Turbine\_Month sheets. The log keeps them whole |
| T07 csv | 10-minute records, wind speed already normalised to 1.225 kg/m3. Downtime and curtailed records removed. "before" = 17 Jul to 15 Sep, "after" = 19 Sep to 17 Nov |
| Performance &amp; other | What is left after the other steps. Includes blade wear, pitch and yaw error, electrical losses over or under allowance |

**Sheet: Monthly**

| Month | P50 budget MWh | Actual net MWh | Wind index | Turbine downtime lost MWh | Site outage lost MWh | Curtailed MWh |
|---|---|---|---|---|---|---|
| 2025-01-01 | 10350 | 10655.3 | 1.012 | 205.3 | 0 | 138 |
| 2025-02-01 | 10120 | 9619.4 | 0.948 | 311.1 | 0 | 154.3 |
| 2025-03-01 | 12480 | 12292.3 | 1.041 | 463.7 | 182.2 | 740.7 |
| 2025-04-01 | 13260 | 11821.4 | 0.957 | 636.8 | 0 | 904.8 |
| 2025-05-01 | 13140 | 11328.7 | 0.929 | 934.9 | 59.5 | 536.4 |
| 2025-06-01 | 11720 | 11391.1 | 0.972 | 179.7 | 0 | 402 |
| 2025-07-01 | 10560 | 9523.3 | 0.934 | 231.8 | 632 | 0 |
| 2025-08-01 | 8690 | 8225.7 | 0.951 | 464 | 0 | 0 |
| 2025-09-01 | 7640 | 7686.6 | 0.986 | 151.9 | 0 | 72.4 |
| 2025-10-01 | 9020 | 9165.6 | 1.018 | 326.2 | 36 | 150.6 |
| 2025-11-01 | 10010 | 9818.9 | 0.961 | 225.6 | 0 | 93.6 |
| 2025-12-01 | 10210 | 9730.6 | 0.938 | 190.8 | 0 | 169.3 |

**Sheet: Bridge**

| Month | P50 budget | Wind resource | Turbine downtime | Site outages | Curtailment | Performance &amp; other | Actual net |
|---|---|---|---|---|---|---|---|
| 2025-01-01 | 10350 | 124.2 | 136.2 | 56.9 | 89.7 | -101.7 | 10655.3 |
| 2025-02-01 | 10120 | -526.2 | 1.7 | 52.1 | 54.3 | -82.5 | 9619.4 |
| 2025-03-01 | 12480 | 511.7 | -40.1 | -111.6 | -458.3 | -89.4 | 12292.3 |
| 2025-04-01 | 13260 | -570.2 | -223 | 69 | -628.9 | -85.5 | 11821.4 |
| 2025-05-01 | 13140 | -932.9 | -536.8 | 6.8 | -271 | -77.4 | 11328.7 |
| 2025-06-01 | 11720 | -328.2 | 191.8 | 61.9 | -154.4 | -100 | 11391.1 |
| 2025-07-01 | 10560 | -697 | 89.8 | -578.4 | 214.4 | -65.5 | 9523.3 |
| 2025-08-01 | 8690 | -425.8 | -194.5 | 44.9 | 179.7 | -68.6 | 8225.7 |
| 2025-09-01 | 7640 | -107 | 93.7 | 40.9 | 91.4 | -72.4 | 7686.6 |
| 2025-10-01 | 9020 | 162.4 | -26.8 | 13.9 | 49 | -52.9 | 9165.6 |
| 2025-11-01 | 10010 | -390.4 | 88.1 | 52.3 | 115.5 | -56.6 | 9818.9 |
| 2025-12-01 | 10210 | -633 | 121.5 | 52 | 38.9 | -58.8 | 9730.6 |

**Sheet: Turbine\_Month**

| Turbine | Month | Period h | Turbine down h | Availability | Net MWh | Net CF |
|---|---|---|---|---|---|---|
| T01 | 2025-01-01 | 744 | 0 | 1 | 624 | 0.3812 |
| T01 | 2025-02-01 | 672 | 9 | 0.9866 | 566.5 | 0.3832 |
| T01 | 2025-03-01 | 744 | 6.33 | 0.9915 | 723 | 0.4417 |
| T01 | 2025-04-01 | 720 | 1.83 | 0.9975 | 699.4 | 0.4415 |
| T01 | 2025-05-01 | 744 | 2.33 | 0.9969 | 700.7 | 0.4281 |
| T01 | 2025-06-01 | 720 | 9.67 | 0.9866 | 659 | 0.416 |
| T01 | 2025-07-01 | 744 | 9.67 | 0.987 | 551.5 | 0.3369 |
| T01 | 2025-08-01 | 744 | 0 | 1 | 496.9 | 0.3036 |
| T01 | 2025-09-01 | 720 | 9.67 | 0.9866 | 450.1 | 0.2842 |
| T01 | 2025-10-01 | 744 | 0 | 1 | 537.9 | 0.3286 |
| T01 | 2025-11-01 | 720 | 94.17 | 0.8692 | 548.9 | 0.3465 |
| T01 | 2025-12-01 | 744 | 0 | 1 | 567.3 | 0.3466 |
| T02 | 2025-01-01 | 744 | 0 | 1 | 631 | 0.3855 |
| T02 | 2025-02-01 | 672 | 10.17 | 0.9849 | 565.7 | 0.3826 |
| T02 | 2025-03-01 | 744 | 106.83 | 0.8564 | 591.3 | 0.3613 |
| T02 | 2025-04-01 | 720 | 18.33 | 0.9745 | 709.8 | 0.4481 |
| T02 | 2025-05-01 | 744 | 2.33 | 0.9969 | 706.3 | 0.4315 |
| T02 | 2025-06-01 | 720 | 5.83 | 0.9919 | 659.1 | 0.4161 |
| T02 | 2025-07-01 | 744 | 42.5 | 0.9429 | 543.8 | 0.3322 |
| T02 | 2025-08-01 | 744 | 0 | 1 | 506.1 | 0.3092 |
| T02 | 2025-09-01 | 720 | 9.67 | 0.9866 | 455.7 | 0.2877 |
| T02 | 2025-10-01 | 744 | 0 | 1 | 551.9 | 0.3372 |
| T02 | 2025-11-01 | 720 | 12.83 | 0.9822 | 564.9 | 0.3566 |
| T02 | 2025-12-01 | 744 | 4.67 | 0.9937 | 571.5 | 0.3492 |
| T03 | 2025-01-01 | 744 | 134.5 | 0.8192 | 453.7 | 0.2772 |
| T03 | 2025-02-01 | 672 | 12.83 | 0.9809 | 550.1 | 0.3721 |
| T03 | 2025-03-01 | 744 | 0 | 1 | 719.6 | 0.4396 |
| T03 | 2025-04-01 | 720 | 20.83 | 0.9711 | 677.7 | 0.4278 |
| T03 | 2025-05-01 | 744 | 21.5 | 0.9711 | 653.6 | 0.3993 |
| T03 | 2025-06-01 | 720 | 0 | 1 | 653.7 | 0.4127 |
| T03 | 2025-07-01 | 744 | 0 | 1 | 549.6 | 0.3358 |
| T03 | 2025-08-01 | 744 | 60.83 | 0.9182 | 447.5 | 0.2734 |
| T03 | 2025-09-01 | 720 | 37.17 | 0.9484 | 432.9 | 0.2733 |
| T03 | 2025-10-01 | 744 | 1.33 | 0.9982 | 535.7 | 0.3273 |
| T03 | 2025-11-01 | 720 | 0 | 1 | 564.6 | 0.3564 |
| T03 | 2025-12-01 | 744 | 0 | 1 | 559.9 | 0.3421 |
| T04 | 2025-01-01 | 744 | 20.33 | 0.9727 | 577.9 | 0.3531 |
| T04 | 2025-02-01 | 672 | 8.5 | 0.9874 | 542.8 | 0.3672 |
| T04 | 2025-03-01 | 744 | 0 | 1 | 707.3 | 0.4321 |
| T04 | 2025-04-01 | 720 | 27 | 0.9625 | 667 | 0.4211 |
| T04 | 2025-05-01 | 744 | 0 | 1 | 673 | 0.4112 |
| T04 | 2025-06-01 | 720 | 24.83 | 0.9655 | 627.8 | 0.3963 |
| T04 | 2025-07-01 | 744 | 0 | 1 | 538.9 | 0.3292 |
| T04 | 2025-08-01 | 744 | 5.83 | 0.9922 | 472 | 0.2884 |
| T04 | 2025-09-01 | 720 | 10.5 | 0.9854 | 429.7 | 0.2713 |
| T04 | 2025-10-01 | 744 | 0 | 1 | 523.6 | 0.3199 |
| T04 | 2025-11-01 | 720 | 66.67 | 0.9074 | 428.1 | 0.2703 |
| T04 | 2025-12-01 | 744 | 0 | 1 | 543.2 | 0.3319 |
| T05 | 2025-01-01 | 744 | 9 | 0.9879 | 608.8 | 0.3719 |
| T05 | 2025-02-01 | 672 | 7.67 | 0.9886 | 563.1 | 0.3809 |
| T05 | 2025-03-01 | 744 | 0 | 1 | 720 | 0.4399 |
| T05 | 2025-04-01 | 720 | 34 | 0.9528 | 658.1 | 0.4155 |
| T05 | 2025-05-01 | 744 | 0 | 1 | 689.7 | 0.4214 |
| T05 | 2025-06-01 | 720 | 0 | 1 | 658.6 | 0.4158 |
| T05 | 2025-07-01 | 744 | 5.17 | 0.9931 | 550.9 | 0.3366 |
| T05 | 2025-08-01 | 744 | 478.33 | 0.3571 | 209.2 | 0.1278 |
| T05 | 2025-09-01 | 720 | 8 | 0.9889 | 446 | 0.2816 |
| T05 | 2025-10-01 | 744 | 2.67 | 0.9964 | 535 | 0.3269 |
| T05 | 2025-11-01 | 720 | 0 | 1 | 567 | 0.358 |

… (157 more rows in the original file)

**Sheet: Annual\_History**

| Year | P50 budget MWh | Actual net MWh | Wind index | Turbine availability | Curtailed MWh | Remark |
|---|---|---|---|---|---|---|
| 2021 | 127200 | 119962 | 0.985 | 0.9412 | 1904.6 | Feb winter storm: 9 days iced / no grid |
| 2022 | 127200 | 131318 | 1.046 | 0.9684 | 2241.9 |   |
| 2023 | 127200 | 127407 | 1.012 | 0.9722 | 2913.3 |   |
| 2024 | 127200 | 124872 | 0.994 | 0.9703 | 3480.2 | New transmission constraint from March |
| 2025 | 127200 | 121259 | 0.97 | 0.9689 | 3362.1 |   |

**Sheet: Ref\_Power\_Curve**

| Wind speed m/s | Power kW |
|---|---|
| 0 | 0 |
| 0.5 | 0 |
| 1 | 0 |
| 1.5 | 0 |
| 2 | 0 |
| 2.5 | 0 |
| 3 | 14 |
| 3.5 | 58 |
| 4 | 118 |
| 4.5 | 189 |
| 5 | 276 |
| 5.5 | 380 |
| 6 | 503 |
| 6.5 | 648 |
| 7 | 814 |
| 7.5 | 1003 |
| 8 | 1213 |
| 8.5 | 1437 |
| 9 | 1660 |
| 9.5 | 1857 |
| 10 | 2010 |
| 10.5 | 2108 |
| 11 | 2160 |
| 11.5 | 2184 |
| 12 | 2195 |
| 12.5 | 2199 |
| 13 | 2200 |
| 13.5 | 2200 |
| 14 | 2200 |
| 14.5 | 2200 |
| 15 | 2200 |
| 15.5 | 2200 |
| 16 | 2200 |
| 16.5 | 2200 |
| 17 | 2200 |
| 17.5 | 2200 |
| 18 | 2200 |
| 18.5 | 2200 |
| 19 | 2200 |
| 19.5 | 2200 |
| 20 | 2200 |
| 20.5 | 2200 |
| 21 | 2200 |
| 21.5 | 2200 |
| 22 | 2200 |
| 22.5 | 2200 |
| 23 | 2200 |
| 23.5 | 2200 |
| 24 | 2200 |
| 24.5 | 2200 |
| 25 | 2200 |

**Sheet: Codes**

| Code | System | Level |
|---|---|---|
| GBX | Gearbox | Turbine |
| GEN | Generator | Turbine |
| CNV | Converter | Turbine |
| PIT | Pitch system | Turbine |
| YAW | Yaw system | Turbine |
| HYD | Hydraulics and brake | Turbine |
| BLD | Blades | Turbine |
| CTL | Controls and sensors | Turbine |
| SVC | Scheduled service | Turbine |
| SUB | Substation | Site |
| GRD | Utility grid | Site |

## PaloBlanco\_2025\_downtime\_log.csv

[Open the file](inputs/PaloBlanco_2025_downtime_log.csv) · CSV table, 18 KB

| event\_id | turbine | start\_cst | end\_cst | duration\_h | system\_code | type | lost\_mwh | comment |
|---|---|---|---|---|---|---|---|---|
| PB25-0001 | T03 | 2025-01-01 00:00 | 2025-01-06 14:30 | 134.5 | CNV | Unplanned | 167.9 | Cont. from Dec 2024 (WO 24-1187). Converter IGBT stack, RTS 1/6 |
| PB25-0002 | T17 | 2025-01-03 08:00 | 2025-01-03 09:00 | 1.0 | CTL | Unplanned | 0.6 | UPS battery |
| PB25-0003 | T08 | 2025-01-05 00:30 | 2025-01-05 06:10 | 5.67 | PIT | Unplanned | 8.6 | Pitch encoder fault blade A |
| PB25-0004 | T05 | 2025-01-06 23:50 | 2025-01-07 05:50 | 6.0 | BLD | Unplanned | 7.2 | LE tape loose, removed |
| PB25-0005 | T12 | 2025-01-08 03:50 | 2025-01-08 06:00 | 2.17 | CTL | Unplanned | 1.4 | Controller reboot |
| PB25-0006 | T07 | 2025-01-11 17:40 | 2025-01-11 20:00 | 2.33 | CTL | Unplanned | 0.8 | Anemometer fault, swapped |
| PB25-0007 | T05 | 2025-01-12 05:40 | 2025-01-12 08:40 | 3.0 | CTL | Unplanned | 0.7 | PLC comms loss |
| PB25-0008 | T17 | 2025-01-16 09:10 | 2025-01-16 11:10 | 2.0 | CTL | Unplanned | 0.4 | Controller reboot |
| PB25-0009 | T04 | 2025-01-20 10:20 | 2025-01-21 06:40 | 20.33 | CNV | Unplanned | 17.7 | DC link overvolt |
| PB25-0010 | T01 | 2025-02-03 07:30 | 2025-02-03 16:30 | 9.0 | SVC | Planned | 4.3 | Semi-annual service |
| PB25-0011 | T08 | 2025-02-03 20:50 | 2025-02-03 22:50 | 2.0 | CTL | Unplanned | 2.5 | Anemometer fault, swapped |
| PB25-0012 | T02 | 2025-02-04 07:30 | 2025-02-04 17:40 | 10.17 | SVC | Planned | 9.1 | Semi-annual service |
| PB25-0013 | T13 | 2025-02-04 11:20 | 2025-02-05 12:00 | 24.67 | CNV | Unplanned | 15.9 | Converter overtemp, filter cleaned |
| PB25-0014 | T12 | 2025-02-05 02:40 | 2025-02-05 09:40 | 7.0 | HYD | Unplanned | 2.0 | Hyd oil level low, topped up |
| PB25-0015 | T03 | 2025-02-05 07:30 | 2025-02-05 15:20 | 7.83 | SVC | Planned | 1.1 | Semi-annual service |
| PB25-0016 | T04 | 2025-02-06 07:30 | 2025-02-06 16:00 | 8.5 | SVC | Planned | 2.4 | Semi-annual service |
| PB25-0017 | T05 | 2025-02-07 07:30 | 2025-02-07 15:10 | 7.67 | SVC | Planned | 3.1 | Semi-annual service |
| PB25-0018 | T15 | 2025-02-07 16:10 | 2025-02-08 02:20 | 10.17 | GEN | Unplanned | 0.9 | Generator bearing temp high |
| PB25-0019 | T12 | 2025-02-09 19:20 | 2025-02-10 12:00 | 16.67 | BLD | Unplanned | 4.8 | Blade inspection after lightning alarm |
| PB25-0020 | T06 | 2025-02-10 07:30 | 2025-02-10 15:40 | 8.17 | SVC | Planned | 2.4 | Semi-annual service |
| PB25-0021 | T07 | 2025-02-11 07:30 | 2025-02-11 15:20 | 7.83 | SVC | Planned | 2.1 | Semi-annual service |
| PB25-0022 | T08 | 2025-02-12 07:30 | 2025-02-12 15:50 | 8.33 | SVC | Planned | 12.6 | Semi-annual service |
| PB25-0023 | T09 | 2025-02-13 07:30 | 2025-02-13 16:50 | 9.33 | SVC | Planned | 12.0 | Semi-annual service |
| PB25-0024 | T03 | 2025-02-13 18:50 | 2025-02-13 23:50 | 5.0 | BLD | Unplanned | 10.8 | Blade inspection after lightning alarm |
| PB25-0025 | T10 | 2025-02-14 07:30 | 2025-02-14 16:20 | 8.83 | SVC | Planned | 12.6 | Semi-annual service |
| PB25-0026 | T11 | 2025-02-16 10:30 | 2025-02-16 22:10 | 11.67 | YAW | Unplanned | 12.3 | Cable twist limit, manual unwind |
| PB25-0027 | T11 | 2025-02-17 07:30 | 2025-02-17 15:30 | 8.0 | SVC | Planned | 4.1 | Semi-annual service |
| PB25-0028 | T12 | 2025-02-18 07:30 | 2025-02-18 15:00 | 7.5 | SVC | Planned | 4.7 | Semi-annual service |
| PB25-0029 | T14 | 2025-02-18 09:20 | 2025-02-24 16:10 | 150.83 | BLD | Unplanned | 129.8 | Lightning receptor + trailing edge repair blade C, rope crew |
| PB25-0030 | T09 | 2025-02-19 06:30 | 2025-02-19 22:00 | 15.5 | GEN | Unplanned | 2.5 | Encoder coupling |
| PB25-0031 | T13 | 2025-02-19 07:30 | 2025-02-19 15:20 | 7.83 | SVC | Planned | 1.1 | Semi-annual service |
| PB25-0032 | T15 | 2025-02-21 07:30 | 2025-02-21 16:10 | 8.67 | SVC | Planned | 4.4 | Semi-annual service |
| PB25-0033 | T18 | 2025-02-21 13:40 | 2025-02-22 14:00 | 24.33 | YAW | Unplanned | 18.1 | Yaw brake pressure low |
| PB25-0034 | T16 | 2025-02-24 07:30 | 2025-02-24 16:10 | 8.67 | SVC | Planned | 13.3 | Semi-annual service |
| PB25-0035 | T14 | 2025-02-25 07:30 | 2025-02-25 17:30 | 10.0 | SVC | Planned | 7.0 | Semi-annual service |
| PB25-0036 | T17 | 2025-02-25 07:30 | 2025-02-25 17:40 | 10.17 | SVC | Planned | 7.2 | Semi-annual service |
| PB25-0037 | T18 | 2025-02-26 07:30 | 2025-02-26 15:30 | 8.0 | SVC | Planned | 8.0 | Semi-annual service |
| PB25-0038 | ALL | 2025-03-12 07:00 | 2025-03-12 17:30 | 10.5 | GRD | Planned | 182.2 | Utility line maintenance, planned 138 kV outage |
| PB25-0039 | T17 | 2025-03-18 02:20 | 2025-03-18 20:10 | 17.83 | GEN | Unplanned | 30.9 | Generator bearing temp high |
| PB25-0040 | T09 | 2025-03-20 04:10 | 2025-03-20 17:20 | 13.17 | GEN | Unplanned | 5.7 | Generator bearing temp high |
| PB25-0041 | T17 | 2025-03-20 17:10 | 2025-03-21 07:00 | 13.83 | CTL | Unplanned | 7.6 | Vibration sensor, false trip |
| PB25-0042 | T01 | 2025-03-21 05:30 | 2025-03-21 11:50 | 6.33 | HYD | Unplanned | 2.9 | Hyd oil level low, topped up |
| PB25-0043 | T12 | 2025-03-22 15:40 | 2025-03-24 00:20 | 32.67 | YAW | Unplanned | 63.1 | Cable twist limit, manual unwind |
| PB25-0044 | T09 | 2025-03-25 02:40 | 2025-03-25 12:20 | 9.67 | CNV | Unplanned | 0.8 | Converter overtemp, filter cleaned |
| PB25-0045 | T02 | 2025-03-27 04:30 | 2025-03-31 15:20 | 106.83 | PIT | Unplanned | 156.5 | Pitch battery fault. Site roads flooded, no access til 3/31 |
| PB25-0046 | T15 | 2025-03-27 11:50 | 2025-04-01 10:10 | 118.33 | CNV | Unplanned | 169.7 | Converter trip, no access (flooded roads) |
| PB25-0047 | T13 | 2025-03-29 14:40 | 2025-03-30 00:00 | 9.33 | PIT | Unplanned | 18.2 | Pitch battery low, replaced |
| PB25-0048 | T13 | 2025-03-30 09:00 | 2025-03-30 19:30 | 10.5 | CNV | Unplanned | 17.1 | Grid-side fuse |
| PB25-0049 | T01 | 2025-04-01 11:00 | 2025-04-01 12:50 | 1.83 | CTL | Unplanned | 0.9 | PLC comms loss |
| PB25-0050 | T03 | 2025-04-01 21:30 | 2025-04-02 09:10 | 11.67 | BLD | Unplanned | 8.2 | LE tape loose, removed |
| PB25-0051 | T03 | 2025-04-05 23:40 | 2025-04-06 08:50 | 9.17 | PIT | Unplanned | 13.8 | Pitch comms loss |
| PB25-0052 | T12 | 2025-04-07 17:20 | 2025-04-07 19:50 | 2.5 | GBX | Unplanned | 5.5 | Oil pump motor |
| PB25-0053 | T05 | 2025-04-08 03:20 | 2025-04-08 14:20 | 11.0 | YAW | Unplanned | 24.2 | Cable twist limit, manual unwind |
| PB25-0054 | T12 | 2025-04-09 03:40 | 2025-05-28 16:20 | 1188.67 | GBX | Unplanned | 1149.6 | Gearbox HSS bearing failure, metal in oil. Exchange unit ex Houston, crane mob 5/19. RTS 5/28 |
| PB25-0055 | T05 | 2025-04-11 16:50 | 2025-04-11 22:10 | 5.33 | PIT | Unplanned | 1.2 | Pitch asymmetry alarm, reset + inspect |
| PB25-0056 | T04 | 2025-04-12 08:40 | 2025-04-12 18:40 | 10.0 | YAW | Unplanned | 5.1 | Cable twist limit, manual unwind |
| PB25-0057 | T02 | 2025-04-12 12:50 | 2025-04-12 21:20 | 8.5 | PIT | Unplanned | 3.8 | Pitch encoder fault blade A |
| PB25-0058 | T17 | 2025-04-12 19:30 | 2025-04-13 01:00 | 5.5 | CNV | Unplanned | 2.0 | Grid-side fuse |
| PB25-0059 | T05 | 2025-04-16 08:10 | 2025-04-17 01:50 | 17.67 | YAW | Unplanned | 22.2 | Yaw error, vane checked |

… (129 more rows in the original file)

## T07\_power\_curve\_10min.csv

[Open the file](inputs/T07_power_curve_10min.csv) · CSV table, 515 KB

| timestamp\_cst | ws\_norm\_ms | power\_kw | period |
|---|---|---|---|
| 2025-07-17 00:00 | 13.26 | 2187 | before |
| 2025-07-17 00:10 | 13.38 | 2194 | before |
| 2025-07-17 00:20 | 12.08 | 2178 | before |
| 2025-07-17 00:30 | 13.26 | 2191 | before |
| 2025-07-17 00:40 | 13.09 | 2193 | before |
| 2025-07-17 00:50 | 13.95 | 2198 | before |
| 2025-07-17 01:00 | 14.28 | 2197 | before |
| 2025-07-17 01:10 | 14.97 | 2193 | before |
| 2025-07-17 01:20 | 17.45 | 2193 | before |
| 2025-07-17 01:30 | 14.76 | 2193 | before |
| 2025-07-17 01:40 | 14.67 | 2193 | before |
| 2025-07-17 01:50 | 15.18 | 2186 | before |
| 2025-07-17 02:00 | 16.03 | 2191 | before |
| 2025-07-17 02:10 | 17.17 | 2195 | before |
| 2025-07-17 02:20 | 17.08 | 2189 | before |
| 2025-07-17 02:40 | 17.23 | 2196 | before |
| 2025-07-17 02:50 | 16.70 | 2195 | before |
| 2025-07-17 03:00 | 17.19 | 2189 | before |
| 2025-07-17 03:10 | 17.44 | 2185 | before |
| 2025-07-17 03:20 | 16.15 | 2195 | before |
| 2025-07-17 03:30 | 16.07 | 2191 | before |
| 2025-07-17 03:40 | 16.13 | 2191 | before |
| 2025-07-17 03:50 | 16.93 | 2187 | before |
| 2025-07-17 04:00 | 17.72 | 2187 | before |
| 2025-07-17 04:10 | 18.69 | 2192 | before |
| 2025-07-17 04:20 | 18.60 | 2182 | before |
| 2025-07-17 04:30 | 18.59 | 2196 | before |
| 2025-07-17 04:40 | 18.31 | 2195 | before |
| 2025-07-17 04:50 | 18.17 | 2189 | before |
| 2025-07-17 05:00 | 18.21 | 2188 | before |
| 2025-07-17 05:10 | 18.84 | 2188 | before |
| 2025-07-17 05:20 | 18.72 | 2191 | before |
| 2025-07-17 05:30 | 15.41 | 2188 | before |
| 2025-07-17 05:40 | 15.93 | 2193 | before |
| 2025-07-17 05:50 | 14.78 | 2190 | before |
| 2025-07-17 06:00 | 13.38 | 2189 | before |
| 2025-07-17 06:10 | 13.10 | 2186 | before |
| 2025-07-17 06:20 | 12.25 | 2176 | before |
| 2025-07-17 06:30 | 12.26 | 2172 | before |
| 2025-07-17 06:40 | 12.20 | 2177 | before |
| 2025-07-17 06:50 | 12.22 | 2180 | before |
| 2025-07-17 07:00 | 11.99 | 2188 | before |
| 2025-07-17 07:10 | 12.30 | 2186 | before |
| 2025-07-17 07:20 | 12.04 | 2168 | before |
| 2025-07-17 07:30 | 11.59 | 2143 | before |
| 2025-07-17 07:40 | 10.83 | 2069 | before |
| 2025-07-17 07:50 | 10.78 | 2099 | before |
| 2025-07-17 08:00 | 10.96 | 2073 | before |
| 2025-07-17 08:10 | 12.82 | 2197 | before |
| 2025-07-17 08:20 | 13.31 | 2189 | before |
| 2025-07-17 08:30 | 14.38 | 2185 | before |
| 2025-07-17 08:40 | 15.56 | 2194 | before |
| 2025-07-17 08:50 | 14.29 | 2192 | before |
| 2025-07-17 09:00 | 13.66 | 2196 | before |
| 2025-07-17 09:10 | 12.93 | 2190 | before |
| 2025-07-17 09:20 | 13.75 | 2187 | before |
| 2025-07-17 09:30 | 12.40 | 2175 | before |
| 2025-07-17 09:40 | 10.59 | 2070 | before |
| 2025-07-17 09:50 | 12.26 | 2181 | before |

… (16,108 more rows in the original file)
