# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B2\_boiler\_data\_sheet\_RevC.pdf

[Open the file](inputs/B2_boiler_data_sheet_RevC.pdf) · PDF, 4 KB

```
Kessler Boiler Works   06-2218 Rev C
Page 1
Kessler Boiler Works
Wyandotte, Michigan
Boiler data sheet, contract 06-2218, Harshman Cabinet Corporation, Boiler No. 2
Sheet 2 of 2, Rev C, reissued after 2019 grate and overfire air rebuild. S. Morris, Field Service, 8 May 2019
Design data
Type
Two-drum, balanced draft, spreader stoker, traveling grate 312 sq ft
Design steam flow
165,000 lb/h peak (4 h in any 24 h); 158,000 lb/h continuous, mechanical
Superheater outlet
650 psig, 750 F
Drum MAWP / lowest safety valve set
775 psig / 760 psig
Feedwater
250 F
Net heat to steam, including 2% blowdown
1,158 Btu per lb of steam
Solid fuels
Wood, bark, wood residue. Grate and fans sized for 18 to 52% moisture
Gas burners
Two at 45 MMBtu/h. Startup, shutdown and flame stabilization only
Oil firing
None. No oil burners, pumps or storage supplied
Furnace exit gas temperature for SNCR
1,650 to 1,850 F
Economizer exit gas temperature
400 F maximum
Predicted efficiency, HHV basis
Wood blend, AIT-210 O2 at 4.7%, 110 to 160 klb/h. Read between points in a straight line.
As-fired moisture of blend, %
20
25
30
35
40
45
50
Efficiency, %
75.8
74.5
73.0
71.3
69.3
66.9
63.9
Oxygen correction: add 0.5 point for each 1.0% that O2 is below 4.7%; take off 0.5 point for each 1.0% above.
As-fired moisture of a blend = weight of water in all fuels divided by total wet weight. It is not the average of the
moistures by heat share.
Remarks
1. Fly carbon and CO rise quickly below 4% O2 on blends with more than 40% green chips.
2. The steam figures are mechanical ratings. The owner is responsible for permits.
```

## B2\_instrument\_list.csv

[Open the file](inputs/B2_instrument_list.csv) · CSV table, 3 KB

| Tag | Service | Location | Type | Range | Use | Calibration |
|---|---|---|---|---|---|---|
| AIT-210 | Flue gas O2 | Economizer outlet | In-situ zirconium oxide probe | 0-21 % | O2 trim PV; DDDDD O2 analyzer system | Weekly cal check |
| AIT-212 | Flue gas CO | Economizer outlet | Extractive NDIR, chilled sample | 0-3000 ppm | Process indication and alarm, not corrected | Monthly |
| AIT-301 | Stack NOx | Stack 110 ft | Extractive chemiluminescence, dilution-free, dry | 0-250 ppm | CEMS (compliance) | Daily cal; annual RATA |
| AIT-302 | Stack O2 | Stack 110 ft | Extractive paramagnetic, dry | 0-25 % | CEMS diluent | Daily cal; annual RATA |
| AIT-303 | Stack NH3 | Stack 110 ft | TDL cross-stack | 0-50 ppm | Slip indication | Quarterly |
| AIT-305 | Opacity | ESP outlet duct | COMS | 0-100 % | COMS (compliance) | Daily zero/span |
| FIT-101 | Main steam flow | Boiler outlet | Flow nozzle, P/T compensated | 0-200 klb/h | DDDDD operating load; heat input calc | Annual |
| FIT-102 | Feedwater flow | Economizer inlet | Orifice | 0-220 klb/h | Control | Annual |
| PT-101 | Drum pressure | Steam drum | Gauge transmitter | 0-1000 psig | Control/trip | Annual |
| PT-103 | Superheater outlet pressure | SH outlet | Gauge transmitter | 0-1000 psig | Control | Annual |
| TT-104 | Superheater outlet temperature | SH outlet | Dual T/C type K | 0-1000 F | Control | Annual |
| LT-105 | Drum level | Steam drum | 3x DP, 2oo3 | -15/+15 in | Trip | Semiannual |
| PT-120 | Furnace draft | Furnace | DP transmitter | -2/+2 in wc | Control/trip | Annual |
| TT-205 | Furnace exit gas temperature | Upper furnace | Acoustic pyrometer | 0-2500 F | SNCR lance selection | Annual |
| TT-208 | Economizer exit gas temperature | Econ outlet | T/C grid (6) | 0-800 F | Alarm | Annual |
| FIT-401 | Urea solution flow (40% sol) | SNCR skid | Coriolis | 0-90 gph | SNCR control | Annual |
| WIT-410 | Hydrated lime feed | DSI loss-in-weight feeder | Load cells | 0-600 lb/h | DDDDD sorbent rate | Quarterly |
| JI-501A | ESP field 1 secondary kW | TR set 1 | AVC readout | 0-40 kW | Summed in JI-501T | Annual |
| JI-501B | ESP field 2 secondary kW | TR set 2 | AVC readout | 0-40 kW | Summed in JI-501T | Annual |
| JI-501C | ESP field 3 secondary kW | TR set 3 | AVC readout | 0-40 kW | Summed in JI-501T | Annual |
| JI-501T | ESP total secondary power | ESP | DCS calc | 0-120 kW | PTI operating limit | n/a |
| PDT-510 | Multiclone differential | Multiclone | DP transmitter | 0-8 in wc | Indication | Annual |
| WT-601 | Green fuel belt BC-1 | Fuel house | Belt scale | 0-40 t/h | Fuel record | Monthly |
| WT-602 | KD fuel belt BC-2 | Fuel house | Belt scale | 0-10 t/h | Fuel record | Monthly |
| WT-603 | Panel bunker belt BC-3 | Fuel house | Belt scale | 0-10 t/h | Fuel record | Monthly |
| WT-604 | Urban wood feeder BC-4 | Fuel house | Belt scale | 0-5 t/h | Fuel record | Monthly |
| FQ-701 | B-1 gas meter | B-1 train | Turbine meter | 0-70 Mscf/h | PTI gas limit | Annual |
| FQ-702 | B-2 startup burner gas | B-2 train | Turbine meter | 0-90 Mscf/h | Fuel record | Annual |

## B2\_tuning\_trials\_Dec2025.csv

[Open the file](inputs/B2_tuning_trials_Dec2025.csv) · CSV table, 2 KB

