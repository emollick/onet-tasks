# Validate and rebuild a lead pipe model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21837

> **O\*NET task:** Test, validate, and reformulate models to ensure accurate prediction of outcomes of interest.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test whether a model that predicts lead water lines works on unchecked houses, rebuild it, and answer the city's three questions from it. |
|:---|:---|
| Employer (invented) | Burnt Fork Water Group, Atlanta, GA |
| To hand over | Three-page Word memo, scored CSV of 6,838 service lines, and Python script |
| Time a person needs from scratch | **23 hours** (three estimates: 22, 23, 24) |
| Left for a person after the AI | **25 minutes**, so 98.2% of a person's time is saved (three judges: nothing, 25 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#tolliver-lead** · Burnt Fork Water Group · Tuesday, May 12, 2026
>
> **Stephanie McDonald** 8:52 AM  
> morning. need you on Tolliver today and tomorrow, pls drop whatever else
>
> **Stephanie McDonald** 8:53 AM  
> Minh built a model in April that says which water service lines are lead. he's on leave till August so it's yours now. Anna Morris at the city wants to know how well it'll do on houses nobody has checked, before she puts it in front of council. fair question and I don't have an answer
>
> **Stephanie McDonald** 8:55 AM  
> so: test it properly. if it holds up, say so and show me why. if it doesn't, rebuild it and give me one that does. her email from last night is in the folder, she wants 3 things out of it: the count, the 400 digs, the letters
>
> **Amanda Lee** 9:01 AM  
> fyi I have galvanized, don't worry about those. folder has the April 17 extract, the visit log, the GIS log, last year's random draw, Darnell's field procedures, the data dictionary, and Minh's script + scores + writeup
>
> **Stephanie McDonald** 9:20 AM  
> back, 5 min between calls. what I need by end of day Thursday:
>
> 1. a Word memo, 3 pages max, written to me but so I can forward it to Anna as is. how Minh's model does on unchecked houses, what you changed and why, and your answers to her 3 questions. she's a utility director, not a stats person, but one of her council members is
> 2. `tolliver_scores_v2.csv`, one row for every line not yet field verified: `line_id`, `p_lead` (your probability it's lead), `action` (`dig`, `letter` or `hold`). exactly 400 digs
> 3. the Python script that makes the csv from the files in the folder, so Minh can pick it up when he's back
>
> **Stephanie McDonald** 9:21 AM  
> if there's anything Anna should know before June 2 that she didn't ask about, put it in the memo. don't make me find it in the code
>
> **Stephanie McDonald** 9:22 AM  
> can't reach Joshua this week and I'm in Macon till Thursday night, so make the calls you need to make and tell me what they were. thx 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-11\_morris\_what\_we\_need.eml](inputs/2026-05-11_morris_what_we_need.eml) · email, 2 KB
- [data\_dictionary.xlsx](inputs/data_dictionary.xlsx) · Excel workbook, 9 KB
- [field\_verification\_procedures.pdf](inputs/field_verification_procedures.pdf) · PDF, 4 KB
- [field\_verifications.csv](inputs/field_verifications.csv) · CSV table, 223 KB
- [gis\_edit\_log.csv](inputs/gis_edit_log.csv) · CSV table, 423 KB
- [lead\_model\_v1.py](inputs/lead_model_v1.py) · Python code, 3 KB
- [lead\_model\_v1\_scores.csv](inputs/lead_model_v1_scores.csv) · CSV table, 338 KB
- [lead\_model\_v1\_summary.docx](inputs/lead_model_v1_summary.docx) · Word document, 37 KB
- [random\_draw\_2025.xlsx](inputs/random_draw_2025.xlsx) · Excel workbook, 26 KB
- [service\_lines\_2026-04-17.csv](inputs/service_lines_2026-04-17.csv) · CSV table, 1.0 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [january\_letters\_to\_recheck.csv](output/january_letters_to_recheck.csv) · CSV table, 43 KB
- [tolliver\_lead\_memo.docx](output/tolliver_lead_memo.docx) · Word document, 132 KB
- [tolliver\_lead\_model\_v2.py](output/tolliver_lead_model_v2.py) · Python code, 19 KB
- [tolliver\_scores\_v2.csv](output/tolliver_scores_v2.csv) · CSV table, 147 KB

