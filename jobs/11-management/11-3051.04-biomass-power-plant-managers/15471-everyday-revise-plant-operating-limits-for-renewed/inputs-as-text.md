# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DCS\_Tag\_List\_2026-10-09.xlsx

[Open the file](inputs/DCS_Tag_List_2026-10-09.xlsx) · Excel workbook, 7 KB

**Sheet: Tag list**

| Cedar Flat DCS: tags used by OPS-100 Tables 1 and 2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Issued by J. Reynolds, I&amp;C Technician, 10/09/2026. Settings as loaded from OPS-100 Rev 6. September averages exclude start-up and shutdown hours. |   |   |   |   |   |   |   |   |
| Tag | Description | Units | Averaging | Display resolution | Display range | Alarm loaded | Action loaded | September 2026 average |
| FI-1010.24B | Main steam flow | klb/h | 24-h block | 0.1 | 0 – 50 | H 40.6 | H 41.9 | 37.7 |
| UY-1015.24B | Boiler heat input, HHV (steam flow × UY-1015.K) | MMBtu/h | 24-h block | 0.1 | 0 – 80 | H 64.6 | H 66.6 | 59.9 |
| UY-1015.K | Heat-to-steam ratio constant | MMBtu/klb | fixed entry | 0.001 | – | – | – | 1.59 |
| PI-1012 | Main steam pressure | psig | 1-min | 1 | 0 – 900 | H 675 | H 690 | 650 |
| TI-1013 | Main steam temperature | °F | 1-min | 1 | 0 – 1,000 | H 775 | H 790 | 748 |
| LI-1005 | Drum level | in. from NWL | instant | 0.1 | -10 – +10 | ±4.0 | ±6.0 (trip) | 0.1 |
| PI-2003 | Furnace draft | in. w.c. | instant | 0.01 | -2 – +2 | H +0.05 | H +0.50 (trip) | -0.14 |
| AI-2040 | Economizer outlet O2 | % wet | 15-min | 0.1 | 0 – 21 | L 4.0 | L 3.5 | 6.3 |
| TI-4201 | Furnace temperature, SNCR zone | °F | 15-min | 1 | 0 – 2,400 | L 1,625 / H 1,925 | L 1,600 / H 1,950 | 1768 |
| FI-4210.3H | Urea solution injection rate, 7.5% solution | gph | 3-h rolling | 0.1 | 0 – 30 | H 19.9 | H 20.5 | 11.5 |
| PDI-5010 | Multiclone differential pressure | in. w.c. | 1-h | 0.01 | 0 – 10 | L 2.10 | L 2.04 | 3.24 |
| TI-5105 | ESP inlet gas temperature | °F | 15-min | 1 | 0 – 800 | H 450 | H 475 | 371 |
| JI-5200.24B | ESP total secondary power, fields 1 + 2 | kW | 24-h block | 0.1 | 0 – 40 | L 12.4 | L 12.1 | 16.7 |
| JI-5200.30D | ESP total secondary power, fields 1 + 2 | kW | 30-day rolling | 0.1 | 0 – 40 | not alarmed | not alarmed | 16.7 |
| XI-5201/5202 | ESP field in service | count | instant | 1 | 0 – 2 | 1 of 2 | – | 2 |
| JI-7001 | Gross generation | MW | 1-h | 0.01 | 0 – 5 | H 4.10 | H 4.20 | 3.67 |
| NOX-RATE.3H | NOx emission rate, as NO2 | lb/MMBtu | 3-h rolling | 0.001 | 0 – 0.500 | H 0.108 | H 0.114 | 0.094 |
| NOX-RATE.24B | NOx emission rate, as NO2 | lb/MMBtu | 24-h block | 0.001 | 0 – 0.500 | not alarmed | not alarmed | 0.094 |
| NOX-MASS.3H | NOx mass emissions, as NO2 | lb/h | 3-h rolling | 0.1 | 0 – 40 | H 7.2 | H 7.6 | 5.6 |
| NOX-MASS.24B | NOx mass emissions, as NO2 | lb/h | 24-h block | 0.1 | 0 – 40 | not alarmed | not alarmed | 5.6 |
| CO-CORR.3H | CO concentration | ppmvd @ 3% O2 | 3-h rolling | 1 | 0 – 1,000 | H 360 | H 380 | 205 |
| CO-CORR.24B | CO concentration | ppmvd @ 3% O2 | 24-h block | 1 | 0 – 1,000 | not alarmed | not alarmed | 205 |
| CO-MASS.24B | CO mass emissions | lb/h | 24-h block | 0.1 | 0 – 80 | not alarmed | not alarmed | 9.6 |
| OPAC.6M | Stack opacity | % | 6-min block | 0.1 | 0 – 100 | H 18.0 | H 19.0 | 3.4 |
| OPAC.DAY | Stack opacity | % | daily block | 0.1 | 0 – 100 | not alarmed | not alarmed | 3.4 |

## OPS-100\_Rev6\_Operating\_Performance\_Specification.docx

[Open the file](inputs/OPS-100_Rev6_Operating_Performance_Specification.docx) · Word document, 46 KB

**OPS-100 Operating Performance Specification**

Boiler B-1, emission controls, fuel and ash handling, and standby engines

| **Document** | **Revision** | **Effective**     | **Plant**                                            | **Owner**                  | **Permit in force**                |
|--------------|--------------|-------------------|------------------------------------------------------|----------------------------|------------------------------------|
| OPS-100      | 6            | November 17, 2025 | Cedar Flat Biomass Power Plant, Calaveras County, CA | Cedar Flat Renewables, LLC | PTO 21-0417, Calaveras County APCD |

#### 1 Purpose and scope

This specification sets the ranges, alarms and limits to which the Cedar Flat plant is run. It carries every operating, monitoring and reporting requirement of Permit to Operate PTO 21-0417 that the shift crew, yard crew or plant office must act on, together with the operating limits the plant has set for its own equipment. Boiler water chemistry and wastewater are in OPS-200.

#### 2 Responsibilities