| # B-2 tuning trials 9-11 Dec 2025. Lead: Y. Garza. 60-min averages. Panel trim from Plant 1 press line. KD held at 22% of heat; balance green chips. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| # AIT-210 = plant O2 probe. Portable analyzer at same duct, dried sample. NOx from stack CEMS. NH3 corrected to 3% O2, dry. |   |   |   |   |   |   |   |   |   |   |   |
| run | start | end | steam\_klb\_h | panel\_pct\_of\_heat | AIT210\_O2\_pct | portable\_O2\_pct\_dry | portable\_CO\_ppmvd\_as\_read | NOx\_lb\_MMBtu | urea\_gph | NH3\_slip\_ppmvd\_3pctO2 | remarks |
| T-01 | 2025-12-09 08:00 | 2025-12-09 09:00 | 136.1 | 10 | 5.4 | 6.5 | 720 | 0.166 | 40 | 7.2 | Settling, first 15 min dropped |
| T-02 | 2025-12-09 09:15 | 2025-12-09 10:15 | 136.6 | 10 | 4.8 | 5.8 | 890 | 0.153 | 40 | 7.3 |   |
| T-03 | 2025-12-09 10:30 | 2025-12-09 11:30 | 135.2 | 10 | 4.2 | 5.1 | 1075 | 0.137 | 40 | 7.4 |   |
| T-04 | 2025-12-09 11:45 | 2025-12-09 12:45 | 136.7 | 16 | 5.4 | 6.5 | 715 | 0.18 | 50 | 9.7 |   |
| T-05 | 2025-12-09 13:00 | 2025-12-09 14:00 | 138.0 | 16 | 4.9 | 5.9 | 870 | 0.17 | 50 | 9.2 |   |
| T-06 | 2025-12-09 14:15 | 2025-12-09 15:15 | 135.0 | 16 | 4.4 | 5.3 | 1020 | 0.157 | 50 | 9.7 |   |
| T-07 | 2025-12-09 15:30 | 2025-12-09 16:30 | 133.3 | 16 | 4.9 | 5.9 | 845 | 0.162 | 65 | 14.2 |   |
| T-08 | 2025-12-10 07:30 | 2025-12-10 08:30 | 135.5 | 16 | 3.8 | 4.6 | 1275 | 0.144 | 50 | 9.8 | CO spikes, operator uncomfortable, YG |
| T-09 | 2025-12-10 08:45 | 2025-12-10 09:45 | 135.5 | 20 | 5.1 | 6.1 | 800 | 0.186 | 55 | 11.5 |   |
| T-10 | 2025-12-10 10:00 | 2025-12-10 11:00 | 137.8 | 20 | 4.7 | 5.6 | 935 | 0.175 | 60 | 12.9 |   |
| T-11 | 2025-12-10 11:15 | 2025-12-10 12:15 | 135.3 | 20 | 4.7 | 5.6 | 935 | 0.169 | 75 | 18.5 |   |
| T-12 | 2025-12-10 12:30 | 2025-12-10 13:30 | 134.9 | 20 | 4.0 | 4.8 | 1150 | 0.159 | 60 | 12.4 |   |
| T-13 | 2025-12-10 13:45 | 2025-12-10 14:45 | 137.7 | 25 | 5.1 | 6.1 | 815 | 0.198 | 65 | 14.3 |   |
| T-14 | 2025-12-10 15:00 | 2025-12-10 16:00 | 136.8 | 25 | 4.7 | 5.6 | 905 | 0.19 | 65 | 14.5 |   |
| T-15 | 2025-12-11 07:30 | 2025-12-11 08:30 | 132.4 | 25 | 4.7 | 5.6 | 920 | 0.186 | 78 | 19.7 |   |
| T-16 | 2025-12-11 08:45 | 2025-12-11 09:45 | 136.6 | 25 | 3.8 | 4.6 | 1250 | 0.167 | 70 | 16.5 |   |
| T-17 | 2025-12-11 10:00 | 2025-12-11 11:00 | 134.8 | 35 | 3.6 | 4.3 | 1320 | 0.197 | 76 | 18.5 | Best NOx at 35% panel. RW |
| T-18 | 2025-12-11 11:15 | 2025-12-11 12:15 | 137.8 | 35 | 4.2 | 5.0 | 1105 | 0.209 | 76 | 18.5 |   |
| T-19 | 2025-12-11 12:30 | 2025-12-11 13:30 | 136.8 | 35 | 4.7 | 5.6 | 935 | 0.219 | 78 | 19.7 | Urea at pump max |
| T-20 | 2025-12-11 13:45 | 2025-12-11 14:45 | 132.6 | 35 | 5.2 | 6.2 | 775 | 0.231 | 78 | 19.6 | Urea at pump max. Hopper bridging on panel feeder 14:10, cleared |
| T-21 | 2025-12-11 15:00 | 2025-12-11 16:00 | 134.4 | 16 | 4.9 | 5.9 | 865 | 0.169 | 50 | 9.6 | Repeat of T-05 |

## Fuel\_supply\_for\_Rev\_7\_Edwards.eml

[Open the file](inputs/Fuel_supply_for_Rev_7_Edwards.eml) · email, 1 KB

```
From: Keith Edwards <kedwards@harshmancabinet.com>
To: Raymond Wong <rwong@harshmancabinet.com>
Cc: Yasmin Garza <ygarza@harshmancabinet.com>, Latoya Hughes <lhughes@harshmancabinet.com>
Date: Fri, 27 Mar 2026 14:12:00 -0400
Subject: RE: Fuel supply for Rev 7

Raymond,

Numbers are on the availability tab. Short version:

- Panel trim: Plant 1 press line makes about 84 tons a day, all raw board.
  We burn under 60 of it and truck the rest to Stony Hollow at $46, so
  every ton you can take helps me.
- The RTF door line has been running at Plant 2 since January 19, when it
  came over from Richmond. Its edge trim and rejects are about 4 tons a
  day. The guys tip it in the panel bunker with everything else. Didn't
  seem worth a separate bin.
- KD is tapped out at 82 tons a day.
- Urban wood: Miami Valley can go from 15 tons a day to 40. $14. It's
  month to month, so up or down is a phone call.
- Ties: Tri-County will do up to 60 tons a day at $6 delivered, chipped,
  metal pulled. Their letter says railroad ties are an EPA-listed non-
  waste fuel for boilers under 40 CFR 241.4(a)(7) and that they already
  ship to two paper mills. They want a 3-year commitment by the end of
  May.

You asked about the lab numbers on the panel trim. Patricia re-ran the
February one that looked off and got the same thing, so I figure it's how
we're grabbing the sample.

Keith
```

## OPS-B2\_Rev7\_DRAFT.docx

[Open the file](inputs/OPS-B2_Rev7_DRAFT.docx) · Word document, 42 KB

#### OPS-B2 Rev 7 (DRAFT): Boiler No. 2 Operating Performance Specification

| **Rev** | **Date**  | **By**              | **Change**                                                                                                                                        |
|---------|-----------|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 5       | 3/11/2023 | E. Torres           | Permit renewal P0129446 terms added                                                                                                               |
| 6       | 2/14/2025 | E. Torres / R. Wong | Limits re-set from November 2024 stack test                                                                                                       |
| 7 draft | 4/6/2026  | R. Wong             | Load to 156 klb/h for the Plant 1 press line; more panel trim; tie fuel added; O2 trim, urea, lime and ESP power re-tuned; test schedule extended |

Purpose. This specification sets the limits the control room runs Boiler No. 2 (EU B002) to. The DCS alarm table and the operator rounds sheets are built from it. It is signed by the Plant Manager. Where a line has a permit or rule limit behind it, the line must keep the boiler inside that limit.

Planned effective date: May 1, 2026. The Rev 6 column is what is in force today. "Same" means no change from Rev 6.

##### 1. Load and combustion

| **Item** | **Parameter (tag)**                                  | **Rev 6, in force**                                        | **Rev 7, proposed** | **Basis for Rev 7**                       |
|----------|------------------------------------------------------|------------------------------------------------------------|---------------------|-------------------------------------------|
| 1.1      | Maximum steam load, 30-day rolling average (FIT-101) | 148 klb/h                                                  | 156 klb/h           | 110% of tested load, 142.1 klb/h. App. A1 |
| 1.2      | Maximum heat input, 24-hour block                    | 240 MMBtu/h                                                | Same                | Permit c)(1)                              |
| 1.3      | Boiler efficiency used in the heat input calculation | From data sheet, by blend moisture                         | 75.7%, fixed        | Rev 7 blend and lower O2. App. A2         |
| 1.4      | Minimum load on solid fuel                           | 60 klb/h                                                   | Same                | Grate coverage                            |
| 1.5      | Superheater outlet (PT-103, TT-104)                  | 650 psig, 750 F                                            | Same                | Turbine inlet                             |
| 1.6      | Drum pressure high alarm (PT-101)                    | 735 psig                                                   | Same                | MAWP 775, lowest valve 760                |
| 1.7      | O2 trim setpoint (AIT-210)                           | 5.3%; 5.0% by Standing Order 25-31 since the Nov 2025 test | 3.6%                | Trial T-17. CO still under limit. App. A3 |
| 1.8      | O2 low limit, 30-day rolling average (AIT-210)       | 5.1%                                                       | 3.3%                | Trim setpoint less 0.3                    |
| 1.9      | CO limit, 3-run average, ppmvd at 3% O2              | 1,500                                                      | Same                | Permit b)(1)c                             |
| 1.10     | CO high alarm (AIT-212), ppm as read                 | 1,000                                                      | 1,400               | 100 ppm under the limit                   |
| 1.11     | Furnace exit gas temperature in SNCR window (TT-205) | 1,650 to 1,850 F                                           | Same                | Data sheet                                |
| 1.12     | Economizer exit gas temperature, high alarm (TT-208) | 400 F                                                      | Same                | Data sheet                                |
| 1.13     | Boiler tune-up                                       | Every 5 years. Last done Oct 2023                          | Same                | O2 trim in use. Permit f)(4)              |

