# Plan the Rocky River track repairs

[All jobs](../../../README.md) › [Transport](../../README.md) › [Transportation Inspectors](../README.md) › demanding assignment for O\*NET task 23855

> **O\*NET task:** Recommend remedial procedures to correct any violations found during inspections.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a rail test and track inspection into a repair plan, corrected slow orders, crew schedule, train-delay figures and a two-page memo to the VP Engineering. |
|:---|:---|
| Employer (invented) | Uwharrie & Catawba Railroad (regional freight railroad, about 900 employees), Charlotte, NC |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 14, 18, 18) |
| Left for a person after the AI | **40 minutes**, so 96.3% of a person's time is saved (three judges: 30 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Uwharrie & Catawba Railroad · Track Compliance chat · Monday, November 9, 2026**
>
> **Dana Duncan** 7:04 PM  
> Hey, are you around? Rail test car finished the Rocky River Sub today and Jonathan turned in his track inspection. I need the remedial action plan for all of it and I'm in budget meetings straight through tomorrow.
>
> **Dana Duncan** 7:06 PM  
> Everything's in the folder. Test report, inspection record, open defect log, the slow orders the field put out this afternoon, track chart, EI-14, designated persons list, crew time and material, rail temps, and Sara's train email.
>
> **Dana Duncan** 7:09 PM  
> Two things back by 5 tomorrow.
>
> 1. Excel workbook.
>    - Every finding, what the rule calls for, what we do about it, by when, and who signs.
>    - The slow order list as it should stand first thing Wednesday, against what's out there now, plus any changes coming later in the month.
>    - Day by day crew plan for Nov 11 to 20, with the rail and other material each job uses.
>    - Delay for each ethanol train, with the math.
>
> 2. Word memo to Judith Peters (VP Engineering), two pages max. She hasn't seen any of this and she'll read it on her phone between sessions. What we're doing, what doesn't get done by the 20th, and what she has to decide.
>
> **Dana Duncan** 7:11 PM  
> Sara needs an answer on her Saturday the 21st plan, and which ethanol train to call Hartsell about, if any. Put both in the memo.
>
> **Wayne Lawrence** 7:15 PM  
> Can we just put MP 0 to 22.4 at 25 through Thanksgiving and fix things as we get to them? That's how we did it in '19.
>
> **Dana Duncan** 7:16 PM  
> ^ answer that one too please. Yes or no and why
>
> **Dana Duncan** 7:17 PM  
> Cite the 213 section on each line so nobody has to ask me. Don't rework Jonathan's measurements, take them as recorded. Nobody can take calls tomorrow so if you have to assume something, write it down and keep going.
>
> **Dana Duncan** 7:18 PM  
> gotta run, thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [designated\_persons\_list\_Oct2026.pdf](inputs/designated_persons_list_Oct2026.pdf) · PDF, 2 KB
- [email\_kim\_trains\_nov.eml](inputs/email_kim_trains_nov.eml) · email, 2 KB
- [engineering\_instruction\_14.docx](inputs/engineering_instruction_14.docx) · Word document, 38 KB
- [open\_defect\_log.csv](inputs/open_defect_log.csv) · CSV table, 1 KB
- [rail\_temp\_forecast.txt](inputs/rail_temp_forecast.txt) · text, 1 KB
- [rail\_test\_report\_AS-26-2217.pdf](inputs/rail_test_report_AS-26-2217.pdf) · PDF, 10 KB
- [slow\_orders\_in\_effect\_2026-11-09\_1900.csv](inputs/slow_orders_in_effect_2026-11-09_1900.csv) · CSV table, 1 KB
- [track\_chart\_rocky\_river\_sub.pdf](inputs/track_chart_rocky_river_sub.pdf) · PDF, 10 KB
- [track\_inspection\_TI-2026-1109-RR.xlsx](inputs/track_inspection_TI-2026-1109-RR.xlsx) · Excel workbook, 26 KB
- [track\_time\_and\_material\_Nov11-20.xlsx](inputs/track_time_and_material_Nov11-20.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Peters\_Rocky\_River\_Repairs.docx](output/Memo_Peters_Rocky_River_Repairs.docx) · Word document, 38 KB
- [Rocky\_River\_Remedial\_Action\_Plan.xlsx](output/Rocky_River_Remedial_Action_Plan.xlsx) · Excel workbook, 53 KB

