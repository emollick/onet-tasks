# Write the Sturgeon Bonus test specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16195

> **O\*NET task:** Provide test specifications to quality assurance staff.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete test specification, in the test lab's template, for the bonus round and ticket payout of an arcade fishing game, so two testers can start Monday. |
|:---|:---|
| Employer (invented) | Blue Lakes Arcade Works, Twin Falls, ID |
| To hand over | Excel workbook (completed test specification) |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **38 minutes**, so 94.7% of a person's time is saved (three judges: 37 minutes, 38 minutes, 43 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tamika Gonzalez, Test Lead, Owyhee Test Group (Boise)  
> **To:** laura.patel@bluelakesarcadeworks.com  
> **Cc:** kwame.butler@bluelakesarcadeworks.com, astrid.grant@bluelakesarcadeworks.com  
> **Date:** Thursday, December 10, 2026, 11:52 AM  
> **Subject:** Snake River Haul: need your test spec for the Sturgeon Bonus by tomorrow
>
> Hi Laura,
>
> Two minutes between calls, so quick. Both cabinets landed this morning and they boot fine. What I don't have is a test spec for the Sturgeon Bonus, and my people can't start without one.
>
> Can you write it and get it to me by end of day tomorrow (Friday)? It should cover the whole feature in 0.9.4: tags, sturgeon round, wheel, jackpot, payout, power loss, the operator page. Core fishing passed in November, so leave that out.
>
> Please use our template, filled in all the way through, cover to coverage. The test cases go straight into our tracker. One Excel file (.xlsx) is all I need back.
>
> Curtis Luna and Amber Tanaka are running it Monday and Tuesday, one on each cabinet, six bench hours each per day. So 24 hours total, and the whole first pass has to fit. Wednesday is for retests. Neither of them has seen the game, so they need the actual numbers to check against. "Pays correctly" doesn't help them.
>
> Astrid says the cabinets go out on location test in Jerome on the 18th. If we run short on time I'll cut from the bottom of the priority list, so be honest about what's a P1.
>
> Attached is everything Kwame sent me, so we're all on the same versions: your design doc, the tuning workbook, the screens, the build notes and a sample log. Our template is in there too.
>
> Running to the next one. Thanks!
>
> Tamika
>
> Tamika Gonzalez  
> Test Lead, Owyhee Test Group

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OTG-TS-07\_Test\_Spec\_Template.xlsx](inputs/OTG-TS-07_Test_Spec_Template.xlsx) · Excel workbook, 10 KB
- [SRH\_0.9.4-qa\_build\_notes.txt](inputs/SRH_0.9.4-qa_build_notes.txt) · text, 3 KB
- [SRH\_Sturgeon\_Bonus\_Design\_v1.6.docx](inputs/SRH_Sturgeon_Bonus_Design_v1.6.docx) · Word document, 114 KB
- [SRH\_bonus\_screens\_v1.6.png](inputs/SRH_bonus_screens_v1.6.png) · picture, 175 KB
- [SRH\_bonus\_tuning\_0.9.4.xlsx](inputs/SRH_bonus_tuning_0.9.4.xlsx) · Excel workbook, 11 KB
- [SRH\_sample\_event\_log.csv](inputs/SRH_sample_event_log.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SRH\_Sturgeon\_Bonus\_Test\_Spec\_v1.0.xlsx](output/SRH_Sturgeon_Bonus_Test_Spec_v1.0.xlsx) · Excel workbook, 47 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Tamika,
>
> Your test spec for the Sturgeon Bonus is done, in your template and filled in from Cover to Coverage. I haven't run any of it on a cabinet. The expected numbers come from the design doc and tuning workbook.
>
> | | Cases | Hours |
> |---|---|---|
> | P1 | 97 | 9.3 |
> | P2 | 81 | 6.3 |
> | P3 | 33 | 2.1 |
> | **Total** | **211** | **17.7 of your 24** |
>
> **Fit:** Cab A is 9.7 hours and Cab B is 8.0, against 12 each. The 6.3 hours left over are for bug reports, repeats and learning the game. Times are my estimates.
>
> **Order:** The sheet runs P1, P2, P3, with config sets kept together inside each group. By my estimates all the P1s finish on Monday. If time runs short, stop where you are. The Cover says which tester takes the "Either" rows.
>
> **Please don't cut SRH-LAS-001.** It checks that nothing flashes more than 3 times a second. On your scale it's a P2, but it's a safety limit and the public will be in front of it in Jerome. It runs first in the P2 group.
>
> **What this pass can't fully prove** (all noted in Coverage):
> - **Tagged fish limit:** no test key forces the 4-per-game limit, so the cases only show that no game goes over it.
> - **Reel-in at exactly 8.0 s:** nobody can hit that by hand, so we test the last second instead.
> - **Card reply lost after crediting:** the bench can't force this. SRH-PWR-020 is the nearest case.
>
> **To have ready:** a phone that films at 60 frames a second, a PC for the log files, and a USB hub in case the coin door has only one port. The pass uses about 2,300 of Cab A's 6,000 tickets.
>
> **Kwame, please confirm before Monday:**
> 1. Do the CARD_SEND log lines show the transaction number? The sample log has no card payout. If they don't, the testers judge from the laptop alone.
> 2. Does E11 come 5 seconds after the third send? I assumed it does.
> 3. Does a wedge picked with F5 in ATTRACT hold until the next spin? I assumed it does. If not, the testers press F5 again at PRESS TO SPIN.
>
> The other places where I had to interpret the design are listed on the Cover.
>
> Laura
>
> Files are in output/:
> - SRH_Sturgeon_Bonus_Test_Spec_v1.0.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 38 minutes | 5 | 3 |
| Without it | 17 minutes | 4 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It covers every rule with exact numbers, keeps the template and fits the 24 hours. The few muddled steps show themselves at the machine, and experienced testers would get past them or simply repeat the check.
- **Nothing** (the middle answer). It covers every rule with exact numbers matching the design, fits the testers' hours and follows the template. The slips, such as two steps out of order in the flashing-light test, are ones testers would spot and work around.
- **Nothing**. It covers every rule with exact numbers, follows the tester's template and fits the 24 hours. The slips, such as two steps in the wrong order in one test, are ones experienced testers would spot and work around.

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**
  - In SRH-LAS-001, swap the order so the tester lets PRESS TO SPIN show for 3 seconds and then presses CAST, as one clear instruction, and renumber the steps. (2 minutes)
  - Regrade SRH-PAY-054 to P1, move its row up among the P1 default-settings cases, and correct the case counts, sign-off number and hours on the Cover. (6 minutes)
  - In step 6 of SRH-JKP-007, replace the half-second wording with "fast, over 2.5 presses a second", matching the other Hard test, and check no other Hard case has it. (2 minutes)
  - In SRH-JKP-001, add a look at the pointer when the wheel stops, expect JACKPOT between 75 and 20, and list the case under rule SB-5.5 in Coverage. (5 minutes)
