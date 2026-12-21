# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Tamarack\_Court\_MV\_Plan.docx

[Open the file](output/Tamarack_Court_MV_Plan.docx) · Word document, 227 KB

**Tamarack Court Solar Electric and Solar Hot Water**, 2140 Larkspur Lane, Missoula, Montana

| **Item**                             | **Detail**                                                                                                         |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Grant**                            | Treasure State Clean Buildings Fund, agreement TSCBF-2026-031, Exhibit D                                           |
| **Submitted to**                     | Tamika Friedman, Program Officer, on Friday, May 22, 2026                                                          |
| **Submitted by**                     | Adam Long, Grants Manager, Ponderosa Community Homes                                                               |
| **Prepared by**                      | Jessica Ray, Energy Engineer, Ponderosa Community Homes                                                            |
| **Projected for the Reporting Year** | 65,059 kWh of solar electricity (64,862 kWh after pump energy); 77.04 MMBtu of solar heat; 973 therms of gas saved |
| **M&V cost**                         | \$10,170, which is 4.80% of the award. The limit is \$10,600.                                                      |
| **Reporting Year**                   | October 1, 2026 through September 30, 2027. Final report due November 29, 2027.                                    |
| **Attached**                         | Points list, Form EN‑14 (24 points)                                                                                |

**Response needed.** The Fund’s ten business days end on Monday, June 8, 2026 (May 25 is a federal holiday). We will order on June 9. The hot water meter takes five weeks to arrive and must be at the site by July 17, so June 12 is the last day we can order it without missing the piping work.

#### (a) Project description and measurement boundary

Tamarack Court is a three-story building of 31,400 ft², built in 1998, with forty one-bedroom apartments for residents 62 and over. The owner pays for all natural gas and for common-area (house) electricity. Residents pay for their own electricity.

Table 1. The two measures

|                     | **Solar electric**                                                                                                | **Solar hot water**                                                                                                           |
|---------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Equipment**       | 126 modules at 440 W, 55.44 kW DC, 45.0 kW AC, two inverters                                                      | Twelve flat-plate collectors, 384 ft² gross, closed glycol loop, 500 gal storage tank ST‑1                                    |
| **Orientation**     | Array A: 70 modules, 30.80 kW, azimuth 170°, tilt 18.4°. Array B: 56 modules, 24.64 kW, azimuth 260°, tilt 18.4°. | Azimuth 170°, tilt 45°                                                                                                        |
| **What it does**    | Feeds the house service through combiner panel SP‑1, under net metering                                           | Preheats cold make-up water ahead of the two existing gas water heaters, which stay as backup                                 |
| **Boundary starts** | At the plane of the modules, where irradiance is measured                                                         | At the plane of the collectors, where irradiance is measured                                                                  |
| **Boundary ends**   | At the production meter between SP‑1 and the utility AC disconnect. No building load is connected to SP‑1.        | At the domestic water inlet (TW‑1) and outlet (TW‑2) of ST‑1. The glycol loop, coil and tank losses, and pump P‑1 are inside. |
| **Outside**         | House loads, utility meter E90213386                                                                              | Water heaters, recirculation loop (its return enters after TW‑2), fixtures                                                    |

(picture: Two schematics. Solar electric: arrays A and B, inverters, combiner SP-1 and production meter are inside the boundary; AC disconnect and house service are outside. Solar hot water: collectors, pump, tank ST-1, flow meter FS-1 and wells TW-1 and TW-2 are inside; water heaters, apartments and recirculation are outside.)

Figure 1. Measurement boundaries and logged points. The outdoor air sensor is not shown. Drawings G-101, M-601 and E-601 give locations.

The space heating boilers are outside both boundaries. They will be replaced under a separate contract from September 21 to October 9, 2026.

#### (b) IPMVP option for each measure

Table 2. Options selected

| **Measure**         | **Option**                                     | **Reason**                                                                                                                                                                                                                                                           |
|---------------------|------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Solar electric**  | B, retrofit isolation, all parameters measured | All PV output passes one point with no load on it, so one revenue-class meter measures the whole result. Nothing has to be estimated.                                                                                                                                |
| **Solar hot water** | B, retrofit isolation, all parameters measured | Delivered heat is measured continuously in the domestic water. Output depends on the draw, which changes with the residents, so a short-term or assumed draw (Option A) would not be reliable. The heater efficiency is the tested value that D‑5(1) holds constant. |

##### Why Option C, whole-building billing analysis, was not used

- **Gas: the boiler replacement.** One gas meter serves the space heating boilers and the water heaters together. The new boilers start up at the same time as the Reporting Year. Their supplier estimates a saving of about 1,900 therms a year, twice the 973 therms projected from solar hot water. A bill comparison would show the two together and could not separate them.

- **Gas: the share is small.** The projected saving is 973 ÷ 16,347 = 6.0% of last year’s gas use. The bills themselves follow the weather closely (a straight-line fit to heating degree days has a standard error of about 20 therms per bill), so noise in the bills is not the reason. The boiler change is.

- **Electricity: net metering.** The house meter will record only the net of use and production. Projected PV output is 65,059 ÷ 93,760 = 69% of last year’s house use, and in summer it will exceed house use. A change in building load would look like a change in PV output.

Option D, calibrated simulation, was not needed because the output of both measures can be metered directly.

#### (c) Baseline conditions

##### Energy use

Table 3. Metered use before the project (NorthWestern Energy bills)

| **Billing year**               | **Days** | **Gas, therms** | **Heating degree days, base 65 °F** | **House electricity, kWh** |
|--------------------------------|----------|-----------------|-------------------------------------|----------------------------|
| April 3, 2024 to April 2, 2025 | 364      | 16,600          | 7,338                               | 93,730                     |
| April 2, 2025 to April 2, 2026 | 365      | 16,347          | 7,286                               | 93,760                     |

