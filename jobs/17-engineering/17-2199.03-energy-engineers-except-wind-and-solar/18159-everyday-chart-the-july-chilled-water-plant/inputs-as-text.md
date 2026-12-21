# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CUP\_Equipment\_and\_Points.xlsx

[Open the file](inputs/CUP_Equipment_and_Points.xlsx) · Excel workbook, 8 KB

**Sheet: Equipment**

| Central Utility Plant: equipment |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tag | Description | Capacity | Design flow, gpm | Motor, hp | Drive | Installed | Remarks |
| CH-1 | Centrifugal chiller | 1,000 tons | 2000 |   | VFD | 2017 | Condenser tubes brushed Feb 2026 |
| CH-2 | Centrifugal chiller | 1,000 tons | 2000 |   | Constant speed | 2004 | 9 condenser tubes plugged 2019. Condenser tubes brushed Mar 2025 and Jul 2026 |
| CH-3 | Magnetic bearing centrifugal chiller | 600 tons | 1200 |   | VFD | 2019 | Condenser tubes brushed Feb 2026 |
| PCHP-1 | Primary chilled water pump, CH-1 | 60 ft head | 2000 | 40 | Constant speed | 2017 |   |
| PCHP-2 | Primary chilled water pump, CH-2 | 60 ft head | 2000 | 40 | Constant speed | 2004 |   |
| PCHP-3 | Primary chilled water pump, CH-3 | 60 ft head | 1200 | 25 | Constant speed | 2019 |   |
| CWP-1 | Condenser water pump, CH-1 | 75 ft head | 3000 | 75 | Constant speed | 2017 |   |
| CWP-2 | Condenser water pump, CH-2 | 75 ft head | 3000 | 75 | Constant speed | 2004 |   |
| CWP-3 | Condenser water pump, CH-3 | 75 ft head | 1800 | 50 | Constant speed | 2019 |   |
| SCHP-1, -2 | Secondary chilled water pumps | 120 ft head, each | 2400 | 100 | VFD | 2012 | One kW meter on the common feeder |
| CT-1, -2, -3 | Cooling tower cells, induced draft | 1,000 tons each |   | 40 | VFD | 2012 | Condenser water setpoint 75 °F |

**Sheet: Points**

