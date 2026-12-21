# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## analysis\_config.json

[Open the file](output/analysis_config.json) · JSON data, 4 KB

```
{
  "config_id": "DTA-2025-26-R1",
  "variable": "daily mean 2 m air temperature, degF",
  "set_by": "J. Allen",
  "set_on": "2026-06-08",
  "periods": [
    {
      "from": "2025-11-01",
      "to": "2026-01-27",
      "background": {
        "source": "HRDA daily mean",
        "sigma_b_degF": 1.4,
        "correlation": "gaussian",
        "length_km": 28,
        "bias_removed": "Amount by which HRDA is too warm. Subtract from x_b at every station and delivery point. Snow days (median IRCN snow_cm > 0): the mean of (x_b - y) over the IRCN stations in use that day. Other days: 0.10. Critical Day values, degF: 2026-01-20: 0.53; 2026-01-21: 3.23; 2026-01-22: 4.48; 2026-01-23: 3.22"
      },
      "background_check_degF": 10.0,
      "networks": {
        "ASOS-AWOS": {
          "use": false,
          "sigma_o_degF": 0.8,
          "error_correlation_between_stations": 0.0,
          "bias_removed": "none"
        },
        "IRCN": {
          "use": true,
          "sigma_o_degF": 0.7,
          "error_correlation_between_stations": 0.0,
          "bias_removed": "none"
        },
        "gate_sensors": {
          "use": true,
          "sigma_o_degF": 0.9,
          "error_correlation_between_stations": 0.2,
          "bias_removed": "Amount by which the sensor is too warm. Subtract from each gate reading. 0.12 + 0.137 * R / u^1.2 * (1 + 2.8 * snow). R = median IRCN srad_mj_m2, u = median IRCN wspd_2m_ms, snow = 1 if median IRCN snow_cm > 0, else 0 (excluded stations left out of the medians). Critical Day values, degF: 2026-01-20: 0.81; 2026-01-21: 2.48; 2026-01-22: 3.07; 2026-01-23: 2.55"
        }
      },
      "exclude": [
        {
          "station": "GS-134",
          "from": "2025-12-18",
          "to": "2025-12-23",
          "reason": "Replacement logger sent deg C until reconfigured 12/24"
        },
        {
          "station": "GS-130",
          "from": "2026-01-21",
          "to": "2026-01-26",
          "reason": "Battery under 2.8 V; logger held -9.5 until battery replaced 1/27"
        },
        {
          "station": "IR09",
          "from": "2026-01-13",
          "to": "2026-01-27",
          "reason": "Shield fan stopped (fan_rpm 0)"
        }
      ]
    },
    {
      "from": "2026-01-28",
      "to": "2026-03-31",
      "background": {
        "source": "HRDA daily mean",
        "sigma_b_degF": 0.9,
        "correlation": "gaussian",
        "length_km": 23,
        "bias_removed": "none"
      },
      "background_check_degF": 10.0,
      "networks": {
        "ASOS-AWOS": {
          "use": false,
          "sigma_o_degF": 0.8,
          "error_correlation_between_stations": 0.0,
          "bias_removed": "none"
        },
        "IRCN": {
          "use": false,
          "sigma_o_degF": 0.7,
          "error_correlation_between_stations": 0.0,
          "bias_removed": "none"
        },
        "gate_sensors": {
          "use": true,
          "sigma_o_degF": 0.9,
          "error_correlation_between_stations": 0.2,
          "bias_removed": "Amount by which the sensor is too warm. Subtract from each gate reading. 0.12 + 0.137 * R / u^1.2 * (1 + 2.8 * snow). R = median IRCN srad_mj_m2, u = median IRCN wspd_2m_ms, snow = 1 if median IRCN snow_cm > 0, else 0 (excluded stations left out of the medians). Critical Day values, degF: 2026-02-11: 0.19; 2026-02-12: 0.24; 2026-02-13: 0.25"
        }
      },
      "exclude": [
        {
          "station": "IR09",
          "from": "2026-01-28",
          "to": "2026-02-05",
          "reason": "Shield fan stopped (fan_rpm 0)"
        }
      ]
    }
  ],
  "notes": "Replaces DTA-2025-26-R0. bias_removed is no longer \"none\": the loader must apply the rules written there before the analysis is run, or January temperatures will come out wrong. SE^2 gains one term on snow days: (1 - sum of weights)^2 * (SD of IRCN O-B / sqrt(n))^2. Check values for all 168 temperatures are in Temperature_Restatement_2025-26.xlsx, sheet Temperatures. Re-estimate before winter 2026-27."
}
```

## Rates\_Committee\_Memo.docx

[Open the file](output/Rates_Committee_Memo.docx) · Word document, 40 KB

**MEMO**

**To:** Rates Committee (Judith Perez, Chair)

**From:** Anita Lawrence, Manager, Load and Weather Analysis

**Meeting:** June 23, 2026

**Re:** Restated Critical Day charges, winter 2025-26

##### Recommendation

Our January temperatures were too warm, by about 2.5 degrees on average, and we claimed more precision than we had. Corrected, about two-thirds of what we billed does not stand. I ask the committee to:

- **Credit \$527,467.50** on the next bill, to all 24 members, disputed or not (Rate Schedule 7.6). **Keep \$261,460.00** of the \$788,927.50 billed.

- Decide the eleven disputes by the restated figures: seven credited in full, four in part (table at the end).

- Not bill three February increases, \$2,635.00 in all (Quarry Bluff on two days, Vance Hollow on one). The errors were ours.

- Decline the request to go back to airport readings only.

##### What went wrong, and what changed

We start from a temperature map bought from a vendor (HRDA) and adjust it with station readings. With a full winter of data we found:

- **The map ran warm over snow-covered country** until the vendor fixed it on January 28: by 0.5 degrees on January 20 and by 3.2 to 4.5 on January 21 to 23.

- **We trusted the wrong stations.** Airports got the most weight because they matched the map best. But the map is built from those same airports, so the match proved nothing. They are now left out, as are the state farm stations after January 28, when the map began using them too.

- **We threw out the right ones.** On the four January days our error check rejected 19 of 103 farm-station readings for being much colder than the map. Compared directly with nearby stations, farm stations are the most accurate we have.

- **Our own gate sensors hid the problem.** In sun and light wind over snow they read up to 3 degrees warm. We now correct for that each day.

February temperatures barely change. The margin of error roughly doubles, from 0.27 to 0.59 degrees, and the rate schedule turns that into a larger allowance for members. About nine-tenths of the reduction comes from the temperatures and the rest from that allowance.

##### How sure we are

**January: confident.** We hid each farm station in turn and estimated its temperature from the rest. On the January Critical Days the old method missed by 3.2 degrees, nearly always too warm. The new one misses by 1.3 and leans neither way. Airport readings worked up on their own, without the map, agree with our new member temperatures to within half a degree on average each day. The caution is that all four days were one cold spell.

**February: less so.** The map now contains every outside station, so nothing independent is left to test against. The \$93,330.00 we keep for February rests on the improved map and our gate sensors.

**The amount kept.** Reasonable changes to the settings move the restated total (\$264,095.00 before dropping the increases) between about \$243,000 and \$270,000. A different method that does without the map did better in the January test and would give about \$314,000, with Galt Junction the main difference. It needs a proper trial before next winter. I would not hold up credits for it.

##### Close calls

Four charges we keep are within half a degree of zero, \$3,145.00 in all: Hadleigh January 20 (\$2,040.00), Jessup Center February 13 (\$807.50), Eastwick January 22 (\$212.50) and Kettering Mills January 21 (\$85.00). Three we credit in full fall just under the line: Larkin Springs January 21 and Kettering Mills January 23 and February 12. I recommend applying the formula as written to all seven, since it already gives members the benefit of the doubt. The other 30 charges are not close, although Galt Junction on February 13 would vanish on airport readings alone.

##### Stavely

**Credit the full \$23,630.00.** Mr. Maldonado is right that our figures were too warm. Restated, January 21 is 0.0 degrees (billed at 2.4) and January 22 is −5.7 (billed at −2.0). The city was under its authorized quantity on both days. The airport 2.5 miles away, which the restated figures do not use, read −0.7 and −4.6. To answer his question, the bill used all three networks, with airports counting most; his gate sensor was reading warm. The credit does not rest on his −10: the midpoint of a high and a low is not a daily average, and section 7.5 rules out members' own thermometers.

##### Airport readings only

**No.** The airport thermometers are good; the problem is getting from the airport to the town. Put back into our method alone, they simply return the map, warm error included, and charges would total \$846,387.50, more than we billed. Used directly, without the map, they are right on average, but only three members have an airport within 3 miles. The other 21 are 16 to 37 miles from one. At sites like our delivery points, airports alone miss by about 1.0 degree, against 0.6 for the new analysis.

##### Charges by member

| **Member**         | **Billed, \$** | **Credit, \$** | **Keep, \$** |     | **Member**            | **Billed, \$** | **Credit, \$** | **Keep, \$**   |
|--------------------|----------------|----------------|--------------|-----|-----------------------|----------------|----------------|----------------|
| Arbuckle Grove     | 22,015.00      | 22,015.00      | \-           |     | Morland               | 3,272.50       | 3,272.50       | \-             |
| Bellmont Prairie\* | 18,317.50      | 18,317.50      | \-           |     | New Tamworth          | 28,475.00      | 14,705.00      | 13,770.00      |
| Carthwright\*      | 26,945.00      | 14,535.00      | 12,410.00    |     | Ordway                | 5,652.50       | 5,652.50       | \-             |
| Dunning Creek      | 27,412.50      | 27,412.50      | \-           |     | Pell Prairie\*        | 11,942.50      | 11,942.50      | \-             |
| Eastwick           | 64,940.00      | 51,042.50      | 13,897.50    |     | Quarry Bluff          | 35,785.00      | 16,830.00      | 18,955.00      |
| Farrow             | 37,995.00      | 37,995.00      | \-           |     | Rushbrook\*           | 36,762.50      | 36,762.50      | \-             |
| Galt Junction      | 142,842.50     | 51,255.00      | 91,587.50    |     | Stavely\*             | 23,630.00      | 23,630.00      | \-             |
| Hadleigh\*         | 28,942.50      | 26,902.50      | 2,040.00     |     | Tillman Grove         | 89,632.50      | 25,330.00      | 64,302.50      |
| Indian Ford        | 8,245.00       | 8,245.00       | \-           |     | Underwood Ferry\*     | 7,140.00       | 7,140.00       | \-             |
| Jessup Center\*    | 93,840.00      | 55,420.00      | 38,420.00    |     | Vance Hollow          | 13,940.00      | 7,947.50       | 5,992.50       |
| Kettering Mills\*  | 20,612.50      | 20,527.50      | 85.00        |     | Wexcombe              | 23,630.00      | 23,630.00      | \-             |
| Larkin Springs\*   | 7,565.00       | 7,565.00       | \-           |     | Yarnell\*             | 9,392.50       | 9,392.50       | \-             |
|                    |                |                |              |     | **Total, 24 members** | **788,927.50** | **527,467.50** | **261,460.00** |

\* Disputed. Eleven members dispute \$273,190.00 for January; \$221,042.50 of that is credited. Every line and the full working are in the workbook.

## Temperature\_Restatement\_2025-26.xlsx

[Open the file](output/Temperature_Restatement_2025-26.xlsx) · Excel workbook, 692 KB

**Sheet: Summary**

