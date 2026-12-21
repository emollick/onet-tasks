# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PA\_Manual\_Ch4\_Vehicle\_Status.docx

[Open the file](inputs/PA_Manual_Ch4_Vehicle_Status.docx) · Word document, 38 KB

#### Parking & Access Manual

Chapter 4: Vehicle records and status  
Seabrook Harbor & Lakefront District Rev. 6, effective July 1, 2026

##### 4.1 One record, one vehicle

A vehicle record stands for one physical vehicle, trailers included. However many times a vehicle was captured, it gets one record, and that record carries every capture ID that belongs to it. The load replaces the status table on the handhelds, so a vehicle seen during the period and left off will come up blank in the field.

Make, color and plate type are recorded for the vehicle itself. Neighboring shades (silver/gray, blue/dark blue) are not a discrepancy.

##### 4.2 Registration status

Status is as of the last time the vehicle was seen, local time. A registration is good through its expiration date.

| Code | Meaning                                                                 |
|------|-------------------------------------------------------------------------|
| UNK  | Identity of the vehicle could not be established from what was captured |
| MIS  | Plate on the vehicle is registered to a different vehicle               |
| NPD  | Vehicle is not displaying a plate it is required to display             |
| NOF  | Plate is certain, but no state returned a record                        |
| EXP  | Registration belongs to the vehicle and has expired                     |
| CUR  | Registration belongs to the vehicle and is current                      |

Use the first code in the table that applies.

##### 4.3 Permits

All four lots are permit-only at all hours. SLIP permits are good in Lots A and B, YARD in Lot D, LAUNCH in Lot C (tow vehicle and trailer), STAFF in any lot. A permit belongs to the account and the vehicle together. It survives a change of plate on the same vehicle. It does not pass to whoever buys the vehicle.

A SLIP permit may list two vehicles, but only one may be on District property at a time. If both were recorded in the same patrol round, both are OVR. Rounds start at 0600, 1100, 1700 and 2100 and finish inside two hours. YARD permits have no such limit.

| Code | Meaning                                                                     |
|------|-----------------------------------------------------------------------------|
| SUS  | Permit suspended                                                            |
| EXP  | Permit expired when the vehicle was last seen (good through the date shown) |
| LOT  | Permit good, but not in the lot where the vehicle was last seen             |
| OVR  | Second vehicle on a SLIP permit in the same round                           |
| VAL  | Valid                                                                       |
| NON  | No permit covers this vehicle                                               |

Use the first that applies.

##### 4.4 Delinquent citations

A citation is delinquent when, on the load date, 30 days or more have passed since it was issued and some balance is still owed. The balance is fine plus posted late fee, less everything paid, including counter receipts not yet posted. Paid and void citations do not count. Citations on a payment plan in current standing do not count; if the plan has defaulted they do.

The count belongs to a vehicle, not a plate number. Count what was written on that vehicle, under whatever plate was entered at the time, since its present registered owner took title. A previous owner's citations stay with the previous owner.

##### 4.5 Boot eligibility

A vehicle is boot eligible with three or more delinquent citations, when the record shows its identity is certain. A vehicle displaying a current disability plate or placard is not booted. Boot order is most delinquent citations first, then largest delinquent balance.

##### 4.6 Action codes

| Code | Meaning                                                                                         |
|------|-------------------------------------------------------------------------------------------------|
| PDN  | Police notification. Referred through the supervisor; not a District enforcement matter         |
| RWK  | Re-walk. An officer must establish identity on foot before the record is used for anything else |
| BTE  | Boot eligible under 4.5                                                                         |
| ENF  | Enforce on sight: registration status is not CUR or permit status is not VAL                    |
| CLR  | Nothing to do                                                                                   |

Use the first that applies.

## Rogers\_outage\_folder\_contents.eml

[Open the file](inputs/Rogers_outage_folder_contents.eml) · email, 2 KB

```
From: Priya Rogers <progers@seabrookharbordistrict.org>
To: Parking Patrol <patrol@seabrookharbordistrict.org>
Cc: Danielle Collins <dcollins@seabrookharbordistrict.org>
Date: Fri, 11 Dec 2026 20:06:41 -0600
Subject: Handheld outage 12/10-12/11: what is in the folder

Hi all,

The units are syncing again. The host gateway dropped early Thursday and came back Friday evening, so nothing HH-02, HH-03 or HH-05 captured in between was matched to anything. I pulled the raw queues off the units rather than let them upload.

hh_queue_unsent: 183 captures, exactly as the units stored them. Times are UTC. LPR_CONF is the plate reader's own score, 0 to 100. KEYED means the officer typed it.

photo_contact_sheets: every picture the units kept. A is the plate end or whatever end they could get at, B is a second shot if there was one. Some keyed captures never had a photo.

reg_returns_batch: the vendor ran every plate and VIN string in the queue against six states Friday night. I had them turn on look-alike characters and swapped neighbors for plates, and one character of slack on VINs, so you will see more returns than cars. TTL is the title date for the current owner, PLI is when the plate was issued, PRV PLT is the last plate that was on that vehicle. I can't get another batch before the load.

regional_hotlist: Friday 18:00 pull, entries since June. It is a message log, so a cancellation is its own line.

Permits are Peggy's register from Friday afternoon. Ledger is the cashier's; Thursday and Friday counter money is on the second tab because it hasn't been posted.

Load date is Monday 12/14. I will load whatever is in the folder at 6 pm Sunday.

Priya

Priya Rogers
Systems, Seabrook Harbor & Lakefront District
```

## VSL\_layout\_v3.2.pdf

[Open the file](inputs/VSL_layout_v3.2.pdf) · PDF, 4 KB

```
Vehicle Status Load (VSL) - host file layout v3.2
Systems, Seabrook Harbor & Lakefront District. Owner: P. Rogers. Last changed 08/14/2026.
Plain comma-separated text with one header row using the field names below, one row per vehicle record, sorted by LOT
then SPACE. File name VSL_yyyymmdd.csv using the load date. The load is all or nothing: one row with an unknown code,
a VIN that is not 17 characters, or a comma in REMARK rejects the file.
#
Field
Content
1
SEQ
1 to n, in file order
2
PLATE
Plate the vehicle is displaying, misreads corrected, no spaces or hyphens. If none is displayed or
the plate end was not seen, the plate on the registration for its VIN. Blank when REG_ST is
UNK.
3
ST
State of the plate, 2 letters. Blank when UNK.
4
PTYPE
PC, TK, TL or MC, as on the return (LIT). Blank when UNK.
5
VIN
17 characters, the vehicle's own. From the return that belongs to the vehicle, whether or not it
was captured. Blank if not established.
6
VYR
Model year, 4 digits. Blank if not established.
7
VMA
Make code as used on the returns
8
VCO
Color code, as seen on the vehicle
9
LOT
Lot where last seen, A B C D
10
SPACE
Space where last seen, e.g. B-07
11
LAST_SEEN
Local time, MM/DD/YYYY HH:MM, 24-hour
12
REG_ST
CUR EXP MIS NPD NOF UNK
13
REG_EXP
YYYYMMDD. Blank for MIS, NOF, UNK.
14
PERMIT_NO
e.g. S-20714. Blank if none.
15
PERMIT_ST
VAL LOT OVR EXP SUS NON. Blank when UNK.
16
DELQ_CT
Count of delinquent citations, 0 if none. Blank when UNK.
17
DELQ_BAL
Delinquent balance, whole dollars, no $ sign. Blank when UNK.
18
ACTION
CLR ENF BTE RWK PDN
19
BOOT_SEQ
1 to n for BTE records in boot order. Blank otherwise.
20
CAPS
All capture IDs for this vehicle, oldest first, separated by a vertical bar
21
REMARK
Up to 60 characters, no commas. Shows on the officer screen and prints at the foot of any notice
issued from the record.
The file is pushed to every handheld at the first sync after the host accepts it and replaces the table already there. Code
meanings are in the P&A Manual, Chapter 4.
```

## citation\_ledger\_2026.xlsx

[Open the file](inputs/citation_ledger_2026.xlsx) · Excel workbook, 19 KB

**Sheet: Ledger**

