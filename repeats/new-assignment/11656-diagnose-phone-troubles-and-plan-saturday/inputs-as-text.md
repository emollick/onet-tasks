# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PBX1\_maintenance\_report\_0219.txt

[Open the file](inputs/PBX1_maintenance_report_0219.txt) · text, 5 KB

```
WOC-PBX1   MAINTENANCE REPORT                 02/19/26 06:30      PAGE 1
==============================================================================
SECTION 1 - CIRCUIT PACK STATUS

SLOT    TYPE                 PORTS  ASGD  IN SVC  STATE
------------------------------------------------------------------------------
01A01   PROCESSOR                -     -       -  IN SERVICE
01A02   TONE/CLOCK               -     -       -  IN SERVICE
01A05   ANALOG LINE 16          16    12      11  IN SERVICE - WARNING PORT 11
01A06   ANALOG LINE 16          16    13      13  IN SERVICE
01B01   RING GENERATOR           -     -       -  IN SERVICE
01B03   ANALOG LINE 16          16    13       0  OUT OF SERVICE - MAJOR ALARM
01B04   ANALOG LINE 16          16    11      11  IN SERVICE
01C02   DIGITAL LINE 24         24    17      17  IN SERVICE
01C03   DIGITAL LINE 24         24    17      17  IN SERVICE
01C09   DS1 / PRI               24    24      24  IN SERVICE - MINOR ALARM

SECTION 2 - ACTIVE ALARMS

SLOT/PORT  LEVEL    ON PACK  RAISED          DESCRIPTION
------------------------------------------------------------------------------
01B03      MAJOR    YES      02/17 21:14     PACK NOT RESPONDING, ALL PORTS DOWN
01C09      MINOR    NO       02/17 07:31     DS1 RECEIVE CRC/BPV THRESHOLD EXCEEDED
01A0511    WARNING  YES      02/18 10:52     PORT LOOP CURRENT TEST FAILED

WOC-PBX1   MAINTENANCE REPORT                 02/19/26 06:30      PAGE 2
==============================================================================
SECTION 3 - PORT EXCEPTIONS, LAST 7 DAYS

PORT     EXT   COUNT  FIRST        LAST         CONDITION
------------------------------------------------------------------------------
01A0506  2360      3  02/18 22:15  02/19 05:33  LINE LEAKAGE
01A0511  2044      4  02/18 10:52  02/19 02:26  PORT TEST - LOOP CURRENT DETECT FAIL
01A0512  2347     17  02/16 06:40  02/19 05:20  RING TRIPPED, NO ANSWER SUPERVISION
01A0512  2347     22  02/16 02:12  02/19 06:02  LINE LEAKAGE
01A0603  2064      6  02/12 14:48  02/18 11:20  EXCESS LINE CURRENT, CLEARED
01A0607  2702      1  02/15 16:40  02/19 06:30  OFF HOOK, NO DIAL - LOCKED OUT (STILL ON)
01A0608  2248     41  02/13 10:17  02/19 05:58  GROUND ON RING
01A0611  2212      1  02/17 11:08  02/17 11:31  OFF HOOK, NO DIAL - CLEARED
01A0614  2233      1  02/14 10:52  02/19 06:30  OFF HOOK, NO DIAL - LOCKED OUT (STILL ON)
01B0401  2352      4  02/18 03:37  02/19 04:49  LINE LEAKAGE
01B0402  2342     63  02/15 23:05  02/19 06:11  LINE LEAKAGE
01B0407  2358     48  02/16 01:30  02/19 06:14  LINE LEAKAGE
01B0409  2405      3  02/13 02:26  02/19 02:26  NIGHTLY TEST - NO STATION TERMINATION
01B0411  2071      5  02/12 14:48  02/18 11:20  EXCESS LINE CURRENT, CLEARED
01B0412  2084      2  02/13 16:02  02/14 12:10  OFF HOOK, NO DIAL - CLEARED
01B0413  2209      1  02/17 13:12  02/19 06:30  GROUND ON RING (STILL ON)
01C0306  2127      1  02/17 09:02  02/19 06:30  SET NOT ANSWERING POLL

NIGHTLY PORT TEST 02/19 02:26
 01A05  11 PASS   1 FAIL (PORT 11)
 01A06  13 PASS   0 FAIL
 01B03  NOT RUN - PACK DOWN
 01B04  11 PASS   0 FAIL
 01C02  17 PASS   0 FAIL
 01C03  17 PASS   0 FAIL
 (TESTS THE PORT CIRCUIT, NOT THE LINE)

WOC-PBX1   MAINTENANCE REPORT                 02/19/26 06:30      PAGE 3
==============================================================================
SECTION 4 - DS1 01C09, 24 HR TOTALS

DATE      ERR SEC  SEV ES     CRC     BPV  SLIPS  D-CH DROPS
------------------------------------------------------------------------------
02/13           0       0       0       0      0           1
02/14           0       0       0       0      0           0
02/15           0       0       0       0      0           0
02/16           2       0       5       9      0           0
02/17        9144      61   24870   70215      0           3
02/18       10388      74   28016   81402      0           4
 02/13 D-CH DROP IS CARRIER C POWER DOWN, SEE SECTION 5

SECTION 5 - EVENT LOG

02/13 06:08  CARRIER C POWER DOWN - FAC WO 26-0318 UPS BATTERY CHANGE
02/13 06:08  01C02 01C03 01C09 OUT OF SERVICE
02/13 06:21  CARRIER C POWER UP
02/13 06:21  01C02 01C03 01C09 RESTART OK, IN SERVICE
02/17 07:31  01C09 DS1 CRC/BPV THRESHOLD EXCEEDED, MINOR ALARM
02/17 21:14  01B03 PACK NOT RESPONDING, PORTS 01-16 TAKEN DOWN, MAJOR ALARM
02/17 21:15  01B03 AUTO RESTART FAILED
02/17 21:20  01B03 AUTO RESTART FAILED, NO FURTHER TRIES
02/18 10:52  01A0511 LOOP CURRENT TEST FAILED, WARNING
02/18 12:20  LOGIN JGUERRERO
02/18 12:22  01B03 BUSY OUT, RESEATED BY TECH
02/18 12:24  01B03 RESTART - FAILED SELF TEST (PACK POWER CONVERTER)
02/18 12:31  01B03 RESEATED, RESTART - FAILED SELF TEST (PACK POWER CONVERTER)
02/18 12:34  LOGOFF JGUERRERO
02/19 02:26  NIGHTLY PORT TEST COMPLETE

END OF REPORT
```

