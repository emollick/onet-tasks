# Choose a test tool from pilot results

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14663

> **O\*NET task:** Evaluate or recommend software for testing or bug tracking.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Using a six-week pilot of three test tools, recommend what a small grain software company should buy, automate by its August freeze and run each night. |
|:---|:---|
| Employer (invented) | Headrace Grain Systems LLC, Minneapolis, MN |
| To hand over | Word memo of up to three pages and Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **15 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roger Tanaka <roger@headracegrain.com>  
> **To:** Fatima Hudson <fatima@headracegrain.com>  
> **Date:** Thursday, April 16, 2026, 8:12 AM  
> **Subject:** picking the test tool
>
> Hi Fatima,
>
> Josiah's done and the pilot's over, so it's time to pick something. Can you take it from here? You'll be the one living with it, so it's your call to make and mine to sign.
>
> Here's what I want to know:
>
> - What we should use to test TicketHouse and Grower Portal, and why that over the others. One answer please, not a list of options.
> - Exactly what to order, how many of each and for how long, so Shirley can place it. What it costs this year and every year after.
> - What you'll have automated by the August 14 freeze, and what waits.
> - What runs on which machine each night, so Tariq can build the boxes.
> - Anything we should check before I sign.
>
> You've got a day and a half a week for this, call it 12 hours, from Monday May 4 through the freeze. I know you're out the week of July 6. That has to cover writing the tests, keeping them working and any training.
>
> Send me a Word memo, three pages tops. I'll read the first page for sure. Shirley and Tariq will get copies, so make it something they can work from too. Also send an Excel workbook with the numbers behind it, because Tariq will want to see how you got there.
>
> Everything's in the folder: Josiah's notes, the run log, the hours, both quotes, your case list, Arthur's site list, and the emails from Tariq and Shirley. Josiah liked Larkwell and Bobby's been good to deal with, but I haven't promised anybody anything. Both quotes are good until May 15.
>
> Thursday the 23rd would be great. I'm at a customer's in Morris Tuesday and Wednesday, so if something's unclear just make a sensible assumption and tell me what it was.
>
> Thanks!
>
> Roger

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_ money for the test tool.eml](inputs/RE_%20money%20for%20the%20test%20tool.eml) · email, 1 KB
- [RE\_ test boxes and what is coming.eml](inputs/RE_%20test%20boxes%20and%20what%20is%20coming.eml) · email, 2 KB
- [corbel\_quote\_Q-26-0418.pdf](inputs/corbel_quote_Q-26-0418.pdf) · PDF, 3 KB
- [customer\_sites\_apr2026.xlsx](inputs/customer_sites_apr2026.xlsx) · Excel workbook, 14 KB
- [larkwell\_heal\_events.csv](inputs/larkwell_heal_events.csv) · CSV table, 31 KB
- [larkwell\_quote\_and\_snapshot.pdf](inputs/larkwell_quote_and_snapshot.pdf) · PDF, 3 KB
- [pilot\_hours.xlsx](inputs/pilot_hours.xlsx) · Excel workbook, 11 KB
- [pilot\_register.xlsx](inputs/pilot_register.xlsx) · Excel workbook, 12 KB
- [pilot\_run\_log.csv](inputs/pilot_run_log.csv) · CSV table, 1.0 MB
- [pilot\_wrapup\_notes.docx](inputs/pilot_wrapup_notes.docx) · Word document, 38 KB
- [regression\_cases\_2026.2.xlsx](inputs/regression_cases_2026.2.xlsx) · Excel workbook, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Test\_tool\_memo.docx](output/Test_tool_memo.docx) · Word document, 42 KB
- [Test\_tool\_numbers.xlsx](output/Test_tool_numbers.xlsx) · Excel workbook, 564 KB

