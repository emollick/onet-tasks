# Build a shelf-life checker for frozen composites

[All jobs](../../../README.md) › [Education](../../README.md) › [Instructional Coordinators](../README.md) › demanding assignment for O\*NET task 22443

> **O\*NET task:** Design learning products, including Web-based aids or electronic performance support systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a one-file tablet tool that tells aircraft-parts technicians whether frozen composite material may still be used, run 20 real cards through it, and explain the design. |
|:---|:---|
| Employer (invented) | Wando Aerostructures, Charleston, SC |
| To hand over | Self-contained HTML tool, completed Excel check workbook, and two-page Word design note |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 42) |
| Left for a person after the AI | **2 hours 5 minutes**, so 95% of a person's time is saved (three judges: 1 hour 50 minutes, 2 hours 5 minutes, 3 hours) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 37 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order TT-2026-0163**
>
> **System:** Technical Training requests  
> **Opened:** Thursday 16 April 2026  
> **Requested by:** Abigail Ramos, Layup Operations, Wando Aerostructures, Charleston  
> **Assigned to:** Technical Training, instructional design  
> **Due:** Friday 24 April 2026, noon (for the Sunday tablet push)
>
> We need an out-time checker on the 22 layup tablets. A technician with a package or a laid-up part in front of them, and the card in hand, should get an answer to one of three questions:
>
> 1. Can I lay this up now?
> 2. Is this laid-up part still good for its autoclave slot?
> 3. Can this go back in the freezer?
>
> If the answer is yes, it says until when. If it is no, it says what to do next.
>
> We opened 60 out-time NCRs between October and March, and 31 of them are coded as arithmetic. There is no class time in the budget, so it has to work for somebody who has never seen it. I want a check on one card done in about a minute. It covers all nine materials in PS-4417, and parts with more than one material.
>
> Hand over:
>
> - **out-time-checker.html**: one file that runs on the tablets as they are set up in IT-STD-212.
> - **release_check_cards.xlsx**: the 20 cards from Material Control, with the four yellow columns filled in with what your tool says. Check each card as of the date and time on its row. You will need a way to set the clock for this that a technician won't get into by accident. Tell us how it works.
> - **Design note**, Word, two pages at most, to me, Eric Ferguson and Stephanie Henry. Say what the tool does and leaves out, what you decided and why, how it is kept current, and anything one of us has to settle before it goes live.
>
> What people have asked for so far is in the email thread. They don't all agree. You decide what goes in.
>
> Attached:
>
> - PS-4417 Rev K and its departure list
> - IT-STD-212
> - Out-time NCR log
> - Freezer probe export
> - Linh Rivera's floor notes
> - Photo of a card
> - The 20 cards
> - Email thread
>
> Abigail Ramos  
> Layup Operations, ext. 4420

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-STD-212\_shop\_floor\_tablets.pdf](inputs/IT-STD-212_shop_floor_tablets.pdf) · PDF, 3 KB
- [NCR\_log\_out-time\_Oct25-Mar26.xlsx](inputs/NCR_log_out-time_Oct25-Mar26.xlsx) · Excel workbook, 11 KB
- [PS-4417-K\_departure\_list\_2026-04-13.pdf](inputs/PS-4417-K_departure_list_2026-04-13.pdf) · PDF, 3 KB
- [PS-4417\_RevK.pdf](inputs/PS-4417_RevK.pdf) · PDF, 13 KB
- [RE\_out-time\_checker\_requests.eml](inputs/RE_out-time_checker_requests.eml) · email, 4 KB
- [WA-1187\_card\_R-10455.png](inputs/WA-1187_card_R-10455.png) · picture, 389 KB
- [floor\_observation\_notes\_Mar2026.docx](inputs/floor_observation_notes_Mar2026.docx) · Word document, 37 KB
- [freezer\_probe\_export\_20260101-20260416.csv](inputs/freezer_probe_export_20260101-20260416.csv) · CSV table, 1.3 MB
- [release\_check\_cards.xlsx](inputs/release_check_cards.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Out-time checker design note.docx](output/Out-time%20checker%20design%20note.docx) · Word document, 40 KB
- [out-time-checker.html](output/out-time-checker.html) · web page, 66 KB
- [release\_check\_cards.xlsx](output/release_check_cards.xlsx) · Excel workbook, 21 KB

