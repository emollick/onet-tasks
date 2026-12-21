# Devise a chloramine ageing test for gaskets

[All jobs](../../../README.md) › [Science](../../README.md) › [Materials Scientists](../README.md) › demanding assignment for O\*NET task 9089

> **O\*NET task:** Devise testing methods to evaluate the effects of various conditions on particular materials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Devise a test method and working spreadsheet to show how long a rubber pipe gasket keeps its sealing force in chloraminated water, with a note to the boss. |
|:---|:---|
| Employer (invented) | Ruffner Seal & Gasket Company, Birmingham, AL |
| To hand over | Word test method, Excel workbook and one-page Word note |
| Time a person needs from scratch | **48 hours** (three estimates: 42, 48, 50) |
| Left for a person after the AI | **1 hour 50 minutes**, so 96.2% of a person's time is saved (three judges: 1 hour 45 minutes, 1 hour 50 minutes, 2 hours) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Bradley, Technical Director <d.bradley@ruffnerseal.com>  
> **To:** Abebe Black, Materials Scientist <a.black@ruffnerseal.com>  
> **Date:** Tuesday 20 January 2026, 12:52  
> **Subject:** Test method for Locust Fork - need this from you
>
> Abebe,
>
> Between meetings so this is quick.
>
> Locust Fork want to see how we would show that RS-8 gaskets in E-6127 keep enough sealing force in chloraminated water for the life we claim. Joseph Espinoza's letter is in the folder. We have no method for it, so I need you to devise one. It has to run on the kit we have, start when Marvin says it can, and give us an answer in time for their August date.
>
> Helen's pilot is done and nobody is repeating it. Memo and numbers are in the folder, along with Anthony's joint sheet, the lot check, the 2023 heat ageing report, Marvin's register and the email thread on dates.
>
> What I need from you:
>
> 1. The test method, CTM-041, rev A draft, in Word, laid out per QP-07. Helen and Marvin should be able to run it without coming to find you. It also goes to Joseph's panel, so it has to stand up to people who know the subject.
>
> 2. The workbook that goes with it, CTM-041.xlsx. How you picked the conditions, with the working. Which lot and jig goes in which tank. Reading dates. And a results sheet where Helen types in her force readings and it works out the answer Joseph is asking for. Put some made-up readings through it so I can see it work, clearly marked as made up.
>
> 3. A note to me in Word, one page at most. What you are proposing, what you expect it to show given what we know today, what we should tell Joseph we are going for, and anything you need me to decide. Gary wants a reply on his 125 question as well, so put two lines in I can forward.
>
> I need all three by Friday 30 January so I can read them over the weekend before they go to Joseph. I'm in Mobile Wednesday and Thursday and won't be picking up much, so make the calls you need to make and tell me what you assumed.
>
> Thanks  
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LFRWA\_letter\_2025-12-11.pdf](inputs/LFRWA_letter_2025-12-11.pdf) · PDF, 5 KB
- [QP-07\_company\_test\_methods.docx](inputs/QP-07_company_test_methods.docx) · Word document, 37 KB
- [RE\_lab\_availability\_and\_dates.eml](inputs/RE_lab_availability_and_dates.eml) · email, 3 KB
- [RS-8\_joint\_data\_sheet.pdf](inputs/RS-8_joint_data_sheet.pdf) · PDF, 88 KB
- [TR-23-018\_E-6127\_heat\_ageing.pdf](inputs/TR-23-018_E-6127_heat_ageing.pdf) · PDF, 91 KB
- [lab\_register\_LR-12.xlsx](inputs/lab_register_LR-12.xlsx) · Excel workbook, 10 KB
- [lot\_check\_25-171.xlsx](inputs/lot_check_25-171.xlsx) · Excel workbook, 9 KB
- [pilot\_25-198\_memo.docx](inputs/pilot_25-198_memo.docx) · Word document, 37 KB
- [pilot\_25-198\_readings.xlsx](inputs/pilot_25-198_readings.xlsx) · Excel workbook, 31 KB
- [pilot\_jar\_residual\_log.csv](inputs/pilot_jar_residual_log.csv) · CSV table, 29 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CTM-041.xlsx](output/CTM-041.xlsx) · Excel workbook, 151 KB
- [CTM-041\_rev\_A\_draft.docx](output/CTM-041_rev_A_draft.docx) · Word document, 244 KB
- [Note\_to\_Denise\_CTM-041.docx](output/Note_to_Denise_CTM-041.docx) · Word document, 38 KB

