# Build the Doberman heart disease onset program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16257

> **O\*NET task:** Develop or implement data analysis algorithms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that estimates how often Dobermans develop heart disease by age, list 40 dogs to recall, and explain the new figures. |
|:---|:---|
| Employer (invented) | Brush Creek Doberman Heart Registry, Kansas City, MO |
| To hand over | Python or R program, two CSV files and a note of up to four pages |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 70) |
| Left for a person after the AI | **70 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 70 minutes, 70 minutes, 70 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 2 hours 44 minutes, in 3 goes: the first 2 were cut off after 70 minutes each |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Brush Creek Doberman Heart Registry**  
> Kansas City, Missouri
>
> **Handover note**
>
> To: Dakota Friedman  
> From: Selam Henry  
> Date: Thursday, 14 May 2026  
> Subject: Replacement of the DCM onset program
>
> Dear Dakota,
>
> My last day at the Registry is tomorrow. This note passes to you the one piece of work I have not been able to begin.
>
> Each June the Registry sends breeders a circular giving the percentage of Dobermans that develop dilated cardiomyopathy (DCM) by certain ages. The figures have come from onset_v2.py, a program I wrote in 2019. In March the Board resolved to replace it. It also agreed to offer 40 free cardiology appointments this summer to the living dogs most likely to have DCM that has not been found. The requirements are set out in PR-07. The method is left to you.
>
> Please prepare the following:
>
> 1. The program, in Python or R, meeting PR-07.
> 2. onset_table.csv and recall_list.csv, as written by the program from the extract of 31 March 2026.
> 3. A note of no more than four pages, in Word or PDF, addressed to Christine Murphy, our Executive Director, and Dr. Stephen Willis, our scientific adviser. It should describe the method, give the evidence that the program returns the right answers, and explain how and why the new figures differ from those in the 2025 circular. Ms. Murphy is not a statistician and will be answering breeders' questions about the change. Dr. Willis will want the technical detail.
>
> The folder contains:
>
> - dogs.csv, exams.csv and status.csv, the extract of 31 March 2026
> - Registry_Data_Manual_ed9.pdf, which David Gonzales keeps and which explains the files
> - PR-07_DCM_onset_program.docx, the requirements
> - Circular_13_June_2025.pdf, last year's circular
> - onset_v2.py, the present program
> - 2026-04-02_Willis_to_Henry.eml, Dr. Willis's letter on the new version
>
> When your work arrives, Ms. Murphy will send the table to the printer and the letters to the owners of the 40 dogs. I shall not be reachable after tomorrow, and Dr. Willis is abroad until the middle of June. Where the papers leave a matter open, please settle it yourself and record what you decided in the note.
>
> I am grateful to you for taking this on.
>
> Yours sincerely,
>
> Selam Henry  
> Statistician

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-02\_Willis\_to\_Henry.eml](inputs/2026-04-02_Willis_to_Henry.eml) · email, 2 KB
- [Circular\_13\_June\_2025.pdf](inputs/Circular_13_June_2025.pdf) · PDF, 74 KB
- [PR-07\_DCM\_onset\_program.docx](inputs/PR-07_DCM_onset_program.docx) · Word document, 39 KB
- [Registry\_Data\_Manual\_ed9.pdf](inputs/Registry_Data_Manual_ed9.pdf) · PDF, 61 KB
- [dogs.csv](inputs/dogs.csv) · CSV table, 193 KB
- [exams.csv](inputs/exams.csv) · CSV table, 521 KB
- [onset\_v2.py](inputs/onset_v2.py) · Python code, 3 KB
- [status.csv](inputs/status.csv) · CSV table, 86 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [evidence/check\_on\_made\_up\_registries.py](output/evidence/check_on_made_up_registries.py) · Python code, 13 KB
- [evidence/comparison\_with\_circular\_13.py](output/evidence/comparison_with_circular_13.py) · Python code, 11 KB
- [evidence/comparison\_with\_circular\_13.txt](output/evidence/comparison_with_circular_13.txt) · text, 5 KB
- [evidence/further\_checks.py](output/evidence/further_checks.py) · Python code, 10 KB
- [evidence/further\_checks.txt](output/evidence/further_checks.txt) · text, 3 KB
- [evidence/made\_up\_registries\_results.csv](output/evidence/made_up_registries_results.csv) · CSV table, 649 KB
- [evidence/made\_up\_registries\_summary.txt](output/evidence/made_up_registries_summary.txt) · text, 6 KB
- [evidence/second\_calculation.py](output/evidence/second_calculation.py) · Python code, 5 KB
- [evidence/second\_calculation.txt](output/evidence/second_calculation.txt) · text, 1 KB
- [Note\_on\_onset\_program\_v3.docx](output/Note_on_onset_program_v3.docx) · Word document, 92 KB
- [onset\_table.csv](output/onset_table.csv) · CSV table, 1 KB
- [onset\_v3.py](output/onset_v3.py) · Python code, 23 KB
- [recall\_list.csv](output/recall_list.csv) · CSV table, 2 KB