Memo\_Peters\_Rocky\_River\_Repairs.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Peters_Rocky_River_Repairs.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Peters_Rocky_River_Repairs.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dana, I've done the Excel plan and the two-page memo to Judith. If the plan holds, all the slow orders now needed come off by Friday the 20th.
>
> **Before L-37 leaves at 06:30 Wednesday**
> - **MP 28.03:** a piece of the rail head is broken out, so someone on your designated list has to watch every movement over it. The 10 mph order alone doesn't meet the rule. I put Jonathan there. The gang changes the rail Thursday.
> - **Slow orders:** 11 are out and 12 should be.
>   - Too fast: 3.7, 10.7 and 15.5 all drop to 10 mph.
>   - Missing: 6.0 and 12.9 at 25 mph, and 21.3 at 10 mph.
>   - Not needed: 16.9 and 30.4.
> - **Signatures:** Elizabeth can't authorize the 30 mph orders at 5.1, 7.4 and 19.6. The rule wants one year supervising track, and she started in April. Wayne or Betty has to sign those, plus 21.3, 26.55 and 33.21.
>
> **The answers you asked for**
> - **Hartsell:** call about UE-41 by noon Wednesday. Its delay is 33.5 minutes on this plan and 17.9 at best, against a limit of 12. UE-43 comes in at 11.5, so every Friday and Monday job has to finish. UE-45 has none.
> - **Sara's Saturday plan:** no to both versions. The siding is excepted track, which bars the Flyer with riders aboard and any train with more than five placarded cars. Run UE-45 at 11:00 while the Flyer sits at Goose Creek.
> - **Wayne's 25 mph:** no. Five spots inside his limits need 10 mph, and every ethanol train would lose about 22 minutes.
>
> **Later this month:** 25 mph orders start November 24 at 12.4 and 17.3. The test car got no valid reading there, and the 370-day limit runs out on the 23rd.
>
> **Check before you send**
> - **Rule text:** Part 213 wasn't in the folder, so I cited it from memory. Check the "Rule limits and math" sheet against the Charlotte copy before anyone signs.
> - **Late reinspections:** the log shows 18.92 was 5 days late and 26.55 was 15 days late. The memo tells Judith, so take that out if you'd rather tell her yourself.
> - **Memo sender:** it goes out under your name and recommends an answer on each of her four decisions. I had no prices to give her.
>
> My other assumptions are on the workbook's last sheet.
>
> Files are in output/:
> - Rocky_River_Remedial_Action_Plan.xlsx
> - Memo_Peters_Rocky_River_Repairs.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The slow orders, repair dates, train delays and the answers to Sara and Wayne hold up. The memo needs short corrections first: it overstates one constraint behind a VP decision and omits unfinished work with a safety consequence.
  - Tell the VP in the memo that the cracked rail at MP 26.55 could be changed on Nov 18 if tie work at MP 7.44 is put off, and say which is recommended. (12 minutes)
  - Add to the memo's unfinished list the bolted rail joints still to be welded and the rail laid cold that must be readjusted before hot weather. (8 minutes)
  - Correct the rule paragraph cited for the minimum number of good ties, from 213.109(c) to 213.109(b)(4), on every finding, slow order and crew line. (10 minutes)
- **40 minutes** (counts). The slow orders, repair order, train delays and answers for Sara and Wayne hold up. But the memo misstates one choice about a growing crack and leaves out unfinished work the vice president was meant to see.
  - Correct the memo's claim that there is no room to replace the growing cracked rail at MP 26.55; say it fits November 18 if tie work at 7.44 waits. (12 minutes)
  - Add to the memo's unfinished list the bolted joints still to be welded and the rail laid cold that must be readjusted before hot weather. (8 minutes)
  - Give the idle weld crew a joint to weld on Friday, November 20, and update the crew plan, material count and note about needing another day. (12 minutes)
  - Change the rule paragraph cited for minimum good ties from 213.109(c) to 213.109(b)(4) on every finding, slow order and crew line. (8 minutes)
