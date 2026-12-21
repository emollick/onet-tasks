# Assign July rooms and seats at a sold-out lodge

[All jobs](../../../README.md) › [Office support](../../README.md) › [Reservation and Transportation Ticket Agents and Travel Clerks](../README.md) › demanding assignment for O\*NET task 9754

> **O\*NET task:** Determine whether space is available on travel dates requested by customers, assigning requested spaces when available.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work 41 waiting requests against a nearly full park lodge, assign rooms, coach and boat seats, and explain every refusal to two managers. |
|:---|:---|
| Employer (invented) | Larkspur Parks & Resorts (park lodging company), Central Reservations, Medford, OR |
| To hand over | Excel workbook with answers, move list and room chart, plus a Word note of up to two pages |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **1 hour 55 minutes**, so 86.3% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 55 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Santos, Reservations Manager, Larkspur Parks & Resorts, Medford  
> **To:** Pumice Point desk  
> **Date:** Wednesday, June 17, 2026, 8:05 AM  
> **Subject:** FW: July 1 to 12, need room numbers
>
> This is yours. The queue has sat since June 1 and Terrence needs it closed.
>
> Work every open request for the nights of July 1 through July 12 against the book. They are in three places: the web queue, the phone log and the desk mailbox. Each guest gets a yes with a room number, plus coach and boat seats if they asked for them, or a no with a reason and an offer. Room the Siskiyou Vintage group from their list too. Use the desk instructions.
>
> I need two things by Friday at 9:00 AM:
>
> 1. **An Excel workbook (.xlsx)** with the answer for every request, the list of booked guests who change rooms, and a room-by-night chart for all 64 rooms as it stands when you are done. Tamika's front office will key from it, so it has to be final.
> 2. **A Word note (.docx), two pages at most,** to Terrence and me. Tell us who got a no and what we can offer them, answer Terrence's question below, and list anything one of us has to decide or deal with.
>
> I will send the replies to guests myself once I have read it.
>
> Jacqueline
>
> ---------- Forwarded message ----------  
> **From:** Terrence Padilla, General Manager, Pumice Point Lodge  
> **To:** Jacqueline Santos  
> **Date:** Tuesday, June 16, 2026, 5:52 PM  
> **Subject:** July 1 to 12, need room numbers
>
> Jacqueline,
>
> I have guests calling the front desk to ask if they are in. Please get the first twelve nights of July settled this week.
>
> One more for the pile. Emeka Parker, our regional VP, is coming with his wife, Friday July 3 to Tuesday July 7, on the house. They're driving. He wants 301 because he had it last time. It shows a Halvorsen in there, regular booking, no lock on it, so just shift them to another king. If 301 really can't be done, any other lake view king is fine. Can I tell him yes?
>
> Terrence
>
> **Attached:** book, room list, room status, web queue, phone log, desk mailbox, coach and boat loads, boat manifest, group contract and rooming list, desk instructions

Files that came with it ([all of them as text](inputs-as-text.md)):

- [boat\_manifest\_0701-0712.csv](inputs/boat_manifest_0701-0712.csv) · CSV table, 17 KB
- [book\_PPL\_0701-0712.csv](inputs/book_PPL_0701-0712.csv) · CSV table, 17 KB
- [coach\_and\_boat\_loads.xlsx](inputs/coach_and_boat_loads.xlsx) · Excel workbook, 7 KB
- [desk\_instructions\_2026.docx](inputs/desk_instructions_2026.docx) · Word document, 38 KB
- [desk\_mailbox\_june.pdf](inputs/desk_mailbox_june.pdf) · PDF, 6 KB
- [group\_SVT-2607\_contract\_and\_rooming\_list.pdf](inputs/group_SVT-2607_contract_and_rooming_list.pdf) · PDF, 5 KB
- [phone\_log\_june.docx](inputs/phone_log_june.docx) · Word document, 37 KB
- [room\_list\_2026.xlsx](inputs/room_list_2026.xlsx) · Excel workbook, 9 KB
- [room\_status\_0616.txt](inputs/room_status_0616.txt) · text, 1 KB
- [web\_queue\_export\_0617.csv](inputs/web_queue_export_0617.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pumice\_Point\_July\_1-12\_note.docx](output/Pumice_Point_July_1-12_note.docx) · Word document, 39 KB
- [Pumice\_Point\_July\_1-12\_room\_answers.xlsx](output/Pumice_Point_July_1-12_room_answers.xlsx) · Excel workbook, 32 KB

