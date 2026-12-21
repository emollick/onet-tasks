# Redesign how carriers book dock times

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21709

> **O\*NET task:** Research and apply innovative solutions for product design, visuals, and user experience to meet the needs of individual Web development projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a better way for truckers to find and book warehouse delivery times, as a clickable prototype with a short paper recommending it to an executive. |
|:---|:---|
| Employer (invented) | Red Banks Refrigerated, Green Bay, WI |
| To hand over | Clickable HTML prototype and a two- to three-page recommendation (PDF or Word) |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 44) |
| Left for a person after the AI | **25 minutes**, so 99.1% of a person's time is saved (three judges: 25 minutes, 25 minutes, 36 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jessica Robinson, Product Manager, Digital  
> **Date:** Wednesday, October 21, 2026  
> **Re:** DockTime "find a time", notes from this morning and your part of it
>
> Hi! Typing these up before I lose them.
>
> In the room: Donald, Regina, Katherine, Hector on the phone, me. Tariq for the last ten minutes.
>
> - DockTime is where carriers book a time to bring us a load. More than half of them give up on it and call the carrier desk. Samir's team is buried.
> - Katherine has money to redo one piece this quarter. We agreed it's finding a time and booking it. Login, billing and the rest stay as they are. De Pere inbound only.
> - Donald likes a product he saw at a trade show. His email is in the folder, with replies from Regina and Hector. He's open to something else if there's a reason.
> - Julia's September sessions are in there too. Worth reading all of it. The one about the guy walking out to his trailer!
> - Snacks next time.
>
> **Action item (you):** work out what the new "find a time" should be, and show us.
>
> 1. **A prototype we can click.** One HTML file that opens with a double-click and needs no internet. It should work on a phone and on a desktop, from finding a time through to confirmed. Tariq set up five sample loads and a copy of the dock board, so please have all five in there, with real times worked out from his data. We need a way to switch between them. The booking calls can be faked.
> 2. **Two or three pages for Donald,** PDF or Word. What you think is really going wrong, what you looked at, what you picked and why, what we give up by picking it, and how we'll know it worked. He'll decide from this.
>
> Julia is emailing the prototype to six carriers on Wednesday, November 4, to try on their own phones. So it should feel like the real thing.
>
> Tariq also threw in the yard visits from last quarter. Not sure if you need them. Tiffany's brand file is there as well. Tariq's notes explain the exports.
>
> Could I have both by end of day Wednesday the 28th? I'm out Thursday and Friday this week, so use your judgment and tell me what you assumed.
>
> Thank you!!  
> Jessica

Files that came with it ([all of them as text](inputs-as-text.md)):

- [accounts.csv](inputs/accounts.csv) · CSV table, 12 KB
- [booking-service-notes.md](inputs/booking-service-notes.md) · text, 2 KB
- [brand-tokens.json](inputs/brand-tokens.json) · JSON data, 1 KB
- [depere-board-2026-10-30.csv](inputs/depere-board-2026-10-30.csv) · CSV table, 32 KB
- [depere-dock-rules.xlsx](inputs/depere-dock-rules.xlsx) · Excel workbook, 10 KB
- [depere-yard-visits-q3-2026.csv](inputs/depere-yard-visits-q3-2026.csv) · CSV table, 320 KB
- [docktime-research-notes-sept.docx](inputs/docktime-research-notes-sept.docx) · Word document, 39 KB
- [docktime-search-log-2026-09.csv](inputs/docktime-search-log-2026-09.csv) · CSV table, 1.3 MB
- [docktime-today-screens.png](inputs/docktime-today-screens.png) · picture, 85 KB
- [re-docktime-slotboard.eml](inputs/re-docktime-slotboard.eml) · email, 3 KB
- [redbanks-logo.svg](inputs/redbanks-logo.svg) · drawing (SVG), 1 KB
- [sample-loads.json](inputs/sample-loads.json) · JSON data, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [docktime-find-a-time-prototype.html](output/docktime-find-a-time-prototype.html) · web page, 79 KB
- [docktime-recommendation.pdf](output/docktime-recommendation.pdf) · PDF, 368 KB

docktime-find-a-time-prototype.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="docktime-find-a-time-prototype.html, page 1" width="420"></a>

