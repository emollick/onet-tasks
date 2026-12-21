# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AD-1\_Monitoring\_Plan\_Rev2\_extract.pdf

[Open the file](inputs/AD-1_Monitoring_Plan_Rev2_extract.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
AD-1 Meteorological Monitoring Plan, Rev. 2
Page 1
Meteorological Monitoring Plan
Station AD-1, Antelope Draw Project, Pinal County, Arizona
Prepared for Mineral Wash Copper Company by Ocotillo Met Services, LLC
Rev. 2, December 2024. Approved by the Central Arizona Air Quality District, January 9, 2025
Extract: Sections 3 to 8
3. Station and instruments
AD-1 is a 10-m tilt-down tower at 33.1187° N, 111.2093° W (WGS84), elevation 716 m (2,349 ft). Table
1 lists the instruments and Table 2 the criteria that calibrations, audits and checks must meet.
Table 1. Instruments
Parameter
Height
Instrument
Range
Wind speed
10 m
R.M. Young 05305 Wind Monitor-AQ
0–50 m/s
Wind direction
10 m
R.M. Young 05305 Wind Monitor-AQ
0–360°
Temperature and delta-T
2 m, 10 m
R.M. Young 41342 RTD, matched pair, aspirated
shields
−50 to +50 °C
Relative humidity
2 m
Vaisala HMP155, or equal
0–100%
Solar radiation
2 m
Kipp & Zonen CMP6
0–2,000 W/m²
Barometric pressure
1.5 m
Vaisala PTB110
800–1,100 hPa
Precipitation
0.5 m
Texas Electronics TR-525USW, 0.254 mm (0.01 in)
per tip
—
Table 2. Acceptance criteria (site minus standard)
Parameter
Criterion
Wind speed
±0.2 m/s at or below 5 m/s; ±5% above 5 m/s. Starting threshold no more than 0.5 m/s
Wind direction
±5°, including sensor orientation
Temperature
±0.5 °C
Delta-T
±0.1 °C
Relative humidity
±7% RH
Solar radiation
±5% of standard
Barometric pressure
±3 hPa
Precipitation
±10% of input volume
4. Data acquisition
The logger scans each sensor once per second and stores hourly values. All times are MST, hour
beginning. Wind speed is the scalar mean. Wind direction is the unit-vector mean direction from which
the wind blows. Sigma theta is by the Yamartino method. Gust is the highest 3-second mean in the
hour. Delta-T is the 10-m temperature minus the 2-m temperature. Precipitation is the hourly total.
5. Data validation
Each parameter carries a flag for each hour (Table 3). Where the logger recorded a value it stays in the
file whatever the flag, so that the validation can be reviewed. Values flagged C or I are not used in any
statistic. Missing values are blank.

--- page 2 of 2 ---
AD-1 Meteorological Monitoring Plan, Rev. 2
Page 2
Table 3. Validation flags
Flag
Meaning
Counts as valid
V
Valid
Yes
R
Unusual value, reviewed and confirmed valid
Yes
C
Calibration, audit, check or maintenance
No
I
Instrument malfunction or out of tolerance
No
M
Missing, not recorded
No
If a sensor fails a criterion in Table 2, its data are invalidated back to the last check it passed, unless
the record shows a later onset. No missing or invalid hours are filled or estimated.
6. Data capture and calculation
a) Data capture is valid hours divided by all hours in the period, in percent. The goal is at least 90%
for each parameter in each calendar quarter.
b) Where capture for a parameter falls below 90% in a quarter, the report gives the cause, the hours
lost and the corrective action.
c) A monthly or quarterly mean or extreme is reported only if capture for that period is at least 75%.
Otherwise the entry is “ID” (insufficient data). Daily values need at least 18 valid hours.
d) Precipitation totals are the sum of valid hours. A total is footnoted where hours were lost that could
have had rain.
e) Quarterly means come from all valid hours in the quarter, not from the three monthly means.
f) A calm is a valid hour with mean wind speed below 0.5 m/s. Calms count in mean wind speed and
in the total for wind rose percentages, but are not given a direction.
g) Wind roses use hours with both speed and direction valid, 16 sectors centered on the compass
points, and speed classes of 0.5–2.1, 2.1–3.6, 3.6–5.7, 5.7–8.8, 8.8–11.1 and 11.1 m/s and over.
h) The prevailing direction is the sector with the most hours.
i)
A day runs from 00:00 to 23:59 MST. A day with measurable precipitation has at least one tip
(0.254 mm).
7. Quality assurance schedule
OMS calibrates all sensors each January and July. An independent firm audits all sensors each April
and October. OMS visits monthly, cleans the pyranometer and gauge, and compares relative humidity
with a reference hygrometer. Data are retrieved daily and reviewed weekly.
8. Quarterly report
OMS submits a report to the District through Mineral Wash Copper Company within 60 days after each
calendar quarter ends. The validated hourly file is submitted alongside it. The report includes:
a) station and instrument description, with serial numbers of instruments in service and any changes
b) site visits, maintenance and causes of data loss
c) calibration or audit results
d) data capture by parameter, by month and for the quarter
e) monthly and quarterly statistics for each parameter
f) wind rose for the quarter and discussion of wind patterns
g) discussion of temperature, humidity, radiation, pressure and precipitation, with notable weather
h) comparison with the same quarter in earlier years of the station record
i)
table of daily values
```

## AD-1\_Performance\_Audit\_DS-26-0417.pdf

[Open the file](inputs/AD-1_Performance_Audit_DS-26-0417.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
DS-26-0417, AD-1, April 22, 2026
Page 1
Desert Standard Audit & Calibration, Inc.
Tucson, Arizona
Performance Audit Report DS-26-0417
Station
AD-1, Antelope Draw Project, Pinal County, AZ
Audit date
April 22, 2026, 09:00–14:50 MST
Operator
Ocotillo Met Services, LLC (A. Palmer present)
Auditor
Kimberly Estrada
Criteria
AD-1 Meteorological Monitoring Plan, Rev. 2, Table 2
Report date
May 6, 2026
1. Audit standards
Standard
Model
Serial no.
Certified
Synchronous motor drive
R.M. Young 18802
CA 04471
11/18/2025
Torque disc
R.M. Young 18310
TD 2209
11/18/2025
Vane angle bench stand
R.M. Young 18112
VA 0916
11/18/2025
Reference thermometer
Fluke 1523 with PRT
2847110
9/30/2025
Reference hygrometer
Rotronic HP32 / HC2A-S
61502284
1/14/2026
Reference pyranometer
Kipp & Zonen CMP11
128803
8/21/2025
Reference barometer
Vaisala PTB330
P1940226
2/3/2026
Graduated cylinder, 500 mL
Class A
DS-118
—
2. Wind speed (sensor WM 148213)
Motor (rpm)
Standard (m/s)
Site (m/s)
Difference
Result
0
0.00
0.00
0.00 m/s
Pass
200
1.02
1.02
0.00 m/s
Pass
800
4.10
4.11
+0.01 m/s
Pass
1,500
7.68
7.68
0.0%
Pass
3,000
15.36
15.34
−0.1%
Pass
5,000
25.60
25.57
−0.1%
Pass
Starting threshold from torque disc: 0.4 m/s. Criterion 0.5 m/s. Pass.
3. Wind direction (sensor WM 148213)
Standard (°)
Site (°)
Difference (°)
Result
45
45.8
+0.8
Pass
90
90.3
+0.3
Pass
135
135.9
+0.9
Pass
180
181.2
+1.2
Pass
225
226.4
+1.4
Pass
270
271.1
+1.1
Pass
315
315.7
+0.7
Pass
360
360.4
+0.4
Pass
Crossarm orientation by GPS bearing: +0.6° from true. Largest total error including orientation: +2.0° at
225°. Pass.

--- page 2 of 2 ---
DS-26-0417, AD-1, April 22, 2026
Page 2
4. Temperature and delta-T (sensors TS 30177, 2 m, and TS 30178, 10 m)
Bath (°C)
2 m (°C)
2 m diff.
10 m (°C)
10 m diff.
Delta-T, 10 m − 2 m
Result
0.05
0.12
+0.07
0.08
+0.03
−0.04
Pass
19.79
19.86
+0.07
19.90
+0.11
+0.04
Pass
44.96
44.90
−0.06
44.95
−0.01
+0.05
Pass
5. Relative humidity
Time
Sensor
Standard (% RH)
Site (% RH)
Difference (%
RH)
Result
10:20
HMP155 R4820117
15.3
27.8
+12.5
Fail
13:20
HMP155 R4820117
9.6
22.1
+12.5
Fail
14:45
HMP155 T1530442 (replacement)
9.1
9.4
+0.3
Pass
6. Solar radiation, collocated hourly means (sensor 180446)
Hour beginning
Standard (W/m²)
Site (W/m²)
Difference
Result
10:00
860
851
−1.0%
Pass
11:00
942
930
−1.3%
Pass
12:00
967
953
−1.4%
Pass
7. Barometric pressure and precipitation
Parameter
Standard
Site
Difference
Result
Pressure, 10:30 (N2310558)
928.0 hPa
928.3 hPa
+0.3 hPa
Pass
Precipitation, 412 mL (61190-817)
12.70 mm (50 tips)
12.19 mm (48 tips)
−4.0%
Pass
8. Findings
One finding. The relative humidity sensor read about 12.5% RH high against a criterion of ±7% RH. The
operator replaced it during the audit and the replacement passed. All other sensors met the criteria.
Siting, guying, grounding and records were satisfactory. No open items remain from the October 2025
audit.
Kimberly Estrada
Senior Auditor, Desert Standard Audit & Calibration, Inc.
```