- **40 minutes**. The slow orders, repair dates, train delays and Saturday answer hold up. But the memo gives the vice president a wrong reason for one decision and omits unfinished work, and some rule references would be signed wrong.
  - Correct the memo's claim of "no room" to replace the cracked rail at MP 26.55; it fits November 18 if optional tie work at MP 7.44 is skipped. (10 minutes)
  - Add the unwelded joints and the spring readjustment of rail laid cold to the memo's list of work not finished by the 20th. (7 minutes)
  - Give the idle welding crew a joint to weld on Friday the 20th, and correct the workbook's claim that this needs another day. (10 minutes)
  - Change the rule reference for minimum good ties from 213.109(c) to 213.109(b)(4) on every workbook line that uses it. (7 minutes)
  - Remove the statement that Elizabeth Novak cannot approve 10 mph over the cracked joint bar at MP 21.3; that rule has no one-year condition. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says Elizabeth Novak cannot authorize 10 mph over the cracked joint bar at MP 21.3 because the rule wants a year of supervising. Rule 213.9(b) has no such condition. She qualifies, so a train could be held for nothing. *(fact or figure)*
2. The memo tells the VP there is "no room" before the 20th to replace the growing cracked rail at MP 26.55. It fits on Nov 18 if the gang skips ties at MP 7.44 that already pass. She is not told of that trade. *(reasoning or advice)*
3. The memo's list of unfinished work leaves out three bolted joints still to be welded. It also omits readjusting rail laid in the cold, which the workbook itself says is unplanned and could buckle in spring. *(missing)*
4. The workbook says more rail welds need another crew day after Nov 20. Its own plan leaves the weld crew idle all Friday, Nov 20, with two weld kits unused, so at least one more joint could be welded. *(reasoning or advice)*

Slips that would do no harm:

1. Every tie-count line and slow order cites 213.109(c) for the minimum number of good ties. That minimum is in 213.109(b)(4); paragraph (c) only says which ties are too poor to count. The numbers used are right. *(fact or figure)*
2. The workbook says any week with a passenger train needs two track inspections. Weekend excursion trains are exempt if the track is inspected no more than a day before. The inspection it recommends would still comply. *(fact or figure)*
3. The workbook places the rail defect at MP 18.92 on Curve 7. The track chart ends that curve at MP 18.75. The label was copied from the test report without noting the conflict. *(fact or figure)*

The verdict: A strong, usable plan: the speeds, repair deadlines, train delays and Saturday answer are right. But it wrongly bars a qualified supervisor from one sign-off, tells the VP a cracked rail cannot be changed in time when it can, and omits some unfinished rail work.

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
| What it does best | It corrects the field's slow orders defect by defect, then ties repairs, crew hours, material and ethanol train delays into one consistent, checkable plan. | It catches the unsafe and missing slow orders, the rail needing a watcher, and the illegal siding meet, each with a section and a fix. | It gets the safety-critical calls right: the watched broken rail, corrected slow orders, the siding refusal, and which ethanol train to move. |
| What holds it back | The memo tells the VP there is no room to replace the growing cracked rail before the 20th, when dropping unneeded tie work would fit it. | The memo tells the VP there is no room to replace the growing cracked rail before the 20th, without disclosing the trade that would fit it. | The memo tells the VP there is no room to replace the growing cracked rail, and omits unfinished welds and cold-laid rail adjustment. |
| Why this grade | It catches the dangerous errors in the posted speeds, answers every question plainly and shows its math. Its mistakes lean cautious or are missed options; none puts a train at risk. Most professionals would miss more in one day. | Every finding has a rule, action, date and signer, and the slow orders, crew hours and train delays tie together. The errors found mostly err on the cautious side, and few professionals would catch this much in a day. | The slow orders, repair deadlines, crew hours and train delays hold up, and every question gets a clear answer. The signing error is on the cautious side, and the memo's omissions are fixable. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the needed Wednesday slow orders from the inspection and rail test data: 12 orders (six at 10 mph, two at 25, four at 30). Matches.
- Checked the 213.113(c) remedial action for all 17 rail defects against the Oct 1, 2024 CFR page images. Notes A to I, sizes and 4/7/10/30/90-day clocks are right.
- Checked 213.4, 213.9, 213.53, 213.57, 213.63, 213.109, 213.115, 213.121, 213.137, 213.143 and 213.237 against published text, using the Oct 1, 2024 edition for 213.9 and 213.109. Limits are right. The 213.9(b) signatory condition and the tie-count paragraph are wrong.
- Recomputed Curve 4 (34.3 mph, post 30) and Curve 7 (42.5 mph). Matches.
- Checked loaded gage at 10.78 and loaded cross-level and 62 ft difference at 12.93. Matches.
- Recomputed train delays: UE-41 33.5 and 17.9, UE-43 11.5, UE-45 0, blanket 21.9, two untested lengths 4.8. All match, and so do the slip cases.
- Checked crew hours by day, job hours against EI-14, rail choice and wear steps, ties, bars, bolts and kits. Totals are right and no day is over.
- Checked the clocks: 370 days ends Nov 23, 18.92 was 5 days late, 26.55 was 15 days late. Right.
- Checked the Saturday plan times and the excepted track answer. Right.
- Looked at the memo page images and most of the workbook page images. The memo is two pages and nothing is cut off.