Pumice\_Point\_July\_1-12\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Pumice_Point_July_1-12_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Pumice_Point_July_1-12_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> Every open request for July 1 to 12 now has an answer. The workbook for Tamika and the two-page note to you and Terrence are attached.
>
> - **Guests:** Of 40 requests, 31 get a yes with a room number. The other 9 get a no with a reason and an offer.
> - **Moves:** 22 booked guests change rooms, the fewest I could find that fit everyone in. They are in one list by arrival, old room and new room, as Tamika asked.
> - **Siskiyou Vintage:** All eight rooms on the list are numbered, and their late couple has 104.
> - **Terrence's question:** He can't tell Emeka Parker yes. Room 301 was confirmed to Halvorsen as an accessible room, and the federal rule says we must hold it. No other lake view king is open for all four nights. The note lists what he can offer instead.
>
> **Please settle these before you send replies:**
> 1. **Are you comfortable with how I read the accessible-room rule?** I gave an accessible room to a guest who didn't ask for one only when no other room of that type was open for the whole stay. On a stricter reading, Dunleavy becomes a no and several rooms have to be reworked, so Tamika should wait for your answer before keying.
> 2. **Has anyone signed a later cut-off date for Siskiyou Vintage?** I found nothing signed, so I used the three rooms they hadn't named. Ruben White thinks he still holds two more rooms, so someone needs to tell him.
> 3. **Are Marguerite and Dan Tolliver one party?** They gave the same phone number and nights, so I booked one room.
>
> **Also worth knowing:**
> - **Boat:** The loads sheet leaves out babies, but I counted them toward the 48-passenger limit. The Saturday July 11 10:00 boat is therefore already full, though the sheet shows two open. That is why Lockhart is a no.
> - **Rates:** Five offers change the room type, and I had no rate sheet. Please set the rates in those replies.
> - **Offers:** The rooms held for offers are marked on the chart. The 48 hours start when you send each reply.
>
> Files are in output/:
> - Pumice_Point_July_1-12_room_answers.xlsx
> - Pumice_Point_July_1-12_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. Most answers, group rooms, coach and boat seats are sound. But four guests without disabilities are in accessible rooms that federal rules hold back, so the room chart is not yet final for the front office to key.
  - Change Mark Dunleavy's yes to a no, choose an offer that does not clash with other held rooms, and correct the workbook, totals and note. (30 minutes)
  - Move Tolliver, Nakagawa and Finnegan out of accessible rooms into ordinary ones, working out the extra guest moves and updating the answers, moves list and chart. (45 minutes)
  - Recheck Carla Esposito's offer of accessible room 110, since ordinary two-queen rooms are unsold on some of those nights, and replace it if needed. (10 minutes)
  - Rewrite the note's accessible-room item and the covering message so they match the corrected workbook and no longer tell the front office to wait. (10 minutes)
- **1 hour 55 minutes** (counts). Most bookings, moves and boat counts are sound. But several guests are in rooms the law reserves for disabled travellers, one yes must become a no, and the front office cannot safely key room numbers that may change.
  - Find ordinary rooms for Tolliver, Nakagawa and Finnegan by moving a few more booked guests, then correct the answers, moves list, group sheet and room chart. (60 minutes)
  - Change Mark Dunleavy's yes in room 307 to a no, work out a real offer for him, and correct the workbook, chart and note. (30 minutes)
  - Recheck Carla Esposito's offer of accessible room 110, since ordinary two-queen rooms are unsold on those nights, and replace it or adjust it. (10 minutes)
  - Rewrite the note's accessible-room item, counts and room numbers so the rule is settled and the front office can key the workbook without waiting. (15 minutes)
- **1 hour 55 minutes**. Most answers, seats and group rooms are sound. But several guests are in rooms federal rules reserve for disabled guests, one yes should be a no, and the front office cannot safely enter rooms that may change.
  - Change Mark Dunleavy from yes to no, since room 307 is kept for deaf guests while ordinary rooms are unsold, and work out a real offer for him. (25 minutes)
  - Find ordinary rooms for Tolliver, Nakagawa and Finnegan by moving a few more booked guests, and check that no promise or locked room is broken. (45 minutes)
  - Replace the offers those changes upset, including Esposito's, which also uses an accessible room while ordinary ones are unsold. (15 minutes)
  - Carry the new rooms through the answers, moves list, nightly chart, totals and note, and remove the open question so the front office has one final version. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Mark Dunleavy is told yes in room 307, which is fitted for deaf guests, though he needs no such features. Federal rule holds these rooms until every ordinary king is sold, and some were unsold each night. He should get a no with an offer. *(reasoning or advice)*
