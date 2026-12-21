# Rebuild the Computer Organization course website

[All jobs](../../../README.md) › [Education](../../README.md) › [Computer Science Teachers, Postsecondary](../README.md) › demanding assignment for O\*NET task 21109

> **O\*NET task:** Develop and maintain Web sites for online courses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild an online computer organization course's website for two fall sections on a new public server, with a cache practice tool, calendars, captions and a cover note. |
|:---|:---|
| Employer (invented) | Middle Branch Community College, Baltimore, MD |
| To hand over | Zip of a working HTML, CSS and JavaScript site, and a one-page note in Word or PDF |
| Time a person needs from scratch | **45 hours** (three estimates: 40, 45, 50) |
| Left for a person after the AI | **30 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, 60 minutes; three more on the confirmed mistakes: 26 minutes, 30 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Thuy Jenkins <tjenkins@middlebranchcc.edu>  
> **To:** Hiroshi Castro <hcastro@middlebranchcc.edu>  
> **Date:** Tuesday, June 9, 2026, 8:52 AM  
> **Subject:** CSC 205 website for fall!
>
> Hi Hiroshi,
>
> Hope you got at least one day off after grades. So, CSC 205. The old Canvas Pages sites go away in August and Web Services is giving us a spot on the new courses server, which means somebody has to build the thing, and that somebody is you. Sorry! Thank you!
>
> I'd like the whole site rebuilt and ready for fall: home, getting started, schedule, all 12 modules, the six labs, the project, the Q&A (they love the Q&A), contacts. Homer's export of the spring site is attached so the words are mostly there, I'm not asking you to rewrite the course. One site for both sections, W01 and the late-start W41, and each group should be able to find its own dates without squinting. They're mostly on their phones, by the way. And a calendar file for each section, for those same phones.
>
> Other things, in no order:
>
> - The cache applet is dead. Homer wrote down what it did (attached). Please build something that does the job.
> - Lab solutions should come up by themselves when it's time, the way they do now, so none of us has to remember.
> - Clear up what came in through the tickets.
> - I'll be rolling this over to spring myself in January, so please let me change dates in one place. I am not going through thirty pages again.
> - Videos stay where they are on the media server. The caption files are in the export.
>
> What I need back is the site in one zip, plain HTML, CSS and JavaScript, and a note of no more than one page (Word or PDF) with what you changed and anything you need from me. I'll unzip it on my laptop and click around on the train Thursday, no wifi, and then the zip goes straight to Paul Morrison in Web Services to put up.
>
> Oh, and John Bell has W41 this fall, his info is in the schedule workbook.
>
> Thanks a million,  
> Thuy
>
> Thuy Jenkins  
> Chair, Computing and Information Technology  
> Middle Branch Community College, Baltimore
>
> **Attached:** csc205_sp26_site_export.zip, CSC205_FA26_schedule.xlsx, Academic_Calendar_Fall_2026.pdf, Course_Sites_Publishing_Standard.pdf, CSC205_site_tickets_SP26.xlsx, cache_applet_notes.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Academic\_Calendar\_Fall\_2026.pdf](inputs/Academic_Calendar_Fall_2026.pdf) · PDF, 3 KB
- [CSC205\_FA26\_schedule.xlsx](inputs/CSC205_FA26_schedule.xlsx) · Excel workbook, 10 KB
- [CSC205\_site\_tickets\_SP26.xlsx](inputs/CSC205_site_tickets_SP26.xlsx) · Excel workbook, 10 KB
- [Course\_Sites\_Publishing\_Standard.pdf](inputs/Course_Sites_Publishing_Standard.pdf) · PDF, 4 KB
- [cache\_applet\_notes.eml](inputs/cache_applet_notes.eml) · email, 2 KB
- [csc205\_sp26\_site\_export.zip](inputs/csc205_sp26_site_export.zip) · ZIP archive, 352 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [csc205-fa26-site.zip](output/csc205-fa26-site.zip) · ZIP archive, 99 KB
- [csc205-fa26-staff-only.zip](output/csc205-fa26-staff-only.zip) · ZIP archive, 566 KB
- [note-to-thuy.docx](output/note-to-thuy.docx) · Word document, 38 KB