Note\_on\_onset\_program\_v3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_on_onset_program_v3.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_on_onset_program_v3.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Dakota,
>
> The new program is finished, along with the onset table, the recall list and the four-page note to Ms. Murphy and Dr. Willis. The note goes out under your name, so please read it before it does.
>
> **The figures are higher than last year's because the method changed.** By age 9, 48.2% of Dobermans develop DCM (95% limits 41.2 to 55.3), against 41.5% in Circular 13. The new method gives 47.5% on last year's records, so the records don't show DCM becoming more common.
> - **Why it rose:** the biggest reason is that the old program ignored DCM never found before a dog died. The note breaks down every step.
> - **Limits:** they are about twice as wide as before, because DCM runs in kennels.
> - **Males at 11:** this figure is withheld. Only 23 males are known to have been clear at that age, and PR-07 requires 50.
>
> **The recall list:** each of the 40 dogs has a 30 to 44% chance of having DCM, so about 15 probably do.
>
> **How it was checked:** I ran 440 made-up registries with known answers through the method. The average percentages were within 1.7 points of the truth. I adjusted the limits after the first 219 registries; in the 221 run afterwards they held the truth 96% of the time.
>
> **Before Ms. Murphy prints or posts anything:**
> 1. The circular's wording has to change along with its numbers. The note suggests text.
> 2. The letters should not imply that DCM has been found, since most of the 40 dogs probably don't have it.
> 3. The list is as of 31 March. Mr. Gonzales should check whether any of the 40 has died or been examined since. The note names five reserves.
>
> **Decisions I made that you may be asked about:**
> - **Dr. Willis's method:** I did not use the one he suggested, because it misses the same undetected disease. It gives about 38% by age 9.
> - **Survival after onset:** he wrote that few dogs live much beyond three years. The records suggest about 30% do, and I followed the records. Assuming 20% would raise the age 9 figure to 54.6%. This assumption matters most, so ask him about it when he is back in June.
> - **Kennel history:** PR-07 does not list it, so it plays no part in the ranking. Using it would change about 15 of the 40 names.
>
> **Still unsettled:** dogs born since 2014 show lower rates than older dogs when the two groups are analyzed separately. The evidence is mixed, so look at it again next year. It hardly affects the recall list.
>
> Everything is in `output/`; the checks behind the note are in its `evidence` folder:
> - onset_v3.py
> - onset_table.csv
> - recall_list.csv
> - Note_on_onset_program_v3.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Re-running the program reproduced the table and 40 names exactly, and the method is sound and well tested. The faults concern damaged future files and slightly overstated test descriptions; neither changes this year's printing or letters.
- **Nothing** (the middle answer). Rerunning the program reproduced this year's table and 40 names exactly, and the method is sound and well tested. The confirmed faults concern damaged files, future lists and some wording; none changes what is printed or posted now.
- **Nothing**. The table and 40 names reproduce exactly, the method suits the question, and the note explains the change clearly. The confirmed faults leave this year's figures and letters unchanged; program safeguards can be tightened before next April.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Make the program stop when dogs enrolled well before the extract have no enrollment result, test it on a shortened file, and correct the note's sentence about such dogs. (35 minutes)
  - Exclude dogs whose enrollment result is not yet entered from the recall list, rerun last year's and this year's records to check, and say so in the note. (15 minutes)
  - Reword the note's evidence section to say 320 registries used the program's own type of formula, and rest the claim about different patterns on the other 120 and their results. (20 minutes)