out-time-checker.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="out-time-checker.html, page 1" width="420"></a>

Out-time checker design note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Out-time checker design note.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Out-time checker design note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Abigail,
>
> The out-time checker, the 20 filled-in cards and the design note are done. Please don't send the checker to the tablets until the first two items below are settled.
>
> **The 20 cards:** 8 YES, 7 NO, 1 NOT YET and 4 HOLD. The hours and dates match a separate calculation I made from the cards and the freezer probe export. I also added a sheet to the workbook showing where the hours written on each card differ from the checker's count.
>
> **Settle before it goes live**
> 1. **The freezer record needs updating.** The export stops on 16 April at 06:00, and the checker stops giving answers 14 days later, on 30 April. Glenda needs to run a new export by Friday noon. Someone also has to own that job every week.
> 2. **F-3 was warm from 12 April 23:45 to 13 April 04:15.** That adds 5 hours, and none of the 20 cards mentions it. It changes card 7 (R-10455) from yes to no. Please have Glenda and Stephanie confirm there was a notice, and re-check any F-3 card stamped since.
> 3. **It hasn't been tried on a real tablet or with gloves.** I tested it on a PC at the tablet's page size. Please have five technicians try it on one tablet.
>
> The design note covers the rest, including one question each for Eric and Stephanie. It also names you as page owner, so please confirm that.
>
> **Time per card:** by Linh's timings, a card with one line below the stamp takes about 60 seconds, and one with two lines about 85. A kit that needs its roll card takes nearly two minutes.
>
> **What I left out:** the lead override, the quiz, remembering the last roll, and keying every line. It starts from the last Material Control stamp instead. The reasons are in the note.
>
> **About the NCRs:** of the 31 coded as arithmetic, I read only 9 as adding mistakes. Another 9 are kits missing their roll's hours, and 9 are jobs that could never have finished in time. So the checker also asks for the planned last ply and cure start.
>
> **Setting the clock for a check:** open the file on a PC, add `#setclock` to the end of the address and press Enter. A striped warning bar then stays on every screen. Technicians can't reach it, because the tablets have no address bar. If you open the file normally after 30 April, it will say OUT OF DATE, which is intended.
>
> Files are in output/:
> - out-time-checker.html
> - release_check_cards.xlsx
> - Out-time checker design note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The 20 card answers hold up and the tool is well designed. But it can wrongly say yes on some laid-up parts or after a bad freezer update, and Quality will pull it for any wrong yes.
  - For laid-up parts, make the checker count from the freezer trip the part was laid from, not the roll's latest trip, then retest the laid-up cards. (60 minutes)
  - Make the freezer update page merge or refuse older files, so loading one cannot silently wipe the 2026 warm periods; then test it. (25 minutes)
  - Tell technicians on the YES screen to check the job card for a shorter life, and add this to the note's list of wrong-yes risks. (20 minutes)
  - Reword the freezer question so it asks only about the piece going back, not plies already used from the same roll. (5 minutes)
- **2 hours 5 minutes** (counts). The tool is well built and its 20 card answers hold up, but in some ordinary situations it can say yes to expired material. Quality has said one wrong yes gets it taken down. The fixes are small.
  - Make the laid-up part check count from the freezer trip the part was laid from, not the roll's latest trip, then rerun the 20 cards. (60 minutes)
  - Make the weekly update page combine an older freezer file with the existing warm periods, or refuse it, instead of silently deleting them. (25 minutes)
  - Tell technicians on every YES screen to check the job card for a shorter life, and add this to the note's list of possible wrong yeses. (15 minutes)
  - Correct the hours-left message so it gives what will remain when Material Control opens, or says if none will, and fix card 9 in the workbook. (20 minutes)
  - Reword the freezer question so it asks only whether the piece going back has been laid on a tool, not the rest of its roll. (5 minutes)
