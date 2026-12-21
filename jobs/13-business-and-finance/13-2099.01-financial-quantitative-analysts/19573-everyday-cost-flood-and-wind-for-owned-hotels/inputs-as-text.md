# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Damage\_and\_downtime\_curves\_v4.xlsx

[Open the file](inputs/Damage_and_downtime_curves_v4.xlsx) · Excel workbook, 9 KB

**Sheet: Flood**

| Flood damage ratios by water depth |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Depth is feet of water relative to the first floor (negative = below first floor). Ratio is share of building or contents value. |   |   |   |   |   |   |
| Depth vs first floor (ft) | F1 building | F1 contents | F2 building | F2 contents | F3 building | F3 contents |
| -8 | 0 | 0 | 0 | 0 | 0 | 0 |
| -4 | 0 | 0 | 0.018 | 0.012 | 0 | 0 |
| -2 | 0 | 0 | 0.034 | 0.022 | 0 | 0 |
| -1 | 0.002 | 0 | 0.042 | 0.028 | 0.006 | 0.002 |
| 0 | 0.012 | 0.01 | 0.054 | 0.04 | 0.03 | 0.028 |
| 1 | 0.038 | 0.052 | 0.076 | 0.078 | 0.088 | 0.128 |
| 2 | 0.055 | 0.082 | 0.092 | 0.104 | 0.13 | 0.196 |
| 3 | 0.07 | 0.105 | 0.106 | 0.125 | 0.165 | 0.246 |
| 4 | 0.084 | 0.124 | 0.119 | 0.143 | 0.196 | 0.286 |
| 6 | 0.108 | 0.152 | 0.142 | 0.17 | 0.248 | 0.344 |
| 8 | 0.13 | 0.175 | 0.163 | 0.192 | 0.29 | 0.388 |
| 10 | 0.152 | 0.196 | 0.183 | 0.212 | 0.328 | 0.424 |
| 12 | 0.172 | 0.214 | 0.202 | 0.229 | 0.36 | 0.452 |
| 15 | 0.198 | 0.238 | 0.226 | 0.252 | 0.402 | 0.488 |
| F1  Mid or high rise, concrete or steel, no basement plant |   |   |   |   |   |   |
| F2  Mid or high rise, concrete or steel, basement with electrical or mechanical plant |   |   |   |   |   |   |
| F3  Low rise masonry, guest rooms or kitchens on the ground floor |   |   |   |   |   |   |

**Sheet: Wind**

| Wind damage ratios by gust speed |   |   |   |
|---|---|---|---|
| 3-second peak gust in miles per hour at 10 m. One ratio, applied to both building and contents value. |   |   |   |
| Gust (mph) | W1 | W2 | W3 |
| 70 | 0 | 0 | 0 |
| 80 | 0.0004 | 0.0007 | 0.001 |
| 90 | 0.0014 | 0.0026 | 0.0034 |
| 100 | 0.0038 | 0.007 | 0.0085 |
| 110 | 0.0085 | 0.0155 | 0.0185 |
| 120 | 0.016 | 0.029 | 0.034 |
| 130 | 0.0275 | 0.048 | 0.056 |
| 140 | 0.044 | 0.074 | 0.085 |
| 150 | 0.066 | 0.107 | 0.121 |
| 160 | 0.094 | 0.146 | 0.163 |
| 170 | 0.126 | 0.19 | 0.21 |
| 180 | 0.162 | 0.237 | 0.26 |
| 200 | 0.24 | 0.335 | 0.365 |
| W1  Concrete frame, impact-rated glazing |   |   |   |
| W2  Concrete or steel frame, standard glazing |   |   |   |
| W3  Low rise masonry |   |   |   |

**Sheet: Downtime**

| Downtime by building damage ratio |   |   |
|---|---|---|
| Equivalent days of full closure, with the ramp back to normal occupancy already counted. Capped at 365. |   |   |
| Building damage ratio | Flood (days) | Wind (days) |
| 0 | 0 | 0 |
| 0.005 | 4 | 1 |
| 0.01 | 9 | 3 |
| 0.02 | 18 | 8 |
| 0.05 | 45 | 28 |
| 0.1 | 90 | 70 |
| 0.15 | 130 | 110 |
| 0.2 | 170 | 150 |
| 0.3 | 240 | 225 |
| 0.4 | 310 | 300 |
| 0.5 | 365 | 365 |

**Sheet: Version log**

| Version | Date | By | Change |
|---|---|---|---|
| 1.0 | 2021-11-08 | A. Cole | First issue. Flood curves only. |
| 2.0 | 2022-12-02 | A. Cole | Wind curves added. F2 split from F1 for hotels with basement plant. |
| 3.0 | 2024-01-19 | A. Cole | Downtime re-fitted to the 2017 to 2023 closures. |
| 4.0 | 2025-11-24 | A. Cole | F2 raised between -4 and 0 ft after the 2024 claims. W1 and W2 raised above 110 mph. |