The January 2025 gas reading was estimated and the February 2025 bill corrected it, so the year’s total is right. A fit to the 24 months, with those two bills combined, gives 9.26 therms per day that do not depend on weather, plus 1.79 therms per heating degree day. The first part, about 3,380 therms a year, covers make-up water heating, recirculation and standby losses. The baseline for solar electricity is zero: there is no generation on site now.

##### Hot water draw

A clamp-on meter logged the cold make-up line at one-minute intervals from February 23 to March 22, 2026 (28 days, 39 of 40 apartments occupied). The average draw was **940 gal/day**. The low day was 806, the high day 1,093, and the highest one-minute flow 16.8 gpm. The design model uses 940 gal/day every day, or 343,100 gal a year.

Table 4. Flow while water was running

| **Flow, gpm**      | **0.2 to 0.5** | **0.5 to 1.0** | **1.0 to 2.5** | **2.5 to 8** | **8 to 16.8** |
|--------------------|----------------|----------------|----------------|--------------|---------------|
| Share of volume, % | 6              | 13             | 31             | 35           | 15            |

##### Existing water heating plant

There are two gas storage water heaters, both set at 125 °F. Garden City Mechanical ran combustion tests on March 12, 2026: WH-1, 199,000 Btu/h input, 78.6%; WH-2, 199,000 Btu/h input, 79.8%. The input-weighted average required by D-5(1) is:

> *η* = (199,000 × 78.6% + 199,000 × 79.8%) ÷ (199,000 + 199,000) = 79.2% (Eq. 1)

This value is held constant for the Reporting Year. At 940 gal/day the model puts the water heating load at 214.30 MMBtu a year, or 214,300,000 ÷ 0.792 ÷ 100,000 = 2,706 therms.

#### (d) Measurement points

Line numbers are from Clearwater Controls & Metering quote Q-26-0417, May 4, 2026. The attached points list gives every logged value with its tag, range and alarm.

Table 5. Each D-3 requirement and how it is met

| **Quantity**                  | **D‑3 requires**                                                                         | **Instrument (quote line, quantity)**                                          | **Rated accuracy**                                        | **Location**                                              |
|-------------------------------|------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|-----------------------------------------------------------|-----------------------------------------------------------|
| **PV energy production**      | AC output, all inverters, ahead of any load; C12.20 class 0.5 or better; matching CTs    | Three-phase meter (A1, 1) with one set of three 200 A solid-core CTs (A4, 1)   | C12.20 class 0.5; CTs C57.13 class 0.3                    | Between SP‑1 and the AC disconnect, E‑601                 |
| **Inverter output**           | Each inverter; no accuracy limit                                                         | INV‑1 and INV‑2 own registers, SunSpec Modbus                                  | None required                                             | Mechanical room, E‑601                                    |
| **Plane-of-array irradiance** | One sensor per distinct plane; ±3% of reading                                            | Silicon reference cell (B1, 3)                                                 | ±2.5% of reading                                          | Array A, Array B and collector rack, each in plane, G‑101 |
| **PV module temperature**     | One per PV plane, back of module; ±1.0 °C                                                | Pt1000 adhesive sensor (B4, 2)                                                 | ±0.5 °C                                                   | Interior module of Array A and of Array B, G‑101          |
| **Outdoor air temperature**   | One, shaded; ±1.0 °C                                                                     | Pt1000 in radiation shield (B5, 1)                                             | ±0.4 °C                                                   | North face of connector at roof level, G‑101              |
| **Delivered solar heat**      | In the domestic water across ST‑1; ±5% combined; range covers the draws; NSF/ANSI/CAN 61 | Ultrasonic thermal energy meter, 1-1/4 in., NSF 61, matched Pt500 pair (C1, 1) | Flow ±2.0%, 0.15 to 26 gpm; pair ±0.18 °F; combined ±2.1% | FS‑1 (flow), TW‑1 (cold in), TW‑2 (preheated out), M‑601  |
| **Solar pump energy**         | ±2% of reading                                                                           | Single-phase meter (A5, 1)                                                     | ±1.0%                                                     | HP‑1 circuit 14, E‑601                                    |
| **Interval and clock**        | 15 minutes or less; Mountain Standard Time all year                                      | Logger and gateway with network time (D1, 1)                                   | 1-minute scan, 15-minute log                              | Monitoring enclosure beside INV‑2 (D2, 1)                 |

**Three irradiance sensors are needed because there are three planes.** The collectors face the same way as Array A (170°) but are tilted 45° instead of 18.4°. The CTs are rated 200 A for a full-load current of 125 A per phase. Meter and CTs together are good to √(0.5² + 0.3²) = ±0.58%.

##### Uncertainty of delivered solar heat

The projected annual mean temperature rise comes from the model’s delivered heat and draw:

> Δ*T* = 77,040,000 Btu ÷ (343,100 gal × 8.33 lb per gal × 1.0 Btu per lb-°F) = 26.96 °F (Eq. 2)
>
> *U* = √\[ *U*_(flow)² + (*U*_(ΔT) ÷ Δ*T*)² \] = √\[ (2.0%)² + (0.18 ÷ 26.96)² \] = √\[ (2.0%)² + (0.67%)² \] = ±2.1% (Eq. 3)

This is within the ±5% limit. It also holds in the weakest month: in December the mean rise is 6.67 °F, the temperature term is 2.7% and the total is ±3.4%.

Table 6. The three thermal meters quoted, tested the same way