## T1\_test\_print\_0218.txt

[Open the file](inputs/T1_test_print_0218.txt) · text, 2 KB

```
T1 TEST SET - RESULTS PRINT                          UNIT 2   WOC TELECOM
CKT 34/HCGS/602118   PRI  ESF/B8ZS  1.536 Mb/s PAYLOAD     02/18/26
OPER  J GUERRERO
=========================================================================
TEST 1   09:10 - 09:25
 ACCESS      RJ-48 AT PBX CSU, RM 1-014, TOWARD RM 1-002
 LOOP        LOOP PLUG AT RM 1-002 END
 PATH        DMX-1 DEMARC EXTENSION, BOTH PAIRS
 PATTERN     QRSS              ELAPSED    00:15:00
 BIT ERRS    1842              BER        1.3E-06
 BPV         1907              CRC ERRS   611
 ERR SEC     214               SEV ERR SEC 3
 FRAME LOSS  2                 SLIPS      0
 RX LEVEL    -2.1 dB
 RESULT      ** ERRORS **
-------------------------------------------------------------------------
TEST 2   09:31 - 10:01
 ACCESS      RJ-48 AT NIU, RM 1-002, TOWARD NETWORK, DMX-1 UNPLUGGED
 LOOP        CARRIER CO LOOP UP
 PATTERN     QRSS              ELAPSED    00:30:00
 BIT ERRS    0                 BER        0.0E+00
 BPV         0                 CRC ERRS   0
 ERR SEC     0                 SEV ERR SEC 0
 FRAME LOSS  0                 SLIPS      0
 RX LEVEL    -7.6 dB
 RESULT      NO ERRORS
-------------------------------------------------------------------------
TEST 3   10:12 - 10:27
 ACCESS      RM 1-014, TOWARD RM 1-002
 LOOP        LOOP PLUG AT RM 1-002 END
 PATH        TEMP CORD ALONG CORRIDOR FLOOR, 1-002 TO 1-014, NOT DMX-1
 PATTERN     QRSS              ELAPSED    00:15:00
 BIT ERRS    0                 BER        0.0E+00
 BPV         0                 CRC ERRS   0
 ERR SEC     0                 SEV ERR SEC 0
 FRAME LOSS  0                 SLIPS      0
 RESULT      NO ERRORS
-------------------------------------------------------------------------
DC TESTS DMX-1, UNPLUGGED BOTH ENDS            T-R      T-G      R-G
 PAIR 1  (TX)   145 FT                       >999M    >999M    >999M
 PAIR 2  (RX)   145 FT                         8.2K     31K      27K
=========================================================================
NOTES: temp cord picked up after test 3, trip hazard. PRI back on DMX-1 10:40.
```

## WOC\_cable\_and\_station\_record.xlsx

[Open the file](inputs/WOC_cable_and_station_record.xlsx) · Excel workbook, 12 KB

**Sheet: Stations**

