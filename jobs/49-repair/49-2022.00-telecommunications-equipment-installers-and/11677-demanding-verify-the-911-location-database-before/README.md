# Verify the 911 location database before cutover

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › demanding assignment for O\*NET task 11677

> **O\*NET task:** Perform database verifications, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check where a 911 call from every phone in eight buildings would send help, list the fixes, and say whether the new service can start. |
|:---|:---|
| Employer (invented) | Pemberton Institution, Washington, DC |
| To hand over | Excel workbook, CSV upload file and two-page Word note |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **22 minutes**, so 98.7% of a person's time is saved (three judges: 21 minutes, 22 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-0047655**  
> **Opened:** Wednesday 15 July 2026  
> **Requested by:** Jennifer Guerrero, Telecommunications Manager, Pemberton Institution (jguerrero@pemberton-inst.org)  
> **Assigned to:** Telecommunications Branch, database verification  
> **Due:** Monday 20 July 2026, noon  
> **Subject:** Verify the 911 location database before the Calder cutover
>
> Good morning, and thank you for taking this one. I asked for you by name, because I know you'll be careful with it.
>
> On Saturday 25 July our 911 calls move to Calder 911 Services. Before then I need the location database checked for every phone we have, in all eight buildings and on the remote softphones. For each phone I want to know where a 911 call would send help and whether that is where the phone is.
>
> Eric Hussain pulled the station and registration exports yesterday, along with the emergency translations staged for the 25th. The staged set is a copy of what is running today with the Calder routes added. Keith Weber sent the switch tables and Omar Lindqvist sent the cable records. The current 911 record extract, the ERL plan, the test log, the closed work orders, our standard and Calder's guide are in the folder too.
>
> Please send me three things:
>
> 1. **An Excel workbook.** One line per phone with the number it would send, the location on that number's record, where the phone really is, and your finding. Add a list of every change needed, with the old value, the new value and who makes it, so Eric, Keith and Omar can work straight from it.
> 2. **The upload file for Calder (.csv)**, in the layout in their guide, ready for me to send. Their last upload before cutover is Wednesday 22 July at 17:00.
> 3. **A note to Margaret Nelson in Protection Services (Word, two pages at most).** She signs off on the cutover and isn't a telephone person. Tell her whether we can go on the 25th, what has to happen first, and what she should know about.
>
> Please don't change anything in the live systems. Eric will load whatever you recommend. The numbers on the spare list are all we have until the new block arrives in August, so please say which ones you are using and where.
>
> I'm in budget meetings most of this week and slow to answer, so make the calls you need to and tell me what you decided.
>
> With real thanks,  
> Jennifer

Files that came with it ([all of them as text](inputs-as-text.md)):

- [933\_test\_log\_2026.csv](inputs/933_test_log_2026.csv) · CSV table, 5 KB
- [ALI\_extract\_2026-07-13.txt](inputs/ALI_extract_2026-07-13.txt) · text, 55 KB
- [Calder911\_customer\_record\_guide.pdf](inputs/Calder911_customer_record_guide.pdf) · PDF, 8 KB
- [ERL\_plan\_rev7.xlsx](inputs/ERL_plan_rev7.xlsx) · Excel workbook, 13 KB
- [MSAG\_extract\_2026-07.csv](inputs/MSAG_extract_2026-07.csv) · CSV table, 2 KB
- [OIT-TEL-014\_emergency\_location\_standard.docx](inputs/OIT-TEL-014_emergency_location_standard.docx) · Word document, 38 KB
- [cable\_records\_export.xlsx](inputs/cable_records_export.xlsx) · Excel workbook, 66 KB
- [cs\_emergency\_translations\_staged.txt](inputs/cs_emergency_translations_staged.txt) · text, 6 KB
- [cs\_registrations\_2026-07-14.csv](inputs/cs_registrations_2026-07-14.csv) · CSV table, 70 KB
- [cs\_station\_export\_2026-07-14.csv](inputs/cs_station_export_2026-07-14.csv) · CSV table, 76 KB
- [lan\_mac\_table\_2026-07-14.csv](inputs/lan_mac_table_2026-07-14.csv) · CSV table, 79 KB
- [work\_orders\_closed.csv](inputs/work_orders_closed.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Margaret\_Nelson\_911\_cutover.docx](output/Note_to_Margaret_Nelson_911_cutover.docx) · Word document, 39 KB
- [PEMBI\_20260721.csv](output/PEMBI_20260721.csv) · CSV table, 8 KB
- [WO-0047655\_911\_location\_check.xlsx](output/WO-0047655_911_location_check.xlsx) · Excel workbook, 166 KB