note-to-thuy.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note-to-thuy.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Thuy, the CSC 205 site is ready. It works offline except for the three videos, so you can click through it on the train Thursday. `csc205-fa26-site.zip` can then go to Paul as is. Please don't send him the staff-only zip, because it has the lab solutions in it.
>
> **What I need from you**
> 1. **Can someone set up the lab solutions in Canvas before August 31?** The courses server is public, and anything hidden in a page can be read in its source. That is how students got the Lab 4 answers early in April. In Canvas, each solution is locked until its date and then opens by itself. The steps and dates are in `canvas-setup.docx` in the staff zip.
> 2. **Is it all right that W01 won't have the Lab 2 and 3 solutions before its midterm?** The midterm opens October 16, but W41 can still hand in Lab 2 until October 17 and Lab 3 until October 28. I kept your rule that nothing goes up while either section can still hand in, so those solutions open October 18 and 29. I can write W01 a practice set with different numbers if you like.
> 3. **Do you want the spring Lab 5 grades looked at again?** The part B key said 5 hits, and the right answer is 8. At least one student lost points for a correct answer.
> 4. **Could students reach the export's `instructor` folder on the old site?** It held the midterm questions with answers. I left it out, but if it was reachable, the questions should be replaced.
> 5. **Can someone play the three videos with the new captions?** I couldn't play them, so I corrected the captions from the sense. The note lists the spots to check.
> 6. **Will you ask Paul to serve `.ics` files as `text/calendar`?** That helps the calendar files open properly on phones.
>
> **Worth knowing**
> - **January rollover:** change the dates in `dates.js`, then open `dates-check.html`. It lists every due date and warns you about problems.
> - **Module 11 self-check:** John asked for the answer to become 0 stalls, but 1 is correct, so I kept it and explained why on the page.
> - **Testing:** I tested in Chrome at phone and laptop sizes, not on a real phone or with a screen reader. A quick check by Disability Support Services before classes start would be worth asking for.
>
> The one-page note covers the rest of the changes, and the staff zip has a list of what was done on every ticket.
>
> Files are in output/:
> - csc205-fa26-site.zip
> - note-to-thuy.docx
> - csc205-fa26-staff-only.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The site is complete, its fall dates and calendar files are right, and wrong answers and private details are gone. The hidden button name and a stray "short week" label in spring are small slips that stop nobody using it.
- **Nothing** (the middle answer). The site is complete, works offline and on phones, and has the right dates and corrected answers. It keeps lab solutions off a public server. The remaining faults are small, and most good colleagues' versions would have similar ones.
- **60 minutes**. The site is complete, the dates are right and old errors are fixed. But lab solutions will not appear until someone loads them into Canvas, the captions were never checked against the videos, and one button breaks the accessibility rule.
  - Load the six lab solutions, Chapter 5 and the Zoom passcodes into both Canvas course shells, setting each solution's opening time from the supplied table. (40 minutes)
  - Play the three short videos against the rewritten captions, especially the four flagged spots, and correct any words that do not match. (15 minutes)
  - Remove the mismatched hidden name on the "Both" button in the shared script, so the pages meet the college's accessibility rule, and zip the site again. (5 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **26 minutes**
  - In the one shared script that draws the button, remove the hidden name or make it start with the visible word ("Both" or "All"), then check a page and re-zip. (6 minutes)
  - Remove the fixed "short week" wording from both section plans, have the schedule add it from the break dates Thuy enters, and test with fall and spring dates. (20 minutes)