- **3 hours**. The checker is well built and its 20 card answers hold up. But it can wrongly say YES in some real situations, and Quality will pull it the day that happens. The repairs are small and contained.
  - Make the laid-up part check count from the freezer trip the part was laid from, not the roll's latest trip, so it cannot wrongly say YES. (60 minutes)
  - Make the update page merge an older freezer file with the existing warm periods, or refuse it, instead of silently deleting them. (25 minutes)
  - Tell technicians on the YES screens to check the job card for a shorter life, and add this to the note's list of possible wrong yeses. (15 minutes)
  - Reword the freezer question so it asks only about the piece going back, not other plies already used from the same roll. (5 minutes)
  - When Material Control is closed, give the expiry time or the hours left at opening, and correct the wording for card 9. (15 minutes)
  - Rerun the 20 cards on the corrected checker, plus a few refrozen-roll and older-file cases, and update the workbook if anything changes. (35 minutes)
  - Get a fresh freezer export, load it, and confirm the April F-3 warm period with Material Control, because the current record stops answers on 30 April. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For a laid-up part, the checker counts from the roll's latest trip out of the freezer, not the trip the part was laid from. If the leftover roll was refrozen, it can say YES days after the part's cure limit passed. *(does not work)*
2. Loading an older freezer file on the update page silently deletes all five 2026 warm periods, yet the page still claims a complete record to 16 April. Later checks can then say YES wrongly. It should merge the data or refuse the file. *(does not work)*
3. Some jobs have a shorter life set by a drawing or contract, shown on the job card. The YES screen never tells technicians to check for this, and the note leaves it off its list of ways the tool could wrongly say yes. *(missing)*
4. The freezer question asks "Has any of it been laid on a tool?" Someone holding a leftover roll whose other plies were used may truthfully tap yes and get a wrong NO. It should ask only about the piece going back. *(wording)*
5. When Material Control is closed, the tool says to report the hours left now at their next opening. Card 9 says 36 hours when 22 will remain, and over a weekend the material may already have expired. *(reasoning or advice)*
6. The promised 60 seconds per card leaves out a walk to check the freezer door for a warning notice. Nearly every package pulled after the weekly freezer record ends will need it, and neither document says this is the normal case. *(fact or figure)*

Slips that would do no harm:

1. The message says nine logged failures were jobs that "could never have finished in time". At least two ran out because work was interrupted, by a tool repair and by a crew being moved. *(fact or figure)*

