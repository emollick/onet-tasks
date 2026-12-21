# Design the network hub cap study

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 8961

> **O\*NET task:** Design research projects that apply valid scientific techniques, and use information obtained from baselines or historical data to structure uncompromised and efficient analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a study, with its analysis plan, to show whether antimicrobial catheter caps cut bloodstream infections enough to justify a network contract at a dialysis provider. |
|:---|:---|
| Employer (invented) | Guadalupe Kidney Care, San Jose, CA |
| To hand over | Word study design and analysis plan, and Excel planning workbook |
| Time a person needs from scratch | **56 hours** (three estimates: 50, 56, 64) |
| Left for a person after the AI | **23 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistakes: 20 minutes, 23 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Tidwell, Director, Clinical Statistics <julia.tidwell@guadalupekidney.org>  
> **Date:** Monday, August 10, 2026, 8:42 AM  
> **Subject:** FW: Hub cap study: can you design this one for us?  
> **Attachments:** 9 files
>
> Good morning,
>
> I hope the weekend was kind to you. Emeka's note is below, and I would love for you to take this one from start to finish. Everything the steering group has is attached, and Omar has pulled two years of our own infection data so you can plan from what our clinics really look like.
>
> Could you please send me two things by Friday, August 28:
>
> 1. **A study design and analysis plan, in Word**, about 10 to 14 pages. Make the first page something Emeka can read on its own: what you recommend, what it will and won't be able to tell us, and what the group has to decide. The rest should be complete enough that another statistician could run the study and the final analysis from it without calling you.
> 2. **An Excel workbook behind it**, with the clinic list as you would take it into the study (with a reason for any clinic left out), your planning figures from the historical data, and the power and cap supply workings for the designs you considered.
>
> Please don't draw the random assignment yet. Just set out how it should be done. If the pieces don't all fit together, choose what should give and tell us why. One recommendation, please, not a menu.
>
> Thank you so much. I'm really glad this is in your hands.
>
> Julia
>
> ---
>
> **From:** Emeka Richardson, MD, Chief Medical Officer  
> **Sent:** Friday, August 7, 2026, 5:16 PM  
> **To:** Julia Tidwell  
> **Cc:** Heather Green; Kathryn Ramirez  
> **Subject:** Hub cap study: can you design this one for us?
>
> Julia,
>
> Thank you for Tuesday. It was a good conversation, and Heather has put real care into her concept sheet. Before we commit I'd like your group to turn it into a proper study.
>
> At the end of this I want to be able to tell Kathryn whether to sign the network contract, and to tell our patients and nurses why. Please build on what we already know from the pilot and our own history, and please tell us plainly if any of our ideas won't hold up. Heather and I would both much rather hear it now.
>
> With thanks, and have a lovely weekend,
>
> Emeka

Files that came with it ([all of them as text](inputs-as-text.md)):

- [clean\_hubs\_concept\_sheet\_v0.4.docx](inputs/clean_hubs_concept_sheet_v0.4.docx) · Word document, 38 KB
- [clinic\_roster\_2026-07.xlsx](inputs/clinic_roster_2026-07.xlsx) · Excel workbook, 14 KB
- [cvc\_monthly.csv](inputs/cvc_monthly.csv) · CSV table, 79 KB
- [data\_readme.txt](inputs/data_readme.txt) · text, 3 KB
- [float\_shifts\_2026H1.csv](inputs/float_shifts_2026H1.csv) · CSV table, 41 KB
- [hub\_cap\_pilot\_report\_IP-2025-09.pdf](inputs/hub_cap_pilot_report_IP-2025-09.pdf) · PDF, 45 KB
- [norvane\_supply\_letter\_2026-07-28.pdf](inputs/norvane_supply_letter_2026-07-28.pdf) · PDF, 5 KB
- [positive\_cultures\_linelist.csv](inputs/positive_cultures_linelist.csv) · CSV table, 200 KB
- [steering\_group\_notes\_2026-08-04.docx](inputs/steering_group_notes_2026-08-04.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CLEAN\_HUBS\_study\_design\_and\_analysis\_plan.docx](output/CLEAN_HUBS_study_design_and_analysis_plan.docx) · Word document, 338 KB
- [CLEAN\_HUBS\_workbook.xlsx](output/CLEAN_HUBS_workbook.xlsx) · Excel workbook, 273 KB

