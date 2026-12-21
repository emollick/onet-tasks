# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corlears\_TN14\_Programming\_Record.xlsx

[Open the file](output/Corlears_TN14_Programming_Record.xlsx) · Excel workbook, 96 KB

**Sheet: Read first**

| Corlears Elevator Service Co., tenant 14: programming record |   |   |   |   |
|---|---|---|---|---|
| Switch CBX-1, Avaya Aura Communication Manager 8.1.3, Baxter Terminal. Service date Saturday, March 28, 2026. Set out to shop standard TS-4 Rev 7. Written from Corlears requirements Issue 3 and station schedule Issue 4. Nothing has been keyed. |   |   |   |   |
|   | Sign-off | Name | Signature | Date |
|   | Prepared by (Telephone Shop) |   |   |   |
|   | Building-wide changes approved by (shop supervisor). Needed before key step 3 |   |   |   |
|   | Read for Corlears by | Cheyenne Knight |   |   |
| How an entrapment call goes |   |   |   |   |
|   | When | What happens | Detail | Bell Harbor ringing by |
| 1 | 06:00 to 23:00 | A dispatcher | First in line, ahead of every other call. After 16 seconds in line, or 2 rings at a dispatcher who does not pick up, every dispatch desk and both supervisors' desks ring | 43 s at the latest |
| 2 | 06:00 to 23:00, still not answered | Bell Harbor, 718-555-0142 | Dialed 40 seconds after the call arrived at the latest | 43 s at the latest |
| 3 | 23:00 to 06:00 | Bell Harbor, 718-555-0142 | At once | 3 s |
| 4 | Bell Harbor does not answer in 4 rings, or is busy | Bell Harbor Mineola, 516-555-0142 | Then building security, lobby B (20100), who are there 24 hours |   |
| No recording, menu, voicemail or busy tone on any of these paths. Steps, seconds and every way it can go wrong are on sheet "Entrapment". Tests are E01 to E39. |   |   |   |   |
| The sheets, in the order the forms are keyed |   |   |   |   |
|   | Sheet | What is on it |   | Key steps |
|   | Clauses | Each clause of Issue 3: what is programmed and where |   |   |
|   | Shared list | Changes to forms that serve every tenant. For signature |   |   |
|   | Routing | Save, tenant 14, route patterns, outside-call table |   | 1 to 5 |
|   | COR | What each class may dial, who may ring and listen to whom |   | 6 to 7 |
|   | Tables | Numbers shown, holidays, priority callers, Bell Harbor numbers, announcements |   | 8 to 12 |
|   | Stations | The 82 sets |   | 13 to 14 |
|   | Coverage | Who rings next when a call is not answered |   | 15 to 18 |
|   | Groups | Testing, Accounts, the dispatch skills, second pass on the sets |   | 19 to 21 |
|   | Entrapment | Vectors 60 to 62, the two numbers, seconds for every path |   | 22 to 24 |
|   | Service | Vectors 63 and 64 |   | 25 to 27 |
|   | Office numbers | Vectors 65 to 68, main, Testing, Accounts, Parts, spares |   | 28 to 29 |
|   | Log-ins | Ten log-ins and the license count |   | 30 |
|   | Voicemail | 53 mailboxes |   | 31 |
|   | Numbers in | Where each of the 60 numbers goes |   | 32 to 34 |
|   | Test script | Every test, with room for result and initials |   |   |
| How to key from this record |   |   |   |   |
| •  Key the forms in number order, steps 1 to 34. The order is arranged so that nothing refers to an object that does not exist yet. Where two objects refer to each other, one is keyed without the reference and the form is opened again later. |   |   |   |   |
| •  Commands are given as typed. Fields have their names on the screen. Any field not mentioned is left at system default. |   |   |   |   |
| •  A vector step is keyed exactly as printed in the "Keyed as" column. The remark beside it is not keyed. |   |   |   |   |
| •  Outside numbers inside the switch are keyed as 9, then 1, then ten digits. The outside-call table has no entry for ten digits without the 1. |   |   |   |   |
| •  One ring is taken as 6 seconds and setting up an outside call as 3 seconds. Test E10 measures the total. |   |   |   |   |
| Dates |   |   |   |   |
|   | Date | What | Detail |   |
|   | Mon Mar 23 to Wed Mar 25 | Shared list signed, then key steps 1 to 33 | Steps 1 to 7 after 18:00, when fewest tenants are calling |   |
|   | Thu Mar 26 and Fri Mar 27 | Every test marked "before March 28" | Bell Harbor on Friday, 14:00 to 16:00. Test Z01 at 17:00 closes the vectors |   |
|   | Sat Mar 28, 07:00 to 09:00 | Numbers move. Live tests start with E34 and E35 | Vectors 60 to 62 are not edited once the first number has moved. Key step 34 after the last test |   |
|   | Sat Mar 28, 22:58, to Sun Mar 29, 06:01 | Night change-over, tests E38 and E39 |   |   |
|   | Mon Mar 30 | Office-hours tests on the main, Testing, Accounts and Parts numbers |   |   |
| Room on the switch |   |   |   |   |
|   | Item | In use now | Added for tenant 14 | Limit |
|   | Logged-in ACD agents | 22 at the February peak | 10 | 32 |
|   | Registered IP stations | 301 | 72 | 480 |
|   | Stations | 362 | 82 sets and 5 extensions without a set = 87 | 520 |
|   | Analog ports 001V401 to 001V416 | 0 | 10 | 16 |
|   | Mailboxes held for tenant 14 | 0 | 49 personal and 4 group = 53 | 60 |
| Settled here, because the papers did not say |   |   |   |   |
| •  J179 sets are entered as Type 9611. The switch has no SIP trunks, so these sets register by H.323, and that is the type an H.323 J179 uses. If sets arrive loaded for SIP, load the H.323 file first. |   |   |   |   |
| •  An agent's log-in carries its own class of restriction, which takes the place of the desk's while logged in. Both are therefore set to the same class. |   |   |   |   |
| •  "At once if busy" (13.1) means when the person is on a call, not when every line on the set is taken. |   |   |   |   |
| •  Spare numbers are answered as the main number. Clause 2.2 says every number on the sheet is to be working. |   |   |   |   |
| •  The carrier must pass a caller's own number through when a call goes on to Bell Harbor. The shop asks the carrier to confirm this for trunk group 1 by March 20. Test E36 proves it. |   |   |   |   |
| •  Building security is the last resort on the entrapment path. The shop supervisor briefs them and leaves a card at 20100 before March 27: get the address and car number, stay on the line, ring Bell Harbor, then 917-555-0131. |   |   |   |   |
| •  Area codes for Canada, the Caribbean and Pacific, and the three newer local codes, are listed from the shop's knowledge of the numbering plan. Check them against the carrier's current list on the day of keying, and add any newer Canadian or Caribbean code at p61 or p62. |   |   |   |   |

**Sheet: Clauses**