## AD-1\_Q1\_2026\_Quarterly\_Report.docx

[Open the file](inputs/AD-1_Q1_2026_Quarterly_Report.docx) · Word document, 326 KB

**Ocotillo Met Services, LLC**

**Quarterly Meteorological Monitoring Report**

First Quarter 2026 (January 1 – March 31, 2026)

Station AD-1, Antelope Draw Project  
Pinal County, Arizona

Prepared for:  
Mineral Wash Copper Company  
Florence, Arizona

Submitted to:  
Central Arizona Air Quality District

Report no. OMS-AD1-26Q1  
May 14, 2026

Prepared by: Folake Smith, Meteorologist  
Reviewed by: Melissa Torres, CCM, Principal Meteorologist

Distribution: Dwight Garza (Mineral Wash Copper Company); Jessica Fernandez (Central Arizona Air Quality District); OMS file

#### 1.0 Introduction

Mineral Wash Copper Company (MWCC) operates a 10-m meteorological tower, Station AD-1, at its Antelope Draw Project in Pinal County, Arizona. Ocotillo Met Services, LLC (OMS) maintains the station, validates the data and prepares quarterly reports under the Meteorological Monitoring Plan (Rev. 2, December 2024) approved by the Central Arizona Air Quality District (the District). The record is intended to support dispersion modeling for the project’s air quality permit application. Monitoring began October 1, 2022.

This report covers January 1 through March 31, 2026. It describes station operation and quality assurance during the quarter, reports data capture, and summarizes the validated meteorological data. The hourly data file is submitted separately in electronic form.

All times are Mountain Standard Time (MST) and refer to the beginning of the hour. Arizona does not observe daylight saving time.

##### 1.1 Station description

AD-1 stands on an open bajada at 716 m (2,349 ft) above mean sea level, at 33.1187° N, 111.2093° W. The ground falls gently to the west-southwest and rises to higher terrain about 6 km to the east-northeast. Vegetation is sparse creosote and bursage, generally under 1.5 m tall. The nearest obstruction is the 2.4-m equipment shelter, 31 m north of the tower.

Table 1. Instrumentation at AD-1

| **Parameter**              | **Height**   | **Instrument**                                               | **Serial no.**   |
|----------------------------|--------------|--------------------------------------------------------------|------------------|
| Wind speed, wind direction | 10 m         | R.M. Young 05305 Wind Monitor-AQ                             | WM 148213        |
| Temperature; delta-T       | 2 m and 10 m | R.M. Young 41342 RTD pair, 43502 aspirated shields           | TS 30177 / 30178 |
| Relative humidity          | 2 m          | Vaisala HMP155                                               | R4820117         |
| Solar radiation            | 2 m          | Kipp & Zonen CMP6                                            | 180446           |
| Barometric pressure        | 1.5 m        | Vaisala PTB110                                               | N2310558         |
| Precipitation              | 0.5 m        | Texas Electronics TR-525USW tipping bucket, 0.254 mm per tip | 61190-817        |
| Data logger                | —            | Campbell Scientific CR1000X                                  | 21744            |

#### 2.0 Station operation and quality assurance

##### 2.1 Site visits and maintenance

OMS visited the station on January 20, February 18 and March 13. On each visit the technician inspected the tower, guys and sensors, cleaned the pyranometer dome and the rain gauge screen, compared relative humidity with a reference hygrometer, and confirmed the logger clock was within one minute of MST. Data were retrieved by cellular modem each day and reviewed each week.

Two events caused data loss:

- February 7, 02:00–19:00 (18 hours, all parameters). The logger stopped recording after a corrupted memory card write. It was restarted remotely, and the card was replaced on February 18.

- March 12, 03:00 – March 13, 11:00 (33 hours, delta-T). A loose RTD connection at the 10-m level gave erratic delta-T values. The terminal was remade on March 13 and an ice-point check passed.

##### 2.2 Calibration

The semiannual calibration was performed on January 20, 2026. All sensors met the acceptance criteria in the Monitoring Plan and none needed adjustment. Results are in Appendix A. The next independent performance audit is scheduled for April 2026.

##### 2.3 Data capture

Data capture is the number of valid hours divided by the total hours in the period. Hours lost to calibration and maintenance count as lost. The Monitoring Plan goal is at least 90 percent for each parameter in each quarter. All parameters met the goal. The lowest quarterly value was 97.4 percent, for delta-T.

Table 2. Data capture, first quarter 2026 (percent of possible hours)

| **Parameter**        | **January** | **February** | **March** | **Quarter** | **Valid hours in quarter** |
|----------------------|-------------|--------------|-----------|-------------|----------------------------|
| Wind speed           | 99.3        | 97.3         | 100.0     | 98.9        | 2,137                      |
| Wind direction       | 99.3        | 97.3         | 100.0     | 98.9        | 2,137                      |
| Temperature, 2 m     | 99.3        | 97.3         | 100.0     | 98.9        | 2,137                      |
| Delta-T (10 m − 2 m) | 99.3        | 97.3         | 95.6      | 97.4        | 2,104                      |
| Relative humidity    | 99.7        | 97.3         | 99.9      | 99.0        | 2,139                      |
| Solar radiation      | 99.9        | 97.2         | 99.9      | 99.0        | 2,139                      |
| Barometric pressure  | 99.9        | 97.3         | 100.0     | 99.1        | 2,141                      |
| Precipitation        | 99.9        | 97.2         | 100.0     | 99.1        | 2,140                      |

Possible hours: January 744, February 672, March 744, quarter 2,160.

#### 3.0 Meteorological summary

Table 3 gives monthly and quarterly statistics. Quarterly values are computed from all valid hours in the quarter.

Table 3. Monthly and quarterly statistics, AD-1, first quarter 2026

| **Statistic**                         | **January** | **February** | **March** | **Quarter** |
|---------------------------------------|-------------|--------------|-----------|-------------|
| Mean wind speed (m/s)                 | 2.1         | 2.3          | 2.7       | 2.4         |
| Maximum hourly wind speed (m/s)       | 6.5         | 10.0         | 8.8       | 10.0        |
| Peak 3-s gust (m/s)                   | 12.4        | 18.6         | 16.7      | 18.6        |
| Prevailing wind direction             | ENE         | SW           | WSW       | WSW         |
| Mean temperature (°C)                 | 11.0        | 12.6         | 15.6      | 13.1        |
| Mean daily maximum (°C)               | 17.4        | 19.0         | 22.7      | 19.7        |
| Mean daily minimum (°C)               | 5.6         | 7.2          | 9.5       | 7.4         |
| Highest hourly temperature (°C)       | 23.3        | 24.3         | 27.5      | 27.5        |
| Lowest hourly temperature (°C)        | −0.4        | 2.7          | 3.8       | −0.4        |
| Mean delta-T (°C)                     | 0.61        | 0.50         | 0.40      | 0.51        |
| Mean relative humidity (%)            | 34          | 38           | 35        | 35          |
| Minimum hourly relative humidity (%)  | 9           | 12           | 11        | 9           |
| Mean solar radiation (W/m²)           | 127         | 148          | 205       | 160         |
| Maximum hourly solar radiation (W/m²) | 614         | 752          | 878       | 878         |
| Mean barometric pressure (hPa)        | 932.1       | 931.4        | 930.1     | 931.2       |
| Total precipitation (mm)              | 17.3        | 50.5         | 1.5       | 69.3        |
| Maximum 1-hour precipitation (mm)     | 2.5         | 10.4         | 0.8       | 10.4        |
| Maximum daily precipitation (mm)      | 8.9         | 17.8         | 1.5       | 17.8        |
| Days with measurable precipitation    | 2           | 5            | 1         | 8           |