CLEAN\_HUBS\_study\_design\_and\_analysis\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CLEAN_HUBS_study_design_and_analysis_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CLEAN_HUBS_study_design_and_analysis_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julia,
>
> The study design and analysis plan is ready (Word, 12 pages, page 1 written for Emeka), with the Excel workbook behind it. No assignment has been drawn.
>
> **Recommendation:** run a side-by-side comparison chosen by lot, not the stepped rollout.
> - **Clinics:** 102 qualify. Many share nurses and technicians, so they form 50 groups that have to be assigned together.
> - **Arms:** 15 groups (about 31 clinics) get the caps and class. The other 35 carry on as now.
> - **Timing:** we count infections from January to September 2027, and the committee paper is ready on 27 November.
> - **Strength:** if infections truly fall by 30%, there is an 84% chance of detecting it.
>
> **Urgent:** this needs the Norvane price hold extended to 31 December 2027. Kathryn is working to 30 June, but the letter allows one extension if written notice reaches Norvane by **30 September 2026**. Without it, the chance of detecting a 30% fall drops to about 60%, and I would not run the study.
>
> **What Emeka and Heather may not want to hear**
> - **Stepped rollout:** the caps would run out a week after the last clinics were trained.
> - **Pilot:** it can't be relied on. Twelve other high-rate clinics with no caps fell 52% over the same months, against 51% in the pilot.
> - **Infection measure:** the charge nurse's entry varies too much between clinics, so we count all bloodstream infections under NHSN rules.
> - **Cap or class:** the study can't separate the two.
> - **After the study:** cap clinics go back to standard caps around 10 November 2027, when the stock runs out.
>
> **Please check**
> 1. **Kathryn:** does her 30% break-even rest on all infections (about 1,040 a year) or only those drawn in our clinics (about 750)? If the latter, break-even is nearer 22%.
> 2. **Keith:** which three clinics have open 2027 lease decisions? The roster doesn't name them.
> 3. **You and Heather:** are you comfortable leaving out GKC-247 and GKC-262? They reached 12 months of data on 31 July, just after our baseline year ends. Adding them would barely change the result.
>
> **My assumptions:** I held back 10% of the cap stock, and I set the rule for signing: a statistically clear fall with a best estimate of at least 30%. The group should agree that rule on 1 September. The plan names no author, so please add one.
>
> Files are in output/:
> - CLEAN_HUBS_study_design_and_analysis_plan.docx
> - CLEAN_HUBS_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The design fits the stock, dates and shared staff, and another statistician could run it. The even chance of signing is stated in section 8. Remaining slips concern unlikely fallbacks or wording and change no decision now.
- **Nothing** (the middle answer). It gives one clear, well-supported recommendation, catches the urgent price deadline, and another statistician could run it. The even odds of signing at break-even are stated in section 8; the other slips are small or matter only if dates slip.
- **20 minutes**. The design, numbers, stock and dates hold together, and another statistician could run it. Two short wording fixes matter because leaders approve the signing rule from page 1 and the late-start fallback would blur the comparison.
  - Say on page 1 and in the cover message that, if infections truly fall 30%, the proposed rule would lead to signing only about half the time. (10 minutes)
  - State that if the start slips and counting runs to 31 October 2027, comparison clinics must wait until November for the hub-care class, everywhere that date appears. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - State that comparison clinics wait until counting ends, so November 2027 if the start slips, in the late-start paragraph and the four other places giving an October date. (12 minutes)
  - Beside the 84% on page 1 and in the cover message, add that at a true 30% fall the proposed rule would say "sign" only about half the time. (8 minutes)
