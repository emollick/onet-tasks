# Rebuild the holiday weekend seat inventory

[All jobs](../../../README.md) › [Office support](../../README.md) › [Reservation and Transportation Ticket Agents and Travel Clerks](../README.md) › demanding assignment for O\*NET task 9756

> **O\*NET task:** Maintain computerized inventories of available passenger space and provide information on space reserved or available.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild seat availability for 40 intercity coach departures after equipment changes, place one extra coach, and answer eight group space requests. |
|:---|:---|
| Employer (invented) | Caprock Stage Lines, Space Control, Austin, TX |
| To hand over | Excel space file with seat charts, and a Word memo of up to two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Hanson, Manager, Space Control  
> **To:** Space Control desk, Austin  
> **Date:** Wednesday, 15 April 2026, 2:52 PM  
> **Subject:** FW: Equipment Rev 2, 23-26 April, and one extra coach
>
> Russell's note is below. Please rebuild the space for all 40 departures, Thursday 23 to Sunday 26 April, on the Rev 2 coaches, as of the 14:00 export. The files are attached.
>
> I need two things from you.
>
> 1. The space file, in Excel. One line for each leg of each departure: seats on the coach, reserved, held, open, and what the counters see now. Then how many seats we can sell between each pair of stations on every departure. Then a seat chart for each of the five departures that changed coach type. List by PNR anyone who has to change seats or come off, on any departure. Show your extra coach in the space as well.
>
> 2. A memo to me in Word, two pages at most, that I can send on to Russell and to Carmen at the Group Desk. Tell us which departure gets the extra coach, which of the two coaches it should be, and why. Answer each of Carmen's eight requests. List the departures and legs the counters have to stop selling.
>
> I will key corrections from the file tonight and the memo goes out first thing tomorrow, so please make both final.
>
> Martha
>
> ---------- Forwarded message ----------  
> **From:** Russell Boyd, Fleet Planning <russell.boyd@caprockstage.com>  
> **To:** Martha Hanson <martha.hanson@caprockstage.com>  
> **Date:** Wednesday, 15 April 2026, 10:06 AM  
> **Subject:** Equipment Rev 2, 23-26 April, and one extra coach
>
> Martha,
>
> Rev 2 is attached. The air-spring campaign takes four J56s off Fiesta weekend, so four departures drop to D50s. 1402 on Saturday goes the other way, D50 to J56. The roster with open maintenance items is attached too.
>
> I can give you one extra coach with drivers, for one departure, Friday or Saturday. It runs as an extra section, first station to last. Take 5127, a J56 in Austin, or 6044, a D50 in Houston. I can have either one at any starting point in time.
>
> My first thought was 5127 on Friday's 1405, since that is your fullest coach and 5127 has the most seats. It is your call. I need the answer by noon Thursday.
>
> Russell

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coach\_Roster\_and\_Maintenance\_15APR.xlsx](inputs/Coach_Roster_and_Maintenance_15APR.xlsx) · Excel workbook, 9 KB
- [Coach\_Seat\_Plans.pdf](inputs/Coach_Seat_Plans.pdf) · PDF, 11 KB
- [Equipment\_Assignment\_23-26APR\_Rev2.xlsx](inputs/Equipment_Assignment_23-26APR_Rev2.xlsx) · Excel workbook, 7 KB
- [Group\_Block\_Register.xlsx](inputs/Group_Block_Register.xlsx) · Excel workbook, 7 KB
- [Group\_Desk\_space\_requests.eml](inputs/Group_Desk_space_requests.eml) · email, 2 KB
- [SC-04\_Space\_Control\_Procedures.docx](inputs/SC-04_Space_Control_Procedures.docx) · Word document, 39 KB
- [SPACE\_counter\_display\_15APR26\_1400.txt](inputs/SPACE_counter_display_15APR26_1400.txt) · text, 12 KB
- [SPACE\_export\_layout.txt](inputs/SPACE_export_layout.txt) · text, 2 KB
- [SPACE\_txn\_export\_15APR26\_1400.csv](inputs/SPACE_txn_export_15APR26_1400.csv) · CSV table, 523 KB
- [SpaceControl\_Queue\_13-15APR26.txt](inputs/SpaceControl_Queue_13-15APR26.txt) · text, 5 KB
- [Timetable\_Spring\_2026.pdf](inputs/Timetable_Spring_2026.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Extra\_Coach\_and\_Group\_Space.docx](output/Memo_Extra_Coach_and_Group_Space.docx) · Word document, 39 KB
- [Space\_File\_23-26APR\_Rev2.xlsx](output/Space_File_23-26APR_Rev2.xlsx) · Excel workbook, 103 KB