##### 3.1 Wind

The mean wind speed for the quarter was 2.4 m/s. Two wind regimes dominate the wind rose (Figure 1). Winds from the northeast through east made up 29 percent of hours and winds from the southwest through west 30 percent. The east-northeasterly winds are mostly light nighttime drainage off the higher ground to the east-northeast. The southwesterly to westerly winds are mostly daytime upslope flow, strengthened at times by passing weather systems. Mean wind speed was lowest near sunrise, at about 1.3 m/s, and highest between 15:00 and 17:00, at about 4.2 m/s (Figure 2).

The strongest winds came with a trough passage on February 18. The peak gust was 18.6 m/s, and hourly winds held from the west-southwest at 9 to 10 m/s through the afternoon.

(picture)

Figure 1. Wind rose, AD-1, 10 m, January 1 – March 31, 2026 (direction from which the wind blows)

(picture)

Figure 2. Mean wind speed and temperature by hour of day, first quarter 2026

##### 3.2 Temperature

The quarter’s mean temperature was 13.1 °C. A cool spell in mid-January brought the lowest hourly temperature of the quarter, −0.4 °C at sunrise on January 19, the only morning of the quarter at or below freezing. Temperatures climbed steadily through the second half of March, and the highest hourly value, 27.5 °C, came on March 31 (Figure 3). Delta-T showed the expected daily cycle, with a lapse of several tenths of a degree by day and inversions of up to 3.4 °C on clear, light-wind nights.

(picture)

Figure 3. Daily maximum and minimum temperature and daily precipitation, first quarter 2026

##### 3.3 Humidity, solar radiation and pressure

Mean relative humidity was 35 percent and the lowest hourly value was 9 percent, in late January. Mean solar radiation rose from 127 W/m² in January to 205 W/m² in March as days lengthened. Mean pressure fell by about 2 hPa from January to March, the usual seasonal decline.

##### 3.4 Precipitation

The gauge recorded 69.3 mm (2.73 in) on 8 days. February accounted for 50.5 mm (1.99 in). The wettest day was February 22, with 17.8 mm, including 10.4 mm in one hour. March was dry, with 1.5 mm on one day. Precipitation fell in events lasting several hours, typical of winter storms rather than convection. The gauge was not recording during the February 7 outage, so any rain in those 18 hours was not measured.

##### 3.5 Comparison with earlier years

Table 4 compares the quarter with the same months in earlier years. The station has only four first quarters on record, so these comparisons describe the AD-1 record and are not departures from a climatological normal.

Table 4. First quarter at AD-1, 2023–2026

| **Statistic**                   | **2023** | **2024** | **2025** | **2026** |
|---------------------------------|----------|----------|----------|----------|
| Mean temperature (°C), January  | 9.5      | 8.3      | 8.2      | 11.0     |
| Mean temperature (°C), February | 11.6     | 12.4     | 13.4     | 12.6     |
| Mean temperature (°C), March    | 15.4     | 15.4     | 16.1     | 15.6     |
| Mean wind speed (m/s), January  | 2.0      | 2.0      | 2.1      | 2.1      |
| Mean wind speed (m/s), February | 2.4      | 2.5      | 2.2      | 2.3      |
| Mean wind speed (m/s), March    | 2.6      | 2.7      | ID       | 2.7      |
| Precipitation (mm), January     | 21.3     | 25.1     | 30.5     | 17.3     |
| Precipitation (mm), February    | 48.5     | 23.9     | 35.8     | 50.5     |
| Precipitation (mm), March       | 0.0      | 22.6     | 11.9     | 1.5      |
| Precipitation (mm), quarter     | 69.8     | 71.6     | 78.2     | 69.3     |

ID: insufficient data (monthly capture below 75 percent). In March 2025 a failed wind monitor bearing limited wind speed capture to 71.8 percent.

January 2026 was the warmest of the four Januaries on record at the station, while February and March fell within the range of earlier years. Quarterly precipitation was close to 2023 and 2024 and about 9 mm below 2025.

#### 4.0 Conclusions

Station AD-1 met the 90 percent data capture goal for every parameter in the first quarter of 2026, and all sensors passed the January 20 calibration. The data are suitable for their intended use. Independent audit results from April 2026 will be in the second quarter report.

#### References

Ocotillo Met Services, LLC. 2024. Meteorological Monitoring Plan, Station AD-1, Antelope Draw Project. Rev. 2. December.

U.S. Environmental Protection Agency. 2000. Meteorological Monitoring Guidance for Regulatory Modeling Applications. EPA-454/R-99-005. February.

U.S. Environmental Protection Agency. 2008. Quality Assurance Handbook for Air Pollution Measurement Systems, Volume IV: Meteorological Measurements, Version 2.0 (Final). EPA-454/B-08-002. March.

#### Appendix A. Calibration results, January 20, 2026

Table A-1. Semiannual calibration, A. Palmer, OMS

| **Parameter**        | **Test**                                | **Largest difference (site − standard)** | **Criterion**                | **Result** |
|----------------------|-----------------------------------------|------------------------------------------|------------------------------|------------|
| Wind speed           | Synchronous motor, 5 speeds, 0–25.6 m/s | +0.02 m/s                                | ±0.2 m/s to 5 m/s; ±5% above | Pass       |
| Wind speed threshold | Torque disc                             | 0.4 m/s                                  | ≤ 0.5 m/s                    | Pass       |
| Wind direction       | 8 points, incl. orientation             | +1.6°                                    | ±5°                          | Pass       |
| Temperature, 2 m     | 3-point bath                            | +0.07 °C                                 | ±0.5 °C                      | Pass       |
| Delta-T              | 3-point bath                            | −0.05 °C                                 | ±0.1 °C                      | Pass       |
| Relative humidity    | Collocated reference                    | +2.1% RH                                 | ±7% RH                       | Pass       |
| Solar radiation      | Collocated reference, 3 h               | −1.1%                                    | ±5%                          | Pass       |
| Barometric pressure  | Reference barometer                     | +0.2 hPa                                 | ±3 hPa                       | Pass       |
| Precipitation        | 412 mL (50 tips)                        | 49 tips, −2.0%                           | ±10%                         | Pass       |

#### Appendix B. Daily summary

Table B-1. Daily values, first quarter 2026