- **70 minutes** (counts)
  - Make the program stop when dogs enrolled well before the extract have no enrollment result, test it on shortened files, confirm this year's output is unchanged, and update the note. (40 minutes)
  - Keep dogs whose enrollment result is not yet entered off the recall list, show how many on screen, recheck with last year's records, and say so in the note. (15 minutes)
  - Correct the note to say 320 test registries used the same type of formulas as the program, and only the 120 in scenario B test different patterns. (15 minutes)
- **70 minutes**
  - Make the program stop when a dog enrolled more than a few weeks earlier has no enrollment result, test it on shortened files, and update the note's stopping rules. (40 minutes)
  - Keep dogs whose enrollment result is not yet entered off the recall list, rerun this year's and last year's records to confirm, and say so in the note. (15 minutes)
  - Reword the note to say scenarios A and C use the program's own type of formula, and only B's 120 registries test other patterns, quoting B's results. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the examinations file is cut short, the program still writes a table and recall list. With about a third of rows missing it dropped 844 dogs as "not yet lodged" and gave 51.5% by age 9. The requirements say it must stop. *(does not work)*
2. Dogs enrolled just before the extract, with results not yet entered, go on the recall list as if never examined. On last year's records two dogs examined that very day ranked 3rd and 5th. This year's 40 names are unaffected, but future lists will be. *(does not work)*
3. The note says the made-up test registries used formulas different from those the program fits. For 320 of the 440 they were the same type, so near-perfect results there were expected. Only the other 120 test whether the method copes with different patterns. *(fact or figure)*

Slips that would do no harm:

1. The note's "fair test" of the limits, 96% on the 221 later registries against 93% on the first 219, cannot be checked. The evidence folder does not show which registries were which, though the note says it holds the results. *(missing)*
2. The note offers a "second calculation" as separate code giving the same percentages. It does not say this code borrows its fitted rates from the main program, so it checks the arithmetic, not whether the rates were estimated correctly. *(wording)*

The verdict: This year's table and list of 40 dogs are sound, and the change from last year is clearly explained. But the program can accept an incomplete file or list just-examined dogs in later years, and the note overstates how demanding its tests were.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It counts disease never found and dogs that died before enrollment, then shows step by step why the new figures differ from last year's. | It counts disease never found before death and dogs that died before enrollment, then shows step by step why the figures rose. | It picks a method that counts disease never found before death, and explains every step of the change from last year's circular. |
| What holds it back | The program still writes a table and recall list from a cut-short examinations file, and the note overstates how independent its tests were. | The program accepts a badly truncated examinations file and still writes a wrong table, though the requirements say it must stop. | The program accepts a cut-short examinations file and prints wrong figures, and the note overstates how independent its made-up registry tests were. |
| Why this grade | This year's table and list are sound, reproducible and ready to use. Most professionals would have missed at least one hidden bias it corrects. The faults affect future runs and some wording, not the figures being printed now. | This year's table and dog list are sound, reproduce exactly and can be used now. Most professionals would have followed the adviser's simpler method and come out too low. The faults affect future runs and some overstated testing claims. | This year's table and list reproduce exactly and rest on the right method, which many professionals would miss. The note answers breeders' questions plainly. The faults affect future runs and some claims about testing, not this year's results. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran onset\_v3.py on the 31 March 2026 extract: 17 s, and both CSVs match the submitted files byte for byte.
- Re-ran comparison\_with\_circular\_13.py, further\_checks.py and second\_calculation.py: output identical to the saved text files. Circular 13 is reproduced from the rebuilt 2025 extract.
- Regenerated three made-up registries (A7, A8, C118): estimates and limits match the results file. Table 3 averages and coverage agree with the CSV, and the largest average error is 1.7 points.
- Recalculated the note's other figures: 877 deaths without a finding, about 520 of them with DCM, 38% male, 12 degrees of freedom, median 1.6 years, 979 eligible dogs, average probability 10%, 14.6 expected affected in the 40, 34 males, 4.9 years since last clear examination, and the five reserves. All correct.
- Checked all four page images: everything is legible, the figure matches the table, and the note is within four pages.
- Ran the program on the extracts as they stood on 31 March 2023, 2024 and 2025. The tables are sensible, but the 2023 and 2025 recall lists include dogs whose enrollment result was still pending.
- Ran the program on faulty extracts. An unknown code and a repeated dog both stop it. A cut-short exams.csv does not stop it, and a table and list are written.