- Plant Manager: owns this specification, reviews it against the permit at each permit action and after each source test, and prepares revisions.

- Environmental Compliance Manager: checks each revision against the permit before issue.

- Vice President, Operations: approves each revision.

- I&C Technician: loads alarm and action settings from Tables 1 and 2 into the DCS. Settings are loaded only from an approved revision.

- Shift operators: run inside the normal ranges and respond as in Section 5.

#### 3 How limits are set

3.1 Units. A regulatory limit is stated in the units and averaging period of the permit condition, on the DCS tag that has that averaging period. Where the tag reads in other units, the limit is converted with EPA Method 19 and the constants given in the permit.

3.2 Margins. Alarm and action settings are taken from the regulatory limit as follows.

| **Table**              | **Alarm, maximum limit** | **Action, maximum limit** | **Alarm, minimum limit** | **Action, minimum limit** |
|------------------------|--------------------------|---------------------------|--------------------------|---------------------------|
| 1 Process              | 95% of limit             | 98% of limit              | 105% of limit            | 102% of limit             |
| 2 Continuous emissions | 90% of limit             | 95% of limit              | –                        | –                         |

3.3 Rounding. Carry the limit unrounded through the margin calculation. Then round the limit, the alarm and the action setting each to the display resolution of the tag, always toward the safe side: down for a maximum, up for a minimum.

3.4 Two limits on one line. The more restrictive one governs. The Basis column cites both.

3.5 Tighter settings. A plant setting that is already tighter than the permit requires is kept. A setting whose permit condition has been withdrawn is kept as an operating setting, its regulatory limit becomes “none” and its basis “Operating”.

3.6 Normal range. The normal range lies wholly inside the alarm setting. It must be a range the plant can hold while every other line is also in its normal range.

3.7 Tables 3, 4 and 5 state the requirement itself, with no alarm margin. Quantities that depend on source test results (lines 1, 3, 10, 13 and 28) are recalculated after each accepted source test.

#### 4 Specification tables

##### Table 1 Process operation

| **Line** | **Parameter**                       | **Tag**      | **Units and averaging** | **Normal operation** | **Alarm**         | **Action limit**  | **Regulatory limit** | **Basis**                                    | **Rev** |
|----------|-------------------------------------|--------------|-------------------------|----------------------|-------------------|-------------------|----------------------|----------------------------------------------|---------|
| 1        | Main steam flow                     | FI-1010.24B  | klb/h, 24-h block       | 36.0 – 40.0          | H 40.6            | H 41.9            | max 42.7             | PTO 21-0417 Cond. 11 (68.0 MMBtu/h ÷ line 3) | 6       |
| 2        | Boiler heat input, HHV              | UY-1015.24B  | MMBtu/h, 24-h block     | 57.0 – 63.5          | H 64.6            | H 66.6            | max 68.0             | PTO 21-0417 Cond. 11                         | 3       |
| 3        | Heat-to-steam ratio constant        | UY-1015.K    | MMBtu/klb               | 1.590 (fixed)        | –                 | –                 | as tested            | PTO 21-0417 Cond. 12; Aug 2025 source test   | 6       |
| 4        | Main steam pressure                 | PI-1012      | psig, 1-min             | 640 – 660            | H 675             | H 690             | none                 | Operating; drum relief set 725               | 2       |
| 5        | Main steam temperature              | TI-1013      | °F, 1-min               | 735 – 760            | H 775             | H 790             | none                 | Operating; turbine inlet                     | 2       |
| 6        | Drum level                          | LI-1005      | in. from NWL            | -2.0 – +2.0          | ±4.0              | ±6.0 (trip)       | none                 | Operating; boiler maker                      | 2       |
| 7        | Furnace draft                       | PI-2003      | in. w.c.                | -0.25 – -0.05        | H +0.05           | H +0.50 (trip)    | none                 | Operating; boiler maker                      | 2       |
| 8        | Economizer outlet O2                | AI-2040      | % wet, 15-min           | 5.0 – 7.5            | L 4.0             | L 3.5             | none                 | Operating; CO control                        | 4       |
| 9        | Furnace temperature, SNCR zone      | TI-4201      | °F, 15-min              | 1,650 – 1,900        | L 1,625 / H 1,925 | L 1,600 / H 1,950 | none                 | Operating; urea off below L action           | 4       |
| 10       | Urea solution (7.5%) injection rate | FI-4210.3H   | gph, 3-h rolling        | 10.0 – 14.0          | H 19.9            | H 20.5            | max 21.0             | PTO 21-0417 Cond. 18; Aug 2025 source test   | 6       |
| 11       | Multiclone differential pressure    | PDI-5010     | in. w.c., 1-h           | 2.50 – 4.50          | L 2.10            | L 2.04            | min 2.00             | PTO 21-0417 Cond. 15                         | 3       |
| 12       | ESP inlet gas temperature           | TI-5105      | °F, 15-min              | 330 – 420            | H 450             | H 475             | none                 | Operating; ESP maker                         | 2       |
| 13       | ESP total secondary power           | JI-5200.24B  | kW, 24-h block          | 13.0 – 19.0          | L 12.4            | L 12.1            | min 11.8             | PTO 21-0417 Cond. 16; Aug 2025 source test   | 6       |
| 14       | ESP fields in service               | XI-5201/5202 | count                   | 2 of 2               | 1 of 2            | –                 | none                 | Operating                                    | 2       |
| 15       | Gross generation                    | JI-7001      | MW, 1-h                 | 3.40 – 3.90          | H 4.10            | H 4.20            | none                 | Operating; generator nameplate               | 2       |

##### Table 2 Continuous emissions (CEMS and COMS)