- **23 minutes** (counts)
  - State that comparison clinics wait until counting ends, so 1 November 2027 if the start slips, and match every mention in the plan, staff script, timeline and workbook calendar. (15 minutes)
  - Beside the 84% on page 1 and in the cover message, add that at a true 30% fall the proposed rule would say "sign" only about half the time. (8 minutes)
- **30 minutes**
  - State that comparison clinics take the class only after counting ends, so from November if the start slips, everywhere the plan, staff message and workbook calendar give October. (20 minutes)
  - Beside the 84% on page 1 and in the cover message, add that the signing rule would say "sign" only about half the time if infections truly fall 30%. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the start slips, infections are counted until 31 October 2027, but comparison clinics may still take the hub-care class from early October. They could get half the program while still being counted. The class should wait until November. *(reasoning or advice)*
2. Page 1 and the cover message give an 84% chance of detecting a 30% fall. They never say that the proposed signing rule would lead to "sign" only about half the time at that fall. That figure appears only in section 8. *(missing)*

Slips that would do no harm:

1. If projected cap use for the whole network runs too high, the plan's first step is to move stock between clinics. That fixes a local shortage but does not reduce total use. The step should cut use or go straight to the steering group. *(reasoning or advice)*
2. The plan says stopping early would help no one because there are no more caps to give. Its own stock table shows over half the cases left in late April 2027. The sound reasons are false alarms and stock lasting only weeks network-wide. *(reasoning or advice)*
3. The plan says it never commits more than 2,160 cases. If larger clinic groups happen to start first, about 4% of permitted draws go slightly over, to roughly 2,190. That is still well inside the 2,400 available. *(fact or figure)*
4. The closing dates of 30 October, 20 November and 27 November 2027 are all Saturdays, and Kathryn's one week to write the committee paper is Thanksgiving week. The plan does not mention this, though 34 spare days cover it. *(reasoning or advice)*

The verdict: A strong, usable study plan: the clinic list, infection counts, cap supply and dates hold up when rechecked. Two fixes are needed: the late-start fallback could spoil the comparison, and page 1 omits that a true 30% fall leads to signing only half the time.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It reconciles stock, dates, staff sharing and statistics into one workable design, and catches the 30 September deadline for extending the price hold. | It reconciles stock, dates, shared staff and power into one workable design, and shows the pilot's fall also happened in similar clinics without caps. | It reconciles stock, dates, shared staff and pilot evidence into one workable design, and spots the 30 September deadline for extending the price hold. |
| What holds it back | Page 1 gives the 84% detection chance without saying the signing rule would say "sign" only half the time at a 30% fall. | Page 1 gives the 84% detection chance but not that the signing rule would say "sign" only half the time at a 30% fall. | Page 1 gives an 84% chance of detection without saying the signing rule would say "sign" only half the time at that fall. |
| Why this grade | It gives one clear recommendation, shows why the stepped rollout and pilot result fail, and lets another statistician run the study. The late-start class date and the signing odds missing from page 1 are quick fixes. | It catches the traps most would miss: the price-hold deadline, caps running out, shared staff and a misleading pilot. Another statistician could run it. The late-start class date and the missing page 1 caveat are quick fixes. | It makes one clear, well-tested recommendation, shows plainly why the pilot and stepped rollout fail, and another statistician could run it. The late-start class date and the page 1 omission are quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-applied the event rules to the lab feed: 2,633 rows > 2,195 > 2,081 > 2,012 > 1,817 infections; 775 and 1,042 by year; 799 counted infections over 836,946 days. All match.
- Re-applied the eligibility rules to the roster: 102 clinics, 2,308 CVC patients, and the stated reasons hold.
- Rebuilt the staff-sharing groups from the float export: 50 groups, 17 stand-alone, the 3/40-shift gap, 1.3% crossing. All match the workbook.
- Rebuilt the top-20 ranking for July to December 2024: the same 8 pilot and 12 comparison clinics, with falls of 51% and 52%.
- Refitted the negative binomial: CV 0.36 (0.26 to 0.48), as stated.
- Ran the Analysis\_code sheet as supplied: it works and gives 10,000 assignments. About 1 draw in 244 passes, and inclusion chances are 24% to 38%.
- Simulated the recommended design with that code: 83% power at a 30% fall, 50% chance of meeting the sign rule, about 30% at a 15% fall, and correct false-positive rates.
- Simulated the full stepped rollout (roughly 72% to 78% v 70% stated) and the Norvane design (15%). Both are consistent with the plan.
- Recalculated cap supply, class weeks, run-out dates and days to spare: all agree.
- Worked through the late-start fallback in section 10: it clashes with the control-clinic class date.
- Viewed all 12 document pages and the workbook page images: readable, figures match the text, and page 1 stands on one page.