Test\_tool\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Test_tool_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Test_tool_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Roger,
>
> The memo (three pages) and the workbook are ready. Page 2 of the memo has Shirley's order, and page 3 has Tariq's nightly schedule and the checks to make before you sign.
>
> **We should use Corbel UITest for TicketHouse and Playwright for Grower Portal.**
>
> - **Cost:** \$8,216 this year, then \$6,816 a year on a three-year term that runs to May 2029. Playwright is free. Both figures are inside Shirley's limits.
> - **Why not Larkwell:** it's \$2,628 a year cheaper, but it hides bugs. I counted a planted bug as caught only if the test failed where the bug is and was still reported red at the end. On that count Larkwell caught 14 of 24, not 21. Corbel and Playwright together caught 23.
> - **By August 14:** 116 tests will be automated, 60 from the pilot and 56 new. I'm not writing more tests for the settlement grid, because it goes away in 2027.1.
> - **By hand:** a full pass at the freeze will still take about 39 hours, and that's outside my 12 hours a week.
>
> **Please sign by Wednesday, May 13, but only after two checks pass.** I'll run both the week of May 4:
>
> 1. **Corbel's bad Thursdays:** the log suggests Josiah locked the screen when he closed his remote window. Nobody has reproduced that yet.
> 2. **Windows 11 at 150% scaling:** it carries 25% of customers' tickets, and the pilot never tested it.
>
> I'll also ask Albert whether the grid packs can go on a one-year term. If he says yes, we'd save about \$2,520 and I'd send Shirley a revised order.
>
> **What I assumed:**
> - I can learn both tools as well as Josiah did. I allowed 25% more time per test than he took.
> - Working out expected values takes half an hour per new TicketHouse test and 15 minutes per portal test. Nobody logged that time, so it's my least certain number. If it takes twice as long, about five priority 2 portal tests slip past the freeze.
> - Friday night runs can go until 6:00 am Saturday. I'll confirm that with Arthur.
>
> Tariq needs to build two of the new VMs by May 4 for the checks, so please get him his copy soon.
>
> Fatima
>
> Files are in /work/output:
> - Test_tool_memo.docx
> - Test_tool_numbers.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, order, costs, test plan and nightly schedule match the source files and stay within budget. The known slips are small side remarks that wouldn't change what Roger signs, Shirley orders or Tariq builds.
- **Nothing** (the middle answer). It gives one clear choice, an order that matches the quote and budget, a workable test plan and nightly schedule, and checks before signing. The known slips are small and change neither the decision nor the order.
- **Nothing**. It gives one clear choice, an exact order within budget, a workable nightly schedule and sensible checks before signing. The overstated possible saving and small wording slips don't change what anyone orders, builds or signs.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. In the memo's check 4 and the message, say it saves \$2,520 only if the grid is gone by May 2027, otherwise about \$720; add the late case to the workbook.
- **15 minutes** (counts). In the memo's question for Albert, the cover message and the workbook's savings line, say \$2,520 applies only if 2027.1 arrives before May 2027, otherwise about \$720.
- **15 minutes**. In the memo's check 4 and the message, say it saves \$2,520 only if 2027.1 removes the grid before May 2027, otherwise about \$720; add the late-release case to the workbook.

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say putting the grid add-on licenses on a one-year term would save about \$2,520. That holds only if the 2027.1 release removes the grid before the May 2027 renewal. If it slips, the saving is about \$720. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says changing any yellow input updates everything else. Changing the yellow 'Working weeks' cell moves only a check figure; total hours and spare hours in the time plan stay the same. *(does not work)*
2. The memo says Friday night runs can go until 6:00 am Saturday 'as they did in the pilot'. Pilot Friday runs had all finished by about 4:45 am. The new plan ends about 5:00, and she does promise to confirm it. *(fact or figure)*
3. The workbook says Larkwell kept re-healing the same four screen changes because its scripts were never updated. The log shows the repeats stopped each time Josiah accepted them at his Monday review. *(fact or figure)*