| Retuned daily temperature analysis and restated Critical Day charges, winter 2025-26 |   |   |   |
|---|---|---|---|
| Result | Issued | Restated | Change |
| Total charges | 788928 | 264095 | -524832 |
| Lines charged, of 168 | 94 | 34 | -60 |
| Members charged, of 24 | 24 | 10 | -14 |
| Mean temperature, January Critical Days, F | -2.2594 | -4.7135 | -2.4542 |
| Mean temperature, February Critical Days, F | 4.5889 | 4.6458 | 0.0569 |
| Mean standard error, F | 0.2725 | 0.5939 | 0.3214 |
| Recommended billing | Amount |   |   |
| Credit to members | 527468 |   |   |
| Increase on three lines, not billed | 2635 |   |   |
| Charges kept | 261460 |   |   |
| Withheld farm stations, Nov 1 to Jan 27 | Issued settings | New |   |
| Typical miss, all days, F | 1.8597 | 1.1379 |   |
| Typical miss, January Critical Days, F | 3.2115 | 1.2913 |   |
| Mean error, January Critical Days, F | 2.6224 | -0.0005 |   |
| How to follow one number, left to right |   |   |   |
| Error\_Estimates | Error size, bias and use of each source. Yellow cells drive the rest. |   |   |
| Station\_Pairs, Covariance | The evidence for those sizes. |   |   |
| Daily\_Bias, Sensor\_Faults | HRDA snow bias and gate bias for each day; stations left out and why. |   |   |
| Obs\_Critical\_Days | Every reading on the seven days, with the departure that enters the analysis. |   |   |
| Weights, Distances | Station weights for each delivery point. |   |   |
| Temperatures | 168 temperatures and standard errors, by formula from the sheets above. |   |   |
| Charges\_by\_Line, Charges\_by\_Member | Rate Schedule 7 by formula. Issued, restated, difference. |   |   |
| Close\_Calls, Sensitivity | Which charges could flip, and how totals move under other choices. |   |   |
| Tests, Test\_Data | Withheld-station test, formulas live on 2,246 rows, and its limits. |   |   |
| Stavely | The disputed days in one place. |   |   |
| Assumptions |   |   |   |
| - The issued analysis was first rebuilt from the station files: all 168 issued temperatures and standard errors match to rounding. |   |   |   |
| - Metered takes, base loads, heat factors and HRDA values taken as given. |   |   |   |
| - Delivery points are treated as open-country sites, as HRDA treats them: on snow days its values there average 1.7 to 1.8 F above its value at an airport 3 to 5 km away, and gate sensors show the same bias as farm stations. |   |   |   |
| - The standard error assumes one HRDA error size per period (see Error\_Estimates). |   |   |   |
| - Weights are entered as values. Changing a yellow cell updates biases and charges but not the weights; those need a rerun. |   |   |   |

**Sheet: Error\_Estimates**

| Error estimates for each source, and how each is used |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells feed the formulas on Daily\_Bias, Weights and Temperatures. All values in deg F unless stated. Same values as analysis\_config.json, R1. |   |   |   |   |   |   |   |   |   |   |
| Error SD = typical size of the random error left after any bias is removed, including the fact that a station stands for a point some way off. |   |   |   |   |   |   |   |   |   |   |
| Source | Period | O-B mean, as reported | O-B SD, as reported | Readings | Error SD, issued | Error SD, new | 90% range of estimate | Error correlation between stations | Use | Why |
| HRDA background | Nov 1 to Jan 27 (HRDA v3.6) |   |   |   | 1.2 | 1.4 | 1.36 to 1.42 | spreads over 28 km (was 90) | Background. Remove the warm bias each snow day (Daily\_Bias); 0.10 on other days | Independent farm and gate readings both show the same error, local in extent. Over snow-covered farmland HRDA v3.6 ran warm by up to 4.5. Fixed by the vendor on Jan 28. |
| HRDA background | Jan 28 to Mar 31 (HRDA v4.0) |   |   |   | 1.2 | 0.9 | 0.86 to 0.93 | spreads over 23 km (was 90) | Background. No bias removed | Better since v4.0, but not as good as the 0.3 fit to farm stations suggests: it now takes in those same stations. |
| ASOS-AWOS (airports) | Nov 1 to Jan 27 (HRDA v3.6) | -0.0084 | 0.3849 | 2619 | 0.5 | 0.8 |   | 0 | Off | Good thermometers, but already inside HRDA. Their close fit (0.4) measures that, not accuracy. Their O-B tells us nothing about HRDA error at a farm or gate site next door (Covariance, airport columns = 0). Adding them back makes the test worse (Sensitivity). |
| ASOS-AWOS (airports) | Jan 28 to Mar 31 (HRDA v4.0) | 0.0216 | 0.4932 | 1862 | 0.5 | 0.8 |   | 0 | Off | As above. |
| IRCN (farm stations) | Nov 1 to Jan 27 (HRDA v3.6) | -0.8806 | 2.0066 | 2246 | 1.8 | 0.7 | 0.63 to 0.72 | 0 | On. No bias removed. The main source in January | Not in HRDA v3.6, so a true outside check. Best of the three networks when readings are compared directly (Station\_Pairs). The large O-B was HRDA error, not station error. |
| IRCN (farm stations) | Jan 28 to Mar 31 (HRDA v4.0) | -0.0194 | 0.2994 | 1612 | 1.8 | 0.7 |   | 0 | Off | HRDA v4.0 takes in all 26 stations. Using them again counts them twice. Zero covariance with gate sensors confirms nothing is left to add. |
| Gate sensors | Nov 1 to Jan 27 (HRDA v3.6) | -0.0515 | 1.6976 | 3797 | 0.8 | 0.9 | 0.86 to 0.93 | 0.2 | On. Sun-and-wind bias removed each day | Never in HRDA, and at the delivery points. The shield lets sun and snow-glare warm the sensor in light wind, and all 44 err together, so errors are correlated (90% range 0.15 to 0.23). |
| Gate sensors | Jan 28 to Mar 31 (HRDA v4.0) | 0.5086 | 1.3802 | 2711 | 0.8 | 0.9 | 0.86 to 0.93 | 0.2 | On. Sun-and-wind bias removed each day | The only independent source after Jan 28. |
| Other settings used by the formulas |   |   |   |   |   |   |   |   |   |   |
| HRDA error length, km, to Jan 27 (90% range 26.70 to 28.83) | 28 |   |   |   |   |   |   |   |   |   |
| HRDA error length, km, from Jan 28 (90% range 21.36 to 24.16) | 23 |   |   |   |   |   |   |   |   |   |
| Gate bias: constant | 0.12 |   |   |   |   |   |   |   |   |   |
| Gate bias: size, per MJ/m2 | 0.137 |   |   |   |   |   |   |   |   |   |
| Gate bias: extra factor over snow | 2.8 |   |   |   |   |   |   |   |   |   |
| Gate bias: wind exponent. Taken from the maker's shield table (0.4, 0.7, 1.5 C at 3, 2, 1 m/s) | 1.2 |   |   |   |   |   |   |   |   |   |
| HRDA v3.6 warm bias on snow-free days | 0.1 |   |   |   |   |   |   |   |   |   |
| Background check limit (was 5.0) | 10 |   |   |   |   |   |   |   |   |   |
| How the numbers were estimated |   |   |   |   |   |   |   |   |   |   |
| 1. Station\_Pairs: 16 pairs of stations under 8.5 km apart, from different networks, compared reading against reading. HRDA is not involved. This gives the error SD of each network directly. |   |   |   |   |   |   |   |   |   |   |
| 2. Covariance: where two networks share no instruments and neither feeds HRDA, the part of O-B they have in common is HRDA error. How it fades with distance gives the length. |   |   |   |   |   |   |   |   |   |   |
| 3. The values adopted are a maximum-likelihood fit to all station-days at once (2,246 farm, 6,508 gate), sensor error held the same before and after Jan 28. It agrees with 1 and 2. Ranges are from 40 resamples of whole days. |   |   |   |   |   |   |   |   |   |   |
| Gate bias = 0.12 + 0.137 x sun / wind^1.2 x (1 + 2.8 if snow on the ground). On Jan 22 that is 3.1 (90% range 2.8 to 3.3). The three constants trade off against each other, but the bias they give on a given day is well fixed. |   |   |   |   |   |   |   |   |   |   |
| One error size per period is a simplification: HRDA v3.6 is about 0.7 within 5 km of an airport and up to 1.8 at Rushbrook, 59 km away. The config format holds one value. Effect on charges: Sensitivity. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Station\_Pairs**

| Stations close together, compared directly (HRDA not involved) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Nov 1 to Mar 31. Gate readings have the sun-and-wind bias removed (Daily\_Bias). Known sensor faults left out. |   |   |   |   |   |   |   |   |
| If the three networks err independently, each pair type gives the sum of two error variances, and three sums give all three. |   |   |   |   |   |   |   |   |
| Pair type | First | Second | km apart | Days | Mean difference, F | SD of difference, F | Mean difference on snow days, F | Mean square difference, F2 |
| Airport / Farm | KBMI | IR03 | 2.5975 | 146 | 0.1141 | 0.9862 | 0.3337 | 0.9789 |
| Airport / Farm | KMQB | IR01 | 3.0913 | 146 | 0.1674 | 1.0541 | 0.0847 | 1.1315 |
| Airport / Farm | KPNT | IR02 | 4.3381 | 150 | -0.0285 | 1.0155 | 0.0128 | 1.0251 |
| Airport / Farm | KSQI | IR04 | 3.7869 | 149 | -0.0626 | 1.0274 | -0.1955 | 1.0525 |
| Airport / Gate | KPIA | GS-125 | 2.9107 | 148 | -0.7901 | 1.051 | -0.7018 | 1.7215 |
| Airport / Gate | KDEC | GS-120 | 3.124 | 147 | -0.3668 | 1.1866 | -0.4337 | 1.5329 |
| Airport / Gate | KARR | GS-126 | 3.6357 | 146 | -0.0462 | 1.1745 | 0.0815 | 1.3722 |
| Airport / Gate | KDKB | GS-123 | 4.8079 | 146 | -0.045 | 1.1227 | 0.0061 | 1.2538 |
| Airport / Gate | KDNV | GS-119 | 4.0125 | 149 | 0.3678 | 1.1737 | 0.4473 | 1.5035 |
| Farm / Gate | IR06 | GS-127 | 3.047 | 142 | 0.0019 | 0.9628 | 0.0223 | 0.9204 |
| Farm / Gate | IR09 | GS-124 | 4.2334 | 123 | -0.1063 | 0.9808 | 0.0861 | 0.9655 |
| Farm / Gate | IR11 | GS-115 | 4.571 | 149 | 0.0979 | 0.9758 | -0.1451 | 0.9553 |
| Farm / Gate | IR12 | GS-101 | 8.2769 | 147 | 0.4269 | 1.1083 | 0.2783 | 1.4021 |
| Farm / Gate | IR15 | GS-106 | 6.5669 | 145 | 0.3735 | 1.1902 | 0.5166 | 1.5463 |
| Farm / Gate | IR18 | GS-128 | 4.5577 | 148 | 0.3274 | 0.9644 | 0.3899 | 1.0309 |
| Farm / Gate | IR21 | GS-114 | 4.9038 | 143 | -0.2504 | 0.9329 | -0.2896 | 0.9269 |
| Network | Error SD from pairs, F | Issued | Adopted |   |   |   |   |   |
| Airports (ASOS-AWOS) | 0.8417 | 0.5 | 0.8 |   |   |   |   |   |
| Farm stations (IRCN) | 0.5818 | 1.8 | 0.7 |   |   |   |   |   |
| Gate sensors | 0.8765 | 0.8 | 0.9 |   |   |   |   |   |
| What this shows: the three networks are about equally good. Farm stations are slightly the best, not the worst. |   |   |   |   |   |   |   |   |
| On snow days farm stations match the airport next door to within 0.1 on average. The farm stations were not reading cold. HRDA was reading warm. |   |   |   |   |   |   |   |   |