Memo\_Extra\_Coach\_and\_Group\_Space.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Extra_Coach_and_Group_Space.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Extra_Coach_and_Group_Space.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Martha,
>
> The space file and the two-page memo are finished. The memo has no PNRs in it, so it can go to Russell and Carmen as it stands. The space file is by PNR and stays in Space Control.
>
> **Extra coach:** 2201 on Friday 24 April, coach 6044, running as 2201X.
> - **Why not 1405:** it is the most oversold, but its people have another coach that day. El Paso has one coach a day, and Saturday's has no seat free from Austin.
> - **Why not 5127:** its wheelchair lift is dead, and we do not need its six extra seats.
>
> **Who comes off or moves**
> - **Off:** 12 ticketed passengers, 7 on Friday's 1405 and 5 on Friday's 1413. Customer Care needs that list. With the extra on 1405 it would be 8, but the 3 over on 2201, its waitlist and the Hikers would be stranded until Sunday.
> - **Seat changes:** 81 passengers on seven departures, 3 of them onto 2201X. Two of the seven departures kept their coach; people there were in seats that fold away for a wheelchair.
>
> **Keying tonight**
> - Use the "Key tonight" sheet, in order. Stop-sell comes first: 1405, 1413 and 2201, all Friday.
> - The release job has been down since 10 April, so 63 passengers past their ticketing limit still show as sold. I took them out of the count; they need releasing by hand. More run out before the job is due back Thursday night, and those are listed too.
> - Mark G-2609 firm before the job restarts. Its deposit was paid on time but is not in the register.
> - Key 2201X only once Russell confirms 6044.
>
> **Carmen's requests:** three are yes, four are no with another coach offered, and one is a seat count. The Hikers' yes depends on 2201X. Nothing is held yet.
>
> **My calls, for you to check**
> - "Seats we can sell" means the same seat free the whole way, so it is often lower than the open count on each leg.
> - The Waco passenger who now rides in their own chair (1409 Friday) is in position W2, because that moves three people instead of six.
> - WDT499 phoned to cancel after 14:00, so it still counts as reserved.
>
> Files are in output/:
> - Space_File_23-26APR_Rev2.xlsx
> - Memo_Extra_Coach_and_Group_Space.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The coach choice, passenger lists, stop-sell list and all eight group answers hold up and are ready to key and send. The known slips are one overstated sentence and two side notes; none changes what anyone does.
- **Nothing** (counts). Seat counts and the list of passengers to take off matched my own recount of the bookings. The coach choice, group answers and stop-sell list hold. The known slips are side notes that change no decision or correction.
- **Nothing**. The coach choice, stop-sell list, passenger moves and group answers are complete and hold up. The three known slips are one overstated sentence and two side notes; none changes what anyone would key, offer or decide.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says people left off Friday's El Paso coach would have nothing before Sunday. Saturday's coach could take a few: moving four passengers frees three through seats, and ten group seats return on 18 April. Choosing that departure is still right. *(reasoning or advice)*
2. In the space file, the note on the robotics group says Saturday's 9:20 am coach has 4 seats from San Antonio to Dallas. It has 2; 4 is the figure to Waco. The group needs 20, so the answer does not change. *(fact or figure)*
3. In the space file, the note on the Tejano Heritage request says some of the six extra seats are in row 6. All six are in rows 1 to 5, as the seat list beside it and the memo show. *(wording)*

The verdict: Reliable, ready-to-use work: the seat counts, extra-coach choice, stop-sell list, passenger moves and group answers all hold up against the booking records. The only faults are an overstated claim that Saturday's El Paso coach could take nobody, and two small slips in remarks.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It picks the right departure and the right coach against Russell's suggestion, and backs it with a space count reconciled on all 200 legs. | It sends the extra coach to the departure whose passengers have no other ride, picks the coach with a working wheelchair lift, and shows the cost. | It puts the extra coach on the El Paso run, where passengers have no other way to travel, and backs that with fully reconciled seat counts. |
| What holds it back | The memo overstates that stranded El Paso passengers would have nothing before Sunday, and two workbook remarks carry small wrong details. | The memo overstates that El Paso passengers would have nothing before Sunday, and two remarks in the space file carry small wrong details. | The memo overstates that displaced El Paso passengers would have nothing before Sunday, and two remarks in the space file are slightly wrong. |
| Why this grade | Everything asked for is there and usable tonight. It catches the dead wheelchair lift, the expired holds, the unrecorded deposit and seats not free the whole way. Most experienced clerks would miss some of these; its slips change no decision. | It catches traps many would miss: the failed release job, the unrecorded deposit, seats lost to wheelchairs and the dead lift. The manager can key from it tonight and forward the memo. The few slips change no decision. | The counts, removals, seat moves and group answers hold up, and it catches traps most would miss: the dead lift, expired holds and an unrecorded deposit. The keying list is ready to use tonight. The slips change no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed all 7,395 export lines: reserved and W/C counts match the SPACE/3 counter display on all 200 legs before corrections
- Expired holds: 63 passengers on 40 PNRs past TTL, same PNR list as the sheet; the 88 bookings on 'Holds running out' also match
- Rebuilt seats, tagged-out seats, fold-downs, reserved, held and over figures for all 200 legs: no differences; 2201X legs also agree
- Applied every move and removal to the seat maps: no double-booked seat, no seat that does not exist, no clash with folds, tags, blocks or the relief driver
- Recounted every figure on 'Station pairs' from the resulting seat maps: all match
- Take-offs: last ticket first, no split PNR, no protected passengers; 7 on 1405 and 5 on 1413 are correct
- Optimised the seat moves on all seven affected departures: the submitted number of moves is the minimum in each case (23 on 2201 including the three sent to 2201X)
- Compared all six seat charts cell by cell with the rebuilt maps: no differences, and the rendered charts are readable
- Extra coach: 5127 lift is open with no ETA and 6044 is clean; the 3 + 11 + 18 demand on 2201 and the 17 left over are correct
- Carmen's eight requests: yes/no answers, free-seat counts and every proposed seat checked; all proposed seats are free the whole way
- Group blocks: G-2609 firm, G-2610 and G-2615 lapsed, G-2611 cut to 16 with 12 named and 4 unnamed, release dates all correct
- Memo: two pages, no PNRs; stop-sell legs and the '46 other legs on 14 departures' figure are correct
- Alternatives quoted in the 'Group requests' remarks checked against 'Station pairs': one figure disagrees (1402 Saturday, San Antonio to Dallas)

