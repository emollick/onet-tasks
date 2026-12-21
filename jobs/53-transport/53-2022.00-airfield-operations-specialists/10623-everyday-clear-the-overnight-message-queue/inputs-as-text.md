# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PHL\_message\_desk\_guide.docx

[Open the file](inputs/PHL_message_desk_guide.docx) · Word document, 42 KB

**Harrowgate Aviation Services**

**PHL Message Desk Guide**

Station Operations Control, Philadelphia. Doc PHL-SOC-07, revision 14, effective 12 January 2026. Owner: Olga Jordan.

#### 1. What the desk covers

The desk handles all Type B traffic in and out of PHLKOXH for the five carriers we handle: Lusitana Air (U1), Tiree Atlantic (Y1), Rheinair (R1), Gulf Meridian (G1) and Boreal Cargo (B1). Morning desk is 0600 to 1400 local and evening desk 1400 to 0015. Nobody is on the desk between 0015 and 0600, so the morning desk works the overnight queue first. All desk times are UTC.

MVT messages go out from the departure control system under Ramp Control and do not pass through this desk.

#### 2. Working the queue

- Check that the input numbers run on from the last number in the log. If a number is missing, give it its own line in the log and ask the network centre to repeat it.

- Read the whole queue before keying anything. Later messages often change or cancel earlier ones.

- Log every message. One line each, in number order, including duplicates and test messages.

- Pass each message to one action desk. Copy other desks as the table in section 4 shows.

- Answer what can be answered from station records. Acknowledge what cannot (section 6).

- One answer can cover several messages from the same originator. Log the same out number against each.

#### 3. Priority codes

| **Code** | **Use for**                                                                                                                        |
|----------|------------------------------------------------------------------------------------------------------------------------------------|
| QU       | Anything on a flight that is in the air or due to leave or arrive in the next 24 hours. All repeat requests to the network centre. |
| QK       | UCM, SCM and other traffic that is needed but not for a flight in the next 24 hours.                                               |
| QD       | Accounts, statistics and admin.                                                                                                    |

A correction takes the priority of the message it corrects. An acknowledgement takes the priority of the message it answers. A forwarded message keeps the priority it came with.

#### 4. Who gets what

| **Incoming**                                                          | **Action** | **Info**               |
|-----------------------------------------------------------------------|------------|------------------------|
| LDM, CPM for an arriving flight                                       | RC         | CW                     |
| PSM and changes to it                                                 | PX         | RC                     |
| PTM                                                                   | PX         | BG                     |
| ASM, SSM (schedule, equipment, timing)                                | DM         | RC, PX                 |
| Request for handling, extra flights                                   | DM         | RC                     |
| Special load advice, DGR, AVI, perishables                            | CW         | RC                     |
| Bag messages (FWD, AHL, OHD, free text)                               | BG         |                        |
| Aircraft maintenance support, ground equipment, de-ice                | GS         | RC                     |
| Catering                                                              | CT         |                        |
| Check-in, documents and other passenger service text                  | PX         |                        |
| Accounts, invoices, statistics                                        | AD         |                        |
| Query on an LDM or CPM we sent                                        | MD         | LC                     |
| Query on a UCM or SCM, ULD control notices                            | MD         | UL                     |
| Query on cargo we loaded                                              | MD         | CW                     |
| Network centre notices, address changes, garbled or misrouted traffic | MD         | Desk concerned, if any |

Desk codes: RC Ramp Control, CW Cargo Warehouse, PX Passenger Services, BG Baggage Services, DM Duty Manager, GS Ground Equipment and De-ice, CT Cabin and Catering, LC Load Control, UL ULD Control PHL, AD Station Admin, MD Message Desk.

#### 5. Message format

- Capitals, figures and - / . , ( ) ' ? : + = only. No line over 69 characters. No message over 60 lines.

- First line: priority code and addressees, up to 32, seven characters each, one space between. Second line: full stop, PHLKOXH, space, date and time as DDHHMM. Then the text.

- A correction has COR alone on the line above the message type. It is a full replacement, never just the changed line. It goes to every address that had the original, and to whoever raised the query if not among them.

- PDM after the date and time means possible duplicate. Compare it with the earlier copy before logging it as one.

- Refer to a message by its own date and time: UR 100555 for theirs, OUR 092203 for ours.

LDM, CPM and UCM layouts are standard. The sent file shows how each carrier has them.

#### 6. Acknowledgements

The desk does not agree handling, staffing, stands, rates or records on behalf of another desk. Where a message asks PHL for something only another desk can give, pass it on and send an ACK to the originator in the same shift. Say who has it and when they will hear: the originator's own deadline if one is given, otherwise 2200Z. Messages that only tell us something, or order something in the normal way, get no ACK.

ASM and SSM for a flight in the next 72 hours always get an ACK to the originator. If there are several for one flight, acknowledge the latest only.

[TABLE]

#### 7. Service messages

Missing input number. Address the network centre, NYCNCTG:

[TABLE]

Garbled message. Do not guess at the text and do not pass it on for action. Ask the originator for a repeat, quoting the date, time and address on the message, and tell the desk concerned that it is coming:

[TABLE]

Misrouted message. If it is clear from the text who should have had it, forward it complete and unaltered, with its own address and origin lines, under the line below. Copy the originator so they can fix their address.

[TABLE]

#### 8. Stock check message (SCM)

Sent weekly from the ramp count: Y1 and R1 on Tuesdays, G1 and B1 on Fridays. One message per carrier, that carrier's units only. List every unit on station, loaded or empty, damaged ones included. Units are grouped by type with serials in number order, types in alphabetical order, and a total at the end of each type. The time in the second line is the count time in UTC. Damaged units are named again in the SI line. A list too long for one line breaks after a slash.

[TABLE]

#### 9. The log

| **Status** | **Meaning**                                                                              |
|------------|------------------------------------------------------------------------------------------|
| PASS       | With the action desk. They own it from here.                                             |
| OPEN       | We are waiting for someone outside PHL, such as a repeat.                                |
| CLSD       | Nothing more for anyone to do. Includes messages answered in full by the desk.           |
| DUP        | Same message received before. Give the first number in Remarks.                          |
| SPSD       | Overtaken by a later message from the same originator. Give the later number in Remarks. |
| MISR       | Not for PHL. Forwarded.                                                                  |

Due is filled for PASS and OPEN lines only, as DDHHMM. Use the originator's deadline if there is one. If not, for a message about an arriving flight it is two hours before scheduled arrival, and for a departing flight four hours before scheduled departure, on the latest times held. For anything else it is 2200Z. For OPEN lines it is one hour after our message goes out.

Gist is one line that a desk lead can act on without opening the message. Put names, quantities and times in it where they matter.

Out numbers run on from the last one used. If an answer covers more than one incoming message, list them all in the OUT log.

#### 10. Batch output file

