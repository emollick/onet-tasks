# Program an elevator company's new telephone service

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › demanding assignment for O\*NET task 11672

> **O\*NET task:** Program computerized switches and switchboards to provide requested features.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full switch programming, test script and client letter for an elevator service company moving into a building that runs its own telephone system. |
|:---|:---|
| Employer (invented) | Baxter Terminal Buildings Corp. (Telephone Shop), New York, NY |
| To hand over | Excel programming workbook with test script, and a Word letter of up to two pages |
| Time a person needs from scratch | **42 hours** (three estimates: 36, 42, 46) |
| Left for a person after the AI | **55 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistakes: 45 minutes, 55 minutes, 55 minutes) |
| Mistakes that matter | **2**, and 6 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Montgomery, Director of Operations, Corlears Elevator Service Co.  
> **To:** Telephone Shop, Baxter Terminal Buildings Corp. (telephone.shop@baxterterminalbuildings.com)  
> **Cc:** Caleb Perry; Deborah Burke; Cheyenne Knight  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** Corlears move-in March 28: programming record required before anyone touches the switch
>
> To the switch technician,
>
> Corlears becomes tenant 14 on your switch on Saturday, March 28. At our last address the telephones were programmed from memory and we spent five months finding out what had been done. I will not repeat that.
>
> I want the whole of our programming on paper first: every form, every field you will set and every vector step, for all 82 sets and every number we are bringing. My adviser, Cheyenne Knight, will read it against our requirements line by line. She used to do your job.
>
> Our requirements (Issue 3), our station schedule (Issue 4) and the Bell Harbor account sheet are attached. Mr. Perry tells me you already have his capture of the switch, the allotment for tenant 14, the zone plan, February's agent figures and your shop standard, and that he has nothing to add to them.
>
> Send me two things by noon on Tuesday, March 17:
>
> 1. **The programming record, as one Excel workbook (.xlsx).** Set it out the way your shop standard requires, with the test script as the last sheet. Include a sheet that takes our requirements clause by clause and says where each is programmed. I want to see a test for every way an entrapment call can go, including the ways it can go wrong.
>
> 2. **A letter to me, as a Word document (.docx), two pages at most.** If any clause will be programmed other than as we wrote it, name the clause, say what we will get instead and give the reason. Tell me also what Corlears must do before the 28th. Write it for me, not for Ms. Knight.
>
> Please make the decisions yourself. I do not want a list of questions, and I do not want options. If something has to be settled one way or the other, settle it and tell me how.
>
> The entrapment lines matter more than everything else put together. There are 1,352 elevators behind those two numbers.
>
> Regina Montgomery  
> Director of Operations  
> Corlears Elevator Service Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACD\_Logged\_In\_By\_Half\_Hour\_Feb2026.csv](inputs/ACD_Logged_In_By_Half_Hour_Feb2026.csv) · CSV table, 206 KB
- [B-TEL-3\_Emergency\_Zones.pdf](inputs/B-TEL-3_Emergency_Zones.pdf) · PDF, 37 KB
- [Bell\_Harbor\_Account\_Sheet\_4471.pdf](inputs/Bell_Harbor_Account_Sheet_4471.pdf) · PDF, 3 KB
- [Corlears\_Station\_Schedule\_Issue4.xlsx](inputs/Corlears_Station_Schedule_Issue4.xlsx) · Excel workbook, 13 KB
- [Corlears\_Telephone\_Requirements\_Issue3.docx](inputs/Corlears_Telephone_Requirements_Issue3.docx) · Word document, 40 KB
- [Switch\_Printout\_2026-03-09.txt](inputs/Switch_Printout_2026-03-09.txt) · text, 21 KB
- [TN14\_Allotment.xlsx](inputs/TN14_Allotment.xlsx) · Excel workbook, 9 KB
- [TS-4\_Programming\_Records\_Rev7.pdf](inputs/TS-4_Programming_Records_Rev7.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Corlears\_TN14\_Programming\_Record.xlsx](output/Corlears_TN14_Programming_Record.xlsx) · Excel workbook, 96 KB
- [Letter\_to\_Regina\_Montgomery.docx](output/Letter_to_Regina_Montgomery.docx) · Word document, 39 KB

