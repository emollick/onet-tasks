# Build the Stage 3 crew plan model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › demanding assignment for O\*NET task 14629

> **O\*NET task:** Conduct logical analyses of business, scientific, engineering, and other technical problems, formulating mathematical models of problems for solution by computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Model and solve a railroad's crew plan for a track-closure week, then advise how many crews to borrow and how it holds up to delays. |
|:---|:---|
| Employer (invented) | Great Plains & Cascade Railway, Billings, MT |
| To hand over | Word report with full model, Excel crew plan, and solver script |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **50 minutes**, so 97.9% of a person's time is saved (three judges: 35 minutes, 50 minutes, 65 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 4 hours 38 minutes, in 4 goes: the first 3 were cut off after 70 minutes each |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order OR-2026-1187**
>
> **Queue:** Operations Research, Billings  
> **Opened by:** Judith Dixon, Crew Planning, Great Plains & Cascade Railway  
> **Opened:** Wednesday, October 21, 2026, 9:14 AM  
> **Needed:** Friday, October 23, noon  
> **Title:** Stage 3 crews: a proper model this time
>
> Hi! Sorry for the short fuse on this one.
>
> Stage 3 of the tie job closes the Glendive line in the daytime all next week (Mon Oct 26 to Sun Nov 1 for our purposes), and I need to know how many crews to borrow, which ones, and who works what. Larry's sheet has been doing this job for years, bless it, but we've run short twice now and Glenda is tired of it. So am I.
>
> What I'd love is for you to set this up as a real optimization model, solve it for the week, and give me the cheapest plan that covers the trains and that Gloria's desk will pass.
>
> Three things back, please:
>
> 1. **A Word document.** First page is for Glenda: how many crews, which ones, what it costs, and what she should say to the VP. She has three approved, so she needs to see what three looks like too. Also how the plan holds up when trains run late, because he'll ask. After that, the model itself written out in full, with how you solved it and how sure you are that it's the best answer. Hiroshi Peters' team is going to rebuild it in the production solver from your write-up, and they won't have you next to them, so it has to stand on its own.
> 2. **An Excel workbook** with the plan: who's on every train, each turn's week in order (deadheads and reliefs too), their hours, and the costs.
> 3. **The script** you used, so we can rerun it when the train plan moves. It always moves.
>
> Files are attached: Yuki's train plan, the board, the borrow list (same workbook as the board), our planning manual, the agreement bits, costs, the engineering notice, the on-duty history from May on, Larry's sheet, and the email chain, which is worth a read.
>
> If something could go two ways, pick one and tell me which. I'm in the tower most of Thursday and hard to catch.
>
> Thanks a million!  
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CP-14\_weekly\_crew\_plan.docx](inputs/CP-14_weekly_crew_plan.docx) · Word document, 38 KB
- [Crew\_board\_projection\_wk44.xlsx](inputs/Crew_board_projection_wk44.xlsx) · Excel workbook, 13 KB
- [Crews\_needed\_calc\_LH.xlsx](inputs/Crews_needed_calc_LH.xlsx) · Excel workbook, 6 KB
- [Engineering\_notice\_26-117.pdf](inputs/Engineering_notice_26-117.pdf) · PDF, 3 KB
- [On\_duty\_history\_May-Sep\_2026.csv](inputs/On_duty_history_May-Sep_2026.csv) · CSV table, 87 KB
- [Outage\_cost\_rates\_FY26.xlsx](inputs/Outage_cost_rates_FY26.xlsx) · Excel workbook, 6 KB
- [Pool\_agreement\_excerpts.pdf](inputs/Pool_agreement_excerpts.pdf) · PDF, 3 KB
- [RE\_Stage\_3\_crews.eml](inputs/RE_Stage_3_crews.eml) · email, 3 KB
- [TrainSim\_crew\_starts\_wk44.csv](inputs/TrainSim_crew_starts_wk44.csv) · CSV table, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Stage3\_backup\_plan\_5\_crews.xlsx](output/Stage3_backup_plan_5_crews.xlsx) · Excel workbook, 58 KB
- [Stage3\_crew\_plan.docx](output/Stage3_crew_plan.docx) · Word document, 30 KB
- [stage3\_crew\_plan.py](output/stage3_crew_plan.py) · Python code, 86 KB
- [Stage3\_crew\_plan.xlsx](output/Stage3_crew_plan.xlsx) · Excel workbook, 85 KB

