# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_Stavely\_dispute.eml

[Open the file](inputs/FW_Stavely_dispute.eml) · email, 2 KB

```
From: Judith Perez <jperez@prairieriversgas.org>
To: Anita Lawrence <alawrence@prairieriversgas.org>
Cc: Crystal Dean <cdean@prairieriversgas.org>
Date: Tue, 02 Jun 2026 14:12:40 -0500
Subject: FW: Stavely, Critical Day charges, January

Anita,

This is one of the eleven. It is the best argued, so I expect the committee will ask about it by name. They meet June 23.

A question I know is coming: some members want us to go back to airport readings only, because "everyone trusts the airport." Please have an answer for that.

Judith Perez
Director of Rates and Member Services

-----Original Message-----
From: Peter Maldonado <pmaldonado@stavelyil.org>
Sent: Monday, May 11, 2026 8:03 AM
To: Judith Perez
Subject: Stavely, Critical Day charges, January

Ms. Perez,

The City of Stavely disputes its Rate Schedule 7 charges for January 21 and 22, $23,630.00 in all.

Your invoice says we averaged 2.4 and -2.0 degrees on those days. Nobody here believes that. The thermometer on the north wall of our water plant went down to -21 on the morning of the 22nd with a high of 1, so call it -10 for the day. We had eight inches of snow on the ground and no wind at all. If you put -10 in your formula we were well under our number.

I would also point out that your own sensor is bolted up at our gate station, and I am told it does not agree with the state's farm stations either. Which one did you use?

We ask that the charge be dropped in full.

Peter Maldonado
Superintendent of Utilities, City of Stavely
```

## GS-200\_data\_sheet.pdf

[Open the file](inputs/GS-200_data_sheet.pdf) · PDF, 3 KB

```
GS200-DS-04  Tarrant Instruments, Inc.
Page 1
GS-200 Gate Station Temperature Logger
Data sheet GS200-DS-04
Tarrant Instruments, Inc.
Battery-powered temperature logger for gas gate and regulator stations. One reading per minute, daily mean by
cellular link. Supplied with the GS-RS6 radiation shield.
Specifications
Item
Value
Sensor
10k thermistor, interchangeable
Range
−40 to +60 °C
Accuracy, sensor and logger
±0.2 °C (±0.4 °F) over full range
Resolution
0.05 °C
Output units
°F or °C, set at logger configuration
Power
Lithium primary, 3.6 V nominal. Logger holds last reading below 2.8 V
Shield
GS-RS6: 6 white plates, naturally ventilated
Mounting
1.5 m above ground on 1 to 2 in pipe
Weight
0.9 kg with shield
Shield radiation error
Reading minus reference air temperature. Full sun at 1,080 W/m², measured over mown grass.
Wind speed at shield, m/s
Error, °C
3.0
0.4
2.0
0.7
1.0
1.5
Accuracy figures for the sensor and logger do not include radiation error.
Maintenance
Wipe plates each spring and fall. Replace the battery every 24 months, or sooner if voltage falls under 3.0 V. After
changing a logger, confirm the output units and the site number before leaving.
```

## HRDA\_Product\_Guide\_r11.pdf