| WOC PBX1 - analog and digital lines by cable and pair (IP sets not listed). Pairs not shown are spare. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Port = cabinet-carrier-slot-port, 01B0309 = cab 01, carrier B, slot 03, port 09. Station wire is 24 AWG. |   |   |   |   |   |   |   |   |   |
| Cable | Pair | Ext | Use | Bldg | Room | Type | Switch port | Sta run ft (BET/IDF to jack) | Remarks |
| CA-1 | 11 | 2042 | Copy rm fax, 2nd fl | 1 | 2-118 | ANL | 01B0302 | 85 |   |
| CA-1 | 12 | 2044 | MFP fax, Customer Accounting | 1 | 2-131 | ANL | 01A0511 | 110 |   |
| CA-1 | 15 | 2049 | Credit desk fax | 1 | 2-140 | ANL | 01B0405 | 130 |   |
| CA-1 | 18 | 2053 | Postage meter | 1 | 2-104 | ANL | 01A0615 | 60 |   |
| CA-1 | 31 | 2061 | Cust Acctg - clerk | 1 | 2-133 | DIG | 01C0211 | 95 |   |
| CA-1 | 32 | 2062 | Cust Acctg - clerk | 1 | 2-133 | DIG | 01C0322 | 95 |   |
| CA-1 | 34 | 2064 | Cust Acctg - A. Larson | 1 | 2-135 | ANL | 01A0603 | 105 | 2500 set, headset adapter |
| CA-1 | 35 | 2071 | Cust Acctg - cash office | 1 | 2-137 | ANL | 01B0411 | 115 |   |
| CA-1 | 36 | 2073 | Cust Acctg - supv | 1 | 2-138 | DIG | 01C0317 | 120 |   |
| CA-1 | 38 | 2075 | Cust Acctg - vault | 1 | 2-139 | ANL | 01A0605 | 125 |   |
| CA-1 | 41 | 2080 | Rates - admin | 1 | 2-150 | DIG | 01C0324 | 140 |   |
| CA-1 | 42 | 2081 | Rates | 1 | 2-152 | DIG | 01C0222 | 145 |   |
| CA-1 | 43 | 2082 | Rates | 1 | 2-154 | DIG | 01C0219 | 150 |   |
| CA-1 | 46 | 2084 | Lobby 2 courtesy phone | 1 | 2-100 | ANL | 01B0412 | 40 |   |
| CA-1 | 47 | 2086 | Mail room | 1 | 2-106 | DIG | 01C0221 | 65 |   |
| CA-1 | 48 | 2088 | Print shop | 1 | 2-109 | DIG | 01C0305 | 70 |   |
| CA-1 | 62 | 2138 | 3rd fl break rm wall phone | 1 | 3-115 | ANL | 01B0306 | 70 |   |
| CA-1 | 63 | 2140 | Claims fax | 1 | 3-128 | ANL | 01B0307 | 110 |   |
| CA-1 | 64 | 2144 | Property records fax | 1 | 3-141 | ANL | 01A0510 | 150 |   |
| CA-1 | 66 | 2121 | Cust Acctg overflow | 1 | 3-120 | DIG | 01C0316 | 80 |   |
| CA-1 | 68 | 2124 | Cust Acctg overflow | 1 | 3-121 | DIG | 01C0220 | 85 |   |
| CA-1 | 71 | 2127 | Cust Acctg overflow - workstation 4 | 1 | 3-122 | DIG | 01C0306 | 90 |   |
| CA-1 | 72 | 2128 | Cust Acctg overflow - workstation 5 | 1 | 3-122 | DIG | 01C0314 | 90 |   |
| CA-1 | 74 | 2130 | Claims | 1 | 3-126 | DIG | 01C0303 | 105 |   |
| CA-1 | 75 | 2131 | Claims | 1 | 3-127 | DIG | 01C0320 | 110 |   |
| CA-1 | 78 | 2150 | Real estate | 1 | 3-142 | DIG | 01C0205 | 155 |   |
| CA-1 | 79 | 2151 | Real estate | 1 | 3-143 | DIG | 01C0319 | 160 |   |
| CA-1 | 82 | 2155 | Conf rm 3B | 1 | 3-150 | DIG | 01C0214 | 175 |   |
| CA-1 | 83 | 2156 | Conf rm 3C | 1 | 3-152 | DIG | 01C0224 | 180 |   |
| CA-1 | 85 | 2160 | Engineering records | 1 | 3-160 | DIG | 01C0310 | 190 |   |
| CA-1 | 86 | 2161 | Engineering records | 1 | 3-161 | DIG | 01C0304 | 195 |   |
| CA-1 | 88 | 2165 | Plotter rm | 1 | 3-165 | ANL | 01A0501 | 200 |   |
| CA-1 | 96 | 2190 | ELEV CAR 1 emergency phone (auto-dial) | 1 | Elev mach rm 3-001 | ANL | 01B0309 | 45 | LIFE SAFETY. Test monthly |
| CA-2 | 3 | 2205 | Stores office | 2 | 101 | DIG | 01C0323 | 80 |   |
| CA-2 | 4 | 2206 | Stores office | 2 | 102 | DIG | 01C0215 | 85 |   |
| CA-2 | 5 | 2207 | Stores office supv - A. Hussain | 2 | 103 | DIG | 01C0308 | 90 |   |
| CA-2 | 7 | 2212 | Tool crib | 2 | 114 | ANL | 01A0611 | 140 |   |
| CA-2 | 8 | 2215 | Stores counter fax | 2 | 108 | ANL | 01B0301 | 95 |   |
| CA-2 | 10 | 2219 | Time clock modem | 2 | 100 | ANL | 01B0310 | 50 | Polled nightly |
| CA-2 | 12 | 2221 | Truck scale printer modem | 2 | 120 | ANL | 01B0410 | 180 |   |
| CA-2 | 15 | 2230 | Dock door 2 | 2 | Dock | ANL | 01A0507 | 190 |   |
| CA-2 | 16 | 2231 | Dock door 4 | 2 | Dock | ANL | 01B0311 | 215 |   |
| CA-2 | 17 | 2233 | Dock door 6 | 2 | Dock | ANL | 01A0614 | 240 | Surface jack, col. D6 |
| CA-2 | 20 | 2240 | Transformer shop | 2 | 130 | DIG | 01C0212 | 260 |   |
| CA-2 | 21 | 2241 | Transformer shop | 2 | 131 | ANL | 01A0508 | 270 |   |
| CA-2 | 26 | 2248 | Receiving office (mezz) | 2 | M-201 | ANL | 01A0608 | 310 |   |
| CA-2 | 27 | 2249 | Receiving office (mezz) | 2 | M-202 | DIG | 01C0206 | 320 |   |
| CA-2 | 29 | 2253 | Bldg 2 security panel dialer | 2 | 105 | ANL | 01B0416 | 75 |   |
| CA-2 | 31 | 2209 | Will-call window | 2 | 110 | ANL | 01B0413 | 120 |   |
| CA-3 | 3 | 2301 | Line dept - supv | 3 | 101 | DIG | 01C0223 | 60 |   |
| CA-3 | 4 | 2302 | Line dept - clerk | 3 | 102 | DIG | 01C0315 | 65 |   |
| CA-3 | 6 | 2310 | Fleet office - C. Contreras | 3 | 140 | DIG | 01C0213 | 150 |   |
| CA-3 | 7 | 2311 | Fleet office | 3 | 141 | DIG | 01C0321 | 155 |   |
| CA-3 | 12 | 2931 | FACP dialer LINE 1, Bldg 3 | 3 | Elec rm 100 | ANL | 01B0303 | 35 | LIFE SAFETY. RJ31X |
| CA-3 | 13 | 2932 | FACP dialer LINE 2, Bldg 3 | 3 | Elec rm 100 | ANL | 01A0604 | 35 | LIFE SAFETY. RJ31X |
| CA-3 | 16 | 2315 | Garage bay 4 wall phone | 3 | Bay 4 | ANL | 01A0513 | 190 |   |
| CA-3 | 17 | 2316 | Garage bay 9 wall phone | 3 | Bay 9 | ANL | 01B0312 | 260 |   |