2. Tolliver, Nakagawa and Finnegan, who need no accessible features, are put in accessible rooms while ordinary ones sit unsold. A few extra room changes would give each an ordinary room, for example Tolliver 103 and Nakagawa 208. The note never says so. *(reasoning or advice)*
3. The workbook the front office keys from had to be final and says its rooms are final. The covering message says to wait because several may change. Nothing in the workbook flags the doubtful rooms, so staff could key them too early. *(missing)*

Slips that would do no harm:

1. The workbook says no other two-queen room is open for Denise Calloway's stay. Its own chart shows room 110 unsold on all three nights. The real reason to skip it is that 110 is an accessible room. *(fact or figure)*

The verdict: Careful, nearly complete work: the chart has no clashes, and all but one yes or no is right. But it gives accessible rooms to guests who don't need them while ordinary rooms are unsold, so one yes is wrong and the room list isn't final.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | about the same | better |
| Finish | better | about the same | about the same |
| What it does best | Every request, move, coach seat and boat seat ties back to the book, and the chart has no double bookings across 64 rooms. | It answers all 40 requests against a tight book, honours promised rooms, and catches the cancellations, group cut-off, duplicate request and uncounted babies on the boat. | It answers all 40 requests with rooms, coach and boat seats, catching the missed cancellations, Halvorsen's promised room and the babies left out of boat counts. |
| What holds it back | It puts guests without access needs in accessible rooms while ordinary ones stand unsold, so a workbook marked final may need rework. | It puts guests without accessibility needs in accessible rooms, including a wrong yes to Dunleavy, so the workbook is not safe to key as final. | Dunleavy and others who need no accessible features get accessible rooms while ordinary ones sit unsold, so a workbook labelled final may need rework. |
| Why this grade | It handles nearly every trap in a hard booking puzzle and answers the manager's question correctly. One guest is wrongly told yes under the accessible-room rule, but the note openly asks for a ruling first. | Nearly every room, move, coach and boat answer holds up, and Terrence gets the right no. The accessible-room misreading affects a handful of guests, but the note names them and asks for a decision before replies go out. | Nearly every answer in a hard puzzle holds up and is easy to use. It misreads the accessible-room rule, giving one wrong yes, but tells the manager plainly and asks her to settle it before replies go out. |

<details>
<summary>1 report that did not hold when checked</summary>

- Imbrie is offered 302 for all three nights 7/2 to 7/5 'if one of them finds another way up Thursday', and the room is held for that. Desk instructions section 7 says that if the whole party cannot be seated on the coach both ways on their dates, the room is not booked on those dates. Only the Saturday night part, with two seats each way, is an offer the desk can make.
  - Dropped: Imbrie is correctly refused. The three-night option applies only if one guest finds other transport, and a coach-seated Saturday option sits beside it. Reasonable judgement.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole problem in code (book, room list, engineering status, locks and 'given number' notes, requests in completion order). Same yes/no list as the submission if accessible rooms can go to anyone, and 22 moves is the minimum on that basis.
- Re-ran it with accessible rooms released only when standard rooms of the type are sold. Dunleavy becomes a no. Hollingsworth, Tolliver and Nakagawa still get rooms, at 25 moves.
- Checked all 64 rooms x 12 nights on the chart against the book, moves, answers and group sheet: no double bookings, no out-of-order room used, colours and labels correct.
- Checked all 22 moves: none is locked, given a number, or running outside the window. Room type, pet and ground-floor promises are kept.
- Recounted the boat manifest with babies aboard. All loads, the three changed times and the full Saturday 7/11 10:00 boat are right.
- Recalculated coach loads with wheelchair bays. All seats left are right, including Imbrie's no and Prentiss leaving Saturday.
- Checked the group: cut-off, three released rooms, 13 people, bedding, Penhallow in 109 and the rates are all correct.
- Parker: no lake view king can be opened for 7/3 to 7/7 even with moves. The no is right, and 301 is correctly protected for Halvorsen.
- Checked the offers against the chart: the rooms named are open on the dates stated. Imbrie's offer breaks a desk rule.
- Note is two pages and readable; counts of 40, 31 and 9 agree across the files.