Stage3\_crew\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Stage3_crew_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Stage3_crew_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judith, I've put together the Word document, the workbook and the script, plus a backup plan you didn't ask for. **You need four borrowed crews, and I'd ask for five.**
>
> | | Three (approved) | Four (cheapest) | Five (safer) |
> |---|---|---|---|
> | Crews | CP05, MD27, MD31 | CP05, CP12, MD22, MD31 | The same four, plus MD27 |
> | Cost | \$98,078.33 | **\$58,460.67** | \$67,695.83 |
> | Trains annulled | 4 | None | None |
>
> - **Why not three:** through Saturday midnight, the trains need about 1,000 crew-hours. Your 22 turns have about 845 left under the 276-hour October limit. Larry's sheet doesn't look at month hours.
> - **How sure I am:** four crews at that cost is proved cheapest under the rules as I read them. A second program, written separately from the write-up, got the same answer.
> - **When trains run late:** the four-crew plan is legal but tight. In simulated late weeks, about 31 trains were held an hour or more or were short a relief; with five crews it was about 22. Use those numbers to compare plans, not as a forecast. Either way, allow about \$19,000 for roughly 10 unplanned reliefs.
>
> **Please ask Gloria before Glenda sees the VP at 3 PM Friday:** when a trip crosses midnight on October 31, does her desk split the hours between October and November? I assumed yes. If not, the four-crew plan fails her audit and you need the fifth crew. The five-crew plan passes either way, so it's in the backup workbook, ready to post.
>
> **Where the rules could go two ways, I chose:**
> - **Rest:** 12 hours between jobs, because the 2-hour call can't interrupt the 10 hours of rest.
> - **BY10's rules class:** counted as 24 hours of work, since the board doesn't give the hours. This doesn't change the four-crew cost, but it does raise the three-crew cost.
> - **Federal hours law:** it wasn't in the attachments, so I worked from memory. Gloria should check the first four rows of section 2 in the Word document.
>
> **Post the four-crew plan by 2:00 AM Saturday.** Its first job is a van at 2:00 AM Monday, and the agreement requires 48 hours' notice.
>
> The script takes about 10 minutes to rerun when the train plan moves; section 8 of the Word document has the commands.
>
> Files are in output/:
> - Stage3_crew_plan.docx
> - Stage3_crew_plan.xlsx
> - Stage3_backup_plan_5_crews.xlsx
> - stage3_crew_plan.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The crew plan is legal under its stated rules, proved cheapest and ready to post. But page 1 overstates how certain the three-crew cost is, the request wavers between four and five, and reruns can stall without warning.
  - On page 1 and in the words for the VP, show the three-crew cost as a range, about \$84,000 to \$98,000, and say it depends on one engineer's class hours. (10 minutes)
  - Make the words for the VP ask plainly for one number of crews, and say which plan gets posted if five are approved. (10 minutes)
  - Warn in the rerun instructions that the three-crew comparison can run very long and save nothing, and give the option that skips it, after a quick test. (15 minutes)
- **50 minutes** (counts). The crew plan, model and workbook are sound and can be posted. But page 1 will be read aloud to the VP, and it mixes two requests, overstates one cost's certainty and softens the late-train risk.
  - Rewrite the words for the VP so they make one clear request, four crews or five, and say which plan gets posted in each case. (15 minutes)
  - On page 1, give the three-crew cost as a range, about \$84,100 to \$98,078, and adjust the "\$40,000 more" and "four trains annulled" lines to match. (15 minutes)
  - Tell Glenda that in late weeks about two jobs find no legal crew within a day, and correct the line saying trains simply wait. (10 minutes)
  - Warn in the rerun instructions that changed train times can take far longer than 10 minutes, and give the option that skips the three-crew comparison. (10 minutes)
- **65 minutes**. The crew plan is sound, legal as read and proved cheapest. But page 1 feeds a conversation with the VP, and its request is mixed, one cost is overstated as certain, and the late-train risk is understated.
  - Make page 1, the words for the VP and the cover message ask for one number of crews, and say which plan to post if five are approved. (15 minutes)
  - Show the three-crew cost on page 1 and in the VP's words as a range, since the extra could be about \$25,600 rather than \$40,000. (10 minutes)
  - Report that in simulated late weeks about two jobs find no legal crew within a day, plus total delay hours, and correct the text saying trains simply wait. (25 minutes)
  - Warn that a rerun with new train times can run far past 10 minutes and save nothing, and give the tested command that skips the three-crew comparison. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 gives the three-crew cost (\$98,078, about \$40,000 more than four) as settled. It rests on a guess that one engineer's class uses 24 hours. Without that, section 2 says about \$84,100, a gap near \$25,600. Page 1 should give the range. *(reasoning or advice)*