… (26 more rows in the original file)

**Sheet: Cables**

| Cable | Make-up | Point | Ft from MDF (DMX-1: from NIU) | Type | Notes |
|---|---|---|---|---|---|
| CA-1 | 100 pr 24 AWG riser | MDF, Bldg 1 rm 1-014 | 0 | Frame | No protectors on riser |
| CA-1 |   | IDF 1-2 (2nd fl closet 2-101) | 120 | 66 blocks | Prs 1-50 |
| CA-1 |   | IDF 1-3 (3rd fl closet 3-101) | 175 | 66 blocks | Prs 51-100 |
| CA-2 | 100 pr 24 AWG PIC, duct | MDF | 0 | Frame, 5-pin gas protectors |   |
| CA-2 |   | MH-1 | 310 | Splice |   |
| CA-2 |   | MH-2 | 740 | Splice |   |
| CA-2 |   | Bldg 2 BET, rm 100 | 985 | Terminal, protected |   |
| CA-3 | 100 pr 24 AWG PIC, duct | MDF | 0 | Frame, 5-pin gas protectors |   |
| CA-3 |   | MH-1 | 310 | Pull-thru, no splice |   |
| CA-3 |   | MH-2 | 740 | Splice |   |
| CA-3 |   | MH-3 | 1420 | Splice | Re-enterable closure, 2009. Binder 3 = prs 51-75, on 25-pr modules |
| CA-3 |   | Bldg 3 BET, Elec rm 100 | 1865 | Terminal, protected |   |
| CA-4 | 50 pr 24 AWG, duct then aerial | MDF | 0 | Frame, 5-pin gas protectors |   |
| CA-4 |   | MH-1 / MH-2 / MH-3 | 1420 | Pull-thru, no splice | 310 / 740 / 1420 |
| CA-4 |   | Pole P-1 (riser) | 1610 | Splice, UG to aerial | Shield bonded and grounded |
| CA-4 |   | Pole P-6 | 2290 | Splice, aerial | Lashed, under 13.8 kV yard feeder. Shield bonded across splice |
| CA-4 |   | Bldg 4 BET, rm 100 | 2640 | Terminal, protected | Shield bonded and grounded |
| CA-5 | 25 pr 24 AWG PIC, duct | MDF | 0 | Frame, 5-pin gas protectors |   |
| CA-5 |   | MH-1 | 310 | Splice |   |
| CA-5 |   | Guard house BET | 690 | Terminal, protected |   |
| DMX-1 | 2 pr 24 AWG, inside | Carrier NIU, Bldg 1 rm 1-002 | 0 | RJ-48 smart jack | Demarc extension for PRI 34/HCGS/602118. Pr 1 transmit, pr 2 receive (PBX view) |
| DMX-1 |   | PBX CSU, rm 1-014 | 145 | RJ-48 | Run over 1st fl ceiling past boiler rm, 1998 |

## WOC\_cable\_plant\_diagram.pdf

[Open the file](inputs/WOC_cable_plant_diagram.pdf) · PDF, 3 KB

```
BLDG 1
MDF
Rm 1-014
MH-1
MH-2
MH-3
CA-1 100 pr
IDF 1-3
Prs 51-100
175'
IDF 1-2
Prs 1-50
120'
CA-2 100 pr
310'
740'
BLDG 2 BET
Rm 100
985'
CA-3 100 pr
740'
1,420'
BLDG 3 BET
Elec rm 100
1,865'
CA-4 50 pr
1,610'
2,290'
BLDG 4 BET
Rm 100
2,640'
P-1 riser
P-6
AERIAL P-1 to Bldg 4, 1,030'
CA-5 25 pr
310'
GUARD HOUSE
BET
690'
NOTES
1. Footages are cable feet from the MDF along the sheath, from placing and splicing records.
2. All cables 24 AWG. CA-2, 3, 5 filled PIC in duct. CA-4 in duct to P-1, then lashed aerial.
3. Solid dot = splice. No dot = cable pulled through, no splice.
4. CA-4 shield: grounded at MDF, P-1 and Bldg 4. Bonded through, not grounded, at P-6.
5. 13.8 kV yard feeder is above CA-4 from P-1 to P-6. Bucket work there needs yard clearance.
6. MH-1, 2, 3 are permit-required confined spaces.
NASHAWAY ELECTRIC & GAS COMPANY
Worcester Operations Center (WOC)
TELEPHONE CABLE PLANT - SINGLE LINE
Dwg T-WOC-101   Rev F   Sheet 1 of 1
Rev F 06/11/2024  CA-5 footage corrected   D. Mejia
Not to scale
```

## line\_tests\_0218.xlsx

[Open the file](inputs/line_tests_0218.xlsx) · Excel workbook, 15 KB

**Sheet: Switch side**