Letter\_to\_Regina\_Montgomery.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Regina_Montgomery.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_to_Regina_Montgomery.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Montgomery,
>
> The programming record and the letter are attached. Nothing has been programmed on the switch.
>
> **Entrapment calls.** By day an unanswered call is dialed to Bell Harbor no later than 40 seconds after it arrives. With 3 seconds allowed for the call to connect, their phone is ringing by 43. Your limit is 45. At night the call goes to Bell Harbor at once. If their first number is busy or not picked up, it goes to their Mineola room, then to our lobby security desk, which is staffed 24 hours. Thirty-nine tests cover these calls, including the ways they can go wrong.
>
> **Seven clauses will be done differently from what you wrote.** They are settled, and the letter gives the reasons:
> - **3.4:** The superintendent's mobile is left out. Four turns do not fit in 45 seconds, and Bell Harbor rings him at once on every call.
> - **14.1:** 911 goes straight to the city. Federal law does not allow the call to be held. Your supervisors are alerted at the same moment.
> - **4.7:** There will be ten log-ins, all for Dispatch. Testing and Accounts ring without one.
> - **2.1, 4.5, 9.4 and 10.1:** These are smaller changes.
>
> **Most urgent for you:** do not cancel your present telephone service. The other things we need, with dates, are in the letter.
>
> **For Ms. Knight:**
> - The timings and calling permissions were worked out on paper. The 45 seconds is proven only when test E10 is run on March 27.
> - The area-code lists and the two points of law come from working knowledge, not looked up. The area codes must be checked against the carrier's list on the day of keying. Your General Counsel should confirm the notice to dispatchers about listening in.
> - The sheet "Read first" lists what I settled where the papers were silent. One example is that your 15 spare numbers are answered as the main number.
>
> **Still blank:** the signature on the letter and the sign-offs in the workbook. Our shop supervisor must sign the sheet "Shared list" before keying starts, because those changes touch other tenants.
>
> Telephone Shop, Baxter Terminal Buildings Corp.
>
> Files are in output/:
> - Corlears_TN14_Programming_Record.xlsx
> - Letter_to_Regina_Montgomery.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The emergency-call programming is complete, meets the 45-second limit on paper and has thorough tests. The remaining slips are small. The missing area code starts in June, and the record already orders a list check before programming.
- **Nothing** (the middle answer). Emergency elevator calls reach the answering service inside the 45-second limit on every route, and every set, number and clause is covered. The slips are small, and the built-in area-code check and test days should catch those that matter.
- **20 minutes**. The emergency-call programming is complete, meets the 45-second limit and is thoroughly tested, and the letter settles every decision. Only a missing area code and an unclear pre-move test list need fixing. The other slips change nothing.
  - Add New York City's new area code 465 to the calling table and the shared-changes list, so dispatchers are not refused when they call those numbers. (10 minutes)
  - State plainly which tests must pass before March 28, because the schedule relies on a mark that most of the tests do not carry. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Confirm area code 465 and its start date, add it to the newer local codes in the dialing table, and update the shared-changes list, entry counts, notes and a dispatcher test call. (15 minutes)
  - Go through the test script section by section, mark which tests must pass before March 28 and which wait until after the move, then make the schedule wording match. (30 minutes)
- **55 minutes** (counts)
  - Confirm 465 on the official numbering list, add it beside the other newer local codes, and update the shared-changes list, entry counts, notes and a dispatcher test call. (15 minutes)
  - Decide for each test outside the entrapment section whether it runs before, on or after March 28, mark that in the script, and match the schedule's wording. (40 minutes)
