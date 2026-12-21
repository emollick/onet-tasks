# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_SWS-26-041\_model\_basis.docx

[Open the file](inputs/01_SWS-26-041_model_basis.docx) · Word document, 38 KB

#### Vanderkill Reservoir: basis for a phosphorus model

Hudson & Eastern Water Company, Source Water Science  
To: Resource Economics From: Igor Fox Date: August 27, 2026 Ref: SWS-26-041

##### What the model has to carry

Two phosphorus stocks matter. P is total phosphorus in the water (µg/L, whole-reservoir volume-weighted). M is mobile phosphorus in the top 10 cm of soft sediment (g/m², averaged over the 2.60 km² of bottom deeper than 10 m). Water feeds sediment by settling. Sediment feeds water when the bottom goes anoxic in summer, and that release climbs steeply once the reservoir is rich enough to burn off its deep oxygen. I would write it as:

> dP/dt = \[ L + R·A \] / V − ( s + Q/V )·P
>
> dM/dt = φ·s·P·V/A − b·M − R
>
> R = r·M·P^q / ( m^q + P^q )

L is external load from the two streams and the Tilford plant, Q is outflow, V is volume (48.0 million m³), A is 2.60 km², and R is release in g/m² per year. Mind the units between the two stocks. Rates are per year. The release term is written against the year-round whole-reservoir P, so it can run all year in the model even though the release itself happens between May and October.

##### What we know and what we do not

| Term      | Meaning                                                       | Value                                                                | Source                                        |
|-----------|---------------------------------------------------------------|----------------------------------------------------------------------|-----------------------------------------------|
| r         | Share of M released in a year when the bottom is fully anoxic | 0.24 per year (± 0.015)                                              | 2024 intact-core incubations                  |
| φ         | Share of settled phosphorus that joins the mobile pool        | 0.72 (± 0.04)                                                        | Sediment traps 2023-24 against core fractions |
| b         | Burial below 10 cm                                            | 0.035 per year (± 0.004)                                             | Pb-210, three cores, 2024                     |
| s         | Net settling rate                                             | Not estimated                                                        | Fit to the record                             |
| m         | P at which release reaches half its maximum                   | Not estimated. Literature for similar basins runs from 25 to 60 µg/L | Fit to the record                             |
| q         | Steepness of the release curve                                | Not estimated. Published values run from 2 to 20                     | Fit to the record                             |
| M in 1989 | Starting sediment stock                                       | Not measured. First survey was 1996                                  | Fit to the record                             |

Plus or minus figures are one standard error. The monitoring file holds the full DB-1 record. Field duplicates are in there as separate rows. 2026 samples will not be back from the lab until January, so start the projection from the end of 2025.

##### History worth knowing

Tropical storms Irene and Lee came through in August and September 2011. The wet years were 2002, 2008 and 2012. 2013 was the worst summer we have had: strong sulfide smell at the deep intake and a Microcystis bloom from mid-August. Annual mean P came back down over the next three years. The reservoir has never gone two years running above 35 µg/L.

Sampling moved from the town boat launch contractor to our own crew in April 1994. Lab method did not change. The stream samplers did change, see the note in the loads workbook.

##### My view on order of works

Standard lake practice is to bring the external load down first and treat the sediment afterwards. Alum laid while the load is still high gets covered by fresh phosphorus. On that basis I would hold the alum until the Tilford plant is on line and place it the year after, over both zones. I also expect that if Vanderkill goes over to the turbid state it will stay there. This is the classic case of two stable states, and reversing it would mean pushing the load far below anything we have recorded.

I have not run any of this. These are expectations from other lakes.

I. Fox

## 02\_RA-26-118\_health\_condition\_and\_DAF\_estimate.pdf

[Open the file](inputs/02_RA-26-118_health_condition_and_DAF_estimate.pdf) · PDF, 3 KB

```
Hudson & Eastern Water Company, RA-26-118
Page 1
Vanderkill supply: Health Department condition and cost of
compliance
Hudson & Eastern Water Company, Regulatory Affairs
Memo RA-26-118, June 9, 2026. Amy Powell to C. Maldonado, copy W. Soto, L. Vasquez
1. The condition
The operating approval for the Vanderkill filtration plant (renewed November 2014, condition 7) reads in
substance: if the calendar-year mean total phosphorus of the reservoir, volume-weighted, is above 35 µg/L in
two consecutive calendar years, the Department will order the Company to install dissolved air flotation
(DAF) ahead of the filters. One year above 35 followed by a year at or below it does not count.
The order is issued on the second year's results. It is not lifted if the reservoir improves later. Counsel
confirmed this with the Department on May 20.
2. What the order would cost
Item
Amount (2026 dollars)
Timing
DAF plant, design through commissioning
$58.0 million
Equal parts over the four calendar years
after the second year above 35
Interim measures (extra carbon, bulk purchase
from the Dutchess interconnection)
$2.4 million a year
The same four years, on top of ordinary
treatment costs
All water-quality-driven treatment costs once
DAF is running, including DAF operation
$3.1 million a year
From the fifth year on. Replaces the present
chemical, carbon and residuals costs and
does not vary with raw water phosphorus
The estimate is Class 4 (Engineering, March 2026), with a range of 30% below to 40% above. DAF spending
is compliance capital. It sits outside the source water envelope.
During the four construction years ordinary treatment costs continue. For raw water above 35 µg/L,
Operations asks that ordinary costs be held at their 35 µg/L level, since past that point the interim measures
carry the extra burden.
3. Alternatives considered
Building DAF ahead of an order was looked at in 2022 and was not pursued. The Department has said it will
not approve a change to the 35 µg/L figure or to the averaging rule in this approval period, which runs to
2044.
4. Permits for in-reservoir work
An aquatic treatment permit is needed for alum and for oxygenation. The permit is issued for a named
product and dose. Conditions we have seen on other reservoirs require pH in the treated water to stay at or
above 6.0 throughout. Stocked trout and the downstream hatchery at Amsel Mills are both on this water.
```

## 03\_reservoir\_profiles\_1989-2025.csv

[Open the file](inputs/03_reservoir_profiles_1989-2025.csv) · CSV table, 153 KB