| **Line**          | **Temperature-difference error**        | **Combined** | **Flow range and share of volume below it** | **Result**                                                                                   |
|-------------------|-----------------------------------------|--------------|---------------------------------------------|----------------------------------------------------------------------------------------------|
| **C1 ultrasonic** | 0.18 °F (matched pair) = 0.67%          | ±2.1%        | 0.15 to 26 gpm; none                        | **Selected.** Fits the 1-1/4 in. spool, needs no straight pipe, arrives in 5 weeks.          |
| **C2 turbine**    | ±1.0 °F each: √2 × 1.0 = 1.41 °F = 5.2% | ±5.6%        | 1.0 to 40 gpm; 19%                          | Fails ±5% and the range. Needs 15 diameters (about 19 in.) of straight pipe; FS‑1 has 14 in. |
| **C3 magnetic**   | 0.25 °F (matched pair) = 0.93%          | ±1.1%        | 2.5 to 200 gpm; 50%                         | Fails the range. 2 in. flanged body does not fit; 8 weeks is too late for the piping.        |

**Other lines not used.** A2 (class 0.2) is more accurate than required and would bring the total to \$10,915, over the limit. A3 is not C12.20. B2 is ±5%. B3 takes six weeks and would miss the roof work of July 6 to 10. The solar controller’s own sensors (±2 °F) are logged for fault finding only and are never used for delivered heat.

#### (e) Expected output for each month of the Reporting Year

These are the projected outcomes named in D-1, from the design model run of March 6, 2026 (typical-year weather, 940 gal/day). Typical snow loss is already taken out of the PV figures.

Table 7. Expected monthly output

| **Month**          | **Array A, kWh** | **Array B, kWh** | **PV total, kWh** | **Pump P‑1, kWh** | **Net electric, kWh** | **Solar heat delivered, MMBtu** | **Gas saved, therms** |
|--------------------|------------------|------------------|-------------------|-------------------|-----------------------|---------------------------------|-----------------------|
| Oct 2026           | 2,610            | 1,575            | 4,185             | 15                | 4,170                 | 5.79                            | 73.1                  |
| Nov 2026           | 1,419            | 808              | 2,227             | 10                | 2,217                 | 2.65                            | 33.5                  |
| Dec 2026           | 941              | 535              | 1,476             | 8                 | 1,468                 | 1.62                            | 20.5                  |
| Jan 2027           | 1,155            | 650              | 1,805             | 10                | 1,795                 | 2.35                            | 29.7                  |
| Feb 2027           | 1,830            | 1,085            | 2,915             | 13                | 2,902                 | 4.03                            | 50.9                  |
| Mar 2027           | 3,197            | 2,041            | 5,238             | 17                | 5,221                 | 6.46                            | 81.6                  |
| Apr 2027           | 3,936            | 2,721            | 6,657             | 19                | 6,638                 | 7.29                            | 92.0                  |
| May 2027           | 4,616            | 3,365            | 7,981             | 20                | 7,961                 | 8.41                            | 106.2                 |
| Jun 2027           | 4,778            | 3,564            | 8,342             | 21                | 8,321                 | 8.73                            | 110.2                 |
| Jul 2027           | 5,497            | 4,071            | 9,568             | 23                | 9,545                 | 10.68                           | 134.8                 |
| Aug 2027           | 4,916            | 3,448            | 8,364             | 22                | 8,342                 | 10.27                           | 129.7                 |
| Sep 2027           | 3,816            | 2,485            | 6,301             | 19                | 6,282                 | 8.76                            | 110.6                 |
| **Reporting Year** | **38,711**       | **26,348**       | **65,059**        | **197**           | **64,862**            | **77.04**                       | **972.7**             |

Net electric is PV production less pump energy (Eq. 11). Gas saved for the year (Eq. 10) is 77,040,000 ÷ 0.792 ÷ 100,000 = 972.7 therms. The monthly therms add to 972.8 because of rounding.

Table 8. Model conditions behind Table 7, used for the adjustments in (f)

| **Month** | **Array A irradiation, kWh/m²** | **Array A module temp., °C** | **Array B irradiation, kWh/m²** | **Array B module temp., °C** | **Snow loss, %** | **Collector irradiation, kWh/m²** | **Make-up draw, gal** | **Cold water, °F** |
|-----------|---------------------------------|------------------------------|---------------------------------|------------------------------|------------------|-----------------------------------|-----------------------|--------------------|
| Oct 2026  | 99.8                            | 21                           | 75.3                            | 19                           | 0.5              | 125.2                             | 29,140                | 52                 |
| Nov 2026  | 55.2                            | 9                            | 39.3                            | 7                            | 6                | 72.6                              | 28,200                | 50                 |
| Dec 2026  | 42.2                            | 3                            | 30.1                            | 2                            | 20               | 55.5                              | 29,140                | 48                 |
| Jan 2027  | 53.3                            | 4                            | 37.5                            | 2                            | 22               | 71.6                              | 29,140                | 47                 |
| Feb 2027  | 77.8                            | 9                            | 57.7                            | 7                            | 14               | 100.2                             | 26,320                | 46                 |
| Mar 2027  | 124.6                           | 16                           | 99.5                            | 14                           | 4                | 143.5                             | 29,140                | 46                 |
| Apr 2027  | 151.5                           | 23                           | 131.4                           | 22                           | 0.5              | 153.6                             | 28,200                | 48                 |
| May 2027  | 181.7                           | 31                           | 166.2                           | 30                           | 0                | 168.6                             | 29,140                | 50                 |
| Jun 2027  | 191.4                           | 36                           | 179.1                           | 35                           | 0                | 170.7                             | 28,200                | 52                 |
| Jul 2027  | 226.6                           | 44                           | 210.5                           | 43                           | 0                | 208.9                             | 29,140                | 53                 |
| Aug 2027  | 201.2                           | 42                           | 177.0                           | 41                           | 0                | 200.9                             | 29,140                | 54                 |
| Sep 2027  | 151.8                           | 34                           | 123.6                           | 32                           | 0                | 171.3                             | 28,200                | 54                 |