| Citation ledger 2026 - receivables view |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Posted through close of business 12/09/2026. Late fees post on the monthly run. |   |   |   |   |   |   |   |   |   |   |   |   |
| CITE NO | ISSUED | PLATE AS WRITTEN | ST | MAKE | COLOR | LOT | VIN LAST 6 | VIOLATION | FINE | LATE FEE | PAID TO DATE | STATUS |
| SH26-03308 | 2026-01-06 | 721NVC | LA | SUBA | GRN | D |   | OUTSIDE MARKED SPACE | 30 | 25 | 30 | PART |
| SH26-03313 | 2026-01-11 | FZN6227 | MS | HOND | BLU | A |   | EXPIRED REGISTRATION | 50 | 25 | 75 | PAID |
| SH26-03318 | 2026-01-12 | 710WYE | LA | NISS | SIL | D |   | OVER 72 HR | 60 | 25 | 30 | PART |
| SH26-03324 | 2026-01-14 | 112SXX | LA | CHEV | BLK | B |   | RAMP STAGING | 75 | 25 | 0 | OPEN |
| SH26-03327 | 2026-01-17 | 151FVX | LA | VOLK | SIL | A |   | OVER 72 HR | 60 | 25 | 0 | PLAN |
| SH26-03331 | 2026-01-18 | JHW7399 | MS | TOYT | WHI | B |   | WRONG LOT | 35 | 25 | 20 | PART |
| SH26-03333 | 2026-01-20 | Y172645 | LA | FORD | RED | A |   | OVER 72 HR | 60 | 25 | 85 | PAID |
| SH26-03339 | 2026-01-25 | 797TXG | LA | KIA | WHI | B |   | WRONG LOT | 35 | 25 | 0 | OPEN |
| SH26-03343 | 2026-01-29 | 552DSM | LA | NISS | RED | D |   | OVER 72 HR | 60 | 25 | 0 | OPEN |
| SH26-03347 | 2026-02-01 | 957NNN | LA | KIA | RED | C |   | RAMP STAGING | 75 | 25 | 100 | PAID |
| SH26-03349 | 2026-02-05 | 346SJP | LA | FORD | SIL | C |   | OUTSIDE MARKED SPACE | 30 | 25 | 55 | PAID |
| SH26-03355 | 2026-02-11 | 883GZP | LA | DODG | WHI | B |   | WRONG LOT | 35 | 25 | 0 | OPEN |
| SH26-03359 | 2026-02-11 | Y826761 | LA | TOYT | MAR | C |   | OUTSIDE MARKED SPACE | 30 | 25 | 0 | OPEN |
| SH26-03361 | 2026-02-14 | 721NVC | LA | SUBA | GRN | D |   | RAMP STAGING | 75 | 25 | 0 | OPEN |
| SH26-03367 | 2026-02-16 | 744SMJ | LA | KIA | MAR | B |   | EXPIRED REGISTRATION | 50 | 25 | 0 | OPEN |
| SH26-03371 | 2026-02-17 | 124TKN | LA | SUBA | SIL | B |   | OUTSIDE MARKED SPACE | 30 | 25 | 0 | OPEN |
| SH26-03376 | 2026-02-25 | 744SMJ | LA | KIA | MAR | B |   | RAMP STAGING | 75 | 25 | 0 | OPEN |
| SH26-03379 | 2026-02-27 | 256ZRY | LA | TOYT | WHI | C |   | RAMP STAGING | 75 | 25 | 0 | OPEN |
| SH26-03383 | 2026-03-01 | NVH5390 | MS | NISS | GRY | A |   | NO PERMIT | 45 | 25 | 0 | OPEN |
| SH26-03387 | 2026-03-05 | Z017278 | LA | FORD | RED | C |   | RAMP STAGING | 75 | 25 | 0 | OPEN |
| SH26-03389 | 2026-03-09 | 495NKD | LA | NISS | WHI | C |   | WRONG LOT | 35 | 25 | 0 | OPEN |
| SH26-03393 | 2026-03-10 | JHW7399 | MS | TOYT | WHI | B |   | OVER 72 HR | 60 | 25 | 0 | OPEN |
| SH26-03395 | 2026-03-14 | 246CMY | LA | MAZD | BLK | B |   | WRONG LOT | 35 | 25 | 0 | OPEN |
| SH26-03400 | 2026-03-15 | C059144 | LA | GMC | DBL | C |   | NO PERMIT | 45 | 25 | 0 | OPEN |
| SH26-03402 | 2026-03-19 | 471YFT | LA | KIA | WHI | C |   | WRONG LOT | 35 | 25 | 60 | PAID |
| SH26-03405 | 2026-03-19 | 179GYW | LA | CHEV | BLK | B | 608053 | NO PERMIT | 45 | 25 | 70 | PAID |
| SH26-03406 | 2026-03-24 | 184RGN | LA | HOND | BLU | D |   | OUTSIDE MARKED SPACE | 30 | 25 | 55 | PAID |
| SH26-03411 | 2026-03-26 | 123CWG | LA | CHEV | GRY | A |   | WRONG LOT | 35 | 0 | 0 | VOID |
| SH26-03416 | 2026-03-27 | 246CMY | LA | MAZD | BLK | A |   | WRONG LOT | 35 | 25 | 60 | PAID |
| SH26-03420 | 2026-03-28 | 864DJS | LA | FORD | GRY | A |   | EXPIRED REGISTRATION | 50 | 25 | 75 | PAID |
| SH26-03424 | 2026-03-29 | 416KKG | LA | HOND | WHI | B |   | EXPIRED REGISTRATION | 50 | 25 | 75 | PAID |
| SH26-03427 | 2026-03-30 | 476VNW | LA | DODG | GRN | C |   | OVER 72 HR | 60 | 25 | 0 | OPEN |
| SH26-03428 | 2026-03-30 | 124TKN | LA | SUBA | SIL | B |   | NO PERMIT | 45 | 25 | 70 | PAID |
| SH26-03432 | 2026-03-31 | RSK9156 | TX | HOND | WHI | D |   | WRONG LOT | 35 | 25 | 0 | OPEN |
| SH26-03436 | 2026-04-10 | 376LZZ | LA | HOND | MAR | B |   | EXPIRED REGISTRATION | 50 | 0 | 0 | VOID |
| SH26-03439 | 2026-04-10 | 471YFT | LA | KIA | WHI | A |   | RAMP STAGING | 75 | 25 | 100 | PAID |
| SH26-03440 | 2026-04-11 | 332VWK | LA | NISS | WHI | D |   | OUTSIDE MARKED SPACE | 30 | 25 | 55 | PAID |
| SH26-03443 | 2026-04-11 | 959HZK | LA | CHEV | GRY | B |   | NO PERMIT | 45 | 25 | 0 | OPEN |
| SH26-03449 | 2026-04-11 | 710WYE | LA | NISS | SIL | A |   | WRONG LOT | 35 | 25 | 60 | PAID |
| SH26-03453 | 2026-04-12 | 568HCD | LA | TOYT | WHI | A |   | WRONG LOT | 35 | 25 | 0 | OPEN |
| SH26-03458 | 2026-04-18 | Y369812 | LA | GMC | WHI | A |   | NO PERMIT | 45 | 25 | 0 | OPEN |
| SH26-03460 | 2026-04-18 | 469LPP | LA | KIA | GRY | A |   | RAMP STAGING | 75 | 25 | 100 | PAID |
| SH26-03462 | 2026-04-29 | 987SDL | LA | DODG | SIL | C |   | EXPIRED REGISTRATION | 50 | 25 | 75 | PAID |
| SH26-03466 | 2026-04-29 | 112SXX | LA | CHEV | BLK | A |   | NO PERMIT | 45 | 25 | 0 | OPEN |
| SH26-03470 | 2026-04-30 | 988FZS | LA | HOND | BLU | D |   | OUTSIDE MARKED SPACE | 30 | 25 | 0 | OPEN |
| SH26-03474 | 2026-04-30 | 471YFT | LA | KIA | WHI | A |   | EXPIRED REGISTRATION | 50 | 25 | 0 | OPEN |
| SH26-03476 | 2026-04-30 | 250TLM | LA | FORD | BLK | C |   | OVER 72 HR | 60 | 25 | 0 | PLAN |
| SH26-03480 | 2026-05-01 | 320MZB | LA | HOND | BLU | D |   | NO PERMIT | 45 | 25 | 70 | PAID |
| SH26-03481 | 2026-05-02 | 825NFT | LA | VOLK | BLU | B | 549608 | OUTSIDE MARKED SPACE | 30 | 25 | 0 | OPEN |
| SH26-03482 | 2026-05-02 | 885ZFH | LA | CHEV | GRY | A |   | OUTSIDE MARKED SPACE | 30 | 25 | 0 | OPEN |
| SH26-03487 | 2026-05-02 | 289THC | LA | FORD | BLU | B |   | WRONG LOT | 35 | 25 | 60 | PAID |
| SH26-03492 | 2026-05-07 | 239VCL | LA | HOND | BLU | A |   | OVER 72 HR | 60 | 25 | 0 | OPEN |
| SH26-03496 | 2026-05-11 | 279BWZ | LA | HOND | DBL | B |   | OVER 72 HR | 60 | 25 | 0 | OPEN |
| SH26-03502 | 2026-05-13 | Z017278 | LA | FORD | RED | C |   | WRONG LOT | 35 | 25 | 0 | OPEN |
| SH26-03506 | 2026-05-15 | Y830801 | LA | TOYT | WHI | D |   | OVER 72 HR | 60 | 25 | 0 | OPEN |
| SH26-03508 | 2026-05-20 | JHW7399 | MS | TOYT | WHI | B |   | RAMP STAGING | 75 | 25 | 0 | OPEN |
| SH26-03510 | 2026-05-24 | 893BCX | LA | JEEP | GRY | C |   | RAMP STAGING | 75 | 25 | 0 | OPEN |

… (135 more rows in the original file)

**Sheet: Counter receipts 12-10\_12-11**

| RECEIPT | DATE | CITE NO | AMOUNT | TENDER | POSTED? |
|---|---|---|---|---|---|
| R-8841 | 2026-12-10 | SH26-03510 | 100 | CHECK | N |
| R-8842 | 2026-12-10 | SH26-03343 | 85 | CASH | N |
| R-8843 | 2026-12-10 | SH26-03506 | 85 | CARD | N |
| R-8844 | 2026-12-10 | SH26-03580 | 75 | CASH | N |
| R-8845 | 2026-12-10 | SH26-03427 | 85 | CASH | N |
| R-8846 | 2026-12-11 | SH26-03511 | 100 | CASH | N |
| R-8847 | 2026-12-11 | SH26-03624 | 50 | CHECK | N |
| R-8848 | 2026-12-11 | SH26-03595 | 100 | CARD | N |
| R-8849 | 2026-12-11 | SH26-03758 | 85 | CARD | N |
| R-8850 | 2026-12-11 | SH26-03824 | 25 | CARD | N |
| R-8851 | 2026-12-11 | SH26-03838 | 100 | CHECK | N |

**Sheet: Payment plans**

| PLAN | STANDING | PLATE | ST | CITES ON PLAN | NOTE |
|---|---|---|---|---|---|
| PP-118 | DEFAULTED | JHR4062 | MS | SH26-03512, SH26-03568, SH26-03684 | missed 10/30 and 11/30 installments |
| PP-119 | CURRENT | 250TLM | LA | SH26-03476, SH26-03531, SH26-03616, SH26-03743 | autopay, next 12/28 |
| PP-120 | CURRENT | 790RYV | LA | SH26-03882 |   |
| PP-121 | CURRENT | HHN9570 | MS | SH26-03774 |   |
| PP-122 | DEFAULTED | 327LBA | LA | SH26-03897 | no installments received |
| PP-123 | CURRENT | 932RSR | LA | SH26-03558 | next 12/15 |
| PP-124 | CURRENT | 151FVX | LA | SH26-03327 |   |

## hh\_queue\_unsent\_1210-1211.csv

[Open the file](inputs/hh_queue_unsent_1210-1211.csv) · CSV table, 19 KB