| **Line** | **Parameter**           | **Tag**     | **Units and averaging**    | **Normal operation** | **Alarm** | **Action limit** | **Regulatory limit** | **Basis**                              | **Rev** |
|----------|-------------------------|-------------|----------------------------|----------------------|-----------|------------------|----------------------|----------------------------------------|---------|
| 16       | NOx emission rate       | NOX-RATE.3H | lb/MMBtu, 3-h rolling      | 0.085 – 0.105        | H 0.108   | H 0.114          | max 0.120            | PTO 21-0417 Cond. 13(a)                | 3       |
| 17       | NOx mass emissions      | NOX-MASS.3H | lb/h, 3-h rolling          | 5.0 – 6.6            | H 7.2     | H 7.6            | max 8.1              | PTO 21-0417 Cond. 13(a)                | 3       |
| 18       | CO concentration        | CO-CORR.3H  | ppmvd @ 3% O2, 3-h rolling | 150 – 300            | H 360     | H 380            | max 400              | PTO 21-0417 Cond. 13(b)                | 3       |
| 19       | Stack opacity, 6-minute | OPAC.6M     | %, 6-min block             | 1.0 – 8.0            | H 18.0    | H 19.0           | max 20.0             | PTO 21-0417 Cond. 14; 40 CFR 60.43c(c) | 3       |

NOx is reported as NO2. Start-up and shutdown hours within lines 39 and 40 are left out of the averages for lines 16 to 19.

##### Table 3 Emissions verified by source test

| **Line** | **Pollutant**                  | **Units** | **Method**   | **Limit** | **Last result (Aug 2025)** | **Basis**                                                          | **Rev** |
|----------|--------------------------------|-----------|--------------|-----------|----------------------------|--------------------------------------------------------------------|---------|
| 20       | PM, filterable                 | lb/MMBtu  | EPA 5        | 0.030     | 0.0104                     | PTO 21-0417 Cond. 13(c); 40 CFR 60.43c(e); 40 CFR 63 Subpt. JJJJJJ | 6       |
| 21       | PM10, filterable + condensable | lb/h      | EPA 201A/202 | 2.7       | 1.22                       | PTO 21-0417 Cond. 13(d)                                            | 6       |
| 22       | SO2                            | lb/MMBtu  | EPA 6C       | 0.025     | 0.007                      | PTO 21-0417 Cond. 13(e)                                            | 6       |
| 23       | VOC, as methane                | lb/MMBtu  | EPA 25A/18   | 0.020     | 0.005                      | PTO 21-0417 Cond. 13(f)                                            | 6       |

##### Table 4 Fuel, ash, yard and engines

| **Line** | **Item**                                                      | **How checked**                      | **Requirement at this plant**                                                                                                                                                                                      | **Basis**                                                          | **Rev** |
|----------|---------------------------------------------------------------|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|---------|
| 24       | Permitted wood fuels                                          | Receiving ticket                     | Forest thinnings and slash; mill residue (bark, chips, sawdust); orchard removals and prunings; untreated urban wood, including pallets, crates, dimensional lumber offcuts, and unpainted plywood and OSB offcuts | PTO 21-0417 Cond. 5                                                | 4       |
| 25       | Untreated urban wood share of fuel fired                      | Scale-house report, dry weight       | Not more than 25% in any calendar quarter                                                                                                                                                                          | PTO 21-0417 Cond. 7                                                | 3       |
| 26       | Prohibited materials                                          | Inspection at tipper                 | No painted, stained, pressure-treated or creosoted wood; no tires, plastics or municipal refuse                                                                                                                    | PTO 21-0417 Cond. 6                                                | 3       |
| 27       | Load inspection and supplier certification                    | Tipper log; supplier file            | Every load inspected before it goes to the pile; certification on file for each supplier, renewed yearly                                                                                                           | PTO 21-0417 Cond. 8                                                | 3       |
| 28       | Wood fuel fired, rolling 12 months                            | Scale-house report, BDT              | Not more than 33,450 BDT                                                                                                                                                                                           | PTO 21-0417 Cond. 11 (570,000 MMBtu at 8,520 Btu/lb dry, Aug 2025) | 6       |
| 29       | Propane share of annual heat input                            | Propane meter FQ-2101                | Not more than 10%; start-up and flame stabilization only                                                                                                                                                           | PTO 21-0417 Cond. 9                                                | 3       |
| 30       | Ash moisture at load-out                                      | Grab sample, each truck              | At least 20% by weight                                                                                                                                                                                             | PTO 21-0417 Cond. 26                                               | 3       |
| 31       | Ash silo vent filter differential pressure                    | Local gauge PDI-6105, once per shift | 0.5 – 8.0 in. w.c. while silo is being filled                                                                                                                                                                      | PTO 21-0417 Cond. 27                                               | 3       |
| 32       | Haul trucks and visible emissions other than the boiler stack | Yard walkdown, daily                 | Ash and fuel trucks covered; visible emissions not over 20% opacity for more than 3 min in any hour                                                                                                                | PTO 21-0417 Cond. 4, 28                                            | 3       |
| 33       | Pile reclaim in high wind                                     | Yard anemometer WI-9001              | Stop dozer reclaim when the 15-min average is above 25 mph                                                                                                                                                         | PTO 21-0417 Cond. 28                                               | 3       |
| 34       | Paved yard road sweeping                                      | Yard log                             | At least twice each operating week                                                                                                                                                                                 | PTO 21-0417 Cond. 28                                               | 3       |
| 35       | Fuel pile height                                              | Yard walkdown, weekly                | Not more than 25 ft                                                                                                                                                                                                | County Fire Marshal letter, 03/12/2019 (outside the PTO)           | 2       |
| 36       | Emergency generator EG-1, maintenance and testing             | Hour meter                           | Not more than 50 h per calendar year                                                                                                                                                                               | PTO 21-0417 Cond. 30                                               | 3       |
| 37       | Fire pump engine FP-1, testing                                | Hour meter                           | 30 min each week (NFPA 25); no other non-emergency running                                                                                                                                                         | PTO 21-0417 Cond. 31                                               | 3       |
| 38       | Diesel fuel, EG-1 and FP-1                                    | Delivery ticket                      | CARB diesel, not more than 15 ppm sulfur                                                                                                                                                                           | PTO 21-0417 Cond. 32                                               | 3       |

##### Table 5 Start-up, monitoring, testing and reporting

