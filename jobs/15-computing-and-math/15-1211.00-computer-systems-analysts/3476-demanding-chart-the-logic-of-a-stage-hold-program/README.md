# Chart the logic of a stage-hold program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3476

> **O\*NET task:** Define the goals of the system and devise flow charts and diagrams describing logical operational steps of programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Define goals and draw the flowcharts for a program that decides which client gets a film stage, then walk seven test cases through them. |
|:---|:---|
| Employer (invented) | Saticoy Yard Stages, North Hollywood, Los Angeles, CA |
| To hand over | One PDF: goals page, decisions page, flowcharts, status diagram and seven worked cases |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 32) |
| Left for a person after the AI | **2 hours 5 minutes**, so 92.6% of a person's time is saved (three judges: 2 hours 5 minutes, 2 hours 5 minutes, 2 hours 30 minutes) |
| Mistakes that matter | **8**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#hold-program** · Tuesday, March 10, 2026
>
> **Linh Martinez** 9:04 AM  
> Morning. Hold program is a go. Arjun starts building Monday and he needs the logic drawn before he writes anything. That's you.
>
> **Linh Martinez** 9:05 AM  
> It covers everything from a client asking for dates up to the stage being booked or the hold coming off. Nothing after that.
>
> **Judy Reed** 9:11 AM  
> What I want out of it: clients stop sitting on challenges, and the desk stops booking over the calendar. Those two things cost me all of last year.
>
> **Linh Martinez** 9:14 AM  
> One PDF, 11 x 17 pages are fine. In it:
>
> 1. Goals, one page. What the program is for and how we'll know in six months that it worked. Use last year's numbers.
> 2. The flowcharts, one routine to a page, however many it takes. Plus the one-page status diagram Arjun asked for.
> 3. Evelyn's seven cases walked through your charts, with box numbers. For each one: who ends up with the stage, the date and time that's decided, when each clock runs out, and what happens to every other client in the case.
> 4. Anything Judy has to decide, one page at most, right behind the goals. Say what you drew and why. She'll read that page and the goals and probably nothing else.
>
> **Arjun White** 9:20 AM  
> My notes are in the folder. I build what's on the page, so if it's not on the page it doesn't exist
>
> **Evelyn Ray** 9:26 AM  
> Please do my cases properly. I've been caught by every one of them
>
> **Linh Martinez** 9:31 AM  
> Folder has the 2024 house rules, Judy's February email with the changes, my interview notes, the stage sheet, last year's challenge log, the double booking forms, the 2019 chart, Evelyn's cases and Arjun's notes. Judy's email wins over the 2024 rules.
>
> **Linh Martinez** 9:32 AM  
> I need it end of day Thursday so Judy has Friday with it. Call it hold_program_design.pdf. Thanks

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_Holds\_what\_changes\_Monday.eml](inputs/RE_Holds_what_changes_Monday.eml) · email, 3 KB
- [build\_notes\_arjun.txt](inputs/build_notes_arjun.txt) · text, 2 KB
- [challenge\_log\_2025.csv](inputs/challenge_log_2025.csv) · CSV table, 35 KB
- [double\_bookings\_2025.pdf](inputs/double_bookings_2025.pdf) · PDF, 64 KB
- [hold\_desk\_interviews\_2026-03.docx](inputs/hold_desk_interviews_2026-03.docx) · Word document, 39 KB
- [hold\_process\_2019.png](inputs/hold_process_2019.png) · picture, 135 KB
- [house\_rules\_SY-04\_2024-09.docx](inputs/house_rules_SY-04_2024-09.docx) · Word document, 38 KB
- [seven\_cases\_ER.docx](inputs/seven_cases_ER.docx) · Word document, 39 KB
- [stage\_sheet\_2026.xlsx](inputs/stage_sheet_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hold\_program\_design.pdf](output/hold_program_design.pdf) · PDF, 230 KB

