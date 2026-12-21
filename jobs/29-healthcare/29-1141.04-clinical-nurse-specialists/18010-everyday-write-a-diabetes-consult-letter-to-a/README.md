# Write a diabetes consult letter to a physician

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Clinical Nurse Specialists](../README.md) › everyday assignment for O\*NET task 18010

> **O\*NET task:** Make clinical recommendations to physicians, other health care providers, insurance companies, patients, or health care organizations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The letter ends routine fasting, bedtime and 3 AM sugar checks on 11/30, the day semaglutide starts. The insulin-reduction rule needs those readings until January. Checks should continue until the January visit or until a personal sensor is working. *What could happen:* The patient lives alone and often misses low sugars; ending night checks as a new sugar-lowering drug starts could leave dangerous sleeping lows unseen and his insulin uncut.

| What was asked | Review two weeks of glucose sensor data, labs and a visit note, then write a family doctor a short letter recommending specific medication changes for an older patient. |
|:---|:---|
| Employer (invented) | Cobbs Hill Diabetes Nursing, PLLC, Rochester, NY |
| To hand over | Two-page consult letter with a one-page glucose summary and 24-hour chart, in one Word file |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 6.5) |
| Left for a person after the AI | **5 minutes**, so 98.7% of a person's time is saved (three judges: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket CHD-1163**
>
> - **Queue:** Consults / letters out
> - **Opened by:** Carolyn Lawrence, Tue 11/17/2026, 8:52 AM
> - **Assigned to:** Svetlana Morrison, CNS
> - **Due:** Thu 11/19/2026, noon
> - **Subject:** Consult letter to Dr. Elliott, Michael Miller (MM-0417)
>
> Hi Svetlana,
>
> Mr. Miller's sensor is back and everything's in, so he's ready for your letter. Dr. Elliott sees him Friday at 10:15 and wants your recommendations in front of him so he can write orders right there. His three questions are in the referral.
>
> Yolanda saw the overnight numbers Monday and phoned Dr. Elliott's office. He's had Mr. Miller stop the supper glipizide for now and left everything else alone until he hears from you. It's all in her note.
>
> What I need back is one Word file on our usual template:
>
> - the letter to Dr. Elliott, two pages tops (he really does read them, but he reads them between patients)
> - the one-page glucose summary behind it, with the 24-hour chart. The sensor software only gave us the raw export this time, no printed report, so you'll have to work it up from the CSV.
>
> Please make it ready to go, with doses and dates he can order from. Just leave the signature line open and I'll catch you to sign before I fax it Thursday afternoon.
>
> In the folder:
>
> - Referral and chart summary from Dr. Elliott
> - Labs, including the add-ons that came in after he wrote
> - Sensor export, Nov 2 to 16
> - Home log (his daughter Amy typed it up, bless her)
> - Yolanda's visit note
> - Mr. Miller's plan drug list. He's fine with about \$100 a month extra, not much past that
> - Letter template
>
> No need to drop everything today, Thursday noon is fine. Thanks!
>
> Carolyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CGM\_export\_MM-0417\_2026-11-16.csv](inputs/CGM_export_MM-0417_2026-11-16.csv) · CSV table, 89 KB
- [Consult\_letter\_template.docx](inputs/Consult_letter_template.docx) · Word document, 38 KB
- [GSA\_2026\_formulary\_diabetes\_extract.pdf](inputs/GSA_2026_formulary_diabetes_extract.pdf) · PDF, 4 KB
- [Labs\_Miller\_cumulative\_2026-10-28.pdf](inputs/Labs_Miller_cumulative_2026-10-28.pdf) · PDF, 5 KB
- [Miller\_home\_log\_Nov2-15.xlsx](inputs/Miller_home_log_Nov2-15.xlsx) · Excel workbook, 7 KB
- [Referral\_Elliott\_Miller\_2026-10-26.pdf](inputs/Referral_Elliott_Miller_2026-10-26.pdf) · PDF, 6 KB
- [Visit\_note\_Garza\_MM-0417.docx](inputs/Visit_note_Garza_MM-0417.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Consult\_letter\_Elliott\_Miller\_MM-0417.docx](output/Consult_letter_Elliott_Miller_MM-0417.docx) · Word document, 167 KB