##### 2. Fuel (shares are by heat input, monthly)

| **Item** | **Parameter (tag)**                   | **Rev 6, in force**                      | **Rev 7, proposed**                          | **Basis for Rev 7**                                                                                 |
|----------|---------------------------------------|------------------------------------------|----------------------------------------------|-----------------------------------------------------------------------------------------------------|
| 2.1      | Green hardwood chips/hog, typical     | 63%                                      | 25%                                          | Balance. App. A2                                                                                    |
| 2.2      | Kiln-dried sawdust and trim, typical  | 19%                                      | 20%                                          | All we make                                                                                         |
| 2.3      | Panel trim, maximum                   | 16%                                      | 35%                                          | Saves landfill. Dry fuel needed for 156 klb/h                                                       |
| 2.4      | Processed urban wood, maximum         | 5%                                       | 10%                                          | Keith has supply                                                                                    |
| 2.5      | Processed tie fuel, maximum           | Not burned                               | 10%                                          | Non-waste fuel since EPA's 2018 rule, 40 CFR 241.4(a)(7). Vendor letter on file                     |
| 2.6      | Panel trim, what counts               | Raw PB/MDF trim and sander dust, Plant 1 | All panel and door line trim, Plants 1 and 2 | One bunker, one belt                                                                                |
| 2.7      | Blend moisture, as fired              | 30 to 42%                                | 20 to 42%                                    | Data sheet range is 18 to 52%                                                                       |
| 2.8      | Maximum chlorine input from fuel      | 0.0241 lb/MMBtu                          | Deleted                                      | HCl is controlled by lime, so a fuel limit adds nothing                                             |
| 2.9      | Maximum mercury input from fuel       | 4.1E-06 lb/MMBtu                         | Deleted                                      | Stack test passes                                                                                   |
| 2.10     | Panel trim chlorine used for planning | 900 mg/kg                                | 900 mg/kg                                    | Stack test composites. Eight of nine Jan to Mar results left out as outliers (contaminated samples) |
| 2.11     | Fuel sampling                         | Quarterly by permit; monthly by practice | Quarterly                                    | Permit d)(3)                                                                                        |
| 2.12     | Urban wood supplier certificate       | On file before first load; renew yearly  | Same                                         | Permit c)(2)(c)                                                                                     |
| 2.13     | Fuel top size / tramp metal           | 3 in / magnet and detector in service    | Same                                         | Feeder protection                                                                                   |

##### 3. NOx and ammonia (SNCR)

| **Item** | **Parameter (tag)**                         | **Rev 6, in force** | **Rev 7, proposed** | **Basis for Rev 7**             |
|----------|---------------------------------------------|---------------------|---------------------|---------------------------------|
| 3.1      | NOx limit, 30-day rolling average (AIT-301) | 0.20 lb/MMBtu       | Same                | Permit b)(1)a                   |
| 3.2      | NOx control setpoint                        | 0.180 lb/MMBtu      | 0.197 lb/MMBtu      | T-17                            |
| 3.3      | NOx, rolling 12 months                      | 200 tons            | Same                | Permit b)(1)a                   |
| 3.4      | Urea solution flow, maximum (FIT-401)       | 65 gph              | 78 gph              | Pump maximum                    |
| 3.5      | NH3 slip limit, ppmvd at 3% O2 (AIT-303)    | 20; alarm 16        | 20; alarm 19        | Permit b)(1)a. T-17 ran at 18.5 |
| 3.6      | NOx and O2 CEMS RATA                        | Yearly              | Same                | 40 CFR 60 App. F                |

##### 4. HCl (hydrated lime)

| **Item** | **Parameter (tag)**                                 | **Rev 6, in force**                   | **Rev 7, proposed**   | **Basis for Rev 7**                                              |
|----------|-----------------------------------------------------|---------------------------------------|-----------------------|------------------------------------------------------------------|
| 4.1      | HCl limit                                           | 0.022 lb/MMBtu                        | Same                  | Permit b)(1)c                                                    |
| 4.2      | Minimum lime feed, 30-day rolling average (WIT-410) | 330 lb/h; 345 by Standing Order 25-31 | 240 lb/h              | Nov 2025 test was 43% under the limit, so lime can come down 30% |
| 4.3      | Lime feed as load changes                           | Hold at minimum                       | 240 lb/h at all loads | Simple for operators                                             |
| 4.4      | Lime grade                                          | 92% Ca(OH)2 min, 20 m2/g min          | Same                  | Grade used in both tests                                         |

##### 5. Particulate and opacity (multiclone, ESP)

| **Item** | **Parameter (tag)**                                        | **Rev 6, in force**      | **Rev 7, proposed** | **Basis for Rev 7**               |
|----------|------------------------------------------------------------|--------------------------|---------------------|-----------------------------------|
| 5.1      | Filterable PM limit                                        | 0.030 lb/MMBtu           | 0.037 lb/MMBtu      | Permit b)(1)c, Boiler MACT        |
| 5.2      | ESP total secondary power, minimum, 3-hour block (JI-501T) | 60.0 kW                  | 48 kW               | Power saving. PM tested at 0.0205 |
| 5.3      | Opacity, daily block average (AIT-305)                     | 10%                      | Same                | Permit c)(4)                      |
| 5.4      | Opacity, 6-minute average                                  | 20%; one per hour to 27% | Same                | Permit b)(1)b                     |
| 5.5      | Multiclone differential (PDT-510)                          | 2 to 4 in wc             | Same                | Vendor                            |
| 5.6      | COMS zero and span check                                   | Daily                    | Same                | 40 CFR 60.13                      |

##### 6. Mercury

| **Item** | **Parameter (tag)** | **Rev 6, in force** | **Rev 7, proposed** | **Basis for Rev 7** |
|----------|---------------------|---------------------|---------------------|---------------------|
| 6.1      | Mercury limit       | 5.7E-06 lb/MMBtu    | Same                | Permit b)(1)c       |

##### 7. Testing, monitoring and reports

| **Item** | **Parameter (tag)**                            | **Rev 6, in force**            | **Rev 7, proposed**                   | **Basis for Rev 7**                                |
|----------|------------------------------------------------|--------------------------------|---------------------------------------|----------------------------------------------------|
| 7.1      | Performance test interval, all four pollutants | Yearly, within 13 months       | Every third year. Next: November 2028 | Two tests in a row under 75% of the limit. App. A4 |
| 7.2      | Notice of intent to test                       | 60 days before                 | Same                                  | Permit f)(2)                                       |
| 7.3      | Quarterly deviation report                     | Jan 31, Apr 30, Jul 31, Oct 31 | Same                                  | Permit Part A, 5                                   |
| 7.4      | Semiannual Boiler MACT report                  | Jan 31, Jul 31                 | Same                                  | Permit Part B, 3                                   |
| 7.5      | O2 probe calibration check (AIT-210)           | Weekly                         | Same                                  | Monitoring plan                                    |
| 7.6      | Records kept                                   | 5 years                        | Same                                  | Permit Part A, 3                                   |

##### 8. Startup and shutdown

| **Item** | **Parameter (tag)** | **Rev 6, in force**                           | **Rev 7, proposed** | **Basis for Rev 7** |
|----------|---------------------|-----------------------------------------------|---------------------|---------------------|
| 8.1      | Startup fuel        | Natural gas only until stable ignition        | Same                | Permit g)(1)        |
| 8.2      | ESP                 | Energized before solid fuel is fed            | Same                | Permit g)(1)        |
| 8.3      | Lime and urea       | As soon as temperature permissives are met    | Same                | Permit g)(1)        |
| 8.4      | End of startup      | First steam to the header                     | Same                | Permit g)(1)        |
| 8.5      | Shutdown            | All controls on until the grate is burned off | Same                | Permit g)(2)        |