#### (f) Calculation methods

All calculations are by calendar month. “Model” values are those in Tables 7 and 8. Interval values are 15-minute averages.

##### Irradiation and module temperature

For each plane, irradiation H in kWh/m² is the sum of average irradiance G (W/m²) over all intervals. Module temperature is weighted by irradiance, as it is in the model:

> *H* = Σ_(i) ( *G*_(i) × 0.25 h ÷ 1,000 ) (Eq. 4)
>
> *T*_(mod) = Σ_(i) ( *G*_(i) × *T*_(i) ) ÷ Σ_(i) *G*_(i) (Eq. 5)

##### Solar electric: adjusted expected output

> *E*_(adj) = Σ_(A,B) { *E*_(model) × (*H*_(meas) ÷ *H*_(model)) × \[1 − 0.0034 (*T*_(meas) − 25)\] ÷ \[1 − 0.0034 (*T*_(model) − 25)\] } (Eq. 6)

Each array is adjusted with its own sensors, then the two are added. The coefficient is the module’s −0.34% per °C. This form suits the model: DC rating × irradiation × temperature term × (1 − snow loss), times one constant per array (0.842 for A, 0.836 for B), reproduces all 24 monthly model values within 0.1%. Modeled snow loss stays in the expected output and is not adjusted to actual snow.

**Example (made-up readings).** October: Array A, 106.3 kWh/m² and 24 °C; Array B, 79.1 kWh/m² and 22 °C.

Array A: 2,610 × (106.3 ÷ 99.8) × (1.0034 ÷ 1.0136) = 2,752 kWh. Array B: 1,575 × (79.1 ÷ 75.3) × (1.0102 ÷ 1.0204) = 1,638 kWh. Adjusted expected output is 4,390 kWh. If the meter reads 4,180 kWh, the index is 4,180 ÷ 4,390 = 0.95.

##### Solar hot water: delivered heat

> *Q* = 8.33 × 1.0 × Σ_(j) \[ *V*_(j) × (*T*_(out,j) − *T*_(in,j)) \] (Eq. 7)

The sum runs over every draw. V is gallons through FS-1, and T is in °F at TW-2 (out) and TW-1 (in). The meter makes this sum itself as water flows and keeps it in its heat register. The register is the record we report, because 15-minute average temperatures include time when no water is moving. Meters of this type use the actual properties of water, about 8.34 Btu/gal-°F at 50 °F. We multiply the register by 8.33 and divide by the meter’s own value, so that reported heat follows D-5(2). The correction is about 0.1%. Each month we also work out Eq. 7 from the logged volumes and temperatures as a check.

##### Solar hot water: adjusted expected output

> *Q*_(adj) = *Q*_(model) × (*H*_(C,meas) ÷ *H*_(C,model)) × *f*(*v*) (Eq. 8)

H with subscript C is irradiation in the collector plane. The draw v is the month’s metered gallons divided by its days. The factor f(v) comes from the model’s full-year runs at five draws, each divided by the result at 940 gal/day:

Table 9. Draw factor f(v)

| **Make-up draw v, gal/day** | **700** | **820** | **940** | **1,060** | **1,180** |
|-----------------------------|---------|---------|---------|-----------|-----------|
| Delivered heat, MMBtu/yr    | 66.88   | 72.43   | 77.04   | 80.71     | 83.64     |
| f(v)                        | 0.868   | 0.940   | 1.000   | 1.048     | 1.086     |

Between columns we interpolate on a straight line. Beyond the table we extend the nearest segment and say so in the report. Heat does not rise in step with draw: 26% less water gives only 13% less heat, because the tank runs warmer. A simple ratio of gallons would be wrong.

Two limits are accepted to keep the form simple. The factor is an annual figure applied to each month. And collectors lose more ground in dull weather than a straight ratio shows, so the index will read a little low in a dull month and a little high in a bright one.

**Example (made-up readings).** March: 130.0 kWh/m² and 860 gal/day. f(860) = 0.940 + (40 ÷ 120) × 0.060 = 0.960. Adjusted expected heat is 6.46 × (130.0 ÷ 143.5) × 0.960 = 5.62 MMBtu. If 5.20 MMBtu is measured, the index is 0.93 and gas saved is 5,200,000 ÷ 0.792 ÷ 100,000 = 65.7 therms.

##### Index, gas saved and net electric output

> *PI*_(PV) = *E*_(PV,meas) ÷ *E*_(adj) *PI*_(SHW) = *Q*_(meas) ÷ *Q*_(adj) (Eq. 9)
>
> Therms saved = *Q*_(meas) (Btu) ÷ 0.792 ÷ 100,000 (Eq. 10)
>
> *E*_(net) = *E*_(PV,meas) − *E*_(pump) (Eq. 11)

Measured output and savings are always reported as metered. Only expected output is adjusted. The instruments put the PV index within about ±2.6% (meter 0.58%, irradiance 2.5%, module temperature 0.2%). The solar hot water index is within about ±3.3% (heat 2.1%, irradiance 2.5%), or ±4.2% in December. Both are well inside the 10% and 15% margins in D-7.

#### (g) Data collection, validation and missing data

##### Collection

The logger scans each point every minute and records it every 15 minutes, in Mountain Standard Time all year, with time set from the network. Data go to the host by cellular modem. If the link fails, the logger holds 90 days on board, and a battery carries it for four hours. Jessica Ray exports the data as CSV each Monday. Raw files are never changed. Flags and filled values go in a separate working file, and both are kept until November 29, 2032.

##### Acceptance test

Every point is checked against an independent reading before the 14-day run starts. PV points cannot be checked until the utility gives permission to operate on August 27, so those checks follow on August 28.

Table 10. Independent readings

