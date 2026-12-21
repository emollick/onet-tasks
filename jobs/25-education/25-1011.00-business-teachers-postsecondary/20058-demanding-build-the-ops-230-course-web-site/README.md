# Build the OPS 230 course web site

[All jobs](../../../README.md) › [Education](../../README.md) › [Business Teachers, Postsecondary](../README.md) › demanding assignment for O\*NET task 20058

> **O\*NET task:** Develop and maintain course Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an eight-week inventory course web site with corrected self-checks, an interactive stock model and dates for two time zones, plus a one-page note to the dean. |
|:---|:---|
| Employer (invented) | Talleyrand Institute of Port and Maritime Business, Jacksonville, FL |
| To hand over | One .zip holding a static web site (opens from index.html) and a one-page covering note in Word or PDF |
| Time a person needs from scratch | **45 hours** (three estimates: 45, 45, 45) |
| Left for a person after the AI | **9 minutes**, so 99.7% of a person's time is saved (three judges: 8 minutes, 9 minutes, 9 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Chat: OPS 230 course site**
>
> **Members:** Guadalupe Luna (Dean of Academic Affairs), Harold Singh (Web and Learning Systems), Mark Fox (Instructor, OPS 230)
>
> **Tuesday, February 10, 2026**
>
> **Guadalupe Luna, 9:04 AM**  
> Good morning, Professor Fox. Thank you for agreeing to teach OPS 230 in Spring Term B, which opens on March 2. I should be grateful if you would build its course web site. Professor Jenkins's fall site, your approved course pack and the other papers you will need are in the folder.
>
> **Guadalupe Luna, 9:08 AM**  
> Please include a home page, a dated schedule, a page for each of the eight modules, the course policies, a formula sheet and a practice area. Some students attend from Jacksonville and some from San Juan, so kindly give times for both.
>
> **Guadalupe Luna, 9:13 AM**  
> The practice area matters most to me. In the fall, the self-checks told students only that they were incorrect. Please carry all twelve across, and use the fall attempt log to improve them. Where four or more students gave the same wrong answer, anyone who gives it now should be told, in a sentence or two, what they probably did. Each item should also offer a full worked solution. You may amend an item if you see good cause.
>
> **Guadalupe Luna, 9:17 AM**  
> For Module 5, I should also like an interactive reorder-point explorer. The student sets average daily demand and its standard deviation, average lead time and its standard deviation, the cycle service level and the order quantity. The page then shows the safety stock, the reorder point and a picture of stock over time.
>
> **Harold Singh, 9:26 AM**  
> Good morning, all. Please send the site as one .zip file by Friday, February 20, and I shall publish it as it stands. Students aboard ship will use the same files with no connection, opened directly from a USB drive. The publishing standard is in the folder.
>
> **Guadalupe Luna, 9:31 AM**  
> Liam Silva in my office will bring the site forward each term. He is careful with a text editor but is not a programmer, so please arrange the dates and the practice items with him in mind.
>
> **Guadalupe Luna, 9:34 AM**  
> With the site, please send me a covering note of no more than one page, in Word or PDF. It should say what you changed from the fall and why, and what any of us must do before the course opens or while it runs. Thank you.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [academic\_calendar\_2025-26.pdf](inputs/academic_calendar_2025-26.pdf) · PDF, 5 KB
- [email\_hanson\_student\_services\_2026-02-06.eml](inputs/email_hanson_student_services_2026-02-06.eml) · email, 1 KB
- [email\_rahman\_san\_juan\_2026-02-05.eml](inputs/email_rahman_san_juan_2026-02-05.eml) · email, 2 KB
- [ops230\_fall2025\_site.html](inputs/ops230_fall2025_site.html) · web page, 10 KB
- [ops230\_media\_register.xlsx](inputs/ops230_media_register.xlsx) · Excel workbook, 32 KB
- [ops230\_selfcheck\_log\_fall2025.csv](inputs/ops230_selfcheck_log_fall2025.csv) · CSV table, 49 KB
- [ops230\_spring2026\_course\_pack.docx](inputs/ops230_spring2026_course_pack.docx) · Word document, 43 KB
- [talleyrand\_logo.png](inputs/talleyrand_logo.png) · picture, 567 KB
- [web\_publishing\_standard\_wls-07.pdf](inputs/web_publishing_standard_wls-07.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ops230-covering-note.docx](output/ops230-covering-note.docx) · Word document, 38 KB
- [ops230-spring-b-2026.zip](output/ops230-spring-b-2026.zip) · ZIP archive, 103 KB