| CAP\_ID | UNIT | OFFICER | CAP\_TS\_UTC | LOT | SPACE | MODE | LPR\_CONF | PLATE | ST | PTYPE | VIN | VMA | VCO | PHOTO\_A | PHOTO\_B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 02-2208 | HH-02 | GREEN Z | 2026-12-10T23:08:20Z | A | A-02 | LPR | 89 | 809XTG | LA | PC |   | TOYT | GRY | 02-2208A |   |
| 02-2209 | HH-02 | GREEN Z | 2026-12-10T23:13:09Z | A | A-04 | LPR | 94 | 885ZFH | LA | PC |   | CHEV | GRY | 02-2209A |   |
| 02-2210 | HH-02 | GREEN Z | 2026-12-10T23:15:25Z | A | A-06 | LPR | 99 | 977BVT | LA | PC |   | HOND | GRY | 02-2210A |   |
| 02-2212 | HH-02 | GREEN Z | 2026-12-10T23:17:41Z | A | A-07 | LPR | 95 | Y642200 | LA | PC |   | FORD | WHI | 02-2212A |   |
| 02-2213 | HH-02 | GREEN Z | 2026-12-10T23:21:03Z | A | A-18 | LPR | 86 | C790645 | LA | PC |   | FORD | BLU | 02-2213A |   |
| 02-2214 | HH-02 | GREEN Z | 2026-12-10T23:26:04Z | A | A-21 | LPR | 91 | 883GKM | LA | PC |   | FORD | WHI | 02-2214A |   |
| 02-2216 | HH-02 | GREEN Z | 2026-12-10T23:28:52Z | A | A-29 | LPR | 95 | 463DRN | LA | PC |   | TOYT | WHI | 02-2216A |   |
| 02-2217 | HH-02 | GREEN Z | 2026-12-10T23:31:34Z | A | A-40 | KEYED |   | 513PKD | LA | PC |   | HYUN | SIL |   |   |
| 02-2218 | HH-02 | GREEN Z | 2026-12-10T23:32:06Z | A | A-42 | LPR | 91 | 716HRT | LA | PC |   | NISS | GRY | 02-2218A |   |
| 02-2220 | HH-02 | GREEN Z | 2026-12-10T23:37:23Z | A | A-48 | LPR | 93 | JHR4062 | MS | PC |   | JEEP | BLU | 02-2220A |   |
| 02-2221 | HH-02 | GREEN Z | 2026-12-10T23:39:37Z | A | A-51 | LPR | 89 | ACG1955 | MS | PC |   | CHEV | TAN | 02-2221A |   |
| 02-2222 | HH-02 | GREEN Z | 2026-12-10T23:44:03Z | A | A-64 | LPR | 97 | 413NNM | LA | PC |   | FORD | BLU | 02-2222A |   |
| 02-2223 | HH-02 | GREEN Z | 2026-12-10T23:47:58Z | A | A-67 | LPR | 99 | C160582 | LA | TK |   | CHEV | SIL | 02-2223A |   |
| 02-2224 | HH-02 | GREEN Z | 2026-12-10T23:49:32Z | B | B-02 | LPR | 92 | 903JBX | LA | PC |   | DODG | BLK | 02-2224A |   |
| 02-2225 | HH-02 | GREEN Z | 2026-12-10T23:52:13Z | B | B-08 | LPR | 83 | 471DKO | LA | PC |   | NISS | BLK | 02-2225A |   |
| 02-2226 | HH-02 | GREEN Z | 2026-12-10T23:55:02Z | B | B-09 | LPR | 93 | 904KMS | LA | PC |   | HOND | BLU | 02-2226A |   |
| 02-2227 | HH-02 | GREEN Z | 2026-12-10T23:58:05Z | B | B-22 | KEYED |   | CWS9203 | TX | TK |   | FORD | WHI | 02-2227A |   |
| 02-2228 | HH-02 | GREEN Z | 2026-12-11T00:02:27Z | B | B-34 | LPR | 90 | 410SSZ | LA | PC |   | VOLK | RED | 02-2228A |   |
| 02-2229 | HH-02 | GREEN Z | 2026-12-11T00:04:26Z | B | B-56 | LPR | 99 | JKS0304 | GA | PC | 2GNAXKEV9K6282872 | CHEV | BLU | 02-2229A | 02-2229B |
| 02-2230 | HH-02 | GREEN Z | 2026-12-11T00:06:04Z | C | C-03 | LPR | 94 | L620277 | LA | TL |   | EZLO | GRY | 02-2230A |   |
| 02-2231 | HH-02 | GREEN Z | 2026-12-11T00:09:15Z | C | C-05 | LPR | 95 | 449LFH | LA | PC | 2C3CDXBG5JH112967 | DODG | DBL | 02-2231A | 02-2231B |
| 02-2232 | HH-02 | GREEN Z | 2026-12-11T00:11:05Z | C | C-10 | LPR | 58 | 582KRD | LA | PC |   | TOYT | SIL | 02-2232A |   |
| 02-2233 | HH-02 | GREEN Z | 2026-12-11T00:14:35Z | C | C-13 | LPR | 88 | C402817 | LA | PC |   | TOYT | BLK | 02-2233A |   |
| 02-2234 | HH-02 | GREEN Z | 2026-12-11T00:17:27Z | C | C-19 | KEYED |   | 247FXV | LA | PC | 1GNSKBKC0JR112525 | CHEV | SIL |   | 02-2234B |
| 02-2235 | HH-02 | GREEN Z | 2026-12-11T00:20:03Z | C | C-26 | LPR | 90 | 158XGW | LA | PC |   | KIA | MAR | 02-2235A |   |
| 02-2236 | HH-02 | GREEN Z | 2026-12-11T00:23:52Z | C | C-29 | LPR | 95 | FRE5039 | TX | PC |   | JEEP | WHI | 02-2236A |   |
| 02-2237 | HH-02 | GREEN Z | 2026-12-11T00:26:36Z | C | C-40 | LPR | 91 | Z017278 | LA | PC |   | FORD | RED | 02-2237A |   |
| 02-2238 | HH-02 | GREEN Z | 2026-12-11T00:29:07Z | C | C-41 | LPR | 86 | C720071 | LA | TK |   | FORD | WHI | 02-2238A |   |
| 02-2239 | HH-02 | GREEN Z | 2026-12-11T00:32:14Z | D | D-19 | LPR | 64 | Y856398 | LA | PC |   | FORD | WHI | 02-2239A |   |
| 02-2240 | HH-02 | GREEN Z | 2026-12-11T03:08:40Z | A | A-17 | LPR | 98 | 450KWP | LA | PC |   | SUBA | RED | 02-2240A |   |
| 02-2241 | HH-02 | GREEN Z | 2026-12-11T03:15:40Z | A | A-27 | LPR | 98 | 103FND | LA | PC |   | TOYT | SIL | 02-2241A |   |
| 02-2242 | HH-02 | GREEN Z | 2026-12-11T03:21:37Z | A | A-39 | KEYED |   | 649EDP | LA | PC |   | KIA | SIL |   |   |
| 02-2244 | HH-02 | GREEN Z | 2026-12-11T03:27:03Z | A | A-62 | LPR | 91 | 679XGY | LA | PC |   | HOND | BLK | 02-2244A |   |
| 02-2245 | HH-02 | GREEN Z | 2026-12-11T03:32:36Z | A | A-63 | LPR | 38 | 417HND | LA | PC |   | TOYT | WHI | 02-2245A |   |
| 02-2247 | HH-02 | GREEN Z | 2026-12-11T03:38:37Z | A | A-68 | LPR | 91 | 793JTG | LA | PC |   | NISS | GRY | 02-2247A |   |
| 02-2248 | HH-02 | GREEN Z | 2026-12-11T03:45:25Z | B | B-05 | LPR | 87 | ENB0886 | TX | PC |   | FORD | SIL | 02-2248A |   |
| 02-2249 | HH-02 | GREEN Z | 2026-12-11T03:49:03Z | B | B-17 | LPR | 92 | 142LBB | LA | PC |   | CHEV | WHI | 02-2249A |   |
| 02-2250 | HH-02 | GREEN Z | 2026-12-11T03:55:14Z | B | B-39 | LPR | 88 | 410SSZ | LA | PC |   | VOLK | RED | 02-2250A |   |
| 02-2252 | HH-02 | GREEN Z | 2026-12-11T04:03:02Z | B | B-61 | LPR | 93 | 877FYD | LA | PC |   | KIA | BLK | 02-2252A |   |
| 02-2253 | HH-02 | GREEN Z | 2026-12-11T04:09:35Z | C | C-30 | LPR | 96 | 987SDL | LA | PC |   | DODG | SIL | 02-2253A |   |
| 02-2254 | HH-02 | GREEN Z | 2026-12-11T23:11:54Z | A | A-08 | LPR | 74 | 26ZRCF | LA | PC |   | CHEV | WHI | 02-2254A |   |
| 02-2255 | HH-02 | GREEN Z | 2026-12-11T23:15:08Z | A | A-10 | LPR | 92 | C407141 | LA | TK |   | TOYT | RED | 02-2255A |   |
| 02-2256 | HH-02 | GREEN Z | 2026-12-11T23:21:18Z | A | A-11 | LPR | 88 | 649EDP | LA | PC |   | KIA | SIL | 02-2256A |   |
| 02-2257 | HH-02 | GREEN Z | 2026-12-11T23:26:26Z | A | A-34 | LPR | 93 | 856GCB | LA | PC |   | SUBA | GRY | 02-2257A |   |
| 02-2259 | HH-02 | GREEN Z | 2026-12-11T23:31:09Z | A | A-46 | KEYED |   | 976VBW | LA | PC |   | MAZD | BLK |   |   |
| 02-2260 | HH-02 | GREEN Z | 2026-12-11T23:36:34Z | A | A-65 | LPR | 98 | 717VMR | LA | PC |   | TOYT | SIL | 02-2260A |   |
| 02-2262 | HH-02 | GREEN Z | 2026-12-11T23:42:07Z | B | B-18 | LPR | 96 | 922PST | LA | PC |   | CHEV | GRY | 02-2262A |   |
| 02-2263 | HH-02 | GREEN Z | 2026-12-11T23:47:36Z | B | B-41 | LPR | 73 | S47CLC | LA | PC |   | HOND | DBL | 02-2263A |   |
| 02-2264 | HH-02 | GREEN Z | 2026-12-11T23:53:19Z | B | B-42 | KEYED |   | C844317 | LA | PC | 3GCUKRECXHG212267 | CHEV | GRN |   | 02-2264B |
| 02-2265 | HH-02 | GREEN Z | 2026-12-12T00:00:35Z | B | B-50 | LPR | 93 | 326DCB | AR | PC |   | GMC | WHI | 02-2265A |   |
| 02-2267 | HH-02 | GREEN Z | 2026-12-12T00:05:52Z | B | B-53 | LPR | 67 | 5548TY | LA | PC |   | TOYT | GRN | 02-2267A |   |
| 02-2268 | HH-02 | GREEN Z | 2026-12-12T00:13:43Z | C | C-06 | LPR | 92 | 564JHV | LA | PC |   | CHEV | SIL | 02-2268A |   |
| 02-2269 | HH-02 | GREEN Z | 2026-12-12T00:19:11Z | C | C-32 | KEYED |   | 944WKT | LA | PC |   | HYUN | DBL |   |   |
| 02-2271 | HH-02 | GREEN Z | 2026-12-12T00:25:06Z | C | C-52 | LPR | 87 | 957NNN | LA | PC |   | KIA | RED | 02-2271A |   |
| 02-2272 | HH-02 | GREEN Z | 2026-12-12T00:30:37Z | D | D-15 | LPR | 95 | Y878339 | LA | TK |   | GMC | SIL | 02-2272A |   |
| 02-2273 | HH-02 | GREEN Z | 2026-12-12T00:36:36Z | D | D-38 | LPR | 94 | C495316 | LA | TK |   | FORD | GRY | 02-2273A |   |
| 02-2274 | HH-02 | GREEN Z | 2026-12-12T00:43:40Z | D | D-41 | LPR | 86 | 995LBT | LA | PC |   | VOLK | GRY | 02-2274A |   |
| 02-2275 | HH-02 | GREEN Z | 2026-12-12T00:50:12Z | D | D-44 | LPR | 88 | BJRC71 | FL | PC |   | JEEP | GRY | 02-2275A |   |
| 03-1462 | HH-03 | WEBER A | 2026-12-10T12:13:23Z | A | A-01 | KEYED |   | Y642200 | LA | TK | 1FTEW1EP5GF466530 | FORD | WHI | 03-1462A | 03-1462B |

… (124 more rows and more columns in the original file)

## permit\_register\_121126.xlsx

[Open the file](inputs/permit_register_121126.xlsx) · Excel workbook, 17 KB

**Sheet: Permits**

| SHLD Permit Register - active and recently lapsed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Permit desk (P. Castillo)   printed 12/11/2026 15:40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PERMIT NO | TYPE | ACCOUNT | SLIP | VEH 1 PLATE | ST | MAKE | COLOR | VEH 2 PLATE | ST | MAKE | COLOR | EXPIRES | STATUS | DESK NOTE |
| E-20613 | STAFF | SHLD employee 337 |   | Z308198 | LA | GMC | SIL |   |   |   |   | 2027-06-30 | ACTIVE |   |
| S-20614 | SLIP | M/V Rigolets Runner | F-40 | 142LBB | LA | CHEV | WHI |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20618 | SLIP | S/V Breakwater | H-17 | ENB0886 | TX | FORD | SIL |   |   |   |   | 2027-06-30 | ACTIVE |   |
| Y-20620 | YARD | Delery Marine Canvas |   | C287834 | LA | FORD | SIL | Z929892 | LA | CHEV | GRY | 2027-06-30 | ACTIVE |   |
| E-20623 | STAFF | SHLD employee 230 |   | 485SXY | LA | TOYT | BLU |   |   |   |   | 2026-04-13 | ACTIVE |   |
| L-20627 | LAUNCH | Launch acct 3479 |   | 449LFH | LA | DODG | DBL |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20631 | SLIP | S/V Tide Over | G-42 | 995LBT | LA | VOLK | SIL |   |   |   |   | 2026-12-31 | ACTIVE |   |
| L-20633 | LAUNCH | Launch acct 3841 |   | EHW9075 | TX | FORD | WHI |   |   |   |   | 2026-12-31 | ACTIVE |   |
| Y-20635 | YARD | Bayou Marine Electric |   | C136339 | LA | TOYT | RED |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20640 | SLIP | M/V Half Hitch | E-05 | 177AEP | LA | SUBA | TAN |   |   |   |   | 2027-06-30 | ACTIVE |   |
| E-20643 | STAFF | SHLD employee 267 |   | 627GNC | LA | JEEP | RED | 715XFB | LA | CHEV | SIL | 2027-06-30 | ACTIVE |   |
| S-20646 | SLIP | M/V Low Country | H-04 | 976VBW | LA | MAZD | BLK |   |   |   |   | 2026-12-31 | ACTIVE |   |
| Y-20648 | YARD | Causeway Diesel Service |   | Y533028 | LA | TOYT | GRY |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20650 | SLIP | S/V Redfish Blues | G-35 | 568HCD | LA | TOYT | WHI |   |   |   |   | 2026-10-29 | ACTIVE |   |
| L-20653 | LAUNCH | Launch acct 3556 |   | Z017278 | LA | FORD | RED |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20657 | SLIP | M/V Liquid Asset | E-42 | 906FLK | LA | NISS | DBL |   |   |   |   | 2027-09-30 | ACTIVE |   |
| S-20660 | SLIP | M/V Marguerite | E-02 | C79O645 | LA | FORD | BLU | 883GKM | LA | FORD | WHI | 2027-09-30 | ACTIVE |   |
| S-20663 | SLIP | S/V Seaduction | F-10 | 645PFN | LA | HYUN | WHI | 259FGW | LA | NISS | GRN | 2026-12-31 | ACTIVE |   |
| S-20667 | SLIP | M/V C-Note | H-37 | 274NNG | LA | HOND | BLK |   |   |   |   | 2027-03-31 | ACTIVE |   |
| S-20668 | SLIP | M/V Fair Lead | H-25 | 749LFL | LA | NISS | GRY |   |   |   |   | 2027-03-31 | ACTIVE |   |
| Y-20672 | YARD | Orleans Hull &amp; Keel |   | BJRC71 | FL | JEEP | GRY |   |   |   |   | 2026-07-15 | ACTIVE |   |
| S-20675 | SLIP | S/V Laissez Faire | F-14 | CWS9203 | TX | FORD | WHI |   |   |   |   | 2027-06-30 | ACTIVE |   |
| S-20677 | SLIP | M/V Knot Today | E-13 | 686NCJ | LA | KIA | BLU | Z778805 | LA | FORD | WHI | 2027-03-31 | ACTIVE |   |
| S-20680 | SLIP | M/V Aweigh | H-13 | 977BVT | LA | HOND | GRY |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20684 | SLIP | S/V Blue Crab | F-15 | 649EDP | LA | KIA | SIL |   |   |   |   | 2027-09-30 | ACTIVE |   |
| S-20686 | SLIP | M/V Windfall | H-20 | 505KVC | LA | TOYT | DBL |   |   |   |   | 2027-09-30 | ACTIVE |   |
| Y-20691 | YARD | Bayou Marine Electric |   | C495316 | LA | FORD | GRY |   |   |   |   | 2026-12-31 | SUSPENDED | acct past due |
| S-20694 | SLIP | M/V Miss Odile | E-05 | 349XHJ | LA | HYUN | SIL | Z898056 | LA | GMC | WHI | 2027-06-30 | ACTIVE |   |
| Y-20697 | YARD | Lakeshore Dive &amp; Salvage |   | 396BWA | LA | KIA | BLU | 340AXJ | LA | TOYT | BLU | 2027-06-30 | ACTIVE |   |
| S-20698 | SLIP | M/V Jib Talk | H-07 | 867SLA | LA | VOLK | WHI |   |   |   |   | 2027-03-31 | ACTIVE |   |
| S-20701 | SLIP | S/V Happy Hooker | G-15 | 636DSZ | LA | JEEP | WHI | 304YAJ | LA | HYUN | BLU | 2027-03-31 | ACTIVE |   |
| Y-20706 | YARD | Lakeshore Dive &amp; Salvage |   | 628LFF | LA | MAZD | BLU | 845NKN | LA | NISS | MAR | 2027-06-30 | ACTIVE |   |
| E-20709 | STAFF | SHLD employee 251 |   | 944WKT | LA | HYUN | DBL |   |   |   |   | 2027-06-30 | ACTIVE |   |
| S-20712 | SLIP | S/V Wake Zone | H-48 | 979NHB | LA | VOLK | WHI |   |   |   |   | 2027-06-30 | ACTIVE |   |
| S-20715 | SLIP | M/V Marlin Monroe | H-34 | 685GTW | LA | DODG | WHI |   |   |   |   | 2027-09-30 | ACTIVE |   |
| L-20718 | LAUNCH | Launch acct 3314 |   | 307ERW | LA | TOYT | GRY |   |   |   |   | 2026-12-31 | ACTIVE |   |
| E-20720 | STAFF | SHLD employee 287 |   | 526JPE | LA | DODG | WHI |   |   |   |   | 2027-06-30 | ACTIVE |   |
| E-20722 | STAFF | SHLD employee 273 |   | C097331 | LA | NISS | BLK | 212WBE | LA | JEEP | MAR | 2027-06-30 | ACTIVE |   |
| S-20725 | SLIP | S/V Gulf Breeze | F-48 | 856GCB | LA | SUBA | GRY | 231PEH | LA | KIA | RED | 2027-06-30 | ACTIVE |   |
| S-20730 | SLIP | S/V Bon Temps | E-18 | 587RGT | LA | TOYT | RED |   |   |   |   | 2027-06-30 | ACTIVE |   |
| L-20733 | LAUNCH | Launch acct 3087 |   | Z031747 | LA | NISS | RED |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20736 | SLIP | M/V Tchefuncte Lady | F-15 | RJR5570 | MS | HOND | BLU |   |   |   |   | 2026-12-31 | ACTIVE |   |
| Y-20737 | YARD | Causeway Diesel Service |   | C660192 | LA | CHEV | WHI |   |   |   |   | 2026-12-31 | ACTIVE |   |
| Y-20740 | YARD | Delery Marine Canvas |   | 551HRL | LA | JEEP | BLK |   |   |   |   | 2026-12-31 | ACTIVE |   |
| L-20744 | LAUNCH | Launch acct 3029 |   | 876TYT | LA | SUBA | BLK |   |   |   |   | 2026-09-08 | ACTIVE |   |
| E-20748 | STAFF | SHLD employee 294 |   | 650MWX | LA | FORD | WHI |   |   |   |   | 2027-06-30 | ACTIVE |   |
| S-20751 | SLIP | S/V Northshore Girl | H-37 | 227MNL | LA | TOYT | GRY |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20752 | SLIP | M/V Tranquility | H-44 | 280WMJ | LA | VOLK | RED | 379GPZ | LA | MAZD | GRN | 2027-09-30 | ACTIVE |   |
| S-20757 | SLIP | S/V King Tide | G-30 | 367DMV | LA | TOYT | BLK |   |   |   |   | 2027-06-30 | ACTIVE |   |
| E-20758 | STAFF | SHLD employee 220 |   | C251496 | LA | CHEV | GRY | 450NHF | LA | HOND | SIL | 2027-06-30 | ACTIVE |   |
| S-20762 | SLIP | S/V Sans Souci | E-24 | JKS0304 | GA | CHEV | BLU |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20764 | SLIP | M/V Blue Crab | E-44 | 311VBN | LA | DODG | BLK |   |   |   |   | 2026-12-31 | ACTIVE |   |
| S-20767 | SLIP | S/V Good Catch | H-03 | Y385359 | LA | NISS | RED |   |   |   |   | 2027-09-30 | ACTIVE |   |
| L-20770 | LAUNCH | Launch acct 3641 |   | 353XKA | LA | FORD | MAR |   |   |   |   | 2026-12-31 | ACTIVE |   |
| L-20773 | LAUNCH | Launch acct 3590 |   | KSN2736 | MS | JEEP | GRN |   |   |   |   | 2026-12-31 | SUSPENDED | acct past due |
| S-20777 | SLIP | M/V Happy Hooker | G-15 | Y071938 | LA | FORD | WHI |   |   |   |   | 2027-03-31 | ACTIVE |   |
| S-20780 | SLIP | S/V Pelican Brief | G-19 | Y642200 | LA | FORD | WHI | 707LEP | LA | VOLK | RED | 2026-12-31 | ACTIVE |   |