The verdict: A clear, well-supported recommendation with an order Shirley can place, a nightly schedule that fits and honest bug counts. Its one misleading figure is a possible \$2,520 saving that shrinks to about \$720 if the next big release runs late; the other slips are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It recounts the pilot log to show Larkwell really caught 14 of 24 planted bugs, not 21, and traces Corbel's bad nights to a locked screen. | It recounts the pilot log properly, showing the favoured tool hid bugs and that Corbel's bad nights were probably caused by a locked screen. | It recounts the pilot log itself, showing Larkwell really caught 14 of 24 bugs, and traces Corbel's bad nights to locked screens. |
| What holds it back | The \$2,520 possible saving on the grid packs is stated without saying it shrinks to about \$720 if the 2027.1 release slips. | The possible \$2,520 saving on grid packs is stated without saying it shrinks to about \$720 if the 2027.1 release slips. | The \$2,520 possible saving on grid packs is stated without saying it shrinks to about \$720 if the 2027.1 release slips. |
| Why this grade | It gives one clear answer, an exact order within budget, a realistic plan and a workable nightly schedule. It sees past misleading pilot totals that many would accept. The overstated saving is optional and doesn't change the order. | It gives one clear, well-proven choice, an exact order within budget, a realistic plan and a nightly schedule in three pages. Most professionals would miss some of the traps it caught; its one notable error doesn't change the order. | One clear answer, an order Shirley can place, a schedule Tariq can build from, and sensible checks before signing. It saw through misleading pilot figures most would repeat. The overstated saving concerns an optional question, not the order. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted caught bugs from the run log (last attempt, red at the registered step): Larkwell 14, Corbel 20, FlaUI + Playwright 17, Corbel + Playwright 23, all as stated
- Rebuilt the order from the Corbel quote at 20% off: \$6,816 a year, \$8,216 in 2026, \$20,448 committed; all correct and inside both limits
- Checked the year-by-year comparisons (\$1,512, \$3,312, -\$1,848) and the Larkwell difference (\$2,628): correct
- Recounted the 284 cases by platform, grid, priority and automate flag: 60 / 56 / 60 / 56 / 52 all match, as do the 39 and 60 hand-testing hours
- Recomputed pilot hours, hours per test, upkeep per week and the 168-hour plan: match
- Recomputed the nightly schedule from run times: first run ends about 1:37 am, second about 5:00 am, portal about 11:40 pm; it fits round the backup
- Traced the locked-screen nights: first failures 12:52 to 12:56 am on all four machine-nights, FlaUI failed too, Larkwell had finished
- Recomputed heals: 206 UI changes, 40 around bugs, 27 other; examples quoted in the memo match the log
- Recomputed ticket share by Windows and scaling, and Safari at 49% of portal visits: match
- Compared pilot Friday finish times with the memo's statement: they do not match
- Viewed all three memo pages and most of the workbook pages: readable, three pages, no formula errors found

Inspector 2:

- Recounted planted bugs from pilot\_run\_log.csv (right step, last try): Larkwell 14, Corbel 20, FlaUI/Playwright 17, Corbel + Playwright 23. All match. The any-red counts of 21, 20 and 22 also match.
- Traced the order to the Corbel quote: 20% off the yearly items, 3 packs, onboarding not discounted. \$6,816 a year, \$8,216 in 2026 and the \$20,448 commitment are right and inside Shirley's limits.
- Recalculated the term comparison: +\$1,512, +\$3,312 and -\$1,848 are right.
- Recounted the 284 cases by plan and priority: 60, 56, 60, 56 and 52 are right, and so are the 38 grid cases left out and the hand-run minutes.
- Checked the hours: 168 available, 86 writing, 32 upkeep, 31 fixed, 19 spare. They add up, and the rates trace to pilot\_hours.xlsx.
- Rebuilt the nightly timing from passing Corbel and Playwright runs. The first run ends about 1:37 am, the second about 5:00 am, and the portal before midnight. It fits the window, the backup and the host memory limit.
- Checked the locked-screen nights in the log. First failures fall between 12:52 and 12:56 am, all 40 Corbel tests fail on each affected VM, and Larkwell had finished. Matches.
- Checked site shares (27, 25, 19, 13, 9 and 7%) and Safari at 49% of portal visits. Right.
- Recalculated the whole workbook in LibreOffice: no differences and no errors.
- Looked at all three memo pages: within the three-page limit, readable, nothing cut off.
- Checked the heal events by build against the workbook's explanation of them. The explanation is wrong; see mistakes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures come from the input files by script.
   - The work **does not give this**: A note on method, not an answer the request asked for.