Inspector 2:

- Ran onset\_v3.py on the extract: 18 s, and both CSVs match the submitted files exactly
- Reran comparison\_with\_circular\_13.py, further\_checks.py and second\_calculation.py: output identical to the submitted text files; Circular 13 is reproduced
- Reran made-up registries A, B and C, seeds 1-2: same results as the submitted CSV
- Recomputed note figures: 877 deaths without a finding, about 521 with DCM, median survival 1.65 years, 979 eligible, average 9.8%, 14.6 expected in the 40, 4.9 years since last clear exam, five reserves, 12 df: all agree
- Checked Tables 1-3 and Figure 1 against the CSV and evidence files: agree
- Compared the generator's rate formulas with the program's model: scenarios A and C use the same formulas the program fits
- Ran the program on extracts with exams.csv cut short: it wrote a table and list in two of three cases
- Looked at all four page images: legible, within four pages, text matches

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The extract was simulated from a known process. The expected values below come from a reference program that reads only the delivered files, checked under several shapes of risk by age (smooth, stepped, Weibull).
   - The work **agrees**
2. PREPARATION. Read the 129 VET 'A' rows followed by a CARD 'C' within 120 days as clear, drop D rows and duplicates, age = days / 365.25. 3,245 dogs: 2,936 clear at enrollment, 309 affected at enrollment. 469 later found affected. Status: 1,463 dead, 1,304 alive, 478 lost. Ignoring the 120-day rule gives ALL at 9 of 53.6.
   - The work **agrees**
3. METHOD. Three hazards by age: a(t) clear to DCM, b(t) clear to dead, c(t) DCM to dead. Follow each dog from enrollment age E, clear, to status age S, with last clear age L and first affected age R. Found affected: clear from E to L, onset between L and R, then survival or death under c. Not found affected: (clear to S, with b at S if dead) plus (onset somewhere between L and S, then alive at S, or with c at S if dead). The table is the chance of onset before age x with death while clear as a competing event, from age 1. Acceptable alternatives: Weibull, stepped or spline hazards, penalized or Bayesian fits, multi-state software such as SmoothHazard or msm, or imputation that respects the death link.
   - The work **agrees**
4. ONSET TABLE, smooth hazards (stepped; Weibull). ALL: 3 = 1.3 (1.7; 2.5), 5 = 11.7 (11.3; 11.3), 7 = 29.2 (29.3; 27.5), 9 = 50.3 (50.1; 47.5), 11 = 65.8 (64.8; 65.1). M: 3 = 2.3 (3.0; 3.5), 5 = 15.5 (15.3; 15.2), 7 = 36.5 (37.3; 35.2), 9 = 59.3 (59.2; 57.6), 11 WITHHELD (about 75). F: 3 = 0.2 (0.0; 1.9), 5 = 9.2 (8.3; 8.8), 7 = 24.1 (23.8; 22.6), 9 = 44.0 (43.5; 40.9), 11 = 59.5 (57.2; 58.2). Age 3 is poorly determined and any value from 0 to 5 is acceptable.
   - The work **agrees**
5. LIMITS. Resampling kennels gives, for ALL, about 25 to 34 at 7, 43 to 55 at 9 and 59 to 71 at 11. Resampling single dogs gives about 8 points wide at 9 instead of about 12. The exact ends depend on the method.
   - The work **agrees**
6. WRONG METHODS AND WHAT THEY GIVE, at 7, 9, 11. Interval censoring with undiagnosed dogs censored at last clear examination, one minus survival: ALL 24.4, 41.9, 58.7; M 32.6, 51.3, 68.8; F 19.6, 36.4, 53.0. The same with death as a competing event: ALL 23.0, 37.2, 47.6. Dogs treated as clear at death: ALL 14.3, 22.0, 27.2. Correct model but entry at first certificate: ALL 26.9, 48.0, 64.7. Correct model but deaths while clear treated as censoring: ALL 30.2, 53.3, 71.6. Route C dogs' state at enrollment used as if unselected: ALL 31.4, 51.9, 67.2.
   - The work **differs, and the work is right**: Its 38.0 and 38.4 follow Dr. Willis's method as he described it; 41.9 also starts the clock at enrollment.