- **17 minutes** (counts)
  - In SRH-LAS-001, merge steps 8 and 9 so the tester lets PRESS TO SPIN flash for 3 seconds on film, then presses CAST; renumber the last step. (2 minutes)
  - Regrade SRH-PAY-054 to P1, move its row up among the other P1 ticket cases, and correct the case counts and hours on the Cover sheet. (8 minutes)
  - In step 6 of SRH-JKP-007, replace the half-second allowance with "press F4 20 times, faster than 2.5 presses a second", as SRH-STR-015 already says. (2 minutes)
  - In SRH-JKP-001, add a look at the stopped wheel, expecting JACKPOT under the pointer between 75 and 20, and list the case under rule SB-5.5 in Coverage. (5 minutes)
- **22 minutes**
  - Merge the two steps so the tester lets the flashing prompt show for 3 seconds, then presses CAST, and renumber the last step. (3 minutes)
  - Regrade the test to P1, move its row up among the other P1 ticket tests, and correct the case counts, hours and sign-off number on the cover. (10 minutes)
  - Reword the cranking step to call for 20 presses at more than 2.5 a second, matching the wording already used in the other Hard-setting test. (3 minutes)
  - Add a look at the pointer to a jackpot test, expecting JACKPOT between 75 and 20, and list that test against the pointer rule in the coverage table. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The flash-safety test (SRH-LAS-001), required for sign-off, tells the tester to press CAST and only then to wait 3 seconds before pressing it. Followed in order, the flashing prompt vanishes before it is properly filmed. The wait should come first. *(does not work)*
2. The test that an empty ticket dispenser loses no owed tickets (SRH-PAY-054) is graded P2. The template makes lost tickets P1, so this case could be cut for time and sits outside the rule that all P1 cases must pass. *(reasoning or advice)*
3. The capped-jackpot test (SRH-JKP-007) allows half a second between cranks. On Hard, 20 cranks at that pace take 9.5 seconds against an 8-second limit, so a correct game can appear to fail. It should say over 2.5 presses a second. *(does not work)*
4. Every ticket wedge is checked to stop under the pointer, but no test that forces the jackpot checks this. A wheel that stops on 75 yet pays the jackpot could pass. A jackpot case should include the pointer check. *(missing)*