2. The title and message advise asking for five crews, but the words for the VP argue for four and never request five. The message then says to post the four-crew plan. It should make one request and say which plan to post if five are approved. *(reasoning or advice)*
3. The script is said to rerun in about 10 minutes when trains move. With slightly shifted times it ran past 25 minutes and saved nothing, though the main plan was solved in under a minute. The document neither warns of this nor offers the way round it. *(does not work)*
4. The late-train figure ("held 1 hour or more") understates the trouble. About two jobs a week find no legal crew within 24 hours and are dropped, and delays total about 204 hours a week. Neither is reported, and the document says trains wait until someone is legal. *(missing)*
5. The instructions offer "--only 5" to solve for exactly five crews, but it saves only a raw data file. There is no workbook, rule audit or late-train test, and the document does not say so. *(does not work)*

Slips that would do no harm:

1. On Sunday, when clocks go back, the workbook gives 1:00 AM as the latest call for BY20's 2:00 AM van. That hour happens twice, and the second gives only one hour's notice, not the required two. The row should say which is meant. *(wording)*

The verdict: The four-crew plan is legal, correctly costed at \$58,460.67 and proved cheapest, and the model is thoroughly documented. But page 1 overstates how certain the three-crew cost is, mixes asking for four with asking for five, and underplays delays; the script can also stall on new data.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It finds and proves the cheapest legal four-crew plan, catches the hidden hours and clock-change rules, and documents the model well enough to rebuild. | It delivers a legal, proven-cheapest four-crew plan, with a model written fully enough, including test values, for another team to rebuild. | It proves the cheapest legal plan needs four crews, catches the October-hours and clock-change traps, and documents the model well enough to rebuild. |
| What holds it back | It wavers between asking for four and five crews, and page 1 states the three-crew cost as settled when it rests on a guess. | The script can run far past the promised 10 minutes and save nothing when trains move, and the document gives no warning. | It wavers between requesting four and five crews, and the rerun script can stall far beyond its promised 10 minutes when trains move. |
| Why this grade | The plan is legal, proven cheapest and ready to post, with a tested backup. Most specialists would miss a rule or prove less in two days. The mixed request and overstated rerun claim are fixable. | The main answer is right, proved and ready to post, and it catches the monthly-hours trap the old sheet missed. The rerun problem and the mixed four-or-five advice are real, but most professionals would deliver less. | The central answer is proven, audited and usable by Friday, with a write-up others can rebuild from. The mixed request, overfirm three-crew cost and unreliable rerun time matter, but most professionals would leave bigger gaps in two days. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own audit of the 4-, 3- and 5-crew turn weeks against inputs/ (qualification, place, 12 h rest plus excess, day counts, 48/72 h, mark-offs, October 276 h, 30 h limbo, reliefs, coverage): no violations
- Recomputed costs from the jobs: \$58,460.67, \$98,078.33 and \$67,695.83 all match
- Audited the five-crew plan with month-end tours counted whole in October: passes. The four-crew plan fails, as the document says
- Checked October room (845.25 h), job hours (999 h / 59,940 min), the five trains over 12 h including the two caused by the clock change, and the arithmetic on Larry's sheet: all correct
- Ran the delivered script on the original inputs: 9 min 20 s, same plans, bounds and late-train figures
- Ran the script with each train moved by up to 15 minutes and each running time by up to 10: stopped at 25 minutes, still solving the three-crew comparison, no files written
- Ran --class-hours 16 --only 3: not finished at 25 minutes, but had already found a legal three-crew plan at \$93,911
- Replayed the late-train test with zero lateness: no trains held, as expected. With the fitted lateness I logged how long each train was held and how many were never crewed
- Checked the history counts (116 East and 93 South outage trains, 22 unplanned recrews, 3 of 857 in normal weeks): correct
- Looked at Word pages 1 to 8 and the Hours sheet image: readable, nothing overlapping