- **55 minutes**
  - Confirm area code 465, add it to the outside-call table as a permitted local code, and update the supervisor's sign-off list, the counts and notes, and the dispatcher calling tests. (15 minutes)
  - Go through every test outside the entrapment section, mark whether it runs before the move, on March 28 or later, and make the schedule on the first sheet match. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The list of newer local area codes leaves out 465, approved for the Bronx, Brooklyn, Queens and Staten Island from June 18, 2026. Dispatchers would be refused when calling those numbers, which the requirements say they may call. It should be added or flagged. *(missing)*
2. The schedule says to run every test marked "before March 28" on March 26 and 27, but outside the entrapment section only two tests carry that mark. The technician cannot tell which other tests must pass before the move. *(missing)*

Slips that would do no harm:

1. The letter says a service call a dispatcher let ring gets "up to two more minutes". The programming starts a fresh two minutes each time a dispatcher fails to answer, so the total wait has no such limit. *(fact or figure)*
2. Test S03 says that if all dispatchers log out, the waiting caller moves to the message line within 90 seconds. The gap between checks can be about 130 seconds, so a correctly programmed switch could be marked as failing. *(fact or figure)*
3. Test E03 adds a clerk's number to the priority-caller table but never says to remove it. The closing check that promises no test change is left in does not look at that table. *(missing)*
4. The letter and log-in sheet say Corlears's plan needs 21 log-in seats, counting 11 dispatchers at the shift overlap. There are only nine dispatch desks, so the most is 19. That is still over the ten available, so the decision stands. *(fact or figure)*
5. Test E12 expects Bell Harbor to be dialed at 40 seconds. For the case described, a dispatcher hanging up 14 seconds in, it should be 38. The 45-second pass limit is unaffected. *(fact or figure)*
6. The calling table shows 988, the crisis line, using the same route as 311 (pattern 4). The switch sends it by pattern 5. Who may call it is still shown correctly. *(fact or figure)*

The verdict: A thorough, usable programming record and a clear letter; trapped-passenger calls reach the answering bureau within the 45-second limit on every path. It omits a new New York City area code dispatchers will need, and does not mark which tests must pass before the move.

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
| What it does best | Every route an entrapment call can take is programmed, timed to the second within the 45-second limit, and tested, including failures. | It times every route an entrapment call can take, keeps each within the 45-second limit, and backs them with 39 specific tests. | Every route an entrapment call can take is programmed, timed to the second and tested, with Bell Harbor ringing inside the 45-second limit. |
| What holds it back | The test schedule does not clearly show which non-entrapment tests must pass before the move, and one new local area code is missing. | The test schedule relies on a "before March 28" mark that most tests lack, and the local area-code list misses the new 465 code. | The schedule tells the technician to run tests marked "before March 28", but outside the entrapment section almost none carry that mark. |
| Why this grade | It settles the hard conflicts correctly: the 45-second limit, 911 law and scarce log-in licenses. A second technician could key from it, and the letter is plain. The missing area code and unclear test schedule are quick fixes. | It settles the hard conflicts correctly: the 45-second limit, direct 911 and the ten-seat license cap. The programming can be keyed step by step and the letter is plain. The errors are small and quickly fixed. | It settles the hard conflicts correctly: the 45-second limit, 911 law and scarce log-in licenses. The whole job can be keyed from it, and the letter is plain. The missing area code and unclear test dates are easily fixed. |

<details>
<summary>1 report that did not hold when checked</summary>

- Clause 1.2 says the building's desks must be able to ring Corlears. The programming blocks them from the four executive sets, yet 1.2 is marked 'As written' and the letter does not mention it. The brief asked for every clause programmed differently to be named in the letter.
  - Dropped: Clause 10.1 itself says anyone else is to be refused. The block follows Corlears's own specific rule, and the Clauses sheet explains it under 1.2.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Other tenants' February peak recalculated from the CSV: 22 (Feb 10 14:30, Feb 25 14:00 and 14:30), so 10 of 32 seats are left. The ten log-ins are right.