[Open the file](inputs/HRDA_Product_Guide_r11.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
HRDA Product Guide r11, March 2026
Page 1
HRDA Hourly Surface Analysis and Daily Mean
Product Guide, revision 11, March 2026
Halden Atmospheric, Inc.
1. Overview
HRDA is an hourly gridded analysis of near-surface weather for the contiguous United States on a 2.5 km grid. It is
made for users who need a complete, gap-free record of temperature, dew point, wind and pressure. The archive
begins 1 January 2016. Data are available about 35 minutes after each hour, and a final version replaces the early
one after 24 hours. Point extracts are supplied from the final version.
2. Hourly cycle
Each hour starts from a one-hour forecast of the Halden mesoscale model, which serves as the first guess.
Quality-controlled surface observations valid within 12 minutes of the hour are then combined with the first guess by
two-dimensional variational analysis. The result is written to the archive as the analysis for that hour and is also used
to start the next cycle.
Horizontal correlation lengths for 2 m temperature are about 30 to 35 km. Observation error is assigned by platform
and is tuned each year so that the analysis is statistically consistent with the observations it uses.
3. Surface observations used for 2 m temperature
Platform
v3.6 (through 27 Jan
2026)
v4.0 (from 28 Jan 2026)
Notes
METAR and SPECI: ASOS, AWOS
Yes
Yes
All U.S. stations in the FAA and
NWS feeds
C-MAN and moored buoys
Yes
Yes
Great Lakes buoys in season
State climate and agricultural
networks
No
Yes
Through MetaFeed. 31
networks, Appendix A
Road weather (RWIS)
No
No
Under evaluation
Private and personal stations
No
No
4. Daily mean temperature
The daily mean is the plain average of the 24 hourly analyses from 0600 UTC through 0500 UTC, which is midnight to
midnight Central Standard Time. No forecast hours are included.
5. Point extraction
Values at customer points are taken from the nearest grid cells of matching surface class (developed and airfield,
cropland, forest, water) and adjusted to the point elevation at 6.5 °C per km.

--- page 2 of 2 ---
HRDA Product Guide r11, March 2026
Page 2
6. Fit to observations
Root-mean-square difference between HRDA and observed 2 m temperature, Midwest region, hourly, December to
February.
Compared with
v3.6, winter 2024-25
v4.0, retrospective run, winter 2024-25
METAR, °F
0.9
1.0
State climate networks, °F
3.4
1.1
Stations compared
412 METAR, 188 state network
412 METAR, 188 state network
Version 4.0 cuts the difference from state climate network stations by about two thirds.
7. Change log
Version
Date
Change
4.0
28 Jan 2026, 0600 UTC
State climate and agricultural networks added through MetaFeed. Snow albedo and
snow-cover fraction over cropland revised. First-guess and observation errors retuned.
No change to grid or file format. The archive before this date was not reprocessed.
3.6
12 Sep 2024
Great Lakes surface temperature source changed. METAR time window widened from
10 to 12 minutes.
3.5
6 Jun 2023
Dew point analysis moved to the same solver as temperature.
3.4
14 Apr 2022
Elevation adjustment in point extracts changed from 6.0 to 6.5 °C per km.
3.2
2 Nov 2020
Grid changed from 3 km to 2.5 km.
8. Files
Point extracts are delivered as comma-separated text: point ID, date, daily mean in °F to two decimals. Missing days
are not filled. None are missing in the Midwest region between 1 October 2025 and 31 March 2026.
Appendix A. State climate and agricultural networks received through MetaFeed
(Midwest)
Network
State
Stations received
Hawkeye Soil and Climate Network
IA
27
Illinois Rural Climate Network (IRCN)
IL
26
Wabash Agricultural Weather Stations
IN
15
Lower Michigan Orchard Weather Network
MI
94
Gopher Field Weather Network
MN
31
Show-Me Farm Weather
MO
42
Badger Agricultural Stations
WI
38
```

## Rate\_Schedule\_7.docx

[Open the file](inputs/Rate_Schedule_7.docx) · Word document, 37 KB

#### Rate Schedule 7: Critical Day Overrun

Prairie Rivers Municipal Gas Agency  
Adopted by the Board of Directors 18 September 2025, Resolution 2025-31. Effective 1 November 2025.

##### 7.1 Application

This schedule applies to every Member on each day the upstream pipeline declares a Critical Day. Critical Days declared for winter 2025-26: 20, 21, 22 and 23 January 2026, and 11, 12 and 13 February 2026.

##### 7.2 Authorised Quantity

The Authorised Quantity for a Member on a Critical Day, in Dth, is  
  
AQ = B + H × (65 − T + 1.645 × S)  
  
where B is the Member's base load in Dth per day, H is the Member's heat factor in Dth per heating degree day, T is the Analysed Temperature in °F and S is its standard error in °F. B and H are fixed for the contract year.

##### 7.3 Analysed Temperature

T is the Agency's best estimate of the daily mean air temperature at the Member's Delivery Point, for the calendar day (midnight to midnight CST) on which the gas day begins. S is the standard error of that estimate. The term in S gives the Member the benefit of the doubt at one-sided 95 per cent confidence.

##### 7.4 Charge

Overrun is metered take less Authorised Quantity, rounded to the nearest whole Dth. Where it is positive the Member is charged \$42.50 per Dth. Each Critical Day stands alone. Takes below the Authorised Quantity on one day do not offset overrun on another.

##### 7.5 Instruments

Only the station networks in the Agency's station list are used to determine T. Readings from a Member's own thermometer are not used, but a Member may submit them in support of a dispute.

##### 7.6 Restatement

If the Agency restates T or S within twelve months of the Critical Day, it recomputes the charge for every Member and every Critical Day affected, whether or not the Member has disputed it. A decrease is credited on the next monthly bill. An increase is not billed unless the Rates Committee approves it.

##### 7.7 Disputes

A Member may dispute a charge in writing within 120 days of the invoice. The Rates Committee decides disputes on the written recommendation of the Manager, Load and Weather Analysis.

## Technical\_Note\_DTA-4.docx

[Open the file](inputs/Technical_Note_DTA-4.docx) · Word document, 38 KB

#### Technical Note DTA-4: how the daily temperature analysis is computed

Homer Ruiz, Load and Weather Analysis  
21 November 2025  
Replaces DTA-3 (October 2023). Change: gate sensors added as a third network.

##### 1. What it produces

One daily mean 2 m air temperature and one standard error for each of the 24 Member delivery points, for each calendar day, midnight to midnight CST. The values feed Rate Schedule 7 and the weather-normalised load reports.

##### 2. Method

Optimal interpolation of station daily means onto a background. The background is the HRDA daily mean (Halden Atmospheric) interpolated to each station and delivery point. Elevation is already in the HRDA point values and we make no further lapse-rate adjustment. Each day is done on its own.

> d = y − x_b at the stations
>
> w = B_ps (B_ss + R)⁻¹
>
> x_a = x_b + w d at the delivery point
>
> SE² = σ_b² − w B_spᵀ

B is σ_b² times a Gaussian correlation exp(−r²/2L²), where r is great-circle distance in km (earth radius 6,371 km). R is diagonal, with σ_o² for the network the station belongs to. All stations that report and pass the background check go into every delivery point. There is no distance cut-off.

Background check: an observation is left out on any day when \|y − x_b\| is more than 5.0 °F. The ops_flag column in the station files shows the result (0 used, 2 failed the check, 9 missing).

##### 3. Settings in force

Observation-minus-background (O−B) for 1 to 20 November 2025, all observations used:

| **Network**  | **Stations** | **O−B mean, °F** | **O−B SD, °F** | **σ_o set, °F** | **Why**                                                                                                   |
|--------------|--------------|------------------|----------------|-----------------|-----------------------------------------------------------------------------------------------------------|
| ASOS-AWOS    | 30           | 0.0              | 0.41           | 0.5             | Closest fit of the three by a long way. Carries most weight.                                              |
| IRCN         | 26           | −0.2             | 1.56           | 1.8             | Farm plots, loose fit. Kept for coverage.                                                                 |
| Gate sensors | 44           | +0.3             | 1.56           | 0.8             | Maker's accuracy is 0.4 °F; doubled for siting. They sit at the delivery points, so I want them to count. |

σ_b = 1.2 °F and L = 90 km. I plotted O−B pairs for all three networks together against distance and drew these by eye. Twenty days is a short sample.

No bias is removed from any source. The O−B means were small.

##### 4. When to redo this

These settings are provisional. They should be estimated again once there is a full winter with the gate sensors running. The config file takes a list of periods, networks can be switched off with "use": false, and single stations can be left out by date through the "exclude" list (station, from, to, reason). error_correlation_between_stations is the correlation of errors between any two stations in the same network.

## analysis\_config.json

[Open the file](inputs/analysis_config.json) · JSON data, 1 KB

```
{
  "config_id": "DTA-2025-26-R0",
  "variable": "daily mean 2 m air temperature, degF",
  "set_by": "H. Ruiz",
  "set_on": "2025-11-21",
  "periods": [
    {
      "from": "2025-11-01",
      "to": "2026-03-31",
      "background": {
        "source": "HRDA daily mean",
        "sigma_b_degF": 1.2,
        "correlation": "gaussian",
        "length_km": 90,
        "bias_removed": "none"
      },
      "background_check_degF": 5.0,
      "networks": {
        "ASOS-AWOS": {
          "use": true,
          "sigma_o_degF": 0.5,
          "error_correlation_between_stations": 0.0,
          "bias_removed": "none"
        },
        "IRCN": {
          "use": true,
          "sigma_o_degF": 1.8,
          "error_correlation_between_stations": 0.0,
          "bias_removed": "none"
        },
        "gate_sensors": {
          "use": true,
          "sigma_o_degF": 0.8,
          "error_correlation_between_stations": 0.0,
          "bias_removed": "none"
        }
      },
      "exclude": []
    }
  ],
  "notes": "See Technical Note DTA-4."
}
```

## asos\_daily\_2025-26.csv

[Open the file](inputs/asos_daily_2025-26.csv) · CSV table, 134 KB

| station | date | tavg\_f | wspd\_avg\_mph | snow\_depth\_in | ops\_flag |
|---|---|---|---|---|---|
| KORD | 2025-11-01 | 35.2 | 10.7 | 0 | 0 |
| KMDW | 2025-11-01 | 35.9 | 10.6 | 0 | 0 |
| KDPA | 2025-11-01 | 33.9 | 12.0 | 0 | 0 |
| KRFD | 2025-11-01 | 32.1 | 11.1 | 0 | 0 |
| KPIA | 2025-11-01 | 40.7 | 11.9 | 0 | 0 |
| KMLI | 2025-11-01 | 39.3 | 11.6 | 0 | 0 |
| KBMI | 2025-11-01 | 40.6 | 11.3 | 0 | 0 |
| KCMI | 2025-11-01 | 43.8 | 11.4 | 0 | 0 |
| KDEC | 2025-11-01 | 43.6 | 11.0 | 0 | 0 |
| KSPI | 2025-11-01 | 43.0 | 11.0 | 0 | 0 |
| KUIN | 2025-11-01 | 46.0 | 10.7 | 0 | 0 |
| KGBG | 2025-11-01 | 39.8 | 11.6 | 0 | 0 |
| KMQB | 2025-11-01 | 41.8 | 12.0 | 0 | 0 |
| KLOT | 2025-11-01 | 36.8 | 10.4 | 0 | 0 |
| KARR | 2025-11-01 | 33.4 | 10.7 | 0 | 0 |
| KPWK | 2025-11-01 | 33.0 | 10.6 | 0 | 0 |
| KUGN | 2025-11-01 | 30.7 | 11.1 | 0 | 0 |
| KDKB | 2025-11-01 | 34.6 | 10.6 | 0 | 0 |
| KVYS | 2025-11-01 | 35.9 | 11.3 | 0 | 0 |
| KPNT | 2025-11-01 | 37.5 | 12.2 | 0 | 0 |
| KIKK | 2025-11-01 | 37.1 | 12.0 | 0 | 0 |
| KC09 | 2025-11-01 | 36.4 | 10.6 | 0 | 0 |
| KSQI | 2025-11-01 | 34.8 | 10.7 | 0 | 0 |
| KFEP | 2025-11-01 | 33.1 | 11.5 | 0 | 0 |
| KDNV | 2025-11-01 | 42.3 | 10.8 | 0 | 0 |
| KRPJ | 2025-11-01 | 33.0 | 12.0 | 0 | 0 |
| KAAA | 2025-11-01 | 42.3 | 11.6 | 0 | 0 |
| KIJX | 2025-11-01 | 44.8 | 10.8 | 0 | 0 |
| KTIP | 2025-11-01 |   | 12.0 | 0 | 9 |
| KPPQ | 2025-11-01 | 44.0 | 12.0 | 0 | 0 |
| KORD | 2025-11-02 | 37.9 | 16.2 | 0 | 0 |
| KMDW | 2025-11-02 | 34.8 | 14.8 | 0 | 0 |
| KDPA | 2025-11-02 | 36.1 | 17.0 | 0 | 0 |
| KRFD | 2025-11-02 | 36.9 | 15.4 | 0 | 0 |
| KPIA | 2025-11-02 | 42.2 | 16.1 | 0 | 0 |
| KMLI | 2025-11-02 | 40.9 | 14.2 | 0 | 0 |
| KBMI | 2025-11-02 | 41.5 | 16.9 | 0 | 0 |
| KCMI | 2025-11-02 | 40.8 | 17.1 | 0 | 0 |
| KDEC | 2025-11-02 | 43.1 | 13.6 | 0 | 0 |
| KSPI | 2025-11-02 | 42.0 | 16.1 | 0 | 0 |
| KUIN | 2025-11-02 | 44.8 | 14.2 | 0 | 0 |
| KGBG | 2025-11-02 | 41.9 | 15.8 | 0 | 0 |
| KMQB | 2025-11-02 | 41.7 | 14.0 | 0 | 0 |
| KLOT | 2025-11-02 | 39.1 | 14.8 | 0 | 0 |
| KARR | 2025-11-02 | 35.8 | 15.6 | 0 | 0 |
| KPWK | 2025-11-02 | 36.4 | 15.1 | 0 | 0 |
| KUGN | 2025-11-02 | 36.4 | 14.5 | 0 | 0 |
| KDKB | 2025-11-02 | 38.6 | 13.5 | 0 | 0 |
| KVYS | 2025-11-02 | 39.9 | 15.4 | 0 | 0 |
| KPNT | 2025-11-02 | 41.2 | 16.5 | 0 | 0 |
| KIKK | 2025-11-02 | 41.0 | 16.1 | 0 | 0 |
| KC09 | 2025-11-02 | 40.1 | 16.0 | 0 | 0 |
| KSQI | 2025-11-02 | 39.3 | 14.8 | 0 | 0 |
| KFEP | 2025-11-02 | 39.5 | 15.4 | 0 | 0 |
| KDNV | 2025-11-02 | 38.9 | 18.3 | 0 | 0 |
| KRPJ | 2025-11-02 | 38.1 | 14.5 | 0 | 0 |
| KAAA | 2025-11-02 | 43.3 | 16.1 | 0 | 0 |
| KIJX | 2025-11-02 | 44.0 | 14.6 | 0 | 0 |
| KTIP | 2025-11-02 | 42.0 | 16.6 | 0 | 0 |

… (4,471 more rows in the original file)

## gate\_sensors\_daily\_2025-26.csv

[Open the file](inputs/gate_sensors_daily_2025-26.csv) · CSV table, 200 KB

| sensor\_id | date | tavg | batt\_v | ops\_flag |
|---|---|---|---|---|
| GS-101 | 2025-11-01 | 36.9 | 3.63 | 0 |
| GS-102 | 2025-11-01 | 35.8 | 3.59 | 0 |
| GS-103 | 2025-11-01 | 39.0 | 3.64 | 0 |
| GS-104 | 2025-11-01 | 43.6 | 3.61 | 0 |
| GS-105 | 2025-11-01 | 38.5 | 3.61 | 0 |
| GS-106 | 2025-11-01 | 41.3 | 3.64 | 0 |
| GS-107 | 2025-11-01 | 32.4 | 3.59 | 0 |
| GS-108 | 2025-11-01 | 38.5 | 3.61 | 0 |
| GS-109 | 2025-11-01 | 31.2 | 3.61 | 0 |
| GS-110 | 2025-11-01 | 43.3 | 3.64 | 0 |
| GS-111 | 2025-11-01 | 43.7 | 3.63 | 0 |
| GS-112 | 2025-11-01 | 42.0 | 3.64 | 0 |
| GS-113 | 2025-11-01 | 37.0 | 3.61 | 0 |
| GS-114 | 2025-11-01 | 37.4 | 3.63 | 0 |
| GS-115 | 2025-11-01 | 36.7 | 3.60 | 0 |
| GS-116 | 2025-11-01 | 42.2 | 3.65 | 0 |
| GS-117 | 2025-11-01 | 43.5 | 3.61 | 0 |
| GS-118 | 2025-11-01 | 43.9 | 3.61 | 0 |
| GS-119 | 2025-11-01 | 42.9 | 3.62 | 0 |
| GS-120 | 2025-11-01 | 45.3 | 3.61 | 0 |
| GS-121 | 2025-11-01 | 43.8 | 3.63 | 0 |
| GS-122 | 2025-11-01 | 41.0 | 3.58 | 0 |
| GS-123 | 2025-11-01 | 34.8 | 3.60 | 0 |
| GS-124 | 2025-11-01 | 43.4 | 3.61 | 0 |
| GS-125 | 2025-11-01 | 41.5 | 3.63 | 0 |
| GS-126 | 2025-11-01 | 34.9 | 3.59 | 0 |
| GS-127 | 2025-11-01 | 37.9 | 3.65 | 0 |
| GS-128 | 2025-11-01 | 45.4 | 3.61 | 0 |
| GS-129 | 2025-11-01 | 41.6 | 3.63 | 0 |
| GS-130 | 2025-11-01 | 32.7 | 3.64 | 0 |
| GS-131 | 2025-11-01 | 37.7 | 3.64 | 0 |
| GS-132 | 2025-11-01 | 35.3 | 3.59 | 0 |
| GS-133 | 2025-11-01 | 39.0 | 3.62 | 0 |
| GS-134 | 2025-11-01 | 39.5 | 3.63 | 0 |
| GS-135 | 2025-11-01 | 38.2 | 3.60 | 0 |
| GS-136 | 2025-11-01 | 37.4 | 3.61 | 0 |
| GS-137 | 2025-11-01 | 44.9 | 3.63 | 0 |
| GS-138 | 2025-11-01 | 43.9 | 3.62 | 0 |
| GS-139 | 2025-11-01 | 33.7 | 3.62 | 0 |
| GS-140 | 2025-11-01 | 42.9 | 3.62 | 0 |
| GS-141 | 2025-11-01 | 40.6 | 3.60 | 0 |
| GS-142 | 2025-11-01 | 35.4 | 3.63 | 0 |
| GS-143 | 2025-11-01 | 42.5 | 3.62 | 0 |
| GS-144 | 2025-11-01 | 33.9 | 3.60 | 0 |
| GS-101 | 2025-11-02 | 42.3 | 3.64 | 0 |
| GS-102 | 2025-11-02 | 43.6 | 3.63 | 0 |
| GS-103 | 2025-11-02 | 39.1 | 3.60 | 0 |
| GS-104 | 2025-11-02 | 41.9 | 3.63 | 0 |
| GS-105 | 2025-11-02 | 41.6 | 3.61 | 0 |
| GS-106 | 2025-11-02 | 43.4 | 3.64 | 0 |
| GS-107 | 2025-11-02 | 38.2 | 3.62 | 0 |
| GS-108 | 2025-11-02 | 41.4 | 3.63 | 0 |
| GS-109 | 2025-11-02 | 38.7 | 3.64 | 0 |
| GS-110 | 2025-11-02 | 42.8 | 3.60 | 0 |
| GS-111 | 2025-11-02 | 42.9 | 3.62 | 0 |
| GS-112 | 2025-11-02 | 41.0 | 3.63 | 0 |
| GS-113 | 2025-11-02 | 41.9 | 3.64 | 0 |
| GS-114 | 2025-11-02 | 42.1 | 3.64 | 0 |
| GS-115 | 2025-11-02 | 42.3 | 3.62 | 0 |

… (6,585 more rows in the original file)

## hrda\_background\_at\_points.csv

[Open the file](inputs/hrda_background_at_points.csv) · CSV table, 436 KB

| point\_id | date | bkg\_tavg\_f |
|---|---|---|
| KORD | 2025-11-01 | 34.40 |
| KMDW | 2025-11-01 | 36.40 |
| KDPA | 2025-11-01 | 34.47 |
| KRFD | 2025-11-01 | 31.99 |
| KPIA | 2025-11-01 | 41.08 |
| KMLI | 2025-11-01 | 39.09 |
| KBMI | 2025-11-01 | 40.63 |
| KCMI | 2025-11-01 | 44.16 |
| KDEC | 2025-11-01 | 43.37 |
| KSPI | 2025-11-01 | 43.01 |
| KUIN | 2025-11-01 | 45.79 |
| KGBG | 2025-11-01 | 39.99 |
| KMQB | 2025-11-01 | 41.60 |
| KLOT | 2025-11-01 | 35.98 |
| KARR | 2025-11-01 | 33.73 |
| KPWK | 2025-11-01 | 33.85 |
| KUGN | 2025-11-01 | 30.68 |
| KDKB | 2025-11-01 | 34.12 |
| KVYS | 2025-11-01 | 36.15 |
| KPNT | 2025-11-01 | 37.40 |
| KIKK | 2025-11-01 | 37.82 |
| KC09 | 2025-11-01 | 36.12 |
| KSQI | 2025-11-01 | 34.56 |
| KFEP | 2025-11-01 | 33.34 |
| KDNV | 2025-11-01 | 42.68 |
| KRPJ | 2025-11-01 | 33.18 |
| KAAA | 2025-11-01 | 42.61 |
| KIJX | 2025-11-01 | 45.08 |
| KTIP | 2025-11-01 | 43.79 |
| KPPQ | 2025-11-01 | 43.65 |
| IR01 | 2025-11-01 | 41.33 |
| IR02 | 2025-11-01 | 37.04 |
| IR03 | 2025-11-01 | 40.36 |
| IR04 | 2025-11-01 | 34.77 |
| IR05 | 2025-11-01 | 41.12 |
| IR06 | 2025-11-01 | 40.09 |
| IR07 | 2025-11-01 | 34.77 |
| IR08 | 2025-11-01 | 43.37 |
| IR09 | 2025-11-01 | 38.81 |
| IR10 | 2025-11-01 | 34.21 |
| IR11 | 2025-11-01 | 37.26 |
| IR12 | 2025-11-01 | 37.79 |
| IR13 | 2025-11-01 | 39.73 |
| IR14 | 2025-11-01 | 39.72 |
| IR15 | 2025-11-01 | 42.74 |
| IR16 | 2025-11-01 | 40.98 |
| IR17 | 2025-11-01 | 44.33 |
| IR18 | 2025-11-01 | 44.06 |
| IR19 | 2025-11-01 | 36.19 |
| IR20 | 2025-11-01 | 43.13 |
| IR21 | 2025-11-01 | 36.77 |
| IR22 | 2025-11-01 | 42.77 |
| IR23 | 2025-11-01 | 44.51 |
| IR24 | 2025-11-01 | 42.18 |
| IR25 | 2025-11-01 | 35.28 |
| IR26 | 2025-11-01 | 40.75 |
| GS-101 | 2025-11-01 | 38.11 |
| GS-102 | 2025-11-01 | 38.86 |
| GS-103 | 2025-11-01 | 40.93 |

… (18,665 more rows in the original file)

## ircn\_daily\_2025-26.csv

[Open the file](inputs/ircn_daily_2025-26.csv) · CSV table, 150 KB

| station\_id | date | tavg\_c | wspd\_2m\_ms | srad\_mj\_m2 | snow\_cm | fan\_rpm | ops\_flag |
|---|---|---|---|---|---|---|---|
| IR01 | 2025-11-01 | 5.4 | 4.4 | 3.9 | 0 | 4442 | 0 |
| IR02 | 2025-11-01 | 2.8 | 4.7 | 3.8 | 0 | 4423 | 0 |
| IR03 | 2025-11-01 | 5.0 | 4.4 | 3.9 | 0 | 4408 | 0 |
| IR04 | 2025-11-01 | 1.6 | 4.2 | 4.0 | 0 | 4397 | 0 |
| IR05 | 2025-11-01 | 5.1 | 4.5 | 4.2 | 0 | 4395 | 0 |
| IR06 | 2025-11-01 | 2.9 | 4.7 | 3.8 | 0 | 4480 | 0 |
| IR07 | 2025-11-01 | 1.2 | 4.2 | 3.9 | 0 | 4466 | 0 |
| IR08 | 2025-11-01 |   | 4.4 | 3.9 | 0 | 4350 | 9 |
| IR09 | 2025-11-01 | 5.4 | 4.6 | 3.8 | 0 | 4346 | 0 |
| IR10 | 2025-11-01 | -0.4 | 4.3 | 3.5 | 0 | 4401 | 0 |
| IR11 | 2025-11-01 | 2.2 | 4.6 | 4.0 | 0 | 4413 | 0 |
| IR12 | 2025-11-01 | 2.6 | 4.3 | 4.0 | 0 | 4341 | 0 |
| IR13 | 2025-11-01 | 3.2 | 4.4 | 3.8 | 0 | 4449 | 0 |
| IR14 | 2025-11-01 | 5.8 | 4.6 | 4.0 | 0 | 4500 | 0 |
| IR15 | 2025-11-01 | 4.6 | 4.2 | 4.1 | 0 | 4519 | 0 |
| IR16 | 2025-11-01 | 3.9 | 4.0 | 3.9 | 0 | 4477 | 0 |
| IR17 | 2025-11-01 | 7.2 | 4.2 | 3.8 | 0 | 4515 | 0 |
| IR18 | 2025-11-01 | 6.9 | 4.5 | 4.1 | 0 | 4394 | 0 |
| IR19 | 2025-11-01 | 1.6 | 4.6 | 3.9 | 0 | 4413 | 0 |
| IR20 | 2025-11-01 | 6.7 | 4.6 | 4.0 | 0 | 4400 | 0 |
| IR21 | 2025-11-01 | 2.5 | 4.4 | 3.9 | 0 | 4419 | 0 |
| IR22 | 2025-11-01 | 5.2 | 4.0 | 3.7 | 0 | 4402 | 0 |
| IR23 | 2025-11-01 | 7.0 | 4.4 | 3.8 | 0 | 4535 | 0 |
| IR24 | 2025-11-01 | 3.6 | 4.3 | 3.9 | 0 | 4457 | 0 |
| IR25 | 2025-11-01 | 0.2 | 4.0 | 3.6 | 0 | 4515 | 0 |
| IR26 | 2025-11-01 | 5.5 | 4.3 | 3.9 | 0 | 4359 | 0 |
| IR01 | 2025-11-02 | 5.1 | 5.7 | 10.2 | 0 | 4350 | 0 |
| IR02 | 2025-11-02 | 5.0 | 7.2 | 10.4 | 0 | 4425 | 0 |
| IR03 | 2025-11-02 | 5.8 | 6.9 | 10.5 | 0 | 4435 | 0 |
| IR04 | 2025-11-02 | 4.4 | 5.8 | 10.4 | 0 | 4452 | 0 |
| IR05 | 2025-11-02 | 5.1 | 5.8 | 10.2 | 0 | 4480 | 0 |
| IR06 | 2025-11-02 | 5.7 | 6.0 | 10.5 | 0 | 4428 | 0 |
| IR07 | 2025-11-02 | 3.7 | 5.6 | 10.9 | 0 | 4475 | 0 |
| IR08 | 2025-11-02 | 6.3 | 5.6 | 9.1 | 0 | 4388 | 0 |
| IR09 | 2025-11-02 | 5.4 | 5.5 | 10.4 | 0 | 4404 | 0 |
| IR10 | 2025-11-02 | 2.5 | 5.4 | 10.0 | 0 | 4354 | 0 |
| IR11 | 2025-11-02 | 4.9 | 5.1 | 10.6 | 0 | 4419 | 0 |
| IR12 | 2025-11-02 | 5.3 | 5.6 | 10.8 | 0 | 4578 | 0 |
| IR13 | 2025-11-02 | 5.6 | 6.2 | 11.1 | 0 | 4490 | 0 |
| IR14 | 2025-11-02 | 5.5 | 5.7 | 10.1 | 0 | 4430 | 0 |
| IR15 | 2025-11-02 | 5.6 | 5.8 | 10.4 | 0 | 4387 | 0 |
| IR16 | 2025-11-02 | 3.9 | 6.5 | 11.0 | 0 | 4472 | 0 |
| IR17 | 2025-11-02 | 5.7 | 5.1 | 9.0 | 0 | 4488 | 0 |
| IR18 | 2025-11-02 | 6.2 | 6.1 | 9.5 | 0 | 4472 | 0 |
| IR19 | 2025-11-02 | 4.7 | 5.9 | 11.0 | 0 | 4418 | 0 |
| IR20 | 2025-11-02 | 6.8 | 6.1 | 10.0 | 0 | 4408 | 0 |
| IR21 | 2025-11-02 | 5.4 | 5.4 | 10.9 | 0 | 4418 | 0 |
| IR22 | 2025-11-02 | 6.0 | 6.6 | 9.9 | 0 | 4379 | 0 |
| IR23 | 2025-11-02 | 6.0 | 5.2 | 10.4 | 0 | 4344 | 0 |
| IR24 | 2025-11-02 | 6.1 | 5.4 | 10.4 | 0 | 4407 | 0 |
| IR25 | 2025-11-02 | 3.0 | 6.3 | 10.1 | 0 | 4425 | 0 |
| IR26 | 2025-11-02 | 6.4 | 5.3 | 10.1 | 0 | 4291 | 0 |
| IR01 | 2025-11-03 | 10.0 | 4.4 | 8.7 | 0 | 4381 | 0 |
| IR02 | 2025-11-03 | 7.9 | 4.5 | 9.2 | 0 | 4442 | 0 |
| IR03 | 2025-11-03 | 9.8 | 4.3 | 8.8 | 0 | 4393 | 0 |
| IR04 | 2025-11-03 | 7.6 | 4.2 | 7.9 | 0 | 4427 | 0 |
| IR05 | 2025-11-03 | 8.5 | 4.7 | 9.4 | 0 | 4488 | 0 |
| IR06 | 2025-11-03 | 7.8 | 4.8 | 8.5 | 0 | 4480 | 0 |
| IR07 | 2025-11-03 | 6.1 | 3.8 | 8.6 | 0 | 4410 | 0 |

… (3,867 more rows in the original file)

## rate\_schedule\_7\_critical\_days.xlsx

[Open the file](inputs/rate_schedule_7_critical_days.xlsx) · Excel workbook, 21 KB

**Sheet: Members**

| Point ID | Member | Base load, Dth/day | Heat factor, Dth per HDD | Contract year |
|---|---|---|---|---|
| DP-01 | City of Arbuckle Grove | 920 | 108.6 | 2025-26 |
| DP-02 | City of Bellmont Prairie | 800 | 78 | 2025-26 |
| DP-03 | Village of Carthwright | 250 | 34.7 | 2025-26 |
| DP-04 | City of Dunning Creek | 810 | 92.5 | 2025-26 |
| DP-05 | City of Eastwick | 680 | 84.3 | 2025-26 |
| DP-06 | City of Farrow | 570 | 107.8 | 2025-26 |
| DP-07 | City of Galt Junction | 1200 | 163.2 | 2025-26 |
| DP-08 | City of Hadleigh | 820 | 109.1 | 2025-26 |
| DP-09 | City of Indian Ford | 500 | 91.7 | 2025-26 |
| DP-10 | City of Jessup Center | 1480 | 146.9 | 2025-26 |
| DP-11 | Village of Kettering Mills | 630 | 61.7 | 2025-26 |
| DP-12 | Village of Larkin Springs | 390 | 37.6 | 2025-26 |
| DP-13 | Village of Morland | 550 | 53.1 | 2025-26 |
| DP-14 | Village of New Tamworth | 340 | 40.1 | 2025-26 |
| DP-15 | Village of Ordway | 160 | 22.9 | 2025-26 |
| DP-16 | Village of Pell Prairie | 340 | 43.8 | 2025-26 |
| DP-17 | Village of Quarry Bluff | 510 | 48.8 | 2025-26 |
| DP-18 | City of Rushbrook | 1060 | 113.8 | 2025-26 |
| DP-19 | City of Stavely | 1300 | 140.7 | 2025-26 |
| DP-20 | Village of Tillman Grove | 430 | 45.7 | 2025-26 |
| DP-21 | Village of Underwood Ferry | 320 | 34.8 | 2025-26 |
| DP-22 | Village of Vance Hollow | 260 | 28.1 | 2025-26 |
| DP-23 | City of Wexcombe | 1250 | 156.9 | 2025-26 |
| DP-24 | City of Yarnell | 820 | 91.9 | 2025-26 |

**Sheet: Metered takes**

| Metered take by Critical Day, Dth (gas day beginning 9:00 a.m. on date shown) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Point ID | Member | 2026-01-20 | 2026-01-21 | 2026-01-22 | 2026-01-23 | 2026-02-11 | 2026-02-12 | 2026-02-13 |
| DP-01 | City of Arbuckle Grove | 8334 | 8933 | 8903 | 8461 | 6934 | 7388 | 7244 |
| DP-02 | City of Bellmont Prairie | 6068 | 6240 | 6432 | 6030 | 5470 | 5943 | 5409 |
| DP-03 | Village of Carthwright | 2692 | 2786 | 2850 | 2698 | 2413 | 2445 | 2223 |
| DP-04 | City of Dunning Creek | 6695 | 6798 | 6924 | 6900 | 6111 | 6516 | 5848 |
| DP-05 | City of Eastwick | 6319 | 6388 | 6638 | 6370 | 5730 | 6340 | 5987 |
| DP-06 | City of Farrow | 7578 | 8065 | 8440 | 8227 | 6784 | 6708 | 6635 |
| DP-07 | City of Galt Junction | 12673 | 14427 | 14636 | 13820 | 11317 | 12443 | 11899 |
| DP-08 | City of Hadleigh | 8269 | 8590 | 8357 | 8117 | 7508 | 8157 | 7251 |
| DP-09 | City of Indian Ford | 6738 | 7509 | 7487 | 6850 | 6163 | 6905 | 6424 |
| DP-10 | City of Jessup Center | 11728 | 12069 | 11534 | 11638 | 9875 | 10081 | 9719 |
| DP-11 | Village of Kettering Mills | 4690 | 4883 | 5046 | 4914 | 3951 | 4046 | 4002 |
| DP-12 | Village of Larkin Springs | 2869 | 3003 | 2918 | 2845 | 2685 | 2822 | 2630 |
| DP-13 | Village of Morland | 4124 | 4327 | 4352 | 4058 | 3891 | 4106 | 3770 |
| DP-14 | Village of New Tamworth | 3123 | 3518 | 3571 | 3328 | 2614 | 2800 | 2744 |
| DP-15 | Village of Ordway | 1725 | 1884 | 1918 | 1776 | 1470 | 1589 | 1569 |
| DP-16 | Village of Pell Prairie | 3153 | 3324 | 3446 | 3352 | 2794 | 2767 | 2785 |
| DP-17 | Village of Quarry Bluff | 3589 | 3756 | 3822 | 3889 | 3520 | 3884 | 3455 |
| DP-18 | City of Rushbrook | 7763 | 8110 | 8809 | 8426 | 7632 | 7665 | 7098 |
| DP-19 | City of Stavely | 10346 | 10491 | 11034 | 10306 | 9845 | 9732 | 9238 |
| DP-20 | Village of Tillman Grove | 3596 | 3725 | 3868 | 3744 | 3245 | 3467 | 3119 |
| DP-21 | Village of Underwood Ferry | 2486 | 2541 | 2687 | 2659 | 2300 | 2444 | 2170 |
| DP-22 | Village of Vance Hollow | 2081 | 2193 | 2359 | 2323 | 1834 | 1997 | 1824 |
| DP-23 | City of Wexcombe | 11868 | 13047 | 12776 | 11760 | 11048 | 11969 | 11246 |
| DP-24 | City of Yarnell | 6959 | 7216 | 7758 | 7199 | 6225 | 5968 | 5894 |

**Sheet: Invoices as issued**

| Invoice line | Critical Day | Point ID | Member | Analysed Tavg, F | Analysis SE, F | HDD allowed | Authorised qty, Dth | Metered take, Dth | Chargeable overrun, Dth | Charge, \$ |
|---|---|---|---|---|---|---|---|---|---|---|
| CD26-0101 | 2026-01-20 | DP-01 | City of Arbuckle Grove | -3.9 | 0.25 | 69.31 | 8447 | 8334 | 0 | 0 |
| CD26-0102 | 2026-01-20 | DP-02 | City of Bellmont Prairie | -2.1 | 0.23 | 67.48 | 6063 | 6068 | 5 | 212.5 |
| CD26-0103 | 2026-01-20 | DP-03 | Village of Carthwright | -2.2 | 0.27 | 67.64 | 2597 | 2692 | 95 | 4037.5 |
| CD26-0104 | 2026-01-20 | DP-04 | City of Dunning Creek | 2.8 | 0.24 | 62.59 | 6600 | 6695 | 95 | 4037.5 |
| CD26-0105 | 2026-01-20 | DP-05 | City of Eastwick | -0.4 | 0.23 | 65.78 | 6225 | 6319 | 94 | 3995 |
| CD26-0106 | 2026-01-20 | DP-06 | City of Farrow | -1.3 | 0.23 | 66.68 | 7758 | 7578 | 0 | 0 |
| CD26-0107 | 2026-01-20 | DP-07 | City of Galt Junction | -4.8 | 0.34 | 70.36 | 12683 | 12673 | 0 | 0 |
| CD26-0108 | 2026-01-20 | DP-08 | City of Hadleigh | -1.4 | 0.24 | 66.79 | 8107 | 8269 | 162 | 6885 |
| CD26-0109 | 2026-01-20 | DP-09 | City of Indian Ford | -5.5 | 0.33 | 71.04 | 7015 | 6738 | 0 | 0 |
| CD26-0110 | 2026-01-20 | DP-10 | City of Jessup Center | 0.4 | 0.23 | 64.98 | 11025 | 11728 | 703 | 29877.5 |
| CD26-0111 | 2026-01-20 | DP-11 | Village of Kettering Mills | -0.1 | 0.32 | 65.63 | 4679 | 4690 | 11 | 467.5 |
| CD26-0112 | 2026-01-20 | DP-12 | Village of Larkin Springs | -0.6 | 0.24 | 65.99 | 2871 | 2869 | 0 | 0 |
| CD26-0113 | 2026-01-20 | DP-13 | Village of Morland | -1.7 | 0.22 | 67.06 | 4111 | 4124 | 13 | 552.5 |
| CD26-0114 | 2026-01-20 | DP-14 | Village of New Tamworth | -6.1 | 0.27 | 71.54 | 3209 | 3123 | 0 | 0 |
| CD26-0115 | 2026-01-20 | DP-15 | Village of Ordway | -5.6 | 0.37 | 71.21 | 1791 | 1725 | 0 | 0 |
| CD26-0116 | 2026-01-20 | DP-16 | Village of Pell Prairie | -0.2 | 0.26 | 65.63 | 3214 | 3153 | 0 | 0 |
| CD26-0117 | 2026-01-20 | DP-17 | Village of Quarry Bluff | 0.8 | 0.22 | 64.56 | 3661 | 3589 | 0 | 0 |
| CD26-0118 | 2026-01-20 | DP-18 | City of Rushbrook | 5.5 | 0.45 | 60.24 | 7915 | 7763 | 0 | 0 |
| CD26-0119 | 2026-01-20 | DP-19 | City of Stavely | 0.8 | 0.29 | 64.68 | 10400 | 10346 | 0 | 0 |
| CD26-0120 | 2026-01-20 | DP-20 | Village of Tillman Grove | 2.5 | 0.27 | 62.94 | 3307 | 3596 | 289 | 12282.5 |
| CD26-0121 | 2026-01-20 | DP-21 | Village of Underwood Ferry | 3.5 | 0.27 | 61.94 | 2476 | 2486 | 10 | 425 |
| CD26-0122 | 2026-01-20 | DP-22 | Village of Vance Hollow | -1.8 | 0.23 | 67.18 | 2148 | 2081 | 0 | 0 |
| CD26-0123 | 2026-01-20 | DP-23 | City of Wexcombe | -2.7 | 0.2 | 68.03 | 11924 | 11868 | 0 | 0 |
| CD26-0124 | 2026-01-20 | DP-24 | City of Yarnell | -1 | 0.29 | 66.48 | 6929 | 6959 | 30 | 1275 |
| CD26-0201 | 2026-01-21 | DP-01 | City of Arbuckle Grove | -7.2 | 0.26 | 72.63 | 8807 | 8933 | 126 | 5355 |
| CD26-0202 | 2026-01-21 | DP-02 | City of Bellmont Prairie | -4.4 | 0.24 | 69.79 | 6244 | 6240 | 0 | 0 |
| CD26-0203 | 2026-01-21 | DP-03 | Village of Carthwright | -4.1 | 0.27 | 69.54 | 2663 | 2786 | 123 | 5227.5 |
| CD26-0204 | 2026-01-21 | DP-04 | City of Dunning Creek | 3.6 | 0.25 | 61.81 | 6528 | 6798 | 270 | 11475 |
| CD26-0205 | 2026-01-21 | DP-05 | City of Eastwick | -0.7 | 0.23 | 66.08 | 6250 | 6388 | 138 | 5865 |
| CD26-0206 | 2026-01-21 | DP-06 | City of Farrow | -2 | 0.24 | 67.39 | 7835 | 8065 | 230 | 9775 |
| CD26-0207 | 2026-01-21 | DP-07 | City of Galt Junction | -13.1 | 0.34 | 78.66 | 14037 | 14427 | 390 | 16575 |
| CD26-0208 | 2026-01-21 | DP-08 | City of Hadleigh | -4.7 | 0.24 | 70.09 | 8467 | 8590 | 123 | 5227.5 |
| CD26-0209 | 2026-01-21 | DP-09 | City of Indian Ford | -12.2 | 0.33 | 77.74 | 7629 | 7509 | 0 | 0 |
| CD26-0210 | 2026-01-21 | DP-10 | City of Jessup Center | -1 | 0.23 | 66.38 | 11231 | 12069 | 838 | 35615 |
| CD26-0211 | 2026-01-21 | DP-11 | Village of Kettering Mills | -1.2 | 0.32 | 66.73 | 4747 | 4883 | 136 | 5780 |
| CD26-0212 | 2026-01-21 | DP-12 | Village of Larkin Springs | -1.6 | 0.24 | 66.99 | 2909 | 3003 | 94 | 3995 |
| CD26-0213 | 2026-01-21 | DP-13 | Village of Morland | -4.7 | 0.22 | 70.06 | 4270 | 4327 | 57 | 2422.5 |
| CD26-0214 | 2026-01-21 | DP-14 | Village of New Tamworth | -10.7 | 0.27 | 76.14 | 3393 | 3518 | 125 | 5312.5 |
| CD26-0215 | 2026-01-21 | DP-15 | Village of Ordway | -10.6 | 0.37 | 76.21 | 1905 | 1884 | 0 | 0 |
| CD26-0216 | 2026-01-21 | DP-16 | Village of Pell Prairie | -0.1 | 0.26 | 65.53 | 3210 | 3324 | 114 | 4845 |
| CD26-0217 | 2026-01-21 | DP-17 | Village of Quarry Bluff | 3.8 | 0.24 | 61.59 | 3516 | 3756 | 240 | 10200 |
| CD26-0218 | 2026-01-21 | DP-18 | City of Rushbrook | 6.1 | 0.46 | 59.66 | 7849 | 8110 | 261 | 11092.5 |
| CD26-0219 | 2026-01-21 | DP-19 | City of Stavely | 2.4 | 0.29 | 63.08 | 10175 | 10491 | 316 | 13430 |
| CD26-0220 | 2026-01-21 | DP-20 | Village of Tillman Grove | 1.4 | 0.27 | 64.04 | 3357 | 3725 | 368 | 15640 |
| CD26-0221 | 2026-01-21 | DP-21 | Village of Underwood Ferry | 1.2 | 0.27 | 64.24 | 2556 | 2541 | 0 | 0 |
| CD26-0222 | 2026-01-21 | DP-22 | Village of Vance Hollow | -3.9 | 0.24 | 69.29 | 2207 | 2193 | 0 | 0 |
| CD26-0223 | 2026-01-21 | DP-23 | City of Wexcombe | -9.1 | 0.2 | 74.43 | 12928 | 13047 | 119 | 5057.5 |
| CD26-0224 | 2026-01-21 | DP-24 | City of Yarnell | -4 | 0.29 | 69.48 | 7205 | 7216 | 11 | 467.5 |
| CD26-0301 | 2026-01-22 | DP-01 | City of Arbuckle Grove | -5.9 | 0.26 | 71.33 | 8666 | 8903 | 237 | 10072.5 |
| CD26-0302 | 2026-01-22 | DP-02 | City of Bellmont Prairie | -4 | 0.24 | 69.39 | 6213 | 6432 | 219 | 9307.5 |
| CD26-0303 | 2026-01-22 | DP-03 | Village of Carthwright | -1.6 | 0.27 | 67.04 | 2576 | 2850 | 274 | 11645 |
| CD26-0304 | 2026-01-22 | DP-04 | City of Dunning Creek | 0.6 | 0.25 | 64.81 | 6805 | 6924 | 119 | 5057.5 |
| CD26-0305 | 2026-01-22 | DP-05 | City of Eastwick | 0.3 | 0.24 | 65.09 | 6167 | 6638 | 471 | 20017.5 |
| CD26-0306 | 2026-01-22 | DP-06 | City of Farrow | -4 | 0.24 | 69.39 | 8051 | 8440 | 389 | 16532.5 |
| CD26-0307 | 2026-01-22 | DP-07 | City of Galt Junction | -10.8 | 0.34 | 76.36 | 13662 | 14636 | 974 | 41395 |
| CD26-0308 | 2026-01-22 | DP-08 | City of Hadleigh | -2.1 | 0.24 | 67.49 | 8184 | 8357 | 173 | 7352.5 |
| CD26-0309 | 2026-01-22 | DP-09 | City of Indian Ford | -9.7 | 0.33 | 75.24 | 7400 | 7487 | 87 | 3697.5 |
| CD26-0310 | 2026-01-22 | DP-10 | City of Jessup Center | -0.4 | 0.23 | 65.78 | 11143 | 11534 | 391 | 16617.5 |
| CD26-0311 | 2026-01-22 | DP-11 | Village of Kettering Mills | -2.5 | 0.33 | 68.04 | 4828 | 5046 | 218 | 9265 |

… (110 more rows in the original file)

**Sheet: Disputes**

| Point ID | Member | Critical Days disputed | Amount disputed, \$ | Received |
|---|---|---|---|---|
| DP-02 | City of Bellmont Prairie | Jan 20-23 | 18317.5 | 2026-03-28 |
| DP-03 | Village of Carthwright | Jan 20-23 | 26945 | 2026-05-15 |
| DP-08 | City of Hadleigh | Jan 20-23 | 27752.5 | 2026-03-11 |
| DP-10 | City of Jessup Center | Jan 20-23 | 85042.5 | 2026-04-06 |
| DP-11 | Village of Kettering Mills | Jan 20-23 | 19465 | 2026-03-19 |
| DP-12 | Village of Larkin Springs | Jan 20-23 | 6800 | 2026-03-22 |
| DP-16 | Village of Pell Prairie | Jan 20-23 | 11942.5 | 2026-05-08 |
| DP-18 | City of Rushbrook | Jan 20-23 | 36762.5 | 2026-05-24 |
| DP-19 | City of Stavely | Jan 20-23 | 23630 | 2026-05-11 |
| DP-21 | Village of Underwood Ferry | Jan 20-23 | 7140 | 2026-03-12 |
| DP-24 | City of Yarnell | Jan 20-23 | 9392.5 | 2026-03-21 |

## station\_list.xlsx

[Open the file](inputs/station_list.xlsx) · Excel workbook, 15 KB

**Sheet: ASOS-AWOS**

| Station | Name | Lat | Lon | Elev ft | Temp sensor | In analysis since |
|---|---|---|---|---|---|---|
| KORD | Chicago O'Hare Intl | 41.98 | -87.9 | 668 | Aspirated (federal/state aviation) | 2019-11-01 |
| KMDW | Chicago Midway Intl | 41.79 | -87.75 | 620 | Aspirated (federal/state aviation) | 2019-11-01 |
| KDPA | DuPage | 41.91 | -88.25 | 759 | Aspirated (federal/state aviation) | 2019-11-01 |
| KRFD | Chicago Rockford Intl | 42.2 | -89.1 | 742 | Aspirated (federal/state aviation) | 2019-11-01 |
| KPIA | Peoria Intl | 40.66 | -89.69 | 661 | Aspirated (federal/state aviation) | 2019-11-01 |
| KMLI | Quad Cities Intl | 41.45 | -90.51 | 590 | Aspirated (federal/state aviation) | 2019-11-01 |
| KBMI | Central Illinois Rgnl | 40.48 | -88.92 | 871 | Aspirated (federal/state aviation) | 2019-11-01 |
| KCMI | Univ. of Illinois Willard | 40.04 | -88.28 | 755 | Aspirated (federal/state aviation) | 2019-11-01 |
| KDEC | Decatur | 39.83 | -88.87 | 682 | Aspirated (federal/state aviation) | 2019-11-01 |
| KSPI | Springfield Capital | 39.84 | -89.68 | 598 | Aspirated (federal/state aviation) | 2019-11-01 |
| KUIN | Quincy Rgnl | 39.94 | -91.19 | 768 | Aspirated (federal/state aviation) | 2019-11-01 |
| KGBG | Galesburg Muni | 40.94 | -90.43 | 764 | Aspirated (federal/state aviation) | 2019-11-01 |
| KMQB | Macomb Muni | 40.52 | -90.65 | 707 | Aspirated (federal/state aviation) | 2019-11-01 |
| KLOT | Lewis University | 41.61 | -88.1 | 679 | Aspirated (federal/state aviation) | 2019-11-01 |
| KARR | Aurora Muni | 41.77 | -88.48 | 712 | Aspirated (federal/state aviation) | 2019-11-01 |
| KPWK | Chicago Executive | 42.11 | -87.9 | 647 | Aspirated (federal/state aviation) | 2019-11-01 |
| KUGN | Waukegan National | 42.42 | -87.87 | 727 | Aspirated (federal/state aviation) | 2019-11-01 |
| KDKB | DeKalb Taylor Muni | 41.93 | -88.71 | 914 | Aspirated (federal/state aviation) | 2019-11-01 |
| KVYS | Illinois Valley Rgnl | 41.35 | -89.15 | 654 | Aspirated (federal/state aviation) | 2019-11-01 |
| KPNT | Pontiac Muni | 40.92 | -88.62 | 660 | Aspirated (federal/state aviation) | 2019-11-01 |
| KIKK | Greater Kankakee | 41.07 | -87.85 | 630 | Aspirated (federal/state aviation) | 2019-11-01 |
| KC09 | Morris Muni | 41.43 | -88.42 | 588 | Aspirated (federal/state aviation) | 2019-11-01 |
| KSQI | Whiteside County | 41.74 | -89.68 | 648 | Aspirated (federal/state aviation) | 2019-11-01 |
| KFEP | Albertus | 42.25 | -89.58 | 859 | Aspirated (federal/state aviation) | 2019-11-01 |
| KDNV | Vermilion Rgnl | 40.2 | -87.6 | 697 | Aspirated (federal/state aviation) | 2019-11-01 |
| KRPJ | Rochelle Muni | 41.89 | -89.08 | 781 | Aspirated (federal/state aviation) | 2019-11-01 |
| KAAA | Logan County | 40.16 | -89.33 | 597 | Aspirated (federal/state aviation) | 2019-11-01 |
| KIJX | Jacksonville Muni | 39.77 | -90.24 | 624 | Aspirated (federal/state aviation) | 2019-11-01 |
| KTIP | Rantoul National | 40.29 | -88.14 | 737 | Aspirated (federal/state aviation) | 2019-11-01 |
| KPPQ | Pittsfield Penstone | 39.64 | -90.78 | 710 | Aspirated (federal/state aviation) | 2019-11-01 |

**Sheet: IRCN**

| Station ID | Name | Lat | Lon | Elev ft | Temp sensor | Last calibrated | In analysis since | Remarks |
|---|---|---|---|---|---|---|---|---|
| IR01 | Ames Corner | 40.545 | -90.634 | 848 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-10-21 | 2021-11-01 |   |
| IR02 | Burr Flat | 40.89 | -88.653 | 806 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-02 | 2021-11-01 |   |
| IR03 | Harkness Farm | 40.485 | -88.95 | 759 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-10-02 | 2021-11-01 |   |
| IR04 | Green Branch | 41.765 | -89.711 | 854 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-01 | 2021-11-01 |   |
| IR05 | Panther Grove | 40.601 | -88.423 | 850 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-07 | 2021-11-01 |   |
| IR06 | Teller Flats | 41.083 | -89.663 | 824 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-10-15 | 2021-11-01 | Grass plot, farm lane 60 m N |
| IR07 | Sugar Ridge | 42.139 | -90.048 | 635 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-08 | 2021-11-01 |   |
| IR08 | Otter Township | 39.605 | -88.411 | 826 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-10-21 | 2021-11-01 |   |
| IR09 | Bonus Prairie | 40.974 | -90.83 | 773 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-25 | 2021-11-01 |   |
| IR10 | Coal Hollow | 42.257 | -88.432 | 653 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-07 | 2021-11-01 |   |
| IR11 | Marsh Road | 41.896 | -90.685 | 664 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-19 | 2021-11-01 | Grass plot, farm lane 60 m N |
| IR12 | Beaver Township | 41.449 | -89.983 | 529 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-05 | 2021-11-01 |   |
| IR13 | Corbin Sands | 40.934 | -89.224 | 792 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-09 | 2021-11-01 |   |
| IR14 | Pike Moraine | 40.186 | -89.994 | 832 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-20 | 2021-11-01 |   |
| IR15 | Drum Field | 40.787 | -90.078 | 849 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-07 | 2021-11-01 | Grass plot, farm lane 60 m N |
| IR16 | Salter Plot | 40.6 | -87.928 | 615 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-10-09 | 2021-11-01 |   |
| IR17 | Friends Corner | 39.73 | -87.915 | 637 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-18 | 2021-11-01 |   |
| IR18 | Long Slough | 39.626 | -89.31 | 754 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-22 | 2021-11-01 | Grass plot, farm lane 60 m N |
| IR19 | Maddox Farm | 41.401 | -88.797 | 782 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-06 | 2021-11-01 | Corn/soybean stubble around plot |
| IR20 | Spring Lane | 39.952 | -90.647 | 539 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-26 | 2021-11-01 | Grass plot, farm lane 60 m N |
| IR21 | Haw Branch | 41.815 | -90.11 | 824 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-16 | 2021-11-01 | Grass plot, farm lane 60 m N |
| IR22 | Crooked Run | 40.263 | -88.566 | 719 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-11 | 2021-11-01 |   |
| IR23 | Upland Plot | 40.243 | -90.932 | 529 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-12 | 2021-11-01 |   |
| IR24 | Camp Township | 41.103 | -90.109 | 744 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-09-27 | 2021-11-01 |   |
| IR25 | Hendricks Plot | 42.416 | -90.185 | 754 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-10-12 | 2021-11-01 | Corn/soybean stubble around plot |
| IR26 | Willow Bend | 40.264 | -90.386 | 615 | Platinum RTD in fan-aspirated shield, 1.5 m | 2025-08-17 | 2021-11-01 |   |

**Sheet: Gate sensors**

| Sensor ID | Location | Lat | Lon | Elev ft | Temp sensor | Installed | Remarks |
|---|---|---|---|---|---|---|---|
| GS-101 | Arbuckle Grove City Gate | 41.437 | -90.081 | 670 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-17 |   |
| GS-102 | Bellmont Prairie City Gate | 41.074 | -89.049 | 685 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-17 |   |
| GS-103 | Carthwright City Gate | 40.596 | -87.798 | 633 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-17 |   |
| GS-104 | Dunning Creek City Gate | 39.981 | -88.584 | 756 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-18 |   |
| GS-105 | Eastwick City Gate | 40.828 | -89.262 | 854 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-20 |   |
| GS-106 | Farrow City Gate | 40.787 | -90 | 782 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-22 | On fence line, S side of meter building |
| GS-107 | Galt Junction City Gate | 42.244 | -90.013 | 586 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-22 |   |
| GS-108 | Hadleigh City Gate | 40.864 | -88.267 | 807 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-24 |   |
| GS-109 | Indian Ford City Gate | 42.363 | -88.801 | 581 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-25 |   |
| GS-110 | Jessup Center City Gate | 40.401 | -89.637 | 794 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-25 |   |
| GS-111 | Kettering Mills City Gate | 40.436 | -90.987 | 838 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-26 |   |
| GS-112 | Larkin Springs City Gate | 40.492 | -88.314 | 842 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-26 |   |
| GS-113 | Morland City Gate | 41.226 | -88.709 | 675 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-26 | Re-levelled 11/04 |
| GS-114 | New Tamworth City Gate | 41.771 | -90.114 | 644 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-28 |   |
| GS-115 | Ordway City Gate | 41.855 | -90.681 | 728 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-28 |   |
| GS-116 | Pell Prairie City Gate | 40.254 | -90.259 | 773 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-09-28 |   |
| GS-117 | Quarry Bluff City Gate | 40.183 | -88.955 | 524 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-01 |   |
| GS-118 | Rushbrook City Gate | 39.682 | -87.74 | 609 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-01 | On fence line, S side of meter building |
| GS-119 | Stavely City Gate | 40.211 | -87.645 | 555 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-03 |   |
| GS-120 | Tillman Grove City Gate | 39.802 | -88.867 | 686 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-05 |   |
| GS-121 | Underwood Ferry City Gate | 39.756 | -89.297 | 594 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-05 |   |
| GS-122 | Vance Hollow City Gate | 40.469 | -90.014 | 730 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-06 |   |
| GS-123 | Wexcombe City Gate | 41.946 | -88.656 | 801 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-06 |   |
| GS-124 | Yarnell City Gate | 40.983 | -90.781 | 632 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-07 |   |
| GS-125 | Kirk Rd Interconnect | 40.634 | -89.686 | 657 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-07 |   |
| GS-126 | Lateral 4 MP 14 | 41.738 | -88.489 | 705 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-09 |   |
| GS-127 | Station 31 Regulator | 41.07 | -89.695 | 733 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-11 |   |
| GS-128 | South Tap 2 | 39.642 | -89.261 | 617 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-11 |   |
| GS-129 | Ransom Rd Regulator | 40.529 | -90.349 | 774 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-11 |   |
| GS-130 | North Interconnect B | 42.063 | -89.4 | 613 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-12 | Battery replaced 1/27 |
| GS-131 | East Tap 5 | 41.401 | -87.769 | 547 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-12 |   |
| GS-132 | Lateral 2 MP 31 | 41.442 | -89.607 | 562 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-13 |   |
| GS-133 | Station 12 Regulator | 41.39 | -90.857 | 621 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-13 |   |
| GS-134 | Mercer Rd Interconnect | 41.221 | -90.533 | 813 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-15 | Logger swapped 12/18; reconfigured 12/24 |
| GS-135 | South Tap 6 | 41.111 | -88.357 | 607 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-16 |   |
| GS-136 | Station 40 Regulator | 40.809 | -87.705 | 585 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-16 | On fence line, S side of meter building |
| GS-137 | Lateral 7 MP 22 | 39.954 | -89.957 | 650 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-16 |   |
| GS-138 | East Tap 9 | 40.007 | -87.758 | 744 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-17 |   |
| GS-139 | Lateral 9 MP 3 | 42.417 | -89.824 | 588 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-17 |   |
| GS-140 | West Interconnect A | 40.687 | -90.935 | 818 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-18 |   |
| GS-141 | River Rd Regulator | 41.655 | -90.882 | 680 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-19 |   |
| GS-142 | Station 27 Regulator | 41.654 | -88.94 | 657 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-19 |   |
| GS-143 | Main Line MP 88 | 40.482 | -89.223 | 684 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-21 |   |
| GS-144 | Station 19 Regulator | 42.391 | -88.213 | 835 | GS-200 in GS-RS6 shield, 1.5 m, gravel lot | 2025-10-22 |   |

**Sheet: Delivery points**

| Point ID | Member | Lat | Lon |
|---|---|---|---|
| DP-01 | Arbuckle Grove | 41.443 | -90.073 |
| DP-02 | Bellmont Prairie | 41.076 | -89.047 |
| DP-03 | Carthwright | 40.59 | -87.803 |
| DP-04 | Dunning Creek | 39.988 | -88.582 |
| DP-05 | Eastwick | 40.822 | -89.256 |
| DP-06 | Farrow | 40.78 | -90.003 |
| DP-07 | Galt Junction | 42.246 | -90.021 |
| DP-08 | Hadleigh | 40.861 | -88.27 |
| DP-09 | Indian Ford | 42.367 | -88.792 |
| DP-10 | Jessup Center | 40.402 | -89.639 |
| DP-11 | Kettering Mills | 40.439 | -90.995 |
| DP-12 | Larkin Springs | 40.487 | -88.315 |
| DP-13 | Morland | 41.226 | -88.703 |
| DP-14 | New Tamworth | 41.771 | -90.12 |
| DP-15 | Ordway | 41.853 | -90.68 |
| DP-16 | Pell Prairie | 40.254 | -90.258 |
| DP-17 | Quarry Bluff | 40.186 | -88.953 |
| DP-18 | Rushbrook | 39.681 | -87.735 |
| DP-19 | Stavely | 40.21 | -87.645 |
| DP-20 | Tillman Grove | 39.799 | -88.869 |
| DP-21 | Underwood Ferry | 39.755 | -89.295 |
| DP-22 | Vance Hollow | 40.467 | -90.014 |
| DP-23 | Wexcombe | 41.942 | -88.65 |
| DP-24 | Yarnell | 40.986 | -90.782 |

**Sheet: File columns**

| File | Column | Meaning |
|---|---|---|
| asos\_daily | tavg\_f | Daily mean 2 m temperature, deg F, midnight to midnight CST |
| asos\_daily | wspd\_avg\_mph | Daily mean 10 m wind, mph |
| asos\_daily | snow\_depth\_in | Morning snow depth, whole inches |
| ircn\_daily | tavg\_c | Daily mean 1.5 m temperature, deg C, midnight to midnight CST |
| ircn\_daily | wspd\_2m\_ms | Daily mean 2 m wind, m/s |
| ircn\_daily | srad\_mj\_m2 | Daily total incoming solar radiation, MJ per square metre |
| ircn\_daily | snow\_cm | Morning snow depth, cm |
| ircn\_daily | fan\_rpm | Shield fan speed, daily mean |
| gate\_sensors\_daily | tavg | Daily mean temperature as sent by the logger, midnight to midnight CST |
| gate\_sensors\_daily | batt\_v | Battery voltage, daily mean |
| hrda\_background\_at\_points | bkg\_tavg\_f | HRDA daily mean at the station or delivery point, deg F |
| all station files | ops\_flag | 0 used in the issued analysis, 2 failed background check, 9 missing |