… (98 more rows in the original file)

## photo\_contact\_sheets\_1210-1211.pdf

[Open the file](inputs/photo_contact_sheets_1210-1211.pdf) · PDF, 2.5 MB

```
--- page 1 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 1 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
02-2208A
A-02  12/10 23:08Z
02-2209A
A-04  12/10 23:13Z
02-2210A
A-06  12/10 23:15Z
02-2212A
A-07  12/10 23:17Z
02-2213A
A-18  12/10 23:21Z
02-2214A
A-21  12/10 23:26Z
02-2216A
A-29  12/10 23:28Z
02-2218A
A-42  12/10 23:32Z
02-2220A
A-48  12/10 23:37Z
02-2221A
A-51  12/10 23:39Z
02-2222A
A-64  12/10 23:44Z
02-2223A
A-67  12/10 23:47Z
02-2224A
B-02  12/10 23:49Z
02-2225A
B-08  12/10 23:52Z
02-2226A
B-09  12/10 23:55Z

--- page 2 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 2 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
02-2227A
B-22  12/10 23:58Z
02-2228A
B-34  12/11 00:02Z
02-2229A
B-56  12/11 00:04Z
02-2229B
B-56  12/11 00:04Z
02-2230A
C-03  12/11 00:06Z
02-2231A
C-05  12/11 00:09Z
02-2231B
C-05  12/11 00:09Z
02-2232A
C-10  12/11 00:11Z
02-2233A
C-13  12/11 00:14Z
02-2234B
C-19  12/11 00:17Z
02-2235A
C-26  12/11 00:20Z
02-2236A
C-29  12/11 00:23Z
02-2237A
C-40  12/11 00:26Z
02-2238A
C-41  12/11 00:29Z
02-2239A
D-19  12/11 00:32Z

--- page 3 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 3 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
02-2240A
A-17  12/11 03:08Z
02-2241A
A-27  12/11 03:15Z
02-2244A
A-62  12/11 03:27Z
02-2245A
A-63  12/11 03:32Z
02-2247A
A-68  12/11 03:38Z
02-2248A
B-05  12/11 03:45Z
02-2249A
B-17  12/11 03:49Z
02-2250A
B-39  12/11 03:55Z
02-2252A
B-61  12/11 04:03Z
02-2253A
C-30  12/11 04:09Z
02-2254A
A-08  12/11 23:11Z
02-2255A
A-10  12/11 23:15Z
02-2256A
A-11  12/11 23:21Z
02-2257A
A-34  12/11 23:26Z
02-2260A
A-65  12/11 23:36Z

--- page 4 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 4 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
02-2262A
B-18  12/11 23:42Z
02-2263A
B-41  12/11 23:47Z
02-2264B
B-42  12/11 23:53Z
02-2265A
B-50  12/12 00:00Z
02-2267A
B-53  12/12 00:05Z
02-2268A
C-06  12/12 00:13Z
02-2271A
C-52  12/12 00:25Z
02-2272A
D-15  12/12 00:30Z
02-2273A
D-38  12/12 00:36Z
02-2274A
D-41  12/12 00:43Z
02-2275A
D-44  12/12 00:50Z
03-1462A
A-01  12/10 12:13Z
03-1462B
A-01  12/10 12:13Z
03-1463B
A-03  12/10 12:19Z
03-1465A
A-08  12/10 12:22Z

--- page 5 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 5 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
03-1466A
A-10  12/10 12:30Z
03-1466B
A-10  12/10 12:30Z
03-1467A
A-13  12/10 12:34Z
03-1468A
A-19  12/10 12:42Z
03-1469A
A-22  12/10 12:50Z
03-1471A
A-46  12/10 13:02Z
03-1473A
A-47  12/10 13:09Z
03-1475A
A-68  12/10 13:15Z
03-1477A
A-71  12/10 13:22Z
03-1477B
A-71  12/10 13:22Z
03-1478A
B-15  12/10 13:27Z
03-1479A
B-16  12/10 13:32Z
03-1480A
B-23  12/10 13:38Z
03-1480B
B-23  12/10 13:38Z
03-1481A
B-55  12/10 13:41Z

--- page 6 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 6 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
03-1484A
A-05  12/10 17:10Z
03-1484B
A-05  12/10 17:10Z
03-1485A
A-06  12/10 17:16Z
03-1486A
A-25  12/10 17:19Z
03-1487A
A-36  12/10 17:24Z
03-1488A
A-43  12/10 17:27Z
03-1491A
A-50  12/10 17:36Z
03-1492A
A-60  12/10 17:42Z
03-1493A
B-01  12/10 17:46Z
03-1494A
B-07  12/10 17:49Z
03-1495A
B-12  12/10 17:51Z
03-1496A
B-14  12/10 17:58Z
03-1498A
B-20  12/10 18:03Z
03-1500A
B-26  12/10 18:09Z
03-1500B
B-26  12/10 18:09Z

--- page 7 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 7 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
03-1501A
B-30  12/10 18:13Z
03-1502A
B-35  12/10 18:19Z
03-1503A
B-37  12/10 18:23Z
03-1504A
B-38  12/10 18:26Z
03-1505A
B-51  12/10 18:32Z
03-1506A
B-58  12/10 18:36Z
03-1507A
B-62  12/10 18:39Z
03-1509A
B-63  12/10 18:45Z
03-1510A
A-24  12/11 12:08Z
03-1511A
A-29  12/11 12:11Z
03-1514A
A-34  12/11 12:19Z
03-1515A
A-35  12/11 12:24Z
03-1516A
A-42  12/11 12:30Z
03-1518A
A-58  12/11 12:36Z
03-1519A
A-61  12/11 12:40Z

--- page 8 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 8 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
03-1520A
A-66  12/11 12:45Z
03-1521A
A-72  12/11 12:51Z
03-1522A
B-13  12/11 12:57Z
03-1522B
B-13  12/11 12:57Z
03-1523A
B-20  12/11 13:04Z
03-1524A
B-36  12/11 13:08Z
03-1524B
B-36  12/11 13:08Z
03-1526A
B-40  12/11 13:11Z
03-1527A
B-48  12/11 13:18Z
03-1527B
B-48  12/11 13:18Z
03-1528A
B-49  12/11 13:23Z
03-1529A
B-52  12/11 13:26Z
03-1530A
B-54  12/11 13:31Z
03-1531A
B-57  12/11 13:35Z
03-1532A
B-62  12/11 13:41Z

--- page 9 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 9 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
03-1534A
A-16  12/11 17:09Z
03-1536A
A-31  12/11 17:17Z
03-1537A
A-44  12/11 17:22Z
03-1539A
A-48  12/11 17:30Z
03-1541A
A-50  12/11 17:35Z
03-1543A
A-62  12/11 17:46Z
03-1546A
B-32  12/11 18:06Z
03-1547A
B-33  12/11 18:10Z
03-1548A
B-39  12/11 18:18Z
03-1550A
B-47  12/11 18:22Z
05-3120A
C-09  12/10 12:14Z
05-3120B
C-09  12/10 12:14Z
05-3122B
C-23  12/10 12:22Z
05-3123A
C-28  12/10 12:25Z
05-3125A
C-29  12/10 12:30Z

--- page 10 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 10 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
05-3126A
C-30  12/10 12:34Z
05-3127A
C-36  12/10 12:38Z
05-3128A
C-43  12/10 12:44Z
05-3129A
C-49  12/10 12:51Z
05-3129B
C-49  12/10 12:51Z
05-3130A
D-05  12/10 12:55Z
05-3131A
D-09  12/10 13:01Z
05-3132A
D-17  12/10 13:08Z
05-3133A
D-39  12/10 13:14Z
05-3134A
D-42  12/10 13:18Z
05-3137A
C-22  12/10 17:19Z
05-3139A
C-23  12/10 17:25Z
05-3140A
C-26  12/10 17:30Z
05-3142A
C-32  12/10 17:36Z
05-3143A
C-41  12/10 17:40Z

--- page 11 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 11 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
05-3145A
C-46  12/10 17:48Z
05-3146A
D-02  12/10 17:53Z
05-3146B
D-02  12/10 17:53Z
05-3148A
D-10  12/10 17:58Z
05-3148B
D-10  12/10 17:58Z
05-3150A
D-15  12/10 18:05Z
05-3151A
D-25  12/10 18:12Z
05-3152A
D-27  12/10 18:15Z
05-3152B
D-27  12/10 18:15Z
05-3154A
D-35  12/10 18:27Z
05-3154B
D-35  12/10 18:27Z
05-3156A
D-41  12/10 18:34Z
05-3157A
C-10  12/11 12:11Z
05-3158A
C-34  12/11 12:19Z
05-3159A
C-43  12/11 12:26Z

--- page 12 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 12 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
05-3160A
D-10  12/11 12:30Z
05-3162A
D-12  12/11 12:38Z
05-3164A
D-22  12/11 12:48Z
05-3165A
D-27  12/11 12:56Z
05-3166A
D-28  12/11 13:00Z
05-3167A
D-36  12/11 13:08Z
05-3168A
D-38  12/11 13:14Z
05-3170A
D-42  12/11 13:21Z
05-3171A
C-09  12/11 17:09Z
05-3172A
C-14  12/11 17:14Z
05-3173A
C-21  12/11 17:18Z
05-3175A
C-36  12/11 17:25Z
05-3176A
C-37  12/11 17:31Z
05-3177A
C-42  12/11 17:36Z
05-3178A
C-50  12/11 17:41Z

--- page 13 of 13 ---
SEABROOK HARBOR & LAKEFRONT DISTRICT  -  HANDHELD PHOTO CONTACT SHEET
Sheet 13 of 13
Units HH-02, HH-03, HH-05   captures 12/10/2026 - 12/11/2026   times UTC
05-3180A
C-52  12/11 17:45Z
05-3181A
C-57  12/11 17:50Z
05-3183A
D-09  12/11 18:02Z
05-3184A
D-26  12/11 18:06Z
05-3185A
D-35  12/11 18:10Z
```