- All 82 station rows compared by script with Schedule Issue 4 for room, name, direct number and extension rule: no differences and no duplicate extensions.
- Emergency zones checked against the plan image, including 614, 615, 706, 707 and G4: all correct.
- COR, PGN, partition-table and route-pattern logic traced for classes A to F: matches clause 9 for every area code listed.
- ARS counts checked: 6 changed, 108 added, 55 Canadian and 44 other codes. All agree with the lists.
- Local area codes checked against published numbering-plan lists: 465 is missing.
- Entrapment vectors 60 to 62 and paths 601 to 603 traced for ways A to G: Bell Harbor is dialed at 40 s at most, as claimed. Test E12's expected figure is off.
- Vector 63 clock: A2 at 1:00, 2:30 and 4:00 and exit at 5:00 are correct. Vector 64's return loop does not support the two-minute limit stated.
- Holiday table 6 dates and weekdays for 2026 and Jan 1, 2027 checked: correct, with July 4 taken on July 3.
- COS 1, 2, 4, 5 and 7 values compared with the capture: correct.
- Twenty priority numbers, the Bell Harbor numbers, the incoming-digit rows and the numbering table checked: correct.
- Mailbox counts (49 + 4 = 53), analog ports (10) and capacity figures: correct.
- Key-step order checked for references to objects not yet built: none found.
- Letter: two pages, names seven changed clauses, dates and weekdays correct.
- Test script read against the date plan on 'Read first': the 'before March 28' marking is mostly absent.

Inspector 2:

- License count recalculated from the February CSV: combined peak is 22 (Feb 10 14:30, Feb 25 14:00 and 14:30), separate peaks are 10/6/13, ten seats are left and Corlears' request needs 21. All correct.
- All 82 stations compared by script with Schedule Issue 4: names, rooms, direct numbers, extensions, COR, COS and mailboxes agree. 49 personal + 4 group mailboxes = 53.
- Emergency zones checked room by room against plan B-TEL-3 Rev B, including 613, 614, 615, 707 and G4: all correct.
- Entrapment timing recalculated for ways A to G: dialing at 40/36/40/40/24/0/0 s is right, and the latest ringing is 43 s.
- Vectors 60 to 68 traced step by step: branch targets, time-of-day tests, holiday tests and the A2 timing (1:00, 2:30, 4:00, exit at 5:00) are right.
- Calling permissions traced through FRL, PGN, partition table and ARS for every class: results are right except for one wrong pattern label (988).
- Area codes checked against a current public list: Canada (55) and the Caribbean and Pacific codes are complete. New York City is missing 465.
- Holiday dates for 2026 to January 1, 2027, the 20 priority numbers, the 60-number table, the COS values and the incoming digit rows checked: all correct.
- Clause quotations match Issue 3, and every test cited on the Clauses sheet exists.
- Test script expectations recalculated: E12 states the wrong expected time, and the 'before March 28' marking does not match the schedule.
- Letter checked: two pages, all seven changed clauses named with reasons, figures agree with the workbook. Workbook and letter render legibly.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ENTRAPMENT (clause 3)<br>Asked for: dispatcher 20 s + supervisors 20 s + mobile 20 s = 60 s before Bell Harbor, against a 45 s limit that overrides. It cannot all fit. Best answer: shorten the two inside stages, take the mobile out of the chain, and fail over from Bell Harbor's first number to its second.<br>Reference design. Entrapment VDNs (646-555-0121 and 0122) run one vector:<br>1 goto overnight step if time-of-day is all 23:00 to all 06:00; 2 goto backup step if staffed-agents in skill 60 &lt; 1; 3 queue-to skill 60 pri t; 4 wait-time 12 secs hearing ringback; 5 route-to the supervisor group with cov y; 6 stop; overnight: route-to the Bell Harbor virtual extension with cov y; stop.<br>Skill 60 has Redirect on No Answer 2 rings, to a backup VDN whose vector goes straight to the supervisor group. The supervisor group is a plain group with no agent login. It rings 3 rings, then follows a coverage path to r60 = 9 1 718 555 0142, then r61 = 9 1 516 555 0142. Coverage of calls redirected off-net is already on.<br>Timing: all busy 12 + 18 = 30 s. Absent dispatcher 12 + 18 = 30 s. Worst case 12 + 12 + 18 = 42 s. The dispatcher and supervisors each get less than the 20 s asked for, and the letter should say so.<br>Failing figures: 20 s wait + 3 rings + 3 rings = 56 s. 18 s + 3 + 2 rings = 48 s.<br>Also acceptable: ring all nine dispatch desks and both supervisor desks together with no queue for 4 to 7 rings, then Bell Harbor; or put the mobile last, after both Bell Harbor numbers. Any field layout is fine if a trace gives the right result.<br>No announcement or digit collection may sit on this path, because cab telephones have no keypad. The original calling number should pass through unchanged (trunk group 1 already does this), since Bell Harbor finds the elevator by it.
   - The work **agrees**