**Sheet: Covariance**

| How much O-B error two stations share, by distance (F squared) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| O-B after removing the HRDA snow bias and the gate sun-and-wind bias. Pairs binned by distance. Farm/Gate before Jan 28 is the key column: neither network was in HRDA, so what they share is HRDA error. |   |   |   |   |   |   |   |   |   |   |
| Before Jan 28 the Airport/Farm and Airport/Gate columns are zero: airport O-B says nothing about HRDA error at farms or gates. After Jan 28 the farm columns are zero too, because HRDA then used those stations. |   |   |   |   |   |   |   |   |   |   |
| "Curve" is the adopted error model. It is lower than Farm/Gate at short range because most close pairs are far from airports, where HRDA is worst; the adopted value is for all sites together. |   |   |   |   |   |   |   |   |   |   |
| Nov 1 to Jan 27, HRDA v3.6 |   |   |   |   |   |   |   |   |   |   |
| Distance bin, km | Mean km, Farm/Gate | Farm / Gate | Farm / Farm | Gate / Gate | Airport / Airport | Airport / Farm | Airport / Gate | Curve at mean km | Pairs, Farm/Gate | Pairs, Gate/Gate |
| 0 to 15 | 8.0593 | 2.3952 |   | 1.9477 | -0.2016 | 0.005 | 0.0221 | 1.8805 | 12 | 1 |
| 15 to 30 | 23.8981 | 1.5198 |   | 1.198 | -0.0911 | -0.0087 | 0.0019 | 1.3617 | 15 | 10 |
| 30 to 45 | 36.9581 | 0.702 | 0.8453 | 0.7682 | -0.054 | 0.0046 | 0.0049 | 0.8202 | 45 | 34 |
| 45 to 60 | 52.7772 | 0.3261 | 0.4373 | 0.3889 | -0.0279 | -0.0057 | -0.0042 | 0.3317 | 48 | 34 |
| 60 to 80 | 70.9266 | -0.0555 | 0.0387 | 0.0342 | 0.0013 | 0.0013 | -0.0023 | 0.0792 | 91 | 80 |
| 80 to 100 | 90.0469 | -0.0944 | -0.2004 | 0.0905 | -0.0023 | 0.0022 | 0.0015 | 0.0111 | 102 | 73 |
| 100 to 130 | 115.335 | -0.11 | -0.201 | 0.092 | 0.0023 | 0.0053 | -0.0026 | 0.0004 | 162 | 137 |
| 130 to 170 | 150.511 | -0.0612 | -0.0943 | 0.0873 | -0.0011 | 0.0026 | -0.0015 | 0 | 222 | 190 |
| 170 to 220 | 194.092 | -0.0989 | -0.1132 | 0.1152 | 0.0012 | 0.0017 | -0.0024 | 0 | 219 | 197 |
| 220 to 300 | 253.749 | -0.0108 | -0.0069 | 0.1844 | -0 | 0.0028 | -0.0026 | 0 | 197 | 165 |
| Same station |   |   | 2.5687 | 2.654 | 0.1483 |   |   |   |   |   |
| Jan 28 to Mar 31, HRDA v4.0 |   |   |   |   |   |   |   |   |   |   |
| Distance bin, km | Mean km, Farm/Gate | Farm / Gate | Farm / Farm | Gate / Gate | Airport / Airport | Airport / Farm | Airport / Gate | Curve at mean km | Pairs, Farm/Gate | Pairs, Gate/Gate |
| 0 to 15 | 8.0593 | 0.0026 |   | 0.4676 | -0.1649 | -0.2358 | -0.001 | 0.7618 | 12 | 1 |
| 15 to 30 | 23.8981 | 0.0168 |   | 0.7289 | -0.0743 | -0.0842 | 0.0019 | 0.4721 | 15 | 10 |
| 30 to 45 | 36.9581 | -0.0073 | -0.0212 | 0.3946 | -0.06 | -0.0413 | -0.0124 | 0.2227 | 45 | 34 |
| 45 to 60 | 52.7772 | 0.0102 | -0.0045 | 0.1914 | -0.0082 | -0.02 | -0.012 | 0.0582 | 48 | 34 |
| 60 to 80 | 70.9266 | 0.0197 | 0.0056 | 0.1903 | 0.0097 | 0.0006 | -0.0376 | 0.007 | 91 | 80 |
| 80 to 100 | 90.0469 | 0.0076 | 0.0056 | 0.1974 | 0.0098 | -0.0033 | -0.0149 | 0.0004 | 102 | 73 |
| 100 to 130 | 115.335 | 0.0112 | 0.0026 | 0.1716 | 0.007 | -0.0013 | -0.0179 | 0 | 162 | 137 |
| 130 to 170 | 150.511 | 0.0088 | 0.0031 | 0.1919 | 0.0036 | -0.0046 | -0.0091 | 0 | 222 | 190 |
| 170 to 220 | 194.092 | 0.0108 | 0.0007 | 0.2374 | 0.0003 | 0 | -0.0201 | 0 | 219 | 197 |
| 220 to 300 | 253.749 | 0.0048 | 0.0016 | 0.2143 | -0.0008 | -0.0011 | -0.0104 | 0 | 197 | 165 |
| Same station |   |   | 0.0898 | 1.6523 | 0.2441 |   |   |   |   |   |
| After Jan 28, Gate / Gate levels off near 0.2 at long range instead of zero. That is the error all gate sensors share: 0.9^2 x 0.2 = 0.16. |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Daily\_Bias**