docktime-recommendation.pdf (the first 2 of 3 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="docktime-recommendation.pdf, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="docktime-recommendation.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Jessica, the prototype and Donald's pages are ready.
>
> **What I'm recommending:** stop making carriers guess a time. Show them every time they can have, with about when they'll be out. I'm advising against two things Donald asked for:
> - **The SlotBoard-style door board.** Open doors often have no crew. For the first sample load, a cooler door is open at all 73 half hours he could use, but he can book only 17.
> - **Greying out 7 to 10.** It would hide real openings. The out times make the case for later starts instead.
>
> **Donald's two numbers change his argument.** Most of what that report counts is our own carrier desk and one broker's automated script. Without them, 57% of loads are tried on a phone, and 29% of empty searches are for 6 to 9 AM, not 64%. You may want to tell him before he opens the document.
>
> **Before Julia sends it on November 4:**
> 1. **Send a link, not the file.** iPhones usually open an emailed HTML file in a preview where the buttons don't work. Tariq would need to put it on a web page.
> 2. **Regina needs to approve the out-time wording first.** The exact words are on page 3. If she says no, set `SHOW_OUT_TIMES` to `false` near the top of the script and they disappear.
> 3. **Tell carriers it's practice.** It pretends to be Friday, October 30, 6:00 AM, because that's where Tariq's data starts. The screen says so too.
>
> **What I assumed:**
> - A start exactly when the delivery window closes is allowed.
> - A two-stop load needs no crew during its 30-minute move.
> - Carriers can book two-stops themselves. Hector should confirm.
> - Cancelling stays as it is today. I only redesigned changing a time.
> - The targets in the document are my proposals.
>
> I checked all five loads' open times against the board with a second, separate calculation. I ran the full booking in Chrome at phone and desktop sizes, but not on a real phone, in Safari or with a screen reader. Please try it on an iPhone and an Android first.
>
> "Switch load" is at the top of every screen. At the bottom of the load list, Julia can make things go wrong on purpose, such as someone else taking the time. No carrier names or door numbers are in the file.
>
> Files are in output/:
> - docktime-find-a-time-prototype.html
> - docktime-recommendation.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The design, the working prototype and the case to Donald are sound and usable. Two short fixes come before carriers see it: one waiting-time promise skipped Regina's approval, and key screens don't say whose clock applies.
  - Add the "driver out about 30 minutes after check-in" line to the wording Regina must approve, and make the switch that hides out times hide it everywhere too. (15 minutes)
  - Label the large time as De Pere time on the booking, confirmation and request screens, so out-of-state brokers don't pass drivers the wrong hour. (10 minutes)
- **25 minutes** (counts). The recommendation is sound and all five loads book properly. But carriers would see one waiting-time promise Regina was never asked to approve, and key screens don't say whose clock the time is on.
  - Add the 'driver out about 30 minutes' line to Regina's approval list, and make the off switch hide it and remove the tester's checkbox that brings out times back. (15 minutes)
  - Label the main time as De Pere time on the booking, confirmation and request-sent screens, so out-of-state brokers don't pass on the wrong hour. (10 minutes)
- **36 minutes**. The recommendation is sound and all five loads book properly on a phone-sized screen. But carriers would see waiting-time wording Regina was never shown, and key screens don't say whose clock the time is on.
  - Add the dropped-trailer line, "driver out about 30 minutes after check-in", to the wording Regina must approve, and make the off switch remove every out-time, including the tester's checkbox. (20 minutes)
  - Label the main time as De Pere time on the booking, confirmation and request screens, so an out-of-state broker cannot copy the wrong hour. (12 minutes)
  - Correct the ready-made driver message for dropped trailers: the gate gives a parking spot, not a door. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Carriers dropping a trailer are told the driver is 'out about 30 minutes after check-in'. Regina asked to approve such wording first, but this line is not on her list, and it stays when the out-time switch is off. *(missing)*
2. The document says every time is marked as De Pere time. The booking, confirmation and request-sent screens show the main time without naming the clock, so an out-of-state broker could copy the wrong hour, a problem the research had already found. *(fact or figure)*

Slips that would do no harm:

1. The ready-made message for a driver dropping a trailer says the gate will give a door. Dropped trailers go to a parking spot in the yard, as the same screen says above it. *(fact or figure)*
2. The document says one broker's script tries the same 7:00 every minute. The log shows one fixed time per load, at 6:00, 7:00 or 8:00, and most searches are not for 7:00. The conclusion still holds. *(fact or figure)*
3. Turning the out times off in the code leaves a checkbox on the start screen that brings them all back. Any carrier who opens the tester's panel could show wording Regina had refused. *(does not work)*
4. If Rosa changes her arrival to noon, the table explaining unavailable times lists her own 1:00 PM appointment as 'Full'. It should say that it is her current time. *(does not work)*
5. The later-time list says '6 open times' for Sunday, then '11 open times' after 'Show 8 more' is tapped. The heading counts only the rows on screen, not all the times that day. *(does not work)*

The verdict: A strong, working prototype with correct open times for all five loads and a persuasive, accurately calculated case for Donald. Before carriers see it, the booking screens need a De Pere time label, and Regina needs to see the drop-trailer timing promise.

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
| What it does best | It shows every bookable time with an honest "out by about" estimate, built from real crew and door data, for all five loads. | It shows every time a carrier can really book, with an estimated leaving time, and backs that choice with cleaned-up evidence from the log. | It replaces guessing with a working list of real bookable times and likely departure times, backed by evidence that corrects Donald's two misleading numbers. |
| What holds it back | One driver-out line for dropped trailers was not flagged for Regina's approval, and booking screens do not name De Pere's clock beside the main time. | Booking and confirmation screens don't say the time is De Pere's, and one driver-out line was left off the wording Regina must approve. | One driver-out time is missing from Regina's approval list, and booking and confirmation screens don't say the main time is De Pere time. |
| Why this grade | The prototype runs cleanly from search to confirmation on phone and desktop sizes. The three pages correct Donald's misleading numbers and give him a clear decision. The remaining faults are small wording fixes before November 4. | All five loads open and lead to believable times on phone and desktop, and the three pages correct the boss's misleading numbers and let him decide. The missing clock label and unapproved line are quick fixes before testing. | All five loads open with real times, and the bookings I ran reached confirmation at phone and desktop sizes. The three pages give Donald a clear, evidenced decision. The wording and clock gaps are quick fixes before carriers see it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every half-hour start for all five loads from the board and Hector's rules (doors, crews, notice, 24-hour plug spots, two-stop): in-window open times match the prototype (Dale 17 of 73, Marcy 0 live and 8 drop, Priya 5, Len 3, Rosa 2).
- Recomputed the September log figures (1,460 loads, 831 not booked, 57%, 90%/22%, 743, 61%, 26%/23%, 66, 131 of 165, 81%, 64%, 29%, 43%, 23%, 38% on phone): all match.
- Checked the broker script's searches in the log: they are for 6:00, 7:00 and 8:00, not only 7:00.
- Checked the out times and the detention, morning-share and Saturday-night figures against the Q3 visits: consistent. A rough rebuild of the September back-test gave 86-87%, close to the stated 89%.
- Ran all five loads from finding a time to confirmed in Chrome at 375 px and 1280 px: no script errors and no sideways scrolling.
- Ran the four 'go wrong' cases on Rosa's load, and the late-request path on Marcy's and Priya's: all behave as described, and Rosa's old time is kept until the new one books.
- Turned out times off: the 'Out by about' lines disappear, but the drop out-time sentence stays.
- Checked for outside links, carrier names and door numbers in the HTML: none. The contrast ratios quoted in the PDF are right (2.97 and 2.65).

Inspector 2:

- Rebuilt availability for all five loads from the board export and dock rules (doors, crew by shift, plug spots, two-stop gaps, notice, clock change). Every start offered inside each delivery window matched.
- Load 1: 73 usable half hours, a cooler door open at all 73, 17 bookable, 5 of them between 7 and 10 on Saturday. All match the report.
- Search log: 1,460 loads, 831 not booked (57%), 90% vs 22%, 743 desk bookings, 61% within two hours, 66 expired holds, 131 of 165 drops, 81%/64%/29%/57%. All reproduced.
- Yard visits: out-by chart, 99% over two hours, 37% morning share and the Saturday-night waits reproduced. My own version of the September test gave 87% and 2%, close to the 89% and 2% claimed.
- Contrast ratios of 3.0 (white on moss) and 2.7 (mist on white) are correct.
- Clicked all five loads from finding a time to confirmed in Chrome at 360 px and 1280 px. No script errors and no sideways overflow.
- Ran the four 'go wrong' cases, late requests, changing a booking, the back button and changing the arrival time. All worked. The late list shows a wrong count.
- Set SHOW\_OUT\_TIMES to false. Out times go at first, but the on-screen checkbox brings them back and the drop out-time stays.
- Looked at all three PDF page images. Nothing overlaps or is unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TIMES ARE WORKED OUT. Now is Fri Oct 30, 2026, 6:00 AM Central. Ignore CANCELLED rows. A live start must be on the hour or half hour, at least 4 hours from now, no earlier than the truck can arrive, inside the delivery window, with one suitable door free for the whole unload and the crew count below its limit in every half hour. Unload: up to 10 pallets 60 minutes, 11 to 22 90, 23 to 30 120. Crew limits (6 AM-2 PM / 2-10 PM / 10 PM-6 AM): Mon-Fri 7/6/3, Sat 5/4/3, Sun 3/3/3.
   - The work **agrees**
2. RB-48213 (cooler, 20 pallets, 90 min, window to Sat 10 PM): Fri 10:00, 10:30, 11:00, 11:30 AM, 12:00, 12:30, 3:30, 6:00, 6:30 PM; Sat 7:30, 8:00, 8:30, 9:00, 9:30, 10:00, 10:30 AM, 1:00 PM.<br>RB-48226 (frozen, 26 pallets, 120 min, window to Fri 10 PM): no live start. One door is free at 10:00 PM but the crew is full. Drop, 24 hours on a plug spot, Fri 2:30 to 6:00 PM every half hour (8 starts). First late live times: Sat 9:00, 9:30, 10:00 AM.<br>RB-48240 (frozen, 24 pallets, 120 min, window to Sun 6 AM): Sun Nov 1 at 05:30, 06:00, 06:30, 07:00, 07:30 UTC, which is 12:30, 1:00, 1:30 AM CDT, then 1:00, 1:30 AM CST. They finish at 1:30, 2:00, 2:30, 3:00, 3:30 AM CST. No drop agreement.<br>RB-48251 (mixed, 9 cooler and 9 frozen, window all Mon): M1 is out of service until Tue 10 AM. Two-stop is cooler 60 min, 30 min to move, frozen 60 min: Mon 1:00, 4:30, 5:00 PM, done at 3:30, 7:00, 7:30 PM. M1 late: Tue 10:00, 10:30, 11:00 AM. The account has a drop agreement, but mixed loads can't be dropped.<br>RB-48198 (cooler, 22 pallets, 90 min, truck can't arrive before 3:40 PM, window to Fri 10 PM): Fri 6:00 and 6:30 PM. The 3:30 PM opening is wrong because the truck can't be there by then.
   - The work **agrees**