| Measured at MDF toward the switch, bridge clips off. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Date/time | Tech | Ticket | Ext | Port | T-G Vdc | R-G Vdc | T-R Vdc | Loop mA into test tel | Dial tone | Remarks |
| 2026-02-18 12:46 | JG | INC0048196 | 2931 | 01B0303 | 0 | 0 | 0 | 0 | N | Nothing from port. Told D. Papadakis line 1 stays down till fixed |
| 2026-02-18 13:02 | CH | INC0048156 | 2342 | 01B0402 | -0.3 | -50.7 | 50.4 | 26.3 | Y |   |
| 2026-02-18 13:07 | JG | INC0048198 | 2215 | 01B0301 | 0 | 0 | 0 | 0 | N | Nothing from port |
| 2026-02-18 13:15 | CH | INC0048165 | 2347 | 01A0512 | -0.4 | -50.1 | 49.7 | 26.4 | Y |   |
| 2026-02-18 13:22 | JG | INC0048202 | 2138 | 01B0306 | 0 | 0 | 0 | 0 | N | Nothing from port |
| 2026-02-18 13:32 | CH | INC0048199 | 2358 | 01B0407 | -0.3 | -50.3 | 50 | 26.8 | Y |   |
| 2026-02-18 13:39 | JG | INC0048205 | 2336 | 01B0305 | 0 | 0 | 0 | 0 | N | Nothing from port. Ports 02, 07, 12 on same slot also dead at the block |
| 2026-02-18 13:53 | JG | INC0048211 | 2044 | 01A0511 | -0.4 | -49.9 | 49.5 | 2.1 | N | Batt there, falls flat when you draw on it. Same at switch block, jumper off |
| 2026-02-18 14:06 | JG | INC0048117 | 2064 | 01A0603 | -0.6 | -50.4 | 49.8 | 25.7 | Y |   |
| 2026-02-18 14:20 | JG | INC0048126 | 2071 | 01B0411 | -0.6 | -50.1 | 49.5 | 25.5 | Y |   |
| 2026-02-18 14:25 | CH | INC0048160 | 2318 | 01A0509 | -0.3 | -49.6 | 49.3 | 25.7 | Y |   |
| 2026-02-18 14:37 | JG | INC0048121 | 2155 | 01C0214 | -0.4 | -47.6 | 47.2 | n/a dig | n/a dig |   |
| 2026-02-18 14:37 | CH | INC0048171 | 2405 | 01B0409 | -0.7 | -50.3 | 49.6 | 26 | Y |   |
| 2026-02-18 14:55 | JG | INC0048180 | 2127 | 01C0306 | -0.3 | -47.6 | 47.3 | n/a dig | n/a dig | Test dig set at MDF comes up on this port |
| 2026-02-18 14:57 | CH | INC0048141 | 2409 | 01A0606 | -0.8 | -49.9 | 49.1 | 25.5 | Y |   |
| 2026-02-18 15:09 | JG | INC0048133 | 2248 | 01A0608 | -0.6 | -50.5 | 49.9 | 25.7 | Y |   |
| 2026-02-18 15:14 | CH | INC0048178 | 2422 | 01A0516 | -0.8 | -50.3 | 49.5 | 26.5 | Y |   |
| 2026-02-18 15:27 | JG | INC0048173 | 2233 | 01A0614 | -0.4 | -50.4 | 50 | 26.7 | Y |   |
| 2026-02-18 15:39 | JG | INC0048190 | 2209 | 01B0413 | -0.7 | -50.3 | 49.6 | 26.7 | Y |   |
| 2026-02-18 15:44 | CH | INC0048152 | 2702 | 01A0607 | -0.1 | -50.1 | 50 | 26.4 | Y |   |

**Sheet: Cable side**

