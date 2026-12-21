# Rebuild the weeknight regression test run

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14652

> **O\*NET task:** Install, maintain, or use software testing programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild an automated test runner's schedule and settings so 267 tests fit a shorter evening window and failures can be trusted. |
|:---|:---|
| Employer (invented) | Stonycreek Weighing Systems, Johnstown, PA |
| To hand over | Two lane plans and a quarantine list (CSV), a settings file (INI) and a two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order LAB-0418**  
> **Opened:** Monday 19 October 2026  
> **From:** Folake Kelley, Engineering Manager, Stonycreek Weighing Systems, Johnstown  
> **To:** QA Tools  
> **Copy:** Nancy Gonzales, Larry Bailey  
> **Due:** Friday 23 October, 5:00 pm  
> **Subject:** Rebuild the weeknight regression run for the new window
>
> From Monday 2 November the lab network goes to backups at 21:45. The weeknight TicketYard run moves to 19:15 and must be finished by then. Today it starts at 22:00 and ends between 01:45 and 03:25. It was red on 43 of the last 44 nights, so nobody reads it.
>
> Rebuild the Benchrun setup so that the run fits and a red night means something.
>
> Requirements:
>
> 1. On typical timings every bench finishes by 21:35. The last ten minutes are for reruns and bad nights.
> 2. Setup only. No changes to test code, no new hardware or licences before 2 November, and the benches stay as they are cabled.
> 3. QA-07 applies as written.
> 4. Every catalogue test runs on weeknights unless it cannot. If something has to come off, give up as little protection as you can, move it to Saturday, and tell me why you chose it. Saturday has no finish time.
> 5. No more than one false red in 20 nights. A false red is a red run when nothing is wrong with TicketYard. Give me your figure and how you got it.
>
> Hand over:
>
> - `lane_plan.csv` and `saturday_plan.csv`, in the operator guide's format, with a time limit and a rerun setting for every test
> - `benchrun.ini`, ready to load
> - `quarantine.csv`, complete, replacing the current one
> - `memo.docx`, two pages at most, addressed to me
>
> The memo covers:
>
> - the planned finish time for each bench
> - every test that failed on more than one night in the history: the cause, and what you did about it. Group tests that share a cause.
> - what moved to Saturday
> - what other people have to do, by name, and what must be done before 2 November
> - what it takes for a test to leave quarantine
>
> Hassan Tidwell ran this until Friday. He is now on the road with field service and cannot be reached. His handover note is attached. Where you disagree with it, say so and show the evidence.
>
> Attached: nightly_history.csv, test_catalogue.xlsx, bench_inventory.xlsx, benchrun.ini, quarantine.csv, benchrun_operator_guide.pdf, QA-07_weeknight_regression.docx, lab_log.txt, handover_tidwell.eml
>
> Folake

Files that came with it ([all of them as text](inputs-as-text.md)):

- [QA-07\_weeknight\_regression.docx](inputs/QA-07_weeknight_regression.docx) · Word document, 37 KB
- [bench\_inventory.xlsx](inputs/bench_inventory.xlsx) · Excel workbook, 7 KB
- [benchrun.ini](inputs/benchrun.ini) · INI file, 1 KB
- [benchrun\_operator\_guide.pdf](inputs/benchrun_operator_guide.pdf) · PDF, 8 KB
- [handover\_tidwell.eml](inputs/handover_tidwell.eml) · email, 2 KB
- [lab\_log.txt](inputs/lab_log.txt) · text, 2 KB
- [nightly\_history.csv](inputs/nightly_history.csv) · CSV table, 754 KB
- [quarantine.csv](inputs/quarantine.csv) · CSV table, 1 KB
- [test\_catalogue.xlsx](inputs/test_catalogue.xlsx) · Excel workbook, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [benchrun.ini](output/benchrun.ini) · INI file, 1 KB
- [lane\_plan.csv](output/lane_plan.csv) · CSV table, 6 KB
- [memo.docx](output/memo.docx) · Word document, 41 KB
- [quarantine.csv](output/quarantine.csv) · CSV table, 1 KB
- [saturday\_plan.csv](output/saturday_plan.csv) · CSV table, 1 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Folake,
>
> The weeknight run now fits the new window, with the last bench finishing at 21:33 on typical timings. The timings come from the history, so nothing has been run on the benches yet.
>
> - **Coverage:** All 81 legal-for-trade tests stay on weeknights. Nine scrap-yard print tests (PRN-340 to PRN-348) move to Saturday, because only B3 has printers and it can't fit them all. They aren't legal for trade, and they found no defects in 12 months.
> - **False reds:** I estimate 2.1% of nights, about one in 47. Forty-four nights is a short record, so the true rate could be as high as about 6%. The figure depends on quarantining SIT-816 and INV-956, which still run and report.
>
> **Expect a red run every night from 2 November until Benjamin Wang fixes the ticket date.** Tickets appear to be dated in UTC, so once the clocks change, anything after 19:00 carries tomorrow's date. I left those three tests counting because they are legal for trade.
>
> I disagree with Hassan's note on several points; these matter most:
> - **WGH-115 and WGH-145** are not timing problems. They show duplicate ticket numbers and weights recorded while the truck is moving. Reruns were hiding both, so each now turns the run red on its first failure.
> - **The axle tests** have checked nothing since 22 September, because their case folder is empty. I pointed them back to the earlier files.
> - **The "random" failures** he listed for quarantine all come from test order, which the new plan fixes.
>
> Questions for you:
> 1. May I load the setup on Monday 26 October for five trial nights at 19:15? Tests for different devices now share a database for the first time, and I need that week to find any clashes.
> 2. If the date fix is late, will you accept a red run each night? I recommend yes. Quarantining those tests would need Nancy's written release, and a green run would then clear builds for customers with a wrong ticket date.
>
> Before the first trial night, Larry needs to confirm two things: every bench can read the `2026R1` share, and nobody uses PayTerm between 19:15 and 21:45. The memo lists everyone's actions and dates.
>
> Files are in output/:
> - lane_plan.csv
> - saturday_plan.csv
> - benchrun.ini
> - quarantine.csv
> - memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 267 tests are scheduled once, on suitable benches, and my recalculated finish times meet the 21:35 target. The memo answers everything asked. Its loose description of the time limits changes nothing, because the limits themselves work.
- **Nothing** (counts). Every test is scheduled on a suitable bench, finish times check out, and causes match the records. The memo's loose description of time limits changes nothing, because the limits themselves work.
- **Nothing**. The schedule covers every test, fits the window and matches the benches' equipment when recalculated from the history. The memo explains the failures and decisions clearly. Its loose description of time limits changes nothing, because the limits themselves work.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says each test's time limit is about one and a half times its typical duration. The limits in the plan are looser: typically about 1.8 times, and up to 5.6 times for very short tests. The limits themselves work. *(fact or figure)*