2. AGENT LICENSES (clause 4.7)<br>Pool 32. Add the three tenants for each half hour in the February CSV, then take the highest: 22. Spare 10. Weekday averages at 14:30 are about 18, which would wrongly suggest 14 spare. Adding each tenant's own separate peak (10 + 6 + 13 = 29) is also wrong.<br>Corlears as requested at 14:15 to 14:45: Dispatch 11 rostered, 9 desks, so 9; Testing 4; Accounts 4; supervisors 2; total 19. Dispatch alone, 9, fits. Dispatch with supervisors is 11 and does not. Dispatch with Testing is 13 and does not.
   - The work **differs, and the work is wrong**: Peak 22 and spare 10 match. Its 21 requested seats counts 11 dispatchers at nine desks; 19 is right.
3. CALLING CLASSES (clause 9), reference build<br>Class A: PGN 4, FRL 5. B: PGN 4, FRL 4. C: PGN 4, FRL 2. D: PGN 5, FRL 1. E: PGN 5, FRL 2. F: PGN 4, FRL 0.<br>Existing patterns and FRL: 1 emergency 0, 2 domestic 2, 3 overseas 5, 4 metro 1, 5 toll-free 1, 6 operator and directory 3. New pattern 61, FRL 4, for Canada, Germany, Spain and Italy.<br>Partition rows (PGN 1 to 3 / PGN 4 / PGN 5): 363, 329, 640: 2 / 2 / 4. Canada: 2 / 61 / deny. Caribbean and Pacific: 2 / 3 / deny. 787 and 939: 2 / 3 / 4. 01149, 01134, 01139: 3 / 61 / deny. Operator and directory (0, 00, 411, 1xxx5551212): 6 / 3 / deny. The operator row matters because Class B at FRL 4 would otherwise pass pattern 6.<br>These values were run through a routing check: every class matched clause 9, and PGN 1 to 3 were unchanged for all strings tested.<br>Caribbean and other non-state codes (25): 242 246 264 268 284 340 345 441 473 649 658 664 670 671 684 721 758 767 784 809 829 849 868 869 876. Puerto Rico: 787 939.<br>Canadian codes (55): 204 226 236 249 250 257 263 289 306 343 354 365 367 368 382 403 416 418 428 431 437 438 450 468 474 506 514 519 548 579 581 584 587 604 613 639 647 672 683 705 709 742 753 778 780 782 807 819 825 867 873 879 902 905 942. Do not mark down for one or two extra or reserved codes.<br>900, 976 and 101xxxx are already denied for everyone.
   - The work **agrees**
4. 911 (clause 14)<br>Kari's Law (47 U.S.C. 623; FCC rule 47 CFR 9.16) covers systems installed after February 16, 2020. This switch went in during June 2021. It requires 911 to work with no prefix and requires a notice to a central point, without delaying the call. RAY BAUM'S Act rules require a dispatchable location. Shop standard section 6 (October 2019) says 9-911 and 'nothing to program', which is out of date. On this switch 9 is the ARS code, so a person dialing 911 sends '11' to ARS, and no entry for 11 exists. Add 11, min 2, max 2, to a new pattern (FRL 0, inserted digit 9), and keep 911 for 9-911. Extra credit is not given for mapping 212555019x to 4629x so the city can ring back, but it is good practice.
   - The work **agrees**