## reg\_returns\_batch\_20261211.txt

[Open the file](inputs/reg_returns_batch_20261211.txt) · text, 60 KB

```
*** BATCH REGISTRATION QUERY - RESPONSE FILE ***
REQUESTOR: SEABROOK HARBOR & LAKEFRONT DIST / PARKING & ACCESS   ORI-REF 0366-PK
RUN: 12/11/2026 19:12 CST   STATES: LA MS TX AR GA FL   PLATE VARIANTS: ON   VIN TOLERANCE: 1
FOR OFFICIAL USE. INFORMATION OBTAINED FROM STATE MOTOR VEHICLE RECORDS.
==============================================================================

QRY 0001  PLT/809XTG  REQ 02-2208  HITS 2
  RTN 0001.1  LA OMV  12/11/2026 19:12:09
   LIC/809XTG.LIS/LA.LIY/2027.LIT/PC.EXP/20270125.
   VIN/4T1BF1FKXGU518072.VYR/2016.VMA/TOYT.VMO/CAM.VST/4D.VCO/SIL.
   TTL/20230527.PLI/20230601.PRV PLT/NONE.
   RO/OID 6043208.  7670 ELYSIAN FIELDS AVE, SLIDELL LA 70461
  RTN 0001.2  AR DFA  12/11/2026 19:12:09
   LIC/809XTG.LIS/AR.LIY/2027.LIT/PC.EXP/20271216.
   VIN/5J6RW1H50KL127077.VYR/2019.VMA/HOND.VMO/CRV.VST/LL.VCO/GRY.
   TTL/20200506.PLI/20200509.PRV PLT/NONE.
   RO/OID 3640945.  796 VETERANS BLVD, LITTLE ROCK AR 72211

QRY 0002  PLT/885ZFH  REQ 02-2209  HITS 1
  RTN 0002.1  LA OMV  12/11/2026 19:12:11
   LIC/885ZFH.LIS/LA.LIY/2027.LIT/PC.EXP/20270503.
   VIN/1GNSKBKCXFR353976.VYR/2015.VMA/CHEV.VMO/TAH.VST/LL.VCO/GRY.
   TTL/20230828.PLI/20230828.PRV PLT/NONE.
   RO/OID 8793322.  7939 LAKE AVE, METAIRIE LA 70003

QRY 0003  PLT/977BVT  REQ 02-2210 03-1485  HITS 1
  RTN 0003.1  LA OMV  12/11/2026 19:12:13
   LIC/977BVT.LIS/LA.LIY/2028.LIT/PC.EXP/20280324.
   VIN/2HGFC2F52JH579328.VYR/2018.VMA/HOND.VMO/CIV.VST/4D.VCO/GRY.
   TTL/20181011.PLI/20181017.PRV PLT/NONE.
   RO/OID 2486230.  5047 ELYSIAN FIELDS AVE, METAIRIE LA 70006

QRY 0004  PLT/Y642200  REQ 02-2212 03-1462  HITS 1
  RTN 0004.1  LA OMV  12/11/2026 19:12:14
   LIC/Y642200.LIS/LA.LIY/2028.LIT/TK.EXP/20280219.
   VIN/1FTEW1EP5GF466530.VYR/2016.VMA/FORD.VMO/F15.VST/PK.VCO/WHI.
   TTL/20251128.PLI/20251205.PRV PLT/NONE.
   RO/OID 3624533.  7721 PINE ST, NEW ORLEANS LA 70128

QRY 0005  PLT/C790645  REQ 02-2213  HITS 1
  RTN 0005.1  LA OMV  12/11/2026 19:12:16
   LIC/C790645.LIS/LA.LIY/2028.LIT/TK.EXP/20280802.
   VIN/1FTEW1EP4JF269713.VYR/2018.VMA/FORD.VMO/F15.VST/PK.VCO/BLU.
   TTL/20250127.PLI/20250128.PRV PLT/NONE.
   RO/OID 2934935.  7921 FRANKLIN AVE, NEW ORLEANS LA 70128

QRY 0006  PLT/883GKM  REQ 02-2214  HITS 1
  RTN 0006.1  LA OMV  12/11/2026 19:12:18
   LIC/883GKM.LIS/LA.LIY/2028.LIT/PC.EXP/20280229.
   VIN/1FMCU9GD3JU291336.VYR/2018.VMA/FORD.VMO/ESC.VST/LL.VCO/WHI.
   TTL/20220810.PLI/20220814.PRV PLT/NONE.
   RO/OID 3340251.  2280 MAIN ST, METAIRIE LA 70002

QRY 0007  PLT/463DRN  REQ 02-2216 03-1511  HITS 2
  RTN 0007.1  LA OMV  12/11/2026 19:12:20
   LIC/463DRN.LIS/LA.LIY/2027.LIT/PC.EXP/20271020.
   VIN/5YFBURHE0GP109267.VYR/2016.VMA/TOYT.VMO/COR.VST/4D.VCO/WHI.
   TTL/20201004.PLI/20201010.PRV PLT/NONE.
   RO/OID 7419946.  5943 PINE ST, NEW ORLEANS LA 70124
  RTN 0007.2  AR DFA  12/11/2026 19:12:20
   LIC/463DRN.LIS/AR.LIY/2027.LIT/PC.EXP/20270905.
   VIN/4T1B11HKXKU651855.VYR/2019.VMA/TOYT.VMO/CAM.VST/4D.VCO/WHI.
   TTL/20191013.PLI/20191021.PRV PLT/NONE.
   RO/OID 9392517.  3688 LEE ST, LITTLE ROCK AR 72205

QRY 0008  PLT/513PKD  REQ 02-2217  HITS 1
  RTN 0008.1  LA OMV  12/11/2026 19:12:22
   LIC/513PKD.LIS/LA.LIY/2028.LIT/PC.EXP/20280411.
   VIN/5NPD84LF0JH578671.VYR/2018.VMA/HYUN.VMO/ELA.VST/4D.VCO/GRY.
   TTL/20210610.PLI/20210616.PRV PLT/NONE.
   RO/OID 4683769.  1162 HARBOR VIEW DR, NEW ORLEANS LA 70117

QRY 0009  PLT/716HRT  REQ 02-2218 03-1516 05-3148 05-3160  HITS 1
  RTN 0009.1  LA OMV  12/11/2026 19:12:23
   LIC/716HRT.LIS/LA.LIY/2027.LIT/PC.EXP/20270531.
   VIN/1N4BL4CV2KC204417.VYR/2019.VMA/NISS.VMO/ALT.VST/4D.VCO/GRY.
   TTL/20200208.PLI/20200208.PRV PLT/NONE.
   RO/OID 5301927.  6826 LEE ST, METAIRIE LA 70003

QRY 0010  PLT/JHR4062  REQ 02-2220 03-1539  HITS 1
  RTN 0010.1  MS DOR  12/11/2026 19:12:27
   LIC/JHR4062.LIS/MS.LIY/2028.LIT/PC.EXP/20280716.
   VIN/1C4RJFBG7HC448229.VYR/2017.VMA/JEEP.VMO/GRC.VST/LL.VCO/BLU.
   TTL/20200117.PLI/20200120.PRV PLT/NONE.
   RO/OID 5768849.  6805 CANAL BLVD, GULFPORT MS 39507

QRY 0011  PLT/ACG1955  REQ 02-2221  HITS 1
  RTN 0011.1  MS DOR  12/11/2026 19:12:29
   LIC/ACG1955.LIS/MS.LIY/2028.LIT/PC.EXP/20280609.
   VIN/2GNAXKEV6K6315502.VYR/2019.VMA/CHEV.VMO/EQU.VST/LL.VCO/TAN.
   TTL/20230925.PLI/20230928.PRV PLT/NONE.
   RO/OID 9520615.  6562 CANAL BLVD, PICAYUNE MS 39466

QRY 0012  PLT/413NNM  REQ 02-2222  HITS 2
  RTN 0012.1  LA OMV  12/11/2026 19:12:32
   LIC/413NNM.LIS/LA.LIY/2027.LIT/PC.EXP/20270819.
   VIN/1FMCU9GD9HU684025.VYR/2017.VMA/FORD.VMO/ESC.VST/LL.VCO/BLU.
   TTL/20240906.PLI/20240906.PRV PLT/NONE.
   RO/OID 3757655.  7667 OAK ST, CHALMETTE LA 70043
  RTN 0012.2  LA OMV  12/11/2026 19:12:32
   LIC/418NNM.LIS/LA.LIY/2028.LIT/PC.EXP/20280701.
   VIN/3VWDB7AJ8HM172231.VYR/2017.VMA/VOLK.VMO/JET.VST/4D.VCO/WHI.
   TTL/20230903.PLI/20230906.PRV PLT/NONE.
   RO/OID 6007396.  5624 LEE ST, METAIRIE LA 70002

QRY 0013  PLT/C160582  REQ 02-2223  HITS 1
  RTN 0013.1  LA OMV  12/11/2026 19:12:35
   LIC/C160582.LIS/LA.LIY/2028.LIT/TK.EXP/20280422.
   VIN/3GCUKREC8FG514573.VYR/2015.VMA/CHEV.VMO/SLV.VST/PK.VCO/SIL.
   TTL/20160811.PLI/20160813.PRV PLT/NONE.
   RO/OID 4313188.  2057 ELYSIAN FIELDS AVE, METAIRIE LA 70001

QRY 0014  PLT/903JBX  REQ 02-2224  HITS 1
  RTN 0014.1  LA OMV  12/11/2026 19:12:36
   LIC/903JBX.LIS/LA.LIY/2028.LIT/PC.EXP/20280126.
   VIN/5XYPG4A33HG239770.VYR/2017.VMA/KIA.VMO/SOR.VST/LL.VCO/RED.
   TTL/20200722.PLI/20200731.PRV PLT/NONE.
   RO/OID 4322992.  303 LAKE AVE, METAIRIE LA 70005

QRY 0015  PLT/471DKO  REQ 02-2225  HITS 2
  RTN 0015.1  LA OMV  12/11/2026 19:12:38
   LIC/471DKO.LIS/LA.LIY/2028.LIT/PC.EXP/20280415.
   VIN/4S4BSAFC7G3321094.VYR/2016.VMA/SUBA.VMO/OUT.VST/SW.VCO/BLK.
   TTL/20170107.PLI/20170112.PRV PLT/NONE.
   RO/OID 4321964.  3095 VETERANS BLVD, NEW ORLEANS LA 70119
  RTN 0015.2  LA OMV  12/11/2026 19:12:38
   LIC/471DKD.LIS/LA.LIY/2026.LIT/PC.EXP/20260831.
   VIN/5N1AT2MV5JC248270.VYR/2018.VMA/NISS.VMO/ROG.VST/LL.VCO/BLK.
   TTL/20250213.PLI/20250217.PRV PLT/NONE.
   RO/OID 4248039.  3135 PRESS DR, SLIDELL LA 70458

QRY 0016  PLT/904KMS  REQ 02-2226  HITS 1
  RTN 0016.1  LA OMV  12/11/2026 19:12:42
   LIC/904KMS.LIS/LA.LIY/2028.LIT/PC.EXP/20281130.
   VIN/1HGCR2F38GA139301.VYR/2016.VMA/HOND.VMO/ACC.VST/4D.VCO/BLU.
   TTL/20261119.PLI/20261119.PRV PLT/527DVL.
   RO/OID 6244259.  4819 ELYSIAN FIELDS AVE, NEW ORLEANS LA 70119

QRY 0017  PLT/CWS9203  REQ 02-2227  HITS 3
  RTN 0017.1  MS DOR  12/11/2026 19:12:45
   LIC/CWS9203.LIS/MS.LIY/2027.LIT/PC.EXP/20270906.
   VIN/4T1BF1FK0GU596442.VYR/2016.VMA/TOYT.VMO/CAM.VST/4D.VCO/DBL.
   TTL/20221221.PLI/20221229.PRV PLT/NONE.
   RO/OID 2437282.  5158 PRESS DR, PICAYUNE MS 39466
  RTN 0017.2  TX DMV  12/11/2026 19:12:45
   LIC/CWS9203.LIS/TX.LIY/2027.LIT/TK.EXP/20270219.
   VIN/1FTEW1EP5KF484244.VYR/2019.VMA/FORD.VMO/F15.VST/PK.VCO/WHI.
   TTL/20220510.PLI/20220512.PRV PLT/NONE.
   RO/OID 3863903.  5441 SPANISH FORT BLVD, HOUSTON TX 77018
  RTN 0017.3  GA DOR  12/11/2026 19:12:45
   LIC/CWS9203.LIS/GA.LIY/2028.LIT/PC.EXP/20280428.
   VIN/1N6AD0EV6HN381071.VYR/2017.VMA/NISS.VMO/FRO.VST/PK.VCO/WHI.
   TTL/20220123.PLI/20220123.PRV PLT/NONE.
   RO/OID 5170202.  4570 ELYSIAN FIELDS AVE, MARIETTA GA 30064

QRY 0018  PLT/410SSZ  REQ 02-2228 02-2250 03-1548  HITS 1
  RTN 0018.1  LA OMV  12/11/2026 19:12:48
   LIC/410SSZ.LIS/LA.LIY/2027.LIT/PC.EXP/20271005.
   VIN/3VWDB7AJ9JM210054.VYR/2018.VMA/VOLK.VMO/JET.VST/4D.VCO/RED.
   TTL/20180516.PLI/20180523.PRV PLT/NONE.
   RO/OID 5706932.  2463 COMMERCE ST, NEW ORLEANS LA 70122

QRY 0019  PLT/JKS0304  REQ 02-2229 03-1547  HITS 1
  RTN 0019.1  GA DOR  12/11/2026 19:12:50
   LIC/JKS0304.LIS/GA.LIY/2028.LIT/PC.EXP/20280301.
   VIN/2GNAXKEV9K6228872.VYR/2019.VMA/CHEV.VMO/EQU.VST/LL.VCO/BLU.
   TTL/20250708.PLI/20250710.PRV PLT/NONE.
   RO/OID 6843346.  4919 COMMERCE ST, MARIETTA GA 30064

QRY 0020  VIN/2GNAXKEV9K6282872  REQ 02-2229  HITS 1
  RTN 0020.1  GA DOR  12/11/2026 19:12:51
   LIC/JKS0304.LIS/GA.LIY/2028.LIT/PC.EXP/20280301.
   VIN/2GNAXKEV9K6228872.VYR/2019.VMA/CHEV.VMO/EQU.VST/LL.VCO/BLU.
   TTL/20250708.PLI/20250710.PRV PLT/NONE.
   RO/OID 6843346.  4919 COMMERCE ST, MARIETTA GA 30064

QRY 0021  PLT/L620277  REQ 02-2230  HITS 1
  RTN 0021.1  LA OMV  12/11/2026 19:12:55
   LIC/L620277.LIS/LA.LIY/2028.LIT/TL.EXP/20280428.
   VIN/1ZEADPSM5CA469226.VYR/2012.VMA/EZLO.VMO/BT.VST/TL.VCO/GRY.
   TTL/20200518.PLI/20200527.PRV PLT/NONE.
   RO/OID 2910275.  6483 LAKE AVE, CHALMETTE LA 70043

QRY 0022  PLT/449LFH  REQ 02-2231  HITS 2
  RTN 0022.1  LA OMV  12/11/2026 19:12:59
   LIC/449LFH.LIS/LA.LIY/2027.LIT/PC.EXP/20271018.
   VIN/2C3CDXBG5JH121967.VYR/2018.VMA/DODG.VMO/CHR.VST/4D.VCO/DBL.
   TTL/20250122.PLI/20250823.PRV PLT/766XLW.
   RO/OID 1576903.  6637 MUSIC ST, SLIDELL LA 70458
  RTN 0022.2  AR DFA  12/11/2026 19:12:59
   LIC/449LFH.LIS/AR.LIY/2026.LIT/PC.EXP/20260501.
   VIN/5XXGT4L36JG699847.VYR/2018.VMA/KIA.VMO/OPT.VST/4D.VCO/SIL.
   TTL/20241227.PLI/20250101.PRV PLT/NONE.
   RO/OID 2435257.  6663 DOWNMAN RD, LITTLE ROCK AR 72207

QRY 0023  VIN/2C3CDXBG5JH112967  REQ 02-2231  HITS 1
  RTN 0023.1  LA OMV  12/11/2026 19:13:03
   LIC/449LFH.LIS/LA.LIY/2027.LIT/PC.EXP/20271018.
   VIN/2C3CDXBG5JH121967.VYR/2018.VMA/DODG.VMO/CHR.VST/4D.VCO/DBL.
   TTL/20250122.PLI/20250823.PRV PLT/766XLW.
   RO/OID 1576903.  6637 MUSIC ST, SLIDELL LA 70458

QRY 0024  PLT/582KRD  REQ 02-2232  HITS 2
  RTN 0024.1  LA OMV  12/11/2026 19:13:07
   LIC/582KRD.LIS/LA.LIY/2027.LIT/PC.EXP/20271116.
   VIN/4T1B11HK2JU460252.VYR/2018.VMA/TOYT.VMO/CAM.VST/4D.VCO/SIL.
   TTL/20181205.PLI/20181208.PRV PLT/NONE.
   RO/OID 2548299.  6066 LAKE AVE, NEW ORLEANS LA 70126
  RTN 0024.2  LA OMV  12/11/2026 19:13:07
   LIC/532KRD.LIS/LA.LIY/2027.LIT/PC.EXP/20271218.
   VIN/4T1BF1FK6GU471543.VYR/2016.VMA/TOYT.VMO/CAM.VST/4D.VCO/SIL.
   TTL/20210419.PLI/20210426.PRV PLT/NONE.
   RO/OID 8336242.  1488 SPANISH FORT BLVD, CHALMETTE LA 70043

QRY 0025  PLT/C402817  REQ 02-2233  HITS 1
  RTN 0025.1  LA OMV  12/11/2026 19:13:11
   LIC/C402817.LIS/LA.LIY/2027.LIT/TK.EXP/20270713.
   VIN/5TFDY5F13HX140621.VYR/2017.VMA/TOYT.VMO/TUN.VST/PK.VCO/BLK.
   TTL/20180220.PLI/20180301.PRV PLT/NONE.
   RO/OID 4293585.  3474 LAKE AVE, CHALMETTE LA 70043

QRY 0026  PLT/247FXV  REQ 02-2234  HITS 2
  RTN 0026.1  LA OMV  12/11/2026 19:13:12
   LIC/247FXV.LIS/LA.LIY/2028.LIT/PC.EXP/20280307.
   VIN/1GNSKBKC0JR121525.VYR/2018.VMA/CHEV.VMO/TAH.VST/LL.VCO/SIL.
   TTL/20191106.PLI/20191113.PRV PLT/NONE.
   RO/OID 8549403.  1618 N 3RD ST, NEW ORLEANS LA 70115
  RTN 0026.2  AR DFA  12/11/2026 19:13:12
   LIC/247FXV.LIS/AR.LIY/2026.LIT/PC.EXP/20260908.
   VIN/5XYPG4A33GG306561.VYR/2016.VMA/KIA.VMO/SOR.VST/LL.VCO/GRN.
   TTL/20170909.PLI/20170910.PRV PLT/NONE.
   RO/OID 3130287.  3901 LAKE AVE, LITTLE ROCK AR 72205

QRY 0027  VIN/1GNSKBKC0JR112525  REQ 02-2234  HITS 1
  RTN 0027.1  LA OMV  12/11/2026 19:13:16
   LIC/247FXV.LIS/LA.LIY/2028.LIT/PC.EXP/20280307.
   VIN/1GNSKBKC0JR121525.VYR/2018.VMA/CHEV.VMO/TAH.VST/LL.VCO/SIL.
   TTL/20191106.PLI/20191113.PRV PLT/NONE.
   RO/OID 8549403.  1618 N 3RD ST, NEW ORLEANS LA 70115

QRY 0028  PLT/158XGW  REQ 02-2235 05-3140  HITS 0
   NO RECORD ON FILE - ALL STATES / ALL VARIANTS


QRY 0029  PLT/FRE5039  REQ 02-2236 05-3125  HITS 1
  RTN 0029.1  TX DMV  12/11/2026 19:13:21
   LIC/FRE5039.LIS/TX.LIY/2028.LIT/PC.EXP/20280610.
   VIN/1C4HJXDG5MW125045.VYR/2021.VMA/JEEP.VMO/WRG.VST/LL.VCO/WHI.
   TTL/20230506.PLI/20230515.PRV PLT/NONE.
   RO/OID 4611321.  4776 VETERANS BLVD, BEAUMONT TX 77705

QRY 0030  PLT/Z017278  REQ 02-2237  HITS 2
  RTN 0030.1  LA OMV  12/11/2026 19:13:23
   LIC/Z017278.LIS/LA.LIY/2027.LIT/TK.EXP/20270305.
   VIN/1FT7W2BT8ME570558.VYR/2021.VMA/FORD.VMO/F25.VST/PK.VCO/RED.
   TTL/20211211.PLI/20211220.PRV PLT/NONE.
   RO/OID 5938980.  6330 MAIN ST, METAIRIE LA 70002
  RTN 0030.2  LA OMV  12/11/2026 19:13:23
   LIC/Z017273.LIS/LA.LIY/2027.LIT/TK.EXP/20270824.
   VIN/1N6AD0EV3GN460972.VYR/2016.VMA/NISS.VMO/FRO.VST/PK.VCO/WHI.
   TTL/20200626.PLI/20200705.PRV PLT/NONE.
   RO/OID 5732661.  2925 COMMERCE ST, NEW ORLEANS LA 70117

QRY 0031  PLT/C720071  REQ 02-2238  HITS 1
  RTN 0031.1  LA OMV  12/11/2026 19:13:24
   LIC/C720071.LIS/LA.LIY/2027.LIT/TK.EXP/20271129.
   VIN/1FT7W2BT2HE408740.VYR/2017.VMA/FORD.VMO/F25.VST/PK.VCO/WHI.
   TTL/20201204.PLI/20201208.PRV PLT/NONE.
   RO/OID 5359987.  7342 LAKE AVE, SLIDELL LA 70458

QRY 0032  PLT/Y856398  REQ 02-2239  HITS 2
  RTN 0032.1  LA OMV  12/11/2026 19:13:26
   LIC/Y356398.LIS/LA.LIY/2027.LIT/TK.EXP/20270420.
   VIN/1FT7W2BTXGE520698.VYR/2016.VMA/FORD.VMO/F25.VST/PK.VCO/WHI.
   TTL/20180930.PLI/20181003.PRV PLT/NONE.
   RO/OID 2409564.  7167 LEE ST, METAIRIE LA 70002
  RTN 0032.2  LA OMV  12/11/2026 19:13:26
   LIC/Y356898.LIS/LA.LIY/2027.LIT/TK.EXP/20271127.
   VIN/1FT7W2BT4ME483000.VYR/2021.VMA/FORD.VMO/F25.VST/PK.VCO/GRY.
   TTL/20220821.PLI/20220822.PRV PLT/NONE.
   RO/OID 4106203.  2458 MUSIC ST, NEW ORLEANS LA 70117

QRY 0033  PLT/450KWP  REQ 02-2240  HITS 2
  RTN 0033.1  LA OMV  12/11/2026 19:13:30
   LIC/450KWP.LIS/LA.LIY/2027.LIT/PC.EXP/20270821.
   VIN/4S4BSAFC7H3146587.VYR/2017.VMA/SUBA.VMO/OUT.VST/SW.VCO/RED.
   TTL/20220101.PLI/20220103.PRV PLT/NONE.
   RO/OID 9164929.  2067 SPANISH FORT BLVD, CHALMETTE LA 70043
  RTN 0033.2  AR DFA  12/11/2026 19:13:30
   LIC/450KWP.LIS/AR.LIY/2026.LIT/PC.EXP/20260304.
   VIN/5N1AT2MV8GC297259.VYR/2016.VMA/NISS.VMO/ROG.VST/LL.VCO/MAR.
   TTL/20210706.PLI/20210707.PRV PLT/NONE.
   RO/OID 6691240.  7147 PINE ST, LITTLE ROCK AR 72205

QRY 0034  PLT/103FND  REQ 02-2241  HITS 1
  RTN 0034.1  LA OMV  12/11/2026 19:13:32
   LIC/103FND.LIS/LA.LIY/2027.LIT/PC.EXP/20270727.
   VIN/5YFBURHE1JP655857.VYR/2018.VMA/TOYT.VMO/COR.VST/4D.VCO/SIL.
   TTL/20181014.PLI/20181022.PRV PLT/NONE.
   RO/OID 7450065.  7824 DOWNMAN RD, NEW ORLEANS LA 70128

QRY 0035  PLT/649EDP  REQ 02-2242 02-2256 03-1486  HITS 1
  RTN 0035.1  LA OMV  12/11/2026 19:13:33
   LIC/649EDP.LIS/LA.LIY/2028.LIT/PC.EXP/20280327.
   VIN/5XYPG4A34JG510289.VYR/2018.VMA/KIA.VMO/SOR.VST/LL.VCO/SIL.
   TTL/20210301.PLI/20220416.PRV PLT/737HYK.
   RO/OID 1971657.  2338 N 3RD ST, SLIDELL LA 70461

QRY 0036  PLT/679XGY  REQ 02-2244 03-1543  HITS 1
  RTN 0036.1  LA OMV  12/11/2026 19:13:36
   LIC/679XGY.LIS/LA.LIY/2027.LIT/PC.EXP/20270629.
   VIN/1HGCR2F39FA506205.VYR/2015.VMA/HOND.VMO/ACC.VST/4D.VCO/BLK.
   TTL/20160616.PLI/20160618.PRV PLT/NONE.
   RO/OID 9639047.  5335 LEE ST, CHALMETTE LA 70043

QRY 0037  PLT/417HND  REQ 02-2245  HITS 1
  RTN 0037.1  LA OMV  12/11/2026 19:13:37
   LIC/417HND.LIS/LA.LIY/2028.LIT/PC.EXP/20280529.
   VIN/1C4HJXDG1KW283671.VYR/2019.VMA/JEEP.VMO/WRG.VST/LL.VCO/RED.
   TTL/20200615.PLI/20200621.PRV PLT/NONE.
   RO/OID 8024109.  7688 VETERANS BLVD, METAIRIE LA 70005

QRY 0038  PLT/793JTG  REQ 02-2247 03-1475  HITS 2
  RTN 0038.1  LA OMV  12/11/2026 19:13:38
   LIC/793JTG.LIS/LA.LIY/2027.LIT/PC.EXP/20271118.
   VIN/5N1AT2MV9JC125183.VYR/2018.VMA/NISS.VMO/ROG.VST/LL.VCO/GRY.
   TTL/20250612.PLI/20250619.PRV PLT/NONE.
   RO/OID 3118971.  2016 MUSIC ST, METAIRIE LA 70003
  RTN 0038.2  LA OMV  12/11/2026 19:13:38
   LIC/798JTG.LIS/LA.LIY/2027.LIT/PC.EXP/20270714.
   VIN/3GTU2NEC0JG397833.VYR/2018.VMA/GMC.VMO/SIE.VST/PK.VCO/BLK.
   TTL/20181025.PLI/20181101.PRV PLT/NONE.
   RO/OID 7485844.  3558 ELYSIAN FIELDS AVE, SLIDELL LA 70460

QRY 0039  PLT/ENB0886  REQ 02-2248 03-1545  HITS 3
  RTN 0039.1  MS DOR  12/11/2026 19:13:39
   LIC/ENB0886.LIS/MS.LIY/2028.LIT/PC.EXP/20280523.
   VIN/1FT7W2BT2FE421999.VYR/2015.VMA/FORD.VMO/F25.VST/PK.VCO/TAN.
   TTL/20161031.PLI/20161105.PRV PLT/NONE.
   RO/OID 4898813.  572 OAK ST, PICAYUNE MS 39466
  RTN 0039.2  TX DMV  12/11/2026 19:13:39
   LIC/ENB0886.LIS/TX.LIY/2026.LIT/PC.EXP/20260917.
   VIN/1FMCU9GD2JU600018.VYR/2018.VMA/FORD.VMO/ESC.VST/LL.VCO/SIL.
   TTL/20250825.PLI/20250826.PRV PLT/NONE.
   RO/OID 7940684.  5348 N 3RD ST, BEAUMONT TX 77706
  RTN 0039.3  GA DOR  12/11/2026 19:13:39
   LIC/ENB0886.LIS/GA.LIY/2026.LIT/PC.EXP/20260302.
   VIN/5XYPG4A34JG444827.VYR/2018.VMA/KIA.VMO/SOR.VST/LL.VCO/BLU.
   TTL/20220121.PLI/20220127.PRV PLT/NONE.
   RO/OID 8341609.  6653 HARBOR VIEW DR, MARIETTA GA 30062

QRY 0040  PLT/142LBB  REQ 02-2249  HITS 1
  RTN 0040.1  LA OMV  12/11/2026 19:13:41
   LIC/142LBB.LIS/LA.LIY/2026.LIT/PC.EXP/20261210.
   VIN/2GNAXKEV8K6131209.VYR/2019.VMA/CHEV.VMO/EQU.VST/LL.VCO/WHI.
   TTL/20220524.PLI/20220526.PRV PLT/NONE.
   RO/OID 7533244.  5390 PINE ST, METAIRIE LA 70006

QRY 0041  PLT/877FYD  REQ 02-2252 03-1478  HITS 3
  RTN 0041.1  LA OMV  12/11/2026 19:13:42
   LIC/877FYD.LIS/LA.LIY/2027.LIT/PC.EXP/20270320.
   VIN/5XXGT4L36HG537548.VYR/2017.VMA/KIA.VMO/OPT.VST/4D.VCO/BLK.
   TTL/20240511.PLI/20250926.PRV PLT/294AAX.
   RO/OID 1429035.  7644 ELYSIAN FIELDS AVE, SLIDELL LA 70458
  RTN 0041.2  AR DFA  12/11/2026 19:13:42
   LIC/877FYD.LIS/AR.LIY/2027.LIT/PC.EXP/20270116.
   VIN/1C4RJFBG8JC640328.VYR/2018.VMA/JEEP.VMO/GRC.VST/LL.VCO/DBL.
   TTL/20250625.PLI/20250702.PRV PLT/NONE.
   RO/OID 8331510.  5739 CANAL BLVD, LITTLE ROCK AR 72211
  RTN 0041.3  LA OMV  12/11/2026 19:13:42
   LIC/377FYD.LIS/LA.LIY/2028.LIT/PC.EXP/20280330.
   VIN/2C3CDXBG2HH217212.VYR/2017.VMA/DODG.VMO/CHR.VST/4D.VCO/BLK.
   TTL/20210828.PLI/20210831.PRV PLT/NONE.
   RO/OID 6688450.  1717 FRANKLIN AVE, SLIDELL LA 70458

QRY 0042  PLT/987SDL  REQ 02-2253 05-3126  HITS 3
  RTN 0042.1  LA OMV  12/11/2026 19:13:45
   LIC/987SDL.LIS/LA.LIY/2028.LIT/PC.EXP/20280409.
   VIN/2C3CDXBG2HH237346.VYR/2017.VMA/DODG.VMO/CHR.VST/4D.VCO/SIL.
   TTL/20251129.PLI/20251203.PRV PLT/NONE.
   RO/OID 3588178.  5009 COMMERCE ST, NEW ORLEANS LA 70126
  RTN 0042.2  AR DFA  12/11/2026 19:13:45
   LIC/987SDL.LIS/AR.LIY/2028.LIT/PC.EXP/20280801.
   VIN/5N1AT2MV1KC255136.VYR/2019.VMA/NISS.VMO/ROG.VST/LL.VCO/DBL.
   TTL/20210704.PLI/20210705.PRV PLT/NONE.
   RO/OID 4965622.  609 PRESS DR, LITTLE ROCK AR 72205
  RTN 0042.3  LA OMV  12/11/2026 19:13:45
   LIC/937SDL.LIS/LA.LIY/2027.LIT/PC.EXP/20270711.
   VIN/1FMCU9GD0HU294172.VYR/2017.VMA/FORD.VMO/ESC.VST/LL.VCO/GRY.
   TTL/20220220.PLI/20220225.PRV PLT/NONE.
   RO/OID 2075039.  6431 HARBOR VIEW DR, METAIRIE LA 70006

QRY 0043  PLT/26ZRCF  REQ 02-2254  HITS 1
  RTN 0043.1  LA OMV  12/11/2026 19:13:46
   LIC/262RCF.LIS/LA.LIY/2028.LIT/PC.EXP/20280607.
   VIN/2GNAXKEVXL6210978.VYR/2020.VMA/CHEV.VMO/EQU.VST/LL.VCO/WHI.
   TTL/20210728.PLI/20210805.PRV PLT/NONE.
   RO/OID 8232850.  2304 MAIN ST, NEW ORLEANS LA 70119

QRY 0044  PLT/C407141  REQ 02-2255  HITS 1
  RTN 0044.1  LA OMV  12/11/2026 19:13:47
   LIC/C407141.LIS/LA.LIY/2026.LIT/TK.EXP/20260319.
   VIN/3TMCZ5AN1MM472575.VYR/2021.VMA/TOYT.VMO/TAC.VST/PK.VCO/RED.
   TTL/20210620.PLI/20210625.PRV PLT/NONE.
   RO/OID 1123628.  6441 PINE ST, CHALMETTE LA 70043

QRY 0045  PLT/856GCB  REQ 02-2257 03-1470 03-1514  HITS 1
  RTN 0045.1  LA OMV  12/11/2026 19:13:49
   LIC/856GCB.LIS/LA.LIY/2027.LIT/PC.EXP/20270222.
   VIN/4S4BSAFC3F3575173.VYR/2015.VMA/SUBA.VMO/OUT.VST/SW.VCO/GRY.
   TTL/20251006.PLI/20251006.PRV PLT/NONE.
   RO/OID 5544209.  2905 LEE ST, CHALMETTE LA 70043

QRY 0046  PLT/976VBW  REQ 02-2259 03-1471  HITS 1
  RTN 0046.1  LA OMV  12/11/2026 19:13:53
   LIC/976VBW.LIS/LA.LIY/2028.LIT/PC.EXP/20280715.
   VIN/JM3KFBDM6H0100896.VYR/2017.VMA/MAZD.VMO/CX5.VST/LL.VCO/BLK.
   TTL/20250201.PLI/20250201.PRV PLT/NONE.
   RO/OID 2547865.  4706 CANAL BLVD, NEW ORLEANS LA 70128

QRY 0047  PLT/717VMR  REQ 02-2260  HITS 1
  RTN 0047.1  LA OMV  12/11/2026 19:13:55
   LIC/717VMR.LIS/LA.LIY/2028.LIT/PC.EXP/20280626.
   VIN/4T1B11HK5JU586718.VYR/2018.VMA/TOYT.VMO/CAM.VST/4D.VCO/SIL.
   TTL/20190626.PLI/20190629.PRV PLT/NONE.
   RO/OID 1009811.  6349 COMMERCE ST, CHALMETTE LA 70043

QRY 0048  PLT/922PST  REQ 02-2262  HITS 1
  RTN 0048.1  LA OMV  12/11/2026 19:13:58
   LIC/922PST.LIS/LA.LIY/2028.LIT/PC.EXP/20280808.
   VIN/1GNSKBKC7GR654111.VYR/2016.VMA/CHEV.VMO/TAH.VST/LL.VCO/GRY.
   TTL/20180326.PLI/20260714.PRV PLT/959HZK.
   RO/OID 5304370.  7537 COMMERCE ST, CHALMETTE LA 70043

QRY 0049  PLT/S47CLC  REQ 02-2263  HITS 1
  RTN 0049.1  LA OMV  12/11/2026 19:14:01
   LIC/547CLC.LIS/LA.LIY/2027.LIT/PC.EXP/20270719.

… (the rest is in the original file)
```