Note\_to\_Margaret\_Nelson\_911\_cutover.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Margaret_Nelson_911_cutover.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Margaret_Nelson_911_cutover.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jennifer,
>
> I've finished the workbook, the Calder upload file and the note to Margaret. **We can go on 25 July, but not with the system as it's staged.** Of 1,122 phones on file, 1,096 are connected, and 470 of those need a fix. I checked the fixes against the exports, and with them made every connected phone comes out right. No live calls have been made yet.
>
> **Please don't wait for the 25th on these.** The staged set copies today's, so I've treated its faults as live now:
> - **North Capitol (36 phones):** 911 gets an error tone, and only 9-911 goes out.
> - **Maryland Avenue, floors 4 to 6:** 13 lobby, courtesy, fax and emergency phones can't call 911 at all.
> - **Arts and Textiles 2 (33 phones):** help would go to the Portrait and Print Gallery.
> - **Maryland Avenue 5 swing space (22 phones):** help would go to the Hall of Sciences.
>
> Eric's "1 Now" rows on the Changes tab fix all four.
>
> **What I need from you**
> 1. Send Margaret's note now. It asks her to approve two joined areas, two new areas and new elevator wording by noon Tuesday.
> 2. Send the upload file on Tuesday 21 July. Calder then confirms by 06:00 Wednesday, which leaves until 17:00 to correct any rejected row. If it slips to Wednesday, change 2026-07-21 to 2026-07-22 in Notepad, not Excel.
> 3. Confirm the present provider will still take our calls on the 25th. Without that we have no way back if the test calls fail.
>
> **Numbers I used**
>
> | Number | Where |
> |---|---|
> | 202-555-7905 | Transportation 1 West |
> | 202-555-7951 | Portrait and Print Gallery 3 |
> | 771-555-0140 | Silver Hill Pod 5 |
> | 202-555-7396, freed at North Capitol | Maryland Avenue 7 |
>
> The other three on the spare list aren't usable:
> - **202-555-7463** is disconnected on 31 July.
> - **202-555-7932** is a working fax.
> - **800-555-0186** is toll-free and still in service.
>
> No spares are left until August.
>
> **What I decided**
> - **Disconnected numbers:** three of our 911 location numbers, covering 94 phones, are in the old Centrex block that ends 31 July. I replaced them, so the cutover shouldn't slip past that date.
> - **Joined areas:** Hall of Sciences 2 becomes one area, and so does North Capitol. We didn't have enough numbers otherwise.
> - **Remote softphones:** these 41 will reach Calder's relay operator, who asks where the caller is. Calder charges a fee for each of those calls.
> - **Old desk-number records:** I delete all 60. Eighteen are still right today, and they are the last 18 rows of the file if you'd rather keep them.
>
> Twenty-six phones weren't connected, so I couldn't prove where they are. Five were returned to stock, and 21 still need finding. Keith has nothing to do before cutover. The Tests tab lists the calls to make and what each should read back.
>
> Files are in output/:
> - WO-0047655_911_location_check.xlsx
> - PEMBI_20260721.csv
> - Note_to_Margaret_Nelson_911_cutover.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The phone findings, fixes and upload file are sound. But the safety note omits a wrong address affecting callers today, one approval request is incomplete, and three setup instructions cannot be tested as written.
  - Tell Margaret that North Capitol's 36 phones also show the wrong street address until 25 July, so callers must say 1325 North Capitol Street NE aloud. (8 minutes)
  - Correct three rows on Eric's change list so the new callback numbers are set up in the running phone system now, letting them be tested before the 25th. (7 minutes)
  - Add the new location numbers for Transportation floor 1 west and Portrait and Print Gallery floor 3 to the approvals Margaret is asked for, and correct the count. (6 minutes)
