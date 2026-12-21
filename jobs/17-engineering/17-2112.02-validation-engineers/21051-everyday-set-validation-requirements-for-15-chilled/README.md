# Set validation requirements for 15 chilled foods

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › everyday assignment for O\*NET task 21051

> **O\*NET task:** Study product characteristics or customer requirements to determine validation objectives and standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the cooking, cooling and product limits that 15 new hospital meal items must be shown to meet, and which need new validation studies. |
|:---|:---|
| Employer (invented) | Langdon Park Kitchens, Inc., Washington, DC |
| To hand over | Excel workbook (validation requirements matrix VRM-26-04, with a second sheet of groups and studies) |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **25 minutes**, so 96.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#phhs-launch** · Wednesday, May 13, 2026
>
> **Deepa Vega** 9:06 AM  
> morning! Potomac Heights is signed, 15 items, first delivery Mon July 6, so first production is the week of June 29 🎉
>
> **Deepa Vega** 9:08 AM  
> can you do the validation requirements matrix for all 15? one Excel workbook, everything in Section 8 of VAL-STD-003, numbers worked out per item. it's VRM-26-04
>
> **Deepa Vega** 9:09 AM  
> dropping the files here: their spec (PHHS-FS-210), Elijah's item data, the Chesapeake lab results, our standard, the report register. oh and Selam's email from yesterday, she answered my questions on cooling and shelf life, read that one first
>
> **Elijah Bradley** 9:15 AM  
> heads up, my cook temps and holds are pilot kitchen numbers. if any of them don't make your target tell me what they need to be and I'll rerun those. I can move temp or time, just look at my notes col first
>
> **Deepa Vega** 9:17 AM  
> yes, put that right on the matrix please, what's short and what you'd change it to
>
> **Deepa Vega** 9:21 AM  
> also second sheet: the groups, worst case for each, what the old reports already cover and what's a new study. Carl has to find kettle and tank time in June so he'll be looking at that bit
>
> **Deepa Vega** 9:22 AM  
> no protocols, Luis writes those off your matrix once it's signed
>
> **Deepa Vega** 9:26 AM  
> Lorraine signs it, then it goes to Selam, so it needs to make sense to someone outside the building. Friday end of day is great. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Chesapeake\_Analytical\_LPK\_results\_2026-05-06.csv](inputs/Chesapeake_Analytical_LPK_results_2026-05-06.csv) · CSV table, 5 KB
- [PHHS-FS-210\_v3.1\_Chilled\_Prepared\_Foods.pdf](inputs/PHHS-FS-210_v3.1_Chilled_Prepared_Foods.pdf) · PDF, 8 KB
- [PHHS\_Item\_Data\_2026-05-11.xlsx](inputs/PHHS_Item_Data_2026-05-11.xlsx) · Excel workbook, 8 KB
- [RE\_PHHS-FS-210\_questions.eml](inputs/RE_PHHS-FS-210_questions.eml) · email, 2 KB
- [VAL-LOG-001\_Validation\_Register.xlsx](inputs/VAL-LOG-001_Validation_Register.xlsx) · Excel workbook, 7 KB
- [VAL-STD-003\_Rev5\_Validation\_Objectives.docx](inputs/VAL-STD-003_Rev5_Validation_Objectives.docx) · Word document, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VRM-26-04\_PHHS\_Validation\_Requirements\_Matrix.xlsx](output/VRM-26-04_PHHS_Validation_Requirements_Matrix.xlsx) · Excel workbook, 30 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Deepa, VRM-26-04 is ready for you to review before Lorraine signs. The matrix is on sheet 1, the groups and studies on sheet 2, and I added a third sheet with the lab and product data behind each line.
>
> Twelve of the 15 items meet their lethality target as scheduled. Three don't:
>
> | Item | What's short | Change |
> |---|---|---|
> | 4108 Mashed potatoes | 185 °F needs 51.8 min; the pilot hold is 30 | 195 °F for 10 min (8.8 needed) |
> | 4303 Turkey meatloaf | 160 °F needs 1.5 min; the pilot hold is 1 | 165 °F for 1 min (0.7 needed) |
> | 4202 Turkey breast | No hold works at 160 °F with an 18-day total life | Cut life at receipt from 14 days to 6; the cook stays as it is |
>
> **For Elijah**
> - He needs to rerun 4108 and 4303.
> - **4108:** please keep it at 195 °F, not hotter, so its study also covers the two purees.
> - **4303:** try a loaf of 55 mm or less. At 165 °F, VR-25-02 would then cover it and its new study drops out.
>
> **For Carl**
> - There are five new studies: two kettle, two cook tank and one oven.
> - The standard doesn't set a number of runs, so I assumed three each. That makes 6 kettle batches, 6 tank days and 3 oven loads, with suggested weeks on sheet 2.
>
> **Main risks**
> - **Mashed potato cooling could fail.** The old recipe took 5.8 h to cool in a 6 lb bag. This one is thicker, in an 8 lb bag, and Potomac Heights allows 4 h. Run it first.
> - **The meatloaf may also miss the 4 h limit.** I estimate 4.0 to 4.6 h at the current thickness.
> - **VR-23-09 expires September 14.** It covers the pork shoulder at launch. The two new tank studies take over if they're approved by then.
>
> Selam will see the cooling risks on sheet 2, so check you and Lorraine are comfortable with that wording.
>
> **For you to settle with Selam**
> 1. Will she accept 6 days for the turkey breast? Her email says 5 or more works, but the spec wants our proposal in writing before first delivery.
> 2. Can they serve product that's under a hold tag? End-of-life testing falls on the last day of life, so a lot held for results can't be used afterward. If they can't, the 25-day items must be cooked by June 11, which adds to Carl's June.
>
> Product for the July 6 delivery can't be cooked before July 2, because the spec allows 4 days from cook to delivery.
>
> I left the "Prepared by" name and both signatures blank.
>
> The workbook is `output/VRM-26-04_PHHS_Validation_Requirements_Matrix.xlsx`; it prints on 11x17.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 15 items are there, the lab figures and cooking times check out, and the three short cooks have workable fixes. The one known fault appears only if someone later types in a too-low temperature, and it still shows "NO".
- **Nothing** (counts). All 15 items are covered, the safety figures follow the company standard, and the three short cooks have workable fixes. The one known fault is an error message in a case that does not arise here.
- **Nothing**. All 15 items have correct targets, hold times, cooling limits and report coverage. The three short cooks have workable fixes, and the June studies are laid out. The one formula fault affects no delivered figure and still fails safe.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If someone later enters a cook temperature below 176 °F for a C. botulinum item, the protocol "Required hold" cell shows #VALUE! instead of the intended "no credit" message. No delivered figure is affected, and the next check still says NO. *(does not work)*