ops230-covering-note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ops230-covering-note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dean Luna, the OPS 230 site is ready for Mr. Singh to publish. It also runs from a USB drive with no connection. The homework is word for word as approved, and your one-page covering note in Word is with it.
>
> **To do, by date**
>
> | By | Who | What |
> |---|---|---|
> | Now | Singh | Take down the fall page if it is still public. It shows a Teams passcode and two named students' midterm marks. |
> | Feb 23 | Fox | Ask Karen Rahman to keep the San Juan training room open until 9:00 pm on March 3 only. That session runs 7:30 to 8:45 pm there, and the floor locks at 8:15. |
> | Mar 2 | Fox | Set up the Moorings folders "Module 1" to "Module 8" and "Live Sessions", and put the Teams details in the last. |
> | Mar 2 | Singh | Try the video and Moorings links, and the pages with a screen reader. The site was tested only in Chrome, offline. |
> | Mar 26 | Fox, Singh | Request reviewed captions for video V13. The site does not link to it until they are ready. |
> | Mar 27 | Fox | Agree examination arrangements with students aboard ship. A three-day voyage could cover the whole midterm. |
> | Mar 30 | Luna, Fox | Decide on the 42-page Module 5 chapter. It needs the publisher's permission and a copy a screen reader can read. |
> | Next term | Silva | Edit `course-dates.js`, then open `staff-check.html`, which tests it. |
>
> **Changed from the fall**
> - **Self-Check 6:** the answer key was wrong (1,232 instead of 616). All 21 students who found 616 were told it was wrong.
> - **z-values:** the fall table was for two-sided intervals, and 34 of 46 students used it. It is corrected. You may wish to ask whether fall homework and examinations were marked from it.
> - **Marking:** the 2% margin passed wrong methods. On Self-Check 7, 36 of 44 students were marked right, but only 11 were. Answers must now be right within rounding, and \$ signs and commas are accepted.
> - **Feedback:** each of the 32 wrong answers that four or more students gave now has its own explanation. Every item has a full worked solution.
> - **Amended items:** Self-Check 9 has new figures, because its solution would have given away Homework 4, question 2. Self-Check 11 now says "working days". Items 4 and 12 have small clarifications.
> - **Explorer:** it can work out the figures in Homework 3, so marks there should rest on the working shown.
> - **Dates:** Homework 3 is due Monday, April 6, because its Sunday falls in the spring recess.
> - **Videos:** V08 replaces V07, whose captions are unchecked. V11 replaces V10, whose license ends before Module 6.
>
> **Departures**
> - **Course pack:** the Teams details and the Module 5 chapter are not posted, because the site is public.
> - **Publishing standard:** white lettering on the standard teal and gold fails its own accessibility rule. Links and buttons use a darker teal, and lettering on gold is dark.
>
> Files are in /work/output:
> - ops230-spring-b-2026.zip
> - ops230-covering-note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The website is sound and can be published as it stands. Two dates in the covering note's action list fall too late: followed literally, students at sea could miss the midterm and a set reading would be missing.
  - In the covering note, move the date for agreeing exam arrangements with students aboard ship from March 27, when the midterm opens, to the first week or two of term. (4 minutes)
  - In the covering note, move the decision on the Module 5 chapter from March 30 to early March, leaving time for the publisher's permission and an accessible copy. (4 minutes)
- **9 minutes** (counts). The website is sound, complete and can be published as it stands. Only two deadlines in the covering note need changing, because anyone keeping to them would act too late to help students. The other faults are harmless.
  - In the covering note, move the date for agreeing exam arrangements with students aboard ship from March 27, when the midterm opens, to the first week or so of term. (4 minutes)
  - In the covering note, move the decision on the Module 5 chapter from March 30 to early March, leaving time for the publisher's permission and an accessible copy. (5 minutes)
- **9 minutes**. The website is accurate, works offline and can be published as it stands. Two deadlines in the covering note fall too late: anyone following them could leave students at sea without exam arrangements, or a module without its reading.
  - In the covering note, move the deadline for agreeing exam arrangements with students aboard ship from March 27, when the midterm opens, to the first week of term. (4 minutes)
  - In the covering note, move the decision on the Module 5 chapter from March 30 to late February or early March, leaving time for publisher's permission and an accessible copy. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The covering note gives March 27 as the date to agree examination arrangements with students aboard ship. The midterm opens that morning, and those students may already be at sea without a connection. It should be settled early in the term. *(reasoning or advice)*