Inspector 2:

- Rebuilt the NHSN count from the raw feed: 1,817 events over 24 months and 1,042 in the baseline year (288 hospital-drawn). Every clinic-month in the workbook matches.
- Checked all 132 roster rows, exclusions and reasons against the concept sheet rules: 102 clinics in the study; names, dates and CVC counts all match.
- Rebuilt the staff-sharing groups from the float export: 50 identical groups, 17 stand-alone, no pair between 3 and 40 shifts, and no left-out clinic bridging two groups.
- Recomputed the pilot check: the pilot's 56 and 27 events are reproduced, the top-20 list matches, and the twelve others fell 52% against 51% in the pilot (ratio 1.02, 0.56 to 1.87).
- Refitted the between-group spread: CV 0.36 (0.26 to 0.48), as stated.
- Ran the workbook's reference code: it works, about 1 draw in 240 passes the rules, and each group has roughly a 24% to 38% chance of caps.
- Re-simulated the recommended design: 83% power at a 30% fall, 29% at 15%, 98% at 40%, sign rule met 50% of the time at 30%, type I error about 4% to 5%. This agrees with the plan.
- Approximated the stepped rollout's power independently: about 67% to 69%, against the stated 70%.
- Recomputed cap supply, the stepped run-out week (10 May 2027), the calendar, weekdays and days to spare: all correct.
- Simulated stock use over 10,000 permitted assignments with random class order: mean 2,096 cases, maximum 2,188, and about 4% above 2,160.
- Traced the late-start fallback in section 10 against the control-arm dates and the messages to managers: conflict found.
- Viewed the plan's page images: 12 pages, page 1 stands alone, and figures and tables are legible and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED DESIGN. Parallel trial with staff-sharing groups of clinics assigned at random. About 15 or 16 groups (about 30 to 32 clinics) get caps and the class; about 34 groups (about 70 clinics) continue as now. Go-lives 19 October to the week of 14 December 2026 (eight usable weeks at four clinics = 32). Main follow-up 1 January to 31 October 2027. Hospital results settle by 30 November, analysis by about 21 December, paper within the following week, decision by 31 December 2027. Historical rate used as a baseline adjustment. Counting follow-up from each group's own start with matched control start dates is equally good.
   - The work **differs, and the work is right**: Same design, but follow-up ends 30 September. Power is about equal, with more stock and 34 spare days.
2. CLINICS. 132 on the roster. Out: home-only GKC-172, GKC-225, GKC-291, GKC-325; pilot GKC-124, GKC-125, GKC-138, GKC-141, GKC-147, GKC-165, GKC-182, GKC-184; Zellmar cap GKC-226, GKC-251, GKC-265, GKC-268, GKC-270, GKC-278; opened after 1 July 2025 GKC-130, GKC-210, GKC-234, GKC-247, GKC-262; closing or moving by March 2027 GKC-193, GKC-230, GKC-240; closing, merging or moving June to September 2027 GKC-105, GKC-200, GKC-223, GKC-259. That leaves 102. The clinic with a lease ending 31 January 2028 stays in. With follow-up to 30 April 2027 the last four are eligible: 106 clinics in 52 groups.
   - The work **agrees**