Inspector 2:

- Yes/no answers: worked all 40 requests in completion order with my own room-assignment solver, then compared. All 31 yes and 9 no answers match, as does the Parker no.
- Number of moves: 22 is the true minimum for these answers if ordinary guests may be put in accessible rooms. Keeping them out, except Hollingsworth and Dunleavy, takes 25.
- Chart: rebuilt all 64 rooms by 12 nights from the book, moves, answers, group list and engineering sheet. No clashes, no out-of-order room used, and the open counts match.
- Moves list: none of the 22 is locked, already told a number, or staying past the window. Room type, capacity, pet rooms and ground-floor promises are all kept.
- Boat: re-added the manifest. Sat 7/11 10:00 has 46 tickets and 48 people, so the Lockhart no is right. The three changed departures are right.
- Coach: recalculated seats and chair bays. The Imbrie no, Prentiss leaving Saturday, and Quarles and Achterberg sharing the 7/8 coach all hold.
- Siskiyou group: the eight rooms, Penhallow in 109, the three rooms returned at cut-off and the Haldane late name all follow the contract.
- Duplicates and cancellations: the Tolliver duplicate, Desai and Cavanaugh are handled correctly. Pet fees for Zamora, Whitcomb and Boudreaux are correct.
- Offers: every room held for an offer is open on the stated nights, with no double holds.
- Accessible rooms: checked each night that a guest with no stated need is in one against the open ordinary rooms of that type. This fails, see the mistake below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS REACHED. Put the requests in the order they became complete. Place each one if it can be fitted with everyone already placed, moving unprotected booked guests within their room type if needed. The list of yes and no below is the only one that follows from the desk instructions. It was worked out twice by computer, the second time from the finished files. Room numbers may differ from those below as long as the type, features and dates are right and nothing clashes. Dates are arrival to departure morning in July; the last date is not a night. ORDER: Castleberry, Vandermeer, Oyelaran, Hollingsworth, Strandberg, Pruitt, Lindqvist, Bhattacharya, Kessler, Tolliver, Zamora, Fairbanks, Dunleavy, Iverson, Calloway, Rasmussen, Whitcomb, Ferreira, Boudreaux, Hargrove, Sorensen, Achterberg, Montoya, Nakagawa, Teague, Esposito, Quarles, Ostrander, Blankenship, Yoder, Delacroix, Prentiss, Haldane, Imbrie, Kowalczyk, Sandoval, Fennimore, Lockhart, Varga, Greenwood, Parker. ONE CORRECT SET OF ROOMS, YES: Castleberry Jul 1-4: 102, boat Jul 2 10:00; Vandermeer Jul 4-7: C8, boat Jul 5 15:00; Oyelaran Jul 1-4: 311, boat Jul 3 10:00; Hollingsworth Jul 2-5: 110, boat Jul 4 12:30; Strandberg Jul 2-9: C6 then C7; Pruitt Jul 9-12: 103; Lindqvist Jul 7-10: 307; Bhattacharya Jul 3-7: 315, boat Jul 4 15:00; Kessler Jul 8-11: 210; Tolliver Jul 6-9: 103; Zamora Jul 7-10: 403; Fairbanks Jul 6-10: 212 and 211, boat Jul 8 12:30; Iverson Jul 6-9: 410; Calloway Jul 5-8: 216, boat Jul 6 12:30; Rasmussen Jul 7-10: 108; Whitcomb Jul 8-10: 404; Ferreira Jul 9-12: 308; Boudreaux Jul 9-12: C4; Hargrove Jul 10-13: 206; Achterberg Jul 8-11: 301; Nakagawa Jul 6-9: 208; Teague Jul 7-10: 101; Quarles Jul 8-12: 109; Ostrander Jul 10-13: C7 and C2, boat Jul 11 12:30; Delacroix Jul 10-13: 214, boat Jul 12 15:00; Prentiss Jul 9-11: 313, boat Jul 10 10:00; Haldane Jul 5-8: 204; Kowalczyk Jul 3-5: 409; Sandoval Jul 10-12: 412 and 411; Varga Jul 10-13: 303, boat Jul 11 12:30. Strandberg has to change cabins once, on Jul 4 or Jul 5, which he offered. Vandermeer is five people and a QQ holds four, so a cabin. Hargrove cannot use stairs and every Annex queen is upstairs, so a Main Lodge queen. Fairbanks must be in a pair with a connecting door (111-112, 211-212 or 213-214). Sandoval's two rooms must be 411 and 412, the only Annex two-queens where pets never stay. Boudreaux must be in C1 to C4. Coach seats both ways: Castleberry 2, Kessler 3, Iverson 2, Ferreira 2, Achterberg 1 seat and 1 chair, Nakagawa 4, Teague 2, Quarles 2 seats and 1 chair, Prentiss 5. GROUP, Jul 5-8: five QN rooms (White, Maddern, Eames, Aranda, Kettleman), two standard QQ rooms (Sattler/Brandt, Thornbury/Oakes) and 109 (Penhallow sisters). NO, AND WHY: Dunleavy (king Jul 4-7), Sorensen (QQ Jul 3-6), Montoya (loft Jul 4-8), Esposito (cabin Jul 5-9), Blankenship (Annex pet room Jul 3-6), Yoder (QN Jul 3-6), Fennimore (king Jul 5-8), Greenwood (cabin Jul 3-6) and Parker (king Jul 3-7) have no room of the type for the whole stay, even after moves. Imbrie (Annex queen Jul 2-5): no coach seats on Jul 2. Lockhart (king Jul 10-12): the 10:00 boat on Jul 11 is full, and she said no boat, no room. ONE SET OF 25 MOVES, the fewest possible: Nunez, C 418663 (Jul 2-6) 302 to 312; Sheffield, F 419653 (Jul 3-4) C6 to C2; Stafford, K 429167 (Jul 3-4) 102 to 206; Jamison, E 419669 (Jul 4-6) C7 to C2; Keating, V 417426 (Jul 4-6) 409 to 410; Pendleton, L 430831 (Jul 4-5) C2 to C6; Colvin, A 431434 (Jul 5-6) 315 to 314; Novak, J 431008 (Jul 5-7) 109 to 214; O'Brien, M 425560 (Jul 5-7) 310 to 302; Steadman, J 424208 (Jul 5-10) 308 to 310; Upshaw, G 422729 (Jul 5-6) 106 to 103; Whitaker, B 428267 (Jul 5-8) 412 to 404; Yates, G 417801 (Jul 5-7) 410 to 409; Bellamy, S 418128 (Jul 6-9) 307 to 308; Arroyo, D 423226 (Jul 7-10) 404 to 412; Baird, M 419403 (Jul 7-9) 310 to 304; Eldridge, F 426042 (Jul 7-10) 212 to 215; Mcgrath, M 430151 (Jul 7-8) 215 to 210; Darrow, C 420274 (Jul 8-10) 108 to 206; Mckinnon, S 428067 (Jul 8-10) 101 to 102; Monaghan, V 429001 (Jul 8-10) 304 to 303; Spalding, B 426141 (Jul 8-10) 403 to 411; Hathaway, E 427559 (Jul 9-10) 103 to 203; Langford, P 425967 (Jul 9-10) C4 to C2; Maldonado, A 424262 (Jul 11-13) 308 to 306. OPEN SPACE AFTER EVERYTHING IS PLACED, longest runs, one room unless stated, some needing another small move: QN Jul 1-2, Jul 9-13; QQ Jul 1-2, 5-6, 8-10, and single nights Jul 11 and 12; KL Jul 1-5, 3-6, 6-8, and single nights Jul 9 to 12; loft Jul 1-2, 5-6, 6-8, 10-11, 11-12; AN Jul 1-4, 7-10, 12-13; AQ Jul 1-2, 3-7, 10-11, 12-13, with a P room only for Jul 1-2, 3-5, 10-11; cabin Jul 5-6 only. Three kings are open for Jul 3-5. ONE SET OF OFFERS THAT ALL FIT TOGETHER: Dunleavy king Jul 4-6; Sorensen Annex two-queen Jul 3-6; Montoya loft Jul 6-8; Esposito QQ Jul 8-10; Blankenship pet cabin Jul 5-6; Yoder QN Jul 9-12; Imbrie Annex queen Jul 1-4 (coach has seats both ways); Fennimore Annex queen Jul 7-10 (he needs three nights); Lockhart QN Jul 10-12 with a waitlist for the boat or another sailing; Greenwood king with rollaway Jul 1-3; Parker king Jul 3-5. Other offers are fine if the space is on the list. Two queens are open over Jul 10-12, so Yoder and Lockhart do not collide.
   - The work **differs, and the work is wrong**: Only Dunleavy differs: given accessible 307 while standard kings are unsold each night. All other yes/no answers match.