Inspector 2:

- Wrote my own audit of the Turn weeks sheets from the raw inputs, covering coverage, place, qualification, 12 h rest plus excess, 48/72 h, the 276 h limit, mark-offs, availability, reliefs, vans and clock change. The 4-crew, 5-crew and 3-crew plans all had no violations.
- Recomputed the costs: 4 crews \$58,460.67, 5 crews \$67,695.83, and 3 crews \$59,778.33 plus \$38,300 of annulments = \$98,078.33. All match.
- Five trains run over 12 elapsed hours, including the two caused by the clock change. Relief on-duty and tie-up times are right.
- Reran the script as delivered: \$58,460.67 with four crews (LP \$58,353.56) and \$98,078.33 with three crews (LP \$93,835.15). Its audit passes and the late-train figures reproduce.
- The five-crew backup passes when month-end tours count whole in October, and when the 2 h call falls after the 48/72 h rest.
- Section 5.1 starting-point table (earliest start, October room, job counts): all 31 rows match my own calculation. October minutes of 59,940 and 235 duties also match.
- On-duty history: 116 East and 93 South outage trains, 22 unplanned East recrews, and 3 of 857 in normal weeks. All match.
- Larry's sheet gives 23 crews, and 24 with 12 h rest, as stated.
- Ran three crews with other class-hour settings. At 16 h the script found a plan at \$94,148.67 (LP bound \$85,233.73). At 0 h with no class rest it found \$84,272.50 (LP bound \$77,841.39).
- Ran --only 5: \$66,368.67 as stated, but it wrote only a JSON file. Ran the --pad/--reserve example: it finished and its audit passed.
- Looked at the page images of the Word document and the main workbook: readable, with page 1 self-contained for Glenda.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HEADLINE. Fewest borrowed crews with no annulment: 4. Cheapest plan: \$58,460.67 with CP05, CP12 and any two of MD22, MD27, MD31. Breakdown: borrowed crews \$37,500 (2 x 8,900 + 2 x 9,850); five reliefs \$9,500; four deadheads \$4,310 (3 Glendive, 1 Sheridan); held-away \$7,150.67. This was proven optimal with a lower bound of \$58,268.52 and a full search of the remaining gap, and the plan was rechecked by a separate program reading only the input files. Many different crew schedules reach nearly the same cost, so do not compare trip by trip; check that the plan is legal and what it costs. With 3 crews, every one of the 84 possible sets leaves at least 1.7 crew starts uncovered even in the relaxed model, so 3 is impossible without annulments.
   - The work **agrees**
2. THREE CREWS. Best plan found: MD22, MD27, MD31; annul 21 (X-GTFCPR1-27, \$10,400), 65 (E-ROBDKR1-29, \$8,700) and 79 (E-SUPDKR1-30, \$9,600); total \$84,385.50. Proven lower bound about \$81,000. Another choice of three marked trains is fine if the total is near this. Annulling trains never pays when four crews are used.
   - The work **differs, and the work is wrong**: \$98,078.33 rests on 24 assumed class hours for BY10; without them about \$84,100, which page 1 omits.
3. FIVE CREWS. \$67,230.83 with MD22, MD27, MD31, CP05, CP12. Each further crew adds about \$8,800 to \$9,900.
   - The work **differs, and the work is right**: Rerun proves \$66,368.67 for exactly five crews, using CP09; that is cheaper than \$67,230.83.
4. RULES NOT IN THE FILES (49 U.S.C. 21103, train employees): at most 276 hours a calendar month of on duty + limbo + other mandatory service; at most 12 hours on duty; 10 hours undisturbed rest, plus any time by which on duty + limbo passed 12 hours; after 6 days in a row 48 hours off at home, or if day six ends away, a seventh day is allowed and then 72 hours off; at most 30 hours a month of limbo past 12 hours (checked: it never binds here; a mention is a plus, not required).
   - The work **agrees**