| **Line** | **Item**                                      | **How checked**       | **Requirement at this plant**                                             | **Basis**                                | **Rev** |
|----------|-----------------------------------------------|-----------------------|---------------------------------------------------------------------------|------------------------------------------|---------|
| 39       | Cold start-up, first fire to 21.0 klb/h steam | Shift log             | Not more than 16 h                                                        | PTO 21-0417 Cond. 17                     | 3       |
| 40       | Shutdown, last wood feed to fans off          | Shift log             | Not more than 4 h                                                         | PTO 21-0417 Cond. 17                     | 3       |
| 41       | ESP energized on start-up                     | TI-5105               | By the time inlet gas reaches 300 °F                                      | PTO 21-0417 Cond. 16                     | 3       |
| 42       | Urea injection placed in service              | TI-4201               | When the SNCR zone reaches 1,650 °F                                       | PTO 21-0417 Cond. 18                     | 4       |
| 43       | CEMS and COMS data availability               | CEMS quarterly report | At least 90% of boiler operating hours per calendar quarter, each monitor | PTO 21-0417 Cond. 20                     | 3       |
| 44       | NOx monitor daily drift, corrective action    | CEMS daily report     | Above 5.0% of span                                                        | PTO 21-0417 Cond. 21                     | 3       |
| 45       | CO monitor daily drift, corrective action     | CEMS daily report     | Above 10.0% of span                                                       | PTO 21-0417 Cond. 21                     | 3       |
| 46       | O2 monitor daily drift, corrective action     | CEMS daily report     | Above 1.0% O2                                                             | PTO 21-0417 Cond. 21                     | 3       |
| 47       | Cylinder gas audit                            | CEMS QA file          | Each quarter without a RATA; within ±15%                                  | PTO 21-0417 Cond. 21                     | 3       |
| 48       | Relative accuracy test audit (RATA)           | CEMS QA file          | Once a year; not more than 20% of the reference method                    | PTO 21-0417 Cond. 21                     | 3       |
| 49       | Boiler tune-up                                | Maintenance file      | Every 24 months                                                           | PTO 21-0417 Cond. 24; 40 CFR 63.11223(b) | 3       |
| 50       | Compliance source test                        | Test report           | Once every 12 months, at 90% or more of maximum heat input                | PTO 21-0417 Cond. 22                     | 3       |
| 51       | Source test notice and protocol               | Letter to District    | At least 30 days before the test                                          | PTO 21-0417 Cond. 23                     | 3       |
| 52       | Source test report                            | Letter to District    | Within 45 days after the test                                             | PTO 21-0417 Cond. 23                     | 5       |
| 53       | Record retention                              | Plant file server     | 3 years                                                                   | PTO 21-0417 Cond. 33                     | 3       |
| 54       | Breakdown or excess emission, first notice    | Phone to District     | By 10:00 on the next business day                                         | PTO 21-0417 Cond. 34                     | 3       |
| 55       | Breakdown, written report                     | Letter to District    | Within 10 days after correction                                           | PTO 21-0417 Cond. 34                     | 3       |
| 56       | Quarterly CEMS and excess emission report     | Letter to District    | Within 30 days after quarter end                                          | PTO 21-0417 Cond. 35                     | 3       |
| 57       | Annual compliance report                      | Letter to District    | By March 1                                                                | PTO 21-0417 Cond. 36                     | 3       |
| 58       | Permit posting                                | Control room wall     | Current copy of PTO 21-0417 posted                                        | PTO 21-0417 Cond. 3                      | 3       |

#### 5 Operator response

5.1 Alarm. Acknowledge, find the cause and correct it. Note the cause and the time in the shift log.

5.2 Action limit. Start correcting at once. If the reading is not back inside the alarm setting within one hour, cut wood feed in steps of 2 klb/h steam until it is, and call the Plant Manager.

5.3 Regulatory limit. Cut load to minimum stable fire. Call the Plant Manager and the Environmental Compliance Manager, and give first notice to the District as in line 54.

5.4 Monitor out of service. Log start and end times. Hours lost count against line 43.

#### 6 Document control

6.1 Line numbers are used on DCS graphics and in shift logs and are never reused or shifted. A new line takes the number of the line it follows plus a letter (for example 14A).

6.2 The Rev column shows the revision in which the parameter, range, setting, limit or requirement last changed. A change of citation alone does not change it.

6.3 Each revision goes out with a completed form OPS-F-12, Compliance Review Matrix.

##### Revision history

| **Rev** | **Effective** | **Change**                                                                                                                            |
|---------|---------------|---------------------------------------------------------------------------------------------------------------------------------------|
| 0       | 04/06/2015    | First issue, commercial operation                                                                                                     |
| 1       | 10/03/2016    | Yard and ash lines added                                                                                                              |
| 2       | 05/20/2019    | Process ranges reset after turbine overhaul; fuel pile height added                                                                   |
| 3       | 12/13/2021    | Rewritten for PTO 21-0417                                                                                                             |
| 4       | 09/18/2023    | O2, SNCR zone temperature and urea start setpoint revised after injector relocation; plywood and OSB offcuts added to permitted fuels |
| 5       | 12/02/2024    | Source test report deadline corrected to 45 days                                                                                      |
| 6       | 11/17/2025    | Lines 1, 3, 10, 13, 20 to 23 and 28 updated from August 2025 source test                                                              |

##### Approval

|          | **Name**        | **Title**                        | **Signature**       | **Date**   |
|----------|-----------------|----------------------------------|---------------------|------------|
| Prepared | Tunde Duncan    | Plant Manager                    | signed, T. Duncan   | 11/10/2025 |
| Checked  | Cheryl Lockhart | Environmental Compliance Manager | signed, C. Lockhart | 11/12/2025 |
| Approved | Opal Rahman     | Vice President, Operations       | signed, O. Rahman   | 11/14/2025 |

## OPS-F-12\_Compliance\_Review\_Matrix\_blank.xlsx