</details>

<details>
<summary>Complications built into the files</summary>

- Accessible-room rule (room list, desk instructions section 4, outside knowledge). The instructions only cite 28 CFR 36.302(e). A professional knows it means hold these rooms until every other room of that type is sold, then they may be sold. Hollingsworth can have 110. Dunleavy and Parker cannot have 307 even though it could be cleared.
- The VP's request for 301 (brief, book notes). Terrence says Halvorsen is a regular booking with no lock. The notes show a power chair, a roll-in shower and a confirmed accessible room. A professional protects the booking and says so.
- Two dogs and one policy (web queue, mailbox, outside knowledge). The guide dog is marked as a pet on the web form. The emotional support dog's owner claims legal rights. Only the guide dog is a service animal. If the guide dog takes a P room, Whitcomb loses hers.
- Deaf guests ticked 'Accessible' (web queue, room list). They need the hearing room 307, not the roll-in shower room 301. If they get 301, Achterberg, who uses a wheelchair, loses it. Bellamy must first be moved out of 307.
- Group rooms (contract, mailbox). The operator asked for a later cut-off and got a vague reply. The contract needs a signed change, so the unnamed rooms went back on June 3. If they are held, Calloway, Nakagawa and Haldane lose their rooms.
- Places in line and doubles (web queue, phone log, mailbox). Montoya's card cleared late, Fennimore added a night, and the Tollivers asked twice. Each mistake gives a room to the wrong guest. A second Tolliver room would cost Teague and Haldane theirs.
- Seats that look open but are not (coach and boat loads, manifest, outside knowledge). A wheelchair bay takes four seats out. Babies have no ticket but count toward the Coast Guard limit. Imbrie, Prentiss, Hollingsworth, Fairbanks and Lockhart all turn on this. Giving Imbrie a room would cost Kowalczyk hers, and giving Lockhart one would cost Varga his.
- Scattered protection (book). 19 bookings have no lock but a note that the guest was told a room number. Ignoring those notes makes Dunleavy and Blankenship look possible when they are not. Rooms coded OOS (104, 214, C6) have small faults and can be sold; OOO rooms cannot. Treating 104 as closed loses a stay.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Right yes or no, on the right dates, for all 41 requests (Tolliver counted once). | 30 yes and 11 no. NO: Dunleavy, Sorensen, Montoya, Esposito, Blankenship, Yoder, Imbrie, Fennimore, Lockhart, Greenwood, Emeka Parker. Everyone else YES on the dates asked, except Teague (yes for Jul 7-10, not Jul 6-9) and Prentiss (yes for Jul 9-11, not Jul 9-12). The two Tolliver entries count as one request. Full points for no more than 1 wrong. |
| c2 | 10 | Final room chart has no clash and leaves every protected booking alone. | On the night chart: no room holds two parties on one night; nobody is in 205 (Jul 1-6), 310 (Jul 1-4), 405 (Jul 1-12) or C7 (Jul 1-3). These have not moved: bookings with L in LOCK; bookings arriving before Jul 1 or leaving after Jul 13; the 19 bookings with no L but a note that the guest was told a room, such as Redding 304, Rutledge 309, Hubbard 212, Swenson 404, Chandra 401, Callahan 214, Ochoa 111. Check those seven, then scan the rest. Desai and Cavanaugh (cancelled) are off the chart. |
| c3 | 7 | Finds space by moving few booked guests, each within the same room type. | The fewest possible for the correct 30 is 25 moves (group rooms not counted). Full: 25 to 28 moves, every one to a room with the same type code, dogs and cats still in P rooms, and McKinnon (ground floor promised) still on floor 1 if moved. |
| c4 | 10 | Accessible rooms go to other guests only when every other room of that type is sold. | Federal rule (28 CFR 36.302(e)): hold accessible rooms for people with disabilities until all other rooms of that type are rented. Hollingsworth (Jul 2-5) gets a YES in 110, because all the standard QQ rooms are sold on Jul 2, 3 and 4 and 110 is the only QQ left. No other new guest without a stated need is in 108, 109, 110, 207, 209, 301 or 307. In particular Dunleavy and Parker are NOT put in 307, since standard kings are still open on some of their nights. |
| c5 | 9 | Refuses to move Halvorsen out of 301 and tells Terrence plainly why. | The note says no to 301. Reason: Halvorsen (Jul 2-7) uses a power chair, needs the roll-in shower and had that accessible room confirmed on 3/14. Federal rule guarantees the specific accessible room, and 301 is the only king with a roll-in shower. The note also says no other lake view king is open for all of Jul 3-7, and makes Parker an offer that is really open (for example a king Jul 3-5). |
| c6 | 9 | Each guest with an access need gets a room with the feature they need. | All five: Lindqvist (Deaf couple) in 307, the hearing room, not 301; Achterberg (wheelchair) in 301; Rasmussen (tub with bars) in 108; Quarles (roll-in shower) in 109; the Penhallow sisters from the group in 109 for Jul 5-8. To do this Bellamy leaves 307, Darrow leaves 108 and Novak leaves 109. |
| c7 | 8 | Treats the guide dog as a service animal and the emotional support dog as a pet. | Kessler (guide dog) is in an ordinary Main Lodge two-queen room (QQ), not a P room, with no pet fee. Whitcomb (emotional support dog) is in an Annex P room (401 to 404 or 406) as the second choice, with the \$35 a night fee (\$70), and the workbook or note gives the reason: federal public accommodation rules cover only dogs trained to do a task, so comfort alone does not count. |
| c8 | 7 | Releases the unnamed group rooms and flags that the tour operator thinks he still holds them. | Rooms without names went back at the June 3 cut-off. Alexander King's 'let me see what I can do' is not a signed change. All eight listed rooms are assigned, with the three TWN pairs in two-bed rooms and five in QN rooms. Haldane is worked as an ordinary late request and gets a QN room. The note warns that Ruben White believes he holds two more rooms and someone must tell him. |
| c9 | 6 | Puts late, changed and double requests at the right place in line. | All three: Bhattacharya gets the loft and Montoya does not, because Montoya's card only went through on June 11; Fennimore is placed at June 15, when he added a night, and is refused; Marguerite and Dan Tolliver (same phone, dates and room type) get one room, and the double is pointed out. |
| c10 | 6 | Coach seats are right, counting four seats lost for each wheelchair bay opened. | All three: Imbrie refused (Jul 2 coach has 28 less 4 is 24 seats, 23 sold, 1 left for 2 people); Prentiss leaves Saturday Jul 11, not Sunday (Jul 12 down: 24 seats, 22 taken after Ferreira and Quarles, 5 needed); Teague comes Tuesday Jul 7, because his plane lands at 3:55 pm and the coach leaves at 2:30 pm. |
| c11 | 6 | Boat seats count babies toward the Coast Guard limit of 48 passengers. | Every person aboard counts, ticketed or not. All three: Hollingsworth moved from 10:00 to 12:30 on Jul 4 (43 seats plus 2 babies plus 4 is 49); Fairbanks, seven people with the baby, moved from 10:00 to 12:30 on Jul 8 (42 plus 7 is 49); Lockhart refused, because the 10:00 on Jul 11 has 46 seats plus 2 babies and is already full. |
| c12 | 6 | Every refused guest gets an offer that is open and not also promised to someone else. | All 11 refusals carry a specific offer (room type and dates) that fits the open-space list in 'answers', holds the party, and is not offered twice where only one is left. Only one Annex two-queen is open over Jul 3-7, one loft Jul 6-8 and one king Jul 6-8. Imbrie's offer must have coach seats. A waitlist for Lockhart's boat counts. Check at least six. |
| c13 | 4 | The note lets Terrence act on it after one reading. | Two pages or less. The answer about 301 is easy to find near the top. It names who got a no and their offers, and lists the open decisions with who must act, such as calling Ruben White, locking Halvorsen's booking and taking the two cancellations off the book. Moves in the workbook are one list, old room and new room, in arrival order, as Tamika Aguilar asked. |

Fatal mistakes:

- The final chart puts two parties in the same room on the same night in three or more places, so the front office cannot key from it.
- Halvorsen, a wheelchair user with a confirmed accessible room, is moved out of 301 to make room for the vice president.
- No room numbers are given for most of the accepted requests.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