| Bridge clips off, pair isolated from the switch. Opens calibrated 0.083 uF/mi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RFL read in ohms, single conductor, good wire from same cable as reference. Outside cable temp 40 F, inside 68 F. Blank = not taken. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date/time | Tech | Ticket | Ext | Cable | Pair | Test point | Direction | T-G Vdc | R-G Vdc | T-G Vac | R-G Vac | Res T-G | Res R-G | Res T-R | Opens T ft |
| 2026-02-18 12:57 | JG | INC0048196 | 2931 | CA-3 | 12 | MDF | OUT | 0 | 0 | 1.2 | 1.2 | &gt;999M | &gt;999M | &gt;999M | 1908 |
| 2026-02-18 13:10 | CH | INC0048156 | 2342 | CA-3 | 53 | MDF | OUT | -14.2 | -18.6 | 2.1 | 2.4 | 42k | 35k | 88k | unstable |
| 2026-02-18 13:16 | JG | INC0048198 | 2215 | CA-2 | 8 | MDF | OUT | 0 | 0 | 1 | 1 | &gt;999M | &gt;999M | &gt;999M | 1084 |
| 2026-02-18 13:24 | CH | INC0048165 | 2347 | CA-3 | 57 | MDF | OUT | -9.8 | -22.5 | 2.1 | 2.4 | 61k | 12k | 54k | unstable |
| 2026-02-18 13:30 | JG | INC0048202 | 2138 | CA-1 | 62 | MDF | OUT | 0 | 0 | 1.3 | 1.3 | &gt;999M | &gt;999M | &gt;999M | 244 |
| 2026-02-18 13:39 | CH | INC0048199 | 2358 | CA-3 | 64 | MDF | OUT | -16.1 | -19.9 | 2.1 | 2.4 | 38k | 29k | 47k | unstable |
| 2026-02-18 13:47 | JG | INC0048205 | 2336 | CA-3 | 19 | MDF | OUT | 0 | 0 | 0.8 | 0.8 | &gt;999M | &gt;999M | &gt;999M | 2037 |
| 2026-02-18 13:48 | CH | spare |   | CA-3 | 61 | MDF | OUT | -11.4 | -12 | 1.9 | 2 | 55k | 49k | 102k | unstable |
| 2026-02-18 13:58 | JG | INC0048211 | 2044 | CA-1 | 12 | MDF | OUT | 0 | 0 | 1 | 1 | &gt;999M | &gt;999M | &gt;999M | 230 |
| 2026-02-18 13:59 | CH | spare |   | CA-3 | 22 | MDF | OUT | 0 | 0 | 1 | 1 | &gt;999M | &gt;999M | &gt;999M | 1857 |
| 2026-02-18 14:05 | CH | spare |   | CA-3 | 23 | MDF | OUT | 0 | 0 | 0.5 | 0.5 | &gt;999M | &gt;999M | &gt;999M | 1875 |
| 2026-02-18 14:13 | JG | INC0048117 | 2064 | CA-1 | 34 | MDF | OUT | 0 | -49.7 | 0.4 | 0.4 | &gt;999M | &gt;999M | &gt;999M | 224 |
| 2026-02-18 14:16 | CH | spare |   | CA-3 | 24 | MDF | OUT | 0 | 0 | 0.7 | 0.7 | &gt;999M | &gt;999M | &gt;999M | 1865 |
| 2026-02-18 14:29 | JG | INC0048126 | 2071 | CA-1 | 35 | MDF | OUT | 0 | -49.4 | 0.9 | 0.9 | &gt;999M | &gt;999M | &gt;999M | 236 |
| 2026-02-18 14:32 | CH | INC0048160 | 2318 | CA-3 | 27 | MDF | OUT | 0 | 0 | 1.2 | 1.2 | &gt;999M | &gt;999M | &gt;999M | 1989 |
| 2026-02-18 14:47 | JG | INC0048121 | 2155 | CA-1 | 82 | MDF | OUT | 0 | 0 | 0.7 | 0.7 | &gt;999M | &gt;999M | &gt;999M | 348 |
| 2026-02-18 14:47 | CH | INC0048171 | 2405 | CA-4 | 14 | MDF | OUT | 0 | 0 | 9.2 | 10.4 | &gt;999M | &gt;999M | &gt;999M | 2286 |
| 2026-02-18 15:03 | CH | INC0048141 | 2409 | CA-4 | 9 | MDF | OUT | 0 | 0 | 9.8 | 9.9 | &gt;999M | &gt;999M | &gt;999M | 2739 |
| 2026-02-18 15:04 | JG | INC0048180 | 2127 | CA-1 | 71 | MDF | OUT | 0 | 0 | 1.1 | 1.1 | &gt;999M | &gt;999M | &gt;999M | 266 |
| 2026-02-18 15:18 | JG | INC0048133 | 2248 | CA-2 | 26 | MDF | OUT | 0 | 0 | 1.1 | 3.8 | &gt;999M | 1.1k | &gt;999M | 1292 |
| 2026-02-18 15:20 | CH | INC0048178 | 2422 | CA-4 | 21 | MDF | OUT | 0 | 0 | 9.5 | 9.6 | &gt;999M | &gt;999M | &gt;999M | 2793 |
| 2026-02-18 15:25 | CH | spare |   | CA-4 | 30 | MDF | OUT | 0 | 0 | 9.6 | 9.6 | &gt;999M | &gt;999M | &gt;999M | 2656 |
| 2026-02-18 15:33 | JG | INC0048173 | 2233 | CA-2 | 17 | MDF | OUT | 0 | 0 | 0.6 | 0.6 | &gt;999M | &gt;999M | 59.8 ohm |   |
| 2026-02-18 15:35 | CH | spare |   | CA-4 | 31 | MDF | OUT | 0 | 0 | 9.6 | 9.6 | &gt;999M | &gt;999M | &gt;999M | 2641 |
| 2026-02-18 15:46 | JG | INC0048190 | 2209 | CA-2 | 31 | MDF | OUT | 0 | 0 | 1.3 | 1.3 | &gt;999M | 1.8 ohm | &gt;999M |   |
| 2026-02-18 15:50 | CH | INC0048152 | 2702 | CA-5 | 3 | MDF | OUT | 0 | 0 | 0.4 | 0.4 | &gt;999M | &gt;999M | 284 ohm |   |
| 2026-02-18 15:51 | JG | INC0048190 | 2209 | CA-2 | 31 | MDF | OUT | 0 | 0 | 0.5 | 0.5 | &gt;999M | &gt;999M | &gt;999M | 1107 |
| 2026-02-18 16:07 | JG | INC0048133 | 2248 | CA-2 | 26 | B2 BET | OUT to sta | 0 | 0 | 0.6 | 2.9 | &gt;999M | 1.1k | &gt;999M | 309 |
| 2026-02-18 16:09 | CH | INC0048160 | 2318 | CA-3 | 27 | B3 BET | IN to MDF | 0 | 0 | 0.9 | 0.9 | &gt;999M | &gt;999M | &gt;999M | 1858 |
| 2026-02-18 16:23 | JG | INC0048133 | 2248 | CA-2 | 26 | B2 BET | IN to MDF | 0 | 0 | 0.9 | 0.9 | &gt;999M | &gt;999M | &gt;999M | 981 |
| 2026-02-18 16:27 | CH | INC0048160 | 2318 | CA-3 | 27 | B3 BET | OUT to sta | 0 | 0 | 1.1 | 1.1 | &gt;999M | &gt;999M | &gt;999M | 131 |
| 2026-02-18 16:38 | JG | INC0048173 | 2233 | CA-2 | 17 | B2 BET | OUT to sta | 0 | 0 | 0.7 | 0.7 | &gt;999M | &gt;999M | 12.3 ohm |   |
| 2026-02-18 16:43 | CH | INC0048152 | 2702 | CA-5 | 3 | GH BET | OUT to sta | 0 | 0 | 0.4 | 0.4 | &gt;999M | &gt;999M | 251 ohm |   |
| 2026-02-18 17:02 | CH | INC0048152 | 2702 | CA-5 | 3 | GH BET | OUT to sta | 0 | 0 | 1.1 | 1.1 | &gt;999M | &gt;999M | &gt;999M | 60 |

