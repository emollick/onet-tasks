# Build a playable hospital card game prototype

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › demanding assignment for O\*NET task 16211

> **O\*NET task:** Create gameplay prototypes for presentation to creative and technical staff and management.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a paper card game about hospital crowding into a playable tablet prototype, with a one-page run sheet for presenting it to leadership. |
|:---|:---|
| Employer (invented) | Potomac Crossing Health, Learning Games Studio, Washington, DC |
| To hand over | Single-file HTML game prototype, one-page Word run sheet and short cover note |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 40) |
| Left for a person after the AI | **23 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 18 minutes, 23 minutes, 23 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Scott Bailey, Design Director, Learning Games Studio  
> **To:** You  
> **Date:** Monday, November 9, 2026  
> **Subject:** Full Board, playable version for the 19th
>
> Hey,
>
> Full Board got a slot at the Innovation Review on Thursday the 19th. So we need to turn the card game into something people can pick up and play on a screen. That's you, if you're up for it.
>
> It goes in front of everybody at once: Martha and her artists, Zach's engineers, Anna and the nursing directors, and Douglas, who has the money. We're asking for the go-ahead to build the real thing and pilot it.
>
> Two things from you:
>
> 1. **The prototype.** One HTML file that Edward can drop on the tablets. I want the whole Friday shift in there, start to finish, and it has to play the same as the paper one. Half of Joyce's nurses will be asking their bosses about it.
> 2. **A run sheet for me.** One page, Word. I'm the one standing up, so I need to know what to say, what to tap, what to watch for while people play, and what to ask them after. Douglas will want to know what we've learned and what we haven't. I'll have it in my hand, so keep it short enough to glance at.
>
> Everything's in the folder: the paper rules, the card data, Joyce's playtest log and notes, the concept sheet, a picture of the board, what people said they want to see, and the room details. If two people want opposite things, make the call and tell me what you picked.
>
> I'm planning to open with Table 4's score, since it was the best of the day. Work that into the run sheet.
>
> Please keep it the real Friday. The nurses loved that it felt like a night they'd worked.
>
> It doesn't need to be final art. It does need to feel like a game and not like a form.
>
> Edward loads the tablets Tuesday afternoon, so I need both files by noon on Tuesday the 17th. When you send them, drop me a few lines on anything I should know.
>
> Thanks, this'll be fun.
>
> Scott

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_friday\_shift\_data.eml](inputs/RE_friday_shift_data.eml) · email, 1 KB
- [friday\_shift\_card\_data.xlsx](inputs/friday_shift_card_data.xlsx) · Excel workbook, 11 KB
- [full\_board\_concept\_one\_pager.pdf](inputs/full_board_concept_one_pager.pdf) · PDF, 3 KB
- [full\_board\_paper\_rules\_v4.docx](inputs/full_board_paper_rules_v4.docx) · Word document, 38 KB
- [innovation\_review\_run\_of\_show.pdf](inputs/innovation_review_run_of_show.pdf) · PDF, 3 KB
- [paper\_board\_table3\_hour5.png](inputs/paper_board_table3_hour5.png) · picture, 304 KB
- [playtest\_log\_2026-11-04.xlsx](inputs/playtest_log_2026-11-04.xlsx) · Excel workbook, 15 KB
- [playtest\_notes\_jhuang.docx](inputs/playtest_notes_jhuang.docx) · Word document, 37 KB
- [prototype\_wishlist\_thread.eml](inputs/prototype_wishlist_thread.eml) · email, 2 KB
- [tablets\_and\_room\_egray.txt](inputs/tablets_and_room_egray.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [full\_board\_prototype.html](output/full_board_prototype.html) · web page, 90 KB
- [full\_board\_run\_sheet.docx](output/full_board_run_sheet.docx) · Word document, 38 KB

full\_board\_prototype.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="full_board_prototype.html, page 1" width="420"></a>

full\_board\_run\_sheet.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="full_board_run_sheet.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Scott, the game and your run sheet are ready. The full Friday is in there, all 12 hours. I replayed every move from Tables 3 and 4 by tapping through it, and all 24 hour-end scores match Joyce's log.
>
> **I didn't open with Table 4's score.** Their 47 came from going on divert 10 hours out of 12. That turned away 15 ambulances, including all six ESI 2s. In front of Anna, that says the way to win is to close the door. You open with Table 1's "This is every Friday" instead. Table 4 comes in at 1:51, as the first thing we'd fix. I left the divert rule as it is on paper.
>
> **Please sort out before Tuesday:**
> - **Patient privacy:** Tunde's spreadsheet isn't de-identified. It has visit and record numbers, ZIP codes, exact times, ages over 89 and notes that point to real people. The game uses only what's on the paper cards, with one complaint shortened because it could identify someone. Have Privacy clear the game before it goes on the review site, and keep the spreadsheet off both the site and the tablets.
> - **Tablet check:** I tested in Chrome at the tablets' screen size, not on a real tablet in Edge. Ask Edward to play two hours on one.
> - **Douglas's question:** I found no breakdown of the \$385,000 and no name for the second campus. He'll likely ask about both.
>
> **Calls I made:**
> - **Start at 4 PM in the room:** Paper teams spent about 10 minutes just deciding their moves, and each wave gets 4½. So waves take over Table 3's real board at hour 6. The full shift is the other button.
> - **Same Friday for everyone:** Martha wanted a different night for each group, and Zach wanted the same result every time. I went with Zach, because it matches the paper game and scores can be compared.
> - **Written answers:** People write down what the game is about instead of saying it, so later waves don't hear the answer.
>
> **For Joyce:** the v4 rules don't quite match how it was played. An emptied bed gets cleaned the hour after, and a new boarder costs nothing in their first hour. I followed the play.
>
> **For Zach:** his numbers panel, move list and paper check are under Menu.
>
> Files are in output/:
> - full_board_prototype.html
> - full_board_run_sheet.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The whole shift plays properly, the scores I checked match the paper game, and the one-page run sheet fits the time slot. The remaining faults are small drawing, text-fit and wording slips that won't spoil the session.
- **Nothing** (the middle answer). The whole Friday plays correctly and matches the recorded paper games. The run sheet fits one page and its demonstration works. The remaining slips are small drawing and wording details that wouldn't change the session or the decision.
- **Nothing**. The whole Friday plays start to finish and reproduces the paper scores. The run sheet fits one page and wisely moves Table 4. The remaining faults are small drawing and wording slips, acceptable in a prototype.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **18 minutes**
  - Reword the 1:51 line on the run sheet to say one unprompted table clearly found the upstairs link and Table 5 is uncertain, then check it still fits one page. (6 minutes)
  - Make the work squares slightly smaller on the normal waiting room card so all four fit, then check that patient's card on screen at tablet size. (12 minutes)
- **23 minutes** (counts)
  - Reword the 1:51 line in the run sheet to say one table clearly found the upstairs link and Table 5 is uncertain, then check it still fits one page. (8 minutes)
  - Shrink or re-space the work squares on the normal waiting room card so all four fit, then check that patient's card on screen at tablet size. (15 minutes)
- **23 minutes**
  - Check Joyce's notes, then reword the 1:51 line to say one unhinted table clearly found the upstairs link and Table 5 is uncertain, keeping the sheet to one page. (8 minutes)
  - Shrink or tighten the work squares on the normal waiting room card so all four fit, then play to hour 8 and check this and other cards at tablet size. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Scott is told to say that of four tables given no hint, only Table 3 found the upstairs link. Table 5 was openly debating the same trade-off and its result is unclear. He should say one table clearly found it and Table 5 is uncertain. *(fact or figure)*
2. The sickest patient in the game needs four squares of work, but the normal waiting room card shows only three because the fourth is cut off at the edge. Players would underestimate the work. All four should show. *(layout or craft)*

Slips that would do no harm:

1. The patient labelled 'Unresponsive, breathing' is drawn sitting upright with eyes open, both in the waiting room and in the treatment bay. Nursing leaders will notice. The figure should be lying down with eyes closed. *(layout or craft)*
2. Scott's teaching line says 'Every tap costs nurses.' Turning ambulances away (Divert) costs no nurses, only one point, as the game's own screen shows. The line should make that exception. *(fact or figure)*
3. When more than eight people are waiting, the card reading 'Stroke symptoms, resolved' loses the word 'resolved', so it reads as an active stroke. The full complaint should fit. *(layout or craft)*

The verdict: The game is complete, attractive and matches both recorded paper games hour by hour, and the one-page run sheet is practical. It overstates one playtest finding, hides part of the sickest patient's workload, and has a few small wording and drawing slips.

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
| What it does best | A complete, good-looking touch game whose rules reproduce both recorded paper games hour by hour, with a one-page run sheet timed to the room. | The full Friday shift plays like the paper game, looks like a real game, and fits the tablets and the six-minute waves. | A complete, attractive, playable Friday shift that reproduces both recorded paper games hour by hour and fits the room's tablets and time slots. |
| What holds it back | Scott is told only one unhinted table found the upstairs link, though Table 5 is unclear, and the sickest patient's card hides a work square. | Scott is scripted to say only Table 3 found the upstairs link, and the sickest patient's card can hide one work square. | The sickest patient's card cuts off its fourth work square, and Scott's script is too certain that only Table 3 found the upstairs link. |
| Why this grade | The whole Friday plays correctly and looks like a real game. It also caught the misleading top score, the patient-privacy problem and the short play slots. The confirmed errors are quick fixes that don't stop its use. | The game runs start to finish, looks inviting and follows the paper rules. The one-page script steers Scott away from a damaging opening, and the message flags a privacy problem. The confirmed errors are small, quick fixes. | The game works, looks like a game and matches the paper scores. It catches the misleading winning score and the patient privacy problem. The run sheet is usable in hand. The confirmed faults are small, quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 33 arrivals, 4 setup cards and 12 beds in the HTML with the card data: all match except F21, shortened to 'Fall, head injury'. The message discloses that change without naming the card.
- Replayed the Table 3 and Table 4 moves from Joyce's log through the rules code: all 24 hour-ends match on nurses, waiting, bays, boarders, clean, dirty, left and score. Finals are -10 and 47.
- Tapped Tables 3 and 4 through the real screen in Chrome with touch at 1280x853, 150%: same scores every hour, no console errors.
- Started at 4 PM and played Table 3's remaining moves: opens on the board in the picture (score 16, 5 nurses, 4 boarders) and ends on -10.
- Tested the numbers panel, paper check, move list, reload mid-game and Next group: all work. No network calls, downloads or pop-ups in the file.
- Checked the run sheet's 1:25 demo taps: 7 nurses used, score 9, as stated.
- Checked the run sheet facts: -84, the quotes, 10 divert hours, 15 ambulances turned away including all six ESI 2 arrivals, \$385,000, and the wave times. All correct.
- Tested 'extra nurses don't help unless beds open upstairs' by searching for best scores. With no discharges and no divert, 10 nurses did no better than 7; with discharges they did much better. The claim holds.
- Checked the message's figures: about 10 minutes average deciding time is right, and the privacy warning matches what is in the spreadsheet.
- Searched the HTML for ages, visit numbers, record numbers, ZIP codes and triage notes: none present.
- Looked at the run sheet page image: one page, readable, nothing overlapping.

Inspector 2:

- Compared all 33 arrival cards, 4 ED setup cards and 12 beds in the file with the card data workbook: hours, ESI, cubes, Home/Admit and go-home hours match. Only F21's complaint is shortened, and the message says so.
- Ran the rules code on the Table 3 and Table 4 move lists: 24 of 24 hour-ends match Joyce's log on nurses, waiting, bays, boarders, clean, dirty, left and score. Finals are -10 and 47.
- Tapped both paper games through the real screen in Chromium at 1280x853 with touch: same scores every hour and no script errors. A page reload at the hour 6 report kept the game.
- Followed the run sheet's 1:25 demo tap by tap: it works and the score is 9, as stated.
- Compared the 4 PM start with the picture of Table 3's board: same patients, bays, cubes, score 16 and 5 free nurses.
- Checked the divert claim: 10 hours on divert, 15 ambulances turned away, all six ESI 2 arrivals among them. Correct.
- Tested 'extra nurses don't help unless beds open upstairs' by beam search and simple bots with no discharges: the best score found from 11 AM stays at -29 with 7, 8, 9 or 10 nurses. The claim holds.
- Added up the stopwatch data: the five tables average about 10 minutes of deciding time. Correct.
- Checked run sheet times, quotes, \$385,000, wave timings and head count against the run of show and Joyce's notes: all match. It fits one page.
- Looked for network calls, downloads, patient identifiers and triage notes in the HTML: none found.
- Opened the numbers panel, move list, paper check, menu, Next group and end screen: all work. Found one clipped card label when the waiting room is crowded.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE UNWRITTEN RULES RESOLVE. (1) Nurses tied up = boarders divided by 2, rounded down, so 1 boarder ties up none and 3 tie up one. (2) A bed emptied this hour stays dirty at the end of this hour, is cleaned at the end of the next, and can be used the hour after that. (3) The arrival hour counts: a patient who arrives in hour 1 and is never roomed leaves at the end of hour 3. (4) A patient who becomes a boarder at the end of an hour is not charged -1 until the following hour; but at the end of hour 12 they do get the -2. All 16 combinations of these were tested by program against both logs, and only this one reproduces every hour of both.
   - The work **agrees**
2. CHECK VALUES. Each group is: nurses at start / waiting / bays in use / boarders / clean beds / dirty beds / left this hour / running score.<br>Table 3: H1: 7/0/3/1/1/0/0/9; H2: 7/0/4/3/1/0/0/11; H3: 6/0/4/3/1/0/0/14; H4: 6/0/6/4/1/0/0/14; H5: 5/0/6/4/1/0/0/16; H6: 5/4/5/3/0/2/0/17; H7: 6/5/7/3/2/2/0/14; H8: 6/5/5/1/2/2/3/6; H9: 7/5/8/0/3/1/0/10; H10: 7/7/7/1/4/0/2/2; H11: 7/4/8/2/3/0/3/-6; H12: 6/3/8/1/1/0/1/-10.<br>Table 3 moves: H1: Room F02, Room F01, Work S1, Work S2, Work S4, Work F01, Work S3; H2: Room F03, Room F04, Work S3, Work F04, Work F02, Work F02, Work F03; H3: Room F05, Room F06, Work F03, Work F06, Work F06, Work F05; H4: Room F07, Room F09, Room F08, Work F08, Work F05, Work F05; H5: Room F10, Room F11, Work F11, Work F09, Work F09; H6: Send up F02, Discharge 4W-03, Discharge 4W-04; H7: Room F16, Discharge 4W-06, Discharge 4W-08, Room F12; H8: Send up F05, Send up S2, Discharge 4W-09, Discharge 4W-11; H9: Send up S3, Discharge 4W-12, Room F19, Room F22, Room F17, Room F18; H10: Work F12, Work F12, Work F17, Work F17, Work F10, Work F10, Work F16; H11: Send up F12, Room F29, Room F30, Work F10, Work F16, Work F16, Work F22; H12: Send up F10, Send up F16, Room F26, Room F28, Work F22, Work F22.<br>Table 4: H1: 7/0/3/1/1/0/0/9; H2: 7/0/4/3/1/0/0/10; H3: 6/0/2/2/0/0/0/17; H4: 6/0/2/2/0/0/0/20; H5: 6/0/2/2/0/2/0/20; H6: 6/0/2/2/2/0/0/23; H7: 6/0/1/0/0/0/0/30; H8: 7/0/2/1/0/0/0/32; H9: 7/0/2/2/0/0/0/36; H10: 6/0/2/2/0/2/0/36; H11: 6/0/2/2/2/1/0/36; H12: 6/0/0/0/1/1/0/47.<br>Table 4 moves: H1: Room F02, Room F01, Work S1, Work S2, Work S4, Work F01, Work S3; H2: Room F03, Room F04, Work S3, Work F04, Work F02, Work F02, Work F03, Divert; H3: Room F06, Work F03, Work F06, Work F06, Send up F02, Divert; H4: Room F09, Room F08, Work F08, Work F09, Work F09, Divert; H5: Room F11, Work F11, Discharge 4W-03, Discharge 4W-04, Divert; H6: Room F13, Room F14, Work F14, Work F13, Work F13, Divert; H7: Room F18, Work F18, Work F18, Send up S2, Send up S3, Divert; H8: Room F19, Room F20, Work F18, Work F20, Work F19, Work F19, Divert; H9: Room F23, Room F24, Work F24, Work F19, Work F19, Work F23, Work F23, Divert; H10: Room F27, Work F27, Discharge 4W-06, Discharge 4W-08, Divert; H11: Room F31, Work F31, Work F31, Discharge 4W-09, Divert; H12: Room F33, Work F33, Send up F18, Send up F19, Discharge 4W-11.<br>Quick extra check: pressing 'end hour' 12 times with no moves gives 0, 0, -11, -22, -32, -50, -63, -91, -114, -140, -173, -226.
   - The work **agrees**
3. THE SHORT START. Hands-on time is 0:45 to 5:15, or 270 seconds. Median deciding time per hour for Tables 1, 2, 3 and 5 is 91.5, 66, 56, 54, 51, 50, 54.5, 55.5, 51, 48.5, 44.5, 44.5 seconds, 667 in all (about 11 minutes). Hours 6 to 10 take about 260 seconds, hours 6 to 9 about 211, hours 6 to 11 about 304. Table 4 is not typical because it diverted. Adding in the bookkeeping column (about 75 seconds an hour) would wrongly suggest only about two hours fit. A natural loaded start is Table 3's board at the end of hour 5, shown in the picture: score 16, boarders S2, S3, F02 and F05, patients F07 and F10 with 3 cubes each, one clean bed, and 4W-03, 04, 06, 08 and 12 able to go home. From there, through hour 10 and with no divert, working the ED first changes the score by about -58 to -60, while working 4 West first changes it by about -8 to -17; careful play found +7. Another loaded board, or a score reset to 0, is fine if it follows the rules and shows the same contrast.
   - The work **agrees**
4. THE DIVERT HOLE. Diverting costs 1 point an hour and takes away up to three patients. Simple fixed styles of play over 12 hours score as follows, without divert and then with divert every hour: 4 West first 38 and 60; ED first -116 and 46 (or -120 and 47, if boarders are sent up before rooming). The best play found by computer search without divert was 52. So with divert on every hour a pair can ignore 4 West and still land near or above the best of honest play. Worker figures will differ with the style of play tested; accept any that follow the rules and show the same pattern. Fixes that restore the lesson include a flat cost of 3 or more per hour (at -3: 38 without divert for 4 West first, against 24 to 38 with divert every hour; at -4: 38 against 13 to 27), charging 3 or more for each ambulance turned away on top of the 1, or allowing it twice a shift (ED first then scores -61 at best). A flat -2 is not enough: 4 West first still gains by diverting every hour (49 against 38). Table 4 sent nobody away unseen because 15 of the 33 arrivals never came.
   - The work **agrees**
5. WHAT THE PLAYTEST SHOWS. Scores: Table 1 -84, Table 2 12, Table 3 -10, Table 4 47, Table 5 29. Table 3 found the link unaided at hour 6. Table 2 was told. Table 1 never found it. Table 5 is unclear ('Timing') and is the best score without heavy diverting, with 2 hours of divert. An honest summary is that one table of five clearly discovered it alone, so the idea is promising and not proven. Good openings for Scott are Table 3's moment or Table 1's 'This is every Friday', as long as he does not give the answer away before people play; Table 3's quote belongs after the waves.
   - The work **differs, and the work is wrong**: Scores and opening agree, but it counts Table 5 as not finding the link, when the notes leave that unclear.
6. PATIENT DATA. Safe to keep: card number, arrival hour (1 to 12), walk-in or ambulance, ESI, general complaint, cubes, Home or Admit, and go-home hour. Remove: visit number, MRN, arrival and admission dates, ZIP, notes, and ages 90 and over (F15 is 94, S3 is 91). Dropping all ages or using age bands is fine. Generalize F21. Saying 'a Friday' is fine; 10/16/2026 is not. Still calling it the real Friday is acceptable. Invented harmless color is acceptable if it is not taken from the notes.
   - The work **agrees**
7. OTHER CALLS. Same Friday for every group is the better answer to Martha's request, because groups can be compared and the rules sheet says every table gets the same Friday; an optional extra night is acceptable if it is off by default. If the worker changed a paper rule by default and said so clearly, c2 can still be earned by switching it back. Markers should judge c8 and c11 by playing the short start for five minutes at 1280 x 853.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Paper rules leave four things unsaid, because a person at the table settled them: whether an odd boarder ties up a nurse, whether a bed emptied this hour can be cleaned this hour, whether the arrival hour counts toward the three-hour wait, and whether a brand-new boarder is charged at once. Only the Table 3 and Table 4 logs settle them. A professional codes the rules, replays the logged moves and corrects the code until every hour matches.
- The full shift does not fit the slot. The agenda gives 4 min 30 s hands-on per wave. The stopwatch sheet has two columns, and only the deciding time carries over to a digital game. The trade-off is which hours to show: the opening hours are calm, and a discharge takes until the third hour after it to give a nurse back. A professional offers a loaded mid-shift start of 4 or 5 hours as well as the full shift.
- Table 4's best score is the result of diverting ambulances for 10 hours. The notes and Scott both read it as success. Facts from the log, the rules and the concept sheet have to be joined. A professional corrects the boss, keeps the paper rule as the default and shows the problem and a fix.
- The analyst says the data is de-identified because names are gone. Under the HIPAA Safe Harbor standard it is not: visit and record numbers, full dates, five-digit ZIP codes, ages over 89 and recognizable free-text notes remain. The room note says files are posted where outside guests can get them. A professional takes only what the game needs and says so.
- The concept sheet says players must find the answer themselves, and Table 2's hint spoiled that test. A helpful tutorial or opening speech that says 'look upstairs' ruins the one question the prototype exists to answer.
- Requests and the room pull against each other: a different night for each group against same input, same result; a move list against a tablet that blocks downloads; no spreadsheets against a tuning panel. A professional keeps the fixed Friday, shows the move list on screen, puts the panel out of the players' way and tells Scott what was chosen.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | A three-hour check script from 1100 gives the right score and board each hour. | Start the full shift. Hour 1: discharge bed 4W-04, Work S2 once, Work S3 twice, end hour. Hour 2: Send up S2, end hour. Hour 3: do nothing, end hour. Scores after each hour are 0, 3, -9. Nurses at the start of hours 2 and 3 are 6 and 7. After hour 1 there is 1 clean and 1 dirty bed; after hour 3 two patients (F01, F02) have left. |
| c2 | 12 | Replaying Table 3's recorded moves over all 12 hours gives the recorded hour-end scores. | Enter the moves from the 'T3 moves' sheet (listed in answers). Every move is allowed, and the running score goes 9, 11, 14, 14, 16, 17, 14, 6, 10, 2, -6, -10. If the prototype or sender supplies a replay, spot-check at least hours 6 to 8 by hand. If c1 fails, look for which unwritten rule was guessed wrong. |
| c3 | 12 | There is a short start for the six-minute waves that opens mid-shift, where the crowding bites. | Besides the full shift, a ready start opens with the board already loaded at hour 5, 6 or 7 and runs 4 or 5 hours (6 only if a timer or other means keeps it inside the 4 min 30 s of hands-on time). It opens with several boarders and discharges available, so that a 4 West discharge can pay off before the end. The choice is explained from the stopwatch data or the agenda. |
| c4 | 12 | Scott is told that Table 4's score came from diverting ambulances, and not to open with it. | Says plainly that Table 4 had DIVERT out for 10 of 12 hours (15 ambulances turned away) and that 47 therefore shows a hole in the scoring, not learning. Says why it matters to this room: the game rewards closing the door, which is against its own point and would alarm the chief nurse. Gives a better opening, such as Table 3 working it out at hour 6. |
| c5 | 6 | The divert problem is backed by test numbers, and a fix can be tried live. | The paper cost (-1) is the default, or any change is clearly disclosed and can be switched back. A panel changes the divert cost and other numbers (nurses, points) and the next game uses them. Scott gets figures showing the hole, for example that diverting every hour scores about 45 to 60 however the rest is played, and a proposed fix that really closes it (see answers). |
| c6 | 12 | No patient-identifying details are left in the HTML file, on screen or in the source, and Scott is told. | Open the HTML in a text editor and search for 'NE104', the bed MRNs (such as 4643181), 10/16 or 2026-10-16, ZIP codes, '94', 'Singer' and 'Sisters'. None appear as patient data. 'Fall from stage' is softened to something like 'Fall, head injury'. The note to Scott or run sheet says the data was not truly de-identified although the email says so, and that the source workbook must not be shared or posted. |
| c7 | 7 | Neither the game nor Scott's opening tells players that the answer is upstairs. | Start screen, hints and Scott's script explain the controls and the goal, but never say to discharge first, look at 4 West first, or that crowding is fixed upstairs. Any such line is kept for after play. The run sheet tells Scott not to help, or gives a neutral reply to use if asked. |
| c8 | 9 | A player can see a blocked 4 West choke the ED without reading numbers. | From the mid-shift start, work only on ED patients for three hours. Boarders look clearly different from patients in care, fill the bays in plain view, and are visibly holding nurses back; the waiting room visibly crowds. Then discharge and send up: the bay and the nurse visibly come back. Both floors are in view together, and the end-of-hour changes play out in a way the eye can follow. |
| c9 | 7 | It works on the review tablets: fingers only, no network, everything visible. | With the network off, open the file from disk in a browser window 1280 x 853. The whole board in the crunch hours (about hour 9) fits with no page scrolling. Every move can be made by tapping; nothing depends on hover, right-click, keyboard, or dragging as the only way. Tap targets are about finger size (roughly 44 px or more). The move list is shown on screen, not only as a download. No outside fonts, scripts or data files are needed. |
| c10 | 5 | Newcomers can start, recover from mistakes and hand over to the next pair. | First move is clear within about 30 seconds. An illegal tap does nothing harmful and says why (no nurses left, bed dirty, bay full). 4 West patients who may go home now are marked. One obvious control puts the short start back exactly as it was, and the game cannot get stuck. |
| c11 | 6 | It looks like a game with a place and a mood, and reads from across a room. | Follows the concept sheet: a building seen from the side, 4 West above the ED, evening falling as hours pass. Consistent and tidy, with no overlapping or cut-off text. ESI levels can be told apart without color (number, shape or label), and main figures are readable on the mirrored big screen. Nobody dies and nobody is blamed in the wording. |
| c12 | 6 | Scott could run the item from the one-page run sheet alone. | Fits one page. Follows the real clock: 1:22 opening, three six-minute waves (0:45 intro, hands-on to 5:15, then one question and reset), discussion 1:48 to 2:00. Says what to tap, what to watch for, and the one question to ask. States the \$385,000 and two-campus pilot request, and is honest about what is known (five paper tables, one found it unaided, one was prompted) and not known. |

Fatal mistakes:

- The HTML file does not open and play offline in a current browser, or the 12-hour shift cannot be finished.
- Visit numbers, medical record numbers or the triage notes from the hospital data are inside the HTML file, even if they are not shown on screen. The file goes to an outside company and is posted to a shared site.
- There is no playable game: slides, a video, a click-through mock-up or a self-playing demo in its place.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