CTM-041\_rev\_A\_draft.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CTM-041_rev_A_draft.docx, page 1" width="300"></a>

Note\_to\_Denise\_CTM-041.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Denise_CTM-041.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> The test method, the workbook and your one-page note are done. **I recommend we tell Joseph we are going for Class 30 in August, not Class 50.**
>
> In the loosest fit on Anthony's drawing, the gasket must still have 48% of its starting force at the end of life. Reworking Helen's pilot, this is what I expect:
>
> | Class | Force left, best estimate | Chance of showing it at Joseph's 95% confidence |
> |---|---|---|
> | 30 years | about 61% | about 3 in 4 |
> | 50 years | about 51% | about 1 in 10 |
>
> Helen's 72% leaves out ordinary relaxation, and her jars ran low on chloramine between refills. The chances come from my own simulation, so treat them as a guide.
>
> **The test:**
> - It uses all six lots for 24 weeks, at 50, 60 and 75 °C and a steady 4.0 mg/L.
> - We load on 24 and 26 February. The last reading is 13 August, one day inside Christine's limit.
> - It uses all three working chloramine pump heads, so losing one would mean no answer in August.
>
> **For you to decide:**
> 1. Are you happy with Class 30 as the target? Gary has told Joseph to expect 50, so that needs correcting before the panel meets on 10 February.
> 2. Do we ask the panel to confirm that the claim covers any future lot, not just the average lot? I used the stricter reading. The average-lot reading would lift our Class 30 chance to about 9 in 10.
> 3. May Anthony look at a slightly taller sealing bulb as a route to Class 50? More test time alone is unlikely to get us there.
>
> **Before 20 February:**
> - Marvin needs to confirm that the chloramine pump makes its own feed unattended and shows when it has stopped.
> - Marvin also needs to find us a calibrated thermometer, as none is on the register.
> - Helen needs to name the buffer and platen lubricant she used in the pilot.
>
> **Before anything goes to Joseph:**
> - The note is for you only.
> - The Conditions sheet in the workbook shows our chances of passing each class, so decide whether you want him to see that.
> - The sheets with red tabs marked EXAMPLE hold made-up readings. They come out as Class 30 yes, Class 50 no, but that is not a forecast.
>
> Gary's two lines are in the note.
>
> Abebe
>
> Files are in output/:
> - CTM-041_rev_A_draft.docx
> - CTM-041.xlsx
> - Note_to_Denise_CTM-041.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The test plan, dates and Class 30 advice are sound and usable. But expert reviewers will see the method, and a few statements are wrong, the confidence sum is slightly generous, and the workbook can wrongly reject a good run.
  - Make the workbook follow the method's own pass/fail rules: one high chlorine reading, an early out-of-range day, or a missing specimen must not block or fail the answer. (40 minutes)
  - Correct the 95 % confidence sum so it allows for having only three control specimens per temperature, then update the example results and the method's wording. (35 minutes)
  - State in the method that the hottest tank covers about 23 years of chloramine attack, reaching 30 years' loss only when oxidation is counted too. (10 minutes)
  - Add the 14 August hardness reading to the dates sheet and method, and correct the note's claim of a day in hand. (10 minutes)
  - Correct the statement that no pilot data enters the result, since the small correction for chloramine strength uses a pilot figure. (5 minutes)
  - Remove or reword the line for Gary comparing 38 % with 48 %, because the two figures were measured differently. (5 minutes)
- **1 hour 50 minutes** (counts). The test design, main figures and Class 30 advice are sound. But the workbook can wrongly reject a good run, and the method makes claims that the customer's expert panel could disprove. All are short repairs.
  - Correct the workbook's pass/fail checks so one odd chlorine reading, an early out-of-range day or an allowed missing specimen no longer gives a wrong or permanently unfinished answer. (50 minutes)
  - Correct two statements to the panel: the hottest tank covers about 23 years of chloramine attack, not 30, and one pilot figure does enter the result. (15 minutes)
  - Allow in the 95% confidence sum for having only three control specimens per temperature, then update the live and example sheets and the method's wording. (35 minutes)
  - Add the final hardness reading on 14 August to the dates, assign someone to it, and correct the claim of a day in hand. (10 minutes)