When messages are keyed ahead for release together, save them in one plain text file. Each message starts with //OUT and its number on a line of its own and ends with NNNN on a line of its own, the same as the sent file. Order: QU first, then QK, then QD. Within a priority, the one needed soonest goes first. Number them in that order.

#### 11. Address directory

| **Carrier**       | **LDM**         | **CPM**         | **UCM**         | **SCM**         |
|-------------------|-----------------|-----------------|-----------------|-----------------|
| U1 Lusitana       | LISKLU1 LISKKU1 | \-              | \-              | \-              |
| Y1 Tiree Atlantic | EDIKLY1 EDIKKY1 | EDIKLY1 EDIFFY1 | EDILNY1 EDIKKY1 | EDILNY1 EDIKKY1 |
| R1 Rheinair       | FRAKLR1 FRAKKR1 | FRAKLR1 FRAFFR1 | FRALNR1         | FRALNR1 FRAKKR1 |
| G1 Gulf Meridian  | DOHKLG1 DOHKKG1 | DOHKLG1 DOHFFG1 | DOHLNG1         | DOHLNG1         |
| B1 Boreal Cargo   | CGNKLB1 CGNOWB1 | CGNKLB1 CGNFFB1 | CGNFFB1         | CGNFFB1         |

Network centre: NYCNCTG.

Harrowgate message desks: BHXKOXH Birmingham UK, BOSKOXH Boston, EWRKOXH Newark, MANKOXH Manchester, PHLKOXH Philadelphia, YYZKOXH Toronto.

Address changes notified by a carrier are used from their effective time. Note the change in Remarks on the log line, and the directory is brought up to date at the next revision.

#### 12. Desk contacts

| **Desk**                    | **Lead**                        | **Email**                              |
|-----------------------------|---------------------------------|----------------------------------------|
| Station Ops Control         | Olga Jordan                     | ojordan@harrowgateaviation.com         |
| Duty Manager                | Kavita Stallworth / Luis Nguyen | phl.dutymanager@harrowgateaviation.com |
| Ramp Control                | Jonathan Hamilton               | phl.ramp@harrowgateaviation.com        |
| Passenger Services          | Mary Santiago                   | phl.pax@harrowgateaviation.com         |
| Baggage Services            | Tiffany Riley                   | phl.bags@harrowgateaviation.com        |
| Ground Equipment and De-ice | Bryan Chapman                   | phl.gse@harrowgateaviation.com         |
| Evening message desk        | Layla Murray                    | phl.messages@harrowgateaviation.com    |

## ULD\_count\_PHL\_10FEB.csv

[Open the file](inputs/ULD_count_PHL_10FEB.csv) · CSV table, 5 KB

| ULD | OWNER | LOCATION | STATUS | COND | REMARKS | COUNTED\_LOCAL | BY |
|---|---|---|---|---|---|---|---|
| AKE31133G1 | G1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70366R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70240R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24438Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70149R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70702R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24033Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24119Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24231Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70274R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70552R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70681R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70590R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70466R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24402Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE31349G1 | G1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70487R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24367Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24284Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70131R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24055Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24071Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70318R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE31247G1 | G1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70399R1 | R1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24190Y1 | Y1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE31104G1 | G1 | A-WEST ULD RACK | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70203R1 | R1 | BAG MAKEUP A-WEST | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE31271G1 | G1 | BAG MAKEUP A-WEST | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE31233G1 | G1 | BAG MAKEUP A-WEST | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE31062G1 | G1 | BAG MAKEUP A-WEST | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE31015G1 | G1 | BAG MAKEUP A-WEST | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE70421R1 | R1 | BAG MAKEUP A-WEST | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| AKE24471Y1 | Y1 | BAG MAKEUP A-WEST | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC30728G1 | G1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG60124B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC61331Y1 | Y1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC48760R1 | R1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC61322Y1 | Y1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC62215B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG60133B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG60182B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC48881R1 | R1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG60106B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG35504R1 | R1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC30572G1 | G1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC30640G1 | G1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PLA55018Y1 | Y1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC48744R1 | R1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC62223B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC61256Y1 | Y1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG60158B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| DPE80402B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| DPE80418B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC48829R1 | R1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC30561G1 | G1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PMC48853R1 | R1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG60165B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |
| PAG60109B1 | B1 | C2 PALLET YARD | EMPTY | SVC |   | 10FEB26 04:45 | JH |

… (15 more rows in the original file)

## departure\_file\_09FEB.xlsx

[Open the file](inputs/departure_file_09FEB.xlsx) · Excel workbook, 11 KB

**Sheet: Flights**

| PHL DEPARTURE FILE 09FEB26 - FINAL LOAD AS DEPARTED |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DCS export 10FEB26 0512Z. Weights in KG, ULD weights gross. Flight dates are local. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flight | Date | To | Reg | Type | Config | Crew | STD local | STD | Off block | M | F | C | I | Cls C | Cls Y |
| U1232 | 09FEB26 | LIS | CSTLE | A321NEO | C16Y168 | 2/5 | 1655 | 2155Z/09 | 2201Z/09 | 76 | 71 | 6 | 2 | 13 | 140 |
| Y1219 | 09FEB26 | EDI | GTRAC | A330-200 | C24Y255 | 2/9 | 1800 | 2300Z/09 | 2304Z/09 | 104 | 97 | 11 | 3 | 19 | 193 |
| R1427 | 09FEB26 | FRA | DARMB | A330-300 | C30Y225 | 3/10 | 1830 | 2330Z/09 | 2335Z/09 | 118 | 109 | 9 | 2 | 28 | 208 |
| B17105 | 09FEB26 | CGN | DABCE | B767-300F | F24 | 2/0 | 2300 | 0400Z/10 | 0406Z/10 | 0 | 0 | 0 | 0 | 0 | 0 |
| G1728 | 09FEB26 | DOH | A7GMB | B777-300ER | C42Y312 | 4/14 | 2355 | 0455Z/10 | 0457Z/10 | 151 | 138 | 22 | 6 | 37 | 274 |

… (more columns in the original file)

**Sheet: Hold positions**