## LRP\_climate\_load\_template.xlsx

[Open the file](inputs/LRP_climate_load_template.xlsx) · Excel workbook, 8 KB

**Sheet: LRP load**

| Long-range plan load: climate cost, owned hotels |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Enter expected annual cost in thousands of constant 2026 dollars, whole numbers. Costs are positive. Enter the full cost, not the change. The plan system adds inflation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan owner: Joyce Moore, Corporate Planning. Version LRP27.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entity | Cost center | Account | Account name | Plan scenario | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 | FY2032 | FY2033 | FY2034 | FY2035 | FY2036 |
| 1000 | 7300 | 6620 | Storm and flood repairs, uninsured | PLAN\_BASE (SSP2-4.5) |   |   |   |   |   |   |   |   |   |   |
| 1000 | 7300 | 4990 | Lost margin from closures, uninsured | PLAN\_BASE (SSP2-4.5) |   |   |   |   |   |   |   |   |   |   |
| 1000 | 7300 | 7415 | Property insurance, flood and wind premium | PLAN\_BASE (SSP2-4.5) |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Total | PLAN\_BASE (SSP2-4.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1000 | 7300 | 6620 | Storm and flood repairs, uninsured | PLAN\_DOWN (SSP5-8.5) |   |   |   |   |   |   |   |   |   |   |
| 1000 | 7300 | 4990 | Lost margin from closures, uninsured | PLAN\_DOWN (SSP5-8.5) |   |   |   |   |   |   |   |   |   |   |
| 1000 | 7300 | 7415 | Property insurance, flood and wind premium | PLAN\_DOWN (SSP5-8.5) |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Total | PLAN\_DOWN (SSP5-8.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Method\_note\_flood\_and\_wind\_cost\_v2.1.docx

[Open the file](inputs/Method_note_flood_and_wind_cost_v2.1.docx) · Word document, 38 KB

#### Costing flood and wind for owned hotels: method note

Version 2.1, 18 February 2026. Author: Alexis Cole, Enterprise Risk Modeling. Approved: William Barnes, Chief Risk Officer.  
Meridian Hill Hotels Corporation, Washington, DC. Internal.

##### 1. Scope

The note covers expected annual cost to the company from flood and wind at hotels we own. It is used for the long-range plan. Hail, freeze, heat and utility costs are outside it. All results are in constant 2026 dollars, with today's hotels, values and insurance terms held fixed so that only the hazard changes.

##### 2. Hazard

- The vendor extract gives flood depth and peak gust at eight return periods, from 2 to 500 years, for each hotel. The scenario tagged historical is today's climate. It is centered on 2025.

- Future climate is given at 2035 and 2050 for SSP2-4.5, our plan base, and SSP5-8.5, our downside.

- Flood depth is meters of water above adjacent grade from surge, river or rain, whichever is deepest. It allows for public levees and seawalls. It does not allow for our own barriers.

##### 3. Loss at each return period

- Water below 0.15 m above grade does not get in. Curbs and door sills stop it.

- Where the hotel has a deployable barrier, water at or below barrier height does not get in. Once the water is higher than the barrier, take the loss as if the barrier were not there.

- Otherwise read building and contents damage off the curves for the hotel's curve class, using depth relative to the first floor. Interpolate in a straight line between points. Hold the last value beyond the end of a curve.

- Read downtime off the building damage ratio. Time element loss is days closed times daily business income value.

- Ground-up loss is building plus contents plus time element. Work out flood and wind separately and add their annual costs. We do not model the two hitting in one event.

##### 4. Insurance recovery

Apply the deductible and any sublimit to the ground-up loss at each return period, hotel by hotel, before averaging over return periods. The company's share is whatever the insurer does not pay, both below the deductible and above the sublimit. Split the company's share between property damage and time element in proportion to the ground-up loss. We do not model several hotels sharing one occurrence limit.

##### 5. Expected annual cost

Average over annual exceedance probability (1 / return period) with the trapezoid rule across the eight points. For the tail, hold the 500-year loss for all rarer events, so add 1/500 times that loss. Ignore losses more frequent than the 2-year event.

##### 6. Insurance premium

We assume insurers keep the same ratio of premium to expected loss. Start from the renewal flood premium and the renewal wind premium, each with taxes and fees. Scale each one by the change in the insurer's expected annual loss for that peril, summed over the hotels in the run. Spread each premium over hotels in proportion to the insurer's expected annual loss for that peril, scenario and year. Premium for other perils does not respond to flood or wind and is not a climate cost.

##### 7. Cost to the company

Cost to the company is the company's share of property damage, plus its share of time element, plus flood and wind premium. Ground-up loss is shown for information and is never added to premium, because the insurer's share is already paid for through the premium. Climate uplift is the cost at a future date less the cost today.

##### 8. Plan years

For years between 2025, 2035 and 2050, interpolate in a straight line. Fiscal years are calendar years. Ignore the 1 July policy date.

##### 9. Comparison with loss history

Compare today's modeled ground-up loss with the ground-up flood and wind losses in the loss run, and the modeled company share with the actual company share. Use the last ten full calendar years and only hotels in the run. Bring each loss to 2026 dollars with the repair cost index. The comparison is a check on reasonableness. Do not recalibrate the model to it.

| Version | Date             | Change                                                                            |
|---------|------------------|-----------------------------------------------------------------------------------|
| 1.0     | 14 January 2022  | First issue                                                                       |
| 2.0     | 30 January 2025  | Premium scaling added. Sections 6 and 7 rewritten                                 |
| 2.1     | 18 February 2026 | Sill height of 0.15 m added after the 2025 engineering surveys. Curves v4 adopted |

## Property\_loss\_run\_2016\_2026.xlsx

[Open the file](inputs/Property_loss_run_2016_2026.xlsx) · Excel workbook, 16 KB

**Sheet: Loss run**

| Property loss run, owned hotels |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dates of loss 1 January 2016 to 31 May 2026. Valued 31 May 2026. Ground-up incurred amounts in dollars of the year of loss. |   |   |   |   |   |   |   |   |   |   |   |   |
| Claim no. | Date of loss | Property ID | Hotel | Cause | Description | Property damage | Time element | Total incurred | Deductible on policy | Insurer share | Company share | Status |
| MHP-16-0010 | 2016-01-23 | MH-003 | Capitol Riverfront, Washington | WD | Blizzard, canopy and roof flashing | 64200 | 0 | 64200 | 100000 | 0 | 64200 | Closed |
| MHP-16-0017 | 2016-03-11 | MH-047 | Atlanta Midtown, Atlanta | WT | Riser failure, floors 9 to 12 | 312400 | 41800 | 354200 | 100000 | 254200 | 100000 | Closed |
| MHP-16-0024 | 2016-10-07 | MH-022 | Savannah Riverfront, Savannah | FL | Hurricane Matthew, river surge, ground floor | 1184000 | 402000 | 1586000 | 500000 | 1086000 | 500000 | Closed |
| MHP-16-0031 | 2016-10-08 | MH-021 | Charleston Harbor, Charleston | FL | Hurricane Matthew, surge in lobby and kitchen | 1362500 | 418700 | 1781200 | 500000 | 1281200 | 500000 | Closed |
| MHP-16-0038 | 2016-10-08 | MH-021 | Charleston Harbor, Charleston | WD | Hurricane Matthew, roof membrane and windows | 486300 | 92400 | 578700 | 1000000 | 0 | 578700 | Closed |
| MHP-16-0045 | 2016-12-19 | MH-055 | River North, Chicago | FZ | Sprinkler freeze, loading dock | 58700 | 0 | 58700 | 100000 | 0 | 58700 | Closed |
| MHP-17-0010 | 2017-02-14 | MH-036 | Canal Street, New Orleans | FR | Kitchen hood fire | 221900 | 36500 | 258400 | 100000 | 158400 | 100000 | Closed |
| MHP-17-0017 | 2017-05-08 | MH-058 | Union Station, Denver | HL | Claim of prior owner, entered in error. Closed at nil | 0 | 0 | 0 | 0 | 0 | 0 | Closed |
| MHP-17-0024 | 2017-08-26 | MH-039 | Galveston Seawall, Galveston | WD | Hurricane Harvey, water through windows | 274600 | 61200 | 335800 | 1500000 | 0 | 335800 | Closed |
| MHP-17-0031 | 2017-08-27 | MH-038 | Texas Medical Center, Houston | FL | Hurricane Harvey, Brays Bayou, basement plant (barrier installed 2019) | 3418000 | 1287000 | 4705000 | 1000000 | 3705000 | 1000000 | Closed |
| MHP-17-0038 | 2017-09-10 | MH-027 | Miami Brickell, Miami | FL | Hurricane Irma, bay surge, garage and basement plant | 3126000 | 1168000 | 4294000 | 1000000 | 3294000 | 1000000 | Closed |
| MHP-17-0045 | 2017-09-10 | MH-027 | Miami Brickell, Miami | WD | Hurricane Irma, glazing, rooftop equipment | 892400 | 188500 | 1080900 | 5000000 | 0 | 1080900 | Closed |
| MHP-17-0052 | 2017-09-10 | MH-028 | Fort Lauderdale Beach, Fort Lauderdale | WD | Hurricane Irma, pool deck, cabanas, roof | 514800 | 96300 | 611100 | 4000000 | 0 | 611100 | Closed |
| MHP-17-0059 | 2017-09-10 | MH-035 | Key West Harbor, Key West (sold 2021) | WD | Hurricane Irma, roof and glazing | 3870000 | 2410000 | 6280000 | 1500000 | 4780000 | 1500000 | Closed |
| MHP-17-0066 | 2017-09-11 | MH-026 | Jacksonville Southbank, Jacksonville | FL | Hurricane Irma, St. Johns River, ground floor | 742600 | 268900 | 1011500 | 500000 | 511500 | 500000 | Closed |
| MHP-18-0010 | 2018-01-05 | MH-049 | Boston Seaport, Boston | FZ | Frozen coil, level 2 meeting rooms | 143800 | 18200 | 162000 | 100000 | 62000 | 100000 | Closed |
| MHP-18-0017 | 2018-03-02 | MH-007 | Old Town Waterfront, Alexandria | FL | Nor'easter, tidal flooding, entrance and bar | 71500 | 12400 | 83900 | 250000 | 0 | 83900 | Closed |
| MHP-18-0024 | 2018-06-18 | MH-041 | River Walk, San Antonio | WT | Chilled water line, level 3 | 96400 | 0 | 96400 | 100000 | 0 | 96400 | Closed |
| MHP-18-0031 | 2018-09-14 | MH-018 | Virginia Beach Oceanfront, Virginia Beach | WD | Hurricane Florence, roof edge, signs | 58300 | 0 | 58300 | 1500000 | 0 | 58300 | Closed |
| MHP-18-0038 | 2018-09-14 | MH-024 | Hilton Head Dunes, Hilton Head Island (sold 2022) | WD | Hurricane Florence, shingles and siding | 188200 | 64000 | 252200 | 1000000 | 0 | 252200 | Closed |
| MHP-18-0045 | 2018-10-26 | MH-011 | Inner Harbor, Baltimore | FL | Tidal flooding, promenade level | 44800 | 0 | 44800 | 250000 | 0 | 44800 | Closed |
| MHP-19-0010 | 2019-04-30 | MH-050 | Financial District, New York | WT | Domestic hot water riser, floors 21 to 24 | 408700 | 72600 | 481300 | 100000 | 381300 | 100000 | Closed |
| MHP-19-0017 | 2019-09-05 | MH-021 | Charleston Harbor, Charleston | WD | Hurricane Dorian, roof and gutters | 163900 | 38700 | 202600 | 1000000 | 0 | 202600 | Closed |
| MHP-19-0024 | 2019-09-05 | MH-024 | Hilton Head Dunes, Hilton Head Island (sold 2022) | FL | Hurricane Dorian, surge, ground floor | 921000 | 377000 | 1298000 | 500000 | 798000 | 500000 | Closed |
| MHP-19-0031 | 2019-09-19 | MH-039 | Galveston Seawall, Galveston | WD | Tropical Storm Imelda, roof leak | 46100 | 0 | 46100 | 1500000 | 0 | 46100 | Closed |
| MHP-19-0038 | 2019-11-21 | MH-052 | Center City, Philadelphia | FR | Laundry dryer fire | 187300 | 22100 | 209400 | 100000 | 109400 | 100000 | Closed |
| MHP-20-0010 | 2020-02-06 | MH-044 | Nashville Riverfront, Nashville | WT | Fire pump test line | 39600 | 0 | 39600 | 100000 | 0 | 39600 | Closed |
| MHP-20-0017 | 2020-08-04 | MH-009 | City Dock, Annapolis | WD | Tropical Storm Isaias, windows and roof | 52700 | 0 | 52700 | 250000 | 0 | 52700 | Closed |
| MHP-20-0024 | 2020-10-28 | MH-036 | Canal Street, New Orleans | WD | Hurricane Zeta, curtain wall panels, roof units | 436500 | 48200 | 484700 | 1500000 | 0 | 484700 | Closed |
| MHP-20-0031 | 2020-11-09 | MH-028 | Fort Lauderdale Beach, Fort Lauderdale | FL | Tropical Storm Eta, rain flooding, garage | 118400 | 0 | 118400 | 500000 | 0 | 118400 | Closed |
| MHP-21-0010 | 2021-02-16 | MH-041 | River Walk, San Antonio | FZ | Winter Storm Uri, burst pipes, 41 rooms | 688300 | 146900 | 835200 | 250000 | 585200 | 250000 | Closed |
| MHP-21-0017 | 2021-02-16 | MH-038 | Texas Medical Center, Houston | FZ | Winter Storm Uri, burst pipes, 23 rooms | 374500 | 83200 | 457700 | 250000 | 207700 | 250000 | Closed |
| MHP-21-0024 | 2021-03-28 | MH-044 | Nashville Riverfront, Nashville | FL | Cumberland River and flash flooding, ground floor | 86900 | 14300 | 101200 | 250000 | 0 | 101200 | Closed |
| MHP-21-0031 | 2021-08-29 | MH-036 | Canal Street, New Orleans | WD | Hurricane Ida, roof, windows, six-day power loss | 1124000 | 486000 | 1610000 | 2000000 | 0 | 1610000 | Closed |
| MHP-21-0038 | 2021-09-01 | MH-050 | Financial District, New York | FL | Remnants of Ida, basement (barrier not deployed) | 1642000 | 418000 | 2060000 | 1000000 | 1060000 | 1000000 | Closed |
| MHP-21-0045 | 2021-09-02 | MH-052 | Center City, Philadelphia | FL | Remnants of Ida, street drainage backup | 67200 | 0 | 67200 | 250000 | 0 | 67200 | Closed |
| MHP-21-0052 | 2021-10-29 | MH-009 | City Dock, Annapolis | FL | Tidal flooding, lobby and restaurant | 214600 | 58300 | 272900 | 500000 | 0 | 272900 | Closed |
| MHP-21-0059 | 2021-10-29 | MH-007 | Old Town Waterfront, Alexandria | FL | Tidal flooding, entrance and bar | 96800 | 21700 | 118500 | 500000 | 0 | 118500 | Closed |
| MHP-22-0010 | 2022-04-19 | MH-049 | Boston Seaport, Boston | WT | Rooftop plant drain, level 16 | 83500 | 0 | 83500 | 100000 | 0 | 83500 | Closed |
| MHP-22-0017 | 2022-07-05 | MH-058 | Union Station, Denver | HL | Hail, roof membrane and skylights | 296700 | 0 | 296700 | 250000 | 46700 | 250000 | Closed |
| MHP-22-0024 | 2022-09-28 | MH-031 | Tampa Channelside, Tampa | WD | Hurricane Ian, glazing seals, signs | 92600 | 44100 | 136700 | 2500000 | 0 | 136700 | Closed |
| MHP-22-0031 | 2022-09-30 | MH-022 | Savannah Riverfront, Savannah | WD | Hurricane Ian, roof flashing | 37400 | 0 | 37400 | 1500000 | 0 | 37400 | Closed |
| MHP-22-0038 | 2022-11-10 | MH-026 | Jacksonville Southbank, Jacksonville | FL | Hurricane Nicole, river flooding, dock and bar | 128700 | 16900 | 145600 | 500000 | 0 | 145600 | Closed |
| MHP-22-0045 | 2022-12-24 | MH-044 | Nashville Riverfront, Nashville | FZ | Burst sprinkler main, levels 4 to 6 | 517200 | 92800 | 610000 | 250000 | 360000 | 250000 | Closed |
| MHP-22-0052 | 2022-12-24 | MH-047 | Atlanta Midtown, Atlanta | FZ | Burst pipes, 12 rooms | 164900 | 11200 | 176100 | 250000 | 0 | 176100 | Closed |
| MHP-23-0010 | 2023-01-31 | MH-055 | River North, Chicago | FR | Electrical room fire | 243100 | 37400 | 280500 | 100000 | 180500 | 100000 | Closed |
| MHP-23-0017 | 2023-04-12 | MH-028 | Fort Lauderdale Beach, Fort Lauderdale | FL | Flash flood, 26 inches of rain, ground floor and garage | 684200 | 213600 | 897800 | 1000000 | 0 | 897800 | Closed |
| MHP-23-0024 | 2023-06-21 | MH-058 | Union Station, Denver | HL | Hail, rooftop units | 138400 | 0 | 138400 | 250000 | 0 | 138400 | Closed |
| MHP-23-0031 | 2023-08-08 | MH-011 | Inner Harbor, Baltimore | WD | Thunderstorm wind, roof units | 41900 | 0 | 41900 | 250000 | 0 | 41900 | Closed |
| MHP-23-0038 | 2023-08-30 | MH-033 | Clearwater Beach, Clearwater | FL | Hurricane Idalia, surge, garage and pool plant | 312800 | 74500 | 387300 | 1500000 | 0 | 387300 | Closed |
| MHP-23-0045 | 2023-09-29 | MH-050 | Financial District, New York | FL | Flash flood, loading dock | 88300 | 0 | 88300 | 1500000 | 0 | 88300 | Closed |
| MHP-24-0010 | 2024-01-10 | MH-009 | City Dock, Annapolis | FL | Tidal flooding, ground floor | 342700 | 96400 | 439100 | 1500000 | 0 | 439100 | Closed |
| MHP-24-0017 | 2024-01-10 | MH-003 | Capitol Riverfront, Washington | FL | Anacostia tidal and rain flooding, garage ramp | 126500 | 0 | 126500 | 1500000 | 0 | 126500 | Closed |
| MHP-24-0024 | 2024-01-13 | MH-049 | Boston Seaport, Boston | FL | Coastal flooding, barrier held, seepage only | 31800 | 0 | 31800 | 1500000 | 0 | 31800 | Closed |
| MHP-24-0031 | 2024-05-16 | MH-038 | Texas Medical Center, Houston | WD | Derecho, window loss, three-day power loss | 218400 | 94700 | 313100 | 250000 | 63100 | 250000 | Closed |
| MHP-24-0038 | 2024-07-08 | MH-039 | Galveston Seawall, Galveston | WD | Hurricane Beryl, roof, windows, power loss | 462900 | 188300 | 651200 | 2500000 | 0 | 651200 | Closed |
| MHP-24-0045 | 2024-07-08 | MH-038 | Texas Medical Center, Houston | WD | Hurricane Beryl, power loss, roof | 74600 | 61200 | 135800 | 250000 | 0 | 135800 | Closed |

… (15 more rows in the original file)

**Sheet: Codes and index**

| Cause codes |   |
|---|---|
| FL | Flood: surge, tidal, river, surface water |
| WD | Wind, including named storm and rain entering through wind damage |
| HL | Hail |
| FZ | Freeze |
| WT | Water leak, internal |
| FR | Fire and smoke |
| Hotel repair cost index |   |
| Year | Index (2016 = 100) |
| 2016 | 100 |
| 2017 | 103.6 |
| 2018 | 108.9 |
| 2019 | 112.8 |
| 2020 | 115 |
| 2021 | 124.9 |
| 2022 | 140.8 |
| 2023 | 147.5 |
| 2024 | 151.2 |
| 2025 | 155.6 |
| 2026 | 159.9 |
| The 2026 figure is the average for January to May. |   |

## Property\_program\_bound\_terms\_2026-27.pdf

[Open the file](inputs/Property_program_bound_terms_2026-27.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Kessler Whitlock Insurance Brokers   |   KW-PRP-2026-30718   |   Summary issued 8 June 2026
Page 1
Kessler Whitlock Insurance Brokers
Property program: summary of bound terms
Item
Detail
Named insured
Meridian Hill Hotels Corporation and subsidiaries, Washington, DC
Policy number
KW-PRP-2026-30718
Policy period
1 July 2026 to 1 July 2027, 12:01 a.m. local time
Bound
5 June 2026
Insured locations
23 owned hotels, per statement of values dated 1 April 2026, excluding MH-022 Savannah
Riverfront
Form
All risk, replacement cost, property damage (PD) and time element (TE) combined
Account lead
Lorraine Crawford
Limits, each occurrence
Coverage
Limit
Program limit, PD and TE combined
$350,000,000
Flood, locations in a FEMA zone beginning with A or V
$30,000,000 sublimit
Flood, all other locations
$100,000,000 sublimit
Wind, including named storm
Program limit
Indemnity period for time element
12 months
Deductibles, each occurrence, each location
Peril
Deductible
Flood, FEMA zone beginning with A or V
$1,500,000
Flood, all other locations
$500,000
Wind, Tier 1 county, Florida and Texas
3% of location total insured value, minimum
$500,000
Wind, Tier 1 county, all other states
2% of location total insured value, minimum
$500,000
Wind, all other locations
$250,000
All other perils
$250,000
Each deductible applies once to PD and TE combined. There is no separate waiting period for time element. Total
insured value is building, contents and 12 months of business income as shown on the statement of values. Sublimits
apply in excess of the deductible.
Flood means surface water, river or tidal overflow and storm surge, whether or not driven by a named storm. Surge is
adjusted under the flood deductible and sublimit and does not fall under the wind deductible. Tier 1 counties are
marked on the COPE sheet of the statement of values.

--- page 2 of 2 ---
Kessler Whitlock Insurance Brokers   |   KW-PRP-2026-30718   |   Summary issued 8 June 2026
Page 2
Annual premium
Coverage part
Premium ($)
Taxes and fees at 4.10% ($)
Total ($)
Flood
4,030,000
165,230
4,195,230
Wind, including named storm
3,262,000
133,742
3,395,742
All other perils
4,418,000
181,138
4,599,138
Equipment breakdown
186,000
7,626
193,626
Terrorism
241,000
9,881
250,881
Total
12,137,000
497,617
12,634,617
Premium is payable in four equal installments from 1 July 2026. This summary is for convenience. The policy wording
governs.
```

## SOV\_owned\_hotels\_2026\_renewal.xlsx

[Open the file](inputs/SOV_owned_hotels_2026_renewal.xlsx) · Excel workbook, 13 KB

**Sheet: SOV**

| Meridian Hill Hotels Corporation |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Statement of values: owned hotels, property program renewal 1 July 2026 |   |   |   |   |   |   |   |   |   |   |
| Values as of 1 April 2026, US dollars, replacement cost new. Prepared by Gerald Crabtree, Insurance &amp; Claims. |   |   |   |   |   |   |   |   |   |   |
| Property ID | Hotel | City | State | Rooms | Building value | Contents value | Annual revenue (12 mo. to 3/2026) | Annual business income value (a) | Total insured value | Note |
| MH-003 | Capitol Riverfront | Washington | DC | 318 | 117600000 | 12940000 | 28913000 | 14002000 | 144542000 |   |
| MH-007 | Old Town Waterfront | Alexandria | VA | 241 | 81000000 | 9720000 | 21657000 | 10727000 | 101447000 |   |
| MH-009 | City Dock | Annapolis | MD | 124 | 42300000 | 5080000 | 10003000 | 4836000 | 52216000 |   |
| MH-011 | Inner Harbor | Baltimore | MD | 402 | 99700000 | 10970000 | 25449000 | 12194000 | 122864000 | (b) |
| MH-014 | Norfolk Waterside | Norfolk | VA | 287 | 71000000 | 8520000 | 17279000 | 7650000 | 87170000 |   |
| MH-018 | Virginia Beach Oceanfront | Virginia Beach | VA | 336 | 99200000 | 11900000 | 26809000 | 12743000 | 123843000 |   |
| MH-021 | Charleston Harbor | Charleston | SC | 212 | 83100000 | 10800000 | 24918000 | 11138000 | 105038000 |   |
| MH-022 | Savannah Riverfront | Savannah | GA | 246 | 77700000 | 9320000 | 21400000 | 9428000 | 96448000 | (c) |
| MH-026 | Jacksonville Southbank | Jacksonville | FL | 294 | 64900000 | 7790000 | 15497000 | 6985000 | 79675000 |   |
| MH-027 | Miami Brickell | Miami | FL | 418 | 170500000 | 18760000 | 45836000 | 20652000 | 209912000 |   |
| MH-028 | Fort Lauderdale Beach | Fort Lauderdale | FL | 364 | 141600000 | 16990000 | 38439000 | 17663000 | 176253000 |   |
| MH-031 | Tampa Channelside | Tampa | FL | 331 | 103600000 | 11400000 | 26469000 | 12782000 | 127782000 |   |
| MH-033 | Clearwater Beach | Clearwater | FL | 276 | 104500000 | 12540000 | 29765000 | 14439000 | 131479000 |   |
| MH-036 | Canal Street | New Orleans | LA | 437 | 113300000 | 13600000 | 30685000 | 13830000 | 140730000 |   |
| MH-038 | Texas Medical Center | Houston | TX | 352 | 82300000 | 9050000 | 20618000 | 8941000 | 100291000 |   |
| MH-039 | Galveston Seawall | Galveston | TX | 229 | 62300000 | 8100000 | 14866000 | 7190000 | 77590000 |   |
| MH-041 | River Walk | San Antonio | TX | 384 | 92200000 | 10140000 | 24996000 | 12425000 | 114765000 |   |
| MH-044 | Nashville Riverfront | Nashville | TN | 308 | 111500000 | 12260000 | 28635000 | 13471000 | 137231000 |   |
| MH-047 | Atlanta Midtown | Atlanta | GA | 451 | 109200000 | 12010000 | 28058000 | 12624000 | 133834000 |   |
| MH-049 | Boston Seaport | Boston | MA | 348 | 165600000 | 16560000 | 38877000 | 18968000 | 201128000 |   |
| MH-050 | Financial District | New York | NY | 396 | 219500000 | 21950000 | 54707000 | 24813000 | 266263000 |   |
| MH-052 | Center City | Philadelphia | PA | 367 | 101000000 | 11110000 | 25569000 | 11440000 | 123550000 |   |
| MH-055 | River North | Chicago | IL | 489 | 154800000 | 15480000 | 37156000 | 17893000 | 188173000 |   |
| MH-058 | Union Station | Denver | CO | 286 | 98800000 | 9880000 | 22692000 | 10463000 | 119143000 | (d) |
|   | Total, 24 hotels |   |   | 7896 | 2567200000 | 286870000 | 659293000 | 307297000 | 3161367000 |   |
| (a) Net income plus continuing expenses for 12 months of full closure. Daily value = annual / 365. |   |   |   |   |   |   |   |   |   |   |
| (b) 62 rooms out of service for renovation to October 2026. Business income shown at full room count. |   |   |   |   |   |   |   |   |   |   |
| (c) Under contract. Sale closes 14 August 2026. Removed from the schedule priced at renewal. |   |   |   |   |   |   |   |   |   |   |
| (d) Acquired October 2021. Contents value from the purchase appraisal, indexed. |   |   |   |   |   |   |   |   |   |   |
| Managed and franchised hotels are insured by their owners and are not on this schedule. |   |   |   |   |   |   |   |   |   |   |

**Sheet: COPE**

| Construction, occupancy, protection and exposure |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Elevations from the 2024 to 2025 engineering surveys. First floor and barrier heights are in feet above adjacent grade. |   |   |   |   |   |   |   |   |   |   |   |   |
| Property ID | Hotel | Year built | Year acquired | Stories | Construction | Basement with plant (Y/N) | FEMA flood zone | Tier 1 wind county (Y/N) | First floor height (ft) | Deployable flood barrier height (ft) | Flood curve | Wind curve |
| MH-003 | Capitol Riverfront | 2009 | 2009 | 12 | RC frame | Y | AE | N | 2 |   | F2 | W2 |
| MH-007 | Old Town Waterfront | 1988 | 1996 | 6 | Masonry | N | AE | N | 3 |   | F3 | W3 |
| MH-009 | City Dock | 1979 | 1998 | 4 | Masonry | N | AE | N | 2.5 |   | F3 | W3 |
| MH-011 | Inner Harbor | 1986 | 1994 | 14 | RC frame | Y | AE | N | 2.5 |   | F2 | W2 |
| MH-014 | Norfolk Waterside | 1991 | 1999 | 10 | RC frame | N | AE | Y | 2 | 3.5 | F1 | W2 |
| MH-018 | Virginia Beach Oceanfront | 2003 | 2003 | 15 | RC frame | N | AE | Y | 5 |   | F1 | W2 |
| MH-021 | Charleston Harbor | 1984 | 1997 | 5 | Masonry | N | AE | Y | 4 |   | F3 | W3 |
| MH-022 | Savannah Riverfront | 1982 | 1997 | 7 | Masonry | N | AE | Y | 4.5 |   | F3 | W3 |
| MH-026 | Jacksonville Southbank | 1987 | 2001 | 11 | RC frame | N | AE | Y | 2.5 |   | F1 | W2 |
| MH-027 | Miami Brickell | 2006 | 2006 | 28 | RC frame | Y | AE | Y | 4 |   | F2 | W1 |
| MH-028 | Fort Lauderdale Beach | 1998 | 2004 | 17 | RC frame | N | AE | Y | 4 |   | F1 | W1 |
| MH-031 | Tampa Channelside | 2011 | 2011 | 19 | RC frame | N | AE | Y | 4 |   | F1 | W1 |
| MH-033 | Clearwater Beach | 1999 | 2005 | 10 | RC frame | N | VE | Y | 8 |   | F1 | W1 |
| MH-036 | Canal Street | 1985 | 1995 | 22 | RC frame | Y | X | Y | 2 |   | F2 | W2 |
| MH-038 | Texas Medical Center | 1996 | 2000 | 13 | RC frame | Y | AE | N | 2.5 | 4 | F2 | W2 |
| MH-039 | Galveston Seawall | 1983 | 2002 | 8 | RC frame | N | VE | Y | 6 |   | F1 | W2 |
| MH-041 | River Walk | 1990 | 1999 | 16 | RC frame | Y | AE | N | 2 |   | F2 | W2 |
| MH-044 | Nashville Riverfront | 2014 | 2019 | 18 | Steel frame | N | AE | N | 3 |   | F1 | W2 |
| MH-047 | Atlanta Midtown | 2001 | 2001 | 24 | Steel frame | N | X | N | 2 |   | F1 | W2 |
| MH-049 | Boston Seaport | 2016 | 2016 | 16 | Steel frame | Y | AE | N | 2 | 3 | F2 | W2 |
| MH-050 | Financial District | 2001 | 2008 | 31 | Steel frame | Y | AE | N | 2.5 | 4.5 | F2 | W2 |
| MH-052 | Center City | 1993 | 1998 | 20 | Steel frame | Y | X | N | 2 |   | F2 | W2 |
| MH-055 | River North | 1997 | 1997 | 27 | Steel frame | Y | X | N | 3 |   | F2 | W2 |
| MH-058 | Union Station | 2015 | 2021 | 14 | Steel frame | N | X | N | 1.5 |   | F1 | W2 |

## Strandline\_hazard\_extract\_20260521.csv

[Open the file](inputs/Strandline_hazard_extract_20260521.csv) · CSV table, 205 KB

| run\_id | client\_ref | site\_name | lat | lon | hazard | scenario | horizon | return\_period\_yr | value | unit | model\_ver |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 2 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 5 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 10 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 25 | 0.01 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 50 | 0.19 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 100 | 0.38 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 200 | 0.57 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | historical | 2025 | 500 | 0.81 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 2 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 5 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 10 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 25 | 0.10 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 50 | 0.29 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 100 | 0.48 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 200 | 0.67 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2035 | 500 | 0.92 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 2 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 5 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 10 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 25 | 0.12 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 50 | 0.31 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 100 | 0.50 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 200 | 0.69 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2035 | 500 | 0.94 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 2 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 5 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 10 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 25 | 0.23 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 50 | 0.42 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 100 | 0.61 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 200 | 0.80 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp245 | 2050 | 500 | 1.05 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 2 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 5 | 0.00 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 10 | 0.04 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 25 | 0.30 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 50 | 0.50 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 100 | 0.69 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 200 | 0.88 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | flood\_depth | ssp585 | 2050 | 500 | 1.14 | m | FLD-5.2 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 2 | 25.8 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 5 | 30.2 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 10 | 32.7 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 25 | 36.0 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 50 | 38.5 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 100 | 41.0 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 200 | 43.5 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | historical | 2025 | 500 | 46.8 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 2 | 25.8 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 5 | 30.3 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 10 | 32.8 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 25 | 36.1 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 50 | 38.6 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 100 | 41.1 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 200 | 43.6 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp245 | 2035 | 500 | 46.9 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp585 | 2035 | 2 | 25.9 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp585 | 2035 | 5 | 30.3 | m/s | WND-3.4 |
| SL-26-0417 | MH-003 | Capitol Riverfront, Washington | 38.8747 | -77.0035 | wind\_gust\_3s | ssp585 | 2035 | 10 | 32.8 | m/s | WND-3.4 |

… (1,861 more rows in the original file)