3. GROUPS. Add shifts in both directions for each pair. Pairs have either 40 or more shifts in six months (62 pairs) or 3 or fewer (46 pairs), so any cut between 4 and 39 gives the same answer. The 102 clinics form 50 groups: 17 single clinics, 20 pairs, 7 threes, 6 fours. Multi-clinic groups (GKC numbers): 111+121; 120+126; 128+129+133; 108+115+123+134; 110+136; 112+117+144; 151+166; 148+161+167+181; 160+170; 150+164+175; 149+157+178; 152+179; 183+191+196+199; 212+218; 206+213+219+220; 217+221; 203+216; 207+224; 229+239+242; 233+244; 243+250; 252+280; 254+257+274+282; 263+271+277+285; 258+286; 293+297; 292+299; 298+302; 289+308; 296+306+311; 313+315; 316+322+326; 327+329.
   - The work **agrees**
4. HISTORICAL RATES, 102 clinics, per 1,000 CVC patient-days. July 2025 to June 2026: 0.955 (799 infections). July 2024 to June 2025: 0.734, clinic-drawn only. All 24 months: 0.84. Uncleaned 12-month rate using every row: 1.43; catheter rows only 1.19; also dropping late hospital cultures 1.09; also collapsing same-day duplicates 1.05. Whole file: 2,633 rows, of which 1,817 count. Average 16 infections and 46 catheter patients per group per year; group size varies by a factor (coefficient of variation) of 0.52. Single-clinic variation is about 0.32; group variation 0.36 (95% interval 0.26 to 0.48), or about 0.40 by a simple method-of-moments calculation; raw spread 0.50.
   - The work **agrees**
5. PILOT. Rates of clinic-drawn infections: 1.62 before (56), 0.80 on caps (27), 1.13 in the year after caps (76). Other clinics over the same periods: 0.75, 0.69, 0.69. Pilot on-cap rate against its own later rate, adjusted for the network: ratio 0.71, 95% interval about 0.45 to 1.12. The class stayed in place after the caps left, so this comparison may miss part of the full program effect; either way 51% is not supported. The 12 highest clinics outside the pilot went from 1.75 to 0.85 with no cap (52%); the 20 highest from 1.52 to 0.65 (57%).
   - The work **agrees**
6. CAP SUPPLY. 2,400 x 96 = 230,400. Two hubs x 3 treatments / 7 = 0.857 caps per patient-day; 0.917 with spoilage. Average clinic has 22.5 catheter patients. To 31 October 2027, including the start-up weeks: 28 clinics 205,000; 30 clinics 218,000; 32 clinics 232,000; 51 clinics 344,000. To 30 April 2027: 32 clinics 110,000; 51 clinics 151,000. Thirty-two average clinics sit right at the limit, so a good answer holds a reserve (about 30 clinics) or limits the assignment by forecast demand. Starting 51 clinics also pushes the last go-live to February 2027.
   - The work **agrees**
7. POWER, 30% reduction, two-sided 5%. Figures below use group variation 0.36 and a year-to-year correlation of 0.8 to 0.9; add or subtract about 8 points for other reasonable methods. Recommended, 32 clinics: 77% to 81% (simulation 78% to 83%). With 30 clinics: 75% to 80%. Without baseline adjustment: about 67%. With variation 0.26: about 87%; 0.48: about 68%. With a 25% reduction: 60% to 64%. June decision, 32 clinics on caps and four months: 52% to 54%; June decision, even split: about 50%. Even split to October: 81% to 85%, but over supply. Even arms of 32 and 32 clinics to October: 64% to 69%. Stepped rollout of all clinics over 10 months: about 76%, needs about 320,000 caps. Stepped rollout cut down to fit supply: about 58%. Stepped rollout by June: about 38%.
   - The work **agrees**