[Open the file](inputs/OPS-F-12_Compliance_Review_Matrix_blank.xlsx) · Excel workbook, 9 KB

**Sheet: A Spec to permit**

| OPS-F-12  Compliance Review Matrix |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Sheet A: one row for every specification line, in line order, then one row for every line added. |   |   |   |   |   |   |   |   |   |
| Specification and new revision: |   |   |   |   |   |   |   |   |   |
| Permit reviewed against: |   |   |   |   |   |   |   |   |   |
| Source test used: |   |   |   |   |   |   |   |   |   |
| Reviewer and date: |   |   |   |   |   |   |   |   |   |
| Line | Parameter or item | Current setting or requirement | New permit condition | Permit requirement, as written | Limit in specification units | Calculation or source | Finding | New setting or requirement | Remarks |

**Sheet: B Permit to spec**

| OPS-F-12  Compliance Review Matrix |   |   |   |
|---|---|---|---|
| Sheet B: one row for every numbered permit condition. |   |   |   |
| Specification and new revision: |   |   |   |
| Permit reviewed against: |   |   |   |
| Source test used: |   |   |   |
| Reviewer and date: |   |   |   |
| Permit condition | Subject | Specification line(s) | How covered, if not by a specification line |

## PTO\_26-0417\_Permit\_to\_Operate.pdf

[Open the file](inputs/PTO_26-0417_Permit_to_Operate.pdf) · PDF, 53 KB