| Central Utility Plant: trend points |   |   |   |
|---|---|---|---|
| Point | Description | Units | Source |
| CH1.STS | CH-1 run status at end of interval | 1 = running |   |
| CH1.KW | CH-1 input power | kW | Power meter |
| CH1.CHW.FLOW | CH-1 evaporator water flow | gpm | Magnetic flow meter |
| CH1.CHW.EWT | CH-1 chilled water entering evaporator | °F | Matched RTD pair, calibrated Apr 2026 |
| CH1.CHW.LWT | CH-1 chilled water leaving evaporator | °F | Matched RTD pair, calibrated Apr 2026 |
| CH1.CDW.FLOW | CH-1 condenser water flow | gpm | Magnetic flow meter |
| CH1.CDW.EWT | CH-1 condenser water entering | °F | Matched RTD pair, calibrated Apr 2026 |
| CH1.CDW.LWT | CH-1 condenser water leaving | °F | Matched RTD pair, calibrated Apr 2026 |
| CH1.CDS.SAT | CH-1 condenser saturated refrigerant temperature | °F | Chiller panel, from condenser pressure |
| CH2.STS | CH-2 run status at end of interval | 1 = running |   |
| CH2.KW | CH-2 input power | kW | Power meter |
| CH2.CHW.FLOW | CH-2 evaporator water flow | gpm | Magnetic flow meter |
| CH2.CHW.EWT | CH-2 chilled water entering evaporator | °F | Matched RTD pair, calibrated Apr 2026 |
| CH2.CHW.LWT | CH-2 chilled water leaving evaporator | °F | Matched RTD pair, calibrated Apr 2026 |
| CH2.CDW.FLOW | CH-2 condenser water flow | gpm | Magnetic flow meter |
| CH2.CDW.EWT | CH-2 condenser water entering | °F | Matched RTD pair, calibrated Apr 2026 |
| CH2.CDW.LWT | CH-2 condenser water leaving | °F | Matched RTD pair, calibrated Apr 2026 |
| CH2.CDS.SAT | CH-2 condenser saturated refrigerant temperature | °F | Chiller panel, from condenser pressure |
| CH3.STS | CH-3 run status at end of interval | 1 = running |   |
| CH3.KW | CH-3 input power | kW | Power meter |
| CH3.CHW.FLOW | CH-3 evaporator water flow | gpm | Magnetic flow meter |
| CH3.CHW.EWT | CH-3 chilled water entering evaporator | °F | Matched RTD pair, calibrated Apr 2026 |
| CH3.CHW.LWT | CH-3 chilled water leaving evaporator | °F | Matched RTD pair, calibrated Apr 2026 |
| CH3.CDW.FLOW | CH-3 condenser water flow | gpm | Magnetic flow meter |
| CH3.CDW.EWT | CH-3 condenser water entering | °F | Matched RTD pair, calibrated Apr 2026 |
| CH3.CDW.LWT | CH-3 condenser water leaving | °F | Matched RTD pair, calibrated Apr 2026 |
| CH3.CDS.SAT | CH-3 condenser saturated refrigerant temperature | °F | Chiller panel, from condenser pressure |
| PCHP1.KW | PCHP-1 power | kW | Power meter |
| PCHP2.KW | PCHP-2 power | kW | Power meter |
| PCHP3.KW | PCHP-3 power | kW | Power meter |
| CWP1.KW | CWP-1 power | kW | Power meter |
| CWP2.KW | CWP-2 power | kW | Power meter |
| CWP3.KW | CWP-3 power | kW | Power meter |
| SCHP.KW | SCHP-1 and SCHP-2 combined power | kW | Power meter |
| CTF1.KW | Tower cell CT-1 fan power | kW | Power meter |
| CTF2.KW | Tower cell CT-2 fan power | kW | Power meter |
| CTF3.KW | Tower cell CT-3 fan power | kW | Power meter |
| LOOP.FLOW | Campus loop flow, secondary side | gpm | Magnetic flow meter |
| LOOP.CHWS | Campus loop supply temperature | °F | Matched RTD pair, calibrated Apr 2026 |
| LOOP.CHWR | Campus loop return temperature | °F | Matched RTD pair, calibrated Apr 2026 |
| OA.TEMP | Outdoor dry bulb | °F |   |
| OA.RH | Outdoor relative humidity | % |   |
| OA.WB | Outdoor wet bulb, calculated | °F |   |

## CUP\_Plant\_Log\_2026-07.xlsx

[Open the file](inputs/CUP_Plant_Log_2026-07.xlsx) · Excel workbook, 7 KB

**Sheet: July 2026**