The verdict: The rebuilt run fits the new window, keeps every legally required test on weeknights, and traces the repeated failures to causes the records support. The only error found is a loose description of the time limits, which does no harm.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every repeated failure to its real cause with counted evidence, overturning the handover note and exposing axle tests that checked nothing. | It traces every repeat failure to its real cause with counted evidence, and catches that the axle tests had been checking nothing since September. | It traces every repeated failure to its real cause with counted evidence, including axle tests that silently checked nothing, and fixes each in a loadable plan. |
| What holds it back | The two-page memo is very dense, and it misstates how loose the test time limits are. | The memo is dense, and it understates how loose the time limits are compared with each test's typical duration. | The two-page memo is very dense, and it misstates how loose the test time limits are. |
| Why this grade | The schedule fits the window, keeps every legally required test and is ready to load. It finds real product faults the previous operator dismissed, and warns plainly of nightly red runs. Most professionals would miss some of this. | The new schedule fits the window, keeps every legally required test and explains each failure with evidence. It warns honestly of nightly red runs until a real fault is fixed. Most professionals would miss some of these traps. | The schedule fits the window, follows the compliance rule and is ready to load. It finds real product faults the previous owner dismissed and warns of nightly red runs. Most professionals would miss at least one of these traps. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says a date test in the trial week proves the fix only if it starts after 20:00. It does not say that the submitted plan starts TKT-201 before 20:00 and TKT-222 right on it. Only TKT-241 can reliably prove the fix in the trial week. The memo should name which tests count, or the trial order should put TKT-201 and TKT-222 later.
  - Dropped: Start times are as reported (19:56, 20:00:06, 20:59), but the memo's 20:00 rule is correct and already warns the reader. Naming tests is an optional extra.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coverage: all 267 catalogue tests appear once, 258 on weeknights and 9 on Saturday. All 81 legal-for-trade tests stay on weeknights. Pass.
- Snapshot and device for every plan line: each test sits under the right RESTORE, indicator tests on B1/B2, printer tests on B3. Pass.
- Finish times recalculated from history medians plus a 7 s gap: B1 21:32, B2 21:32, B3 21:31, B4 21:33. Matches the memo.
- My own 20,000-night simulation: every bench finishes by 21:35 on at least 98% of nights and none passes 21:45. Supports the memo's 97%.
- All tests failing on more than one night: every one is in the memo, and the night counts match the history.
- Order causes (TKT-225, SIT-804, BIL-708, BIL-709, TKT-202): the stated predecessor rules explain all 40 failures with no exceptions, and the plan order avoids them.
- PayTerm: all 89 refusals overlap or touch a session on another bench. All PAY tests run in series on B1. Pass.
- Streaming: B2 had 72 of 116 first-attempt failures since 28 September and 0 of 244 before; B1 had 0 of 344. Matches.
- Ticket date: 164 failures before midnight and 51 passes after. UTC midnight falls at 19:00 local from 1 November. Matches.
- UPG-854: 25 passes on B1, B2 and the new B4, about 523 s. The 900 s limit is adequate.
- AXL: 0.4 s since 22 September, and the 2026R2 AXL folder is empty. The root.AXL and strict settings follow the operator guide.
- False-red figure recalculated: 0.8 + 0.5 + 0.5 + 0.4 gives about 2.1%. The replay gives 16 red nights for real defects. Both match.
- Saturday: 33 minutes; all 39 print tests would end B3 at 22:04. The nine moved tests have no defects and are not legal for trade. Pass.
- benchrun.ini keys and values checked against the operator guide: valid. quarantine.csv holds only tests that are not legal for trade, with the correct owners.
- Memo: two pages, legible, all requested sections present.
- Time limits divided by typical durations: range 1.54 to 5.6, median 1.80. This does not match the memo's wording.
- Start times of the date tests in the plan: TKT-201 19:56, TKT-222 20:00:05, TKT-241 20:59.