| **Points**                                  | **Independent reading**                                                                               | **Agree within**       | **Date (2026)** | **By**          |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------|------------------------|-----------------|-----------------|
| Module temperature, before modules close in | Contact thermometer on the back of the module as it is set                                            | ±1.5 °C                | July 13 to 24   | Nicholas Valdez |
| Irradiance (3)                              | Handheld reference sensor held in the same plane                                                      | ±5%                    | August 20 to 21 | Miguel Simmons  |
| Outdoor air; module temperature at logger   | Handheld thermometer in shade; sensor resistance at the terminals, converted to °C                    | ±1.0 °C                | August 20 to 21 | Miguel Simmons  |
| TW‑1, TW‑2                                  | Both probes in one water bath with a reference thermometer                                            | Pair 0.2 °F; each 1 °F | August 20 to 21 | Miguel Simmons  |
| Volume, flow, heat                          | Clamp-on flow meter for one hour; heat worked out by Eq. 7                                            | ±5%                    | August 20 to 21 | Miguel Simmons  |
| Pump energy and power                       | Reference wattmeter at the pump’s 87 W load                                                           | ±3%                    | August 20 to 21 | Miguel Simmons  |
| Solar controller (3)                        | Controller display                                                                                    | ±1 °F                  | August 20 to 21 | Miguel Simmons  |
| PV meter (2)                                | Clamp-on power meter at the CT enclosure, opened by a qualified electrician; sum of the two inverters | ±3%                    | August 28       | Jessica Ray     |
| Inverters (6)                               | Inverter display; fault status seen to change when the AC disconnect is opened                        | Same value             | August 28       | Jessica Ray     |

The run is August 29 through September 11: 14 × 96 = 1,344 intervals for each point, of which at least 1,318 (98%) must be recorded.

##### Validation

These checks are made every Monday, so that any job for Kenneth Morris is ready for his Tuesday visit.

- **Completeness** for each point and month (Eq. 12). For PV and irradiance points only intervals between sunrise and sunset count.

> Completeness = intervals recorded ÷ intervals in the month ≥ 95% (Eq. 12)

- **Range and stuck values.** Each reading is inside the range on the points list, and no sensor holds one value for six hours in daylight.

- **Registers.** Cumulative registers never fall. The two inverters add to within 3% of the production meter.

- **Sensor against sensor.** On clear days the three irradiance sensors keep their usual ratio. Before dawn, both module sensors are within 3 °C of outdoor air when there is no snow.

- **Heat.** The register and Eq. 7 agree within 5% for the month.

Table 11. Treatment of missing data

| **Gap**                                                  | **Treatment**                                                                                                       |
|----------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| 2 hours or less                                          | Straight-line interpolation. Flag “filled.”                                                                         |
| Over 2 hours: PV, pump energy, water volume, heat        | Difference in the meter’s cumulative register across the gap. Flag “register.” The month’s total is not affected.   |
| Over 2 hours: irradiance                                 | Another plane’s sensor × the ratio of the two planes’ model irradiation for that month (Table 8). Flag “estimated.” |
| Over 2 hours: module temperature                         | The other array’s sensor + the difference between the two in the model for that month. Flag “estimated.”            |
| Over 2 hours: water temperatures, outdoor air, inverters | Left blank. No reported result depends on them.                                                                     |

Filled and estimated values are held to 5% of intervals in any month. A month that misses 95% completeness or passes 5% filled is named in the report with the cause and the repair.

##### Snow

Snow is flagged and never removed from measured production. Jessica Ray sets the flags, using the rules below, the airport’s daily snowfall record and what Kenneth Morris sees from the ground on Tuesdays and Fridays.

- **Array or collector snow:** outdoor air is 2 °C or colder, there is no fault, and output is under half of adjusted expected for the day.

- **Sensor snow:** outdoor air is 2 °C or colder and, between 11:00 and 15:00, a sensor reads under half of what another plane’s sensor and the Table 8 ratio predict. The 45° collector sensor should clear first. In January it stands in for Array A at 53.3 ÷ 71.6 = 0.744 of its reading.

- **Effect on the index:** a covered sensor reads low, which lowers expected output and hides a shortfall. Covered readings are therefore replaced by the estimate above, inside the 5% limit. If snow needs more than 5%, the rest stay as recorded, the index is worked out both with and without the extra replacements, and **the lower one is used for D-7**.

#### (h) Performance evaluation, alarms and corrective action

##### Monthly evaluation

By the tenth of each month Jessica Ray works out both indexes for the month before.

Table 12. What happens when an index is low

| **Result**                                                             | **Action**                                                                                                       | **By**                              |
|------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| PV index below 0.90, or solar hot water index below 0.85, in one month | Find the cause and explain it in the next quarterly report (in the final report for July through September 2027) | Jessica Ray                         |
| The same measure below its limit two months running                    | Corrective action plan to the Fund within 15 business days after the second month ends (Table 13)                | Jessica Ray writes; Adam Long sends |

Table 13. Corrective action plan due dates, if one is needed

| **Two months**     | **Due**      | **Two months** | **Due**      | **Two months** | **Due**      |
|--------------------|--------------|----------------|--------------|----------------|--------------|
| Oct, Nov 2026      | Dec 21, 2026 | Feb, Mar 2027  | Apr 21, 2027 | Jun, Jul 2027  | Aug 20, 2027 |
| Nov, Dec 2026      | Jan 25, 2027 | Mar, Apr 2027  | May 21, 2027 | Jul, Aug 2027  | Sep 22, 2027 |
| Dec 2026, Jan 2027 | Feb 22, 2027 | Apr, May 2027  | Jun 22, 2027 | Aug, Sep 2027  | Oct 22, 2027 |
| Jan, Feb 2027      | Mar 19, 2027 | May, Jun 2027  | Jul 22, 2027 |                |              |