| Central Utility Plant: operating log, July 2026 |   |   |   |   |
|---|---|---|---|---|
| Date | Time | Equipment | Entry | Operator |
| 2026-07-01 | 07:00 | Plant | Took over from nights. CH-1 on line. All readings normal. | E. Kaplan |
| 2026-07-01 | 14:20 | CT-2 | Topped up gearbox oil, 1 qt. | E. Kaplan |
| 2026-07-02 | 10:00 | CW system | CW strainer backwash. Condenser flow dips about 10 min. | K. Vandenberg |
| 2026-07-03 | 07:00 | Plant | University holiday (July 4 observed). Campus buildings on unoccupied schedule. | C. Davis |
| 2026-07-04 | 08:30 | Plant | Weekend rounds OK. | C. Davis |
| 2026-07-06 | 06:00 | CH-1 / CH-2 | Weekly rotation. CH-2 to lead. | E. Kaplan |
| 2026-07-06 | 11:15 | CH-2 | Condenser approach up since spring. Head pressure running high. Brushing is booked for the 14th. | E. Kaplan |
| 2026-07-07 | 13:40 | Water treatment | Weekly tower water test. Conductivity 1,420 µS, pH 8.4. In range. | K. Vandenberg |
| 2026-07-08 | 09:30 | CH-3 | Evaporator flow transmitter FT-3 stuck at 684 gpm. CH-3 running normally otherwise. Work order 26-0719. | K. Vandenberg |
| 2026-07-09 | 10:00 | CW system | CW strainer backwash. | K. Vandenberg |
| 2026-07-09 | 13:45 | CH-3 | FT-3 replaced and checked against the pump curve. Back in service. | C. Davis |
| 2026-07-11 | 09:00 | Plant | Weekend rounds OK. | E. Kaplan |
| 2026-07-13 | 06:00 | CH-1 / CH-2 | Weekly rotation. CH-1 to lead. | C. Davis |
| 2026-07-13 | 15:10 | CH-2 | Brushing contractor on site to stage equipment. Laydown on the north side. | C. Davis |
| 2026-07-14 | 06:00 | CH-2 | Shut down and locked out for condenser tube brushing. CH-1 and CH-3 carry the load until Thursday. | K. Vandenberg |
| 2026-07-14 | 09:30 | CH-2 | Condenser heads off. Soft brown silt in all tubes, thin hard scale toward the outlet end. Photos in work order 26-0688. | K. Vandenberg |
| 2026-07-14 | 13:30 | Water treatment | Weekly tower water test. Conductivity 1,390 µS, pH 8.3. | K. Vandenberg |
| 2026-07-15 | 15:30 | CH-2 | All open tubes brushed, two passes, and flushed. 9 tubes plugged in 2019 left as they were. Some hard scale would not come off. | K. Vandenberg |
| 2026-07-16 | 13:30 | CH-2 | Heads on, new gaskets. Filled and vented, no leaks. | E. Kaplan |
| 2026-07-16 | 15:30 | CH-2 | Lockout cleared. Released to BAS. | E. Kaplan |
| 2026-07-16 | 16:00 | CH-1 / CH-2 | CH-2 to lead so we can watch it after the cleaning. | E. Kaplan |
| 2026-07-17 | 08:10 | CH-2 | Running well. Approach much better than last week. | E. Kaplan |
| 2026-07-18 | 09:00 | Plant | Weekend rounds OK. | C. Davis |
| 2026-07-20 | 06:00 | CH-1 / CH-2 | No rotation this week. CH-2 stays in lead. | C. Davis |
| 2026-07-21 | 13:20 | Water treatment | Weekly tower water test. Conductivity 1,460 µS, pH 8.4. Bleed setpoint lowered slightly. | K. Vandenberg |
| 2026-07-22 | 02:00 | BAS | Trend server down. Plant ran on local control. Chillers not affected. | C. Davis |
| 2026-07-22 | 06:45 | BAS | Trend server restarted by IT. Trends for 02:00 to 06:45 were not recovered. | C. Davis |
| 2026-07-23 | 10:00 | CW system | CW strainer backwash. | K. Vandenberg |
| 2026-07-23 | 16:20 | Plant | Highest load this month so far, just under 1,800 tons. CH-1 and CH-2 on line. Loop supply holding. | K. Vandenberg |
| 2026-07-25 | 08:45 | Plant | Weekend rounds OK. | E. Kaplan |
| 2026-07-27 | 06:00 | CH-1 / CH-2 | Weekly rotation. CH-1 to lead. | E. Kaplan |
| 2026-07-28 | 13:30 | Water treatment | Weekly tower water test. Conductivity 1,370 µS, pH 8.3. | K. Vandenberg |
| 2026-07-29 | 14:00 | CT-3 | Fan belt squeal on start. Tensioned. | C. Davis |
| 2026-07-30 | 10:00 | CW system | CW strainer backwash. | K. Vandenberg |
| 2026-07-31 | 15:00 | Plant | Month end meter photos taken and filed. | C. Davis |

## CUP\_Trend\_2026-07.csv

[Open the file](inputs/CUP_Trend_2026-07.csv) · CSV table, 655 KB