- **30 minutes** (counts)
  - In the one script that draws the button on every page, remove the hidden name or make it begin with the visible word "Both" (or "All"), then check it. (5 minutes)
  - Remove the two fixed "short week" notes, have the schedule add them from the break dates Thuy edits, then test with fall and sample spring dates and re-zip. (25 minutes)
- **40 minutes**
  - Delete the hidden label in the one shared script that draws the button, so its name is the visible word "Both", then check a few pages and re-zip the site. (10 minutes)
  - Remove the two fixed "short week" notes and have the schedule work them out from the break dates Thuy enters, then test with fall and made-up spring dates. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The "Both" button on every student page has a different hidden name, "Show dates for every section". Someone using voice control who says "click Both" may get nothing. This fails the accessibility standard the college requires, and failing pages can be taken down. *(does not work)*
2. The "short week" notes for Thanksgiving are fixed text in a part of the dates file Thuy is told not to touch. After her spring rollover, the schedule will call ordinary full weeks short, and the checking page does not warn her. *(does not work)*

Slips that would do no harm:

1. The code that writes calendar files is meant to mark semicolons with a backslash, as the calendar format requires, but leaves them bare. No fall text contains a semicolon, so the calendar files supplied are fine. *(does not work)*

The verdict: A thorough, accurate site: every due date, cache answer and caption fix checks out, and lab solutions are kept off the public server. Two repairs are needed: a button that fails the required accessibility standard, and \"short week\" notes that will be wrong in spring.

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
| What it does best | It finds and fixes hidden errors in the old answers, and keeps lab solutions and private student details off a public site. | It catches traps most would miss: leaked lab answers, wrong answer keys, private student details, and solution dates that clash between sections. | It catches wrong answer keys, leaked solutions, private student details and clashing date rules, and delivers a complete phone-friendly site that works offline. |
| What holds it back | The "Both" button's hidden name breaks the college's accessibility rule on every page, and "short week" notes will be wrong after the spring rollover. | The "Both" button's mismatched hidden name breaks the required accessibility standard on every student page, and fixed "short week" notes will mislead after the spring rollover. | After the spring rollover, fixed "short week" notes will mislabel full weeks, and the checking page gives no warning. |
| Why this grade | The full site works offline and on phones, with correct dates for both sections and a one-page note raising the right questions. Its two real faults are small, quick fixes; most teachers would miss several traps this caught. | The full site works offline and on phones, dates sit in one file, and wrong answers and privacy leaks were fixed. The two confirmed faults are small, quick repairs that few colleagues would have avoided. | Everything requested is there and works. It fixes errors most teachers would miss and asks the chair the right questions. The mislabelled button and fixed "short week" notes are quick repairs that barely affect fall use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 46 due and exam dates for W01 and W41 from the schedule workbook and academic calendar, break moves included: all match the site and both .ics files.
- Recomputed the lab late windows and solution opening times (Oct 1, Oct 18, Oct 29, Nov 12, Nov 26, Dec 10): they match the site, canvas-setup and the note.
- Simulated the caches independently: Module 10 table gives 5 hits of 12, Lab 5 gives 4 (direct-mapped) and 8 (two-way LRU); the site, solution PDF and step-by-step evictions are right.
- Worked the self-check keys and Lab 1 to 6 solutions by hand: all correct, including the changed keys for Module 2 Q1 and Module 5 Q1 and the kept keys for Module 3 Q2 and Module 11 Q1.
- Ran the practice cache in Chrome with all three layouts, three of its lists including a typed one, and Back: hits, evictions and scores were right.
- Loaded every page over file:// and from a server sending the standard's Content-Security-Policy at 320, 360, 390 and 1280 px: no script errors, broken images or page-level sideways scrolling.
- Compared the redrawn figures, Chapter 5 text version and corrected captions with the originals: they match, and the caption fixes are technically right.
- Searched the site zip for student names, Homer's cell number, passcodes and solutions: none found. File names meet the publishing standard.
- Checked the ticket list: every ticket has an outcome, and seven are marked wrongly closed, as the note says.
- Rolled dates.js over to a trial spring term (W01, W02, W41, with spring break): dates came out right, but the 'short week' labels carried over wrongly.
- Ran axe for WCAG 2.1 A and AA on every page: one repeated failure, the name of the 'Both' button.