hold\_program\_design.pdf (the first 2 of 33 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="hold_program_design.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="hold_program_design.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Linh, the design is done: `output/hold_program_design.pdf`, 33 pages, all 11 x 17. Goals are on page 1, Judy's decisions on page 2, then the reading guide, status diagram, 21 routines and Evelyn's seven cases. The last page shows which box carries each rule.
>
> **Page 1 may surprise Judy.** Last year's records don't quite match how she described the two problems.
> - **Challenges:** 17 of the 21 challengers who walked did so after the clock had already run out. Twelve were waiting for the desk to notice. Five were waiting for Judy to answer on a house account. Together they would have paid \$173,650 in rent.
> - **Double bookings:** there were six, costing \$40,600. Five forms are ticked "Desk did not check calendar". In four of those the stage looked open, because paint days weren't on the calendar or a 3/4 job sat in its own column.
>
> **Judy has two decisions to make before Monday.** Both are drawn one way already, so Arjun can start.
> 1. **How long does a challenger wait when a house account goes silent and Judy can't be reached?** Her rules 6 and 7 conflict here. I drew no limit. I recommend four desk hours, after which silence means let go.
> 2. **Who wins when two ready clients are each ahead of the other on different days?** No rule covers this. I drew it so Judy picks. I recommend that the first client ready wins.
>
> **Who gets the stage in Evelyn's cases:**
>
> | Case | Who gets the stage | Decided |
> |---|---|---|
> | 1 | Nine Palms | Mon Mar 30, 11:20 am |
> | 2 | Tall Grass | Thu Apr 9, 2:11 pm |
> | 3 | Saltbox | Mon Apr 6, 5:00 pm |
> | 4 | Dry Dock | Tue Apr 14, 11:40 am |
> | 5 | Harrow & Pike, and Quarterday | Wed Apr 1, 9:40 am |
> | 6 | Nobody until Judy picks (decision 2) | Goes to her Wed Apr 8, 9:30 am |
> | 7 | Tin Roof | Mon Apr 27, 10:00 am |
>
> I also ran all seven through a small working model of the charts, and the results matched.
>
> **Please get these confirmed before Monday:**
> - **Guadalupe:** I counted Good Friday as a banking day, though the yard is closed. Case 3's date depends on it. The bank holiday list is from my own knowledge, so she should check it.
> - **Arthur:** a blue job on Stage 5 takes two paint days. I drew one before the job and one after.
> - **Arjun:** can the bank feed be looked up, like the signing and card companies? If not, an ACH or wire sent in time but reported late can still lose the hold.
>
> The six-month targets assume the program goes live April 27. Where the folder had no rule, I filled the gap; those are listed on pages 2 and 33.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 5 minutes**. The charts are clear, and the seven cases are worked through with firm answers. But the programmer builds exactly what is drawn, and a few missing branches would leave paid clients unbooked or a paint day off the calendar.
  - Draw what happens when a top client and Judy both stay silent, using the limit Judy picks, and update Case 7 and the status page to match. (30 minutes)
  - Make the chart check whether a bank transfer has already cleared when the client signs, so a signed, paid client is booked instead of waiting forever. (15 minutes)
  - Add a question to the request and add-days forms asking whether Stage 5 is being painted blue, so the second paint day is held. (10 minutes)
  - When a challenger leaves, recheck any hold put back in line, so a client who has signed and paid late gets booked. (15 minutes)
  - When a late bank message arrives for a top client, check when they actually paid and accept the yes if it was in time. (20 minutes)
  - Keep the clock running if the follow-up email bounces after the desk has already reached the client by phone. (10 minutes)
  - Compare shoot days only, without paint days, when a client adds a day at the front, so they keep their place on Stages 2 and 5. (10 minutes)
  - Remove all the losing holds first and only then check clocks, so nobody is told their hold stays and is off at once. (15 minutes)
- **2 hours 5 minutes** (counts). The design is thorough and the seven cases are worked through properly. But the programmer builds exactly what is drawn, and several charts would strand paid clients, miss a paint day or leave challengers waiting without limit.
  - Get Judy's choice on how long a challenger waits when she can't be reached, then draw that deadline into the timer, time-up, status and Case 7 pages. (40 minutes)
  - Add a check for money already cleared when a client signs after their bank transfer, so a signed, paid client gets booked instead of waiting forever. (15 minutes)
  - Have the desk enter whether Stage 5 is being painted blue when dates are requested or changed, so the second paint day is held. (10 minutes)
  - When a top client's payment is reported late, check when they actually paid and accept the yes if it was in time. (15 minutes)
  - When a challenger leaves, recheck any client put back in line who has already signed and paid, so they are booked or moved on. (15 minutes)
  - Stop a second bounced email from cancelling the clock once the desk has reached the client by phone. (10 minutes)
  - Compare new shoot days with old shoot days only, leaving out paint days, so clients adding a day at the front keep their place. (10 minutes)
  - Set the order after a booking: remove every affected hold first, then check the clocks, so nobody gets two contradictory emails. (10 minutes)
- **2 hours 30 minutes**. The design is thorough and the seven cases are worked through clearly. But the programmer builds exactly what is drawn, and several paths leave paid clients stuck, miss a paint day or send wrong messages. Each is a small repair.
  - Get Judy's answer on silent house accounts, then draw a default at a set deadline, so the waiting client is never left without an end; update the charts and Case 7. (40 minutes)
  - Fix the path for a client whose bank transfer clears before they sign, so they become ready at once instead of waiting forever. (15 minutes)
  - Add a question to the request form and the add-days step asking whether Stage 5 will be painted blue, so both paint days are held. (15 minutes)
  - When a late bank message arrives on a house account's hold, check when the client actually paid and signed, and accept the yes if it was in time. (20 minutes)
  - After a challenger walks away, recheck any hold put back in line, so a client who has signed and paid gets booked. (15 minutes)
  - Stop a second bounced email from cancelling the clock once the desk has reached the client by phone. (10 minutes)
  - Correct the add-days check to compare shoot days with shoot days, leaving out paint days, so clients on Stages 2 and 5 keep their place. (10 minutes)
  - Make the program remove all losing holds first and only then check clocks, so nobody is told their hold stays and is off at once. (15 minutes)
  - Correct the 2025 six-month comparison on page 1: 31 expired clocks, 3 house-account walkaways worth \$38,600, and 9 questions to Judy. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When a top ("house") client stays silent and Judy is away, the challenger waits with no limit; in Case 7, until Monday. Judy's rule promises an answer when time runs out, no exceptions. The page flags this, but the charts need a default at the deadline. *(reasoning or advice)*
2. A client whose bank transfer clears before they sign is sent to wait for a clearing date already past. Nothing ever moves them on, so a signed, paid client is never booked. The chart should check whether the money has already cleared. *(does not work)*
3. The chart asks whether Stage 5 is being painted blue, but no form or step ever collects that answer. The second paint day would be missed, which is the kind of double booking the program is meant to stop. *(missing)*
4. If a top client pays in time but the bank's message arrives late, the program tells Judy it is "too late to be a yes". It should check when the client paid, as the design's own rule says, and accept the yes. *(does not work)*
5. When a client signs and pays late and the challenger then walks away, the hold goes back in line but is never checked again. A signed, paid client who may be first stays unbooked while their deposit is kept. *(does not work)*
6. After the desk reaches a client by phone, the notice is emailed again. If that email bounces too, the program cancels the clock the call started. The clock should keep running, because the client has been told. *(does not work)*
7. On the two stages that need paint days, adding a shoot day at the front is refused as a new hold. The chart compares new shoot days with old days that include painting. Clients should keep their place on days already held. *(does not work)*
8. When a booking removes several holds, the order is not set. A client can be emailed "your hold stays" and, at the same moment, that the hold is off. Clocks should be checked only after all the holds are removed. *(does not work)*

Slips that would do no harm:

1. Page 1's comparison for Apr 28 to Oct 26, 2025 leaves out one case that ran out inside those dates. It should show 31 expired clocks, 3 house-account walkaways worth \$38,600 and 9 questions to Judy, not 30, 2 (\$26,000) and 8. *(fact or figure)*

The verdict: The goals page is sharp and six of Evelyn's seven cases are worked out correctly. But the charts are not ready to build from: several paths strand paid clients, cancel valid clocks or miss a paint day, and challengers can still wait indefinitely on Judy.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All seven cases are walked through numbered boxes with sound dates, clocks and outcomes, and last year's log shows why challengers really walked. | Draws 21 numbered, fully labelled routines and walks all seven cases through them with exact clocks, winners and outcomes for every client. | All seven of Evelyn's cases are worked through numbered boxes, with clock times, deciding moments and every client's outcome shown. |
| What holds it back | Several less common paths fail as drawn, such as a bank transfer clearing before signing, and the blue-paint question nobody is ever asked. | Several less common paths are drawn wrong, such as money clearing before signature, and Stage 5 blue paint is never asked about at entry. | Several less common paths fail, such as a bank transfer clearing before signing, the never-asked blue paint question, and no house-account deadline. |
| Why this grade | It delivers everything asked, gets Evelyn's hard cases right and gives Judy clear choices. The charts have real gaps in rarer situations, but most professionals would leave more and worse ones, and these can be fixed box by box. | Everything requested is here, easy to follow and ready to build from, with sharp findings from last year's records. The faults sit in rarer situations and need small chart fixes; most professionals would leave more and bigger holes. | It delivers everything asked, settles the hard cases soundly and gives Judy two clear decisions. Some rarer paths need fixing before they are coded, but most professionals would leave more gaps in two days. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all seven cases from the rules by hand before opening the PDF: winners, decision times, clock ends and every other client's outcome all match pages 26-32 and the message table.
- Recounted open days and banking days with Mar 27 and Apr 3 as yard closures: case clock lengths, the Apr 6 and Apr 15 ACH clear times and the 2026 bank holiday list are right.
- Recalculated every deposit in the cases from the 2026 stage sheet at 50% of rent: all correct.
- Recomputed the page 1 and 2 figures from challenge\_log\_2025.csv, with UTC columns converted: 17 of 21, \$173,650, 12/\$109,250, 5/\$64,400, 0 of 61, 28 hours, \$88,800, 119 of 184, 74 and 75 hours all match.
- Recomputed the 'same 26 weeks' column by notice, due, asked and walked dates: it matches only when counted by notice date.
- Checked the SY-11 forms: six, \$40,600, the split by cause and the 26-week \$20,600 are right.
- Viewed all 33 page images: one routine per page, boxes numbered, decision exits labelled, all readable at 11 x 17. A few labels touch diamond edges but can still be read.
- Traced routines 1-21 box by box with situations outside the seven cases (ACH before signature, front-added days on a cyc, second bounce, two holders challenged at once, challenger walking after a late yes): found the faults listed.
- Compared the status diagram and its list with the boxes that set each status: consistent.

Inspector 2:

- Worked all seven cases by hand from the rules (desk hours, open days, banking days, paint days, line order): winners, decision times, clock expiries and what happens to the other clients all match the submission.
- Recalculated every deposit in the cases from the 2026 stage sheet: all correct.
- Recounted the 2025 challenge log in code: 17 of 21, 12/\$109,250, 5/\$64,400, 4/\$43,100, 61 expiries, 28 h, 119 of 184, 9 late/\$88,800, and Judy's 74 h, 75 h, 28 min and 73 min all match.
- Recounted the 'same 26 weeks' column: the 30, 2/\$26,000 and 8 figures match only if filtered by notice date. Filtered by the date the event happened they are 31, 3/\$38,600 and 9.
- Added up the six SY-11 forms: \$40,600 in total and the split by cause are correct.
- Checked the 2026 bank holiday and closed-day lists and the go-live and six-month dates: correct.
- Traced the flowcharts with situations beyond the seven cases: house account with a late bank message, ACH paid before signing, repeat bounce, booking while another clock runs, blue job. Each of these five showed a fault.
- Checked that the PDF has 33 pages at 11 x 17, one routine to a page, a status diagram, goals on page 1 and decisions on page 2: all present.
- Looked at page images for the goals, decisions, status diagram, all 21 routines and Cases 4 and 6: readable, with exits labelled.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL RESULTS BELOW WERE CHECKED WITH A SMALL PROGRAM THAT APPLIES THE RULES.
   - The work **agrees**
2. HOW A HOLD IS DECIDED<br>A hold covers stage days. 3/4 covers both Stage 3 and Stage 4. On Stages 2 and 5 add the paint day: the next Monday-to-Saturday day the yard is open, plus any day skipped to reach it. Each stage day carries the time it was logged; place in line comes from those times. A client is ready when signed and the deposit has cleared. A ready client is booked only when nobody is ahead on any of their stage days. When one is booked, every other hold sharing any stage day comes off in full. After any change, the same check is run again for everyone left.
   - The work **agrees**
3. CLOCKS<br>Nine desk hours (9 am to 6 pm, Monday to Friday, not on closed days). Four desk hours if the challenger's first day is five business days away or less.
   - The work **agrees**
4. CASE 1. Mar 27 and Apr 3 are closed, so the business days after Thu Mar 26 are Mar 30, Mar 31, Apr 1, Apr 2 and Apr 6: five, so the short clock applies. 4:20 to 6:00 pm Thursday uses 1 h 40 min, and 2 h 20 min is left for Monday: 11:20 am. Brackish off, late deposit refunded. Nine Palms booked Mon Mar 30, 11:20 am. Kestrel & Dunn first on Apr 8, 9 and 10.
   - The work **agrees**
5. CASE 2. Both clocks due Thu Apr 9, 2:15 pm. Odd Lantern off Apr 8, 3:30 pm. Tall Grass booked, effective Apr 9, 2:11 pm. Meridian off and refunded. Bluebird off. Nobody holds Stage 3 for Apr 20-22.
   - The work **agrees**
6. CASE 3. Loma Verde's stage days are Apr 9 to 13 and Saltbox's are Apr 13 to 16, so they share Mon Apr 13. Notice Mar 31, 11:30 am. First day is the sixth business day, so nine hours: due Apr 1, 11:30 am. Saltbox's yes is complete at 11:05 am. Banking days: Thu Apr 2, Fri Apr 3, Mon Apr 6. Saltbox booked Mon Apr 6, 5:00 pm. Loma Verde off and refunded. A note that Loma Verde could have avoided the clash by dropping Saturday is welcome but not required.
   - The work **agrees**
7. CASE 4. Dry Dock due Fri Apr 10, 10:00 am. Copper Wren due Fri Apr 10, 1:30 pm, from the phone call. Dry Dock ready Thu Apr 9, 11:20 am, waits. Copper Wren pending from Fri 1:10 pm. ACH returned Tue Apr 14, 11:40 am. Dry Dock booked then. Juniper Lot off and refunded. Small Hours off. Apr 27 is open.
   - The work **agrees**
8. CASE 5. Fennel Street due Tue Mar 31, 3:00 pm; ready 10:00 am. Harrow & Pike due Wed Apr 1, 10:00 am; ready 9:40 am. At 9:40 am Harrow & Pike booked, Fennel Street off and refunded, Quarterday booked.
   - The work **agrees**
9. CASE 6. Overlook due Wed Apr 8, 11:00 am; ready 9:30 am. Apr 21: Pinyon first, Overlook second. Apr 22: Overlook first, Pinyon second. Neither can be booked. From 9:30 am on Apr 8 both wait until a tie-break applies. Whatever tie-break is chosen, the loser comes off and is refunded.
   - The work **agrees**
10. CASE 7. The notice goes out Thu Apr 23, 6:40 pm, after hours, so the clock starts Fri 9:00 am and ends Fri Apr 24, 6:00 pm. Two defaults are acceptable.<br>(a) Silence means let it go: Larkmoor off, Tin Roof booked Fri Apr 24, 6:00 pm, and Gable & Moss off because Tin Roof's paint day is Sat May 9. This is the default the 2025 record supports best.<br>(b) Silence means keep it: at Fri 6:00 pm Tin Roof is told no and refunded, and may keep their place in line; Larkmoor and Gable & Moss stay as they are. This respects both rules to the letter, but in 2025 it would have turned away 12 challengers Judy would have let through.<br>A named stand-in for Judy is also acceptable if there is still a default at the deadline. Waiting until Mon Apr 27, 10:00 am breaks the promise.
   - The work **differs, and the work is wrong**: Draws an open-ended wait to Monday 10:00 am; Judy's rule 7 demands an answer Friday 6:00 pm, no exceptions.
11. 2025 LOG<br>157 challenges, 184 notices. 128 answers: 119 before the deadline and 9 after. Median time to answer, for those in time, 3.1 desk hours. 4 notices needed no answer because the challenger left first. 52 had no answer: in 33 the hold later came off, in 17 the challenger walked first, in 2 Judy kept the hold. From deadline to hold coming off, for the 33: median 70.4 clock hours (15.3 desk hours), mean 67.1; only 1 within an hour. Reading the utc column as local time gives 78.4, which is wrong. 21 challengers walked in all (\$216,750), 17 of them after the deadline (\$173,650).<br>House accounts: 14 of the 52 no-answers. Judy was always asked after the deadline. She said let it go 12 times, replying 43 to 138 hours after being asked (median 75), and 5 of those 12 challengers (\$64,400) had already walked. She said keep it twice, replying in 28 and 73 minutes.
   - The work **agrees**
12. 2025 DOUBLE BOOKINGS<br>Six, costing \$40,600. Paint day: 01 and 06. 3/4 kept in its own column: 02 and 04. Second hold booked before the first had answered: 03. Late message: 05. Five of the six have 'Desk did not check calendar' ticked, but the stories show the calendar was open in 01, 02, 04 and 06, and 03 was a place-in-line mistake.
   - The work **agrees**
13. A SOUND SET OF CHARTS (other divisions are fine)<br>1 Take a request or added day. 2 Receive a signature, payment or bank message. 3 Can this hold be booked? (lock, re-read, loop check, book, clear others, repeat). 4 Send notices and start clocks. 5 Timer: clock run out, ACH clearing, house-account default. 6 Let go or walk away. 7 Work out a deadline. A typical status set: On hold, On notice, Ready and waiting, Funds pending, Booked, Off.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Paint days. Stages 2 and 5 are repainted after every job (stage sheet), the crew does not work Sundays or closed days, and the paint day holds the same place in line as the job (Arthur's interview). So a hold is longer than its shoot days. A professional works out the full set of stage days first and uses it for every check. It drives Cases 3 and 7 and two of the six double bookings.
- Place in line is by stage and by day, not one number per hold. A client who says yes may still be behind someone else on another day. Their yes then starts a new challenge, and the first challenger waits. A professional draws one 'can this hold be booked now?' routine and re-runs it after every change. Case 5.
- Added days join the back of the line for that day only. Two holds can therefore each be ahead of the other on different days. With both signed and paid, nothing in the rules ends it. The files do not point this out. A professional checks for the loop and takes the tie-break to Judy. Case 6.
- Judy's email, points 6 and 7, cannot both work in practice when she cannot be reached. A professional asks her at the moment the notice goes out, sets a default at the deadline, and gives her the 2025 record to choose from. Case 7.
- Two calendars. Answer clocks use the yard's closed days; ACH clearing uses banking days. Good Friday, April 3, 2026 is on the yard's list but is not a Federal Reserve holiday, so ACH still moves. The files say 'banking days' and leave the rest to the worker. Case 3.
- Late and repeated messages. The client's action, the message about it and the 15-minute timer are three different times (Arjun's notes). A timer that just removes holds at the deadline would repeat incident INC-25-05. A professional looks up the true state first and judges by the client's own time. Case 2.
- Judy's account of the problem is wrong in both halves. The challenge log shows the loss falls after the deadline, and the incident stories contradict their own ticked cause box. The two utc columns in the log must be converted to Los Angeles time before any delay is measured.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Case 1 walk-through gives the right deadline, winner and fate of each client. | Four-hour clock, not nine. Brackish's time runs out Mon Mar 30, 11:20 am. Brackish's hold comes off in full and Nine Palms is booked for Apr 6-7 as of 11:20 am (a timer run shortly after is fine). Brackish's 2:05 pm yes is too late and their deposit goes on the refund list. Kestrel & Dunn stay on hold and are now first on all their days (Apr 8-10), and are told so. |
| c2 | 6 | Case 2 walk-through books Tall Grass, not the 3/4 challenger, despite the late message. | Both clocks run out Thu Apr 9, 2:15 pm. Odd Lantern's hold comes off Apr 8, 3:30 pm. Tall Grass said yes in time (signed 2:06, paid 2:11) and is booked on Stage 4, effective 2:11 pm even if the program only learns of it at the 2:15 lookup or at 2:41. Meridian is not booked on either stage; hold off, deposit refunded. Bluebird also comes off in full (Apr 23 clash). The second card message changes nothing. Stage 3 ends up open. |
| c3 | 8 | Case 3 walk-through finds the paint-day clash and the right ACH clearing date. | Loma Verde cannot be booked on Mar 31. Their Saturday wrap means Sunday is dead and Stage 2 is painted Mon Apr 13, where Saltbox is ahead of them. Saltbox gets notice at 11:30 am, due Wed Apr 1, 11:30 am, and answers in time at 11:05. The ACH clears at 5:00 pm on Mon Apr 6, because Good Friday is a normal banking day although the yard is closed. Saltbox is booked then; Loma Verde comes off and is refunded. |
| c4 | 8 | Case 4 walk-through books Dry Dock at the moment the ACH bounces. | Dry Dock's clock: Fri Apr 10, 10:00 am. Copper Wren's clock starts with the phone call and runs out Fri Apr 10, 1:30 pm. Dry Dock's Thursday yes waits behind Copper Wren. Copper Wren answers at 1:10 pm, so funds are pending (would clear Wed Apr 15, 5:00 pm). ACH returned Tue Apr 14, 11:40 am: Copper Wren off, Dry Dock booked for Apr 28-29 at that moment. Juniper Lot off and refunded. Small Hours off. |
| c5 | 7 | Case 5 walk-through ends with two clients booked: Harrow & Pike and Quarterday. | Fennel Street's clock: Tue Mar 31, 3:00 pm. They say yes at 10:00 am but are second on Apr 15, so they are not booked; Harrow & Pike get notice, due Wed Apr 1, 10:00 am. At 9:40 am Harrow & Pike are booked (Apr 15-16), Fennel Street comes off in full and is refunded, and Quarterday, now first on both days, is booked (Apr 13-14) at the same moment. |
| c6 | 10 | Case 6 is recognized as a standoff that the written rules cannot settle. | States that Pinyon is first on Apr 21, Overlook is first on Apr 22, both are signed and paid, and each waits on the other with no clock left to end it. The charts contain a check that spots this loop, and a definite way out. The tie-break (for example earliest original hold, first to be ready, or Judy decides by a set time) is put to Judy as her decision, with a recommendation and reason. Any sensible tie-break is accepted. |
| c7 | 9 | The clash between Judy's house-account rule and her deadline promise is found and resolved. | Says that 'not until I have said so' and 'an answer when the time runs out, no exceptions' collide when Judy is out of reach. Charts ask Judy when the notice goes out, not after the clock ends, and state what happens at the deadline if she is silent. Put to Judy with last year's evidence: of 14 such cases she said let it go in 12. Case 7 is due Fri Apr 24, 6:00 pm and follows the chosen default (both outcomes are in 'answers'). |
| c8 | 8 | Charts handle messages from the signing and card companies that arrive late or twice. | Before taking off a hold whose time is up, the chart looks up the agreement and the payment with the vendors (or waits at least the 40-minute worst case). In time or late is judged by when the client acted, not by when the message arrived or the timer woke. A message already seen, matched by its event ID, is dropped without acting twice. |
| c9 | 7 | Charts stop two things changing the same stage days at the same moment. | The routine that books a stage or removes a hold locks the affected stage days, re-reads the current holds after locking, and then makes the booking and all the resulting removals as one database transaction. It covers both stages for 3/4 and the paint days for Stages 2 and 5. This is drawn or noted on the chart itself. |
| c10 | 7 | The goals page carries correct 2025 baseline figures with a target and a way to measure each. | At least four right, each tied to a target: 157 challenges (184 notices); 52 notices with no answer; median about 70 clock hours (about 15 desk hours) from deadline to hold coming off, for the 33 that came off; 17 challengers walked after the deadline had passed, \$173,650 in rent; 6 double bookings costing \$40,600. Accept 5% either way and other clearly defined measures that are correct. |
| c11 | 6 | The goals page corrects Judy's two explanations of what went wrong last year. | Says both: (1) most clients answer in good time (119 of the 128 answers came before the deadline, median about 3 desk hours); the loss comes after the deadline, when nobody acts. (2) The double bookings were not careless looking: the calendar showed the day as open in four of six (two paint days, two 3/4 bookings), one was a second hold booked ahead of the first, one a late message. Goals are aimed at those causes. |
| c12 | 6 | Charts include the less common branches that the rules and interviews require. | At least six of these seven are drawn: request that would be fourth on any day is refused; added day joins the back of the line for that day only; bounced notice goes to the desk and the clock starts at the call; second challenge does not restart a running clock; challenger walks away before booking; ACH comes back; refund goes to Guadalupe's list and the program moves no money. |
| c13 | 6 | Following the charts box by box for Cases 4 and 5 gives the outcomes the walk-through claims. | A marker can start at the named trigger, follow the numbered boxes and labelled exits, and reach Dry Dock (Case 4) and Harrow & Pike plus Quarterday (Case 5) without guessing. No dead ends, and every page-to-page link lands on a box that exists. Status names on the charts match the status diagram. |
| c14 | 6 | The flowcharts look like professional drawings that a programmer could build from without zooming. | Standard shapes used properly (rounded start and end, rectangle for a step, diamond only for a question, linked-page symbols). Text reads easily at 11 x 17. Lines do not run through boxes or text, flow runs consistently one way, nothing is clipped or overlapping, and each page holds one routine with its trigger stated. |

Fatal mistakes:

- The charts as drawn would let two clients be booked on the same stage on the same day, for example by ignoring paint days, by treating 3/4 as separate from Stages 3 and 4, or by booking a second hold's quick yes while the first hold still has time.
- There are no real flowcharts: the logic is given only as prose, bullet lists or tables.
- The charts follow the 2024 rules where Judy's February 27 email replaced them (24 hours, drop to second, or insurance needed before booking).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