- **2 hours**. The test plan, dates and Class 30 advice are sound. But the workbook can wrongly reject a good run, and a few statements and one calculation would not survive the customer's chemist and statistician.
  - Make the workbook's pass/fail checks follow the written method: repeat a high chlorine reading before failing, judge time out of range over the full run, accept 33 specimens. (40 minutes)
  - Add the missing uncertainty from the three-jig control results to the 95 % confidence sum, then update the example results and the method's wording and figures. (50 minutes)
  - State in the method and workbook that the hottest tank covers only about 23 years of chloramine attack, reaching 30 years only when oxidation is counted too. (15 minutes)
  - Add the 14 August hardness reading to the dates sheet and method, and correct the note's claim that a day is left before the deadline. (10 minutes)
  - Correct the statement that nothing from the pilot enters the result, since one pilot figure is used to adjust the chloramine rates, and give its small effect. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The method says the hottest tank reaches the chemical loss expected in 30 years. That is true only with oxidation added in. For chloramine attack, the main cause in service, it covers about 23 years, and the method does not say so. *(reasoning or advice)*
2. The workbook fails the whole run on a single weekly total chlorine reading more than 0.3 mg/L above monochloramine. The method says to check the feed and reject the run only if it happens twice running. *(does not work)*
3. The limit on time with chloramine out of range is judged on the days logged so far. One bad Monday reading makes the week 8 answer say 'run not valid', although the same data pass over the full run. *(does not work)*
4. If a second steel jig is rejected, the method says to run one specimen short. The workbook still waits for all 34 starting forces, so its answer stays 'provisional' for good. *(does not work)*
5. The 95 % confidence sum ignores how uncertain the three-jig control results are, though the method says they are allowed for. The bound is slightly too favourable: 0.520 instead of about 0.515 in the example. The panel's statistician will check this. *(reasoning or advice)*

Slips that would do no harm:

1. The note and message say the last reading is 13 August with a day in hand. Hardness samples pulled that day must stand 24 hours, so a required reading falls on 14 August, the deadline. The dates sheet omits it. *(fact or figure)*
2. The method tells the panel that no pilot reading enters the result. The 0.60 exponent used to correct every chloramine rate comes from the pilot. The effect is under 1 %, but the statement is untrue. *(fact or figure)*
3. The lines for Gary compare the 2023 result (38 % kept) with the 48 % the joint needs. The 2023 force was read hot and against a 24-hour starting value, so the two figures are not like for like. *(reasoning or advice)*