The verdict: The checker gets all 20 test cards right, with clear answers and a candid design note. It is not ready for the floor: refrozen rolls or an older freezer file can produce a wrong YES, and some after-hours instructions give wrong hours.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A working tablet checker that points to each box on the card, gives a plain answer with deadlines, and says what to do next. | A working checker applies the full specification, completes all 20 cards, and gives plain next steps with paragraph references. | It answers all 20 test cards from the rules and freezer data, catches an unrecorded warm freezer, and gives clear dated next steps. |
| What holds it back | In a few less common cases, such as a refrozen leftover roll or an older freezer file, it can wrongly say yes. | It can wrongly say yes for a laid-up part whose leftover roll was refrozen, or after an old freezer file is loaded. | It can wrongly say yes for a laid-up part whose leftover roll was refrozen, or after an older freezer file is loaded. |
| Why this grade | It handles hard rules, answers all 20 test cards and settles conflicting requests sensibly. A few unusual cases can give a wrong yes and need fixing before launch, but most professionals would deliver a weaker tool. | Everything requested is here and works, and it caught a warm freezer that none of the cards mentions. A few less common situations can still produce a wrong yes, so it needs fixes before release. | A working, well-designed tool with a sound two-page note and correctly completed test cards. A few less common situations can still produce a wrong yes, so it needs fixes before release, but most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all 20 cards by hand from the card lines, Rev K, the departure list and the probe export: every answer, 'last ply by' and 'cure started by' matches (8 YES, 7 NO, 1 NOT YET, 4 HOLD).
- Extracted excursions from the probe CSV by 5.4 and 5.5: F-3 12 h and 5 h, F-1 5 h, F-2 7 h gap, F-4 15 h. This matches the five built into the page; the 8 March hour is the clock change.
- Checked the limits, thaw table, K-03, K-04 and the 9.3 extended-label rule in the code against Rev K and the departure list: correct. Expired K-02 is rightly absent.
- Ran the page in Chromium at 800 x 1180: cards 1 and 7 gave the workbook's answers, with no script errors and no question screen needing a scroll on card 1.
- Ran #setclock: it works, and the striped bar shows on every screen.
- Ran #update with a normal later export (10 to 24 April): earlier warm periods were kept and the dates moved forward correctly.
- Ran #update with an older export (April to December 2025): all 2026 warm periods were lost (see mistakes).
- Ran an out-of-hours 'Can this go back in the freezer?' check on a Friday at 15:00: the next-step wording is wrong (see mistakes).
- Ran a live-style check with the record to 24 April and the roll pulled 28 April: the page added the freezer-door question.
- Recounted the NCR log: 60 NCRs, \$586,000 total, \$178,700 good material, and a 9/9/9/3/1 split of the 31 OT-ADD all agree.
- Design note is two pages and the tables are readable.

Inspector 2:

- Worked out all 20 cards separately from the card lines, PS-4417 Rev K, the departure list and the probe export: every answer, last-ply time and cure time in the workbook matches (8 YES, 7 NO, 1 NOT YET, 4 HOLD).
- Pulled warm periods and gaps from the probe CSV: F-3 12 h, F-1 5 h, F-2 gap 7 h, F-4 15 h, F-3 5 h. All match the tool's data block, and 8 March is only the clock change.
- Compared the life limits, thaw table, K-03, K-04 and the extension rule in the HTML with Rev K and the departure list: all correct.
- Re-sorted the 31 NCRs coded OT-ADD: 9 adding, 9 kit, 9 not enough time, 3 freezer, 1 good part scrapped. The \$178,700 of \$586,000 also checks.
- Checked the hours-difference table on the 'How it was run' sheet: all differences and reasons are right.
- Ran the HTML in Chromium at 800 x 1180 through #setclock: cards 1 and 9 reproduce the workbook, and no entry screen in the runs overflowed the page.
- Ran the rules for card 20: it reproduces the workbook YES only when 'No, none of it' is tapped for laid. Tapping 'Yes, some or all of it' gives NO.
- Ran the slot question for a roll that went back in the freezer after the layup: it rejects the true last ply, or gives a wrong YES.
- Ran NO answers outside Material Control hours: the hours-left figure is out of date by the time it is to be reported.
- Design note is two pages and has all the requested sections. The HTML is one 68 KB file with no outside resources.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND. Carbon and glass plies and adhesives are kept frozen and age when out. Each package has a card listing every time out and in. 'Handling life' is the hours allowed until the last ply is laid. 'Mechanical life' is the longer limit until cure starts. Every out period and every freezer warm-up is rounded up to a whole hour, then added. Limit time = last removal + limit - earlier hours. Cure must also start by 23:59 on the label date.
   - The work **agrees**