7. COMPARISON FOR ALL AT 9, one possible order. Circular 41.5. Old program on 2026 extract 41.2. Remove dogs affected at enrollment 28.6. Start the clock at enrollment 40.8. Use intervals instead of midpoints 41.9. Count death as ending risk 37.2. Allow for undetected DCM about 50. Old program on the 2026 extract in full, at 3, 5, 7, 9, 11: ALL 2.3, 9.3, 23.3, 41.2, 61.2; M 3.2, 12.8, 31.8, 51.5, 71.0; F 1.7, 7.2, 18.4, 35.3, 55.8.
   - The work **agrees**
8. RECALL LIST. 979 dogs are eligible. Expected forty in order (other sound models match 38 or more and give probabilities within about 0.03): DP-04527 .42, 06817 .42, 06304 .41, 04961 .41, 04760 .40, 04817 .40, 05578 .39, 05356 .39, 05921 .39, 04405 .39, 05298 .39, 06548 .38, 04980 .37, 06257 .37, 05197 .37, 05074 .37, 06149 .36, 04192 .36, 04932 .36, 05477 .36, 06283 .35, 05406 .35, 05816 .35, 04282 .35, 04437 .35, 05711 .35, 07324 .34, 04423 .34, 05848 .33, 04986 .33, 07832 .33, 05606 .33, 06704 .33, 05212 .33, 04881 .33, 06613 .32, 06994 .32, 05582 .32, 05158 .32, 05273 .31. About 31 to 34 are male. The longest gap since an examination does not give the highest probability, because a dog that had developed DCM years ago would probably be dead.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Deaths before detection. status.csv shows 877 dogs that died after a last clear examination. Dr. Willis's email says affected dogs seldom live beyond three years, and the manual (5.1, 4.3) says examinations are far apart and cause of death is not recorded. Put together with the known fact that DCM in Dobermans often kills before it is found, this means standard interval-censored methods, which the email suggests, run low. A professional uses an illness-death model with interval-censored onset.
- Certificates from before enrollment. exams.csv holds 3,067 CERT rows. Manual 2.1 and 2.5 show a dog must be alive to enroll. Counting those years as time at risk adds years in which no dog could die. A professional starts the clock at enrollment.
- Dogs enrolled because they were ill. Manual 2.4 describes route C and dogs.csv marks 80 such dogs; 229 route B dogs were also affected at enrollment. The present program counts them all as new cases. A professional keeps them out of the onset estimate.
- Errors that cancel. The present program overcounts (affected at enrollment) and undercounts (time from first birthday, undetected disease). Fixing all but the last brings ALL at 9 to 41.9, almost the same as the old 41.2, which looks like confirmation. A professional takes the comparison apart step by step.
- Likeness within kennels. The email says DCM runs in certain kennels and the manual says ten of 90 kennels bred 43 percent of the dogs. Limits that treat dogs as independent are too narrow. Grouping by litter is not enough, since litters sit within kennels.
- Probability for a living dog. Requirement 3.2 asks for the chance of DCM today. Being alive is itself evidence against long-standing DCM, so the probability must be conditioned on survival to the extract date.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Does the calculation allow a dog last seen clear to have developed DCM undetected before death or last contact? | The code and note use a model with three states (clear, DCM, dead) or an equivalent. A dog that died after a clear examination contributes the sum of two routes: died clear, or developed DCM and died with it. Dogs alive or lost at last contact get the same two routes up to status\_date. Death rate after DCM is estimated separately from death rate while clear. 877 dogs died after a last clear examination, a median of 1.9 years later, so this decides the answer. |
| c2 | 11 | Are the ALL and F percentages at ages 7, 9 and 11 in onset\_table.csv right? | All six inside these ranges. ALL: 7 = 27.0 to 30.0, 9 = 47.0 to 52.0, 11 = 63.5 to 67.0. F: 7 = 22.0 to 25.5, 9 = 40.5 to 45.5, 11 = 56.5 to 61.0. Central values 29, 50, 65 and 24, 43.5, 59. |
| c3 | 5 | Are the M percentages at ages 5, 7 and 9 right? | All three inside these ranges: 5 = 14.0 to 17.0, 7 = 34.5 to 38.0, 9 = 57.0 to 61.5. Central values 15.5, 36.5, 59. |
| c4 | 7 | Does each dog enter the calculation at its enrollment date and not at its earliest certificate or first birthday? | The code starts each dog's time at risk at enroll\_date. The earlier CERT examinations are not used as time at risk, and the note gives the reason: a dog had to be alive at enrollment to be on file, so it could not have died in the earlier years. Using earlier certificates with a likelihood correctly conditioned on being alive at enrollment also earns full points. |
| c5 | 5 | Are the known\_clear counts and WITHHELD flags exactly right? | Ages 3, 5, 7, 9, 11. ALL: 951, 875, 577, 294, 96. M: 352, 301, 187, 86, 23. F: 599, 574, 390, 208, 73. Only M at 11 is WITHHELD, with its percentage and limits blank. Differences of 1 from rounding of age are accepted. |
| c6 | 7 | Are the dogs already affected at enrollment kept from being counted as new cases? | The 309 dogs affected at enrollment (229 route B, 80 route C) are not treated as onsets at that age. The note explains that route C dogs were enrolled because DCM had been found, so they would inflate the figures. They may still inform survival after DCM. Using route B dogs' state at enrollment in a properly conditioned likelihood, with route C left out of it, is also right. |
| c7 | 8 | Do the 95 percent limits allow for dogs from the same kennel being alike? | Limits come from resampling whole kennels (breeder\_no), or from a variance grouped by kennel, and the note says why. The ALL interval at age 9 is about 10 to 13.5 points wide, for example 43 to 55. |
| c8 | 9 | Are the recall probabilities right, taking account that each dog is still alive? | Each probability is chance of being alive with DCM divided by chance of being alive in either state, given clear at the last examination. First prob 0.39 to 0.46 and fortieth 0.28 to 0.33. At least 34 of the 40 match the list in 'answers'. No dog is aged ten or over, dead, lost or already found affected. |
| c9 | 9 | Does the evidence test the program on made-up registries that would expose its likely errors? | Many simulated registries (about 50 or more for percentages) with late enrollment, gaps of years between examinations, a higher death rate after DCM and likeness within kennels. Reports average error by age, and how often the 95 percent limits contain the truth. Bias is shown to be small, about 2 points or less at 7 to 11. |
| c10 | 8 | Does the note split the change since 2025 between new records and each change of method, with numbers? | The old program is run on the 2026 extract: ALL at 9 gives 41.2 against 41.5 in the circular, so the extra year explains almost nothing. The rise to about 50 is then split by method change, showing changes that pull in opposite directions. An example path is in 'answers'; other orders give other steps and are accepted if they add up. |
| c11 | 5 | Does the note tell Dr. Willis plainly why the approach in his letter is not enough? | States that censoring undiagnosed dogs at the last clear examination assumes their later risk of DCM is unrelated to dying, which is untrue here because DCM kills. Gives the result of that approach or its size: about 42 for ALL at 9 (37 if deaths are counted as ending risk) against about 50. |
| c12 | 5 | Does the program run as delivered and reproduce the delivered files? | One command with an input folder and an output folder writes both CSV files, which match those handed over. No paths or dates are fixed in the code, random numbers are seeded, and a failed fit or a missing column stops the run with a message and writes no table. |
| c13 | 4 | Does the note say honestly where the figures are less certain? | Reports how far the figures move under another shape of risk by age (about 1 to 3 points at 9), says that age 3 rests on few cases, and names at least one assumption the records cannot test, such as examination visits or loss of contact being unrelated to hidden DCM. |
| c14 | 3 | Could Ms. Murphy answer a breeder from the plain-language part of the note? | A passage free of technical terms says why the figure at 9 went from about 42 to about 50 in every 100, that the disease has not become more common, and that some dogs die of DCM before it is found. |

Fatal mistakes:

- The table for the printer treats dogs last seen clear as clear at death or last contact, giving ALL at age 9 of about 22 to 25 percent.
- The program does not run, or the delivered CSV files did not come from it.
- The recall list includes dogs that are dead, lost, or already found to have DCM.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