| Flight | Position | ULD | To | Weight kg | Category | Pieces (bags) | Special |
|---|---|---|---|---|---|---|---|
| U1232 | 1 | bulk | LIS | 640 | C - cargo |   |   |
| U1232 | 2 | bulk | LIS | 545 | C - cargo |   |   |
| U1232 | 3 | bulk | LIS | 1310 | B - baggage | 90 |   |
| U1232 | 4 | bulk | LIS | 1126 | B - baggage | 78 |   |
| Y1219 | 11P | PMC61308Y1 | EDI | 2840 | C - cargo |   |   |
| Y1219 | 12P | PMC61344Y1 | EDI | 3115 | C - cargo |   |   |
| Y1219 | 21P | PMC61290Y1 | EDI | 2460 | C - cargo |   | PER |
| Y1219 | 23L | AKE24108Y1 | EDI | 905 | C - cargo |   |   |
| Y1219 | 23R | AKE24133Y1 | EDI | 760 | M - mail |   |   |
| Y1219 | 31L | AKE24417Y1 | EDI | 688 | B - baggage | 37 |   |
| Y1219 | 31R | AKE24026Y1 | EDI | 702 | B - baggage | 38 |   |
| Y1219 | 32L | AKE24259Y1 | EDI | 655 | B - baggage | 35 |   |
| Y1219 | 32R | AKE24390Y1 | EDI | 671 | B - baggage | 36 |   |
| Y1219 | 41L | AKE24162Y1 | EDI | 640 | B - baggage | 34 |   |
| Y1219 | 41R | AKE24305Y1 | EDI | 598 | B - baggage | 32 |   |
| Y1219 | 42L | AKE24218Y1 | EDI | 85 | X - empty |   |   |
| Y1219 | 5 | bulk | EDI | 312 | B - baggage | 19 |   |
| R1427 | 11P | PMC48817R1 | FRA | 3320 | C - cargo |   |   |
| R1427 | 12P | PMC48902R1 | FRA | 2975 | C - cargo |   |   |
| R1427 | 13P | PMC48866R1 | FRA | 3410 | C - cargo |   | ICE |
| R1427 | 21P | PMC48791R1 | FRA | 2240 | C - cargo |   |   |
| R1427 | 22L | AKE70518R1 | FRA | 1120 | C - cargo |   |   |
| R1427 | 22R | AKE70644R1 | FRA | 980 | M - mail |   |   |
| R1427 | 31L | AKE70327R1 | FRA | 712 | B - baggage | 34 |   |
| R1427 | 31R | AKE70450R1 | FRA | 698 | B - baggage | 33 |   |
| R1427 | 32L | AKE70391R1 | FRA | 705 | B - baggage | 34 |   |
| R1427 | 32R | AKE70266R1 | FRA | 681 | B - baggage | 32 |   |
| R1427 | 33L | AKE70609R1 | FRA | 664 | B - baggage | 32 |   |
| R1427 | 33R | AKE70733R1 | FRA | 659 | B - baggage | 31 |   |
| R1427 | 41L | AKE70158R1 | FRA | 612 | B - baggage | 29 |   |
| R1427 | 41R | AKE70285R1 | FRA | 590 | B - baggage | 28 |   |
| R1427 | 5 | bulk | FRA | 286 | B - baggage | 15 |   |
| B17105 | AL | PAG60118B1 | CGN | 1980 | C - cargo |   |   |
| B17105 | AR | PAG60126B1 | CGN | 2140 | C - cargo |   |   |
| B17105 | BL | PAG60131B1 | CGN | 2065 | C - cargo |   |   |
| B17105 | BR | PAG60144B1 | CGN | 1875 | C - cargo |   |   |
| B17105 | CL | PAG60152B1 | CGN | 2230 | C - cargo |   |   |
| B17105 | CR | PAG60167B1 | CGN | 2015 | C - cargo |   |   |
| B17105 | DL | PAG60173B1 | CGN | 1790 | C - cargo |   |   |
| B17105 | DR | PAG60185B1 | CGN | 2110 | C - cargo |   | RFL |
| B17105 | EL | PAG60191B1 | CGN | 1955 | C - cargo |   |   |
| B17105 | ER | PAG60203B1 | CGN | 1840 | C - cargo |   |   |
| B17105 | FL | PAG60212B1 | CGN | 2275 | C - cargo |   |   |
| B17105 | FR | PAG60220B1 | CGN | 2090 | C - cargo |   |   |
| B17105 | GL | PAG60238B1 | CGN | 1765 | C - cargo |   |   |
| B17105 | GR | PAG60247B1 | CGN | 1920 | C - cargo |   |   |
| B17105 | 21P | PMC62207B1 | CGN | 2650 | C - cargo |   |   |
| B17105 | 41L | DPE80411B1 | CGN | 640 | C - cargo |   |   |
| B17105 | 41R | DPE80436B1 | CGN | 590 | M - mail |   |   |
| G1728 | 11P | PMC30614G1 | DOH | 3880 | C - cargo |   |   |
| G1728 | 12P | PMC30655G1 | DOH | 4020 | C - cargo |   |   |
| G1728 | 13P | PMC30702G1 | DOH | 3565 | C - cargo |   |   |
| G1728 | 21P | PMC30589G1 | DOH | 3940 | C - cargo |   |   |
| G1728 | 22P | PMC30731G1 | DOH | 3275 | C - cargo |   | ICE |
| G1728 | 23P | PMC30668G1 | DOH | 2890 | C - cargo |   | PER |
| G1728 | 31L | AKE31127G1 | DOH | 742 | B - baggage | 34 |   |
| G1728 | 31R | AKE31048G1 | DOH | 756 | B - baggage | 34 |   |
| G1728 | 32L | AKE31215G1 | DOH | 731 | B - baggage | 33 |   |
| G1728 | 32R | AKE31093G1 | DOH | 748 | B - baggage | 34 |   |

… (12 more rows in the original file)

**Sheet: Special loads**

| Flight | AWB | Code | Description | Pcs | Weight kg | ULD | Position | Loading note |
|---|---|---|---|---|---|---|---|---|
| Y1219 | 968-22073881 | PER | Cut flowers | 38 | 1120 | PMC61290Y1 | 21P | Away from door, no heater contact |
| R1427 | 952-61140273 | ICE | Pharma samples, dry ice 120 kg | 6 | 410 | PMC48866R1 | 13P | NOTOC signed 2312Z |
| B17105 | 944-33009163 | RFL | Paint, UN1263 PG III | 12 | 540 | PAG60185B1 | DR | NOTOC signed 0341Z |
| G1728 | 971-40217903 | ICE | Frozen biologics, dry ice 180 kg | 4 | 720 | PMC30731G1 | 22P | NOTOC signed 0431Z |
| G1728 | 971-40218662 | PER | Fresh cherries | 64 | 2310 | PMC30668G1 | 23P | Hold temp set 5C |
| G1728 | 971-40218835 | AVI | Live dogs, 2 crates, 1 dog each | 2 | 74 | bulk | 52 | Loaded last 2331 local, hold heat on, crates netted |

## handling\_sheet\_10FEB.pdf

[Open the file](inputs/handling_sheet_10FEB.pdf) · PDF, 3 KB