#### Appendix A: Basis for the Rev 7 changes

##### A1. Load

Boiler MACT lets us run up to 110% of the tested load. The highest run average was 142.1 klb/h (Ridgeline RAT-24-1093). 142.1 x 1.10 = 156.3, use 156. Mechanical continuous rating is 158, so the boiler is fine.

##### A2. Heat input at 156 klb/h

| **Fuel**            | **Share of heat** | **Moisture, %** | **HHV, Btu/lb dry** |
|---------------------|-------------------|-----------------|---------------------|
| Green chips/hog     | 25%               | 44              | 8,400               |
| KD sawdust and trim | 20%               | 8               | 8,500               |
| Panel trim          | 35%               | 6               | 8,350               |
| Urban wood          | 10%               | 22              | 8,100               |
| Tie fuel            | 10%               | 18              | 9,050               |

Blend moisture by weight = 22.3%. Data sheet efficiency 75.2%, plus 0.5 for running O2 at 3.6% = 75.7%. Heat input = 156 x 1.158 / 0.757 = 238.6 MMBtu/h, under 240. With the Rev 6 blend it does not fit, so the dry fuel is needed.

##### A3. Combustion, NOx and ammonia

December trial T-17 (35% panel, O2 3.6%, urea 76 gph): CO 1,320 ppm, NOx 0.197 lb/MMBtu, NH3 18.5 ppm. All three are under their limits. At 35% panel and higher O2 (T-18 to T-20) NOx goes over 0.20 with the urea pump near its maximum, so the low O2 setpoint and the panel share go together.

##### A4. Stack test interval

| **Pollutant**      | **Limit** | **75% of limit** | **Nov 2024** | **Nov 2025** | **OK?** |
|--------------------|-----------|------------------|--------------|--------------|---------|
| CO, ppmvd at 3% O2 | 1,500     | 1,125            | 790          | 1,022        | Yes     |
| PM, lb/MMBtu       | 0.037     | 0.0278           | 0.0180       | 0.0205       | Yes     |
| HCl, lb/MMBtu      | 0.022     | 0.0165           | 0.0109       | 0.0126       | Yes     |
| Mercury, lb/MMBtu  | 5.7E-06   | 4.28E-06         | 3.70E-06     | 4.15E-06     | Yes     |

##### Sign-off

| **Role**          | **Name**                       | **Signature** | **Date** |
|-------------------|--------------------------------|---------------|----------|
| Prepared by       | Raymond Wong, Process Engineer | R. Wong       | 4/6/2026 |
| Operations review | Yasmin Garza, O&M Supervisor   |               |          |
| Approved          | Latoya Hughes, Plant Manager   |               |          |

## Powerhouse\_fuel\_burn\_and\_availability.xlsx

[Open the file](inputs/Powerhouse_fuel_burn_and_availability.xlsx) · Excel workbook, 9 KB

**Sheet: Monthly burn**

| Dayton Powerhouse: boiler fuel and steam, rolling 12 months |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| B-2 fuel in wet short tons off the belt scales. B-1 and B-2 gas in MMscf. Updated Y. Garza 4/3/2026 |   |   |   |   |   |   |   |   |   |   |
| Month | B-2 hours on solid fuel | B-2 steam, MMlb | Green chips/hog, tons | KD sawdust &amp; trim, tons | Panel trim, tons | Urban wood, tons | B-2 lime feed, avg lb/h | AIT-210 O2, 30-day avg at month end, % | B-2 gas, MMscf | B-1 gas, MMscf |
| 2025-04-01 | 712 | 93.4 | 9622 | 2178 | 1466 | 491 | 341 | 5.6 | 0.4 | 2.9 |
| 2025-05-01 | 731 | 93.9 | 9306 | 2204 | 1493 | 479 | 338 | 5.5 | 0.2 | 1.8 |
| 2025-06-01 | 716 | 90.9 | 8802 | 2135 | 1403 | 485 | 336 | 5.5 | 0.3 | 1.4 |
| 2025-07-01 | 738 | 95.6 | 9122 | 2220 | 1540 | 460 | 337 | 5.4 | 0.1 | 1.6 |
| 2025-08-01 | 726 | 95 | 9020 | 2193 | 1508 | 493 | 339 | 5.5 | 0.2 | 1.3 |
| 2025-09-01 | 702 | 93 | 9032 | 2136 | 1463 | 472 | 342 | 5.5 | 0.5 | 2.7 |
| 2025-10-01 | 388 | 52 | 5128 | 1187 | 836 | 258 | 344 | 5.5 | 2.1 | 11.8 |
| 2025-11-01 | 709 | 96.4 | 9590 | 2184 | 1573 | 492 | 347 | 5.1 | 0.6 | 3.1 |
| 2025-12-01 | 736 | 102.5 | 10631 | 2302 | 1691 | 420 | 352 | 5.1 | 0.3 | 3.6 |
| 2026-01-01 | 735 | 103.9 | 11059 | 2311 | 1732 | 414 | 356 | 5 | 0.2 | 4.2 |
| 2026-02-01 | 668 | 94.2 | 10327 | 2119 | 1601 | 366 | 355 | 5 | 0.4 | 3.9 |
| 2026-03-01 | 738 | 102.1 | 11319 | 2336 | 1730 | 398 | 351 | 5.1 | 0.2 | 2.5 |
| 12-mo | 8299 | 1112.9 | 112958 | 25505 | 18036 | 5228 |   |   | 5.5 | 40.8 |
| October: annual outage 10/6 to 10/20, B-1 carried the site. |   |   |   |   |   |   |   |   |   |   |
| Panel trim is everything that goes over the panel bunker belt (BC-3). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Availability 2026**

| What we can get, 2026 (K. Edwards, 3/27/2026) |   |   |   |   |
|---|---|---|---|---|
| Stream | Source | Available, wet tons/day | Landed cost, \$/ton | Notes |
| Green chips/hog | Sawmills, 9 suppliers | 500+ | 31 | Wettest Dec through Apr |
| KD sawdust &amp; trim | Own, Plants 1 and 2 | 82 | 0 | All of it goes to B-2 now. No more to be had |
| Panel trim, Plant 1 press line | Own | 84 | 0 | Balance not burned goes to landfill at \$46/ton |
| Door line trim, Plant 2 | Own | 4 | 0 | Running since 1/19/2026 |
| Urban wood | Miami Valley Wood Recovery, Moraine | 40 | 14 | Contract month to month. 241.2 clean wood certificate on file, exp. 12/31/2026 |
| Processed tie fuel | Tri-County Tie Recovery, Lima | 60 | 6 | Offer, 3-year term |

**Sheet: Equipment**

| Steam plant equipment, for reference |   |   |   |   |   |
|---|---|---|---|---|---|
| Unit | Type | Steam, klb/h | Minimum stable, klb/h | Efficiency, % HHV | Notes |
| B-1 (EU B001) | Watertube package, natural gas | 50 | 6 | 82 | Same 650 psig / 750 F header as B-2. Kept on hot standby |
| B-2 (EU B002) | Stoker, wood | See data sheet | 60 | See data sheet | Baseload |
| TG-1 | Extraction/condensing turbine, 11.5 MW |   |   |   |   |
| Gas heating value: 1,020 Btu/scf (CenterPoint bill, Mar 2026) |   |   |   |   |   |

## Rev\_7\_ready\_for\_signature\_Wong.eml

[Open the file](inputs/Rev_7_ready_for_signature_Wong.eml) · email, 1 KB