```
--- page 1 of 5 ---
CALAVERAS COUNTY AIR POLLUTION CONTROL DISTRICT
San Andreas, California
October 5, 2026
Ms. Cheryl Lockhart, Environmental Compliance Manager
Potrero Point Operating Services, Inc.
San Francisco, California
Subject: Renewed Permit to Operate PTO 26-0417, Cedar Flat Biomass Power Plant
Dear Ms. Lockhart:
The District has completed its review of your renewal application of March 27, 2026, and your comments of
August 31, 2026, on the draft. Permit to Operate PTO 26-0417 is enclosed. It takes effect at 00:00 on November
1, 2026, and replaces PTO 21-0417 from that time. PTO 21-0417 stays in force until then.
Conditions have been renumbered throughout. Please do not carry over condition numbers from the earlier
permit.
The District has accepted the source test of August 18, 2026 (Report SV-26-0918, Sierra Vista Emissions
Testing) as a compliant test at representative load. It is the most recent compliant source test for Conditions 14,
15, 21 and 23 from the effective date until the next test is accepted.
A request for a hearing on any condition must reach the District within 30 days of this letter.
Marilyn Cruz
Air Quality Engineer II
Enclosure: PTO 26-0417
cc: Caleb Kelley, Cedar Flat Renewables, LLC
PTO 26-0417   Cedar Flat Biomass Power Plant
Page 1 of 5

--- page 2 of 5 ---
PERMIT TO OPERATE PTO 26-0417
Item
Detail
Owner
Cedar Flat Renewables, LLC
Operator
Potrero Point Operating Services, Inc., San Francisco, CA
Facility
Cedar Flat Biomass Power Plant, Old Mill Haul Road, Calaveras County, CA
Facility ID
0417
Effective / expires
November 1, 2026 / October 31, 2031
Replaces
PTO 21-0417
Equipment
Unit
Description
B-1
Traveling-grate spreader stoker boiler, 68.0 MMBtu/h (HHV), wood fired, with propane start-up burner of 18
MMBtu/h. Construction commenced 2013; first fired 2015. Serves a 4.2 MW steam turbine generator.
C-1
Multiclone dust collector, ash reinjection disabled
C-2
Dry electrostatic precipitator, two electrical fields in series
C-3
Selective non-catalytic reduction (SNCR) system, urea solution
S-1
Fly ash silo with bin vent filter
F-1
Wood fuel receiving, storage and reclaim yard
EG-1
Emergency generator, diesel engine, 398 bhp
FP-1
Fire pump, diesel engine, 183 bhp
Part A. General
1.  This permit is effective November 1, 2026. On that date PTO 21-0417 is void.
2.  The equipment shall be kept in good working order and operated as described in the application and this
permit.
3.  A current copy of this permit shall be posted in the control room.
4.  Emissions shall not cause injury, detriment, nuisance or annoyance to any considerable number of persons.
[Health and Safety Code 41700]
5.  Visible emissions from any source other than the B-1 stack shall not be as dark as or darker than 20 percent
opacity for more than three minutes in aggregate in any one hour.
6.  District staff shall be given access to the facility and its records on request.
Part B. Boiler B-1: fuel and load
7.  Wood fuel fired in B-1 is limited to: forest thinnings and slash; mill residue consisting of bark, chips and
sawdust; orchard removals and prunings; and untreated urban wood consisting of pallets, crates and
dimensional lumber.
8.  The following shall not be fired or stored at the facility as fuel: painted, stained, pressure-treated or creosoted
wood; plywood, oriented strand board, particleboard, medium-density fiberboard or any other
resin-bonded wood product; tires; plastics; municipal refuse.
PTO 26-0417   Cedar Flat Biomass Power Plant
Page 2 of 5

--- page 3 of 5 ---
9.  Untreated urban wood shall not exceed 15 percent by weight, dry basis, of the wood fuel fired in any
calendar month.
10.  Each fuel load shall be inspected visually before it is placed in storage. A supplier certification that the fuel
meets Conditions 7 and 8 shall be kept for each supplier and renewed yearly.
11.  Once each calendar quarter a composite sample of the untreated urban wood received in that quarter shall
be analyzed for arsenic, chromium, copper and lead. Results shall be included in the quarterly report.
12.  Propane shall be used in B-1 for start-up and flame stabilization only and shall not supply more than 10
percent of annual heat input.
13.  Heat input to B-1 (HHV) shall not exceed 68.0 MMBtu per hour as a 24-hour block average, nor 540,000
MMBtu in any rolling 12-month period.
14.  Compliance with Condition 13 shall be determined as follows. (a) 24-hour block average: steam flow
multiplied by the ratio of average heat input to average steam flow in the most recent compliant source
test. (b) Rolling 12-month total: bone-dry tons of wood fired multiplied by the average dry-basis higher
heating value in the most recent compliant source test.
15.  The operating load of B-1, measured as steam flow on a 24-hour block average, shall not exceed 110
percent of the average steam flow recorded during the test runs of the most recent compliant source test.
[40 CFR 63 Subpart JJJJJJ, Table 3]
Part C. Boiler B-1: emission limits
16.  Emissions from the B-1 stack shall not exceed the following:
Pollutant
Limit
Averaging or method
(a)
NOx, as NO2
65 ppmvd at 3% O2; and 5.7 lb/h
24-hour block average, CEMS
(b)
CO
0.30 lb/MMBtu; and 20.4 lb/h
24-hour block average, CEMS
(c)
PM, filterable
0.030 lb/MMBtu
Three-run average, EPA Method 5 [40
CFR 60.43c(e); 40 CFR 63 Subpart
JJJJJJ, Table 1]
(d)
PM10, filterable and
condensable
2.4 lb/h
Three-run average, EPA Methods 201A
and 202
(e)
SO2
0.025 lb/MMBtu
Three-run average, EPA Method 6C
(f)
VOC, as methane
0.020 lb/MMBtu
Three-run average, EPA Methods 25A
and 18
(g)
Ammonia (NH3) slip
20 ppmvd at 3% O2
Three-run average, EPA Method
CTM-027
17.  Opacity at the B-1 stack shall not exceed (a) 20 percent as a 6-minute average, except for one 6-minute
period per hour of not more than 27 percent [40 CFR 60.43c(c)], and (b) 10 percent as a daily block
average.
18.  Conversions between concentration and heat-input units shall use EPA Method 19, dry basis, with an
F-factor of 9,240 dscf/MMBtu, 20.9 percent ambient oxygen, 385.3 scf per lb-mole (68 °F), and molecular
weights of 46.01 (NOx as NO2), 28.01 (CO) and 17.03 (NH3).
19.  The NOx and CO limits of Condition 16 and the limits of Condition 17 do not apply during start-up and
shutdown. Start-up begins when fuel is first fired and ends when steam flow reaches 21,000 lb/h, and shall
not exceed 12 hours. Shutdown begins with the last feed of wood and ends when the fans are stopped, and
PTO 26-0417   Cedar Flat Biomass Power Plant
Page 3 of 5

--- page 4 of 5 ---
shall not exceed 4 hours. Start-up and shutdown hours are left out of the averages.
Part D. Boiler B-1: emission controls
20.  The electrostatic precipitator shall be energized no later than the time its inlet gas temperature reaches 250
°F and shall operate whenever wood is fed to B-1.
21.  Total secondary electric power to the electrostatic precipitator, as a 30-day rolling average, shall not be less
than the lowest hourly average recorded during the test runs of the most recent compliant source test.
Total secondary power is the sum, over both fields, of secondary voltage multiplied by secondary current.
Each test run of two hours gives two hourly averages, each of four 15-minute readings. [40 CFR 63
Subpart JJJJJJ, Table 3]
22.  Urea injection shall be in service whenever the furnace temperature in the SNCR zone is 1,600 °F or higher.
23.  The urea solution injection rate, as a 3-hour rolling average, shall not exceed the highest hourly average
recorded during the test runs of the most recent source test that met the ammonia limit of Condition 16.
Solution strength shall be that used in the test.
Part E. Monitoring and testing
24.  The operator shall maintain continuous emission monitors for NOx, CO and O2, and a continuous opacity
monitor, on the B-1 stack, meeting 40 CFR 60 Appendix B.
25.  The monitors shall be quality assured under 40 CFR 60 Appendix F. Corrective action is required when
daily calibration drift exceeds 5.0 percent of span (NOx), 10.0 percent of span (CO) or 1.0 percent O2
(O2). A cylinder gas audit, accurate within 15 percent, is required in each quarter without a relative
accuracy test audit. A relative accuracy test audit is required yearly, with a result not over 20 percent of
the reference method.
26.  Each monitor of Condition 24 shall provide valid data for at least 95 percent of B-1 operating hours in each
calendar quarter.
27.  B-1 shall be source tested once every 12 months, at 90 percent or more of maximum heat input, for every
pollutant in Condition 16. Notice and a test protocol shall reach the District at least 30 days before the test.
The report shall reach the District within 45 days after the test.
28.  B-1 shall be tuned up every 24 months, and no more than 25 months after the previous tune-up. [40 CFR
63.11223(b)]
Part F. Fuel yard and ash
29.  Ash shall be conveyed and stored enclosed. Ash loaded to trucks shall contain at least 15 percent moisture
by weight.
30.  While the ash silo is being filled, differential pressure across the bin vent filter shall be between 0.5 and 6.0
inches of water. It shall be read and recorded once per shift.
31.  Ash and fuel trucks shall be covered. Dozer reclaim from the pile shall stop when the 15-minute average
wind speed is above 25 mph. Paved yard roads shall be swept at least twice in each operating week.
Part G. Standby engines
32.  EG-1 shall not be operated for maintenance and testing for more than 30 hours in any calendar year. A
non-resettable hour meter shall be kept in service.
33.  FP-1 shall be operated for testing only as needed to meet NFPA 25.
PTO 26-0417   Cedar Flat Biomass Power Plant
Page 4 of 5

--- page 5 of 5 ---
34.  Only CARB diesel fuel of not more than 15 ppm sulfur by weight shall be used in EG-1 and FP-1.
Part H. Records and reports
35.  All records required by this permit shall be kept for five years and made available to the District on request.
36.  The District shall be told by telephone of any breakdown or excess emission as soon as reasonably possible,
and no later than two hours after it is detected. A written report is due within 10 days after it has been
corrected.
37.  A report of CEMS and COMS data availability, excess emissions and quarterly fuel sample results shall be
submitted within 30 days after the end of each calendar quarter.
38.  An annual compliance report for the previous calendar year shall be submitted by March 1.
Issued October 5, 2026, for the Air Pollution Control Officer
/s/ Marilyn Cruz, Air Quality Engineer II
PTO 26-0417   Cedar Flat Biomass Power Plant
Page 5 of 5
```