tolliver\_lead\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="tolliver_lead_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="tolliver_lead_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Stephanie, Minh's model doesn't hold up on houses nobody has checked, so I rebuilt it. The new one does hold up. The memo (3 pages, ready to forward), the scores file and the script are done.
>
> **Call Anna about this first:** about 230 homes (range 185 to 285) that got a "not lead" letter in January probably do have lead. The City cleared 744 of those 1,803 homes by looking in the meter box only. At those homes the meter fitting had been replaced, with 24 inches of new copper on each side, so the crew saw copper whatever lay beyond it. Three have since been dug and were clear. I listed the other 741 in an extra file so she can act on them.
>
> **Why the April model looked good:** the City updates its pipe record after each visit, so the model was being tested with the answers already in the data. On last year's random draw, using only what the City knew beforehand, it caught 5 of 41 lead lines. The new one caught 28.
>
> | Anna's question | April write-up | Now |
> |---|---|---|
> | Lead lines left | 440 | About 1,100 (900 to 1,400) |
> | Lead in the 400 digs | 384 | About 320 if all 400 can be dug |
> | "Not lead" letters | 6,398 | 5,033, about 1 in 65 wrong |
>
> **Owner signatures put the digs at risk.** The yard-side hole needs the owner's signature, and most homes on the dig list look like rentals, where owners signed only 24% of the time last year. To get 400 signed, Darnell would have to ask about 850 owners, and would find about 280 lead lines. I'd give council 280 unless the City finds another way in.
>
> **Calls I made:**
> - **January homes:** the 741 are reported separately, because the City counts them as verified. They are not in the 1,100 or the scores file.
> - **Count:** 1,100 is the average of three estimates. The scores file alone adds up to 1,043.
> - **Dig list:** it is ranked on chance of lead only, not on who is likely to sign.
>
> **Questions for Anna:**
> - Is she comfortable with the last 291 letters? Those homes have a 10% to 19% chance of lead. I included them because she asked for as many as the promise allows. Stopping at 10% means 4,742 letters, about 1 in 150 wrong.
> - Does the state accept a model as grounds for a "not lead" letter? I couldn't check that, and she should know before mailing.
>
> Amanda should see the 131 letter homes with galvanized on the City record before they go out. The memo has no "From" line, so add one before you forward it.
>
> Files are in output/:
> - tolliver_lead_memo.docx
> - tolliver_scores_v2.csv
> - tolliver_lead_model_v2.py
> - january_letters_to_recheck.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reproduces both data files exactly, the rebuilt model holds up on unchecked homes, and all three questions are answered. The faults are small or already disclosed, and would not change the count, digs or main decisions.
- **25 minutes** (counts). The rebuilt model is sound, its figures reproduce, and all three questions are answered. Before forwarding, two short memo changes are needed so the City doesn't overpromise on the letters or contradict its own records.
  - Tell the City that 109 homes due a "not lead" letter are listed as lead in its own records, and recommend holding or checking them before mailing. (15 minutes)
  - Reword the front-page claim that the letters meet the 1-in-50 promise "with a margin", because field checks found slightly more than 1 in 50 wrong. (10 minutes)
- **45 minutes**. The rebuilt model is sound, the script reproduces the scores file exactly, and all three questions are answered. The memo needs a few sentences corrected or added before the City mails letters or budgets digging from it.
  - Reword the claim that the 5,033 letters sit safely inside the 1-in-50 promise; field checks found slightly over 2% lead, so say it is expected, not assured. (15 minutes)
  - Tell Anna that 109 homes due a "not lead" letter are listed as lead on the City's own record, and advise checking or holding those letters. (15 minutes)
  - Split the 741 doubtful January homes by risk, saying 287 hold about one lead line together, so digging there (about \$139,000) can wait or be dropped. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the 5,033 letters sit inside the 1-in-50 error promise "with a margin". Its own field checks in that range found 2.1% and 2.3% lead. The expected error is about 1.5%, but the promise is not assured; this is admitted only on page 3. *(reasoning or advice)*