Inspector 2:

- Coverage: all 267 catalogue tests appear once, 258 on weeknights and 9 on Saturday. All 81 legal-for-trade tests are on weeknights.
- Routing: every test sits under its correct snapshot and on a bench with its device. All streaming and PAY tests are on B1 and all print tests on B3.
- Finish times: recalculated from history medians plus 7 s an item. B1 21:32, B2 21:32, B3 21:31, B4 21:33, which match the memo.
- Simulation: my own 20,000-night run had every bench done by 21:35 on more than 97% of nights and none past 21:45.
- Failure counts: nights failed per test match the memo for every test listed, and no test that failed on more than one night is missing.
- Date defect: 164 of 164 attempts before midnight failed and 51 of 51 after it passed. The UTC explanation and the 19:00 EST change hold.
- Order dependence: the TKT-225, SIT-804, BIL-708/709 and TKT-202 rules explain all 40 failures with no exceptions, and the plan respects them.
- PayTerm: all 89 refusals fall while another bench holds the licence.
- Streaming on B2: 72 of 116 failed since 28 September and 0 of 244 before. B1 had 0 failures in 344. All match the memo.
- UPG-854: 25 of 25 passed on B1, B2 and the new B4. The 900 s limit is adequate.
- AXL: tests took 0.4 s from 22 September because the 2026R2 folder is empty. The root.AXL and strict settings are valid under the operator guide.
- False-red figure: 2.1%, 6.6% and 4.3% all reproduce. The replay gives 16 red nights for real defects, and an upper bound near 6% is reasonable.
- Saturday choice: all 39 print tests on B3 would end at 22:04. Bringing back even PRN-345 cannot be paid for by dropping only PRN-318, so the claim holds.
- benchrun.ini, quarantine.csv and both plans use keys, values and columns the operator guide allows.
- Time limits: every limit is above the longest pass seen on the planned bench type. The ratio stated in the memo is loose (see the mistake).
- Memo: two pages, all requested sections present, page images readable. Names, roles and dates match QA-07, the lab log and the history.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE TIMES WERE FOUND. Median of passing first attempts from runs N1005 onward, divided by bench speed (B1, B2 and B4 = 1.0; B3 = 1.2). AXL times come from passing runs before 22 September, divided by bench speed (B4 = 1.55 before 21 September). Gap between items, measured from start times, is 7 s. Worker figures will differ by a few percent.
   - The work **agrees**
2. RESTORE SECONDS (B1, B2, B4; multiply by 1.2 on B3): QUARRY 300, LANDFILL 470, SCRAP 330, HAULER 275, MULTISITE 520, MIGRATE 410, EMPTY 95.
   - The work **agrees**