```
From: Raymond Wong <rwong@harshmancabinet.com>
To: Latoya Hughes <lhughes@harshmancabinet.com>
Cc: Susan Cook <scook@harshmancabinet.com>, Yasmin Garza <ygarza@harshmancabinet.com>
Date: Mon, 06 Apr 2026 15:41:00 -0400
Subject: OPS-B2 Rev 7 ready for signature

Latoya,

Rev 7 is attached. The press line needs 156 klb/h around the clock from
the first week of July, and this is the set of numbers that gets B-2
there. The pieces lean on each other: 156 only fits under 240 MMBtu/h if
the blend is dry, the dry fuel is mostly panel trim, the panel trim pushes
NOx up, and dropping O2 to 3.6 pulls NOx back down. I'd rather you didn't
pick it apart line by line, because if one goes the rest goes.

Lime, ESP power and the stack test schedule are savings I found along the
way. They don't affect the load.

I checked everything against the permit extract Emeka left us. He's on
leave until May 4.

Yasmin still has to sign the operations line. She wasn't keen on 3.6% O2
but the trial passed.

Raymond
```

## Scioto\_fuel\_lab\_results\_Nov25-Mar26.xlsx

[Open the file](inputs/Scioto_fuel_lab_results_Nov25-Mar26.xlsx) · Excel workbook, 10 KB

**Sheet: Results**

| Scioto Fuels Laboratory, Columbus, OH |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Client: Harshman Cabinet Corporation, Dayton Powerhouse   \|   Project HCC-B2-FUEL   \|   Cumulative results, Nov 2025 to Mar 2026 |   |   |   |   |   |   |   |   |   |   |
| Moisture as received. All other results dry basis. HHV = gross (higher) heating value. Released by P. Gonzalez, 2 Apr 2026 |   |   |   |   |   |   |   |   |   |   |
| Lab no. | Sampled | Fuel | Moisture, % as rec'd | Ash, % dry | HHV, Btu/lb dry | Chlorine, mg/kg dry | Mercury, mg/kg dry | Nitrogen, % dry | Sulfur, % dry | Remarks |
| 25-03100 | 2025-11-05 | Green hardwood chips/hog | 43.6 | 2.1 | 8390 | 74 | 0.04 | 0.24 | 0.02 | Stack test run 1 composite |
| 25-03101 | 2025-11-05 | Green hardwood chips/hog | 44.5 | 2.3 | 8410 | 77 | 0.041 | 0.26 | 0.02 | Stack test run 2 composite |
| 25-03102 | 2025-11-05 | Green hardwood chips/hog | 43.9 | 2.2 | 8400 | 74 | 0.039 | 0.25 | 0.02 | Stack test run 3 composite |
| 25-03103 | 2025-11-05 | Kiln-dried sawdust &amp; trim | 7.9 | 0.6 | 8510 | 39 | 0.02 | 0.12 | 0.01 | Stack test run 1 composite |
| 25-03104 | 2025-11-05 | Kiln-dried sawdust &amp; trim | 8.2 | 0.5 | 8490 | 41 | 0.021 | 0.13 | 0.01 | Stack test run 2 composite |
| 25-03105 | 2025-11-05 | Kiln-dried sawdust &amp; trim | 7.9 | 0.6 | 8500 | 40 | 0.019 | 0.12 | 0.01 | Stack test run 3 composite |
| 25-03106 | 2025-11-05 | Panel trim (PB/MDF) | 6.1 | 1.3 | 8360 | 887 | 0.03 | 3.4 | 0.04 | Stack test run 1 composite |
| 25-03107 | 2025-11-05 | Panel trim (PB/MDF) | 5.9 | 1.2 | 8340 | 921 | 0.031 | 3.5 | 0.04 | Stack test run 2 composite |
| 25-03108 | 2025-11-05 | Panel trim (PB/MDF) | 6 | 1.3 | 8350 | 892 | 0.029 | 3.4 | 0.04 | Stack test run 3 composite |
| 25-03109 | 2025-11-05 | Processed urban wood | 21.7 | 5.7 | 8090 | 641 | 0.109 | 0.9 | 0.08 | Stack test run 1 composite |
| 25-03110 | 2025-11-05 | Processed urban wood | 22.5 | 6.1 | 8110 | 662 | 0.112 | 1 | 0.08 | Stack test run 2 composite |
| 25-03111 | 2025-11-05 | Processed urban wood | 21.8 | 5.9 | 8100 | 647 | 0.109 | 0.9 | 0.08 | Stack test run 3 composite |
| 25-03315 | 2025-12-04 | Green hardwood chips/hog | 44.5 | 2 | 8410 | 73 | 0.039 | 0.25 | 0.02 |   |
| 25-03316 | 2025-12-04 | Kiln-dried sawdust &amp; trim | 8.1 | 0.6 | 8490 | 41 | 0.02 | 0.12 | 0.01 |   |
| 25-03317 | 2025-12-04 | Panel trim (PB/MDF) | 6 | 1.3 | 8360 | 879 | 0.03 | 3.3 | 0.04 |   |
| 25-03402 | 2025-12-16 | Green hardwood chips/hog | 45.2 | 2.4 | 8380 | 77 | 0.04 | 0.25 | 0.02 |   |
| 25-03403 | 2025-12-16 | Kiln-dried sawdust &amp; trim | 8 | 0.6 | 8510 | 38 | 0.019 | 0.12 | 0.01 |   |
| 25-03404 | 2025-12-16 | Panel trim (PB/MDF) | 5.8 | 1.2 | 8340 | 933 | 0.029 | 3.3 | 0.04 |   |
| 25-03405 | 2025-12-16 | Processed urban wood | 21.6 | 6.3 | 8100 | 652 | 0.111 | 0.9 | 0.08 |   |
| 25-03497 | 2025-12-29 | Green hardwood chips/hog | 45.6 | 2.4 | 8410 | 75 | 0.038 | 0.25 | 0.02 |   |
| 25-03498 | 2025-12-29 | Kiln-dried sawdust &amp; trim | 7.8 | 0.6 | 8500 | 41 | 0.021 | 0.12 | 0.01 |   |
| 25-03499 | 2025-12-29 | Panel trim (PB/MDF) | 5.9 | 1.4 | 8350 | 905 | 0.031 | 3.5 | 0.04 |   |
| 26-03570 | 2026-01-08 | Green hardwood chips/hog | 45.4 | 2 | 8410 | 77 | 0.04 | 0.25 | 0.02 |   |
| 26-03571 | 2026-01-08 | Kiln-dried sawdust &amp; trim | 8 | 0.6 | 8490 | 38 | 0.019 | 0.12 | 0.01 |   |
| 26-03572 | 2026-01-08 | Panel trim (PB/MDF) | 5.9 | 1.3 | 8360 | 912 | 0.029 | 3.5 | 0.04 |   |
| 26-03671 | 2026-01-22 | Green hardwood chips/hog | 46.1 | 2.1 | 8380 | 75 | 0.038 | 0.25 | 0.02 |   |
| 26-03672 | 2026-01-22 | Kiln-dried sawdust &amp; trim | 8.1 | 0.6 | 8510 | 41 | 0.021 | 0.12 | 0.01 |   |
| 26-03673 | 2026-01-22 | Panel trim (PB/MDF) | 6.1 | 1.4 | 8280 | 1870 | 0.031 | 3.3 | 0.04 |   |
| 26-03674 | 2026-01-22 | Processed urban wood | 21.9 | 6.5 | 8100 | 644 | 0.109 | 0.9 | 0.08 |   |
| 26-03724 | 2026-01-29 | Green hardwood chips/hog | 46.5 | 2.2 | 8410 | 73 | 0.039 | 0.25 | 0.02 | Snow/ice in load |
| 26-03725 | 2026-01-29 | Kiln-dried sawdust &amp; trim | 8 | 0.6 | 8500 | 41 | 0.02 | 0.12 | 0.01 |   |
| 26-03726 | 2026-01-29 | Panel trim (PB/MDF) | 6.1 | 1.4 | 8290 | 2140 | 0.03 | 3.4 | 0.04 | Lt-coloured film on some pieces |
| 26-03776 | 2026-02-05 | Green hardwood chips/hog | 46.8 | 2.5 | 8410 | 75 | 0.038 | 0.25 | 0.02 |   |
| 26-03777 | 2026-02-05 | Kiln-dried sawdust &amp; trim | 8.4 | 0.6 | 8490 | 41 | 0.021 | 0.12 | 0.01 |   |
| 26-03778 | 2026-02-05 | Panel trim (PB/MDF) | 5.8 | 1.4 | 8300 | 1760 | 0.031 | 3.3 | 0.04 |   |
| 26-03863 | 2026-02-17 | Green hardwood chips/hog | 47.5 | 1.9 | 8380 | 73 | 0.039 | 0.25 | 0.02 |   |
| 26-03864 | 2026-02-17 | Kiln-dried sawdust &amp; trim | 8 | 0.6 | 8510 | 41 | 0.02 | 0.12 | 0.01 |   |
| 26-03865 | 2026-02-17 | Panel trim (PB/MDF) | 6.3 | 1.4 | 8280 | 2390 | 0.03 | 3.5 | 0.04 | Film/foil fragments in sub-sample; re-run, 2,410 |
| 26-03866 | 2026-02-17 | Processed urban wood | 21.5 | 5.9 | 8100 | 656 | 0.112 | 0.9 | 0.08 |   |
| 26-03930 | 2026-02-26 | Green hardwood chips/hog | 47.9 | 2.2 | 8410 | 77 | 0.04 | 0.25 | 0.02 |   |
| 26-03931 | 2026-02-26 | Kiln-dried sawdust &amp; trim | 8 | 0.6 | 8500 | 38 | 0.019 | 0.12 | 0.01 |   |
| 26-03932 | 2026-02-26 | Panel trim (PB/MDF) | 6.2 | 1.4 | 8290 | 1620 | 0.029 | 3.4 | 0.04 |   |
| 26-03982 | 2026-03-05 | Green hardwood chips/hog | 47.4 | 1.9 | 8410 | 73 | 0.039 | 0.25 | 0.02 |   |
| 26-03983 | 2026-03-05 | Kiln-dried sawdust &amp; trim | 7.8 | 0.6 | 8490 | 41 | 0.02 | 0.12 | 0.01 |   |
| 26-03984 | 2026-03-05 | Panel trim (PB/MDF) | 6 | 1.4 | 8300 | 2060 | 0.03 | 3.3 | 0.04 |   |
| 26-04034 | 2026-03-12 | Processed tie fuel (vendor sample) | 18.2 | 4.1 | 9060 | 590 | 0.059 | 0.5 | 0.31 | Creosote odor. Submitted by K. Edwards |
| 26-04035 | 2026-03-12 | Processed tie fuel (vendor sample) | 17.8 | 4.4 | 9040 | 600 | 0.057 | 0.5 | 0.33 | Creosote odor |
| 26-04071 | 2026-03-17 | Green hardwood chips/hog | 48.1 | 1.8 | 8380 | 77 | 0.04 | 0.25 | 0.02 |   |
| 26-04072 | 2026-03-17 | Kiln-dried sawdust &amp; trim | 8.2 | 0.6 | 8510 | 38 | 0.019 | 0.12 | 0.01 |   |
| 26-04073 | 2026-03-17 | Panel trim (PB/MDF) | 6.1 | 1.4 | 8280 | 2510 | 0.029 | 3.4 | 0.04 | Film fragments. Result confirmed by re-digestion |
| 26-04074 | 2026-03-17 | Processed urban wood | 22.2 | 5.8 | 8100 | 648 | 0.108 | 0.9 | 0.08 |   |
| 26-04138 | 2026-03-26 | Green hardwood chips/hog | 48.5 | 2.1 | 8410 | 75 | 0.038 | 0.25 | 0.02 |   |
| 26-04139 | 2026-03-26 | Kiln-dried sawdust &amp; trim | 8.3 | 0.6 | 8500 | 41 | 0.021 | 0.12 | 0.01 |   |
| 26-04140 | 2026-03-26 | Panel trim (PB/MDF) | 6.2 | 1.5 | 8290 | 1580 | 0.031 | 3.5 | 0.04 | Film on approx. 1 piece in 15 |
| 26-04148 | 2026-03-27 | Panel trim (PB/MDF) | 6.1 | 1.2 | 8350 | 897 | 0.03 | 3.4 | 0.04 | Client ID "Plant 1 press line hopper, ahead of bunker" |