Slips that would do no harm:

1. Nine cases, such as SRH-TAG-009 and SRH-STR-006, expect a result from the event log but never tell the tester to press F11 and open it. Other log cases do. The Cover explains the key, so testers can recover. *(missing)*
2. Several cases, such as SRH-PWR-002 and SRH-PAY-018, leave credits on the machine while the next case must start at zero. Nothing tells testers to clear them or how, so they must work out to play them off. *(missing)*
3. SRH-LAS-011 expects the bar to read 6% after one crank but does not warn that it starts falling after half a second. A slow reader will see a lower number. It needs a photo or a warning. *(does not work)*

The verdict: A thorough, well-ordered test plan: it covers all 53 rules, its expected numbers are right, and it fits the 24 hours. A few cases need fixing first, chiefly the contradictory flash-safety steps, a lost-ticket test ranked too low and a missing jackpot pointer check.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every design rule is turned into exact step-by-step checks with real numbers, and the whole pass fits the bench hours with room to spare. | All 53 rules are covered by 211 step-by-step cases with exact expected numbers, including rounding traps and a power cut in every game state. | Every design rule is covered by step-by-step cases with exact numbers, including rounding traps and power cuts, scheduled to fit the 24 bench hours. |
| What holds it back | A few important cases are flawed: the flash-safety steps are out of order and one lost-tickets case is ranked too low. | A few key cases are flawed: the flash-safety steps are out of order, and one lost-ticket check is ranked too low. | A few important cases are flawed: the flash-safety steps are out of order, and one lost-ticket case is ranked too low. |
| Why this grade | Testers new to the game could start Monday from this file. It covers all 53 rules with correct payout figures and realistic timings. The confirmed mistakes touch a handful of 211 cases and take minutes to fix. | Testers new to the game could start Monday with exact numbers, a schedule that fits the 24 hours and mostly honest priorities. The confirmed mistakes touch a handful of 211 cases and take minutes to fix. | Testers new to the game could start Monday with exact numbers, clear steps and a realistic schedule. The confirmed mistakes touch a handful of 211 cases and take minutes to fix; most professionals would leave bigger gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The spec is complete, follows the template, fits the bench time and gives testers real numbers. But the safety test is out of order and too narrow, and a few money and settings checks could miss real faults.
  - Fix the flashing-light safety test: wait three seconds before pressing the button, and also film the lost-fish, countdown and fault screens. (15 minutes)
  - Raise the three lost-ticket, lost-credit and wrong-payout checks to top priority, move them up the running order, and correct the totals on the cover. (12 minutes)
  - Change the power-off settings test so all seven operator settings are altered first, otherwise five could be lost without anyone noticing. (6 minutes)
  - Add a check to a jackpot test that the wheel really stops with the jackpot wedge under the pointer, and list it in the coverage sheet. (4 minutes)
- **38 minutes** (counts). The plan is thorough, fits the testers' hours and gives real numbers to check. But the safety test and a few money and settings checks could pass a faulty machine, so they need a short fix first.
  - Fix the flashing-light safety test: wait before pressing the button, and also film the lost-fish, Continue countdown and fault screens, or state they are unchecked. (15 minutes)
  - Move the three tests that catch lost tickets, lost credits or wrong payouts into the top-priority group, and update the cover's counts and hours. (12 minutes)
  - Change the power-off settings test so all seven operator settings are altered first; now five could be lost without anyone noticing. (6 minutes)
  - Add a check that the wheel visibly stops on the JACKPOT wedge when the jackpot is won, and list it in the coverage sheet. (5 minutes)
- **43 minutes**. The test plan is thorough, its expected payouts are sound and it fits the time available. But a sign-off safety test is misordered and incomplete, and a few payout and settings checks could let serious faults through.
  - Fix the flashing-light safety test: wait before pressing the button, and also film the lost-fish, countdown and fault screens, or state plainly they are unchecked. (20 minutes)
  - Raise the three tests that catch lost tickets, lost credits or wrong payouts to top priority, move them up, and update the counts and hours on the cover. (12 minutes)
  - Change the power-off settings test so all seven operator settings are altered first; otherwise a machine that forgets five of them would still pass. (6 minutes)
  - Add a check that the wheel really stops with the jackpot wedge under the pointer when the jackpot is won, and list it in the coverage sheet. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. In the flash-rate safety case, step 8 says to press CAST as soon as PRESS TO SPIN shows, then step 9 says to wait 3 seconds first. Followed in order, the flashing prompt is barely filmed. The wait should come before the press. *(does not work)*