## Source\_Test\_Process\_Data\_2026-08-18.xlsx

[Open the file](inputs/Source_Test_Process_Data_2026-08-18.xlsx) · Excel workbook, 9 KB

**Sheet: 15-min data**

| Cedar Flat Biomass Power Plant, Boiler B-1: historian export for source test, August 18, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15-minute averages. Time is the end of the interval, PDT. Export by J. Reynolds, 08/19/2026, checked against tester's clock. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test run and hour are filled in for intervals inside a test run only. The other intervals are between runs or outside the test. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Test run | Hour of run | Steam flow FI-1010 (klb/h) | Gross gen. JI-7001 (MW) | Econ. O2 AI-2040 (% wet) | SNCR zone TI-4201 (°F) | Urea solution FI-4210 (gph) | ESP inlet TI-5105 (°F) | ESP field 1 EI-5201 (kV sec.) | ESP field 1 II-5201 (mA sec.) | ESP field 2 EI-5202 (kV sec.) | ESP field 2 II-5202 (mA sec.) | Opacity OPAC (%) |
| 07:15 |   |   | 36.7 | 3.57 | 6.1 | 1773 | 14.7 | 367 | 48.5 | 125 | 44.7 | 236 | 3.2 |
| 07:30 |   |   | 37.1 | 3.62 | 6 | 1798 | 14.1 | 375 | 48.4 | 122 | 45 | 236 | 3.7 |
| 07:45 |   |   | 37 | 3.61 | 6.5 | 1760 | 14.3 | 362 | 48.3 | 118 | 45.2 | 241 | 3.3 |
| 08:00 |   |   | 36.6 | 3.57 | 6.4 | 1758 | 14.1 | 375 | 48.5 | 125 | 45.1 | 236 | 2.8 |
| 08:15 |   |   | 37.1 | 3.62 | 6.1 | 1768 | 14.5 | 369 | 48 | 122 | 44.7 | 240 | 3.2 |
| 08:30 | 1 | 1 | 37.8 | 3.68 | 5.9 | 1769 | 16.6 | 370 | 48 | 120 | 44.4 | 228 | 3.1 |
| 08:45 | 1 | 1 | 37.3 | 3.64 | 6.3 | 1761 | 16.2 | 372 | 47.3 | 115 | 45 | 234 | 2.9 |
| 09:00 | 1 | 1 | 37.4 | 3.65 | 6.1 | 1784 | 16 | 370 | 47.6 | 118 | 44.7 | 232 | 3.2 |
| 09:15 | 1 | 1 | 37.9 | 3.72 | 6.3 | 1789 | 16 | 376 | 48.3 | 119 | 44.3 | 234 | 3 |
| 09:30 | 1 | 2 | 37.4 | 3.65 | 6 | 1784 | 16.3 | 377 | 47.6 | 115 | 44.6 | 231 | 2.9 |
| 09:45 | 1 | 2 | 38.2 | 3.72 | 6.3 | 1792 | 17.1 | 371 | 47.7 | 120 | 44.2 | 228 | 3.1 |
| 10:00 | 1 | 2 | 37.7 | 3.67 | 6.2 | 1802 | 16.5 | 368 | 47.6 | 115 | 44.4 | 225 | 2.8 |
| 10:15 | 1 | 2 | 37.9 | 3.7 | 6.2 | 1771 | 16.5 | 370 | 47.1 | 114 | 44.4 | 228 | 3.4 |
| 10:30 |   |   | 37 | 3.6 | 6.6 | 1764 | 14.4 | 375 | 48.3 | 120 | 45.1 | 242 | 3.1 |
| 10:45 |   |   | 37.5 | 3.65 | 6.2 | 1780 | 13.7 | 370 | 48.2 | 120 | 45.2 | 237 | 3.2 |
| 11:00 |   |   | 37 | 3.61 | 6.3 | 1775 | 14.6 | 365 | 48.3 | 123 | 45 | 240 | 3.4 |
| 11:15 | 2 | 1 | 37.9 | 3.7 | 6.3 | 1777 | 16.9 | 371 | 47.2 | 111 | 44.1 | 211 | 3.4 |
| 11:30 | 2 | 1 | 38.1 | 3.7 | 6.4 | 1785 | 17.2 | 380 | 47 | 112 | 43.7 | 210 | 3 |
| 11:45 | 2 | 1 | 38 | 3.72 | 6.2 | 1755 | 17.1 | 370 | 46.6 | 107 | 43.9 | 220 | 3.1 |
| 12:00 | 2 | 1 | 38 | 3.72 | 6.3 | 1755 | 16.8 | 376 | 46.8 | 110 | 43.9 | 219 | 2.4 |
| 12:15 | 2 | 2 | 38.1 | 3.7 | 6.3 | 1755 | 18.4 | 382 | 45.9 | 101 | 43.6 | 210 | 3.6 |
| 12:30 | 2 | 2 | 38 | 3.71 | 6.3 | 1784 | 18.1 | 378 | 45.8 | 99 | 43 | 201 | 2.9 |
| 12:45 | 2 | 2 | 38.7 | 3.77 | 6.1 | 1772 | 18.8 | 372 | 46.6 | 103 | 42.7 | 207 | 3.2 |
| 13:00 | 2 | 2 | 38 | 3.71 | 6.1 | 1788 | 18.1 | 370 | 46.1 | 101 | 43.1 | 208 | 3.3 |
| 13:15 |   |   | 36.7 | 3.59 | 6.4 | 1746 | 14.9 | 372 | 48.4 | 120 | 45.2 | 243 | 3.4 |
| 13:30 |   |   | 37.1 | 3.63 | 5.9 | 1771 | 14.5 | 369 | 48.4 | 119 | 45.4 | 232 | 2.7 |
| 13:45 |   |   | 36.7 | 3.56 | 6.2 | 1774 | 14.2 | 369 | 48.3 | 123 | 45.1 | 237 | 3.2 |
| 14:00 | 3 | 1 | 38 | 3.72 | 6.7 | 1774 | 16.5 | 374 | 47.3 | 118 | 44.5 | 232 | 2.9 |
| 14:15 | 3 | 1 | 37.6 | 3.67 | 6.3 | 1771 | 16.5 | 377 | 48.1 | 113 | 44.8 | 232 | 3.1 |
| 14:30 | 3 | 1 | 37.9 | 3.71 | 6.3 | 1773 | 16.4 | 367 | 47.2 | 120 | 44.1 | 228 | 3 |
| 14:45 | 3 | 1 | 37.3 | 3.66 | 6.4 | 1792 | 16.6 | 377 | 47.8 | 117 | 44.6 | 232 | 3.2 |
| 15:00 | 3 | 2 | 37.6 | 3.69 | 6.2 | 1794 | 17 | 369 | 48.2 | 118 | 44.7 | 238 | 3.1 |
| 15:15 | 3 | 2 | 38.2 | 3.72 | 5.9 | 1748 | 17 | 374 | 47.8 | 120 | 44.8 | 239 | 3.6 |
| 15:30 | 3 | 2 | 37.8 | 3.69 | 6.4 | 1754 | 16.9 | 364 | 47.9 | 121 | 44.6 | 232 | 2.8 |
| 15:45 | 3 | 2 | 37.6 | 3.68 | 6.2 | 1773 | 16.7 | 378 | 47.7 | 117 | 45.1 | 235 | 3.2 |
| 16:00 |   |   | 36.7 | 3.57 | 5.7 | 1765 | 14.2 | 377 | 47.9 | 120 | 45.3 | 239 | 3.2 |
| 16:15 |   |   | 37 | 3.59 | 5.8 | 1776 | 13.8 | 367 | 48.5 | 120 | 45.2 | 240 | 3.5 |
| 16:30 |   |   | 36.7 | 3.59 | 6.2 | 1766 | 14.3 | 366 | 48.6 | 121 | 45.2 | 238 | 2.9 |