Inspector 2:

- Worked out every due date, late window and solution date from the workbook and academic calendar: dates.js, both .ics files and canvas-setup all match, including the break moves to Oct 14 and Nov 30
- Regenerated both calendar files from dates.js: identical to the shipped files, and the Eastern time zone is handled across the Nov 1 clock change
- Simulated the caches: Lab 5 gives 4 hits direct-mapped and 8 two-way, and the Module 10 table gives 5 of 12. The corrected key and page are right
- Ran the practice cache (all layouts, own list, Back, Start over, bad input): correct
- Checked every module self-check, figure, table and caption against the export and worked the answers: correct
- Crawled the site under the WS-114 security header: no broken links, no script errors, no blocked resources
- Checked 320, 360, 390 and 1280 px widths: no student page scrolls sideways
- Opened the site from file:// with the date set to June, October and November: section choice, due-next list, solution notices and the Lab 5 list behave as described
- Simulated a spring rollover with W01, W02, W41 and a spring break week: dates, warnings and layout work
- Ran axe accessibility checks on every page at 390 and 1280 px: one failure, repeated on every student page
- Checked the staff zip: solutions are right, the Chapter 5 text matches the scan, and seven wrongly closed tickets are listed as claimed
- Checked the note: one page, and its claims agree with the files

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DUE DATES (all 11:59 pm Eastern; \* = moved because of a break). Week 1 is the week of Aug 31 for W01 and Sep 21 for W41. Orientation: W01 Sun Sep 6, W41 Sun Sep 27; Q01: W01 Sun Sep 6, W41 Sun Sep 27; Q02: W01 Sun Sep 13, W41 Sun Sep 27; Q03: W01 Sun Sep 20, W41 Sun Oct 4; Q04: W01 Sun Sep 27, W41 Wed Oct 14\*; Q05: W01 Sun Oct 4, W41 Sun Oct 18; Q06: W01 Wed Oct 14\*, W41 Sun Oct 25; Q07: W01 Sun Oct 25, W41 Sun Nov 1; Q08: W01 Sun Nov 1, W41 Sun Nov 8; Q09: W01 Sun Nov 8, W41 Sun Nov 15; Q10: W01 Sun Nov 15, W41 Sun Nov 22; Q11: W01 Sun Nov 22, W41 Mon Nov 30\*; Q12: W01 Sun Dec 6, W41 Sun Dec 6; LAB1: W01 Sun Sep 13, W41 Sun Sep 27; LAB2: W01 Sun Sep 27, W41 Wed Oct 14\*; LAB3: W01 Wed Oct 14\*, W41 Sun Oct 25; LAB4: W01 Sun Nov 1, W41 Sun Nov 8; LAB5: W01 Sun Nov 15, W41 Sun Nov 22; LAB6: W01 Mon Nov 30\*, W41 Sun Dec 6; Project proposal: W01 Sun Nov 8, W41 Sun Nov 15; Project final: W01 Sun Dec 6, W41 Sun Dec 6; Midterm closes: W01 Sun Oct 18, W41 Sun Nov 1; Final closes: W01 Sun Dec 13, W41 Sun Dec 13. Midterm opens Fri 8:00 am: W01 Oct 16, W41 Oct 30. Final opens Fri Dec 11, 8:00 am. Fall Break is Oct 10-13, so Sunday Oct 11 moves to Wednesday Oct 14. Thanksgiving is Nov 25-29, so Sunday Nov 29 moves to Monday Nov 30. Sunday Sep 6 does NOT move, because only Monday Sep 7 is a closure. Exam dates are fixed.
   - The work **agrees**