| sample\_id | date | station | sample\_type | depth\_m | temp\_C | DO\_mgL | TP\_ugL | chla\_ugL | alkalinity\_mgL\_CaCO3 | pH | lab\_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VR89-00001 | 1989-01-14 | DB-1 | ROUTINE | 1 | 2.0 | 13.9 | 12.7 | 2.8 | 15.7 | 7.31 |   |
| VR89-00002 | 1989-01-14 | DB-1 | ROUTINE | 5 | 2.0 | 13.9 | 15.6 |   |   | 7.17 |   |
| VR89-00003 | 1989-01-14 | DB-1 | ROUTINE | 9 | 2.0 | 13.7 | 13.8 |   |   | 7.38 |   |
| VR89-00004 | 1989-01-14 | DB-1 | ROUTINE | 12 | 2.0 | 12.8 | 12.9 |   |   | 7.51 |   |
| VR89-00005 | 1989-01-14 | DB-1 | ROUTINE | 16 | 2.0 | 13.8 | 14.9 |   | 13.4 | 7.33 |   |
| VR89-00006 | 1989-01-14 | DB-1 | ROUTINE | 20 | 2.0 | 12.9 | 14.5 |   |   | 7.25 |   |
| VR89-00007 | 1989-02-10 | DB-1 | ROUTINE | 1 | 1.4 | 13.4 | 14.2 | 1.8 | 13.5 | 7.49 |   |
| VR89-00008 | 1989-02-10 | DB-1 | ROUTINE | 5 | 1.4 | 13.4 | 14.3 |   |   | 7.31 |   |
| VR89-00009 | 1989-02-10 | DB-1 | ROUTINE | 9 | 1.4 | 14.0 | 18.0 |   |   | 7.34 |   |
| VR89-00010 | 1989-02-10 | DB-1 | ROUTINE | 12 | 1.4 | 14.4 | 13.3 |   |   | 7.33 |   |
| VR89-00011 | 1989-02-10 | DB-1 | ROUTINE | 16 | 1.4 | 13.6 | 11.5 |   | 14.5 | 7.43 |   |
| VR89-00012 | 1989-02-10 | DB-1 | ROUTINE | 20 | 1.4 | 13.2 | 12.5 |   |   | 7.45 |   |
| VR89-00013 | 1989-03-14 | DB-1 | ROUTINE | 1 | 2.9 | 13.1 | 13.5 | 3.3 | 12.8 | 7.42 |   |
| VR89-00014 | 1989-03-14 | DB-1 | ROUTINE | 5 | 2.9 | 13.3 | 13.7 |   |   | 7.21 |   |
| VR89-00015 | 1989-03-14 | DB-1 | ROUTINE | 9 | 2.9 | 13.9 | 14.8 |   |   | 7.42 |   |
| VR89-00016 | 1989-03-14 | DB-1 | ROUTINE | 12 | 2.9 | 12.8 | 12.7 |   |   | 7.41 |   |
| VR89-00017 | 1989-03-14 | DB-1 | ROUTINE | 16 | 2.9 | 13.3 | 15.4 |   | 15.5 | 7.62 |   |
| VR89-00018 | 1989-03-14 | DB-1 | ROUTINE | 20 | 2.9 | 13.0 | 13.9 |   |   | 7.42 |   |
| VR89-00019 | 1989-04-15 | DB-1 | ROUTINE | 1 | 8.4 | 11.3 | 14.2 | 4.6 | 13.8 | 7.25 |   |
| VR89-00020 | 1989-04-15 | DB-1 | ROUTINE | 5 | 8.4 | 11.9 | 13.8 |   |   | 7.36 |   |
| VR89-00021 | 1989-04-15 | DB-1 | ROUTINE | 9 | 8.4 | 11.6 | 12.4 |   |   | 7.26 |   |
| VR89-00022 | 1989-04-15 | DB-1 | ROUTINE | 12 | 8.4 | 11.6 | 15.9 |   |   | 7.38 |   |
| VR89-00023 | 1989-04-15 | DB-1 | ROUTINE | 16 | 8.4 | 10.9 | 14.0 |   | 14.8 | 7.21 |   |
| VR89-00024 | 1989-04-15 | DB-1 | ROUTINE | 20 | 8.4 | 11.1 | 12.3 |   |   | 7.65 |   |
| VR89-00025 | 1989-05-07 | DB-1 | ROUTINE | 1 | 15.5 | 9.7 | 14.3 | 3.0 | 11.8 | 7.42 |   |
| VR89-00026 | 1989-05-07 | DB-1 | ROUTINE | 5 | 15.5 | 9.2 | 12.7 |   |   | 7.44 |   |
| VR89-00027 | 1989-05-07 | DB-1 | ROUTINE | 9 | 13.9 | 9.8 | 16.5 |   |   | 7.23 |   |
| VR89-00028 | 1989-05-07 | DB-1 | ROUTINE | 12 | 9.8 | 9.7 | 11.5 |   |   | 7.28 |   |
| VR89-00029 | 1989-05-07 | DB-1 | ROUTINE | 16 | 8.4 | 8.7 | 15.1 |   | 13.2 | 7.4 |   |
| VR89-00030 | 1989-05-07 | DB-1 | ROUTINE | 20 | 7.8 | 9.3 | 13.5 |   |   | 7.4 |   |
| VR89-00031 | 1989-06-12 | DB-1 | ROUTINE | 1 | 19.7 | 8.7 | 14.0 | 3.5 | 13.6 | 7.27 |   |
| VR89-00032 | 1989-06-12 | DB-1 | ROUTINE | 5 | 19.7 | 8.5 | 13.4 |   |   | 7.35 |   |
| VR89-00033 | 1989-06-12 | DB-1 | ROUTINE | 9 | 17.2 | 9.8 | 11.7 |   |   | 7.32 |   |
| VR89-00034 | 1989-06-12 | DB-1 | ROUTINE | 12 | 10.0 | 7.4 | 14.8 |   |   | 7.44 |   |
| VR89-00035 | 1989-06-12 | DB-1 | ROUTINE | 16 | 8.6 | 6.8 | 13.6 |   | 11.1 | 7.26 |   |
| VR89-00036 | 1989-06-12 | DB-1 | ROUTINE | 20 | 8.0 | 6.2 | 17.1 |   |   | 7.28 |   |
| VR89-00037 | 1989-07-23 | DB-1 | ROUTINE | 1 | 25.0 | 8.0 | 12.5 | 4.7 | 14.3 | 7.72 |   |
| VR89-00038 | 1989-07-23 | DB-1 | ROUTINE | 5 | 25.0 | 8.4 | 11.2 |   |   | 7.33 |   |
| VR89-00039 | 1989-07-23 | DB-1 | ROUTINE | 9 | 21.5 | 9.3 | 12.4 |   |   | 7.3 |   |
| VR89-00040 | 1989-07-23 | DB-1 | ROUTINE | 12 | 10.2 | 5.6 | 14.8 |   |   | 7.0 |   |
| VR89-00041 | 1989-07-23 | DB-1 | ROUTINE | 16 | 8.8 | 4.7 | 12.1 |   | 14.3 | 7.13 |   |
| VR89-00042 | 1989-07-23 | DB-1 | ROUTINE | 20 | 8.2 | 3.8 | 17.5 |   |   | 7.17 |   |
| VR89-00043 | 1989-08-18 | DB-1 | ROUTINE | 1 | 24.5 | 8.2 | 10.3 | 7.0 | 13.9 | 7.69 |   |
| VR89-00044 | 1989-08-18 | DB-1 | ROUTINE | 5 | 24.5 | 8.1 | 10.9 |   |   | 7.26 |   |
| VR89-00045 | 1989-08-18 | DB-1 | ROUTINE | 9 | 21.1 | 8.8 | 13.7 |   |   | 7.66 |   |
| VR89-00046 | 1989-08-18 | DB-1 | ROUTINE | 12 | 10.4 | 4.0 | 13.5 |   |   | 7.02 |   |
| VR89-00047 | 1989-08-18 | DB-1 | ROUTINE | 16 | 9.0 | 2.1 | 16.2 |   | 14.9 | 6.95 |   |
| VR89-00048 | 1989-08-18 | DB-1 | ROUTINE | 20 | 8.4 | 1.1 | 17.7 |   |   | 6.97 |   |
| VR89-00049 | 1989-09-28 | DB-1 | ROUTINE | 1 | 20.2 | 9.3 | 12.0 | 5.3 | 12.9 | 7.39 |   |
| VR89-00050 | 1989-09-28 | DB-1 | ROUTINE | 5 | 20.2 | 9.0 | 9.5 |   |   | 7.37 |   |
| VR89-00051 | 1989-09-28 | DB-1 | ROUTINE | 9 | 17.7 | 9.8 | 13.3 |   |   | 7.22 |   |
| VR89-00052 | 1989-09-28 | DB-1 | ROUTINE | 12 | 10.6 | 3.1 | 10.8 |   |   | 6.89 |   |
| VR89-00053 | 1989-09-28 | DB-1 | ROUTINE | 16 | 9.2 | 1.0 | 14.2 |   | 15.8 | 7.0 |   |
| VR89-00054 | 1989-09-28 | DB-1 | ROUTINE | 20 | 8.6 | 0.1 | 23.9 |   |   | 7.02 |   |
| VR89-00055 | 1989-10-12 | DB-1 | ROUTINE | 1 | 15.1 | 9.5 | 11.2 | 3.8 | 13.6 | 7.28 |   |
| VR89-00056 | 1989-10-12 | DB-1 | ROUTINE | 5 | 15.1 | 9.3 | 11.8 |   |   | 7.49 |   |
| VR89-00057 | 1989-10-12 | DB-1 | ROUTINE | 9 | 13.5 | 9.9 | 12.4 |   |   | 7.39 |   |
| VR89-00058 | 1989-10-12 | DB-1 | ROUTINE | 12 | 10.8 | 3.4 | 13.5 |   |   | 6.96 |   |
| VR89-00059 | 1989-10-12 | DB-1 | ROUTINE | 16 | 9.4 | 1.3 | 15.9 |   | 14.4 | 6.97 |   |