**Snow months.** A hard winter can put the PV index below 0.90 with nothing broken. If January’s snow loss were 40% instead of the modeled 22%, the index would be 0.60 ÷ 0.78 = 0.77. We will still explain it, and still send a corrective action plan if it happens two months running. To show whether the equipment is sound, the report will add a second index for the snow-free intervals only, with the model’s snow loss taken out of expected output. That second index is for information and does not replace the D-7 index.

##### Alarms

Alarms go by text to Kenneth Morris, with a copy to Jessica Ray. Each one means something he can check in the mechanical room. None is set on PV output, irradiance or solar heat, because snow, cloud and night would trip them.

Table 14. Alarm limits

| **Alarm**                          | **Limit and delay**                 | **What it means**                                                                        | **First action by Kenneth Morris**                                                                                                      | **When**         |
|------------------------------------|-------------------------------------|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|------------------|
| 1\. Inverter fault (each inverter) | Fault status = 1 for 120 min        | Inverter has stopped on a fault. Night, standby and snow read 0.                         | Note the code. Check the SP‑1 breaker and AC disconnect. Restart once.                                                                  | Next visit       |
| 2\. Collector outlet S1 high       | Above 200 °F for 60 min             | Strong sun on clear collectors and no flow                                               | If tank top S3 is 155 °F or more, the tank is full and nothing is broken. If not, check P‑1, HP‑1 circuit 14, valves and loop pressure. | Next working day |
| 3\. Tank top S3 high               | Above 165 °F for 30 min             | The 160 °F limit has not stopped the pump                                                | Switch off circuit 14. Check the relief valve. Call Jessica Ray.                                                                        | Same day         |
| 4\. Pump P‑1 does not stop         | Above 40 W for 16 h without a break | Pump runs at night and cools the tank. In the model’s busiest month it runs 8.5 h a day. | Check that the controller is in automatic. Compare S1 and S2.                                                                           | Next visit       |
| 5\. No make-up flow                | Below 0.15 gpm for 12 h             | Bypass V‑3 open, V‑2 or V‑4 shut, or meter fault. The lowest day surveyed was 806 gal.   | Check the three valves and the meter display.                                                                                           | Next visit       |

He is on site Tuesdays and Fridays. No alarm calls for work on the roof, and no one goes on the roof to clear modules, collectors or sensors when there is snow or ice.

##### Slow losses

Faults that do not trip an alarm are caught in the Monday check. For a week with no snow flags, Jessica Ray opens a job for Kenneth Morris if either array’s index is below 0.85 or the solar hot water index is below 0.80. One dead string costs Array A 20% and Array B 25%, so the first limit finds it within a week. She does the same if an inverter or the logger stops reporting, or if P-1 does not run while the collector sensor is above 600 W/m² for an hour and S3 is below 155 °F.

#### (i) Schedule and responsible persons

The monitoring work fits the contractor’s construction schedule, revision 2 (data date May 6, 2026), without changing it. Activity numbers are from that schedule.

Table 15. Activities from plan approval to the final report

| **No.** | **Activity**                                                                                              | **Date**                                       | **Responsible** |
|---------|-----------------------------------------------------------------------------------------------------------|------------------------------------------------|-----------------|
| 1       | Plan sent to the Fund                                                                                     | Fri, May 22, 2026                              | Adam Long       |
| 2       | Fund’s written response (last of 10 business days)                                                        | Mon, June 8, 2026                              | Tamika Friedman |

… (the rest is in the original file)

## Tamarack\_Court\_Points\_List\_EN-14.xlsx

[Open the file](output/Tamarack_Court_Points_List_EN-14.xlsx) · Excel workbook, 13 KB

**Sheet: Points**