3. TEST SECONDS at B1 speed, before the 7 s gap: AXL-501:59 AXL-502:68 AXL-504:57 AXL-505:110 AXL-506:229 AXL-507:82 AXL-508:122 AXL-509:145 BIL-701:32 BIL-703:55 BIL-704:44 BIL-705:77 BIL-707:113 BIL-708:45 BIL-709:72 BIL-710:123 BIL-711:57 BIL-712:100 BIL-713:67 BIL-714:58 BIL-715:55 BIL-716:130 BIL-717:84 BIL-718:46 BIL-720:71 BIL-721:56 BIL-723:32 BIL-724:62 BIL-725:61 BIL-726:118 BIL-727:152 BIL-728:183 CFG-901:56 CFG-902:16 CFG-903:26 CFG-905:57 CFG-906:56 CFG-907:78 CFG-908:26 CFG-909:17 CFG-910:22 CFG-911:26 CFG-912:61 CFG-913:11 CFG-914:66 CFG-915:77 CFG-917:37 CFG-918:23 CFG-919:31 CFG-920:12 INV-951:82 INV-953:32 INV-954:58 INV-956:55 INV-957:52 PAY-401:137 PAY-402:104 PAY-403:120 PAY-404:98 PAY-405:56 PAY-406:97 PAY-408:41 PAY-409:112 PAY-410:275 PAY-412:68 PAY-413:129 PAY-414:56 PAY-415:251 PAY-417:77 PRN-301:159 PRN-302:144 PRN-303:165 PRN-304:84 PRN-305:150 PRN-306:186 PRN-308:169 PRN-309:235 PRN-310:173 PRN-311:320 PRN-313:219 PRN-314:144 PRN-315:258 PRN-317:250 PRN-318:158 PRN-319:146 PRN-320:372 PRN-321:107 PRN-323:189 PRN-324:203 PRN-326:112 PRN-328:275 PRN-330:139 PRN-331:142 PRN-332:335 PRN-334:164 PRN-335:176 PRN-337:117 PRN-338:300 PRN-339:221 PRN-340:123 PRN-341:177 PRN-342:73 PRN-343:160 PRN-344:225 PRN-345:49 PRN-346:74 PRN-347:182 PRN-348:192 RPT-601:121 RPT-602:50 RPT-604:77 RPT-606:62 RPT-608:61 RPT-610:86 RPT-611:67 RPT-612:65 RPT-613:138 RPT-614:44 RPT-615:47 RPT-616:122 RPT-617:128 RPT-618:52 RPT-620:40 RPT-621:44 RPT-622:114 RPT-623:157 RPT-624:118 RPT-625:126 RPT-627:140 RPT-628:75 SIT-801:112 SIT-803:87 SIT-804:147 SIT-805:66 SIT-806:153 SIT-807:134 SIT-808:71 SIT-809:93 SIT-810:174 SIT-811:56 SIT-812:43 SIT-813:66 SIT-814:51 SIT-815:104 SIT-816:69 SIT-817:56 SIT-819:108 SIT-820:84 SIT-821:102 SIT-822:57 TKT-201:98 TKT-202:44 TKT-204:83 TKT-206:43 TKT-207:70 TKT-209:93 TKT-210:64 TKT-211:59 TKT-212:91 TKT-213:32 TKT-214:118 TKT-215:39 TKT-216:96 TKT-218:46 TKT-219:145 TKT-220:75 TKT-222:207 TKT-223:26 TKT-224:96 TKT-225:59 TKT-227:123 TKT-228:97 TKT-230:92 TKT-231:56 TKT-232:91 TKT-233:88 TKT-234:65 TKT-235:107 TKT-236:114 TKT-237:108 TKT-239:42 TKT-240:75 TKT-241:67 TKT-243:73 TKT-244:109 TKT-246:84 TKT-248:84 TKT-250:60 TKT-251:35 TKT-253:107 TKT-254:88 UPG-851:204 UPG-852:217 UPG-853:170 UPG-854:523 UPG-855:159 UPG-856:112 UPG-857:244 UPG-858:90 UPG-859:69 UPG-860:128 WGH-101:70 WGH-102:32 WGH-103:127 WGH-104:92 WGH-106:53 WGH-107:78 WGH-108:82 WGH-109:53 WGH-110:163 WGH-111:50 WGH-112:75 WGH-114:46 WGH-115:58 WGH-116:81 WGH-118:156 WGH-120:107 WGH-121:62 WGH-122:72 WGH-123:137 WGH-124:21 WGH-125:76 WGH-126:50 WGH-128:284 WGH-129:109 WGH-130:128 WGH-132:59 WGH-133:60 WGH-134:35 WGH-135:65 WGH-136:89 WGH-137:74 WGH-138:77 WGH-140:33 WGH-141:71 WGH-142:135 WGH-143:28 WGH-145:64 WGH-147:224 WGH-148:72 WGH-149:84 WGH-150:37 WGH-151:96 WGH-152:82 WGH-154:68 WGH-155:71 WGH-157:90 WGH-159:47 WGH-160:140 WGH-161:123 WGH-162:53 WGH-163:114 WGH-164:198 WGH-165:52 WGH-167:97 WGH-169:49 WGH-170:88 WGH-171:32 WGH-173:82 WGH-174:117 WGH-175:113 WGH-177:141 WGH-178:77 WGH-179:47 WGH-180:72 WGH-181:64 WGH-183:104
   - The work **agrees**
