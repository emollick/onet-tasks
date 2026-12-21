# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CI-M400-MB\_RevD.pdf

[Open the file](inputs/CI-M400-MB_RevD.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
CI-M400-MB Rev D   Corvane Instruments
Page 1
Model M400 Submeter with G2 Gateway
Modbus Interface and Log Format
Corvane Instruments  |  Publication CI-M400-MB  |  Revision D, October 2025
1. Scope
This publication describes the register block that the G2 gateway reads from each M400 meter and the text log
in which the gateway delivers it. Meter mounting and wiring are covered in CI-M400-IN.
2. Polling
The gateway reads every meter on its RS-485 loop on each quarter hour. It issues one Read Holding Registers
request (function 03) for registers 40001 to 40024 and writes the reply to the log. Unit addresses are set on the
meter, 1 to 32, and are unique on one gateway only.
3. Gateway log
One text file for each UTC day, named gateway_date.log. Each line starts with the UTC time at which the
gateway wrote the line. Lines marked RX carry a meter reply in hexadecimal. Lines marked -- are gateway
messages.
When the link to the server is down the gateway holds replies and writes them when the link returns. Held
replies are written in meter order, not time order. If the server does not acknowledge a line, the gateway writes
that reply again. The hold buffer is shared; on a busy loop the gateway may drop replies and will log how many
were lost. Replies are logged as received from the loop, without checking.
4. Reply
Bytes
Content
1
Unit address
1
Function, 03
1
Byte count, 48 (30 hex)
48
Registers 40001 to 40024, each high byte first
2
CRC-16 (Modbus), low byte first, over all bytes before it
Example. Unit 17, serial 20417, firmware 2.14, 2026-01-14 18:30:00 UTC, 18,432.75 kWh delivered, 31.5 kW:
11033000004FC100D6000030FA9D28001C204B0000000041FC0000
01900005438A800003B704B400000000000000000000000028BA
5. Register map
Register
Type
Content
Unit and notes
40001-40002
UINT32
Meter serial number
Also on the nameplate
40003
UINT16
Firmware version
214 = 2.14
40004
UINT16
Status
See section 8
40005-40006
UINT32
Meter time at which the registers were
sampled
Seconds since 2000-01-01 00:00:00
UTC
40007-40008
UINT32
Energy delivered
0.01 kWh. See section 7
40009-40010
UINT32
Energy received
0.01 kWh

--- page 2 of 2 ---
CI-M400-MB Rev D   Corvane Instruments
Page 2
Register
Type
Content
Unit and notes
40011-40012
FLOAT32
Total active power, instantaneous
kW
40013
UINT16
CT primary
A, as programmed
40014
UINT16
CT secondary
A, as programmed
40015-40016
FLOAT32
Average voltage, line to neutral
V
40017
INT16
Power factor
0.001
40018
UINT16
Reply counter
0 to 65535
40019-40024
-
Reserved
Zero
6. 32-bit values
A 32-bit value occupies two registers. The high word is in the lower-numbered register. FLOAT32 is IEEE 754
single precision. See also section 9.
7. Energy registers
Energy is registered in primary kWh. The meter measures secondary current and applies the programmed CT
ratio (40013 and 40014) as the energy is measured. A change to the CT ratio applies from that moment; energy
already registered is not restated. The registers are held through power loss and firmware loading and cannot be
reset in the field. A new meter leaves the factory with a small reading from calibration. A meter returned to stock
keeps its reading. The register runs to 999,999.99 kWh and then continues from zero.
8. Status and time
Bit
Meaning when set
0
Clock not set. After power-up and until the gateway sets the clock, 40005-40006 holds seconds since power-up.
The clock is normally set within one poll.
1
Voltage low on one or more phases
2
Programming lock open
3-15
Reserved
9. Firmware history
Version
Date
Change
2.14
Sep 2025
Faster clock set after power-up.
2.13
Jun 2025
Programming lock status, bit 2.
2.12
Mar 2025
32-bit values sent high word first, to agree with the Corvane M200 and M600. Version 2.11
and earlier send the low word first.
2.11
Nov 2024
Power factor sign corrected.
2.10
Aug 2024
First production release.
Corvane Instruments reserves the right to change this publication without notice.
```

## Exhibit\_C\_Method\_of\_Allocation.docx

[Open the file](inputs/Exhibit_C_Method_of_Allocation.docx) · Word document, 37 KB

#### Exhibit C

Method of Allocation. Form of November 2024. Attached to and part of the Metering Services Agreement between the Owner and Moshassuck Metering & Allocation, Inc. (the Company).

##### C-1. Accounts

Each tenant space with its own submeter is an Account. The common area is metered and is an Account of the Owner. The main meter is used as a check and is not an Account.

##### C-2. Energy

The energy charge on the utility bill is divided among the Accounts in proportion to the kWh registered by each Account in the billing cycle. Losses between the main meter and the submeters are thereby shared by all Accounts.

##### C-3. Demand

The demand charge on the utility bill is divided among the Accounts in proportion to the coincident demand of each. Coincident demand is the average kW of the Account over the 15-minute interval in which the utility recorded the billed demand of the building.

##### C-4. Customer charge

The customer charge is divided in proportion to leased area in square feet.

##### C-5. Registers and missing readings

Energy is taken from register readings. When a meter is replaced, the closing reading of the old meter and the opening reading of the new meter are recorded and both are used, so that energy is neither lost nor counted twice.

Where interval readings are missing and the register has continued to run, the energy between the readings on either side is spread evenly over the intervals between them. A demand that rests on such an interval is marked as estimated.

Readings are to reflect the energy delivered to the Account. Where a meter is found to have registered incorrectly by a known ratio, the registration is corrected by that ratio for the period of the error.

##### C-6. Rounding

Charges are rounded to the cent. Odd cents fall to the common-area Account, so that the Accounts together equal the utility bill.

##### C-7. Statements and corrections

A statement is final when issued and will not be reissued. If an error is found in an issued statement, the Company shall report the amount and the cause to the Owner for each Account affected. With the written approval of the Owner the correction is shown on a later statement as a separate adjustment, apart from the current charges. Adjustments may reach back no more than twelve months from the date on which the error is reported.

##### C-8. Records

The Company keeps interval readings and the calculation of each issued statement for seven years.

## LL-IMP-031\_LeaseLedger\_Import\_v3.pdf

[Open the file](inputs/LL-IMP-031_LeaseLedger_Import_v3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
LL-IMP-031   Brightwater Property Systems
Page 1
LeaseLedger Utility Charge Import
Record Layout, Version 3
Brightwater Property Systems  |  Document LL-IMP-031  |  Issued 2 March 2026
1. Effective date
Version 3 is required for every file loaded on or after 15 June 2026. Version 2 files will be refused from that date.
Version 3 carries each charge on its own line so that tenants can see energy, demand and customer charges
separately.
2. File
Fixed-length text, 120 characters to a record, each record ended by carriage return and line feed, including the
last. Characters must be in the range 32 to 126 (decimal); a file with any other character is refused. One header
record, then detail records, then one trailer record. No blank lines. A file may hold the accounts of more than one
owner.
Numeric fields are right-justified and zero-filled, with no decimal point. Text fields are left-justified and
space-filled. Unused positions are spaces.
3. Header record
Position
Field
Content
1
Record type
H
2-4
Layout version
030
5-12
Sender
Assigned by Brightwater. Moshassuck Metering is MOSHMTR1
13-18
Cycle
YYYYMM
19-26
File date
YYYYMMDD, date the file was written
27-120
Filler
Spaces
4. Detail record
Position
Field
Content
1
Record type
D
2-9
Account
LeaseLedger account number
10-17
Service reference
See 4.1
18
Charge code
E energy, D demand, C customer
19-29
Quantity
Three decimals implied. kWh for E, kW for D, leased square feet for C
30-32
Unit
KWH, KW or SF
33-43
Amount
Cents, without sign
44
Sign
+ or -. Zero is +
45
Estimated
Y if the quantity on this line rests on an estimated or prorated interval;
otherwise N
46-69
Name
Tenant name, upper case, cut to 24. Reduce accented letters to the plain
letter
70-77
First day
YYYYMMDD, first day of service on this line
78-85
Last day
YYYYMMDD, last day of service on this line. The next file must begin on the
day after

--- page 2 of 2 ---
LL-IMP-031   Brightwater Property Systems
Page 2
Position
Field
Content
86-120
Filler
Spaces
Detail records are in ascending order of account and, within an account, in the order E, D, C. All three are sent
for every account, including any that are zero.
4.1 Service reference
The service reference identifies a metered service on the lease account. It is eight characters and was opened
by the first file loaded for that service, in version 2 or version 3. LeaseLedger matches each detail record to the
service open on the account. A record whose reference is not open on the account opens a new service with no
history, and the earlier service is reported as missing. Merging two services is a manual job for each lease.
5. Trailer record
Position
Field
Content
1
Record type
T
2-8
Detail count
Number of D records
9-21
Amount total
Net total of all D records, cents, without sign
22
Sign
+ or -
23-32
Account hash
Sum of the account numbers on all D records, rightmost ten digits
33-120
Filler
Spaces
6. Refusal
A file is loaded whole or refused whole. It is refused if the count, amount total or account hash does not agree, if
a record is not 120 characters, or if a character is out of range.
7. Example
Header, one account and trailer. Spaces at the end of each record are not shown.
H030MOSHMTR120260420260504
D10550017A1180442E00004120500KWH00000077218+NWEYBOSSET STATIONERS    2026040120260430
D10550017A1180442D00000018250KW 00000021140+NWEYBOSSET STATIONERS    2026040120260430
D10550017A1180442C00001900000SF 00000001465+NWEYBOSSET STATIONERS    2026040120260430
T00000030000000099823+0031650051
```

## M400\_changeout\_log.xlsx

[Open the file](inputs/M400_changeout_log.xlsx) · Excel workbook, 8 KB

**Sheet: Changeout**

| M400 changeout log |   |   |   |   | Times are wall clock, Providence |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Point | Old serial | Removed | Closing read | M400 serial | Unit | CT installed | CTs | Energized | Opening read | Tech | Remarks |
| HM-1A | E7712043 | 2026-05-27 07:40 | 19529.4 | 26117 | 1 | 200:5 | existing | 2026-05-27 08:15 | 3.18 | RB |   |
| HM-1B | E7712044 | 2026-05-27 08:30 | 64609.1 | 26118 | 2 | 300:5 | existing | 2026-05-27 09:05 | 2.94 | RB |   |
| HM-2A | E7712047 | 2026-05-27 09:25 | 52876.8 | 26119 | 3 | 200:5 | existing | 2026-05-27 10:20 | 3.07 | RB | 2A and 2B share the closet on 2. Panels not labeled. |
| HM-2B | E7712052 | 2026-05-27 09:25 | 39114.8 | 26120 | 4 | 200:5 | existing | 2026-05-27 10:20 | 3.22 | RB | Done together with 2A. |
| HM-3A | E7712053 | 2026-05-27 11:10 | 48422.1 | 26121 | 5 | 400:5 | existing | 2026-05-27 11:45 | 2.87 | RB |   |
| HM-3B | E7712058 | 2026-05-27 12:40 | 49302.1 | 26122 | 6 | 300:5 | existing | 2026-05-27 13:15 | 3.11 | RB | Tenant asked for after lunch. |
| HM-4A | E7712061 | 2026-05-27 13:35 | 51683.8 | 26123 | 7 | 100:5 | existing | 2026-05-27 13:55 | 3.02 | RB | Vacant. Owner let us in. |
| HM-CA | E7712066 | 2026-05-27 14:20 | 35548.7 | 26124 | 8 | 200:5 | existing | 2026-05-27 14:50 | 2.99 | RB |   |
| TD-1A | E7714423 | 2026-06-03 07:35 | 15180.8 | 25873 | 1 | 300:5 | existing | 2026-06-03 08:05 | 997412 | DS | Meter from stock, ex Fall River job. |
| TD-1B | E7714424 | 2026-06-03 09:40 | 14893.2 | 26132 | 2 | 200:5 | existing | 2026-06-03 10:20 | 3.15 | DS | Unit address not set. Set 06/05, 9:05 AM. |
| TD-1C | E7714427 | 2026-06-03 10:50 | 46219.2 | 26133 | 3 | 100:5 | existing | 2026-06-03 11:25 | 2.91 | DS |   |
| TD-2A | E7714432 | 2026-06-03 12:05 | 14383.2 | 26134 | 4 | 200:5 | existing | 2026-06-03 12:30 | 3.09 | DS |   |
| TD-2C | E7714438 | 2026-06-03 13:05 | 69424.4 | 26135 | 5 | 200:5 | existing | 2026-06-03 13:35 | 3.04 | DS |   |
| TD-CA | E7714441 | 2026-06-03 14:10 | 48570.7 | 26136 | 6 | 200:5 | existing | 2026-06-03 14:40 | 2.96 | DS |   |
| TD-2B | E7714433 |   |   |   |   | 200:5 | existing |   |   | DS | No access. Tenant away. Rescheduled 06/24. |

**Sheet: Visits**

| Date | Site | Tech | Work |
|---|---|---|---|
| 2026-05-20 | HM, TD | TC | Gateway G2 mounted, LTE antenna, loop pulled to electric rooms. |
| 2026-05-27 | HM | RB | Changeout, 8 meters. Units 1 to 8. |
| 2026-06-03 | TD | DS | Changeout, 6 meters. Units 1 to 6. 2B no access. |
| 2026-06-04 | HM | TC | Loaded firmware 2.14 on all 8, 1:10 PM to 2:25 PM. Checked programming at each meter. |
| 2026-06-05 | TD | DS | Unit 2 address set. |
| 2026-06-10 | TD | TC | Gateway moved off the freezer circuit. Link was down on the 9th. |
| 2026-06-24 | TD, CS |   | Planned: TD-2B, then start Calder Street. |

## SRPL\_bills\_2026-05\_2026-06.pdf

[Open the file](inputs/SRPL_bills_2026-05_2026-06.pdf) · PDF, 12 KB

```
--- page 1 of 6 ---
Seekonk River Power & Light
Page 1
Seekonk River Power & Light
General Service, Large Demand  |  Rate G-32  |  P.O. Box 2290, Providence, RI 02905
Customer
Harkness Mill LLC
Account
7741-20933-08
Service address
61 Harkness Street, Providence, RI
Bill date
05/15/2026
Service period
04/13/2026 to 05/13/2026
Days
30
Meter
SR-448210
Meter constant
240
Usage
Item
Value
Energy
55,785 kWh
Billed demand
171.0 kW
Demand interval
15 minutes ending 05/05/2026 2:15 PM EDT
Power factor at peak
0.94
Charges
Charge
Quantity
Rate
Amount
Energy supply and delivery
55,785 kWh
$0.1843
$10,281.18
Demand
171.0 kW
$17.85
$3,052.35
Customer charge
1
$212.40
$212.40
Total current charges
$13,545.93
Previous balance paid in full. Thank you. Current charges are due 25 days from the bill date. Taxes and program charges are
included in the energy rate shown.
Interval data for this account may be requested from Large Accounts. Interval times on request are shown in the same clock as this
bill.

--- page 2 of 6 ---
Seekonk River Power & Light
Page 2
Seekonk River Power & Light
General Service, Large Demand  |  Rate G-32  |  P.O. Box 2290, Providence, RI 02905
Customer
Tillinghast Dye House Associates
Account
7741-31870-02
Service address
400 Dyerville Avenue, Providence, RI
Bill date
05/15/2026
Service period
04/13/2026 to 05/13/2026
Days
30
Meter
SR-448347
Meter constant
240
Usage
Item
Value
Energy
53,871 kWh
Billed demand
153.7 kW
Demand interval
15 minutes ending 04/28/2026 3:30 PM EDT
Power factor at peak
0.93
Charges
Charge
Quantity
Rate
Amount
Energy supply and delivery
53,871 kWh
$0.1811
$9,756.04
Demand
153.7 kW
$17.85
$2,743.55
Customer charge
1
$212.40
$212.40
Total current charges
$12,711.99
Previous balance paid in full. Thank you. Current charges are due 25 days from the bill date. Taxes and program charges are
included in the energy rate shown.
Interval data for this account may be requested from Large Accounts. Interval times on request are shown in the same clock as this
bill.

--- page 3 of 6 ---
Seekonk River Power & Light
Page 3
Seekonk River Power & Light
General Service, Large Demand  |  Rate G-32  |  P.O. Box 2290, Providence, RI 02905
Customer
Calder Street Works LP
Account
7741-45512-05
Service address
18 Calder Street, Providence, RI
Bill date
05/15/2026
Service period
04/13/2026 to 05/13/2026
Days
30
Meter
SR-448484
Meter constant
240
Usage
Item
Value
Energy
47,927 kWh
Billed demand
162.8 kW
Demand interval
15 minutes ending 05/07/2026 11:15 AM EDT
Power factor at peak
0.91
Charges
Charge
Quantity
Rate
Amount
Energy supply and delivery
47,927 kWh
$0.1800
$8,626.86
Demand
162.8 kW
$17.85
$2,905.98
Customer charge
1
$212.40
$212.40
Total current charges
$11,745.24
Previous balance paid in full. Thank you. Current charges are due 25 days from the bill date. Taxes and program charges are
included in the energy rate shown.
Interval data for this account may be requested from Large Accounts. Interval times on request are shown in the same clock as this
bill.

--- page 4 of 6 ---
Seekonk River Power & Light
Page 4
Seekonk River Power & Light
General Service, Large Demand  |  Rate G-32  |  P.O. Box 2290, Providence, RI 02905
Customer
Harkness Mill LLC
Account
7741-20933-08
Service address
61 Harkness Street, Providence, RI
Bill date
06/15/2026
Service period
05/13/2026 to 06/12/2026
Days
30
Meter
SR-448210
Meter constant
240
Usage
Item
Value
Energy
55,657 kWh
Billed demand
192.3 kW
Demand interval
15 minutes ending 06/02/2026 2:30 PM EDT
Power factor at peak
0.94
Charges
Charge
Quantity
Rate
Amount
Energy supply and delivery
55,657 kWh
$0.1874
$10,430.12
Demand
192.3 kW
$17.85
$3,432.56
Customer charge
1
$212.40
$212.40
Total current charges
$14,075.08
Previous balance paid in full. Thank you. Current charges are due 25 days from the bill date. Taxes and program charges are
included in the energy rate shown.
Interval data for this account may be requested from Large Accounts. Interval times on request are shown in the same clock as this
bill.

--- page 5 of 6 ---
Seekonk River Power & Light
Page 5
Seekonk River Power & Light
General Service, Large Demand  |  Rate G-32  |  P.O. Box 2290, Providence, RI 02905
Customer
Tillinghast Dye House Associates
Account
7741-31870-02
Service address
400 Dyerville Avenue, Providence, RI
Bill date
06/15/2026
Service period
05/13/2026 to 06/12/2026
Days
30
Meter
SR-448347
Meter constant
240
Usage
Item
Value
Energy
54,635 kWh
Billed demand
169.5 kW
Demand interval
15 minutes ending 06/09/2026 3:00 PM EDT
Power factor at peak
0.93
Charges
Charge
Quantity
Rate
Amount
Energy supply and delivery
54,635 kWh
$0.1842
$10,063.77
Demand
169.5 kW
$17.85
$3,025.58
Customer charge
1
$212.40
$212.40
Total current charges
$13,301.75
Previous balance paid in full. Thank you. Current charges are due 25 days from the bill date. Taxes and program charges are
included in the energy rate shown.
Interval data for this account may be requested from Large Accounts. Interval times on request are shown in the same clock as this
bill.

--- page 6 of 6 ---
Seekonk River Power & Light
Page 6
Seekonk River Power & Light
General Service, Large Demand  |  Rate G-32  |  P.O. Box 2290, Providence, RI 02905
Customer
Calder Street Works LP
Account
7741-45512-05
Service address
18 Calder Street, Providence, RI
Bill date
06/15/2026
Service period
05/13/2026 to 06/12/2026
Days
30
Meter
SR-448484
Meter constant
240
Usage
Item
Value
Energy
47,883 kWh
Billed demand
177.0 kW
Demand interval
15 minutes ending 06/10/2026 1:45 PM EDT
Power factor at peak
0.91
Charges
Charge
Quantity
Rate
Amount
Energy supply and delivery
47,883 kWh
$0.1831
$8,767.38
Demand
177.0 kW
$17.85
$3,159.45
Customer charge
1
$212.40
$212.40
Total current charges
$12,139.23
Previous balance paid in full. Thank you. Current charges are due 25 days from the bill date. Taxes and program charges are
included in the energy rate shown.
Interval data for this account may be requested from Large Accounts. Interval times on request are shown in the same clock as this
bill.
```

## issued\_LEDGER\_2026-05.txt

[Open the file](inputs/issued_LEDGER_2026-05.txt) · text, 1 KB

```
40021101E77120432026050000104053Três Rios Coffee Roasters     
40021102E77120442026050000175805Pell Tool & Die Co.           
40021103E77120472026050000159207Loaf & Ladle Bakery           
40021104E77120522026050000142313Studio Varga Architects       
40021105E77120532026050000322601Fairmount Offset & Letterpress
40021106E77120582026050000289682Kiln Street Ceramics          
40021107E77120612026050000008920Vacant - Harkness Mill LLC    
40021100E77120662026050000152012Harkness Mill LLC, common area
40033201E77144232026050000235107Dyehouse Brewing Company      
40033202E77144242026050000160097Promenade Strength & Fitness  
40033203E77144272026050000186355Arkwright Cabinet Shop        
40033204E77144322026050000220519Lumen Harbor Data Services    
40033205E77144332026050000227397Saugatuck Knit Samples, Inc.  
40033206E77144382026050000107663Ellery Photo & Film Stage     
40033200E77144412026050000134061Tillinghast Dye House Assoc.  
40047301E78032232026050000364417Ocean State Plating & Finishin
40047302E78032242026050000296054Calder Commissary Kitchen     
40047303E78032272026050000073197Benefit Upholstery            
40047304E78032322026050000126810Tidemark Screen Printing      
40047305E78032332026050000164865Quahog Robotics, Inc.         
40047300E78032382026050000149181Calder Street Works LP, common
```

## issued\_alloc\_2026-05.csv

[Open the file](inputs/issued_alloc_2026-05.csv) · CSV table, 2 KB

| site | point | account | tenant | meter\_ref | kwh | coincident\_kw | energy\_usd | demand\_usd | customer\_usd | total\_usd |
|---|---|---|---|---|---|---|---|---|---|---|
| HM | HM-1A | 40021101 | Três Rios Coffee Roasters | E7712043 | 5098.00 | 6.08 | 951.81 | 66.30 | 22.42 | 1040.53 |
| HM | HM-1B | 40021102 | Pell Tool &amp; Die Co. | E7712044 | 7547.52 | 29.04 | 1409.14 | 316.66 | 32.25 | 1758.05 |
| HM | HM-2A | 40021103 | Loaf &amp; Ladle Bakery | E7712047 | 8128.08 | 4.96 | 1517.53 | 54.09 | 20.45 | 1592.07 |
| HM | HM-2B | 40021104 | Studio Varga Architects | E7712052 | 6273.96 | 20.96 | 1171.36 | 228.56 | 23.21 | 1423.13 |
| HM | HM-3A | 40021105 | Fairmount Offset &amp; Letterpress | E7712053 | 14742.24 | 39.68 | 2752.41 | 432.69 | 40.91 | 3226.01 |
| HM | HM-3B | 40021106 | Kiln Street Ceramics | E7712058 | 5831.04 | 164.16 | 1088.67 | 1790.06 | 18.09 | 2896.82 |
| HM | HM-4A | 40021107 | Vacant - Harkness Mill LLC | E7712061 | 319.12 | 0.48 | 59.58 | 5.23 | 24.39 | 89.20 |
| HM | HM-CA | 40021100 | Harkness Mill LLC, common area | E7712066 | 7127.24 | 14.56 | 1330.68 | 158.76 | 30.68 | 1520.12 |
| TD | TD-1A | 40033201 | Dyehouse Brewing Company | E7714423 | 10531.98 | 15.84 | 1932.11 | 375.67 | 43.29 | 2351.07 |
| TD | TD-1B | 40033202 | Promenade Strength &amp; Fitness | E7714424 | 6491.04 | 15.84 | 1190.80 | 375.67 | 34.50 | 1600.97 |
| TD | TD-1C | 40033203 | Arkwright Cabinet Shop | E7714427 | 6376.16 | 28.00 | 1169.72 | 664.07 | 29.76 | 1863.55 |
| TD | TD-2A | 40033204 | Lumen Harbor Data Services | E7714432 | 9985.44 | 15.20 | 1831.85 | 360.49 | 12.85 | 2205.19 |
| TD | TD-2B | 40033205 | Saugatuck Knit Samples, Inc. | E7714433 | 10782.36 | 10.88 | 1978.05 | 258.04 | 37.88 | 2273.97 |
| TD | TD-2C | 40033206 | Ellery Photo &amp; Film Stage | E7714438 | 3182.12 | 19.84 | 583.77 | 470.54 | 22.32 | 1076.63 |
| TD | TD-CA | 40033200 | Tillinghast Dye House Assoc. | E7714441 | 5831.20 | 10.08 | 1069.74 | 239.07 | 31.80 | 1340.61 |
| CS | CS-1A | 40047301 | Ocean State Plating &amp; Finishing | E7803223 | 15090.56 | 30.72 | 2751.47 | 830.28 | 62.42 | 3644.17 |
| CS | CS-1B | 40047302 | Calder Commissary Kitchen | E7803224 | 11619.06 | 30.00 | 2118.51 | 810.82 | 31.21 | 2960.54 |
| CS | CS-2A | 40047303 | Benefit Upholstery | E7803227 | 2403.84 | 10.00 | 438.29 | 270.27 | 23.41 | 731.97 |
| CS | CS-2B | 40047304 | Tidemark Screen Printing | E7803232 | 5446.12 | 8.96 | 992.99 | 242.17 | 32.94 | 1268.10 |
| CS | CS-3A | 40047305 | Quahog Robotics, Inc. | E7803233 | 6328.40 | 16.96 | 1153.86 | 458.38 | 36.41 | 1648.65 |
| CS | CS-CA | 40047300 | Calder Street Works LP, common | E7803238 | 6426.48 | 10.88 | 1171.74 | 294.06 | 26.01 | 1491.81 |

## mallocate-4.7.2.zip

[Open the file](inputs/mallocate-4.7.2.zip) · ZIP archive, 10 KB

```
mallocate-4.7.2/CHANGES.txt  (599 bytes)
mallocate-4.7.2/README.md  (2,052 bytes)
mallocate-4.7.2/run.py  (1,954 bytes)
mallocate-4.7.2/conf/bills.csv  (670 bytes)
mallocate-4.7.2/conf/points.json  (3,712 bytes)
mallocate-4.7.2/conf/sites.json  (685 bytes)
mallocate-4.7.2/mallocate/__init__.py  (22 bytes)
mallocate-4.7.2/mallocate/allocate.py  (1,452 bytes)
mallocate-4.7.2/mallocate/bills.py  (912 bytes)
mallocate-4.7.2/mallocate/config.py  (748 bytes)
mallocate-4.7.2/mallocate/intervals.py  (1,558 bytes)
mallocate-4.7.2/mallocate/ledger.py  (572 bytes)
mallocate-4.7.2/mallocate/logger_dl16.py  (1,417 bytes)
mallocate-4.7.2/mallocate/report.py  (1,060 bytes)
mallocate-4.7.2/mallocate/store.py  (622 bytes)
mallocate-4.7.2/tests/__init__.py  (0 bytes)
mallocate-4.7.2/tests/test_allocate.py  (615 bytes)
mallocate-4.7.2/tests/test_ledger.py  (464 bytes)
```

## readings\_2026-05.zip

[Open the file](inputs/readings_2026-05.zip) · ZIP archive, 263 KB

```
2026-05/logger/CS_20260413.csv  (8,596 bytes)
2026-05/logger/CS_20260414.csv  (8,596 bytes)
2026-05/logger/CS_20260415.csv  (8,596 bytes)
2026-05/logger/CS_20260416.csv  (8,596 bytes)
2026-05/logger/CS_20260417.csv  (8,596 bytes)
2026-05/logger/CS_20260418.csv  (8,596 bytes)
2026-05/logger/CS_20260419.csv  (8,596 bytes)
2026-05/logger/CS_20260420.csv  (8,596 bytes)
2026-05/logger/CS_20260421.csv  (8,596 bytes)
2026-05/logger/CS_20260422.csv  (8,576 bytes)
2026-05/logger/CS_20260423.csv  (8,596 bytes)
2026-05/logger/CS_20260424.csv  (8,596 bytes)
2026-05/logger/CS_20260425.csv  (8,596 bytes)
2026-05/logger/CS_20260426.csv  (8,596 bytes)
2026-05/logger/CS_20260427.csv  (8,596 bytes)
2026-05/logger/CS_20260428.csv  (8,596 bytes)
2026-05/logger/CS_20260429.csv  (8,596 bytes)
2026-05/logger/CS_20260430.csv  (8,596 bytes)
2026-05/logger/CS_20260501.csv  (8,596 bytes)
2026-05/logger/CS_20260502.csv  (8,596 bytes)
2026-05/logger/CS_20260503.csv  (8,596 bytes)
2026-05/logger/CS_20260504.csv  (8,596 bytes)
2026-05/logger/CS_20260505.csv  (8,596 bytes)
2026-05/logger/CS_20260506.csv  (8,596 bytes)
2026-05/logger/CS_20260507.csv  (8,596 bytes)
2026-05/logger/CS_20260508.csv  (8,596 bytes)
2026-05/logger/CS_20260509.csv  (8,596 bytes)
2026-05/logger/CS_20260510.csv  (8,596 bytes)
2026-05/logger/CS_20260511.csv  (8,596 bytes)
2026-05/logger/CS_20260512.csv  (8,596 bytes)
2026-05/logger/CS_20260513.csv  (8,596 bytes)
2026-05/logger/HM_20260413.csv  (10,538 bytes)
2026-05/logger/HM_20260414.csv  (10,538 bytes)
2026-05/logger/HM_20260415.csv  (10,538 bytes)
2026-05/logger/HM_20260416.csv  (10,538 bytes)
2026-05/logger/HM_20260417.csv  (10,538 bytes)
2026-05/logger/HM_20260418.csv  (10,538 bytes)
2026-05/logger/HM_20260419.csv  (10,538 bytes)
2026-05/logger/HM_20260420.csv  (10,538 bytes)
2026-05/logger/HM_20260421.csv  (10,538 bytes)
2026-05/logger/HM_20260422.csv  (10,538 bytes)
2026-05/logger/HM_20260423.csv  (10,538 bytes)
2026-05/logger/HM_20260424.csv  (10,533 bytes)
2026-05/logger/HM_20260425.csv  (10,538 bytes)
2026-05/logger/HM_20260426.csv  (10,538 bytes)
2026-05/logger/HM_20260427.csv  (10,538 bytes)
2026-05/logger/HM_20260428.csv  (10,538 bytes)
2026-05/logger/HM_20260429.csv  (10,538 bytes)
2026-05/logger/HM_20260430.csv  (10,538 bytes)
2026-05/logger/HM_20260501.csv  (10,538 bytes)
2026-05/logger/HM_20260502.csv  (10,538 bytes)
2026-05/logger/HM_20260503.csv  (10,538 bytes)
2026-05/logger/HM_20260504.csv  (10,538 bytes)
2026-05/logger/HM_20260505.csv  (10,508 bytes)
2026-05/logger/HM_20260506.csv  (10,538 bytes)
2026-05/logger/HM_20260507.csv  (10,538 bytes)
2026-05/logger/HM_20260508.csv  (10,538 bytes)
2026-05/logger/HM_20260509.csv  (10,538 bytes)
2026-05/logger/HM_20260510.csv  (10,538 bytes)
2026-05/logger/HM_20260511.csv  (10,538 bytes)
2026-05/logger/HM_20260512.csv  (10,538 bytes)
2026-05/logger/HM_20260513.csv  (10,538 bytes)
2026-05/logger/TD_20260413.csv  (9,567 bytes)
2026-05/logger/TD_20260414.csv  (9,567 bytes)
2026-05/logger/TD_20260415.csv  (9,567 bytes)
2026-05/logger/TD_20260416.csv  (9,567 bytes)
2026-05/logger/TD_20260417.csv  (9,567 bytes)
2026-05/logger/TD_20260418.csv  (9,567 bytes)
2026-05/logger/TD_20260419.csv  (9,552 bytes)
2026-05/logger/TD_20260420.csv  (9,567 bytes)
2026-05/logger/TD_20260421.csv  (9,567 bytes)
2026-05/logger/TD_20260422.csv  (9,567 bytes)
2026-05/logger/TD_20260423.csv  (9,567 bytes)
2026-05/logger/TD_20260424.csv  (9,567 bytes)
2026-05/logger/TD_20260425.csv  (9,567 bytes)
2026-05/logger/TD_20260426.csv  (9,567 bytes)
2026-05/logger/TD_20260427.csv  (9,567 bytes)
2026-05/logger/TD_20260428.csv  (9,567 bytes)
2026-05/logger/TD_20260429.csv  (9,567 bytes)
2026-05/logger/TD_20260430.csv  (9,567 bytes)
2026-05/logger/TD_20260501.csv  (9,567 bytes)
2026-05/logger/TD_20260502.csv  (9,567 bytes)
2026-05/logger/TD_20260503.csv  (9,567 bytes)
2026-05/logger/TD_20260504.csv  (9,567 bytes)
2026-05/logger/TD_20260505.csv  (9,567 bytes)
2026-05/logger/TD_20260506.csv  (9,567 bytes)
2026-05/logger/TD_20260507.csv  (9,567 bytes)
2026-05/logger/TD_20260508.csv  (9,567 bytes)
2026-05/logger/TD_20260509.csv  (9,567 bytes)
2026-05/logger/TD_20260510.csv  (9,567 bytes)
2026-05/logger/TD_20260511.csv  (9,567 bytes)
2026-05/logger/TD_20260512.csv  (9,567 bytes)
2026-05/logger/TD_20260513.csv  (9,567 bytes)
```

## readings\_2026-06.zip

[Open the file](inputs/readings_2026-06.zip) · ZIP archive, 665 KB

```
2026-06/gateway/GW-HM-01_20260527.log  (36,036 bytes)
2026-06/gateway/GW-HM-01_20260528.log  (101,772 bytes)
2026-06/gateway/GW-HM-01_20260529.log  (101,508 bytes)
2026-06/gateway/GW-HM-01_20260530.log  (101,772 bytes)
2026-06/gateway/GW-HM-01_20260531.log  (101,725 bytes)
2026-06/gateway/GW-HM-01_20260601.log  (101,640 bytes)
2026-06/gateway/GW-HM-01_20260602.log  (101,640 bytes)
2026-06/gateway/GW-HM-01_20260603.log  (101,508 bytes)
2026-06/gateway/GW-HM-01_20260604.log  (101,772 bytes)
2026-06/gateway/GW-HM-01_20260605.log  (101,640 bytes)
2026-06/gateway/GW-HM-01_20260606.log  (101,640 bytes)
2026-06/gateway/GW-HM-01_20260607.log  (102,036 bytes)
2026-06/gateway/GW-HM-01_20260608.log  (101,772 bytes)
2026-06/gateway/GW-HM-01_20260609.log  (101,508 bytes)
2026-06/gateway/GW-HM-01_20260610.log  (102,168 bytes)
2026-06/gateway/GW-HM-01_20260611.log  (101,772 bytes)
2026-06/gateway/GW-HM-01_20260612.log  (101,772 bytes)
2026-06/gateway/GW-HM-01_20260613.log  (72,864 bytes)
2026-06/gateway/GW-TD-01_20260603.log  (20,810 bytes)
2026-06/gateway/GW-TD-01_20260604.log  (63,796 bytes)
2026-06/gateway/GW-TD-01_20260605.log  (69,254 bytes)
2026-06/gateway/GW-TD-01_20260606.log  (76,428 bytes)
2026-06/gateway/GW-TD-01_20260607.log  (76,032 bytes)
2026-06/gateway/GW-TD-01_20260608.log  (76,164 bytes)
2026-06/gateway/GW-TD-01_20260609.log  (75,516 bytes)
2026-06/gateway/GW-TD-01_20260610.log  (76,296 bytes)
2026-06/gateway/GW-TD-01_20260611.log  (76,560 bytes)
2026-06/gateway/GW-TD-01_20260612.log  (76,164 bytes)
2026-06/gateway/GW-TD-01_20260613.log  (54,780 bytes)
2026-06/logger/CS_20260513.csv  (8,596 bytes)
2026-06/logger/CS_20260514.csv  (8,596 bytes)
2026-06/logger/CS_20260515.csv  (8,596 bytes)
2026-06/logger/CS_20260516.csv  (8,596 bytes)
2026-06/logger/CS_20260517.csv  (8,596 bytes)
2026-06/logger/CS_20260518.csv  (8,596 bytes)
2026-06/logger/CS_20260519.csv  (8,596 bytes)
2026-06/logger/CS_20260520.csv  (8,596 bytes)
2026-06/logger/CS_20260521.csv  (8,576 bytes)
2026-06/logger/CS_20260522.csv  (8,596 bytes)
2026-06/logger/CS_20260523.csv  (8,596 bytes)
2026-06/logger/CS_20260524.csv  (8,596 bytes)
2026-06/logger/CS_20260525.csv  (8,596 bytes)
2026-06/logger/CS_20260526.csv  (8,596 bytes)
2026-06/logger/CS_20260527.csv  (8,596 bytes)
2026-06/logger/CS_20260528.csv  (8,596 bytes)
2026-06/logger/CS_20260529.csv  (8,596 bytes)
2026-06/logger/CS_20260530.csv  (8,596 bytes)
2026-06/logger/CS_20260531.csv  (8,596 bytes)
2026-06/logger/CS_20260601.csv  (8,596 bytes)
2026-06/logger/CS_20260602.csv  (8,596 bytes)
2026-06/logger/CS_20260603.csv  (8,596 bytes)
2026-06/logger/CS_20260604.csv  (8,596 bytes)
2026-06/logger/CS_20260605.csv  (8,596 bytes)
2026-06/logger/CS_20260606.csv  (8,536 bytes)
2026-06/logger/CS_20260607.csv  (8,596 bytes)
2026-06/logger/CS_20260608.csv  (8,596 bytes)
2026-06/logger/CS_20260609.csv  (8,596 bytes)
2026-06/logger/CS_20260610.csv  (8,596 bytes)
2026-06/logger/CS_20260611.csv  (8,596 bytes)
2026-06/logger/CS_20260612.csv  (8,596 bytes)
2026-06/logger/CS_20260613.csv  (8,596 bytes)
2026-06/logger/HM_20260513.csv  (10,538 bytes)
2026-06/logger/HM_20260514.csv  (10,538 bytes)
2026-06/logger/HM_20260515.csv  (10,538 bytes)
2026-06/logger/HM_20260516.csv  (10,523 bytes)
2026-06/logger/HM_20260517.csv  (10,538 bytes)
2026-06/logger/HM_20260518.csv  (10,538 bytes)
2026-06/logger/HM_20260519.csv  (10,538 bytes)
2026-06/logger/HM_20260520.csv  (10,538 bytes)
2026-06/logger/HM_20260521.csv  (10,538 bytes)
2026-06/logger/HM_20260522.csv  (10,538 bytes)
2026-06/logger/HM_20260523.csv  (10,538 bytes)
2026-06/logger/HM_20260524.csv  (10,538 bytes)
2026-06/logger/HM_20260525.csv  (10,538 bytes)
2026-06/logger/HM_20260526.csv  (10,538 bytes)
2026-06/logger/HM_20260527.csv  (8,293 bytes)
2026-06/logger/HM_20260528.csv  (6,698 bytes)
2026-06/logger/HM_20260529.csv  (6,698 bytes)
2026-06/logger/HM_20260530.csv  (6,698 bytes)
2026-06/logger/HM_20260531.csv  (6,698 bytes)
2026-06/logger/HM_20260601.csv  (6,698 bytes)
2026-06/logger/HM_20260602.csv  (6,698 bytes)
2026-06/logger/HM_20260603.csv  (6,698 bytes)
2026-06/logger/HM_20260604.csv  (6,698 bytes)
2026-06/logger/HM_20260605.csv  (6,698 bytes)
2026-06/logger/HM_20260606.csv  (6,698 bytes)
2026-06/logger/HM_20260607.csv  (6,698 bytes)
2026-06/logger/HM_20260608.csv  (6,698 bytes)
2026-06/logger/HM_20260609.csv  (6,698 bytes)
2026-06/logger/HM_20260610.csv  (6,698 bytes)
2026-06/logger/HM_20260611.csv  (6,698 bytes)
2026-06/logger/HM_20260612.csv  (6,698 bytes)
2026-06/logger/HM_20260613.csv  (6,698 bytes)
2026-06/logger/TD_20260513.csv  (9,567 bytes)
2026-06/logger/TD_20260514.csv  (9,567 bytes)
2026-06/logger/TD_20260515.csv  (9,567 bytes)
2026-06/logger/TD_20260516.csv  (9,567 bytes)
2026-06/logger/TD_20260517.csv  (9,567 bytes)
2026-06/logger/TD_20260518.csv  (9,567 bytes)
2026-06/logger/TD_20260519.csv  (9,567 bytes)
2026-06/logger/TD_20260520.csv  (9,567 bytes)
2026-06/logger/TD_20260521.csv  (9,567 bytes)
2026-06/logger/TD_20260522.csv  (9,567 bytes)
2026-06/logger/TD_20260523.csv  (9,567 bytes)
2026-06/logger/TD_20260524.csv  (9,567 bytes)
2026-06/logger/TD_20260525.csv  (9,567 bytes)
2026-06/logger/TD_20260526.csv  (9,567 bytes)
2026-06/logger/TD_20260527.csv  (9,567 bytes)
2026-06/logger/TD_20260528.csv  (9,567 bytes)
2026-06/logger/TD_20260529.csv  (9,567 bytes)
2026-06/logger/TD_20260530.csv  (9,567 bytes)
2026-06/logger/TD_20260531.csv  (9,567 bytes)
2026-06/logger/TD_20260601.csv  (9,567 bytes)
2026-06/logger/TD_20260602.csv  (9,567 bytes)
2026-06/logger/TD_20260603.csv  (7,932 bytes)
2026-06/logger/TD_20260604.csv  (6,687 bytes)
2026-06/logger/TD_20260605.csv  (6,687 bytes)
2026-06/logger/TD_20260606.csv  (6,687 bytes)
2026-06/logger/TD_20260607.csv  (6,677 bytes)
2026-06/logger/TD_20260608.csv  (6,687 bytes)
2026-06/logger/TD_20260609.csv  (6,687 bytes)
2026-06/logger/TD_20260610.csv  (6,687 bytes)
2026-06/logger/TD_20260611.csv  (6,687 bytes)
2026-06/logger/TD_20260612.csv  (6,687 bytes)
2026-06/logger/TD_20260613.csv  (6,687 bytes)
```

## tickets\_open.csv

[Open the file](inputs/tickets_open.csv) · CSV table, 1 KB

| ticket | opened | by | site | status | subject | detail |
|---|---|---|---|---|---|---|
| T-209 | 2026-01-28 | Peggy Howell | All | Closed 4.7.2 | Tenant names run past the field in LeaseLedger | Long names push the line out. Please cut at 30. |
| T-218 | 2026-03-12 | Peggy Howell | All | Open | Run takes too long | A full cycle takes about 14 minutes on the billing workstation and I can do nothing else with it meanwhile. It was two or three minutes before the demand work. |
| T-226 | 2026-04-21 | Olivia Tucker | All | Deferred to 5.0 | PDF statements from mallocate | Request to print statements directly. Not before 5.0. |
| T-227 | 2026-04-22 | Peggy Howell | CS | Open | Missing bill gives a short file | I ran April before the Calder Street bill had been keyed. The program finished as normal and wrote both files without Calder Street. I nearly sent them. It should stop, say which bill is missing and write nothing. April was rerun afterwards and is correct. |
| T-231 | 2026-05-29 | Crystal Tidwell | HM | Open | Kiln Street Ceramics disputes May demand | The May statement shows 164 kW and a demand charge of \$1,790.06. The tenant has two kilns, 33 kW together, and has never been charged more than \$700. Ms. Crawford, for the owner, has asked what the charge should have been and what caused it. The statement has been issued. |
| T-233 | 2026-06-02 | Gabriel Marshall | All | Open | --site stops with an error | run.py --site HM ends in a traceback. The full run is fine. |