**Sheet: Methods**

| Parameter | Method | Reporting limit |
|---|---|---|
| Sampling (by client) | Composite of 3 belt cuts, quartered |   |
| Moisture | ASTM E871 | 0.1 % |
| Ash | ASTM D1102 | 0.1 % |
| HHV | ASTM E711 | 10 Btu/lb |
| Chlorine | ASTM E776 / EPA 9056A | 10 mg/kg |
| Mercury | EPA 7471B | 0.002 mg/kg |
| Nitrogen | ASTM E778 | 0.05 % |
| Sulfur | ASTM D4239 | 0.01 % |
| Samples are tested as submitted. Fuel descriptions are the client's. |   |   |

## Stack\_test\_B002\_Nov2024\_summary\_letter.pdf

[Open the file](inputs/Stack_test_B002_Nov2024_summary_letter.pdf) · PDF, 3 KB

```
Ridgeline Air Testing, LLC   RAT-24-1093 summary
Page 1
Ridgeline Air Testing, LLC
Fairborn, Ohio
December 19, 2024
Emeka Torres
Harshman Cabinet Corporation
2400 Wagner Ford Road, Dayton, OH 45414
Summary letter, B002 annual test, November 12 and 13, 2024. Report RAT-24-1093
Emeka, here is the short version you asked for. The full report went to RAPCA through your portal on December
18.
Pollutant
Units
Run 1
Run 2
Run 3
Average
Permit limit
CO
ppmvd at 3% O2
812
773
785
790
1,500
Filterable PM
lb/MMBtu
0.0176
0.0183
0.0181
0.0180
0.030 / 0.037
HCl
lb/MMBtu
0.0106
0.0112
0.0109
0.0109
0.022
Mercury
lb/MMBtu
3.66E-06
3.79E-06
3.65E-06
3.70E-06
5.7E-06
Plant data, run averages from the DCS:
Runs
Steam, klb/h
AIT-210 O2, % (lowest
hour)
Lime, lb/h
ESP total, kW
CO-1 to 3 (Nov 12)
139.2 / 140.1 / 139.8
5.24 (5.10)
332 / 330 / 334
61.0 / 60.8 / 61.3
5/26A/29-1 to 3 (Nov 13)
140.6 / 142.1 / 141.3
5.31 (5.19)
333 / 330 / 336
60.4 / 60.0 / 60.7
Fuel mix by heat input, from your figures: green 63%, kiln-dried 19%, panel trim 14%, urban wood 4%. Your
spreadsheet put chlorine input at 0.0241 lb/MMBtu and mercury input at 4.1E-06 lb/MMBtu.
Call me if RAPCA has questions.
Tiffany Fields, QSTI
Project Manager
```

## Stack\_test\_B002\_Nov2025\_RAT-25-1187.pdf