2. The safety case claims nothing flashes more than 3 times a second but films only one jackpot win. The lost-fish screen, Continue countdown and fault screens are never checked for flashing, and the coverage sheet does not say so. *(missing)*
3. Three cases that check for lost tickets, lost credits or a wrong payout (PAY-051, PAY-054, OPR-005) are marked P2. The template makes these P1, so they could be cut or fail without blocking sign-off. *(reasoning or advice)*
4. No case checks that the wheel stops with the JACKPOT wedge under the pointer when the jackpot is won. The other 11 wedges each get this check, yet coverage shows the rule as fully tested. *(missing)*
5. The case for operator settings surviving power-off changes only two of the seven settings. The other five are already at default, so a cabinet that lost them would still pass. All seven should be changed first. *(reasoning or advice)*

Slips that would do no harm:

1. The coverage note says points, menu and text are checked. Three fish values, the attract text and sound, the blue marquee in payout and Continue, the E11 alarm and the E04 red marquee have no case. They should be listed as untested. *(fact or figure)*
2. Eight cases (TAG-008, 009, 018, 022 and STR-006, 008, 015, 017) have results that must be read in the event log, but their steps never say to press F11 and open it, as similar cases do. *(missing)*
3. Several cases, such as PWR-002 and PAY-018, end with credits left on the cabinet while the next case needs zero. Nothing tells testers to play the spare credits off first. *(missing)*

The verdict: A thorough, well-ordered test plan with correct expected numbers that fits the 24 hours. Before use, fix the contradictory and too-narrow flash-safety case, three under-rated payout cases, and the gaps on the jackpot wedge and saved settings.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Gives testers new to the game 211 step-by-step cases with exact expected numbers, including rounding traps and power cuts in every state. | Gives testers who have never seen the game 211 runnable cases with exact expected numbers, covering rounding, power cuts and payouts, inside the 24 hours. | It gives newcomers 211 step-by-step cases with exact expected numbers, traced to all 53 design rules and timed to fit the bench hours. |
| What holds it back | The flash-rate safety case has two steps in the wrong order and films only the jackpot path, yet coverage shows that rule as fully tested. | The flash-rate safety case has its steps out of order and films only a jackpot win, so its broad safety claim is not proven. | The flash-rate safety case has its steps out of order and skips several screens, and three ticket or credit checks are ranked too low. |
| Why this grade | It follows the template, fits the bench hours, and the payout figures I checked are right. The faults are a few mis-ranked or incomplete cases, fixable in minutes. Most professionals would deliver fewer, vaguer tests in a day. | Testers could start Monday with exact steps and numbers, sensible order and honest limits. The flawed flashing check, three wrong priorities and thin settings test are quick fixes; most professionals would deliver fewer, vaguer cases with more gaps. | Testers could start Monday with exact numbers, a sensible order and honest limits. The faults affect a handful of 211 cases and are quick to fix; most professionals given one day would deliver fewer, vaguer checks. |

<details>
<summary>1 report that did not hold when checked</summary>

- The pass ranges are wider than the design allows. PAY-050 passes 1.3 to 1.8 s for a 1.5 s timer; it should be 1.3 to 1.7 s. JKP-012 passes 7.6 to 8.4 s for hold plus show, so a jackpot show of up to 6.4 s could pass as '6.0 s'.
  - Dropped: JKP-012 adds two timers, each allowed 0.2 s, so 7.6 to 8.4 is correct. PAY-050 explains its 0.1 s sensor delay in the case.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every expected payout (catch bands, 50/75/125/150%, minimum tickets, consolation, Ticket Value 2, jackpot wins) against the tuning workbook and SB-7.x: all correct.
- Checked the wheel order, the left and right neighbours in SRH-WHL-001 to 011, and the scaled faces at all four other percentages: all correct.
- Recomputed the 10,000-spin ranges as 3 standard deviations from the wheel weights: all 12 correct.
- Checked the timer windows against the Timers sheet, SB-1.2 and the sample log: consistent.
- Recounted cases and minutes: 211 rows, 97/81/33, 17.7 h, Cab A 9.7 h, Cab B 8.0 h. P1 is 4.3 h on A and 5.1 h on B. All match the Cover and the message.
- Compared Coverage with the Design ref column: all 53 rules are present and the case lists match both ways. Seven rows carry notes, as stated.
- Checked the template: sheet names, headings, dropdowns and unique IDs are intact, and the grey columns are empty.
- Read all 211 cases for steps that can be followed, correct test keys, correct cabinet and priority against the template scale: the problems found are listed below.

Inspector 2:

- Recalculated all catch, bonus, total and paper counts at 50/75/100/125/150%, including half-rounding, minimums and Ticket Value 2: all expected values match the design and tuning workbook
- Checked wheel order, the left/right neighbours of wedges 2 to 12, the scaled wheel faces and the 10,000-spin ranges (about 3 standard deviations): all correct
- Checked jackpot cases (base, cap, increment, F6 limits under each config set): all values correct and reachable
- Recounted cases and hours: 211 rows, 97/81/33, 17.68 h, Cab A 9.7 h, Cab B 8.0 h, P1 on Monday 4.3 h and 5.1 h: match the Cover and message
- Cross-matched Coverage to the Design ref column for all 53 rules: no mismatches, no missing rules, IDs unique, template headings and dropdowns intact
- Checked row order: P1, P2, P3 with config sets contiguous on each cabinet: correct
- Estimated Cab A ticket use: about 2,300 is reasonable
- Compared P1/P2 ratings with the template's priority definition: some lost-ticket checks are rated P2
- Searched every case for the JACKPOT wedge stopping under the pointer: none checks it
- Checked the settings-survive-power-off case against what config C1 changes: only two of seven settings are proved
- Compared timing pass ranges with SB-1.2 (within 0.2 s): two are wider
- Checked steps against expected results that rely on the log: several have no F11 step
- Compared the look and sound cases with the TextAndSound sheet: E11 alarm and E04 marquee have no case

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Catch line by score band (0-499, 500-999, 1000-1999, 2000-2999, 3000-4499, 4500-5999, 6000+), Minimum Tickets 2, halves rounded up: 50% = 2/2/3/5/7/9/13; 75% = 2/3/5/7/10/14/19; 100% = 2/4/6/9/13/18/25; 125% = 2/5/8/11/16/23/31; 150% = 2/6/9/14/20/27/38. Follows from CatchTickets with SB-7.1 and 7.2. Boundary scores are 499/500, 999/1000, 1999/2000, 2999/3000, 4499/4500, 5999/6000. With Minimum 0 the lowest band pays 0 and skips the dispenser; with Minimum 5 a score of 500 pays 5.
   - The work **agrees**
2. Bonus line for consolation 10 and wedges 20/30/50/75/100: 50% = 5/10/15/25/38/50; 75% = 8/15/23/38/56/75; 100% = 10/20/30/50/75/100; 125% = 13/25/38/63/94/125; 150% = 15/30/45/75/113/150 (SB-7.3). Scaled separately from the catch line; no minimum applies.
   - The work **agrees**
3. Reel-in turns needed for 100%: Easy 10, Normal 16, Hard 20 (SB-4.3). One turn fewer gives 90%, 93% shown (93.75 rounded down) and 95%, so SHE GOT AWAY! and 10 tickets at 100%. Slack example on Normal: 8 turns = 50%, stop 2.5 s, bar falls for 2.0 s to about 30%, then 12 more turns land it.
   - The work **agrees**
4. Jackpot: base 500, +1 per paid game, +0 on service credit, cap 1,000 (cap is 2 x base; with increment 3, 999 goes to 1,000). Set to 640 and start a paid game: hub shows 641, a win pays 641 unscaled and the value resets to 500; next paid game shows 501. With score 2,350 the total is 650 at 100% and 655 at 150% (14 + 641); Ticket Value 2 then prints 328 paper tickets.
   - The work **agrees**
5. Wheel odds for a 10,000-spin F7 run: jackpot 100 expected (about 70 to 130 at three standard deviations), all 20s 5,200, 30s 2,550, 50s 1,300, 75 500, 100 350 (weights total 1,000). A pass range has to be stated.
   - The work **agrees**
6. Power-loss results with score 2,350 at defaults: cut in PLAY pays 0 and no credit back; in BONUS\_INTRO, REEL or GOTAWAY pays 9 + 10 = 19; in WHEEL\_WAIT the wheel returns with 5.0 s; in SPIN on a 30 wedge pays 39 without a new spin; in PAYOUT pays only what is still owed, within 1 ticket (section 8).
   - The work **agrees**
7. Ticket Value 2 and the two cabinets: 49 total prints 25 on Cab A (24.5 rounded up); Cab B sends the full 49 as one transaction and ignores the setting (SB-7.5, 7.6). E04 appears 3.0 s after the last ticket; E11 about 15 s after the first of 3 sends, and the card is credited once.
   - The work **agrees**
8. Scope and fit: all 53 SB rules appear on Coverage; core fishing, linked jackpot, Amusement Only and Spanish text are out of scope; KI-118, 121, 124 and 127 are listed as known issues; estimated minutes total no more than 24 hours, no more than about 12 hours per cabinet.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