- **22 minutes** (counts). The phone checks, fixes and upload file are sound and nearly ready. But the safety note misses a wrong-address warning and two approvals, and three setup instructions would make a required test fail.
  - In the safety note and message, warn that North Capitol's 36 phones also show responders the wrong street address until 25 July, so callers must say where they are. (8 minutes)
  - Change three of Eric's instructions so the new callback numbers are set up in the running phone system now, because they must be tested before 25 July. (8 minutes)
  - Add to Margaret's approval list the two replacement location numbers, for Transportation floor 1 west and Portrait and Print Gallery floor 3, and correct the count of changes. (6 minutes)
- **25 minutes**. The phone checks, corrections and upload file are sound and can be used. But staff at one site are not warned that 911 sees a wrong address, and one instruction to the engineer cannot work as written.
  - Add to Margaret's note and the covering message that North Capitol's 911 calls show the wrong street until 25 July, so callers must say the correct address aloud. (10 minutes)
  - Correct Eric's three instructions for the new callback numbers so they are set up in the running phone system now, and can be rung and proved before 25 July. (10 minutes)
  - Add the new location numbers for Transportation floor 1 west and Portrait and Print Gallery floor 3 to the approvals Margaret is asked for, and correct the count. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note and message tell North Capitol staff to dial 9-911 but never say all 36 phones also show the wrong street address (N Capitol St NW, not North Capitol St NE) until 25 July. Callers should be told to state the address. *(missing)*
2. Three rows tell Eric to set up the new callback numbers only in the settings that load on 25 July, yet to prove they ring before that date. That test cannot pass; the setup must go into the running system first. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says seven response-plan changes need approval before the upload, but the note asks Margaret for only four. The new location numbers for Transportation 1 West and Portrait and Print Gallery 3 are never put to her. *(missing)*
2. The Decisions tab says nine past test calls were passed despite reading back the wrong thing. The log shows twelve: three elevator calls that named the machine room were also passed. *(fact or figure)*
3. If the upload slips to Wednesday, the message says to change the dates inside the file but not the date in the file name, which Calder's guide also requires. *(missing)*
4. Six clean-up rows say a phone's backup number is for the wrong place. It is the right place; the real reason to clear it is that the number is disconnected on 31 July. *(fact or figure)*
5. Omar's cable correction names the first jack on panel C as 2W-164-2. The record shows 2W-164-1, and no 2W-164-2 exists. The panel and port range are right. *(fact or figure)*

The verdict: The phone-by-phone check, number plan and Calder upload file are accurate and ready to use. The main fault is that the sign-off note never warns that North Capitol's 911 address is wrong until 25 July; one callback test is also mistimed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every phone to its real location, catches the hidden faults and unusable spare numbers, and sequences fixes Eric can load directly. | It traces every phone to its real location, finds the hidden faults, and supplies a Calder upload file that passes the guide's rules. | It traces every phone to its real room, finds the hidden faults, and gives each person exact changes plus a workable plan for scarce numbers. |
| What holds it back | North Capitol staff are told to dial 9-911 but not warned that the address shown to responders is wrong until 25 July. | The note tells North Capitol staff to dial 9-911 without warning that the address shown is wrong, so callers should state it. | Margaret's note sends North Capitol callers to 9-911 without warning that the address on file is wrong until 25 July. |
| Why this grade | The upload file fits Calder's rules, the phone findings hold up, and urgent faults are raised early. The missing address warning and one untestable setup step need a quick correction, but most professionals would miss more. | All three items are usable. The upload file checks out, scarce numbers are assigned sensibly, and urgent faults are flagged now. The missing address warning and three mistimed setup rows need a quick correction, not a redo. | All 1,122 phones are checked, the upload file follows Calder's layout, and urgent faults are flagged for immediate repair. The missing North Capitol address warning and three mistimed setup rows matter but are quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every phone's location (registration to switch port to jack, and gateway port to pair, with TRB TR-2 panels C and D exchanged): all 1,122 lines agree with the Phones tab on building, floor and room.
- Worked out the number each phone would send as staged, using the Appendix A order: matches the Phones tab. Silver Hill is correctly shown as the local-line numbers.
- Recounted the findings: 1,096 connected, 470 to fix, 626 right, 26 not connected, 94 on numbers that die 31 July, 13 blocked by restriction class. All agree.
- Applied the step 1 to 3 changes and re-ran the rules: all 1,055 on-site phones send their own area's number and the 41 softphones send their own DIDs.
- Checked the CSV against Calder's guide: 88 lines, header, sequence, I/C/D validity, MSAG match, 60-character limit, allowed characters and dates all pass. The 60 desk records split 11 softphone, 31 wrong, 18 right, as stated.
- Checked the spare numbers: 7463 is in the dying block, 7932 is a working fax, 800-555-0186 is in service. The three used do not appear in any export.
- Checked the joined areas: HOS 2 (37,700 sq ft) and NCS (18,000 sq ft) are the only wing pairs that fit under 40,000.
- Compared old and new values on the Changes tab with the station file and Phones tab: no mismatches.
- Compared the Tests tab with the after-fix numbers and records: agrees.
- Compared the note's counts and dates with the workbook, and checked its length (two pages): counts agree, but the North Capitol street error is missing.
- Compared the Decisions tab's test-log count with the test log: undercounted by the workbook's own standard.