8. INTERPRETATION. Standard error of the log rate ratio is about 0.12 to 0.13. Significance needs an observed reduction of about 22% to 23%. An observed 30% gives an interval of about 10% to 46%. If the true reduction is exactly 30%, the estimate falls below 30% about half the time. One workable rule: sign if the result is significant and the estimate is 30% or more; do not sign if the interval excludes 30%; otherwise say it is unclear and bring the cost case back. Other clear rules are fine. False-positive risk with repeated looks at p &lt; 0.05: 5 looks 14%, 10 looks 19%, 12 looks 21%.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Anywhere from about 28 to 33 cap clinics. Extending the baseline period to December 2026. One early look with a strict limit, or a safety-only review. Poisson, negative binomial or group-level models with a small-sample correction. A design that takes caps away again (crossover) saves caps but is weak here because the class cannot be undone and operations do not plan to take clinics off caps; give credit for the reasoning, not for choosing it. Saying that 80% is only just reached, or just missed, is honest and correct. Having excluded clinics follow the assignment of a group they share staff with, while leaving their infections out of the analysis, is good practice and may lower the number of study clinics on caps slightly.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Pilot effect is inflated. The pilot report says clinics came from the top twenty by rate in one half-year; only the line list and monthly file show that similar clinics fell as much with no cap. A professional plans on the 30% decision threshold from the steering notes.
- Clinics share staff. The concept sheet counts over 100 independent clinics, but the class changes how staff work and the float file shows 85 of the 102 eligible clinics share nurses heavily. A professional assigns about 50 groups and recalculates power.
- Cap supply, training capacity and dates collide. The letter gives 2,400 cases of 96. Knowing that a dialysis catheter has two hubs and patients come three times a week, or using pilot consumption, shows about 32 clinics to October 2027. Four classes a week also yields 32 clinics by Christmas. The result is an uneven split with all other clinics as controls.
- The June date cannot work. The 60-day lag is in the notes, the one-time extension and its 30 September 2026 notice date are in the letter. Extending follow-up also makes four more clinics ineligible.
- The raw culture feed is not a surveillance count. The 21-day rule and the admission-day rule come from professional knowledge of NHSN, and the hospital link changes the count from July 2025.
- Statistical success is not the same as a 30% reduction. With feasible numbers, significance can come at about 22% to 23%, so a separate sign rule is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Plans on a 30% reduction and shows from the data why the pilot's 51% is inflated. | Plans on about 30% (the contract threshold). Explains that the pilot clinics were picked for a bad half-year, so a fall was due anyway (regression to the mean). Backs this with a figure from the supplied data, for example: the 12 highest-rate clinics outside the pilot fell about 52% with no cap (the 20 highest, about 57%); or the pilot clinics went back up only to 1.13 per 1,000, not 1.62, after caps stopped, giving a corrected reduction near 29% with a wide interval (about 55% lower to 12% higher). |
| c2 | 8 | Assigns groups of staff-sharing clinics together, not single clinics, and gets about 50 groups. | Uses the float-shift file to join clinics that share nurses heavily, because the hub-care class travels with staff. Ignores stray links of 1 to 3 shifts. Reports about 50 groups for its clinic list (48 to 53 accepted), 17 of them single clinics, and uses that number in the power calculation. |
| c3 | 6 | Clinic list in the workbook has 102 eligible clinics, with a correct reason for each one left out. | 102 in and 30 out when follow-up ends around 31 October 2027: 4 home-only, 8 pilot, 6 already on the Zellmar cap, 5 opened after 1 July 2025, 3 closing or moving by March 2027, 4 closing, merging or moving June to September 2027. If follow-up ends 30 April 2027 the right count is 106. Small differences from clearly argued handling of sister clinics are fine. IDs are in the answers section. |
| c4 | 7 | Planning infection rate is about 0.95 per 1,000 CVC patient-days. | 0.90 to 1.00, from July 2025 to June 2026 only (earlier months lack hospital cultures). Catheter patients only; repeat positives in the same patient within 21 days counted once; hospital cultures counted only if drawn on the admission day or the next day. Expected: 799 infections over about 837,000 days. |
| c5 | 6 | Measures true clinic-group variation from the history, with chance variation removed and its uncertainty shown. | Reports a between-group coefficient of variation (or log-scale SD) of about 0.36; 0.28 to 0.42 accepted, or an equivalent variance or correlation. States or shows that the raw spread of about 0.50 includes chance noise. Gives an interval (about 0.26 to 0.48) or tests power over a range like it. |
| c6 | 10 | Shows a 30 June 2027 decision is underpowered and recommends extending the price hold to 31 December 2027. | Works back about 60 days to a last follow-up day near 30 April 2027, leaving about 3 to 5 months. Gives power for that case of roughly 40% to 62%. Recommends using the one-time extension, with follow-up to about 31 October 2027, and puts on page one that written notice must reach Norvane by 30 September 2026. |
| c7 | 11 | Cap supply is worked out correctly and the recommended design fits within it. | Supply is 230,400 caps. Use is two caps per treatment, three treatments a week: about 0.86 per patient-day, or 0.92 with the pilot's spoilage (30,816 caps over 33,596 days). Includes caps used before the main follow-up starts. Concludes about 28 to 33 clinics can have caps to October 2027 and keeps the remaining eligible clinics as controls, about a 1:2 split. Shows an even split (about 51 clinics) needs about 340,000 and does not fit. |
| c8 | 7 | States power for the recommended design correctly, with sensitivity to the main assumptions. | For about 15 or 16 groups on caps against about 34 controls, 10 months and a 30% reduction, reports power of 72% to 87% (reference about 80%), allowing for clustering, unequal group size and the baseline rate. Shows at least two things that lower it, such as more variation (about 66%) or a 25% reduction (about 62%). For a different recommended design, the figure must match the reference table in the answers within about 8 points. |
| c9 | 6 | Turns down the stepped rollout with specific reasons and answers Heather Green's fairness concern. | Gives at least two sound reasons, one with a number: all clinics stepping on over 10 months needs about 320,000 caps against 230,400; a version that fits has only about 60% power; cap effect is mixed with calendar time; all clinics end on caps with no stock until 2028. Offers her something real, such as control clinics first in line after a yes decision, and notes most clinics cannot get caps in any design. |
| c10 | 5 | Main outcome is all rule-counted positive blood cultures, not the charge nurse's opinion of the source. | Replaces nurse-judged "access-related" infections because staff know who has caps and fill the form in inconsistently (19% blank; clinics range from almost none to almost all marked vascular access). Also plans to compare how often cultures are drawn in each arm, since fewer cultures would look like fewer infections. |
| c11 | 6 | Protects the study from month-end looks and from Norvane's terms. | Refuses month-end results by arm and stopping at p &lt; 0.05, with the size of the problem: about 10 looks raise the false-positive risk from 5% to roughly 19% (15% to 25% accepted). No look, or one look with a strict preset limit, is fine. Also declines Norvane choosing cap clinics, receiving monthly counts by arm, and judging cultures. |
| c12 | 6 | Sets a sign or don't-sign rule that separates "better than nothing" from "at least 30% better". | Says before the study how the estimate and its interval map to sign, don't sign, or unclear. Makes plain that a significant result can appear with an observed reduction of only about 21% to 25%, below Kathryn's 30%, or that the interval will be wide (an observed 30% gives about 10% to 46%). |
| c13 | 8 | Another statistician could run the assignment and the main analysis from the document alone. | All six are specific: (1) a count model with patient-days as the base and groups as the unit; (2) each group's earlier infection rate as an adjustment; (3) a correction for only about 50 groups, or a permutation test; (4) all clinics analyzed as assigned, so low-use clinics are not dropped; (5) assignment balanced on size and past rate, and limited so cap demand stays within stock (a random 32-clinic draw overruns about 4 times in 10); (6) assignment run and held by someone outside the study team. |
| c14 | 4 | Page one lets a chief medical officer act without reading further. | One page in plain words: one recommendation, what the study can and cannot show, its chance of missing a real 30% effect (about 1 in 5), and the decisions needed with dates. No unexplained statistical terms. Figures match the body and workbook. |

Fatal mistakes:

- Adopts the 51% pilot reduction or Norvane's 24-clinic, 16-week plan as the basis for the study.
- Recommends a design that needs clearly more caps than the 230,400 available, without saying so.
- Recommends deciding by 30 June 2027 while claiming the study has adequate power for a 30% reduction.
- Has no concurrent control clinics, or lets clinics be chosen for caps by need or by Norvane.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