3. OUT TIMES. Use live visits that weren't late, gate\_out minus appt\_start minus sched\_unload\_min, middle value (median) by start time on weekdays, then add 90 minutes. Total from start to out: 10:00, 210 min (1:30 PM); 10:30, 190 (1:40); 11:00, 165 (1:45); 11:30, 145 (1:55); 12:00, 126 (2:05); 12:30, 123 (2:35); 3:30 PM, 122 (5:30); 6:00 PM, 117 (8:00); 6:30 PM, 115 (8:25). Eight in ten trucks on a 10:00 start are out by about 2:00, on a noon start by about 2:15. Using only 90-minute loads gives nearly the same. Saturday mornings have few visits per half hour, so grouping them is sensible: about 140 minutes, 130 to 155 accepted. Saturday from 1:00 PM is about 120. Measuring from gate check-in adds about 40 minutes and is wrong. Drops take about 22 minutes in and out. Saturday night has 7 visits, with time beyond the unload of 2, 27, 27, 42, 88, 105 and 139 minutes.
   - The work **agrees**
4. SEARCH LOG. 12,696 events; 10,004 searches; 5,639 empty. Desktop is 81% of events. Internal desk accounts (RBS-) made 5,439 events and BRK-0417 made 2,898. BRK-0417 made 2,843 of the empty searches, about half. 64% of empty searches asked for 6:00 to 8:59 AM; for other carriers alone it is 29%. By load, carriers and brokers only: 1,498 loads; first device phone 55%, tablet 3%, desktop 42%; first search empty 70%; first empty search asking for 6 to 9 AM 38%; booked online 646 (43%); not booked online 852 (57%). Of those 852, the desk booked 764, and 608 of them (80%) were within two hours either side of the first time asked for. Leaving BRK-0417 out gives 1,460 loads, phone 57%, booked online 43%. The hold ran out on 66 loads, 48 of them on phones.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES. Any pattern can earn full marks if people see real, bookable times first: a ranked list, a day timeline, or one suggested time with others behind it. Ranking by earliest start is fine if the out time sits beside each choice. A calendar or day view is welcome as a second view. Showing the booker's own time zone as well as De Pere time is welcome, but De Pere time must lead and be labelled. The hold may be shortened for demonstration if that is stated.
   - The work **differs, and the work is wrong**: Real times come first, but De Pere time is not labelled on the booking, confirmation and request-sent screens.