| Monitoring points list |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Form EN-14, rev. C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Property |   | Tamarack Court, 2140 Larkspur Lane, Missoula, Montana (TC) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| System(s) |   | Solar electric (PV), solar hot water (SHW), weather (WX) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Prepared by / date |   | Jessica Ray, Energy Engineer / May 19, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contractor / quote no. |   | Clearwater Controls &amp; Metering / Q-26-0417, May 4, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tag | Description | Device | Quote line | Signal | Register or terminal (by contractor) | Units | Expected range | Accuracy | Log interval, min | Log as | Location and drawing reference | Low alarm | High alarm | Alarm delay |
| 1 | TC-PV-E-01 | PV production, all inverters combined, cumulative register | 3-phase meter with three 200 A solid-core CTs | A1, A4 | Modbus RTU (RS-485) |   | kWh | Rises 0 to 400 per day | C12.20 class 0.5; CTs class 0.3 | 15 | Last value | Enclosure between SP-1 and utility AC disconnect, mechanical room, north wall, E-601 |   |   |   |
| 2 | TC-PV-P-01 | PV AC power, all inverters combined | Same meter as TC-PV-E-01 | A1, A4 | Modbus RTU (RS-485) |   | kW | 0 to 45 | C12.20 class 0.5; CTs class 0.3 | 15 | Average | Enclosure between SP-1 and utility AC disconnect, mechanical room, north wall, E-601 |   |   |   |
| 3 | TC-PV-E-02 | INV-1 (Array A) energy, cumulative | INV-1, SunSpec | n/a | Modbus RTU (RS-485) |   | kWh | Rises 0 to 220 per day | None required | 15 | Last value | INV-1, mechanical room, north wall, E-601 |   |   |   |
| 4 | TC-PV-E-03 | INV-2 (Array B) energy, cumulative | INV-2, SunSpec | n/a | Modbus RTU (RS-485) |   | kWh | Rises 0 to 180 per day | None required | 15 | Last value | INV-2, mechanical room, north wall, E-601 |   |   |   |
| 5 | TC-PV-P-02 | INV-1 (Array A) AC power | INV-1, SunSpec | n/a | Modbus RTU (RS-485) |   | kW | 0 to 25 | None required | 15 | Average | INV-1, mechanical room, north wall, E-601 |   |   |   |
| 6 | TC-PV-P-03 | INV-2 (Array B) AC power | INV-2, SunSpec | n/a | Modbus RTU (RS-485) |   | kW | 0 to 20 | None required | 15 | Average | INV-2, mechanical room, north wall, E-601 |   |   |   |
| 7 | TC-PV-S-01 | INV-1 fault status. 1 = fault. 0 = everything else, including night, standby and low sun | INV-1, SunSpec | n/a | Modbus RTU (RS-485) |   | 0 or 1 | 0 | n/a | 15 | Change of state | INV-1, mechanical room, north wall, E-601 |   | 1 | 120 min |
| 8 | TC-PV-S-02 | INV-2 fault status. 1 = fault. 0 = everything else, including night, standby and low sun | INV-2, SunSpec | n/a | Modbus RTU (RS-485) |   | 0 or 1 | 0 | n/a | 15 | Change of state | INV-2, mechanical room, north wall, E-601 |   | 1 | 120 min |
| 9 | TC-PV-G-01 | Plane-of-array irradiance, Array A (170° azimuth, 18.4° tilt) | Silicon reference cell | B1 | Modbus RTU (RS-485) |   | W/m2 | 0 to 1,300 | +/-2.5% of reading | 15 | Average | On Array A rail, connector end, in the plane of the modules, G-101 |   |   |   |
| 10 | TC-PV-G-02 | Plane-of-array irradiance, Array B (260° azimuth, 18.4° tilt) | Silicon reference cell | B1 | Modbus RTU (RS-485) |   | W/m2 | 0 to 1,300 | +/-2.5% of reading | 15 | Average | On Array B rail, connector end, in the plane of the modules, G-101 |   |   |   |
| 11 | TC-PV-T-01 | Module temperature, Array A | Back-of-module sensor, adhesive | B4 | RTD, Pt1000 |   | C | -35 to 80 | +/-0.5 C | 15 | Average | Back of an interior module near the connector end, Array A, G-101 |   |   |   |
| 12 | TC-PV-T-02 | Module temperature, Array B | Back-of-module sensor, adhesive | B4 | RTD, Pt1000 |   | C | -35 to 80 | +/-0.5 C | 15 | Average | Back of an interior module near the connector end, Array B, G-101 |   |   |   |
| 13 | TC-SHW-G-01 | Plane-of-collector irradiance (170° azimuth, 45° tilt) | Silicon reference cell | B1 | Modbus RTU (RS-485) |   | W/m2 | 0 to 1,300 | +/-2.5% of reading | 15 | Average | On collector rack, south row, top edge, in the plane of the collectors, connector roof, G-101 |   |   |   |
| 14 | TC-SHW-V-01 | Make-up water volume through ST-1, cumulative register | Ultrasonic thermal energy meter, 1-1/4 in. | C1 | Modbus RTU (RS-485) |   | gal | Rises 700 to 1,200 per day | +/-2.0% | 15 | Last value | Spool FS-1, cold inlet to ST-1, mechanical room, M-601 |   |   |   |
| 15 | TC-SHW-F-01 | Make-up water flow rate | Same meter as TC-SHW-V-01 | C1 | Modbus RTU (RS-485) |   | gpm | 0 to 17 | +/-2.0%, 0.15 to 26 gpm | 15 | Average | Spool FS-1, cold inlet to ST-1, mechanical room, M-601 | 0.15 |   | 12 h |
| 16 | TC-SHW-T-01 | Cold water temperature into ST-1 | Pt500 probe, matched pair | C1 | Modbus RTU (RS-485) |   | F | 40 to 85 | Pair difference +/-0.18 F | 15 | Average | Well TW-1, downstream of FS-1, mechanical room, M-601 |   |   |   |
| 17 | TC-SHW-T-02 | Preheated water temperature out of ST-1 | Pt500 probe, matched pair | C1 | Modbus RTU (RS-485) |   | F | 40 to 160 | Pair difference +/-0.18 F | 15 | Average | Well TW-2, ahead of V-4 and the recirculation tee, mechanical room, M-601 |   |   |   |
| 18 | TC-SHW-Q-01 | Delivered solar heat, cumulative register | Same meter as TC-SHW-V-01 | C1 | Modbus RTU (RS-485) |   | kBtu | Rises 0 to 500 per day | +/-2.1% at 27.0 F rise | 15 | Last value | Meter calculator beside FS-1, mechanical room, M-601 |   |   |   |
| 19 | TC-SHW-E-01 | Solar pump P-1 energy, cumulative register | 1-phase meter, 15 A direct connect | A5 | Modbus RTU (RS-485) |   | kWh | Rises 0 to 1.2 per day | +/-1.0% | 15 | Last value | In HP-1 circuit 14, beside the monitoring enclosure, E-601, M-601 |   |   |   |
| 20 | TC-SHW-P-01 | Solar pump P-1 power | Same meter as TC-SHW-E-01 | A5 | Modbus RTU (RS-485) |   | W | 0 or about 87 | +/-1.0% | 15 | Average | In HP-1 circuit 14, beside the monitoring enclosure, E-601, M-601 |   | 40 | 16 h |
| 21 | TC-SHW-T-03 | Collector outlet temperature, S1. Control sensor, not used for heat | Solar controller (by contractor) | n/a | Modbus RTU (RS-485) |   | F | -30 to 190; higher if stagnant | +/-2 F (control only) | 15 | Average | Sensor S1, collector outlet, connector roof, M-601 |   | 200 | 60 min |
| 22 | TC-SHW-T-04 | Tank bottom temperature, S2. Control sensor, not used for heat | Solar controller (by contractor) | n/a | Modbus RTU (RS-485) |   | F | 40 to 160 | +/-2 F (control only) | 15 | Average | Sensor S2, bottom of ST-1, mechanical room, M-601 |   |   |   |
| 23 | TC-SHW-T-05 | Tank top temperature, S3. Control sensor, not used for heat | Solar controller (by contractor) | n/a | Modbus RTU (RS-485) |   | F | 40 to 160 | +/-2 F (control only) | 15 | Average | Sensor S3, top of ST-1, mechanical room, M-601 |   | 165 | 30 min |
| 24 | TC-WX-T-01 | Outdoor air temperature, shaded | Pt1000 sensor in radiation shield | B5 | RTD, Pt1000 |   | C | -35 to 42 | +/-0.4 C | 15 | Average | North face of the connector at roof level, shaded, G-101 |   |   |   |