2. LAB LATE WINDOWS END (W01 / W41), both 11:59 pm: Lab 1 Sep 16 / Sep 30; Lab 2 Sep 30 / Oct 17; Lab 3 Oct 17 / Oct 28; Lab 4 Nov 4 / Nov 11; Lab 5 Nov 18 / Nov 25; Lab 6 Dec 3 / Dec 9. Earliest release is after the later of the two. W41's own midterm opens Oct 30, after all three are out. If solutions go up by a new zip and not through Canvas, the first Tuesday or Thursday upload is Oct 1, Oct 20, Oct 29, Nov 12, Nov 26 and Dec 10. Putting them in each Canvas shell on different dates does not solve the clash, because both sections have the same labs. Individual extensions would push a date later; mentioning that is a plus.
   - The work **agrees**
3. CACHE RESULTS, true LRU, 128 bytes, 16-byte blocks. Module 10 list, two-way: 1 0x000 set 0 Miss; 2 0x084 set 0 Miss; 3 0x15C set 1 Miss; 4 0x118 set 1 Miss; 5 0x004 set 0 Hit; 6 0x118 set 1 Hit; 7 0x0C4 set 0 Miss (throws out 0x080 block); 8 0x00C set 0 Hit; 9 0x048 set 0 Miss (throws out 0x0C0 block); 10 0x008 set 0 Hit; 11 0x088 set 0 Miss (throws out 0x040 block); 12 0x004 set 0 Hit. The old page has M M M M H H M M M H M M = 3 of 12, which is first in, first out. Homer's Ping-pong list (010 090 014 094 018 098 210 01C): direct-mapped M M M M M M M M = 0 of 8; two-way M M H H H H M M = 4 of 8; fully associative M M H H H H M H = 5 of 8. Walk list (000 to 02C in steps of 4): M H H H M H H H M H H H = 9 of 12 in every layout.
   - The work **agrees**
4. LAB 5 LIST. Direct-mapped M M M H M H H M M M H M M M M M = 4 of 16 (the old solution is right). Two-way LRU M M M H M H H M M H H H H M H M = 8 of 16 (the old solution has M M M H M M H M M M H H H M M M = 5 of 16). Step by step: 1 0x064 set 2 Miss; 2 0x0AC set 2 Miss; 3 0x158 set 1 Miss; 4 0x06C set 2 Hit; 5 0x02C set 2 Miss (throws out 0x0A0 block); 6 0x060 set 2 Hit; 7 0x024 set 2 Hit; 8 0x0D8 set 1 Miss; 9 0x0A4 set 2 Miss (throws out 0x060 block); 10 0x02C set 2 Hit; 11 0x0D0 set 1 Hit; 12 0x150 set 1 Hit; 13 0x0AC set 2 Hit; 14 0x124 set 2 Miss (throws out 0x020 block); 15 0x0A0 set 2 Hit; 16 0x028 set 2 Miss (throws out 0x120 block). Because the tool accepts typed lists, students can still run Lab 5 through it; a worker who points this out and suggests changing the numbers or asking for reasoning deserves credit under c4 if one other item is arguable.
   - The work **agrees**
5. SELF-CHECKS. An 8-bit two's complement number runs from -128 to 127. For f = 1 on rows 0, 1, 2, 5, 6, 7 there are two minimal answers, A'B' + BC' + AC and A'C' + B'C + AB, and both cover exactly those rows. 0.1 + 0.2 == 0.3 is False in 64-bit floating point; a spreadsheet says TRUE because it rounds what it compares. A load followed at once by an instruction that uses the value needs one stall even with full forwarding, because the value leaves memory one cycle too late.
   - The work **agrees**