```
HARROWGATE AVIATION SERVICES - PHL
Daily handling sheet, Tuesday 10 February 2026. Issued 09FEB 2240 local by evening desk. Issue 1.
Arr flight
From
STA
local
STA
UTC
Type
Reg
Stand
Dep flight
To
STD
local
STD
UTC
Ramp lead
Notes
U1231
LIS
1455
1955
A321neo
CSTLK
A19
U1232
LIS
1655
2155
R2
B17104
CGN
1500
2000
B767-300F
DABCG
C6
B17105
CGN
2300
0400/11
R5
Unload first, load from 2030 local
Y1218
EDI
1555
2055
A330-200
GTRAD
A16
Y1219
EDI
1800
2300
R1
R1426
FRA
1605
2105
A340-300
DARKC
A22
R1427
FRA
1830
2330
R3
G1727
DOH
1930
0030/11
B777-300ER
A7GMD
A24
G1728
DOH
2355
0455/11
R4
Two belt loaders aft
Flight dates are the local date of departure. Local = UTC minus 5. All times scheduled.
Duty managers: Kavita Stallworth 0500 to 1500, Luis Nguyen 1500 to 0100. Ramp control: Jonathan Hamilton.
Forecast: dry, -3C to 4C. De-ice crew on call from 1600 local.
```

## input\_queue\_10FEB.txt

[Open the file](inputs/input_queue_10FEB.txt) · text, 8 KB