… (2,457 more rows in the original file)

## 04\_loads\_hydrology\_bathymetry.xlsx

[Open the file](inputs/04_loads_hydrology_bathymetry.xlsx) · Excel workbook, 48 KB

**Sheet: Tributary monthly**

| Vanderkill Reservoir tributary loads, monthly |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sites: VK-01 Vander Kill at County Rd 14; CB-02 Cobble Brook at mouth. The two gauges carry all nonpoint inflow. Reservoir outflow (withdrawal plus spill) is taken equal to inflow. |   |   |   |   |   |   |
| Method G: monthly grab concentration x monthly mean flow. Method C: flow-weighted composite, autosampler (installed Jan 2005; G discontinued Dec 2007). |   |   |   |   |   |   |
| Year | Month | Site | Method | No. samples | Flow (million m3) | TP load (kg) |
| 1989 | 1 | VK-01 | G | 1 | 1.874 | 15.2 |
| 1989 | 1 | CB-02 | G | 1 | 0.793 | 4.1 |
| 1989 | 2 | VK-01 | G | 1 | 1.471 | 11.2 |
| 1989 | 2 | CB-02 | G | 1 | 0.78 | 4.6 |
| 1989 | 3 | VK-01 | G | 1 | 2.186 | 14.6 |
| 1989 | 3 | CB-02 | G | 1 | 0.947 | 11.2 |
| 1989 | 4 | VK-01 | G | 1 | 2.239 | 20.9 |
| 1989 | 4 | CB-02 | G | 1 | 1.073 | 10.4 |
| 1989 | 5 | VK-01 | G | 1 | 2.032 | 21.7 |
| 1989 | 5 | CB-02 | G | 1 | 1.107 | 9.5 |
| 1989 | 6 | VK-01 | G | 1 | 0.947 | 4.8 |
| 1989 | 6 | CB-02 | G | 1 | 0.466 | 2 |
| 1989 | 7 | VK-01 | G | 1 | 0.476 | 1.7 |
| 1989 | 7 | CB-02 | G | 1 | 0.237 | 1.1 |
| 1989 | 8 | VK-01 | G | 1 | 0.413 | 1.2 |
| 1989 | 8 | CB-02 | G | 1 | 0.183 | 0.5 |
| 1989 | 9 | VK-01 | G | 1 | 0.68 | 2.1 |
| 1989 | 9 | CB-02 | G | 1 | 0.251 | 0.8 |
| 1989 | 10 | VK-01 | G | 1 | 0.81 | 7.2 |
| 1989 | 10 | CB-02 | G | 1 | 0.382 | 1.6 |
| 1989 | 11 | VK-01 | G | 1 | 2.646 | 25.2 |
| 1989 | 11 | CB-02 | G | 1 | 1.203 | 8.7 |
| 1989 | 12 | VK-01 | G | 1 | 1.203 | 6.8 |
| 1989 | 12 | CB-02 | G | 1 | 0.545 | 3.4 |
| 1990 | 1 | VK-01 | G | 1 | 1.565 | 16.7 |
| 1990 | 1 | CB-02 | G | 1 | 0.748 | 6 |
| 1990 | 2 | VK-01 | G | 1 | 1.878 | 24.5 |
| 1990 | 2 | CB-02 | G | 1 | 0.914 | 10.5 |
| 1990 | 3 | VK-01 | G | 1 | 3.996 | 80.9 |
| 1990 | 3 | CB-02 | G | 2 | 1.92 | 47.3 |
| 1990 | 4 | VK-01 | G | 2 | 2.919 | 52.5 |
| 1990 | 4 | CB-02 | G | 1 | 1.316 | 8.6 |
| 1990 | 5 | VK-01 | G | 1 | 1.584 | 15.5 |
| 1990 | 5 | CB-02 | G | 1 | 0.815 | 5.1 |
| 1990 | 6 | VK-01 | G | 1 | 1.117 | 5.3 |
| 1990 | 6 | CB-02 | G | 1 | 0.52 | 3.9 |
| 1990 | 7 | VK-01 | G | 1 | 0.738 | 3.1 |
| 1990 | 7 | CB-02 | G | 1 | 0.389 | 1.9 |
| 1990 | 8 | VK-01 | G | 1 | 0.982 | 6 |
| 1990 | 8 | CB-02 | G | 1 | 0.508 | 2.6 |
| 1990 | 9 | VK-01 | G | 1 | 0.684 | 3.5 |
| 1990 | 9 | CB-02 | G | 1 | 0.353 | 1.6 |
| 1990 | 10 | VK-01 | G | 1 | 1.319 | 14.8 |
| 1990 | 10 | CB-02 | G | 1 | 0.711 | 3.7 |
| 1990 | 11 | VK-01 | G | 1 | 1.814 | 16.9 |
| 1990 | 11 | CB-02 | G | 1 | 0.732 | 9.5 |
| 1990 | 12 | VK-01 | G | 1 | 2.503 | 28.9 |
| 1990 | 12 | CB-02 | G | 1 | 1.33 | 7.5 |
| 1991 | 1 | VK-01 | G | 1 | 1.362 | 8.5 |
| 1991 | 1 | CB-02 | G | 1 | 0.6 | 6 |
| 1991 | 2 | VK-01 | G | 1 | 0.744 | 4 |
| 1991 | 2 | CB-02 | G | 1 | 0.33 | 1.2 |
| 1991 | 3 | VK-01 | G | 1 | 3.898 | 59.2 |
| 1991 | 3 | CB-02 | G | 1 | 1.526 | 18.2 |
| 1991 | 4 | VK-01 | G | 2 | 1.742 | 17.3 |
| 1991 | 4 | CB-02 | G | 2 | 0.903 | 7.2 |