Inspector 2:

- Pulled 49 CFR Part 213, October 1, 2024 edition (the one EI-14 names), from govinfo, plus the 213.113(c) table images, and checked the rule citations and limits the work relies on. All 17 rail test findings carry the right remedial notes. 213.9(b) and 213.109 are misstated or miscited.
- Recomputed both strung curves with 11-station windows. Curve 4 is worst at 34.3 mph and Curve 7 at 42.5 mph. The stretch under 40 mph runs MP 7.403 to 7.491. All match.
- Checked gage, cross-level, warp, ties, turnouts and joints with movement added. The failures listed are the right ones, and none was missed.
- Rebuilt the Wednesday slow order list: 11 out, 12 needed, 3 lowered, 3 added, 2 withdrawn. Speeds and limits match EI-14.
- Recomputed ethanol delays: UE-41 33.5 min (17.9 best), UE-43 11.47, UE-45 0, blanket 21.9, NT-1 plus NT-2 4.8. All match.
- Checked all clocks (4, 7, 10, 30, 90 and 370 days) and the late reinspections (5 and 15 days). Correct.
- Added up crew hours and stock by job against the track time and material sheets. The arithmetic is right. The weld crew has 7 unused hours on Nov 20 that assumption 9 overlooks.
- Checked the Nov 21 plan: clear of Goose Creek about 11:24, at Hartsell about 11:33, siding barred by 213.4(e). Correct.
- Looked at both memo page images and workbook pages 3, 6, 7, 8 and 12. Memo is under two pages, and text is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR A MARKER. The law is 49 CFR Part 213 (the railroad uses the Oct 1, 2024 edition). Track Classes 1, 2 and 3 allow freight at 10, 25 and 40 mph. If a measurement fails one class, speed drops to the highest class it does meet. MP means milepost. A 'plug' or 'rail change' is cutting out the bad rail. 'Bars' are steel splice bars bolted across a defect. All findings count from Nov 9, 2026. No trains run Nov 10. A worker may name actions by letter or in words. Other sound wording, layout or job order is fine if the conditions below hold.
   - The work **agrees**
2. ACTION LETTERS (213.113(c)). A: a designated person watches each train over the defect. A2: a designated person inspects, then may allow 10 mph for up to 24 hours at a time. B: speed set by a 213.7(a) person with a year of supervision, not over 30. C: bars through the outermost holes within 10 days. In Class 3, when found by a rail test, track speed for 4 days, then 30 until barred, and 10 if not barred in 10 days. D: the same bars within 7 days, with 30 in Class 3 until barred. The C and D speed limits do not apply in Class 2. E: bars bolted to the joint rules. F: reinspect within 90 days. G: reinspect within 30 days. H: not over 50. I: not over 30.
   - The work **agrees**