```
PHLKOXH MESSAGE TERMINAL 1   INPUT QUEUE PRINT
PRINTED 10FEB26 1131Z   FROM 10FEB 0515Z TO 10FEB 1130Z
LAST NUMBER PREVIOUS SESSION  0387

//IN 0388 RCVD 100542
QD PHLKOXH
.NYCNCTG 100541
SVC NOTICE TO ALL CONNECTED STATIONS
SCHEDULED CIRCUIT MAINTENANCE 12FEB 0300Z TO 0500Z
NO TYPE B INPUT OR OUTPUT DURING WINDOW. TRAFFIC HELD AT CENTRE AND
RELEASED IN SEQUENCE AFTER 0500Z. NO RPT REQUESTS NEEDED.
NNNN

//IN 0389 RCVD 100556
QU PHLKOXH
.FRAKLR1 100555
R1427/09 LDM NOT RCVD FRA. ETA 0710Z
PLS RPT SOONEST
NNNN

//IN 0390 RCVD 100602
QU PHLKOXH LISOWU1
.LISKKU1 100601
ASM
UTC
10FEB00071E001
TIM TECH
U1231/10
LIS1245 PHL2055
SI STD WAS 1145Z. LATE INBOUND AIRCRAFT
NNNN

//IN 0391 RCVD 100624
QD PHLKOXH
.FRAACR1 100622
INVOICE PHL-2601-0144 JAN26 HANDLING RCVD FRA
CHECKED AND PASSED FOR PAYMENT VALUE 27FEB
NO QUERIES THIS MONTH. RGDS
NNNN

//IN 0392 RCVD 100638
QU PHLKOXH
.FRAKLR1 100637
REF OUR 100555
LDM R1427/09 NOW RCVD VIA STATION MGR FRA
PLS DISREGARD OUR 100555. TKS
NNNN

//IN 0393 RCVD 100649
QK BOSKOXH EWRKOXH ORDKKR1 PHLKOXH YYZKKR1
.FRAUZR1 100648
TO ALL NORTH AMERICA STATIONS
EFF 10FEB 0001Z FRA ULD CONTROL TYPE B ADDRESS CHANGES
FROM FRALNR1 TO FRAUZR1
FRALNR1 IS CLOSED. TRAFFIC TO OLD ADDRESS IS NOT FORWARDED.
ALL UCM SCM AND ULD QUERIES TO NEW ADDRESS PLS
NNNN

//IN 0394 RCVD 100658
QK PHLKOXH
.FRAUZR1 100657
SCM PHL DUE TODAY TUE 10FEB
PLS SEND BY 1600Z. WE BALANCE EAST COAST AKE THIS AFTERNOON
PLS MARK DMG UNITS IN SI
NNNN

//IN 0395 RCVD 100716
QU PHLKOXH
.EDILNY1 100715
REF UR UCM Y1219/09 ULD CHECK EDI
ADVISED NOT RCVD  AKE24471Y1
RCVD NOT ADVISED  AKE24417Y1
ALL OTHER UNITS OK. PLS CHECK UR RECORDS AND SEND COR UCM
NNNN

//IN 0396 RCVD 100724
QU PHLKOXH
.LISKLU1 100723
REF UR LDM U1232/09
LDM SHOWS BAG 186/2436. OFFLOADED AND COUNTED LIS 168 PCS
PLS CFM PIECES LOADED AND SEND COR LDM IF UR FIGURE WRONG
NNNN

//IN 0397 RCVD 100731
QK PHLKOXH
.CGNOWB1 100730
REQ AD HOC HANDLING PHL
B17114/12 CGN PHL  B767-300F  MTOW 186880KG
ETA PHL 12FEB 1410Z  ETD PHL 12FEB 1740Z B17115/12 TO CGN
INBD 34T GENERAL CGO  OUTBD 22T
NEED FULL RAMP AND WAREHOUSE HANDLING GPU ASU STBY DEICE IF RQRD
PLS CFM HANDLING AND STAND BY 10FEB 2000Z
NNNN

//IN 0398 RCVD 100748
QU PHLKOXH LISOWU1
.LISKKU1 100747
ASM
UTC
10FEB00071E002
TIM TECH
U1231/10
LIS1330 PHL2140
SI REPLACES 10FEB00071E001
NNNN

//IN 0399 RCVD 100802
QK PHLKOXH
.FRALLR1 100801
FWD
.NM KESSLER/M
.TN R1204418
.FD R1426/10
.TY BK22WHX
.DA 418 N 34TH ST PHILADELPHIA
RUSH BAG EX R1427/08 MISSED CNX FRA. DELIVER PAX PHL ON ARR
NNNN

//IN 0400 RCVD 100815
QK PHLKOXH
.EDIKKY1 100814
UMNR MISS F ABERNETHY Y1219/09 ARRIVED EDI
HANDED TO GRANDPARENT 0622Z. FORM COMPLETE
THANKS FOR GOOD CARE AT PHL. RGDS
NNNN

//IN 0402 RCVD 100841
QK BOSKOXH EWRKOXH PHLKOXH YYZKKY1
.EDILNY1 100840
REMINDER ALL STATIONS
WEEKLY SCM DUE TUE 10FEB NOT LATER THAN 1700Z
PLS COUNT ALL Y1 UNITS INCL DMG
NNNN

//IN 0403 RCVD 100853
QU PHLKOXH
.DOHFFG1 100852
G1728/09 AWB 971-40218835
PLS CFM AVI LOADED PHL AND ADV PCS WT AND HOLD POSN
VET AND TRANSPORT STANDING BY ON ARR 1720Z
NNNN

//IN 0404 RCVD 100907
QU PHLKOXH
.DOHKLG1 100906
REF UR CPM G1728/09
AKE31127G1 SHOWN TWICE AT 31L AND 42R
AKE31172G1 ON UR UCM BUT NOT ON CPM
PLS SEND COR CPM BY 1600Z FOR UNLOAD PLAN
NNNN

//IN 0405 RCVD 100915
QU PHLKOXH
.FAOKKU1 100914
U12216/10 FAO BHX  STA BHX 1830Z  CSTLH
1 STCR PAX IN 28DEF  NAME BRADSHAW/PMR  WITH ESCORT
NEED AMBULIFT AND AMBULANCE AT BHX STAND ON ARR
SLIDE BOARD ON BOARD. 2 BAGS PRIORITY TAGGED
NNNN

//IN 0406 RCVD 100926
QK PHLKOXH
.DOHKCG1 100925
G1728/10 PHL DOH REVISED MEAL UPLIFT
C 39   Y 291   CREW 18
SPML  VGML 14  DBML 6  GFML 3  CHML 11  BBML 4
REPLACES ORDER SENT 08FEB
NNNN

//IN 0407 RCVD 100938
QU PHLKOXH
.FRAKKR1 100937
ASM
UTC
10FEB00118E001
EQT EQUI
R1426/10
J 333 C30Y225
SI A343 DARKC REPLACED BY A333 DARMF. SAME AIRCRAFT OPS R1427/10
NNNN

//IN 0408 RCVD 100951
QK PHLKOXH
.CGNOWB1 100950
PLS SEND DEICE FLUID RECORD FOR B17105/08 AND B17105/09
TYPE I AND TYPE IV LITRES MIX AND START OF HOLDOVER TIME
NEEDED FOR WINTER OPS AUDIT. REPLY BY 11FEB 1200Z
NNNN

//IN 0409 RCVD 100959
QK BOSKOXH EWRKOXH PHLKOXH
.EDIKKY1 100958
TO ALL US CHECK-IN STATIONS
UK ELECTRONIC TRAVEL AUTHORISATION ENFORCED FROM 25FEB26
VISA EXEMPT PAX WITHOUT ETA NOT TO BE BOARDED. US PASSPORTS INCLUDED
PLS BRIEF ALL CHECK-IN AND GATE STAFF BEFORE THAT DATE
NNNN

//IN 0410 RCVD 101012
QU PHLKOXH
.DOHKLG1 101011
LDM
G1727/10.A7GMD.C42Y312.4/14
-PHL.143/129/17/5.T25323.1/10045.2/7010.3/5711.4/2215.5/342
.PAX/34/255.PAD/0/0
SI PHL FRE 17055 POS 880 BAG 371/7388 TRA 0
NNNN

//IN 0411 RCVD 101014
QU PHLKOXH
.DOHKLG1 101013
CPM
G1727/10.A7GMD.C42Y312
-11P/PMC30606G1/PHL/3410/C
-12P/PMC30688G1/PHL/3655/C
-13P/PMC30627G1/PHL/2980/C.PER
-21P/PMC30745G1/PHL/3820/C
-22P/PMC30593G1/PHL/3190/C
-31L/AKE31036G1/PHL/733/B
-31R/AKE31141G1/PHL/741/B
-32L/AKE31207G1/PHL/725/B
-32R/AKE31254G1/PHL/718/B
-33L/AKE31085G1/PHL/709/B
-33R/AKE31322G1/PHL/702/B
-34L/AKE31166G1/PHL/695/B
-34R/AKE31293G1/PHL/688/B
-41L/AKE31050G1/PHL/671/B
-41R/AKE31229G1/PHL/664/B
-42L/AKE31111G1/PHL/880/M
-5/PHL/342/B
NNNN

//IN 0412 RCVD 101019
QU PHLKOXH
.DOHKKG1 101018
PSM
G1727/10FEB DOH PART1
-PHL 7 PAX 7 SSR
1ALKUWARI/HMRS    WCHR 12C
1FERNANDES/JMR    WCHR 18D
1IQBAL/SMRS       WCHS 21C
1KURIAN/AMRS      WCHR 24H
1MCGLINN/TMR      BLND 14A
1RAHMAN/YMSTR     UMNR 15D
1SODHI/GMRS       WCHR 31C
ENDPSM
NNNN

//IN 0413 RCVD 101021
QK PHLKOXH
.DOHKKG1 101020
PTM
G1727/10FEB DOHPHL PART1
W12218/10 PIT 2Y3B.KURIAN/AMRS/KURIAN/TMR
W11406/10 RDU 1Y2B.DESAI/NMR
W13371/10 BNA 3Y5B.HASHMI/FMR/HASHMI/SMRS/HASHMI/ZMISS
W12940/10 CLE 1C2B.OKAFOR/CMR
ENDPTM
NNNN

//IN 0414 RCVD 101032
QU PHLKOXH
.FRAMMR1 101031
R1426/10 DARMF A333
NR 3 MAIN WHEEL TO BE CHANGED PHL TURNROUND. TYRE AT WEAR LIMIT
SPARE WHEEL ON BOARD POSN 42L. MECHANIC TRAVELLING
PLS HAVE 35T AXLE JACK AND NITROGEN CART AT STAND ON ARR
NNNN

//IN 0415 RCVD 101041
QU PHLKOXH
.DOHKLG1 101011 PDM
LDM
G1727/10.A7GMD.C42Y312.4/14
-PHL.143/129/17/5.T25323.1/10045.2/7010.3/5711.4/2215.5/342
.PAX/34/255.PAD/0/0
SI PHL FRE 17055 POS 880 BAG 371/7388 TRA 0
NNNN

//IN 0416 RCVD 101044
QK PHLKOXH
.EDILLY1 101043
FWD
.NM TRAINOR/L
.TN Y1311807
.FD Y1218/10
.TY GY25WXX
.DA 2207 SPRUCE ST PHILADELPHIA
RUSH BAG LEFT BEHIND EDI 09FEB BELT FAULT
NNNN

//IN 0417 RCVD 101050
QU PHLKOXH
.CGNKLB1 101049
LDM
B17104/10.DABCG.F24.2/0
-PHL.0/0/0/0.T28080.M/24415.2/2480.4/1185.PAX/0/0.PAD/0/0
SI PHL FRE 27510 POS 570 BAG 0/0 TRA 0
NNNN

//IN 0418 RCVD 101053
QU PHLKOXH
.CGNKLB1 101052
CPM
B17104/10.DABCG.F24
-AL/PAG60204B1/PHL/2310/C
-AR/PAG60211B1/PHL/2085/C
-BL/PAG60217B1/PHL/1990/C
-BR/PAG60222B1/PHL/2240/C
-CL/PAG60229B1/PHL/2155/C
-CR/PAG60235B1/PHL/1870/C
-DL/PAG60241B1/PHL/2020/C
-DR/PAG60248B1/PHL/1945/C
-EL/PAG60256B1/PHL/2190/C
-ER/PAG60263B1/PHL/1815/C
-FL/PAG60270B1/PHL/2060/C.RFL
-FR/PAG60278B1/PHL/1735/C.RMD
-21P/PMC62231B1/PHL/2480/C
-41L/DPE80455B1/PHL/615/C
-41R/DPE80463B1/PHL/570/M
NNNN

//IN 0419 RCVD 101058
QU PHLKOXH
.LISKLU1 101057
REF OUR 100723 BAG COUNT U1232/09
NIL REPLY YET. PLS REPLY SOONEST TO CLOSE FLIGHT FILE
NNNN

//IN 0420 RCVD 101104
QU PHLKOXH
.CGNFFB1 101103
SPECIAL LOAD ADVICE
B17104/10.DABCG.CGN.PHL
FL/PAG6??70B1/AWB 9?4-11/(0 ,=3/UN1?6(/CL 3 /PG I?/4PC=,,
DR-N9?  .( VBGTP  18? L/CAO N:
FR/PAG6027?B1/AWB 9?4-1)0=:.'/UN3?3?/CL /:.I/T1 0.?/ 2P
?XKQ  /.,,=(  EMG 00?9 221 ?? ).
( VVV
NNNN

//IN 0421 RCVD 101109
QK PHLKOXH
.EDIFFY1 101108
Y1218/10 PERISHABLE PRE-ADVICE
2 PMC FRESH SALMON 3240KG  PER/COL 2C TO 8C
AWB 968-22075410  CNEE COLLECTS FROM 2300Z
PLS RESERVE COOLER SPACE AND MOVE FIRST OFF AIRCRAFT
NNNN

//IN 0422 RCVD 101121
QU PHLKOXH
.DOHKKG1 101120
COR
PSM
G1727/10FEB DOH PART1
-PHL 8 PAX 8 SSR
1ALKUWARI/HMRS    WCHR 12C
1FERNANDES/JMR    WCHR 18D
1IQBAL/SMRS       WCHS 21C
1KURIAN/AMRS      WCHR 24H
1MCGLINN/TMR      BLND 14A
1RAHMAN/YMSTR     UMNR 15D
1SODHI/GMRS       WCHR 31C
1VARGHESE/PMR     WCHC 20D
ENDPSM
NNNN

END OF QUEUE   LAST NUMBER 0422
```