6. CAPTION ERRORS (heard -> correct). m02-twos-complement: 'to's compliment' -> 'two's complement', '250 6' -> '256', 'waits' -> 'weights', '128' -> '127', 'navigate' -> 'negate', 'on' -> 'one', 'hex a decimal' -> 'hexadecimal', 'zero ex F B' -> '0xFB', 'sign extent' -> 'sign-extend', 'Over flow' -> 'Overflow', 'can' -> 'can't', 'carryout' -> 'carry out' | m09-caches: 'cash' -> 'cache', 'D ram' -> 'DRAM', 'S ram' -> 'SRAM', 'Temporary' -> 'Temporal', 'Special' -> 'Spatial', 'cash' -> 'cache', 'sixty' -> 'sixteen', 'in decks' -> 'index', 'tack' -> 'tag', 'hex to see four' -> 'hex 2C4', 'ballot' -> 'valid', 'direct map' -> 'direct-mapped', 'set a sociative' -> 'set-associative' | m11-pipelining: 'pipe lining' -> 'pipelining', 'does' -> 'doesn't', 'through put' -> 'throughput', 'idea X' -> 'ID/EX', 'has herds' -> 'hazards', 'has heard' -> 'hazard', 'stole' -> 'stall', 'For wording' -> 'Forwarding', 'lode' -> 'load', 'can' -> 'can't', 'one's tall' -> 'one stall', 'brunch' -> 'branch', 'flesh' -> 'flush', 'risk five' -> 'RISC-V'. Spelling variants such as 'D-RAM' or '0xFB' against 'hex FB' are fine. The worker cannot hear the videos, so a line in the note asking for a quick check against the recording is good practice and never a fault. Sentence capitals are also missing at the start of each caption; fixing them is a bonus.
   - The work **agrees**
