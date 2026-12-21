# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QL-TT42-SUM-01\_supplier\_test\_summary.pdf

[Open the file](inputs/QL-TT42-SUM-01_supplier_test_summary.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Quayline Systems. QL-TT42-SUM-01
Page 1
TideTrack 4.2 site test: supplier summary
Quayline Systems, Chelsea MA. Ref QL-TT42-SUM-01. 16 October 2026. Prepared by Raymond Patel, QA
Engineer.
For Harrow & Keane Seafood Co., Drydock Avenue, Boston. Contract SOW-2217.
1. Result
26 test cases were run at Drydock Avenue on 13 October 2026. 17 passed and 9 failed. TideTrack counted 1,014
of 1,021 expected cases and totes, which is 99.3%.
One failure (TC-05) is a display matter. The other eight are radio effects at the doors: strays picked up from the
next door, and wet product that did not read. None is a fault in the software.
2. The nine failures
Test
Expected
Counted
Our finding
Action
TC-05
24
24
Display. Leading zeros missing from tote serials.
Pad to seven digits in 4.2.1
TC-10
37
40
Strays. The three cases taken off stayed in range of
door 3.
RSSI floor
TC-11
44
41
Cross-read with door 3.
RSSI floor
TC-12
36
39
Strays from door 2.
RSSI floor
TC-13
38
37
RF miss. Load edge too close to door 4.
RSSI floor
TC-15
48
43
RF miss. Iced product.
RSSI floor, retune
TC-17
34
33
RF miss.
RSSI floor
TC-18
30
29
RF miss.
RSSI floor
TC-22
120
118
RF miss. High volume.
RSSI floor
3. Corrective action
We will raise the RSSI floor from -70 dBm to -62 dBm at all four doors. This removes the weak, unreliable reads
behind the eight radio failures. It is one value in the configuration file and takes effect at once. No software
change is needed and we do not consider a further site test necessary. With the new floor in place we expect all
eight to close and accuracy above 99.9%.
4. Request
We ask H&K to sign the acceptance certificate by Friday 30 October so that cutover can go ahead in the window
on Sunday 1 November. If the certificate is signed by that date Quayline will credit $9,500 against the final
invoice. Version 4.1 stays available under extended support until 31 January 2027 at $3,200 a month from
November.

--- page 2 of 2 ---
Quayline Systems. QL-TT42-SUM-01
Page 2
Annex A. Release notes, 4.2.0 build 4207 (extract)
Ref
Change
4.2-01
New web screen for dock supervisors. Works on the tablets.
4.2-02
Door screens show the running count in larger type.
4.2-03
GRAI-96 totes supported on mixed loads.
4.2-04
Returns booked from the same door screen as shipments.
4.2-05
Item database moved to the new storage engine. Lookups are about four times faster.
4.2-06
Passes are now settled as soon as they are seen, so the running count no longer lags the truck.
4.2-07
Read log export now includes the chip identifier.
4.2-08
ASN can be released automatically on a matching count.
4.2-09
Site clock setting simplified. site_utc_offset replaces site_tz.
4.2-10
Read profile can be set once for the site, with overrides by door.
4.2-11
Reader restart no longer needs a service restart.
4.2-12
Output file moves from XML to JSON.
4.2-13
Replay from file added to the test instance.
4.2-14
Fixed: pallet labels with extension digit 9 were rejected.
Annex B. Acceptance certificate (for signature)
Harrow & Keane Seafood Co. confirms that TideTrack 4.2 has completed site testing under SOW-2217 Schedule
C and is accepted for production use at Drydock Avenue.
For Harrow & Keane
For Quayline Systems
Name: Evelyn Martin, Chief Financial Officer
Signed: ______________________
Date: ______________________
Name: Gregory Bryant, Account Manager
Signed: ______________________
Date: ______________________
```

## RE\_TideTrack\_cutover\_dates.eml

[Open the file](inputs/RE_TideTrack_cutover_dates.eml) · email, 2 KB

```
From: Tammy Lucas <tlucas@harrowkeane.com>
To: Christina Franklin <cfranklin@harrowkeane.com>
Cc: Amanda Boyd <aboyd@harrowkeane.com>, Malia Simpson <msimpson@harrowkeane.com>, Hector Patterson <hpatterson@harrowkeane.com>
Date: Mon, 19 Oct 2026 16:41:08 -0400
Subject: RE: TideTrack cutover dates

Christina,

Shipping is fine with any Sunday up to and including 15 November. From Monday 16 November through Sunday 3 January nothing changes on the dock, same as every year. Thanksgiving week alone is about 100 loads a night.

If it goes in on the 1st, Hector will have two extra people on the doors that night and the Monday.

Tammy Lucas
Shipping Manager


From: Malia Simpson
Sent: Monday, October 19, 2026 2:15 PM
To: Christina Franklin; Tammy Lucas
Cc: Amanda Boyd; Hector Patterson
Subject: RE: TideTrack cutover dates

From the customer side: Bay State Grocers and Longwood Dining both book our ASN straight into stock and pay from it. Bay State charges us $150 for every ASN that doesn't match the truck. Today the supervisors check each load before the ASN goes. With 4.2 that only happens on the ones it holds.

Malia Simpson
Customer Accounts


From: Amanda Boyd
Sent: Monday, October 19, 2026 11:52 AM
To: Christina Franklin; Tammy Lucas
Cc: Malia Simpson; Hector Patterson
Subject: RE: TideTrack cutover dates

Nothing changes on the ERP side. It sends the door times and takes the results the way it does for 4.1. 4.1 can keep running as long as we need it. I would want the case serials right, since that is what we use to trace a lot back to the packer if there is a recall.

Amanda Boyd
IT and ERP


From: Christina Franklin
Sent: Monday, October 19, 2026 10:30 AM
To: Tammy Lucas; Amanda Boyd; Malia Simpson
Cc: Hector Patterson
Subject: TideTrack cutover dates

Quayline would like to cut over to 4.2 on Sunday 1 November. Is there anything on your side that gets in the way of that, or of a later date if we need one?

Christina
```

## SOW-2217\_Schedule\_C\_acceptance.pdf

[Open the file](inputs/SOW-2217_Schedule_C_acceptance.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SOW-2217 Schedule C. Harrow & Keane Seafood Co. and Quayline Systems
Page 1
SOW-2217, Schedule C: Testing and acceptance
Between Harrow & Keane Seafood Co. ("H&K") and Quayline Systems ("Quayline"). Upgrade of TideTrack to
version 4.2. Signed 2 June 2026.
C1. Site test
C1.1 Quayline loads the release on the test instance. H&K runs the site test at Drydock Avenue against functional
specification TT-FS-07.
C1.2 Reader logs, TideTrack output and load scans from the test are kept and are the record for deciding results.
C2. Faults
C2.1 Faults are graded by effect in production.
Grade
Meaning
Severity 1
A wrong item, serial, quantity, shipment, time or ship date is posted to the ERP or sent to a customer, and
nothing alerts H&K.
Severity 2
A wrong result that is held or alerted, and that dock staff can put right by hand before the paperwork goes.
Severity 3
Cosmetic, or an inconvenience with no wrong result.
C2.2 A wrong setting supplied by Quayline is a fault. A tag that could not be read at the door, a wrongly encoded
tag, or a mistake in the test script or in how the test was run is not.
C3. Measures
C3.1 Door read rate. Of all tagged cases and totes physically carried through a door in the test, the share whose
tag appears in the reader log at least once. Required: 99.5% or better.
C3.2 Software accuracy. For each shipment and receipt, list the case and tote identifiers TideTrack should have
reported from the reader log under the specification at the agreed site settings, and the identifiers it did report.
Accuracy is the number that match, divided by the number that match plus the number missing plus the number
wrongly reported, over the whole test. Required: 99.5% or better. Pallets are left out.
C4. Acceptance
C4.1 H&K signs the acceptance certificate when all of these are met:
(a) both measures in C3 are met;
(b) no Severity 1 fault is open;
(c) no more than two Severity 2 faults are open, each with a written workaround agreed by H&K;
(d) every requirement in TT-FS-07 has been shown to work by at least one test.
C4.2 The final 40% of the contract price ($46,800) falls due on signature. After signature, Severity 1 faults are
corrected free of charge for 60 days. All other corrections are charged at the day rate.
C5. Correction and retest
C5.1 Quayline delivers a corrected build to the test instance within 10 working days of H&K sending a written fault
list. The day the list is sent is not counted.
C5.2 H&K then has 3 working days to retest, starting on the working day after delivery.
C5.3 A changed setting is retested in the same way as a changed build.
C5.4 Working days are Monday to Friday, leaving out Massachusetts legal holidays.

--- page 2 of 2 ---
SOW-2217 Schedule C. Harrow & Keane Seafood Co. and Quayline Systems
Page 2
C6. Cutover
C6.1 Cutover takes place on a Sunday between 00:00 and 04:00, after the certificate is signed.
C6.2 If H&K does not accept the release, version 4.1 stays in production on existing terms.
```

## TT-FS-07\_functional\_spec\_issue4.docx

[Open the file](inputs/TT-FS-07_functional_spec_issue4.docx) · Word document, 40 KB

Document TT-FS-07, issue 4. Site: Harrow & Keane Seafood Co., Drydock Avenue, Boston. Prepared by Quayline Systems for H&K. Agreed 18 August 2026 by Raymond Patel (Quayline) and Amanda Boyd (H&K).

#### 1. What the system does

TideTrack reads the RFID tags on cases, pallets and returnable totes as they cross the four shipping doors at Drydock Avenue. It works out what left on which shipment and what came back, posts that to the ERP, and sends the customer an advance ship notice (ASN).

Every tag carries a GS1 EPC, 96 bits, under the Tag Data Standard. Cases carry SGTIN-96, pallets carry SSCC-96 and totes carry GRAI-96. The reader log holds the EPC as 24 hexadecimal characters.

#### 2. Site operation

The dock ships from 22:00 to 05:30, Sunday night through Friday night. A normal night is about 70 shipments, and 9 or 10 of them leave between 23:00 and midnight. Each door turns a truck roughly every 40 minutes, with a window of 15 to 30 minutes per shipment and a few minutes between windows. The dock is closed from 05:30 Saturday to 22:00 Sunday.

#### 3. Doors and readers

Doors 1 to 4 stand side by side at 12 ft centres. Each has one fixed UHF reader with four antennas, two facing the dock (inside) and two facing the trailer (outside). Which port faces which way is set in the configuration file, because door 4 was cabled from the trailer side.

| **Log column** | **Meaning**                                             |
|----------------|---------------------------------------------------------|
| seq            | Line number, in order of receipt                        |
| read_utc       | Time the reader saw the tag, from the reader clock, UTC |
| recv_utc       | Time TideTrack received the read, UTC                   |
| reader, ant    | Reader name and antenna port                            |
| epc            | Tag contents, hexadecimal                               |
| tid            | Chip identifier, read at the same time as the EPC       |
| rssi_dbm       | Signal strength. Closer to zero is stronger             |

#### 4. Requirements

Readers are kept on network time. Read time (read_utc) is the time that counts throughout this section.

##### FR-01 Reads stored during link loss

A reader that loses its network link stores its reads and sends them when the link returns. The result must be the same as if the link had never dropped. If the shipment has closed by then, its record is completed and posted again.

##### FR-02 RSSI floor

Reads weaker than the floor for that door are ignored.

##### FR-03 Passes

Reads of one tag at one door make up a single pass as long as no gap between reads is longer than the pass gap. A longer gap starts a new pass.

##### FR-04 Minimum reads

A pass counts only if it has at least the minimum number of reads left after FR-02.

##### FR-05 Direction

A pass that starts on an inside antenna and ends on an outside antenna is outbound. The reverse is inbound. A pass that starts and ends on the same side is not a movement and is not reported.

##### FR-06 Seen at two doors

A tag can be picked up at a neighbouring door. Where one tag has counting passes at two doors that overlap, or that start within the two-door window of each other, only the pass with the stronger peak RSSI is kept. The other is discarded. This is settled before direction is judged.

##### FR-07 Open shipment

An outbound pass goes on the shipment open at that door when the pass ended. The ERP sends door open and close times as local wall-clock time with no offset. TideTrack converts them using the site clock setting.

##### FR-08 Changes before close

A shipment holds what is on the truck when the door closes. A case or tote that goes out and comes back in before close comes off the shipment. If it goes out again it goes back on.

##### FR-09 Returns

On a receipt (type RET) an inbound pass is booked in. Outbound passes are listed as exceptions.

##### FR-10 Identifiers

Cases are reported as GTIN-14 and serial, pallets as SSCC-18, totes as GRAI and serial. The check digit is calculated. The serial is reported in full, as the decimal number encoded in the tag.

##### FR-11 One entry per identifier

An identifier appears once on a shipment however often it is read.

##### FR-12 Unknown tags

A tag that is not SGTIN-96, SSCC-96 or GRAI-96 goes on the exception list with its raw EPC. It is not counted.

##### FR-13 Close and ASN

At close, the number of cases and totes counted is compared with the order quantity. If they are equal the ASN is released to the customer without further review. If not, it is held and the dock supervisor is alerted.

##### FR-14 Times and ship date

Event times are reported in Boston local time (America/New_York) with the UTC offset. Ship date is the local calendar date on which the shipment left.

##### FR-15 Posting time

Each shipment is posted within 60 seconds of close.

##### FR-16 Restart

After a reader or service restart, counting resumes without operator action.

#### 5. Site settings

Agreed values for Drydock Avenue, all four doors.

| **Setting**      | **Value** | **Used by** |
|------------------|-----------|-------------|
| RSSI floor       | -70 dBm   | FR-02       |
| Pass gap         | 20 s      | FR-03       |
| Minimum reads    | 3         | FR-04       |
| Two-door window  | 10 s      | FR-06       |
| ASN auto-release | On        | FR-13       |

#### 6. Output

The output file lists each shipment with its order quantity, counted quantity, ASN status, pallets, and cases and totes. The time on each line is the end of the pass that put it there. Counted quantity is cases plus totes. Pallets are listed but not counted. Anything TideTrack saw move and could not place is under exceptions.

#### 7. Replay

The test instance can run from files in place of live readers. It takes a reader log and a dock schedule, as CSV with the same columns and formats as the live ones, and writes the normal output file. Lines in the log must be in order of receipt. Any date can be used. Replay gives the same output as the live run from the same reads.

#### 8. Issue history

| **Issue** | **Date**       | **Change**                                                      |
|-----------|----------------|-----------------------------------------------------------------|
| 1         | 12 May 2026    | First draft                                                     |
| 2         | 9 June 2026    | Returns added (FR-09)                                           |
| 3         | 21 July 2026   | Minimum reads at site changed from 5 to 3 after the door survey |
| 4         | 18 August 2026 | Replay section added. Agreed                                    |

## TT42\_site\_test\_results.xlsx

[Open the file](inputs/TT42_site_test_results.xlsx) · Excel workbook, 9 KB

**Sheet: Results**

| TideTrack 4.2 site test, Drydock Avenue, 13 October 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Build 4.2.0 (4207). Run by Mason Yoshida, witnessed by Raymond Patel (Quayline). Result is expected count against TideTrack count. |   |   |   |   |   |   |   |   |   |
| Test case | Title | Requirement | Door | Shipment | What to do | Expected count | TideTrack count | Result | Comment |
| TC-01 | Single mixed pallet out | FR-03, FR-05, FR-07 | 1 | SH-88101 | Run one mixed pallet out through door 1 at walking pace. | 36 | 36 | PASS | Count right. |
| TC-02 | Two pallets, one shipment | FR-07, FR-11 | 2 | SH-88102 | Run two pallets out about 8 min apart. | 64 | 64 | PASS | Both pallets on the one shipment. |
| TC-03 | Domestic suppliers | FR-10 | 1 | SH-88103 | Mixed pallet of Annisquam and Fairhaven cases. | 30 | 30 | PASS | GTINs spot-checked on screen, OK. |
| TC-04 | Mixed load with imports | FR-10, FR-13 | 3 | SH-88104 | Mixed pallet including Canadian and Icelandic cases. | 28 | 28 | PASS | Count right, ASN released. |
| TC-05 | Totes out | FR-10, FR-11 | 1 | SH-88105 | 24 totes on a dolly. Match output serials to tote register. | 24 | 24 | FAIL | Count right but 0 of 24 serials match the register. Output shows 4381, register has 0004381 and so on. |
| TC-06 | Totes returned | FR-09 | 2 | RC-40221 | Bring 22 empties back in. | 22 | 22 | PASS | OK. |
| TC-07 | Pallet parked by open door | FR-05 | 1 | SH-88107 | Park a loaded pallet just inside for 10 min. Do not load it. | 0 | 0 | PASS | Nothing counted. Good. |
| TC-08 | Stop in the doorway | FR-03, FR-05 | 2 | SH-88108 | Stop the jack on the door line for 45 s, then carry on. | 32 | 32 | PASS | OK. |
| TC-09 | Out, back for restack, out again | FR-08 | 1 | SH-88109 | Take pallet out, bring back, restack, take out again. | 24 | 24 | PASS | 24, no double count. |
| TC-10 | Part load taken back off | FR-08, FR-13 | 3 | SH-88110 | Load 40. Take 3 cases back off before close. | 37 | 40 | FAIL | Screen still says 40 after the 3 came off. |
| TC-11 | Two doors at once (a) | FR-06 | 2 | SH-88111 | Load doors 2 and 3 in the same window. | 44 | 41 | FAIL | 3 short. See TC-12. |
| TC-12 | Two doors at once (a) | FR-06 | 3 | SH-88112 | As TC-11. | 36 | 39 | FAIL | 3 over. |
| TC-13 | Two doors at once (b) | FR-06 | 3 | SH-88113 | Load doors 3 and 4 in the same window. | 38 | 37 | FAIL | 1 short. |
| TC-14 | Two doors at once (b) | FR-06 | 4 | SH-88114 | As TC-13. | 42 | 42 | PASS | Count right, ASN released. |
| TC-15 | Iced product, door 4 | FR-02, FR-04 | 4 | SH-88115 | Fresh fillet and loin, iced, 48 on one pallet. | 48 | 43 | FAIL | 5 short. |
| TC-16 | Iced product, door 1 | FR-02, FR-04 | 1 | SH-88116 | Same build as TC-15 at door 1. | 48 | 48 | PASS | OK. |
| TC-17 | Single supplier pallet | FR-11 | 1 | SH-88117 | Fairhaven scallops, one pallet. | 34 | 33 | FAIL | 1 short. |
| TC-18 | Single item pallet | FR-11 | 2 | SH-88118 | Pollock, one pallet. | 30 | 29 | FAIL | 1 short. |
| TC-19 | Reader loses network mid-load | FR-01 | 4 | SH-88119, SH-88120 | Pull the door 4 network lead during the first shipment. Plug back in. Confirm no reads lost. | 78 | 78 | PASS | 26 + 52 = 78. Nothing lost. |
| TC-20 | Reader power cycle | FR-16 | 1 | SH-88121 | Power cycle the door 1 reader, wait for green, run pallet. | 26 | 26 | PASS | OK. |
| TC-21 | Tags that are not ours | FR-12 | 2 | SH-88122 | Pallet with 3 non-GS1 tags stuck on. | 24 | 24 | PASS | 24 counted, 3 listed as unknown. |
| TC-22 | High volume | FR-04, FR-07 | 1 | SH-88123 | 4 pallets, 120 cases. | 120 | 118 | FAIL | 2 short. |
| TC-23 | Posting time | FR-15 | All | All | Check posted time against close for every shipment. | n/a | n/a | PASS | Slowest 37 s. |
| TC-24 | Times and ship date | FR-14 | All | All | Compare event times with wall clock at the door. Check ship date. | n/a | n/a | PASS | Matches wall clock. Ship date right on all. |
| TC-25 | All four doors | FR-06, FR-07 | 1-4 | SH-88125 to SH-88128 | Load all four doors in the same window. | 124 | 124 | PASS | 30 / 32 / 28 / 34. All four right, all released. |
| TC-26 | Cases and totes together | FR-10, FR-11 | 3 | SH-88129 | 20 cases, 12 totes. | 32 | 32 | PASS | OK. |
|   |   |   |   |   |   |   | Passed | 17 |   |
|   |   |   |   |   |   |   | Failed | 9 |   |

**Sheet: Requirement cover**

| Requirement | Title | Test cases |
|---|---|---|
| FR-01 | Reads stored during link loss | TC-19 |
| FR-02 | RSSI floor | TC-15, TC-16 |
| FR-03 | Passes | TC-01, TC-08 |
| FR-04 | Minimum reads | TC-15, TC-16, TC-22 |
| FR-05 | Direction | TC-01, TC-07, TC-08 |
| FR-06 | Seen at two doors | TC-11, TC-12, TC-13, TC-14, TC-25 |
| FR-07 | Open shipment | TC-01, TC-02, TC-22, TC-25 |
| FR-08 | Changes before close | TC-09, TC-10 |
| FR-09 | Returns | TC-06 |
| FR-10 | Identifiers | TC-03, TC-04, TC-05, TC-26 |
| FR-11 | One entry per identifier | TC-02, TC-05, TC-17, TC-18, TC-26 |
| FR-12 | Unknown tags | TC-21 |
| FR-13 | Close and ASN | TC-04, TC-10 |
| FR-14 | Times and ship date | TC-24 |
| FR-15 | Posting time | TC-23 |
| FR-16 | Restart | TC-20 |

## dock\_schedule\_2026-10-13.csv

[Open the file](inputs/dock_schedule_2026-10-13.csv) · CSV table, 3 KB

| shipment | type | door | ship\_to | open\_local | close\_local | order\_qty | erp\_order | trailer |
|---|---|---|---|---|---|---|---|---|
| SH-88101 | SHIP | 1 | Copley Raw Bar | 10/13/2026 10:05 | 10/13/2026 10:20 | 36 | SO-553170 | TRL 114 |
| SH-88102 | SHIP | 2 | Bay State Grocers, Dorchester DC | 10/13/2026 10:22 | 10/13/2026 10:45 | 64 | SO-553173 | TRL 208 |
| SH-88103 | SHIP | 1 | Union Oyster Counter | 10/13/2026 10:48 | 10/13/2026 11:05 | 30 | SO-553176 | TRL 114 |
| SH-88104 | SHIP | 3 | Maverick Street Kitchen | 10/13/2026 11:08 | 10/13/2026 11:24 | 28 | SO-553179 | TRL 131 |
| SH-88105 | SHIP | 1 | Neponset Catering | 10/13/2026 11:28 | 10/13/2026 11:42 | 24 | SO-553182 | TRL 114 |
| RC-40221 | RET | 2 | Returns, Neponset Catering | 10/13/2026 11:45 | 10/13/2026 12:00 | 22 | RMA-7718 | TRL 208 |
| SH-88107 | SHIP | 1 | Copley Raw Bar | 10/13/2026 12:40 | 10/13/2026 12:55 | 20 | SO-553188 | TRL 114 |
| SH-88108 | SHIP | 2 | Union Oyster Counter | 10/13/2026 12:58 | 10/13/2026 13:15 | 32 | SO-553191 | TRL 208 |
| SH-88109 | SHIP | 1 | Maverick Street Kitchen | 10/13/2026 13:18 | 10/13/2026 13:40 | 24 | SO-553194 | TRL 114 |
| SH-88110 | SHIP | 3 | Bay State Grocers, Dorchester DC | 10/13/2026 13:42 | 10/13/2026 14:05 | 40 | SO-553197 | TRL 131 |
| SH-88111 | SHIP | 2 | Bay State Grocers, Dorchester DC | 10/13/2026 14:10 | 10/13/2026 14:35 | 44 | SO-553200 | TRL 208 |
| SH-88112 | SHIP | 3 | Seaport Hotel Commissary | 10/13/2026 14:10 | 10/13/2026 14:35 | 36 | SO-553203 | TRL 131 |
| SH-88113 | SHIP | 3 | Seaport Hotel Commissary | 10/13/2026 14:40 | 10/13/2026 15:05 | 38 | SO-553206 | TRL 131 |
| SH-88114 | SHIP | 4 | Longwood Dining Services | 10/13/2026 14:40 | 10/13/2026 15:05 | 42 | SO-553209 | TRL 219 |
| SH-88115 | SHIP | 4 | Longwood Dining Services | 10/13/2026 15:10 | 10/13/2026 15:25 | 48 | SO-553212 | TRL 219 |
| SH-88116 | SHIP | 1 | Copley Raw Bar | 10/13/2026 15:12 | 10/13/2026 15:30 | 48 | SO-553215 | TRL 114 |
| SH-88117 | SHIP | 1 | Union Oyster Counter | 10/13/2026 15:35 | 10/13/2026 15:50 | 34 | SO-553218 | TRL 114 |
| SH-88118 | SHIP | 2 | Neponset Catering | 10/13/2026 15:52 | 10/13/2026 16:05 | 30 | SO-553221 | TRL 208 |
| SH-88119 | SHIP | 4 | Bay State Grocers, Dorchester DC | 10/13/2026 16:05 | 10/13/2026 16:24 | 48 | SO-553224 | TRL 219 |
| SH-88120 | SHIP | 4 | Maverick Street Kitchen | 10/13/2026 16:26 | 10/13/2026 16:45 | 30 | SO-553227 | TRL 219 |
| SH-88121 | SHIP | 1 | Copley Raw Bar | 10/13/2026 16:50 | 10/13/2026 17:05 | 26 | SO-553230 | TRL 114 |
| SH-88122 | SHIP | 2 | Union Oyster Counter | 10/13/2026 17:08 | 10/13/2026 17:22 | 24 | SO-553233 | TRL 208 |
| SH-88123 | SHIP | 1 | Bay State Grocers, Dorchester DC | 10/13/2026 17:25 | 10/13/2026 17:50 | 120 | SO-553236 | TRL 114 |
| SH-88125 | SHIP | 1 | Copley Raw Bar | 10/13/2026 17:55 | 10/13/2026 18:25 | 30 | SO-553239 | TRL 114 |
| SH-88126 | SHIP | 2 | Neponset Catering | 10/13/2026 17:55 | 10/13/2026 18:25 | 32 | SO-553242 | TRL 208 |
| SH-88127 | SHIP | 3 | Seaport Hotel Commissary | 10/13/2026 17:55 | 10/13/2026 18:25 | 28 | SO-553245 | TRL 131 |
| SH-88128 | SHIP | 4 | Longwood Dining Services | 10/13/2026 17:55 | 10/13/2026 18:25 | 34 | SO-553248 | TRL 219 |
| SH-88129 | SHIP | 3 | Neponset Catering | 10/13/2026 18:30 | 10/13/2026 18:45 | 32 | SO-553251 | TRL 131 |

## item\_and\_tote\_master.xlsx

[Open the file](inputs/item_and_tote_master.xlsx) · Excel workbook, 17 KB

**Sheet: Items**

| Item and tag master. Extract 09 Oct 2026, Amanda Boyd |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Item | Description | Pack | Packed by | GS1 company prefix | Case GTIN-14 | Cases per week (12-wk avg) | Case serial format |
| HK-1010 | Haddock fillet, skin-on | 10 lb | Harrow &amp; Keane own pack | 0748213 | 10748213101042 | 1460 | 9 digits, running number |
| HK-1012 | Haddock fillet, skinless | 10 lb | Harrow &amp; Keane own pack | 0748213 | 10748213101288 | 980 | 9 digits, running number |
| HK-1034 | Cod loin, fresh | 10 lb | Harrow &amp; Keane own pack | 0748213 | 10748213103404 | 720 | 9 digits, running number |
| HK-1051 | Pollock fillet | 10 lb | Harrow &amp; Keane own pack | 0748213 | 10748213105170 | 655 | 9 digits, running number |
| HK-1077 | Grey sole fillet | 5 lb | Harrow &amp; Keane own pack | 0748213 | 10748213107716 | 310 | 9 digits, running number |
| HK-1102 | Monkfish tail | 10 lb | Harrow &amp; Keane own pack | 0748213 | 10748213110259 | 185 | 9 digits, running number |
| HK-1140 | Chowder mix, frozen | 4 x 5 lb | Harrow &amp; Keane own pack | 0748213 | 10748213114073 | 540 | 9 digits, running number |
| HK-1163 | Swordfish loin | 15 lb avg | Harrow &amp; Keane own pack | 0748213 | 10748213116367 | 265 | 9 digits, running number |
| AN-2005 | Littleneck clams, 100 ct | bag in case | Annisquam Shellfish Packers, Gloucester MA | 081739402 | 10817394022054 | 390 | 8 digits, running number |
| AN-2011 | Oysters, Cape select, 100 ct | case | Annisquam Shellfish Packers, Gloucester MA | 081739402 | 10817394022115 | 420 | 8 digits, running number |
| FF-3002 | Sea scallop U10, dry | 8 lb tub x 2 | Fairhaven Fillet Works, New Bedford MA | 0860014725 | 10860014725026 | 515 | 6 digits, running number |
| FF-3007 | Sea scallop 10/20, dry | 8 lb tub x 2 | Fairhaven Fillet Works, New Bedford MA | 0860014725 | 10860014725071 | 605 | 6 digits, running number |
| SK-4001 | Cod loin, Iceland, MAP | 5 kg | Skerjagrandi Seafood ehf., Reykjavik, Iceland | 5694417 | 15694417040012 | 870 | 11 digits, YYDDDLLNNNN |
| SK-4006 | Haddock portion, Iceland, MAP | 5 kg | Skerjagrandi Seafood ehf., Reykjavik, Iceland | 5694417 | 15694417040067 | 410 | 11 digits, YYDDDLLNNNN |
| SK-4019 | Arctic char fillet | 5 kg | Skerjagrandi Seafood ehf., Reykjavik, Iceland | 5694417 | 15694417040197 | 235 | 11 digits, YYDDDLLNNNN |
| NL-5003 | Salmon side, trim D, pin-bone out | 10 kg | Nordvik Laks AS, Bergen, Norway | 70385216 | 17038521650039 | 1120 | 12 digits, 1YYDDDLLNNNN |
| NL-5008 | Salmon portion 6 oz | 5 kg | Nordvik Laks AS, Bergen, Norway | 70385216 | 17038521650084 | 340 | 12 digits, 1YYDDDLLNNNN |
| DB-6001 | Sea scallop 20/30, IQF | 2 x 5 lb | Digby Neck Scallops Ltd., Digby NS, Canada | 7540193 | 17540193060011 | 280 | 10 digits, YYDDDLNNNN |
| DB-6004 | Bay scallop, frozen | 6 x 5 lb | Digby Neck Scallops Ltd., Digby NS, Canada | 7540193 | 17540193060042 | 145 | 10 digits, YYDDDLNNNN |
| PB-7001 | Lobster meat, CK, frozen | 6 x 2 lb | Penobscot Lobster Pound, Belfast ME | 0863019 | 10863019070016 | 330 | 7 digits, running number |
| PB-7004 | Lobster tail 4 oz | 10 lb | Penobscot Lobster Pound, Belfast ME | 0863019 | 10863019070047 | 190 | 7 digits, running number |

**Sheet: Tote register**

| Type | Description | GRAI | Tote serial | Status | Tagged |
|---|---|---|---|---|---|
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004290 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004291 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004292 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004293 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004294 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004295 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004296 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004297 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004298 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004299 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004300 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004301 | Lost | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004302 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004303 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004304 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004305 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004306 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004307 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004308 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004309 | Repair | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004310 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004311 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004312 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004313 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004314 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004315 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004316 | Repair | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004317 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004318 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004319 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004320 | Lost | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004321 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004322 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004323 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004324 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004325 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004326 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004327 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004328 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004329 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004330 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004331 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004332 | Lost | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004333 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004334 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004335 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004336 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004337 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004338 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004339 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004340 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004341 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004342 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004343 | In service | 2024-09 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004344 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004345 | In service | 2025-11 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004346 | In service | 2024-03 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004347 | In service | 2025-02 |
| TB60 | Insulated tote 60 L, blue | 00748213100451 | 0004348 | In service | 2024-09 |

… (322 more rows in the original file)

## load\_sheets\_2026-10-13.xlsx

[Open the file](inputs/load_sheets_2026-10-13.xlsx) · Excel workbook, 53 KB

**Sheet: Load scans**

| Test case | Shipment | Pallet SSCC | Line | Item | Description | GTIN / GRAI on label | Serial on label | Scanned |
|---|---|---|---|---|---|---|---|---|
| TC-01 | SH-88101 | 007482130041077323 | 1 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913311 | 09:48:03 |
| TC-01 | SH-88101 | 007482130041077323 | 2 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913312 | 09:48:07 |
| TC-01 | SH-88101 | 007482130041077323 | 3 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913313 | 09:48:10 |
| TC-01 | SH-88101 | 007482130041077323 | 4 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913314 | 09:48:13 |
| TC-01 | SH-88101 | 007482130041077323 | 5 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913315 | 09:48:15 |
| TC-01 | SH-88101 | 007482130041077323 | 6 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913316 | 09:48:19 |
| TC-01 | SH-88101 | 007482130041077323 | 7 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913319 | 09:48:22 |
| TC-01 | SH-88101 | 007482130041077323 | 8 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913322 | 09:48:25 |
| TC-01 | SH-88101 | 007482130041077323 | 9 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913323 | 09:48:27 |
| TC-01 | SH-88101 | 007482130041077323 | 10 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913325 | 09:48:29 |
| TC-01 | SH-88101 | 007482130041077323 | 11 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913326 | 09:48:33 |
| TC-01 | SH-88101 | 007482130041077323 | 12 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913327 | 09:48:34 |
| TC-01 | SH-88101 | 007482130041077323 | 13 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913330 | 09:48:38 |
| TC-01 | SH-88101 | 007482130041077323 | 14 | HK-1010 | Haddock fillet, skin-on | 10748213101042 | 482913333 | 09:48:42 |
| TC-01 | SH-88101 | 007482130041077323 | 15 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913334 | 09:48:45 |
| TC-01 | SH-88101 | 007482130041077323 | 16 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913335 | 09:48:46 |
| TC-01 | SH-88101 | 007482130041077323 | 17 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913336 | 09:48:51 |
| TC-01 | SH-88101 | 007482130041077323 | 18 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913337 | 09:48:55 |
| TC-01 | SH-88101 | 007482130041077323 | 19 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913340 | 09:48:58 |
| TC-01 | SH-88101 | 007482130041077323 | 20 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913341 | 09:49:00 |
| TC-01 | SH-88101 | 007482130041077323 | 21 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913342 | 09:49:03 |
| TC-01 | SH-88101 | 007482130041077323 | 22 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913343 | 09:49:07 |
| TC-01 | SH-88101 | 007482130041077323 | 23 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913346 | 09:49:09 |
| TC-01 | SH-88101 | 007482130041077323 | 24 | HK-1034 | Cod loin, fresh | 10748213103404 | 482913347 | 09:49:13 |
| TC-01 | SH-88101 | 007482130041077323 | 25 | HK-1163 | Swordfish loin | 10748213116367 | 482913349 | 09:49:15 |
| TC-01 | SH-88101 | 007482130041077323 | 26 | HK-1163 | Swordfish loin | 10748213116367 | 482913350 | 09:49:19 |
| TC-01 | SH-88101 | 007482130041077323 | 27 | HK-1163 | Swordfish loin | 10748213116367 | 482913351 | 09:49:23 |
| TC-01 | SH-88101 | 007482130041077323 | 28 | HK-1163 | Swordfish loin | 10748213116367 | 482913352 | 09:49:27 |
| TC-01 | SH-88101 | 007482130041077323 | 29 | HK-1163 | Swordfish loin | 10748213116367 | 482913353 | 09:49:31 |
| TC-01 | SH-88101 | 007482130041077323 | 30 | HK-1163 | Swordfish loin | 10748213116367 | 482913354 | 09:49:33 |
| TC-01 | SH-88101 | 007482130041077323 | 31 | HK-1163 | Swordfish loin | 10748213116367 | 482913355 | 09:49:36 |
| TC-01 | SH-88101 | 007482130041077323 | 32 | HK-1163 | Swordfish loin | 10748213116367 | 482913356 | 09:49:39 |
| TC-01 | SH-88101 | 007482130041077323 | 33 | HK-1163 | Swordfish loin | 10748213116367 | 482913357 | 09:49:41 |
| TC-01 | SH-88101 | 007482130041077323 | 34 | HK-1163 | Swordfish loin | 10748213116367 | 482913358 | 09:49:43 |
| TC-01 | SH-88101 | 007482130041077323 | 35 | HK-1163 | Swordfish loin | 10748213116367 | 482913359 | 09:49:46 |
| TC-01 | SH-88101 | 007482130041077323 | 36 | HK-1163 | Swordfish loin | 10748213116367 | 482913360 | 09:49:49 |
| TC-02 | SH-88102 | 007482130041077330 | 1 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913361 | 10:04:04 |
| TC-02 | SH-88102 | 007482130041077330 | 2 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913362 | 10:04:08 |
| TC-02 | SH-88102 | 007482130041077330 | 3 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913364 | 10:04:12 |
| TC-02 | SH-88102 | 007482130041077330 | 4 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913365 | 10:04:16 |
| TC-02 | SH-88102 | 007482130041077330 | 5 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913366 | 10:04:18 |
| TC-02 | SH-88102 | 007482130041077330 | 6 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913367 | 10:04:22 |
| TC-02 | SH-88102 | 007482130041077330 | 7 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913370 | 10:04:26 |
| TC-02 | SH-88102 | 007482130041077330 | 8 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913371 | 10:04:27 |
| TC-02 | SH-88102 | 007482130041077330 | 9 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913372 | 10:04:31 |
| TC-02 | SH-88102 | 007482130041077330 | 10 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913375 | 10:04:35 |
| TC-02 | SH-88102 | 007482130041077330 | 11 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913376 | 10:04:40 |
| TC-02 | SH-88102 | 007482130041077330 | 12 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913377 | 10:04:43 |
| TC-02 | SH-88102 | 007482130041077330 | 13 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913378 | 10:04:45 |
| TC-02 | SH-88102 | 007482130041077330 | 14 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913379 | 10:04:47 |
| TC-02 | SH-88102 | 007482130041077330 | 15 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913380 | 10:04:51 |
| TC-02 | SH-88102 | 007482130041077330 | 16 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913381 | 10:04:53 |
| TC-02 | SH-88102 | 007482130041077330 | 17 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913382 | 10:04:58 |
| TC-02 | SH-88102 | 007482130041077330 | 18 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913383 | 10:05:02 |
| TC-02 | SH-88102 | 007482130041077330 | 19 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913384 | 10:05:05 |
| TC-02 | SH-88102 | 007482130041077330 | 20 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913385 | 10:05:08 |
| TC-02 | SH-88102 | 007482130041077330 | 21 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913387 | 10:05:10 |
| TC-02 | SH-88102 | 007482130041077330 | 22 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913388 | 10:05:14 |
| TC-02 | SH-88102 | 007482130041077330 | 23 | HK-1012 | Haddock fillet, skinless | 10748213101288 | 482913389 | 10:05:18 |

… (985 more rows in the original file)

**Sheet: Pallet labels**

| Test case | Shipment | Pallet SSCC | Label printed |
|---|---|---|---|
| TC-01 | SH-88101 | 007482130041077323 | 10/13/2026 |
| TC-02 | SH-88102 | 007482130041077330 | 10/13/2026 |
| TC-02 | SH-88102 | 007482130041077347 | 10/13/2026 |
| TC-03 | SH-88103 | 007482130041077354 | 10/13/2026 |
| TC-04 | SH-88104 | 007482130041077378 | 10/13/2026 |
| TC-07 | SH-88107 | 007482130041077392 | 10/13/2026 |
| TC-08 | SH-88108 | 007482130041077415 | 10/13/2026 |
| TC-09 | SH-88109 | 007482130041077439 | 10/13/2026 |
| TC-10 | SH-88110 | 007482130041077453 | 10/13/2026 |
| TC-11 | SH-88111 | 007482130041077460 | 10/13/2026 |
| TC-12 | SH-88112 | 007482130041077484 | 10/13/2026 |
| TC-13 | SH-88113 | 007482130041077507 | 10/13/2026 |
| TC-14 | SH-88114 | 007482130041077514 | 10/13/2026 |
| TC-15 | SH-88115 | 007482130041077521 | 10/13/2026 |
| TC-16 | SH-88116 | 007482130041077538 | 10/13/2026 |
| TC-17 | SH-88117 | 007482130041077552 | 10/13/2026 |
| TC-18 | SH-88118 | 007482130041077576 | 10/13/2026 |
| TC-19 | SH-88119 | 007482130041077583 | 10/13/2026 |
| TC-19 | SH-88119 | 007482130041077590 | 10/13/2026 |
| TC-19 | SH-88120 | 007482130041077613 | 10/13/2026 |
| TC-20 | SH-88121 | 007482130041077637 | 10/13/2026 |
| TC-21 | SH-88122 | 007482130041077651 | 10/13/2026 |
| TC-22 | SH-88123 | 007482130041077668 | 10/13/2026 |
| TC-22 | SH-88123 | 007482130041077682 | 10/13/2026 |
| TC-22 | SH-88123 | 007482130041077699 | 10/13/2026 |
| TC-22 | SH-88123 | 007482130041077705 | 10/13/2026 |
| TC-25 | SH-88125 | 007482130041077712 | 10/13/2026 |
| TC-25 | SH-88126 | 007482130041077736 | 10/13/2026 |
| TC-25 | SH-88127 | 007482130041077743 | 10/13/2026 |
| TC-25 | SH-88128 | 007482130041077750 | 10/13/2026 |
| TC-26 | SH-88129 | 007482130041077767 | 10/13/2026 |

## reader\_log\_2026-10-13.csv

[Open the file](inputs/reader_log_2026-10-13.csv) · CSV table, 1.8 MB

| seq | read\_utc | recv\_utc | reader | ant | epc | tid | rssi\_dbm |
|---|---|---|---|---|---|---|---|
| 1 | 2026-10-13T14:13:14.057748Z | 2026-10-13T14:13:14.138Z | RDR-D1 | 2 | 30542DAAD46D05001CC8AC4C | E280116060000206EF42B97F | -74.5 |
| 2 | 2026-10-13T14:13:14.866187Z | 2026-10-13T14:13:14.916Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC2E | E2801160600002053656A173 | -74.5 |
| 3 | 2026-10-13T14:13:14.954405Z | 2026-10-13T14:13:15.008Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC1F | E280116060000205565A95D2 | -73.0 |
| 4 | 2026-10-13T14:13:14.964854Z | 2026-10-13T14:13:15.078Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC4A | E280116060000213EBE5DA99 | -72.0 |
| 5 | 2026-10-13T14:13:15.063828Z | 2026-10-13T14:13:15.145Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC24 | E280116060000204A0D27E76 | -73.0 |
| 6 | 2026-10-13T14:13:15.137229Z | 2026-10-13T14:13:15.207Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC36 | E2801160600002137A3FEBB8 | -72.5 |
| 7 | 2026-10-13T14:13:15.164552Z | 2026-10-13T14:13:15.228Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC49 | E28011606000020536EEB29A | -41.5 |
| 8 | 2026-10-13T14:13:15.265084Z | 2026-10-13T14:13:15.311Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC3D | E28011606000020669144A37 | -73.0 |
| 9 | 2026-10-13T14:13:15.303541Z | 2026-10-13T14:13:15.433Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC48 | E280116060000205D62020C9 | -74.5 |
| 10 | 2026-10-13T14:13:15.347705Z | 2026-10-13T14:13:15.434Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC43 | E2801160600002042E4C8B4B | -74.0 |
| 11 | 2026-10-13T14:13:15.404762Z | 2026-10-13T14:13:15.557Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC3E | E280116060000213A767EE58 | -57.0 |
| 12 | 2026-10-13T14:13:15.406838Z | 2026-10-13T14:13:15.558Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC1F | E280116060000205565A95D2 | -45.5 |
| 13 | 2026-10-13T14:13:15.414179Z | 2026-10-13T14:13:15.559Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC39 | E280116060000213DA80A7BF | -73.0 |
| 14 | 2026-10-13T14:13:15.462710Z | 2026-10-13T14:13:15.560Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC4C | E280116060000206EF42B97F | -57.5 |
| 15 | 2026-10-13T14:13:15.467961Z | 2026-10-13T14:13:15.573Z | RDR-D1 | 2 | 30542DAAD46D05001CC8AC4B | E28011606000021350A640FA | -60.5 |
| 16 | 2026-10-13T14:13:15.557033Z | 2026-10-13T14:13:15.633Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC2A | E280116060000206D470F66D | -73.5 |
| 17 | 2026-10-13T14:13:15.564968Z | 2026-10-13T14:13:15.695Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC2D | E2801160600002067CDB3D09 | -74.5 |
| 18 | 2026-10-13T14:13:15.567811Z | 2026-10-13T14:13:15.696Z | RDR-D1 | 2 | 30542DAAD46D05001CC8AC4A | E280116060000213EBE5DA99 | -46.0 |
| 19 | 2026-10-13T14:13:15.636972Z | 2026-10-13T14:13:15.794Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC37 | E2801160600002051012A4FC | -71.5 |
| 20 | 2026-10-13T14:13:15.720010Z | 2026-10-13T14:13:15.843Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC1F | E280116060000205565A95D2 | -52.5 |
| 21 | 2026-10-13T14:13:15.770270Z | 2026-10-13T14:13:15.854Z | RDR-D1 | 2 | 30542DAAD46D05001CC8AC47 | E280116060000206F8458E59 | -72.5 |
| 22 | 2026-10-13T14:13:15.839106Z | 2026-10-13T14:13:15.990Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC32 | E280116060000204AFB2053C | -51.0 |
| 23 | 2026-10-13T14:13:15.856894Z | 2026-10-13T14:13:16.009Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC3F | E2801160600002130F5D48C6 | -56.5 |
| 24 | 2026-10-13T14:13:15.912314Z | 2026-10-13T14:13:16.038Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC3D | E28011606000020669144A37 | -50.5 |
| 25 | 2026-10-13T14:13:15.984925Z | 2026-10-13T14:13:16.134Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC48 | E280116060000205D62020C9 | -55.0 |
| 26 | 2026-10-13T14:13:15.998014Z | 2026-10-13T14:13:16.135Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC21 | E280116060000205296A8646 | -52.0 |
| 27 | 2026-10-13T14:13:16.014968Z | 2026-10-13T14:13:16.159Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC20 | E280116060000206B8ECE7A4 | -73.0 |
| 28 | 2026-10-13T14:13:16.058615Z | 2026-10-13T14:13:16.163Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC1F | E280116060000205565A95D2 | -45.5 |
| 29 | 2026-10-13T14:13:16.120216Z | 2026-10-13T14:13:16.212Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC24 | E280116060000204A0D27E76 | -51.5 |
| 30 | 2026-10-13T14:13:16.124202Z | 2026-10-13T14:13:16.213Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC36 | E2801160600002137A3FEBB8 | -49.5 |
| 31 | 2026-10-13T14:13:16.139455Z | 2026-10-13T14:13:16.214Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC1F | E280116060000205565A95D2 | -49.5 |
| 32 | 2026-10-13T14:13:16.146729Z | 2026-10-13T14:13:16.290Z | RDR-D1 | 2 | 30542DAAD46D05001CC8AC47 | E280116060000206F8458E59 | -52.5 |
| 33 | 2026-10-13T14:13:16.147820Z | 2026-10-13T14:13:16.291Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC22 | E280116060000204D33D0C63 | -52.5 |
| 34 | 2026-10-13T14:13:16.159006Z | 2026-10-13T14:13:16.292Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC36 | E2801160600002137A3FEBB8 | -58.5 |
| 35 | 2026-10-13T14:13:16.164862Z | 2026-10-13T14:13:16.293Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC35 | E280116060000213DB45859C | -54.5 |
| 36 | 2026-10-13T14:13:16.201366Z | 2026-10-13T14:13:16.327Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC2E | E2801160600002053656A173 | -48.0 |
| 37 | 2026-10-13T14:13:16.235716Z | 2026-10-13T14:13:16.328Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC36 | E2801160600002137A3FEBB8 | -56.0 |
| 38 | 2026-10-13T14:13:16.259144Z | 2026-10-13T14:13:16.403Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC3D | E28011606000020669144A37 | -41.0 |
| 39 | 2026-10-13T14:13:16.265113Z | 2026-10-13T14:13:16.404Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC2A | E280116060000206D470F66D | -53.5 |
| 40 | 2026-10-13T14:13:16.279244Z | 2026-10-13T14:13:16.405Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC1F | E280116060000205565A95D2 | -45.0 |
| 41 | 2026-10-13T14:13:16.285738Z | 2026-10-13T14:13:16.406Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC2D | E2801160600002067CDB3D09 | -45.5 |
| 42 | 2026-10-13T14:13:16.357696Z | 2026-10-13T14:13:16.407Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC3C | E2801160600002059DB05255 | -58.5 |
| 43 | 2026-10-13T14:13:16.391348Z | 2026-10-13T14:13:16.437Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC37 | E2801160600002051012A4FC | -45.5 |
| 44 | 2026-10-13T14:13:16.411648Z | 2026-10-13T14:13:16.484Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC24 | E280116060000204A0D27E76 | -51.5 |
| 45 | 2026-10-13T14:13:16.419136Z | 2026-10-13T14:13:16.485Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC3F | E2801160600002130F5D48C6 | -57.5 |
| 46 | 2026-10-13T14:13:16.463630Z | 2026-10-13T14:13:16.539Z | RDR-D1 | 2 | 31D42DAAD4003EADD4000000 | E28011606000020688E7B4DD | -53.5 |
| 47 | 2026-10-13T14:13:16.474962Z | 2026-10-13T14:13:16.627Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC2A | E280116060000206D470F66D | -46.0 |
| 48 | 2026-10-13T14:13:16.524471Z | 2026-10-13T14:13:16.628Z | RDR-D1 | 2 | 30542DAAD46B86001CC8AC24 | E280116060000204A0D27E76 | -52.5 |
| 49 | 2026-10-13T14:13:16.544290Z | 2026-10-13T14:13:16.629Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC4F | E2801160600002069069A36B | -44.5 |
| 50 | 2026-10-13T14:13:16.545334Z | 2026-10-13T14:13:16.663Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC37 | E2801160600002051012A4FC | -48.5 |
| 51 | 2026-10-13T14:13:16.554074Z | 2026-10-13T14:13:16.664Z | RDR-D1 | 2 | 30542DAAD46D05001CC8AC50 | E280116060000204C0D51BF5 | -39.0 |
| 52 | 2026-10-13T14:13:16.585838Z | 2026-10-13T14:13:16.665Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC36 | E2801160600002137A3FEBB8 | -50.0 |
| 53 | 2026-10-13T14:13:16.618118Z | 2026-10-13T14:13:16.727Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC3D | E28011606000020669144A37 | -48.0 |
| 54 | 2026-10-13T14:13:16.627774Z | 2026-10-13T14:13:16.728Z | RDR-D1 | 2 | 31D42DAAD4003EADD4000000 | E28011606000020688E7B4DD | -57.0 |
| 55 | 2026-10-13T14:13:16.638759Z | 2026-10-13T14:13:16.729Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC4D | E280116060000205885E7E53 | -46.0 |
| 56 | 2026-10-13T14:13:16.644027Z | 2026-10-13T14:13:16.764Z | RDR-D1 | 1 | 30542DAAD46B86001CC8AC22 | E280116060000204D33D0C63 | -48.5 |
| 57 | 2026-10-13T14:13:16.661561Z | 2026-10-13T14:13:16.765Z | RDR-D1 | 2 | 30542DAAD46BC1001CC8AC43 | E2801160600002042E4C8B4B | -42.0 |
| 58 | 2026-10-13T14:13:16.663043Z | 2026-10-13T14:13:16.766Z | RDR-D1 | 1 | 30542DAAD46D05001CC8AC45 | E28011606000020552E9E623 | -58.0 |
| 59 | 2026-10-13T14:13:16.715919Z | 2026-10-13T14:13:16.804Z | RDR-D1 | 1 | 30542DAAD46BC1001CC8AC37 | E2801160600002051012A4FC | -39.5 |

… (15,192 more rows in the original file)

## run\_log\_13Oct\_MYoshida.txt

[Open the file](inputs/run_log_13Oct_MYoshida.txt) · text, 2 KB

```
TIDETRACK 4.2 SITE TEST - RUN LOG
Tue 13 Oct 2026, Drydock Ave shipping dock, doors 1-4
Mason Yoshida. Raymond Patel (Quayline) here 0930-1900.
Times are off my watch, near enough.

0940  Boards up, all four readers green. Raymond loaded the test instance yesterday.
      Using today's pick plus tagged stock boxes. Load scans done with the handheld
      before each run and not touched after.
1013  TC-01 fine.
1030  TC-02 first pallet. Second one 1038, jack battery was low.
1057  TC-03 fine.
1116  TC-04 fine. One box of the Iceland haddock on top, rest domestic and Digby.
1135  TC-05 24 totes on the dolly. Count OK. Serials don't match the register, see sheet.
1152  TC-06 22 empties back in.
1200  Lunch. Doors shut.
1242  TC-07 pallet parked inside door 1. Nothing showed. Pulled it back to the cooler 1253.
1306  TC-08 stopped dead on the plate, counted 45, moved on.
1324  TC-09 out. Back in 1328. Restacked two layers. Out again 1335.
1349  TC-10 40 out on door 3. At 1357 took 3 boxes of skinless haddock back off by hand
      and walked them to the cooler. Door still open. Screen said 40 before and after.
1421  TC-11 and 12, doors 2 and 3 together. Door 3 went about a minute and a half behind.
1451  TC-13 and 14, doors 3 and 4 together. Same idea.
1517  TC-15 door 4, iced fillet and loin. Meltwater running off the bottom tier.
1521  TC-16 same build on door 1.
1543  TC-17 Fairhaven scallops. Fine as far as I could see. All 34 went on the truck.
1559  TC-18 pollock. One box (482913939) split open on the way up. Pulled it
      before the door and binned it, so it never went out. Rest loaded.
1612  TC-19 first pallet out door 4. Pulled the network lead about 1616.
1620  Second pallet out door 4 with the lead still out.
1627  Lead back in, around 1627 and a half. Reader went green straight away.
      First shipment had closed by then and the next one was open.
1633  TC-19 pallet for the second shipment.
1652  TC-20 power cycled door 1. Green in 70 s. Pallet through 1659.
1715  TC-21 three odd tags from Raymond's bag stuck on the wrap.
1730  TC-22 four pallets, last one 1741. All 120 on.
1806  TC-25 all four doors, one after another about a minute apart. Busy.
1838  TC-26 fine.
1852  Exported the log and the output. Raymond took copies.

Left over: cooler door seal on 3 is torn. Told Hector.
```

## tidetrack\_output\_2026-10-13.json

[Open the file](inputs/tidetrack_output_2026-10-13.json) · JSON data, 127 KB

```
{
 "system": "TideTrack",
 "version": "4.2.0 (build 4207)",
 "instance": "HK-DRYDOCK-TEST",
 "generated": "2026-10-13T18:52:07-04:00",
 "shipments": [
  {
   "shipment": "SH-88101",
   "type": "SHIP",
   "door": 1,
   "ship_date": "2026-10-13",
   "order_qty": 36,
   "counted_qty": 36,
   "asn_status": "RELEASED",
   "receipt_status": null,
   "posted_at": "2026-10-13T10:20:26-04:00",
   "pallets": [
    { "sscc": "007482130041077323", "event_time": "2026-10-13T10:13:24-04:00" }
   ],
   "items": [
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913311, "event_time": "2026-10-13T10:13:22-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913356, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913341, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913347, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913330, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913334, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913350, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913353, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913343, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913342, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913352, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913322, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913316, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913349, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913355, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913340, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913323, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913351, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913326, "event_time": "2026-10-13T10:13:23-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913315, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913360, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913354, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913314, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913336, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913313, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913357, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913335, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913333, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913327, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913359, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913319, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213116367", "serial": 482913358, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913312, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913337, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213103404", "serial": 482913346, "event_time": "2026-10-13T10:13:24-04:00" },
    { "type": "CASE", "gtin": "10748213101042", "serial": 482913325, "event_time": "2026-10-13T10:13:24-04:00" }
   ]
  },
  {
   "shipment": "SH-88102",
   "type": "SHIP",
   "door": 2,
   "ship_date": "2026-10-13",
   "order_qty": 64,
   "counted_qty": 64,
   "asn_status": "RELEASED",
   "receipt_status": null,
   "posted_at": "2026-10-13T10:45:30-04:00",
   "pallets": [
    { "sscc": "007482130041077330", "event_time": "2026-10-13T10:30:08-04:00" },
    { "sscc": "007482130041077347", "event_time": "2026-10-13T10:38:45-04:00" }
   ],
   "items": [
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913364, "event_time": "2026-10-13T10:30:07-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913387, "event_time": "2026-10-13T10:30:07-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913377, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913362, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913382, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913366, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913396, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913389, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913390, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913394, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913385, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913370, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913381, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913372, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913365, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913379, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913380, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913395, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913376, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913384, "event_time": "2026-10-13T10:30:08-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913361, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913371, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913391, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913398, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913383, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913375, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913397, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913388, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913399, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913400, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913367, "event_time": "2026-10-13T10:30:09-04:00" },
    { "type": "CASE", "gtin": "10748213101288", "serial": 482913378, "event_time": "2026-10-13T10:30:10-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913435, "event_time": "2026-10-13T10:38:44-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913412, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913431, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913439, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913430, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913425, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913407, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913417, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913402, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913410, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913438, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913421, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913436, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913406, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913415, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913418, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913423, "event_time": "2026-10-13T10:38:45-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913404, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913424, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913408, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913420, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913437, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913413, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913428, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913426, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213105170", "serial": 482913411, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913429, "event_time": "2026-10-13T10:38:46-04:00" },
    { "type": "CASE", "gtin": "10748213114073", "serial": 482913432, "event_time": "2026-10-13T10:38:46-04:00" },

… (the rest is in the original file)
```

## tidetrack\_test\_config.json

[Open the file](inputs/tidetrack_test_config.json) · JSON data, 3 KB

```
{
  "instance": "HK-DRYDOCK-TEST",
  "version": "4.2.0",
  "loaded_by": "rpatel@quaylinesystems.com",
  "loaded_at": "2026-10-12T16:20:44-04:00",
  "site": {
    "code": "DRYDOCK",
    "site_utc_offset": "-04:00",
    "erp_endpoint": "https://erp-test.harrowkeane.com/tt/in",
    "erp_mode": "capture_only"
  },
  "read_profile": {
    "rssi_floor_dbm": -70.0,
    "min_reads": 5,
    "pass_gap_s": 20,
    "two_door_window_s": 10
  },
  "door_overrides": {
    "1": {
      "min_reads": 3
    },
    "2": {
      "min_reads": 3
    },
    "3": {
      "min_reads": 3
    }
  },
  "readers": [
    {
      "id": "RDR-D1",
      "door": 1,
      "ip": "10.20.14.21",
      "region": "FCC 902-928",
      "tx_power_dbm": 30.0,
      "session": "S1",
      "read_tid": true,
      "buffer_on_link_loss": true,
      "antennas": [
        {
          "port": 1,
          "zone": "inside",
          "mount": "left"
        },
        {
          "port": 2,
          "zone": "inside",
          "mount": "right"
        },
        {
          "port": 3,
          "zone": "outside",
          "mount": "left"
        },
        {
          "port": 4,
          "zone": "outside",
          "mount": "right"
        }
      ]
    },
    {
      "id": "RDR-D2",
      "door": 2,
      "ip": "10.20.14.22",
      "region": "FCC 902-928",
      "tx_power_dbm": 30.0,
      "session": "S1",
      "read_tid": true,
      "buffer_on_link_loss": true,
      "antennas": [
        {
          "port": 1,
          "zone": "inside",
          "mount": "left"
        },
        {
          "port": 2,
          "zone": "inside",
          "mount": "right"
        },
        {
          "port": 3,
          "zone": "outside",
          "mount": "left"
        },
        {
          "port": 4,
          "zone": "outside",
          "mount": "right"
        }
      ]
    },
    {
      "id": "RDR-D3",
      "door": 3,
      "ip": "10.20.14.23",
      "region": "FCC 902-928",
      "tx_power_dbm": 30.0,
      "session": "S1",
      "read_tid": true,
      "buffer_on_link_loss": true,
      "antennas": [
        {
          "port": 1,
          "zone": "inside",
          "mount": "left"
        },
        {
          "port": 2,
          "zone": "inside",
          "mount": "right"
        },
        {
          "port": 3,
          "zone": "outside",
          "mount": "left"
        },
        {
          "port": 4,
          "zone": "outside",
          "mount": "right"
        }
      ]
    },
    {
      "id": "RDR-D4",
      "door": 4,
      "ip": "10.20.14.24",
      "region": "FCC 902-928",
      "tx_power_dbm": 29.5,
      "session": "S1",
      "read_tid": true,
      "buffer_on_link_loss": true,
      "antennas": [
        {
          "port": 1,
          "zone": "outside",
          "mount": "left"
        },
        {
          "port": 2,
          "zone": "outside",
          "mount": "right"
        },
        {
          "port": 3,
          "zone": "inside",
          "mount": "left"
        },
        {
          "port": 4,
          "zone": "inside",
          "mount": "right"
        }
      ]
    }
  ],
  "outputs": {
    "asn_auto_release": true,
    "release_test": "counted_qty == order_qty",
    "post_delay_max_s": 60
  },
  "log_level": "INFO"
}
```