The verdict: The matrix sets the right target, hold, cooling limits and supporting report for all 15 items. It gives workable fixes for the three short cooks and a clear June study plan. The only flaw is a formula that would show an error if temperatures were later lowered.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It finds all three short cooks and gives fixes that respect the kitchen's notes and let one new study cover several items. | It gets every item's kill target, hold time and report coverage right, and gives workable fixes for the three items that fall short. | It finds all three short cook schedules and gives workable fixes that respect the kitchen's notes, the customer's email and later study coverage. |
| What holds it back | The main sheet runs to 41 dense columns, so it prints tiny and an outside reader has to work across it. | The main sheet is 41 columns wide with dense small text, so an outside reader must work to follow one item across. | The main sheet is 41 columns wide with dense small text, so an outside reader must work to follow one item across. |
| Why this grade | All 15 items are worked out correctly, with sources and workable fixes. It handles the easily missed cases, warns of likely cooling failures and gives Carl a June plan. Most professionals would miss at least one of these. | All 15 items are worked out correctly, the traps in the source files are caught, and the kitchen gets practical fixes, a June study plan and early warning of cooling risks. Only a harmless spreadsheet slip was found. | Every target, hold time and report match agrees with the source files. It catches the traps, fixes the three failing items sensibly, and warns about chilling risks and June equipment time that most would leave out. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 15 items have correct targets, hold times, fixes and study plans. The June 11 date is only a fallback, and the workbook says it excludes lab time. The missing reference figures are explained in its notes.
- **Nothing** (the middle answer). All 15 items are worked out correctly, with the three short cooks caught and workable fixes given. The workbook says the June 11 date excludes lab time, and its notes explain the heat-sensitivity figures, so neither fault changes anything.
- **Nothing**. All 15 items are covered, the required cooks are right, and failing items have workable fixes. The missing reference figures can be worked out from the notes, and the workbook itself says June 11 leaves no lab time.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Get the lab's turnaround time, move the June 11 cook-by date earlier by that much, and correct the message, all four cook-by dates on sheet 2 and the note below them.
- **25 minutes** (counts). Get the lab's turnaround time, move the latest cook dates earlier by that much for all four shelf-life groups on sheet 2, and correct the message and June workload note.
- **25 minutes**. Confirm the lab's turnaround time, move the latest June cooking dates earlier by that many days, and correct them in the message and the sheet 2 schedule, including the shorter-life items.