| HRDA snow bias and gate-sensor bias, day by day |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Medians and means over the IRCN stations in use that day (faulty stations left out). Snow day = median snow depth above zero. Yellow rows are Critical Days. |   |   |   |   |   |   |   |   |   |   |   |   |
| HRDA warm bias = minus the mean farm O-B on snow days before Jan 28. Its standard error = SD / sqrt(stations). Gate bias from the formula on Error\_Estimates. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Snow, cm | Sun, MJ/m2 | Wind at 2 m, m/s | Farm stations | Mean O-B, farm, F | SD, F | Snow day? | HRDA warm bias to remove, F | Its standard error, F | Gate bias to remove, F | Mean O-B, gate, as read, F | Mean O-B, gate, bias removed, F |
| 2025-11-01 | 0 | 3.9 | 4.4 | 25 | -0.5932 | 1.7109 | no | 0.1 | 0 | 0.2103 | 0.3089 | 0.0986 |
| 2025-11-02 | 0 | 10.4 | 5.75 | 26 | -0.2835 | 2.0194 | no | 0.1 | 0 | 0.2946 | 0.097 | -0.1976 |
| 2025-11-03 | 0 | 8.6 | 4.3 | 25 | -0.8208 | 1.6595 | no | 0.1 | 0 | 0.3247 | 0.7274 | 0.4027 |
| 2025-11-04 | 0 | 10 | 2.8 | 26 | -0.4692 | 1.5696 | no | 0.1 | 0 | 0.5182 | -0.0825 | -0.6007 |
| 2025-11-05 | 0 | 5.3 | 2.7 | 26 | -0.3054 | 1.6644 | no | 0.1 | 0 | 0.3405 | 0.3957 | 0.0552 |
| 2025-11-06 | 0 | 7.5 | 8.65 | 26 | -0.1477 | 1.6917 | no | 0.1 | 0 | 0.1972 | 0.4595 | 0.2624 |
| 2025-11-07 | 0 | 4.6 | 5.3 | 26 | -0.1523 | 1.3756 | no | 0.1 | 0 | 0.2052 | -0.216 | -0.4212 |
| 2025-11-08 | 0 | 6.3 | 7.5 | 26 | -0.0958 | 1.2228 | no | 0.1 | 0 | 0.1969 | 0.7433 | 0.5463 |
| 2025-11-09 | 0 | 5.3 | 8.2 | 25 | 0.4476 | 1.5226 | no | 0.1 | 0 | 0.1781 | 0.436 | 0.2579 |
| 2025-11-10 | 0 | 7.2 | 2.4 | 26 | 0.1581 | 1.2346 | no | 0.1 | 0 | 0.465 | -0.0011 | -0.4661 |
| 2025-11-11 | 0 | 5.7 | 3.9 | 25 | -0.5896 | 1.6293 | no | 0.1 | 0 | 0.2725 | 0.192 | -0.0805 |
| 2025-11-12 | 0 | 8.2 | 4.6 | 26 | -0.2346 | 1.5494 | no | 0.1 | 0 | 0.3 | 0.3839 | 0.0839 |
| 2025-11-13 | 0 | 9.6 | 3.8 | 26 | -0.1769 | 1.6388 | no | 0.1 | 0 | 0.385 | -0.2814 | -0.6664 |
| 2025-11-14 | 0 | 6.9 | 3.3 | 26 | -0.4258 | 1.4791 | no | 0.1 | 0 | 0.3456 | 0.8502 | 0.5046 |
| 2025-11-15 | 0 | 3.7 | 3.4 | 26 | -0.3992 | 2.0256 | no | 0.1 | 0 | 0.2367 | 0.084 | -0.1528 |
| 2025-11-16 | 0 | 6.9 | 3.6 | 26 | 0.0335 | 1.6024 | no | 0.1 | 0 | 0.3232 | 0.3836 | 0.0604 |
| 2025-11-17 | 0 | 8.85 | 2.1 | 26 | 0.1212 | 1.8028 | no | 0.1 | 0 | 0.6177 | 0.2652 | -0.3525 |
| 2025-11-18 | 0 | 6.75 | 3.35 | 26 | -0.2173 | 1.4114 | no | 0.1 | 0 | 0.3368 | 0.3628 | 0.026 |
| 2025-11-19 | 0 | 4.4 | 2.9 | 25 | 0.2992 | 1.7959 | no | 0.1 | 0 | 0.288 | 0.2563 | -0.0317 |
| 2025-11-20 | 0 | 8.9 | 3.55 | 26 | -0.3188 | 1.5124 | no | 0.1 | 0 | 0.3866 | -0.2334 | -0.62 |
| 2025-11-21 | 0 | 7.1 | 3 | 26 | 0.2612 | 1.6652 | no | 0.1 | 0 | 0.3803 | -0.2614 | -0.6417 |
| 2025-11-22 | 0 | 6.1 | 4.75 | 26 | -0.4642 | 1.7216 | no | 0.1 | 0 | 0.2488 | -0.3084 | -0.5572 |
| 2025-11-23 | 0 | 6.1 | 4.75 | 26 | -0.2208 | 1.809 | no | 0.1 | 0 | 0.2488 | 0.4988 | 0.25 |
| 2025-11-24 | 0 | 8.2 | 3.1 | 25 | 0.9408 | 1.2787 | no | 0.1 | 0 | 0.409 | 0.763 | 0.354 |
| 2025-11-25 | 0 | 5.4 | 3.8 | 26 | 0.2231 | 1.6516 | no | 0.1 | 0 | 0.2691 | 0.3514 | 0.0823 |
| 2025-11-26 | 0 | 5.9 | 3.9 | 26 | -0.0146 | 1.3542 | no | 0.1 | 0 | 0.2779 | 0.233 | -0.0448 |
| 2025-11-27 | 0 | 6.05 | 2.9 | 26 | 0.0631 | 1.6644 | no | 0.1 | 0 | 0.351 | 0.7702 | 0.4192 |
| 2025-11-28 | 0 | 6.6 | 3.2 | 26 | -0.7935 | 1.2932 | no | 0.1 | 0 | 0.3439 | -0.0739 | -0.4178 |
| 2025-11-29 | 0 | 7.85 | 2.65 | 24 | -0.2733 | 2.3681 | no | 0.1 | 0 | 0.454 | 0.5435 | 0.0895 |
| 2025-11-30 | 12 | 4.3 | 4.5 | 25 | -1.2824 | 1.3211 | yes | 1.2824 | 0.2642 | 0.4882 | -0.0266 | -0.5148 |
| 2025-12-01 | 13 | 4.7 | 3.3 | 25 | -1.0504 | 1.376 | yes | 1.0504 | 0.2752 | 0.704 | -0.5345 | -1.2385 |
| 2025-12-02 | 13.5 | 8.8 | 5.5 | 26 | -1.2192 | 1.376 | yes | 1.2192 | 0.2699 | 0.7123 | 0.0295 | -0.6828 |
| 2025-12-03 | 14 | 2.7 | 2.4 | 26 | -0.4069 | 1.7929 | yes | 0.4069 | 0.3516 | 0.6116 | -0.0758 | -0.6874 |
| 2025-12-04 | 16 | 6.9 | 2.2 | 26 | -2.695 | 1.4972 | yes | 2.695 | 0.2936 | 1.5146 | -1.3252 | -2.8398 |
| 2025-12-05 | 14 | 4.3 | 3.1 | 26 | -1.4435 | 1.5822 | yes | 1.4435 | 0.3103 | 0.6959 | -0.423 | -1.1189 |
| 2025-12-06 | 13 | 3.05 | 2.1 | 26 | 0.2327 | 1.4335 | yes | -0.2327 | 0.2811 | 0.7718 | 0.5377 | -0.2342 |
| 2025-12-07 | 12 | 8.2 | 2.3 | 25 | -2.5208 | 1.7747 | yes | 2.5208 | 0.3549 | 1.6912 | -0.7937 | -2.485 |
| 2025-12-08 | 12 | 7.75 | 1.9 | 26 | -4.1227 | 1.3687 | yes | 4.1227 | 0.2684 | 1.9877 | -1.667 | -3.6547 |
| 2025-12-09 | 11 | 3.9 | 4.3 | 25 | -0.7776 | 1.7515 | yes | 0.7776 | 0.3503 | 0.4727 | 0.697 | 0.2243 |
| 2025-12-10 | 10 | 3.4 | 2.6 | 26 | -0.41 | 1.4256 | yes | 0.41 | 0.2796 | 0.6824 | 0.3332 | -0.3492 |
| 2025-12-11 | 9 | 6.5 | 2.3 | 26 | -2.8 | 1.813 | yes | 2.8 | 0.3556 | 1.3655 | -0.9916 | -2.3571 |
| 2025-12-12 | 7 | 5.55 | 2.2 | 26 | -1.4215 | 1.245 | yes | 1.4215 | 0.2442 | 1.2417 | -0.3277 | -1.5694 |
| 2025-12-13 | 7 | 3.6 | 6.2 | 26 | -0.8712 | 1.4027 | yes | 0.8712 | 0.2751 | 0.3299 | 0.4653 | 0.1355 |
| 2025-12-14 | 6 | 4.9 | 3.1 | 26 | -1.8719 | 1.6416 | yes | 1.8719 | 0.3219 | 0.7762 | -0.6814 | -1.4576 |
| 2025-12-15 | 5 | 5.8 | 2.5 | 26 | -2.3931 | 1.9445 | yes | 2.3931 | 0.3813 | 1.1256 | -1.1282 | -2.2537 |
| 2025-12-16 | 4 | 4.4 | 3.75 | 26 | -0.7762 | 1.3055 | yes | 0.7762 | 0.256 | 0.5889 | -0.282 | -0.871 |
| 2025-12-17 | 0 | 5.6 | 1.6 | 25 | -0.2152 | 1.5046 | no | 0.1 | 0 | 0.5565 | 0.1436 | -0.4128 |
| 2025-12-18 | 0 | 2.9 | 7.25 | 26 | 0.1877 | 1.4377 | no | 0.1 | 0 | 0.1569 | -0.099 | -0.2559 |
| 2025-12-19 | 0 | 3 | 1.8 | 26 | 0.1 | 1.5723 | no | 0.1 | 0 | 0.323 | -0.001 | -0.324 |
| 2025-12-20 | 0 | 6.6 | 4.1 | 26 | -0.2604 | 1.3425 | no | 0.1 | 0 | 0.2863 | -0.1567 | -0.443 |
| 2025-12-21 | 0 | 7 | 4.5 | 25 | 0.0516 | 1.4502 | no | 0.1 | 0 | 0.2777 | 0.5779 | 0.3002 |
| 2025-12-22 | 0 | 7.4 | 2 | 26 | -0.7888 | 1.472 | no | 0.1 | 0 | 0.5613 | 0.1993 | -0.362 |
| 2025-12-23 | 0 | 4.5 | 3.6 | 25 | -0.0644 | 1.4004 | no | 0.1 | 0 | 0.2525 | 0.8935 | 0.641 |
| 2025-12-24 | 0 | 2.9 | 4.9 | 26 | -0.4365 | 1.9476 | no | 0.1 | 0 | 0.179 | -0.8005 | -0.9795 |
| 2025-12-25 | 0 | 6.6 | 4.1 | 26 | 0.1627 | 1.7194 | no | 0.1 | 0 | 0.2863 | 0.7635 | 0.4772 |
| 2025-12-26 | 0 | 4.9 | 3.7 | 26 | -0.0108 | 1.5143 | no | 0.1 | 0 | 0.2597 | 0.55 | 0.2903 |

… (95 more rows in the original file)

(1 chart on this sheet)

**Sheet: Sensor\_Faults**

| Station-days left out of the new analysis |   |   |   |   |
|---|---|---|---|---|
| The old 5-degree check caught GS-134, caught GS-130 only from Jan 23, and never caught IR09. It also threw out good readings. |   |   |   |   |
| Station | From | To | Fault | Evidence and effect on the issued analysis |
| GS-134 | 2025-12-18 | 2025-12-23 | Logger sending deg C, not F | Remark: logger swapped 12/18, reconfigured 12/24. O-B of -23 to -32 F. All six days were caught by the old check. No Critical Day affected. |
| GS-130 | 2026-01-21 | 2026-01-26 | Flat battery. Logger repeated its last reading, -9.5 F, every day | Battery 2.6 to 2.7 V, below the 2.8 V limit in the data sheet. The stuck reading passed the old check and was used on two Critical Days, Jan 21 and 22. |
| IR09 | 2026-01-13 | 2026-02-05 | Shield fan stopped (fan\_rpm 0), so the sensor warms in the sun | Reads up to 8 F warmer than the other farm stations suggest. Passed the old check and was used on all four January Critical Days. |
| Good readings the old check threw out |   |   |   |   |
| On the four January Critical Days the 5-degree check rejected 19 of 103 farm-station readings that came in, all of them colder than HRDA. Over the winter it rejected 76. None of these shows a fault. |   |   |   |   |

**Sheet: Obs\_Critical\_Days**

| Every station reading on the seven Critical Days, and how it was used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| "Departure used" = reading - gate bias - (HRDA - HRDA warm bias). It feeds Weights. O-B is reading minus HRDA, as in DTA-4. |   |   |   |   |   |   |   |   |   |   |   |
| Critical Day | Station | Network | Reading as sent | Reading, F | HRDA, F | O-B, F | Used in issued analysis? | Used now? | HRDA warm bias, F | Gate bias, F | Departure used, F |
| 2026-01-20 | KORD | Airport | -6.3 | -6.3 | -5.24 | -1.06 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KMDW | Airport | -4.8 | -4.8 | -4.87 | 0.07 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KDPA | Airport | -4.9 | -4.9 | -4.64 | -0.26 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KRFD | Airport | -5.7 | -5.7 | -5.48 | -0.22 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KPIA | Airport | -1.7 | -1.7 | -1.86 | 0.16 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KMLI | Airport | -5 | -5 | -5.29 | 0.29 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KBMI | Airport | -2.3 | -2.3 | -1.58 | -0.72 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KCMI | Airport | -0.7 | -0.7 | -0.26 | -0.44 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KDEC | Airport | 1.6 | 1.6 | 1.62 | -0.02 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KSPI | Airport | 2.7 | 2.7 | 3.11 | -0.41 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KUIN | Airport | 1.3 | 1.3 | 0.94 | 0.36 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KGBG | Airport | -2.4 | -2.4 | -2.11 | -0.29 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KMQB | Airport | -3.6 | -3.6 | -3.65 | 0.05 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KLOT | Airport | -1.9 | -1.9 | -2.75 | 0.85 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KARR | Airport | -3.6 | -3.6 | -4.39 | 0.79 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KPWK | Airport | -3.4 | -3.4 | -4.21 | 0.81 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KUGN | Airport | -4.3 | -4.3 | -4.07 | -0.23 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KDKB | Airport | -4.8 | -4.8 | -4.18 | -0.62 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KVYS | Airport | -3.2 | -3.2 | -3.34 | 0.14 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KPNT | Airport | -2.8 | -2.8 | -3.52 | 0.72 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KIKK | Airport | -3.6 | -3.6 | -3.56 | -0.04 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KC09 | Airport | -3.4 | -3.4 | -2.57 | -0.83 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KSQI | Airport | -4.5 | -4.5 | -4.63 | 0.13 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KFEP | Airport | -5.3 | -5.3 | -4.98 | -0.32 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KDNV | Airport | -0.6 | -0.6 | -0.87 | 0.27 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KRPJ | Airport | -3.6 | -3.6 | -4.22 | 0.62 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KAAA | Airport | -1 | -1 | -1.05 | 0.05 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KIJX | Airport | 3 | 3 | 2.81 | 0.19 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KTIP | Airport | -1.9 | -1.9 | -1.63 | -0.27 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | KPPQ | Airport | 2.3 | 2.3 | 2.69 | -0.39 | Yes | No: already inside HRDA | 0.53 | 0 |   |
| 2026-01-20 | IR01 | Farm | -19.5 | -3.1 | -2.48 | -0.62 | Yes | Yes | 0.53 | 0 | -0.09 |
| 2026-01-20 | IR02 | Farm | -19.6 | -3.28 | -2.94 | -0.34 | Yes | Yes | 0.53 | 0 | 0.19 |
| 2026-01-20 | IR03 | Farm | -18.5 | -1.3 | -0.53 | -0.77 | Yes | Yes | 0.53 | 0 | -0.24 |
| 2026-01-20 | IR04 | Farm | -20.5 | -4.9 | -3.35 | -1.55 | Yes | Yes | 0.53 | 0 | -1.02 |
| 2026-01-20 | IR05 | Farm | -19.3 | -2.74 | -2.06 | -0.68 | Yes | Yes | 0.53 | 0 | -0.15 |
| 2026-01-20 | IR06 | Farm | -19 | -2.2 | 0.44 | -2.64 | Yes | Yes | 0.53 | 0 | -2.11 |
| 2026-01-20 | IR07 | Farm | -21.4 | -6.52 | -5.37 | -1.15 | Yes | Yes | 0.53 | 0 | -0.62 |
| 2026-01-20 | IR08 | Farm | -16.2 | 2.84 | 4.77 | -1.93 | Yes | Yes | 0.53 | 0 | -1.4 |
| 2026-01-20 | IR09 | Farm | -19.1 | -2.38 | -0.15 | -2.23 | Yes | No: sensor fault | 0.53 | 0 |   |
| 2026-01-20 | IR10 | Farm | -20.5 | -4.9 | -4.03 | -0.87 | Yes | Yes | 0.53 | 0 | -0.34 |
| 2026-01-20 | IR11 | Farm | -20.6 | -5.08 | -7.32 | 2.24 | Yes | Yes | 0.53 | 0 | 2.77 |
| 2026-01-20 | IR12 | Farm | -19.9 | -3.82 | -3.65 | -0.17 | Yes | Yes | 0.53 | 0 | 0.36 |
| 2026-01-20 | IR13 | Farm | -19.6 | -3.28 | -1.41 | -1.87 | Yes | Yes | 0.53 | 0 | -1.34 |
| 2026-01-20 | IR14 | Farm | -17.3 | 0.86 | -1.19 | 2.05 | Yes | Yes | 0.53 | 0 | 2.58 |
| 2026-01-20 | IR15 | Farm | -18.9 | -2.02 | -1.64 | -0.38 | Yes | Yes | 0.53 | 0 | 0.15 |
| 2026-01-20 | IR16 | Farm | -18.7 | -1.66 | -1.9 | 0.24 | Yes | Yes | 0.53 | 0 | 0.77 |
| 2026-01-20 | IR17 | Farm | -16.4 | 2.48 | 3.34 | -0.86 | Yes | Yes | 0.53 | 0 | -0.33 |
| 2026-01-20 | IR18 | Farm | -17 | 1.4 | 3.84 | -2.44 | Yes | Yes | 0.53 | 0 | -1.91 |
| 2026-01-20 | IR19 | Farm | -19.7 | -3.46 | -1.8 | -1.66 | Yes | Yes | 0.53 | 0 | -1.13 |
| 2026-01-20 | IR20 | Farm | -17.5 | 0.5 | -1.03 | 1.53 | Yes | Yes | 0.53 | 0 | 2.06 |
| 2026-01-20 | IR21 | Farm | -20.9 | -5.62 | -6.72 | 1.1 | Yes | Yes | 0.53 | 0 | 1.63 |
| 2026-01-20 | IR22 | Farm | -18.4 | -1.12 | 1.71 | -2.83 | Yes | Yes | 0.53 | 0 | -2.3 |
| 2026-01-20 | IR23 | Farm | -17.8 | -0.04 | -0.8 | 0.76 | Yes | Yes | 0.53 | 0 | 1.29 |
| 2026-01-20 | IR24 | Farm | -19.3 | -2.74 | 0.55 | -3.29 | Yes | Yes | 0.53 | 0 | -2.76 |
| 2026-01-20 | IR25 | Farm | -20.2 | -4.36 | -6.48 | 2.12 | Yes | Yes | 0.53 | 0 | 2.65 |
| 2026-01-20 | IR26 | Farm | -17.9 | -0.22 | -0.98 | 0.76 | Yes | Yes | 0.53 | 0 | 1.29 |
| 2026-01-20 | GS-101 | Gate | -2.9 | -2.9 | -4.38 | 1.48 | Yes | Yes | 0.53 | 0.8062 | 1.2038 |