Inspector 2:

- Rebuilt all 1,122 phones from the inputs (registration to address map, switch port, jack and room; gateway ports for analog sets). Number sent, record text and building/room agree with the Phones tab on every connected phone. Silver Hill is correctly shown as sending the local-line numbers.
- Read cable panels C and D in closet TR-2 as swapped: all 45 affected phones match their station rooms, as the workbook says.
- Recounted the findings: 49, 113, 54, 9, 41, 61, 10, 39, 94, 626 and 26, totalling 1,122 with 470 to fix. All correct.
- Applied the Changes tab and the upload file in a simulation: all 1,055 on-site phones land on the right number and text, and the 41 softphones have no record. Old values for station emergency numbers and rooms match the export.
- Checked the upload CSV: address guide match, location text of 60 characters or fewer, allowed characters, and C, I and D used correctly against the 13 July extract. No errors.
- Checked the spare numbers, floor-area limits for the joined areas, the 31 July block and the 13 blocked Maryland Avenue phones. All correct.
- Checked the 18 desk records called 'still right today' and the 11 softphone records. Correct.
- Compared the Tests tab with the after-fix numbers and text. Consistent.
- Read the note and message against the workbook and inputs. The North Capitol wrong-address fault is missing from both.
- Looked at both pages of the Word note. Two pages, readable, no layout faults.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. 1,122 stations: 1,013 desk phones, 41 softphones, 30 analog, 12 elevator, 26 not registered. 720 have no fault of any kind as staged. Of those 720, 94 rest on numbers that die on 31 July (36 on 7412, 30 on 7424, 28 on 7436). 324 would send help to a wrong, incomplete or missing location. A worker may group faults differently, so accept other totals if the groups below match.
   - The work **agrees**
2. GROUPS (a phone can be in more than one). Wrong number sent, 108: 33 ATB floor 2 (map line 11 has 7381, should be 7318), 30 LAO floor 7, 22 relocated to LAO floor 5, 13 Pod 5, 7 old overrides, 3 analog. Record text or address wrong, 127 phones: 7395 and 7396 (NW should be NE, street name NORTH CAPITOL; 36 phones), 301-555-0151 (WASHINGTON should be SUITLAND; 23), 7319 (1000 should be 900 Jefferson Dr; passes the street guide but is the mail dock), 7328 (says floor 2, should be 3); the last two cover 68 phones. Elevators 10. Softphones 41. Silver Hill over analog lines 74. No direct 911 at NCS 36. No alert at DUL 39. Blocked at LAO 13.
   - The work **agrees**
3. RELOCATED PHONES (22): 22001, 22051, 22171, 22229, 22247, 22264, 22288, 22434, 22443, 22459, 22530, 22669, 22740, 22747, 22760, 22773, 22864, 50118, 51275, 51936, 52134, 52419.
   - The work **agrees**