| **Date** | **Mean T (°C)** | **Max T (°C)** | **Min T (°C)** | **Mean WS (m/s)** | **Gust (m/s)** | **RH (%)** | **Solar (W/m²)** | **BP (hPa)** | **Precip (mm)** |
|----------|-----------------|----------------|----------------|-------------------|----------------|------------|------------------|--------------|-----------------|
| Jan 1    | 9.4             | 14.7           | 4.6            | 2.8               | 10.8           | 64         | 74               | 931.9        | 8.9             |
| Jan 2    | 11.6            | 19.0           | 5.6            | 1.5               | 5.2            | 25         | 131              | 932.1        | 0.0             |
| Jan 3    | 11.7            | 17.4           | 6.3            | 2.4               | 8.9            | 19         | 108              | 932.1        | 0.0             |
| Jan 4    | 10.2            | 16.6           | 5.0            | 3.2               | 12.4           | 27         | 118              | 929.2        | 0.0             |
| Jan 5    | 8.4             | 14.2           | 3.8            | 2.7               | 10.1           | 39         | 134              | 929.0        | 0.0             |
| Jan 6    | 9.5             | 16.3           | 2.8            | 2.4               | 8.0            | 37         | 116              | 932.2        | 0.0             |
| Jan 7    | 10.8            | 18.3           | 4.8            | 1.6               | 7.3            | 34         | 142              | 931.0        | 0.0             |
| Jan 8    | 9.8             | 14.6           | 6.0            | 1.5               | 5.2            | 65         | 30               | 931.9        | 8.4             |
| Jan 9    | 9.7             | 15.5           | 4.0            | 2.4               | 10.1           | 38         | 103              | 931.3        | 0.0             |
| Jan 10   | 10.2            | 18.0           | 4.1            | 2.1               | 8.4            | 32         | 145              | 931.8        | 0.0             |
| Jan 11   | 10.9            | 17.7           | 5.1            | 1.9               | 8.9            | 40         | 136              | 931.3        | 0.0             |
| Jan 12   | 8.7             | 14.8           | 3.1            | 2.1               | 6.6            | 46         | 133              | 931.7        | 0.0             |
| Jan 13   | 10.1            | 16.8           | 4.1            | 1.7               | 6.4            | 39         | 138              | 931.6        | 0.0             |
| Jan 14   | 12.0            | 18.8           | 6.7            | 2.7               | 10.3           | 29         | 137              | 930.0        | 0.0             |
| Jan 15   | 10.8            | 16.9           | 6.0            | 2.4               | 10.7           | 33         | 142              | 931.6        | 0.0             |
| Jan 16   | 10.7            | 17.3           | 5.1            | 1.9               | 5.9            | 38         | 140              | 931.0        | 0.0             |
| Jan 17   | 9.6             | 15.1           | 5.5            | 1.9               | 7.3            | 34         | 74               | 931.7        | 0.0             |
| Jan 18   | 6.7             | 13.0           | 1.6            | 1.7               | 5.3            | 42         | 148              | 932.2        | 0.0             |
| Jan 19   | 5.5             | 11.8           | −0.4           | 1.6               | 4.6            | 51         | 113              | 934.6        | 0.0             |
| Jan 20   | 8.5             | 16.3           | 3.2            | 1.7               | 5.5            | 37         | 115              | 936.4        | 0.0             |
| Jan 21   | 9.4             | 15.2           | 4.0            | 1.9               | 6.8            | 32         | 143              | 936.4        | 0.0             |
| Jan 22   | 13.9            | 21.9           | 7.5            | 2.3               | 9.8            | 27         | 149              | 934.7        | 0.0             |
| Jan 23   | 14.1            | 20.3           | 8.8            | 2.3               | 11.0           | 28         | 154              | 932.9        | 0.0             |
| Jan 24   | 14.0            | 21.3           | 8.1            | 2.5               | 9.0            | 24         | 156              | 933.8        | 0.0             |
| Jan 25   | 13.6            | 20.5           | 8.6            | 1.9               | 7.4            | 21         | 133              | 933.1        | 0.0             |
| Jan 26   | 13.9            | 20.0           | 8.8            | 2.5               | 11.7           | 24         | 128              | 932.5        | 0.0             |
| Jan 27   | 14.3            | 20.6           | 9.6            | 1.5               | 5.6            | 23         | 119              | 932.2        | 0.0             |
| Jan 28   | 15.9            | 23.3           | 9.7            | 1.8               | 8.4            | 17         | 156              | 930.7        | 0.0             |
| Jan 29   | 15.1            | 21.7           | 9.8            | 1.2               | 6.4            | 24         | 165              | 931.5        | 0.0             |
| Jan 30   | 11.3            | 16.5           | 7.0            | 2.1               | 11.4           | 31         | 112              | 931.8        | 0.0             |
| Jan 31   | 9.5             | 15.9           | 4.9            | 2.9               | 11.2           | 31         | 136              | 931.5        | 0.0             |
| Feb 1    | 8.2             | 14.8           | 2.7            | 2.0               | 5.7            | 36         | 168              | 931.9        | 0.0             |
| Feb 2    | 8.7             | 14.9           | 3.3            | 2.0               | 8.5            | 45         | 126              | 930.8        | 0.0             |
| Feb 3    | 9.4             | 16.2           | 3.3            | 2.4               | 8.5            | 43         | 155              | 931.5        | 0.0             |
| Feb 4    | 12.7            | 19.9           | 6.7            | 1.5               | 6.2            | 33         | 164              | 932.2        | 0.0             |
| Feb 5    | 12.2            | 19.3           | 6.9            | 2.2               | 8.3            | 31         | 172              | 934.1        | 0.0             |
| Feb 6    | 10.9            | 17.4           | 5.5            | 3.8               | 16.4           | 31         | 160              | 933.8        | 0.0             |
| Feb 7    | ID              | ID             | ID             | ID                | ID             | ID         | ID               | ID           | 0.0\*           |
| Feb 8    | 11.8            | 16.6           | 7.8            | 3.8               | 17.2           | 55         | 59               | 931.4        | 14.5            |
| Feb 9    | 11.9            | 19.6           | 4.0            | 1.4               | 5.6            | 38         | 179              | 930.3        | 0.0             |
| Feb 10   | 16.0            | 24.3           | 9.7            | 2.5               | 8.4            | 29         | 177              | 929.2        | 0.0             |
| Feb 11   | 15.1            | 21.7           | 9.2            | 3.0               | 12.7           | 28         | 178              | 928.8        | 0.0             |
| Feb 12   | 15.9            | 23.2           | 9.5            | 2.5               | 9.0            | 25         | 156              | 930.6        | 0.0             |
| Feb 13   | 15.5            | 22.3           | 10.0           | 1.8               | 6.3            | 27         | 170              | 932.9        | 0.0             |
| Feb 14   | 14.0            | 20.6           | 8.6            | 1.6               | 7.2            | 33         | 176              | 931.5        | 0.0             |
| Feb 15   | 11.9            | 18.2           | 7.1            | 1.9               | 6.5            | 42         | 182              | 931.1        | 0.0             |
| Feb 16   | 10.6            | 15.5           | 6.6            | 2.3               | 8.3            | 64         | 59               | 932.7        | 4.3             |
| Feb 17   | 11.0            | 16.4           | 6.0            | 2.5               | 9.8            | 73         | 47               | 932.7        | 5.3             |
| Feb 18   | 10.5            | 16.1           | 5.7            | 4.4               | 18.6           | 53         | 112              | 932.4        | 0.0             |
| Feb 19   | 11.0            | 17.8           | 5.1            | 2.1               | 10.2           | 42         | 158              | 933.6        | 0.0             |
| Feb 20   | 11.6            | 16.9           | 6.9            | 2.2               | 7.5            | 57         | 113              | 932.0        | 8.6             |
| Feb 21   | 12.7            | 20.1           | 7.0            | 1.5               | 4.7            | 38         | 191              | 928.8        | 0.0             |
| Feb 22   | 12.8            | 18.3           | 8.1            | 1.6               | 7.3            | 52         | 62               | 930.7        | 17.8            |
| Feb 23   | 16.2            | 23.7           | 9.9            | 2.0               | 8.0            | 28         | 160              | 929.4        | 0.0             |
| Feb 24   | 16.4            | 23.2           | 11.1           | 3.1               | 12.7           | 22         | 198              | 928.0        | 0.0             |
| Feb 25   | 15.5            | 21.5           | 11.0           | 2.3               | 7.6            | 24         | 143              | 931.7        | 0.0             |
| Feb 26   | 14.1            | 20.3           | 8.4            | 2.2               | 7.4            | 23         | 165              | 931.2        | 0.0             |
| Feb 27   | 12.8            | 19.9           | 7.0            | 2.5               | 10.2           | 28         | 206              | 931.2        | 0.0             |
| Feb 28   | 11.5            | 18.3           | 5.3            | 1.5               | 6.2            | 31         | 191              | 931.9        | 0.0             |
| Mar 1    | 12.7            | 19.8           | 6.9            | 2.0               | 7.9            | 30         | 137              | 932.2        | 0.0             |
| Mar 2    | 14.2            | 22.7           | 7.6            | 2.6               | 8.1            | 29         | 222              | 934.1        | 0.0             |
| Mar 3    | 13.2            | 18.6           | 8.2            | 2.4               | 7.1            | 32         | 85               | 933.9        | 0.0             |
| Mar 4    | 12.0            | 19.2           | 6.5            | 3.2               | 13.6           | 40         | 208              | 933.8        | 0.0             |
| Mar 5    | 11.1            | 17.4           | 5.0            | 2.6               | 8.0            | 42         | 196              | 932.7        | 0.0             |
| Mar 6    | 12.2            | 18.8           | 5.5            | 3.4               | 15.7           | 42         | 211              | 931.0        | 0.0             |
| Mar 7    | 13.6            | 21.8           | 6.8            | 1.9               | 6.0            | 38         | 230              | 930.9        | 0.0             |
| Mar 8    | 13.4            | 20.9           | 7.2            | 2.4               | 9.8            | 42         | 223              | 931.1        | 0.0             |
| Mar 9    | 13.4            | 18.8           | 8.8            | 3.1               | 9.0            | 57         | 61               | 931.0        | 1.5             |
| Mar 10   | 14.2            | 21.4           | 8.9            | 2.3               | 10.1           | 36         | 155              | 928.6        | 0.0             |
| Mar 11   | 11.1            | 17.3           | 6.2            | 2.4               | 8.4            | 39         | 234              | 926.6        | 0.0             |
| Mar 12   | 12.1            | 20.9           | 3.8            | 2.3               | 8.2            | 37         | 230              | 927.6        | 0.0             |
| Mar 13   | 11.8            | 17.5           | 6.8            | 2.5               | 10.2           | 32         | 122              | 926.7        | 0.0             |
| Mar 14   | 12.6            | 18.4           | 7.0            | 3.0               | 16.2           | 25         | 154              | 925.6        | 0.0             |
| Mar 15   | 14.5            | 21.0           | 8.6            | 4.0               | 16.2           | 29         | 197              | 926.1        | 0.0             |
| Mar 16   | 16.5            | 23.3           | 10.6           | 3.4               | 13.2           | 37         | 167              | 928.6        | 0.0             |
| Mar 17   | 17.4            | 24.7           | 10.8           | 2.5               | 9.3            | 35         | 234              | 929.4        | 0.0             |
| Mar 18   | 18.7            | 25.8           | 12.8           | 3.6               | 13.7           | 36         | 189              | 930.5        | 0.0             |
| Mar 19   | 16.9            | 23.9           | 11.5           | 2.1               | 10.0           | 36         | 208              | 932.1        | 0.0             |
| Mar 20   | 15.4            | 22.8           | 9.3            | 1.9               | 7.3            | 33         | 253              | 932.7        | 0.0             |
| Mar 21   | 16.8            | 24.3           | 10.6           | 2.0               | 7.9            | 39         | 239              | 932.7        | 0.0             |
| Mar 22   | 17.6            | 25.5           | 10.7           | 1.9               | 7.9            | 39         | 258              | 932.5        | 0.0             |
| Mar 23   | 18.8            | 26.5           | 12.5           | 2.7               | 12.7           | 38         | 263              | 930.2        | 0.0             |
| Mar 24   | 19.5            | 27.1           | 13.6           | 4.0               | 16.7           | 30         | 215              | 928.7        | 0.0             |
| Mar 25   | 19.8            | 27.4           | 14.4           | 3.7               | 13.0           | 28         | 231              | 928.8        | 0.0             |
| Mar 26   | 19.2            | 27.1           | 12.6           | 2.4               | 7.6            | 28         | 271              | 928.8        | 0.0             |
| Mar 27   | 19.2            | 27.0           | 12.9           | 3.0               | 10.1           | 30         | 256              | 928.6        | 0.0             |
| Mar 28   | 18.4            | 25.7           | 12.2           | 2.6               | 10.8           | 29         | 241              | 928.6        | 0.0             |
| Mar 29   | 17.7            | 25.2           | 11.0           | 2.7               | 11.3           | 34         | 253              | 929.2        | 0.0             |
| Mar 30   | 18.4            | 26.0           | 11.2           | 2.5               | 9.5            | 25         | 262              | 929.9        | 0.0             |
| Mar 31   | 20.8            | 27.5           | 14.6           | 3.8               | 12.4           | 26         | 140              | 931.4        | 0.0             |