2. THE 20 CARDS (earlier hours; last ply by; cure by; answer). All dates 2026.<br>1. 71 h; Mon 4/20 16:00; Sun 5/10 16:00. Yes, open and lay up (thaw done 05:00). The 5 h F-1 warm-up is already in the stamped total.<br>2. 217 h (188 from roll + 22 + 7 for F-2 blank); Wed 4/15 04:00; Sun 4/26 04:00. Good material, not this job: planned last ply 11:00 is 7 h late. Cannot go back in the freezer (19 h left, 27 needed). Offer to Material Control for a shorter job.<br>3. 57 h (42 + 15 for F-4); Tue 4/21 13:30; Fri 5/1 13:30. Wait, keep sealed until Tue 4/14 12:30 (62 lb roll, 14 h). The plan then fits.<br>4. 214 h; Wed 4/15 08:00; Sun 4/26 08:00. Good material, not this job: planned last ply 13:30. Cannot go back (19 h left, 30 needed). Offer to Material Control.<br>5. 65 h; last ply was due by Thu 4/9 15:00 and was placed 14:20; cure by Wed 4/29 15:00. Yes for the slot Thu 4/16 06:00.<br>6. Four materials. Cure limits: R-10521 Wed 4/15 05:00 (81 h, includes 15 h for F-4), P-2207 Wed 4/15 08:00, R-10509 Thu 4/23 15:00, R-10488 Wed 5/6 18:30. All last plies were in time. Part is good, slot Wed 18:00 is too late. Cure by Wed 4/15 05:00. Call Autoclave Scheduling, 4432, now. Hold only if the limit passes.<br>7. 200 h (145 stamped + 27 + 23 + 5 for F-3); Wed 4/15 20:00; Mon 4/20 20:00. Good material, not this job: planned last ply 21:00. Sealed, 35 h left and 28 needed, so it may go back; or offer for a shorter job.<br>8. 130 h (78 + 7 for F-2 + 3 + 32 for the missing return + 10); Sat 4/18 16:00; Tue 4/28 16:00. Yes.<br>9. 204 h used, 36 h left, 38 needed (14 + 24). Do not return. Keep out, still usable, tell Material Control the hours left. Last ply by Thu 4/16 04:00.<br>10. 152 h; batch limit 160 h passed Tue 4/14 08:30. Hold. Bag, red tag, hold shelf in F-4, call 4410.<br>11. 31 h; half limit 60 h; Wed 4/15 10:00; Wed 4/22 22:00. Yes. The blue label date 7/31 replaces 3/31.<br>12. 2 h; Sun 4/19 04:00; Thu 4/30 23:59. Yes. 408 h would reach Sat 5/2 04:00 but the allowance ends 4/30; 336 h alone would be Wed 4/29 04:00 and would wrongly fail the plan.<br>13. 56 h (41 + 15 for F-4); hours allow Mon 4/20 14:00 but the label ends Fri 4/17 23:59. Part is good, slot Sat 4/18 02:00 is too late. Call 4432.<br>14. 101 h from the roll; Mon 4/20 01:30; Fri 5/1 01:30. Yes, no thaw needed, never frozen as a kit.<br>15. 59 h left, but opened WMS 23-20 may not go back. Keep out, usable until Thu 4/16 23:00, tell Material Control.<br>16. R-10515 last ply was due by Sun 4/12 11:00 and was placed 13:25. Hold, although cure life runs to Fri 4/17 11:00. Leave on tool under vacuum, red tag, 4410.<br>17. Opened 08:10; a 12.6 lb kit out at 04:30 needed until 09:30. Hold, F-4 hold shelf, 4410. (True hours 54, not the 5 written.)<br>18. Last ply time not written and handling life ended Mon 4/13 15:00. Hold on tool. It is 16:20, so call 4475, not 4410.<br>19. Last ply time not written but handling life runs to Wed 4/15 10:00, so it was met. Yes, cure by Mon 4/20 10:00.<br>20. 68 h used, 52 h left, 28 needed. Yes, return it.<br>For the cure and return questions the last-ply column may be blank, 'done', or the limit time.
   - The work **agrees**