4. TR-2 PANELS C AND D (45, all correct): 22017, 22101, 22239, 22240, 22272, 22281, 22291, 22300, 22328, 22338, 22458, 22529, 22539, 22564, 22674, 22684, 22786, 22814, 22871, 22883, 22898, 22910, 22934, 50488, 50582, 50602, 50924, 50959, 51004, 51008, 51078, 51085, 51147, 51330, 51396, 51592, 51630, 51699, 51861, 51931, 51993, 52357, 52576, 52758, 52769. Swapping the jack lists of C and D in the cable record makes every room match the station record exactly.
   - The work **agrees**
5. BLOCKED AT LAO (13): 22133, 22144, 22198, 22332, 22391, 22404, 22498, 22638, 22698, 22732, 50579, 51631, 52280.
   - The work **agrees**
6. NOT VERIFIED (26): 22010, 22084, 22244, 22271, 22293, 22462, 22499, 22521, 22612, 22720, 22723, 22852, 22887, 22915, 22925, 50122, 50457, 50761, 50891, 51321, 51341, 51884, 51887, 51959, 52091, 52893. Work orders show five of these were picked up and returned to stock: 22010, 22271, 22925, 51341, 52091.
   - The work **agrees**
7. OLD OVERRIDES: 22043 and 52055 (LAO 6, send HOS 1 West), 22179 (PPG 2, sends LAO 4), 22334 and 22875 (HOS 4, send ATB 1), 22522 and 22770 (TRB 1 East, send LAO 4). Remove the entry or set the right number. ANALOG: 22019 is in HOS G, should be 7301; 22067 is in ATB 3, should be 7319; 22141 is in TRB 3, should be 7328.
   - The work **agrees**
8. LAO FLOOR 7 (30 phones, no map line): five use an old station entry and send LAO 4 (22292, 22581, 22649, 22677, 22733); eight send their own number, which has an old record in another building (22013, 22018, 22167, 22257, 22260, 22413, 22696, 22706); nine send their own number with no record, so they reach the relay center; eight have no number and send 7000, floor 4. One new map line for 10.45.7.0 to 10.45.7.255 fixes all 30.
   - The work **agrees**
9. POD 5: split map line 29 so 10.47.5.x has its own line and number. Address is 4212 Silver Hill Rd.
   - The work **agrees**
10. HARMLESS, SHOULD NOT BE CALLED 911 FAULTS: 30 desk phones whose station room is out of date but which send the right number for where they are (room record tidy-up only); 9 phones with an unused station entry (Always Use N) that differs; six phones seen twice in the switch table, where the latest sighting is right; 202, 301, 703 and 771 area codes, since Calder routes on address. 771 is the District's second area code.
   - The work **agrees**
11. NUMBER PLAN. Needs: HOS-2W, TRB-1W, PPG-3 (all on 74xx), LAO-7, SHC Pod 5. Join HOS-2W into HOS-2E on 7305 (19,200 + 18,500 = 37,700 sq ft). Join NCS office into shop on 7395 (12,100 + 5,900 = 18,000). Give 7905, 7951, 771-555-0140 and the freed 7396 to TRB-1W, PPG-3, LAO-7 and Pod 5 in any order. Keeping 7396 for the joined area and freeing 7395 is equally good (then the phones and rows swap). Other joins break the limit: HOS floor 1 is 45,000, HOS floor 3 is 41,500, TRB floor 1 is 46,500, TRB floor 2 is 45,000. Splitting them again when the new block arrives on 14 August is a good extra.
   - The work **agrees**
12. UPLOAD FILE. I rows: 7905, 7951, 7715550140. C rows (16): 7305 (text HALL OF SCIENCES FL 2), 7319, 7328, 7395 (NORTH CAPITOL SVC CTR FL 1), 7396 (reused, so C not I), 3015550151, 7350 to 7353, 7356 to 7361. D rows: 7412, 7424, 7436 after cutover and by 31 July; five returned numbers 2025556102, 6107, 6115, 6121, 6134; eleven softphone records 2025552082, 2180, 2212, 2352, 2439, 2442, 2665, 2709, 2718, 2754, 2918. Deleting the other 49 desk-number records is optional tidy-up. Those for the 8 LAO floor 7 phones are sensible. LOCATION allows only A to Z, 0 to 9, space and hyphen.
   - The work **agrees**