Max and Min T are hourly averages. ID: fewer than 18 valid hours. \* Partial day; total is for valid hours only.

## AD-1\_hourly\_2026Q2\_validated.csv

[Open the file](inputs/AD-1_hourly_2026Q2_validated.csv) · CSV table, 174 KB

| # Station AD-1 | Antelope Draw Project | Pinal County AZ. Ocotillo Met Services LLC |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Hourly averages | 2026-04-01 to 2026-06-30. MST | hour beginning. Validation complete 2026-08-06 | A. Palmer / M. Torres |   |   |   |   |   |   |   |   |   |   |   |   |
| # Units: WS | WS\_GUST m/s at 10 m; WD | SIGTH deg; T2 deg C at 2 m; DT deg C (10 m minus 2 m); RH %; SR W/m2; BP hPa; PRECIP mm |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Flags per Monitoring Plan Table 3: V R valid; C I M not valid. WS\_F covers WS and WS\_GUST; WD\_F covers WD and SIGTH |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DATE | HR\_BEG | WS | WS\_GUST | WS\_F | WD | SIGTH | WD\_F | T2 | T2\_F | DT | DT\_F | RH | RH\_F | SR | SR\_F |
| 2026-04-01 | 00 | 0.88 | 2.0 | V | 76.2 | 19.8 | V | 17.91 | V | 1.03 | V | 32.5 | V | 0 | V |
| 2026-04-01 | 01 | 3.02 | 5.9 | V | 84.2 | 12.7 | V | 16.99 | V | 0.87 | V | 35.6 | V | 0 | V |
| 2026-04-01 | 02 | 3.33 | 5.8 | V | 67.2 | 9.4 | V | 15.84 | V | 0.84 | V | 39.4 | V | 0 | V |
| 2026-04-01 | 03 | 2.90 | 5.5 | V | 94.0 | 11.6 | V | 14.83 | V | 0.77 | V | 45.3 | V | 0 | V |
| 2026-04-01 | 04 | 3.68 | 6.9 | V | 98.2 | 10.4 | V | 14.50 | V | 0.37 | V | 47.9 | V | 0 | V |
| 2026-04-01 | 05 | 3.35 | 6.2 | V | 52.3 | 9.3 | V | 14.17 | V | 0.32 | V | 52.6 | V | 0 | V |
| 2026-04-01 | 06 | 2.28 | 4.6 | V | 94.4 | 16.6 | V | 14.12 | V | 0.03 | V | 52.7 | V | 11 | V |
| 2026-04-01 | 07 | 2.43 | 4.4 | V | 48.0 | 17.0 | V | 14.55 | V | -0.26 | V | 50.0 | V | 222 | V |
| 2026-04-01 | 08 | 1.78 | 4.5 | V | 77.3 | 19.1 | V | 16.33 | V | -0.41 | V | 44.7 | V | 440 | V |
| 2026-04-01 | 09 | 2.58 | 5.6 | V | 145.3 | 15.9 | V | 18.62 | V | -0.59 | V | 36.7 | V | 618 | V |
| 2026-04-01 | 10 | 4.03 | 8.3 | V | 161.6 | 10.9 | V | 20.70 | V | -0.57 | V | 30.8 | V | 744 | V |
| 2026-04-01 | 11 | 4.95 | 9.4 | V | 186.2 | 11.9 | V | 22.95 | V | -0.60 | V | 26.5 | V | 851 | V |
| 2026-04-01 | 12 | 0.81 | 2.5 | V | 194.8 | 37.1 | V | 24.73 | V | -0.51 | V | 22.1 | V | 860 | V |
| 2026-04-01 | 13 | 4.34 | 7.9 | V | 207.6 | 12.5 | V | 25.83 | V | -0.56 | V | 20.3 | V | 839 | V |
| 2026-04-01 | 14 | 5.99 | 11.3 | V | 247.3 | 8.6 | V | 26.79 | V | -0.60 | V | 18.4 | V | 763 | V |
| 2026-04-01 | 15 | 6.31 | 12.6 | V | 275.5 | 9.5 | V | 27.40 | V | -0.53 | V | 16.6 | V | 626 | V |
| 2026-04-01 | 16 | 6.42 | 11.8 | V | 260.6 | 9.8 | V | 26.03 | V | -0.39 | V | 18.6 | V | 440 | V |
| 2026-04-01 | 17 | 7.14 | 12.3 | V | 252.0 | 8.7 | V | 24.12 | V | -0.21 | V | 21.8 | V | 210 | V |
| 2026-04-01 | 18 | 5.73 | 10.1 | V | 276.0 | 11.0 | V | 22.67 | V | 0.06 | V | 23.6 | V | 7 | V |
| 2026-04-01 | 19 | 3.40 | 6.3 | V | 292.1 | 9.6 | V | 21.42 | V | 0.63 | V | 24.6 | V | 0 | V |
| 2026-04-01 | 20 | 0.57 | 1.5 | V | 316.3 | 28.0 | V | 20.16 | V | 1.89 | V | 25.6 | V | 0 | V |
| 2026-04-01 | 21 | 2.01 | 3.7 | V | 7.7 | 13.3 | V | 19.09 | V | 1.22 | V | 26.1 | V | 0 | V |
| 2026-04-01 | 22 | 2.79 | 4.7 | V | 30.7 | 11.0 | V | 18.44 | V | 0.78 | V | 27.5 | V | 0 | V |
| 2026-04-01 | 23 | 1.73 | 3.4 | V | 39.0 | 13.3 | V | 17.52 | V | 1.22 | V | 30.5 | V | 0 | V |
| 2026-04-02 | 00 | 1.05 | 2.3 | V | 53.2 | 22.0 | V | 17.32 | V | 1.34 | V | 30.6 | V | 0 | V |
| 2026-04-02 | 01 | 1.45 | 2.9 | V | 41.8 | 13.1 | V | 16.27 | V | 1.63 | V | 33.3 | V | 0 | V |
| 2026-04-02 | 02 | 1.62 | 3.6 | V | 83.6 | 16.0 | V | 15.69 | V | 1.08 | V | 33.2 | V | 0 | V |
| 2026-04-02 | 03 | 1.96 | 3.2 | V | 46.5 | 14.7 | V | 15.28 | V | 1.47 | V | 32.3 | V | 0 | V |
| 2026-04-02 | 04 | 1.75 | 3.8 | V | 58.8 | 13.6 | V | 14.14 | V | 0.72 | V | 38.3 | V | 0 | V |
| 2026-04-02 | 05 | 2.16 | 4.2 | V | 48.1 | 14.1 | V | 13.40 | V | 0.73 | V | 39.4 | V | 0 | V |
| 2026-04-02 | 06 | 2.24 | 4.6 | V | 78.6 | 18.0 | V | 13.87 | V | 0.02 | V | 36.7 | V | 13 | V |
| 2026-04-02 | 07 | 0.37 | 1.2 | V | 121.7 | 69.6 | V | 15.11 | V | -0.34 | V | 33.1 | V | 201 | V |
| 2026-04-02 | 08 | 2.22 | 5.2 | V | 165.4 | 14.2 | V | 16.85 | V | -0.44 | V | 29.1 | V | 446 | V |
| 2026-04-02 | 09 | 2.30 | 5.2 | V | 187.5 | 14.0 | V | 19.06 | V | -0.50 | V | 24.3 | V | 609 | V |
| 2026-04-02 | 10 | 1.93 | 4.0 | V | 220.6 | 17.8 | V | 21.19 | V | -0.62 | V | 20.5 | C | 660 | C |
| 2026-04-02 | 11 | 2.16 | 5.0 | V | 258.6 | 16.9 | V | 23.25 | V | -0.67 | V | 19.3 | I | 729 | V |
| 2026-04-02 | 12 | 2.25 | 5.2 | V | 244.6 | 17.6 | V | 24.82 | V | -0.63 | V | 17.3 | I | 865 | V |
| 2026-04-02 | 13 | 4.47 | 7.7 | V | 268.8 | 11.7 | V | 26.83 | V | -0.57 | V | 15.5 | I | 796 | V |
| 2026-04-02 | 14 | 5.29 | 8.2 | V | 264.4 | 10.5 | V | 27.29 | V | -0.47 | V | 14.3 | I | 648 | V |
| 2026-04-02 | 15 | 5.04 | 8.7 | V | 237.1 | 10.6 | V | 28.10 | V | -0.40 | V | 13.1 | I | 544 | V |
| 2026-04-02 | 16 | 4.37 | 7.8 | V | 271.2 | 11.1 | V | 26.70 | V | -0.34 | V | 14.5 | I | 377 | V |
| 2026-04-02 | 17 | 5.37 | 9.1 | V | 267.4 | 10.5 | V | 25.72 | V | -0.24 | V | 15.1 | I | 180 | V |
| 2026-04-02 | 18 | 2.69 | 4.9 | V | 261.8 | 11.7 | V | 24.16 | V | 0.04 | V | 16.2 | I | 8 | V |
| 2026-04-02 | 19 | 1.80 | 3.5 | V | 273.8 | 14.0 | V | 22.82 | V | 1.46 | V | 18.0 | I | 0 | V |
| 2026-04-02 | 20 | 1.43 | 2.9 | V | 354.6 | 19.7 | V | 22.01 | V | 1.15 | V | 18.6 | I | 0 | V |
| 2026-04-02 | 21 | 1.72 | 3.5 | V | 46.7 | 13.2 | V | 20.67 | V | 1.32 | V | 19.6 | I | 0 | V |
| 2026-04-02 | 22 | 2.81 | 5.3 | V | 47.2 | 11.1 | V | 18.78 | V | 0.76 | V | 24.6 | I | 0 | V |
| 2026-04-02 | 23 | 1.52 | 2.8 | V | 85.3 | 17.3 | V | 18.15 | V | 1.01 | V | 25.5 | I | 0 | V |
| 2026-04-03 | 00 | 1.75 | 3.3 | V | 70.7 | 13.5 | V | 17.33 | V | 0.93 | V | 27.6 | I | 0 | V |
| 2026-04-03 | 01 | 1.38 | 3.1 | V | 8.9 | 17.5 | V | 16.76 | V | 1.45 | V | 29.7 | I | 0 | V |
| 2026-04-03 | 02 | 2.30 | 4.3 | V | 38.9 | 12.1 | V | 16.07 | V | 0.88 | V | 31.1 | I | 0 | V |
| 2026-04-03 | 03 | 3.02 | 5.7 | V | 66.2 | 11.5 | V | 15.14 | V | 0.77 | V | 32.2 | I | 0 | V |
| 2026-04-03 | 04 | 1.70 | 3.4 | V | 60.7 | 15.4 | V | 14.21 | V | 1.28 | V | 33.0 | I | 0 | V |
| 2026-04-03 | 05 | 1.51 | 3.1 | V | 60.6 | 16.5 | V | 13.83 | V | 1.55 | V | 34.7 | I | 0 | V |
| 2026-04-03 | 06 | 0.24 | 1.0 | V | 86.6 | 56.2 | V | 14.50 | V | 0.01 | V | 32.5 | I | 14 | V |