… (more columns in the original file)

**Sheet: Shields and site**

| Date | Tech | Cable | From | To | Section ft | Shield ohms | Remarks |
|---|---|---|---|---|---|---|---|
| 02/18/26 | CH | CA-2 | MDF | B2 BET | 985 | 0.4 |   |
| 02/18/26 | CH | CA-3 | MDF | B3 BET | 1865 | 0.8 |   |
| 02/18/26 | CH | CA-4 | MDF | P-1 | 1610 | 0.7 |   |
| 02/18/26 | CH | CA-4 | P-1 | B4 BET | 1030 | OPEN | Grounds lifted both ends. TDR from P-1 on the shield: open at 678 ft |
| 02/18/26 | CH | CA-5 | MDF | GH BET | 690 | 0.3 |   |
| Site, 02/18 a.m. (CH) |   |   |   |   |   |   |   |
| MH-3: pulled the cover, did not enter. Water is over the CA-3 closure. CA-4 passes through above the water, sheath looks good. |   |   |   |   |   |   |   |
| P-6: looked from the ground. Aerial closure is hanging at one end, lashing wire broken about 4 ft on the Bldg 4 side. |   |   |   |   |   |   |   |

**Sheet: Limits**

| Item | In-service limit |
|---|---|
| Foreign DC voltage, T-G or R-G | Under 3 V |
| Insulation resistance, T-G, R-G, T-R | 5 megohm or more |
| Metallic noise | 20 dBrnC or less |
| Power influence | 80 dBrnC or less |
| Longitudinal balance | 60 dB or more |
| Loop resistance | Within 5% of calculated for gauge, length and temp |
| Shield continuity | 1 ohm per 1000 ft or less, no opens |
| Switch port, analog | -48 V nominal, 23 mA or more into test tel, dial tone |
| T1 / PRI | QRSS 15 min, zero errors |
| 24 AWG copper: 25.67 ohm per 1000 ft per conductor at 68 F. |   |

## telecom\_stock\_WOC\_0219.csv

[Open the file](inputs/telecom_stock_WOC_0219.csv) · CSV table, 1 KB

| Item no | Description | Unit | On hand | Bin | Note |
|---|---|---|---|---|---|
| TC-1010 | Circuit pack, analog line, 16 port | EA | 2 | SW-1 | Tested spare |
| TC-1012 | Circuit pack, digital line, 24 port | EA | 1 | SW-1 | Tested spare |
| TC-1020 | Circuit pack, DS1 | EA | 1 | SW-1 |   |
| TC-2004 | Telephone, analog, desk | EA | 6 | A-2 |   |
| TC-2006 | Telephone, analog, wall | EA | 4 | A-2 |   |
| TC-2009 | Telephone, outdoor weatherproof, analog, hardwired | EA | 1 | A-3 |   |
| TC-2021 | Telephone, digital, 16 button display | EA | 5 | A-4 | Refurb |
| TC-3001 | Jack, surface, 6P4C, screw terminal | EA | 22 | B-1 |   |
| TC-3003 | Jack, surface, weatherproof w/ gel | EA | 0 | B-1 | PO 88214, due 02/25/26 |
| TC-3010 | Jack box guard, steel, surface | EA | 3 | B-1 |   |
| TC-3015 | Plug/jack RJ-48C assy | EA | 6 | B-2 |   |
| TC-4002 | Protector module, 5-pin, gas, 350 V | EA | 48 | C-1 |   |
| TC-4010 | Wire, cross-connect, 24 AWG 1 pr | FT | 1800 | C-2 |   |
| TC-4020 | Cable, inside, 24 AWG 4 pr plenum | FT | 2400 | C-3 | Box |
| TC-4024 | Cable, T1, 22 AWG 2 pr individually shielded, plenum | FT | 500 | C-3 | Reel |
| TC-5001 | Connector, butt, gel filled, 19-26 AWG | EA | 900 | D-1 | Box of 100 |
| TC-5006 | Splice module, 25 pr, gel filled | EA | 8 | D-1 |   |
| TC-5012 | Closure re-entry kit, UG, w/ sealant and gaskets | KT | 2 | D-2 |   |
| TC-5014 | Closure, UG, size to 100 pr, complete | EA | 1 | D-2 |   |
| TC-5015 | Closure, aerial, size to 100 pr, complete | EA | 1 | D-2 |   |
| TC-5020 | Shield bond connector w/ braid | EA | 12 | D-3 |   |
| TC-5030 | Cable wipes / dry-out pads | PK | 10 | D-3 |   |
| TC-5040 | Cable tie, beam clamp and D-ring assortment | LOT | 1 | D-4 |   |
| TC-6001 | Tag, DO NOT USE | PK | 3 | E-1 |   |

## trouble\_tickets\_WOC\_open\_0219.xlsx

[Open the file](inputs/trouble_tickets_WOC_open_0219.xlsx) · Excel workbook, 8 KB

**Sheet: Open trouble tickets**