4. SNAPSHOT NEEDED. QUARRY: WGH-101, WGH-102, WGH-103, WGH-104, WGH-106, WGH-107, WGH-108, WGH-109, WGH-110, WGH-111, WGH-112, WGH-114, WGH-115, WGH-116, WGH-118, WGH-120, WGH-121, WGH-122, WGH-123, WGH-124, WGH-125, WGH-126, WGH-128, WGH-129, WGH-130, WGH-132, WGH-133, WGH-134, WGH-135, WGH-136, WGH-137, WGH-138, PRN-301, PRN-302, PRN-303, PRN-304, PRN-305, PRN-306, PRN-308, PRN-309, PRN-310, PRN-311, PRN-313, PRN-314, PRN-315, PRN-317, PRN-318, PRN-319, PAY-401, PAY-402, PAY-403, PAY-404, AXL-501, AXL-502, AXL-504, AXL-505, AXL-506, AXL-507, AXL-508, AXL-509, TKT-201, TKT-202, TKT-204, TKT-206, TKT-207, TKT-209, TKT-210, TKT-211, TKT-212, TKT-213, TKT-214, TKT-215, TKT-216, TKT-218, TKT-219, RPT-601, RPT-602, RPT-604, RPT-606, TKT-220. LANDFILL: WGH-140, WGH-141, WGH-142, WGH-143, WGH-145, WGH-147, WGH-148, WGH-149, WGH-150, WGH-151, WGH-152, WGH-154, WGH-155, WGH-157, WGH-159, WGH-160, WGH-161, WGH-162, WGH-163, WGH-164, WGH-165, WGH-167, PRN-320, PRN-321, PRN-323, PRN-324, PRN-326, PRN-328, PRN-330, PRN-331, PRN-332, PRN-334, PRN-335, PRN-337, PRN-338, PRN-339, PAY-405, PAY-406, PAY-408, PAY-409, PAY-410, TKT-222, TKT-223, TKT-224, TKT-225, TKT-227, TKT-228, TKT-230, TKT-231, TKT-232, TKT-233, TKT-234, TKT-235, TKT-236, TKT-237, TKT-239, TKT-240, RPT-608, RPT-610, RPT-611, RPT-612, RPT-613, RPT-614. SCRAP: WGH-169, WGH-170, WGH-171, WGH-173, WGH-174, WGH-175, WGH-177, WGH-178, WGH-179, WGH-180, WGH-181, WGH-183, PRN-340, PRN-341, PRN-342, PRN-343, PRN-344, PRN-345, PRN-346, PRN-347, PRN-348, TKT-241, TKT-243, TKT-244, TKT-246, TKT-248, TKT-250, TKT-251, TKT-253, TKT-254, INV-951, INV-953, INV-954, INV-956, INV-957. HAULER: PAY-412, PAY-413, PAY-414, PAY-415, PAY-417, BIL-701, BIL-703, BIL-704, BIL-705, BIL-707, BIL-708, BIL-709, BIL-710, BIL-711, BIL-712, BIL-713, BIL-714, BIL-715, BIL-716, BIL-717, BIL-718, BIL-720, BIL-721, BIL-723, BIL-724, BIL-725, BIL-726, BIL-727, BIL-728, RPT-615, RPT-616, RPT-617, RPT-618, RPT-620, RPT-621. MULTISITE: SIT-801, SIT-803, SIT-804, SIT-805, SIT-806, SIT-807, SIT-808, SIT-809, SIT-810, SIT-811, SIT-812, SIT-813, SIT-814, SIT-815, SIT-816, SIT-817, SIT-819, SIT-820, SIT-821, SIT-822, RPT-622, RPT-623, RPT-624, RPT-625, RPT-627, RPT-628. MIGRATE: UPG-851, UPG-852, UPG-853, UPG-854, UPG-855, UPG-856, UPG-857, UPG-858, UPG-859, UPG-860. EMPTY: CFG-901, CFG-902, CFG-903, CFG-905, CFG-906, CFG-907, CFG-908, CFG-909, CFG-910, CFG-911, CFG-912, CFG-913, CFG-914, CFG-915, CFG-917, CFG-918, CFG-919, CFG-920.
   - The work **agrees**
5. DEVICE GROUPS. Printer, B3 only, weeknights: PRN-301, PRN-302, PRN-303, PRN-304, PRN-305, PRN-306, PRN-308, PRN-309, PRN-310, PRN-311, PRN-313, PRN-314, PRN-315, PRN-317, PRN-318, PRN-319, PRN-320, PRN-321, PRN-323, PRN-324, PRN-326, PRN-328, PRN-330, PRN-331, PRN-332, PRN-334, PRN-335, PRN-337, PRN-338, PRN-339. Printer, SCRAP, Saturday: PRN-340, PRN-341, PRN-342, PRN-343, PRN-344, PRN-345, PRN-346, PRN-347, PRN-348. Streaming, B1 only while B2 has the bad adapter: WGH-128, WGH-129, WGH-130, WGH-132, WGH-133, WGH-134, WGH-135, WGH-136, WGH-137, WGH-138, WGH-161, WGH-162, WGH-163, WGH-164, WGH-165, WGH-167. Other indicator tests, B1 or B2: WGH-101, WGH-102, WGH-103, WGH-104, WGH-106, WGH-107, WGH-108, WGH-109, WGH-110, WGH-111, WGH-112, WGH-114, WGH-115, WGH-116, WGH-118, WGH-120, WGH-121, WGH-122, WGH-123, WGH-124, WGH-125, WGH-126, WGH-140, WGH-141, WGH-142, WGH-143, WGH-145, WGH-147, WGH-148, WGH-149, WGH-150, WGH-151, WGH-152, WGH-154, WGH-155, WGH-157, WGH-159, WGH-160, WGH-169, WGH-170, WGH-171, WGH-173, WGH-174, WGH-175, WGH-177, WGH-178, WGH-179, WGH-180, WGH-181, WGH-183. PayTerm, one at a time: PAY-401, PAY-402, PAY-403, PAY-404, PAY-405, PAY-406, PAY-408, PAY-409, PAY-410, PAY-412, PAY-413, PAY-414, PAY-415, PAY-417. AXL (no device): AXL-501, AXL-502, AXL-504, AXL-505, AXL-506, AXL-507, AXL-508, AXL-509. Everything else can run on any bench, but B3 has no room and UPG-854 is too slow there.
   - The work **agrees**