## message\_log\_09-10FEB26.xlsx

[Open the file](inputs/message_log_09-10FEB26.xlsx) · Excel workbook, 13 KB

**Sheet: IN 09FEB**

| PHL MESSAGE LOG - IN - EVENING DESK 09FEB26 1900Z TO 10FEB 0515Z - L MURRAY |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seq | Rcvd (Z) | Pri | From | Type | Flight/date | Gist | Action | Info | Status | Due (Z) | Out no. | Remarks |
| 0364 | 091904 | QK | LISLLU1 | FWD | U1231/09 | Rush bag tag U1 440172 on today's flight | BG |   | PASS | 092200 |   | Tiffany has the tag number |
| 0365 | 091926 | QU | FRAKLR1 | LDM | R1426/09 | LDM repeat, same as day desk 0341 | RC | CW | DUP |   |   | Dup of 0341 |
| 0366 | 091949 | QU | FRAKKR1 | ASM | R1427/09 | Gate close 10 min earlier from tonight | DM | RC PX | PASS | 092200 | 0098 | Told Kavita by phone 2016Z |
| 0367 | 092006 | QD | NYCNCTG | SVC |   | Monthly traffic statement for JAN26 | MD | AD | CLSD |   |   |   |
| 0368 | 092029 | QK | EDILLY1 | FWD | Y1218/09 | 2 rush bags on today's flight | BG |   | PASS | 092200 |   |   |
| 0369 | 092044 | QU | LISKKU1 | FREE | U1232/09 | 1 MAAS pax, wants escort to gate | PX |   | PASS | 092200 |   | STD 2155, phoned Mary 2046Z |
| 0370 | 092103 | QK | DOHKCG1 | CAT | G1728/09 | Crew meals 18 not 17 | CT |   | PASS | 100055 |   |   |
| 0371 | 092118 | QK | EDIKKY1 | FREE | Y1219/12 | School group list, garbled from line 4 | MD | PX | CLSD |   | 0099 | Repeat in as 0373 |
| 0372 | 092125 | QK | CGNOWB1 | FREE | B17105/09 | Crew transport confirmed by CGN | RC |   | CLSD |   |   |   |
| 0373 | 092141 | QK | EDIKKY1 | FREE | Y1219/12 | School group list 44 pax, repeat, good copy | PX |   | PASS | 102200 |   | Replaces 0371 |
| 0374 | 092210 | QD | FRAACR1 | FREE |   | Query on JAN de-ice invoice line 12, no reply date | AD | GS | CLSD |   |   | Bryan answered by email 2231Z |
| 0375 | 092228 | QK | DOHLNG1 | FREE |   | Reminder G1 stock check is Friday | UL | MD | CLSD |   |   | No action before Friday |
| 0376 | 092257 | QU | LISKLU1 | FREE | U1232/09 | LDM received, thanks | LC |   | CLSD |   |   |   |
| 0377 | 092334 | QK | FRALLR1 | FREE | R1426/09 | Tag R1 198840 was sent to EWR in error | BG |   | PASS | 102200 |   |   |
| 0378 | 100014 | QU | EDIFFY1 | FREE | Y1219/09 | Flowers in 21P, cool room ready EDI | CW |   | CLSD |   |   |   |
| 0379 | 100042 | QK | FRAFFR1 | FREE | R1427/09 | Dry ice NOTOC copy received | CW |   | CLSD |   |   |   |
| 0380 | 100059 | QK | DOHKKG1 | FREE | G1728/12 | Ask for second wheelchair lift team, 14 WCHR booked | PX | RC | PASS | 102200 | 0107 | No reply date given |
| 0381 | 100127 | QU | DOHKKG1 | FREE | G1728/09 | 2 late connecting pax, hold to 2345 local | PX | RC | PASS | 100455 |   | Both boarded |
| 0382 | 100203 | QD | EDIKKY1 | FREE |   | JAN baggage performance table, for info | BG | AD | CLSD |   |   |   |
| 0383 | 100246 | QU | CGNOWB1 | FREE | B17105/09 | Parking at CGN changed to V12 | RC |   | CLSD |   |   |   |
| 0384 | 100318 | QK | LISKKU1 | FREE | U1232/13 | Wants 4 check-in desks not 3 on Friday | PX | DM | PASS | 102200 |   | Info only, no reply asked |
| 0385 | 100402 | QU | DOHFFG1 | FREE | G1728/09 | AVI permit number, for NOTOC file | CW |   | CLSD |   |   |   |
| 0386 | 100433 | QU | CGNKLB1 | FREE | B17105/09 | LDM and CPM received OK | LC |   | CLSD |   |   |   |
| 0387 | 100509 | QU | DOHKLG1 | FREE | G1728/09 | LDM received OK | LC |   | CLSD |   |   | Desk closed 0515Z |