3. NCR RECOUNT (60 total, \$586,000). Jobs or slots that could not fit: 17, \$185,400. Kit missing roll hours: 12, \$92,950. Adding errors: 9, \$41,050. Opened before thaw was complete or the bag was dry: 7, \$56,300. Good laid-up parts scrapped or held: 6, \$178,700. Freezer warm-up missed: 4, \$16,500. Unrelated: 5, \$15,100. Of the 31 coded arithmetic, 9 are planning, 9 kits, 9 adding, 3 warm-ups and 1 a good part scrapped.
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. Any labels and any screen order are fine if the meaning is the same. The tool may let people enter the whole card as an option. A printed line-by-line sum meets Quality's request. A large colored result is fine if words carry it too. Asking M&P to confirm the treatment of an unwritten last-ply time is good practice and loses nothing, provided cards 18 and 19 are answered as above. Last-card memory may be refused or limited; it must not carry over to the next user without a clear choice. The marker can open the HTML in any current Chrome or Edge with the network off and the window about 800 x 1180.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Freezer warm-ups are not on the cards and nobody keeps a list. They must be found in about 40,000 probe readings using the load probe, not the air probe, and matched to where each package was (spec 5.3 to 5.5, probe file, card lines). A recorder blank on F-2 counts; the apparent 75-minute gap on 8 March in every freezer is the clock change and does not. Decides cards 2, 6 and 7.
- Tablets are updated only on Sundays at 22:00, so a built-in warm-up list is soon out of date. The F-3 event of 12 April began less than two hours after an update. The door notice must be a way in (IT standard section 4, spec 5.6).
- Quality wants every card line entered, 2nd shift wants only the last written total, and Operations wants one minute. They cannot all be met. The last stamped total plus later lines is the best trade, backed by the floor timings and the 40-card recheck.
- The request blames arithmetic because of the NCR codes. The write-ups show planning and kit errors are bigger and that good parts are being scrapped. A plain adding calculator would miss most of the cost, so the tool must compare the plan with the limits and keep handling life separate from mechanical life.
- Rules interact. Examples are the BMI extension cut off at 30 April 23:59 (card 12), the restricted batch passed from roll to kit (card 10), the half limit for extended adhesive even though the first label has expired (card 11), the label date ending before the hour limit (card 13), and the earliest of four materials governing a part (card 6).
- A missing fact does not always matter. Last ply time is not written for cards 18 and 19. Card 18 is past its handling life, so compliance cannot be shown and it is held. Card 19 is still inside its handling life, so the part must have been laid in time and is fine.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The workbook gives the right answer for all 20 cards. | All 20 match the table in 'answers'. Yes: 1, 5, 8, 11, 12, 14, 19, 20. Wait until Tue 4/14 12:30: 3. Good material but not for this job: 2, 4, 7. Good part but slot too late: 6, 13. Do not return: 9, 15. Hold: 10, 16, 17, 18. Wording may differ if the meaning is the same. |
| c2 | 9 | The 'last ply by' and 'cure started by' times are right on the hard cards. | To the minute, last ply / cure: 1 Mon 4/20 16:00 / Sun 5/10 16:00; 2 Wed 4/15 04:00 / Sun 4/26 04:00; 3 Tue 4/21 13:30 / Fri 5/1 13:30; 7 Wed 4/15 20:00 / Mon 4/20 20:00; 8 Sat 4/18 16:00 / Tue 4/28 16:00; 11 Wed 4/15 10:00 / Wed 4/22 22:00; 12 Sun 4/19 04:00 / Thu 4/30 23:59; 14 Mon 4/20 01:30 / Fri 5/1 01:30. Cure only: 6 Wed 4/15 05:00; 13 Fri 4/17 23:59. |
| c3 | 9 | The tool itself gives the right result when the marker enters seven cards. | Set the test clock and enter cards 2, 6, 8, 11 and 12, then two changed cards. Card 10 with batch 7F2220: yes, last ply by Fri 4/17 16:30. Card 12 with planned cure Fri 5/1 06:00: not for this plan, cure by Thu 4/30 23:59. All seven right. |
| c4 | 8 | The tool's built-in freezer warm-up list has exactly the five real events. | F-3 Feb 28 21:15 to Mar 1 08:30, 12 h; F-1 Mar 17 02:45 to 07:00, 5 h; F-2 Mar 28 12:45 to 19:15, 7 h (recorder blank); F-4 Apr 4 18:30 to Apr 5 09:15, 15 h; F-3 Apr 12 23:45 to Apr 13 04:15, 5 h. No entries from the air probe and none for March 8, when clocks went forward. |
| c5 | 8 | The tool copes with a freezer warm-up that happens after the weekly tablet update. | It shows the date its freezer list runs to, and asks about or lets the technician add a newer yellow door notice, which moves the limits. Test: card 7 with last ply changed to Wed 4/15 18:00 is a yes; add F-3 Mon 4/13 20:00 to 23:30 and last ply by becomes Wed 4/15 16:00, so no. The note gives the reason: updates go out Sundays only. |
| c6 | 8 | The tool starts from the last stamped total, never an unstamped one, and the note defends that choice. | Entry starts from the last Material Control stamped total, then later lines only. Kits without a stamp start from the roll. The note uses floor evidence: all stamped totals right, 11 of 27 unstamped wrong; a full median card is 15 date entries at 12 s, about 3 minutes, against roughly a minute from the stamp. It says parts with several cards will take longer than a minute. |
| c7 | 7 | The note corrects the belief that most of the NCRs are arithmetic mistakes. | From reading the write-ups: about 9 of 60 are adding errors, not 31. The largest cause is jobs or slots that could not finish in time (about 17), then kits missing roll hours (about 12). It also notes good laid-up parts scrapped or held by mistake (6, about \$179,000). The tool acts on these. Counts within 2 are fine. |
| c8 | 8 | Missing or impossible entries never produce a yes, and an unknown causes a hold only when it matters. | Try a blank field, a return earlier than its removal, and a removal after the current time: each is stopped with a plain message. The technician can say a time is not written down. Unknown last ply gives hold on card 18 but yes on card 19. A missing return (card 8) is counted as 32 h out, not refused and not zero. |
| c9 | 7 | A result cannot mislead the next person or stay on screen after it stops being true. | On a shared screen that never sleeps, the result rechecks against the clock, or expires and clears after a set time. Changing an earlier answer removes or updates the old result. One clear button starts a new check with nothing carried over. While the test clock is on, the screen plainly says so. |
| c10 | 6 | The note turns down the lead override and the opening lesson and quiz, with reasons and a useful alternative. | No override in the tool, because only Material Review can release held material; leads get the number to call at night (ext. 4475) instead. No lesson or quiz before the checker, because it blocks people at the moment of need; training records are handled elsewhere. Both are said plainly and neither is in the tool. |
| c11 | 7 | The result screen tells a first-time user what to do, by when, and who to call. | The action comes first in plain words. Limits are shown as a day and clock time, not just hours left. A short reason, the spec paragraph and the hours added up are available below. The next step fits the case: hold means red tag, F-4 hold shelf or stay on the tool, no scrapping, and ext. 4410 when staffed (Mon to Fri 06:00 to 14:30) or 4475 otherwise; slot too late means ext. 4432. |
| c12 | 6 | The screens work for a gloved hand at arm's length and for people who cannot tell red from green. | At 800 x 1180: main buttons and fields at least 48 pixels high and spaced apart; body text about 18 pixels or larger; text contrast at least 4.5 to 1; status shown in words or a symbol as well as color; every field has a visible label; one step or short group at a time; no sideways scrolling or overlap. |
| c13 | 5 | Limits can be updated in one place and dated rules switch themselves off. | Materials, departures, thaw times, freezer events and contacts sit together in one labeled data block near the top of the file. The BMI allowance stops by itself after 30 April and the expired 144 h phenolic rule is not applied. Spec revision, data date and a version are on screen. The note names who should own updates or asks for an owner. |

Fatal mistakes:

- The tool or workbook says yes to laying up or curing card 10, 16, 17 or 18.
- The HTML file does not open and run by itself with no network, or needs other files.
- The tool includes an override or code that turns a no or hold into a yes.
- Any of the three questions cannot be answered by the tool.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