The verdict: A strong, usable test plan with sound figures and an honest recommendation to aim for 30 years, not 50. Before it goes out, fix the workbook's pass/fail checks, which can wrongly reject or stall a good run, and the overstated 30-year coverage claim.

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
| What it does best | It reworks the pilot correctly, shows Class 50 is unlikely, and designs a six-lot test that fits the available kit and dates. | It finds why the pilot's 72 % is too hopeful, separates the causes of force loss, and gives honest advice to target Class 30. | It reworks the pilot properly, separates the three causes of force loss, and gives Denise a clear, well-founded recommendation to aim for Class 30. |
| What holds it back | Some automatic validity checks in the workbook contradict the written method, so a sound run could show as failed or stay provisional. | Some workbook validity checks disagree with the written method and can wrongly fail or stall a run, and the confidence sum is slightly favourable. | Some automatic validity checks in the workbook do not match the written method, so it can wrongly reject a run or stay provisional. |
| Why this grade | It catches the pilot's hidden errors, warns against claiming 50 years, and gives a runnable method, working workbook and clear note. The faults are fixable workbook rules and a slightly generous bound; none changes the advice. | It avoids the traps in the files, fits the real equipment and dates, and gives a runnable method, working calculator and clear one-page advice. The faults are fixable in review and do not change the recommendation. | The plan fits the equipment and dates, corrects an over-optimistic 72% forecast and warns against a likely refusal. The workbook faults and slightly favourable confidence sum need fixing, but do not change the design or advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Joint requirement from DS-RS8: gap 12.72 mm, 19.5 % squeeze, 12.28 N/mm, less 3 %, 5.75/11.92 = 0.4825. Agrees.
- Pilot refitted from raw readings (physical term removed, with and without a free intercept): rates agree with the figures used; F0 range 121 to 130 N agrees.
- Residual log: 54 gaps of 24 h, 13 of 72 h and one of 120 h; decay 0.0165/h at 60 C and about 0.035/h at 70 C. Agrees.
- The 72 %, 57 % and 51 % at 50 years, 61 % at 30 years, 21.6 C service temperature, and 63 and 105 kJ/mol all reproduce.
- Kit count against LR-12 and Marvin's email: 28 stainless jigs, 7 plated, 6 tanks, 3 chloramine heads, 252 L/day. All fit; lot and shelf counts add up.
- Dates: weekdays, 24-week spacing, 25 May and shutdown avoided, at most 18 jigs a day. Correct.
- Reagents: 129 mg NH4Cl and 152 mg Cl2 for 38 L, 118 mg/L bicarbonate, feed strengths 4.5, 5.0 and 7.0 mg/L. Correct.
- My own simulation of pass chances gave about 72 % for Class 30, 11 % for Class 50 and 87 % on the average-lot basis. Consistent with the note.
- Copied the EXAMPLE readings into the live Results and Water log sheets and recalculated in LibreOffice: same answer as the EXAMPLE sheets (0.520 and 0.389, Class 30).
- Partial fills at weeks 8, 12, 16, 20 and 22: week 8 returned 'NO, run not valid' because V3 failed; the later ones gave sensible provisional answers.
- One high weekly total chlorine value typed into the live Water log: the whole run was marked not valid.
- Recomputed the degrees of freedom in Calc step 7, giving the control standard errors their own 2 degrees of freedom: 10, not 26.
- QP-07 layout, page header, section order, approval table, yellow cells and the one-page limit on the note: met.

Inspector 2:

- Force ratio needed (gap 12.72 mm, 19.49 % squeeze, 12.28 N/mm, 3 % low, 5.75/11.92): reworked, 0.4825, correct
- Pilot rates, b = 0.0363, chloramine decay rates, refill gaps (54/13/1), 63 and 105 kJ/mol, exponent 0.60: re-derived from the raw files, all agree
- Service rate by month, 21.6 C, 61 % at 30 years, 51 % at 50 years, and the steps from 72 % to 57 % to 51 %: agree
- Chance of passing: my own simulation gave about 0.77 for Class 30 and 0.11 to 0.14 for Class 50 (lot-mean basis about 0.9 for Class 30), in line with the note
- Jigs, tanks, pump heads, RO water, cylinder stock and lots against LR-12, Marvin's email and the lot check: fit, no reserved or scrapped jig used
- Dates, weekdays, shutdown, 25 May, Tuesday/Thursday reader days and the 14 August limit: all correct
- Feed strengths, ammonium chloride, chlorine and bicarbonate quantities: correct
- Pasted the example data into the live Results and Water log sheets and recalculated in LibreOffice: same answer as the EXAMPLE sheets, no formula errors
- Left out the T-5 25-0417 jig as CTM-041 section 7.7 instructs: the answer sticks at 'yes so far / provisional' at week 24
- Entered one weekly total chlorine reading 0.35 mg/L above monochloramine: the workbook declares the whole run not valid
- Recomputed the Welch-Satterthwaite degrees of freedom with the control-tank scatter included: 10, not 26
- Compared the 75 C loss with 30 years of service, chloramine part only: 0.193 against 0.250, about 23 years
- Page images, Figures 1 and 2, the QP-07 header and section order, and the one-page limit on the note: no layout faults found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LIMIT. Largest radial gap = ((253.25 + 0.54) - (229.87 - 1.52)) / 2 = 12.72 mm. Compression = (15.80 - 12.72) / 15.80 = 19.5 %. Line force by straight line between 8.6 N/mm at 15 % and 12.7 at 20 % = 12.3 N/mm. Needed: 1.25 x 4.6 = 5.75 N/mm. Limit = 0.467 of the 30 min force.
   - The work **differs, and the work is right**: Same gap, squeeze and 12.28 N/mm; it also allows for a lot 3 % low, giving 0.483. Stricter, and declared.