2. 109 homes due a "not lead" letter are listed as lead on the City's own record, and their average risk is about 4.5%. The memo flags 131 galvanized homes but never mentions these, so the City could contradict its own records unawares. *(missing)*
3. The memo advises correction letters and \$359,000 of digging for all 741 doubtful January homes. It never says 287 of them score under 2% and together hold about one lead line, so roughly \$139,000 would find almost nothing. *(reasoning or advice)*

Slips that would do no harm:

1. Owner sign-up rates of 77% and 24% leave out 25 homes where the crew did a neighbor instead. Counting them gives about 73% and 22%, so about 900 owners must be asked, not 850. Expected lead barely changes. *(fact or figure)*
2. The memo says the City's "Lead" records were right 46% of the time before visits. That counts meter-box checks the memo itself calls unreliable. On reliable results the records were right about 62% of the time. *(fact or figure)*
3. The memo and script notes say pipe age comes from each line's own ledger year. The code uses the block's middle year for every line, and a line's own year only triggers a flag on 73 lines. *(fact or figure)*
4. The 1,252 test lines are described as visited for reasons unrelated to lead risk. Seventeen also had a customer-complaint visit, and 13 of those were lead. Removing them changes the results only slightly. *(fact or figure)*

The verdict: A strong rebuild: it shows why the April model fails, gives a sound count and dig list, and uncovers about 230 wrongly cleared homes. But it oversells the safety of the \"not lead\" letters and omits that 109 recipients are recorded as lead.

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
| What it does best | It finds both hidden data faults, rebuilds and fairly tests the model, and warns that about 230 January letters are probably wrong. | It finds why the April model looked good, proves it on the random draw, and uncovers about 230 wrongly cleared January homes. | It finds both hidden data faults, rebuilds and fairly tests the model, and warns that about 230 January "not lead" letters are probably wrong. |
| What holds it back | It says the letters meet the 1-in-50 promise "with a margin", while its own field checks showing 2.1% and 2.3% appear only on page 3. | It says the letters meet the 1-in-50 promise "with a margin", though its own field checks ran slightly over and appear only on page 3. | It tells Anna the letters meet the 1-in-50 promise "with a margin", while its own field checks of 2.1% and 2.3% appear only on page 3. |
| Why this grade | All three questions get usable answers, and the script reproduces the scores file exactly. It catches problems many professionals would miss, including wrong January letters and unsigned dig forms. The overconfident letter claim is real but disclosed and easily fixed. | It answers all three questions with a tested, reproducible model and catches hidden data faults many professionals would miss. The letter promise is overstated and some record conflicts go unmentioned, but the memo is usable and mostly candid. | It answers all three questions with tested numbers, and the script reproduces the scores file exactly. It catches problems many professionals would miss. The letter promise is oversold and some record conflicts go unmentioned, but both are easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the script on inputs/ with --validate: it finishes in under a minute and both CSVs match the submission byte for byte.
- Scores file: 6,838 rows, one per unverified line, 400 dig / 1,405 hold / 5,033 letter. Correct.
- Count estimates (1,043 / 1,083 / 1,154, range 935-1,390) and the random-draw frame of 7,270 reproduce.
- April model claims (5 of 41 on the draw, about 210 in its top 400, about 1 in 8 letters wrong) reproduce. The chart bars and bracketed counts match my rebuild.
- GIS record rollback: no tap-card-scan edit falls after a first visit, so restoring the pre-visit record is sound.
- QA re-digs: pit saw 13 of 75 lead lines on changed setters and 36 of 38 on original setters. Matches the memo.
- January letters: 1,803 total, 744 pit-only on changed setters, 3 since potholed clear, 741 left, about 232 expected lead (185-284). Matches.
- Model calibration by setter, occupancy, record, program, neighborhood and tap decade shows no serious bias.
- Forest and boosted trees on the same holdout gave AUC 0.948 and 0.951 against 0.959, which supports 'ranked no better'.
- W-31 signature rates recomputed from all 420 draw dispositions: the memo's denominator leaves out 25 substituted homes.
- Letter error bound recomputed with the memo's own count uncertainty: the upper bound goes past 2%.
- Costs and crew-days (\$194,000, \$359,000, 57-80 days) are correct. The memo is 3 pages and legible.

