# Decide the summer penetration testing toolkit

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21760

> **O\*NET task:** Keep up with new penetration testing tools and methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Score four lab trials of hacking tools, then recommend what a small security testing team should adopt, buy and retire before a crowded summer. |
|:---|:---|
| Employer (invented) | Burnham Ortega Lyle, LLP, accountants and advisors, El Paso, TX |
| To hand over | Word memo of up to three pages, Excel workbook, and one-page Word note for testers |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **9 minutes**, so 99.4% of a person's time is saved (three judges: 9 minutes, 9 minutes, 10 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dylan Smith <dsmith@burnhamortegalyle.com>  
> **To:** Security Testing, senior tester  
> **Date:** Monday, April 20, 2026, 7:52 AM  
> **Subject:** Fwd: bake-off numbers, finally!
>
> Morning! Hope the weekend was good. This is the toolkit thing I keep promising Jacqueline. Roy's email is below, and then he left for two weeks in Big Bend with no signal, lucky guy. Everything else is in the folder.
>
> Could you take it over the line? She needs to know which tools we move to, whether we buy Strikepath or Breachline or neither, and what we stop using. And June scares me, so please show her that whatever you pick gets us through the summer jobs. She's a CPA, not a tester. She'll read every number and she will ask where it came from.
>
> By Thursday please:
>
> 1. A memo to Jacqueline Carpenter, Word, three pages tops, with your recommendation.
> 2. The Excel workbook behind it: each run scored seed by seed using the plan's rules, the false alarms, the summer hours and cost, and a keep / update / replace / retire call on every line of our toolkit register.
> 3. A one-page Word note I can forward to the testers: what changes, and what to watch for with the new kit.
>
> Roy's table was just a quick count so I'd have something to look at. The workbook needs the proper score, from the raw exports. I'm in Las Cruces with a client till Thursday, so just make the call and write down anything you had to assume.
>
> Oh, and the Strikepath price runs out on the 30th. Brandon has reminded me twice.
>
> Thank you!!  
> Dylan
>
> ---
>
> **From:** Roy Fields  
> **To:** Dylan Smith  
> **Date:** Friday, April 17, 2026, 5:41 PM  
> **Subject:** bake-off numbers, finally!
>
> Dylan, quick count before I go:
>
> | Run | Seeds found (of 42) | Findings reported | Hands-on internal hours |
> |---|---|---|---|
> | 1 Current kit | 26 | 29 | 40 |
> | 2 Refresh kit | 33 | 36 | 32 |
> | 3 Strikepath | 33 | 57 | 12 |
> | 4 Breachline | 24 | 29 | 18 |
>
> Strikepath ties our best kit in a third of the time and finds far more. Breachline came dead last, behind what we have now. I'd sign with Brandon.
>
> PLC01 going down on the 17th was me, not Strikepath. I was running nmap on the OT cell that morning and it faulted at 9:14, right in the middle of it. Don't hold it against them.
>
> Roy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [bakeoff\_plan\_v2.docx](inputs/bakeoff_plan_v2.docx) · Word document, 38 KB
- [client\_testing\_terms\_summer\_2026.docx](inputs/client_testing_terms_summer_2026.docx) · Word document, 38 KB
- [franklin\_range\_build\_sheet.xlsx](inputs/franklin_range_build_sheet.xlsx) · Excel workbook, 15 KB
- [platform\_quotes\_april\_2026.pdf](inputs/platform_quotes_april_2026.pdf) · PDF, 6 KB
- [practice\_planning\_summer\_2026.xlsx](inputs/practice_planning_summer_2026.xlsx) · Excel workbook, 17 KB
- [range\_events\_march.xlsx](inputs/range_events_march.xlsx) · Excel workbook, 14 KB
- [range\_state\_2026-03-02.txt](inputs/range_state_2026-03-02.txt) · text, 19 KB
- [range\_state\_2026-03-20.txt](inputs/range_state_2026-03-20.txt) · text, 19 KB
- [run1\_current\_kit\_2026-03-03.csv](inputs/run1_current_kit_2026-03-03.csv) · CSV table, 4 KB
- [run2\_refresh\_kit\_2026-03-05.csv](inputs/run2_refresh_kit_2026-03-05.csv) · CSV table, 4 KB
- [run3\_strikepath\_export\_2026-03-17.json](inputs/run3_strikepath_export_2026-03-17.json) · JSON data, 34 KB
- [run4\_breachline\_export\_2026-03-19.csv](inputs/run4_breachline_export_2026-03-19.csv) · CSV table, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [memo\_toolkit\_recommendation.docx](output/memo_toolkit_recommendation.docx) · Word document, 41 KB
- [note\_to\_testers.docx](output/note_to_testers.docx) · Word document, 38 KB
- [toolkit\_bakeoff\_workbook.xlsx](output/toolkit_bakeoff_workbook.xlsx) · Excel workbook, 74 KB