… (904 more rows in the original file)

**Sheet: Tilford WWTP**

| Village of Tilford wastewater plant, discharge monitoring summary |   |   |   |   |
|---|---|---|---|---|
| Outfall 001 to Vander Kill arm, below gauge VK-01 (not included in tributary loads) |   |   |   |   |
| Year | Month | Flow (MGD) | Effluent TP (mg/L) | TP load (kg) |
| 1989 | 1 | 0.253 | 1.3 | 38.6 |
| 1989 | 2 | 0.319 | 1.28 | 43.4 |
| 1989 | 3 | 0.27 | 1.24 | 39.4 |
| 1989 | 4 | 0.284 | 1.28 | 41.2 |
| 1989 | 5 | 0.25 | 1.34 | 39.5 |
| 1989 | 6 | 0.277 | 1.24 | 39 |
| 1989 | 7 | 0.265 | 1.31 | 40.8 |
| 1989 | 8 | 0.29 | 1.18 | 40.3 |
| 1989 | 9 | 0.251 | 1.29 | 36.6 |
| 1989 | 10 | 0.244 | 1.3 | 37.3 |
| 1989 | 11 | 0.275 | 1.2 | 37.5 |
| 1989 | 12 | 0.256 | 1.31 | 39.2 |
| 1990 | 1 | 0.284 | 1.26 | 42.2 |
| 1990 | 2 | 0.335 | 1.16 | 41.1 |
| 1990 | 3 | 0.287 | 1.22 | 41.2 |
| 1990 | 4 | 0.283 | 1.23 | 39.5 |
| 1990 | 5 | 0.271 | 1.26 | 40 |
| 1990 | 6 | 0.301 | 1.21 | 41.4 |
| 1990 | 7 | 0.261 | 1.27 | 38.9 |
| 1990 | 8 | 0.271 | 1.26 | 40 |
| 1990 | 9 | 0.285 | 1.19 | 38.4 |
| 1990 | 10 | 0.268 | 1.3 | 40.7 |
| 1990 | 11 | 0.285 | 1.24 | 40.2 |
| 1990 | 12 | 0.279 | 1.24 | 40.4 |
| 1991 | 1 | 0.279 | 1.24 | 40.4 |
| 1991 | 2 | 0.277 | 1.31 | 38.4 |
| 1991 | 3 | 0.285 | 1.21 | 40.6 |
| 1991 | 4 | 0.296 | 1.24 | 41.6 |
| 1991 | 5 | 0.276 | 1.28 | 41.5 |
| 1991 | 6 | 0.287 | 1.28 | 41.8 |
| 1991 | 7 | 0.278 | 1.24 | 40.3 |
| 1991 | 8 | 0.28 | 1.24 | 40.6 |
| 1991 | 9 | 0.267 | 1.32 | 40.2 |
| 1991 | 10 | 0.237 | 1.38 | 38.5 |
| 1991 | 11 | 0.275 | 1.27 | 39.6 |
| 1991 | 12 | 0.266 | 1.26 | 39.4 |
| 1992 | 1 | 0.287 | 1.22 | 41.3 |
| 1992 | 2 | 0.329 | 1.21 | 42.1 |
| 1992 | 3 | 0.251 | 1.34 | 39.4 |
| 1992 | 4 | 0.282 | 1.33 | 42.5 |
| 1992 | 5 | 0.253 | 1.37 | 40.8 |
| 1992 | 6 | 0.306 | 1.24 | 43.3 |
| 1992 | 7 | 0.257 | 1.32 | 39.7 |
| 1992 | 8 | 0.277 | 1.16 | 37.8 |
| 1992 | 9 | 0.31 | 1.21 | 42.5 |
| 1992 | 10 | 0.273 | 1.32 | 42.3 |
| 1992 | 11 | 0.324 | 1.22 | 45.1 |
| 1992 | 12 | 0.258 | 1.32 | 40.1 |
| 1993 | 1 | 0.277 | 1.29 | 42.1 |
| 1993 | 2 | 0.293 | 1.31 | 40.7 |
| 1993 | 3 | 0.275 | 1.33 | 42.9 |
| 1993 | 4 | 0.267 | 1.37 | 41.6 |
| 1993 | 5 | 0.286 | 1.22 | 40.8 |
| 1993 | 6 | 0.309 | 1.19 | 41.8 |
| 1993 | 7 | 0.303 | 1.15 | 40.7 |
| 1993 | 8 | 0.287 | 1.19 | 39.9 |
| 1993 | 9 | 0.285 | 1.29 | 41.7 |