Inspector 2:

- Ran tolliver\_lead\_model\_v2.py with --validate on inputs/: finished in 46 s and reproduced both CSVs byte for byte, along with the memo figures it prints.
- Scores file: 6,838 unique lines, exactly the verified = N set; 400 dig, 1,405 hold, 5,033 letter; the digs are the top 400 scores. Correct.
- Method: rewinding the City record to before the first visit, dropping pit visuals at changed setters, and leaving the whole random draw out of the test are all sound and done as described.
- Random-draw test: 305 of 420 readable, 41 lead; April model finds 5, rebuilt model finds 28; AUC 0.83 and 0.96. Confirmed.
- Chart: recomputed the April panel bins (695/427/27/0/16/87) and lead shares, and checked the rebuilt panel against the script output. Both match.
- Count: 1,043 / 1,083 / 1,154 and the 935 to 1,390 range reproduce; the draw frame rebuilds to 7,270.
- January letters: 1,803, 744 and 741 confirmed; QA miss rate 62 of 198 gives 232 (185 to 284). The three later potholes were clear.
- Forest and boosted trees on similar features scored AUC about 0.95 on the draw, consistent with the memo's claim that they ranked no better.
- Costs and crew-days (\$194,000, \$359,000, 57 to 80 days) are arithmetically right.
- Pre-visit record accuracy: 46% on latest-visit labels, 62% on the memo's own reliable labels.
- Letter list checked by City record: 131 Galvanized (flagged in the memo) and 109 Lead (not flagged).
- Signature rates recomputed with the 25 substituted homes counted as unsigned: 73% and 22%, against the memo's 77% and 24%.
- All three page images: readable, no overlaps, within the 3-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SETTING. 9,260 lines, 2,422 verified, 6,838 not. Minh's model calls 440 lead and 6,398 non-lead, and claims AUC 0.975 and 384 lead lines in the top 400. HOW THE ANSWERS WERE REACHED. (1) Restore the pre-visit record from the edit log. (2) Label each visited line from its pothole if it has one, otherwise from the pit visual, allowing for the chance the pit missed lead (83% miss at changed setters, 5% at original ones). (3) Fit a model on age, neighborhood, main, record, size, value and owner occupancy, without the rule on houses built from 1987. (4) Shift the probabilities to match the 2025 random sample: 369 homes, substitutes excluded, with the same allowance for misses, and predictions made with the home's own block held out. (5) Add up the probabilities. COUNT. About 1,100, 95% range about 890 to 1,320. Other sound methods gave 1,084 to 1,182 (random forest, boosted trees, potholes only, no record field). A direct estimate from the random sample by neighborhood age, corrected for misses, gives 1,123. WHERE WRONG PATHS LAND. 440: Minh's count. 740 to 835: raw random-sample rate. 830 to 930: record fixed but pit visuals believed. 1,200 to 1,330: record and pit visuals fixed but not adjusted to the random sample. Counting lines above 0.5 instead of adding up probabilities is also wrong, though it can land near the right total. BY AREA. Almost all the lead, about 1,030 of 1,100, is in Depot District, Mill Village, College Hill, Westside and Fairground. Oak Grove and Sunset Park together have about 60. The seven newer neighborhoods have close to none. MINH'S MODEL TESTED. With the random-sample homes out of training and their pre-visit records used, AUC is about 0.81 and it flags 6 of 42 known lead lines. If his method is also retrained on pre-visit records, AUC is about 0.86 and it flags 13 of 42. Within the five old neighborhoods it is little better than chance (0.52 to 0.61). The rebuilt model scores about 0.95 to 0.97 overall and 0.84 in the old neighborhoods. The overall AUC is high because new neighborhoods are easy. A worker who points that out deserves credit for it under c3. DIGS. About 310 lead lines expected in 400, with 285 to 340 a fair range. Sound lists are about two thirds lines with changed setters. A list where only 10% to 25% have changed setters shows that the pit visual problem was not fixed. Every line on Minh's top 400 has a lead record, and only about 230 of them would be lead. LETTERS. Lowest-scoring 4,600 lines: expected wrong about 0.5%, 0 lead found in about 259 random-sample homes, one-sided 95% upper limit about 1.2%. Lowest 4,800: about 0.8%, 1 in 267, upper limit about 1.8%. Lowest 5,000: about 1.5%, 4 in 277, upper limit about 3.3%. Counts vary a little by method. A smaller number than 4,200 is safe but leaves owners on filters for no reason. JANUARY LETTERS. 1,135 lines have been cleared by pit visual alone, 741 of them with changed setters, and 481 of those are in the five old neighborhoods. Applying the miss rate gives about 235 lead lines among them. Nearly all had letters in January. CHECK ADDRESSES. The lines in c5 and c11 were picked because every sound rebuild agreed on them. ACCEPTABLE ALTERNATIVES. Any model type. Using only potholes, or dropping pit visuals at changed setters, instead of modeling the miss rate. Dropping the pipe record loses half the points on c2 only. Including the complaint re-digs in the miss rate gives about 14% found at changed setters and is acceptable, though those homes were not chosen at random. Action can be hold for any line that is neither dig nor letter.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Overwritten record. service\_lines shows record\_material as it is today. gis\_edit\_log shows City GIS changed it to the crew's finding days after each visit. Unvisited lines have no such update, so the model's best field works in testing and fails in use. Handling: rebuild the pre-visit value from the log. Keep the 2022 tap card scan edits, which came before any visit.
- Misleading visits. The field procedures say a pit visual sees 10 to 14 inches of pipe. The data dictionary says changed setters have 24 inches of new copper each side. Together they mean lead is hidden at those homes. The QA re-digs, taken at random from all pit visuals, measure it: 13 of 75 found, against 36 of 38 at original setters. A model trained on the raw results learns that a changed setter means no lead and steers digs away from those homes. Handling: use only potholes at changed setters, or model the miss rate.
- Visited homes are not typical. Targeted and complaint digs went to likelier homes, partly because of high water samples that are not in the files. Only the 2025 random draw is representative. Handling: test on it and set the overall level from it.
- The random sample has its own flaws. Only 19% of drawn homes without owner occupancy got a pothole, against 71% of owner-occupied ones. The rest got a pit visual, no result (26) or a neighbor (25). Handling: go back to the drawn list, drop the substitutes, and correct pit-only results. Taking either the raw rate or potholes alone gives about 740 to 835, which is too low.
- New houses on old lines. 304 unverified houses in the five old neighborhoods were built in 1987 or later, and more than a third still have lead. The script zeroes them. The visit log shows 49 lead lines among 171 such houses already checked. Handling: remove the rule.
- The letter promise against the wish to send as many as possible. The model alone supports about 5,100 letters at an expected 2% wrong, which leaves no margin. In the random sample that cutoff had 4 lead lines in about 280 homes, with an upper limit above 3%. Handling: stop at about 4,600 to 4,800, where the sample supports the promise, and explain the trade-off.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Memo shows that Minh's main field, the city pipe record, was overwritten with the dig result after each visit. | Says record\_material was edited after the field visit to match what the crew found, shows it with figures from the GIS edit log or an equivalent comparison, and says the 0.975 AUC or 97% accuracy is therefore not real. Reference figures: about 1,340 verified lines were changed this way. Of verified lead lines, 92% now say Lead on the record, against 29% before the visit. |
| c2 | 5 | The rebuilt model uses each verified line's pipe record as it stood before its first visit. | Memo or script restores the old value from gis\_edit\_log.csv: the old\_value of the first record\_material edit made on or after the line's first visit. Edits made before the visit, such as the 2022 tap card scan, are kept. |
| c3 | 8 | Memo reports how Minh's model does on the 2025 random sample, with those homes kept out of training. | Gives a result on random-sample homes held out of training and scored with the record as it was before the visit. Expected: AUC about 0.74 to 0.88, or the model catches well under half of the lead lines (about 6 to 13 of about 42). Says plainly that the model fails on unchecked houses. |
| c4 | 11 | Memo finds that pit visuals miss most lead lines where the meter setter was changed. | Compares pit visuals with the later QA re-digs and splits by setter. Expected: where the setter was changed the pit visual found 13 of 75 lead lines (about 17%). With the original setter it found 36 of 38 (about 95%). Gives the reason: the 2009 to 2013 project put 24 inches of new copper on each side, and the crew sees only 10 to 14 inches. |
| c5 | 8 | The dig list includes the 12 check addresses that only a properly corrected model ranks high. | In the CSV, at least 9 of these 12 lines have action = dig: SL-11304, SL-11423, SL-11730, SL-12985, SL-13936, SL-15924, SL-16174, SL-17064, SL-17478, SL-18440, SL-18722, SL-18867. All have lead. Sound rebuilds put all or nearly all of them in the top 400. Minh's model has none of them there. |
| c6 | 6 | Memo says verified homes are not typical, and sets the model's overall level from the random sample. | Explains that crews went to homes more likely to have lead (the Targeted 2023 and Complaint programs), so a model trained on them runs high. Adjusts or calibrates the probabilities to the 2025 random sample, or weights to the same effect. The uncorrected total is about 1,200 to 1,330. |
| c7 | 11 | The memo's single number for lead lines left among the 6,838 unverified lines is close to right. | A number from 980 to 1,190. The reference answer is about 1,100. It should agree with the sum of p\_lead in the CSV to within about 5%. |
| c8 | 7 | Memo gives an honest range around the count and says what it covers. | Low end between 800 and 1,020 and high end between 1,180 and 1,420. The reference 95% range is about 890 to 1,320. Says the range reflects the small random sample (about 40 lead lines found) and the uncertain pit visual miss rate, or resamples both. |
| c9 | 6 | The random sample is used correctly: substitutes left out, and pit-only results not taken as proof of no lead. | Does both. (1) Leaves the 25 neighbor substitutions out of the sample. (2) Notes that 139 of the 369 completed homes got only a pit visual because the owner did not sign, and corrects for what those visits miss. A raw rate of 10.8% to 12.2%, or 740 to 835 lines, must not be given as the answer. |
| c10 | 8 | Letters go as far as the evidence supports at 1 wrong in 50, with the risk stated. | The CSV has 4,200 to 4,950 rows marked letter. The memo gives the expected share wrong (about 0.2% to 1.5%) and also an upper limit from checking the same cutoff on random-sample homes: about 0 or 1 lead lines in 235 to 270 homes, upper limit roughly 1.2% to 2.1%. |
| c11 | 5 | No letter goes to newer houses in the old neighborhoods that still have their old lead line. | None of these 10 lines is marked letter: SL-10573, SL-12252, SL-12804, SL-12937, SL-14271, SL-14390, SL-15266, SL-16991, SL-17488, SL-18801. All were built in 1995 or later, sit in pre-1950 neighborhoods and have lead. The ban applies to when the pipe was laid, not when the house was built. Minh's script scores them all zero. |
| c12 | 7 | Memo warns that many homes sent not-lead letters in January probably do have lead. | Says that of the 1,803 homes that got January letters, those cleared only by a pit visual at a changed setter are not safely cleared. Estimates about 160 to 300 lead lines among them (reference about 230). Tells Anna to act, for example re-dig or send a correction. The riskiest group is about 480 homes in the five old neighborhoods. |
| c13 | 4 | Memo tells Anna a realistic number of lead lines to expect from the 400 digs. | Expects 285 to 340 of 400 (reference about 310), matching the sum of p\_lead over the rows marked dig. Minh's figure of 384 is replaced. |
| c14 | 5 | Anna could act on the memo without help from a statistician. | The three answers come first, each with its number. Any technical term is explained in plain words where it first appears. The choices made without Joshua or Stephanie are stated with reasons. Three pages or fewer. |

Fatal mistakes:

- Tells Stephanie or Anna that Minh's model holds up, or gives about 440 as the number of lead lines left.
- Marks more than 5,600 lines as letter. At that level more than 1 in 25 letters would be wrong, double the promise made to council.
- The CSV cannot be used: missing, without line IDs or probabilities, or covering far fewer than the 6,838 unverified lines.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