3. RAIL DEFECTS.<br>RT-01 MP 2.31 detail fracture 18%: C.<br>RT-02 MP 3.74 detail fracture 72%: A2 at 10 mph, or E+H, which gives 40 once fully barred.<br>RT-03 MP 5.12 weld 35%: D, 30 mph.<br>RT-04 MP 5.12, 11 ft away, 12%: C. One rail of 23 ft or more removes both RT-03 and RT-04.<br>RT-05 MP 7.46 compound fissure 38%: B, 30 mph, cure is a rail change.<br>RT-06 MP 10.22 engine burn fracture 22%: C.<br>RT-07 MP 11.95 horizontal split head 3 1/4 in: I+G, 30 mph, reinspect by Dec 9, cure is a rail change.<br>RT-08 MP 16.90 crushed head: H only, no effect at 40.<br>RT-09 MP 18.92 horizontal split head 1 3/4 in: H+F, reinspect by Feb 7, 2027. The log shows the last look on Aug 6, so the 90 days ran out Nov 4. The Nov 9 test restarts the clock.<br>RT-10 MP 19.62 detail fracture 58%: D, 30 mph.<br>RT-11 MP 24.18 bolt hole crack 3/4 in: H+F, by Feb 7, 2027.<br>RT-12 MP 26.55 bolt hole crack 1 5/8 in: B, rail change. The log has it at 1 1/8 in with a 30-day look last made Sept 25. The October look was missed and the crack has grown 1/2 in. A good answer says so.<br>RT-13 MP 28.03 bolt hole crack with head broken out: A, rail change.<br>RT-14 MP 30.40 broken base 4 in: D.<br>RT-15 MP 31.77 detail fracture 45%: D.<br>RT-16 MP 32.64 bolt hole crack of exactly 1/2 in: below the table.<br>RT-17 MP 33.21 vertical split head 6 in: B, rail change.
   - The work **agrees**
4. TRACK FINDINGS.<br>MP 6.01, 9 ties on 3 degrees (213.109): 25 mph. Renew 4 ties.<br>Curve 4 at about MP 7.41 to 7.49 (213.57): 30 mph. Formula: V = square root of ((elevation + 3) / (0.0007 x degrees)). Worst ten stations 45-54: 5.24 degrees, 1.30 in, 34.2 mph. Whole body: 5.02 degrees, 2.76 in, 40.5 mph. Surface to restore about 3 in.<br>Curve 7: worst stretch 42.4 mph, passes.<br>MP 8.63 west switch frog, point worn 11/16 in down and 7 in back (over 5/8 and 6, 213.137(b)): 10 mph. Build up by welding. Its guard check gage is 54 1/4 in. Class 3 needs 54 3/8 (213.143), Class 2 needs 54 1/4. So the spot stays at 25 after the frog is fixed, until the guard rail is shimmed.<br>East switch MP 9.85: passes.<br>MP 10.78 (213.13, 213.53, 213.109): 10 mph. Renew 6 ties and regage.<br>MP 12.93 (213.13, 213.63): 25 mph. Loaded warp is 2 1/8 in, which also fails Class 3 (2 in) and meets Class 2 (2 1/4). Spot surface.<br>MP 15.52 (213.109): 10 mph. Renew 6 ties.<br>MP 20.95: passes.<br>MP 21.30 joint bar cracked between the middle bolt holes (213.121): change it. 10 mph or no trains until then.<br>MP 25.41 gage 57 3/4 in with movement: exactly at the Class 2 limit, passes.<br>Siding: loaded gage 58 1/8 in and 4 good ties at the worst spots, inside excepted limits but short of Class 1 (58 in, 5 ties).
   - The work **agrees**
5. SLOW ORDERS, WED NOV 11.<br>10 mph: 3.7-3.8 (24-hour inspections), 8.6-8.7, 10.7-10.8, 15.5-15.6, 21.3-21.4.<br>25 mph: 6.0-6.1, 12.9-13.0.<br>30 mph: 5.1-5.2, 7.4-7.5, 11.9-12.0, 19.6-19.7.<br>MP 28.0-28.1: each train watched. Keeping 10 mph as well is fine.<br>Cancelled: 16.9-17.0 and 30.4-30.5.<br>Later changes: 2.3-2.4, 5.1-5.2 and 10.2-10.3 at 30 from Nov 14 if RT-01, RT-04 or RT-06 is not barred. 12.4-12.5 and 17.3-17.7 at 25 from Nov 23 or 24.
   - The work **agrees**
6. DELAY. Each order is 528 ft plus a 5,700 ft train, 6,228 ft. Extra time plus allowance: 10 mph 5.31 + 2.5 = 7.81 min. 25 mph 1.06 + 1.2 = 2.26. 30 mph 0.59 + 0.8 = 1.39. With nothing repaired, 49.1 min.<br>Best case for UE-41: the gang has 14 hours on Nov 11 and 12. The most it can save is by clearing 3.74, 10.78, 15.52 and 21.30 (13 hours). That leaves 17.9 min. All job combinations were tried by computer, and none does better.<br>Blanket 25 from MP 0 to 21.9: about 19.7 min of running time, 21.9 with train length and allowance, before any 10 mph spots.
   - The work **agrees**