| Requirements Issue 3, clause by clause |   |   |   |   |   |
|---|---|---|---|---|---|
| Shaded rows are programmed other than as written. Every other clause is programmed as written. |   |   |   |   |   |
| Clause | Requirement, as written by Corlears | Programmed | What is programmed, and why where it differs | Where | Tests |
| 1.1 | We take Building B, floors 6 and 7 and part of the ground floor, from Saturday March 28, 2026. All our numbers move that morning between 07:00 and 09:00. Dispatch moves with them and does not close. | As written | All forms are keyed and rehearsed inside before March 28. The numbers then go live as the carrier moves them. The old address stays staffed until the live tests pass. | Whole record. Order and dates on sheet "Read first" | N05 to N64 |
| 1.2 | No other tenant is to be able to ring our extensions. We must be able to ring the building's own desks and they must be able to ring us. | As written | Tenant 14 may be called by tenants 1 and 14 only, and tenant 1 (the building) may be called by all. That is already so on the switch. The building's desks are still refused at 46201 to 46204, because 10.1 says "only". | Sheet "Routing", step 2 | B05 B06 B07 C79 |
| 2.1 | Our staff know each other by the last four digits of the direct number. We want extensions to be four digits and to match, so Deborah Burke at 212-555-0126 is extension 0126. Positions with no direct number can have any extension that is easy to remember. | Not as written | Extensions have five digits. A 212 number keeps its last two digits after 461, a 646 number after 462. Deborah Burke is 46126. Positions with no direct number have grouped extensions (Dispatch 1 is 46101, room 701 is 46201). Reason: 0 is the building operator for all fourteen tenants, the dial plan … | Sheet "Stations" | N04 |
| 2.2 | Every number on the Published Numbers sheet is to be working from the first call on March 28. | As written | All 60 numbers in the two blocks are sent to an extension that exists. The 15 spare numbers are answered as the main number, so nobody who dials one gets a dead line, and they stay yours. | Sheet "Numbers in", step 33, Sheet "Office numbers", step 29 | N05 to N64 |
| 3.1 | These are calls from people shut in an elevator. They come from the cab telephone when the HELP button is pushed. The telephone in the cab has no keypad. | As written | Both entrapment numbers go to vector 60. No step asks the caller to press anything. | Sheet "Entrapment", step 22 | E01 E02 E34 E35 E37 |
| 3.2 | They are answered by a person. No recording, menu or voicemail, at any hour or on any day. | As written | Caller hears ringing until a person answers. There is no announcement, collect, messaging or disconnect step in vectors 60, 61 or 62, and no h99 in paths 601, 602 or 603. | Sheet "Entrapment", step 22, Sheet "Coverage", step 17 | E01 E29 E32 |
| 3.3 | They go ahead of every other call waiting for a dispatcher. | As written | Entrapment calls wait in skills 60 and 61, which every dispatcher holds at level 1. Service calls wait in skill 62, level 2. A separate skill is needed because a service call returned under 4.6 goes to the front of its own queue and would otherwise pass an entrapment. | Sheet "Groups", step 21, Sheet "Log-ins", step 30 | E03 E04 E08 E09 |
| 3.4 | Order of answering from 06:00 to 23:00: a dispatcher, then the two dispatch supervisors' desks, then the duty superintendent's mobile (917-555-0131), then Bell Harbor Answering Bureau. Each is to have at least 20 seconds to pick up before the call moves on. | Not as written | Order is dispatchers, then supervisors' desks, then Bell Harbor. The superintendent's mobile is left out: 20 + 20 + 20 seconds is 60, over the 45 in 3.5; a mobile can answer with voicemail, which 3.2 forbids; and Bell Harbor rings 917-555-0131 at once on every call (account sheet, instruction 3). … | Sheet "Entrapment", step 22, Sheet "Coverage", step 17. Seconds on sheet "Entrapment" | E05 to E17 E21 E39 |
| 3.5 | Any entrapment call that our own people have not picked up must be ringing at Bell Harbor no later than 45 seconds after it reaches your switch. We are inspected against this one, and it overrides anything else in this section. | As written | Bell Harbor is dialed no later than 40 s after the call reaches the switch, by every route, and is ringing by 43 s with 3 s allowed for call set-up. Calls that ring at a dispatcher who does not pick up are covered: Redirect on No Answer sends them on after 2 rings. | Sheet "Entrapment", step 22, Sheet "Entrapment", step 24. Seconds on sheet "Entrapment" | E10 to E17 E27 E33 E36 |
| 3.6 | From 23:00 to 06:00 they go directly to Bell Harbor. If Bell Harbor's first number is not picked up the call must still reach someone. | As written | From 23:00 to 06:00 vector 60 goes straight to coverage path 603: 718-555-0142 for 4 rings, then 516-555-0142 for 4 rings, then building security (20100, a person, 24 hours). A busy number or no free outside line moves the call on at once. A plain route-to step could not do this: once it has … | Sheet "Entrapment", step 22, Sheet "Tables", step 11, Sheet "Coverage", step 17 | E18 to E24 E38 E39 |
| 3.7 | Bell Harbor's account sheet is attached. | As written | Both emergency numbers and the message line are used as the sheet gives them. The cab's own number is passed on, so the operator's screen can find the address. | Sheet "Tables", step 11 | E36 E38 |
| 4.1 | Dispatch is open 06:00 to 23:00 every day of the year, holidays included. Outside those hours callers go to the Bell Harbor message line. | As written | Vector 63 tests the hour only. No holiday step. | Sheet "Service", step 25 | S01 S03 S04 S07 S08 |
| 4.2 | Callers hear announcement A1 once and join the queue. A caller who presses 1 during or just after A1 is treated as an entrapment call from that point. | As written | A1 plays once, then the caller joins the queue. Between the two there is a pause of up to 10 s in which 1 still works: the prompting timeout is one setting for the whole building and is left alone. Pressing 1 sends the call to VDN 46277 and vector 60. | Sheet "Service", step 25, Sheet "Entrapment", step 22 | E25 to E28 S01 |
| 4.3 | Priority accounts (see the schedule) go ahead of other service callers and behind entrapments. | As written | Twenty numbers in vector routing table 6. A match queues at priority h, others at m, returned calls at t. A caller who withholds the number is treated as an ordinary caller. | Sheet "Tables", step 10, Sheet "Service", step 25 | E03 S09 |
| 4.4 | Music while waiting. Announcement A2 after one minute and every 90 seconds after that. | As written | Music source 1. A2 at 1:00, 2:30 and 4:00, counted from the start of the call. | Sheet "Service", step 25, Sheet "Routing", step 2 | S02 |
| 4.5 | At five minutes a caller still waiting goes to the Bell Harbor message line. No service caller is to reach voicemail. | Not as written | At 5:00 the caller goes to 718-555-0144. No service path has a mailbox. One exception: a call that has rung unanswered at a dispatcher (4.6) is given up to 2 minutes at the front of the queue from then, and so can pass five minutes in all. The switch does not carry the first clock over. | Sheet "Service", step 25 | S02 S03 S06 |
| 4.6 | A service call that rings at a dispatcher who does not pick up goes back to the front of the service queue. | As written | Skill 62, Redirect on No Answer, 3 rings, to VDN 46276. Vector 64 queues it at top priority. The dispatcher's set goes to AUX work and takes no more calls until auto-in is pressed. | Sheet "Groups", step 21, Sheet "Service", step 25 | E04 S05 S06 |
| 4.7 | We want Dispatch, Testing and Accounts all set up as queues that the clerks log in to, with the two supervisors able to log in and help Dispatch. Corlears is not paying for additional switch licenses this year. | Not as written | Dispatch is a log-in queue with ten log-ins: eight dispatchers and the two supervisors. Testing and Accounts are ringing groups in which the four desks are always members and nobody logs in. A clerk who steps away dials \*65 and the group number to be passed over, #65 to come back. Reason: 32 seats … | Sheet "Log-ins", step 30, Sheet "Groups", step 19, Sheet "Coverage", step 15 | U01 to U04 T06 |
| 5.1 | Open Monday to Friday 07:30 to 16:00, closed on office holidays. Calls go to whichever of the four clerks has been free longest. Up to six callers may wait. | As written | Hunt group 63, ucd-mia (longest free). Queue length 6. Vector 65 tests holiday, night and weekend. | Sheet "Groups", step 19, Sheet "Office numbers", step 28 | T01 T02 T05 T06 |
| 5.2 | After two minutes, or if six are already waiting, the caller goes to the Testing mailbox. When closed, A3 and then the Testing mailbox. | As written | Coverage path 606: 20 rings (2 minutes), or at once when the queue is full, to the Testing mailbox. Closed: A3, then the mailbox. | Sheet "Coverage", step 17, Sheet "Office numbers", step 28 | T02 T03 T04 |
| 6.1 | Open Monday to Friday 08:00 to 17:00, closed on office holidays. Four clerks, calls shared evenly, up to four waiting. After 90 seconds, or if four are waiting, the Accounts mailbox. When closed, A4 and then the Accounts mailbox. | As written | Hunt group 64, circular, so calls go round the four clerks in turn. Queue length 4. Path 607: 15 rings (90 s), or at once when full. Closed: A4, then the mailbox. | Sheet "Groups", step 19, Sheet "Coverage", step 17, Sheet "Office numbers", step 28 | T07 T08 T09 T10 |
| 7.1 | Monday to Friday 08:00 to 17:00 the main number rings both Reception sets. After four rings it rings the two Human Resources sets, and after four more goes to the Main mailbox. | As written | Path 608: both Reception sets 4 rings, both Human Resources sets 4 rings, Main mailbox. | Sheet "Office numbers", step 28, Sheet "Coverage", step 17 | M01 |
| 7.2 | When the office is closed, A5. Pressing 1 sends the caller to Service Dispatch. Pressing nothing sends the caller to the Main mailbox. | As written | Vector 67: A5, then up to 10 s for the key. 1 goes to Service Dispatch, day or night. Otherwise the Main mailbox. | Sheet "Office numbers", step 28 | M02 M03 M04 E28 |
| 8.1 | Monday to Friday 06:30 to 15:30. All three counter sets ring together. After four rings both Purchasing desks ring, and after four more the Parts mailbox. When closed, straight to the Parts mailbox. | As written | Path 609: three counter sets 4 rings, both Purchasing sets 4 rings, Parts mailbox. Closed: straight to the mailbox. | Sheet "Office numbers", step 28, Sheet "Coverage", step 17 | M05 M06 |
| 9.1 | Class A, executive: rooms 701 to 704, the two assistants in 700 and the Boardroom. Anywhere in the world. | As written | COR 60, 61 and 62. FRL 5. | Sheet "COR", step 6 | C01 to C12 |
| 9.2 | Class B, purchasing: all sets in G1 and G2, and any other set the schedule says has the same calling as Purchasing. The fifty states and the District of Columbia, Canada, Germany, Spain and Italy. Nowhere else. | As written | COR 63. FRL 3 in PGN 4. All sets in G1 and G2, Estimating Manager and Shop Bench 2. | Sheet "COR", step 6, Sheet "Routing", step 5 | C13 to C32 |
| 9.3 | Class C, office: everyone not named in another class. The fifty states and the District of Columbia. Nowhere else. | As written | COR 64. FRL 2 in PGN 4. Puerto Rico, Canada and every other place that is dialed like a state is closed area code by area code. | Sheet "COR", step 6, Sheet "Routing", step 5 | C33 to C45 |
| 9.4 | Class D, dispatch desks: the five boroughs, Long Island, Westchester, Rockland, New Jersey and Connecticut, and Puerto Rico, where we have a crew in San Juan. Nowhere else. This applies to the dispatcher whichever desk is in use. | Not as written | COR 65. FRL 1 in PGN 5, on the nine desks and on the dispatcher log-ins, so it follows the dispatcher to any desk. The switch sorts by area code, and Rockland's codes (845 and 329) also serve Orange, Putnam, Ulster and other counties upstate. Dispatchers can reach those too. | Sheet "COR", step 6, Sheet "Routing", step 5, Sheet "Log-ins", step 30 | C46 to C62 |
| 9.5 | Class E, the dispatch manager and the two dispatch supervisors: as Class C, and Puerto Rico. | As written | COR 66. FRL 2 in PGN 5. Also on the two supervisor log-ins. | Sheet "COR", step 6, Sheet "Routing", step 5, Sheet "Log-ins", step 30 | C63 to C72 |
| 9.6 | Class F, all wall phones and the Training Room: inside calls only, including the building's desks. | As written | COR 67. FRL 0: no outside call except 911. Building desks can be rung. | Sheet "COR", step 6 | C73 to C78 |
| 9.7 | Classes A to E may call toll-free numbers. Nobody may call 900 or 976 numbers. Only Class A may use the operator or directory assistance. | As written | Toll-free is FRL 1, so A to E. 900 and 976 are denied in the table. Operator and directory assistance need FRL 5 from tenant 14. 311 and 988 stay open to A to E, as for the rest of the building. | Sheet "Routing", step 5 | Rows of C01 to C78 that dial toll-free, operator, 411, 900 or 976 |
| 10.1 | The sets in 701 to 704 may be rung directly only by each other, the two assistants, and the three sets in 610 and 611. Anyone else who dials them is to be refused. They are to be told to ring an assistant. | Not as written | COR 61 may be called from COR 60, 61 and 66 only: the two assistants, the four executives, Burke and the two supervisors. Everyone else is refused with a tone, not with words. The refusal treatment is one setting for all fourteen tenants. The staff list gives 46140 and 46141 in place of the four … | Sheet "COR", step 6, Sheet "COR", step 7 | X01 to X05 |
| 10.2 | A call to one of these sets that is not answered in three rings goes to both assistants, and after three more to that executive's mailbox. The assistants are to see and be able to answer all four lines on their own sets. | As written | Path 605: 3 rings, both assistants 3 rings, mailbox. Two appearances of each of the four lines on each assistant's set, silent until the call comes over to them. | Sheet "Coverage", step 17, Sheet "Groups", step 20 | X06 X07 |
| 11.1 | Deborah Burke and the two dispatch supervisors are to be able to listen to any dispatcher's call from their own sets. No tone. Nobody is to be able to listen to anyone else. | As written | Only COR 66 may listen, and only to COR 65 (dispatch desks and dispatcher log-ins) and 69 (their queues). No tone: the system setting is already n. Other tenants' observers are closed off from 60 to 69. | Sheet "COR", step 6, Sheet "COR", step 7, Sheet "Stations", step 14 | X08 to X12 |
| 12.1 | The sets in 701 to 704 and the three superintendents (710 to 712) may forward to an outside number such as a mobile. Nobody else may forward outside the building. | As written | COS 2 on 46201 to 46204, 46145, 46146 and 46226: forwarding on, off-net not restricted. | Sheet "Stations", step 14 | X13 X14 |
| 12.2 | Dispatch desks, wall phones, the Training Room, conference rooms, the Boardroom and fax lines cannot be forwarded at all. | As written | COS 5 on dispatch desks, 4 on wall phones, Training, conference rooms and Boardroom, 7 on fax lines. None has forwarding. The two supervisor desks are also COS 5: a forwarded desk would drop out of the entrapment ringing. | Sheet "Stations", step 14 | X15 |
| 12.3 | Nobody needs to join two outside calls together and leave the line. | As written | Trunk-to-trunk transfer is off for the system, and every COS used has the override at n. Nothing to change. | Sheet "Stations", COS table | X16 |
| 13.1 | Own mailbox after four rings, or at once if busy: everyone except the sets in clauses 10 and 13.2. | As written | Path 600: voicemail after 4 rings, or at once when the person is on a call. | Sheet "Stations", step 13, Sheet "Stations", step 14 | X17 |
| 13.2 | No mailbox: Reception, dispatch desks, the two supervisor desks in 611, Parts Counter, conference rooms, Boardroom, Training Room, Mechanics Desk, Shop Bench 1 and 3, wall phones, fax lines. | As written | 33 sets have no mailbox and no path to voicemail. 49 sets and 4 groups have one: 53 of the 60 held. | Sheet "Stations", step 14, Sheet "Voicemail", step 31 | X19 |
| 13.3 | A dispatch desk rung on its own extension that does not answer in three rings goes to the two supervisor desks and nowhere else. | As written | Path 604: 3 rings, then both supervisors' desks. No further point. | Sheet "Coverage", step 17, Sheet "Groups", step 20 | X18 |
| 14.1 | Apprentices have dialed 911 for a stuck door. A 911 call from any of our sets is to ring at the dispatch supervisors' desks first. The supervisor decides whether it goes on to the city. | Not as written | 911 goes straight to the city from every set, with or without the 9. The supervisors' desks, Burke and building security are alerted at the same moment and shown the extension. Reason: federal law (Kari's Law, 47 U.S.C. 623; FCC rule 47 CFR 9.16) requires direct 911 and forbids holding it for … | Sheet "Routing", step 5, Sheet "Stations", step 14, Sheet "Numbers in", step 32 | 911-1 to 911-8 |
| 14.2 | The city must be given the right floor and entrance. | As written | Each set carries the emergency location of its zone on plan B-TEL-3 Rev B. Rooms 614 and 615 are in B-06-E. Room 707 is in B-07-S. G4 is in B-GR-D. If the city rings back, the supervisors' desks ring, then building security. | Sheet "Stations", step 14, Sheet "Tables", step 8, Sheet "Numbers in", step 33 | 911-1 to 911-10 |
| 15.1 | Dispatch desks show 212-555-0121. Fax lines show their own numbers. Everyone else shows 212-555-0120. | As written | Numbering table. An entrapment call passed to Bell Harbor still carries the cab's number, not one of yours. | Sheet "Tables", step 8 | N01 N02 N03 E36 |
| 16.1 | The office (Main, Testing, Accounts, Parts) is closed on Good Friday, Memorial Day, Juneteenth, Independence Day, Labor Day, Columbus Day, Election Day, Veterans Day, Thanksgiving, the Friday after Thanksgiving, Christmas Day and New Year's Day. It closes at 13:00 on the day before Thanksgiving and … | As written | Holiday table 6, fourteen entries. Used by Main, Testing, Accounts and Parts only. | Sheet "Tables", step 9 | M04 M06 M07 M08 T05 T10 |
| 16.2 | A holiday that falls on a Saturday is taken on the Friday before, one that falls on a Sunday on the Monday after. Program the dates from March 28, 2026 through January 1, 2027. | As written | Independence Day is taken on Friday, July 3. No other date moves. The table holds no year, so it must be keyed again in the first week of January 2027. | Sheet "Tables", step 9 | M07 |
| 17 | Announcements A1 to A5, wording as the table in Issue 3 | As written | Five announcements, 46281 to 46285. Corlears records them. | Sheet "Tables", step 12 | S01 S02 T04 T10 M02 |

**Sheet: Shared list**

| Forms shared by every tenant: entry before, entry after, effect |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TS-4 section 3. The shop supervisor signs at the foot before key step 3. COS group 1, the dial plan, trunk group 1, system parameters, route patterns 1 to 6 and holiday table 1 are not touched. |   |   |   |   |   |   |
| No. | Form | Key step | Entry before | Entry after | What it does to every other tenant | Initials |
| 1 | change ars analysis 911 | 5 | 911, 3, 3, pattern 1, emer | 911, 3, 3, pattern 1, alrt | The call goes out as before, same route, number and location. Sets with a crss-alert button are told of it. TS-4 section 6 (2019) says emer. It was written before the federal rule on notification took effect |   |
| 2 | change ars analysis 11 | 5 | none | 11, 2, 2, pattern 60, alrt | Every set in the building can dial 911 without the 9, as the law requires of this switch. 9 911 works as before. Dialing 9, 1, 1 by mistake now reaches the city. No area code begins with 1, so no good call is caught |   |
| 3 | change ars analysis 0 (both lengths), 00, 411, 1xxx5551212 | 5 | pattern 6 | p64. PGN 1, 2, 3 and 6 to 8: pattern 6 | No change. Same pattern by way of the partition table |   |
| 4 | change ars analysis 1787, 1939 | 5 | none. Calls fell to 1, pattern 2 | p60. PGN 1 to 3 and 6 to 8: pattern 2 | No change |   |
| 5 | change ars analysis, 55 Canadian area codes | 5 | none. Calls fell to 1, pattern 2 | p61. PGN 1 to 3 and 6 to 8: pattern 2 | No change. The codes are on sheet "Routing" |   |
| 6 | change ars analysis, 44 other codes dialed like a state | 5 | none. Calls fell to 1, pattern 2 | p62. PGN 1 to 3 and 6 to 8: pattern 2 | No change. The codes are on sheet "Routing" |   |
| 7 | change ars analysis 01134, 01139, 01149 | 5 | none. Calls fell to 011, pattern 3 | p63. PGN 1 to 3 and 6 to 8: pattern 3 | No change |   |
| 8 | change ars analysis 1329, 1363, 1640 | 5 | none. Calls fell to 1, pattern 2 | p65. PGN 1 to 3 and 6 to 8: pattern 2 | No change. These newer local codes still need FRL 2 from other tenants. They may want them moved to pattern 4 one day. That is for them to ask |   |
| 9 | change partition-route-table, index 60 to 65 | 4 | none administered | Six rows, sheet "Routing" | No change. Must be keyed before 3 to 8, or operator and Canadian calls would fail for everyone |   |
| 10 | change route-pattern 60 | 3 | empty | Trunk group 1, FRL 0, inserts 9 | A tenant 14 number, but used by every tenant when 911 is dialed without the 9. Do not reuse it |   |
| 11 | change inc-call-handling-trmt trunk-group 1 | 33 | Six rows | Thirteen rows. The six are unchanged | No change. None of the seven new rows matches another tenant's number |   |
| 12 | change public-unknown-numbering | 8 | 8 entries | 20 entries. The 8 are unchanged | No change. All new codes begin with 46 |   |
| 13 | change coverage remote, r60 and r61 | 11 | empty | 917185550142 and 915165550142 | No change |   |
| 14 | change feature-access-codes | 15 | Hunt Group Busy: no code | \*65 and #65 | Members of other ringing groups without ACD could use the codes too. The only one is building security, group 20. Tell the desk not to |   |
| 15 | change cor 2, 3, 4 | 7 | Calling Permission to COR 61: value found \_\_\_\_\_\_ | n | Building desks cannot ring the four executives direct. Asked for in clause 10.1. They can ring everyone else at Corlears |   |
| 16 | change cor 24, 28 | 7 | Service Observing Permission to COR 60 to 69: value found \_\_\_\_\_\_ | n | No change for TN 3 or TN 11. Their managers could never have had reason to listen to Corlears |   |
| 17 | change station 20100 | 32 | Button free | crss-alert | Building security is told of 911 calls at any hour, including when no tenant has anyone in |   |
|   | Approved, shop supervisor |   | Signature |   | Date |   |
| Found while writing this, and not changed |   |   |   |   |   |   |
| •  TS-4 section 6 is out of date. It sends users to 9 and then 911, and says nothing is needed for a new tenant. The law has required direct dialing and notification on switches installed since February 16, 2020, and this one dates from June 2021. Items 1, 2 and 17 put that right for the route. … |   |   |   |   |   |   |
| •  Coverage remote entries 01 (93325550191) and 02 (97185550177) belong to other tenants. They have no 1 after the 9, and the outside-call table has no match for ten digits. They probably do not work. Test them with their owners. |   |   |   |   |   |   |
| •  The license pool will be full whenever the other tenants are at their February peak and Corlears has all ten log-ins in use. Any growth by TN 3, 7 or 11 will be refused at the keyboard. |   |   |   |   |   |   |

**Sheet: Routing**

| Save, tenant, route patterns and outside-call table |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Key step 1     save translation, then backup |   |   |   |   |   |   |   |   |
| Before the first change. Run tests B01 to B04 now and keep the printout: they are the "before" picture for the other tenants. |   |   |   |   |   |   |   |   |
| Key step 2     change tenant 14 |   |   |   |   |   |   |   |   |
| Field on the screen |   |   | Value |   |   |   |   |   |
| Tenant Description |   |   | Corlears Elevator Service |   |   |   |   |   |
| Attendant Group |   |   | 1   (already so) |   |   |   |   |   |
| Music Source |   |   | 1   (already so) |   |   |   |   |   |
| May be called by TN (calling permission) |   |   | 1 and 14 = y, all others n   (already so, check) |   |   |   |   |   |
| Key step 3     change route-pattern 60, 61, 63, 65 |   |   |   |   |   |   |   |   |
| One preference each. Fields not shown are as route pattern 1. |   |   |   |   |   |   |   |   |
| Pattern Number | Pattern Name | Grp No | FRL | No. Del Dgts | Inserted Digits | BCC 0 1 2 M 4 W | ITC | Used for |
| 60 | 911 NO 9 | 1 | 0 | 0 | 9 | y y y y y n | rest | 911 dialed without the 9. The switch has taken the first 9 as the outside-line code, so it is put back here |
| 61 | TN14 FRL 1 | 1 | 1 | 0 |   | y y y y y n | rest | Puerto Rico, for classes D and E |
| 63 | TN14 FRL 3 | 1 | 3 | 0 |   | y y y y y n | rest | Canada, Germany, Spain, Italy, for classes A and B |
| 65 | TN14 FRL 5 | 1 | 5 | 0 |   | y y y y y n | rest | Class A only: operator, directory assistance, Puerto Rico, Caribbean. For anyone in PGN 5 this is a closed door, as none of them has FRL 5 |
| Key step 4     change partition-route-table index 60 |   |   |   |   |   |   |   |   |
| All six rows are new. PGN 1, 2 and 3 get the pattern they use today, so other tenants see no change. PGN 6 to 8 are unused and get the same. |   |   |   |   |   |   |   |   |
| Route Index | PGN1 | PGN2 | PGN3 | PGN4 | PGN5 | PGN6 | PGN7 | PGN8 |
| 60 | 2 | 2 | 2 | 65 | 61 | 2 | 2 | 2 |
| 61 | 2 | 2 | 2 | 63 | 65 | 2 | 2 | 2 |
| 62 | 2 | 2 | 2 | 65 | 65 | 2 | 2 | 2 |
| 63 | 3 | 3 | 3 | 63 | 65 | 3 | 3 | 3 |
| 64 | 6 | 6 | 6 | 65 | 65 | 6 | 6 | 6 |
| 65 | 2 | 2 | 2 | 4 | 4 | 2 | 2 | 2 |
| 60 Puerto Rico.  61 Canada.  62 other places and services dialed like a state.  63 Germany, Spain, Italy.  64 operator and directory assistance.  65 newer local area codes. |   |   |   |   |   |   |   |   |
| Key step 5     change ars analysis |   |   |   |   |   |   |   |   |
| Six entries change and 108 are added. The entry 1 (pattern 2), which carries every tenant's long distance, is not touched. Check with list ars route-chosen (number) partition (PGN) after each group. |   |   |   |   |   |   |   |   |
| Dialed String | Total Min | Total Max | Route Pattern before | Route Pattern after | Call Type before | Call Type after | Change | For |
| 0 | 1 | 1 | 6 | p64 | op | op | changed | Operator and directory assistance: class A only within tenant 14 |
| 0 | 11 | 11 | 6 | p64 | op | op | changed | Operator and directory assistance: class A only within tenant 14 |
| 00 | 2 | 2 | 6 | p64 | op | op | changed | Operator and directory assistance: class A only within tenant 14 |
| 1xxx5551212 | 11 | 11 | 6 | p64 | svcl | svcl | changed | Operator and directory assistance: class A only within tenant 14 |
| 411 | 3 | 3 | 6 | p64 | svcl | svcl | changed | Operator and directory assistance: class A only within tenant 14 |
| 911 | 3 | 3 | 1 | 1 | emer | alrt | changed | Emergency. Supervisors' sets are alerted as the call goes out |
| 11 | 2 | 2 | none | 60 |   | alrt | new | 911 dialed without the 9. The first 9 is taken as the outside-line code, so the switch sees 11 |
| 1787 | 11 | 11 | none | p60 |   | natl | new | Puerto Rico |
| 1939 | 11 | 11 | none | p60 |   | natl | new | Puerto Rico |
| 1204 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1226 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1236 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1249 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1250 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1257 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1263 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1289 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1306 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1343 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1354 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1365 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1367 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1368 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1382 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1403 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1416 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1418 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1428 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1431 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1437 | 11 | 11 | none | p61 |   | natl | new | Canada |
| 1438 | 11 | 11 | none | p61 |   | natl | new | Canada |

… (83 more rows in the original file)

**Sheet: COR**

| Classes of restriction |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every telephone, queue and log-in of tenant 14 is on one of these ten. None is on COR 1. |   |   |   |   |   |   |   |   |   |   |
| Key step 6     change cor 60 to change cor 69 |   |   |   |   |   |   |   |   |   |   |
| Field on the screen | COR 60 | COR 61 | COR 62 | COR 63 | COR 64 | COR 65 | COR 66 | COR 67 | COR 68 | COR 69 |
| COR Description | TN14 A ASSISTANTS | TN14 A EXEC 701-704 | TN14 A BOARDROOM | TN14 B PURCHASING | TN14 C OFFICE | TN14 D DISPATCH | TN14 E MGR AND SUPV | TN14 F INSIDE ONLY | TN14 NUMBERS | TN14 DISPATCH QUEUE |
| FRL | 5 | 5 | 5 | 3 | 2 | 1 | 2 | 0 | 1 | 1 |
| Partitioned Group Number | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 4 | 4 | 4 |
| Can Be Service Observed? | n | n | n | n | n | y | n | n | n | y |
| Can Be A Service Observer? | n | n | n | n | n | n | y | n | n | n |
| Calling Party Restriction | none | none | none | none | none | none | none | none | none | none |
| Called Party Restriction | none | none | none | none | none | none | none | none | none | none |
| Direct Agent Calling? | n | n | n | n | n | n | n | n | n | n |
| Can Change Coverage? | n | n | n | n | n | n | n | n | n | n |
| Restriction Override | none | none | none | none | none | none | none | none | none | none |
| Fully Restricted Service? | n | n | n | n | n | n | n | n | n | n |
| Facility Access Trunk Test? | n | n | n | n | n | n | n | n | n | n |
| Can Be Picked Up By Directed Call Pickup? | n | n | n | n | n | n | n | n | n | n |
| Can Use Directed Call Pickup? | n | n | n | n | n | n | n | n | n | n |
| Add/Remove Agent Skills? | n | n | n | n | n | n | n | n | n | n |
| Calling Permission to COR 61 | y | y | n | n | n | n | y | n | n | n |
| Calling Permission to all other CORs | y | y | y | y | y | y | y | y | y | y |
| Service Observing Permission to COR 65 and 69 | n | n | n | n | n | n | y | n | n | n |
| Service Observing Permission to all other CORs | n | n | n | n | n | n | n | n | n | n |
| Class and users:  60 = class A, Two executive assistants.  61 = class A, Rooms 701 to 704.  62 = class A, Boardroom.  63 = class B, G1, G2, Estimating Manager, Shop Bench 2.  64 = class C, Everyone not named in another class, and Fax Main.  65 = class D, Nine dispatch desks, eight dispatcher … |   |   |   |   |   |   |   |   |   |   |
| A caller gets through when the FRL here is equal to or higher than the FRL of the route pattern. The PGN picks the pattern. Classes A, B, C and F are in PGN 4. Classes D and E are in PGN 5, because D reaches Puerto Rico but not the other states, and C the other way round. |   |   |   |   |   |   |   |   |   |   |
| Key step 7     change cor 2, 3, 4, 24, 28 |   |   |   |   |   |   |   |   |   |   |
| On the shared list. The present value of these entries is not in the March 9 capture. Display each form first and write the value found on the shared list. COR 10 (incoming lines) is not touched: no outside number leads to 46201 to 46204. |   |   |   |   |   |   |   |   |   |   |
| Field on the screen | COR 2 | COR 3 | COR 4 | COR 24 | COR 28 |   |   |   |   |   |
| Calling Permission to COR 61 | n | n | n | as found | as found |   |   |   |   |   |
| Service Observing Permission to COR 60 to 69 | as found | as found | as found | n | n |   |   |   |   |   |
| What each class can dial, worked out from the forms above |   |   |   |   |   |   |   |   |   |   |
| Dialed after 9 | COR 60  A | COR 61  A | COR 62  A | COR 63  B | COR 64  C | COR 65  D | COR 66  E | COR 67  F |   |   |
| Five boroughs, Long Island, Westchester, New Jersey, Connecticut | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | no  (4) |   |   |
| Rockland, 845 and 329 | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | no  (4) |   |   |
| Other states and the District of Columbia | yes  (2) | yes  (2) | yes  (2) | yes  (2) | yes  (2) | no  (2) | yes  (2) | no  (2) |   |   |
| Puerto Rico | yes  (65) | yes  (65) | yes  (65) | no  (65) | no  (65) | yes  (61) | yes  (61) | no  (65) |   |   |
| Canada | yes  (63) | yes  (63) | yes  (63) | yes  (63) | no  (63) | no  (65) | no  (65) | no  (63) |   |   |
| Caribbean, Guam and other places dialed like a state | yes  (65) | yes  (65) | yes  (65) | no  (65) | no  (65) | no  (65) | no  (65) | no  (65) |   |   |
| Germany, Spain, Italy | yes  (63) | yes  (63) | yes  (63) | yes  (63) | no  (63) | no  (65) | no  (65) | no  (63) |   |   |
| Rest of the world | yes  (3) | yes  (3) | yes  (3) | no  (3) | no  (3) | no  (3) | no  (3) | no  (3) |   |   |
| Toll-free | yes  (5) | yes  (5) | yes  (5) | yes  (5) | yes  (5) | yes  (5) | yes  (5) | no  (5) |   |   |
| Operator | yes  (65) | yes  (65) | yes  (65) | no  (65) | no  (65) | no  (65) | no  (65) | no  (65) |   |   |
| Directory assistance | yes  (65) | yes  (65) | yes  (65) | no  (65) | no  (65) | no  (65) | no  (65) | no  (65) |   |   |
| 900 and 976 | no | no | no | no | no | no | no | no |   |   |
| 311 and 988 | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | yes  (4) | no  (4) |   |   |
| 911 | yes  (1) | yes  (1) | yes  (1) | yes  (1) | yes  (1) | yes  (1) | yes  (1) | yes  (1) |   |   |
| In brackets: the route pattern the switch picks for that class. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tables**

| Numbering, holidays, priority callers, outside coverage numbers, announcements |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Key step 8     change public-unknown-numbering 5 |   |   |   |   |   |   |
| Twelve new rows. The switch uses the closest match. Keyed before any set exists, so that no set can dial 911 without its number. |   |   |   |   |   |   |
| Ext Len | Ext Code | Trk Grp(s) | CPN Prefix | Total CPN Len | For |   |
| 5 | 461 | 1 | 2125550120 | 10 | Every 461 extension not listed more closely below |   |
| 5 | 462 | 1 | 2125550120 | 10 | Every 462 extension not listed more closely below, including supervisor log-ins |   |
| 5 | 4610 | 1 | 2125550121 | 10 | Dispatch desks 46101 to 46109 |   |
| 5 | 4624 | 1 | 2125550121 | 10 | Dispatcher log-ins 46241 to 46248. A logged-in set sends the number of the log-in, not the desk |   |
| 5 | 46125 | 1 | 2125550125 | 10 | Fax Main |   |
| 5 | 46152 | 1 | 2125550152 | 10 | Fax Purchasing |   |
| 5 | 46290 | 1 | 2125550190 | 10 | 911 zone B-06-W |   |
| 5 | 46291 | 1 | 2125550191 | 10 | 911 zone B-06-E |   |
| 5 | 46292 | 1 | 2125550192 | 10 | 911 zone B-07-N |   |
| 5 | 46293 | 1 | 2125550193 | 10 | 911 zone B-07-S |   |
| 5 | 46294 | 1 | 2125550194 | 10 | 911 zone B-GR-N |   |
| 5 | 46295 | 1 | 2125550195 | 10 | 911 zone B-GR-D |   |
| Key step 9     change holiday-table 6 |   |   |   |   |   |   |
| Name: TN14 Office.  Fourteen of the fifteen rows are used. Table 1 is left alone. |   |   |   |   |   |   |
| START Month Day | START Hour Min | END Month Day | END Hour Min | Description |   | Date in this period |
| 04 03 | 00 00 | 04 03 | 23 59 | Good Friday |   | Fri Apr 3, 2026 |
| 05 25 | 00 00 | 05 25 | 23 59 | Memorial Day |   | Mon May 25, 2026 |
| 06 19 | 00 00 | 06 19 | 23 59 | Juneteenth |   | Fri Jun 19, 2026 |
| 07 03 | 00 00 | 07 03 | 23 59 | Independence Day taken |   | Fri Jul 3, 2026. July 4 is a Saturday, so the day before (16.2) |
| 09 07 | 00 00 | 09 07 | 23 59 | Labor Day |   | Mon Sep 7, 2026 |
| 10 12 | 00 00 | 10 12 | 23 59 | Columbus Day |   | Mon Oct 12, 2026 |
| 11 03 | 00 00 | 11 03 | 23 59 | Election Day |   | Tue Nov 3, 2026 |
| 11 11 | 00 00 | 11 11 | 23 59 | Veterans Day |   | Wed Nov 11, 2026 |
| 11 25 | 13 00 | 11 25 | 23 59 | Thanksgiving Eve 1 pm |   | Wed Nov 25, 2026, closes 13:00 |
| 11 26 | 00 00 | 11 26 | 23 59 | Thanksgiving |   | Thu Nov 26, 2026 |
| 11 27 | 00 00 | 11 27 | 23 59 | Day after Thanksgiving |   | Fri Nov 27, 2026 |
| 12 24 | 13 00 | 12 24 | 23 59 | Christmas Eve 1 pm |   | Thu Dec 24, 2026, closes 13:00 |
| 12 25 | 00 00 | 12 25 | 23 59 | Christmas Day |   | Fri Dec 25, 2026 |
| 01 01 | 00 00 | 01 01 | 23 59 | New Years Day |   | Fri Jan 1, 2027 |
| The table holds no year. It is right from March 28, 2026 through January 1, 2027. Key the 2027 dates in the first week of January 2027. |   |   |   |   |   |   |
| Key step 10     change vector-routing-table 6 |   |   |   |   |   |   |
| Number: 6.  Name: TN14 Priority.  Sort? n |   |   |   |   |   |   |
| Row | Number | Account |   |   |   |   |
| 1 | 2125550101 | East River Infirmary |   |   |   |   |
| 2 | 2125550102 | East River Infirmary, Pavilion |   |   |   |   |
| 3 | 2125550104 | St. Aldhelm's Hospital |   |   |   |   |
| 4 | 2125550105 | St. Aldhelm's Hospital, engineering |   |   |   |   |
| 5 | 2125550107 | Carver Houses Tenants Assn. |   |   |   |   |
| 6 | 6465550103 | Lenox Dialysis Center |   |   |   |   |
| 7 | 6465550105 | Amsterdam Nursing Residence |   |   |   |   |
| 8 | 6465550106 | Amsterdam Nursing Residence, night desk |   |   |   |   |
| 9 | 2125550109 | Hellgate Senior Housing |   |   |   |   |
| 10 | 6465550109 | Morningside Rehabilitation |   |   |   |   |
| 11 | 3325550141 | Murray Street Courts, facilities |   |   |   |   |
| 12 | 3325550144 | Municipal Archive Annex |   |   |   |   |
| 13 | 6465550112 | Cooper Eye Clinic |   |   |   |   |
| 14 | 2125550113 | Kips Bay Surgery Center |   |   |   |   |
| 15 | 7185550103 | Grand Concourse Senior Homes |   |   |   |   |
| 16 | 7185550108 | Flatlands Hospital |   |   |   |   |
| 17 | 7185550109 | Flatlands Hospital, engineering |   |   |   |   |
| 18 | 3475550116 | Astoria Dialysis |   |   |   |   |
| 19 | 9295550121 | Jamaica Bay Nursing |   |   |   |   |
| 20 | 7185550127 | Cathedral School for the Deaf |   |   |   |   |
| Key step 11     change coverage remote 1, page 2 |   |   |   |   |   |   |
| Two entries. The 1 after the 9 is needed. |   |   |   |   |   |   |
| Entry | Digits |   | For |   |   |   |

… (10 more rows in the original file)

**Sheet: Stations**

| The 82 sets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key step 13     add coverage path 600 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Own mailbox. The other paths need answer groups and are keyed at step 17. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coverage Path Number |   |   | Cvg Enabled for VDN Route-To Party? |   |   | Hunt after Coverage? |   | Criteria, inside and outside call alike |   |   |   |   | Point1 |   |
| 600 |   |   | n |   |   | n |   | Active? y   Busy? y   Don't Answer? y  Number of Rings: 4   All? n |   |   |   |   | h99 |   |
| Key step 14     add station (extension) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First the fields that are the same for a group, then one row for each set. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set |   |   | Fields the same for the whole group |   |   |   |   |   |   |   |   |   |   |   |
| J179, 72 sets |   |   | Type: 9611    Port: IP    TN: 14    IP SoftPhone? n    Emergency Location Ext: from the table, Always Use? y    Auto Answer: none    Data Restriction? n    Bridged Call Alerting? n    Restrict Last Appearance? y, but n for G2 and G3<br>Security Code: eight digits, drawn at random when keying and … |   |   |   |   |   |   |   |   |   |   |   |
| 2500 analog, 10 sets |   |   | Type: 2500    Port: from the table    TN: 14    Call Waiting Indication? n    Att. Call Waiting Indication? n    Message Waiting Indicator: none    Emergency Location Ext: from the table    Data Restriction? y for the two fax lines, n for wall phones |   |   |   |   |   |   |   |   |   |   |   |
| Feature buttons (J179). Every set begins with call-appr on buttons 1 to 3. Buttons marked \* are keyed at step 20, when the extension they point to exists. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group |   |   | Buttons and extras |   |   |   |   |   |   |   |   |   |   |   |
| G1 Office |   |   | none beyond 1 to 3 |   |   |   |   |   |   |   |   |   |   |   |
| G2 Dispatch |   |   | 4 call-appr    5 auto-in Grp: (blank)    6 aux-work RC: (blank) Grp: (blank)    7 after-call Grp: (blank)    8 release |   |   |   |   |   |   |   |   |   |   |   |
| G3 Supervisor |   |   | 4 call-appr    5 crss-alert    6 serv-obsrv    7 auto-in Grp: (blank)    8 aux-work RC: (blank) Grp: (blank)    9 after-call Grp: (blank)    10 release |   |   |   |   |   |   |   |   |   |   |   |
| G4 Dispatch Manager |   |   | 4 serv-obsrv    5 crss-alert |   |   |   |   |   |   |   |   |   |   |   |
| G5 Outside forwarding |   |   | 4 call-fwd Ext: (blank) |   |   |   |   |   |   |   |   |   |   |   |
| G6 Executive assistant |   |   | 4 to 11 \* brdg-appr, lines of 46201 to 46204 |   |   |   |   |   |   |   |   |   |   |   |
| G7 Testing |   |   | 4 \* aut-msg-wt Ext: 46262 |   |   |   |   |   |   |   |   |   |   |   |
| G8 Accounts |   |   | 4 \* aut-msg-wt Ext: 46263 |   |   |   |   |   |   |   |   |   |   |   |
| G9 Reception |   |   | \* Message Lamp Ext: 46260 (field on page 1, not a button) |   |   |   |   |   |   |   |   |   |   |   |
| G10 Parts Counter |   |   | \* Message Lamp Ext: 46264 (field on page 1, not a button) |   |   |   |   |   |   |   |   |   |   |   |
| Classes of service used, COS group 1. Nothing on the form is changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COS | Auto Callback |   | Call Fwd-All | Call Fwd Busy/DA |   | Restrict Call Fwd-Off Net |   | Data Privacy |   | Trk-to-Trk Transfer Override |   | Used for |   |   |
| 1 | y |   | y | y |   | y |   | n |   | n |   | Office: may forward inside the building |   |   |
| 2 | y |   | y | y |   | n |   | n |   | n |   | Rooms 701 to 704 and the three superintendents: may forward outside |   |   |
| 4 | n |   | n | n |   | y |   | n |   | n |   | Wall phones, Training Room, conference rooms, Boardroom |   |   |
| 5 | y |   | n | n |   | y |   | n |   | n |   | Dispatch desks and the supervisors' desks |   |   |
| 7 | n |   | n | n |   | y |   | y |   | n |   | Fax lines. Data privacy keeps tones off a fax call |   |   |
| Coverage Path 1 marked \* is left blank now and keyed at step 20. A dash means no coverage path at all. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Room | Name | Extension | Set | Type | Port | Direct number | COR | COS | Coverage Path 1 | Emergency Location Ext | Zone | Button group | Mailbox |
| 1 | 600 | Reception 1 | 46161 | J179 | 9611 | IP | none | 64 | 1 | — | 46290 | B-06-W | G9 Reception | no |
| 2 | 600 | Reception 2 | 46162 | J179 | 9611 | IP | none | 64 | 1 | — | 46290 | B-06-W | G9 Reception | no |
| 3 | 601 | Conference A | 46163 | J179 | 9611 | IP | none | 64 | 4 | — | 46290 | B-06-W | G1 Office | no |
| 4 | 602 | Fax Main | 46125 | 2500 | 2500 | 001V401 | 212-555-0125 | 64 | 7 | — | 46290 | B-06-W | Analog | no |
| 5 | 602 | Copy Room | 46211 | 2500 | 2500 | 001V402 | none | 67 | 4 | — | 46290 | B-06-W | Analog | no |
| 6 | 610 | Deborah Burke | 46126 | J179 | 9611 | IP | 212-555-0126 | 66 | 1 | 600 | 46290 | B-06-W | G4 Dispatch Manager | yes |
| 7 | 611 | Dispatch Supv 1 | 46111 | J179 | 9611 | IP | none | 66 | 5 | — | 46290 | B-06-W | G3 Supervisor | no |
| 8 | 611 | Dispatch Supv 2 | 46112 | J179 | 9611 | IP | none | 66 | 5 | — | 46290 | B-06-W | G3 Supervisor | no |
| 9 | 612 | Dispatch 1 | 46101 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 10 | 612 | Dispatch 2 | 46102 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 11 | 612 | Dispatch 3 | 46103 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 12 | 612 | Dispatch 4 | 46104 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 13 | 612 | Dispatch 5 | 46105 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 14 | 612 | Dispatch 6 | 46106 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 15 | 612 | Dispatch 7 | 46107 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 16 | 612 | Dispatch 8 | 46108 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 17 | 612 | Dispatch 9 | 46109 | J179 | 9611 | IP | none | 65 | 5 | 604 \* | 46290 | B-06-W | G2 Dispatch | no |
| 18 | 613 | Break Room 6 | 46212 | 2500 | 2500 | 001V403 | none | 67 | 4 | — | 46290 | B-06-W | Analog | no |
| 19 | 614 | IT Support | 46230 | J179 | 9611 | IP | 646-555-0130 | 64 | 1 | 600 | 46291 | B-06-E | G1 Office | yes |
| 20 | 614 | Telecom Closet | 46213 | 2500 | 2500 | 001V404 | none | 67 | 4 | — | 46291 | B-06-E | Analog | no |
| 21 | 615 | Training Room | 46165 | J179 | 9611 | IP | none | 67 | 4 | — | 46291 | B-06-E | G1 Office | no |
| 22 | 620 | Testing Manager | 46127 | J179 | 9611 | IP | 212-555-0127 | 64 | 1 | 600 | 46291 | B-06-E | G1 Office | yes |
| 23 | 620 | Testing 1 | 46171 | J179 | 9611 | IP | none | 64 | 1 | 600 | 46291 | B-06-E | G7 Testing | yes |
| 24 | 620 | Testing 2 | 46172 | J179 | 9611 | IP | none | 64 | 1 | 600 | 46291 | B-06-E | G7 Testing | yes |
| 25 | 620 | Testing 3 | 46173 | J179 | 9611 | IP | none | 64 | 1 | 600 | 46291 | B-06-E | G7 Testing | yes |
| 26 | 620 | Testing 4 | 46174 | J179 | 9611 | IP | none | 64 | 1 | 600 | 46291 | B-06-E | G7 Testing | yes |
| 27 | 622 | Accounts 1 | 46181 | J179 | 9611 | IP | none | 64 | 1 | 600 | 46291 | B-06-E | G8 Accounts | yes |
| 28 | 622 | Accounts 2 | 46182 | J179 | 9611 | IP | none | 64 | 1 | 600 | 46291 | B-06-E | G8 Accounts | yes |
| 29 | 622 | Accounts 3 | 46183 | J179 | 9611 | IP | none | 64 | 1 | 600 | 46291 | B-06-E | G8 Accounts | yes |

… (53 more rows in the original file)

**Sheet: Coverage**

| Answer groups, coverage paths and extensions without a set |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Key step 15     change feature-access-codes |   |   |   |   |   |   |   |   |   |   |   |
| Two codes that have none today. They let a clerk step out of the Testing or Accounts group. |   |   |   |   |   |   |   |   |   |   |   |
| Field on the screen |   |   | Value |   | How it is used |   |   |   |   |   |   |
| Hunt Group Busy Activation Access Code |   |   | \*65 |   | Clerk dials \*65 63 (Testing) or \*65 64 (Accounts) |   |   |   |   |   |   |
| Hunt Group Busy Deactivation |   |   | #65 |   | Clerk dials #65 63 or #65 64 |   |   |   |   |   |   |
| Key step 16     add coverage answer-group 60 to add coverage answer-group 66 |   |   |   |   |   |   |   |   |   |   |   |
| Every member rings at the same time. |   |   |   |   |   |   |   |   |   |   |   |
| Group Number | Group Name | Group members, Ext |   |   |   |   |   |   | Who |   |   |
| 60 | TN14 ENTRAP DESKS | 46101  46102  46103  46104  46105  46106  46107  46108  46109  46111  46112 |   |   |   |   |   |   | Dispatch 1 to 9, Dispatch Supv 1 and 2 |   |   |
| 61 | TN14 SUPV | 46111  46112 |   |   |   |   |   |   | Dispatch Supv 1 and 2 |   |   |
| 62 | TN14 RECEPTION | 46161  46162 |   |   |   |   |   |   | Reception 1 and 2 |   |   |
| 63 | TN14 HR | 46142  46143 |   |   |   |   |   |   | Human Resources 1 and 2 |   |   |
| 64 | TN14 PARTS COUNTER | 46191  46192  46193 |   |   |   |   |   |   | Parts Counter 1 to 3 |   |   |
| 65 | TN14 PURCHASING | 46151  46225 |   |   |   |   |   |   | Purchasing 1 and 2 |   |   |
| 66 | TN14 EXEC ASSTS | 46140  46141 |   |   |   |   |   |   | Exec Assistant 1 and 2 |   |   |
| Key step 17     add coverage path 601 to add coverage path 610 |   |   |   |   |   |   |   |   |   |   |   |
| Cvg Enabled for VDN Route-To Party? n.  Hunt after Coverage? n.  Next Path Number: blank.  Criteria are the same for inside and outside calls. All? y sends the call to Point1 with no ring first. Key the Rng on every point: left blank, the switch uses 3 rings. |   |   |   |   |   |   |   |   |   |   |   |
| Coverage Path | For | Active? | Busy? | Don't Answer? | Number of Rings | All? | Point1 | Point2 | Point3 | Point4 | Used by |
| 601 | Entrapment, all desks | n | n | n |   | y | c60  Rng: 4 | r60  Rng: 4 | r61  Rng: 4 | 20100 | 46271 |
| 602 | Entrapment, late | n | n | n |   | y | c60  Rng: 2 | r60  Rng: 4 | r61  Rng: 4 | 20100 | 46272 |
| 603 | Entrapment, Bell Harbor | n | n | n |   | y | r60  Rng: 4 | r61  Rng: 4 | 20100 |   | 46273 |
| 604 | Dispatch desks, own extension | n | y | y | 3 | n | c61 |   |   |   | 46101 to 46109, 46241 to 46248 |
| 605 | Executives | n | y | y | 3 | n | c66  Rng: 3 | h99 |   |   | 46201 to 46204 |
| 606 | Testing group | n | y | y | 20 | n | h99 |   |   |   | hunt group 63 |
| 607 | Accounts group | n | y | y | 15 | n | h99 |   |   |   | hunt group 64 |
| 608 | Main number | n | n | n |   | y | c62  Rng: 4 | c63  Rng: 4 | h99 |   | 46260 |
| 609 | Parts number | n | n | n |   | y | c64  Rng: 4 | c65  Rng: 4 | h99 |   | 46264 |
| 610 | 911 call-back | n | n | n |   | y | c61  Rng: 4 | 20100 |   |   | 46290 to 46295 |
| c is an answer group, r an outside number (r60 Bell Harbor, r61 Mineola), h99 voicemail, 20100 building security. Shaded: the entrapment paths. |   |   |   |   |   |   |   |   |   |   |   |
| Key step 18     add station 46260, 46264, 46271, 46272, 46273 |   |   |   |   |   |   |   |   |   |   |   |
| Extensions with no set. The vectors send calls to them so that the coverage path can do the ringing. Type: 9611.  Port: X.  TN: 14.  COR: 68 for 46260 and 46264, 69 for the other three.  COS: 2, because COS 1 would stop a call leaving the building.  Emergency Location Ext: 46290. |   |   |   |   |   |   |   |   |   |   |   |
| Extension | Name |   | Coverage Path 1 | What it does |   |   |   |   |   |   |   |
| 46260 | MAIN |   | 608 | Main mailbox. Rings Reception, then Human Resources |   |   |   |   |   |   |   |
| 46264 | PARTS |   | 609 | Parts mailbox. Rings the counter, then Purchasing |   |   |   |   |   |   |   |
| 46271 | ENTRAPMENT DESKS |   | 601 | All eleven desks for 4 rings, then Bell Harbor |   |   |   |   |   |   |   |
| 46272 | ENTRAPMENT DESKS LATE |   | 602 | All eleven desks for 2 rings, then Bell Harbor |   |   |   |   |   |   |   |
| 46273 | ENTRAPMENT BELL HARBOR |   | 603 | Bell Harbor at once |   |   |   |   |   |   |   |

**Sheet: Groups**

| Testing and Accounts groups, second pass on the sets, dispatch skills |   |   |   |   |
|---|---|---|---|---|
| Key step 19     add hunt-group 63 and add hunt-group 64 |   |   |   |   |
| Ringing groups, not ACD. They use no license. |   |   |   |   |
| Field on the screen | Group 63 | Group 64 | Note |   |
| Group Name | TN14 TESTING | TN14 ACCOUNTS |   |   |
| Group Extension | 46262 | 46263 | Also the number of the mailbox |   |
| Group Type | ucd-mia | circ | 63: longest free. 64: each in turn |   |
| TN / COR | 14 / 68 | 14 / 68 |   |   |
| ACD? / Queue? / Vector? | n / y / n | n / y / n |   |   |
| Queue Length | 6 | 4 | Callers waiting, not counting those being served |   |
| Coverage Path | 606 | 607 | 20 rings = 2 minutes. 15 rings = 90 seconds |   |
| Message Center | none | none | The coverage path leads to voicemail |   |
| Group Member Assignments, Ext | 46171 46172 46173 46174 | 46181 46182 46183 46184 |   |   |
| Key step 20     change station, second pass |   |   |   |   |
| Fields left out at step 14 because the object they point to did not exist. |   |   |   |   |
| Extensions | Field | Value |   |   |
| 46101 to 46109 | Coverage Path 1 | 604 |   |   |
| 46201 to 46204 | Coverage Path 1 | 605 |   |   |
| 46140 and 46141 | Buttons 4 to 11 | 4 brdg-appr B:1 E:46201<br>5 brdg-appr B:2 E:46201<br>6 brdg-appr B:1 E:46202<br>7 brdg-appr B:2 E:46202<br>8 brdg-appr B:1 E:46203<br>9 brdg-appr B:2 E:46203<br>10 brdg-appr B:1 E:46204<br>11 brdg-appr B:2 E:46204 |   |   |
| 46171 to 46174 | Button 4 | aut-msg-wt Ext: 46262 |   |   |
| 46181 to 46184 | Button 4 | aut-msg-wt Ext: 46263 |   |   |
| 46161 and 46162 | Message Lamp Ext | 46260 |   |   |
| 46191 to 46193 | Message Lamp Ext | 46264 |   |   |
| 46290 to 46295 | Coverage Path 1 / COR / TN | 610 / 68 / 14   The six 911 call-back extensions already exist. These three fields make sure a ring back from the city is answered |   |   |
| Key step 21     add hunt-group 60, 61, 62 |   |   |   |   |
| Dispatch skills. Redirect to VDN is keyed later, at steps 24 and 27, because the VDN does not exist yet. |   |   |   |   |
| Field on the screen | Group 60 | Group 61 | Group 62 | Note |
| Group Name | TN14 ENTRAPMENT | TN14 ENTRAP WAIT | TN14 SERVICE |   |
| Group Extension | 46265 | 46266 | 46267 |   |
| Group Type | ucd-mia | ucd-mia | ucd-mia | The dispatcher who has been free longest |
| TN / COR | 14 / 69 | 14 / 69 | 14 / 69 |   |
| ACD? / Queue? / Vector? / Skill? | y / y / y / y | y / y / y / y | y / y / y / y |   |
| Measured | internal | internal | internal |   |
| Multiple Call Handling | none | none | none | A dispatcher with any call on the set is not offered a service call |
| Redirect on No Answer (rings) | 2 | 2 | 3 | Leave the VDN field blank for now |
| Coverage Path | blank | blank | blank |   |
| Entrapment has two skills because the seconds left are different. Skill 60 takes a call that finds a dispatcher free: up to 12 s have gone if nobody picks up. Skill 61 takes a call that has had to wait: up to 28 s have gone. |   |   |   |   |

**Sheet: Entrapment**

| Entrapment: vectors, numbers and seconds |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 646-555-0121, 646-555-0122, and key 1 at Service Dispatch. Every header field of the vectors other than Number and Name is display only or left as it stands. |   |   |   |   |   |   |   |   |
| Key step 22     change vector 60, 61, 62 |   |   |   |   |   |   |   |   |
| change vector 60        Number: 60    Name: TN14 Entrapment |   |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |   |
| 01 | wait-time 0 secs hearing ringback | Caller hears ringing from the first instant |   |   |   |   |   |   |
| 02 | goto step 11 if time-of-day is all 23:00 to all 06:00 | Night. Straight to Bell Harbor, step 11 |   |   |   |   |   |   |
| 03 | goto step 10 if staffed-agents in skill 60 &lt; 1 | Nobody is logged in. Ring every desk at once, step 10 |   |   |   |   |   |   |
| 04 | goto step 8 if available-agents in skill 60 &lt; 1 | Every dispatcher is busy or away. Wait in line, step 8 |   |   |   |   |   |   |
| 05 | queue-to skill 60 pri t | A dispatcher is free. The call rings there now and leaves the vector. Two rings unanswered sends it to VDN 46274 |   |   |   |   |   |   |
| 06 | wait-time 4 secs hearing ringback | Reached only if that dispatcher was taken by another call in the same instant |   |   |   |   |   |   |
| 07 | goto step 10 if unconditionally | Then ring every desk |   |   |   |   |   |   |
| 08 | queue-to skill 61 pri t | First in line for the next dispatcher to come free. Two rings unanswered at that desk sends it to VDN 46275 |   |   |   |   |   |   |
| 09 | wait-time 16 secs hearing ringback | The longest an entrapment call stands in line |   |   |   |   |   |   |
| 10 | route-to number 46271 with cov y if unconditionally | Nine dispatch desks and both supervisors' desks ring for 4 rings, then Bell Harbor (coverage path 601) |   |   |   |   |   |   |
| 11 | route-to number 46273 with cov y if unconditionally | Bell Harbor, then Mineola, then lobby security (coverage path 603) |   |   |   |   |   |   |
| 12 | route-to number 917185550142 with cov n if unconditionally | Used only if step 11 could not be carried out |   |   |   |   |   |   |
| 13 | wait-time 5 secs hearing ringback | All outside lines were busy. Try again |   |   |   |   |   |   |
| 14 | goto step 11 if unconditionally | Never ends in a busy tone, a recording or a dropped call |   |   |   |   |   |   |
| change vector 61        Number: 61    Name: TN14 Entrap unans |   |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |   |
| 01 | route-to number 46271 with cov y if unconditionally | At most 12 seconds gone. All eleven desks, 4 rings, then Bell Harbor (path 601) |   |   |   |   |   |   |
| 02 | route-to number 46273 with cov y if unconditionally | Bell Harbor direct, if step 1 could not be carried out |   |   |   |   |   |   |
| 03 | route-to number 917185550142 with cov n if unconditionally | As vector 60 step 12 |   |   |   |   |   |   |
| 04 | wait-time 5 secs hearing ringback | As vector 60 step 13 |   |   |   |   |   |   |
| 05 | goto step 1 if unconditionally | Never drops the call |   |   |   |   |   |   |
| change vector 62        Number: 62    Name: TN14 Entrap late |   |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |   |
| 01 | route-to number 46272 with cov y if unconditionally | At most 28 seconds gone. All eleven desks, 2 rings only, then Bell Harbor (path 602) |   |   |   |   |   |   |
| 02 | route-to number 46273 with cov y if unconditionally | Bell Harbor direct, if step 1 could not be carried out |   |   |   |   |   |   |
| 03 | route-to number 917185550142 with cov n if unconditionally | As vector 60 step 12 |   |   |   |   |   |   |
| 04 | wait-time 5 secs hearing ringback | As vector 60 step 13 |   |   |   |   |   |   |
| 05 | goto step 1 if unconditionally | Never drops the call |   |   |   |   |   |   |
| Key step 23     add vdn 46221, 46222, 46277, 46274, 46275 |   |   |   |   |   |   |   |   |
| Destination: Vector Number. 46277 is where key 1 at Service Dispatch leads. 46274 and 46275 take calls a dispatcher let ring. |   |   |   |   |   |   |   |   |
| Extension | Name | Vector Number | Allow VDN Override? | COR | TN | Measured | Public number |   |
| 46221 | ENTRAPMENT 0121 | 60 | n | 69 | 14 | internal | 646-555-0121 |   |
| 46222 | ENTRAPMENT 0122 | 60 | n | 69 | 14 | internal | 646-555-0122 |   |
| 46277 | ENTRAPMENT PRESS 1 | 60 | n | 69 | 14 | internal | none |   |
| 46274 | ENTRAPMENT UNANSWERED | 61 | n | 69 | 14 | internal | none |   |
| 46275 | ENTRAPMENT LATE | 62 | n | 69 | 14 | internal | none |   |
| Key step 24     change hunt-group 60, change hunt-group 61 |   |   |   |   |   |   |   |   |
| Group | Field on the screen | Value |   |   |   |   |   |   |
| 60 | Redirect on No Answer (rings) 2, Redirect to VDN | 46274 |   |   |   |   |   |   |
| 60 | Redirect on IP/OPTIM Failure to VDN | 46274 |   |   |   |   |   |   |
| 61 | Redirect on No Answer (rings) 2, Redirect to VDN | 46275 |   |   |   |   |   |   |
| 61 | Redirect on IP/OPTIM Failure to VDN | 46275 |   |   |   |   |   |   |
| Seconds, for every way the call can go |   |   |   |   |   |   |   |   |
| Counted from the moment the call reaches the switch. One ring is 6 s. Setting up the outside call is allowed 3 s. Clause 3.5 allows 45 s in all. |   |   |   |   |   |   |   |   |
| Way | What happens | In line, up to | At one desk, up to | All eleven desks | Bell Harbor dialed at | Bell Harbor ringing by | Dispatchers have had | Supervisors have had |
| A | Every dispatcher is busy, or logged in but away | 16 | 0 | 24 | 40 | 43 | 40 s | 24 s |
| B | A dispatcher is free and does not pick up | 0 | 12 | 24 | 36 | 39 | 36 s | 24 s |
| C | Waits, rings at a dispatcher who has just come free, and that dispatcher does not pick up | 16 | 12 | 12 | 40 | 43 | 40 s | 12 s |
| D | Free dispatcher taken by another call in the same instant, then as B | 4 | 12 | 24 | 40 | 43 | 40 s | 24 s |
| E | Nobody is logged in, or the switch has refused log-ins | 0 | 0 | 24 | 24 | 27 | 24 s | 24 s |
| F | Every dispatch and supervisor set is out of service | 0 | 0 | 0 | 0 | 3 | 0 s | 0 s |
| G | 23:00 to 06:00 | 0 | 0 | 0 | 0 | 3 | 0 s | 0 s |
| H | Key 1 at Service Dispatch. Counted from the key | as A to G |   |   |   | 43 |   |   |
| After Bell Harbor is dialed: no answer in 4 rings (24 s) moves the call to Mineola, 4 more rings to building security. A busy number, or no free outside line, moves it on at once. Bell Harbor undertakes to answer within three rings, 18 s. |   |   |   |   |   |   |   |   |
| In way F the switch may take a moment to mark the sets dead. Until it does, the call runs as A or B and is still inside 45 s. Way C is the one case where supervisors have less than 20 s. Clause 3.5 says it overrides. In ways A and D a wait and a ring at one desk are as long as they can be. Usually … |   |   |   |   |   |   |   |   |

**Sheet: Service**

| Service Dispatch: vectors and numbers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 212-555-0121, 06:00 to 23:00 every day. The clock in the remarks starts when the call reaches the switch. |   |   |   |   |   |   |   |
| Key step 25     change vector 63, 64 |   |   |   |   |   |   |   |
| change vector 63        Number: 63    Name: TN14 Service |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |
| 01 | wait-time 0 secs hearing ringback | Ringing from the first instant |   |   |   |   |   |
| 02 | goto step 19 if time-of-day is all 23:00 to all 06:00 | Closed. Bell Harbor message line. No holiday test: Dispatch is open every day |   |   |   |   |   |
| 03 | collect 1 digits after announcement 46281 for none | A1, 9 s, then 10 s in which 1 still works (building-wide prompting timeout). 0:19 gone |   |   |   |   |   |
| 04 | route-to number 46277 with cov n if digit = 1 | Pressed 1: entrapment number, vector 60, clock starts again |   |   |   |   |   |
| 05 | goto step 19 if staffed-agents in skill 62 &lt; 1 | Nobody logged in: do not hold the caller |   |   |   |   |   |
| 06 | goto step 9 if ani in table 6 | Caller is on the priority list, step 9 |   |   |   |   |   |
| 07 | queue-to skill 62 pri m | Ordinary service caller |   |   |   |   |   |
| 08 | goto step 10 if unconditionally |   |   |   |   |   |   |
| 09 | queue-to skill 62 pri h | Priority account: ahead of pri m |   |   |   |   |   |
| 10 | wait-time 41 secs hearing music | To 1:00 on the caller's clock |   |   |   |   |   |
| 11 | announcement 46282 | A2 at 1:00 |   |   |   |   |   |
| 12 | wait-time 86 secs hearing music | To 2:30 |   |   |   |   |   |
| 13 | goto step 19 if staffed-agents in skill 62 &lt; 1 | Dispatch has closed or logged out since |   |   |   |   |   |
| 14 | announcement 46282 | A2 at 2:30 |   |   |   |   |   |
| 15 | wait-time 86 secs hearing music | To 4:00 |   |   |   |   |   |
| 16 | goto step 19 if staffed-agents in skill 62 &lt; 1 |   |   |   |   |   |   |
| 17 | announcement 46282 | A2 at 4:00 |   |   |   |   |   |
| 18 | wait-time 56 secs hearing music | To 5:00 |   |   |   |   |   |
| 19 | route-to number 917185550144 with cov n if unconditionally | At 5:00, Bell Harbor message line. An operator, not voicemail |   |   |   |   |   |
| 20 | wait-time 30 secs hearing music | All outside lines were busy. The caller is still in the queue |   |   |   |   |   |
| 21 | goto step 19 if unconditionally | Try again |   |   |   |   |   |
| change vector 64        Number: 64    Name: TN14 Service retn |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |
| 01 | goto step 6 if staffed-agents in skill 62 &lt; 1 | Nobody left to take it |   |   |   |   |   |
| 02 | queue-to skill 62 pri t | Front of the service queue, ahead of priority accounts. Still behind every entrapment |   |   |   |   |   |
| 03 | wait-time 60 secs hearing music |   |   |   |   |   |   |
| 04 | announcement 46282 | A2 |   |   |   |   |   |
| 05 | wait-time 56 secs hearing music | To 2:00 after coming back |   |   |   |   |   |
| 06 | route-to number 917185550144 with cov n if unconditionally | Bell Harbor message line |   |   |   |   |   |
| 07 | wait-time 30 secs hearing music | All outside lines were busy |   |   |   |   |   |
| 08 | goto step 6 if unconditionally | Try again |   |   |   |   |   |
| Key step 26     add vdn 46121, 46276 |   |   |   |   |   |   |   |
| Allow VDN Override? y on 46121 makes the dispatcher's display change to ENTRAPMENT PRESS 1 when a caller presses 1. |   |   |   |   |   |   |   |
| Extension | Name | Vector Number | Allow VDN Override? | COR | TN | Measured | Public number |
| 46121 | SERVICE DISPATCH | 63 | y | 69 | 14 | internal | 212-555-0121 |
| 46276 | SERVICE RETURNED | 64 | n | 69 | 14 | internal | none |
| Key step 27     change hunt-group 62 |   |   |   |   |   |   |   |
| Group | Field on the screen | Value |   |   |   |   |   |
| 62 | Redirect on No Answer (rings) 3, Redirect to VDN | 46276 |   |   |   |   |   |
| 62 | Redirect on IP/OPTIM Failure to VDN | 46276 |   |   |   |   |   |

**Sheet: Office numbers**

| Testing, Accounts, Main and Parts: vectors and numbers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All four test holiday table 6 first, then the hour, then the weekend. |   |   |   |   |   |   |   |
| Key step 28     change vector 65, 66, 67, 68 |   |   |   |   |   |   |   |
| change vector 65        Number: 65    Name: TN14 Testing |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |
| 01 | goto step 6 if holiday in table 6 | Office holiday or early closing |   |   |   |   |   |
| 02 | goto step 6 if time-of-day is all 16:00 to all 07:30 | Weekday night |   |   |   |   |   |
| 03 | goto step 6 if time-of-day is fri 16:00 to mon 07:30 | Weekend |   |   |   |   |   |
| 04 | route-to number 46262 with cov y if unconditionally | Open |   |   |   |   |   |
| 05 | goto step 7 if unconditionally | Group could not be reached: mailbox |   |   |   |   |   |
| 06 | announcement 46283 | Closed announcement |   |   |   |   |   |
| 07 | messaging skill 99 for extension 46262 | Mailbox |   |   |   |   |   |
| 08 | disconnect after announcement none | Used only if voicemail is down |   |   |   |   |   |
| change vector 66        Number: 66    Name: TN14 Accounts |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |
| 01 | goto step 6 if holiday in table 6 | Office holiday or early closing |   |   |   |   |   |
| 02 | goto step 6 if time-of-day is all 17:00 to all 08:00 | Weekday night |   |   |   |   |   |
| 03 | goto step 6 if time-of-day is fri 17:00 to mon 08:00 | Weekend |   |   |   |   |   |
| 04 | route-to number 46263 with cov y if unconditionally | Open |   |   |   |   |   |
| 05 | goto step 7 if unconditionally | Group could not be reached: mailbox |   |   |   |   |   |
| 06 | announcement 46284 | Closed announcement |   |   |   |   |   |
| 07 | messaging skill 99 for extension 46263 | Mailbox |   |   |   |   |   |
| 08 | disconnect after announcement none | Used only if voicemail is down |   |   |   |   |   |
| change vector 67        Number: 67    Name: TN14 Main |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |
| 01 | goto step 6 if holiday in table 6 | Office holiday or early closing |   |   |   |   |   |
| 02 | goto step 6 if time-of-day is all 17:00 to all 08:00 | Weekday night |   |   |   |   |   |
| 03 | goto step 6 if time-of-day is fri 17:00 to mon 08:00 | Weekend |   |   |   |   |   |
| 04 | route-to number 46260 with cov y if unconditionally | Open: both Reception sets (coverage path 608) |   |   |   |   |   |
| 05 | goto step 8 if unconditionally | Reception could not be reached: mailbox |   |   |   |   |   |
| 06 | collect 1 digits after announcement 46285 for none | A5, then 10 s in which 1 still works |   |   |   |   |   |
| 07 | route-to number 46121 with cov n if digit = 1 | Pressed 1: Service Dispatch from the start, day or night |   |   |   |   |   |
| 08 | messaging skill 99 for extension 46260 | Pressed nothing, or another key |   |   |   |   |   |
| 09 | disconnect after announcement none | Used only if voicemail is down |   |   |   |   |   |
| change vector 68        Number: 68    Name: TN14 Parts |   |   |   |   |   |   |   |
| Step | Keyed as | Remark (not keyed) |   |   |   |   |   |
| 01 | goto step 5 if holiday in table 6 | Office holiday or early closing |   |   |   |   |   |
| 02 | goto step 5 if time-of-day is all 15:30 to all 06:30 | Weekday night |   |   |   |   |   |
| 03 | goto step 5 if time-of-day is fri 15:30 to mon 06:30 | Weekend |   |   |   |   |   |
| 04 | route-to number 46264 with cov y if unconditionally | Open |   |   |   |   |   |
| 05 | messaging skill 99 for extension 46264 | Closed: straight to the mailbox |   |   |   |   |   |
| 06 | disconnect after announcement none | Used only if voicemail is down |   |   |   |   |   |
| Key step 29     add vdn 46122, 46123, 46120, 46124 and the fifteen spare numbers |   |   |   |   |   |   |   |
| Extension | Name | Vector Number | Allow VDN Override? | COR | TN | Measured | Public number |
| 46122 | TESTING | 65 | n | 68 | 14 | internal | 212-555-0122 |
| 46123 | ACCOUNTS | 66 | n | 68 | 14 | internal | 212-555-0123 |
| 46120 | MAIN NUMBER | 67 | y | 68 | 14 | internal | 212-555-0120 |
| 46124 | PARTS | 68 | n | 68 | 14 | internal | 212-555-0124 |
| 46130 | SPARE 212 0130 | 67 | y | 68 | 14 | internal | 212-555-0130 |
| 46138 | SPARE 212 0138 | 67 | y | 68 | 14 | internal | 212-555-0138 |
| 46139 | SPARE 212 0139 | 67 | y | 68 | 14 | internal | 212-555-0139 |
| 46154 | SPARE 212 0154 | 67 | y | 68 | 14 | internal | 212-555-0154 |
| 46155 | SPARE 212 0155 | 67 | y | 68 | 14 | internal | 212-555-0155 |
| 46156 | SPARE 212 0156 | 67 | y | 68 | 14 | internal | 212-555-0156 |
| 46157 | SPARE 212 0157 | 67 | y | 68 | 14 | internal | 212-555-0157 |
| 46158 | SPARE 212 0158 | 67 | y | 68 | 14 | internal | 212-555-0158 |
| 46159 | SPARE 212 0159 | 67 | y | 68 | 14 | internal | 212-555-0159 |
| 46220 | SPARE 646 0120 | 67 | y | 68 | 14 | internal | 646-555-0120 |
| 46223 | SPARE 646 0123 | 67 | y | 68 | 14 | internal | 646-555-0123 |
| 46231 | SPARE 646 0131 | 67 | y | 68 | 14 | internal | 646-555-0131 |

… (3 more rows in the original file)

… (4 more sheets in the original file: Log-ins, Voicemail, Numbers in, Test script)

## Letter\_to\_Regina\_Montgomery.docx

[Open the file](output/Letter_to_Regina_Montgomery.docx) · Word document, 39 KB

**Baxter Terminal Buildings Corp., Telephone Shop**

telephone.shop@baxterterminalbuildings.com

March 17, 2026

Regina Montgomery, Director of Operations, Corlears Elevator Service Co.

**Your telephones on March 28: what you will get, and what we need from you**

Dear Ms. Montgomery:

The programming record is in the workbook that comes with this letter. Nothing has been programmed yet. Seven clauses of your Issue 3 will be done differently from the way you wrote them. They are listed below and are settled. Everything else is as you wrote it.

#### Entrapment calls

Both numbers are treated alike. From 06:00 to 23:00 the call goes to a dispatcher, ahead of everyone else waiting. If it has waited 16 seconds, or has rung at one dispatcher for 12 seconds without an answer, every dispatch desk and both supervisors' desks ring together. If nobody picks up, the switch dials Bell Harbor **no later than 40 seconds** after the call arrived. Allowing three seconds to connect, their telephone is ringing **by 43**. Your limit is 45.

From 23:00 to 06:00 the call goes to Bell Harbor at once. If their first number is busy, or is not picked up in 24 seconds, it goes to their second room in Mineola, and after that to our security desk in the lobby, which is staffed day and night. The same protection applies if nobody is logged in, or if the dispatch telephones are dead. The caller never hears a recording or a menu.

#### Where you will get something other than you wrote

| **Clause**                 | **What you will get**                                                                                                                                                                                                                                                                    | **Why**                                                                                                                                                                                     |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **3.4 Order of answering** | Dispatchers, supervisors' desks, Bell Harbor. The superintendent's mobile is left out. The supervisors' desks join after 16 seconds while the dispatchers' keep ringing. They have 24 seconds. In one case they have 12: the call waited, then rang at a dispatcher who did not pick up. | Three turns of 20 seconds make 60, and 3.5 allows 45. A mobile can also answer with voicemail. Bell Harbor rings the superintendent's mobile at once on every call, so he is still reached. |
| **14.1 911 calls**         | 911 goes straight to the city from every set. At the same moment the supervisors' sets, Ms. Burke's and our security desk sound and show which set dialed.                                                                                                                               | Federal law (Kari's Law) does not allow a 911 call to be held for anyone's decision on a system installed since February 2020. Ours dates from June 2021.                                   |
| **4.7 Log-in queues**      | Dispatch is a log-in queue: up to eight dispatchers and both supervisors at once. Testing and Accounts calls ring the clerks' desks with no log-in. A clerk who steps away dials a short code to be passed over.                                                                         | The building has 32 log-in licenses and other tenants have used 22 at once. That leaves ten. Your plan needs 21. At the afternoon overlap, late dispatchers log in as early ones log out.   |
| **4.5 Five minutes**       | As written, except that a call a dispatcher let ring gets up to two more minutes at the front of the queue, and so can pass five in all.                                                                                                                                                 | The switch starts a new clock when a call goes back to the queue.                                                                                                                           |
| **2.1 Extensions**         | Five digits. 212 numbers become 461 and the last two digits, 646 numbers 462 and the last two. Ms. Burke, 212-555-0126, is 46126.                                                                                                                                                        | 0 rings the building operator for every tenant. And 13 endings, 0126 among them, belong to two of your numbers.                                                                             |
| **9.4 Dispatch calling**   | As written, but dispatchers can also reach some counties north of Rockland, such as Orange and Putnam.                                                                                                                                                                                   | The switch sorts calls by area code, and those counties share Rockland's.                                                                                                                   |
| **10.1 Executive sets**    | Callers who are not on your list are refused with a tone, not told in words to ring an assistant.                                                                                                                                                                                        | The refusal sound is one setting for all tenants. Your staff list should show 46140 and 46141 for the four executives.                                                                      |

In addition, the two supervisors' desks cannot be forwarded. A forwarded desk would not ring for an entrapment.

Two things your people will notice. After A1 and A5 there is a pause of up to ten seconds, in which pressing 1 still works. And a dispatcher who lets a queue call ring unanswered gets no more calls from the queue until he or she presses a button to come back.

#### What Corlears must do before the 28th

| **By**            | **What we need**                                                                                                                                                                                                                                                |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Now**           | **Do not cancel your present telephone service.** Closing the account can lose the numbers. Get your carrier's written confirmation that both blocks, 60 numbers, move on March 28 between 07:00 and 09:00, with the two entrapment numbers first and together. |
| **Fri, March 20** | Send us announcements A1 to A5 as sound files.                                                                                                                                                                                                                  |
| **Fri, March 20** | Tell Bell Harbor that live calls start March 28, and book their floor supervisor for our tests on Friday, March 27, 14:00 to 16:00. Ask them to confirm that all 1,352 cab numbers are loaded.                                                                  |
| **Wed, March 25** | Give your dispatchers written notice that their calls may be listened to, have each acknowledge it, and post it. New York law requires this of employers. Your General Counsel should approve the wording.                                                      |
| **Thu, March 26** | Give staff the new extensions. Put a card at each wall phone and in the Training Room: **"Stuck door: dial 46121. 911 goes straight to the city."**                                                                                                             |
| **Fri, March 27** | Send us Ms. Burke, both supervisors, two dispatchers and the eight Testing and Accounts clerks for the day's tests. Ms. Burke collects the log-in passwords, and the greetings for the Main, Testing, Accounts and Parts mailboxes are recorded.                |
| **Sat, March 28** | From 07:00 keep at least two dispatchers **at the old address and two here** until we ring you to say both entrapment numbers have passed. Then have someone press HELP in two elevators, one on each number, that morning and again after 23:00.               |

Ms. Knight will find every clause traced to its programming on the sheet "Clauses", and the entrapment timings on the sheet "Entrapment". We will not start until our supervisor has signed the changes that touch other tenants. Your office holidays are programmed through January 1, 2027. Send us the 2027 dates in December.

Sincerely,

Telephone Shop, Baxter Terminal Buildings Corp.

Enclosed: Corlears_TN14_Programming_Record.xlsx. Copies: Caleb Perry, Deborah Burke, Cheyenne Knight