Consult\_letter\_Elliott\_Miller\_MM-0417.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Consult_letter_Elliott_Miller_MM-0417.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Consult_letter_Elliott_Miller_MM-0417.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> Mr. Miller's letter is ready on our template: two pages, plus the one-page glucose summary with the 24-hour chart. It's dated Thursday 11/19, and the signature line is open.
>
> **Please do this before it's signed.** Ask Yolanda for his 3 AM checks since Monday; there are none in the folder. He's still on 62 units of glargine until Friday. If any check was under 70, phone Dr. Elliott right away and don't wait for the fax. The letter already gives him a lower starting dose (44 units) for that case.
>
> **What the letter tells Dr. Elliott**
> 1. **Glargine 70 plus lispro:** Neither. He was low on 7 of 14 nights, down to 46. Cut glargine to 50 units Friday night, stop glipizide completely, and start weekly semaglutide 11/30.
> 2. **Kidneys:** Halve the metformin and sitagliptin, and stop the over-the-counter naproxen. Refer to nephrology. Empagliflozin waits until January.
> 3. **Goal:** A1c under 8%. His 8.1% probably reads high because he's iron deficient. The letter asks for an expedited GI referral, since his last colonoscopy was in 2014.
>
> **Check these at signing**
> - **Doses that are judgment calls:** the size of the glargine cut, the 10% step-down rule, and the semaglutide and empagliflozin timing. The iron and B12 doses are outside our usual diabetes lane.
> - **The 11/12 sensor low:** I treated it as false. He was lying on the sensor arm and his fingerstick was 118. The summary shows time below 70 both ways, 5.0% with it and 4.8% without.
>
> **What it commits us to**
> - Calls to Mr. Miller on Mon 11/23 and Mon 11/30. Neither is booked yet.
> - Training him and Amy on a personal CGM, if Dr. Elliott orders one.
> - A two-week CGM report before a January visit, the week of 1/11. Dr. Elliott's office needs to book that visit.
>
> **Cost:** By the 2026 drug list, the plan adds about \$47 a month once empagliflozin starts, plus \$47 each time glucagon is filled. His 20% share of the CGM isn't priced in the folder, so get a supplier quote before he agrees. Copays could change in January.
>
> The file is `output/Consult_letter_Elliott_Miller_MM-0417.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The letter answers all three questions with clear doses and dates. But scheduled sugar checks stop the day a new drug starts, while the insulin-cutting rule still needs them, and he often cannot feel lows.
  - Extend the patient's fasting, bedtime and 3 AM sugar checks past November 30, until the January visit or until his alarmed sensor is working. (5 minutes)
- **5 minutes** (counts). The sensor figures match the raw data, and the doses and dates are clear enough to order from. But scheduled sugar checks stop in November, while the insulin-cutting safety rule needs them until January.
  - Extend the fasting, bedtime and 3 AM sugar checks past November 30, until the January visit or until a personal sensor with low alarms is working. (5 minutes)
- **5 minutes**. The letter answers all three questions with sound doses and dates. But his scheduled sugar checks end the day a new drug starts, though he often misses lows and the insulin-cutting rule needs those readings.
  - Extend the fasting, bedtime and 3 AM sugar checks past November 30, until the January visit or until his own alarmed sensor is working. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Scheduled fasting, bedtime and 3 AM sugar checks stop on 11/30, the day semaglutide starts. The insulin-cutting rule depends on those readings until January. Checks should continue until the January visit or until an alarmed personal sensor is working. *(reasoning or advice)*

Slips that would do no harm:

1. The summary table sets an average glucose goal under about 183 beside a GMI (sensor-estimated A1c) goal under 8%. These do not match: 183 equals a GMI of about 7.7%, and 8% equals about 196. He meets both. *(fact or figure)*

The verdict: A strong, accurate letter that answers all three questions with safe, dated doses and a glucose summary that matches the sensor data. Its one important gap is that routine sugar checks end on 11/30, while the insulin-cutting rule still needs them until January.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | It spots the overnight lows, misleading A1c, iron deficiency and hidden naproxen, then turns them into dated, dosed orders the doctor can write. | It spots the hidden night lows, misleading A1c, iron deficiency and naproxen, then turns them into dated, dosed orders the doctor can write. | It turns the doctor's planned insulin increase into a safe, dated reduction, backed by sensor figures that match the raw export. |
| What holds it back | Scheduled fasting, bedtime and 3 AM checks end 11/30, though the insulin-cutting rule needs those readings until the January visit. | Scheduled fasting, bedtime and 3 AM checks end 11/30, just as semaglutide starts, though the insulin-cutting rule still relies on them. | Scheduled overnight and fasting checks end 11/30, when semaglutide starts, though the insulin-cutting rule needs those readings until January. |
| Why this grade | It answers all three questions safely, the sensor figures check out, and it fits the page limits. The early end to sugar checks is a real gap, but easily fixed and partly covered by calls and the recommended alarmed sensor. | It answers all three questions safely within two pages, with specific doses, dates and costs, plus a sound one-page sugar summary. Ending scheduled checks too early is a real gap, but one line fixes it. | It answers all three questions up front, catches the night lows, iron deficiency, naproxen and false sensor low, and gives orderable doses and dates within two pages. The early end to sugar checks is a one-line fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The letter answers all three questions with clear doses and dates. But it stops night sugar checks the day a new drug starts, in a man who often misses lows, though his insulin-cutting rule depends on those readings.
  - Change the instruction that ends his fasting, bedtime and 3 AM sugar checks on 11/30, so they continue until the January visit or a personal sensor is working. (5 minutes)
- **5 minutes** (counts). The advice, doses and dates are sound and ready to order from. But the sugar checks stop the day a new drug starts, while the rule for cutting insulin depends on them, in a man who misses his lows.
  - Extend the fasting, bedtime and 3 AM sugar checks past November 30, until the January visit or until his personal sensor with alarms is working. (5 minutes)
- **5 minutes**. The advice, doses and dates are sound and ready to order from. But it ends routine sugar checks on November 30, while the insulin-cutting rule still depends on them, and this patient often cannot feel lows.
  - Change the follow-up line so his fasting, bedtime and 3 AM sugar checks continue until the January visit or a working personal sensor, not just until November 30. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter ends routine fasting, bedtime and 3 AM sugar checks on 11/30, the day semaglutide starts. The insulin-reduction rule needs those readings until January. Checks should continue until the January visit or until a personal sensor is working. *(reasoning or advice)*

Slips that would do no harm:

1. In the summary table, the average glucose goal (under about 183) and the goal for the sensor's A1c estimate (under 8%) do not match. An average of 183 gives about 7.7%; 8% would be about 196. He meets both, so no order changes. *(fact or figure)*

The verdict: A strong, ready-to-order letter: it answers all three questions correctly, the sensor figures check out, and the doses suit his kidneys and night-time lows. Its one real gap is that routine sugar checks stop on 11/30, while he is still on insulin and starting a new drug.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It spots the hidden overnight lows, the iron deficiency and the naproxen, then turns them into dated, dosed orders the doctor can write on Friday. | It overturns the planned insulin increase with clear overnight evidence and gives exact doses and dates the doctor can order from. | It finds the night-time lows, rejects more insulin, and gives dated, specific orders backed by sensor figures that match the raw export. |
| What holds it back | Scheduled fasting, bedtime and 3 AM checks stop on 11/30, though the insulin-reduction rule depends on those readings until January. | Routine fasting, bedtime and 3 AM checks end 11/30, though the insulin step-down rule relies on those readings until January. | Routine fasting, bedtime and 3 AM checks end 11/30, though the insulin step-down rule relies on those readings until January. |
| Why this grade | It answers all three questions safely, its sensor figures match the raw data, and it fits the page limits. Stopping night checks too early is a real gap, but easily fixed, and other safeguards remain. | It answers all three questions, catches the hidden problems (night lows, iron deficiency, naproxen, the bad injection site) and its sensor figures check out. The early end to sugar checks is a real but easily fixed gap. | It answers all three questions safely, catches the iron deficiency, hidden naproxen and false sensor low, and fits the page limits. The early end to sugar checks is a real gap but takes one line to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every CGM figure from the raw CSV (1,328 of 1,339 readings, mean 160, GMI 7.1, CV 32%, &lt;54 1.0%, &lt;70 5.0%/4.8%, 70-180 57.8%, >180 37.2%, >250 2.7%): all match
- Rebuilt the low episodes (dates, start/end times, lowest values) and the 7-of-14-nights count, 61 of 64 readings and 18%: all match
- Checked the chart against medians for each 15-minute slot, the supper peaks (233 to 276) and the 11/12 false low markers: match and legible
- Compared log notes, fingersticks, visit note facts, lab trends, patient identifiers, addresses and fax numbers with inputs: all match
- Checked weekdays and dates (11/20, 11/30, 12/4, 12/28, 1/4, 1/11): correct
- Checked doses: glargine cut of about 20%, metformin 1,000 mg/day and sitagliptin 50 mg at eGFR 36, semaglutide titration, glucagon, empagliflozin hold: all sound
- Checked formulary tiers, copays, PA and CGM coverage rules, and the message's cost statements: match
- Checked template sections, page limits (2-page letter plus 1-page summary), header/footer and open signature line: all present
- Read the follow-up plan against the medication timeline: home checks and scheduled calls end the day semaglutide starts
- Compared the average glucose goal with the GMI goal using the GMI formula: they do not correspond

Inspector 2:

- Recalculated the glucose summary from the raw CSV: 1,328 of 1,339 readings, 13.9 days, mean 159.9, GMI 7.13, CV 32.2%, below 54 1.0%, below 70 5.0% (4.8% without 11/12), 70-180 57.8%, above 180 37.2%, above 250 2.7%. All match.
- Rebuilt every low episode from the CSV: dates, times, lowest values and log notes all match. 7 of 14 nights, with 3 nights under 54.
- Checked the pattern claims: 61 of 64 true lows fall between midnight and 6 AM (18% of that time), other nights bottom at 77-92, supper peaks run 233-276, medians are about 225 at bedtime, 75 at 3 AM and 255 at 8 PM. All match.
- Checked the 24-hour chart against my own medians and percentiles: shape, meal markers and the 11/12 false-low marks are right and readable.
- Checked labs, medications, vitals, visit history, names, MRN and fax against the referral, lab report and visit note. No discrepancies.
- Checked dose arithmetic: 62 to 50 is about 20%, 0.64 units/kg, A1c 8.1% equals about 186, eGFR down 17 in 18 months. Correct.
- Checked renal dosing of metformin and sitagliptin, semaglutide titration, glucagon use and the SGLT2 hold before procedures. Consistent with standard practice.
- Checked all weekdays and dates (11/20, 11/23, 11/30, 12/4, 12/28, 1/4, 1/11). Correct.
- Checked copays and CGM coverage terms against the 2026 drug list. Correct.
- Checked format: one Word file, two-page letter plus one-page summary on the template, signature space open. All three referral questions are answered.
- Walked through the follow-up plan by date: the only scheduled home glucose checks end the day semaglutide starts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Glucose summary from the CSV (1,328 readings, 11/02 10:47 to 11/16 09:17, about 99% captured): mean 160 mg/dL, GMI 7.1%, CV 32%, below 54 1.0%, below 70 5.0% in all (4.8% if the false low is dropped), 70-180 58%, above 180 37%, above 250 2.7%. Against older/high-risk adult goals (below 70 under 1%, 70-180 over 50%, above 250 under 10%), only the time-low goal is missed.
   - The work **agrees**
2. Low pattern: true overnight lows on 7 of 14 nights (11/3, 11/5, 11/7, 11/8, 11/10, 11/13, 11/15), mostly 2 to 5 AM, below 54 on 11/5 (53), 11/8 (46, about 4 hours, slept through) and 11/13 (50); one daytime low 11/7 about 11:15-11:45 (63) while raking. The 11/12 reading of 57 at about 1:17-1:47 AM is probably sensor compression: fingerstick 118, no symptoms, lying on the sensor arm. Highs peak about 8 PM after supper (median about 244). Bedtime to 7 AM drop averages about 103 mg/dL.
   - The work **agrees**
3. Question 1: no to glargine 70 units and no to lispro now. He is over-basalized: 62 units / 97.1 kg = 0.64 units/kg, large overnight drop, recurrent lows, reduced awareness (Clarke 4) and a 9/20 episode with confusion needing his daughter's help (level 3). Cut glargine 10-20%, to about 50-56 units (about 50 is well supported given the lows and the planned move away from the thickened injection site), with a rule for further cuts. Stop glipizide entirely, morning dose as well as the supper dose already held since 11/16.
   - The work **agrees**
4. Question 2: at eGFR 36 (53, 46, 41, 36 over 18 months) metformin 1,000 mg twice daily is too much; reduce to a maximum of 1,000 mg a day (500 mg twice daily) and stop if eGFR falls below 30. Sitagliptin 100 mg should be 50 mg at eGFR 30-44, and stopped when a GLP-1 drug starts.
   - The work **agrees**
5. Add drugs with heart and kidney benefit (NSTEMI 2021, urine albumin/creatinine 412), started in steps and not all on one day: a weekly GLP-1 such as semaglutide 0.25 mg for 4 weeks then 0.5 mg (no MTC/MEN2 or pancreatitis; mild retinopathy, exam 08/19/2026, needs eye follow-up) and empagliflozin or dapagliflozin 10 mg daily (eGFR over 20; watch volume with chlorthalidone, expected eGFR dip, sick-day rule). Both are plan Tier 3 at \$47, total \$94 a month, less \$47 when sitagliptin stops; semaglutide needs prior authorization. Either order is defensible with reasons.
   - The work **agrees**
6. Question 3: a goal under 7% is too tight. Recommend A1c under about 8% (a range near 7 to 8 is defensible) with lows as the first priority: below 70 under 1% and 70-180 over 50%. The A1c of 8.1% overstates his glucose: GMI is 7.1%, and iron deficiency (ferritin 9, saturation 7%, MCV 77, Hgb 13.4 to 10.6) can raise A1c. Steer by CGM or fingersticks until iron is corrected.
   - The work **agrees**
7. Other findings to pass on: stop over-the-counter naproxen (440 mg most evenings, with CKD, lisinopril, chlorthalidone and aspirin) and use acetaminophen or a topical; iron deficiency needs a GI blood-loss work-up, not attribution to CKD (last colonoscopy 2014); B12 251 is borderline on long-term metformin and omeprazole; consider nephrology referral.
   - The work **agrees**
8. Safety and follow-up: prescribe glucagon (Baqsimi 3 mg is Tier 3, Gvoke Tier 4) and teach Amy; order a personal CGM with alarms (he qualifies under Part B as an insulin user); rotate off the thickened site left of the navel only together with the dose cut, because absorption will rise; drop the nightly defensive snack once lows stop; recheck glucose data in about 1 to 2 weeks and kidney function and potassium within a few weeks of starting the new drugs.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