[Open the file](inputs/Stack_test_B002_Nov2025_RAT-25-1187.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Ridgeline Air Testing, LLC   RAT-25-1187 Rev 0
Page 1
Ridgeline Air Testing, LLC
Fairborn, Ohio
Emission Test Report
Wood-fired Boiler No. 2 (EU B002)
Harshman Cabinet Corporation, Dayton, Ohio
Test dates: November 4 and 5, 2025
Item
Entry
Report no.
RAT-25-1187, Rev 0
Issued
December 22, 2025
Project manager
Tiffany Fields, QSTI
Client contacts
Emeka Torres (environmental), Yasmin Garza (operations)
Agency observer
RAPCA, on site November 5
Pollutants
CO, NH3 (Nov 4). Filterable PM, HCl, mercury (Nov 5)

--- page 2 of 4 ---
Ridgeline Air Testing, LLC   RAT-25-1187 Rev 0
Page 2
1. Summary of results
Ridgeline tested the B002 stack to meet the annual test requirement in permit P0129446 f)(1). Three runs were
done for each pollutant. Results are in Table 1. All runs were valid.
Table 1. Results against the permit
Pollutant
Units
Run 1
Run 2
Run 3
Average
Permit limit (1)
CO
ppmvd at 3% O2
968
1,012
1,086
1,022
1,500
Filterable PM
lb/MMBtu
0.0199
0.0214
0.0202
0.0205
0.030 (Db); 0.037 (DDDDD)
HCl
lb/MMBtu
0.0119
0.0134
0.0125
0.0126
0.022
Mercury
lb/MMBtu
4.05E-06
4.31E-06
4.09E-06
4.15E-06
5.7E-06
NH3 slip
ppmvd at 3% O2
8.8
9.4
9.1
9.1
20
(1) Limits are copied from permit P0129446 as supplied by the client. Ridgeline has not reviewed the applicability of other standards.
2. Source description
B002 is a spreader stoker with a traveling grate. Flue gas goes through the superheater, boiler bank,
economizer, air heater, multiclone, lime injection duct, three-field dry ESP and ID fan to a 135 ft stack. Urea
solution is injected in the upper furnace. The plant's own O2 probe is at the economizer outlet. The test ports are
in the stack at 110 ft, after the air heater, ESP and fan.
The plant chose the load and fuel mix. Client staff said both were representative of normal operation at the high
end. The trim controller was in automatic with a setpoint of 5.0%, biased down by the operator on the afternoon
of Nov 4 and on Nov 5.
3. Test methods
Parameter
EPA method
Runs
Notes
Flow, moisture
1, 2, 4
All
O2, CO2
3A
All
Dried sample, stack
CO
10
3 x 60 min
NDIR, dried sample
Filterable PM / HCl
5 / 26A combined
3 x 120 min
2.1 to 2.2 dscm per run
Mercury
29
3 x 120 min
Alongside 5/26A, 3.1 dscm or more per run
NH3
CTM-027
3 x 60 min
lb/MMBtu
19
Fd 9,240 dscf/MMBtu

--- page 3 of 4 ---
Ridgeline Air Testing, LLC   RAT-25-1187 Rev 0
Page 3
4. Detailed results
Table 2. CO, November 4, 2025
Run
Time
Stack O2, % dry (3A)
CO, ppmvd as measured
CO, ppmvd at 3% O2
CO-1
0912-1012
7.3
735
968
CO-2
1041-1141
7.2
775
1,012
CO-3
1208-1308
7.0
843
1,086
Average
7.2
784
1,022
Table 3. PM, HCl and mercury, November 5, 2025
Parameter
Run 1
Run 2
Run 3
Average
Time
0825-1025
1112-1312
1358-1558
Stack O2, % dry (3A)
7.3
7.1
7.2
7.2
Stack moisture, %
16.8
17.1
16.9
16.9
Stack temperature, F
338
341
340
340
Flow, dscfm
52,302
52,034
51,897
52,078
Heat input, MMBtu/h (2)
221.0
223.1
220.9
221.7
PM, gr/dscf
0.0098
0.0107
0.0100
0.0102
PM, lb/MMBtu
0.0199
0.0214
0.0202
0.0205
HCl, ppmvd
8.9
10.1
9.4
9.4
HCl, lb/MMBtu
0.0119
0.0134
0.0125
0.0126
Mercury, ug/dscm
4.57
4.93
4.65
4.72
Mercury, lb/MMBtu
4.05E-06
4.31E-06
4.09E-06
4.15E-06
(2) From steam flow, 1,158 Btu/lb net and data sheet efficiency for the test blend moisture.
5. Process data
Hourly averages of 15-minute readings, from the plant DCS. Values are as displayed by the plant instruments
and have not been altered.
Table 4. Plant process data
Date
Run
Hour
Steam FIT-101,
klb/h
O2 AIT-210,
%
Lime
WIT-410, lb/h
ESP JI-501T,
kW
Opacity,
%
Nov 4
CO-1
0912-1012
133.8
4.98
351
63.9
4.1
Nov 4
CO-2
1041-1141
134.9
4.86
347
63.5
4.3
Nov 4
CO-3
1208-1308
135.6
4.71
349
63.2
4.4
Nov 5
5/26A/29-1
0825-0925
136.9
4.62
349
63.1
4.4
Nov 5
5/26A/29-1
0925-1025
137.7
4.48
353
62.8
4.6
Nov 5
5/26A/29-2
1112-1212
138.3
4.31
341
61.9
5.2
Nov 5
5/26A/29-2
1212-1312
138.9
4.37
343
61.7
5.0
Nov 5
5/26A/29-3
1358-1458
137.0
4.55
352
62.6
4.7
Nov 5
5/26A/29-3
1458-1558
137.4
4.60
350
62.9
4.5