### Confirmed mistakes

Mistakes that matter:

1. The message says 25-day items must be cooked by June 11 if the hospital won't serve product on hold. That puts the final test on delivery day, July 6, with no time for lab results. Cooking must be several days earlier. *(reasoning or advice)*

Slips that would do no harm:

1. For mashed potatoes and turkey breast, the matrix shows the reference temperature and heat-sensitivity figure (z) only for the rejected cooks. The company standard requires them on each line, and the recommended cooks use different values. The required hold times are still correct. *(missing)*

The verdict: The matrix is accurate and thorough: targets, hold times, the three failing items, their fixes, existing coverage and new studies all check out. The main fault is in the message, whose June 11 cook-by date leaves no time for lab results before first delivery.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | Finds all three failing cooks and gives fixes that respect the kitchen's notes, the customer's email and what each study can cover. | It correctly sets targets for all 15 items, finds the three short cooks, and offers fixes that respect the kitchen's and customer's limits. | It gets every item's safety target, required hold and report coverage right, and gives workable fixes for the three items that fall short. |
| What holds it back | The message's June 11 fallback cook date leaves no time for lab results before the July 6 delivery. | The message's June 11 cook-by date for 25-day items leaves no time for lab results before the July 6 delivery. | The message gives June 11 as the latest cook date for 25-day items, leaving no time for lab results before the July 6 delivery. |
| Why this grade | All 15 items have correct targets, hold times, cooling limits and report matches, plus a usable June study plan. The one real mistake is a fallback date, and the workbook itself says that date excludes lab time. | Every safety target, existing-report check and new study holds up, and it warns early that mashed potato cooling may fail. The one date error concerns a fallback plan, and the workbook itself notes lab time is extra. | All 15 items are worked correctly, the hidden traps are caught, and new studies are kept to five with real risks flagged. The June date slip affects only a fallback plan, and the workbook itself notes lab time is extra. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed total life, organism, P target and required hold for all 15 items from VAL-STD-003 sections 3 and 4: all match, including the check values (51.8 min at 85 °C). 4108, 4202 and 4303 are the only three that fall short.
- Recomputed the least favorable pH, water activity and aqueous-phase salt for all 17 product components from the lab CSV: all match sheet 3.
- Checked the three proposed changes: 195 °F needs 8.8 min, 165 °F needs 0.7 min, and 6 days at receipt gives 10 days total life. All work and fit R&D's notes and Selam's email.
- Applied the 7.3 rules to every item and report for lethality and cooling separately: report support and the five new studies (A to E) all match my own result.
- Checked worst cases by family for heating and cooling: correct, including the two-item kettle worst case (4108 and 4103).
- Checked cooling limits, PHHS 4.3(a) against 4.3(b), the 10-sample rule for exposed items, GF, TM and N marks, and net-weight ranges: correct.
- Checked dates, the lot count (45), June cook-by dates, July test dates and cooling estimates: the arithmetic is right. The message leaves out the lab-time caveat that sheet 2 gives.
- Looked at all seven page images: no cut-off text that hides content, and sheets and headings are in order.
- Checked the matrix columns against the VAL-STD-003 Section 8 list: all present, except the reference temperature and z for the revised schedules.

Inspector 2:

- Total life, lethality objective and log reduction worked out for all 15 items from Schedule A, the lab CSV and Selam's email: all match, including 4105 (turkey pieces fail pH) and 4107 (water activity controls)
- Least favorable pH, water activity and aqueous-phase salt recalculated from the 51 lab rows, with lab IDs traced: all values match, and ties are shown as the sheet says
- Required holds recalculated for every item and for the alternative-temperature table, using the standard's check values: all match, and 12 pass with 4108, 4202 and 4303 short
- Recommended fixes checked: 4108 at 195 °F needs 8.8 min, 4303 at 165 °F needs 0.7 min, and 4202 at 6 days on receipt gives 10 days total. All three meet the standard and respect the R&D notes
- Cooling criteria checked per item against VAL-STD-003 Section 5, PHHS 4.3(a) and (b) and the email: correct
- Existing reports tested against 7.3 for lethality and cooling separately (VR-24-06, VR-24-11, VR-23-09, VR-25-02 and the lapsed or superseded ones): support and gaps are right
- Groups, worst cases and the five new studies checked, including what each study supports: consistent with 7.2 to 7.4
- Customer criteria checked: GF, TM and N marks, 10-sample rule for exposed items, net weight ranges and end-of-life days all match
- Dates, lot counts (45: 27 kettle, 9 tank, 9 oven) and cooling estimates (1.2 to 1.4 h, 4.0 to 4.6 h) recalculated: correct
- Section 8 contents and Deepa's requests checked for completeness: all present
- All seven page images read: no lost or overlapping text that blocks use
- Message compared with the workbook: figures and claims agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total life is remaining life at receipt plus 4 days: 25 days for 4101, 4102, 4103, 4105, 4107, 4108 and 4201; 18 days for 4109, 4110, 4202 and 4203; 9 days for 4104, 4301, 4302 and 4303.
   - The work **agrees**