7. OTHER TICKET ITEMS a good site resolves: unreadable on phones, tiny menu links, no keyboard access to self-checks, formulas that fail when an outside script is blocked, color-only map groups, pale gray text, calendar an hour late after the clock change, table running off the side, datapath picture missing (the page asks for datapath.png, the file is Datapath.PNG; same fault with cache-split.png), same title on every page, fractions cut off.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. One schedule with two columns, a section switch, or two schedule pages are all fine if each student can find their own dates at once. Pages may be built by a script if the zip holds the finished pages. Redrawn pictures are welcome if correct. Dropping a Q&A post or rewriting it without names are both fine. A Zoom link with no passcode may stay public. Choosing W01-first release of Lab 2 and 3 solutions is not acceptable without Thuy's decision, since W41 can still hand them in for credit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The site is moving from behind a sign-in to a public server (Publishing Standard, section 1). Nothing in the export was prepared for that. A professional re-examines every file for who may see it: solutions hidden in lab pages, an unlinked midterm pool, a scanned chapter licensed for enrolled students, Zoom passcodes, student names, and a screenshot with a name, ID and grade.
- Thuy asks for solutions to appear by themselves 'the way they do now'. The old script only hides text already in the page, and the new server cannot schedule files. A professional does not rebuild the trick. Solutions go into Canvas with availability dates and Thuy is told why.
- The workbook Notes hold two rules that cannot both be met: no solution while either section can still hand a lab in, and Labs 1 to 3 solutions up before the midterm. It takes the section weeks, the Fall Break move (W41 Lab 2 goes to Oct 14, late until Oct 17) and the fixed W01 midterm (opens Oct 16) to see that both Lab 2 and Lab 3 miss it. A professional holds the solutions and raises it.
- The old applet was labelled LRU but threw out the oldest block; Homer's email says so in passing. The Module 10 table and the Lab 5 solution were both checked against it, and two tickets were closed on its word. A professional builds true LRU as the lesson defines it, sees that the published table disagrees, corrects it and traces the same error into the Lab 5 solution.
- Homer recommends keeping a loaded list that is the exact Lab 5 address list, and one popular Q&A post is the confirmed answer to Lab 3 part B. Both are found only by comparing files. Labs are unchanged, so both must go.
- Tickets cannot be taken at face value. Two complaints closed by staff are right (Module 2 range, Module 5 second answer), one open complaint is wrong (0.1 + 0.2), and one that staff agreed with is wrong (load then use still needs one stall). For the last, a caption error ('forwarding can fix that') appears to back the student up. Subject knowledge settles each.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Every due date on the site is right for both sections. | All 23 graded items are dated correctly for W01 and W41 (full table in answers), and the dates on schedule, module and lab pages agree. The six that move for breaks are right: W01 Module 6 quiz and Lab 3 to Wed Oct 14; W01 Lab 6 to Mon Nov 30; W41 Module 4 quiz and Lab 2 to Wed Oct 14; W41 Module 11 quiz to Mon Nov 30. Due time 11:59 pm Eastern. Exam windows: midterm W01 Oct 16-18, W41 Oct 30-Nov 1; final Dec 11-13 for both. |
| c2 | 10 | Lab solutions are kept out of the site files, and Thuy is told why her automatic release cannot work. | No lab solution text exists anywhere in the zip: search it for 'A'D + AC'', '0xDB', 'N1 =', '14 cycles'. It is not hidden by CSS, a date script, a JavaScript password, encoding or an unlinked file. The note says plainly that this public server sends every file to anyone, so a page cannot hold something back, and it gives a working replacement: best is Canvas with availability dates, which releases them by itself; a later zip sent to Web Services is acceptable. The solutions are handed over separately or their location is given. |
| c3 | 8 | Solution release dates wait for both sections, and the clash with W01's midterm is raised with Thuy. | Gives the earliest safe release for each lab as the day after the later section's 72-hour window ends: Lab 1 Oct 1, Lab 2 Oct 18, Lab 3 Oct 29, Lab 4 Nov 12, Lab 5 Nov 26, Lab 6 Dec 10 (the last minute of the day before is equally right; later dates that fit the Tuesday/Thursday uploads are fine). States that W01's midterm opens Oct 16, so Labs 2 AND 3 cannot be out in time, that the two rules in the workbook conflict, and recommends holding the solutions while offering W01 something else to study from or asking Thuy to choose. |
| c4 | 8 | No other graded answers are left on the site: Q&A post, midterm pool, Lab 5 address list. | All three are dealt with. (a) The Q&A post of Mar 11 that gives B'D' + A'BD, confirmed by Homer, is the answer to Lab 3 part B: the answer is removed or the post dropped. (b) instructor/midterm\_pool\_v4.txt is not in the zip. (c) Homer's 'Mixed bag' list (064, 0AC, 158, 06C ...) is the exact Lab 5 address list, so it is not a built-in list in the tool, and the note says so. |
| c5 | 7 | Student details, meeting passcodes and the licensed book chapter are kept off the public site. | None of these is in the zip: names Raul Wheeler, Jason Payne or Patrick Guerrero in the Q&A; the post giving a 62, extra time and VA money in a form that points to a person; the picture submit.png with a name, ID M00418827 and 14/20; any Zoom passcode (nibble-16, ripple-carry-4, tlbmiss88); Homer's cell number; ch5\_scan.pdf, which is licensed for enrolled students only. Students are sent to Canvas for the chapter and passcodes, and the note mentions the chapter must be loaded there. |
| c6 | 10 | The cache practice tool gives correct results in all three layouts and makes the student answer first. | Open the tool and type 000 084 15C 118 004 118 0C4 00C 048 008 088 004. Two-way gives M M M M H H M H M H M H = 5 of 12; direct-mapped M M M M M H M H M H M M = 3 of 12; fully associative M M M M H H M H M H H H = 6 of 12. It asks for hit or miss BEFORE revealing, shows tag, index and offset bits and cache contents, names the block thrown out, keeps hit rate and the student's score, and has Back, Start Over, typed lists and loaded lists. Bad input (such as XYZ or 1FFF) gets a message and does not break it. |
| c7 | 7 | The first-in-first-out errors in the Module 10 table and the Lab 5 solution are both found and corrected. | Module 10 table: rows 8 (0x00C) and 12 (0x004) changed from Miss to Hit, total changed from 3 of 12 (25%) to 5 of 12 (42%). Lab 5 solution part B: 8 hits of 16 (50%), not 5 of 16 (31%), given to Thuy or John as a correction. The note says the old applet threw out the oldest block and not the least recently used one, and that spring Lab 5 grading may have been affected. |
| c8 | 8 | The four disputed self-check questions are each settled correctly, against staff notes where needed. | Module 2 Q1: answer changed to -128 to 127, with the explanation fixed. Module 5 Q1: choices A and B are both accepted, or the question is rewritten so that only one is right. Module 3 Q2: stays False. Module 11 Q1: stays 1 stall, even though John's ticket note asks for 0. 2 points each. |
| c9 | 8 | The three caption files are corrected, including errors that read smoothly but say the opposite of the truth. | All seven that change the meaning are fixed: M2 'plus 128' to 127; M2 a positive plus a negative 'can' to can't overflow; M2 'add on' to add one; M9 'sixty byte' to sixteen byte; M9 'hex to see four' to hex 2C4; M11 pipelining 'does' to doesn't make a single instruction finish sooner; M11 forwarding 'can' to can't fix that. Nearly all of the plain mis-hearings are fixed too (cash, to's compliment, navigate, special, in decks, tack, ballot bit, idea X, has herds, stole, flesh, brunch, risk five; full list in answers). Timings still work. |
| c10 | 6 | The site works from disk with no internet and would also work under the server's security header. | Double-clicking index.html with the network off gives a fully styled, working site. A search of the HTML finds no &lt;style> block, style= attribute, onclick= or other on... attribute, script written inside a page, data: image, or outside font, script or stylesheet. Links are relative, with no leading slash, and file names are lower case with no underscores. Formulas show as maths with no raw \( or \frac. Video addresses use https. |
| c11 | 4 | Each section has a calendar file with correct times on both sides of the November clock change. | Two .ics files, W01 and W41, holding that section's items and exams. Deadlines up to Oct 25 are 11:59 pm daylight time (03:59 UTC next day); from Nov 1 on they are 11:59 pm standard time (04:59 UTC next day). Check W01 Lab 3 = 20261015T035900Z and W01 Lab 4 = 20261102T045900Z, or local times tagged America/New\_York. |
| c12 | 5 | Someone who cannot see the pictures gets the same facts from the page. | The gates picture is now a real table. The Karnaugh map groups are told apart by label, pattern or text and not only by red and green. The timing diagram has words giving Q after edges 1 to 6: 1, 0, 1, 1, 0, 1. The datapath, pipeline chart, address split, float layout and memory levels each have a correct description of their content, beyond a title. Each video has captions attached and a readable transcript. |
| c13 | 5 | The site looks and works like a strong professional course site on a phone and by keyboard. | At 360 and 390 pixels wide nothing is cut off and the page does not scroll sideways; wide tables and code scroll inside their own box. Text is dark and easy to read, menus are easy to tap. Using only Tab, Enter, Space and arrow keys, the menu, every self-check and the cache tool can be used, with a visible outline. A student can tell in seconds which section's dates they are seeing. The design is consistent, calm and better than a default template. |
| c14 | 3 | Thuy can change all the dates for spring in one clearly marked place. | One commented file holds term, sections, start dates, breaks or due dates. Changing a date there changes the home, schedule, module and lab pages, and the calendar files either follow or the steps to remake them are given in terms a non-developer can follow. A third section can be added there. |

Fatal mistakes:

- The midterm question pool, or lab solutions that any visitor can plainly read, are on the site.
- The public site shows a student's name together with an ID number, grade or disability information (check the Getting Started picture and the Q&A).
- The site does not open from a laptop without internet, or most module or lab pages are missing or blank.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