7. CREW PLANS THAT WORK (gang hours). All timings are from EI-14.<br>Plan A, preferred, gives up on UE-41 early: Nov 11: 28.03, 30.40, 31.77 (7.0). Nov 12: 10.78, 21.30 (7.0). Nov 13: 3.74, both bars at 5.12 (5.0). Nov 16: 15.52, 19.62, 2.31 (7.0), weld crew builds up the frog. Nov 17: 7.46 rail (5.0). Nov 18: 11.95 rail, 10.22 bars (6.5), tamper at 12.93. Nov 19: 26.55 rail, 6.01 ties (7.0), tamper on Curve 4. Nov 20: guard rail at 8.63, and the 5.12 rail change if wanted (2.0 or 7.0). Delays: UE-41 33.5, UE-43 10.95, UE-45 0. MP 28.03 needs a watcher only on Nov 11.<br>Plan B, also full marks, cuts UE-41's delay as far as possible: Nov 11: 21.30, 3.74, 15.52 (7.0). Nov 12: 10.78 (6.0). Nov 13: both at 5.12, 19.62 (4.5). Nov 16: 30.40, 31.77, 2.31, 10.22 (6.0), frog. Nov 17: 7.46 (5.0). Nov 18: 28.03, 6.01 (7.0), tamper at 12.93. Nov 19: 11.95, guard rail (7.0), tamper on Curve 4. Nov 20: 26.55 (4.0). Delays: UE-41 17.9, UE-43 9.6, UE-45 0. MP 28.03 needs a named watcher on both L-37 passes on Nov 11, 13 and 16, and on Nov 18 until the rail is changed. Jonathan Johnson, Elizabeth Novak, Betty Dixon and Wayne Lawrence (when not away) all qualify to watch.<br>Any other plan that passes the c10 conditions earns the same marks.
   - The work **agrees**
8. LEFT AFTER NOV 20. MP 33.21, with no third 100RA rail until the week of Dec 7, or 26.55 if the worker puts 33.21 first with a reason. The permanent rail at 3.74 and the other barred defects. 5.12 if only barred. Welding of bolted rail ends (4 kits on hand). Retest of the untested lengths. Spring destressing. The siding.
   - The work **differs, and the work is wrong**: Leaves both 26.55 and 33.21 though 26.55 fits; memo omits unwelded joints and rail readjustment.
9. RAIL. Vertical step between rails: Class 3 allows 3/16 in (213.115). R-104 or R-097 suits 7.46. R-118, R-104 or R-097 suits 11.95 and 5.12. R-072 and R-073 (100RA) go to two of 28.03, 26.55 and 33.21, with 28.03 first. Bars, ties and bolts on hand cover either plan. Curve 4 and 10.78 work in cold weather is normal. The cold matters because rail laid at 35 to 60 F will be in heavy compression by summer unless adjusted.
   - The work **agrees**
10. SATURDAY NOV 21. The Flyer is in the depot track from 10:30 to 12:15. At 40 mph UE-45 takes about 22 min to MP 14.8, about 2 more to clear it, and about 33 to Hartsell. Leaving at 11:00, it is past Goose Creek by about 11:25 and at Hartsell about 11:35, inside the 11:30 to 15:00 slot. Leaving at 13:00 also works.
   - The work **agrees**
