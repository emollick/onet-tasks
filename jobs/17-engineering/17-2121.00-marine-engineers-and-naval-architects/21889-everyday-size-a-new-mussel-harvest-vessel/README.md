# Size a new mussel harvest vessel

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Marine Engineers and Naval Architects](../README.md) › everyday assignment for O\*NET task 21889

> **O\*NET task:** Study design proposals and specifications to establish basic characteristics of craft, such as size, weight, speed, propulsion, displacement, and draft.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work from an owner's requirements and past-build data to set the length, weight, draft, engines, speed and fuel of a new aluminum workboat. |
|:---|:---|
| Employer (invented) | Cerritos Channel Boat Works, Inc., Wilmington, Los Angeles, CA |
| To hand over | Principal characteristics sheet (Word) and sizing calculation (Excel workbook) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **30 minutes**, so 96.4% of a person's time is saved (three judges: 20 minutes, 30 minutes, 70 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Butler, Chief Naval Architect  
> **To:** Dana Jimenez  
> **Date:** Monday, 9 February 2026, 8:20 AM  
> **Subject:** Hull 121, mussel harvest vessel for Shelf Break Shellfish: principal characteristics (E-26-07)
>
> Dear Dana,
>
> Shelf Break Shellfish Company has asked us to propose a harvest vessel on our Series 18 lines. Please study their Statement of Requirements, together with the answers Kathryn Knight gave to our questions, and establish the basic characteristics of the boat: length, weight, displacement, draft, engines, speed, fuel and range. I have assigned Hull 121 to the inquiry.
>
> Please prepare two documents:
>
> 1. The Principal Characteristics Sheet, H121-000-01 Rev A, as a Word document. It goes to Ms. Knight, who will take it to her lender on Friday. Please follow the form of the Hull 116 sheet, including the statement against each of her requirements.
> 2. The sizing calculation, H121-000-02 Rev A, as an Excel workbook with live formulas. This stays with us. I will check the sheet against it, so please make the choice of length, engine and tanks easy to follow.
>
> Please work to DOP-03. Reggie Woods at Harbor Gateway has sent data for four engine packages, and the choice should be made from those. Our build record has the weights and trials of the earlier boats, and the hydrostatics of the parent hull are in a separate file.
>
> Stability, trim, structure and arrangement will follow in Phase 2 and need not be addressed now.
>
> I should be grateful to have both by noon on Wednesday, so that I can review them before Heather Griffin sends the sheet on Thursday.
>
> Sincerely,
>
> Andrea Butler, P.E.  
> Chief Naval Architect  
> Cerritos Channel Boat Works, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CCBW\_Build\_Record\_Weights\_and\_Trials.xlsx](inputs/CCBW_Build_Record_Weights_and_Trials.xlsx) · Excel workbook, 12 KB
- [DOP-03\_Rev4\_Phase\_1\_Sizing.pdf](inputs/DOP-03_Rev4_Phase_1_Sizing.pdf) · PDF, 27 KB
- [Fwd\_SBSC\_answers\_to\_questions\_2026-02-05.eml](inputs/Fwd_SBSC_answers_to_questions_2026-02-05.eml) · email, 3 KB
- [H104-100-02\_Hydrostatics\_Series18\_Parent.csv](inputs/H104-100-02_Hydrostatics_Series18_Parent.csv) · CSV table, 1 KB
- [H116-000-01\_RevA\_Principal\_Characteristics\_Sheet.docx](inputs/H116-000-01_RevA_Principal_Characteristics_Sheet.docx) · Word document, 38 KB
- [HG-26-0119\_Tarrant\_Engine\_Data.pdf](inputs/HG-26-0119_Tarrant_Engine_Data.pdf) · PDF, 6 KB
- [SBSC-V2-SOR\_Rev1\_Statement\_of\_Requirements.pdf](inputs/SBSC-V2-SOR_Rev1_Statement_of_Requirements.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [H121-000-01\_RevA\_Principal\_Characteristics\_Sheet.docx](output/H121-000-01_RevA_Principal_Characteristics_Sheet.docx) · Word document, 37 KB
- [H121-000-02\_RevA\_Sizing\_Calculation.xlsx](output/H121-000-02_RevA_Sizing_Calculation.xlsx) · Excel workbook, 89 KB

H121-000-01\_RevA\_Principal\_Characteristics\_Sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="H121-000-01_RevA_Principal_Characteristics_Sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="H121-000-01_RevA_Principal_Characteristics_Sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Andrea,
>
> The Hull 121 characteristics sheet and the sizing workbook are ready for your review. A 55 ft boat on the Series 18 lines meets every requirement that can be settled in Phase 1.
>
> | | Outbound | Full load |
> |---|---|---|
> | Displacement | 77,100 lb | 96,000 lb |
> | Navigational draft | 4 ft 3 in | 4 ft 8 in (limit 5 ft 0 in) |
> | Freeboard | 3 ft 7 in | 3 ft 2 in |
> | Required speed | 19 kn at 79% power | 16 kn at 78% power |
> | Speed at 90% power | 20.7 kn | 17.3 kn |
>
> **The three choices**
> - **Length, 55 ft (three bays):** 52 ft is too short for the totes and harvest station, and 58 ft is 2 ft over the slip limit.
> - **Engines, two T13M-715 MC with 2.48 gears:**
>   - The 525 is over its full rating at both speeds.
>   - The 580 needs 98% outbound and 95% loaded. Even with none of the 8% margin used, it is at 90.3% loaded.
>   - The 800 is rated for only 1,500 hours a year, against the owner's 2,050.
> - **Tanks, 2 x 275 gal:** three harvest days with reserve need 501 gal. Range is 117.6 nm, which I rounded down to 115 nm on the sheet. The nearest 5 nm would be 120.
>
> **Please look at these before Thursday**
> 1. **Coast Guard rules for 50 ft and over.** The owner cites only 46 CFR Part 28. From memory, 46 U.S.C. 4503 also requires class, or an approved alternative, for new fishing vessels of 50 ft or more working beyond three miles. That could affect her cost, so it should be confirmed. The sheet says only "Rules for this length to be confirmed" and marks the item "Phase 2". Do you want it said more plainly, since the sheet goes to her lender?
> 2. **Outbound freeboard.** It is 1 in over the 3 ft 6 in maximum, which she sets only for full load. The sheet says so.
> 3. **Trim.** Drafts are for level trim. Only 4 in remain under the draft limit, and the crane is right aft.
> 4. **Light engine load.** The engines run 6.5 hours a day at the farm at 13% and 3% of rating. Reggie Woods should be asked whether that is acceptable.
>
> The berths, galley and head are also marked "Phase 2". The sheet is dated 11 February and shows your approval as pending, so please change that line when you approve it.
>
> Sincerely,  
> Dana
>
> Files are in output/:
> - H121-000-01_RevA_Principal_Characteristics_Sheet.docx
> - H121-000-02_RevA_Sizing_Calculation.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 0 |
| Without it | 45 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The boat's length, engines, tanks, speeds and range follow the office rules and the owner's answers, and both documents agree. The two workbook faults appear only with a much heavier boat or an already rejected engine.
- **Nothing** (the middle answer). The boat's length, engines, tanks, speeds and range are right, follow the office's rules and match across both documents. The two formula errors appear only for a much heavier boat or an engine already ruled out.
- **Nothing**. The length, engine, tanks and figures follow the office rules and supplied data, and the two documents agree. The two formula faults appear only with a heavier boat or an engine already ruled out, so nothing issued changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Rewrite the power formula to use the nearest trials actually run at that speed, copy it to all five sheets using it, then retest with a heavier boat.
- **45 minutes** (counts). Rewrite the formula to use the nearest lighter and heavier trials actually run at that speed, copy it to all five sheets using it, and retest with heavier boats.
- **45 minutes**. Rewrite the power formula to use the nearest trials actually run on either side, copy it to all five sheets using it, then test with heavier boats.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook's outbound power formula breaks if the boat grows about 5% heavier. It reads a trial that was never run at that speed, shows #DIV/0! and wrongly fails the engine and tanks. It should skip to the next trial that was run. *(does not work)*

Slips that would do no harm:

1. Entering the largest engine, package 4, in the workbook's choice cell makes both speeds at 90% power show #REF!, because the speed tables stop too low. They should run higher. That engine is ruled out on annual hours anyway. *(does not work)*

The verdict: The length, weights, draft, engines, speeds, fuel and range are all correct, and the owner's sheet matches the calculation and answers each requirement. The one real weakness is in the office workbook, whose power formula fails if the boat gets about 5% heavier.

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
| What it does best | Every choice of length, engine and tanks is tested against all the alternatives, checked against the builder's own trials, and matches the client sheet. | Every figure on the owner's sheet is right, and traces to a workbook that tests each length, engine and tank option side by side. | Length, engine and tank choices are correct, tested against every alternative, and traceable from the owner's sheet back to the trials and weights. |
| What holds it back | The workbook's outbound power formula fails if the boat grows about 5% heavier, so it needs repair before Phase 2 weight changes. | The workbook's outbound power formula fails with an error if the boat grows about 5% heavier, which Phase 2 could well trigger. | The outbound power formula fails with a visible error if the boat grows about 5% heavier, so it needs repair before Phase 2. |
| Why this grade | The client sheet is correct, complete and ready to send. The workbook makes each choice easy to check and raises real concerns for later. Its formula fault affects only a heavier boat, not any issued figure. | The owner's sheet is correct and ready for review, with the right boat, engine and tanks. The workbook checks its own method and flags real risks. Its formula fault affects only later, heavier versions, not today's figures. | Every figure going to the owner and lender holds up, and the workbook shows why each choice was made, with checks most would skip. The formula fault appears only if the boat gets heavier, and it shows plainly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The boat's size, engines, tanks and speeds are soundly worked out and match the owner's needs. But the sheet going to her lender only hints at a rule that could raise the cost.
  - Check the federal rule for new fishing boats of 50 ft or more, then say plainly on the owner's sheet that outside certification or an approved alternative may add cost before pricing. (20 minutes)
- **30 minutes** (counts). The boat's size, engines, tanks, speeds and range are sound and match the calculation. But the sheet goes to a lender and only hints at a rule that could raise the price. The workbook's errors affect only rejected or later options.
  - Check the federal rule for fishing boats of 50 ft or more, then say plainly on the owner's sheet that outside design approval may be needed and could raise cost. (30 minutes)
- **70 minutes**. The boat's size, engines, tanks and figures are sound and agree between both documents. But the lender's sheet understates a rule that could raise cost, and the workbook shows errors when ordinary choices change.
  - Say plainly on the owner's sheet that new fishing boats of 50 ft or more may need classification or an approved alternative, which could raise cost and needs settling before pricing. (20 minutes)
  - Repair the workbook's speed and power formulas so they still give answers, or a clear out-of-range note, when engine, length or equipment weight changes. (50 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The owner's sheet says only that rules for this length are "to be confirmed" in Phase 2. It should tell her and her lender that fishing boats of 50 ft or more may need classification or an approved alternative, which could raise the cost and needs settling before pricing. *(missing)*
2. The workbook's live formulas break on ordinary changes. Choosing the 800 hp engine, a 52 or 58 ft length, or adding 4,000 lb of equipment gives error values for speed or power. It should keep calculating, because the next design phase starts from it. *(does not work)*

The verdict: The boat's size, weight, draft, engines, speeds, fuel and range are all correct, and the choices are clearly explained. However, the owner's sheet underplays a safety rule that could raise the cost, and the workbook shows errors when some inputs are changed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The length, engine and tank choices are right, each tested against every alternative and checked against the yard's own trials and weights. | Length, engine and tank choices are correct, follow the office practice, and trace clearly from the owner's sheet back to the trial data. | Length, engines, tanks, drafts, speeds and range are correctly worked from the yard's own trials and practice, and are easy to trace between documents. |
| What holds it back | The owner's sheet only hints at the 50 ft classification rule, and the workbook gives errors when some other engines, lengths or heavier equipment are tried. | The workbook gives error values when length, engine or equipment weight is changed, and the owner's sheet understates the 50 ft classification question. | The workbook gives error values on ordinary input changes, and the owner's sheet understates the possible classification rule for boats of 50 ft or more. |
| Why this grade | The boat is sized correctly, the sheet follows the house form, and the reasoning is easy to check. The classification rule is too faint on the owner's sheet, but the cover message raises it before anything is sent. | The boat is sized correctly and the owner's sheet is nearly ready to send. The covering message raises the classification risk, but the sheet barely mentions it, and the workbook needs repair before the next design phase. | The boat is sized correctly and the owner's sheet is nearly ready to send. The covering message flags the Coast Guard question before issue, but the sheet is vague on it and the workbook needs repair before Phase 2. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Sized the boat independently from the inputs, for all four engines and three tank sizes. Lightship 64,075 lb, displacements 77,109 and 96,009 lb, drafts, freeboards, powers 568 and 554 bhp, 501 gal needed and 117.6 nm range all match the submission.
- Length: 27.83 ft of clear deck is needed. Only 55 ft gives enough (28.5 ft) and stays within the 57 ft slip limit (56 ft over fenders). Correct.
- Engines: the 525 is at 106% and 104% of rating, the 580 at 98% and 95%, and the 800 IN is limited to 1,500 hours a year. The 715 MC is the right choice, and 2.48 is the ratio nearest 850 rpm.
- Speed at 90% power: I got about 20.7 and 17.3 kn. Matches.
- Compared the sheet with the workbook Summary, and the message with both: the figures agree. The 1 in freeboard excess and the 100 lb rounding differences are disclosed.
- Recalculated the workbook in LibreOffice: no cell changed from its saved value and there are no errors as issued.
- Checked the Notes claim that a smooth curve gives 0.2% to 0.6% more power: I got 0.2% and 0.5 to 0.6%. True.
- Changed the choice cells and weights in the workbook: some valid entries give error values (see mistakes).
- Checked the sheet's statement against each owner requirement: all are covered. Item 7.1 is vague (see mistakes).
- Looked at both sheet pages and the workbook page images: readable, with no overlaps that affect use.

Inspector 2:

- Length: 6 totes at 45 in plus gaps plus the 4 ft 6 in station needs 27 ft 10 in. Only 55 ft LOA (28 ft 6 in clear, 56 ft over fenders) passes both the deck and slip tests. Agrees.
- Deck width: 12 ft 4 in of totes plus the 3 ft lane is 15 ft 4 in, within 16 ft. Agrees.
- Lightship: refitted the groups on LOA from the build record in Python, with maker's engine and gear weights, equipment plus 10%, and 8% margin. Got 64,075 lb. Agrees.
- Displacement: got 77,109 lb outbound and 96,009 lb full load from the owner's tote weights. Agrees.
- Hydrostatics: interpolated the parent table with three added bays. Hull draft 2.68 / 3.07 ft, navigational draft 4.27 / 4.65 ft, freeboard 3.57 / 3.18 ft, LWL 52.28 ft. All agree after rounding.
- Power: reduced the Series 18 trials independently. Got 568 bhp (79%) at 19 kn and 554 bhp (78%) at 16 kn. Speeds at 90% power are 20.7 and 17.3 kn. Agrees.
- Engine choice: ran all four packages. The 525 is over 100%, the 580 is at 98% and 95%, and the 800 is limited to 1,500 h a year. Only the T13M-715 MC passes. The message's 90.3% for the 580 with no margin also checks.
- Gear: 2,100 / 2.48 = 847 rpm, the nearest to 850 of the ratios offered. Agrees.
- Fuel and range: got 132.3 gal a day, 501 gal needed and 117.6 nm range. 2 x 275 gal is the smallest pair that passes. Rounding range down to 115 nm is disclosed.
- Workbook: formulas are live with no stored error values. Changing the tank and engine inputs and recalculating carried through and turned the agreement tests to No as it should.
- Checks and Notes sheets: confirmed the plus 5% fuel case, 2,051 annual hours, the weight available to 5 ft 0 in draft, and the 0.2% to 0.6% smooth-curve statement. All hold.
- Characteristics sheet: every figure compared with the workbook Summary and they match. It follows the Hull 116 form, and the owner's requirements are each answered with correct references.
- Page images of the sheet and of the workbook pages viewed, and chart ranges checked: readable, no overlaps, and the charts plot the correct ranges.
- Message: its claims on options, draft margin, freeboard, engine load and the 50 ft rule were checked against the files and trade knowledge. They are sound and openly flagged for review.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Length: 55 ft 0 in LOA moulded (three 3 ft bays added to the 46 ft parent), 56 ft over fenders. Totes need 6 x 45 in + 5 x 2 in = 23.33 ft, plus 4.5 ft harvest station = 27.83 ft clear deck. 55 ft gives 55 - 25 - 1.5 = 28.5 ft; 52 ft gives only 25.5 ft; 58 ft is 59 ft over fenders against the 57 ft slip limit. LWL about 52.3 ft at full load.
   - The work **agrees**
2. Lightship: about 64,100 lb including 8% margin. Sum of groups about 59,300 lb: structure 25,700, engines 6,040, gears 1,520, shafting 3,560, electrical 2,490, navigation 540, auxiliary 4,100, outfit 6,740 (linear fits on LOA through Hulls 104, 107, 111, 116 only), mission equipment 7,860 x 1.10 = 8,646.
   - The work **agrees**
3. Full load displacement: about 96,000 lb (42.9 LT) = lightship 64,075 + fuel 550 gal 3,905 + fresh water 834 + five persons 1,125 + loose gear 1,500 + 18 totes x 1,365 = 24,570. Outbound: about 77,100 lb (34.4 LT) with totes at 315 lb each.
   - The work **agrees**
4. Draft at full load: hull 3.07 ft (3 ft 1 in), navigational 4.65 ft (4 ft 8 in) with the skeg 1 ft 7 in below baseline, against a 5 ft 0 in limit. Freeboard to working deck 3.18 ft (3 ft 2 in), inside 2 ft 6 in to 3 ft 6 in. Outbound: hull 2.68 ft, navigational 4.27 ft. Parent volume plus 9 ft x parallel section area at the same draft.
   - The work **agrees**
5. Power: trial shaft power about 968 shp for 16 kn loaded (V/root L 2.21, displacement-length ratio 300) and about 992 shp for 19 kn outbound (2.64 and 247). With 10% service, 0.96 gear and 90% rating, the need is about 616 and 631 rated bhp per engine. The outbound speed governs. A spread of about 3% from the fairing method is acceptable.
   - The work **agrees**
6. Engine: two Tarrant T13M-715 MC, 715 bhp (533 kW) at 2,100 rpm, gear 2.48 to 1 (847 propeller rpm). The 525 HD and 580 MC are too small. The 800 IN is limited to 1,500 h/yr against 2,050 h/yr required and is larger than needed. At required speeds the chosen engines run at about 78% (loaded) and 79% (outbound) of rated power.
   - The work **agrees**
7. Service speeds at 90% rated power: about 17.3 kn at full load and 20.7 kn outbound, against 16 and 19 kn required.
   - The work **agrees**
8. Fuel: about 132 gal per harvest day; 3 days x 1.20 / 0.95 = about 500 gal, so 2 x 275 = 550 gal tanks. Range at 16 kn loaded about 115 to 120 nm (550 x 0.95 x 0.80 = 418 gal at about 57 gal/h including generator), against 100 nm required.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