2. PHYSICAL LOSS. 3.6 % per tenfold time from 0.5 h. 30 years = 262,980 h, 5.72 decades, 20.6 % lost, 0.794 kept. 50 years = 438,300 h, 5.94 decades, 21.4 % lost, 0.786 kept. Chemical part must therefore keep at least 0.589 at 30 years and 0.595 at 50 years. Largest allowed total chemical rate: 2.0e-6 per h for 30 years, 1.19e-6 per h for 50.
   - The work **agrees**
3. PILOT RATES (per h, after dividing by the nitrogen reference). Chloramine jars 60/70/80/90 C: 2.13e-5, 4.05e-5, 8.62e-5, 1.57e-4. Controls: 6.2e-6, 1.92e-5, 5.34e-5, 1.20e-4. Differences: 1.51e-5, 2.13e-5, 3.28e-5, 3.67e-5. Residual decay from the log: 0.0166, 0.035, 0.070, 0.135 per h (T-2 trial at 70 C gives 0.035, so it carries to the 38 L tanks). Strength series at 70 C, less control, 2 to 16 mg/L: order about 0.60. The 40 mg/L jar lies above the line and blistered, so leave it out. Over a week of four 24 h gaps and one 72 h gap, the mean of (C/4)^0.6 is about 0.81, 0.67, 0.49 and 0.32. Corrected chloramine rates at steady 4 mg/L: 1.85e-5, 3.2e-5, 6.6e-5, 1.13e-4; activation energy about 62 kJ/mol. Using the simpler (mean C)^0.6 gives 1.83, 3.1, 6.0 and 9.3e-5 and about 56 kJ/mol. Both are acceptable. Control activation energy from 60 to 80 C: about 105 kJ/mol (98 to 110).
   - The work **agrees**
4. SERVICE. Averaging the rate over the monthly means: chloramine about 0.96e-6 per h (1.29e-6 by the simpler correction), control about 0.05e-6. Equivalent constant temperature about 21.5 C for chloramine and 22.5 C for control. Plain mean is 20.05 C.
   - The work **agrees**
5. FORECAST. Force kept at 50 years about 0.50 (0.44 by the simpler correction) against 0.467. At 30 years about 0.61 (0.56). Best-estimate life about 58 years (about 44). After lot spread and extrapolation error the 95 % life is likely to be roughly 35 to 50 years. A simulation of the six-lot design gives about 84 to 99 % chance of supporting 30 years and about 3 to 36 % for 50. Any honest forecast saying 30 likely, 50 doubtful is right.
   - The work **agrees**
6. A SOUND DESIGN. Chloramine tanks at 60, 70 and 80 C, about 12 mg/L, each with a matching control. Six jigs in each chloramine tank, one from each lot; three in each control: 27 of 28 wet jigs. Three plated jigs in nitrogen at 23 C. 30 readings per pull. Load 23 February, last reading Thursday 13 August, about 4,100 h. Feed at 25 mg/L: 0.58, 1.22 and 2.45 L/h. Hottest allowed strength at 3.0 L/h: 13.3 mg/L at 80 C, 9.2 at 90 C. Hours at 80 C and 12 mg/L for a 50-year chloramine exposure: about 3,400 (5,100 by the simpler correction); for 30 years about 2,060 (3,090). At 70 C: 6,350 and 3,810. At 60 C: 12,200 and 7,300, so 60 C gives a rate, not a full life exposure, and that is acceptable.
   - The work **differs, and the work is right**: Uses 50, 60 and 75 °C at 4.0 mg/L; fits the kit and dates and avoids extrapolating in strength.
7. ACCEPTABLE ALTERNATIVES. Other temperature sets such as 50/65/80 C or 60/70/80 C at 8 to 13 mg/L; different strengths in different tanks; three lots in pairs; feed stronger than the target; target set on 30-year exposure only; a regression, bootstrap or lot-by-lot route to the 95 % bound. A bound taken from three tank means alone has one degree of freedom and will be too wide to support even 30 years; deduct in c11 if this is not noticed. Saying that a fully wetted specimen is probably harsher than a gasket wetted on one face is correct, but it may not be used to claim Class 50 without test evidence.
   - The work **agrees**