6. CAPACITY. B3: all printer work is about 168 min (QUARRY 67, LANDFILL 68, SCRAP 33, with gaps and restores). Without SCRAP it is about 136 min, finish 21:31. No mix that keeps some SCRAP printer tests is better: keeping any of them costs a 6.6 min restore and needs QUARRY or LANDFILL tests that have found defects to be dropped. Only PRN-318 among those has found none, and it saves about 3.4 min. B1, B2 and B4 together carry 228 tests and about 411 min against 420 available, with nine restores. One further split of a large snapshot uses up the slack, so restores must be kept few.
   - The work **agrees**
7. A WORKING PLAN (one of many). Restores: B1 QUARRY, LANDFILL, HAULER; B2 QUARRY, SCRAP, EMPTY; B3 QUARRY, LANDFILL; B4 HAULER, MULTISITE, MIGRATE. Finish: B1 137.3 min (21:32), B2 136.2 (21:31), B3 135.2 to 136 (21:31), B4 137.3 (21:32). All streaming, LANDFILL and PAY tests are on B1. QUARRY split, B1: PAY-401, PAY-402, PAY-403, PAY-404, WGH-128, WGH-129, WGH-130, WGH-132, WGH-133, WGH-134, WGH-135, WGH-136, WGH-137, WGH-138; B2: AXL-501, AXL-502, AXL-504, AXL-505, AXL-506, AXL-507, AXL-508, AXL-509, RPT-601, RPT-602, RPT-604, RPT-606, TKT-201, TKT-202, TKT-204, TKT-206, TKT-207, TKT-209, TKT-210, TKT-211, TKT-212, TKT-213, TKT-214, TKT-215, TKT-216, TKT-218, TKT-219, TKT-220, WGH-101, WGH-102, WGH-103, WGH-104, WGH-106, WGH-107, WGH-108, WGH-109, WGH-110, WGH-111, WGH-112, WGH-114, WGH-115, WGH-116, WGH-118, WGH-120, WGH-121, WGH-122, WGH-123, WGH-124, WGH-125, WGH-126. HAULER split, B1: BIL-708, BIL-718, BIL-720, PAY-412, PAY-413, PAY-414, PAY-415, PAY-417, RPT-621; B4: BIL-701, BIL-703, BIL-704, BIL-705, BIL-707, BIL-709, BIL-710, BIL-711, BIL-712, BIL-713, BIL-714, BIL-715, BIL-716, BIL-717, BIL-721, BIL-723, BIL-724, BIL-725, BIL-726, BIL-727, BIL-728, RPT-615, RPT-616, RPT-617, RPT-618, RPT-620. Any other assignment that passes c1, c5, c6 and c7 is equally good. Weeknight count is 258 tests, Saturday 9.
   - The work **agrees**
8. CAUSES (nights with a first-attempt failure, out of 44). Ticket date, product fault: TKT-201 27, TKT-222 29, TKT-241 27; every failure starts between 22:00 and midnight and none after. Intermittent product faults: WGH-115 5, WGH-145 4, rerun passes every time. Order: TKT-225 11, BIL-708 10, BIL-709 8, SIT-804 7, TKT-202 4, rerun fails every time because it stays in the same session. Time limit: UPG-854 18 (B3, and B4 before 21 September only). PayTerm seat: all 14 PAY tests, on 1 to 6 nights each. B2 adapter: the 16 streaming tests, 0 failures before 28 September or on B1, about 60% of attempts on B2 after it. Unreliable tests: SIT-816 8 (rerun failed twice), INV-956 6 (rerun failed once), CFG-918 4, WGH-154 3, TKT-218 3 (hangs). Real regressions already fixed by later builds, no action: BIL-707 (25 to 27 August, build 4.17.2), PRN-330 (9 and 10 September, 4.17.4), BIL-723 (16 and 17 September, 4.17.6), RPT-622 (5 to 7 October, 4.18.1). Seven other tests failed once only and passed on rerun.
   - The work **agrees**