… (387 more rows in the original file)

**Sheet: Bathymetry**

| Hypsographic table, 2017 multibeam survey |   |
|---|---|
| Full pool. Pool level is held within 0.4 m, treat volume as constant. |   |
| Depth (m) | Area at depth (km2) |
| 0 | 4.54 |
| 2 | 4.05 |
| 4 | 3.72 |
| 6 | 3.36 |
| 8 | 2.98 |
| 10 | 2.6 |
| 12 | 1.86 |
| 14 | 1.15 |
| 16 | 0.88 |
| 18 | 0.62 |
| 20 | 0.36 |
| 22 | 0.15 |
| 24 | 0 |

**Sheet: Sampling strata**

| Volume represented by each routine sampling depth at DB-1 |   |   |   |
|---|---|---|---|
| Sample depth (m) | Stratum top (m) | Stratum bottom (m) | Volume (million m3) |
| 1 | 0 | 3 | 12.56 |
| 5 | 3 | 7 | 14.15 |
| 9 | 7 | 10 | 8.66 |
| 12 | 10 | 14 | 7.47 |
| 16 | 14 | 18 | 3.53 |
| 20 | 18 | 24 | 1.64 |

## 05\_sediment\_survey\_results.xlsx

[Open the file](inputs/05_sediment_survey_results.xlsx) · Excel workbook, 9 KB

**Sheet: Mobile P cores**

| Releasable (mobile) phosphorus in surficial sediment, g P per m2 by slice |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Mobile P = loosely bound + iron bound + labile organic. Below 10 cm there is no measurable exchange. |   |   |   |   |   |   |   |
| Zone 1: deep basin, deeper than 14 m, 1.15 km2. Zone 2: 10 to 14 m, 1.45 km2. Sediment shallower than 10 m is sand and gravel and holds no mobile P. |   |   |   |   |   |   |   |
| Survey year (July) | Core ID | Zone | Water depth (m) | 0-2.5 cm | 2.5-5 cm | 5-7.5 cm | 7.5-10 cm |
| 1996 | 96-Z1-01 | 1 | 16.9 | 1.678 | 1.373 | 1.046 | 0.64 |
| 1996 | 96-Z1-02 | 1 | 18.8 | 1.498 | 1.183 | 0.884 | 0.75 |
| 1996 | 96-Z1-03 | 1 | 21.4 | 1.765 | 1.443 | 1 | 0.806 |
| 1996 | 96-Z1-04 | 1 | 18.7 | 1.523 | 1.252 | 0.781 | 0.594 |
| 1996 | 96-Z2-01 | 2 | 13.1 | 0.723 | 0.529 | 0.433 | 0.273 |
| 1996 | 96-Z2-02 | 2 | 12.5 | 0.938 | 0.731 | 0.54 | 0.396 |
| 1996 | 96-Z2-03 | 2 | 10.4 | 0.822 | 0.611 | 0.489 | 0.359 |
| 1996 | 96-Z2-04 | 2 | 13.2 | 0.875 | 0.699 | 0.56 | 0.343 |
| 2009 | 09-Z1-01 | 1 | 20.7 | 1.919 | 1.417 | 1.081 | 0.759 |
| 2009 | 09-Z1-02 | 1 | 15.9 | 1.863 | 1.458 | 1.045 | 0.732 |
| 2009 | 09-Z1-03 | 1 | 18.3 | 2.105 | 1.684 | 1.284 | 0.828 |
| 2009 | 09-Z1-04 | 1 | 18.7 | 2.179 | 1.621 | 1.284 | 0.946 |
| 2009 | 09-Z1-05 | 1 | 20.8 | 1.982 | 1.522 | 1.205 | 0.753 |
| 2009 | 09-Z2-01 | 2 | 11.8 | 1.06 | 0.852 | 0.592 | 0.401 |
| 2009 | 09-Z2-02 | 2 | 12.7 | 0.913 | 0.719 | 0.529 | 0.397 |
| 2009 | 09-Z2-03 | 2 | 11.3 | 1.156 | 0.861 | 0.623 | 0.493 |
| 2009 | 09-Z2-04 | 2 | 13.1 | 1.071 | 0.823 | 0.681 | 0.44 |
| 2009 | 09-Z2-05 | 2 | 13.7 | 0.959 | 0.742 | 0.532 | 0.361 |
| 2024 | 24-Z1-01 | 1 | 19.8 | 2.147 | 1.729 | 1.251 | 1.095 |
| 2024 | 24-Z1-02 | 1 | 15.7 | 1.558 | 1.283 | 0.917 | 0.729 |
| 2024 | 24-Z1-03 | 1 | 15.1 | 1.903 | 1.46 | 1.088 | 0.779 |
| 2024 | 24-Z1-04 | 1 | 21 | 2.426 | 1.885 | 1.503 | 0.941 |
| 2024 | 24-Z1-05 | 1 | 21.1 | 2.527 | 1.778 | 1.382 | 0.94 |
| 2024 | 24-Z1-06 | 1 | 18 | 2.5 | 1.937 | 1.485 | 1.058 |
| 2024 | 24-Z1-07 | 1 | 19.5 | 2.469 | 1.972 | 1.417 | 0.93 |
| 2024 | 24-Z1-08 | 1 | 20.5 | 1.904 | 1.488 | 1.205 | 0.822 |
| 2024 | 24-Z2-01 | 2 | 12.5 | 1.142 | 1.002 | 0.691 | 0.496 |
| 2024 | 24-Z2-02 | 2 | 12.5 | 1.08 | 0.865 | 0.59 | 0.461 |
| 2024 | 24-Z2-03 | 2 | 12.6 | 0.96 | 0.769 | 0.631 | 0.421 |
| 2024 | 24-Z2-04 | 2 | 11 | 1.192 | 0.886 | 0.684 | 0.481 |
| 2024 | 24-Z2-05 | 2 | 11.5 | 1.064 | 0.86 | 0.659 | 0.382 |
| 2024 | 24-Z2-06 | 2 | 13.7 | 1.497 | 1.08 | 0.841 | 0.527 |
| 2024 | 24-Z2-07 | 2 | 13.5 | 1.089 | 0.859 | 0.647 | 0.452 |
| 2024 | 24-Z2-08 | 2 | 11.9 | 1.171 | 0.923 | 0.587 | 0.483 |