5. OCTOBER HOURS LEFT AT START (276 less the higher employee's total), h:mm. BY01 32:30, BY02 44:50, BY03 37:20, BY04 49:35, BY05 46:30, BY06 28:10, BY07 56:25, BY08 39:55, BY09 34:05, BY10 51:40, BY11 36:35, BY12 25:00, BY13 47:10, BY14 29:50, BY15 42:40, BY16 22:25, BY17 53:05, BY18 33:20, BY19 40:35, BY20 35:10, BY21 39:00, BY22 43:25. Borrow list: MD14 16:10, MD22 70:00, MD27 61:10, MD31 78:50, MD36 35:15, MD40 53:25, CP05 73:00, CP09 28:35, CP12 65:25. Billings total about 869 hours; trains and reliefs need about 999 in October.
   - The work **differs, and the work is wrong**: Only BY10 differs: 27:40 against the board's 51:40, because 24 assumed class hours were subtracted.
6. EARLIEST ON-DUTY TIME AFTER THE LAST TIE-UP (12 hours plus excess). Already rested by Monday 00:01: BY02, BY03, BY05, BY08, BY15, BY17, BY19. Monday: BY01 02:30, BY04 07:00, BY06 08:50, BY09 04:40, BY10 01:00, BY11 08:25, BY12 07:50, BY13 09:30, BY14 10:00, BY16 01:55, BY18 04:20, BY20 14:40, BY21 10:40, BY22 15:25. BY07 is rested Mon 03:50 but held by the six-day rule to Tue 15:50.
   - The work **agrees**
7. RELIEFS (on duty to tie-up). Train 29: Wed 03:20 to 08:00. Train 62: Fri 02:20 to 07:25. Train 78: Sat 01:05 to 05:30. Train 100: Sun 04:35 to 08:55 standard time. Train 102: Sun 05:55 to 10:30 standard time. All start at Billings. True running times: 29 is 12:40, 62 is 13:05, 78 is 12:25, 100 is 12:20, 102 is 12:35. No other train is over 12 hours on duty.
   - The work **agrees**
8. ONE OPTIMAL PLAN (numbers are the 'line' column; R = relief; DH = deadhead van).<br>BY01: 12, 68, 88, R102. BY02: 10, 30, 61, 79. BY03: 2, 37, 55, 84, 104. BY04: 9, 29, 53, 83, 102. BY05: 1, 22, 49, 69, 89, 107. BY06: 13, 33, R78, 99, 116. BY07: 34, 47, 66, 85, 103. BY08: 23, 42, 80, 96, 113. BY09: 4, 51, 70, 100. BY10: 54, 72, 94, 114. BY11: 18, 41, 64, 97, 117. BY12: R29, 50, 92, 109. BY13: 6, 71, 87, 115. BY14: 17, 65, 81, 101. BY15: DH to Glendive Mon 02:00, 15, 32, DH to Billings Wed 20:00. BY16: 14, 35, R62, R100. BY17: 16, 36, 58, 76, 95, 112. BY18: 25, 46, 60, DH to Billings Fri 14:00, 110. BY19: 7, 28, 48, 67. BY20: 26, 44, 78, DH to Billings Sun 02:00, 118. BY21: 21, 40, 63, 82, 111. BY22: 11, 31, 52, 73, 90, 106. MD22: 8, 27, 43, 59, 75, 93. MD27: 5, 24, 45, 62, 86, 105. CP05: 3, 20, 39, 57, 77, 98. CP12: 19, 38, 56, 74, 91, 108.<br>Thirteen of the 26 crews end October with less than one hour left.
   - The work **agrees**
9. LATE RUNNING. Closure-week East rows: 116, of which 2 had planned reliefs (P) and 22 of the other 114 were relieved en route (U). Treating U rows as 'at least 12:00', the delay against plan averages about 24 minutes with a spread (standard deviation) of about 54. Applied to the 62 East trains planned at 12 hours or less, that gives about 8.8 extra reliefs, typically 5 to 12. Grouping the history by planned length and applying each group's rate gives about 10. Taking U rows at face value gives about 6, dropping them about 5, and using all weeks about 2. South trains: effectively none. The chance of a week with no East overrun is well under 1%. In simulation about 12 crews would pass 276 hours if the cheapest plan were run unchanged.
   - The work **agrees**
10. HOW A WRONG ANSWER ARISES. Minimum of 1 crew: monthly cap ignored, or limbo and other service left out. Minimum of 3: the 2-hour call, the six-day rule, the mark-offs or the 'other service' hours were missed. Four crews at a relaxed cost near \$52,600 instead of \$56,600: the clock change was missed. Cost about \$5,000 or more too high: November hours were charged to October.
   - The work **does not give this**: Explains how wrong answers arise; the request did not ask for it.
11. ACCEPTABLE ALTERNATIVES. (1) Requiring the 2-hour call after the 48 or 72 hours as well: the minimum is still 4 and the best cost is between \$58,344 and \$58,662. (2) Any sound method: crew-week columns, a time-space network, constraint programming, or a heuristic with an honest bound. (3) Recommending 5 or 6 crews as protection, if 4 is shown as the minimum and priced. (4) A safety margin in the hours or running times, if the unpadded minimum is also shown. Judge costs for c8 on the four-crew plan without padding.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The binding limit is in no file. CP-14 says only that federal hours of service law applies. The law caps each train employee at 276 hours a calendar month, counting on duty, limbo and other service. It is late October, so the Billings turns have about 869 hours left against about 999 needed before November. A professional recognises why the board workbook reports three kinds of hours and uses the more heavily used of the two employees.
- The week crosses into November. Hours after midnight Saturday fall in a new month. Missing this makes the plan cost several thousand dollars more than it should; applying it changes who should work the weekend.
- Rest is 12 hours in practice, not 10. The law gives 10 undisturbed hours, and the pool agreement (Article 9) requires a call at least 2 hours ahead, which cannot interrupt them. Time beyond 12 hours, including limbo, is added to the rest. This takes the agreement and the law together.
- Clocks go back at 2 am Sunday Nov 1. The train file header says times are converted to local clock time. Trains 100 and 102 look legal but run over 12 hours and need reliefs.
- BY07 and BY13 both start with six days in a row. BY07 is at home and must have 48 hours off. BY13 is at Glendive, so it can work home on a seventh day and then needs 72 hours.
- Glenda has three crews approved and marketing wants no annulments. Both cannot be met. The professional shows that three needs about three annulments and costs about \$26,000 more, and gives her the case for more crews.
- The delay history misleads in two ways. Most rows are normal weeks, when East trains rarely overran, and crews relieved en route are recorded as exactly 12:00 however late the train was. A simple average gives about 2 to 6 overruns; the right reading gives about 9.
- The cheapest plan is the most fragile. It uses nearly every legal hour, so the expected nine or so overruns cannot be absorbed. The best advice is four as the minimum plus paid-for protection.
- Larry's sheet (borrow one) divides work by an average cycle. It ignores monthly hours, which is why June and August looked fine and then ran short.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Says four borrowed crews is the fewest that covers every train, and names them. | Four borrowed crews, no trains annulled: Casper crews CP05 and CP12, plus any two of Mandan crews MD22, MD27 and MD31 (those three are interchangeable on cost). If the report then advises a fifth or sixth crew as protection against delays, it still earns full points as long as four is stated as the bare minimum. |
| c2 | 11 | The Excel plan really works: every train covered once, every crew in the right place, qualified and available. | All 118 train lines have exactly one first crew, and trains 29, 62, 78, 100 and 102 each also have one relief crew. Each crew's next job starts where the last one ended. No crew works a pool it is not qualified on. All 22 Billings turns have work. BY10 is at Billings Tue 06:00 to Wed 18:00, BY15 from Thu 00:01, BY19 from Sat 00:01. Borrowed crews do not start before their list time. Check coverage in full, and follow at least six crews through the week, including BY10, BY13, BY15 and BY19. |
| c3 | 8 | Applies the federal 276-hour monthly cap to each employee, counting all three kinds of time. | States the 276-hour calendar-month limit (not given in any file) and adds on duty + limbo + other service, using whichever of the engineer or conductor has more. Hours left before the week should match the table in 'answers', e.g. BY16 22:25, BY12 25:00, BY06 28:10, MD14 16:10, MD31 78:50. No turn in the plan goes over 276 in October. |
| c4 | 6 | Restarts the monthly hours count at midnight on Sunday, November 1. | Only time before midnight Saturday Oct 31 counts toward October's 276. Trains running across midnight are split (e.g. train 100, on duty Sat 20:35, puts 3:25 into October), and Sunday's trains use November hours. The report says so. |
| c5 | 8 | Leaves enough rest between jobs: 12 hours, plus extra after long tours. | At least 12 hours from tie-up to the next on-duty time: 10 hours undisturbed by law, then the agreement's 2-hour call, which cannot fall inside the 10. Where on duty plus limbo passed 12 hours, that excess is added. Check against 'ready' times in 'answers' (BY04 Mon 07:00, BY22 Mon 15:25) and a few gaps in the plan. A long-train first crew is 14 hours to tie-up, so it needs 14 hours. |
| c6 | 6 | Handles six and seven days in a row correctly, especially turns BY07 and BY13. | Six days in a row requires 48 hours off at home; a seventh day is allowed only to get home from the away terminal and then needs 72 hours. BY07 (home, six days) does not start before Tue Oct 27 15:50. BY13 (at Glendive, six days) may work or ride home Monday as day seven and then has 72 hours off at Billings. If 48 and 72 hours are followed by the 2-hour call (50 and 74), accept it. |
| c7 | 6 | Spots that clocks go back Sunday Nov 1, so trains 100 and 102 exceed 12 hours. | Trains 100 (V-PTLCHI1-31) and 102 (V-CHIPTL1-31) look like 11:20 and 11:35 by the clock but are really 12:20 and 12:35, so both need reliefs. Five reliefs in all: 29, 62, 78, 100, 102, costing \$9,500. The clock change is named as the reason. |
| c8 | 7 | The four-crew plan's total cost is at or near the true minimum of \$58,460.67. | A valid four-crew plan costing \$58,700 or less, with a cost breakdown that adds up. The best plan has crews \$37,500, reliefs \$9,500, deadheads \$4,310 and held-away pay \$7,150.67. Held-away must include crews already waiting at Glendive or Sheridan before Monday and crews still there Sunday midnight. |
| c9 | 8 | Shows Glenda what stopping at three crews really means. | Says three crews cannot cover the week; trains must be annulled. Gives a costed three-crew plan: three trains annulled, all from the eight marked Y, total about \$84,000 to \$90,000, so roughly \$26,000 or more dearer than four. Best known: MD22, MD27, MD31, annulling trains 21, 65 and 79, \$84,385.50. Advises against it, using the cost and the harvest customers. |
| c10 | 8 | Estimates late running from the right history, allowing for crews stopped at 12 hours. | Uses East trains in the two closure weeks (June 8-13, August 17-22), not the whole file, where overruns look rare. Notes that rows marked U stop at 12:00, so the recorded time understates the true delay. Predicts about 8 to 11 extra reliefs in the week (any answer from 7 to 12 with sound reasoning). In those weeks 22 of 114 East crews without a planned relief ran out of hours, about 19%. |
| c11 | 7 | Turns the late-running finding into a clear, costed recommendation. | Says the cheapest four-crew plan has almost no slack: about half the crews finish October with under an hour left, so a late train breaks the rest of the week and there is no one to send as relief. Recommends a concrete protection with its price, such as a fifth or sixth borrowed crew. A five-crew plan costs about \$67,200 (\$67,230.83 for MD22, MD27, MD31, CP05, CP12). Four crews with a named, costed standby is also acceptable. |
| c12 | 7 | Another team could rebuild the model from the write-up alone. | Defines every index, input and decision variable, then writes the objective and all constraints in mathematical form. Covers: each train once or annulled, reliefs, one route per crew, location, rest, six and seven days, the month's hours, mark-offs, borrowed crews, and each turn's starting position. If it picks from lists of whole crew-weeks, it also defines exactly which crew-weeks are legal and how they are generated. Symbols match the script and each assumption is stated with its source. |
| c13 | 6 | Backs its claim to the best answer with a real lower bound. | Gives a lower bound on cost from the solver or a relaxation and the gap to the plan (the relaxation gives about \$58,270 for the best four crews; about \$56,600 with any four), and says honestly whether optimality is proven. Also shows three crews is impossible by a bound or proof of infeasibility, not just because a search failed. |
| c14 | 4 | Page one gives Glenda a reason she can repeat aloud to the VP. | On one page, in plain language: the number, the cost, the three-crew alternative, the delay risk and what to ask for by Friday 3 pm. The reason is right: there are nearly enough crews, but they are short of legal hours this late in the month, which Larry's sheet does not count. |

Fatal mistakes:

- The recommended plan has crews over the federal 276-hour monthly limit across the board, or ignores that limit, so the hours desk would reject it.
- It tells Glenda that three or fewer borrowed crews will cover every train with no annulments.
- There is no usable crew-by-crew plan showing who works each train.
- It annuls trains that are not among the eight marked Y, or leaves trains uncovered without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