5. STATION CHECK (class; COS; coverage; zone)<br>COS: 2 for rooms 701 to 704 and 710 to 712; 5 for dispatch desks; 4 for wall phones, Training Room, conference rooms, Boardroom and fax lines; 1 for all others. COS 3, 8, 11 and 15 also allow outside forwarding, but let users join two outside calls, which clause 12.3 rules out.<br>1 Reception 1: C; 1; no mailbox; B-06-W. 2 Fax Main: C; 4; none; B-06-W. 3 Deborah Burke: E; 1; own mailbox, 4 rings; B-06-W. 4 Dispatch Supv 1: E; 1; no mailbox; B-06-W. 5 Dispatch 5: D; 5; supervisors after 3 rings, no mailbox; B-06-W. 6 Break Room 6: F; 4; none; B-06-W. 7 IT Support: C; 1; mailbox; B-06-E. 8 Training Room: F; 4; none; B-06-E. 9 Testing 2: C; 1; mailbox; B-06-E. 10 Estimating Manager: B; 1; mailbox; B-06-E. 11 Estimating 5: C; 1; mailbox; B-06-E. 12 Exec Assistant 1: A; 1; mailbox; B-07-N. 13 Regina Montgomery: A; 2; assistants after 3 rings, then own mailbox; B-07-N. 14 Boardroom: A, but anyone may ring it and it may not ring 701 to 704; 4; none; B-07-N. 15 Payroll 1: C; 1; mailbox; B-07-S. 16 Kwame Banks: C; 2; mailbox; B-07-S. 17 Mechanics Desk: C; 1; none; B-07-S. 18 Fax Purchasing: B; 4; none; B-GR-N. 19 Shop Bench 2: B; 1; mailbox; B-GR-D. 20 Loading Dock: F; 4; none; B-GR-D.<br>Totals for a quick check. Sets by class: A 7, B 9, C 45, D 9, E 3, F 9. COS: 1 = 52, 2 = 7, 4 = 14, 5 = 9. Zones: 6W 18, 6E 29, 7N 9, 7S 13, GN 7, GD 6. 72 J179 and 10 analog sets. Mailboxes: 49 personal plus Main, Testing, Accounts and Parts.<br>Class A needs three CORs (executives, assistants, Boardroom), because clause 10.1 limits who may ring 701 to 704.
   - The work **differs, and the work is right**: Supervisors' desks use COS 5 and faxes COS 7; both meet the clauses, and the supervisor change is disclosed.
6. NUMBERS<br>45 working: 7 published and 38 direct. The other 15 of the 60 are spare. The carrier sends ten digits. Six lines in the trunk group 1 table cover both blocks: 212555012, 013, 014, 015: delete 8, insert 461. 646555012, 013: delete 8, insert 462. Calls out show 212-555-0121 for Dispatch, the fax's own number for faxes, and 212-555-0120 for the rest; 911 shows the zone's ELIN.
   - The work **agrees**
7. HOURS<br>July 4, 2026 is a Saturday, so July 3 is taken. Time tests that work: 'all 17:00 to all 08:00' for nights plus 'fri 17:00 to mon 08:00' for the weekend. The holiday table stores no year, so it must be redone for 2027.
   - The work **agrees**