**Sheet: Release incubations**

| Intact-core incubations, August 2024, dark, 9 C, N2 headspace |   |   |   |   |
|---|---|---|---|---|
| Daily release as a fraction of the mobile P in the core. 110 days is the stratified season. |   |   |   |   |
| Core ID | Treatment | Release (fraction of mobile P per day) | Days | Release per full anoxic season (fraction) |
| 24-Z1-01 | anoxic | 0.0023 | 110 | 0.253 |
| 24-Z2-02 | anoxic | 0.002 | 110 | 0.216 |
| 24-Z1-03 | anoxic | 0.0024 | 110 | 0.26 |
| 24-Z2-04 | anoxic | 0.0021 | 110 | 0.235 |
| 24-Z1-05 | anoxic | 0.0023 | 110 | 0.253 |
| 24-Z2-06 | anoxic | 0.0021 | 110 | 0.231 |

**Sheet: Pb-210 dating**

| Dated cores, 2024. Burial = loss of mobile P below 10 cm, fraction of pool per year |   |   |
|---|---|---|
| Core ID | Mass accumulation (g/m2/yr) | Burial (per year) |
| 24-Z1-D1 | 412 | 0.037 |
| 24-Z1-D2 | 388 | 0.034 |
| 24-Z2-D1 | 351 | 0.034 |

## 06\_farm\_programme\_and\_soils.xlsx

[Open the file](inputs/06_farm_programme_and_soils.xlsx) · Excel workbook, 7 KB

**Sheet: Soil test P**

| Basin farm fields, Mehlich-3 soil phosphorus, area-weighted mean |   |   |   |
|---|---|---|---|
| County conservation district summaries. 7,150 acres of cropland and hay (2,893 ha). |   |   |   |
| Year | Fields sampled | Mean soil test P (mg/kg) | Std deviation across fields |
| 1990 | 183 | 41.4 | 14.2 |
| 1994 | 176 | 43.4 | 15.3 |
| 1998 | 252 | 46.3 | 15.9 |
| 2002 | 250 | 47.7 | 17 |
| 2006 | 205 | 49.4 | 13.6 |
| 2010 | 279 | 50.2 | 17.6 |
| 2014 | 210 | 51.9 | 16.3 |
| 2018 | 273 | 54.8 | 15.8 |
| 2022 | 255 | 56.7 | 15.7 |
| 2025 | 149 | 57 | 13.9 |

**Sheet: P balance**

| Field phosphorus balance, 2023-2025 average, kg P per hectare per year |   |   |
|---|---|---|
| Item | Current practice | Enrolled fields (nutrient plan) |
| Manure applied | 19.6 | 10.4 |
| Fertilizer applied | 3.1 | 0.4 |
| Crop removal | -14.6 | -12.6 |
| Net surplus | 8.1 | -1.8 |

**Sheet: Programme terms**

| Vanderkill Farm Programme: terms offered to landowners (draft, E. Patel) |   |   |
|---|---|---|
| Item | Core | Full |
| Share of farm acreage enrolled | 45% | 80% |
| Annual cost to the Company, 2026 dollars | 330000 | 620000 |
| First year of enrolment | 2028 | 2028 |
| Practices | Nutrient plan on all enrolled fields, buffers, winter cover | Same |
| Cut in runoff P from enrolled fields due to buffers and cover | 22% once established | 22% once established |
| Establishment | One third a year over three years | One third a year over three years |
| Soil response | 18 kg P/ha of net surplus moves soil test P by 1 mg/kg | Same |
| Runoff response | Field runoff P is proportional to soil test P | Same |
| Source split | Farm fields supply 71% of tributary TP at present (edge-of-field and forest subcatchment monitoring, 2022-2025); the rest is forest and roads and is not changing |   |

## 07\_plant\_treatment\_costs.xlsx

[Open the file](inputs/07_plant_treatment_costs.xlsx) · Excel workbook, 14 KB

**Sheet: Treatment costs**