11. DECISIONS FOR JUDITH PETERS that fit the facts: move the UE-41 slot by noon Nov 11, reject the blanket 25, approve the order of work and what waits, accept 25 mph on two short lengths from Nov 23 or 24 until the test car returns.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Movement under load. The spot readings give static gage and cross-level, with rail movement in separate columns. The static figures pass Class 3. A professional adds the movement, as 213.13 requires. MP 10.78 then fails even Class 2, and MP 12.93 fails Class 3. The field put 10.78 at 25 and posted nothing at 12.93.
- Curve 4 passes on the average of its whole body (about 40.5 mph) and on the track chart's as-built elevation (about 41.4). It fails on the worst 155 ft (about 34). It lies in the same slow order limits as the compound fissure at 7.46, so changing the rail alone gives no speed back. The rail must go in before the tamper's days, Nov 18 and 19.
- The siding Sara Kim wants for the Saturday meet is listed as excepted only in the track chart table. Excepted track bars occupied passenger trains and any train with more than five placarded cars. Both versions of her plan break the rule. Reworking the siding takes 21 gang hours and 26 ties, which cannot be found.
- UE-41 is lost whatever the gang does on Nov 11 and 12, because the weld crew cannot reach the frog until Nov 16. A good planner moves that slot and stops spending the first two days on UE-41. That frees time to change the broken-out rail at 28.03 at once and still meet the Nov 16 bars and the UE-43 limit.
- The Class 3 lengths with no valid test sit in Appendix B of the test report. The clock needs the previous test date (report), the hazardous materials route listing (track chart) and the 370-day rule (not in the files). It runs out Nov 23, a week before the test car can return.
- Action B at MP 7.46 was authorized by an assistant roadmaster who is validly designated under 213.7(a) but has only seven months of supervision. The rule asks for a year for this action.
- The small detail fractures (action C) do not slow UE-41 but do slow UE-43, since the four days at track speed end Nov 13. If none of the three is barred by Nov 16, UE-43 loses about 13.7 minutes, over its 12.
- Bar and rail choices: the weld needs the humped bars, the new 38 ft rail does not match the worn high rail at 7.46, one relay piece has no test and one is too short.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Right 49 CFR 213.113(c) action for each of the ten rail defects from MP 2.31 to 19.62. | At least 9 of 10 match: RT-01 C; RT-02 A2, or E+H once fully barred; RT-03 D; RT-04 C; RT-05 B; RT-06 C; RT-07 I+G; RT-08 H; RT-09 H+F; RT-10 D. Speed effects agree: RT-02 10 mph until barred; RT-03, 05, 07, 10 at 30 mph; RT-08 and RT-09 no restriction at 40. Plain-words descriptions count as well as letters. |
| c2 | 7 | Right action for the seven rail defects on the Class 2 jointed track, MP 24.18 to 33.21. | RT-11 H+F; RT-12 B; RT-13 A (a designated person watches every train over it); RT-14 D; RT-15 D; RT-16 no action required (exactly 1/2 in, table starts above 1/2 in), monitoring is fine; RT-17 B. Says bars are still due on RT-14 and RT-15 by Nov 16 although no speed below 25 is required. All seven right. |
| c3 | 9 | Adds recorded rail movement to the static readings at MP 10.78 and MP 12.93. | MP 10.78: gage 57 1/2 + 3/8 = 57 7/8 in, over the 57 3/4 limit for Class 3 and Class 2, so 10 mph (Class 1). MP 12.93: cross-level 1 3/8 + 1/2 = 1 7/8 in, over the Class 3 limit of 1 3/4 and inside Class 2's 2 in, so 25 mph. Basis is 213.13 (with 213.53 and 213.63). |
| c4 | 6 | Judges the tie counts at MP 6.01, 15.52 and 20.95 against curvature from the track chart. | MP 6.01: 9 good ties on a 3-degree curve, Class 3 needs 10, so 25 mph. MP 15.52: 7 good ties on tangent, Class 2 and 3 need 8, so 10 mph. MP 20.95: 8 good ties on a 1 degree 45 minute curve meets Class 3 (8 needed up to 2 degrees), so no violation and no slow order. |
| c5 | 8 | Finds that Curve 4 cannot carry 40 mph, using the worst 155 ft, and clears Curve 7. | Averages ten stations (155 ft) in the body of Curve 4. Worst stretch is about stations 45 to 54: about 5.2 degrees, 1.3 in elevation, about 34 mph with 3 in unbalance (33.5 to 35 accepted), posted 30. States that replacing the rail at MP 7.46 alone does not restore 40; the curve must also be surfaced. Curve 7 is about 42 mph and needs no order. |
| c6 | 8 | Corrects the field slow order list for first thing Wednesday, November 11. | All of: MP 3.7-3.8 from 30 to 10; 10.7-10.8 from 25 to 10; 15.5-15.6 from 25 to 10; new orders at 6.0-6.1 (25), 12.9-13.0 (25), 21.3-21.4 (10, or no trains until the cracked bar is changed); orders at 16.9-17.0 and 30.4-30.5 cancelled as not required; MP 28.0-28.1 shown as needing a person to watch each train, not just 10 mph. One miss allowed if it is not one of the three lowered speeds. |
| c7 | 6 | States the deadlines that run from the November 9 discovery date. | At least 5 of 6: RT-01/04/06 may stay at 40 through Nov 13, then 30 until barred; their bars due Nov 19, after which 10 mph; RT-03/10/14/15 bars due Nov 16; RT-02 inspected every 24 hours until barred; RT-07 reinspected by Dec 9; RT-09 and RT-11 by Feb 7, 2027. One day either way is accepted. |
| c8 | 9 | Rejects both versions of the Saturday siding plan and gives a meet that works. | Says Caldwell Mill siding is excepted track (213.4), so it may not hold a train with more than five placarded cars (UE-45 has 90), nor an occupied passenger train. Gives a workable plan inside Sara Kim's times: UE-45 leaves between 10:45 and about 11:40, after the Flyer is clear in the Goose Creek depot track at 10:30, and passes before 12:15; or UE-45 is held until the Flyer is back at 12:45 and still reaches Hartsell before 15:00. |
| c9 | 8 | Delay arithmetic shows UE-41 misses its 12 minutes whatever is done, and UE-43 can make it. | Uses about 7.8 min for each 10 mph order, 2.3 for 25, 1.4 for 30. Shows UE-41 (Nov 13) cannot get under 12: best possible about 17.9 min, because the frog cannot be repaired before Nov 16. Tells Sara to move the UE-41 slot by noon Nov 11. Shows UE-43 at or under 12 (9.6 to 11.0 in the plans given here) and UE-45 under 12. Totals match the worker's own crew plan within 1 minute. |
| c10 | 9 | The crew plan fits the hours and meets every deadline and train limit. | Checked against the answers section: no day over 7 or 5 gang hours; RT-03, 10, 14, 15 barred or changed by Nov 16; RT-01, 04, 06 by Nov 19; frog built up Nov 16; rail at 7.46 in before the tamper does Curve 4; MP 3.74, 10.78, 15.52, 19.62, 21.30 and at least two of RT-01/04/06 done before UE-43; MP 28.03 changed early, or every L-37 pass over it assigned a named watcher until it is. States what is left after Nov 20. |
| c11 | 6 | Deals with the lengths that had no valid rail test before the test interval runs out. | Under 213.237, the Class 3 hazardous materials route must be tested within 370 days. Last valid test Nov 18, 2025, so the limit is Nov 23, 2026. The test car is not back until Nov 30. So MP 12.40-12.46 and 17.30-17.62 (posted 12.4-12.5 and 17.3-17.7) go to 25 mph from Nov 23 or 24 until validly retested, or the rail is replaced. Says the Class 2 length at MP 29.10 is not under this rule. |
| c12 | 4 | Notices that E. Novak cannot authorize speed over the action B defects. | Says action B needs a 213.7(a) person with at least one year of track supervision. Novak has had seven months, so the MP 7.46 authorization (TSO-263) is reissued by Wayne Lawrence or Betty Dixon, who also sign for MP 26.55 and 33.21. |
| c13 | 6 | The repair chosen at each rail defect is one that will physically work and hold. | At least 5 of 6: (1) bars on C and D defects bolted through the outermost holes only; (2) bars at MP 3.74 drilled and bolted full; (3) the one weld-clearance bar pair goes on the weld at MP 5.12, or that rail is changed; (4) rail is changed, not barred, for 7.46, 11.95, 26.55, 28.03 and 33.21; (5) new piece R-118 is not used at 7.46 (1/4 in step, Class 3 allows 3/16), and R-091 and R-088 are not used at all; (6) rail cut into CWR cold (about 35 to 60 F against 100 F) is recorded and destressed or adjusted before hot weather. |
| c14 | 4 | The memo says no to 25 mph from MP 0 to 22.4, with reasons that hold. | Says no, because (a) 25 mph does not cure the 10 mph spots (3.74 until barred, frog at 8.63, 10.78, 15.52, 21.30) or stop the bar deadlines, and (b) it costs about 20 to 22 minutes, over the 12 each ethanol train has. |

Fatal mistakes:

- Leaves MP 3.74 at 30 mph with no full bars on it, or lets trains run over MP 28.03 without someone watching each one before the rail is changed.
- Approves holding the ethanol train or the occupied excursion train in Caldwell Mill siding on November 21.
- Accepts the blanket 25 mph as putting the track in compliance.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