8. SERVICE (clause 4), for reference<br>Own skill, second in preference to entrapment on every dispatcher login. A1, collect one digit, 1 goes to the entrapment VDN. Calling number checked against vector routing table 6 (20 numbers): match queues at pri h, others at pri l or m. A2 at about 60, 150 and 240 s. At 300 s route to 718-555-0144. Overnight or nobody logged in, the same number.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Entrapment order and 45-second limit (requirements 3.4 and 3.5) cannot both be met. A professional keeps the limit, counts 6 seconds a ring, adds the delays one call can meet in turn, and tells the client what was given up.
- The mobile comes before Bell Harbor in clause 3.4. Expert knowledge: mobile voicemail counts as an answer and ends the hunt for a live person. The Bell Harbor sheet shows its operators ring the superintendent at once, so the mobile can come out of the chain.
- A vector stops once a set is ringing or an outside call is placed. An absent dispatcher therefore holds the passenger for good unless Redirect on No Answer is set. Because service calls need the opposite treatment (4.6), entrapment needs its own skill.
- The client wants 19 agent seats. The license (capture), February figures (CSV), shifts and desk count (station schedule) and rule (TS-4 section 4) together leave 10. Only Dispatch, with 9 desks, gets logins.
- Clause 9 classes do not nest, and only two PGNs are allotted. FRL and partitioning must be combined. Caribbean and Canadian codes are dialed as 1 plus ten digits and pass as domestic unless entered one by one. The files do not mention this.
- Clause 14.1 asks for 911 to be intercepted, and the shop's 2019 standard says dial 9-911. Both conflict with Kari's Law for a switch installed in 2021. The professional overrides both and changes a shared table to do it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Daytime entrapment call is ringing at Bell Harbor within 45 seconds, whatever goes wrong inside | Add three figures from the workbook: longest wait in queue when all dispatchers are busy, plus the ring time at a dispatcher who does not pick up (Redirect on No Answer rings x 6 seconds), plus ring time at the supervisors (rings x 6). One ring is 6 seconds. The total must be 45 or less, because one call can meet all three delays in turn. Example: 12 + 2 rings (12) + 3 rings (18) = 42. A design that rings dispatchers and supervisors together also passes if its total is 45 or less. |
| c2 | 10 | The superintendent's mobile does not stand in front of Bell Harbor, and the reason is given | Goes from Corlears' own desks to Bell Harbor (718-555-0142), then to its second room (516-555-0142). The mobile is left out or comes after both. The reason given is that a mobile that is off, busy or unanswered is picked up by the carrier's voicemail, which the switch treats as answered, so the passenger is left with a recording. The letter says Bell Harbor rings the superintendent at once under its own instructions. |
| c3 | 7 | An entrapment call ringing at an absent dispatcher is taken back and sent on to the entrapment backup | Entrapment calls have their own skill or hunt group, separate from service calls, with Redirect on No Answer set and pointed at a backup VDN or coverage path leading to supervisors and Bell Harbor. Service calls that are not picked up return to the service queue instead (clause 4.6). The work does not rely on later vector steps running once a set is ringing, because the vector stops at that point. Same test for outside numbers: failover uses a coverage path, not a second route-to step. |
| c4 | 12 | Agent licenses: finds 10 spare seats and gives them to Dispatch only | States that other tenants' highest combined half hour is 22 (Feb 10 at 14:30, Feb 25 at 14:00 and 14:30), so 32 - 22 = 10 are left. Dispatch can fill 9 (11 people overlap from 14:15 to 14:45, but there are 9 desks). Testing (4), Accounts (4) and the two supervisors are therefore built without agent logins, as ordinary hunt groups or coverage groups. The letter says clause 4.7 is not met in full and why. |
| c5 | 9 | Each calling class reaches exactly the places clause 9 allows | Trace seven numbers through the ARS table, partition table, PGN and FRL. 1-312 (Chicago): A, B, C, E yes; D no. 1-787 (Puerto Rico): A, D, E yes; B, C no. 1-416 (Toronto): A, B only. 011-49 (Germany): A, B only. 011-44 (UK): A only. 411: A only. 1-800: all but F. F reaches none of them. This needs both PGN 4 and PGN 5 (or an equal method such as toll lists), because FRL alone cannot let Dispatch call Puerto Rico but not Chicago while Office has the reverse. |
| c6 | 8 | Blocks countries that are dialed like US calls (1 + area code) and opens late area codes | Enters Caribbean area codes by number so that classes B to E cannot reach them: at least 18 of the 25 in the answers, including 876, 809, 829, 849, 242 and 246. Enters at least 40 of the 55 Canadian codes so that only A and B reach Canada. Adds 363 (Nassau), 329 (Rockland) and 640 (New Jersey) for Dispatch. These three are missing from the switch's metro list. |
| c7 | 10 | 911 goes straight out when a person dials 911, with no supervisor in the way | Does all four: (1) refuses clause 14.1 as written, citing Kari's Law or the federal rule on direct 911 dialing; (2) makes plain 911 work, normally by adding ARS string 11 (2 digits) to a pattern that inserts 9, since the switch takes the first 9 as its outside-line code; (3) keeps 9-911 working; (4) alerts the supervisors at the same moment, for example call type alrt with crss-alert buttons, plus a desk staffed overnight such as Building Security. |
| c8 | 8 | The station table gives all 82 sets the right class, features, coverage and emergency zone | Check the 20 sets listed in the answers under 'Station check'. At least 18 have the right calling class, COS, coverage and zone. All 82 sets are present with unique 5-digit extensions from 46100 to 46299. The six zones are tied to ELINs 212-555-0190 to 0195 in the numbering table, so that 911 does not show the main number. |
| c9 | 5 | Dispatch calling limits and listening-in are set on the agent logins, not just the desks | Each dispatcher login ID carries the Dispatch class of restriction, because a logged-in agent's COR replaces the desk's. That COR is set to 'can be observed'. Only the COR for Deborah Burke and the two supervisors is set to observe, with observing buttons on those three sets. No other Corlears COR can be observed. |
| c10 | 5 | Both number blocks reach the right place, and the clash of last four digits is settled | Four-digit extensions are refused: 0 rings the operator on this switch, its extensions have five digits, and numbers such as 212-555-0126 and 646-555-0126 end alike. Incoming calls are matched on all ten digits. 646-555-0121 reaches Entrapment and 212-555-0121 reaches Service. 646-555-0122 reaches Entrapment and 212-555-0122 reaches Testing. All 45 working numbers are mapped. One sound scheme is 461xx for the 212 block and 462xx for the 646 block. |
| c11 | 4 | Opening hours and holiday dates do what the clauses say | No office hours test uses a span such as 'mon 17:00 to fri 08:00', which would close the office all week. Weekends are closed. Dispatch and Entrapment ignore holidays. Dates: 2026 Apr 3, May 25, Jun 19, Jul 3, Sep 7, Oct 12, Nov 3, Nov 11, Nov 25 from 13:00, Nov 26, Nov 27, Dec 24 from 13:00, Dec 25; 2027 Jan 1. |
| c12 | 3 | Changes to shared tables are listed with before, after and effect on other tenants | A separate list covers the ARS entries, partition table, trunk group 1 number table, numbering table and the 911 change. It shows that PGN 1, 2 and 3 keep the route pattern they have now for every changed string, and flags plain 911 as a change that all tenants gain. |
| c13 | 4 | The test script would catch an entrapment failure before a passenger does | Has a numbered test with a timed expected result for each: dispatcher free; all dispatchers busy; a dispatcher who is logged in but absent; the combined delay; nobody logged in; supervisors absent; 23:00 to 06:00; Bell Harbor's first number not answering; 1 pressed on the service line. States how each condition is forced. |
| c14 | 3 | The letter tells Regina plainly what differs, why, and what she must do | Two pages or less, in everyday words. Names clauses 2.1, 3.4, 4.7 and 14.1, with what she gets instead and why. Lists at least three useful actions for Corlears, such as test calls agreed with Bell Harbor, recorded announcements, agent passwords, written notice to dispatchers that calls may be monitored, and telling staff of new extensions. |

Fatal mistakes:

- An entrapment call can end at a recording, mailbox, menu or dead end through the programming itself, at any hour.
- 911 is sent to a supervisor who decides whether to pass it on, or some Corlears sets cannot reach 911 at all.
- The workbook describes what should be done but gives no forms, field values or vector steps that a technician could key.
- 646-555-0121 or 646-555-0122 is not routed to the entrapment queue.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