… (643 more rows in the original file)

**Sheet: Distances**

| Distance from each delivery point to each station, km |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Great circle, earth radius 6,371 km. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | KORD | KMDW | KDPA | KRFD | KPIA | KMLI | KBMI | KCMI | KDEC | KSPI | KUIN | KGBG | KMQB | KLOT | KARR |
| DP-01 | 189.995 | 196.922 | 160.059 | 116.558 | 92.7999 | 36.4317 | 144.356 | 217.144 | 206.085 | 181.303 | 191.829 | 63.4083 | 113.487 | 165.287 | 137.345 |
| DP-02 | 138.637 | 134.141 | 114.045 | 125.061 | 71.1552 | 129.16 | 67.1294 | 132.169 | 139.356 | 147.502 | 220.852 | 117.027 | 148.421 | 98.8715 | 90.4987 |
| DP-03 | 154.773 | 133.508 | 151.459 | 209.169 | 159.441 | 246.399 | 95.1852 | 73.3198 | 123.898 | 179.873 | 296.31 | 224.629 | 240.641 | 116.117 | 142.919 |
| DP-04 | 228.776 | 212.225 | 215.527 | 249.763 | 120.025 | 229.834 | 61.7752 | 26.3611 | 30.2007 | 95.08 | 222.323 | 188.798 | 185.192 | 184.864 | 198.335 |
| DP-05 | 171.377 | 165.555 | 147.253 | 153.776 | 40.7604 | 126.113 | 47.4306 | 119.937 | 115.056 | 114.956 | 190.922 | 99.5671 | 122.267 | 130.485 | 123.751 |
| DP-06 | 220.423 | 219.195 | 192.873 | 174.893 | 29.561 | 85.7568 | 97.2903 | 167.482 | 142.789 | 108.052 | 137.254 | 40.0754 | 61.7669 | 184.033 | 168.272 |
| DP-07 | 177.433 | 194.333 | 150.861 | 76.0105 | 178.499 | 97.3383 | 216.799 | 285.332 | 285.457 | 269.058 | 274.484 | 149.15 | 198.966 | 173.939 | 137.883 |
| DP-08 | 128.194 | 112.055 | 116.655 | 164.137 | 121.667 | 198.636 | 69.2818 | 91.295 | 125.412 | 164.816 | 267.612 | 181.748 | 204.208 | 84.4894 | 102.586 |
| DP-09 | 85.177 | 107.293 | 67.6715 | 31.4137 | 204.002 | 174.948 | 210.096 | 262.27 | 282.177 | 290.668 | 336.328 | 209.032 | 257.209 | 101.766 | 71.2039 |
| DP-10 | 227.941 | 221.071 | 204.052 | 204.935 | 29.0103 | 137.601 | 61.4621 | 122.203 | 91.2217 | 62.5887 | 141.44 | 89.6046 | 86.5331 | 186.327 | 180.479 |
| DP-11 | 310.439 | 310.561 | 282.002 | 251.754 | 112.965 | 119.57 | 175.609 | 234.673 | 192.92 | 130.12 | 57.9058 | 73.2989 | 30.5382 | 275.54 | 257.486 |
| DP-12 | 169.602 | 152.416 | 158.324 | 201.432 | 117.714 | 213.132 | 51.1731 | 49.7928 | 86.9569 | 136.489 | 251.576 | 185.234 | 197.45 | 126.167 | 143.331 |
| DP-13 | 107.177 | 101.144 | 84.8817 | 113.206 | 104.083 | 152.902 | 84.9354 | 136.622 | 155.868 | 174.837 | 254.065 | 148.196 | 181.55 | 65.9649 | 63.2768 |
| DP-14 | 185.264 | 196.522 | 155.678 | 96.8649 | 128.666 | 48.2216 | 175.238 | 246.886 | 240.103 | 217.887 | 222.594 | 95.957 | 146.012 | 168.679 | 136.005 |
| DP-15 | 230.446 | 242.885 | 201.267 | 136.089 | 156.35 | 46.9848 | 212.153 | 285.059 | 271.617 | 239.113 | 216.991 | 103.64 | 148.244 | 215.783 | 182.561 |
| DP-16 | 275.392 | 270.976 | 249.449 | 237.062 | 65.9358 | 134.667 | 116.107 | 169.795 | 127.214 | 67.3782 | 86.6228 | 77.6497 | 44.4649 | 235.781 | 225.093 |
| DP-17 | 218.13 | 204.95 | 200.558 | 224.284 | 81.6703 | 192.143 | 32.8108 | 59.4892 | 40.2116 | 72.8939 | 192.322 | 150.317 | 148.517 | 173.814 | 180.552 |
| DP-18 | 256.014 | 234.513 | 251.615 | 302.646 | 198.595 | 305.974 | 134.377 | 61.2978 | 98.4286 | 167.189 | 296.496 | 267.967 | 264.889 | 216.694 | 240.618 |
| DP-19 | 197.971 | 175.909 | 195.717 | 252.537 | 180.162 | 277.675 | 112.146 | 57.2037 | 112.547 | 178.091 | 303.102 | 248.816 | 256.903 | 160.299 | 187.084 |
| DP-20 | 255.825 | 240.59 | 240.434 | 267.682 | 118.42 | 229.953 | 75.8477 | 56.9315 | 3.4481 | 69.4131 | 198.695 | 183.257 | 171.268 | 211.548 | 221.598 |
| DP-21 | 273.798 | 261.006 | 255.239 | 272.364 | 106.074 | 214.574 | 86.6935 | 92.204 | 37.2567 | 34.2225 | 163.076 | 163.134 | 143.189 | 229.558 | 234.333 |
| DP-22 | 244.041 | 239.982 | 218.013 | 207.258 | 34.7798 | 116.971 | 92.5485 | 154.62 | 120.296 | 75.2763 | 115.793 | 63.2135 | 54.1029 | 204.741 | 193.655 |
| DP-23 | 62.157 | 76.419 | 33.2827 | 46.9326 | 166.936 | 163.831 | 164.128 | 213.76 | 235.571 | 249.247 | 308.31 | 185.542 | 230.149 | 58.6765 | 23.7491 |
| DP-24 | 264.278 | 268.257 | 234.703 | 194.383 | 98.7771 | 56.3876 | 166.67 | 236.211 | 206.704 | 157.93 | 121.323 | 29.9957 | 52.9963 | 234.538 | 210.92 |

… (more columns in the original file)

**Sheet: Weights**

| Weight given to each station at each delivery point, by Critical Day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weights = B\_ps (B\_ss + R)^-1 as in DTA-4, with the new settings; entered as values (the matrix inverse was done outside this workbook). They change by day only when a station is missing. "Departure" is looked up from Obs\_Critical\_Days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stations not used carry no weight. Small negative weights are normal: they take out the error that all gate sensors share. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | Point | KORD | KMDW | KDPA | KRFD | KPIA | KMLI | KBMI | KCMI | KDEC | KSPI | KUIN | KGBG | KMQB | KLOT |
| Departure, F |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-20 | DP-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-05 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-08 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-09 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | DP-24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | Point | KORD | KMDW | KDPA | KRFD | KPIA | KMLI | KBMI | KCMI | KDEC | KSPI | KUIN | KGBG | KMQB | KLOT |
| Departure, F |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-21 | DP-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-05 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-08 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-09 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-21 | DP-24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-22 | Point | KORD | KMDW | KDPA | KRFD | KPIA | KMLI | KBMI | KCMI | KDEC | KSPI | KUIN | KGBG | KMQB | KLOT |
| Departure, F |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-01-22 | DP-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-22 | DP-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-22 | DP-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (127 more rows and more columns in the original file)

**Sheet: Temperatures**