--- page 4 of 4 ---
Ridgeline Air Testing, LLC   RAT-25-1187 Rev 0
Page 4
6. Fuel during the November 5 runs
Belt scale totals for each 120-minute run, as fired. Composite samples were cut by the plant during each run and
sent to Scioto Fuels Laboratory.
Table 5. Fuel fed, wet short tons
Fuel
Run 1
Run 2
Run 3
Total
Green hardwood chips/hog
27.10
27.60
27.30
82.00
Kiln-dried sawdust & trim
6.23
6.30
6.18
18.71
Panel trim (PB/MDF)
4.48
4.58
4.50
13.56
Processed urban wood
1.40
1.46
1.36
4.22
Table 6. Fuel analysis by run (moisture as received; the rest dry basis)
Fuel
Run
Moisture, %
HHV, Btu/lb
Cl, mg/kg
Hg, mg/kg
Ash, %
Green hardwood chips/hog
1
43.6
8,390
74
0.040
2.1
Green hardwood chips/hog
2
44.5
8,410
77
0.041
2.3
Green hardwood chips/hog
3
43.9
8,400
74
0.039
2.2
Kiln-dried sawdust & trim
1
7.9
8,510
39
0.020
0.6
Kiln-dried sawdust & trim
2
8.2
8,490
41
0.021
0.5
Kiln-dried sawdust & trim
3
7.9
8,500
40
0.019
0.6
Panel trim (PB/MDF)
1
6.1
8,360
887
0.030
1.3
Panel trim (PB/MDF)
2
5.9
8,340
921
0.031
1.2
Panel trim (PB/MDF)
3
6.0
8,350
892
0.029
1.3
Processed urban wood
1
21.7
8,090
641
0.109
5.7
Processed urban wood
2
22.5
8,110
662
0.112
6.1
Processed urban wood
3
21.8
8,100
647
0.109
5.9
Panel trim was raw particleboard and MDF edge trim from the Plant 1 press line. No other fuels were fired.
Ridgeline did not calculate fuel chlorine or mercury input.
7. Quality assurance
Pre- and post-test leak checks were within 0.02 cfm. CO and O2 analyzer drift was under 1.2% of span. Method
5 blanks were below detection. Isokinetic rates ran from 97.1% to 103.8%. Audit samples for HCl and mercury
were within the acceptance range.
I have reviewed this report and believe it to be accurate.
Tiffany Fields, QSTI, Project Manager
December 22, 2025
```

## TitleV\_P0129446\_extract\_B001\_B002.pdf

[Open the file](inputs/TitleV_P0129446_extract_B001_B002.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
P0129446   Harshman Cabinet Corporation, Dayton   Facility ID 0857041187
Page 1
Final Division of Air Pollution Control
Title V Permit
for
Harshman Cabinet Corporation, Dayton
Item
Entry
Facility ID
0857041187
Permit number
P0129446
Permit type
Renewal
Issued
3/8/2022
Effective
3/29/2022
Expiration
3/29/2027
Facility address
2400 Wagner Ford Road, Dayton, OH 45414
Local air agency
Regional Air Pollution Control Agency (RAPCA), Dayton
Copy
Extract made by E. Torres for powerhouse use. Parts A (selected terms), B and C (B001, B002). Terms
for the coating, press and wood-working emissions units are left out.
Part A: Standard Terms and Conditions (selected)
3. Records. Records of all required monitoring data and support information shall be kept for at least five years from
the date of the sample, measurement, report or application.
5. Deviation reports. Except as may otherwise be provided in the terms for a specific emissions unit, the permittee
shall submit written reports to the local air agency of (i) any deviations from federally enforceable emission
limitations, operational restrictions and control device operating parameter limitations, (ii) the probable cause of
such deviations, and (iii) any corrective actions or preventive measures taken. The reports shall be submitted
quarterly, by January 31, April 30, July 31 and October 31 of each year, and shall cover the previous calendar
quarter. If there were none, the report shall say so.
6. Malfunctions. Malfunctions shall be reported immediately to RAPCA under OAC rule 3745-15-06.
9. Reopening for cause. This permit will be reopened before its expiration if additional applicable requirements
under the Clean Air Act become applicable to the facility and the remaining permit term is three years or more.
10. Duty to comply. The permittee must comply with all terms of this permit. For applicable requirements that will
become effective during the permit term, the permittee shall meet those requirements on a timely basis.
14. Permit-to-install. No emissions unit may be modified, and no new fuel or raw material may be used that the
permit does not authorize, until a permit-to-install (PTI) has been obtained under OAC Chapter 3745-31.
17. Compliance certification. An annual compliance certification shall be submitted by April 30, covering the
previous calendar year.
Part B: Facility-Wide Terms and Conditions
1. The facility is a major source of hazardous air pollutants. Emissions units B001 and B002 are subject to 40 CFR
Part 63, Subpart DDDDD, National Emission Standards for Hazardous Air Pollutants for Major Sources:
Industrial, Commercial, and Institutional Boilers and Process Heaters. The permittee shall comply with the
applicable requirements of Subpart DDDDD and Subpart A, including any amendments, by the compliance
dates they set.
2. The complete rule may be found at www.ecfr.gov or obtained from RAPCA. Where a limit in Part C is taken from
Subpart DDDDD, it is the limit in effect on the date this permit was issued.

--- page 2 of 3 ---
P0129446   Harshman Cabinet Corporation, Dayton   Facility ID 0857041187
Page 2
3. Semiannual compliance reports under 40 CFR 63.7550 are due January 31 and July 31, through CEDRI.
Part C: Emissions Unit Terms and Conditions
1. B001, Boiler No. 1
Operations, property and/or equipment description: 62 MMBtu/hr natural gas-fired package watertube boiler,
low-NOx burner, flue gas recirculation. Installed 1998.
a) Applicable requirements: OAC 3745-31-05(D) (PTI P0104410); 40 CFR Part 60 Subpart Dc; 40 CFR Part 63
Subpart DDDDD (unit designed to burn gas 1 fuel, work practice standards only).
b) The maximum natural gas usage shall not exceed 250 MMscf per rolling 12-month period.
c) Natural gas is the only fuel allowed. There is no restriction on hours of operation or on operation at the same
time as B002.
d) The permittee shall record gas usage each month and the rolling 12-month total. Tune-up annually.
2. B002, Boiler No. 2
Operations, property and/or equipment description: Wood-fired spreader stoker with traveling grate, 240
MMBtu/hr maximum heat input. Construction commenced June 2006, initial startup September 2007. Controls:
multiclone, selective non-catalytic reduction (SNCR), hydrated lime dry sorbent injection (DSI), three-field dry
electrostatic precipitator (ESP). Two natural gas burners, 45 MMBtu/hr each.
b) Applicable emission limitations and control requirements
Term
Rule
Limitation
b)(1)a.
OAC 3745-31-10 through 20 (PSD, best
available control technology), PTI P0102217
NOx: 0.20 lb/MMBtu heat input, 30-day rolling average; and 200 tons
per rolling 12-month period.
CO: 950 tons per rolling 12-month period.
Ammonia slip: 20 ppmvd corrected to 3% O2, average of three runs or
CEMS-equivalent hourly average.
b)(1)b.
40 CFR Part 60 Subpart Db (60.43b)
Filterable PM: 0.030 lb/MMBtu heat input.
Opacity: 20% as a 6-minute average, except one 6-minute period per
hour of not more than 27%.
b)(1)c.
40 CFR Part 63 Subpart DDDDD, Table 2.
Existing unit; stoker/sloped grate/other
designed to burn wet biomass
HCl: 0.022 lb/MMBtu.
Mercury: 5.7E-06 lb/MMBtu.
CO: 1,500 ppmvd at 3% O2, 3-run average.
Filterable PM: 0.037 lb/MMBtu.
b)(1)d.
OAC 3745-17-07(A), 3745-17-10(C)
Less stringent than or equal to b)(1)b.
b)(2)a. The limits in b)(1)b and b)(1)c apply at all times except, for b)(1)c, during startup and shutdown, when
the work practices in Table 3 of Subpart DDDDD apply.
c) Operational restrictions
(1) The heat input to B002 shall not exceed 240 MMBtu/hr as a 24-hour block average. Heat input shall be
calculated from metered steam flow, the net enthalpy rise and the boiler efficiency on the manufacturer's
data sheet for the as-fired moisture of the fuel blend being burned.
(2) Only these fuels may be burned in B002: (a) wood and bark; (b) wood residues from cabinet and panel
manufacturing, including resinated wood as defined in 40 CFR 241.2; (c) clean construction and demolition
wood as defined in 40 CFR 241.2, with a supplier certification on file; (d) natural gas for startup, shutdown
and flame stabilization. No material that is a solid waste under 40 CFR Part 241 when burned shall be fired.
(3) The total secondary power to the ESP shall be kept at or above the lowest run average from the most recent
three-run test that showed compliance with the PM limit in b)(1)b, as a 3-hour block average.
(4) Operating limits for B002 under Subpart DDDDD shall be set for flue gas oxygen, steam load, sorbent
injection rate, and chlorine and mercury input from fuel, as provided in 40 CFR 63.7530 and Tables 4, 7

--- page 3 of 3 ---
P0129446   Harshman Cabinet Corporation, Dayton   Facility ID 0857041187
Page 3
and 8, and re-set after each performance test. Oxygen, load and sorbent rate are 30-day rolling averages.
Fuel chlorine and mercury input are determined from monthly fuel records. Opacity shall not exceed 10%
as a daily block average.
d) Monitoring and recordkeeping
(1) NOx and O2 CEMS at the stack, certified to 40 CFR Part 60 Appendix B; COMS at the ESP outlet;
continuous monitors for the parameters in c)(3) and c)(4).
(2) An oxygen analyzer system, with trim, at the economizer outlet. No CO CEMS is required while this system
is used.
(3) Each fuel shall be sampled and analyzed at least once per calendar quarter for moisture, heating value,
chlorine and mercury.
(4) The permittee shall record each month the type and amount of each fuel burned and the calculations that
show the chlorine and mercury input are within the operating limits.
e) Reporting
(1) Quarterly deviation reports shall identify each exceedance of the limits in b) and c), and each period in which
a fuel not listed in c)(2) was burned.
f) Testing
(1) Performance tests for PM, HCl, mercury and CO shall be conducted each year, no more than 13 months after
the previous test. A pollutant may move to a less frequent schedule only as provided in 40 CFR 63.7515.
(2) Notice of intent to test shall be sent at least 60 days before the test. Tests shall be run at representative
operating load and on the fuel or fuel mix with the highest content of the pollutant the permittee expects to
burn.
(3) Test reports are due within 60 days after the test is completed.
(4) The B002 tune-up shall be done annually, or once every five years while a continuous oxygen trim system is
in use.
g) Startup and shutdown
(1) Natural gas only until stable ignition. The ESP shall be energized before solid fuel is fed. Sorbent and urea
injection shall start as soon as the manufacturer's temperature permissives are met. Startup ends when
steam is first supplied to the header for any purpose.
(2) During shutdown, all controls shall stay in service until solid fuel is burned off the grate.
End of extract. E. Torres, 1/12/2026
```