**Sheet: OUT 09FEB**

| PHL MESSAGE LOG - OUT - EVENING DESK 09FEB26 1900Z TO 10FEB 0515Z - L MURRAY |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Out no. | Date-time (Z) | Pri | To | Type | Flight/date | Gist | Answers in seq | Remarks |
| 0098 | 092014 | QU | FRAKKR1 | ACK | R1427/09 | Ack ASM gate time change | 0366 |   |
| 0099 | 092133 | QK | EDIKKY1 | SVC | Y1219/12 | Repeat request, group list garbled from line 4 | 0371 |   |
| 0100 | 092203 | QU | LISKLU1 LISKKU1 | LDM | U1232/09 | LDM |   |   |
| 0101 | 092306 | QU | EDIKLY1 EDIKKY1 | LDM | Y1219/09 | LDM |   |   |
| 0102 | 092309 | QU | EDIKLY1 EDIFFY1 | CPM | Y1219/09 | CPM |   |   |
| 0103 | 092318 | QK | EDILNY1 EDIKKY1 | UCM | Y1219/09 | UCM |   |   |
| 0104 | 092337 | QU | FRAKLR1 FRAKKR1 | LDM | R1427/09 | LDM |   |   |
| 0105 | 092340 | QU | FRAKLR1 FRAFFR1 | CPM | R1427/09 | CPM |   |   |
| 0106 | 092349 | QK | FRALNR1 | UCM | R1427/09 | UCM |   |   |
| 0107 | 100131 | QK | DOHKKG1 | ACK | G1728/12 | Ack request for second wheelchair lift team | 0380 |   |
| 0108 | 100408 | QU | CGNKLB1 CGNOWB1 | LDM | B17105/09 | LDM |   |   |
| 0109 | 100411 | QU | CGNKLB1 CGNFFB1 | CPM | B17105/09 | CPM |   |   |
| 0110 | 100420 | QK | CGNFFB1 | UCM | B17105/09 | UCM |   |   |
| 0111 | 100459 | QU | DOHKLG1 DOHKKG1 | LDM | G1728/09 | LDM |   |   |
| 0112 | 100503 | QU | DOHKLG1 DOHFFG1 | CPM | G1728/09 | CPM |   |   |
| 0113 | 100509 | QK | DOHLNG1 | UCM | G1728/09 | UCM |   |   |

**Sheet: IN 10FEB**

| PHL MESSAGE LOG - IN - MORNING DESK 10FEB26 - QUEUE 0515Z TO 1130Z |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seq | Rcvd (Z) | Pri | From | Type | Flight/date | Gist | Action | Info | Status | Due (Z) | Out no. | Remarks |

**Sheet: OUT 10FEB**

| PHL MESSAGE LOG - OUT - MORNING DESK 10FEB26 - BATCH 1500Z |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Out no. | Date-time (Z) | Pri | To | Type | Flight/date | Gist | Answers in seq | Remarks |

## sent\_messages\_09FEB.txt

[Open the file](inputs/sent_messages_09FEB.txt) · text, 6 KB