## Source\_Test\_Report\_SV-26-0918\_Summary.pdf

[Open the file](inputs/Source_Test_Report_SV-26-0918_Summary.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Sierra Vista Emissions Testing
Compliance Source Test Report SV-26-0918: Results Summary
Item
Detail
Client
Potrero Point Operating Services, Inc.
Source
Boiler B-1, Cedar Flat Biomass Power Plant, Calaveras County, CA
Test date
August 18, 2026
Permit at time of test
PTO 21-0417
Witness
Marilyn Cruz, Calaveras County APCD
Plant contact
Clyde Williamson, Operations Supervisor
Report date
September 18, 2026
Project manager
Jordan Ferguson
1. Test conditions
Three runs of two hours were made while the boiler fired its normal wood mix at 38 percent average moisture.
Heat input was calculated from measured stack gas flow, O2 and an F-factor of 9,240 dscf/MMBtu. Steam flow
is the average of the plant's 15-minute readings within each run. Both precipitator fields and the urea system
(7.5 percent solution) were in service throughout. No run was voided.
Units
Run 1
Run 2
Run 3
Average
Time (PDT)
08:15–10:15
11:00–13:00
13:45–15:45
Heat input, HHV
MMBtu/h
61.3
61.9
61.3
61.5
Main steam flow
klb/h
37.70
38.10
37.75
37.85
Stack gas flow
dscfm
14,830
14,870
14,830
14,843
Stack O2, dry
%
7.6
7.5
7.6
7.6
2. Emission results
Units
Run 1
Run 2
Run 3
Average
NOx, as NO2
ppmvd @ 3% O2
52.4
48.6
52.6
51.2
lb/MMBtu
0.0675
0.0626
0.0678
0.0660
lb/h
4.14
3.88
4.15
4.06
CO
ppmvd @ 3% O2
208
221
207
212
lb/MMBtu
0.163
0.173
0.162
0.166
lb/h
10.0
10.7
10.0
10.2
PM, filterable
lb/MMBtu
0.0112
0.0131
0.0111
0.0118
PM10, filterable + condensable
lb/h
1.26
1.41
1.26
1.31
SO2
lb/MMBtu
0.008
0.007
0.009
0.008
VOC, as methane
lb/MMBtu
0.005
0.007
0.006
0.006
NH3 slip
ppmvd @ 3% O2
8.7
11.4
9.0
9.7
Opacity (COMS)
%
3.0
3.1
3.1
3.1
Report SV-26-0918   Boiler B-1, Cedar Flat
Page 1 of 2

--- page 2 of 2 ---
3. Comparison with PTO 21-0417
Pollutant
Limit
Average result
Status
NOx
0.12 lb/MMBtu
0.066
Pass
NOx
8.1 lb/h
4.1
Pass
CO
400 ppmvd @ 3% O2
212
Pass
PM, filterable
0.030 lb/MMBtu
0.012
Pass
PM10
2.7 lb/h
1.31
Pass
SO2
0.025 lb/MMBtu
0.008
Pass
VOC
0.020 lb/MMBtu
0.006
Pass
NH3 slip
No limit in PTO 21-0417; tested at the District's
request
9.7 ppmvd @ 3% O2
Reported
4. Fuel analysis
One composite was taken from the metering bin during each run. Analysis by ASTM E871, E1755 and E711.
Units
Run 1
Run 2
Run 3
Average
Moisture
%, as fired
37.4
38.9
37.7
38.0
Ash
%, dry
3.1
3.4
2.9
3.1
Higher heating value
Btu/lb, dry
8,395
8,462
8,463
8,440
5. Certification
I have reviewed this summary and the full report and certify that the results are true, accurate and complete to
the best of my knowledge.
/s/ Jordan Ferguson, Project Manager, September 18, 2026
Report SV-26-0918   Boiler B-1, Cedar Flat
Page 2 of 2
```