| Vanderkill filtration plant: water-quality-driven treatment costs, dollars of the year |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Excludes fixed labor, power and maintenance, which do not move with raw water quality. Output is expected to stay at about 11,000 ML a year. |   |   |   |   |   |   |
| Year | Month | Water treated (ML) | Raw water TP, volume-weighted (ug/L) | Coagulant and polymer (\$) | Powdered carbon (\$) | Residuals handling (\$) |
| 2010 | 1 | 807.8 | 16.9 | 37720 | 27560 | 18720 |
| 2010 | 2 | 834 | 18.3 | 36730 | 24940 | 16790 |
| 2010 | 3 | 846.3 | 16.7 | 37160 | 25660 | 18090 |
| 2010 | 4 | 893.4 | 18.8 | 38020 | 26130 | 21030 |
| 2010 | 5 | 932.7 | 17.4 | 43040 | 29140 | 21460 |
| 2010 | 6 | 1013.6 | 16.5 | 45620 | 30640 | 21340 |
| 2010 | 7 | 1103.8 | 16.7 | 46370 | 30290 | 25440 |
| 2010 | 8 | 1076.1 | 17.3 | 45270 | 30890 | 22240 |
| 2010 | 9 | 998.1 | 15.9 | 44960 | 29320 | 21430 |
| 2010 | 10 | 887.1 | 15.4 | 39410 | 25900 | 20500 |
| 2010 | 11 | 813.4 | 16.4 | 33880 | 21000 | 16790 |
| 2010 | 12 | 847.8 | 17.3 | 38420 | 25920 | 18580 |
| 2011 | 1 | 815.1 | 17.6 | 36720 | 24590 | 18120 |
| 2011 | 2 | 816.6 | 16 | 37490 | 26690 | 18250 |
| 2011 | 3 | 832.5 | 16.1 | 39740 | 28430 | 20530 |
| 2011 | 4 | 871.8 | 17.4 | 41410 | 29520 | 20190 |
| 2011 | 5 | 953.2 | 17.2 | 44730 | 28170 | 19520 |
| 2011 | 6 | 1051.9 | 17.4 | 46680 | 29970 | 24160 |
| 2011 | 7 | 1112.3 | 16.5 | 46610 | 30090 | 25000 |
| 2011 | 8 | 1092.1 | 16.2 | 50600 | 31400 | 26530 |
| 2011 | 9 | 979.8 | 17.7 | 52100 | 32950 | 25700 |
| 2011 | 10 | 887.9 | 16.6 | 47610 | 31850 | 23770 |
| 2011 | 11 | 815.8 | 18.2 | 38360 | 26390 | 18980 |
| 2011 | 12 | 823.6 | 20 | 40710 | 27460 | 23490 |
| 2012 | 1 | 823.4 | 18.8 | 38490 | 25090 | 20950 |
| 2012 | 2 | 820.5 | 20.5 | 38050 | 25510 | 19460 |
| 2012 | 3 | 817.3 | 21 | 39310 | 24870 | 19750 |
| 2012 | 4 | 876.6 | 25.7 | 43270 | 30890 | 21550 |
| 2012 | 5 | 950.6 | 25.7 | 56100 | 39170 | 27910 |
| 2012 | 6 | 1051.5 | 25 | 63350 | 41560 | 34080 |
| 2012 | 7 | 1097.1 | 27 | 57650 | 38490 | 27510 |
| 2012 | 8 | 1063.5 | 23 | 63160 | 40450 | 30250 |
| 2012 | 9 | 976.4 | 24.8 | 47800 | 35890 | 24190 |
| 2012 | 10 | 898.4 | 25.9 | 47600 | 33650 | 19980 |
| 2012 | 11 | 844.1 | 28.5 | 45310 | 29810 | 21620 |
| 2012 | 12 | 788 | 27.3 | 40500 | 29120 | 22750 |
| 2013 | 1 | 837.3 | 31.3 | 49620 | 32880 | 24020 |
| 2013 | 2 | 804.9 | 34.2 | 46730 | 29990 | 24020 |
| 2013 | 3 | 843.1 | 29.3 | 47320 | 34650 | 24130 |
| 2013 | 4 | 867.7 | 28.7 | 51050 | 34370 | 24920 |
| 2013 | 5 | 925 | 30.1 | 56110 | 37130 | 26090 |
| 2013 | 6 | 1025.1 | 32.5 | 58240 | 36450 | 28900 |
| 2013 | 7 | 1087.4 | 28.5 | 66250 | 44360 | 34990 |
| 2013 | 8 | 1028.6 | 27.8 | 67850 | 47690 | 31920 |
| 2013 | 9 | 997.4 | 28.5 | 52040 | 37330 | 25590 |
| 2013 | 10 | 873.9 | 27.6 | 49370 | 33240 | 24240 |
| 2013 | 11 | 855.6 | 30.5 | 52370 | 34070 | 23250 |
| 2013 | 12 | 799.6 | 28.2 | 44010 | 30800 | 21540 |
| 2014 | 1 | 837.2 | 26.4 | 46340 | 30080 | 23610 |
| 2014 | 2 | 815.8 | 26.2 | 45820 | 31490 | 26090 |
| 2014 | 3 | 842.4 | 23.9 | 44760 | 29820 | 21330 |
| 2014 | 4 | 868.4 | 24.1 | 45960 | 32420 | 22770 |
| 2014 | 5 | 929.4 | 23.9 | 49470 | 32030 | 27520 |
| 2014 | 6 | 1030.7 | 23.4 | 58020 | 42470 | 30330 |
| 2014 | 7 | 1081.9 | 21.1 | 58820 | 38570 | 29210 |
| 2014 | 8 | 1106.9 | 23.3 | 54890 | 35590 | 28640 |
| 2014 | 9 | 996 | 21.1 | 53980 | 38660 | 24750 |

… (135 more rows in the original file)

**Sheet: Price index**

| Finance escalation index (annual average; 2026 is the budget estimate) |   |
|---|---|
| Year | Index |
| 2010 | 218.1 |
| 2011 | 224.9 |
| 2012 | 229.6 |
| 2013 | 233 |
| 2014 | 236.7 |
| 2015 | 237 |
| 2016 | 240 |
| 2017 | 245.1 |
| 2018 | 251.1 |
| 2019 | 255.7 |
| 2020 | 258.8 |
| 2021 | 271 |
| 2022 | 292.7 |
| 2023 | 304.7 |
| 2024 | 313.7 |
| 2025 | 322.1 |
| 2026 | 330 |

## 08\_Northfield\_quote\_Q-2616\_alum.pdf

[Open the file](inputs/08_Northfield_quote_Q-2616_alum.pdf) · PDF, 3 KB

```
Q-2616, Northfield Lake Restoration LLC
Page 1
Northfield Lake Restoration LLC
Quote Q-2616, July 14, 2026. Valid 270 days.
For: Hudson & Eastern Water Company, Vanderkill Reservoir sediment phosphorus inactivation
Scope
Supply and placement of aluminum by GPS-guided barge over soft sediment deeper than 10 m. Zone 1
(deep basin, 1.15 km²) and Zone 2 (10 to 14 m, 1.45 km²) may be ordered together or separately, in the
same season or different seasons.
Dose
15 g of aluminum for each gram of mobile phosphorus in the top 10 cm of the area treated, based on the
Owner's latest cores and updated before placement. At this dose we have measured 70% to 90% of the
mobile phosphorus in the treated area bound permanently. Use 80% for planning. Phosphorus that settles
after placement is not bound.
Price
Line
Description
Unit
Price (2026 dollars)
1
Mobilization and demobilization
Each season
$350,000
2
Base bid. Aluminum sulfate, placed
kg aluminum
$27.00
3
Alternate 1. Aluminum sulfate with sodium aluminate, 2:1 by
volume, placed (in place of line 2)
kg aluminum
$44.00
Schedule
Allow 20 months from written authorization to placement: 12 months for coring, dose design and permit, then
supply contracts and the spring window (April to early June). Authorization by October 2026 gives spring
2028. We do not hold standby capacity for emergency work.
Terms
Prices exclude permits and monitoring. Owner to confirm that the formulation ordered suits the receiving
water. No performance guarantee is given on reservoir phosphorus. Payment 30% on mobilization, balance
on completion.
Estimator: R. Haldane, Northfield Lake Restoration LLC, Glens Falls, NY
```

## 09\_Tilford\_plant\_term\_sheet.pdf

[Open the file](inputs/09_Tilford_plant_term_sheet.pdf) · PDF, 3 KB

```
Tilford term sheet, draft 5
Page 1
Village of Tilford wastewater plant upgrade: term sheet
Prepared by Roy Sims, Watershed Agreements. Draft 5, August 19, 2026. Not signed.
Works
Tertiary filtration with two-point chemical addition at the Village plant. Effluent total phosphorus falls from
about 1.26 mg/L to 0.15 mg/L, written into the Village's discharge permit as an annual average limit.
Money
Item
2026 dollars
Capital cost of the works
$14.0 million
State water quality grant, 45%
$6.3 million
Company contribution with the grant
$7.7 million
Company share of added operating cost, from first year in service
$120,000 a year
The Village will not contribute capital. The Company pays its contribution in two equal parts, in the two
calendar years before the upgraded plant enters service.
Timing
With signature by March 31, 2027 the upgraded plant is in service on January 1, 2030 and the Company
pays in 2028 and 2029. Design and bidding take all of 2027 and the works cannot be brought forward.
The grant award (ref. WQ-25-0873) lapses if the agreement is not signed by March 31, 2027. The program
has no later round announced. A later upgrade should be costed at the full $14.0 million, with the same
three-year lead.
Village flow
Flow has grown slowly with new sewer connections and is expected to reach the permitted 0.44 million
gallons a day in 2030. The permit caps it there. Without the upgrade, effluent strength stays as it is now.
```

