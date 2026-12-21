# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FreightLeaf\_import\_spec.txt

[Open the file](inputs/FreightLeaf_import_spec.txt) · text, 2 KB

```
FREIGHTLEAF CARBON PLATFORM
Consignment import - partner file layout v4.2
Partner: Hickman Creek Returnables (partner ID HCRL)
======================================================================

FILE
  Name          HCRL_<year>Q<quarter>_R<revision>.csv     e.g. HCRL_2026Q2_R1.csv
  Format        comma separated, UTF-8, one header row, names exactly as below
  Rows          one row per delivered shipment line. No total rows, no blank rows.
                Cancelled loads are not sent.
  Numbers       decimal point, no thousands separators, no unit text.
                Use the decimals shown.

FIELDS (in this order)
  #  name              type      notes
  1  account_id        text      customer's FreightLeaf account, e.g. FL-20400
  2  shipment_id       text      load number, hyphen, line number, e.g. 26-03120-1
                                 must be unique in the file
  3  ship_date         date      YYYY-MM-DD
  4  origin            text      city and state, no comma, e.g. Lexington KY
  5  destination       text      as origin
  6  mode_code         code      ROAD-OWN    own fleet
                                 ROAD-FTL    hired truckload
                                 ROAD-LTL    hired less-than-truckload
                                 IMDL-RAIL   rail intermodal, door to door
  7  carrier_scac      text      HCRL for own fleet; TRVI for intermodal
  8  mass_t            0.000     metric tonnes
  9  distance_km       0.0       one-way reporting distance, door to door
 10  transport_tkm     0.000     tonne-kilometres
 11  ttw_kgco2e        0.000     tank-to-wheel
 12  wtt_kgco2e        0.000     well-to-tank
 13  wtw_kgco2e        0.000     well-to-wheel
 14  biogenic_kgco2    0.000     biogenic CO2, reported apart from 11-13. 0.000 if none
 15  data_type         code      P  primary    M  modeled, carrier-specific    D  default

CONVERSIONS USED BY THE PLATFORM
  1 short ton = 0.90718474 t        1 statute mile = 1.609344 km

CHECKS RUN ON IMPORT (a row that fails is rejected)
  - ttw + wtt equals wtw within 0.002
  - transport_tkm within 1% or 1 tkm of mass_t x distance_km, whichever is wider
  - ship_date falls inside the quarter in the file name
  - account_id is on the partner's account list

After import the screen shows row count, total tkm and total wtw_kgco2e.
Compare them with your own totals before pressing Publish. Customers see
the figures as soon as the file is published.
```

## HCR\_reference\_tables\_2026.xlsx