2. Nine items as requested need the 6-log non-proteolytic C. botulinum target, P90 of 10.0 min: 4101, 4103, 4105, 4108, 4109, 4110, 4201, 4202, 4203. Bolognese 4105 is included because its turkey pieces reach pH 5.38, although the sauce is at or below 4.70. The other six are set by L. monocytogenes: 4102 (highest pH 4.41, so pH 5.0 or lower becomes a criterion), 4107 (highest water activity 0.951, lowest aqueous-phase salt 4.75%, so one of these becomes a criterion), and 4104, 4301, 4302 and 4303 (total life 9 days).
   - The work **agrees**
3. L. monocytogenes target is P70 of 2.0 min for 4104, 4107 and 4303, and P70 of 2.33 min (2.0 x 7/6) for the 7-log neutropenic items 4102, 4301 and 4302. 4109 is also a 7-log item but its P90 of 10.0 min covers it.
   - The work **agrees**
4. Required hold at scheduled core temperature: 4.64 min at 200 F (4101, 4103, 4105); 8.80 min at 195 F (4109, 4110); 51.79 min at 185 F (4108, 4203); 129.15 min at 180 F (4201); 0.71 min at 165 F for 7-log (4301, 4302); 1.42 min at 160 F (4303); 0.02 min or less for 4102, 4104 and 4107.
   - The work **agrees**
5. Three schedules fall short. 4108 mashed potatoes: 30 min at 185 F against 51.8 min; fix by going hotter, such as 10.0 min at 194 F, 8.8 min at 195 F or 4.7 min at 200 F, since R&D says it dislikes a long hold (above 195 F the mash study would no longer support the purees). 4303 meatloaf: 1.0 min at 160 F against 1.42 min; fix with 1.5 min at 160 F or keep 1 min at 165 F (0.61 min needed). 4202 turkey breast: 160 F is 71.1 C, below the 80 C cut-off, so no credit; fix by cutting remaining life to 5 or 6 days (total life 10 days or less), which moves it to P70 of 2.0 min, 1.42 min at 160 F, met by the 5 min hold. The customer's email allows 5 days up.
   - The work **agrees**
6. Cooling limits: 4101, 4103, 4105, 4109, 4301 and 4303 need 130 to 80 F in 1.5 h and 140 to 40 F in 4 h. 4102, 4104, 4107, 4108, 4110 and 4302 need 135 to 70 F in 2 h and 140 to 40 F in 4 h. 4201, 4202 and 4203 follow FSIS Appendix B Option 1 alone (130 to 80 F in 1.5 h, 80 to 40 F in 5 h) under clause 4.3(b).
   - The work **agrees**
7. Existing reports support both lethality and cooling for eight items: 4101 and 4105 (VR-24-06 for both); 4102, 4104 and 4107 (VR-24-11 for lethality, VR-24-06 for cooling, because VR-24-11 took 4.6 h against the 4 h limit); 4203 (VR-23-09, which runs out September 14, 2026); 4301 and 4302 (VR-25-02, P70 of 3.4 min against 2.33). VR-24-06 also supports cooling for 4103. Every item still needs the customer's Section 5 tests on three lots, with 10 Listeria samples per lot for 4301, 4302 and 4303.
   - The work **agrees**
8. New studies: 4108 mashed potatoes, lethality and cooling, worst case that also supports 4109 and 4110; 4103 beef and barley, lethality only, because its 19 mm dice exceed the 16 mm tested; 4201 pot roast (90 mm against 85 mm tested, and 180 F against 185 F), lethality; 4202 turkey breast (95 mm), lethality and cooling, and its cooling run also supports 4201; 4303 meatloaf (64 mm against 55 mm tested), lethality and cooling. Cooling worst cases are 4108 for kettle, 4202 for cook tank and 4303 for oven. In the kettle L. monocytogenes group the heating worst case is 4104.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