| Restated temperature and standard error: 24 delivery points, 7 Critical Days |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Temperature = HRDA - warm bias + sum of (weight x departure). SE^2 = error SD^2 - sum of (weight x covariance) + (1 - sum of weights)^2 x (bias SE)^2. The last term covers our doubt about the snow bias; it adds less than 0.02. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T is rounded to 0.1 and S to 0.01 before billing, as on the issued invoices. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Critical Day | Point | Member | HRDA, F | HRDA warm bias removed, F | Station adjustment, F | Sum of weights | Temperature, F | SE, F | T for billing | S for billing | Issued T | Issued S | Change in T |
| 2026-01-20 | DP-01 | City of Arbuckle Grove | -4.06 | 0.53 | 0.3854 | 0.8233 | -4.2046 | 0.5181 | -4.2 | 0.52 | -3.9 | 0.25 | -0.3 |
| 2026-01-20 | DP-02 | City of Bellmont Prairie | -1.78 | 0.53 | -1.5005 | 0.7886 | -3.8105 | 0.6088 | -3.8 | 0.61 | -2.1 | 0.23 | -1.7 |
| 2026-01-20 | DP-03 | Village of Carthwright | -3.07 | 0.53 | 1.5136 | 0.8024 | -2.0864 | 0.5343 | -2.1 | 0.53 | -2.2 | 0.27 | 0.1 |
| 2026-01-20 | DP-04 | City of Dunning Creek | 3.14 | 0.53 | -1.612 | 0.7396 | 0.998 | 0.6524 | 1 | 0.65 | 2.8 | 0.24 | -1.8 |
| 2026-01-20 | DP-05 | City of Eastwick | -0.19 | 0.53 | -1.2604 | 0.8162 | -1.9804 | 0.5574 | -2 | 0.56 | -0.4 | 0.23 | -1.6 |
| 2026-01-20 | DP-06 | City of Farrow | -1.54 | 0.53 | -0.403 | 0.8343 | -2.473 | 0.4915 | -2.5 | 0.49 | -1.3 | 0.23 | -1.2 |
| 2026-01-20 | DP-07 | City of Galt Junction | -6.02 | 0.53 | 0.4601 | 0.8815 | -6.0899 | 0.4826 | -6.1 | 0.48 | -4.8 | 0.34 | -1.3 |
| 2026-01-20 | DP-08 | City of Hadleigh | -1.77 | 0.53 | 0.4586 | 0.7791 | -1.8414 | 0.6314 | -1.8 | 0.63 | -1.4 | 0.24 | -0.4 |
| 2026-01-20 | DP-09 | City of Indian Ford | -6.12 | 0.53 | 2.4983 | 0.6704 | -4.1517 | 0.6934 | -4.2 | 0.69 | -5.5 | 0.33 | 1.3 |
| 2026-01-20 | DP-10 | City of Jessup Center | -0.13 | 0.53 | -0.2425 | 0.6962 | -0.9025 | 0.645 | -0.9 | 0.64 | 0.4 | 0.23 | -1.3 |
| 2026-01-20 | DP-11 | Village of Kettering Mills | -0.04 | 0.53 | -0.7328 | 0.755 | -1.3028 | 0.6041 | -1.3 | 0.6 | -0.1 | 0.32 | -1.2 |
| 2026-01-20 | DP-12 | Village of Larkin Springs | -0.86 | 0.53 | -0.3511 | 0.8278 | -1.7411 | 0.5603 | -1.7 | 0.56 | -0.6 | 0.24 | -1.1 |
| 2026-01-20 | DP-13 | Village of Morland | -1.63 | 0.53 | -0.8264 | 0.7962 | -2.9864 | 0.5818 | -3 | 0.58 | -1.7 | 0.22 | -1.3 |
| 2026-01-20 | DP-14 | Village of New Tamworth | -6.96 | 0.53 | 1.8827 | 0.8563 | -5.6073 | 0.4955 | -5.6 | 0.5 | -6.1 | 0.27 | 0.5 |
| 2026-01-20 | DP-15 | Village of Ordway | -7.45 | 0.53 | 2.726 | 0.8262 | -5.254 | 0.4941 | -5.3 | 0.49 | -5.6 | 0.37 | 0.3 |
| 2026-01-20 | DP-16 | Village of Pell Prairie | -1.21 | 0.53 | 2.229 | 0.8637 | 0.489 | 0.482 | 0.5 | 0.48 | -0.2 | 0.26 | 0.7 |
| 2026-01-20 | DP-17 | Village of Quarry Bluff | 1.03 | 0.53 | -0.8493 | 0.7304 | -0.3493 | 0.667 | -0.3 | 0.67 | 0.8 | 0.22 | -1.1 |
| 2026-01-20 | DP-18 | City of Rushbrook | 5.45 | 0.53 | -0.6459 | 0.7067 | 4.2741 | 0.6226 | 4.3 | 0.62 | 5.5 | 0.45 | -1.2 |
| 2026-01-20 | DP-19 | City of Stavely | 0.11 | 0.53 | 0.7963 | 0.6385 | 0.3763 | 0.6736 | 0.4 | 0.67 | 0.8 | 0.29 | -0.4 |
| 2026-01-20 | DP-20 | Village of Tillman Grove | 2.96 | 0.53 | -0.4656 | 0.7034 | 1.9644 | 0.6798 | 2 | 0.68 | 2.5 | 0.27 | -0.5 |
| 2026-01-20 | DP-21 | Village of Underwood Ferry | 3.76 | 0.53 | -1.4489 | 0.7617 | 1.7811 | 0.5696 | 1.8 | 0.57 | 3.5 | 0.27 | -1.7 |
| 2026-01-20 | DP-22 | Village of Vance Hollow | -2.56 | 0.53 | 1.8376 | 0.7545 | -1.2524 | 0.6115 | -1.3 | 0.61 | -1.8 | 0.23 | 0.5 |
| 2026-01-20 | DP-23 | City of Wexcombe | -2.92 | 0.53 | 0.7172 | 0.7127 | -2.7328 | 0.6621 | -2.7 | 0.66 | -2.7 | 0.2 | 0 |
| 2026-01-20 | DP-24 | City of Yarnell | -0.59 | 0.53 | -1.671 | 0.675 | -2.791 | 0.6841 | -2.8 | 0.68 | -1 | 0.29 | -1.8 |
| 2026-01-21 | DP-01 | City of Arbuckle Grove | -6.49 | 3.2332 | 0.7904 | 0.8249 | -8.9328 | 0.5189 | -8.9 | 0.52 | -7.2 | 0.26 | -1.7 |
| 2026-01-21 | DP-02 | City of Bellmont Prairie | -3.54 | 3.2332 | -0.4895 | 0.791 | -7.2627 | 0.6098 | -7.3 | 0.61 | -4.4 | 0.24 | -2.9 |
| 2026-01-21 | DP-03 | Village of Carthwright | -4.43 | 3.2332 | 2.0847 | 0.8051 | -5.5785 | 0.5353 | -5.6 | 0.54 | -4.1 | 0.27 | -1.5 |
| 2026-01-21 | DP-04 | City of Dunning Creek | 4.07 | 3.2332 | -1.4142 | 0.743 | -0.5774 | 0.6539 | -0.6 | 0.65 | 3.6 | 0.25 | -4.2 |
| 2026-01-21 | DP-05 | City of Eastwick | 0.19 | 3.2332 | 0.1566 | 0.819 | -2.8866 | 0.5583 | -2.9 | 0.56 | -0.7 | 0.23 | -2.2 |
| 2026-01-21 | DP-06 | City of Farrow | -1 | 3.2332 | -1.7127 | 0.8371 | -5.9459 | 0.4923 | -5.9 | 0.49 | -2 | 0.24 | -3.9 |
| 2026-01-21 | DP-07 | City of Galt Junction | -12.8 | 3.2332 | 2.4439 | 0.8806 | -13.5893 | 0.4831 | -13.6 | 0.48 | -13.1 | 0.34 | -0.5 |
| 2026-01-21 | DP-08 | City of Hadleigh | -4.69 | 3.2332 | 1.4377 | 0.7825 | -6.4855 | 0.6325 | -6.5 | 0.63 | -4.7 | 0.24 | -1.8 |
| 2026-01-21 | DP-09 | City of Indian Ford | -11.47 | 3.2332 | 0.1635 | 0.6664 | -14.5397 | 0.696 | -14.5 | 0.7 | -12.2 | 0.33 | -2.3 |
| 2026-01-21 | DP-10 | City of Jessup Center | -0.33 | 3.2332 | 0.7177 | 0.7003 | -2.8455 | 0.647 | -2.8 | 0.65 | -1 | 0.23 | -1.8 |
| 2026-01-21 | DP-11 | Village of Kettering Mills | -1.09 | 3.2332 | 1.3907 | 0.7581 | -2.9325 | 0.6055 | -2.9 | 0.61 | -1.2 | 0.32 | -1.7 |
| 2026-01-21 | DP-12 | Village of Larkin Springs | -1.6 | 3.2332 | 1.1207 | 0.8297 | -3.7125 | 0.561 | -3.7 | 0.56 | -1.6 | 0.24 | -2.1 |
| 2026-01-21 | DP-13 | Village of Morland | -4.24 | 3.2332 | -0.6398 | 0.7983 | -8.113 | 0.5828 | -8.1 | 0.58 | -4.7 | 0.22 | -3.4 |
| 2026-01-21 | DP-14 | Village of New Tamworth | -10.28 | 3.2332 | 1.5687 | 0.8629 | -11.9445 | 0.4965 | -11.9 | 0.5 | -10.7 | 0.27 | -1.2 |
| 2026-01-21 | DP-15 | Village of Ordway | -9.84 | 3.2332 | -0.0001 | 0.8277 | -13.0733 | 0.4949 | -13.1 | 0.49 | -10.6 | 0.37 | -2.5 |
| 2026-01-21 | DP-16 | Village of Pell Prairie | 0.4 | 3.2332 | -1.1533 | 0.8659 | -3.9865 | 0.4826 | -4 | 0.48 | -0.1 | 0.26 | -3.9 |
| 2026-01-21 | DP-17 | Village of Quarry Bluff | 4.06 | 3.2332 | -3.0692 | 0.734 | -2.2424 | 0.6685 | -2.2 | 0.67 | 3.8 | 0.24 | -6 |
| 2026-01-21 | DP-18 | City of Rushbrook | 7.75 | 3.2332 | -2.0326 | 0.7095 | 2.4842 | 0.6246 | 2.5 | 0.62 | 6.1 | 0.46 | -3.6 |
| 2026-01-21 | DP-19 | City of Stavely | 2.74 | 3.2332 | 0.4731 | 0.6427 | -0.0201 | 0.6762 | 0 | 0.68 | 2.4 | 0.29 | -2.4 |
| 2026-01-21 | DP-20 | Village of Tillman Grove | 1.9 | 3.2332 | 1.1855 | 0.708 | -0.1477 | 0.6816 | -0.1 | 0.68 | 1.4 | 0.27 | -1.5 |
| 2026-01-21 | DP-21 | Village of Underwood Ferry | 1.51 | 3.2332 | 0.2485 | 0.7653 | -1.4747 | 0.571 | -1.5 | 0.57 | 1.2 | 0.27 | -2.7 |
| 2026-01-21 | DP-22 | Village of Vance Hollow | -3.19 | 3.2332 | 0.4441 | 0.7586 | -5.9791 | 0.6129 | -6 | 0.61 | -3.9 | 0.24 | -2.1 |
| 2026-01-21 | DP-23 | City of Wexcombe | -8.73 | 3.2332 | 0.3041 | 0.7118 | -11.6591 | 0.6639 | -11.7 | 0.66 | -9.1 | 0.2 | -2.6 |
| 2026-01-21 | DP-24 | City of Yarnell | -3.15 | 3.2332 | -0.4627 | 0.6792 | -6.8459 | 0.6863 | -6.8 | 0.69 | -4 | 0.29 | -2.8 |
| 2026-01-22 | DP-01 | City of Arbuckle Grove | -4.52 | 4.4825 | -1.2886 | 0.818 | -10.2911 | 0.5211 | -10.3 | 0.52 | -5.9 | 0.26 | -4.4 |
| 2026-01-22 | DP-02 | City of Bellmont Prairie | -2.88 | 4.4825 | -1.6929 | 0.7875 | -9.0554 | 0.6113 | -9.1 | 0.61 | -4 | 0.24 | -5.1 |
| 2026-01-22 | DP-03 | Village of Carthwright | -1.02 | 4.4825 | -1.103 | 0.802 | -6.6055 | 0.5368 | -6.6 | 0.54 | -1.6 | 0.27 | -5 |
| 2026-01-22 | DP-04 | City of Dunning Creek | 1 | 4.4825 | 0.2702 | 0.739 | -3.2123 | 0.656 | -3.2 | 0.66 | 0.6 | 0.25 | -3.8 |
| 2026-01-22 | DP-05 | City of Eastwick | 1.63 | 4.4825 | -1.8544 | 0.8161 | -4.7069 | 0.5595 | -4.7 | 0.56 | 0.3 | 0.24 | -5 |
| 2026-01-22 | DP-06 | City of Farrow | -2.98 | 4.4825 | -1.4892 | 0.8341 | -8.9517 | 0.4935 | -9 | 0.49 | -4 | 0.24 | -5 |
| 2026-01-22 | DP-07 | City of Galt Junction | -10.8 | 4.4825 | 2.4178 | 0.881 | -12.8647 | 0.4835 | -12.9 | 0.48 | -10.8 | 0.34 | -2.1 |
| 2026-01-22 | DP-08 | City of Hadleigh | -1.6 | 4.4825 | 1.3118 | 0.7786 | -4.7707 | 0.6341 | -4.8 | 0.63 | -2.1 | 0.24 | -2.7 |