… (more columns in the original file)

**Sheet: Alarms and setup**

| Alarm messages and logger setup |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Added to Form EN-14 for this property. It carries what the Points sheet has no column for: who is told, what the message says and what to do first. |   |   |   |   |   |   |
| Alarm | Tag | Limit and delay | Message text | What to do first (Kenneth Morris) | When | Why snow or night does not set it off |
| 1 | TC-PV-S-01<br>TC-PV-S-02 | 1 (fault) for 120 min | TAMARACK INV-1 FAULT (or INV-2) | In the mechanical room, write down the code on the inverter display. Check that the SP-1 breaker and the AC disconnect are closed. Restart once by the maker's procedure. If the fault comes back, call Jessica Ray. | Next visit, Tuesday or Friday | Fault status is 0 at night, in standby and when modules are covered. |
| 2 | TC-SHW-T-03 | Above 200 F for 60 min | TAMARACK COLLECTORS HOT, CHECK PUMP P-1 | Read S3 first. If S3 is 155 F or more, the tank is full and nothing is broken. If S3 is lower, check that P-1 is running, HP-1 circuit 14 is on, the loop valves are open and the loop has pressure. Do not open or fill the loop while it is hot. | Next working day | It takes strong sun on bare glass to pass 200 F. |
| 3 | TC-SHW-T-05 | Above 165 F for 30 min | TAMARACK SOLAR TANK OVER LIMIT | Switch off P-1 at HP-1 circuit 14. Look for discharge at the tank relief valve. Call Jessica Ray. | Same day | It needs sun and a control failure. The 160 F limit stops the pump first. |
| 4 | TC-SHW-P-01 | Above 40 W for 16 h without a break | TAMARACK SOLAR PUMP WILL NOT STOP | Check that the solar controller is in automatic, not manual. Compare S1 and S2 on its display. If the pump still runs after dark, switch off circuit 14 and call Jessica Ray. | Next visit, Tuesday or Friday | Snow keeps the pump off. In the busiest month of the model (July) it runs 8.5 h a day on average. |
| 5 | TC-SHW-F-01 | Below 0.15 gpm for 12 h | TAMARACK NO FLOW TO SOLAR TANK | Check that V-2 and V-4 are open and bypass V-3 is closed. Check that the flow meter display is on. Ignore it if the water was shut off on purpose. | Next visit, Tuesday or Friday | Flow does not depend on weather. The lowest day in the survey was 806 gal. |
| Logger setup |   |   |   |   |   |   |
| Recipients | Text to Kenneth Morris, 406-555-0121, with a copy to Jessica Ray, 406-555-0113. From startup (August 17) until acceptance (September 14, 2026), send to Jessica Ray only. |   |   |   |   |   |
| Clock | Mountain Standard Time all year (UTC-7). Turn daylight saving off. Set from network time. |   |   |   |   |   |
| Scan and log | Scan every minute. Log every 15 minutes. Average = mean of the one-minute scans. Alarm delays run on the one-minute scan. |   |   |   |   |   |
| Status points | The alarm is set when the value is 1. Log each change with its time, and the present value every 15 minutes. |   |   |   |   |   |
| Registers | Log cumulative registers as they stand. Do not reset them after acceptance. Set the PV register to count energy flowing from SP-1 toward the service. |   |   |   |   |   |
| Meter constants | Give Jessica Ray the Btu per gallon per F that the thermal meter applies at 50 F. The grant fixes 8.33 (Eq. 7). |   |   |   |   |   |
| Sensor leads | Three-wire extension from the roof junction box to the logger for the Pt1000 sensors, so that lead resistance does not add error. The 50 ft leads end at the box. |   |   |   |   |   |
| Inputs used | 9 of 16 Modbus devices (A1, A5, three B1, C1, INV-1, INV-2, solar controller). 3 of 4 RTD inputs. 0 of 4 pulse inputs. 24 of the 30 logged points in line E1. |   |   |   |   |   |
| Dates | List due to Clearwater by August 3, 2026 (10 business days before startup). Order June 9. Rough-in July 6 to 10. Startup August 17 to 21. PV points are verified August 28, after permission to operate. |   |   |   |   |   |
| Approval | Do not order anything before the Fund approves the plan in writing. |   |   |   |   |   |

**Sheet: Conventions**

| Tag | PROPERTY-SYSTEM-TYPE-NUMBER, for example TC-PV-E-01 |
|---|---|
| Property codes | AG Aspen Grove, CM Clark Manor, TC Tamarack Court |
| System codes | PV solar electric, SHW solar hot water, DHW domestic hot water, WX weather |
| Type codes | E energy, P power, G irradiance, T temperature, F flow, V volume, Q heat, S status |
| Log as | Average, Sum, Last value or Change of state. Log meter registers as Last value. |
| Numbering | Start at 01 for each system and type. Do not reuse a number. |
| Rows | One row for each logged value. If one device gives four values, it gets four rows. |
| Alarms | Leave blank if the point has no alarm. |
| Example row | Delete it before issuing. |