| Trend export | Central Utility Plant | Tidewater Polytechnic University |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Range | 07/01/2026 00:00 to 08/01/2026 00:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval | 15 min average | time stamp = end of interval | Eastern Daylight Time |   |   |   |   |   |   |   |   |   |   |   |   |
| Exported | 08/03/2026 08:12 | user nriley |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Timestamp | CH1.STS | CH1.KW | CH1.CHW.FLOW | CH1.CHW.EWT | CH1.CHW.LWT | CH1.CDW.FLOW | CH1.CDW.EWT | CH1.CDW.LWT | CH1.CDS.SAT | CH2.STS | CH2.KW | CH2.CHW.FLOW | CH2.CHW.EWT | CH2.CHW.LWT | CH2.CDW.FLOW |
|   | 0/1 | kW | gpm | degF | degF | gpm | degF | degF | degF | 0/1 | kW | gpm | degF | degF | gpm |
| 07/01/2026 00:15 | 1 | 380.1 | 1999 | 53.75 | 44.14 | 2975 | 76.16 | 83.49 | 85.0 | 0 | 2.1 | 0 | 62.47 | 61.47 | 0 |
| 07/01/2026 00:30 | 1 | 381.9 | 2006 | 53.56 | 44.06 | 2945 | 76.02 | 83.23 | 84.9 | 0 | 2.1 | 0 | 62.44 | 61.44 | 0 |
| 07/01/2026 00:45 | 1 | 378.0 | 1991 | 53.42 | 43.92 | 2975 | 75.95 | 83.28 | 85.0 | 0 | 2.1 | 0 | 62.39 | 61.39 | 0 |
| 07/01/2026 01:00 | 1 | 378.1 | 1988 | 53.4 | 43.9 | 2966 | 75.8 | 82.98 | 84.5 | 0 | 2.0 | 0 | 62.35 | 61.35 | 0 |
| 07/01/2026 01:15 | 1 | 368.8 | 1986 | 53.22 | 43.92 | 2980 | 75.84 | 82.87 | 84.5 | 0 | 2.1 | 0 | 62.4 | 61.4 | 0 |
| 07/01/2026 01:30 | 1 | 373.1 | 2000 | 53.47 | 44.07 | 2963 | 75.7 | 82.78 | 84.3 | 0 | 2.1 | 0 | 62.4 | 61.4 | 0 |
| 07/01/2026 01:45 | 1 | 365.8 | 2007 | 53.19 | 43.95 | 2979 | 75.4 | 82.57 | 84.2 | 0 | 2.1 | 0 | 62.32 | 61.32 | 0 |
| 07/01/2026 02:00 | 1 | 357.7 | 2002 | 53.24 | 44.04 | 2983 | 75.49 | 82.49 | 84.0 | 0 | 2.1 | 0 | 62.33 | 61.33 | 0 |
| 07/01/2026 02:15 | 1 | 351.8 | 2008 | 53.12 | 44.06 | 2980 | 75.18 | 82.14 | 84.0 | 0 | 2.1 | 0 | 62.21 | 61.21 | 0 |
| 07/01/2026 02:30 | 1 | 350.9 | 1999 | 52.98 | 43.95 | 2966 | 75.27 | 82.26 | 83.9 | 0 | 2.2 | 0 | 62.31 | 61.31 | 0 |
| 07/01/2026 02:45 | 1 | 341.7 | 1997 | 53.03 | 44.01 | 2949 | 75.32 | 82.07 | 83.5 | 0 | 2.2 | 0 | 62.18 | 61.18 | 0 |
| 07/01/2026 03:00 | 1 | 342.6 | 2008 | 52.97 | 43.94 | 2971 | 75.27 | 82.13 | 83.5 | 0 | 2.1 | 0 | 62.1 | 61.1 | 0 |
| 07/01/2026 03:15 | 1 | 344.6 | 2011 | 52.88 | 43.87 | 2951 | 75.18 | 81.97 | 83.4 | 0 | 2.0 | 0 | 62.13 | 61.13 | 0 |
| 07/01/2026 03:30 | 1 | 347.5 | 2009 | 53.08 | 44.01 | 2980 | 75.27 | 82.21 | 83.9 | 0 | 2.1 | 0 | 62.09 | 61.09 | 0 |
| 07/01/2026 03:45 | 1 | 351.4 | 2016 | 52.73 | 43.89 | 2943 | 75.18 | 81.99 | 83.7 | 0 | 2.1 | 0 | 62.07 | 61.07 | 0 |
| 07/01/2026 04:00 | 1 | 348.4 | 2010 | 52.97 | 44.0 | 2960 | 75.29 | 82.17 | 83.8 | 0 | 2.1 | 0 | 62.01 | 61.01 | 0 |
| 07/01/2026 04:15 | 1 | 344.3 | 2016 | 52.88 | 43.93 | 2943 | 75.14 | 82.13 | 83.6 | 0 | 2.1 | 0 | 62.03 | 61.03 | 0 |
| 07/01/2026 04:30 | 1 | 338.1 | 2004 | 52.66 | 43.86 | 2958 | 74.97 | 81.74 | 83.4 | 0 | 2.1 | 0 | 61.98 | 60.98 | 0 |
| 07/01/2026 04:45 | 1 | 336.4 | 2009 | 52.78 | 44.01 | 2971 | 74.99 | 81.74 | 83.5 | 0 | 2.2 | 0 | 62.0 | 61.0 | 0 |
| 07/01/2026 05:00 | 1 | 337.1 | 2017 | 52.93 | 43.95 | 2986 | 74.89 | 81.59 | 83.0 | 0 | 2.2 | 0 | 62.03 | 61.03 | 0 |
| 07/01/2026 05:15 | 1 | 342.4 | 2011 | 52.85 | 44.06 | 2957 | 74.93 | 81.68 | 83.4 | 0 | 2.1 | 0 | 61.96 | 60.96 | 0 |
| 07/01/2026 05:30 | 1 | 350.7 | 2012 | 53.11 | 43.97 | 2958 | 75.04 | 81.89 | 83.4 | 0 | 2.1 | 0 | 61.88 | 60.88 | 0 |
| 07/01/2026 05:45 | 1 | 355.6 | 2012 | 52.98 | 44.0 | 2948 | 74.99 | 81.85 | 83.5 | 0 | 2.1 | 0 | 61.86 | 60.86 | 0 |
| 07/01/2026 06:00 | 1 | 354.5 | 2006 | 53.19 | 44.03 | 2971 | 74.91 | 81.97 | 83.6 | 0 | 2.1 | 0 | 61.8 | 60.8 | 0 |
| 07/01/2026 06:15 | 1 | 371.0 | 2009 | 53.34 | 43.87 | 2943 | 75.27 | 82.51 | 84.3 | 0 | 2.0 | 0 | 61.73 | 60.73 | 0 |
| 07/01/2026 06:30 | 1 | 375.9 | 2017 | 53.57 | 43.94 | 2989 | 75.39 | 82.59 | 84.0 | 0 | 2.1 | 0 | 61.77 | 60.77 | 0 |
| 07/01/2026 06:45 | 1 | 395.4 | 1993 | 53.84 | 43.98 | 2959 | 75.79 | 83.37 | 85.1 | 0 | 2.1 | 0 | 61.84 | 60.84 | 0 |
| 07/01/2026 07:00 | 1 | 407.6 | 1992 | 54.16 | 44.16 | 2975 | 75.98 | 83.65 | 85.4 | 0 | 2.1 | 0 | 61.86 | 60.86 | 0 |
| 07/01/2026 07:15 | 1 | 412.1 | 2020 | 54.23 | 44.04 | 2969 | 76.07 | 83.94 | 85.6 | 0 | 2.1 | 0 | 61.89 | 60.89 | 0 |
| 07/01/2026 07:30 | 1 | 429.7 | 2011 | 54.73 | 44.08 | 2968 | 76.33 | 84.46 | 86.1 | 0 | 2.1 | 0 | 61.9 | 60.9 | 0 |
| 07/01/2026 07:45 | 1 | 442.7 | 1998 | 54.86 | 43.98 | 2979 | 76.35 | 84.69 | 86.4 | 0 | 2.1 | 0 | 62.01 | 61.01 | 0 |
| 07/01/2026 08:00 | 1 | 456.0 | 2005 | 55.22 | 44.07 | 2956 | 76.5 | 84.92 | 86.6 | 0 | 2.1 | 0 | 62.09 | 61.09 | 0 |
| 07/01/2026 08:15 | 1 | 481.8 | 2001 | 55.21 | 43.96 | 2938 | 76.54 | 85.18 | 87.2 | 0 | 2.1 | 0 | 62.09 | 61.09 | 0 |
| 07/01/2026 08:30 | 1 | 501.2 | 2013 | 55.47 | 43.89 | 2985 | 76.7 | 85.64 | 87.9 | 0 | 2.1 | 0 | 62.1 | 61.1 | 0 |
| 07/01/2026 08:45 | 1 | 376.1 | 2000 | 53.71 | 43.99 | 2963 | 75.72 | 83.01 | 84.7 | 0 | 2.1 | 0 | 62.22 | 61.22 | 0 |
| 07/01/2026 09:00 | 1 | 307.1 | 2015 | 52.12 | 43.98 | 2943 | 75.71 | 81.92 | 83.3 | 0 | 2.1 | 0 | 62.34 | 61.34 | 0 |
| 07/01/2026 09:15 | 1 | 297.1 | 2011 | 51.99 | 44.11 | 2955 | 75.82 | 81.83 | 83.2 | 0 | 2.1 | 0 | 62.4 | 61.4 | 0 |
| 07/01/2026 09:30 | 1 | 306.0 | 1988 | 51.88 | 43.87 | 2970 | 75.89 | 81.94 | 83.3 | 0 | 2.1 | 0 | 62.48 | 61.48 | 0 |
| 07/01/2026 09:45 | 1 | 320.6 | 1996 | 52.07 | 43.92 | 2979 | 76.08 | 82.34 | 84.0 | 0 | 2.2 | 0 | 62.44 | 61.44 | 0 |
| 07/01/2026 10:00 | 1 | 328.6 | 1999 | 52.34 | 43.91 | 2996 | 76.42 | 82.85 | 84.4 | 0 | 2.1 | 0 | 62.46 | 61.46 | 0 |
| 07/01/2026 10:15 | 1 | 339.6 | 1990 | 52.6 | 44.02 | 2957 | 76.71 | 83.2 | 84.7 | 0 | 2.1 | 0 | 62.45 | 61.45 | 0 |
| 07/01/2026 10:30 | 1 | 349.0 | 1998 | 52.81 | 44.01 | 2970 | 76.99 | 83.81 | 85.3 | 0 | 2.1 | 0 | 62.47 | 61.47 | 0 |
| 07/01/2026 10:45 | 1 | 354.0 | 1993 | 52.75 | 43.8 | 2992 | 77.27 | 84.04 | 85.8 | 0 | 2.1 | 0 | 62.64 | 61.64 | 0 |
| 07/01/2026 11:00 | 1 | 359.3 | 1987 | 52.85 | 43.86 | 2981 | 77.49 | 84.35 | 85.7 | 0 | 2.1 | 0 | 62.7 | 61.7 | 0 |
| 07/01/2026 11:15 | 1 | 372.7 | 1997 | 53.21 | 44.0 | 2978 | 77.89 | 84.94 | 86.5 | 0 | 2.1 | 0 | 62.78 | 61.78 | 0 |
| 07/01/2026 11:30 | 1 | 380.5 | 1992 | 53.35 | 43.92 | 2985 | 78.08 | 85.25 | 86.7 | 0 | 2.2 | 0 | 62.92 | 61.92 | 0 |
| 07/01/2026 11:45 | 1 | 392.8 | 1998 | 53.4 | 43.89 | 2982 | 78.39 | 85.75 | 87.4 | 0 | 2.1 | 0 | 63.0 | 62.0 | 0 |
| 07/01/2026 12:00 | 1 | 403.2 | 1997 | 53.56 | 43.97 | 2962 | 78.48 | 85.76 | 87.4 | 0 | 2.1 | 0 | 62.98 | 61.98 | 0 |
| 07/01/2026 12:15 | 1 | 404.3 | 2010 | 53.54 | 44.06 | 2960 | 78.44 | 85.7 | 87.5 | 0 | 2.2 | 0 | 63.0 | 62.0 | 0 |
| 07/01/2026 12:30 | 1 | 415.6 | 2004 | 53.77 | 44.01 | 2985 | 78.75 | 86.23 | 88.1 | 0 | 2.2 | 0 | 63.01 | 62.01 | 0 |
| 07/01/2026 12:45 | 1 | 421.4 | 2006 | 54.06 | 44.01 | 2982 | 78.81 | 86.57 | 88.1 | 0 | 2.1 | 0 | 62.96 | 61.96 | 0 |
| 07/01/2026 13:00 | 1 | 433.9 | 2006 | 54.11 | 44.06 | 2999 | 78.99 | 86.63 | 88.5 | 0 | 2.2 | 0 | 62.99 | 61.99 | 0 |
| 07/01/2026 13:15 | 1 | 433.1 | 1985 | 54.02 | 43.97 | 2978 | 79.09 | 86.79 | 88.4 | 0 | 2.1 | 0 | 63.03 | 62.03 | 0 |
| 07/01/2026 13:30 | 1 | 434.5 | 1997 | 53.88 | 44.01 | 2970 | 79.49 | 87.15 | 88.9 | 0 | 2.1 | 0 | 63.12 | 62.12 | 0 |