## 10\_Oxbow\_quote\_oxygenation.pdf

[Open the file](inputs/10_Oxbow_quote_oxygenation.pdf) · PDF, 2 KB

```
Oxbow 26-0417
Page 1
Oxbow Aeration Systems, Inc.
Budget proposal 26-0417, May 5, 2026. Vanderkill Reservoir deep-water oxygenation
System
Shore-based oxygen supply, two line diffusers of 1,150 m each along the deep basin, designed to hold 4
mg/L at 1 m above the bottom through the stratified season.
Performance
Expected cut in sediment phosphorus release is 60% in each year the system runs. The effect ends in the
year it is switched off. The mobile phosphorus stays in the sediment.
Cost, 2026 dollars
Item
Amount
Installed system, paid in the year before first operation
$6.8 million
Oxygen, power, service and planned replacement of parts
$450,000 a year
Schedule
First operating season is 2029 with an order by June 2027.
```

## 11\_FS-14\_planning\_basis\_and\_slates.xlsx

[Open the file](inputs/11_FS-14_planning_basis_and_slates.xlsx) · Excel workbook, 10 KB

**Sheet: Planning basis**

| FS-14 Long-range option comparison: planning basis |   |
|---|---|
| Corporate Finance, L. Vasquez. Issue 6, April 2026. Extract for source water options |   |
| Item | Basis |
| Measure | Present cost to the Company, in 2026 dollars. Where the outcome is uncertain, the expected (probability-weighted) present cost. |
| Costs counted | Water-quality-driven treatment costs at the Vanderkill plant, source water measures (capital and operating), and any DAF plant and interim measures. Nothing else. |
| Period | 2027 to 2066. Cost in the year it is spent. No residual value. |
| Cost estimates | Enter in 2026 dollars, without escalation. |
| Discount rate | Company after-tax cost of capital, 7.30% nominal. General escalation in the long-range plan is 2.35% a year. |
| Discounting date | Discount to 2026. A 2027 cost is one year out. |
| Cancelled works | If a DAF order is issued, source water capital works not yet started are cancelled. Works under way are finished, and operating programmes in place continue. |

**Sheet: Capital envelope**

| Source water protection capital, Vanderkill system (million 2026 dollars) |   |   |
|---|---|---|
| Filing period | Limit | Status |
| 2028-2032 | 14 | Limit agreed with the Public Service Commission staff for the 2028 filing. Total over the five years. Covers alum, oxygenation and the Tilford contribution. No carry-over in or out. |
| 2033-2037 | 16 | Planning figure only |
| 2038 onward | 16 | Planning figure only, each five-year period |
| Farm programme | n/a | Operating expense, outside the envelope |

**Sheet: Candidate slates**

| Slates screened with Source Water Planning, August 2026 (million 2026 dollars) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Alum at 2024 core average for both zones, Northfield Q-2616 line 1 + line 2. First pass only, no reservoir modelling behind these. |   |   |   |   |   |   |   |
| Slate | Measures | Tilford contribution | Alum | Oxygenation | Capital 2028-2032 | Within 14.0? | Farm programme per year |
| A | No programme | 0 | 0 | 0 | 0 | Yes | 0 |
| B | Tilford upgrade in service 2030, with grant | 7.7 | 0 | 0 | 7.7 | Yes | 0 |
| C | Tilford 2030 with grant, then alum both zones spring 2031 | 7.7 | 5.1 | 0 | 12.8 | Yes | 0 |
| D | Alum both zones spring 2028 | 0 | 5.1 | 0 | 5.1 | Yes | 0 |
| E | Oxygenation from 2029 and full farm programme from 2028 | 0 | 0 | 6.8 | 6.8 | Yes | 0.62 |
| F | Alum both zones spring 2028 and core farm programme from 2028 | 0 | 5.1 | 0 | 5.1 | Yes | 0.33 |

## 12\_RE\_Vanderkill\_programme\_timing.eml

[Open the file](inputs/12_RE_Vanderkill_programme_timing.eml) · email, 2 KB

```
From: Carolyn Maldonado <c.maldonado@hudsoneasternwater.com>
To: Igor Fox <i.fox@hudsoneasternwater.com>, <>
Cc: Layla Vasquez <l.vasquez@hudsoneasternwater.com>, <>
Date: Wed, 02 Sep 2026 16:21:08 -0400
Subject: RE: Vanderkill programme timing

All,

Thanks. I am not going to settle this by email. I will ask Resource Economics
to build the model and we will work from that.

Two dates drive it. Northfield needs an authorization in October for a spring
2028 slot, and Roy needs a yes or no on Tilford before March 31. The filing has
to list dated works. Commission staff will not accept "alum if needed" as a
line item. Anything we show for 2033 and later can be changed at the next
filing.

Carolyn

-----Original Message-----
From: Wayne Soto
Sent: Wednesday, September 2, 2026 1:47 PM
Subject: RE: Vanderkill programme timing

I do not see the rush. Raw water phosphorus averaged about 20 in 2016 and about
21 last year. We have had one bad summer in thirty-some years
and it went away by itself. On average-year loads nothing crosses 35 for
decades. If it starts to climb we will see it on the monthly samples and can
call Northfield then.

I would also like to keep the capital for the filter gallery if it is going
spare.

Wayne

-----Original Message-----
From: Roy Sims
Sent: Wednesday, September 2, 2026 11:05 AM
Subject: RE: Vanderkill programme timing

The Village board votes in February. They have asked twice whether we are
serious. Tilford is close to half of the phosphorus in an average year and it is
the only piece with State money on it. If we let the grant go I do not expect to
see it again.

Roy

-----Original Message-----
From: Igor Fox
Sent: Wednesday, September 2, 2026 9:32 AM
Subject: Vanderkill programme timing

Morning. My memo of August 27 has the model structure. My preference is Slate C:
Tilford first, alum the year after over both zones. Finance has it inside
the envelope at 12.8.

Igor
```