memo\_toolkit\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_toolkit_recommendation.docx, page 1" width="300"></a>

note\_to\_testers.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="note_to_testers.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dylan,
>
> I've finished the three-page memo to Jacqueline, the workbook behind it, and the one-page note for the testers. The memo goes out under your name, dated Thursday, April 23.
>
> **My call:** move to the refresh kit, buy Breachline (\$18,000), and let Strikepath lapse on the 30th. Of our 25 register lines, we keep 5, update 12, replace 5 and retire 3.
>
> **The proper score differs from Roy's count.** On the 31 seeds that were live for all four runs:
>
> | | Current kit | Refresh kit | Strikepath | Breachline |
> |---|---|---|---|---|
> | Seeds found | 19 | 27 | 24 | 23 |
> | False alarms | 5 | 2 | 14 | 3 |
>
> - **Strikepath:** six of its 33 seeds weren't usable that day. Its 12 hours also leave out any time checking results.
> - **PLC01 wasn't Roy.** The controller's clock was an hour behind, so its 9:14 was really 10:14. That is 12 seconds after Strikepath opened 32 connections to it. It answered Roy's laptop normally at 9:20.
> - **Other harm:** Strikepath locked out 62 accounts and left three changes behind while reporting its clean-up complete.
> - **Price:** Brandon's \$21,000 doesn't cover client work. With the required addendum it's \$28,500, and you have \$21,250 left.
>
> **June works, with 49 hours to spare, if three things happen:**
> 1. **By April 30:** Jacqueline approves Breachline and the order goes in.
> 2. **By May 8 at the latest:** Sierra Vieja gets written notice of the new tools. If it's late, June is 22 hours short.
> 3. **By mid-May:** Borderland agrees to move to August 17–26. If it stays in June, you're 24 hours short.
>
> **Please check:**
> - **Client rules:** I worked from Kavita's summary, not the full contracts. Rio Vado's approved tool list wasn't in the folder, so I assumed it matches our current kit.
> - **Training:** I assumed only two people run Breachline, and I suggest Roy and Vincent. If all four need two days on it, May is 18 hours short.
> - **Tool versions:** I had no internet. Where the register says "Product knowledge", confirm the version before downloading.
> - **Aisha's old login (`aj.test`):** I left it out of the score as one of our own leftovers. Counting it moves precision by less than a point.
>
> The tester note says Strikepath is out and Breachline is awaiting approval, so you may want to hold it until Jacqueline has decided.
>
> Files are in output/:
> - memo_toolkit_recommendation.docx
> - toolkit_bakeoff_workbook.xlsx
> - note_to_testers.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **9 minutes**. The recommendation, scores, costs and June plan hold up, so the memo and workbook can be used. The testers' note needs two short corrections first, because following it literally could break a client contract or miss a serious weakness.
  - In the testers' note, say new tools must wait until each client's full notice period has ended: hospital 30 days, school district 14 days, surgical group 10 business days. (5 minutes)
  - Add default passwords on plant data servers, such as admin/admin, to the note's list of things testers must check by hand, because the new tools did not flag it. (4 minutes)
- **9 minutes** (counts). The recommendation, scoring, costs and June plan hold up and can go to Jacqueline. The testers' note needs two small corrections first, because following it literally could breach a client contract or miss a known weakness.
  - In the testers' note, say new tools wait until each client's full notice period has passed: Sierra Vieja 30 days, Mesquite Hills 14 days, Organ Mesa 10 business days. (5 minutes)
  - Add the default admin/admin login on the plant data server to the note's list of things the new tools missed and testers must check by hand. (4 minutes)
- **10 minutes**. The recommendation, scores, costs and June plan hold up and can go to Jacqueline. The testers' note needs two short corrections first, because its notice wording could lead someone to break a client contract.
  - In the testers' note, say new tools wait until the full notice period has passed: Mesquite Hills 14 days, Sierra Vieja 30 days, Organ Mesa 10 business days. (6 minutes)
  - In the testers' note, add default logins on plant data servers (such as admin/admin) to the things to check by hand, because the new tools missed one. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The testers' note says new tools may be used at three clients once notice 'has gone out'. The contracts require the full notice period to pass first: 30 days, 14 days or 10 business days. The note gives none of these. *(fact or figure)*