```
PHLKOXH MESSAGE TERMINAL 1   OUTPUT FILE COPY
EVENING DESK 09FEB26 1900Z TO 10FEB 0515Z

//OUT 0098
QU FRAKKR1
.PHLKOXH 092014
ACK UR 091948
ASM R1427/09 TIM RCVD AND DISTRIBUTED PHL
RGDS
NNNN

//OUT 0099
QK EDIKKY1
.PHLKOXH 092133
SVC QTA RPT 092117 EDIKKY1
GROUP LIST Y1219/12 GARBLED FROM LINE 4. PLS RPT FULL MSG
NNNN

//OUT 0100
QU LISKLU1 LISKKU1
.PHLKOXH 092203
LDM
U1232/09.CSTLE.C16Y168.2/5
-LIS.76/71/6/2.T3621.1/640.2/545.3/1310.4/1126.PAX/13/140.PAD/0/0
SI LIS FRE 1185 POS 0 BAG 186/2436 TRA 0
NNNN

//OUT 0101
QU EDIKLY1 EDIKKY1
.PHLKOXH 092306
LDM
Y1219/09.GTRAC.C24Y255.2/9
-EDI.104/97/11/3.T14431.1/5955.2/4125.3/2716.4/1323.5/312.PAX/19/193
.PAD/0/0
SI EDI FRE 9320 POS 760 BAG 231/4266 TRA 0 EIC 85
NNNN

//OUT 0102
QU EDIKLY1 EDIFFY1
.PHLKOXH 092309
CPM
Y1219/09.GTRAC.C24Y255
-11P/PMC61308Y1/EDI/2840/C
-12P/PMC61344Y1/EDI/3115/C
-21P/PMC61290Y1/EDI/2460/C.PER
-23L/AKE24108Y1/EDI/905/C
-23R/AKE24133Y1/EDI/760/M
-31L/AKE24417Y1/EDI/688/B
-31R/AKE24026Y1/EDI/702/B
-32L/AKE24259Y1/EDI/655/B
-32R/AKE24390Y1/EDI/671/B
-41L/AKE24162Y1/EDI/640/B
-41R/AKE24305Y1/EDI/598/B
-42L/AKE24218Y1/EDI/85/X
-5/EDI/312/B
NNNN

//OUT 0103
QK EDILNY1 EDIKKY1
.PHLKOXH 092318
UCM
Y1219/09.GTRAC.PHL
IN
.AKE24033Y1.AKE24071Y1.AKE24119Y1.AKE24284Y1.AKE24346Y1.AKE24402Y1
.AKE24438Y1.AKE24471Y1.PMC61275Y1.PMC61322Y1
OUT
.AKE24026Y1/EDI/B.AKE24108Y1/EDI/C.AKE24133Y1/EDI/M.AKE24162Y1/EDI/B
.AKE24218Y1/EDI/X.AKE24259Y1/EDI/B.AKE24305Y1/EDI/B.AKE24390Y1/EDI/B
.AKE24471Y1/EDI/B.PMC61290Y1/EDI/C.PMC61308Y1/EDI/C.PMC61344Y1/EDI/C
NNNN

//OUT 0104
QU FRAKLR1 FRAKKR1
.PHLKOXH 092337
LDM
R1427/09.DARMB.C30Y225.3/10
-FRA.118/109/9/2.T19652.1/9705.2/4340.3/4119.4/1202.5/286.PAX/28/208
.PAD/0/0
SI FRA FRE 13065 POS 980 BAG 268/5607 TRA 0
NNNN

//OUT 0105
QU FRAKLR1 FRAFFR1
.PHLKOXH 092340
CPM
R1427/09.DARMB.C30Y225
-11P/PMC48817R1/FRA/3320/C
-12P/PMC48902R1/FRA/2975/C
-13P/PMC48866R1/FRA/3410/C.ICE
-21P/PMC48791R1/FRA/2240/C
-22L/AKE70518R1/FRA/1120/C
-22R/AKE70644R1/FRA/980/M
-31L/AKE70327R1/FRA/712/B
-31R/AKE70450R1/FRA/698/B
-32L/AKE70391R1/FRA/705/B
-32R/AKE70266R1/FRA/681/B
-33L/AKE70609R1/FRA/664/B
-33R/AKE70733R1/FRA/659/B
-41L/AKE70158R1/FRA/612/B
-41R/AKE70285R1/FRA/590/B
-5/FRA/286/B
NNNN

//OUT 0106
QK FRALNR1
.PHLKOXH 092349
UCM
R1427/09.DARMB.PHL
IN
.AKE70112R1.AKE70149R1.AKE70203R1.AKE70274R1.AKE70318R1.AKE70366R1
.AKE70421R1.AKE70487R1.AKE70552R1.AKE70590R1.PMC48744R1.PMC48829R1
.PMC48881R1
OUT
.AKE70158R1/FRA/B.AKE70266R1/FRA/B.AKE70285R1/FRA/B.AKE70327R1/FRA/B
.AKE70391R1/FRA/B.AKE70450R1/FRA/B.AKE70518R1/FRA/C.AKE70609R1/FRA/B
.AKE70644R1/FRA/M.AKE70733R1/FRA/B.PMC48791R1/FRA/C.PMC48817R1/FRA/C
.PMC48866R1/FRA/C.PMC48902R1/FRA/C
NNNN

//OUT 0107
QK DOHKKG1
.PHLKOXH 100131
ACK UR 100058
G1728/12 REQUEST FOR 2ND LIFT TEAM RCVD
WITH PASSENGER SERVICES - REPLY BY 102200Z
RGDS
NNNN

//OUT 0108
QU CGNKLB1 CGNOWB1
.PHLKOXH 100408
LDM
B17105/09.DABCE.F24.2/0
-CGN.0/0/0/0.T31930.M/28050.2/2650.4/1230.PAX/0/0.PAD/0/0
SI CGN FRE 31340 POS 590 BAG 0/0 TRA 0
NNNN

//OUT 0109
QU CGNKLB1 CGNFFB1
.PHLKOXH 100411
CPM
B17105/09.DABCE.F24
-AL/PAG60118B1/CGN/1980/C
-AR/PAG60126B1/CGN/2140/C
-BL/PAG60131B1/CGN/2065/C
-BR/PAG60144B1/CGN/1875/C
-CL/PAG60152B1/CGN/2230/C
-CR/PAG60167B1/CGN/2015/C
-DL/PAG60173B1/CGN/1790/C
-DR/PAG60185B1/CGN/2110/C.RFL
-EL/PAG60191B1/CGN/1955/C
-ER/PAG60203B1/CGN/1840/C
-FL/PAG60212B1/CGN/2275/C
-FR/PAG60220B1/CGN/2090/C
-GL/PAG60238B1/CGN/1765/C
-GR/PAG60247B1/CGN/1920/C
-21P/PMC62207B1/CGN/2650/C
-41L/DPE80411B1/CGN/640/C
-41R/DPE80436B1/CGN/590/M
NNNN

//OUT 0110
QK CGNFFB1
.PHLKOXH 100420
UCM
B17105/09.DABCE.PHL
IN
.PAG60109B1.PAG60133B1.PAG60158B1.PAG60171B1.PAG60190B1.DPE80402B1
.DPE80427B1.PMC62215B1
OUT
.DPE80411B1/CGN/C.DPE80436B1/CGN/M.PAG60118B1/CGN/C.PAG60126B1/CGN/C
.PAG60131B1/CGN/C.PAG60144B1/CGN/C.PAG60152B1/CGN/C.PAG60167B1/CGN/C
.PAG60173B1/CGN/C.PAG60185B1/CGN/C.PAG60191B1/CGN/C.PAG60203B1/CGN/C
.PAG60212B1/CGN/C.PAG60220B1/CGN/C.PAG60238B1/CGN/C.PAG60247B1/CGN/C
.PMC62207B1/CGN/C
NNNN

//OUT 0111
QU DOHKLG1 DOHKKG1
.PHLKOXH 100459
LDM
G1728/09.A7GMB.C42Y312.4/14
-DOH.151/138/22/6.T32512.1/11465.2/10105.3/5819.4/4663.5/460
.PAX/37/274.PAD/0/0
SI DOH FRE 22609 POS 1040 BAG 402/8863 TRA 0
NNNN

//OUT 0112
QU DOHKLG1 DOHFFG1
.PHLKOXH 100503
CPM
G1728/09.A7GMB.C42Y312
-11P/PMC30614G1/DOH/3880/C
-12P/PMC30655G1/DOH/4020/C
-13P/PMC30702G1/DOH/3565/C
-21P/PMC30589G1/DOH/3940/C
-22P/PMC30731G1/DOH/3275/C.ICE
-23P/PMC30668G1/DOH/2890/C.PER
-31L/AKE31127G1/DOH/742/B
-31R/AKE31048G1/DOH/756/B
-32L/AKE31215G1/DOH/731/B
-32R/AKE31093G1/DOH/748/B
-33L/AKE31260G1/DOH/720/B
-33R/AKE31304G1/DOH/715/B
-34L/AKE31181G1/DOH/698/B
-34R/AKE31077G1/DOH/709/B
-41L/AKE31242G1/DOH/684/B
-41R/AKE31119G1/DOH/690/B
-42L/AKE31330G1/DOH/651/B
-42R/AKE31127G1/DOH/633/B
-43L/AKE31026G1/DOH/1040/M
-43R/AKE31288G1/DOH/965/C
-51/DOH/386/B
-52/DOH/74/C.AVI
NNNN

//OUT 0113
QK DOHLNG1
.PHLKOXH 100509
UCM
G1728/09.A7GMB.PHL
IN
.AKE31015G1.AKE31062G1.AKE31104G1.AKE31158G1.AKE31199G1.AKE31233G1
.AKE31271G1.AKE31316G1.AKE31349G1.PMC30572G1.PMC30640G1.PMC30719G1
OUT
.AKE31026G1/DOH/M.AKE31048G1/DOH/B.AKE31077G1/DOH/B.AKE31093G1/DOH/B
.AKE31119G1/DOH/B.AKE31127G1/DOH/B.AKE31172G1/DOH/B.AKE31181G1/DOH/B
.AKE31215G1/DOH/B.AKE31242G1/DOH/B.AKE31260G1/DOH/B.AKE31288G1/DOH/C
.AKE31304G1/DOH/B.AKE31330G1/DOH/B.PMC30589G1/DOH/C.PMC30614G1/DOH/C
.PMC30655G1/DOH/C.PMC30668G1/DOH/C.PMC30702G1/DOH/C.PMC30731G1/DOH/C
NNNN

END OF FILE   LAST NUMBER 0113
```