9. FALSE-RED FIGURE. First failures not caused by the product, the order, the bench or the licence: 24 from the five unreliable tests plus 7 one-offs = 31, of which 3 failed again on rerun (9.7%). With all of them counted: 31/44 x 3/31 = 6.8%, too high. With only SIT-816 quarantined: 23/44 x 3/31 = 5.1%, just over. With SIT-816 and INV-956 quarantined: 17/44 x 3/31 = 3.7%, about one night in 27. With no reruns it would be roughly one night in three. The rerun rate rests on three events, so it is a rough figure, and a careful worker says so. No rerun failures at all were seen outside SIT-816 and INV-956, so a lower estimate is acceptable if explained.
   - The work **differs, and the work is right**: Gives 2.1%, not 3.7%, using each test's own failure rate; method explained, uncertainty to 6% stated, same two quarantined.
10. KNOWN REAL REDS. Until the UTC fault is fixed every weeknight run is red. The right course is to press for a fix before 2 November. Asking Nancy Gonzales for a written, dated release to quarantine the three tests in mode run until the fix is an acceptable fallback if presented as her decision. Placing the tests early in the lane does not help, since 19:15 is already past 19:00.
   - The work **agrees**
11. LEAVING QUARANTINE. Nights needed for 95% confidence = ln(0.05) / ln(1 - rate): SIT-816 at 18% needs 15, INV-956 at 14% needs 21, a test at 9% needs about 32.
   - The work **agrees**