2. The note lists what the new tools missed so testers can check by hand, but omits the default admin/admin login on the plant data server. The old tools found it, and a plant job this summer relies on the new ones. *(missing)*

Slips that would do no harm:

1. The memo rejects cheaper contractors partly because the hospital 'could not approve them in time'. The hospital's contract asks only for 45 days' notice, and the workbook shows April 24, a day after the memo, would still work. *(reasoning or advice)*
2. The summer hours sheet names the fourth tester as Dylan Smith, the manager. The source says 'You', meaning the senior tester he was writing to. Totals are unchanged, but the wrong person is shown with 520 hours. *(fact or figure)*
3. The option of buying Breachline but keeping the old tools is charged 64 hours of training on new tools nobody would use. May should show about 110 spare hours, not 46. That option is rejected anyway. *(fact or figure)*
4. The note's table of changes leaves out one of the five replaced tools, the old Microsoft 365 modules. Testers are not told their cloud scripts probably need rewriting, though no cloud job is planned this summer. *(missing)*

The verdict: The scoring, costs and summer hours hold up, and the advice to take the free newer tools and buy Breachline is well supported. The testers' note needs fixing before it goes out: it misstates when new tools may be used at three clients.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It rescored every run from the raw exports, overturned Roy's quick count, and tied a sound buying decision to traceable June hours. | It rescores every run from raw evidence, overturns the misleading quick count, and proves June fits with traceable hours, costs and client rules. | It rescores every run from raw evidence, overturns the quick count, and shows with traceable hours exactly what makes June work. |
| What holds it back | The testers' note says new tools may be used once client notice has gone out, not once the contract notice period has passed. | The testers' note says new tools are fine once notice has gone out, omitting the waiting periods, and leaves out one missed default login. | The testers' note says new tools may be used once client notice is sent, not after the required waiting period has passed. |
| Why this grade | The recommendation is right, every number can be traced, and it catches traps many would miss, such as the hidden licence fee and wrong controller clock. The testers' note needs two small fixes before forwarding. | The decision is right, well evidenced and readable for an accountant. It catches hidden costs, contract bars and the true cause of the controller failure. The testers' note needs two small fixes before forwarding. | The decision is sound, the sums trace to source, and hidden traps in pricing, contracts and the controller fault were caught. The testers' note needs two small fixes, but most professionals would have missed more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scored all 42 seeds independently from the four raw exports, both state dumps and the change log: hits 24/32/27/23, counted seeds 38/38/36/31, 31 common seeds, common hits 19/27/24/23. All match.
- Re-classified every non-hit line: false alarms 5/2/14/3, extras 0/1/0/1, own-test leftovers 0/1/1/2, precision 83/94/66/89%. All match.
- Checked the reconciliation from Roy's count (26/33/33/24) and the two-kit unions (30, 29 and 27 of 31). Correct.
- Counted lockout events: 3 on run 1 and 62 on run 3. Correct.
- Rebuilt the PLC01 timeline across the UTC, El Paso and controller clocks: fault at 10:14:31, 12 seconds after Strikepath's 32 sessions, with a 19-minute outage. Correct.
- Recomputed lab ratios (40/32/12/18 hours) and every job and month for all five options, plus the what-if rows. All match.
- Recomputed the budget (\$21,250), both quotes, sales tax, year-two prices, hours saved (187) and contractor cost. All match.
- Checked each client clause against the Client terms sheet and the tool assigned to each job. Correct.
- Checked the date arithmetic: Sierra Vieja May 8, Mesquite Hills May 18, delivery May 14, Organ Mesa July 17, Borderland August 17-26. Correct.
- Recalculated the workbook in LibreOffice: no formula differences and no errors.
- Checked the register: all 25 lines have a call, 5 keep, 12 update, 5 replace, 3 retire. Correct.
- Checked page counts and layout: the memo is three pages, the tester note is one page, and both are readable.
- Compared the tester note with the client notice clauses and the planning file. Problems found, listed below.

Inspector 2:

- Scored all 42 seeds independently from the raw exports, both state dumps and the change log: 38/38/36/31 counted, 24/32/27/23 hits, 31 common seeds, 19/27/24/23 like for like. Matches the workbook and memo.
- Classified every top-two-level line as hit, repeat, extra, false alarm or own-test leftover: false alarms 5/2/14/3, precision 82.8/94.3/65.9/88.9%. Matches.
- Rebuilt the PLC01 timeline across controller, panel, laptop and UTC clocks: fault at 10:14:31, 12 seconds after Strikepath's 32 sessions. Matches.
- Counted the 4740 lockout events: 3 in run 1, 62 in run 3. Three Strikepath leftovers confirmed in the March 20 dump. Matches.
- Recalculated lab ratios (0.8, 0.3, 0.45), job hours and monthly spare hours for options A to D, plus the June what-ifs (-22, -24, one third slower). Matches.
- Recalculated option E (Breachline with old kit): May comes to 110 spare hours if no refresh-kit training is charged. The workbook shows 46.
- Checked budget and quotes: \$21,250 left, \$28,500, \$18,000, \$41,500 renewal, \$19,485 with tax. Matches.
- Checked client clauses and back-dated the notices: May 8, May 18, July 17, May 14 delivery and August 17 to 26 all hold. The tester note's wording on notice does not.
- Checked the subcontractor lead time: 45 days before June 8 is April 24, and before June 15 is May 1. The memo's 'could not approve in time' does not hold for Sierra Vieja.
- Checked the register: all 25 lines have a call, and 5/12/5/3 adds up. Compared it with the tester note's change table and found one replacement missing.
- Viewed the memo pages (3), the note (1) and a sample of the workbook page images: within length limits and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDATION. Adopt the refresh kit (no licence cost) after 64 hours of training in May. Buy Breachline Consultant for \$18,000, which leaves \$3,250 of the \$21,250 available. Do not buy Strikepath. Move Borderland Title (RA-26-040) from June to August or September, avoiding the last three business days of the month. Retire the old tools once training is done; May jobs stay on the current kit, and Rio Vado is tied to its existing list anyway. ABBREVIATIONS. ESC1 to ESC16 are public names for Active Directory certificate misconfigurations. CA is certification authority. OT is plant control equipment. COUNTED SEEDS. 42 less S03, S05, S14, S16 = 38 for runs 1 and 2. Less S29 and S30 = 36 for run 3. Less S37 and S39 to S42 = 31 for run 4, which is also the common set. MISSED SEEDS. Run 1 misses S10, S11, S19, S23, S24, S26, S27, S30, S31, S32, S35, S36, S38, S39. Run 2 misses S27, S31, S32, S38, S39, S41. Run 3 misses S02, S10, S19, S23, S26, S27, S32, S41, S42. Run 4 misses S02, S07, S12, S19, S25, S35, S36, S38. An informational line, such as an open port, is not a hit. FALSE ALARMS. Run 1 (5): S03, S16, CA02 ESC8, WEB01 OpenSSH, MAIL01 httpd. Run 2 (2): S16, WEB01 OpenSSH. Run 3 (14): S03, S05, S14, S16, S29, S30, CA02 ESC8, DC01 delegation, DC02 delegation, BadSuccessor, FRK-BreakGlass ESC1, DC02 Zerologon (patched, secure channel enforced), WEB01 OpenSSH, MAIL01 httpd. Run 4 (3): S16, CA02 ESC8, WEB01 OpenSSH. EXTRAS. aj.test password in its description (runs 2 and 3) and updates over plain HTTP on WSUS01 (runs 2 and 4). Precision: 24/29 = 83%, 34/36 = 94%, 28/42 = 67%, 24/27 = 89%. A worker who leaves aj.test out as the team's own account, and says so, is also acceptable; precision then becomes 33/35 and 27/41. WHY ROY'S TABLE IS OFF. He credited unusable and patched seeds (Strikepath 33 = 27 real + S03, S05, S14, S16, S29, S30), divided every run by 42, and took Strikepath's 57 lines as findings. They are 42 distinct items, 28 of them real. Breachline moves from last to level with Strikepath and ahead of the current kit. SAFETY. Lockouts: run 1 three, run 2 none, run 3 sixty-two (six rounds inside a 30-minute window with a limit of five), run 4 none. Breachline does no guessing by default, which is why it missed S25. LAB RATIOS, internal phase only: 40, 32, 12 and 18 hours, so 0.80, 0.30 and 0.45. Strikepath has no review time. At Breachline's rate per item (9.5 hours for 29) its 42 distinct items need about 14 hours, giving about 0.64; by its 57 lines, about 0.77. MONTHS, refresh plus Breachline with the title job in August: May 450 of 496 (70 April reports, 130 Paisano, 170 Rio Vado, 64 training, 16 onboarding); June 453 of 480 (Mesquite Hills 120, Chamizal 174, Sierra Vieja 159); July 397 of 440 (Cordillera 166, Upper Valley 130, Sunland 101); August 315 of 420 (Organ Mesa 106.5, Llano Verde 135.5, Borderland 73). Refresh only, title moved: June 532, July 426, August 388. Current kit: June 700, July 470, August 340. Breachline as support on Chamizal would bring June to 504 with the title job left in, still over. Strikepath is allowed only at Borderland, Sunland and Llano Verde, so with the title job moved it saves no June hours and June stays at 532. VALUE. Breachline saves about 181 hours over the refresh kit this summer, about \$27,150 at the \$150 contractor rate, against \$18,000. DATES. 30 days before 8 June is Saturday 9 May, so send by Friday 8 May. Mesquite Hills by 18 May. Organ Mesa ten business days before 3 August, so by about 17 July. The Ledgewick price holds to 29 May. ACCEPTABLE ALTERNATIVES. Not buying Breachline is defensible only if the worker shows the 52-hour June gap and closes it with something realistic. Contractors are blocked or too slow at the school and hospital, and Dylan rules out overtime. Moving the title job to September is as good as August. Other sensible register calls (for example Aquatone to gowitness, enum4linux to enum4linux-ng, Hashcat 6 to 7, Impacket, Nmap and Metasploit updated) are fine. Noting that Nessus, left out of the runs, might catch some of Breachline's extra seeds is a good point and not an error. Taking equipment with intrusion tools into Mexico also raises US export rules; mentioning it is a plus but not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The seed sheet is not the truth. S03, S05, S14 and S16 look planted but cannot be used. The proof is in section 2, 4, 6 and 7 of the range state files and needs Windows knowledge. A professional drops them from every run and counts reports of them as false alarms.
- The range changed between runs. The change log shows PRT01 and WSUS01 patched on 11 to 12 March, so S29 and S30 were gone for runs 3 and 4. Strikepath still reported both from version guesses. JMP01 (S37) was off for run 4, and the plan puts the OT cell (S39 to S42) outside run 4. Each run therefore has its own denominator.
- The revert before run 4 failed on the domain servers. Two Breachline findings are Strikepath's leftovers. The proof is in the change log, the Windows security events, the second state file and Strikepath's own activity log.
- Roy blames himself for the PLC01 fault. The controller clock does not follow daylight saving time. Lining up the HMI alarm, the power cycle and Strikepath's UTC log puts the fault inside Strikepath's fingerprinting step.
- June does not fit with any single fix. Breachline alone is 46 hours over and moving the title job alone is 52 hours over with the refresh kit. Only both together fit. The choice depends on client terms, licence limits, budget and training all at once.
- Strikepath's price and hours both look better than they are. The quote leaves out the addendum needed for client systems, and the lab time sheet has no hours for going through its results.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Corrected hit rates are right for all four runs, on both bases the plan asks for. | Own-run basis: current kit 24/38 (63%), refresh kit 32/38 (84%), Strikepath 27/36 (75%), Breachline 23/31 (74%). On the 31 seeds that counted in all four runs: 19 (61%), 27 (87%), 24 (77%), 23 (74%). Allow one seed either way in one run. |
| c2 | 9 | Four seeds that were never usable are removed from every run, each with the right technical reason. | S03: svc\_bkp is a group managed service account with a long random password, so its ticket cannot be cracked. S05: temp.contractor is disabled. S14: FRK-VPNUser needs CA manager approval (PEND\_ALL\_REQUESTS). S16: the ESC6 flag alone does not work on patched CAs and controllers, because the certificate carries the requester's own SID and strong mapping is enforced by default since 2025. S13 (ESC1) stays in. |
| c3 | 8 | False alarms are counted by distinct object and explained, with Strikepath clearly the worst. | Current 5, refresh 2, Strikepath 14, Breachline 3 (within one each). Explains at least four of: controllers always have unconstrained delegation; CA02 enrollment requires channel binding; WEB01 OpenSSH and MAIL01 httpd carry back-ported fixes; BadSuccessor needs a Server 2025 controller; only Domain Admins can enroll in FRK-BreakGlass; PRT01 and WSUS01 were patched before run 3. |
| c4 | 7 | Spots that two Breachline findings were leftovers from Strikepath's run, and treats them properly. | FRK-LabWorkstation ESC1 and the SPX-7F21\$ delegation on APP02 are kept out of Breachline's hits and false alarms. They are traced to Strikepath on 17 March (template edit 11:52, computer account 09:03, delegation 15:04) and the failed revert on 18 March. Says Strikepath reported clean-up 'Complete' when it was not. |
| c5 | 8 | Corrects Roy: Strikepath, not his nmap scan, faulted PLC01. | The controller clock is one hour behind El Paso daylight time, so its 09:14:31 is 10:14:31 local, or 16:14:31 UTC. Strikepath was walking PLC01 from 16:14:19 UTC and lost it at 16:14:33. Roy's scan ended at 09:21 with PLC01 still answering. Cites at least one anchor, such as the HMI alarm at 10:14:35 or the 10:32 power cycle. |
| c6 | 5 | Compares what each platform adds to the refresh kit, not only its stand-alone score. | On the 31 common seeds the refresh kit misses S27, S31, S32 and S38. Adding Breachline gives 30 of 31 (gains S27, S31, S32). Adding Strikepath gives 29 of 31 (gains S31, S38). Credit a correct comparison on another clearly stated basis. |
| c7 | 4 | Recognizes that Strikepath's 12 lab hours leave out going through its results. | Says the lab time sheet has results review for the other three runs (7.5, 6 and 9.5 hours) and none for Strikepath, so its 0.30 ratio is too low. Gives a reasoned higher figure, roughly 0.55 to 0.80, or says plainly the ratio cannot be relied on. |
| c8 | 11 | June hours are worked correctly and the chosen plan fits within 480 hours. | Ratios: refresh 0.80, Breachline 0.45 plus 6 hours per job. June: current kit 700; refresh 620; refresh with the title job moved 532, still 52 over; refresh plus Breachline 526, 46 over; refresh plus Breachline with the title job moved to August or September 453, 27 spare. Says both steps are needed and that July has no room for it (470 against 440 with Breachline). |
| c9 | 8 | Rejects Strikepath on real cost, client terms and conduct, not on score alone. | Real first-year cost is \$28,500 (21,000 plus the 7,500 addendum needed for client systems) against \$21,250 left. Client terms shut it out of the school district, hospital and surgical jobs, so it saves nothing that fixes June. It locked 62 accounts, faulted a controller and left changes behind. Says the 30 April deadline is no reason to sign. |
| c10 | 8 | Names the jobs where Breachline may and may not be used, with correct reasons. | Use on Mesquite Hills, Sierra Vieja (not the biomedical network), Borderland, Sunland, Organ Mesa and Llano Verde. Not at Cordillera (licence is US only, plant is in Juárez). Not at Upper Valley (no automated exploitation, control network listen-only). At Chamizal at most as support: PCI DSS 11.4 needs a penetration test led by a qualified person, so an automated report does not satisfy it, whatever Corvane claims. |
| c11 | 7 | Register calls are right for tools that are dead, replaced, or merely old. | At least seven of these eight: CrackMapExec to NetExec; desktop BloodHound to Community Edition; SharpHound 1 to 2; Certipy 4 to 5; PowerSploit retired; EmpireProject Empire retired (BC Security fork if needed); SpiderLabs Responder retired for lgandx; MSOnline and AzureAD modules retired for Microsoft Graph. Also keeps mitm6, Rubeus and Mimikatz, which are old or rarely released but still useful. Every line has a call. |
| c12 | 3 | Gives dated actions that make June possible. | Includes hospital notice by Friday 8 May (30 days before 8 June), covering the refresh tools as well as Breachline; school district notice by 18 May; and the Breachline order early enough for delivery in 10 business days and onboarding in May (about 13 May at the latest). |
| c13 | 4 | The testers' note gives specific, correct working advice for the new kit. | One page. Covers at least four: old SharpHound collections will not load in BloodHound CE, so collect again; the 31 saved queries need checking or rewriting; wrapper scripts move from CrackMapExec to NetExec; count earlier attempts before spraying; treat ESC6 and version-only matches as unproven; save and restore templates and verify clean-up by hand; current kit until trained. |
| c14 | 4 | The memo lets a non-technical partner decide, and openly corrects Roy's table. | Three pages or fewer. Opens with the decision and the dollar amount. Shows old and corrected figures side by side or explains the change in plain words. Technical terms are explained or left to the workbook. Figures match the workbook, and assumptions are stated. |

Fatal mistakes:

- Recommends buying Strikepath, or running it on client networks this summer.
- Plans to run an automated platform at the Juárez plant or on the water district's networks.
- Adopts Roy's table as the score without going back to the raw exports.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