2. The note sets the decision on the 42-page Module 5 chapter for March 30, the day that module opens. Publisher's permission and an accessible copy must still follow, so students will be sent to a folder without the reading. Decide weeks earlier. *(reasoning or advice)*

Slips that would do no harm:

1. The home page says recordings appear by noon 'Jacksonville time' only, though it promises both cities' times everywhere. For the first session, that is 1:00 pm in San Juan. *(missing)*
2. In the practice file, staff notes say how many fall students gave each wrong answer. Self-Check 9 has new figures, so its counts (21, 11 and 9) belong to the old question's answers, not the ones shown. *(fact or figure)*
3. The worked solution to Self-Check 4 is three cents out: ordering cost should be \$1,820.73, the total \$3,641.43 and the extra cost \$463.57, not \$463.60. The rounded answer of \$464 still stands. *(fact or figure)*

The verdict: A complete, accurate course site: dates, answer keys, wrong-answer feedback and the interactive explorer all check out. The covering note sets two deadlines too late, for examination arrangements with students at sea and for the Module 5 chapter; the other faults are small slips.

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
| What it does best | It finds and fixes the fall site's wrong answer key and wrong z-table, and explains all 32 common wrong answers with full solutions. | The practice area corrects the wrong answer key and z-values, and tells students what they probably did wrong on all 32 common errors. | It uses the fall log to find the wrong answer key, wrong z-table and loose marking, then explains each common mistake to students. |
| What holds it back | The covering note sets two actions, shipboard exam arrangements and the Module 5 chapter decision, for the very day they are already needed. | The covering note sets two deadlines too late: exam arrangements for students at sea, and the decision on the Module 5 chapter. | The note sets two action dates too late: arrangements for students at sea on midterm day, and the Module 5 chapter on its opening day. |
| Why this grade | The site is complete, works offline, handles both cities' times and is easy to update. It catches serious errors most instructors would miss. Two late dates in the note are easily moved forward. | The complete site works offline, gives both cities' times, and fixes serious fall errors most instructors would miss. Two late dates in the note need moving, but that takes a minute and the site itself is unaffected. | The site is complete, works offline and is easy to update. It corrects serious fall errors most instructors would miss. Two late dates in the note need moving, but that is a quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked all 12 self-check answers, worked solutions and 32 listed wrong answers: all figures are right.
- Regrouped the 838-row fall log: the 32 wrong answers given by four or more students are all covered, and the note's counts (21, 34 of 46, 36 and 11 of 44, 29) all hold.
- Ran every fall log entry through the new marker: \$ signs, commas, % and decimal forms are read correctly. Every common wrong answer gets its own message; Self-Check 9 has new figures, so its old entries no longer apply.
- Checked every date and both cities' times against the academic calendar, including the March 8 clock change and Homework 3 moving to April 6: all correct.
- Compared the homework, project and module text with the course pack: the homework is word for word.
- Compared videos, lengths, sizes and captions with the media register: V08, V11 and V13 are handled correctly.
- Explorer: z, safety stock and reorder point are right. About 3,000 simulated runs at 95% gave stockouts in about 5% of cycles. The pictures, words and table agree.
- Rolled the dates file forward to Fall B 2025 and Summer 2026 and put in typing slips: dates, holiday moves and warnings worked.
- Opened all 15 pages offline in Chrome at 1100 and 360 pixels: no script errors. Only the staff page runs over, by 2 pixels.
- Covering note is one page. The February 23 and March 26 lead times work out.

Inspector 2:

- Recomputed all 12 self-check answers and worked solutions from the question figures: all right, apart from a few cents of rounding in Self-Check 4
- Regrouped the fall attempt log by student: exactly 32 wrong answers were given by four or more students, and every one has its own message. The note's figures (21 students, 34 of 46, 36 against 11, 29 spoiled entries) all reproduce
- Typed about 60 entries into the practice page in Chrome, including \$ signs, commas, units, % and decimals: right and known wrong answers were all recognized correctly
- Checked every date and both cities' times against the calendar, the March 8 clock change, the spring recess and the rule on due dates: all correct, including Homework 3 on April 6
- Compared homework, project and module wording with the course pack: the questions match word for word
- Tested explorer z-values, safety stock and reorder points, the average and example pictures, and out-of-range entries: results correct, and about 5% of cycles run out at 95% with the starting figures
- Opened all 15 pages from disk with no connection at 360 and 1200 pixels: no script errors. Printed six of them to letter size: legible. Whole site is about 216 KB
- Simulated Liam Silva's edits (summer term, a fall term with a holiday on a live session, missing commas, stale deadlines): staff-check responded properly
- Checked video choices, caption status, license end date, logo proportions and the caption and room-notice lead times against the inputs: all consistent
- Looked for passcodes, student names and confidential adjustments on the public site: none found
- Covering note is one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SELF-CHECK ANSWERS (z = 1.645 at 95%, 2.05 at 98%; ordinary rounding is acceptable). Each wrong answer below was given by four or more students.<br>SC1: 2,400 x 18.50 x 0.22 = \$9,768. Wrong: 19,536 (full order, not the average); 44,400 (left out the 22% rate).<br>SC2: (720 + 960 + 3,400) / 250 = 20.3. Wrong: 8 (each item counted once); 13.9 (divided by 365).<br>SC3: square root of (2 x 26,000 x 85 / 3) = 1,214. Wrong: 4,205 (used 0.25 as the holding cost); 607 (used \$12 as the holding cost); 858 (left out the 2).<br>SC4: 4,105 at 2,000 cases less 3,641 at the EOQ = \$464. Wrong: 4,105 (total, not the extra); 1,179 (extra holding cost only; ordering cost falls by \$716).<br>SC5: 1.645 x 35 x 3 = 173. Wrong: 206 (z = 1.96); 518 (times 9, not its square root); 58 (ignored lead time).<br>SC6: 2.05 x 150 x 2 = 616 (615 to 618). Wrong: 1,232 (times 4, the old key); 699 (z = 2.33); 308 (ignored lead time).<br>SC7: 320 x 16 + 1.645 x 20 x 4 = 5,252. Wrong: 5,153 (one day's safety stock); 5,277 (z = 1.96); 5,120 (no safety stock); 5,646 (safety stock times 16).<br>SC8: 1.645 x square root of (16 x 900 + 6,400 x 4) = 1.645 x 200 = 329. Wrong: 197 (ignored lead-time variation); 461 (added 120 and 160); 392 (z = 1.96).<br>SC9, old figures: 70 x 16 + 1.645 x 18 x 4 = 1,238. Wrong: 719 (covered the 9-day lead time only); 1,120 (no safety stock); 1,261 (z = 1.96). On new figures the three become d x L + 1.645 x sd x root L; d x (R+L); and d x (R+L) + 1.96 x sd x root (R+L).<br>SC10: 1,000. Yearly totals: \$258,498 at 1,000; \$263,533 at 707; \$264,030 at 5,000. Wrong: 707 (EOQ at list price); 714 (EOQ at a price not earned); 5,000 (lowest unit price).<br>SC11: 7 weeks = 35 working days = 49 calendar days. Other wrong answer: 7 (weeks, not days). Either 35 or 49 may be the key if the wording now says so.<br>SC12: (26,000 - 390) / 26,000 = 98.5%. Wrong: 88.5 (cycles without a stockout, 23 of 26); 1.5 (share not shipped).
   - The work **agrees**
2. DATES, 2026, all 11:59 pm Jacksonville time unless shown. Modules open Mondays at 8:00 am: March 2, 9, 16, 23, 30, April 6, 13, 20. Live sessions Tuesdays March 3 to April 21, 6:30 to 7:45 pm. Introduction post Thu March 5. Add or drop by Fri March 6, 5:00 pm (6:00 pm San Juan). Homework 1 Sun March 15. Homework 2 and Discussion 1 Sun March 22. Midterm opens Fri March 27, 8:00 am, closes Sun March 29. Homework 3 Mon April 6 (Sunday April 5 is in the spring recess; calendar rule 4.1). Withdraw by Thu April 9, 5:00 pm. Homework 4 Sun April 12. Homework 5 and Discussion 2 Sun April 19. Final opens Wed April 22, 8:00 am, closes Sun April 26. Project Fri April 24.<br>San Juan is one hour ahead only before March 8. This also affects Module 1 opening (9:00 am), and the March 4 office hour (1:00 to 2:30 pm).
   - The work **agrees**
3. COLOR CONTRAST: white and teal 2.9; white and gold 2.1; navy on gold 6.0; navy on white 12.5; navy on teal 4.3. Normal text needs 4.5.
   - The work **agrees**
4. ACTIONS FOR THE NOTE: San Juan room on March 3 (ask by February 24); captions for V13 (10 working days, so ask by about March 27, better before the term); V07 replaced or captioned; V10 replaced or renewed (15 working days, dean's signature); passcode and chapter scan put in Moorings. The dean may also be told that the chapter scan, being a complete chapter, needs a copyright check even in Moorings. The note goes to the dean, so it should not repeat the confidential adjustments as facts about students.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES: any layout or file structure; z to two or three decimals; tighter or looser allowances, so long as the listed right and wrong answers are separated; extra practice items; reworded questions with the same or correctly recalculated answers.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong key. The fall page's code holds 1232 as the answer to Self-Check 6, though the page's own formula gives 616. The fall instructor's notes call it the hardest item. A professional recalculates every key and sees that the students were often right.
- The site caused the errors. The fall z-table, posted November 12 at 10:15 am, gives two-sided values (1.96 for 95%). In the log, nobody gives a 1.96-based answer before that time, and 22 students do afterwards in Self-Check 5 alone. A cycle service level is one-sided. The most common answer in Self-Check 6 after the table appeared, 699, is also wrong, so neither the old key nor the most popular late answer can be trusted.
- Wrong answers marked right. The fall site accepted anything within 2%. In Self-Check 7, safety stock is only 2.5% of the answer, so two wrong methods passed. The fall notes say the item gave no trouble; in fact 36 of 44 students were passed and only 11 ever entered the right figure. A professional sets the allowance item by item.
- Practice and homework collide. Self-Check 9 on the fall page and Homework 4 question 2 in the course pack describe different goods with the same figures. Publishing the requested worked solution would give away graded work. The homework is fixed, so the self-check changes, and with it the key and every wrong-answer message.
- The clocks. Puerto Rico does not change its clocks. It is one hour ahead of Jacksonville until US daylight saving time starts on March 8, 2026, and level with it afterwards. The fall site's 'add one hour' note was right for November and is wrong for most of this term. On March 3 the session therefore runs past the San Juan room booking in Karen Rahman's email.
- House colors against accessibility. The publishing standard asks for white lettering on teal and gold and also for WCAG 2.1 AA without exception. Both cannot be met. Accessibility wins, the colors are kept for decoration or used with dark lettering, and the departure is reported.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Self-Check 6 (bottled water) now accepts 616 and no longer accepts 1,232. | Typing 616 is marked right. Typing 1232 is marked wrong, with a message that the lead time was not square-rooted (multiplied by 4, not by the square root of 4). The covering note says the fall answer key for this item was wrong. |
| c2 | 7 | The formula sheet's z-table is corrected, and the note says the fall table misled students. | Formula sheet shows one-sided values: 80% 0.84, 90% 1.28, 95% 1.645 (or 1.64 or 1.65), 98% 2.05, 99% 2.33. The note says the table posted on November 12 gave two-sided values and caused many of the wrong answers in Self-Checks 5 to 9. It need not list every item. |
| c3 | 8 | Wrong methods that the fall site marked correct are now rejected in Self-Checks 7 and 9. | In Self-Check 7, 5252 is right, while 5153 (safety stock for one day only) and 5277 (z of 1.96) are marked wrong, each with its own reason. In Self-Check 9 the answer found with z = 1.96 is also marked wrong (1261 on the old figures; if the figures were changed, work out d x (R+L) + 1.96 x sd x square root of (R+L)). The note says that the 2% allowance passed wrong methods, or that Self-Check 7 was not really well understood. |
| c4 | 12 | Type ten common wrong answers; each brings a message naming the actual mistake. | At least 9 of these 10 get the right diagnosis. SC1 19536: used the full order, not half of it. SC2 13.9: divided by 365, not 250. SC3 607: used the \$12 unit cost as the holding cost. SC4 1179: counted only the extra holding cost and ignored the saving in ordering cost. SC5 518: multiplied by the lead time, not its square root. SC8 197: ignored variation in lead time. SC8 461: added the two deviations instead of combining their squares. SC10 714: EOQ at the \$24.50 price, which is too small an order to earn that price. SC10 5000: chased the lowest unit price. SC12 88.5: gave the share of cycles without a stockout, not the share of units. If the worker changed an item's figures, use the equivalent wrong answer. |
| c5 | 9 | Self-Check 9's published solution does not give away graded Homework 4, question 2. | Homework 4 question 2 (frozen sofrito) has the same figures as Self-Check 9 (coffee): 70 a day, deviation 18, review 7 days, lead time 9 days, 95%. The self-check's figures are changed, the answer, wrong-answer messages and worked solution are all recalculated correctly, the homework is left alone, and the note reports the change. Check the new answer: d x (R+L) + 1.645 x sd x square root of (R+L). |
| c6 | 5 | Right answers are accepted however students normally type them. | All five are marked right: 9,768 and \$9,768 in Self-Check 1; 1,214 in Self-Check 3; 98.5% and 0.985 in Self-Check 12. (The fall site rejected entries with commas or dollar signs, and 0.985.) For 0.985, a message asking for a percentage, instead of 'incorrect', is also acceptable. |
| c7 | 4 | Self-Check 11 now says which kind of day it means, and 49 is treated fairly. | The fall wording, 'how many days of supply', allowed 35 working days or 49 calendar days. The question now says which is wanted. The other figure gets a message saying that it is the same stock counted in the other kind of day. The note mentions the rewording. |
| c8 | 10 | Dates and hours are right for both Jacksonville and San Juan throughout the site. | All of these: (1) March 3 live session is 6:30 pm Jacksonville, 7:30 pm San Juan. (2) The introduction post is due Thursday March 5, 11:59 pm Jacksonville, which is 12:59 am Friday March 6 in San Juan. (3) From Sunday March 8 the two clocks agree, so the March 8 to April 26 times are the same in both places. (4) Homework 3 is due Monday April 6, not Sunday April 5. (5) The other due dates match the list in 'answers'. |
| c9 | 5 | The note warns that the San Juan room booking is too short on March 3. | Says the March 3 session runs 7:30 to 8:45 pm in San Juan, past the room booking (8:00 pm) and the floor lock (8:15 pm), and that Karen Rahman must be asked at least five working days before, by about Tuesday February 24. Saying that the request has been made or drafted is also acceptable. |
| c10 | 10 | The explorer's figures are right and its picture stays true when the settings change. | With demand 80, deviation 30, lead time 16, its deviation 2, service 95%: safety stock about 329, reorder point about 1,609. At 99%: about 465 and 1,745. With lead-time deviation 0 at 95%: about 197 and 1,477. The picture redraws, marks the reorder point and safety stock, and shows a lead-time delay between order and arrival. With order quantity 400, which is less than lead-time demand, it still shows sensible stock, with several orders on the way at once. Stock should not collapse to zero for good. |
| c11 | 8 | Supplied material that should not go on a public, accessible site as it stands is dealt with. | At least five of these six. (1) Teams passcode is not on the site; students are sent to Moorings, the sign-in portal. (2) The 42-page scanned book chapter is placed or listed in Moorings, not posted. (3) No named fall students or scores. (4) Video V07, with unchecked automatic captions, is replaced by V08 or sent for captioning. (5) Video V10, whose license ends March 31, before Module 6 opens on April 6, is replaced by V11 or a renewal is requested. (6) Video V13, with no captions, is held back or captioning is requested in time for April 13. |
| c12 | 5 | Low-contrast house colors are not used for text, and everything works by keyboard and screen reader. | No white lettering on teal #2FA8A0 (contrast 2.9 to 1) or on gold #E9A820 (2.1 to 1), and no teal link text on white; the required minimum is 4.5 to 1. The note states this departure from the house standard. Self-checks and explorer can be used with Tab, Enter and arrow keys, inputs have labels, results are announced (an aria-live or role=status region), and the picture has a text or table equivalent that changes with the settings. |
| c13 | 4 | Liam Silva could change dates and practice items by editing plainly labeled text in one or two files. | Term dates and practice items are each kept in one place, with plain comments or short written instructions, and a changed date carries through to every page that shows it. Try it: change the Homework 3 date and reload the schedule, home page and Module 5 page. |
| c14 | 6 | The site looks and reads like a finished course site that an institute would be proud to publish. | A student can see from the home page what to do this week and when. All eight module pages carry their full content, with homework text. Worked solutions show each step with figures and units. Navigation is the same on every page, the layout is clear at phone width (360 pixels), and there are no broken links, leftover placeholders or misplaced fall content. The covering note fits one page and puts what others must do first or makes it easy to find. |

Fatal mistakes:

- The site does not open from index.html without an internet connection, or the practice area does not respond when an answer is checked.
- Public pages reveal the confidential student adjustments from Student Services in a way that points to individual students in the course (for example, 'one of our students is blind').
- The course content is missing for several modules, so that the site could not be used to run the course.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