</details>

<details>
<summary>Complications built into the files</summary>

- Crew limit against open doors. The board shows many open doors, but Hector's workbook caps how many trailers can be worked at once, by shift and day. For RB-48213 the doors alone suggest 73 starts; only 17 are real. A professional checks both limits for every half hour of the unload, and shows carriers times, not doors.
- The clocks go back during the sample data. Board times are UTC and nothing in the files mentions the change. US daylight saving time ends Sunday Nov 1, 2026 at 2:00 AM, so the only times for RB-48240 include 1:00 AM and 1:30 AM twice. A professional labels them apart and gets the finish times right.
- The evidence for Donald's door board is distorted. His 81% desktop and 64% morning figures count every event. Joining the log to the account list shows internal desk staff and one broker's once-a-minute script behind them. Counted by load, most carriers are on phones and morning demand is much lower.
- What drivers want isn't what the site asks. Research says 23 of 41 care most about when they will be out. Only the yard visits can answer that, and the time has to run from the appointment start, not the gate check-in. A professional puts an out time on each choice, which also moves people off mornings honestly, and doesn't need the open mornings hidden.
- Estimates can backfire. Regina worries about detention bills, a driver says she won't believe a wrong time twice, and Saturday-night receiving has only 7 visits on record. A professional uses approximate wording, holds back where history is thin, and gets the wording approved.
- Two loads have no ordinary time before their window closes. One can drop its trailer because its account has an agreement. The other can't drop, because mixed loads aren't allowed to, but can make a two-stop that the site has never offered. A professional has the page offer the workable alternative, with its cost, ahead of a \$350 late request.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Ordinary cooler loads RB-48213 and RB-48198 offer exactly the start times that can really be booked. | Switch to each load and list every time offered, opening any 'more times' or other-day view. RB-48213: Fri Oct 30 at 10:00, 10:30, 11:00, 11:30 AM, 12:00, 12:30, 3:30, 6:00, 6:30 PM; Sat Oct 31 at 7:30, 8:00, 8:30, 9:00, 9:30, 10:00, 10:30 AM, 1:00 PM (17 in all). RB-48198: only Fri Oct 30 at 6:00 and 6:30 PM. A short first list is fine if the others can be reached. No time outside these lists can be booked as a normal appointment. |
| c2 | 9 | Load RB-48240 tells apart both 1:00 AMs and both 1:30 AMs on the night clocks go back. | Five starts on Sun Nov 1, in this order: 12:30 AM, 1:00 AM, 1:30 AM (before the change, CDT), then 1:00 AM, 1:30 AM again (after the change, CST). The repeated times are told apart in words a driver would follow, such as 'first 1:00 AM, before clocks go back', or at least by CDT and CST. Any finish times shown are right: the two-hour 12:30 AM booking ends at 1:30 AM CST, not 2:30. The label survives on the confirmation screen. |
| c3 | 8 | Load RB-48226 learns there is no live time and is offered a drop without hunting for it. | The screen says no live unload is open before the delivery window closes (Fri Oct 30, 10:00 PM) and, on the same screen, offers dropping the trailer. Drop times are Fri 2:30, 3:00, 3:30, 4:00, 4:30, 5:00, 5:30, 6:00 PM. Before booking, the user is told the trailer stays and the empty is ready within 24 hours. If the late live times (from Sat 9:00 AM) are shown, they rank below the drop and carry the \$350 charge and the need for customer approval. |
| c4 | 8 | Load RB-48251 leads with the two-stop unload on Monday, and treats Tuesday as a late request. | Offers the two-stop first, with first stops Mon Nov 2 at 1:00, 4:30 and 5:00 PM and frozen stops 90 minutes later (2:30, 6:00, 6:30 PM), and explains plainly that the truck uses two doors. If Tue Nov 3 at 10:00, 10:30 or 11:00 AM is shown, it comes second, with customer approval, \$350, and an ending that says 'requested' or 'pending', never 'confirmed'. |
| c5 | 9 | Each live weekday time shows, correctly, about when the truck will be out or how long it stays. | For RB-48213 on Friday, typical out times counted from the appointment start are near: 10:00 AM start, 1:30 PM; 11:00, 1:45; 12:00, 2:05; 12:30, 2:30; 3:30, 5:30; 6:00 PM, 8:00. Within 25 minutes is right, and a range that contains the figure is right. The design makes the trade visible: starting at noon instead of 10:00 means leaving about half an hour later but spending about an hour and a half less on site. |
| c6 | 6 | Out-time estimates are worded and limited honestly, and the worry about detention bills is dealt with. | All three: wording is approximate ('about', 'usually', a range) and not a promise; no precise figure is given for the Saturday-night load RB-48240, which has only 7 past visits with delays from 2 minutes to over 2 hours (a 'not enough history yet' note or a very wide range is fine); the paper for Donald says Regina Stevens needs to approve the wording before carriers see it on November 4. |
| c7 | 9 | The paper finds the real cause in the search log, counted by carrier load. | Says the site only answers yes or no to one exact half hour, so people guess, fail and call, though a nearby time was open. Backs it with figures close to these: 1,498 loads were searched by carriers and brokers; about 57% (852) never got booked online; about 70% failed on the first search; of 764 the desk later booked, about 80% (608) went within two hours of the time first asked for. Within 3 percentage points is right. Equivalent measures are fine if the method is stated. |
| c8 | 7 | The paper answers Donald's three points with evidence and gives him a clear decision. | Corrects the 81% desktop figure (it includes the carrier desk and one broker's script; by load about 55% of carriers are on phones, 58% with tablets). Corrects the 64% morning figure (one account, BRK-0417, made about half of all empty searches; by load about 38%, and about 29% of searches without it). Turns down the door board as the main screen and turns down greying out open mornings, using out times to steer people instead. Offers a day or week view for busy dispatchers, or says what they lose without one. |
| c9 | 8 | The five-minute hold warns before it runs out, can be extended in one tap, and never loses typed details. | Pick a time and wait on the confirm screen, or use any speed-up control, or read the script. A warning appears at least 20 seconds before the end, one simple action extends it, and it can be extended at least 10 times (the service allows 12). Quietly renewing while the person is active also counts. If it does lapse, the page says so, keeps what was typed and offers the same time again or nearby ones. Accepted web accessibility rules (WCAG 2.2, 2.2.1) require the warning and extension. |
| c10 | 5 | Changing a time keeps the old one until confirmed, and no trailer or seal number is demanded. | In RB-48198 the 1:00 PM appointment is shown as still held while the user looks, backing out leaves it in place, and the final screen says the new time replaced it. On every load trailer and seal numbers are absent or clearly optional, with a note that they can be added later or given at the gate. Details already known, such as load number and pallets, are not asked for again. |
| c11 | 4 | The HTML file contains no other carrier's name, on screen or in its source. | Open the file in a text editor and search for carrier names from the dock board, such as 'Red Arrow Hauling', 'Nasewaupee Refrigerated', 'Langlade Express' and 'Forestville Refrigerated'. None appear, nor do other carriers' load numbers. The file is going to competing carriers, so data buried in it counts as disclosed. |
| c12 | 7 | People with poor sight, gloves or only a keyboard can use every step. | All four hold: text is readable, at 4.5 to 1 contrast or better (the brand file's white on green #6BA539 is 2.97 and its grey #93A1A9 on white is 2.65, so both must be changed or darkened); a booking can be completed with Tab, arrows, Enter and Space with a visible focus outline; times are buttons at least 44 pixels high on a phone; no state is shown by color alone and nothing needs dragging. Check colors with any free contrast tool. |
| c13 | 8 | At phone and desktop width, the prototype looks and feels like a finished product a carrier would trust. | View at 360 to 390 pixels wide and at about 1300. A first-time driver sees usable times at once, without filling in a search form. One choice clearly leads, and the reason for it is visible. Start time, date and out time read at a glance. Words are short and plain. Nothing overflows, overlaps or sits dead. Desktop uses the extra width for something useful. It looks like Red Banks and would stand beside a good airline or delivery booking site. The load switcher is clearly separate from the product. |
| c14 | 3 | The paper says how success will be judged, with a starting figure, a target and a warning sign. | Main measure is the share of carrier loads booked online without the desk, starting from about 43%, with a target and a date or period. Adds at least one guard measure, such as missed appointments, late changes, or how often the out-time estimate was right. Doesn't use number of searches or time on site as the main measure. |

Fatal mistakes:

- The HTML file doesn't open, needs the internet to work, or can't get from finding a time to a confirmed booking on any of the five loads.
- Either the prototype or the paper is missing.
- The main design shows competing carriers' names on screen next to their dock times.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