| Ticket | Opened | Reported by | Dept | Ext / service | Location | Pri (user) | Trouble reported | Desk notes | Status |
|---|---|---|---|---|---|---|---|---|---|
| INC0048117 | 2026-02-12 15:22 | Abigail Larson | Customer Accounting | 2064 | B1 2-135 | 3 | I can hear the cash office on my line clear as day, and they can hear me. Started this afternoon after the movers and the cabling people were in here shifting desks. | Furn. move 2nd fl 02/12, cabling contractor was in IDF 1-2. | Open - to Telecom |
| INC0048121 | 2026-02-13 06:31 | Facilities - cleaning supv | Facilities | 2155 | B1 Conf 3B | 4 | Conf room phone was blank, no light no tone at about 6:15 this morning. Did not go back to check. | Called ext 02/13 09:10, rang, answered OK. | Open - to Telecom |
| INC0048126 | 2026-02-13 09:05 | Cash office | Customer Accounting | 2071 | B1 2-137 | 2 | Other people's conversations on our phone. This is the cash office, not acceptable. | See also 2064? | Open - to Telecom |
| INC0048133 | 2026-02-13 13:40 | Amanda Hussain | Stores | 2248 | B2 Mezz M-201 | 3 | Loud hum on receiving phone, can barely hear dial tone. Racking installers were bolting uprights under the mezz Thurs/Fri. |   | Open - to Telecom |
| INC0048141 | 2026-02-13 16:20 | Frances Willis | Relay Lab | 2409 | B4 106 | 3 | Bad buzzing on the test desk phone all day, you can talk over it but only just. Was fine before the wind last night. Wall phone by the door has it too. | Wind advisory overnight 02/12-13. | Open - to Telecom |
| INC0048152 | 2026-02-15 18:10 | Guard desk | Security | 2702 | Gate 2 | 2 | Gate 2 phone is busy every time we call it. Walked out there, handset is hung up properly. No dial tone when you lift it. |   | Open - to Telecom |
| INC0048156 | 2026-02-16 07:12 | Crew chief, Line | Line Dept | 2342 | B3 108 | 2 | Static and hum, getting worse. Does this every thaw. | Prev tkts 03/2025, 12/2025 same ext - closed CC (came clear). | Open - to Telecom |
| INC0048160 | 2026-02-16 11:02 | Christopher Contreras | Fleet | 2318 | B3 Wash bay | 4 | Wash bay phone scratchy, cuts in and out, comes back if you bang the box. Volume low. |   | Open - to Telecom |
| INC0048165 | 2026-02-16 15:45 | Line foreman | Line Dept | 2347 | B3 109 | 2 | Phone rings once, stops, nobody there when I pick up. People say it sounds like I answered and hung up. |   | Open - to Telecom |
| INC0048171 | 2026-02-17 06:50 | Frances Willis | Relay Lab | 2405 | B4 104 | 3 | Bench phone dead. Worked Thursday. No dial tone, nothing. | Out for long wknd, not sure when it quit. | Open - to Telecom |
| INC0048173 | 2026-02-17 07:20 | Amanda Hussain | Stores | 2233 | B2 Dock door 6 | 3 | Dock 6 phone dead, busy if you call it. Somebody caught the column with a pallet Sat. |   | Open - to Telecom |
| INC0048174 | 2026-02-17 08:05 | Dispatch floor | System Dispatch | TRK GRP 2 | B1 PBX trunks | 1 | Outside calls choppy and some drop, in and out. Inside calls fine. Not every call. | PRI, ckt 34/HCGS/602118. Carrier tkt 7741903 opened 08:40. Carrier closed 02/18 13:05: looped NIU from CO, QRSS 60 min 0 errors, NTF to NIU. | Open - to Telecom |
| INC0048178 | 2026-02-17 09:15 | Meter shop | Meter Shop | 2422 | B4 124 | 3 | Test bench modem connects at 2400 or drops out partway through upload. Vendor says their end is ok. |   | Open - to Telecom |
| INC0048180 | 2026-02-17 09:48 | Abigail Larson | Customer Accounting | 2127 | B1 3-122 ws 4 | 3 | Phone at workstation 4 totally blank. Plugged ws 5's phone into this jack and it came right up. Put this one on ws 5's jack with ws 5's cord and still blank. |   | Open - to Telecom |
| INC0048187 | 2026-02-17 14:10 | Underground supv | Line Dept | 2342 | B3 108 | 3 | The crew chief's phone in 108 is unusable, buzzing. |   | Open - to Telecom |
| INC0048190 | 2026-02-17 15:30 | Amanda Hussain | Stores | 2209 | B2 110 will-call | 2 | Will-call window phone went dead after lunch. Customers standing here. |   | Open - to Telecom |
| INC0048196 | 2026-02-18 05:55 | David Papadakis | Facilities | 2931 | B3 Elec rm 100 | 1 | Bldg 3 fire panel in TROUBLE, "PHONE LINE 1 FAULT". Panel logged it 21:16 last night. Line 2 shows normal. |   | Open - to Telecom |
| INC0048198 | 2026-02-18 07:10 | Amanda Hussain | Stores | 2215 | B2 108 | 3 | Counter fax says NO DIAL TONE. What is going on with the phones down here? |   | Open - to Telecom |
| INC0048199 | 2026-02-18 07:25 | Crew ready rm | Line Dept | 2358 | B3 120 | 1 | Callout phone - dial tone won't go away when you dial, have to try 3 or 4 times. Hear other people faintly. Need this one for storm callout. |   | Open - to Telecom |
| INC0048202 | 2026-02-18 08:02 | 3rd fl receptionist | Admin Svcs | 2138 | B1 3-115 | 4 | Break room wall phone dead. |   | Open - to Telecom |
| INC0048205 | 2026-02-18 08:40 | Christopher Contreras | Fleet | 2336 | B3 144 | 3 | Parts window phone no dial tone since we opened. |   | Open - to Telecom |
| INC0048211 | 2026-02-18 11:15 | Customer Accounting | Customer Accounting | 2044 | B1 2-131 | 3 | Copier won't fax, "check phone line". Copier vendor plugged his own phone in the jack, no dial tone. Scan and print are ok. |   | Open - to Telecom |
