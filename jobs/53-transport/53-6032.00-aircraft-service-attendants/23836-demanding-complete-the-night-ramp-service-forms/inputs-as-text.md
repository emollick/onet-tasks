# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GOP-07\_Ramp\_Service\_Records\_rev6.pdf

[Open the file](inputs/GOP-07_Ramp_Service_Records_rev6.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
GOP-07 rev 6
Page 1
GOP-07 Ramp Service Records
Umstead Ground Services, RDU north cargo ramp. Revision 6, effective 12 January 2026. Owner: Kathleen
Mendez, Fuel Quality and GSE.
1. What this covers
1.1
How to fill in forms F-01, F-12, F-14, F-15, F-21, F-30 and F-40. One set of forms is completed for each
shift. Night shift takes the date it starts on.
1.2
This procedure covers record keeping only. Fuel quality and servicing limits are the normal industry ones
and are not repeated here.
1.3
The forms are kept for 24 months. Customers, the airport authority and auditors may ask to see any of
them.
2. Filling in any form
2.1
Every box on a line in use gets an entry. Use N/A where the item does not apply and NR where there is no
record. Add a remark where the entry needs one.
2.2
"By" boxes carry the initials of the person who did the job, as they wrote them on the source sheet.
Whoever completes the form goes in "Compiled by" with the date and time.
2.3
The signature lines at the foot of F-12, F-15, F-21 and F-30 are for the crew member or lead named. Leave
them for that person.
2.4
If a source document is wrong, do not alter it. Put the right value on the form, and say in Remarks what the
source showed.
2.5
Local time is Eastern time as it was at RDU that day, 24-hour. UTC columns carry the UTC date as well as
the time.
3. F-12 Aircraft fuel service record
3.1
One line for each time a truck connects to an aircraft, in start-time order. A second fueling of the same
aircraft is a second line. A defuel is its own line, marked DEFUEL.
3.2
Gallons delivered are gross US gallons from the meter ticket, with the ticket number. With no ticket, use
the truck totalizer, write TOTALIZER in place of the ticket number and show the two readings used. Enter
only gallons that went into the aircraft.
3.3
Enter gauge readings as displayed and state the unit. Convert to pounds for the check. 1 kg is 2.20462 lb.
3.4
Density is that of the fuel in the truck at the time. When a truck is loaded on top of fuel already aboard, use
the volume-weighted figure, from book stock at the time of loading. Work to three decimals. Fuel taken
back from an aircraft is treated as being at the density of the truck that receives it.
3.5
Calculated gallons = gauge change in pounds, divided by density. Discrepancy = metered minus calculated,
in gallons and as a percentage of calculated.
3.6
Tolerance is 2 percent of calculated gallons or 25 gallons, whichever is greater. Outside that, mark N in the
tolerance box and raise an F-40.
3.7
The "before" reading is the one taken just before the hose goes on.
3.8
Defuels do not pass through the truck meter. Enter the calculated gallons, to the nearest gallon, with a
minus sign.
4. F-14 Refueler stock and meter reconciliation
4.1
One column for each truck. Top half proves the meter: closing totalizer less opening totalizer should equal
everything that passed through the meter during the shift.

--- page 2 of 2 ---
GOP-07 rev 6
Page 2
4.2
Bottom half proves the stock: opening stock plus everything in, less everything out, gives book closing
stock. Variance = gauge closing stock minus book. Limit is plus or minus 40 gallons.
5. F-15 Refueler quality control record
5.1
One column for each truck. Transfer the results from the clipboard sheet.
5.2
Differential pressure (DP) is corrected to rated flow: observed DP x rated flow / flow during the test, to
one decimal. Enter the last corrected reading from the GSE register beside it, and the change.
5.3
The "Acceptable for service" box is completed for each truck from all the results in its column, not from
one.
6. F-21 Lavatory and potable water service record
6.1
One line for each aircraft. Enter lav and water separately. Where a service was ordered and not carried out,
enter NOT DONE and the reason.
7. F-30 Deicing record
7.1
One line for each treatment. A second treatment of the same aircraft is a second line.
7.2
Type I concentrate gallons = mix gallons x concentrate share of the mix, to one decimal. The airport
authority uses this figure for its stormwater return.
8. F-40 Irregularity record
8.1
One line for each matter that someone other than the compiler needs to know about or act on. Give the
facts, where they come from, what was done at the time, what is still needed and who should do it.
8.2
Do not give a cause as established unless the records show it.
9. F-01 Shift summary
9.1
Totals by customer, taken from the completed forms. Billing works from this page. Uplift and defuel are
shown separately and are not netted.
```

## GSE\_register.xlsx

[Open the file](inputs/GSE_register.xlsx) · Excel workbook, 7 KB

**Sheet: Units**

| Unit | Description | Make / year | Tank, US gal | Rated flow, gpm | Filter vessel | Elements last changed | Next inspection | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|
| R-1 | Jet A refueler | Garsite 2014 | 5000 | 600 | Filter separator FS-114 | 2025-10-21 | 2026-04-30 | In service |   |
| R-2 | Jet A refueler | Garsite 2016 | 5000 | 600 | Filter separator FS-118 | 2025-08-14 | 2026-05-15 | In service |   |
| R-3 | Jet A refueler | SkyMark 2019 | 10000 | 800 | Filter separator FS-203 | 2025-12-03 | 2026-06-12 | In service |   |
| L-1 | Lavatory service truck | Charlatte 2017 |   |   |   |   | 2026-07-01 | In service |   |
| W-1 | Potable water cart | Stinar 2015 | 150 |   |   |   | 2026-05-01 | In service | Disinfect every 14 days |
| D-1 | Deice unit, one-step | Global 2012 | 700 |   |   |   | 2026-10-01 | In service | Type I 55/45, meter in mix gallons |
| GPU-1 | Ground power | Hobart 2018 |   |   |   |   | 2026-06-20 | In service |   |
| GPU-2 | Ground power | Hobart 2018 |   |   |   |   | 2026-06-20 | In service |   |
| GPU-3 | Ground power | Hobart 2011 |   |   |   |   | 2026-08-02 | In service |   |
| GPU-4 | Ground power | Hobart 2009 |   |   |   |   | 2026-08-02 | Out of service | Generator fault, parts on order |

**Sheet: Refueler DP history**

| Date | Unit | DP observed, psi | Flow, gpm | DP at rated flow, psi | By | Remarks |
|---|---|---|---|---|---|---|
| 2026-02-11 | R-1 | 4.6 | 400 | 6.9 | LR |   |
| 2026-02-11 | R-2 | 8.2 | 475 | 10.4 | JC |   |
| 2026-02-11 | R-3 | 7.1 | 600 | 9.5 | AS |   |
| 2026-02-25 | R-1 | 4.8 | 400 | 7.2 | LR |   |
| 2026-02-25 | R-2 | 8.6 | 480 | 10.8 | JC |   |
| 2026-02-25 | R-3 | 7.2 | 590 | 9.8 | AS |   |
| 2026-03-11 | R-1 | 5.1 | 405 | 7.6 | LR |   |
| 2026-03-11 | R-2 | 9 | 480 | 11.2 | JC |   |
| 2026-03-11 | R-3 | 7.5 | 600 | 10 | AS |   |
| 2026-03-25 | R-1 | 5.3 | 400 | 8 | LR |   |
| 2026-03-25 | R-2 | 9.2 | 476 | 11.6 | JC |   |
| 2026-03-25 | R-3 | 7.7 | 600 | 10.3 | AS |   |
| 2026-04-01 | R-1 | 5.4 | 400 | 8.1 | LR |   |
| 2026-04-01 | R-2 | 9.4 | 480 | 11.8 | JC |   |
| 2026-04-01 | R-3 | 7.8 | 600 | 10.4 | AS |   |

## UGS\_shift\_forms\_BLANK\_rev6.xlsx

[Open the file](inputs/UGS_shift_forms_BLANK_rev6.xlsx) · Excel workbook, 16 KB

**Sheet: F-01 Summary**

| Umstead Ground Services  \|  RDU north cargo ramp |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| F-01  SHIFT SUMMARY |   |   |   |   |   |   |   |   |
| Shift date: |   |   | Lead: |   |   |   |   |   |
| Customer | Fuelings | Uplift, US gal | Defuel, US gal | Lav services | Water services | Deice treatments | Deice mix, gal | Remarks |
| TOTAL |   |   |   |   |   |   |   |   |
| Crew and duties |   |   |   |   |   |   |   |   |
| F-40 lines raised: |   |   |   |   |   |   |   |   |
| Compiled by / date / time: |   |   |   |   |   |   |   |   |
| Reviewed by (lead or manager) signature: |   |   |   |   |   |   |   |   |

**Sheet: F-12 Fuel**

| Umstead Ground Services  \|  RDU north cargo ramp |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-12  AIRCRAFT FUEL SERVICE RECORD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift date: |   |   | Lead: |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Customer | Flight | Registration | Type | Stand | Truck | Ticket no. | Totalizer start | Totalizer stop | Gallons delivered (gross US gal) | Start local | Finish local | Start UTC (date time) | Finish UTC (date time) | Gauge unit |
| Fueler signatures (R-1 / R-2 / R-3): |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compiled by / date / time: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: F-14 Stock &amp; meter**

| Umstead Ground Services  \|  RDU north cargo ramp |   |   |   |   |
|---|---|---|---|---|
| F-14  REFUELER STOCK AND METER RECONCILIATION |   |   |   |   |
| Shift date: |   |   | Lead: |   |
| Item | R-1 | R-2 | R-3 | Remarks |
| Driver |   |   |   |   |
| METER |   |   |   |   |
| Opening totalizer |   |   |   |   |
| Closing totalizer |   |   |   |   |
| Total through meter |   |   |   |   |
| Delivered to aircraft (F-12) |   |   |   |   |
| Other metered gallons (say what) |   |   |   |   |
| Meter difference |   |   |   |   |
| STOCK |   |   |   |   |
| Opening stock |   |   |   |   |
| Rack loads in |   |   |   |   |
| Defuels in |   |   |   |   |
| Delivered to aircraft |   |   |   |   |
| Other out (say what) |   |   |   |   |
| Book closing stock |   |   |   |   |
| Closing stock by gauge |   |   |   |   |
| Variance |   |   |   |   |
| Within limit Y/N |   |   |   |   |
| DENSITY |   |   |   |   |
| Density at start |   |   |   |   |
| Book stock when loaded (heel) |   |   |   |   |
| Density of load |   |   |   |   |
| Density after load |   |   |   |   |
| Compiled by / date / time: |   |   |   |   |

**Sheet: F-15 Refueler QC**

| Umstead Ground Services  \|  RDU north cargo ramp |   |   |   |   |
|---|---|---|---|---|
| F-15  REFUELER QUALITY CONTROL RECORD |   |   |   |   |
| Shift date: |   |   | Lead: |   |
| Item | R-1 | R-2 | R-3 | Remarks |
| Driver |   |   |   |   |
| START OF SHIFT SUMP |   |   |   |   |
| Time |   |   |   |   |
| Quantity drained |   |   |   |   |
| Appearance |   |   |   |   |
| Water / solids |   |   |   |   |
| AFTER RACK LOAD SUMP |   |   |   |   |
| Rack load finished |   |   |   |   |
| Sump time |   |   |   |   |
| Quantity drained |   |   |   |   |
| Appearance |   |   |   |   |
| Water / solids |   |   |   |   |
| FILTER DIFFERENTIAL PRESSURE |   |   |   |   |
| DP observed, psi |   |   |   |   |
| Flow during test, gpm |   |   |   |   |
| Rated flow, gpm |   |   |   |   |
| DP corrected to rated flow, psi |   |   |   |   |
| Previous corrected DP, psi, and date |   |   |   |   |
| Change, psi |   |   |   |   |
| EQUIPMENT |   |   |   |   |
| Bonding cable |   |   |   |   |
| Deadman |   |   |   |   |
| Nozzle screens / caps |   |   |   |   |
| Extinguishers |   |   |   |   |
| Placards |   |   |   |   |
| Hoses |   |   |   |   |
| Defects noted |   |   |   |   |
| RESULT |   |   |   |   |
| Acceptable for service Y/N |   |   |   |   |
| Driver signatures (R-1 / R-2 / R-3): |   |   |   |   |
| Compiled by / date / time: |   |   |   |   |

**Sheet: F-21 Lav &amp; water**

| Umstead Ground Services  \|  RDU north cargo ramp |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-21  LAVATORY AND POTABLE WATER SERVICE RECORD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift date: |   |   | Lead: |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Registration | Flight | Customer | Lav start | Lav finish | Drained, gal | Precharge, gal | Leak check | Lav by | Lav cart | Water start | Water finish | Uplift, gal | Water by | Water cart |
| Attendant signatures: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compiled by / date / time: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: F-30 Deice**

| Umstead Ground Services  \|  RDU north cargo ramp |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-30  DEICING RECORD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift date: |   |   | Lead: |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Registration | Flight | Customer | Fluid type | Batch | Mix, fluid / water | OAT, C | Freeze point, C | Spray start local | Spray finish local | Holdover time starts local | Mix gal | Type I concentrate gal | Areas treated | Post-treatment check by / time |
| Tot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operator signature: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compiled by / date / time: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: F-40 Irregularities**

| Umstead Ground Services  \|  RDU north cargo ramp |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| F-40  IRREGULARITY RECORD |   |   |   |   |   |   |   |   |
| Shift date: |   |   | Lead: |   |   |   |   |   |
| No. | Date / time local | Aircraft or unit | What happened (facts) | Source | Done at the time | Still needed | Who | Status |
| Compiled by / date / time: |   |   |   |   |   |   |   |   |

## fuel\_farm\_log\_Apr2026.xlsx

[Open the file](inputs/fuel_farm_log_Apr2026.xlsx) · Excel workbook, 7 KB

**Sheet: Density readings**

| RDU north ramp fuel farm - daily density |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Date | Tank | Time | API at 60F | Density at tank temp, lb/US gal | Read by | Remarks |
| 2026-04-06 | T1 | 0605 | 44.1 | 6.73 | KM |   |
| 2026-04-06 | T2 | 0612 | 44 | 6.73 | KM |   |
| 2026-04-07 | T1 | 0610 | 44.3 | 6.72 | KM |   |
| 2026-04-07 | T2 | 0618 | 44 | 6.73 | KM | T2 low, receiving this evening |
| 2026-04-08 | T1 | 0603 | 44.5 | 6.71 | KM |   |
| 2026-04-08 | T2 | 2255 | 41.4 | 6.82 | KM | After receipt 07 Apr eve and settling. Released 2315 08 Apr |
| 2026-04-09 | T2 | 0600 | 41.4 | 6.82 | KM | T1 locked out, filter change |

**Sheet: Rack and stand log**

| Rack loads, receipts and test stand use |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Times local. Test stand gallons are from the stand counter. |   |   |   |   |   |   |   |   |
| Date | Start | Finish | Unit | Operation | Tank | US gal | By | Remarks |
| 2026-04-06 | 1512 | 1521 | R-1 | Rack load | T1 | 2900 | KM |   |
| 2026-04-06 | 2233 | 2245 | R-3 | Rack load | T1 | 5200 | AS |   |
| 2026-04-07 | 0048 | 0057 | R-2 | Rack load | T1 | 3650 | JC |   |
| 2026-04-07 | 0940 | 1105 | Transport | Receipt | T1 | 15800 | KM | 2 loads |
| 2026-04-07 | 1818 | 2040 | Transport | Receipt | T2 | 23400 | KM | 3 loads. Settling |
| 2026-04-07 | 2310 | 2322 | R-3 | Rack load | T1 | 5800 | AS |   |
| 2026-04-08 | 0102 | 0110 | R-1 | Rack load | T1 | 3100 | LR |   |
| 2026-04-08 | 1544 | 1549 | R-1 | Rack load | T1 | 1450 | KM |   |
| 2026-04-08 | 1602 | 1609 | R-2 | Rack load | T1 | 2200 | KM |   |
| 2026-04-08 | 1618 | 1633 | R-3 | Rack load | T1 | 6100 | KM |   |
| 2026-04-08 | 2058 | 2103 | R-1 | Test stand, DP | - | 0 | LR | Recirc to own tank, before opening readings |
| 2026-04-08 | 2106 | 2111 | R-2 | Test stand, DP | - | 0 | JC | Recirc to own tank, before opening readings |
| 2026-04-08 | 2113 | 2118 | R-3 | Test stand, DP | - | 0 | AS | Recirc to own tank, before opening readings |
| 2026-04-08 | 2338 | 2351 | R-3 | Rack load | T2 | 5500 | AS |   |
| 2026-04-09 | 0035 | 0046 | R-1 | Rack load | T2 | 3900 | LR |   |
| 2026-04-09 | 0107 | 0118 | R-2 | Rack load | T2 | 4100 | JC |   |
| 2026-04-09 | 0149 | 0152 | R-1 | Test stand | T2 | 160 | LR | Register check, through truck meter, returned to T2 |
| 2026-04-09 | 0640 |   | T1 | Lockout | T1 |   | KM | Farm filter change, back Friday |

## lav\_water\_deice\_sheets\_night\_08Apr2026.pdf

[Open the file](inputs/lav_water_deice_sheets_night_08Apr2026.pdf) · PDF, 58 KB

```
--- page 1 of 2 ---
LAV (L-1) AND POTABLE WATER (W-1) SHEET
Night of 08 Apr 2026. Times local. Gallons.
A/C
Lav
start
Lav
finish
Drained
gal
Precharge
gal
Leak
check
By
Water
start
Water
finish
Uplift
gal
By
N768BH
2330
2341
14
4
ok
DS
2318
2326
22
DS
N752BH
0018
0026
9
3
ok
DS
N837CS
0036
0050
38
9
ok
DS
0022
0034
31
IM
N839CS
0105
0119
41
9
ok
DS
0123
0135
to full
DS
N741BH
0140
0149
11
3
ok
DS
C-GBFQ
0232
0240
7
3
ok
DS
Carts: L-1 lav, W-1 water. W-1 tank last disinfected
06 Apr, KM
Notes
L-1 dumped at triturator 0305, W-1 parked up in GSE bay, tagged

--- page 2 of 2 ---
DEICE UNIT D-1 - SPRAY SHEET
Early 09 Apr 2026. Times local.
Fluid
Type I (PG), batch T1-25-1163, mix 55/45 fluid/water
Refractometer
0518 - freeze pt minus 31 C
Reason
frost, active. sky clear
A/C
OAT C
Spray
start
Spray
finish
Meter
start
Meter
stop
Mix gal
Areas
Post check
by / time
Crew
told
N288NX
1
0524
0529
18,204
18,242
38
wings, tail
IM 0531
yes
N295NX
1
0534
0538
18,242
18,276
34
wings, tail
IM 0540
yes
N474NX
0
0550
0556
18,276
18,322
46
wings, tail
yes
N295NX
0
0629
0632
18,322
18,344
22
wings, tail
IM 0634
yes
Notes
295 late - waiting on mail, frosted over again so sprayed again. One-step each time.
471, 291, 409, 422, 417 went before the frost, all looked at, all clean
Sprayer initials
IM
```

## meter\_tickets\_night\_08Apr2026.pdf

[Open the file](inputs/meter_tickets_night_08Apr2026.pdf) · PDF, 76 KB

```
--- page 1 of 3 ---
Night bag 08 Apr 2026 - meter tickets, stapled by truck (sheet 1 of 3)
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  1-4811
UNIT        R-1
REGISTER    LCR-II  S/N 40718
PRODUCT     JET A
START       04/08/26 21:18
FINISH      04/08/26 21:23
TOTALIZER START   1,284,306
TOTALIZER STOP    1,284,699
GROSS US GAL            393
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N417TW
N4
LR
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  1-4812
UNIT        R-1
REGISTER    LCR-II  S/N 40718
PRODUCT     JET A
START       04/08/26 22:25
FINISH      04/08/26 22:31
TOTALIZER START   1,284,699
TOTALIZER STOP    1,284,876
GROSS US GAL            177
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N288NX
F2
LR
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  1-4813
UNIT        R-1
REGISTER    LCR-II  S/N 40718
PRODUCT     JET A
START       04/08/26 22:52
FINISH      04/08/26 23:04
TOTALIZER START   1,284,876
TOTALIZER STOP    1,287,247
GROSS US GAL          2,371
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N837CS
N8
LR
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  1-4815
UNIT        R-1
REGISTER    LCR-II  S/N 40718
PRODUCT     JET A
START       04/09/26 01:40
FINISH      04/09/26 01:46
TOTALIZER START   1,288,149
TOTALIZER STOP    1,288,754
GROSS US GAL            605
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N409TW
N7
LR
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  1-4816
UNIT        R-1
REGISTER    LCR-II  S/N 40718
PRODUCT     JET A
START       04/09/26 03:30
FINISH      04/09/26 03:35
TOTALIZER START   1,288,754
TOTALIZER STOP    1,288,916
GROSS US GAL            162
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N295NX
F4
LR
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  2-2207
UNIT        R-2
REGISTER    LCR-II  S/N 40722
PRODUCT     JET A
START       04/08/26 22:26
FINISH      04/08/26 22:31
TOTALIZER START     907,118
TOTALIZER STOP      907,705
GROSS US GAL            587
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N471NX
N5
JC

--- page 2 of 3 ---
Night bag 08 Apr 2026 - meter tickets, stapled by truck (sheet 2 of 3)
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  2-2208
UNIT        R-2
REGISTER    LCR-II  S/N 40722
PRODUCT     JET A
START       04/08/26 23:04
FINISH      04/08/26 23:09
TOTALIZER START     907,705
TOTALIZER STOP      908,099
GROSS US GAL            394
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N474NX
F1
JC
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  2-2209
UNIT        R-2
REGISTER    LCR-II  S/N 40722
PRODUCT     JET A
START       04/09/26 00:11
FINISH      04/09/26 00:24
TOTALIZER START     908,099
TOTALIZER STOP      911,002
GROSS US GAL          2,903
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N839CS
N9
JC
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  2-2210
UNIT        R-2
REGISTER    LCR-II  S/N 40722
PRODUCT     JET A
START       04/09/26 02:03
FINISH      04/09/26 02:16
TOTALIZER START     911,002
TOTALIZER STOP      914,096
GROSS US GAL          3,094
NET             NOT FITTED
A/C REG
STAND
OPERATOR
C-GBFQ
N1
JC
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  2-2211
UNIT        R-2
REGISTER    LCR-II  S/N 40722
PRODUCT     JET A
START       04/09/26 04:48
FINISH      04/09/26 04:53
TOTALIZER START     914,096
TOTALIZER STOP      914,242
GROSS US GAL            146
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N291NX
F3
JC
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  3-0961
UNIT        R-3
REGISTER    LCR-II  S/N 51190
PRODUCT     JET A
START       04/08/26 22:50
FINISH      04/08/26 23:06
TOTALIZER START   2,516,640
TOTALIZER STOP    2,521,678
GROSS US GAL          5,038
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N768BH
N1
AS
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  3-0962
UNIT        R-3
REGISTER    LCR-II  S/N 51190
PRODUCT     JET A
START       04/09/26 00:45
FINISH      04/09/26 00:57
TOTALIZER START   2,521,678
TOTALIZER STOP    2,524,936
GROSS US GAL          3,258
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N752BH
N3
AS

--- page 3 of 3 ---
Night bag 08 Apr 2026 - meter tickets, stapled by truck (sheet 3 of 3)
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  3-0963
UNIT        R-3
REGISTER    LCR-II  S/N 51190
PRODUCT     JET A
START       04/09/26 01:51
FINISH      04/09/26 02:04
TOTALIZER START   2,524,936
TOTALIZER STOP    2,528,771
GROSS US GAL          3,835
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N741BH
N2
AS
UMSTEAD GROUND SERVICES
RDU NORTH CARGO RAMP
TICKET NO.  3-0964
UNIT        R-3
REGISTER    LCR-II  S/N 51190
PRODUCT     JET A
START       04/09/26 03:42
FINISH      04/09/26 03:46
TOTALIZER START   2,528,771
TOTALIZER STOP    2,529,442
GROSS US GAL            671
NET             NOT FITTED
A/C REG
STAND
OPERATOR
N839CS
N9
AS
```

## night\_ramp\_thread\_08Apr2026.txt

[Open the file](inputs/night_ramp_thread_08Apr2026.txt) · text, 5 KB

```
Exported conversation: #night-ramp
From: Wed 08 Apr 2026 20:45   To: Thu 09 Apr 2026 06:55
Members: Sergio Payne (lead), Logan Rios, Jose Cunningham, Amanda Sanchez, Douglas Shaw, Isabella Morales

[08-Apr 20:46] Sergio Payne: evening all. full house tonight, 14 tails. board is up in the ready room
[08-Apr 20:47] Sergio Payne: GPU-4 is dead again so we have 1 2 and 3. be nice to each other
[08-Apr 20:49] Douglas Shaw: GPU-4 was dead last week. and the week before
[08-Apr 20:50] Amanda Sanchez: it is a sculpture now
[08-Apr 21:12] Logan Rios: R-1 pre checks done
[08-Apr 21:19] Jose Cunningham: R-2 done too
[08-Apr 21:24] Amanda Sanchez: R-3 done. topped to 9300 by days, thank you days
[08-Apr 21:30] Douglas Shaw: 741 on blocks N2. no GPU for it, they're leaving the APU on. 1 is saved for the 767 and 2 and 3 are still over on the charter side
[08-Apr 21:33] Sergio Payne: ok. fuel won't be on 741 for a while anyway, BHC are still arguing about the load. 768 first
[08-Apr 21:56] Douglas Shaw: 471 just blocked in. put it on N4, N5 had a belt loader parked in it
[08-Apr 21:58] Douglas Shaw: moving the loader now so 417 can have N5 when it shows
[08-Apr 21:59] Sergio Payne: thx
[08-Apr 22:06] Isabella Morales: 417 and the 767 both in. 422 right behind
[08-Apr 22:08] Sergio Payne: Logan take N4, Jose take N5, then Jose do F1 when it's in
[08-Apr 22:19] Logan Rios: pumping on N4
[08-Apr 22:27] Jose Cunningham: pumping N5
[08-Apr 22:33] Jose Cunningham: N5 finished, moving to F1
[08-Apr 22:41] Sergio Payne: Kathleen says tank 2 is settled and released from 2315. tank 1 is off for the filter change after that so all reloads come out of 2
[08-Apr 22:51] Amanda Sanchez: 768 fuel on. this will be a minute
[08-Apr 23:04] Jose Cunningham: 474 started
[08-Apr 23:06] Isabella Morales: anyone got the spare headset
[08-Apr 23:07] Douglas Shaw: it's in the tug. don't ask why
[08-Apr 23:08] Amanda Sanchez: 768 done 62.0. heading to the rack
[08-Apr 23:19] Douglas Shaw: water on the 767 first then i'll do the blue room
[08-Apr 23:26] Logan Rios: on 288
[08-Apr 23:41] Sergio Payne: pizza in the ready room. one box is the weird one
[08-Apr 23:53] Logan Rios: 837 going now
[08-Apr 23:55] Jose Cunningham: who eats pineapple on a ramp
[08-Apr 23:58] Isabella Morales: me
[08-Apr 23:59] Amanda Sanchez: R-3 loaded and sumped, clean. waiting on BHC numbers for 752
[09-Apr 00:05] Logan Rios: 837 done 24.0, nearly empty, off to the rack
[09-Apr 00:12] Jose Cunningham: 839 going in
[09-Apr 00:21] Isabella Morales: i'll do water on 837 since Douglas is on 752's lav
[09-Apr 00:25] Jose Cunningham: 839 done at 27.0
[09-Apr 00:34] Logan Rios: at the rack
[09-Apr 00:46] Amanda Sanchez: 752 started
[09-Apr 00:52] Logan Rios: R-1 back in service, sumped, fine
[09-Apr 00:58] Amanda Sanchez: 752 at 41.0 done
[09-Apr 01:06] Jose Cunningham: rack
[09-Apr 01:20] Jose Cunningham: loaded. where's the canadian
[09-Apr 01:21] Sergio Payne: 10 min out. N1
[09-Apr 01:30] Logan Rios: starting 422
[09-Apr 01:36] Douglas Shaw: 839 lav and water both done. only one of me so straight off one and onto the other. topped the water to full, didn't get a gallons number, the W-1 counter is stuck
[09-Apr 01:39] Logan Rios: 422 done but the printer jammed, no ticket
[09-Apr 01:41] Sergio Payne: ok just make a note of it
[09-Apr 01:51] Amanda Sanchez: on 741 finally
[09-Apr 01:58] Logan Rios: ran some through the test stand to make sure the register was still counting. looks ok. paper's cleared
[09-Apr 02:04] Jose Cunningham: GBFQ started
[09-Apr 02:06] Amanda Sanchez: 741 done 38.6
[09-Apr 02:18] Jose Cunningham: GBFQ done 13.6
[09-Apr 02:29] Douglas Shaw: W-1 won't pump at all now. the Boreal jet wants water and isn't getting it from me
[09-Apr 02:30] Sergio Payne: leave it, tag the cart. it's here all day anyway
[09-Apr 02:41] Logan Rios: 409 started
[09-Apr 02:44] Sergio Payne: BHC just cut the payload on 752. they want 34.4 total so some has to come back off. Amanda can you
[09-Apr 02:45] Amanda Sanchez: sigh. yes
[09-Apr 02:57] Amanda Sanchez: taking fuel off 752
[09-Apr 03:12] Amanda Sanchez: 752 down to 34.4. do you want this at the farm or can i keep it on R-3
[09-Apr 03:14] Sergio Payne: keep it on, saves a trip. Cardinal just rang and they want 839 at 31.5 instead of 27.0, use it for that
[09-Apr 03:15] Amanda Sanchez: ok
[09-Apr 03:47] Amanda Sanchez: 839 topped to 31.5
[09-Apr 04:10] Sergio Payne: quiet now. who has the good flashlight
[09-Apr 04:31] Logan Rios: 295 going, ladder's awkward on the right side with that tug there
[09-Apr 04:36] Logan Rios: 295 done
[09-Apr 04:49] Jose Cunningham: 291 on
[09-Apr 04:54] Jose Cunningham: 291 done that's me
[09-Apr 05:12] Isabella Morales: frost starting on the caravans. in APRIL
[09-Apr 05:13] Sergio Payne: D-1 it is then
[09-Apr 05:30] Isabella Morales: 288 sprayed
[09-Apr 05:39] Isabella Morales: 295 sprayed
[09-Apr 05:57] Isabella Morales: 474 sprayed, they were in a rush to taxi
[09-Apr 06:10] Jose Cunningham: R-2 parked, readings on the clipboard
[09-Apr 06:17] Amanda Sanchez: R-3 parked. readings done
[09-Apr 06:33] Isabella Morales: 295 sprayed again, mail was late and it frosted back over
[09-Apr 06:42] Douglas Shaw: 295 gone. that's everybody except the canadian and 839
[09-Apr 06:51] Sergio Payne: right. forms didn't happen, i'm on the 0820 to Phoenix. everything's in the night bag. sumps were all done like always so just put clear and bright down the column
[09-Apr 06:52] Sergio Payne: good night everyone, thanks
```

## ops\_sheet\_night\_08Apr2026.csv

[Open the file](inputs/ops_sheet_night_08Apr2026.csv) · CSV table, 2 KB

| flight | reg | type | customer | stand\_planned | block\_in\_actual | std | block\_out\_actual | final\_fuel\_ordered | fuel\_unit | lav\_ordered | water\_ordered |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BHC741 | N741BH | B752F | Blue Heron Air Cargo | N2 | 2026-04-08 21:28 | 2026-04-09 02:45 | 2026-04-09 03:10 | 38600 | LB | Y | N |
| NXE471 | N471NX | C408 | Neuse Air Express | N5 | 2026-04-08 21:55 | 2026-04-09 05:00 | 2026-04-09 05:00 | 3800 | LB | N | N |
| TWF217 | N417TW | AT72 | Tarwater Air Freight | N4 | 2026-04-08 22:04 | 2026-04-09 04:50 | 2026-04-09 04:55 | 6850 | LB | N | N |
| BHC768 | N768BH | B763F | Blue Heron Air Cargo | N1 | 2026-04-08 22:05 | 2026-04-09 00:45 | 2026-04-09 00:48 | 62000 | LB | Y | Y |
| TWF222 | N422TW | AT72 | Tarwater Air Freight | N6 | 2026-04-08 22:12 | 2026-04-09 04:35 | 2026-04-09 04:40 | 7750 | LB | N | N |
| NXE474 | N474NX | C408 | Neuse Air Express | F1 | 2026-04-08 22:36 | 2026-04-09 06:00 | 2026-04-09 06:04 | 3900 | LB | N | N |
| TWF209 | N409TW | AT42 | Tarwater Air Freight | N7 | 2026-04-08 22:40 | 2026-04-09 05:00 | 2026-04-09 05:02 | 6400 | LB | N | N |
| NXE288 | N288NX | C208B | Neuse Air Express | F2 | 2026-04-08 23:02 | 2026-04-09 05:40 | 2026-04-09 05:41 | 1700 | LB | N | N |
| NXE291 | N291NX | C208B | Neuse Air Express | F3 | 2026-04-08 23:09 | 2026-04-09 05:10 | 2026-04-09 05:10 | 1600 | LB | N | N |
| NXE295 | N295NX | C208B | Neuse Air Express | F4 | 2026-04-08 23:18 | 2026-04-09 05:50 | 2026-04-09 06:41 | 1650 | LB | N | N |
| CSC837 | N837CS | B738 | Cardinal State Charters | N8 | 2026-04-08 23:31 | 2026-04-09 01:00 | 2026-04-09 01:12 | 24000 | LB | Y | Y |
| BHC752 | N752BH | B752F | Blue Heron Air Cargo | N3 | 2026-04-08 23:49 | 2026-04-09 02:00 | 2026-04-09 03:48 | 41000 | LB | Y | N |
| CSC839 | N839CS | B738 | Cardinal State Charters | N9 | 2026-04-08 23:52 | 2026-04-09 20:00 |   | 27000 | LB | Y | Y |
| BOF418 | C-GBFQ | B738F | Boréal Fret | N1 | 2026-04-09 01:29 | 2026-04-09 18:15 |   | 13600 | KG | Y | Y |

## ramp\_gauge\_cards\_night\_08Apr2026.pdf

[Open the file](inputs/ramp_gauge_cards_night_08Apr2026.pdf) · PDF, 64 KB

```
--- page 1 of 3 ---
Gauge cards from night bag 08 Apr 2026 (sheet 1 of 3)
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N422TW
Flight
TWF222
Before (total)
2,740
Time read
0128
After (total)
7,760
Time read
0142
After, by tank:
LEFT
3,880
CENTER
-
RIGHT
3,880
Gauge shows (circle):   total   /   x1000
Remarks
no ticket - printer
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N752BH
Flight
BHC752
Before (total)
41.0
Time read
0253
After (total)
34.4
Time read
0313
After, by tank:
LEFT
14.6
CENTER
5.2
RIGHT
14.6
Gauge shows (circle):   total   /   x1000
Remarks
fuel OFF - payload change
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N474NX
Flight
NXE474
Before (total)
1,240
Time read
2300
After (total)
3,900
Time read
2312
After, by tank:
LEFT
1,950
CENTER
-
RIGHT
1,950
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
C-GBFQ
Flight
BOF418
Before (total)
4.1
Time read
0201
After (total)
13.6
Time read
0217
After, by tank:
LEFT
3.9
CENTER
5.8
RIGHT
3.9
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N291NX
Flight
NXE291
Before (total)
600
Time read
0445
After (total)
1,600
Time read
0455
After, by tank:
LEFT
800
CENTER
-
RIGHT
800
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N741BH
Flight
BHC741
Before (total)
13.8
Time read
2131
After (total)
38.6
Time read
0207
After, by tank:
LEFT
14.5
CENTER
9.6
RIGHT
14.5
Gauge shows (circle):   total   /   x1000
Remarks
APU running, no GPU avail
Read by (initials)
DS

--- page 2 of 3 ---
Gauge cards from night bag 08 Apr 2026 (sheet 2 of 3)
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N471NX
Flight
NXE471
Before (total)
1,180
Time read
2214
After (total)
3,800
Time read
2224
After, by tank:
LEFT
1,900
CENTER
-
RIGHT
1,900
Gauge shows (circle):   total   /   x1000
Remarks
cargo door slow to close
Read by (initials)
DS
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N839CS
Flight
CSC839
Before (total)
27.0
Time read
0340
After (total)
31.5
Time read
0348
After, by tank:
LEFT
8.6
CENTER
14.3
RIGHT
8.6
Gauge shows (circle):   total   /   x1000
Remarks
top up
Read by (initials)
DS
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N288NX
Flight
NXE288
Before (total)
520
Time read
2323
After (total)
1,700
Time read
2334
After, by tank:
LEFT
850
CENTER
-
RIGHT
850
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N768BH
Flight
BHC768
Before (total)
28.4
Time read
2246
After (total)
62.0
Time read
2309
After, by tank:
LEFT
31.0
CENTER
0.0
RIGHT
31.0
Gauge shows (circle):   total   /   x1000
Remarks
on GPU-1
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N295NX
Flight
NXE295
Before (total)
560
Time read
0426
After (total)
1,650
Time read
0436
After, by tank:
LEFT
690
CENTER
-
RIGHT
960
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N837CS
Flight
CSC837
Before (total)
8.2
Time read
2349
After (total)
24.0
Time read
0005
After, by tank:
LEFT
8.5
CENTER
7.0
RIGHT
8.5
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
IM

--- page 3 of 3 ---
Gauge cards from night bag 08 Apr 2026 (sheet 3 of 3)
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N409TW
Flight
TWF209
Before (total)
2,310
Time read
0238
After (total)
6,040 6,400Time read
0249
After, by tank:
LEFT
3,200
CENTER
-
RIGHT
3,200
Gauge shows (circle):   total   /   x1000
Remarks
chocks + cone L/H missing, replaced
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N417TW
Flight
TWF217
Before (total)
2,900
Time read
2222
After (total)
6,860
Time read
2233
After, by tank:
LEFT
3,430
CENTER
-
RIGHT
3,430
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
DS
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N752BH
Flight
BHC752
Before (total)
18.6
Time read
0042
After (total)
41.0
Time read
0100
After, by tank:
LEFT
14.6
CENTER
11.8
RIGHT
14.6
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
IM
UGS  AIRCRAFT GAUGE CARD
Card UGS-GC rev 3
A/C reg
N839CS
Flight
CSC839
Before (total)
7.4
Time read
0009
After (total)
27.0
Time read
0025
After, by tank:
LEFT
8.6
CENTER
9.8
RIGHT
8.6
Gauge shows (circle):   total   /   x1000
Remarks
Read by (initials)
DS
```

## refueler\_clipboards\_night\_08Apr2026.pdf

[Open the file](inputs/refueler_clipboards_night_08Apr2026.pdf) · PDF, 59 KB

```
--- page 1 of 3 ---
UMSTEAD GROUND SERVICES - REFUELER CLIPBOARD SHEET
Working sheet. Stays with the truck, transfer to the shift forms.
Unit
R-1
Shift date
08 Apr 26 nights
Driver
L. Rios
Density in truck at start
6.71
START OF SHIFT
Sump drain - time
2048
Quantity drained
1 qt
Appearance
clear & bright
Water / solids
white bucket - clean
Filter DP on test stand, psi
5.5
Flow during DP, gpm
400
Opening totalizer (after DP run)
1,284,306
Opening stock, gal
3,450
Time of readings
2108
Bonding cable
ok
Deadman
ok
Nozzle screens / caps
ok
Extinguishers
ok
Placards
ok
Hoses
ok
AFTER RACK LOAD
Sump drain - time
0051
Quantity drained
1 qt
Appearance
clear & bright
Water / solids
white bucket - clean
END OF SHIFT
Closing totalizer
1,288,916
Closing stock (gauge), gal
2,730
Time of readings
0612
Remarks
printer jammed on 422, cleared it 0155. needs a new roll
Driver initials
LR

--- page 2 of 3 ---
UMSTEAD GROUND SERVICES - REFUELER CLIPBOARD SHEET
Working sheet. Stays with the truck, transfer to the shift forms.
Unit
R-2
Shift date
08 Apr 26 nights
Driver
J. Cunningham
Density in truck at start
6.71
START OF SHIFT
Sump drain - time
2055
Quantity drained
1 qt
Appearance
clear & bright
Water / solids
white bucket - clean
Filter DP on test stand, psi
4.0
Flow during DP, gpm
480
Opening totalizer (after DP run)
907,118
Opening stock, gal
4,520
Time of readings
2116
Bonding cable
ok
Deadman
ok
Nozzle screens / caps
ok
Extinguishers
ok
Placards
ok
Hoses
ok
AFTER RACK LOAD
Sump drain - time
Quantity drained
Appearance
Water / solids
END OF SHIFT
Closing totalizer
914,242
Closing stock (gauge), gal
1,510
Time of readings
0608
Remarks
L/H rear marker light out
Driver initials
JC

--- page 3 of 3 ---
UMSTEAD GROUND SERVICES - REFUELER CLIPBOARD SHEET
Working sheet. Stays with the truck, transfer to the shift forms.
Unit
R-3
Shift date
08 Apr 26 nights
Driver
A. Sanchez
Density in truck at start
6.71
START OF SHIFT
Sump drain - time
2052
Quantity drained
2 qt
Appearance
clear & bright
Water / solids
white bucket - clean
Filter DP on test stand, psi
8.0
Flow during DP, gpm
600
Opening totalizer (after DP run)
2,516,640
Opening stock, gal
9,300
Time of readings
2121
Bonding cable
ok
Deadman
ok
Nozzle screens / caps
ok
Extinguishers
ok
Placards
ok
Hoses
ok
AFTER RACK LOAD
Sump drain - time
2358
Quantity drained
2 qt
Appearance
clear & bright
Water / solids
white bucket - clean
END OF SHIFT
Closing totalizer
2,529,442
Closing stock (gauge), gal
2,960
Time of readings
0615
Remarks
752 defuel went on here, see thread. hose reel squeaks
Driver initials
AS
```