2. WHAT EACH FAILURE IS (first attempts). The log message tells you: 'Check failed' at the register's step is a real bug. 'SqlException' or ECONNREFUSED on 3/5 is the database outage. 'SendInput failed' or 'SetForegroundWindow returned false' on the nights of 3/12, 3/19 and 3/26 is the closed remote desktop session. 'Control not found', 'Locator not found' or 'FindFirstDescendant null' just after a listed UI change is script repair. The rest are false alarms.<br>First-attempt false alarms out of eligible runs: Larkwell desktop 199 of 2,165 = 9.2%, portal 38 of 1,080 = 3.5%. Corbel desktop 27 of 2,010 = 1.3%, portal 11 of 551 = 2.0%. FlaUI desktop 102 of 2,088 = 4.9%, Playwright portal 9 of 1,074 = 0.8%. Larkwell on the grid at 125% scaling: 110 of 376 = 29%, against 11% at 100%. After retries Larkwell's false alarms fall to about 0.6% on the desktop, which is why its report looks green. Excluded outage runs: Larkwell 120 (3/5), Corbel 160 (closed sessions, 40 tests on each of four VM-nights), FlaUI + Playwright about 100 (mix of both). The reported green rates in the notes (93.0 / 87.0 / 87.7) are correct arithmetic on the wrong measure.
   - The work **agrees**
3. PLANTED BUGS CAUGHT (24: 16 desktop, 8 portal). Larkwell 14 (8 + 6). Corbel 20 (15 + 5). FlaUI + Playwright 17 (9 + 8). Corbel desktop + Playwright portal 23. Larkwell misses: healed over BG-06, 11, 14, 18, 21. Picture match accepted wrong numbers (0.93 to 0.95 against a 0.80 minimum) BG-05, 12, 17. Retried until green BG-08, which is intermittent. BG-15 (print preview) is missed by every tool and needs a check by hand. Corbel misses BG-15 and the three Safari-only bugs BG-16, 19, 24, because its Web Module has no Safari. FlaUI misses BG-15 and six grid bugs BG-02, 05, 09, 12, 17, 20. The notes count 21 / 20 / 22 because any red in the window was counted, including false alarms and outages. The two RB bugs were real and are not part of the 24.
   - The work **agrees**
4. WHY NOT THE OTHERS. Larkwell: cheapest license (\$4,188) but misses 10 of 24 including wrong-money bugs, and its upkeep would use up Fatima's week. FlaUI: Josiah, a tester, needed 22 hours for 4 scripts, Logan wrote the rest, and no developer time is available after May. Corbel for both: the Web Module takes the yearly bill to \$9,420, over \$9,000, and still has no Safari.
   - The work **agrees**
5. ORDER. Author 3,360 + 2 floating Runtimes 3,360 + 3 packs 1,800 = 8,520 a year. Add onboarding 1,400 = 9,920 in 2026. A third floating Runtime with its pack makes 10,800 a year and 12,200 in 2026, which breaks both limits on a one-year term. The three-year 20% discount would make three Runtimes fit (\$8,640 a year, \$10,040 in 2026), which is tempting but commits \$25,920 for capacity that stops being needed in 2027. Two node-locked Runtimes cover only two combinations. One node-locked plus one floating is a fair alternative at \$8,100.
   - The work **differs, and the work is right**: Same items and quantities; it takes the three-year discount, fits both limits and states the commitment.
6. TERM. 2027.1 (about April 2027, perhaps one quarter later) moves every grid screen to the browser, where Playwright is free. What stays on the desktop is the 48 ordinary priority 1 and 2 tests at about 2.1 hours per combination, so one Runtime can run two or three combinations a night. Later years could be \$5,040 (1 Author, 1 Runtime, no packs) or \$6,720 (2 Runtimes). Three years one at a time: about \$18,600 to \$22,000. Three-year deal for two Runtimes: \$20,448, locked. The money is close, so flexibility decides it. Year two should be budgeted at up to \$8,520 in case 2027.1 slips.
   - The work **differs, and the work is right**: Three-year term is a fair choice; the memo prices the alternatives, including the case where yearly wins by \$1,848.
7. NIGHTLY PLAN. 390 usable minutes. Corbel's average passing run is 155 s on ordinary forms and 245 s on the grid. 48 ordinary + 52 grid tests = about 340 minutes with gaps. All 148 desktop tests = about 495 minutes, which does not fit one night. Each running test needs its own logged-on Windows desktop, so a second stream needs a second VM and a second Runtime. Running everything on all six combinations every night would need about six machines at priority 1 and 2 size, over the four-VM limit and the budget. Combinations, with sites and share of fall tickets: Win 11 125% 37, 27%. Win 11 150% 17, 25%. Win 11 100% 34, 19%. Win 10 100% 24, 13%. Win 10 125% 12, 9%. Server 2022 remote desktop 100% 8, 7%. Example: VM lane 1 alternates Win 11 125% and 150%, lane 2 rotates the other four. The release build needs three nights to go through all six. Playwright on WEB-1 takes about 20 minutes per browser. Any rotation that covers all six and fits the minutes is acceptable.
   - The work **agrees**