… (2,129 more rows and more columns in the original file)

## AD-1\_monthly\_period\_of\_record.xlsx

[Open the file](inputs/AD-1_monthly_period_of_record.xlsx) · Excel workbook, 10 KB

**Sheet: Monthly**

| AD-1 monthly summary, period of record (October 2022 – March 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Valid hours only. ID = insufficient data (capture below 75%). Temperature extremes are hourly averages. Precip is the sum of valid hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year | Month | Mean T (°C) | Mean daily max T (°C) | Mean daily min T (°C) | High hourly T (°C) | Low hourly T (°C) | Mean WS (m/s) | Peak gust (m/s) | Prevailing dir | Mean RH (%) | Mean SR (W/m²) | Mean BP (hPa) | Precip (mm) | Days ≥ 0.25 mm | WS capture (%) |
| 2022 | 10 | 22.9 | 29.8 | 17 | 36.9 | 11.3 | 2 | 14.5 | ENE | 32.5 | 162.6 | 931 | 45.2 | 5 | 99.6 |
| 2022 | 11 | 17.9 | 24.8 | 12.2 | 29.4 | 9 | 2 | 19.1 | NE | 36.3 | 132.6 | 931.7 | 22.9 | 2 | 99.3 |
| 2022 | 12 | 12.6 | 18.8 | 7.5 | 24.4 | 2.6 | 2 | 13.7 | WSW | 46.5 | 107.2 | 931.9 | 7.4 | 2 | 99.5 |
| 2023 | 1 | 9.5 | 15.8 | 4.1 | 20.4 | -0.8 | 2 | 13.9 | WSW | 50.5 | 118.9 | 931.6 | 21.3 | 3 | 99.3 |
| 2023 | 2 | 11.6 | 18.3 | 5.8 | 23.1 | 1.3 | 2.4 | 17.1 | ENE | 44.2 | 157.9 | 930.7 | 48.5 | 5 | 99.6 |
| 2023 | 3 | 15.4 | 22.8 | 9.3 | 28.6 | 4.7 | 2.6 | 15.6 | ENE | 29.9 | 216.8 | 929.5 | 0 | 0 | 99.2 |
| 2023 | 4 | 21 | 28.8 | 14.4 | 34.1 | 10.1 | 3 | 22.7 | WSW | 18.9 | 251.5 | 929.1 | 4.1 | 2 | 99.6 |
| 2023 | 5 | 24.8 | 33.1 | 17.8 | 38.6 | 14.3 | 2.7 | 21 | NE | 17 | 301.1 | 928 | 0 | 0 | 99.5 |
| 2023 | 6 | 28.7 | 36.6 | 21.9 | 40.3 | 16.4 | 2.5 | 20.8 | ENE | 19.9 | 306 | 926.6 | 24.9 | 4 | 99.7 |
| 2023 | 7 | 31.6 | 38.6 | 25.8 | 41 | 23.4 | 2.1 | 15.2 | ENE | 25.5 | 311 | 926.9 | 17.5 | 5 | 99.3 |
| 2023 | 8 | ID | ID | ID | ID | ID | ID | ID | ID | ID | ID | ID | 11.7 | 1 | 74.2 |
| 2023 | 9 | 27.9 | 34.7 | 22.2 | 40.5 | 17.8 | 2 | 12.7 | ENE | 31.3 | 226.2 | 929.4 | 9.7 | 3 | 99.7 |
| 2023 | 10 | 22 | 29.1 | 16 | 35 | 11.2 | 2 | 11.9 | NE | 34.7 | 173.5 | 930.7 | 6.9 | 2 | 99.7 |
| 2023 | 11 | 13.8 | 20.8 | 7.8 | 25.6 | 3.3 | 2 | 12.9 | ENE | 39.3 | 139.3 | 931.6 | 2.8 | 1 | 99.7 |
| 2023 | 12 | 8.9 | 15.1 | 3.6 | 24 | -2.9 | 2.1 | 18.7 | WSW | 58 | 110.7 | 930.6 | 23.4 | 2 | 99.6 |
| 2024 | 1 | 8.3 | 14.7 | 3 | 22.6 | -1.5 | 2 | 14.4 | ENE | 58.3 | 119.2 | 932.8 | 25.1 | 5 | 99.7 |
| 2024 | 2 | 12.4 | 19.1 | 6.8 | 25.6 | 2.5 | 2.5 | 21.3 | SW | 47.1 | 150 | 930.5 | 23.9 | 6 | 99.3 |
| 2024 | 3 | 15.4 | 22.5 | 9.4 | 28.3 | 3.7 | 2.7 | 17.7 | SW | 38.7 | 198.1 | 930.2 | 22.6 | 6 | 99.3 |
| 2024 | 4 | 17.6 | 25.4 | 11 | 33.2 | 7.5 | 2.6 | 17.6 | ENE | 29.6 | 254.5 | 928.1 | 41.4 | 4 | 99.2 |
| 2024 | 5 | 24.5 | 32.6 | 17.7 | 38.2 | 14.9 | 2.7 | 20.3 | WSW | 16.9 | 288.4 | 927.5 | 4.1 | 1 | 99.3 |
| 2024 | 6 | 31 | 39.2 | 24.2 | 43.9 | 17.1 | 2.6 | 13.8 | ENE | 16.1 | 310.3 | 929.1 | 13 | 1 | 99.4 |
| 2024 | 7 | 31.7 | 38.2 | 26 | 40.4 | 24.2 | 2.3 | 15.2 | ENE | 33.5 | 301.8 | 927.9 | 4.8 | 1 | 99.3 |
| 2024 | 8 | 30.2 | 36.5 | 24.8 | 38.9 | 22.3 | 2.4 | 17.9 | ENE | 36.7 | 279.4 | 927.8 | 39.6 | 6 | 99.3 |
| 2024 | 9 | 28.4 | 35.3 | 22.6 | 39.8 | 18.6 | 2.3 | 16.2 | NE | 31.8 | 225.4 | 929.6 | 7.1 | 1 | 99.4 |
| 2024 | 10 | 22.7 | 29.9 | 16.6 | 34 | 11.3 | 2.1 | 13.4 | NE | 31.5 | 179.5 | 931 | 2.5 | 1 | 99.6 |
| 2024 | 11 | 17.5 | 24.2 | 11.9 | 29.5 | 5.3 | 1.8 | 16.6 | WSW | 33.4 | 130.8 | 930.8 | 17.8 | 1 | 99.4 |
| 2024 | 12 | 12.2 | 18.4 | 6.9 | 22.6 | 4.2 | 2 | 14.5 | ENE | 50 | 111.2 | 933.3 | 7.1 | 4 | 99.3 |
| 2025 | 1 | 8.2 | 14.5 | 2.9 | 19.9 | -1.6 | 2.1 | 13.9 | NE | 51.2 | 117.1 | 933.2 | 30.5 | 5 | 99.2 |
| 2025 | 2 | 13.4 | 20.1 | 7.7 | 23.7 | 3.5 | 2.2 | 19.6 | ENE | 41.8 | 158 | 930.3 | 35.8 | 4 | 99.1 |
| 2025 | 3 | 16.1 | 23.3 | 10.1 | 27.5 | 6.6 | ID | ID | ID | 32.9 | 201.9 | 931 | 11.9 | 2 | 71.8 |
| 2025 | 4 | 17.2 | 24.9 | 10.6 | 31.4 | 6.3 | 2.9 | 21.5 | WSW | 29.6 | 232.9 | 929.7 | 20.1 | 4 | 99.7 |
| 2025 | 5 | 26 | 34.2 | 18.9 | 39.5 | 11.8 | 2.9 | 18.7 | E | 23.1 | 303.5 | 927.9 | 2.8 | 1 | 99.7 |
| 2025 | 6 | 28.8 | 36.8 | 21.9 | 39.1 | 17.8 | 2.5 | 16.3 | ENE | 16.3 | 302.7 | 928.1 | 31.2 | 1 | 99.3 |
| 2025 | 7 | 31.7 | 38.4 | 26.1 | 41.1 | 24.2 | 2.2 | 19.6 | ENE | 34.6 | 299.8 | 928.8 | 40.4 | 8 | 99.3 |
| 2025 | 8 | 29.6 | 36.1 | 24.2 | 39.2 | 21.6 | 2.2 | 18.1 | NE | 38.6 | 282 | 929.5 | 58.7 | 5 | 99.7 |
| 2025 | 9 | 28.5 | 35.4 | 22.8 | 39.2 | 18.2 | 2.2 | 19.2 | ENE | 32.2 | 219.5 | 929.9 | 35.6 | 5 | 99.4 |
| 2025 | 10 | 20.6 | 27.7 | 14.6 | 34.9 | 7.4 | 2.1 | 12.7 | ENE | 33.9 | 177.6 | 929.8 | 1 | 1 | 99.3 |
| 2025 | 11 | 16.1 | 23.1 | 10.3 | 29 | 2.2 | 2.1 | 16.5 | WSW | 33.1 | 138.9 | 930.1 | 24.9 | 2 | 99.7 |
| 2025 | 12 | 10.1 | 16.3 | 4.7 | 21.1 | 0.3 | 2.1 | 17.3 | SW | 48.8 | 112.3 | 933.1 | 35.6 | 5 | 99.2 |
| 2026 | 1 | 11 | 17.4 | 5.6 | 23.3 | -0.4 | 2.1 | 12.4 | ENE | 33.9 | 126.8 | 932.1 | 17.3 | 2 | 99.3 |
| 2026 | 2 | 12.6 | 19 | 7.2 | 24.3 | 2.7 | 2.3 | 18.6 | SW | 38.3 | 147.8 | 931.4 | 50.5 | 5 | 97.3 |
| 2026 | 3 | 15.6 | 22.7 | 9.5 | 27.5 | 3.8 | 2.7 | 16.7 | WSW | 34.6 | 204.8 | 930.1 | 1.5 | 1 | 100 |

… (more columns in the original file)

## AD-1\_site\_log\_2026.xlsx

[Open the file](inputs/AD-1_site_log_2026.xlsx) · Excel workbook, 8 KB

**Sheet: AD-1 log 2026**

| Station AD-1 site log, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Times MST. Hours affected are hour-beginning, first and last hour inclusive. AP = Albert Palmer, BL = Billy Luna, KE = Kimberly Estrada (Desert Standard) |   |   |   |   |   |   |   |   |   |   |
| No. | Date | On site | Off site | Tech | Type | Observations and actions | Data affected | First hour | Last hour | Flag |
| 26-01 | 2026-01-20 | 08:35 | 15:20 | AP | Semiannual cal | Full semiannual calibration, tower lowered 0900, up 1340. All sensors in tolerance, no adjustments. Guys re-tensioned. See cal form. | WS WD T2 DT | 2026-01-20 09:00 | 2026-01-20 13:00 | C |
|   |   |   |   |   |   |   | RH | 2026-01-20 12:00 | 2026-01-20 13:00 | C |
|   |   |   |   |   |   |   | SR BP PRECIP | 2026-01-20 14:00 | 2026-01-20 14:00 | C |
| 26-02 | 2026-02-07 |   |   | BL | Remote | Logger stopped writing 0200, memory card error. Restarted by modem 1950. | All | 2026-02-07 02:00 | 2026-02-07 19:00 | M |
| 26-03 | 2026-02-18 | 09:40 | 11:15 | AP | Monthly | New memory card in, old one binned. Dome and gauge screen cleaned. RH check site 51 / ref 49. Clock OK. Windy, gusty WSW by late am. | SR PRECIP | 2026-02-18 10:00 | 2026-02-18 10:00 | C |
| 26-04 | 2026-03-13 | 10:30 | 12:20 | AP | Monthly | DT erratic since 0300 on 3/12. Found 10-m RTD lead loose at terminal, remade, ice point OK. Dome cleaned. RH check site 27 / ref 25. Clock OK. | DT | 2026-03-12 03:00 | 2026-03-13 11:00 | I |
|   |   |   |   |   |   |   | SR RH | 2026-03-13 11:00 | 2026-03-13 11:00 | C |
| 26-05 | 2026-04-02 | 10:05 | 11:10 | AP | Monthly | Dome and gauge screen cleaned. RH check site 20.5 / ref 19.2, OK. Aspirator fans both running. Clock +4 s. Desert marigolds everywhere. | SR RH | 2026-04-02 10:00 | 2026-04-02 10:00 | C |
| 26-06 | 2026-04-22 | 08:30 | 15:10 | AP, KE | Independent audit | Desert Standard audit, tower lowered 0905, up and back on line 1255. All passed except RH, reading about 12% RH high. Old HMP155 (R4820117) pulled, spare HMP155 (T1530442) in 1345, post check good 1445. RH drift traced in weekly review plots after last good check 4/2, so RH invalidated from that … | WS WD T2 DT | 2026-04-22 09:00 | 2026-04-22 12:00 | C |
|   |   |   |   |   |   |   | PRECIP | 2026-04-22 13:00 | 2026-04-22 13:00 | C |
|   |   |   |   |   |   |   | RH | 2026-04-02 11:00 | 2026-04-22 13:00 | I |
|   |   |   |   |   |   |   | RH | 2026-04-22 14:00 | 2026-04-22 14:00 | C |
| 26-07 | 2026-04-29 |   |   | BL | Remote | Logger program v3.2 loaded (adds RH drift alarm against NWS dewpoint). One hour lost to restart. | All | 2026-04-29 13:00 | 2026-04-29 13:00 | M |
| 26-08 | 2026-05-13 | 09:15 | 12:05 | AP | Unscheduled / monthly | No data since evening 5/11. Battery at 9.8 V, charge regulator failed. Replaced both. Back up 1055. Gauge dry, no sign of rain on ground. Dome cleaned. RH check site 8.6 / ref 8.1. Clock reset. | All | 2026-05-11 20:00 | 2026-05-13 10:00 | M |
|   |   |   |   |   |   |   | SR RH | 2026-05-13 11:00 | 2026-05-13 11:00 | C |
| 26-09 | 2026-05-26 | 09:30 | 11:00 | AP | Unscheduled | Fan alarm 1610 on Fri 5/22, 10-m aspirator stopped. Could not get in until after the holiday (haul road closed). New fan fitted, flow OK. 2-m shield fine the whole time. DT reads several deg warm in sun while fan was off. | DT | 2026-05-22 16:00 | 2026-05-26 10:00 | I |
| 26-10 | 2026-06-09 | 08:40 | 10:15 | AP | Monthly | WS at 0.0 since 0500 on 6/7 with vane still moving. Prop nut had backed off and prop was jammed on the hub. Prop and nut replaced, threshold check 0.4 m/s. Vane orientation rechecked OK. Already 33 C at 1000. | WS | 2026-06-07 05:00 | 2026-06-09 08:00 | I |
|   |   |   |   |   |   |   | WS WD | 2026-06-09 09:00 | 2026-06-09 09:00 | C |
| 26-11 | 2026-06-24 | 07:50 | 09:05 | AP | Pre-monsoon check | Gauge cleaned, leveled, 2 test tips. Dome cleaned. Surge protection and grounds checked. RH check site 26.9 / ref 25.4. Clock OK. | SR RH PRECIP | 2026-06-24 08:00 | 2026-06-24 08:00 | C |
| 26-12 | 2026-06-29 |   |   | BL | Remote | Storm check after Sat evening 6/27. All channels up. 25.7 m/s gust, the 8 C drop and 7.9 mm in the 1800 hour all confirmed in the 1-min data, kept as valid (R). Mine security logged wall of dust from ESE about 1745, vis under 1/4 mi for 15 min, then heavy rain. Also confirmed the 4/17 1500 hour WS … | WS T2 PRECIP | 2026-06-27 18:00 | 2026-06-27 18:00 | R |
|   |   |   |   |   |   |   | WS | 2026-04-17 15:00 | 2026-04-17 15:00 | R |
| 26-13 | 2026-07-14 | 07:30 | 13:40 | AP | Semiannual cal | Full semiannual calibration. All sensors in tolerance, incl. new HMP155. Q3 paperwork. | see cal form |   |   | C |
| 26-14 | 2026-08-05 | 08:10 | 09:20 | AP | Monthly | Dome and gauge cleaned. RH check OK. Wasp nest removed from shelter eave. | SR RH | 2026-08-05 08:00 | 2026-08-05 08:00 | C |

## Email\_District\_comments\_on\_Q1\_report.eml

[Open the file](inputs/Email_District_comments_on_Q1_report.eml) · email, 2 KB

```
From: Dwight Garza <dgarza@mineralwashcopper.com>
To: Melissa Torres <melissa@ocotillomet.com>
Cc: Willie Parker <wparker@mineralwashcopper.com>
Date: Tue, 14 Jul 2026 09:22:41 -0700
Subject: FW: AD-1 first quarter 2026 report - comments

Hi Melissa,

Comments from the District on the Q1 report are below. Nothing big, and she
doesn't want Q1 reissued, just these picked up starting with Q2. We're fine
with all three on our end.

Two small things from us. Please add Willie Parker, our new environmental
coordinator, to the distribution list. And our cover sheets now use the full
project name, "Antelope Draw Copper Project", so please use that on the
cover from here on.

Thanks,

Dwight Garza
Environmental Manager
Mineral Wash Copper Company, Florence, AZ


-----Original Message-----
From: Jessica Fernandez <jfernandez@caaqd-az.org>
Sent: Monday, July 13, 2026 3:47 PM
To: Dwight Garza <dgarza@mineralwashcopper.com>
Subject: AD-1 first quarter 2026 report - comments

Mr. Garza,

The District has finished its review of report OMS-AD1-26Q1 for Station AD-1.
The report is accepted. Please address the following beginning with the
second quarter 2026 report. No revision to the first quarter report is needed.

1. Data capture (Table 2) is given parameter by parameter only. Your modeling
   protocol calls for running AERMET with on-site data and the bulk Richardson
   number option, so we also need the joint capture. Please report the number
   and percent of hours when wind speed, wind direction, 2-m temperature,
   delta-T and solar radiation are all valid at the same time, by month and
   for the quarter.

2. Section 3.1 describes separate daytime and nighttime wind regimes, but
   Figure 1 shows all hours together. Please add a daytime rose (hours
   beginning 07:00 through 18:00 MST) and a nighttime rose (hours beginning
   19:00 through 06:00 MST), and state the percent calm for each rose,
   including the all-hours rose.

3. Table 3 gives monthly extremes with no date or time. Please give the date
   and hour for each monthly maximum and minimum, and for the peak gust and
   maximum 1-hour precipitation.

Please call if anything here is unclear.

Jessica Fernandez
Air Quality Meteorologist
Central Arizona Air Quality District
```