Inspector 2:

- Replayed all 7,394 export transactions. Sold counts match the 14:00 counter display on all 200 legs before corrections.
- Recomputed seats, tagged-out seats, folded seats, reserved, held and open on all 200 legs with Rev 2 coaches, expired holds, block status and CGH898 as WCS. No differences from Space by leg.
- Recounted the 'free the whole way' seats for all 615 station pairs, including 2201X, after the listed moves. All match.
- Oversold legs: 1405 AUS-SMX 6 and SMX-SAT 7, 1413 SAT-LRD 5, 2201 AUS to ELP 3/3/3/2. These match the stop-sell list. The '46 other legs on 14 departures' figure is also correct.
- Take-offs on 1405 and 1413: last ticket first, protected codes and groups excluded, no PNR split. The same 12 people on the same 9 PNRs result.
- Applied every seat change. No double-booked, folded, tagged-out or non-existent seats. Fee seats kept window or aisle, PCA rows are correct, and no party is split.
- Ran an optimiser on five of the seven departures with seat changes, plus 2201. The number of moves is the minimum, apart from the one extra move on 2201 that the file discloses. 1402 was not optimised.
- Compared all six seat charts with the model leg by leg. No errors.
- Checked the expired holds (63 people on 40 PNRs), the 88 holds running out and the waitlist against the export. All match.
- Group requests: every proposed seat is free the whole way, and the counts 25, 13, 28, 22, 46, 24 and 7 are confirmed. Block status and release dates follow SC-04.
- Coach choice: the 5127 lift is out of service (MX-41201), 6044 has no seat or lift fault, and the 49-seat and 17-left figures are correct.
- Memo is two pages, has no PNRs and reads cleanly. Workbook formulas calculate with no errors.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES ARE REACHED. Replay the transaction export to the latest state of each passenger segment (2,354 booking references, 7,394 lines). Drop cancelled, waitlisted and infant-in-arms lines. Drop unticketed bookings whose time limit is at or before 14:00 on 15 Apr (the automatic release job has been down since 10 Apr). Shift anyone boarding at a station marked 'next calendar day' in the timetable back one day to find the departure. 107 passengers then fall on 22 Apr departures and are out of scope. Apply the queue messages. Open on a leg = usable seats (seats on the Rev 2 coach less tagged-out seats) - seated passengers - 4 for each wheelchair position in use - unnamed block seats - relief driver seat 1D on 2201/2202. OPEN SEATS BY LEG, in travel order, before anyone is taken off and before the extra coach (negative = oversold): 23 Apr 1401 [D50, 50 usable] 19, 24, 21, 15, 29; 23 Apr 1405 [J56, 56 usable] 23, 22, 18, 16, 26; 23 Apr 1409 [D50, 50 usable] 22, 18, 15, 19, 26; 23 Apr 1413 [J56, 56 usable] 32, 36, 21, 25, 32; 23 Apr 1402 [J56, 56 usable] 35, 28, 20, 26, 31; 23 Apr 1406 [J56, 56 usable] 31, 19, 17, 18, 21; 23 Apr 1410 [D50, 50 usable] 27, 12, 11, 20, 24; 23 Apr 1414 [J56, 56 usable] 39, 36, 35, 31, 36; 23 Apr 2201 [J56, 56 usable] 26, 23, 21, 18, 20; 23 Apr 2202 [J56, 56 usable] 23, 18, 23, 20, 27; 24 Apr 1401 [J56, 56 usable] 30, 28, 16, 15, 26; 24 Apr 1405 [D50, 49 usable] 14, 9, -6, -7, 16; 24 Apr 1409 [J56, 56 usable] 28, 19, 16, 17, 32; 24 Apr 1413 [D50, 50 usable] 10, 6, 4, 3, -5; 24 Apr 1402 [J56, 56 usable] 25, 26, 23, 24, 21; 24 Apr 1406 [J56, 56 usable] 20, 11, 14, 18, 16; 24 Apr 1410 [J56, 55 usable] 26, 22, 18, 17, 22; 24 Apr 1414 [J56, 56 usable] 32, 18, 25, 22, 17; 24 Apr 2201 [D50, 50 usable] 10, -3, -3, -3, -2; 24 Apr 2202 [J56, 56 usable] 20, 15, 21, 13, 21; 25 Apr 1401 [J56, 56 usable] 32, 29, 26, 25, 29; 25 Apr 1405 [J56, 56 usable] 21, 18, 18, 18, 28; 25 Apr 1409 [J56, 56 usable] 28, 26, 25, 24, 34; 25 Apr 1413 [J56, 56 usable] 36, 32, 33, 32, 34; 25 Apr 1402 [J56, 55 usable] 8, 8, 8, 25, 22; 25 Apr 1406 [J56, 56 usable] 30, 24, 24, 25, 26; 25 Apr 1410 [J56, 56 usable] 34, 24, 23, 22, 24; 25 Apr 1414 [D50, 50 usable] 27, 23, 18, 24, 18; 25 Apr 2201 [J56, 55 usable] 20, 6, 4, 5, 4; 25 Apr 2202 [J56, 56 usable] 13, 20, 12, 15, 30; 26 Apr 1401 [J56, 56 usable] 34, 32, 31, 29, 30; 26 Apr 1405 [J56, 56 usable] 18, 14, 11, 10, 19; 26 Apr 1409 [J56, 56 usable] 17, 16, 18, 17, 29; 26 Apr 1413 [J56, 56 usable] 27, 27, 23, 22, 30; 26 Apr 1402 [J56, 56 usable] 31, 25, 19, 16, 18; 26 Apr 1406 [J56, 55 usable] 20, 16, 10, 21, 15; 26 Apr 1410 [D50, 50 usable] 21, 6, 3, 8, 13; 26 Apr 1414 [J56, 56 usable] 28, 31, 23, 21, 25; 26 Apr 2201 [J56, 56 usable] 17, 11, 12, 11, 13; 26 Apr 2202 [J56, 56 usable] 22, 21, 21, 19, 16. The figures sum the same way in the counter display, which uses the old coaches, keeps lapsed holds and blocks, and ignores folded seats and tagged seats. 108 of the 200 legs differ from it. SELLABLE BETWEEN STATION PAIRS (seats empty for the whole ride, nobody moved; single-leg pairs equal the leg figure), written as date/schedule: 23/1401: DAL-AUS 18 DAL-SMX 14 DAL-SAT 14 DAL-LRD 14 WAC-SMX 17 WAC-SAT 15 WAC-LRD 15 AUS-SAT 15 AUS-LRD 15 SMX-LRD 15; 23/1405: DAL-AUS 20 DAL-SMX 16 DAL-SAT 12 DAL-LRD 6 WAC-SMX 18 WAC-SAT 14 WAC-LRD 8 AUS-SAT 14 AUS-LRD 8 SMX-LRD 10; 23/1409: DAL-AUS 17 DAL-SMX 10 DAL-SAT 10 DAL-LRD 9 WAC-SMX 11 WAC-SAT 11 WAC-LRD 10 AUS-SAT 15 AUS-LRD 14 SMX-LRD 18; 23/1413: DAL-AUS 27 DAL-SMX 12 DAL-SAT 10 DAL-LRD 10 WAC-SMX 21 WAC-SAT 19 WAC-LRD 19 AUS-SAT 19 AUS-LRD 19 SMX-LRD 25; 23/1402: LRD-SMX 24 LRD-AUS 16 LRD-WAC 15 LRD-DAL 13 SAT-AUS 20 SAT-WAC 19 SAT-DAL 17 SMX-WAC 19 SMX-DAL 17 AUS-DAL 24; 23/1406: LRD-SMX 17 LRD-AUS 8 LRD-WAC 5 LRD-DAL 3 SAT-AUS 12 SAT-WAC 9 SAT-DAL 5 SMX-WAC 13 SMX-DAL 9 AUS-DAL 15; 23/1410: LRD-SMX 6 LRD-AUS 2 LRD-WAC 1 LRD-DAL 0 SAT-AUS 6 SAT-WAC 5 SAT-DAL 4 SMX-WAC 10 SMX-DAL 9 AUS-DAL 15; 23/1414: LRD-SMX 34 LRD-AUS 30 LRD-WAC 26 LRD-DAL 25 SAT-AUS 32 SAT-WAC 28 SAT-DAL 27 SMX-WAC 29 SMX-DAL 28 AUS-DAL 30; 23/2201: HOU-FRB 22 HOU-JCT 15 HOU-FST 11 HOU-ELP 8 AUS-JCT 16 AUS-FST 12 AUS-ELP 9 FRB-FST 16 FRB-ELP 13 JCT-ELP 15; 23/2202: ELP-JCT 12 ELP-FRB 6 ELP-AUS 4 ELP-HOU 4 FST-FRB 11 FST-AUS 7 FST-HOU 7 JCT-AUS 17 JCT-HOU 17 FRB-HOU 20; 24/1401: DAL-AUS 25 DAL-SMX 13 DAL-SAT 12 DAL-LRD 7 WAC-SMX 14 WAC-SAT 13 WAC-LRD 8 AUS-SAT 14 AUS-LRD 9 SMX-LRD 10; 24/1409: DAL-AUS 17 DAL-SMX 12 DAL-SAT 10 DAL-LRD 10 WAC-SMX 17 WAC-SAT 15 WAC-LRD 15 AUS-SAT 17 AUS-LRD 17 SMX-LRD 19; 24/1402: LRD-SMX 19 LRD-AUS 13 LRD-WAC 9 LRD-DAL 7 SAT-AUS 17 SAT-WAC 13 SAT-DAL 11 SMX-WAC 17 SMX-DAL 15 AUS-DAL 20; 24/1406: LRD-SMX 11 LRD-AUS 11 LRD-WAC 11 LRD-DAL 4 SAT-AUS 11 SAT-WAC 11 SAT-DAL 4 SMX-WAC 11 SMX-DAL 4 AUS-DAL 10; 24/1410: LRD-SMX 18 LRD-AUS 6 LRD-WAC 3 LRD-DAL 2 SAT-AUS 8 SAT-WAC 5 SAT-DAL 4 SMX-WAC 14 SMX-DAL 12 AUS-DAL 14; 24/1414: LRD-SMX 16 LRD-AUS 15 LRD-WAC 14 LRD-DAL 13 SAT-AUS 17 SAT-WAC 16 SAT-DAL 15 SMX-WAC 21 SMX-DAL 17 AUS-DAL 17; 24/2202: ELP-JCT 13 ELP-FRB 12 ELP-AUS 2 ELP-HOU 2 FST-FRB 14 FST-AUS 4 FST-HOU 4 JCT-AUS 10 JCT-HOU 10 FRB-HOU 13; 25/1401: DAL-AUS 26 DAL-SMX 21 DAL-SAT 20 DAL-LRD 20 WAC-SMX 22 WAC-SAT 21 WAC-LRD 21 AUS-SAT 25 AUS-LRD 25 SMX-LRD 25; 25/1405: DAL-AUS 12 DAL-SMX 10 DAL-SAT 8 DAL-LRD 5 WAC-SMX 16 WAC-SAT 14 WAC-LRD 11 AUS-SAT 16 AUS-LRD 13 SMX-LRD 15; 25/1409: DAL-AUS 26 DAL-SMX 25 DAL-SAT 24 DAL-LRD 24 WAC-SMX 25 WAC-SAT 24 WAC-LRD 24 AUS-SAT 24 AUS-LRD 24 SMX-LRD 24; 25/1413: DAL-AUS 31 DAL-SMX 28 DAL-SAT 28 DAL-LRD 25 WAC-SMX 29 WAC-SAT 29 WAC-LRD 26 AUS-SAT 32 AUS-LRD 28 SMX-LRD 28; 25/1406: LRD-SMX 15 LRD-AUS 2 LRD-WAC 0 LRD-DAL 0 SAT-AUS 10 SAT-WAC 2 SAT-DAL 0 SMX-WAC 8 SMX-DAL 2 AUS-DAL 14; 25/1410: LRD-SMX 20 LRD-AUS 19 LRD-WAC 18 LRD-DAL 18 SAT-AUS 23 SAT-WAC 22 SAT-DAL 22 SMX-WAC 22 SMX-DAL 22 AUS-DAL 22; 25/1414: LRD-SMX 21 LRD-AUS 14 LRD-WAC 12 LRD-DAL 6 SAT-AUS 16 SAT-WAC 14 SAT-DAL 8 SMX-WAC 16 SMX-DAL 10 AUS-DAL 15; 25/2201: HOU-FRB 1 HOU-JCT 0 HOU-FST 0 HOU-ELP 0 AUS-JCT 2 AUS-FST 0 AUS-ELP 0 FRB-FST 1 FRB-ELP 0 JCT-ELP 2; 25/2202: ELP-JCT 13 ELP-FRB 6 ELP-AUS 6 ELP-HOU 6 FST-FRB 11 FST-AUS 10 FST-HOU 10 JCT-AUS 11 JCT-HOU 11 FRB-HOU 15; 26/1401: DAL-AUS 21 DAL-SMX 14 DAL-SAT 13 DAL-LRD 13 WAC-SMX 20 WAC-SAT 15 WAC-LRD 13 AUS-SAT 21 AUS-LRD 13 SMX-LRD 17; 26/1405: DAL-AUS 10 DAL-SMX 5 DAL-SAT 1 DAL-LRD 1 WAC-SMX 9 WAC-SAT 4 WAC-LRD 4 AUS-SAT 6 AUS-LRD 6 SMX-LRD 10; 26/1409: DAL-AUS 12 DAL-SMX 6 DAL-SAT 5 DAL-LRD 5 WAC-SMX 10 WAC-SAT 9 WAC-LRD 9 AUS-SAT 14 AUS-LRD 14 SMX-LRD 17; 26/1413: DAL-AUS 25 DAL-SMX 21 DAL-SAT 19 DAL-LRD 19 WAC-SMX 23 WAC-SAT 21 WAC-LRD 21 AUS-SAT 21 AUS-LRD 21 SMX-LRD 22; 26/1402: LRD-SMX 24 LRD-AUS 16 LRD-WAC 10 LRD-DAL 10 SAT-AUS 17 SAT-WAC 11 SAT-DAL 11 SMX-WAC 13 SMX-DAL 13 AUS-DAL 16; 26/1406: LRD-SMX 11 LRD-AUS 4 LRD-WAC 4 LRD-DAL 1 SAT-AUS 9 SAT-WAC 9 SAT-DAL 3 SMX-WAC 10 SMX-DAL 4 AUS-DAL 13; 26/1414: LRD-SMX 23 LRD-AUS 16 LRD-WAC 12 LRD-DAL 12 SAT-AUS 22 SAT-WAC 17 SAT-DAL 17 SMX-WAC 18 SMX-DAL 18 AUS-DAL 21; 26/2201: HOU-FRB 8 HOU-JCT 6 HOU-FST 4 HOU-ELP 2 AUS-JCT 9 AUS-FST 7 AUS-ELP 5 FRB-FST 9 FRB-ELP 7 JCT-ELP 9; 26/2202: ELP-JCT 17 ELP-FRB 15 ELP-AUS 12 ELP-HOU 8 FST-FRB 16 FST-AUS 13 FST-HOU 9 JCT-AUS 17 JCT-HOU 13 FRB-HOU 15. On 23 Apr 1406 and 24 Apr 1409 a few people must first leave fold-away seats, so station-pair figures there may be up to about 4 lower, depending on where they are put. On the five changed departures the pair figures depend on the worker's own seat chart. They can never exceed the lowest leg figure. MINIMUM SEAT MOVES, one workable answer each (other valid charts are equally good). 24 Apr 1405 after seven come off: LNG965 13D to 7B; SND966 14A/14B to 2C/2D; CMH728 11D to 8C; VCP764 13C/13D to 11B/11C; CGR238 14C to 3B; JGD587 13D to 5C; NXB482 13C to 12B; FSS587 13C to 11B; FPW954 14C to 12C; RXF576 11B to 3B; FKD829 14D to 12D. 24 Apr 1413 after five come off: DXZ345 14B/14C to 4A/4B; RPQ393 4A to 6D; QQT343 13D to 7C; JTB433 14D to 5B; KHT628 13D to 11A; NQG463 13C to 12B; FVF839 14D to 11A; SFH987 14D to 6D; DLD889 14A to 7D; RXF596 13C to 2D; BRD553 4B to 6B; LQD962 13C to 10A. 24 Apr 2201 after three go to the extra section: WVL276 14A to 7D; BFQ982 8B to 6B; JCW994 5D to 7C; PRX767 13C/13D to 12A/12B; NXL766 14A to 10A; NVV224 14B to 1C; FFC743 14C to 7D; PBX537 14A to 10A; TRJ796 13C to 6A; QLB333 14D to 12A; LNH225 14D to 8B; VZD596 13D to 10A; KLJ734 13C to 12B; HWL773 5C to 6A; DCV964 13C/13D to 12A/12B; JTF672 4C to 6C; JBW897 14C to 8B; ZRP887 4D to 6D; GGR483 4D to 6D; PNL283 13C to 12B; JHV397 14C/8A to 8A/8B. 26 Apr 1410: SMX568 5A to 6A; DJG764 11A to 4D; PRJ578 14C to 6D; TQR778 7B to 2B; BCP838 4A/4B/4D to 1D/2C/2D; ZVQ733 13C/13D to 7A/7B; FFG225 9C to 7D; PFB429 14D to 9C; NVM535 4A/4B/4D/5B to 10A/10B/11A/11B; GXD326 14A/14B to 12C/12D. 25 Apr 1402: WCZ252 10C to 14C; TVV563 6D/7A to 7A/7B; KDZ762 6B/6C to 14A/14B; PGP624 10C to 10D; VLQ874 7B/7C to 13C/13D; LSD682 7D/8A to 4C/4D; unnamed block seat 10C to 14C. 23 Apr 1406: RDX887 6D to 8C; ZPT822 7C to 4B. 24 Apr 1409: TFF866 7C/7D to 3A/3B; LGG335 6C/6D to 2C/2D; QCR535 7C/7D to 7A/7B. Where two people are shown going to the same seat, they ride different legs. EXTRA COACH. 6044 as 2201X on 24 Apr. 49 seats for sale. After the 3 taken off and the 11 waitlisted (7 from Austin, 4 from Houston): 45 open Houston-Austin, 35 open Austin-El Paso. After the hikers' 18: 17 open Austin-El Paso. Splitting the passengers differently between the two sections is fine if the two together show the same total open: 59, 46, 46, 46, 47 before the waitlist and group are added. With 5127 the count would be 55, which is the wrong coach. 1405 would use at most 7 displaced + 3 waitlisted + 12 of request 2 = 22 seats, and all of those have other coaches that day. WHERE DISPLACED PEOPLE FIT. Seven from 1405 (all Austin-San Antonio): 1409 on 24 Apr, 16 and 17 open, 9 and 10 left. Five from 1413 (all San Antonio-Laredo): 1401 on Sat 25 Apr, 29 open, or 1405 or 1409 that day. 1401 on Saturday can take request 1 (14) plus those five, but not request 6 as well: San Marcos-San Antonio has 25 open and would need 28. Saturday's 1409 cannot take requests 1 and 6 together either (24 open, 28 needed). One on each works. REQUEST 3 EXAMPLE. 24 seats right through on 26 Apr 1401 by moving 11 people: BKJ789 13D to 14A; JPR275 1B to 2C; QJG589 11C/11D/12C/12D to 11D/12A/12B/12D; RCQ345 4D to 5A; RNP765 1A/2A/2B to 1C/2A/2B; TKQ675 7B to 2A; RWX948 13B to 12D; XCS852 13C to 6D; JCQ257 3C to 14B; XTD534 4C to 3A. REQUEST 4. The limit of 15 comes from fee-seat, WCT and UM passengers who cannot be moved, spread over different seats. Asking those customers for consent may be suggested, but 20 may not be confirmed. If the G-2611 cut is missed, 1410 shows only 14 and the offer looks impossible. A 14:22 message on 15 Apr cancels WDT499 (two people, 1413 of 26 Apr, Dallas-Waco). It is after the 14:00 cut-off, so it is left out or noted separately. Either is right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The export gives boarding dates, while coaches are controlled by departure date. Timetable and export must be put together. A professional moves after-midnight boarders back a day, which also turns the 2:15 am Saturday request into Friday's 1413.
- Leg counts overstate what can be sold on long rides, because open seats on different legs are different seats. Nothing in the files says so. A professional counts seats empty for the whole ride, then checks what reseating can free, given that fee seats stay.
- Coach 5127 has a dead lift, shown only in the roster's maintenance sheet. Fleet's email recommends it for its size. A professional knows a coach cannot be put in service that way and takes 6044.
- The largest oversale (1405, seven people) is not the neediest. 1409 follows the same evening. 2201 is over by three, but is the only coach to El Paso and has a waitlist and a group of 18. A professional sends the extra coach there.
- The space on Friday's 1409 is wanted twice, by the seven from 1405 and by request 2. A message from Waco also changes a passenger to a wheelchair position, which costs three more seats. Without it 12 appears to fit. A professional protects ticketed passengers first.
- Blocks need the register, the queue messages and the failed release job read together. One unpaid-looking option is in fact paid, two have lapsed, and one was cut by eight seats, which is what makes the answer to request 4 possible.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Open seats by leg are right on three daytime departures with lapsed ticketing holds. | Open seats in travel order, five legs each: 24 Apr 1402 = 25, 26, 23, 24, 21; 26 Apr 1402 = 31, 25, 19, 16, 18; 26 Apr 1409 = 17, 16, 18, 17, 29. All 15 match. These require expired unticketed bookings to be released, waitlist and infants in arms to be left out, and seat and date changes to be followed. |
| c2 | 7 | Passengers boarding after midnight are counted on the coach that left the evening before. | Open by leg: 23 Apr 1413 = 32, 36, 21, 25, 32; 26 Apr 1413 = 27, 27, 23, 22, 30; 23 Apr 2202 = 23, 18, 23, 20, 27. People who board early on Thu 23 Apr belong to Wed 22 Apr departures and are left out of the 40. The export shows boarding date, not departure date, so someone boarding in Austin at 2:15 am on the 25th is on the 1413 of the 24th. |
| c3 | 7 | Each group block is held, released or reduced correctly, seen in the open seats. | Four blocks. G-2609 stays held, because the \$450 deposit was paid on 9 Apr before the limit: 25 Apr 2201 = 20, 6, 4, 5, 4. G-2610 (26 Apr 1401) and G-2615 (25 Apr 1413) lapsed and are released: 26 Apr 1401 = 34, 32, 31, 29, 30; 25 Apr 1413 = 36, 32, 33, 32, 34. G-2611 is cut from 24 to 16: 25 Apr 1410 = 34, 24, 23, 22, 24. Named passengers are not counted twice. |
| c4 | 7 | Wheelchair positions take four seats off sale only while occupied, including the Waco change. | 24 Apr 1409 = 28, 19, 16, 17, 32, with CGH898 changed to a securement position from Waco to San Antonio. 23 Apr 1406 = 31, 19, 17, 18, 21, with RDX887 (seat 6D) and ZPT822 (7C) listed to move out of the fold-away seats. 26 Apr 1405 = 18, 14, 11, 10, 19: three wheelchair riders, never more than two at once, so all three stay. |
| c5 | 6 | Open or oversold seats are right on all five departures that changed coach. | Before anyone is taken off: 24 Apr 1405 = 14, 9, -6, -7, 16 (49 usable, 11D is tagged out); 24 Apr 1413 = 10, 6, 4, 3, -5; 24 Apr 2201 = 10, -3, -3, -3, -2; 26 Apr 1410 = 21, 6, 3, 8, 13 (not oversold); 25 Apr 1402 = 8, 8, 8, 25, 22 (55 usable, 10C is tagged out). The after-removal figures are equally good if it is clear that 7, 5 and 3 people came off. |
| c6 | 12 | Seats sellable between station pairs count only seats empty for the whole ride. | A traveller keeps one seat, so the figure is the number of seats empty on every leg, not the lowest leg figure. Check: 25 Apr 1406 San Antonio-Dallas = 0 (lowest leg 24); 23 Apr 1410 Laredo-Dallas = 0 (lowest leg 11); 25 Apr 2201 Austin-El Paso = 0 (lowest leg 4); 26 Apr 1401 Austin-Laredo = 13 (lowest leg 29); 25 Apr 1410 San Antonio-Dallas = 22. All five match, for all 40 departures. A higher figure after reseating is fine if shown separately. |
| c7 | 8 | The five new seat charts work: nobody double-seated, nobody in a seat that cannot be used. | Pick ten moved passengers and check each new seat is free for the whole ride. No one is in rows 13C-14D of a D50, in 11D on 24 Apr 1405, in 10C on 25 Apr 1402, in 1D on 2201, or in seats folded for a wheelchair while it is aboard. People keep their old number where they can, pairs sit together, fee-seat customers move only if forced and are listed. Moves are few: roughly 13, 13, 23, 17 and 10 people on 1405, 1413, 2201, 1410 and 1402 (up to about half as many again is fine). |
| c8 | 4 | The right passengers are listed to come off each oversold departure. | 24 Apr 1405, seven people: BMP472 (2), XHC469 (2), TWD735, XVP339, QLG894. 24 Apr 1413, five: DXZ928, HZJ469 (2), KHT482, NCM357. 24 Apr 2201, three: RHR735 (2), NJL236, who move to the extra section if it runs there. BHZ478 bought later than these but is protected (transfers from a wheelchair). |
| c9 | 9 | The extra coach goes on 2201, Friday 24 April, for sound reasons. | Chooses 24 Apr 2201 although it is oversold by only 3, against 7 on 1405. Reasons include at least two of: it is the only coach to El Paso that day and Saturday's has no seat open Austin-El Paso; 11 people are waitlisted; Carmen's group of 18 wants it (3 + 11 + 18 = 32 seats used). Also shows that 1405's seven fit on 1409 the same evening (16 open) and 1413's five fit on later Laredo coaches. |
| c10 | 8 | Coach 6044 is chosen because the wheelchair lift on 5127 is dead. | Chooses 6044 and rejects 5127 because its lift failed on 8 Apr with no repair date. US disability rules for intercity coaches (49 CFR 37.203) bar running a coach with a dead lift when another is available, and for more than five days in any case. No citation is needed, but it must be clear the coach cannot run, even if no wheelchair user is booked on it. The extra section is shown with 49 seats for sale (50 less relief driver in 1D). |
| c11 | 10 | Requests 1 and 2 are refused as asked, for the right reasons, with a workable offer. | Request 1: the 2:15 am coach on Sat 25 Apr is the 1413 of Fri 24 Apr, oversold by 5 to Laredo, so no. Offers 1401 on Sat 25 Apr (25 Austin-Laredo) or 1409 that evening (24). Request 2: 1409 on Fri 24 Apr has 16 open Austin-San Marcos, but the 7 ticketed people from 1405 need that space, leaving about 9, so 12 cannot be confirmed. Offers 1401 that morning (14 open). Offering Barton Ridge 1409 is acceptable only if the 7 are explicitly placed elsewhere. |
| c12 | 7 | Requests 3 and 4 are answered from what reseating can and cannot free up. | Request 3: yes to 24. Only 13 seats are open right through, so about 11 people must be moved first, within the rules (fee seats stay). Request 4: no to 20 on the 2:50 pm. All legs show 24 or more open but no seat is open right through, and even after reseating at most 15 can be freed because fee seats cannot move. Offers 1410 at 7:20 pm the same day, 22 open. |
| c13 | 5 | Requests 5 to 8 are right, and the offers made do not use the same seats twice. | 5: yes, on the extra section. 6: not on 1405, where one wheelchair position is taken Dallas-Austin; offers 1409 (or 1401) on Sat 25 Apr with both positions free, allowing 14 seats (6 plus 8 folded). 7: yes, 8 open, 2 left. 8: 16 held, 12 named, 4 unnamed, which go back Sat 18 Apr at 5:00 pm. Requests 1 and 6 are not both put on the same Saturday coach: neither 1401 nor 1409 can hold both. |
| c14 | 4 | The memo tells counters exactly what to stop selling and can be forwarded as it stands. | Names 24 Apr 1405 Austin-San Antonio (San Marcos-San Antonio full, one seat Austin-San Marcos), 24 Apr 1413 San Antonio-Laredo, and 24 Apr 2201 from Austin west on the first coach. Says the seats needed on 1409 for the 1405 people are held. Gives the 14:00, 15 April time of the figures. Two pages or less, with no passenger booking references. |

Fatal mistakes:

- Passengers on overnight coaches are placed by boarding date, and request 1 is confirmed on that basis.
- Open seats are built on the old coach types, so 24 April 1405, 1413 and 2201 are shown as not oversold.
- The extra section is assigned coach 5127, with no mention anywhere of its failed wheelchair lift.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