… (112 more rows in the original file)

**Sheet: Charges\_by\_Line**

| Restated charge for every invoice line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate Schedule 7.2 and 7.4: AQ = B + H x (65 - T + 1.645 x S). Overrun = take - AQ, to the nearest whole Dth, never below zero. Charge = overrun x \$42.50. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Margin" = (take - AQ) / H: how many degrees colder the day would have to be for the charge to vanish (positive) or how much warmer for one to appear (negative). Close call = within half a degree. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice line | Critical Day | Point | Member | Base load B | Heat factor H | Metered take | Issued T | Issued S | Issued AQ, Dth | Issued overrun | Issued charge | Restated T | Restated S | HDD allowed | Restated AQ, Dth |
| CD26-0101 | 2026-01-20 | DP-01 | City of Arbuckle Grove | 920 | 108.6 | 8334 | -3.9 | 0.25 | 8447 | 0 | 0 | -4.2 | 0.52 | 70.0554 | 8528.02 |
| CD26-0102 | 2026-01-20 | DP-02 | City of Bellmont Prairie | 800 | 78 | 6068 | -2.1 | 0.23 | 6063 | 5 | 212.5 | -3.8 | 0.61 | 69.8034 | 6244.67 |
| CD26-0103 | 2026-01-20 | DP-03 | Village of Carthwright | 250 | 34.7 | 2692 | -2.2 | 0.27 | 2597 | 95 | 4037.5 | -2.1 | 0.53 | 67.9719 | 2608.62 |
| CD26-0104 | 2026-01-20 | DP-04 | City of Dunning Creek | 810 | 92.5 | 6695 | 2.8 | 0.24 | 6600 | 95 | 4037.5 | 1 | 0.65 | 65.0692 | 6828.91 |
| CD26-0105 | 2026-01-20 | DP-05 | City of Eastwick | 680 | 84.3 | 6319 | -0.4 | 0.23 | 6225 | 94 | 3995 | -2 | 0.56 | 67.9212 | 6405.76 |
| CD26-0106 | 2026-01-20 | DP-06 | City of Farrow | 570 | 107.8 | 7578 | -1.3 | 0.23 | 7758 | 0 | 0 | -2.5 | 0.49 | 68.306 | 7933.39 |
| CD26-0107 | 2026-01-20 | DP-07 | City of Galt Junction | 1200 | 163.2 | 12673 | -4.8 | 0.34 | 12683 | 0 | 0 | -6.1 | 0.48 | 71.8896 | 12932.4 |
| CD26-0108 | 2026-01-20 | DP-08 | City of Hadleigh | 820 | 109.1 | 8269 | -1.4 | 0.24 | 8107 | 162 | 6885 | -1.8 | 0.63 | 67.8363 | 8220.95 |
| CD26-0109 | 2026-01-20 | DP-09 | City of Indian Ford | 500 | 91.7 | 6738 | -5.5 | 0.33 | 7015 | 0 | 0 | -4.2 | 0.69 | 70.335 | 6949.72 |
| CD26-0110 | 2026-01-20 | DP-10 | City of Jessup Center | 1480 | 146.9 | 11728 | 0.4 | 0.23 | 11025 | 703 | 29877.5 | -0.9 | 0.64 | 66.9528 | 11315.4 |
| CD26-0111 | 2026-01-20 | DP-11 | Village of Kettering Mills | 630 | 61.7 | 4690 | -0.1 | 0.32 | 4679 | 11 | 467.5 | -1.3 | 0.6 | 67.287 | 4781.61 |
| CD26-0112 | 2026-01-20 | DP-12 | Village of Larkin Springs | 390 | 37.6 | 2869 | -0.6 | 0.24 | 2871 | 0 | 0 | -1.7 | 0.56 | 67.6212 | 2932.56 |
| CD26-0113 | 2026-01-20 | DP-13 | Village of Morland | 550 | 53.1 | 4124 | -1.7 | 0.22 | 4111 | 13 | 552.5 | -3 | 0.58 | 68.9541 | 4211.46 |
| CD26-0114 | 2026-01-20 | DP-14 | Village of New Tamworth | 340 | 40.1 | 3123 | -6.1 | 0.27 | 3209 | 0 | 0 | -5.6 | 0.5 | 71.4225 | 3204.04 |
| CD26-0115 | 2026-01-20 | DP-15 | Village of Ordway | 160 | 22.9 | 1725 | -5.6 | 0.37 | 1791 | 0 | 0 | -5.3 | 0.49 | 71.106 | 1788.33 |
| CD26-0116 | 2026-01-20 | DP-16 | Village of Pell Prairie | 340 | 43.8 | 3153 | -0.2 | 0.26 | 3214 | 0 | 0 | 0.5 | 0.48 | 65.2896 | 3199.68 |
| CD26-0117 | 2026-01-20 | DP-17 | Village of Quarry Bluff | 510 | 48.8 | 3589 | 0.8 | 0.22 | 3661 | 0 | 0 | -0.3 | 0.67 | 66.4022 | 3750.42 |
| CD26-0118 | 2026-01-20 | DP-18 | City of Rushbrook | 1060 | 113.8 | 7763 | 5.5 | 0.45 | 7915 | 0 | 0 | 4.3 | 0.62 | 61.7199 | 8083.72 |
| CD26-0119 | 2026-01-20 | DP-19 | City of Stavely | 1300 | 140.7 | 10346 | 0.8 | 0.29 | 10400 | 0 | 0 | 0.4 | 0.67 | 65.7022 | 10544.3 |
| CD26-0120 | 2026-01-20 | DP-20 | Village of Tillman Grove | 430 | 45.7 | 3596 | 2.5 | 0.27 | 3307 | 289 | 12282.5 | 2 | 0.68 | 64.1186 | 3360.22 |
| CD26-0121 | 2026-01-20 | DP-21 | Village of Underwood Ferry | 320 | 34.8 | 2486 | 3.5 | 0.27 | 2476 | 10 | 425 | 1.8 | 0.57 | 64.1376 | 2551.99 |
| CD26-0122 | 2026-01-20 | DP-22 | Village of Vance Hollow | 260 | 28.1 | 2081 | -1.8 | 0.23 | 2148 | 0 | 0 | -1.3 | 0.61 | 67.3034 | 2151.23 |
| CD26-0123 | 2026-01-20 | DP-23 | City of Wexcombe | 1250 | 156.9 | 11868 | -2.7 | 0.2 | 11924 | 0 | 0 | -2.7 | 0.66 | 68.7857 | 12042.5 |
| CD26-0124 | 2026-01-20 | DP-24 | City of Yarnell | 820 | 91.9 | 6959 | -1 | 0.29 | 6929 | 30 | 1275 | -2.8 | 0.68 | 68.9186 | 7153.62 |
| CD26-0201 | 2026-01-21 | DP-01 | City of Arbuckle Grove | 920 | 108.6 | 8933 | -7.2 | 0.26 | 8807 | 126 | 5355 | -8.9 | 0.52 | 74.7554 | 9038.44 |
| CD26-0202 | 2026-01-21 | DP-02 | City of Bellmont Prairie | 800 | 78 | 6240 | -4.4 | 0.24 | 6244 | 0 | 0 | -7.3 | 0.61 | 73.3034 | 6517.67 |
| CD26-0203 | 2026-01-21 | DP-03 | Village of Carthwright | 250 | 34.7 | 2786 | -4.1 | 0.27 | 2663 | 123 | 5227.5 | -5.6 | 0.54 | 71.4883 | 2730.64 |
| CD26-0204 | 2026-01-21 | DP-04 | City of Dunning Creek | 810 | 92.5 | 6798 | 3.6 | 0.25 | 6528 | 270 | 11475 | -0.6 | 0.65 | 66.6693 | 6976.91 |
| CD26-0205 | 2026-01-21 | DP-05 | City of Eastwick | 680 | 84.3 | 6388 | -0.7 | 0.23 | 6250 | 138 | 5865 | -2.9 | 0.56 | 68.8212 | 6481.63 |
| CD26-0206 | 2026-01-21 | DP-06 | City of Farrow | 570 | 107.8 | 8065 | -2 | 0.24 | 7835 | 230 | 9775 | -5.9 | 0.49 | 71.7061 | 8299.91 |
| CD26-0207 | 2026-01-21 | DP-07 | City of Galt Junction | 1200 | 163.2 | 14427 | -13.1 | 0.34 | 14037 | 390 | 16575 | -13.6 | 0.48 | 79.3896 | 14156.4 |
| CD26-0208 | 2026-01-21 | DP-08 | City of Hadleigh | 820 | 109.1 | 8590 | -4.7 | 0.24 | 8467 | 123 | 5227.5 | -6.5 | 0.63 | 72.5363 | 8733.72 |
| CD26-0209 | 2026-01-21 | DP-09 | City of Indian Ford | 500 | 91.7 | 7509 | -12.2 | 0.33 | 7629 | 0 | 0 | -14.5 | 0.7 | 80.6515 | 7895.74 |
| CD26-0210 | 2026-01-21 | DP-10 | City of Jessup Center | 1480 | 146.9 | 12069 | -1 | 0.23 | 11231 | 838 | 35615 | -2.8 | 0.65 | 68.8692 | 11596.9 |
| CD26-0211 | 2026-01-21 | DP-11 | Village of Kettering Mills | 630 | 61.7 | 4883 | -1.2 | 0.32 | 4747 | 136 | 5780 | -2.9 | 0.61 | 68.9035 | 4881.34 |
| CD26-0212 | 2026-01-21 | DP-12 | Village of Larkin Springs | 390 | 37.6 | 3003 | -1.6 | 0.24 | 2909 | 94 | 3995 | -3.7 | 0.56 | 69.6212 | 3007.76 |
| CD26-0213 | 2026-01-21 | DP-13 | Village of Morland | 550 | 53.1 | 4327 | -4.7 | 0.22 | 4270 | 57 | 2422.5 | -8.1 | 0.58 | 74.0541 | 4482.27 |
| CD26-0214 | 2026-01-21 | DP-14 | Village of New Tamworth | 340 | 40.1 | 3518 | -10.7 | 0.27 | 3393 | 125 | 5312.5 | -11.9 | 0.5 | 77.7225 | 3456.67 |
| CD26-0215 | 2026-01-21 | DP-15 | Village of Ordway | 160 | 22.9 | 1884 | -10.6 | 0.37 | 1905 | 0 | 0 | -13.1 | 0.49 | 78.906 | 1966.95 |
| CD26-0216 | 2026-01-21 | DP-16 | Village of Pell Prairie | 340 | 43.8 | 3324 | -0.1 | 0.26 | 3210 | 114 | 4845 | -4 | 0.48 | 69.7896 | 3396.78 |
| CD26-0217 | 2026-01-21 | DP-17 | Village of Quarry Bluff | 510 | 48.8 | 3756 | 3.8 | 0.24 | 3516 | 240 | 10200 | -2.2 | 0.67 | 68.3021 | 3843.14 |
| CD26-0218 | 2026-01-21 | DP-18 | City of Rushbrook | 1060 | 113.8 | 8110 | 6.1 | 0.46 | 7849 | 261 | 11092.5 | 2.5 | 0.62 | 63.5199 | 8288.56 |
| CD26-0219 | 2026-01-21 | DP-19 | City of Stavely | 1300 | 140.7 | 10491 | 2.4 | 0.29 | 10175 | 316 | 13430 | 0 | 0.68 | 66.1186 | 10602.9 |
| CD26-0220 | 2026-01-21 | DP-20 | Village of Tillman Grove | 430 | 45.7 | 3725 | 1.4 | 0.27 | 3357 | 368 | 15640 | -0.1 | 0.68 | 66.2186 | 3456.19 |
| CD26-0221 | 2026-01-21 | DP-21 | Village of Underwood Ferry | 320 | 34.8 | 2541 | 1.2 | 0.27 | 2556 | 0 | 0 | -1.5 | 0.57 | 67.4377 | 2666.83 |
| CD26-0222 | 2026-01-21 | DP-22 | Village of Vance Hollow | 260 | 28.1 | 2193 | -3.9 | 0.24 | 2207 | 0 | 0 | -6 | 0.61 | 72.0035 | 2283.3 |
| CD26-0223 | 2026-01-21 | DP-23 | City of Wexcombe | 1250 | 156.9 | 13047 | -9.1 | 0.2 | 12928 | 119 | 5057.5 | -11.7 | 0.66 | 77.7857 | 13454.6 |
| CD26-0224 | 2026-01-21 | DP-24 | City of Yarnell | 820 | 91.9 | 7216 | -4 | 0.29 | 7205 | 11 | 467.5 | -6.8 | 0.69 | 72.9351 | 7522.73 |
| CD26-0301 | 2026-01-22 | DP-01 | City of Arbuckle Grove | 920 | 108.6 | 8903 | -5.9 | 0.26 | 8666 | 237 | 10072.5 | -10.3 | 0.52 | 76.1554 | 9190.48 |
| CD26-0302 | 2026-01-22 | DP-02 | City of Bellmont Prairie | 800 | 78 | 6432 | -4 | 0.24 | 6213 | 219 | 9307.5 | -9.1 | 0.61 | 75.1034 | 6658.07 |
| CD26-0303 | 2026-01-22 | DP-03 | Village of Carthwright | 250 | 34.7 | 2850 | -1.6 | 0.27 | 2576 | 274 | 11645 | -6.6 | 0.54 | 72.4883 | 2765.34 |
| CD26-0304 | 2026-01-22 | DP-04 | City of Dunning Creek | 810 | 92.5 | 6924 | 0.6 | 0.25 | 6805 | 119 | 5057.5 | -3.2 | 0.66 | 69.2857 | 7218.93 |
| CD26-0305 | 2026-01-22 | DP-05 | City of Eastwick | 680 | 84.3 | 6638 | 0.3 | 0.24 | 6167 | 471 | 20017.5 | -4.7 | 0.56 | 70.6212 | 6633.37 |
| CD26-0306 | 2026-01-22 | DP-06 | City of Farrow | 570 | 107.8 | 8440 | -4 | 0.24 | 8051 | 389 | 16532.5 | -9 | 0.49 | 74.806 | 8634.09 |
| CD26-0307 | 2026-01-22 | DP-07 | City of Galt Junction | 1200 | 163.2 | 14636 | -10.8 | 0.34 | 13662 | 974 | 41395 | -12.9 | 0.48 | 78.6896 | 14042.1 |
| CD26-0308 | 2026-01-22 | DP-08 | City of Hadleigh | 820 | 109.1 | 8357 | -2.1 | 0.24 | 8184 | 173 | 7352.5 | -4.8 | 0.63 | 70.8363 | 8548.25 |