[Open the file](inputs/HCR_reference_tables_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Customers**

| Cust | Customer name | FreightLeaf account | Sites served |
|---|---|---|---|
| RSI | Royal Spring Interiors | FL-20418 | Georgetown KY; Smyrna TN |
| DRS | Dix River Stamping | FL-20422 | Danville KY; Sidney OH |
| LSC | Lindqvist Seating Components | FL-20425 | Berea KY; Columbus IN |
| CTP | Cardwell Thermal Products | FL-20431 | Bowling Green KY; Arlington TX |
| UDS | Upland Drive Systems | FL-20437 | Elizabethtown KY; Greenville SC |
| MLL | Mercer Lens &amp; Lamp | FL-20440 | Winchester KY; Battle Creek MI; Hazelwood MO |
| HCR | Hickman Creek Returnables (internal moves) | FL-20400 | Nicholasville KY overflow yard |

**Sheet: Lanes**

| Lane | Home end | Far end | Highway miles (one way) | IM origin/home dray miles | IM rail miles | IM far-end dray miles | IM ramps |
|---|---|---|---|---|---|---|---|
| L01 | Lexington KY | Georgetown KY | 16 |   |   |   |   |
| L02 | Lexington KY | Danville KY | 37 |   |   |   |   |
| L03 | Lexington KY | Berea KY | 41 |   |   |   |   |
| L04 | Lexington KY | Winchester KY | 21 |   |   |   |   |
| L05 | Lexington KY | Elizabethtown KY | 88 |   |   |   |   |
| L06 | Lexington KY | Bowling Green KY | 152 |   |   |   |   |
| L07 | Lexington KY | Columbus IN | 153 |   |   |   |   |
| L08 | Lexington KY | Sidney OH | 172 |   |   |   |   |
| L09 | Lexington KY | Smyrna TN | 236 |   |   |   |   |
| L10 | Lexington KY | Greenville SC | 348 |   |   |   |   |
| L11 | Lexington KY | Battle Creek MI | 357 |   |   |   |   |
| L12 | Lexington KY | Arlington TX | 893 | 82 | 1015 | 34 | Louisville KY / Dallas TX |
| L13 | Lexington KY | Nicholasville KY | 12 |   |   |   |   |
| L14 | Lexington KY | Hazelwood MO | 341 |   |   |   |   |
| Highway miles: practical routing, Lexington plant dock to customer dock. Same miles used both directions. |   |   |   |   |   |   |   |
| Intermodal legs set up for L12 only. Checked 01/2026 JR. |   |   |   |   |   |   |   |

**Sheet: Containers**

| Type | Description | Tare lb each |
|---|---|---|
| T2415 | Handheld tote 24x15x9.5, nested | 4.6 |
| KDB48 | Knock-down bulk bin 48x45x34, collapsed | 118 |
| PLT48 | Plastic pallet 48x45 | 43 |
| CAP48 | Top cap 48x45 | 14 |
| We ship and collect empties only, so shipment weight = qty x tare. |   |   |

**Sheet: Units**

| Unit | Description | Class | Transport fleet? | Fuel |
|---|---|---|---|---|
| 11 | 2021 day-cab tractor, 53 ft dry van | TRACTOR | Y | Diesel |
| 12 | 2019 day-cab tractor, 53 ft dry van | TRACTOR | Y | Diesel |
| 14 | 2023 day-cab tractor, 53 ft dry van | TRACTOR | Y | Diesel |
| 15R | Rental day-cab tractor (cover for 12 in shop, Aug) | TRACTOR | Y | Diesel |
| 21 | 2020 26 ft box truck | STRAIGHT | Y | Diesel |
| 22 | 2022 26 ft box truck | STRAIGHT | Y | Diesel |
| Y1 | Yard spotter, Lexington plant | YARD | N | Dyed diesel |
| 90 | Service pickup | LIGHT | N | Gasoline |

**Sheet: Carriers**

| SCAC | Carrier | Category | SmartWay data year | g CO2 per mile | g CO2 per ton-mile | Status |
|---|---|---|---|---|---|---|
| CGFW | Cumberland Gap Freightways | TL dry van | 2026 | 1462 | 88.1 | SmartWay partner |
| PNYC | Pennyrile Carriers | TL dry van | 2026 | 1538 | 94.6 | SmartWay partner |
| RDBT | Redbud Truckload | TL dry van | 2026 | 1497 | 91.3 | SmartWay partner |
| SLKF | Salt Lick Freight | TL dry van | 2026 | 1610 | 99.7 | SmartWay partner |
| MDIX | Midland Interstate Express | LTL dry van | 2026 | 1589 | 164.2 | SmartWay partner |
| TCLL | Tri-County LTL Lines | LTL dry van | 2026 | 1655 | 181.5 | SmartWay partner |
| TRVI | Tri-River Intermodal - rail linehaul | Rail intermodal | 2026 |   | 21.6 | SmartWay partner |
| TRVD | Tri-River Intermodal - drayage | Drayage | 2026 | 1824 | 132 | SmartWay partner |
| HSHL | Hatcher &amp; Sons Hauling | TL dry van |   |   |   | Not a SmartWay partner |
| Carrier performance values entered from the SmartWay carrier file, 01/2026. Tailpipe CO2 only; short tons, statute miles. |   |   |   |   |   |   |
| Own fleet runs in the TMS as HCRL. |   |   |   |   |   |   |

## LE-014\_Transport\_Emissions\_Method\_r3.pdf

[Open the file](inputs/LE-014_Transport_Emissions_Method_r3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Hickman Creek Returnables, LLC   |   LE-014 rev 3   |   effective 01/01/2026
Page 1
LE-014 Transport Emissions Method
Document
Rev
Effective
Prepared
Approved
LE-014
3
01/01/2026
J. Ryan, Logistics Engineering
F. Mills, General Manager
1. Basis
Quarterly greenhouse gas figures for moving our containers to and from customers. The method follows ISO 14083
and the GLEC Framework: well-to-wheel (WTW) CO2e, made up of tank-to-wheel (TTW) and well-to-tank (WTT),
with AR6 100-year warming potentials. Activity is in short tons and statute miles.
2. What is in and out
In: every delivered load in the TMS with a ship date in the quarter, clean containers out and dirty containers back,
own fleet and hired, including our own transfers to the overflow yard (customer code HCR). Empty running is in.
Out: cancelled loads; the yard spotter, service pickup and wash line, which go in the facility inventory; hub and
ramp handling; DEF.
3. Activity
Ton-miles = shipment weight in short tons x one-way highway miles from the lane table. This holds for every mode,
so intermodal and highway figures can be compared. Odometer miles are not used for ton-miles. Where a line has
no weight, use quantity x container tare.
4. Own fleet
Work from fuel. Take net gallons dispensed to transport-fleet units in the quarter by transaction date, apply the fuel
factors in section 6, and total by vehicle class (TRACTOR, STRAIGHT). A rental on our fuel account counts in its
class. Divide each class total by that class's loaded ton-miles for the quarter to get one intensity per class, then
apply it to each shipment line run on that class. Because all the fuel is in the numerator, no separate empty-mile
allowance is added.
Biogenic CO2 from biodiesel is carried through to shipment lines the same way and reported separately. It is never
added to WTW.
5. Hired carriers
SmartWay values are tailpipe CO2 only. Convert to diesel gallons by dividing grams of CO2 by 10,210, then apply
the ULSD factors in section 6 to get TTW and WTT.
Mode
Grams of CO2
TL
Our freight cubes out and has the trailer to itself, so use the vehicle-mile value: carrier g/mile x
lane highway miles x 1.20. The 1.20 is the allowance for empty running.
LTL
Carrier g/ton-mile x ton-miles.
IM
Rail: TRVI g/ton-mile x short tons x rail miles. Drayage: TRVD g/mile x dray miles at both ends x
1.20. Add the two.
Carrier not in SmartWay
TL 1,780 g/mile (x 1.20 as above); LTL 185 g/ton-mile.
Vehicle-mile emissions belong to the load, not the line. Work them out once per load and share them across its
lines by weight.
6. Fuel factors, 2026 reporting year
Fuel
TTW kg CO2e/gal
WTT kg CO2e/gal
Biogenic CO2 kg/gal
ULSD
10.29
2.31
0
B100 biodiesel
0.08
3.40
9.45

--- page 2 of 2 ---
Hickman Creek Returnables, LLC   |   LE-014 rev 3   |   effective 01/01/2026
Page 2
Blends are by volume: B20 is 20% B100 and 80% ULSD. ULSD TTW is the EPA 10.21 kg CO2/gal plus CH4 and
N2O. WTT values are house values set January 2026 and stay fixed through the reporting year so quarters
compare.
7. Reporting
The quarterly summary goes to the General Manager and is the source for customer statements. Keep the section
layout the same from quarter to quarter and show the prior quarter beside the current one. Show kg to the whole
number and intensity to one decimal; do not round in the calculation.
Explain, with the kg involved, any customer or mode whose WTW total moved more than 10% against the prior
quarter. Separate what came from volume, from a change of mode, and from a change of fuel as far as the data
allows.
Inventory view: own fleet TTW is Scope 1, own fleet WTT is Scope 3 Category 3, hired carriers WTW are Scope 3
Category 4. Biogenic CO2 is listed outside the scopes.
8. Data type
Code
Meaning
P
Primary: own fleet, from fuel records
M
Modeled: hired carrier with its own SmartWay value
D
Default: hired carrier on the section 5 default
Revision history
Rev
Date
Change
1
02/2024
First issue. All modes on ton-mile averages.
2
01/2025
Own fleet moved to fuel records. SmartWay carrier values added.
3
01/2026
Hired TL and drayage moved to vehicle-mile basis. Factors reset for 2026. Biodiesel row added
ahead of yard tank change.
```

## Q2\_2026\_Transport\_Emissions\_Summary.xlsx

[Open the file](inputs/Q2_2026_Transport_Emissions_Summary.xlsx) · Excel workbook, 8 KB

**Sheet: Summary**

| Hickman Creek Returnables, LLC - Transport Emissions Summary |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Q2 2026 (ship dates 04/01/2026 - 06/30/2026)   \|   Method LE-014 rev 3   \|   kg CO2e, short tons, statute miles   \|   Issued 07/21/2026  J. Ryan |   |   |   |   |   |   |   |   |   |   |
| A. By customer |   |   |   |   |   |   |   |   |   |   |
| Customer | Lines | Tons | Ton-miles | TTW kg | WTT kg | WTW kg | g WTW / ton-mile | Share of WTW | Q1 2026 WTW kg | Change vs Q1 |
| RSI  Royal Spring Interiors | 357 | 1957.2 | 145502 | 35844 | 8047 | 43890 | 301.6 | 0.2216 | 42661 | 0.0288 |
| DRS  Dix River Stamping | 276 | 1328 | 106379 | 30187 | 6777 | 36964 | 347.5 | 0.1866 | 38110 | -0.0301 |
| LSC  Lindqvist Seating Components | 197 | 968 | 61880 | 19985 | 4487 | 24472 | 395.5 | 0.1236 | 23444 | 0.0438 |
| CTP  Cardwell Thermal Products | 89 | 665.9 | 279635 | 30956 | 6949 | 37905 | 135.6 | 0.1914 | 35820 | 0.0582 |
| UDS  Upland Drive Systems | 141 | 837 | 136754 | 35879 | 8054 | 43933 | 321.3 | 0.2218 | 43187 | 0.0173 |
| MLL  Mercer Lens &amp; Lamp | 202 | 685.7 | 26944 | 7840 | 1760 | 9600 | 356.3 | 0.0485 | 10042 | -0.044 |
| HCR  Hickman Creek Returnables (internal moves) | 52 | 142.4 | 1708 | 1045 | 235 | 1280 | 749.3 | 0.0065 | 1306 | -0.0199 |
| Total | 1314 | 6584.1 | 758801 | 161737 | 36308 | 198045 | 261 | 1 | 194570 | 0.0179 |
| B. By mode |   |   |   |   |   |   |   |   |   |   |
| Mode | Lines | Tons | Ton-miles | TTW kg | WTT kg | WTW kg | g WTW / ton-mile | Share of WTW |   |   |
| FLT  Own fleet | 1058 | 5119.5 | 250555 | 80557 | 18084 | 98642 | 393.7 | 0.4981 |   |   |
| TL  Hired truckload | 195 | 1178 | 277182 | 66200 | 14861 | 81061 | 292.4 | 0.4093 |   |   |
| LTL  Hired LTL | 34 | 45.9 | 16042 | 2751 | 617 | 3368 | 210 | 0.017 |   |   |
| IM  Intermodal | 27 | 240.8 | 215022 | 12229 | 2745 | 14975 | 69.6 | 0.0756 |   |   |
| C. Customer by mode - WTW kg (left) and ton-miles (right) |   |   |   |   |   |   |   |   |   |   |
| Customer | FLT | TL | LTL | IM | Total WTW kg | FLT t-mi | TL t-mi | LTL t-mi | IM t-mi |   |
| RSI | 9564 | 34326 | 0 | 0 | 43890 | 23011 | 122491 | 0 | 0 |   |
| DRS | 15056 | 21908 | 0 | 0 | 36964 | 33445 | 72933 | 0 | 0 |   |
| LSC | 24472 | 0 | 0 | 0 | 24472 | 61880 | 0 | 0 | 0 |   |
| CTP | 22930 | 0 | 0 | 14975 | 37905 | 64613 | 0 | 0 | 215022 |   |
| UDS | 18559 | 24827 | 547 | 0 | 43933 | 52297 | 81758 | 2699 | 0 |   |
| MLL | 6779 | 0 | 2821 | 0 | 9600 | 13601 | 0 | 13343 | 0 |   |
| HCR | 1280 | 0 | 0 | 0 | 1280 | 1708 | 0 | 0 | 0 |   |
| D. Own fleet |   |   |   |   |   |   |   |   |   |   |
| Class | ULSD gal | B20 gal | Ton-miles | TTW kg | WTT kg | WTW kg | g WTW / ton-mile | Biogenic CO2 kg |   |   |
| TRACTOR | 6362.6 | 0 | 225900 | 65471 | 14698 | 80169 | 354.9 | 0 |   |   |
| STRAIGHT | 1466.1 | 0 | 24655 | 15086 | 3387 | 18473 | 749.3 | 0 |   |   |
| E. HCR inventory view (metric tons CO2e) |   |   |   |   |   |   |   |   |   |   |
| Scope 1 - own fleet, TTW | 80.6 |   |   |   |   |   |   |   |   |   |
| Scope 3 Cat 3 - own fleet fuel, WTT | 18.1 |   |   |   |   |   |   |   |   |   |
| Scope 3 Cat 4 - hired carriers, WTW | 99.4 |   |   |   |   |   |   |   |   |   |
| Outside scopes - biogenic CO2 | 0 |   |   |   |   |   |   |   |   |   |
| F. Data quality - share of WTW kg |   |   |   |   |   |   |   |   |   |   |
| P  Primary (own fuel records) | 0.4981 |   |   |   |   |   |   |   |   |   |
| M  Carrier-specific (SmartWay) | 0.4748 |   |   |   |   |   |   |   |   |   |
| D  Default factor | 0.0272 |   |   |   |   |   |   |   |   |   |
| G. What moved since last quarter |   |   |   |   |   |   |   |   |   |   |
| No customer moved more than 10% against Q1, so nothing to explain under LE-014 section 7. |   |   |   |   |   |   |   |   |   |   |
| All Arlington TX (L12) freight went intermodal in the quarter. No service breaks. |   |   |   |   |   |   |   |   |   |   |
| Own fleet ran on straight ULSD all quarter. |   |   |   |   |   |   |   |   |   |   |

## TMS\_load\_export\_2026Q3.xlsx

[Open the file](inputs/TMS_load_export_2026Q3.xlsx) · Excel workbook, 112 KB

**Sheet: Loads**

| HICKMAN CREEK RETURNABLES  -  TMS load detail export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ship date 07/01/2026 to 09/30/2026  \|  all customers, all modes, all statuses  \|  run 10/06/2026 07:42 vknight |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load No | Line | Ship Date | Cust | Dir | Lane | Origin | Destination | Mode | SCAC | Unit | Equip | Cont Type | Qty | Weight lb | Status |
| 26-04189 | 1 | 2026-07-01 | LSC | OUT | L03 | Lexington KY | Berea KY | FLT | HCRL | 11 | 53DV | KDB48 | 161 | 18998 | DEL |
| 26-04191 | 1 | 2026-07-01 | LSC | RET | L03 | Berea KY | Lexington KY | FLT | HCRL | 11 | 53DV | CAP48 | 640 | 8960 | DEL |
| 26-04192 | 1 | 2026-07-01 | RSI | OUT | L01 | Lexington KY | Georgetown KY | FLT | HCRL | 11 | 53DV | CAP48 | 880 | 12320 | DEL |
| 26-04193 | 1 | 2026-07-01 | RSI | RET | L01 | Georgetown KY | Lexington KY | FLT | HCRL | 11 | 53DV | T2415 | 1680 | 7728 | DEL |
| 26-04194 | 1 | 2026-07-01 | DRS | OUT | L02 | Lexington KY | Danville KY | FLT | HCRL | 12 | 53DV | PLT48 | 357 | 15351 | DEL |
| 26-04195 | 1 | 2026-07-01 | DRS | RET | L02 | Danville KY | Lexington KY | FLT | HCRL | 12 | 53DV | PLT48 | 255 | 10965 | DEL |
| 26-04196 | 1 | 2026-07-01 | CTP | OUT | L06 | Lexington KY | Bowling Green KY | FLT | HCRL | 12 | 53DV | T2415 | 2340 | 10764 | DEL |
| 26-04197 | 1 | 2026-07-01 | CTP | RET | L06 | Bowling Green KY | Lexington KY | FLT | HCRL | 12 | 53DV | KDB48 | 140 | 16520 | DEL |
| 26-04198 | 1 | 2026-07-01 | MLL | OUT | L04 | Lexington KY | Winchester KY | FLT | HCRL | 14 | 53DV | KDB48 | 147 | 17346 | DEL |
| 26-04199 | 1 | 2026-07-01 | MLL | RET | L04 | Winchester KY | Lexington KY | FLT | HCRL | 14 | 53DV | KDB48 | 98 | 11564 | DEL |
| 26-04200 | 1 | 2026-07-01 | DRS | OUT | L02 | Lexington KY | Danville KY | FLT | HCRL | 14 | 53DV | T2415 | 2160 | 9936 | DEL |
| 26-04201 | 1 | 2026-07-01 | LSC | OUT | L03 | Lexington KY | Berea KY | FLT | HCRL | 21 | 26BX | T2415 | 840 | 3864 | DEL |
| 26-04202 | 1 | 2026-07-01 | MLL | OUT | L04 | Lexington KY | Winchester KY | FLT | HCRL | 21 | 26BX | PLT48 | 153 | 6579 | DEL |
| 26-04203 | 1 | 2026-07-01 | MLL | RET | L04 | Winchester KY | Lexington KY | FLT | HCRL | 21 | 26BX | KDB48 | 56 | 6608 | DEL |
| 26-04204 | 1 | 2026-07-01 | DRS | OUT | L02 | Lexington KY | Danville KY | FLT | HCRL | 22 | 26BX | KDB48 | 28 | 3304 | DEL |
| 26-04204 | 2 | 2026-07-01 | RSI | OUT | L01 | Lexington KY | Georgetown KY | FLT | HCRL | 22 | 26BX | PLT48 | 68 | 2924 | DEL |
| 26-04205 | 1 | 2026-07-01 | DRS | RET | L02 | Danville KY | Lexington KY | FLT | HCRL | 22 | 26BX | PLT48 | 102 | 4386 | DEL |
| 26-04206 | 1 | 2026-07-01 | RSI | OUT | L01 | Lexington KY | Georgetown KY | FLT | HCRL | 22 | 26BX | KDB48 | 35 | 4130 | DEL |
| 26-04206 | 2 | 2026-07-01 | DRS | OUT | L02 | Lexington KY | Danville KY | FLT | HCRL | 22 | 26BX | T2415 | 360 | 1656 | DEL |
| 26-04207 | 1 | 2026-07-01 | RSI | RET | L01 | Georgetown KY | Lexington KY | FLT | HCRL | 22 | 26BX | T2415 | 900 | 4140 | DEL |
| 26-04208 | 1 | 2026-07-01 | RSI | OUT | L09 | Lexington KY | Smyrna TN | TL | CGFW |   | 53DV | T2415 | 2040 | 9384 | DEL |
| 26-04209 | 1 | 2026-07-01 | RSI | RET | L09 | Smyrna TN | Lexington KY | TL | CGFW |   | 53DV | KDB48 | 168 | 19824 | DEL |
| 26-04210 | 1 | 2026-07-01 | DRS | OUT | L08 | Lexington KY | Sidney OH | TL | RDBT |   | 53DV | T2415 | 2340 | 10764 | DEL |
| 26-04212 | 1 | 2026-07-01 | UDS | OUT | L10 | Lexington KY | Greenville SC | TL | PNYC |   | 53DV | PLT48 | 425 | 18275 | DEL |
| 26-04213 | 1 | 2026-07-01 | MLL | OUT | L14 | Lexington KY | Hazelwood MO | LTL | TCLL |   | LTL | PLT48 | 85 | 3655 | DEL |
| 26-04214 | 1 | 2026-07-02 | RSI | OUT | L01 | Lexington KY | Georgetown KY | FLT | HCRL | 11 | 53DV | T2415 | 1200 | 5520 | DEL |
| 26-04214 | 2 | 2026-07-02 | MLL | OUT | L04 | Lexington KY | Winchester KY | FLT | HCRL | 11 | 53DV | T2415 | 1200 | 5520 | DEL |
| 26-04215 | 1 | 2026-07-02 | RSI | RET | L01 | Georgetown KY | Lexington KY | FLT | HCRL | 11 | 53DV | KDB48 | 147 |   | DEL |
| 26-04216 | 1 | 2026-07-02 | LSC | OUT | L07 | Lexington KY | Columbus IN | FLT | HCRL | 11 | 53DV | KDB48 | 70 | 8260 | DEL |
| 26-04216 | 2 | 2026-07-02 | CTP | OUT | L06 | Lexington KY | Bowling Green KY | FLT | HCRL | 11 | 53DV | KDB48 | 91 | 10738 | DEL |
| 26-04217 | 1 | 2026-07-02 | UDS | OUT | L05 | Lexington KY | Elizabethtown KY | FLT | HCRL | 12 | 53DV | KDB48 | 154 | 18172 | DEL |
| 26-04219 | 1 | 2026-07-02 | UDS | RET | L05 | Elizabethtown KY | Lexington KY | FLT | HCRL | 12 | 53DV | T2415 | 2040 | 9384 | DEL |
| 26-04220 | 1 | 2026-07-02 | RSI | OUT | L01 | Lexington KY | Georgetown KY | FLT | HCRL | 12 | 53DV | CAP48 | 960 | 13440 | DEL |
| 26-04221 | 1 | 2026-07-02 | LSC | OUT | L03 | Lexington KY | Berea KY | FLT | HCRL | 14 | 53DV | T2415 | 2160 | 9936 | DEL |
| 26-04222 | 1 | 2026-07-02 | LSC | RET | L03 | Berea KY | Lexington KY | FLT | HCRL | 14 | 53DV | KDB48 | 133 | 15694 | DEL |
| 26-04223 | 1 | 2026-07-02 | CTP | OUT | L06 | Lexington KY | Bowling Green KY | FLT | HCRL | 14 | 53DV | T2415 | 2160 | 9936 | DEL |
| 26-04225 | 1 | 2026-07-02 | CTP | RET | L06 | Bowling Green KY | Lexington KY | FLT | HCRL | 14 | 53DV | T2415 | 1500 | 6900 | DEL |
| 26-04227 | 1 | 2026-07-02 | LSC | OUT | L03 | Lexington KY | Berea KY | FLT | HCRL | 21 | 26BX | PLT48 | 68 | 2924 | DEL |
| 26-04227 | 2 | 2026-07-02 | RSI | OUT | L01 | Lexington KY | Georgetown KY | FLT | HCRL | 21 | 26BX | PLT48 | 85 | 3655 | DEL |
| 26-04229 | 1 | 2026-07-02 | MLL | OUT | L04 | Lexington KY | Winchester KY | FLT | HCRL | 21 | 26BX | T2415 | 840 | 3864 | CXL |
| 26-04230 | 1 | 2026-07-02 | MLL | OUT | L04 | Lexington KY | Winchester KY | FLT | HCRL | 22 | 26BX | KDB48 | 63 | 7434 | DEL |
| 26-04231 | 1 | 2026-07-02 | LSC | OUT | L03 | Lexington KY | Berea KY | FLT | HCRL | 22 | 26BX | T2415 | 900 | 4140 | DEL |
| 26-04232 | 1 | 2026-07-02 | LSC | RET | L03 | Berea KY | Lexington KY | FLT | HCRL | 22 | 26BX | T2415 | 900 | 4140 | DEL |
| 26-04234 | 1 | 2026-07-02 | RSI | OUT | L09 | Lexington KY | Smyrna TN | TL | CGFW |   | 53DV | T2415 | 2340 | 10764 | DEL |
| 26-04236 | 1 | 2026-07-02 | RSI | RET | L09 | Smyrna TN | Lexington KY | TL | PNYC |   | 53DV | KDB48 | 84 | 9912 | DEL |
| 26-04236 | 2 | 2026-07-02 | RSI | RET | L09 | Smyrna TN | Lexington KY | TL | PNYC |   | 53DV | PLT48 | 204 | 8772 | DEL |
| 26-04237 | 1 | 2026-07-02 | DRS | RET | L08 | Sidney OH | Lexington KY | TL | RDBT |   | 53DV | T2415 | 2460 | 11316 | DEL |
| 26-04238 | 1 | 2026-07-02 | UDS | RET | L10 | Greenville SC | Lexington KY | TL | PNYC |   | 53DV | KDB48 | 77 | 9086 | DEL |
| 26-04238 | 2 | 2026-07-02 | UDS | RET | L10 | Greenville SC | Lexington KY | TL | PNYC |   | 53DV | CAP48 | 400 | 5600 | DEL |
| 26-04239 | 1 | 2026-07-06 | LSC | OUT | L03 | Lexington KY | Berea KY | FLT | HCRL | 11 | 53DV | KDB48 | 63 | 7434 | DEL |
| 26-04239 | 2 | 2026-07-06 | MLL | OUT | L04 | Lexington KY | Winchester KY | FLT | HCRL | 11 | 53DV | PLT48 | 204 | 8772 | DEL |
| 26-04240 | 1 | 2026-07-06 | LSC | RET | L03 | Berea KY | Lexington KY | FLT | HCRL | 11 | 53DV | T2415 | 2040 |   | DEL |
| 26-04241 | 1 | 2026-07-06 | DRS | OUT | L02 | Lexington KY | Danville KY | FLT | HCRL | 11 | 53DV | T2415 | 2220 | 10212 | DEL |
| 26-04242 | 1 | 2026-07-06 | DRS | RET | L02 | Danville KY | Lexington KY | FLT | HCRL | 11 | 53DV | CAP48 | 920 | 12880 | DEL |
| 26-04243 | 1 | 2026-07-06 | UDS | OUT | L05 | Lexington KY | Elizabethtown KY | FLT | HCRL | 12 | 53DV | KDB48 | 175 | 20650 | DEL |
| 26-04244 | 1 | 2026-07-06 | UDS | RET | L05 | Elizabethtown KY | Lexington KY | FLT | HCRL | 12 | 53DV | KDB48 | 133 | 15694 | DEL |
| 26-04246 | 1 | 2026-07-06 | LSC | OUT | L03 | Lexington KY | Berea KY | FLT | HCRL | 21 | 26BX | CAP48 | 320 | 4480 | DEL |

… (1,230 more rows and more columns in the original file)

## fuel\_transactions\_2026Q3.csv

[Open the file](inputs/fuel_transactions_2026Q3.csv) · CSV table, 10 KB

| Txn ID | Date | Time | Unit | Odometer | Site | Product | Gallons | Price/gal | Amount | Memo |
|---|---|---|---|---|---|---|---|---|---|---|
| 70316 | 07/01/2026 | 15:16 | 12 | 418359 | HCR YARD TANK | B20 | 61.9 | 3.508 | 217.15 |   |
| 70319 | 07/02/2026 | 10:04 | 14 | 157940 | HCR YARD TANK | B20 | 78.3 | 3.381 | 264.73 |   |
| 70325 | 07/02/2026 | 17:11 | 11 | 334709 | HCR YARD TANK | B20 | 74.3 | 3.348 | 248.76 |   |
| 70328 | 07/06/2026 | 07:08 | 21 | 185197 | Pilgrim Travel Ctr - Georgetown | ULSD | 42.7 | 3.736 | 159.53 |   |
| 70334 | 07/06/2026 | 14:07 | Y1 |   | HCR YARD TANK - DYED | DYED | 36.4 | 3.110 | 113.20 |   |
| 70340 | 07/06/2026 | 14:54 | 12 | 418760 | HCR YARD TANK | B20 | 64.9 | 3.441 | 223.32 |   |
| 70346 | 07/07/2026 | 07:46 | 22 | 105628 | HCR YARD TANK | B20 | 69.5 | 3.334 | 231.71 |   |
| 70351 | 07/07/2026 | 13:39 | 11 | 335115 | Parkway Fuel Stop - Etown | ULSD | 63.1 | 3.718 | 234.61 |   |
| 70352 | 07/08/2026 | 12:11 | 90 | 64539 | Bluebird Fuel - I-64 Winchester | UNL | 14.3 | 3.170 | 45.33 |   |
| 70356 | 07/09/2026 | 18:24 | 12 | 419477 | HCR YARD TANK | B20 | 117.5 | 3.441 | 404.32 |   |
| 70358 | 07/13/2026 | 14:37 | 11 | 335634 | HCR YARD TANK | B20 | 81.5 | 3.378 | 275.31 |   |
| 70364 | 07/14/2026 | 05:34 | 14 | 158432 | Ridgeline Plaza - Florence | ULSD | 73.7 | 3.758 | 276.96 |   |
| 70365 | 07/14/2026 | 05:34 | 14 | 158432 | Ridgeline Plaza - Florence | DEF | 5.9 | 4.190 | 24.72 |   |
| 70367 | 07/14/2026 | 09:04 | 12 | 419959 | HCR YARD TANK | B20 | 80.2 | 3.478 | 278.94 |   |
| 70368 | 07/15/2026 | 05:32 | 11 | 336337 | Parkway Fuel Stop - Etown | ULSD | 111.7 | 3.857 | 430.83 |   |
| 70371 | 07/15/2026 | 07:21 | 22 | 106092 | Ridgeline Plaza - Florence | ULSD | 50.7 | 3.762 | 190.73 |   |
| 70375 | 07/15/2026 | 16:42 | Y1 |   | HCR YARD TANK - DYED | DYED | 26.7 | 3.110 | 83.04 |   |
| 70377 | 07/15/2026 | 17:53 | 14 | 158805 | HCR YARD TANK | B20 | 54.7 | 3.509 | 191.94 |   |
| 70381 | 07/16/2026 | 16:02 | 12 | 420458 | HCR YARD TANK | B20 | 79.5 | 3.449 | 274.20 |   |
| 70386 | 07/17/2026 | 06:34 | 21 | 185562 | HCR YARD TANK | B20 | 42.0 | 3.415 | 143.43 |   |
| 70387 | 07/17/2026 | 13:27 | 14 | 159618 | Bluebird Fuel - I-64 Winchester | ULSD | 117.1 | 3.854 | 451.30 |   |
| 70392 | 07/17/2026 | 13:27 | 14 | 159618 | Bluebird Fuel - I-64 Winchester | DEF | 5.0 | 4.190 | 20.95 |   |
| 70394 | 07/17/2026 | 17:22 | 11 | 336753 | HCR YARD TANK | B20 | 62.2 | 3.468 | 215.71 |   |
| 70395 | 07/20/2026 | 07:57 | 90 | 64804 | Bluebird Fuel - I-64 Winchester | UNL | 19.9 | 3.017 | 60.04 |   |
| 70401 | 07/21/2026 | 05:19 | 12 | 421028 | HCR YARD TANK | B20 | 90.2 | 3.478 | 313.72 |   |
| 70403 | 07/21/2026 | 09:36 | 14 | 160301 | HCR YARD TANK | B20 | 96.1 | 3.445 | 331.06 |   |
| 70407 | 07/21/2026 | 11:30 | 21 | 185816 | HCR YARD TANK | B20 | 29.2 | 3.382 | 98.75 |   |
| 70410 | 07/21/2026 | 11:52 | 11 | 337499 | HCR YARD TANK | B20 | 118.4 | 3.362 | 398.06 |   |
| 70412 | 07/21/2026 | 18:59 | 22 | 106493 | Bluebird Fuel - I-64 Winchester | ULSD | 44.3 | 3.790 | 167.90 |   |
| 70416 | 07/23/2026 | 17:49 | 11 | 337994 | Pilgrim Travel Ctr - Georgetown | ULSD | 76.6 | 3.715 | 284.57 |   |
| 70418 | 07/24/2026 | 12:45 | 12 | 421716 | HCR YARD TANK | B20 | 108.0 | 3.461 | 373.79 |   |
| 70419 | 07/24/2026 | 15:47 | Y1 |   | HCR YARD TANK - DYED | DYED | 32.4 | 3.110 | 100.76 |   |
| 70421 | 07/27/2026 | 09:32 | 14 | 160777 | Ridgeline Plaza - Florence | ULSD | 69.9 | 3.703 | 258.84 |   |
| 70426 | 07/27/2026 | 10:11 | 11 | 338652 | HCR YARD TANK | B20 | 102.6 | 3.455 | 354.48 |   |
| 70431 | 07/27/2026 | 14:24 | 21 | 186220 | HCR YARD TANK | B20 | 45.8 | 3.360 | 153.89 |   |
| 70435 | 07/28/2026 | 08:41 | 22 | 106949 | Ridgeline Plaza - Florence | ULSD | 50.2 | 3.791 | 190.31 |   |
| 70437 | 07/28/2026 | 08:41 | 22 | 106949 | Ridgeline Plaza - Florence | DEF | 6.0 | 4.190 | 25.14 |   |
| 70439 | 07/29/2026 | 10:37 | 14 | 161310 | Ridgeline Plaza - Florence | ULSD | 76.9 | 3.736 | 287.30 |   |
| 70440 | 07/30/2026 | 08:57 | 90 | 65090 | Bluebird Fuel - I-64 Winchester | UNL | 20.3 | 3.012 | 61.14 |   |
| 70441 | 07/30/2026 | 09:00 | 11 | 339145 | HCR YARD TANK | B20 | 74.1 | 3.392 | 251.35 |   |
| 70443 | 07/30/2026 | 09:58 | 12 | 422356 | HCR YARD TANK | B20 | 102.4 | 3.486 | 356.97 |   |
| 70445 | 07/31/2026 | 07:08 | 14 | 162028 | HCR YARD TANK | B20 | 102.2 | 3.404 | 347.89 |   |
| 70447 | 07/31/2026 | 12:31 | 21 | 186517 | HCR YARD TANK | B20 | 34.2 | 3.432 | 117.37 |   |
| 70449 | 07/31/2026 | 17:55 | 22 | 107285 | Ridgeline Plaza - Florence | ULSD | 37.8 | 3.768 | 142.43 |   |
| 70452 | 08/03/2026 | 08:13 | 11 | 339546 | HCR YARD TANK | B20 | 60.8 | 3.357 | 204.11 |   |
| 70455 | 08/04/2026 | 07:43 | 12 | 423090 | Bluebird Fuel - I-64 Winchester | ULSD | 120.5 | 3.747 | 451.51 |   |
| 70457 | 08/04/2026 | 08:37 | Y1 |   | HCR YARD TANK - DYED | DYED | 37.7 | 3.110 | 117.25 |   |
| 70462 | 08/04/2026 | 16:05 | 14 | 162600 | HCR YARD TANK | B20 | 85.4 | 3.449 | 294.54 |   |
| 70468 | 08/05/2026 | 16:07 | 21 | 186819 | HCR YARD TANK | B20 | 33.5 | 3.408 | 114.17 |   |
| 70474 | 08/05/2026 | 18:05 | 11 | 340112 | Ridgeline Plaza - Florence | ULSD | 87.0 | 3.751 | 326.34 |   |
| 70476 | 08/05/2026 | 18:05 | 11 | 340112 | Ridgeline Plaza - Florence | DEF | 3.5 | 4.190 | 14.67 |   |
| 70478 | 08/06/2026 | 06:13 | 12 | 423611 | HCR YARD TANK | B20 | 85.8 | 3.340 | 286.57 |   |
| 70484 | 08/06/2026 | 12:46 | 14 | 163036 | HCR YARD TANK | B20 | 62.2 | 3.461 | 215.27 |   |
| 70486 | 08/10/2026 | 07:09 | 11 | 340614 | Parkway Fuel Stop - Etown | ULSD | 77.1 | 3.769 | 290.59 |   |
| 70490 | 08/10/2026 | 08:50 | 14 | 163429 | HCR YARD TANK | B20 | 55.6 | 3.480 | 193.49 |   |
| 70493 | 08/10/2026 | 17:43 | 22 | 107731 | HCR YARD TANK | B20 | 49.0 | 3.498 | 171.40 |   |
| 70494 | 08/11/2026 | 07:38 | 15R | 88835 | HCR YARD TANK | B20 | 78.8 | 3.503 | 276.04 |   |
| 70497 | 08/11/2026 | 08:04 | 90 | 65351 | Bluebird Fuel - I-64 Winchester | UNL | 19.7 | 3.001 | 59.12 |   |
| 70501 | 08/11/2026 | 09:08 | 21 | 187191 | Bluebird Fuel - I-64 Winchester | ULSD | 43.4 | 3.760 | 163.18 |   |

… (78 more rows in the original file)