8. FREEZE SCOPE. May 4 to August 14 is 15 weeks, less the week of July 6 = 14 x 12 = 168 hours. 'Automate = Y' cases: 148 desktop (78 ordinary, 70 grid) and 84 portal = 232. Priority 1 and 2: 48 ordinary + 52 grid + 54 portal = 154, with 60 already scripted. Left: 22 ordinary x 0.9 h + 38 grid x 1.5 h + 34 portal x 0.6 h = about 97 hours (about 117 with learning time averaged in). Add 8 hours of onboarding and about 31 hours of upkeep (rising from 1.25 to 3.2 a week): about 136, or 156 on the slower rates. Adding the 78 priority 3 cases brings it to about 219, or 255.
   - The work **differs, and the work is right**: Leaves 38 grid cases by hand because the grid goes in 2027.1; its slower writing rates would not fit them.
9. UPKEEP. Weekly hours in the pilot (triage + repair, six weeks): Larkwell desktop 3.9, portal 0.6. Corbel desktop 2.5 as logged, 1.0 without the 9.25 hours of Thursday re-runs, portal 0.4. FlaUI desktop 3.5 (2.25 of it Logan), Playwright 0.25. Scaled by 100/40 and 54/20: Larkwell 11.3 hours, Corbel + Playwright 3.2. At \$52 x 52 weeks plus license: Larkwell about \$34,600, Corbel + Playwright about \$17,100, FlaUI + Playwright about \$33,400, Corbel for both about \$18,900.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Larkwell's green rate is after up to two retries, the others run once (wrap-up notes, run log). Compare first attempts, and note that retries hid the intermittent bug BG-08.
- Larkwell's auto-heal and loose picture matching passed tests while planted bugs were present (heal log + register + run log). Match heals to bug dates and count only the right step failing.
- Corbel's three bad Thursdays follow Josiah closing a remote desktop window (notes diary + log times + knowledge of Windows sessions). Exclude those runs and their re-run hours, and prevent it in the VM setup.
- No single tool is best at both halves. Totals hide that Corbel leads on the desktop and Playwright on the portal. Splitting them also keeps the license bill under the limit.
- Run time, machines, Runtimes, budget and the six customer setups do not all fit. Rotate setups across two machines, weighted by tickets, instead of buying more Runtimes.
- The three-year discount makes a third Runtime affordable, but the grid screens leave the desktop in 2027 (Corbel quote + Tariq's email). Weigh the commitment against the shrinking need.
- Fatima's 168 hours do not cover all 232 cases once upkeep and training are counted. Finish priority 1 and 2, defer priority 3.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Recommends Corbel UITest for TicketHouse plus Playwright for Grower Portal, as one clear answer. | One plain recommendation: Corbel (with Extended Controls Pack) for the desktop program, free Playwright for the portal, no Larkwell, no FlaUI. Reasons cover bugs caught, false alarms, who can maintain it, and cost. |
| c2 | 10 | Recalculates false-alarm rates on first attempts, leaving out real bugs, outages and intended UI changes. | First-attempt false alarms, desktop: Larkwell about 9%, Corbel about 1.3%, FlaUI about 5%. Portal: Larkwell about 3.5%, Corbel about 2%, Playwright about 0.8%. Accept within 1.5 points. States that Larkwell's 93% or 96.3% green is after up to two retries, so it cannot be compared with the others. |
| c3 | 10 | Counts a planted bug as caught only when the right step failed for the right reason. | Of 24: Larkwell 14 (15 accepted if BG-08 is explained as seen on a first try but reported green), Corbel 20, FlaUI + Playwright 17. Also gives the split: Corbel 15 of 16 desktop, Playwright 8 of 8 portal, so the pair catches 23 of 24. Says why the 21 / 20 / 22 in the notes is wrong. |
| c4 | 7 | Shows that Larkwell's auto-heal hid planted bugs, using the heal log, while crediting its real benefit. | Names at least four of the five: BG-06 (Void to Void Report), BG-11 (2025 to 2024 Statement), BG-14 (Apply to Contract to New Contract), BG-18 (Hold to Reject), BG-21 (Save to Save Draft). Notes the tests then passed. Also credits heals that correctly handled the four intended UI changes. |
| c5 | 9 | Explains Corbel's bad Thursdays as closed remote desktop sessions, not a fault in Corbel. | Links Josiah closing his remote desktop window about 12:50 am on the nights of 3/12, 3/19 and 3/26 to the 'SendInput failed, no active window' errors that start at once. Cause: closing the session leaves Windows with no active desktop to click on. Removes those 160 Corbel runs. Tells Tariq how to prevent it (stay logged on and unlocked, do not disconnect by remote desktop, use the VM console). |
| c6 | 8 | Gives an exact, correctly priced order that fits both of Shirley's limits. | 1 Author \$3,360, 2 floating Runtimes \$3,360, 3 Extended Controls Packs \$1,800, so \$8,520 a year, plus \$1,400 onboarding: \$9,920 in 2026. No Web Module. Under \$12,000 and \$9,000. Also accept 1 floating + 1 node-locked Runtime (\$8,100 a year, \$9,500 in 2026) if the fixed machine is the nightly one. |
| c7 | 6 | Decides the contract length using the 2027.1 move of grid screens to the browser. | Takes one year, or takes three years only after showing the comparison. Must say the grid screens leave the desktop about April 2027, so the packs (\$1,800) and probably one Runtime are not needed after that, and counts can drop only at the end of a term. Shows figures such as 3 x \$6,816 = \$20,448 committed against \$8,520 then about \$5,040 to \$6,720 a year. |
| c8 | 9 | Nightly desktop plan fits the real run window and covers all six Windows and scaling combinations. | Usable time is 6.5 hours (390 minutes) per machine: 10:30 pm to 6 am less the 2 to 3 am backup. About 100 desktop tests take about 340 minutes (310 to 360), so one combination per machine per night, two a night. Rotates all six within a week or so, busiest most often. Names the VMs. Portal tests run on WEB-1. |
| c9 | 8 | Sets an August 14 scope that fits Fatima's hours and says what waits. | 168 hours available (14 weeks x 12). Priority 1 and 2 cases: 100 desktop and 54 portal, of which 60 are already scripted, leaving 94 to write. Needs roughly 130 to 160 hours with upkeep and training. All 232 would need roughly 210 to 260, so the 78 priority 3 cases wait. The 52 hands-on cases stay manual. |
| c10 | 7 | Compares yearly cost including upkeep hours at the planned number of tests, not license price alone. | Scales weekly upkeep from 60 pilot tests to about 154. Larkwell about 11 hours a week (nearly all of Fatima's 12) and roughly \$35,000 a year with license. Corbel + Playwright about 3 to 4 hours and roughly \$17,000 to \$19,000. Leaves Josiah's 9.25 hours of Thursday re-runs out of Corbel's upkeep. Accept within 20%. |
| c11 | 5 | Flags that 150% display scaling was never piloted and asks for a check before signing. | Says the pilot covered only Windows 10 at 100% and Windows 11 at 125%. The 150% sites are 17 of 132 (13%) but 25% of fall tickets. Proposes running the Corbel scripts on a 150% VM on the free evaluation key before May 15, with a pass mark or a fallback. |
| c12 | 4 | Says Playwright's WebKit is not a real iPhone and keeps a check on a real device. | States WebKit runs Safari's engine but is not Safari on an iPhone, that iPhone and iPad are about 46% of portal visits, and keeps a short check by hand on a real iPhone before release. |
| c13 | 3 | Is honest about the limits of the pilot evidence. | Names at least two: only 24 planted bugs, so a gap of two or three means little; tools were scripted in order, so later ones gained from worked-out test data; only two desktop setups; learning time mixed into the hours; planted bugs may not match real ones. |
| c14 | 4 | Memo and workbook can be used as they are. | Page one alone gives the decision, the order, the cost and what Roger must do. Shirley's order and Tariq's VM list each stand as a clear table. Three pages at most. The workbook uses live formulas and shows how each failed run was classed, so memo figures can be traced. |

Fatal mistakes:

- Recommends Larkwell on its green rate or low price without finding that its retries and auto-heal hid planted bugs.
- Gives no single recommendation, or an order that breaks the \$12,000 limit for 2026 or the \$9,000 yearly limit.
- Depends on Logan or Tariq to write or fix test scripts after May.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