## regional\_hotlist\_20261211\_1800.csv

[Open the file](inputs/regional_hotlist_20261211_1800.csv) · CSV table, 9 KB

| ENTRY\_TS | MSG | ENTRY\_TYPE | LIC | LIS | VIN | VYR | VMA | VCO | ORIG\_AGENCY | CASE\_NO |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-01 19:00 | ENTER | STOLEN VEHICLE | 451JMK | LA | 1N4BL4CV9MC486560 | 2021 | NISS | RED | NOPD | B-22716-26 |
| 2026-06-09 13:43 | CANCEL | STOLEN VEHICLE | 451JMK | LA | 1N4BL4CV9MC486560 | 2021 | NISS | RED | NOPD | B-22716-26 |
| 2026-06-14 10:47 | ENTER | STOLEN VEHICLE | C691911 | LA | 3GCUKREC1JG153356 | 2018 | CHEV | BLK | ST TAMMANY SO | 2026-013455 |
| 2026-06-15 00:08 | ENTER | STOLEN PLATE | Z529382 | LA |   |   |   |   | SLIDELL PD | 26-26547 |
| 2026-06-22 08:26 | ENTER | STOLEN VEHICLE | KCM8795 | TX | 5J6RW1H55JL121192 | 2018 | HOND | MAR | HOUSTON PD | 1426680-26 |
| 2026-06-22 14:29 | ENTER | STOLEN VEHICLE | 475BWN | LA | 1GNSKBKC6GR689450 | 2016 | CHEV | BLK | JPSO | C-26-052061 |
| 2026-06-22 21:00 | ENTER | STOLEN PLATE | 739YAB | LA |   |   |   |   | SLIDELL PD | 26-28940 |
| 2026-06-23 08:29 | ENTER | STOLEN VEHICLE | 199BDJ | LA | 5NPD84LF0KH519346 | 2019 | HYUN | GRN | ST TAMMANY SO | 2026-019498 |
| 2026-06-24 17:12 | ENTER | STOLEN PLATE | 275ETL | LA |   |   |   |   | NOPD | A-19238-26 |
| 2026-06-26 07:17 | ENTER | STOLEN VEHICLE | 596FFR | LA | 1FM5K8D88GG217689 | 2016 | FORD | SIL | JPSO | B-26-100561 |
| 2026-06-26 18:55 | CANCEL | STOLEN VEHICLE | 475BWN | LA | 1GNSKBKC6GR689450 | 2016 | CHEV | BLK | JPSO | C-26-052061 |
| 2026-06-30 20:51 | ENTER | STOLEN VEHICLE | HDZ4212 | MS | 5YFBURHE0JP554681 | 2018 | TOYT | RED | GULFPORT PD | G2613415 |
| 2026-07-03 09:03 | ENTER | STOLEN VEHICLE | 528KJM | LA | 2HGFC2F50JH662563 | 2018 | HOND | BLU | ST TAMMANY SO | 2026-002748 |
| 2026-07-04 14:42 | ENTER | STOLEN VEHICLE | 999YTV | LA | JM3KFBDM9H0502430 | 2017 | MAZD | BLU | ST TAMMANY SO | 2026-005801 |
| 2026-07-06 07:34 | CANCEL | STOLEN PLATE | 739YAB | LA |   |   |   |   | SLIDELL PD | 26-28940 |
| 2026-07-07 12:46 | ENTER | STOLEN VEHICLE | 416FGK | LA | 2GNAXKEV4L6513397 | 2020 | CHEV | WHI | NOPD | I-17894-26 |
| 2026-07-15 03:45 | CANCEL | STOLEN VEHICLE | 999YTV | LA | JM3KFBDM9H0502430 | 2017 | MAZD | BLU | ST TAMMANY SO | 2026-005801 |
| 2026-07-19 01:37 | ENTER | STOLEN VEHICLE | 942ABA | LA | 3VWDB7AJ7HM217627 | 2017 | VOLK | BLU | JPSO | A-26-091137 |
| 2026-07-24 02:33 | ENTER | STOLEN PLATE | 946JFP | LA |   |   |   |   | JPSO | E-26-058510 |
| 2026-07-30 16:01 | ENTER | STOLEN VEHICLE | PTN3595 | MS | 1G1ZD5ST9LF486625 | 2020 | CHEV | GRY | GULFPORT PD | G2624030 |
| 2026-07-31 05:40 | ENTER | BOLO - AGENCY HOLD | 849DDY | LA | 5N1AT2MVXJC550198 | 2018 | NISS | GRY | SLIDELL PD | 26-13029 |
| 2026-08-07 06:43 | ENTER | STOLEN VEHICLE | 833RSP | LA | 5J6RW1H59JL102211 | 2018 | HOND | SIL | ST TAMMANY SO | 2026-001046 |
| 2026-08-08 03:08 | CANCEL | STOLEN VEHICLE | PTN3595 | MS | 1G1ZD5ST9LF486625 | 2020 | CHEV | GRY | GULFPORT PD | G2624030 |
| 2026-08-15 12:20 | ENTER | STOLEN PLATE | 794LGJ | LA |   |   |   |   | SLIDELL PD | 26-17403 |
| 2026-08-16 07:44 | ENTER | BOLO - AGENCY HOLD | 476WSN | LA | 1N4BL4CV1KC500965 | 2019 | NISS | GRN | ST TAMMANY SO | 2026-012522 |
| 2026-08-19 21:00 | ENTER | STOLEN VEHICLE | 894LCN | LA | 4T1B11HK5JU627042 | 2018 | TOYT | SIL | SLIDELL PD | 26-16837 |
| 2026-08-23 01:37 | CANCEL | STOLEN VEHICLE | 894LCN | LA | 4T1B11HK5JU627042 | 2018 | TOYT | SIL | SLIDELL PD | 26-16837 |
| 2026-08-24 15:28 | ENTER | STOLEN PLATE | Y836330 | LA |   |   |   |   | SLIDELL PD | 26-26897 |
| 2026-08-25 23:19 | ENTER | BOLO - AGENCY HOLD | ZJK5738 | MS | 1G1ZD5ST1LF101395 | 2020 | CHEV | RED | GULFPORT PD | G2611388 |
| 2026-08-29 01:51 | ENTER | STOLEN PLATE | 314PEP | LA |   |   |   |   | ST TAMMANY SO | 2026-017675 |
| 2026-08-30 12:53 | ENTER | STOLEN VEHICLE | 115ESH | LA | 3VWDB7AJXHM571741 | 2017 | VOLK | BLU | SLIDELL PD | 26-28132 |
| 2026-08-31 06:51 | CANCEL | STOLEN PLATE | 314PEP | LA |   |   |   |   | ST TAMMANY SO | 2026-017675 |
| 2026-09-03 20:11 | ENTER | STOLEN VEHICLE | FVJ9363 | MS | 1C4HJXDG3KW692688 | 2019 | JEEP | WHI | GULFPORT PD | G2611810 |
| 2026-09-06 09:35 | ENTER | STOLEN VEHICLE | 205MXL | LA | 5XYPG4A35JG214858 | 2018 | KIA | GRY | SLIDELL PD | 26-15699 |
| 2026-09-07 19:40 | CANCEL | STOLEN VEHICLE | 115ESH | LA | 3VWDB7AJXHM571741 | 2017 | VOLK | BLU | SLIDELL PD | 26-28132 |
| 2026-09-07 20:45 | ENTER | STOLEN VEHICLE | 748YPY | LA | 2C3CDXBG4FH134488 | 2015 | DODG | GRY | ST TAMMANY SO | 2026-010210 |
| 2026-09-09 17:55 | ENTER | STOLEN VEHICLE | 597DLM | LA | 2T3P1RFV5KC283224 | 2019 | TOYT | RED | ST TAMMANY SO | 2026-008363 |
| 2026-09-13 18:44 | ENTER | STOLEN VEHICLE | SVP4509 | MS | 4S4BSAFC3H3397686 | 2017 | SUBA | WHI | GULFPORT PD | G2629689 |
| 2026-09-14 03:59 | ENTER | STOLEN VEHICLE | VZZ1378 | MS | 2GNAXKEV2L6332640 | 2020 | CHEV | BLU | GULFPORT PD | G2625523 |
| 2026-09-14 23:45 | CANCEL | STOLEN VEHICLE | VZZ1378 | MS | 2GNAXKEV2L6332640 | 2020 | CHEV | BLU | GULFPORT PD | G2625523 |
| 2026-09-18 22:14 | ENTER | STOLEN VEHICLE | 358FKD | LA | 1N4BL4CV3LC163958 | 2020 | NISS | GRY | JPSO | I-26-118843 |
| 2026-09-21 11:44 | CANCEL | STOLEN VEHICLE | 748YPY | LA | 2C3CDXBG4FH134488 | 2015 | DODG | GRY | ST TAMMANY SO | 2026-010210 |
| 2026-09-23 02:54 | ENTER | STOLEN VEHICLE | 174JHC | LA | 1N4BL4CV9LC654549 | 2020 | NISS | DBL | NOPD | F-23535-26 |
| 2026-09-27 21:37 | ENTER | STOLEN PLATE | XPK4896 | TX |   |   |   |   | HOUSTON PD | 1269567-26 |
| 2026-09-30 02:50 | ENTER | STOLEN VEHICLE | KLZ9213 | MS | 1FTEW1EP3KF577067 | 2019 | FORD | RED | GULFPORT PD | G2614089 |
| 2026-10-01 07:19 | ENTER | STOLEN VEHICLE | Z581391 | LA | 3GTU2NEC9JG629748 | 2018 | GMC | BLK | NOPD | K-18715-26 |
| 2026-10-02 16:40 | ENTER | STOLEN PLATE | 106WRF | LA |   |   |   |   | NOPD | H-28277-26 |
| 2026-10-04 03:12 | ENTER | STOLEN VEHICLE | 950MKN | LA | 2C3CDXBG6KH639278 | 2019 | DODG | GRY | JPSO | D-26-068801 |
| 2026-10-04 04:49 | CANCEL | STOLEN VEHICLE | 174JHC | LA | 1N4BL4CV9LC654549 | 2020 | NISS | DBL | NOPD | F-23535-26 |
| 2026-10-04 10:53 | ENTER | STOLEN PLATE | 439SXV | LA |   |   |   |   | SLIDELL PD | 26-28783 |
| 2026-10-05 21:03 | ENTER | STOLEN VEHICLE | 473THV | LA | 5NPE24AFXFH389087 | 2015 | HYUN | MAR | ST TAMMANY SO | 2026-005895 |
| 2026-10-08 18:54 | ENTER | BOLO - AGENCY HOLD | 966TEC | LA | 4S4BSAFC3G3593786 | 2016 | SUBA | GRY | ST TAMMANY SO | 2026-019439 |
| 2026-10-12 03:47 | ENTER | STOLEN VEHICLE | LMH8140 | MS | 1C4HJXDG2LW633276 | 2020 | JEEP | RED | GULFPORT PD | G2616221 |
| 2026-10-12 10:59 | CANCEL | STOLEN VEHICLE | KLZ9213 | MS | 1FTEW1EP3KF577067 | 2019 | FORD | RED | GULFPORT PD | G2614089 |
| 2026-10-14 08:55 | ENTER | STOLEN PLATE | Z325901 | LA |   |   |   |   | JPSO | H-26-119940 |
| 2026-10-15 08:29 | ENTER | BOLO - AGENCY HOLD | 401KAS | LA | 4T1B11HK2JU186776 | 2018 | TOYT | BLK | JPSO | C-26-094912 |
| 2026-10-15 14:46 | ENTER | BOLO - AGENCY HOLD | RRY3064 | MS | 3GCUKREC8GG628672 | 2016 | CHEV | BLU | GULFPORT PD | G2620193 |
| 2026-10-15 19:26 | ENTER | STOLEN VEHICLE | BJT9200 | TX | JM3KFBDM2H0257129 | 2017 | MAZD | BLK | HOUSTON PD | 1493500-26 |
| 2026-10-16 10:31 | ENTER | STOLEN VEHICLE | Z115911 | LA | 1N6AD0EV4HN215213 | 2017 | NISS | GRN | SLIDELL PD | 26-15416 |

… (37 more rows in the original file)
