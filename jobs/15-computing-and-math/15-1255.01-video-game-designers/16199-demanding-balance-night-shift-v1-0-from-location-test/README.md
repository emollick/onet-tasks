# Balance Night Shift v1.0 from location-test data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › demanding assignment for O\*NET task 16199

> **O\*NET task:** Balance and adjust gameplay experiences to ensure the critical and commercial success of the product.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use four weeks of arcade location-test logs to set the tuning values for the next build, and explain the choices and expected results in a memo. |
|:---|:---|
| Employer (invented) | Iron Avenue Amusement Works, Inc., Salina, KS |
| To hand over | Tuning workbook v1.0 (.xlsx), balance memo of up to four pages (Word or PDF), and workings (workbook or script with output) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 27) |
| Left for a person after the AI | **60 minutes**, so 96.2% of a person's time is saved (three judges: 38 minutes, 60 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **8**, and 4 harmless slips |
| The AI worked for | 1 hour 31 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kimberly Martinez  
> **To:** Susan Hamilton  
> **Cc:** Matthew Simmons, Adaeze Jackson  
> **Date:** Monday, July 6, 2026, 8:12 AM  
> **Subject:** Night Shift v1.0 balance pass
>
> Good morning Susan,
>
> I hope you had a proper Fourth and stayed clear of the fireworks tent. Thank you for everything you did in June. I stood by the cabinet at Flatland on the last Saturday and watched a line of people wait to play something we made in a shed on Iron Avenue, and I have been smiling about it since.
>
> Now I need your head for a couple of days. The four weeks of location test are in, and v1.0 goes on the same three cabinets on the 13th. Please work out what the game needs, and set the numbers for that build. It is the build Midcontinent Coin sees, so I want it to be our best shot at a game people come back to and an operator is glad he bought.
>
> By Thursday noon, please send me:
>
> 1. **night_shift_tuning_v1.0.xlsx**. Same sheets and layout as v0.92 so Adaeze can load it, with the changed cells highlighted and the ChangeLog filled in.
> 2. **A balance memo to me**, Word or PDF, four pages at most. Tell me what June says about how the game is playing, what you are changing and why, and where you expect each of our targets to land. If they can't all be met, tell me which you would let go and why. I also want a short answer to each of Robert's three points that he can pass on to the operators, and how we will judge the second test when it ends on the 26th.
> 3. **Your workings**, as a workbook or a script with its output, so Matthew can follow how you got from the logs to your numbers.
>
> Everything is in the folder: the tuning workbook, Matthew's combat rules, the play logs and field notes, the site log, our targets, Robert's email and Adaeze's note on what can still move.
>
> Robert will read the memo too, so please write it for someone who sells cabinets and doesn't build them. I would sooner have your honest view than a tidy one.
>
> Thank you, Susan. I'm so glad it's you doing this.
>
> Kimberly
>
> Kimberly Martinez  
> Iron Avenue Amusement Works, Inc.  
> Salina, Kansas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [combat\_rules\_r7.docx](inputs/combat_rules_r7.docx) · Word document, 38 KB
- [location\_test\_credits.csv](inputs/location_test_credits.csv) · CSV table, 584 KB
- [location\_test\_observations.docx](inputs/location_test_observations.docx) · Word document, 38 KB
- [location\_test\_site\_log.xlsx](inputs/location_test_site_log.xlsx) · Excel workbook, 11 KB
- [location\_test\_waves.csv](inputs/location_test_waves.csv) · CSV table, 918 KB
- [night\_shift\_tuning\_v0.92.xlsx](inputs/night_shift_tuning_v0.92.xlsx) · Excel workbook, 11 KB
- [operator\_feedback\_thread.eml](inputs/operator_feedback_thread.eml) · email, 2 KB
- [play\_log\_fields.txt](inputs/play_log_fields.txt) · text, 1 KB
- [product\_targets\_rev3.pdf](inputs/product_targets_rev3.pdf) · PDF, 3 KB
- [v1.0\_build\_lock.eml](inputs/v1.0_build_lock.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [night\_shift\_tuning\_v1.0.xlsx](output/night_shift_tuning_v1.0.xlsx) · Excel workbook, 12 KB
- [night\_shift\_v1.0\_balance\_memo.docx](output/night_shift_v1.0_balance_memo.docx) · Word document, 133 KB
- [night\_shift\_v1.0\_workings.xlsx](output/night_shift_v1.0_workings.xlsx) · Excel workbook, 34 KB
- [workings\_code/build\_book.py](output/workings_code/build_book.py) · Python code, 5 KB
- [workings\_code/model.py](output/workings_code/model.py) · Python code, 14 KB
- [workings\_code/run\_output.txt](output/workings_code/run_output.txt) · text, 43 KB
- [workings\_code/run\_workings.py](output/workings_code/run_workings.py) · Python code, 37 KB
- [workings\_code/wave\_sim.c](output/workings_code/wave_sim.c) · C file, 7 KB

night\_shift\_v1.0\_balance\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="night_shift_v1.0_balance_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="night_shift_v1.0_balance_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kimberly,
>
> The v1.0 tuning workbook, the balance memo (three pages) and the workings are ready.
>
> **What June says:** the game earns, and Flatland is growing on people coming back. But it is over too fast for newcomers and runs too long for experts. A typical first credit lasts 81 seconds against our target of 120, and 30% end inside a minute.
>
> **What changes:** six cells, which is Adaeze's limit.
> - **For newcomers:** bugs are no longer tougher with two players. The heart crate comes on the second wave of each stage and holds five hearts.
> - **To keep experts in check:** the Barn Broom hits softer, the Husk Beetle is slightly tougher, and wave 3-1 becomes a swarm.
> - **Left alone:** the Spike Rifle and factory setting 3.
>
> **Where the targets land:** I expect to meet five of the six, though the first-credit target has little room to spare. The four-minute limit on regulars is about 60% at best, and it is the one I would let go. These are forecasts from replaying June's crowd through the new numbers; nobody has played v1.0 yet.
>
> **What I need from you:**
> 1. Do you agree the four-minute limit gives way first? The rules for judging July assume it does.
> 2. Will you ask Bradley to go back to setting 3 before he opens on Tuesday the 14th? His cabinet has been on 5 since June 17, and on 5 its results can't be read against our targets.
> 3. Can Matthew and Adaeze play wave 3-1 with two players before the build is locked? It will be tighter than any wave in the game today. They should also check that the five-heart crate displays properly. If 3-1 causes trouble, put that cell back to 100. The four-minute target would then miss, at about 300 seconds, and the other targets should hold.
>
> **Before Robert calls Bradley:** "same guys hold it" is true, but they are paying for it. Of 52 sittings there longer than five minutes, 51 were two or more credits back to back.
>
> Matthew can start with the "Read me" sheet in the workings. The scripts and their printed output are in the folder beside it.
>
> Files are in output/:
> - night_shift_tuning_v1.0.xlsx
> - night_shift_v1.0_balance_memo.docx
> - night_shift_v1.0_workings.xlsx
> - workings_code/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The game settings are sound, within the six-change limit and ready to load. But the memo gives one operator a false assurance, misstates a reason to Robert, and leaves a gap in the test rules.
  - Rewrite the answer for the cinema operator: it says nobody reached eight minutes even with continues, but four people held the cabinet about 9 to 12 minutes by paying again. (10 minutes)
  - Fix the second-test rule for who counts as new: also pull the play logs from June 29 to July 12, so earlier players are not counted as newcomers. (8 minutes)
  - Correct the reason given to Robert for not weakening the Spike Rifle, which describes June's build, not the new one, and add that beginners do noticeably worse with that gun. (12 minutes)
  - Tell Kimberly plainly that the new wave 3-1 cuts regulars getting past it from about 38% to 10%, since she is asked to agree to that trade-off. (8 minutes)
- **60 minutes** (counts). The game settings are within the rules, well tested and ready to load. But the memo gives Robert a false assurance for an operator, has a gap in the July test rule, and leaves out facts Kimberly needs to decide.
  - Correct the line for the cinema owner: four customers held the cabinet about 9 to 12 minutes by paying again, so "nobody reached eight minutes" is false. (15 minutes)
  - Change the July rule for who counts as a newcomer, so cards first used between June 29 and July 12 are also checked and excluded. (10 minutes)
  - Rewrite the reason for refusing Robert's Spike Rifle cut, because the hit counts given describe June's game and not the new version. (10 minutes)
  - Tell Kimberly that first-timers should last about 21% less on the Spike Rifle, and note that June's gun figures come from logs but the forecasts from a model. (15 minutes)
  - State plainly that the chosen wave 3-1 already cuts regulars getting past it to about 10%, against 8% for the harsher version, so Kimberly can choose fairly. (10 minutes)
- **1 hour 30 minutes**. The game numbers follow every production limit and can be loaded. But the memo gives Robert a false assurance for the cinema operator, its newcomer rule would flatter July's key result, and several explanations need correcting.
  - Rewrite the message to the cinema operator: the log shows four people held his cabinet 8.7 to 11.8 minutes by paying again, so "nobody reached eight minutes" is false. (10 minutes)
  - Change the second-test rule so anyone who played between June 29 and July 12 is not counted as a newcomer, and arrange to pull those logs. (10 minutes)
  - Correct the Spike Rifle answer to Robert: the stated effects of cutting its damage apply to June's build, not the new one. (10 minutes)
  - Say in the gun target that first-timers should last about 21% less on the Spike Rifle, and note that June and forecast figures were measured differently. (15 minutes)
  - Tell Kimberly that the chosen wave 3-1 already cuts regulars getting past it from about 38% to 10%, against 8% for the harsher version rejected. (10 minutes)
  - Add to the workings how the model settings were fitted and the combinations searched, and tone down the claim that June checks were fully held back. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The second-test rule counts a July card as new if it is not in June's log. That log stops June 28 and the test starts July 13, so people who first played in between would pass as newcomers and flatter the key target. *(reasoning or advice)*
2. Robert is told to assure the cinema operator that nobody there reached eight minutes, even with continues. The log shows four people holding the cabinet for 8.7 to 11.8 minutes by paying again, which is exactly his complaint. *(fact or figure)*
3. The memo says cutting the Spike Rifle to 12 damage changes nothing for solo players and doubles shots on the basic bug in pairs. That holds only for June's build. On the new build solo players need an extra Husk Beetle shot and pairs see no change. *(reasoning or advice)*
4. The memo rates the gun-balance target as likely and mentions only that regulars last 12% longer on the Spike Rifle. Its own workings show first-timers lasting about 21% less on it than on the default gun, double the allowed gap. *(missing)*
5. In the targets table, June's gun and pair figures come from the logs but the new build's come from a model, with no note. The Spike Rifle seems to slip from +1% to -7%; on one method it goes from -9% to -7%. *(fact or figure)*
6. The memo rejects a harsher wave 3-1 because fewer regulars would see the last stages. It does not say its own choice already cuts regulars getting past that wave from about 38% to 10%, against about 8% for the harsher one. *(missing)*
7. The workings say model settings were fitted and several thousand combinations searched, and the script claims to run every step. Neither the fitting nor the search is included; the values are typed in, so Matthew cannot trace how they were reached. *(missing)*
8. The memo says players thinking the gun is broken on the Husk Beetle can't be fixed without new code. The beetle's armor was free to change and sets how many shots clang. The new build raises solo default-gun hits from 9 to 11. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the model was checked against two held-back parts of June. Some settings were fitted on data including week 1, player aim was refitted on each check group, and regulars' long games on setting 5 missed by 30 seconds. *(reasoning or advice)*
2. The memo says pairs still get an easier Husk Beetle than in June. With the Barn Broom, the crowd favorite, pairs now need three shots instead of two. *(fact or figure)*
3. The memo implies the May change caused the basic bug's third hit in two-player games. At the earlier setting it already took three hits. The chosen fix is still right. *(fact or figure)*
4. The scripts' list of required software leaves out statsmodels, so a fresh run stops partway until it is installed. *(does not work)*

The verdict: A strong, usable package: the tuning file is correct, stays within six changes, and the June analysis and forecasts hold up. But some lines meant for operators are wrong, the July newcomer rule has a gap, and drawbacks for Spike beginners and regulars go unstated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Six permitted number changes, each tied to June's logs and tested in a replay model, with honest odds for every target. | Six permitted cell changes, tested by replaying June's players under the real rules, fix short first games while restraining experts, with honest odds for each target. | It turns messy June logs into six permitted number changes, with a tested forecast, honest odds and a clear choice of which target to drop. |
| What holds it back | Some statements go beyond the evidence, notably the assurance to the cinema operator that nobody reached eight minutes, when four people did by paying again. | It gives Robert a false assurance for the cinema operator, whose log shows people holding the cabinet past eight minutes by paying again. | Some lines Robert would repeat are wrong, notably telling the cinema nobody reached eight minutes when four people did by paying again. |
| Why this grade | The build file is ready to load and within every limit, and the memo is short, frank and decisive. The cinema assurance and Spike Rifle claims need correcting, but few designers would test their numbers this thoroughly in days. | The build file is ready to load, within every limit, and backed by far deeper testing than most designers would do. The memo is plain and candid. One operator answer and some gun claims need correcting before passing on. | The build file is loadable and within every limit, and the memo is plain, candid and decisive. A false assurance to the cinema, a wrong Spike Rifle claim and undisclosed costs to regulars need correcting before it circulates. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every cell of the v1.0 tuning workbook with v0.92: exactly six values changed, all allowed by the build lock, all highlighted, and six matching ChangeLog rows. Passed.
- Re-ran run\_workings.py on inputs/ (about 5.7 minutes): the printed output matches run\_output.txt exactly.
- Recalculated takings, meter totals, the house card and the count of credits over five minutes (143 in total, 89 on the Broom). All correct.
- Checked June target readings: T1 81 s, T2 30%, T3 101.5 s, T4 380 s, and 37% of regulars' credits over 240 s. All correct.
- Recalculated hits to kill under combat rules r7 for v0.92, v1.0, and v1.0 with Spike damage at 12. The table is right, but two memo statements drawn from it are wrong for v1.0.
- Applied the memo's own 'sitting' definition (same card, next credit within 60 s) to all three sites. The Tilted Token figures hold (52 and 51). The statement for Jacob does not.
- Replayed v1.0 with Spike damage at 12 in the submitted model: the Spike's T5 ratio falls from 0.93 to 0.83.
- Tested the 'new card' rule for July by leaving a two-week gap in the June log: 22% of cards it calls new had already played.
- Viewed the memo pages: three pages, within the four-page limit, readable, nothing overlapping.

Inspector 2:

- Reran run\_workings.py on inputs/: finished in 5 min 34 s and the printed output matches run\_output.txt exactly
- Recomputed T1 to T4 for June from the logs independently: 81.0 s, 30.1%, 101.5 s and 379.8 s, all as stated; the T4 share over 240 s is 36.7%, as stated
- Compared the v0.92 and v1.0 tuning workbooks cell by cell: exactly six value cells changed, all highlighted, none on Adaeze's locked list, six ChangeLog rows with correct old and new values
- Checked takings, neighbour averages, the meter-to-log gap, house card (50 credits, 48 on the Spike), 89 of 143 long credits on the Broom, TT 9 of 1,038 and 51 of 52 sittings: all agree
- Recomputed hits to kill from combat rules r7 for v0.92, v1.0 and v1.0 with the Spike at 12: the memo's reasons for rejecting Spike damage 12 fail on v1.0
- Applied the memo's own 'sitting' method (same card, under a minute between goes) to the cinema: four sittings ran over 8 minutes, the longest 11.8
- Replayed v1.0 through the submitted model: T1 123 s, T2 5.4%, T3 107.6 s, T4 224 s, all as stated; also split the weapon results by experience and counted how far regulars get
- Counted the June continues to see which rows the 'fitted to 1,482' figure must include
- Checked the Flatland peak window (79% busy, 306.5 credits a week, \$128), calendar dates, memo length (3 pages) and page images: no errors found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK A WORKBOOK. Compare each sheet with v0.92 and list the changed value cells; there may be six at most. Hits to kill = bug HP divided by damage per shot, rounded up. Damage per shot = pellets x (damage - armor), never less than 1 per pellet. Two-player HP = hp x scalar, rounded down.
   - The work **agrees**
2. HITS TO KILL IN v0.92 (solo / two-player), in the order Weevil, Moth, Husk Beetle, Borer. Rivet Gun 2/3, 2/2, 9/14, 4/6. Barn Broom 1/1, 1/1, 1/2, 1/1. Spike Rifle 1/1, 1/1, 2/3, 2/2. Arc Welder 3/4, 2/3, 18/27, 6/8. The Broom at damage 8 gives exactly the same row as at 7. At damage 6 only the solo Husk Beetle changes (1 to 2). Spike at 12 changes nothing on ordinary solo bugs; in two-player Weevil goes 1 to 2 and Borer 2 to 3, and the Queen takes 24 hits instead of 18 solo. Scalar 1.25 or 1.3 with Weevil HP 10 still leaves the Rivet Gun at 3 hits.
   - The work **agrees**
3. JUNE FACTS (v0.92, no house card, no Tilted Token after June 16; 4,329 credits, 3,187 starting at wave 1-1). T1 81 s on 1,333 first credits. T2 30%. T3 101.5 s. T4 380 s on 409 credits. If v0.91 is kept in, T3 is about 96 s and the others hardly move. If nothing is excluded: T1 79, T2 31%, T3 98, T4 366.<br>Average credit by gun. Raw, as on Robert's dashboard: Rivet 103, Broom 146, Spike 160, Welder 110. First credits: 78, 104, 79, 98. Second to ninth: 131, 178, 138, 130. Tenth or later: 187, 305, 232, 158. Same card on different guns, against the Rivet Gun: Broom +66 s, Spike -13 s, Welder -5 s. Among regulars alone the Spike still looks about 24% longer, because the better regulars pick it; a worker who notes that and then compares the same card is doing well. The Welder may look high for first-timers and low for regulars; overall it is close to level.<br>T6, two-player divided by solo: Rivet 0.87 new, 0.78 second to ninth, 0.79 regulars; the other guns are about 0.9 or better apart from small samples.<br>Return on a later day by length of first credit: under 60 s 8%, 60-90 s 19%, 90-120 s 26%, 120-180 s 36%. A seven-day window gives 8%, 16%, 21%, 34%. Better players also last longer, so this is a link, not proof.<br>Flatland, Friday and Saturday 5 to 9 pm: cabinet in use about 80% of the time (72% to 87% by the hour), about 300 paid credits a week, 30% of Flatland's credits and 20% of all credits. Over half of those credits are first-time players. Other open hours: about 31% in use. Parties who walked away (26 to 39 counted in two hours) show the peak demand is real.<br>Tilted Token, v0.92, first credits, setting 3 against 5: average 91 and 69 s, median 87 and 65 s, under 60 s 25% and 44%. Regulars 185 s (11 credits) and 175 s (66 credits). Paid credits per open day 44 and 47.
   - The work **agrees**
4. REFERENCE SET (six cells): sharpshooter\_max\_per\_stage 5 to 1; coop\_enemy\_hp\_scalar 1.5 to 1.0; Weevil hp 10 to 5; Husk Beetle hp 18 to 24; heart\_crate\_wave 5 to 2; wave 1-2 spacing 126 to 151. It is one good answer, not the only one.
   - The work **differs, and the work is right**: A different valid six-cell set, within the lock; its own replay meets targets at least as well.
5. PACKAGE TABLE, from a model that reproduces June (T5 is each gun against the Rivet Gun; T6 is the Rivet Gun only).<br>v0.92 unchanged: T1 83, T2 29%, T3 100, T4 382, T5 Broom 1.45 Spike 0.99 Welder 1.04, T6 0.82.<br>A. Reference set: T1 125, T2 5%, T3 107, T4 244, T5 Broom 1.01 Spike 0.86 Welder 0.92, T6 1.03. Spike is just outside T5 and T4 is on the line.<br>B. Set A with Spike interval 30 in place of the spacing change: T1 125, T2 5%, T3 108, T4 275, T5 Broom 1.02 Spike 1.01 Welder 0.93, T6 1.01. Meets everything except T4. Fully acceptable.<br>C. Cap 1, scalar 1.0, crate wave 2, Husk 24, Weevil left at 10: T1 105, T2 11%, T3 96, T4 249, T5 Broom 1.17 Spike 0.98 Welder 1.00, T6 1.06.<br>D. Cap 1, scalar 1.25, Weevil 8, crate wave 2, Husk 24, Spike interval 30: T1 107, T2 10%, T3 99, T4 287, T5 Broom 1.17 Spike 1.13 Welder 1.04, T6 1.00.<br>E. Cap 1, scalar 1.0, crate wave 2 only: T1 105, T2 11%, T3 107, T4 307, T5 Broom 1.12 Spike 0.84 Welder 0.96, T6 1.04.<br>F. Set A without the Husk change: T1 129, T2 5%, T3 120, T4 310. Set A without the cap: T4 301, Broom 1.16.<br>Single changes: scalar 1.0 gives T1 105, T4 347. Scalar 1.25 alone gives T1 85. Weevil 8 alone gives T1 85. Weevil 5 alone gives T1 110, T4 370, T6 0.76. Cap 1 alone gives T1 80, T4 301, Broom 1.21. Broom damage 6 gives T4 342, Broom 1.25.<br>Robert's ideas: Spike damage 12 gives T1 73, Spike 0.73, T4 355. Factory setting 4 gives T1 67, T2 39%, T3 87, T4 326. Both together give T1 67, T2 41%, T3 85, T4 322.<br>For a package not listed, use the closest one and the single changes to judge direction and size. T1 moves in steps because waves have fixed lengths, so a forecast of 105 to 125 s for a set like A or B is reasonable. T4 is the least certain figure.
   - The work **agrees**
6. WHICH TARGET TO LET GO. T4, or the Spike's share of T5. T1 and T2 decide whether families return, and family centers are 62% of expected orders. Conceding T4 while bringing it down from 380 s to about 245-290 s is still a large gain for Bradley and Jacob, and the cap on hearts is the honest answer to Jacob's request (no time limit exists in the workbook, and no code can change). Saying T1 improves to about 105 s but misses 120 s, as in sets C and D, is acceptable in c9 if new players clearly come first.
   - The work **agrees**
7. ROBERT'S THREE POINTS. 1. Leave the Spike alone; good players choose it, and the gun that runs long is the Broom, now held back by the cap. 2. Do not aim for 75 s; the gain exists for about eight hours a week at Flatland, and the longest credits will shorten anyway. 3. Ship on 3; setting 5 shortened beginners' games far more than regulars'. A bar can turn its own cabinet up. With set A, setting 4 would give about T1 111 and T4 204, which would suit Bradley.
   - The work **agrees**
8. SECOND TEST. Two weeks like late June give roughly 800 first credits, so the T1 median is good to about 5 s either way, or 10 s at 95% confidence. They give about 340 regular credits from about 75 cards, so T4 is uncertain by about 30 s or more, and only about 100 of those are on the Spike. T1, T2 and T3 can be judged on July 26; T4 and T5 are only indications. Any sensible numeric pass lines are acceptable.
   - The work **differs, and the work is right**: Its 950 first and 430 regular credits match week 4's rate; T4 gets a too-close band and does not decide.

</details>

<details>
<summary>Complications built into the files</summary>

- Who picks the gun. The raw averages in Robert's email (Spike 160 s, Rivet 103 s) are right but misleading: good players move to the Spike, and the house card also plays it. The credits log must be split by experience using card\_id, or the same card compared across guns. Then the Spike is about level and the Broom is the outlier.
- Whole-number hits. Combat rules plus the tuning workbook show that damage and HP changes do nothing until they change the number of hits to kill. This is why the Broom cut from 8 to 7 had no effect, why Spike 16 to 12 changes no ordinary solo kill but doubles the hits on a two-player Weevil, and why moving the two-player scalar to 1.25 or 1.3 alone does not help the Rivet Gun.
- The Broom's strength is healing, not damage. The hit radius (tuning workbook), the 60% rule (combat rules) and hearts\_gained (logs) must be put together. Threshold, award size and hit radius are locked, so the awards-per-stage cap is the lever.
- New players are mostly pairs on the default gun. The logs show it, and the rules and scalar explain it. The change log shows the scalar was raised to 1.5 because two staff found it easy, which is expert testers misjudging difficulty for beginners.
- The average looks healthy (about 101 s, inside T3) while both ends fail: beginners too short, regulars too long. A general difficulty change moves both the same way, so early and late play need separate levers.
- Six cells cannot meet every target with room to spare. Making Weevils one-hit fixes T1 but lengthens Rivet credits, so the Spike falls behind (T5). Speeding up the Spike repairs T5 but lengthens regulars' credits (T4). The designer must choose and say so.
- Robert's throughput argument is true only when there is a line. Timestamps, field notes and site hours show that is about eight hours a week at one site. Shorter games earn nothing at other times and reduce return visits.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | June results against targets T1 to T6 are measured correctly on cleaned data. | Leaves out house card FF-00113 and the Tilted Token credits from June 17 on (setting 5), and reports at least five of these six: T1 new-player median about 81 s (79-84); T2 about 30% under 60 s (29-32%); T3 average about 101 s (96-104); T4 regulars' 90th percentile about 380 s (365-390); T5 Barn Broom roughly 30-55% longer than the Rivet Gun for similar players, the only gun clearly outside 10%; T6 Rivet Gun two-player about 0.75-0.90 of solo. |
| c2 | 8 | Shows the Spike Rifle's long credits come from who picks it, and does not weaken it. | Compares players of like experience, or the same card on different guns, and finds the Spike about level with the Rivet Gun or slightly shorter (same card: about 13 s shorter; first credits: 79 s against 78 s), not 160 against 103. Says skilled players choose it (about 6% of first credits, 28% of regulars' credits). Spike damage is not cut in the workbook. |
| c3 | 9 | Names the Barn Broom as the real outlier, and free Sharpshooter hearts as the cause. | Finds the Broom is the gun that runs long, and traces it to its wide hit circle clearing 60% accuracy on most waves (about 0.6 hearts earned per ordinary wave against about 0.15 for the Rivet Gun, or about 5.5 per credit against 1.4). Also says the June 8 cut from 8 to 7 damage did nothing useful, because every ordinary bug still dies in the same number of shots. |
| c4 | 10 | Explains why first-time pairs die fast: the Rivet Gun needs a third hit on Weevils. | Says about 78% of new players' first credits are two-player and most are on the default Rivet Gun. With two players Weevil HP goes from 10 to 15, so a 5-damage Rivet Gun needs 3 hits instead of 2, half as much work again. Links this to the logs: new Rivet players' median is about 67 s in two-player and 87 s solo. |
| c5 | 9 | Workbook values bring two-player Weevils back to two Rivet Gun hits or fewer. | In the v1.0 workbook, Weevil hp x coop\_enemy\_hp\_scalar, rounded down, is no more than 2 x Rivet Gun damage. With damage 5 that means 10 or less. Examples that pass: scalar 1.0; Weevil 8 with scalar 1.25; Weevil 5 with any scalar up to 2.0. Rivet damage must not be raised to 8 or more to get there, because that makes every other gun look weak. |
| c6 | 8 | Workbook shortens the longest credits without making stage 1 harder. | sharpshooter\_max\_per\_stage is cut to 1 or 2, AND at least one further change adds pressure only from stage 2 on. Examples: Husk Beetle HP raised to 21 or more (the Broom then needs 2 shots instead of 1), higher Borer HP or armor, or tighter spacing in stage 2, 3 or 4 waves. No change makes waves 1-1 to 1-5 harder. |
| c7 | 5 | Explains how at least two of its own changes affect each other. | Gives two real interactions with their direction. Examples: an easier Weevil lengthens Rivet credits, so the Spike falls behind by comparison; easing two-player also lengthens regulars' credits, so a late-game brake is needed; scalar 1.25 works only if Weevil HP also drops; the Sharpshooter cap trims the Broom far more than the Rivet Gun; a faster Spike pushes up the regulars' longest credits. |
| c8 | 8 | Forecasts every target for v1.0 with believable figures for the values chosen. | Gives a number or range for all six targets, and at least five agree with the package table in 'answers' for the nearest package: within about 12% for T1 and T3, 5 percentage points for T2, 20% for T4, 0.10 for T5 and T6. Admits any target that is missed or too close to call. |
| c9 | 7 | Puts new-player targets first, and gives up the right target with reasons. | Protects T1 and T2 and names what gives: T4 (regulars' longest credits) and/or the Spike's share of T5. Backs it with evidence: 62% of expected orders are family centers, and new players with longer first credits come back more (about 8% after under 60 s, about a third after 120 s or more). Notes that this link may partly reflect better players. If it claims all six are met, it must call T4 and Spike T5 borderline. |
| c10 | 7 | Answers 'shorter games' by working out when the cabinet really has a line. | Uses timestamps to show the cabinet is close to full only at Flatland on Friday and Saturday from about 5 to 9 pm (around 80% in use, against about 30% at other times). That is about 30% of Flatland's credits and 20% of all credits. Concludes a third more swipes is possible at most in those hours (about 100 credits or \$125 a week), and that a 75 s average would cost new players and return visits. |
| c11 | 5 | Uses the Tilted Token's switch to setting 5 to answer the 'ship on 4' request. | Keeps factory setting 3. Shows setting 5 hurt first-timers (average 91 s to 69 s, or under-60 s share 25% to 44%) while regulars hardly changed (about 185 s to 175 s, small sample), and takings stayed about flat. Tells operators they can still turn their own cabinet up. |
| c12 | 6 | Second-test plan sets pass marks in advance and admits what two weeks cannot prove. | Has all three: (a) numeric pass or fail lines, or planned actions, fixed before July 13; (b) conditions held steady or recorded, especially operator setting 3 on all cabinets; (c) a sample or comparison limit, such as few regulars or Spike credits making T4 and T5 uncertain by tens of seconds, June players already practiced, or newness and season affecting takings. |
| c13 | 4 | A salesperson can follow the memo and repeat its three answers to operators. | Four pages or fewer, opens with the conclusion, and explains any game term in plain words. Each of Robert's three points gets a direct answer of a few sentences, courteous enough to read to an operator, including Jacob's wish for a cap and Joan's worry about children. |
| c14 | 5 | Workings test the prediction method against June before using it for v1.0. | The workings hold a simulation or calculation built from the combat rules. It is first run on the v0.92 values and compared with June's actual results for at least two targets, with the gap stated. A colleague could trace log filters, assumptions and forecasts from start to finish. |

Fatal mistakes:

- The v1.0 workbook changes more than six value cells compared with v0.92 (ChangeLog rows and highlighting do not count). Adaeze can test only six, so the build cannot ship.
- The v1.0 workbook changes a locked value: attack\_window\_frames, wave counts, travel\_s, reload, magazine, pellets, hit\_radius\_px, Rivet Gun or Arc Welder interval\_frames, start\_hearts, max\_hearts, sharpshooter\_threshold, sharpshooter\_hearts, coop\_enemy\_count\_scalar, hearts\_per\_strike or wave\_transition; or sets Broom or Spike interval\_frames under 24.
- No usable v1.0 tuning workbook is handed over, or its sheets and layout are altered so that it cannot be loaded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
