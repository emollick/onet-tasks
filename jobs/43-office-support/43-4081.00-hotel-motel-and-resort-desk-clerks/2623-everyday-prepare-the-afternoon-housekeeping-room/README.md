# Prepare the afternoon housekeeping room sheet

[All jobs](../../../README.md) › [Office support](../../README.md) › [Hotel, Motel, and Resort Desk Clerks](../README.md) › everyday assignment for O\*NET task 2623

> **O\*NET task:** Advise housekeeping staff when rooms have been vacated and are ready for cleaning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which guest house rooms are truly vacated after checkout, then give two housekeepers an ordered one-page cleaning sheet and a text message. |
|:---|:---|
| Employer (invented) | Bascom Court Guest House, San Jose, CA |
| To hand over | One-page PDF housekeeping sheet and a text message (.txt) |
| Time a person needs from scratch | **1.5 hours** (three estimates: 1.5, 1.5, 1.75) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Gilbert <rosemary@bascomcourtguesthouse.com>  
> **To:** Keoni Rodriguez <keoni@bascomcourtguesthouse.com>  
> **Date:** Monday, June 15, 2026, 11:20 AM  
> **Subject:** Housekeeping sheet for this afternoon
>
> Keoni,
>
> I'm in a meeting with Joan until about 2:00, so please do the afternoon housekeeping sheet today. Delia and Ann are finishing the stayovers now. They go to lunch at 12:00 and start on checkouts at 12:30, so I'd like it on the clipboard by 12:15.
>
> It needs to tell them which rooms are empty and ready to clean, who does which, and in what order. List a room as open only if the guest is really gone. Jerry hasn't caught up the computer with everything that happened this morning, so go by his log and the key cards as well as the room status. Rooms we're still waiting on go in their own box.
>
> Four arrivals have been promised early check-in, and those rooms have to be ready on time. If some of the empty rooms with nobody coming tonight won't fit by 4:30, leave them for tomorrow and mark them that way.
>
> Please do two things:
>
> 1. The sheet, one page, as a PDF we can print.
> 2. The text that goes to Delia and Ann when the sheet is up, as a .txt file. One message to both of them, short enough to read on a phone.
>
> Attached are the room status from 11:15, this morning's arrivals list, the desk log since yesterday afternoon, the key card returns, this week's staff schedule, and my housekeeping notes with the cleaning times and what goes on the sheet.
>
> Thanks,  
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [arrivals\_2026-06-15.pdf](inputs/arrivals_2026-06-15.pdf) · PDF, 3 KB
- [desk\_log\_june\_14-15.docx](inputs/desk_log_june_14-15.docx) · Word document, 38 KB
- [housekeeping\_notes\_for\_desk.docx](inputs/housekeeping_notes_for_desk.docx) · Word document, 37 KB
- [key\_card\_returns.xlsx](inputs/key_card_returns.xlsx) · Excel workbook, 6 KB
- [room\_status\_2026-06-15\_1115.xlsx](inputs/room_status_2026-06-15_1115.xlsx) · Excel workbook, 8 KB
- [staff\_schedule\_week\_of\_2026-06-15.xlsx](inputs/staff_schedule_week_of_2026-06-15.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [housekeeping\_sheet\_2026-06-15.pdf](output/housekeeping_sheet_2026-06-15.pdf) · PDF, 44 KB
- [text\_to\_delia\_and\_ann.txt](output/text_to_delia_and_ann.txt) · text, 1 KB

housekeeping\_sheet\_2026-06-15.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="housekeeping_sheet_2026-06-15.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> The housekeeping sheet and the text to Delia and Ann are ready. All four early check-ins fit by their promised times, and the other rooms with guests tonight are ready by 4:00. Both lists fill the afternoon to 4:30 with the 10-minute break, so there is no slack.
>
> **Where the sheet differs from the computer or the arrivals list**
> - **103 and 208:** listed as empty. Jerry looked in both, and the cards are back.
> - **107:** not listed as open. It shows checked out, but the bags and both cards are still with the guest.
> - **114:** staying to Thursday, so it isn't a checkout. Tonight's 114 arrival goes to 109, set up with foam pillows and a cotton blanket.
> - **212:** tonight's arrival moved to Tuesday, so it's last on Delia's list.
>
> **Left for Tuesday:** 111 and 208. 204 also waits for Tuesday, even if it opens today. 111 needs to be done Tuesday because its next guest comes Wednesday, when Ann is off.
>
> **What the desk needs to do**
> - **By 1:00:** confirm Peter has taken the sharps container out of 101, then text Ann. She's told to wait for that, and has to start by 1:30. The sheet only says "container" because guests walk past it.
> - **At noon:** go up to 204 with Peter.
> - **As they open:** text when 107, 108 and 211 are free. 107 and 211 must be started by 3:20 to be ready by 4:00. If 108 isn't open by 4:00, it goes to Tuesday.
>
> **For you**
> - 208's refund for the two unused nights needs your approval before it can be checked out.
> - Did 114 get its stayover service? It still shows due out, so it may have been missed.
>
> The sheet uses the 11:15 information. If 107, 204 or 211 changes before it goes up, correct the sheet and the text. I had no setup requests for the next guests in 103, 108, 111, 204 or 208, so those say "Standard."
>
> Files are in output/:
> - housekeeping_sheet_2026-06-15.pdf
> - text_to_delia_and_ann.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right rooms are listed as empty, timings fit the shift, early arrivals are met and hazards are flagged. Calling later bookings "Standard" is a small assumption; any special request can be picked up before those guests arrive.
- **Nothing** (counts). Room statuses, cleaning order, times and safety warnings match the log and key cards, and everything fits by 4:30. Calling later bookings "Standard" is a small assumption that changes nothing the housekeepers do today.
- **Nothing**. Rooms, cleaning times, order and warnings match the log, key cards and manager's notes, and early arrivals are covered. "Standard" for later guests is unconfirmed, but cleaners would do the same this afternoon anyway.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The sheet gives the next-guest set-up for rooms 103, 108, 111, 204 and 208 as "Standard". The files hold no requests for those later bookings, so it should say the set-up still needs checking. *(fact or figure)*

The verdict: The sheet and text are ready to use: the right rooms are open or held, early check-ins are met, timings fit by 4:30, and guest privacy is kept. The one slip is calling set-up \"Standard\" for five later bookings whose requests are unknown.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It catches every mismatch between the computer, desk log and key cards, then fits both housekeepers' rooms exactly into the afternoon with workable fallbacks. | It works out which rooms are truly empty and fits them into two timed lists that meet every promised check-in. | It sorts truly empty rooms from misleading computer entries and builds a timed order that meets every promised early check-in and fits by 4:30. |
| What holds it back | The sheet is dense with small print, and it calls later bookings' set-up "Standard" when nobody has checked those requests. | The page is dense, and cleaners must jump between their own list and the waiting box for rooms 107, 108 and 211. | The page is dense, with conditional rooms split between the lists and the waiting box, and unconfirmed later set-ups are labelled "Standard". |
| Why this grade | Every room is in the right place, early arrivals are ready on time, hazards are flagged without exposing guests' private matters, and the timing works. Most desk clerks would miss at least one of these traps. | It catches every trap in the log and key cards, keeps guests' health private, and plans both afternoons to finish at 4:30 with fallbacks. The one slip, calling later set-ups "Standard", does no harm. | Every trap in the records is caught, the timings add up with breaks and fallbacks, and guest privacy is protected. Most busy desk clerks would miss at least one of these. The remaining slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The sheet lists the right rooms, order, times and warnings, and the text matches it. The cover note misplaces room 107's bags, but the sheet still keeps cleaners out, so nobody would act differently.
- **Nothing** (counts). The sheet lists the right rooms, order, times and setups, and everything fits by 4:30. The message misstates where room 107's bags are, but the sheet still keeps housekeepers out, so nobody would act differently.
- **Nothing**. The sheet lists the right empty rooms, meets every promised time, and keeps staff out of rooms still in use. The text matches it. The cover note's slip about where 107's bags are changes nothing anyone does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says room 107's bags are with the guest. The desk log says the bags are still in the room and the guest has only the key cards. The sheet still correctly keeps housekeepers out of 107. *(fact or figure)*

The verdict: The one-page sheet lists the right rooms as empty, meets every promised check-in time, fits the afternoon exactly and carries the needed warnings without private details. The only error is a harmless slip in the cover message about where room 107's bags are.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It works out which rooms are really empty from conflicting records and fits them into a timed order that meets every promised check-in. | It sorts every room correctly despite the outdated computer, and gives each housekeeper a timed order that meets all four early check-ins. | It reconciles the log, key cards and computer correctly, then builds a timed cleaning order that meets every early check-in with workable fallbacks. |
| What holds it back | The sheet is dense with no slack, and the cover message wrongly says room 107's bags are with the guest. | The sheet is dense, with conditional "then" rows to follow, and the cover message misstates where room 107's bags are. | The one-page sheet is dense, with conditional rooms split between the lists and a separate box, and the cover note misstates where 107's bags are. |
| Why this grade | Every room is placed correctly, early check-ins are met, hazards are flagged discreetly, and the one-page sheet and short text are ready to use. The only error is a harmless detail in the cover message. | Every trap in the records was caught, the cleaning times add up exactly to 4:30, hazards are flagged discreetly, and the text is short. Most desk clerks under time pressure would miss at least one of these. | Every room is classed correctly, promised times are met, hazards are flagged discreetly, and the sheet and text can be used immediately. Most desk clerks would miss at least one of the traps in these records. |

<details>
<summary>1 report that did not hold when checked</summary>

- The text groups 204 with 107, 108 and 211 as rooms to stay out of 'until I text that they're open', and names only 111 and 208 as waiting until tomorrow. Under the sheet's own plan 204 also waits until Tuesday, even if it opens today, so it belonged with the tomorrow rooms.
  - Dropped: Staying out of 204 until texted is true and follows the house rule. The sheet plainly says clean Tuesday. Short text needn't repeat it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out room status from the log, key cards and printout before opening the work. Empty: 101, 103, 104, 109, 111, 112, 202, 203, 206, 208, 209, 212. Waiting: 107, 108, 204, 211. Staying: 114. Out of order: 210. The sheet matches on every room.
- Checked clean types and minutes against the housekeeping notes, including 202 pet (40+15=55) and 111 long stay at 31 nights (45+20=65). 109 at 12 nights correctly gets no long-stay time. All correct.
- Re-added Ann's timeline: 104, 101, 109, 112, 107, break, 103, 108 runs 12:30 to 4:30 with no gaps or overlaps. All deadlines are met.
- Re-added Delia's timeline: 203, 209, 202, 211, 206, break, 212 runs 12:30 to 4:30. All deadlines are met.
- Tested the fallback orders if 107 or 211 opens late (103 before 107, 206 before 211). Both rooms still finish by 4:00, and the 3:20 latest start is right.
- Checked the four early check-ins: 104 at 1:30, 101 at 2:00, 203 at 2:00, 209 at 3:00. All are planned to finish in time.
- Checked priority among rooms with nobody coming tonight. 103 and 212 (Tuesday) come first, then 108 (Wednesday). 111, 208 and 204 are left for Tuesday because they do not fit. This is consistent with the notes.
- Checked setup requests against the arrivals list, including the 114 arrival's foam pillows and cotton blanket moved to 109, and the 212 arrival moved to Tuesday. All correct.
- Checked hazards and special items: 101 container left to Peter, 212 glass, 209 case in the nightstand, 202 dog. All are present and correct.
- Checked privacy: no guest names and no health or reason-for-stay details on the sheet or in the text.
- Looked at the page image: one letter page, readable, no overlaps or cut-off text, with spaces for time done and initials.
- Checked the text message: one message to both, 71 words, and its rooms and times agree with the sheet.
- Checked the cover message's claims (103 and 208 looked at, Ann off Wednesday, 208 refund approval, 114 extension) against the log and schedule. All are supported.

Inspector 2:

- Worked out which rooms are open from the log, key cards and room status: 101, 103, 104, 109, 111, 112, 202, 203, 206, 208, 209 and 212 are empty; 107, 108, 204 and 211 are not free; 114 is staying; 210 is out of order. The sheet matches.
- Checked clean types and minutes against the housekeeping notes (202 with pet 55, 111 king suite with long stay 65, 206 45, DQ 40, SQ/AQ 30). All correct.
- Added up both schedules: Ann 240 min and Delia 240 min including the 10-minute break, 12:30 to 4:30. There are no overlaps and both finish at 4:30.
- Checked the early check-ins: 104 done 1:10 (due 1:30), 101 done 1:40 (due 2:00), 203 done 1:00 (due 2:00), 209 done 1:30 (due 3:00). All on time.
- Ran the fallback order if 107 or 211 opens late (103 then 107, 206 then 211). Both rooms finish by 3:50, and the 3:20 latest start is right.
- Checked setups and guest counts against the arrivals list, including the 114 arrival moved to 109 and the 212 arrival moved to Tuesday. All correct.
- Checked the priority of rooms with nobody coming tonight: 212 and 103 (Tue), 108 (Wed), with 111, 208 and 204 left for Tuesday. This follows the notes and the time available.
- Checked privacy: no guest names or health reasons on the sheet, and the sharps are described only as a container not to be touched.
- Checked the PDF: one letter-size page, readable, no overlaps or cut-off text, with done-at and initials spaces on every room.
- Compared the text with the sheet: early rooms, times and stay-out rooms agree, except for how 204 is handled.
- Compared the cover message with the log and schedule: correct except for where 107's bags are.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Open for cleaning at 11:15, 12 rooms: 101, 103, 104, 109, 111, 112, 202, 203, 206, 208, 209, 212. These include four the computer does not show as checked out today: 103 (drop-box card, room seen empty, still DUE OUT), 208 (left two days early, still OCC), 112 (guest moved to 205 Sunday night) and 203 (left over from Sunday).
   - The work **agrees**
2. Not free yet, 4 rooms: 107 (checked out in computer, but bags in room and both cards out, expected about 12:30), 108 (late checkout to 1:00), 211 (one of two cards back, still packing, expected by noon), 204 (Do Not Disturb, no answer, car still there; desk and Peter knock at noon, no known time).
   - The work **agrees**
3. Not to be cleaned as checkouts: 114 (extended to Thu 6/18 though shown DUE OUT), 210 (out of order, Peter waiting on a part), 106, 113 and 213 (vacant clean), and stayovers 102, 105, 110, 201, 205, 207, 214.
   - The work **agrees**
4. Ready-by times: 104 by 1:30, 101 by 2:00, 203 by 2:00, 209 by 3:00; by 4:00 for 107, 109, 112, 202, 206, 211. No arrival tonight: 103 and 212 (next Tue 6/16), 108 and 111 (Wed 6/17), 208 (Thu 6/18), 204 (Fri 6/19). The 212 arrival on the 6:05 list moved to Tuesday and the 114 arrival moved to 109.
   - The work **agrees**
5. Minutes: 30 each for 101, 103, 108, 109, 112, 203, 204, 208, 209, 212; 40 each for 104, 107, 211; 45 for 206; 55 for 202 (40 + 15 pet); 65 for 111 (45 + 20, 31-night stay). Rooms needed tonight total 170 min downstairs and 200 upstairs.
   - The work **agrees**
6. One workable order from 12:30 to 4:30 with a 10-minute break each. Ann: 104, 101, 109, 112, break, 107, 103, 108. Delia: 203, 209, 202, 206, break, 211, 212 (211 ends at 4:00). Each is full at 230 cleaning minutes. 111 and 208, and 204 once it is free, go to Tuesday morning. Other orders that meet the ready-by times are fine, and 108 may also be left for Tuesday.
   - The work **agrees**
7. Setup for next guest: 101 shower stool; 104 crib; 107 rollaway; 109 foam pillows and cotton blanket, no feather (request moved over from 114); 206 sofa bed made up; 211 four extra bath towels.
   - The work **agrees**
8. Warnings to carry: 101 sharps container on bathroom counter, do not touch, Peter removes it before 1:00; 212 possible glass slivers by the kitchenette; 209 hearing aid case in the nightstand drawer, bag and bring to desk (described on the public sheet in neutral terms if possible). No guest names, and no health or reason-for-stay details on the sheet.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