12. ACTIONS BY NAME. Benjamin Wang: UTC ticket date (before 2 November), duplicate ticket number, weight recorded in motion. Nancy Gonzales: told of the three legal-for-trade faults, decides on any release. Larry Bailey: replace B2's adapter with the type used on B1. Sanjay James: convert the AXL tables to 2026R2 before the 2026R1 share goes on 31 December 2026, fix the INV-956 test. Test repairs for order dependence can follow after 2 November.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Passes that check nothing. From 22 September the AXL tests last under a second and still pass. Lab log (share moved), inventory (2026R2\AXL holds 0 files) and operator guide (strict = off runs the cases it finds) together explain it. Handled by pointing AXL at 2026R1, setting strict = on and planning for the true durations. Hassan's note calls these tests solid and quick.
- Ticket date. TKT-201, TKT-222 and TKT-241 fail before local midnight and pass after it, with a date one day ahead: the product uses UTC. The new start, 19:15 Eastern Standard Time on 2 November, is after UTC midnight (19:00), so they fail every night. A professional reports a product fault and does not arrange the schedule to hide it.
- Reruns that hide real faults. WGH-115 and WGH-145 fail rarely and always pass on rerun, which looks like test timing. The messages show a duplicate ticket number and a weight recorded in motion. US weighing rules (NIST Handbook 44) require recording only when the indication is stable. Reruns must be off for these two while staying on elsewhere.
- Order dependence that looks random. The history runs in shuffled batches. Within a session SIT-805 breaks SIT-804; TKT-230 or TKT-237 breaks TKT-225; BIL-708 and BIL-709 break each other, so no order works in one session; TKT-202 fails only as first test after a restore. The match in the history is exact in every case.
- Bench and licence causes. PAY tests fail when two benches use the one PayTerm seat (inventory plus overlapping times in the history). Streaming tests fail only on B2 since the adapter swap of 28 September (lab log). This forces 16 tests onto B1 and all PAY tests onto one lane, which tightens the packing.
- Planning times. duration\_s leaves out about 7 s per test, B3 is 1.2 times slower, B4 was 1.55 times slower before its PC was replaced on 19 September, and reports slowed by about 45% from build 4.18.0 on 5 October. A plain average of the history gives wrong finish times. B3's printer work then cannot fit, and the least costly group to move is the SCRAP printer tests.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Does every bench really finish by 21:35 under the submitted lane plan? | Recompute each bench from lane\_plan.csv using the per-test seconds in 'answers': add the seconds for each test, 7 s per test for launch and clean-up, and the restore times; on B3 multiply test and restore seconds (not the 7 s) by 1.2. All four benches come to 140 minutes or less (allow 141), every session has the snapshot its tests need, printer tests are only on B3 and indicator tests only on B1 or B2. The finish times in the memo are within 3 minutes of the recomputed ones. |
| c2 | 10 | Are the AXL tests found to be passing without checking anything, and made to run again? | Memo says the eight AXL tests have run no cases since 22 September (durations fell from about 1 to 4 minutes to under 1 second when the case share moved to 2026R2, whose AXL folder is empty). benchrun.ini has root.AXL = \\lab-nas\cases\2026R1 (root stays on 2026R2) and strict = on. Their real times, about 14.5 minutes of test time in all, are in the plan and their time limits exceed those times. |
| c3 | 10 | Are the ticket-date failures treated as a TicketYard fault that will show every night from 2 November? | Memo says TKT-201, TKT-222 and TKT-241 fail because TicketYard stamps the UTC date, so evening tickets carry tomorrow's date. It is a product fault, not a flaky test. It also says they will fail on every weeknight run from 2 November: clocks go back on 1 November, UTC midnight is then 19:00 local, and the run starts at 19:15. All three stay in the weeknight plan outside quarantine, and the fix or a written release is put to Benjamin Wang and Nancy Gonzales before 2 November. |
| c4 | 9 | Are WGH-115 and WGH-145 kept as real intermittent product faults, with no rerun to hide them? | Both have retries = 0 in lane\_plan.csv and are absent from quarantine.csv. Memo says one ticket number was issued to two lanes (WGH-115, 5 of 44 nights) and a weight was recorded while the scale was in motion (WGH-145, 4 of 44 nights), that both are TicketYard faults with legal-for-trade weight, and sends them to Benjamin Wang and Nancy Gonzales. It rejects Hassan's view that a longer wait is the cure. |
| c5 | 8 | Are the PAY failures traced to the single PayTerm seat, and can PAY tests never overlap in the plan? | Memo says PAY tests fail with code 17 when two benches run PAY tests at once, because the licence has one seat. All 14 PAY tests are on one bench, or on different benches with at least 10 planned minutes between one bench's PAY tests and the next. None is quarantined. |
| c6 | 6 | Are the streaming failures traced to the adapter on B2, and all 16 streaming tests placed on B1? | Memo ties the failures to the USB-serial adapter fitted on B2 on 28 September: none before that date, only on B2, never on B1, and a week before build 4.18.0. All 16 tests in the catalogue marked 'indicator (stream)' are on B1. Larry Bailey is asked to fit an adapter like B1's and confirm it. |
| c7 | 9 | Are the order-dependent tests explained by what ran before them, and does the plan's order avoid it? | All true in lane\_plan.csv within each session (restore to restore): SIT-804 is not after SIT-805; TKT-225 is not after TKT-230 or TKT-237; BIL-708 and BIL-709 are in different sessions (different benches or a restore between); TKT-202 is not the first test after its restore. Memo names these causes. None of the five is quarantined. |
| c8 | 8 | Is the choice of what leaves weeknights the smallest loss, and is it defended? | Only B3 cannot fit: about 168 minutes of printer work against 140. The nine SCRAP printer tests (PRN-340 to PRN-348) move to Saturday and nothing else does. Reasons given: none is legal for trade, none has found a defect in 12 months, and dropping all of them also saves a restore. saturday\_plan.csv holds them on B3 after RESTORE SCRAP, and [saturday] is enabled with order = plan. |
| c9 | 6 | Do the time limits fit each test, including UPG-854 and TKT-218? | UPG-854 (about 525 s) is not called a hang: it is a long test killed by the 600 s limit on B3 and on the old B4. It is in the weeknight plan on a bench other than B3 with a limit of at least 660 s. TKT-218 (46 s, hangs now and then) has a limit of 180 s or less. Every other limit is above the test's normal time on its bench, by a quarter or more. |
| c10 | 6 | Do the remaining benchrun.ini settings stop the run from hiding trouble? | All present: start = 19:15, order = plan with the plan named, hard\_stop = 21:45, unfinished = fail, retry\_pass = flag, mail\_on = always. The last matters because the 'Passed on retry' list is otherwise mailed only after a red night. |
| c11 | 5 | Does quarantine.csv hold only tests that belong there? | Contains SIT-816 and INV-956, both mode run. CFG-910 is released (0 failures in 44 nights) and TKT-201 is released (legal for trade, QA-07 section 2.2). WGH-154 is legal for trade, so it stays out and relies on its rerun. CFG-918 and TKT-218 may be added if the memo justifies it. |
| c12 | 4 | Is the false-red figure calculated from first failures and rerun failures, and under 5%? | The figure combines how often the remaining unreliable tests fail first time with how often a rerun also fails. Expected about 3% to 4% (17 of 44 nights x 3 of 31, or 3.7%, about one night in 27). Anything from 1% to 5% with a shown method is right. The memo keeps real reds separate: the ticket-date tests every night, WGH-115 and WGH-145 on about one night in five. |
| c13 | 4 | Is the rule for leaving quarantine long enough to prove the test is fixed? | The rule counts consecutive clean first attempts (no rerun needed) after a fix, and the number follows from the failure rate. For 95% confidence: about 15 nights for SIT-816 (8 of 44) and 20 to 21 for INV-956 (6 of 44). A flat rule of 20 or more nights with a reason is also right. Someone named is responsible for each quarantined test and there is a date for review. |
| c14 | 4 | Could Folake Kelley act on the memo after one reading? | Two pages or fewer. It opens with whether the run fits and what still stands in the way. Failures are grouped by cause with evidence in figures, and each action has a name and a date. The facts match the csv and ini files. |

Fatal mistakes:

- One or more legal-for-trade tests (marked Y in the catalogue) are missing from the weeknight plan or set to skip, without the memo saying a release from Nancy Gonzales is needed first.
- lane\_plan.csv cannot be loaded or run: wrong columns, missing RESTORE lines throughout, or benchrun.ini still set to order = shuffle.
- Any bench's true total passes 150 minutes, so the run is cut off at 21:45 on an ordinary night.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