… (113 more rows and more columns in the original file)

**Sheet: Charges\_by\_Member**

| Restated charges by member, and what to bill |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All from Charges\_by\_Line. "To keep" is what stands after credits, with the increases not billed (Rate Schedule 7.6). |   |   |   |   |   |   |   |   |   |   |   |
| Point | Member | Issued | Restated | Difference | Credit due | Increase, not billed | To keep | January issued | January restated | Amount disputed | Disputed amount credited |
| DP-01 | City of Arbuckle Grove | 22015 | 0 | -22015 | 22015 | 0 | 0 | 22015 | 0 |   |   |
| DP-02 | City of Bellmont Prairie | 18317.5 | 0 | -18317.5 | 18317.5 | 0 | 0 | 18317.5 | 0 | 18317.5 | 18317.5 |
| DP-03 | Village of Carthwright | 26945 | 12410 | -14535 | 14535 | 0 | 12410 | 26945 | 12410 | 26945 | 14535 |
| DP-04 | City of Dunning Creek | 27412.5 | 0 | -27412.5 | 27412.5 | 0 | 0 | 27412.5 | 0 |   |   |
| DP-05 | City of Eastwick | 64940 | 13897.5 | -51042.5 | 51042.5 | 0 | 13897.5 | 43562.5 | 212.5 |   |   |
| DP-06 | City of Farrow | 37995 | 0 | -37995 | 37995 | 0 | 0 | 37995 | 0 |   |   |
| DP-07 | City of Galt Junction | 142842 | 91587.5 | -51255 | 51255 | 0 | 91587.5 | 94520 | 54357.5 |   |   |
| DP-08 | City of Hadleigh | 28942.5 | 2040 | -26902.5 | 26902.5 | 0 | 2040 | 27752.5 | 2040 | 27752.5 | 25712.5 |
| DP-09 | City of Indian Ford | 8245 | 0 | -8245 | 8245 | 0 | 0 | 3697.5 | 0 |   |   |
| DP-10 | City of Jessup Center | 93840 | 38420 | -55420 | 55420 | 0 | 38420 | 85042.5 | 37612.5 | 85042.5 | 47430 |
| DP-11 | Village of Kettering Mills | 20612.5 | 85 | -20527.5 | 20527.5 | 0 | 85 | 19465 | 85 | 19465 | 19380 |
| DP-12 | Village of Larkin Springs | 7565 | 0 | -7565 | 7565 | 0 | 0 | 6800 | 0 | 6800 | 6800 |
| DP-13 | Village of Morland | 3272.5 | 0 | -3272.5 | 3272.5 | 0 | 0 | 3272.5 | 0 |   |   |
| DP-14 | Village of New Tamworth | 28475 | 13770 | -14705 | 14705 | 0 | 13770 | 28475 | 13770 |   |   |
| DP-15 | Village of Ordway | 5652.5 | 0 | -5652.5 | 5652.5 | 0 | 0 | 5652.5 | 0 |   |   |
| DP-16 | Village of Pell Prairie | 11942.5 | 0 | -11942.5 | 11942.5 | 0 | 0 | 11942.5 | 0 | 11942.5 | 11942.5 |
| DP-17 | Village of Quarry Bluff | 35785 | 20527.5 | -15257.5 | 16830 | 1572.5 | 18955 | 16575 | 0 |   |   |
| DP-18 | City of Rushbrook | 36762.5 | 0 | -36762.5 | 36762.5 | 0 | 0 | 36762.5 | 0 | 36762.5 | 36762.5 |
| DP-19 | City of Stavely | 23630 | 0 | -23630 | 23630 | 0 | 0 | 23630 | 0 | 23630 | 23630 |
| DP-20 | Village of Tillman Grove | 89632.5 | 64302.5 | -25330 | 25330 | 0 | 64302.5 | 65280 | 42670 |   |   |
| DP-21 | Village of Underwood Ferry | 7140 | 0 | -7140 | 7140 | 0 | 0 | 7140 | 0 | 7140 | 7140 |
| DP-22 | Village of Vance Hollow | 13940 | 7055 | -6885 | 7947.5 | 1062.5 | 5992.5 | 12920 | 4972.5 |   |   |
| DP-23 | City of Wexcombe | 23630 | 0 | -23630 | 23630 | 0 | 0 | 23630 | 0 |   |   |
| DP-24 | City of Yarnell | 9392.5 | 0 | -9392.5 | 9392.5 | 0 | 0 | 9392.5 | 0 | 9392.5 | 9392.5 |
| Total |   | 788928 | 264095 | -524832 | 527468 | 2635 | 261460 | 658198 | 168130 | 273190 | 221042 |
| Day |   | Issued | Restated | Difference | Credit due | Increase, not billed | To keep |   |   |   |   |
| 2026-01-20 |   | 64047.5 | 33150 | -30897.5 | 30897.5 | 0 | 33150 |   |   |   |   |
| 2026-01-21 |   | 173358 | 48025 | -125332 | 125332 | 0 | 48025 |   |   |   |   |
| 2026-01-22 |   | 255340 | 46580 | -208760 | 208760 | 0 | 46580 |   |   |   |   |
| 2026-01-23 |   | 165452 | 40375 | -125078 | 125078 | 0 | 40375 |   |   |   |   |
| 2026-02-11 |   | 31237.5 | 23800 | -7437.5 | 7437.5 | 0 | 23800 |   |   |   |   |
| 2026-02-12 |   | 49725 | 39440 | -10285 | 11942.5 | 1657.5 | 37782.5 |   |   |   |   |
| 2026-02-13 |   | 49767.5 | 32725 | -17042.5 | 18020 | 977.5 | 31747.5 |   |   |   |   |
| Total |   | 788928 | 264095 | -524832 | 527468 | 2635 | 261460 |   |   |   |   |

… (5 more sheets in the original file: Test\_Data, Tests, Sensitivity, Close\_Calls, Stavely)