… (2,923 more rows and more columns in the original file)

## Chiller\_Rated\_Performance.pdf

[Open the file](inputs/Chiller_Rated_Performance.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
TPU Utilities & Energy   O&M manual, tab 4
Page 1
Rated Performance, CH-1
Tidewater Polytechnic University, Central Utility Plant
Model
Keller-Brandt KBV-1000, centrifugal, variable speed, R-134a
Serial no.
KB17-20866
Year installed
2017
Rated capacity
1,000 tons
Leaving chilled water
44.0 °F at all points
Evaporator flow
2,000 gpm, constant
Condenser flow
3,000 gpm, constant
Fouling allowance
0.0001 evaporator, 0.00025 condenser (h·ft²·°F/Btu)
Power measured at
VFD input
Chiller input, kW/ton
% load
Tons
90 °F
85 °F
80 °F
75 °F
70 °F
100
1,000
0.631
0.585
0.543
0.504
0.467
90
900
0.606
0.560
0.518
0.479
0.443
80
800
0.587
0.541
0.498
0.459
0.423
70
700
0.576
0.529
0.486
0.446
0.410
60
600
0.569
0.521
0.477
0.436
0.399
50
500
0.570
0.520
0.474
0.432
0.394
40
400
0.583
0.530
0.482
0.438
0.398
30
300
0.616
0.558
0.505
0.458
0.415
20
200
0.700
0.632
0.570
0.515
0.465
Column headings are entering condenser water temperature. Straight-line interpolation between rows and
between columns is acceptable. Above 100% load use the 100% row.

--- page 2 of 3 ---
TPU Utilities & Energy   O&M manual, tab 4
Page 2
Rated Performance, CH-2
Tidewater Polytechnic University, Central Utility Plant
Model
Keller-Brandt KBC-1000, centrifugal, constant speed, R-134a
Serial no.
KB04-11352
Year installed
2004
Rated capacity
1,000 tons
Leaving chilled water
44.0 °F at all points
Evaporator flow
2,000 gpm, constant
Condenser flow
3,000 gpm, constant
Fouling allowance
0.0001 evaporator, 0.00025 condenser (h·ft²·°F/Btu)
Power measured at
motor terminals
Chiller input, kW/ton
% load
Tons
90 °F
85 °F
80 °F
75 °F
70 °F
100
1,000
0.615
0.578
0.543
0.510
0.479
90
900
0.605
0.570
0.537
0.506
0.476
80
800
0.602
0.568
0.536
0.506
0.478
70
700
0.606
0.574
0.543
0.514
0.487
60
600
0.624
0.592
0.562
0.533
0.506
50
500
0.660
0.628
0.597
0.568
0.541
40
400
0.726
0.692
0.660
0.629
0.600
30
300
0.837
0.800
0.765
0.731
0.699
20
200
1.059
1.015
0.973
0.932
0.893
Column headings are entering condenser water temperature. Straight-line interpolation between rows and
between columns is acceptable. Above 100% load use the 100% row.
Table is the original factory selection, order 04-3317, with a clean machine. No field retest on file.

--- page 3 of 3 ---
TPU Utilities & Energy   O&M manual, tab 4
Page 3
Rated Performance, CH-3
Tidewater Polytechnic University, Central Utility Plant
Model
Corvane MX-600, magnetic bearing centrifugal, variable speed, R-134a
Serial no.
CX-190473
Year installed
2019
Rated capacity
600 tons
Leaving chilled water
44.0 °F at all points
Evaporator flow
1,200 gpm, constant
Condenser flow
1,800 gpm, constant
Fouling allowance
0.0001 evaporator, 0.00025 condenser (h·ft²·°F/Btu)
Power measured at
VFD input
Chiller input, kW/ton
% load
Tons
90 °F
85 °F
80 °F
75 °F
70 °F
100
600
0.634
0.588
0.546
0.506
0.470
90
540
0.606
0.560
0.518
0.479
0.443
80
480
0.584
0.538
0.496
0.457
0.422
70
420
0.566
0.520
0.478
0.439
0.404
60
360
0.554
0.508
0.465
0.426
0.391
50
300
0.552
0.504
0.460
0.420
0.384
40
240
0.562
0.512
0.466
0.424
0.386
30
180
0.591
0.536
0.487
0.442
0.401
20
120
0.663
0.600
0.543
0.491
0.444
Column headings are entering condenser water temperature. Straight-line interpolation between rows and
between columns is acceptable. Above 100% load use the 100% row.
```

## UTL-STD-14\_Plant\_Performance\_Charts.pdf

[Open the file](inputs/UTL-STD-14_Plant_Performance_Charts.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
UTL-STD-14 Rev. 2
Page 1
UTL-STD-14 Central Plant Performance Charts
Tidewater Polytechnic University, Utilities & Energy
Revision 2, January 12, 2026. Approved: R. Perry
1. Use
This standard covers the monthly chart set for the Central Utility Plant. It applies to University staff and to service
contractors.
2. Calculations
Quantity
Basis
Plant load, tons
LOOP.FLOW × (LOOP.CHWR − LOOP.CHWS) / 24
Chiller load, tons
CHW.FLOW × (CHW.EWT − CHW.LWT) / 24, each chiller on its own meters
Plant power, kW
All chillers, primary pumps, secondary pumps, condenser water pumps and tower fans
kW/ton over any period or bin
Total kW divided by total tons for the records in it. Do not average the individual ratios.
Heat balance error, %
(chiller tons + chiller kW × 3,412 / 12,000 − condenser tons) / condenser tons. Condenser
tons = CDW.FLOW × (CDW.LWT − CDW.EWT) / 24
Deviation from rated, %
Total measured kW / total rated kW − 1. Rated kW is found record by record from the
manufacturer’s table at the measured tons and entering condenser water temperature.
Condenser approach, °F
CDS.SAT − CDW.LWT
3. Records used
3.1 Plant load, energy totals and average-day profiles use every recorded interval. Show a trend outage as a gap.
Do not fill it. State the hours missing on Sheet 1.
3.2 Chiller efficiency and approach use steady running only. Leave out the first two records after a start, the last
record before a stop, and any record with a heat balance error beyond ±7.5%.
3.3 Leave out a chiller’s records while the plant log shows one of its meters or sensors out of service.
3.4 Plant efficiency (Sheet 4) uses clock-hour averages. An hour needs all four records.
3.5 University holidays are grouped with weekends.
4. Standard sheets
Sheet
Title
Content
1
Plant load and weather
Plant tons for the whole month with outdoor wet bulb, and a strip showing when each
chiller ran. Table of ton-hours, plant kWh, average plant kW/ton, peak tons with date
and time, and hours missing.
2
Average-day profile
Average plant tons and plant kW by hour of day. Weekdays against weekends and
holidays.
3
Chiller part-load efficiency
One panel per chiller, all on the same kW/ton scale. Measured kW/ton against tons,
average of each 10%-of-capacity load bin holding 12 or more records, and the rated
curve drawn at that chiller’s average entering condenser water temperature for the
month. Print that temperature and the deviation from rated on the panel.
4
Plant efficiency
Hourly plant kW/ton against plant tons, with the design reference line at 0.75 kW/ton
and the average of each 200-ton load bin.

--- page 2 of 2 ---
UTL-STD-14 Rev. 2
Page 2
5. Format
5.1 ANSI B (11 × 17 in.) landscape, one chart sheet per page. Smallest type 8 point.
5.2 CH-1 blue, CH-2 orange, CH-3 green on every sheet. Use different markers or line types as well, since sets
are often copied in black and white.
5.3 Title block at lower right: University and plant name, sheet number and title, data period, data source, prepared
by, date.
5.4 One reading line across the foot of each sheet: what the chart shows, in one or two sentences.
5.5 Supply the plotted data in Excel, one tab per sheet, with units in the column headings.
```