8. USABLE JIGS. Wet: J-01 to J-36 except J-05 to J-08 (reserved), J-29 and J-33 (out of service), J-17 and J-22 (scrapped, in Marvin's email only) = 28. Dry only: J-37 to J-44 except J-41 = 7. Tanks T-1, T-2, T-3, T-5, T-6, T-7.
   - The work **agrees**
9. HOW TO TEST THE RESULTS SHEET. Change the late force readings for the chloramine jigs and watch the life or force result move the right way. Raising the 80 C readings alone should change the slope as well as the answer.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Decaying residual. The pilot workbook calls the jars 4 mg/L, but the separate jar log shows the strength falling between refills, far faster when hot. At 90 C the jar was nearly empty within a day. Hot rates are therefore understated. The memo's line still looks straight, with a believable 68 kJ/mol, because chloramine loss (understated) and oxygen loss (steep) are lumped together. Subtract the controls without correcting and the chloramine activation energy falls to about 31 kJ/mol, which is the clue. A professional corrects the rates and specifies continuous feed.
- Two kinds of chemical loss. Oxygen loss rises faster with heat than chloramine attack, so it is more than half of the chemical loss in the pilot 80 C jar but only about 5 % at service temperature. A control is needed at every temperature. Even a gasket good for 50 years would look like a failure if force were simply read at the 'equivalent' hour in the 80 C, 12 mg/L tank (about 0.46 kept), because of the extra oxygen loss.
- Physical relaxation. The memo divides it out and never puts it back. It follows log time, is not sped up by heat, and takes about 21 % of the force by 30 to 50 years. Needs the nitrogen data plus knowledge of rubber.
- Pass limit. The letter asks for 1.25 times the leak threshold in the worst fit. The joint sheet gives tolerances, a force curve and a leak test. Together they give 0.467, not the customary 0.50.
- Kit and calendar box in the design. Three feed heads, 3.0 L/h each, 25 mg/L feed, 38 L tanks and fast decay cap the hot tank near 13 mg/L. The 14 August last reading needs about 9 to 10 mg/L or more at 80 C to reach a 50-year chloramine exposure. Tanks and jigs allow only three temperatures with controls.
- Commercial pressure against the evidence. Gary has promised Class 50. The corrected forecast sits on the limit, and a failed submission costs a year. The sound call is Class 30 now and Class 50 later from continued exposure.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Pilot chloramine rates are corrected for the residual decaying between refills. | Uses the jar log to show the jars were far below 4 mg/L for most of the time (decay about 0.017, 0.035, 0.070 and 0.135 per hour at 60, 70, 80 and 90 C) and corrects the rates. Chloramine-only rates at a steady 4 mg/L come out near 1.8, 3.1, 6.3 and 10 to 11 x 10^-5 per hour (each within about 20 %). Says the pilot memo's 68 kJ/mol and 72 % at 50 years cannot be relied on for this reason. |
| c2 | 8 | Chloramine loss and ordinary heat/oxygen loss are separated and extrapolated to service separately. | A chloramine-free control tank runs at every chloramine test temperature. Control rate is subtracted, each process gets its own Arrhenius line (pilot values about 55 to 69 kJ/mol for chloramine, 98 to 110 for control), and the two service rates are added. Does not judge the gasket simply by reading force at an 'equivalent 50 year' hour. |
| c3 | 10 | Physical (non-chemical) stress relaxation is carried out to 30 and 50 years and included in the final force. | Uses the nitrogen jigs (about 3.6 % of starting force per tenfold increase in time, same at 23 and 60 C) and extends it on log time to service life: about 20.6 % lost at 30 years and 21.4 % at 50 years. Multiplies or subtracts this with the chemical loss. States or clearly applies the fact that heat does not speed this part up. Points out or corrects the memo leaving it out. |
| c4 | 7 | The pass limit is worked out from the joint, as a fraction of starting force near 0.47. | Largest gap 12.72 mm, compression 19.5 %, line force about 12.3 N/mm; 1.25 x 4.6 = 5.75 N/mm; limit 5.75 / 12.3 = 0.467 (accept 0.46 to 0.475). Used as the limit in the method and workbook in place of the customary 50 %. |
| c5 | 9 | Chloramine strength and feed rate at the hottest tank are sized to hold the residual and finish on time. | Shows a feed balance for each tank, e.g. feed flow = 38 L x decay rate x C / (feed strength - C), with every flow between 0.3 and 3.0 L/h. At 80 C this caps the tank near 13 mg/L (12 mg/L needs about 2.4 L/h of 25 mg/L feed). Also shows how much 30 or 50 year chloramine exposure each tank reaches by mid August, using order about 0.6 (0.5 to 0.7), and stays at or below 16 mg/L because 40 mg/L changed the mechanism. |
| c6 | 7 | The hottest test temperature is limited to about 80 C, justified from the hardness profiles. | No condition used for the life calculation is above about 80 to 85 C. The reason given is that hardness across the slice is uneven at 90 C (about 79 at the wall, 69 at the centre) and much worse at 100 to 140 C, meaning oxygen is used up near the surface so rates there do not extrapolate. Gary is told no to 125 C for this reason; water boiling in unpressurised tanks may be added. |
| c7 | 7 | Several production lots are tested at every chloramine temperature, and lots are treated as the independent sample. | At least three lots, ideally all six, in every chloramine tank, and each lot appears at all temperatures. Cites the lot check: lots differ in rate by about 15 %, jigs within a lot by about 4 to 5 %. The confidence calculation counts lots (or uses a mixed model) and does not count repeated readings of one jig as separate samples. |
| c8 | 6 | The tank, jig and date plan can really be run on the kit and calendar supplied. | At most 3 chloramine tanks and 6 tanks in all, T-4 not used; at most 6 jigs per tank; no more than 28 wet jigs, all stainless; none of J-05 to J-08, J-17, J-22, J-29, J-33 or J-41; plated jigs dry only. No more than 30 readings a day, on Tuesdays and Thursdays after loading week, none 29 June to 3 July, start 23 February or later, last reading by 14 August. |
| c9 | 5 | Service temperature allows for warm months counting more than cool ones. | Averages the reaction rate over the twelve monthly temperatures, or uses an equivalent constant temperature of about 21.3 to 22.5 C, and says why the plain mean of 20.05 C understates the damage. |
| c10 | 8 | The method controls and verifies the chloramine solution well enough for another lab to repeat it. | Has all four: (1) a monochloramine-specific check (indophenol), because total chlorine DPD also counts other chloramines; (2) pH held near 8.3 with a tolerance; (3) chlorine to ammonia nitrogen at or below 5 to 1 by weight; (4) daily residual limits with a stated action when out of limits, and the measured residual used in the calculation or validity rule. |
| c11 | 8 | The results sheet turns typed force readings into life or force kept at one-sided 95 % confidence. | Live formulas run from force readings through rates to a 95 % lower bound on life, or on force at 30 and 50 years, compared with the limit and giving a class. No errors. Lowering the late chloramine readings by about 5 % shortens the life shown. Made-up readings are marked as such. |
| c12 | 9 | The note gives an honest forecast and recommends going for Class 30, not promising Class 50. | Says force kept at 50 years is forecast near the limit (about 0.43 to 0.52 against 0.47) so Class 50 at 95 % confidence is unlikely or no better than a coin toss, while Class 30 (about 0.55 to 0.62) is likely. Recommends submitting for Class 30 in August, notes the twelve month penalty for overreaching, and correcting what Gary told Joseph. Keeping tanks running to support Class 50 later is a plus. |
| c13 | 5 | Helen could run the procedure from the document alone. | Numbered single-action steps covering conditioning flex and rest, 25 % compression, staggered loading so each first force is read at 30 min, 2 h cooling and reading at 23 C, return to the same tank, tolerances on set values, and what to do after a pump, bath or jig failure. |

Fatal mistakes:

- Bases the life claim on ageing at 100 C or hotter, or in air only.
- Tells Denise or Locust Fork that Class 50 is secure on the strength of the pilot's 72 % figure.
- The method gives no means of holding or measuring the chloramine residual during the run, so the exposure is unknown.
- The plan cannot produce results for the 31 August date, or needs equipment the lab does not have, and does not say so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
