# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-EV200\_evaporator\_data\_sheet.pdf

[Open the file](inputs/DS-EV200_evaporator_data_sheet.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
DS-EV200 Rev 4
Page 1 of 2
EV-200 Triple-Effect Evaporator: Equipment Data Sheet
Thread Creek Glycol Recovery, Inc., Flint, MI   |   DS-EV200 Rev 4, 03/02/2026
Prepared: J. Kaplan    Checked: K. Mensah
1. Service
EV-200 takes filtered used coolant (about 25 to 45 wt% ethylene glycol) and boils off water to make concentrate for the
finishing still. It is a forward-feed, forced-circulation unit. Feed goes to effect 1, liquor is let down by pressure difference to
effects 2 and 3, and product leaves effect 3. Recirculation is high, so the liquor in each effect is well mixed and at the
strength and temperature of the liquor leaving it.
E-201
V-201
Effect 1
E-202
V-202
Effect 2
E-203
V-203
Effect 3
Feed
via E-205
FT-201, TT-202
Liquor 1
Liquor 2
Product to T-230
FT-235
LP steam
FT-210, PT-210
Vapor 1
PT-211
Vapor 2
PT-221
Vapor 3
PT-231
E-204 condenser
J-201 vacuum
Steam condensate to boiler house
Process condensate to T-240 (FT-240)
EV-200 flow sketch (instruments on recirculation lines TT-211, TT-221, TT-231 not shown)
E-205 heats the feed with process condensate outside the limits of this sheet; feed conditions here are at the E-205
outlet. Chest condensate drains at its condensing temperature from each chest through a trap. It is not flashed into the
next chest. Process condensate is the total of the E-202 and E-203 chest condensate and the E-204 condensate.
2. Heat exchangers
E-201 (effect 1)
E-202 (effect 2)
E-203 (effect 3)
Heating medium
LP steam, saturated
Vapor from V-201
Vapor from V-202
Heat transfer area, ft²
540
540
800
Tubes
304L SS, 1 in OD
304L SS, 1 in OD
316L SS, 1 in OD
U, clean, commissioning test 10/2019,
Btu/h·ft²·°F
420
360
230
Chest design pressure, psig
50
50
50
Last cleaned
03/2025
03/2025
10/2024
U is based on chest-side duty (heat released by the condensing vapor), the area shown, and the difference between the
chest condensing temperature and the boiling temperature of the liquor in that effect.

--- page 2 of 2 ---
DS-EV200 Rev 4
Page 2 of 2
3. Operating limits and utilities
Item
Value
Remark
E-201 chest pressure, maximum
15 psig
Limit of the LP header after desuperheating. Steam reaches the
chest saturated.
Feed pump P-201, maximum
32,000 lb/h
V-203 pressure, normal
3.0 inHg abs
Set by E-204 and cooling water temperature. PIC-231 holds it.
E-204 duty, rated
7.0 MMBtu/h
Product strength, normal
80 wt% EG
As received, dissolved solids counted in the total
Heat loss and vents
2% of chest duty, each
effect
98% of the heat released in the chest reaches the liquor
4. Commissioning heat and material balance (clean tubes, October 2019)
Calculated balance using the clean U values above and property basis TCG-PE-014. Feed 27,000 lb/h, 40.0 wt% EG, 1.4
wt% dissolved solids, 170 °F; V-203 at 3.0 inHg abs; product 80.0 wt% EG.
Effect 1
Effect 2
Effect 3
Chest condensing temperature, °F
243.1
208.4
171.8
Liquor temperature, °F
220.0
187.6
146.8
Vapor pressure in separator, psia
13.66
6.23
1.47
Chest duty, MMBtu/h
5.24
4.03
4.60
Vapor made, lb/h
4,200
4,690
5,160
EG in vapor, wt%
2.0
2.4
4.7
Liquor leaving, lb/h
22,800
18,110
12,940
EG in liquor leaving, wt%
47.0
58.5
80.0
Overall
Value
Steam to E-201, lb/h
5,520
E-201 chest pressure, psig
12.2
Steam economy, lb vapor / lb steam
2.55
Process condensate, lb/h
14,060
EG in process condensate, wt%
3.2
```

## EV-200\_model\_cases.xlsx

[Open the file](inputs/EV-200_model_cases.xlsx) · Excel workbook, 6 KB

**Sheet: Cases**

| EV-200 model: cases for fall campaign planning |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| K. Mensah, 07/13/2026 |   |   |   |   |   |   |   |   |
| Case | Description | Feed, lb/h | Feed EG, wt% | Feed dissolved solids, wt% | Feed temp to EV-201, °F | V-203 pressure, inHg abs | Product EG, wt% | Tube condition |
| 1 | Summer normal | 21000 | 38 | 1.4 | 165 | 3 | 80 | As in June test runs |
| 2 | Fall lean feed, evaporator as it is today | 21000 | 28 | 1.1 | 150 | 3 | 80 | As in June test runs |
| 3 | Fall lean feed, after E-203 is cleaned in August | 21000 | 28 | 1.1 | 150 | 3 | 80 | E-203 at clean commissioning U; E-201 and E-202 as in June |
| 4 | Warm cooling water, poorer vacuum | 21000 | 38 | 1.4 | 165 | 4 | 80 | As in June test runs |
| 5 | Stronger product to unload the finishing still | 21000 | 38 | 1.4 | 165 | 3 | 85 | As in June test runs |
| For each case |   |   |   |   |   |   |   |   |
| A. At the feed rate shown: E-201 chest pressure needed (psig), steam (lb/h), steam economy, product rate, and liquor temperature, vapor pressure and EG wt% in each effect. |   |   |   |   |   |   |   |   |
| B. With the chest at its 15 psig limit: the most feed EV-200 can take and still make the product strength shown, with the steam and product that go with it. |   |   |   |   |   |   |   |   |
| C. For both A and B: combined process condensate rate and its EG wt%, and the percent of feed glycol that leaves in it. (Ebony needs these for the biotreater load.) |   |   |   |   |   |   |   |   |

## EV-200\_test\_runs\_June2026.xlsx

[Open the file](inputs/EV-200_test_runs_June2026.xlsx) · Excel workbook, 14 KB

**Sheet: Run log**

| EV-200 evaporator test runs, June 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Steady-state windows, 3 h each. Coordinated by W. Simpson (Lab) and G. Wright (Operations) |   |   |   |   |   |
| Run | Date | Start | End | Shift lead | Feed tank / remarks |
| TR-1 | 2026-06-09 | 10:00 | 13:00 | G. Wright / B. Moore | Normal rate. Feed from T-202. |
| TR-2 | 2026-06-11 | 09:30 | 12:30 | B. Moore | Turned down to 17.5 for the test. Slow to line out, window started after 2 h steady. |
| TR-3 | 2026-06-16 | 11:00 | 14:00 | S. Pierce | Weaker feed, T-203 (quick-lube routes). |
| TR-4 | 2026-06-18 | 10:00 | 13:00 | B. Moore | High rate. Product set to 78 for the test. |
| Notes |   |   |   |   |   |
| Product is held on strength (refractometer trims the chest pressure setpoint), so PT-210 floats to whatever the evaporator needs. |   |   |   |   |   |
| V-201 vapor goes straight to the E-202 chest and V-202 vapor straight to the E-203 chest. The lines are short and the drop is too small to read. |   |   |   |   |   |
| Last tube cleaning before these runs: E-201 and E-202 March 2025, E-203 October 2024. E-203 is on the August 2026 shutdown list. |   |   |   |   |   |
| FT-201, FT-235 and FT-240 checked against tank gauging on 06/08/2026, all within 1%. |   |   |   |   |   |

**Sheet: Historian 15-min**

| Historian export   EV-200   interval 15 min, snapshot |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | Tag | FT-201 | TT-202 | FT-210 | PT-210 | PT-211 | TT-211 | PT-221 | TT-221 | PT-231 | TT-231 | FT-235 | FT-240 |
|   | Description | Feed to EV-201 | Feed temp, E-205 outlet | Steam to E-201 | E-201 chest pressure | V-201 vapor pressure | Effect 1 liquor temp | V-202 vapor pressure | Effect 2 liquor temp | V-203 vapor pressure | Effect 3 liquor temp | Product to T-230 | Combined process condensate to T-240 |
| Run | Time | lb/h | °F | lb/h | psig | psia | °F | psia | °F | inHg abs | °F | lb/h | lb/h |
| TR-1 | 2026-06-09 10:00 | 20900 | 165.4 | 4680 | 12.59 | 14.52 | 222.2 | 7.05 | 192.1 | 2.92 | 147.2 | 9410 | 11520 |
| TR-1 | 2026-06-09 10:15 | 20860 | 165.9 | 4580 | 12.44 | 14.55 | 221.8 | 7.02 | 192.2 | 3 | 147.8 | 9480 | 11470 |
| TR-1 | 2026-06-09 10:30 | 20920 | 166.4 | 4580 | 12.24 | 14.5 | 222.2 | 7.02 | 192 | 3.02 | 147.5 | 9570 | 11510 |
| TR-1 | 2026-06-09 10:45 | 20940 | 165.3 | 4560 | 12.35 | 14.64 | 222.8 | 6.97 | 192.4 | 3.02 | 147.2 | 9630 | 11580 |
| TR-1 | 2026-06-09 11:00 | 21000 | 165.9 | 4490 | 12.46 | 14.54 | 222.2 | 6.97 | 192.2 | 3.04 | 147.4 | 9580 | 11500 |
| TR-1 | 2026-06-09 11:15 | 21040 | 166 | 4620 | 12.28 | 14.51 | 222.2 | 7.04 | 191.9 | 2.98 | 147.1 | 9510 | 11430 |
| TR-1 | 2026-06-09 11:30 | 20990 | 166 | 4560 | 12.49 | 14.52 | 222.8 | 7 | 192.2 | 2.98 | 146.8 | 9510 | 11440 |
| TR-1 | 2026-06-09 11:45 | 20810 | 165.4 | 4590 | 12.42 | 14.53 | 222.5 | 7.06 | 192.5 | 2.97 | 146.4 | 9580 | 11470 |
| TR-1 | 2026-06-09 12:00 | 21030 | 166.2 | 4590 | 12.36 | 14.43 | 222.5 | 7.13 | 191.5 | 3.03 | 147.2 | 9610 | 11560 |
| TR-1 | 2026-06-09 12:15 | 20880 | 165.9 | 4680 | 12.46 | 14.51 | 222.4 | 7.08 | 192.3 | 2.94 | 147.4 | 9610 | 11510 |
| TR-1 | 2026-06-09 12:30 | 20990 | 165.5 | 4580 | 12.7 | 14.49 | 222.4 | 6.94 | 192.2 | 2.98 | 147.7 | 9550 | 11390 |
| TR-1 | 2026-06-09 12:45 | 20940 | 165.8 | 4580 | 12.55 | 14.55 | 221.7 | 7.07 | 191.9 | 2.99 | 147.6 | 9580 | 11530 |
| TR-1 | 2026-06-09 13:00 | 21040 | 166.9 | 4610 | 12.39 | 14.57 | 222.3 | 7.01 | 191.8 | 2.94 | 146.9 | 9660 | 11500 |
| TR-2 | 2026-06-11 09:30 | 17510 | 163.3 | 3770 | 6.06 | 11.77 | 211.6 | 5.97 | 184.4 | 2.9 | 145.8 | 7870 | 9670 |
| TR-2 | 2026-06-11 09:45 | 17340 | 163.8 | 3730 | 5.99 | 11.72 | 211.6 | 5.96 | 185.3 | 2.9 | 146.1 | 7900 | 9560 |
| TR-2 | 2026-06-11 10:00 | 17420 | 163.7 | 3700 | 6.15 | 11.83 | 211.3 | 5.98 | 184.4 | 2.89 | 144.7 | 7990 | 9580 |
| TR-2 | 2026-06-11 10:15 | 17690 | 163.4 | 3780 | 5.99 | 11.76 | 211.6 | 5.98 | 184.9 | 2.82 | 144.9 | 7850 | 9510 |
| TR-2 | 2026-06-11 10:30 | 17520 | 163.2 | 3730 | 6.2 | 11.73 | 211.5 | 5.96 | 184.7 | 2.91 | 145.4 | 8010 | 9470 |
| TR-2 | 2026-06-11 10:45 | 17690 | 162.8 | 3720 | 6.14 | 11.82 | 211.7 | 5.92 | 184.7 | 2.86 | 145.1 | 7900 | 9410 |
| TR-2 | 2026-06-11 11:00 | 17680 | 163.4 | 3700 | 6.21 | 11.74 | 211.3 | 6.08 | 184.8 | 2.91 | 144.6 | 8000 | 9650 |
| TR-2 | 2026-06-11 11:15 | 17490 | 164.1 | 3760 | 6.14 | 11.84 | 211.7 | 6.04 | 185 | 2.88 | 145.7 | 8030 | 9520 |
| TR-2 | 2026-06-11 11:30 | 17400 | 163 | 3790 | 6.1 | 11.72 | 210.7 | 5.96 | 184.9 | 2.88 | 144.4 | 7870 | 9550 |
| TR-2 | 2026-06-11 11:45 | 17540 | 163 | 3670 | 6.1 | 11.79 | 211.6 | 6.01 | 184.3 | 2.94 | 145.6 | 7860 | 9470 |
| TR-2 | 2026-06-11 12:00 | 17590 | 163.7 | 3740 | 6.03 | 11.76 | 211.9 | 6.04 | 185.2 | 2.84 | 145.2 | 7820 | 9520 |
| TR-2 | 2026-06-11 12:15 | 17420 | 163.4 | 3810 | 6.13 | 11.73 | 211.4 | 5.89 | 184.7 | 2.89 | 146 | 7940 | 9410 |
| TR-2 | 2026-06-11 12:30 | 17470 | 163.2 | 3730 | 6.2 | 11.86 | 211.7 | 6 | 185.2 | 2.94 | 144.5 | 7910 | 9560 |
| TR-3 | 2026-06-16 11:00 | 19350 | 159.6 | 4940 | 13.02 | 15.22 | 222.6 | 7.42 | 192.2 | 3.12 | 149.1 | 7540 | 11700 |
| TR-3 | 2026-06-16 11:15 | 19420 | 160.7 | 4920 | 13.16 | 15.25 | 222.6 | 7.48 | 193 | 3.14 | 149.8 | 7690 | 11780 |
| TR-3 | 2026-06-16 11:30 | 19430 | 161.5 | 4890 | 13.04 | 15.15 | 223.2 | 7.49 | 192.5 | 3.08 | 149.1 | 7710 | 11740 |
| TR-3 | 2026-06-16 11:45 | 19280 | 160.2 | 4810 | 12.93 | 15.2 | 222.7 | 7.42 | 192.9 | 3.1 | 149 | 7590 | 11940 |
| TR-3 | 2026-06-16 12:00 | 19540 | 160.7 | 4860 | 13.06 | 15.18 | 222.7 | 7.45 | 193.1 | 3.12 | 149.6 | 7740 | 12000 |
| TR-3 | 2026-06-16 12:15 | 19390 | 160.3 | 4890 | 13.21 | 15.1 | 222.3 | 7.48 | 192.8 | 3.1 | 149.6 | 7560 | 11870 |
| TR-3 | 2026-06-16 12:30 | 19370 | 160.6 | 4890 | 13.18 | 15.24 | 222.6 | 7.56 | 193.1 | 3.1 | 150 | 7600 | 11840 |
| TR-3 | 2026-06-16 12:45 | 19240 | 160.6 | 4880 | 13.07 | 15.19 | 222.7 | 7.42 | Bad | 3.09 | 149.4 | 7700 | 11790 |
| TR-3 | 2026-06-16 13:00 | 19440 | 160.8 | 4820 | 12.76 | 15.02 | 222.9 | 7.44 | 193.4 | 3.07 | 149 | 7540 | 11860 |
| TR-3 | 2026-06-16 13:15 | 19460 | 160.2 | 4920 | 13.12 | 15.18 | 222.8 | 7.49 | 192.5 | 3.09 | 149.2 | 7520 | 11820 |
| TR-3 | 2026-06-16 13:30 | 19400 | 160 | 4890 | 13.22 | 15.13 | 222.6 | 7.47 | 192.4 | 3.1 | 149.2 | 7570 | 11890 |
| TR-3 | 2026-06-16 13:45 | 19390 | 160.8 | 4850 | 13.14 | 15.18 | 223.2 | 7.49 | 192.8 | 3.11 | 149.3 | 7510 | 11780 |
| TR-3 | 2026-06-16 14:00 | 19530 | 160.7 | 4910 | 13.16 | 15.14 | 222.9 | 7.41 | 192.8 | 3.09 | 149.7 | 7730 | 11840 |
| TR-4 | 2026-06-18 10:00 | 22630 | 168.3 | 4210 | 10.84 | 13.75 | 220.2 | 6.66 | 190.6 | 3.19 | 146.9 | 11790 | 10870 |
| TR-4 | 2026-06-18 10:15 | 22660 | 168.1 | 4240 | 10.8 | 13.81 | 220.9 | 6.62 | 190.5 | 3.25 | 146.6 | 11700 | 10840 |
| TR-4 | 2026-06-18 10:30 | 22490 | 168.3 | 4300 | 10.9 | 13.64 | 220.8 | 6.59 | 189.8 | 3.2 | 146.5 | 11770 | 10820 |
| TR-4 | 2026-06-18 10:45 | 22490 | 168.2 | 4310 | 10.77 | 13.64 | 221.1 | 6.52 | 191 | 3.27 | 147.4 | 11800 | 10740 |
| TR-4 | 2026-06-18 11:00 | 22460 | 168.1 | 4320 | 10.93 | 13.66 | 220.8 | 6.48 | 189.9 | 3.2 | 146.8 | 11950 | 10800 |
| TR-4 | 2026-06-18 11:15 | 22410 | 167.9 | 4310 | 10.75 | 13.67 | 221.2 | 6.57 | 190.2 | 3.27 | 147.2 | 11880 | 10830 |
| TR-4 | 2026-06-18 11:30 | 22620 | 168.7 | 4310 | 11.27 | 13.79 | 220.7 | 6.66 | 190.1 | 3.22 | 147.4 | 11810 | 10770 |
| TR-4 | 2026-06-18 11:45 | 22520 | 168 | 4250 | 10.89 | 13.68 | 221.2 | 6.57 | 190.4 | 3.21 | 146.6 | 11800 | 10770 |
| TR-4 | 2026-06-18 12:00 | 22500 | 168.4 | 4290 | 10.7 | 13.7 | 221.2 | 6.63 | 190.3 | 3.18 | 146.6 | 11900 | 10750 |
| TR-4 | 2026-06-18 12:15 | 22340 | 167.8 | 4270 | 11.1 | 13.62 | 221 | 6.62 | 190.1 | 3.15 | 147 | 11890 | 10820 |
| TR-4 | 2026-06-18 12:30 | 22650 | 168.1 | 4310 | 11.11 | 13.7 | 220.8 | 6.62 | 190.2 | 3.2 | 146.7 | 11930 | 10560 |
| TR-4 | 2026-06-18 12:45 | 22730 | 168.2 | 4250 | 10.79 | 13.68 | 220.9 | 6.65 | 190.2 | 3.21 | 147.3 | 11780 | 10910 |
| TR-4 | 2026-06-18 13:00 | 22600 | 167.7 | 4300 | 11 | 13.73 | 221 | 6.62 | 190.5 | 3.24 | 147.1 | 11880 | 10830 |

**Sheet: Lab results**

| Lab results, EV-200 test runs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| EG by GC (TCG-LAB-07), dissolved solids as ash plus chloride (TCG-LAB-11). Both wt% of sample as received. Water by difference. |   |   |   |   |   |   |
| Sample no. | Run | Time | Stream | EG, wt% | Dissolved solids, wt% | Analyst |
| L-26061 | TR-1 | 2026-06-09 10:45 | Feed | 38 | 1.45 | EJ |
| L-26062 | TR-1 | 2026-06-09 10:45 | Effect 1 liquor | 45.4 | 1.69 | EJ |
| L-26063 | TR-1 | 2026-06-09 10:45 | Effect 2 liquor | 57 | 2.16 | EJ |
| L-26064 | TR-1 | 2026-06-09 10:45 | Product | 79.9 | 3.14 | EJ |
| L-26065 | TR-1 | 2026-06-09 10:45 | Combined process condensate | 3.19 | &lt;0.01 | EJ |
| L-26069 | TR-1 | 2026-06-09 12:30 | Feed | 38.5 | 1.39 | EJ |
| L-26070 | TR-1 | 2026-06-09 12:30 | Effect 1 liquor | 45.1 | 1.67 | EJ |
| L-26071 | TR-1 | 2026-06-09 12:30 | Effect 2 liquor | 56.8 | 2.12 | EJ |
| L-26072 | TR-1 | 2026-06-09 12:30 | Product | 80.1 | 3.15 | EJ |
| L-26073 | TR-1 | 2026-06-09 12:30 | Combined process condensate | 3.17 | &lt;0.01 | EJ |
| L-26077 | TR-2 | 2026-06-11 10:15 | Feed | 37.7 | 1.39 | WS |
| L-26078 | TR-2 | 2026-06-11 10:15 | Effect 1 liquor | 45.4 | 1.66 | WS |
| L-26079 | TR-2 | 2026-06-11 10:15 | Effect 2 liquor | 57.1 | 2.15 | WS |
| L-26080 | TR-2 | 2026-06-11 10:15 | Product | 79.6 | 3.06 | WS |
| L-26081 | TR-2 | 2026-06-11 10:15 | Combined process condensate | 2.99 | &lt;0.01 | WS |
| L-26085 | TR-2 | 2026-06-11 12:00 | Feed | 37.9 | 1.38 | WS |
| L-26086 | TR-2 | 2026-06-11 12:00 | Effect 1 liquor | 45.6 | 1.68 | WS |
| L-26087 | TR-2 | 2026-06-11 12:00 | Effect 2 liquor | 56.7 | 2.04 | WS |
| L-26088 | TR-2 | 2026-06-11 12:00 | Product | 80.1 | 3.08 | WS |
| L-26089 | TR-2 | 2026-06-11 12:00 | Combined process condensate | 2.85 | &lt;0.01 | WS |
| L-26093 | TR-3 | 2026-06-16 11:45 | Feed | 33.1 | 1.24 | EJ |
| L-26094 | TR-3 | 2026-06-16 11:45 | Effect 1 liquor | 40 | 1.58 | EJ |
| L-26095 | TR-3 | 2026-06-16 11:45 | Effect 2 liquor | 53.5 | 2.05 | EJ |
| L-26096 | TR-3 | 2026-06-16 11:45 | Product | 80.4 | 3.19 | EJ |
| L-26097 | TR-3 | 2026-06-16 11:45 | Combined process condensate | 2.94 | &lt;0.01 | EJ |
| L-26101 | TR-3 | 2026-06-16 13:30 | Feed | 33.1 | 1.26 | EJ |
| L-26102 | TR-3 | 2026-06-16 13:30 | Effect 1 liquor | 40.8 | 1.57 | EJ |
| L-26103 | TR-3 | 2026-06-16 13:30 | Effect 2 liquor | 53.3 | 2.05 | EJ |
| L-26104 | TR-3 | 2026-06-16 13:30 | Product | 80.8 | 3.16 | EJ |
| L-26105 | TR-3 | 2026-06-16 13:30 | Combined process condensate | 3.04 | &lt;0.01 | EJ |
| L-26109 | TR-4 | 2026-06-18 10:45 | Feed | 42 | 1.53 | WS |
| L-26110 | TR-4 | 2026-06-18 10:45 | Effect 1 liquor | 48.6 | 1.78 | WS |
| L-26111 | TR-4 | 2026-06-18 10:45 | Effect 2 liquor | 59.1 | 2.18 | WS |
| L-26112 | TR-4 | 2026-06-18 10:45 | Product | 78.2 | 2.9 | WS |
| L-26113 | TR-4 | 2026-06-18 10:45 | Combined process condensate | 3.01 | &lt;0.01 | WS |
| L-26117 | TR-4 | 2026-06-18 12:30 | Feed | 41.5 | 1.47 | WS |
| L-26118 | TR-4 | 2026-06-18 12:30 | Effect 1 liquor | 49.2 | 1.77 | WS |
| L-26119 | TR-4 | 2026-06-18 12:30 | Effect 2 liquor | 58.9 | 2.19 | WS |
| L-26120 | TR-4 | 2026-06-18 12:30 | Product | 78 | 2.89 | WS |
| L-26121 | TR-4 | 2026-06-18 12:30 | Combined process condensate | 3.08 | &lt;0.01 | WS |

## TCG-PE-014\_property\_basis.docx

[Open the file](inputs/TCG-PE-014_property_basis.docx) · Word document, 37 KB

#### TCG-PE-014 Property basis for ethylene glycol and water

Thread Creek Glycol Recovery, Inc. Process Engineering Rev 2, 02/18/2025

Use this basis for heat and material balances on the evaporators and stills so that our calculations agree with each other. Components are water (W), ethylene glycol (EG) and dissolved solids (S: inhibitor salts, silicate, chloride).

##### 1. Molecular weight and liquid heat capacity

| Component        | Mol. weight | Liquid Cp, Btu/lb·°F |
|------------------|-------------|----------------------|
| Water            | 18.015      | 1.00                 |
| Ethylene glycol  | 62.07       | 0.63                 |
| Dissolved solids | n/a         | 0.25                 |

Cp values are averages for 120 to 260 °F. Mix by weight fraction. Ignore heat of mixing.

##### 2. Vapor pressure

log10 P = A − B / (C + T), with P in mmHg and T in °C

| Component       | A       | B        | C       |
|-----------------|---------|----------|---------|
| Water           | 8.07131 | 1730.63  | 233.426 |
| Ethylene glycol | 8.09083 | 2088.936 | 203.454 |

The water constants stay within 1% of the steam tables up to 275 °F. Steam tables may be used instead for the steam side.

##### 3. Vapor-liquid equilibrium and boiling point

Treat EG and water as an ideal liquid (Raoult’s law) and the vapor as an ideal gas. Dissolved solids do not evaporate and are left out of the mole fractions. Their effect on boiling point is small at our strengths and is ignored.

An evaporator effect or flash separator counts as one equilibrium stage: the vapor leaving is in equilibrium with the liquor leaving. Lab data on EV-200 condensate since 2020 support this; no separate carryover allowance is needed while the mist pads are sound.

Check values at 760 mmHg, plain glycol and water, calculated from the equations above:

| EG, wt% in liquid | Boiling point, °F | EG, wt% in vapor |
|-------------------|-------------------|------------------|
| 0                 | 212.0             | 0.00             |
| 20                | 215.5             | 0.54             |
| 40                | 220.8             | 1.50             |
| 50                | 224.7             | 2.32             |
| 60                | 230.1             | 3.59             |
| 70                | 238.2             | 5.83             |
| 80                | 251.4             | 10.55            |
| 90                | 278.6             | 24.45            |

##### 4. Latent heat

Btu/lb, T in °F, good from 110 to 270 °F:

Water: λ = 1100.5 − 0.62 T

Ethylene glycol: λ = 470 − 0.25 T

For a mixed vapor, add the two by weight. Evaluate at the liquor temperature for vapor being made and at the chest condensing temperature for vapor being condensed. Ignore vapor superheat.

##### 5. Condensing temperature in a steam chest

Use the saturation temperature of water at the chest pressure, including where the chest is heated by vapor from the effect before it. The little glycol in that vapor is ignored for this purpose only; it still counts in the material balance and leaves with the chest condensate.

##### 6. Conversions

1 psi = 51.715 mmHg. 1 inHg = 25.4 mmHg. Local barometer for gauge readings: 14.3 psia.