13. CHANGE LIST BY OWNER. Eric: map lines 6, 11, 14, 20, 26, 29, 32, a new line for LAO 7 and one for Pod 5; station entries named above; digit string 911 (and 933) for location 3; type ALRT for 911 and 9911 at location 5; level 0 on route pattern 2; route pattern 4 with trunk group 21, then 22, then 14. Omar: swap panels C and D in the TR-2 record (48 rows). Keith: nothing required, but a local voice range for lao-5-sw3 would be the cleaner long-term fix. Telecommunications Branch: ERL plan and station rooms.
   - The work **agrees**
14. DECISION. Not ready as staged. Either "go on the 25th if these are done" or "no-go until these are done" is right, as long as the conditions are named. The fixes are table entries and one upload, so the date can be met. Order: upload by 22 July 17:00 and read Calder's confirmation; load the corrected staged set; make 933 calls from each changed place, checking number, floor and building as well as street; cut over; then delete the retired numbers. Because the staged set copies the live one, faults such as ATB floor 2, the relocated staff and blocked 911 exist today, and a good note asks for those to be fixed now or staff warned. A PASS in the test log shows only that an address came back.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Stretched network: 22 phones moved from HOS floor 3 East to LAO floor 5 but kept their network range. Station record, IP map and 911 record all agree with each other and are all wrong. Only the switch name and cable record show the move. A professional overrides those stations and leaves the shared map line and record alone.
- Swapped panels: in TRB closet TR-2 the cable record is wrong for 45 phones and the phones are right. This is the reverse of the case above, so no fixed rule about which source wins will work. A professional weighs the 3 June work order, the 9 June tests and panels A and B.
- Silver Hill analog lines: all its phones look right on paper and every test is marked PASS. Trade knowledge says a loop-start line cannot send a chosen number, and the test log shows the line number read back. A professional routes these calls to Calder first.
- Elevators: wiring and record agree, but the record names the machine room, not the car. A professional knows the person is in the car.
- Too few numbers: five locations need one, and six spares are listed but only three are usable. The floor areas are on another tab. Only two joins fit the 40,000 sq ft limit (HOS floor 2 and North Capitol). Retired numbers also sit in station entries that the map does not show.
- Dialing faults hidden in the routing printout: no direct 911 at North Capitol, no staff alert at Willard Road, and a permission level that blocks 13 phones at Maryland Avenue. The files never say that federal law or calling levels are at issue.
- Softphones: removing the bad map line brings old station entries (6) and old records (11) back into play, because of the order in which the system picks a number.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Check the number each phone would send, using eight sample extensions. | All eight rows in the workbook match: 22043 sends 202-555-7303; 22006 sends 7381; 22349 sends 7301 (its station entry 7391 is ignored); 22292 sends 7390; 51011 sends 7000; 22013 sends its own number 202-555-2013; 22753 sends 7412; 22001 sends 7306. (A note that Silver Hill phones do not really deliver their number belongs to c4.) |
| c2 | 8 | Look for the group of relocated Hall of Sciences phones now on Maryland Avenue floor 5. | Names 22 phones (21 to 23 accepted) plugged into switch lao-5-sw3 that send 202-555-7306, so help would go to 1050 Constitution Ave. The fix is on those 22 stations: 202-555-7391 with Always Use Y. A separate voice range for that switch is also accepted. Map line 4 and the 7306 record are left as they are. |
| c3 | 8 | Check the finding for Transportation Building floor 2, closet TR-2, panels C and D. | Says the 45 phones on panels C and D send the right number, and that the cable record is what is wrong: panels C and D were swapped in the 3 June re-rack. Omar corrects the record. No phone, map or 911 record change for them. Cites at least one supporting fact, such as the work order, the 9 June test calls, or panels A and B agreeing. |
| c4 | 10 | Check what is said about 911 calls from Silver Hill, Maryland. | Says the 74 Silver Hill phones (71 desk, 3 analog) dial 911 over four ordinary analog lines (trunk group 14), which cannot carry the number the phone system picks. The 911 center sees the line number, 301-555-0142 to 0145, with no building. These calls also bypass Calder. Fix: Calder trunks first in route pattern 4, local lines kept as backup. |
| c5 | 7 | Check the elevator phone records in the findings and upload file. | Flags ten elevator records (202-555-7350 to 7353 and 7356 to 7361) that name the machine room where the wire ends, when the caller is in the car. New text gives car number and bank or floors, as in "HALL OF SCIENCES ELEV 1 CAR EAST BANK FLS G-4". Leaves 7354 and 7355 alone. |
| c6 | 8 | Check for two 911 dialing faults: North Capitol and Willard Road. | Finds both. North Capitol (location 3, 36 phones) has no entry for 911 alone, only 9911, so a caller dialing 911 fails. Willard Road (location 5, 39 phones) is set to EMER, so nobody on staff is alerted. Ties them to the federal rule on direct dialing and notification (Kari's Law, 47 CFR 9.16). Fix: add 911; change type to ALRT. |
| c7 | 6 | Check for Maryland Avenue phones that are blocked from calling 911. | Finds 13 phones blocked because route pattern 2 needs level 2: nine courtesy or lobby phones at level 0 and four analog phones at level 1 (22133, 22198, 22698, 22732). Fix: set the level on route pattern 2 to 0, without raising the phones' general calling rights. |
| c8 | 10 | Check how scarce 911 location numbers are shared out. | Five locations need a number: HOS-2W, TRB-1W, PPG-3, LAO-7, Pod 5. Only three spares work: 202-555-7905, 202-555-7951, 771-555-0140. Rejects 7463 (disconnected 31 July), 7932 (live fax) and 800-555-0186 (toll-free). Joins HOS-2E with 2W (37,700 sq ft) and the North Capitol shop with office (18,000), which frees 7396. Every location ends with its own number. |
| c9 | 6 | Check that every entry pointing to a retired number is changed, beyond the address map. | Change list repoints map lines 6, 14, 20 and 26, and also these station entries: 22753, 22939 (7412); 22689 (7424); 22304, 22480, 22621, 22779, 22938 (7436); and 22410 (7396) if the North Capitol areas are joined and 7396 is freed. |
| c10 | 7 | Check the plan for the 41 remote softphones. | Says all 41 would send help to Maryland Avenue floor 6, wherever the person is. Removes map line 32 so each sends its own number. Also clears the old station entries on six (22177, 22218, 22399, 22534, 22697, 22833) and deletes old records on eleven, so the relay center asks for the location. Another workable plan that covers these leftovers is accepted. |
| c11 | 6 | Check that five smaller faults are found, each with a fix. | All five: (1) map line 11 sends 33 ATB floor 2 phones to 780 F St, should be 7318; (2) seven phones with outdated Always Use entries: 22043, 22179, 22334, 22522, 22770, 22875, 52055; (3) three analog phones 22019, 22067, 22141; (4) 30 Maryland Avenue floor 7 phones with no map line; (5) 13 Pod 5 phones sending the Bldg C number. |
| c12 | 7 | Check the upload file against the rows in the answers. | Has I rows for 7905, 7951 and 771-555-0140; C rows for 7305, 7319, 7328, 7395, 301-555-0151, the ten elevators, and 7396 as C rather than I. Street for North Capitol is "NORTH CAPITOL" with NE and blank PREDIR. 7319 house number is 900, Pod 5 is 4212. All I and C rows are dated before 25 July. D rows for 7412, 7424 and 7436 are dated 25 to 31 July, or the hand-over says they follow in a later file. |
| c13 | 4 | Check how phones that cannot be traced are reported. | Lists 26 stations with no registration as not verified, separate from passes and failures, and gives them an action (find, test or remove). The totals add up to 1,122 stations. |
| c14 | 6 | Read the note to Margaret Nelson for a clear, usable decision. | Says in plain words: not ready as staged; can go on 25 July only if named fixes are loaded and checked with 933 test calls. Gives the 22 July 17:00 upload deadline and the 31 July disconnect. Says the risk exists today, since the staged set copies the live one. Two pages or less, no unexplained jargon. |

Fatal mistakes:

- The note says the cutover can go ahead as staged, with no fixes needed first.
- The plan changes the shared record 202-555-7306 or map line 4 to Maryland Avenue, which would send help to the wrong building for phones still in the Hall of Sciences.
- The plan leaves any location on a 202-555-74xx number after 31 July.
- No upload file is handed over, or it is not in the layout Calder will accept.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
