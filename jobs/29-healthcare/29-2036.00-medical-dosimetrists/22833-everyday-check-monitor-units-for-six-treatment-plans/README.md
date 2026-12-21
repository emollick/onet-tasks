# Check monitor units for six treatment plans

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › everyday assignment for O\*NET task 22833

> **O\*NET task:** Calculate, or verify calculations of, prescribed radiation doses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Independently recalculate the machine settings that deliver the prescribed radiation dose for six patients' plans, and produce a signed-off-ready check workbook flagging any plan to hold. |
|:---|:---|
| Employer (invented) | Box Springs Medical Physics Group, Riverside, CA |
| To hand over | Excel workbook (cover page plus one calculation page per plan) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi there,
>
> Thank you so much for picking this up while I'm away. My sister's wedding is this weekend and I can actually enjoy it now!
>
> The Victoria Avenue batch came in from Lucas this morning: six plans, 14 fields, all due for an independent MU check before they treat. Three of them start Monday, so Andre has set aside Friday at 3:00 to review and sign.
>
> What he needs is the finished check record for the batch, done the way QP-07 describes: one Excel workbook with a cover page for his review and a page for each plan. Please keep the calculations live in the cells. Andre likes to click into a number and see where it came from, and it saves him a lot of time. Call it `VAROC_MU_check_2026-03-12.xlsx`.
>
> Everything is in the folder:
>
> - `VAROC_plan_packets_2026-03-12.pdf`: Lucas's plan reports. The last one is an electron boost with his hand calc.
> - `VAROC_rx_export_2026-03-12.csv`: signed prescriptions from their record system. It lists all of next week's starts. The two VMAT patients go through measured QA, so you can leave those alone.
> - `VAROC_ClinaciX_hand_calc_data_rev7.xlsx`: Alan's beam data for their Clinac. This is the current set.
> - `BSMP_QP-07_independent_MU_check_rev5.docx`: our procedure, with the conventions and action levels.
>
> I haven't started on any of them, so it's a clean slate. Put "Dosimetry, for L. Sorensen" on the checked-by line and leave Andre's blank.
>
> I owe you a very good coffee when I'm back. Thank you again!
>
> Leilani
>
> Leilani Sorensen, CMD  
> Box Springs Medical Physics Group, Riverside  
> lsorensen@boxspringsphysics.com  
> Thursday, March 12, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BSMP\_QP-07\_independent\_MU\_check\_rev5.docx](inputs/BSMP_QP-07_independent_MU_check_rev5.docx) · Word document, 38 KB
- [VAROC\_ClinaciX\_hand\_calc\_data\_rev7.xlsx](inputs/VAROC_ClinaciX_hand_calc_data_rev7.xlsx) · Excel workbook, 20 KB
- [VAROC\_plan\_packets\_2026-03-12.pdf](inputs/VAROC_plan_packets_2026-03-12.pdf) · PDF, 186 KB
- [VAROC\_rx\_export\_2026-03-12.csv](inputs/VAROC_rx_export_2026-03-12.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VAROC\_MU\_check\_2026-03-12.xlsx](output/VAROC_MU_check_2026-03-12.xlsx) · Excel workbook, 68 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Leilani,
>
> The check record for the batch is done and ready for Andre on Friday at 3:00. Five plans pass, including all three Monday starts. **The electron boost is on HOLD.**
>
> **HOLD: VA-20377 LtBrst_Boost_9E, starts Tuesday 3/17**
> - Lucas's hand calc uses the SSD 100 output, but the patient is set up at 105 cm.
> - Check MU is 252.4 against his 224, a difference of -11.2% (action level ±5%).
> - At 224 MU she would get about 177.5 of the prescribed 200 cGy per fraction.
> - Leaving out the SSD factor gives 224.2 MU, which matches his number, so that looks like the whole cause.
> - I haven't contacted Lucas or changed his MU. He needs to correct it and resend, and Andre has to clear it before Tuesday. Her tangents finish Monday, so it's worth telling Lucas today.
>
> | Plan | Plan difference | Largest field difference | Result |
> |---|---|---|---|
> | WBRT_6X | +0.6% | +0.7% | PASS |
> | T12-L3_APPA | +0.5% | +1.5% | PASS |
> | LtBrst_Tang | +2.6% | +3.1% | PASS |
> | LUL_3fld | +2.7% | +4.0% | PASS |
> | Pelvis_4fld | -0.3% | -1.8% | PASS |
> | LtBrst_Boost_9E | -11.2% | -11.2% | **HOLD** |
>
> Andre may want to look at the LUL plan's LPO field. At +4.0% it is the closest passing field to its ±5% limit. All three lung fields check high, which is the usual direction for a hand calc through lung.
>
> All six plans match their signed prescriptions.
>
> **About the workbook**
> - **Layout:** The cover and the six plan pages come first. Behind them I added gray tabs with Alan's rev 7 tables and the prescription export, so every factor traces back to its source. Every tab prints on one letter page.
> - **Rounding:** Check MU shows to 0.1, but the percentages use the unrounded value. A hand recalculation from the displayed MU can differ by about 0.1%.
> - **Sign-off:** The checked-by line reads as you asked, and I dated it 2026-03-12. Change that if you want a different date. Andre's line and date are blank.
>
> Enjoy the wedding!
>
> The file is `output/VAROC_MU_check_2026-03-12.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The calculations follow the procedure and use the right data. They correctly hold the one plan with an uncorrected distance. The machine angles missing from that page affect no number or decision, and they are in the source packet.
- **Nothing** (counts). All six plans are checked correctly with live calculations, and the one unsafe plan is caught, explained and put on hold. The missing machine angles on one page change no result or decision.
- **Nothing**. The dose checks are correct, live in the cells and match the procedure. The one unsafe plan is caught, explained and put on hold. The missing machine angles on one page change no result or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The electron boost page leaves out the machine angles (gantry 34, collimator 0, couch 0), although the procedure asks for the geometry on every plan page. The angles do not enter the dose calculation, so the result is unchanged. *(missing)*

The verdict: The check record is sound: all 14 fields recalculate correctly, the formulas are live, and it rightly holds the electron boost, which would underdose the patient by about 11%. Its only flaw is that the boost page omits the machine angles, which changes no result.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the electron boost calculated without its 105 cm distance correction, proves the cause by reproducing the client's number, and holds the plan. | It catches the electron boost's missing 105 cm distance correction, proves the cause, and holds the plan with every number traceable in live cells. | It catches the electron boost's missing 105 cm distance correction, shows the 11% underdose and its cause, and correctly holds the plan. |
| What holds it back | The electron boost page omits the gantry, collimator and couch angles that the procedure's geometry section calls for. | The electron boost page omits the gantry, collimator and couch angles the procedure asks for, though they do not affect the dose. | The electron boost page omits the gantry, collimator and couch angles that the procedure wants recorded with the geometry. |
| Why this grade | All 14 fields are checked correctly with live, traceable formulas. The one unsafe plan, about 11% underdosed, is caught, explained and held. The physicist could review and sign from it; the only slip is harmless. | All 14 fields are calculated correctly from the current beam data. The one underdosing plan is held with its cause shown. The physicist can trace every number and sign from a clear cover page. | All 14 fields are checked correctly with live, traceable formulas, and the one unsafe plan is stopped with its cause proven. The physicist can review and sign from it; only some harmless setup angles are missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The plan entries, beam tables and calculations I checked hold up. The workbook follows the procedure and correctly holds the electron boost, whose machine setting ignores the longer treatment distance. The physicist can review and sign it.
- **Nothing** (counts). I recalculated every field from the beam data and the results matched. The one unsafe plan, the electron boost, is correctly held with its cause explained. The workbook follows the procedure and is ready for the physicist's review.
- **Nothing**. I recalculated all 14 fields from the beam data and every figure matched. The unsafe electron boost is correctly held with its cause, the calculations are live, and the cover is ready for the physicist to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The check record is correct and ready for the physicist's review: five plans rightly pass, and the electron boost is rightly held because its calculation ignored the longer treatment distance. The calculations are live and traceable, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the boost plan's missing 105 cm distance correction, proves the cause, and shows the patient would be underdosed by about 11%. | It catches the boost's missing distance correction, proves the cause, and lets the physicist trace every number back to the beam data. | It catches the uncorrected 105 cm electron distance, proves it explains the whole error, and holds the plan with the delivered dose stated. |
| What holds it back | Plan pages are dense with small print, and the long lookup formulas take some effort to follow when clicked. | Plan pages are dense with small print, and the formulas behind the table lookups are long to follow when clicked. | The plan pages are dense, with long lookup formulas and small print that take the physicist some effort to trace. |
| Why this grade | All 14 fields are calculated correctly with live, traceable formulas. The one unsafe plan is held with its cause and dose effect stated. The physicist can review and sign it as it stands. | All 14 fields are calculated correctly by the clinic's procedure with live formulas. The one unsafe plan is held, with its cause and dose effect stated. The physicist could review and sign from it as it stands. | All 14 fields are checked by the clinic's own procedure with live, traceable calculations. The one unsafe plan is caught, explained and held, and the physicist can review and sign from a clear cover page. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 13 photon fields from the packet geometry and rev 7 tables in separate code (ISF, Sc, Sp, TMR, OAR, EDW, couch): every check MU, field difference and plan difference matches the workbook
- Recalculated the electron boost: insert factor 0.991, effective SSD 80.0 cm, SSD factor 0.8885, check MU 252.4, difference -11.2%, 177.5 cGy delivered. All match, and leaving out the SSD factor gives 224.2 MU, as stated
- Compared entered geometry, doses, MU, dates and approvals with the plan packet PDF, including the beam's-eye views and the LPO SPD and offset geometry: no errors found
- Compared prescriptions and first treatment dates with the signed export: all six match, and the LUL 97% isodose gives 309.3 cGy
- Compared the copied beam-data tabs with the rev 7 file cell by cell: no differences
- Recalculated the whole workbook in LibreOffice: no formula errors and no change from the saved values. Formulas are consistent across fields and plan pages
- Checked action levels, PASS/HOLD logic, hold wording, cover contents and sign-off lines against QP-07 and the request: all present and correct
- Exported to PDF: 18 tabs on 18 letter pages. The pages viewed (cover, LUL, pelvis, boost) are readable with no overlaps
- Checked the message's figures and claims against the workbook and inputs: they agree

Inspector 2:

- Recomputed all 13 photon fields independently in Python from the rev 7 tables and QP-07 section 4. Every factor, check MU, field difference and plan difference matches the workbook.
- Recomputed the electron boost: insert factor 0.991, effective SSD 80.0 cm, SSD factor 0.8885, check MU 252.4 against 224 (-11.2%), 177.5 cGy per fraction delivered. The workbook and message agree, and leaving out the SSD factor reproduces 224.2 MU.
- Compared the geometry, depths, field doses and MU on all plan pages with the packet PDF. No entry errors found.
- Compared the copied rev 7 data tabs with the original cell by cell: 0 differences. The Rx export copy matches the CSV.
- Checked each prescription, isodose or reference point, field dose sum, approval date and first treatment date against the signed export. All match, including 309.3 cGy at the LUL reference point for the 97% isodose.
- Checked the action levels, plan categories and PASS/HOLD results against QP-07 section 6. They are correct.
- Checked the formulas are live by changing the WBRT MU, the LUL dose per fraction and the boost MU, then recalculating. The results and the cover headline updated correctly.
- Rendered the workbook: 18 tabs print on 18 letter pages. The cover and plan pages I viewed are readable. The checked-by line reads as asked, and the physicist's line and date are blank.
- Checked the figures and claims in the message against the workbook and inputs. All are supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VA-20418 whole brain, 6X: check MU about 161.0 (RT LAT, plan 162, +0.6%) and 159.9 (LT LAT, plan 161, +0.7%); check dose 301.9 vs 300.0 cGy, plan difference +0.6%; PASS at 3%.
   - The work **agrees**
2. VA-20427 spine AP/PA, 15X: check MU about 173.3 (AP, plan 171, -1.3%) and 255.2 (PA, plan 259, +1.5%), using SPD 103/97 and couch factor 0.986 on the PA; check dose 402.0 vs 400.0 cGy, plan difference +0.5%; PASS at 3%.
   - The work **agrees**
3. VA-20402 left breast tangents, 6X with EDW15 and EDW30 (factors 0.917 and 0.836 at Y = 10.8 cm): check MU about 166.9 (plan 172, +3.1%) and 189.1 (plan 193, +2.0%); plan difference +2.6%; PASS at the 4% thorax/breast level.
   - The work **agrees**
4. VA-20431 left lung three-field, 6X, using effective depths, 3.35 cm off-axis distance and couch factors 0.978 (PA) and 0.965 (LPO): check MU about 120.4 / 127.2 / 118.2 vs plan 122 / 131 / 123 (+1.3%, +3.0%, +4.0%); check dose 317.7 vs 309.3 cGy, plan difference +2.7%; PASS at 4% plan and 5% field.
   - The work **agrees**
5. VA-20396 pelvis four-field, 15X: check MU about 52.9 / 51.6 / 54.4 / 54.0 vs plan 53 / 52 / 54 / 53 (+0.2%, +0.7%, -0.8%, -1.8%); check dose 179.4 vs 180.0 cGy, plan difference -0.3%; PASS at 3%.
   - The work **agrees**
6. VA-20377 electron boost, 9 MeV at 105 cm SSD: insert factor 0.991, equivalent square 6.86 cm, effective SSD 80.0 cm, dmax 2.1 cm, gap factor (82.1/87.1)^2 = 0.888; check MU about 252.4 vs plan 224, difference -11.2%; HOLD.
   - The work **agrees**
7. Cause of the electron discrepancy: the clinic's hand calculation uses the 100 cm SSD output and leaves out the 5 cm gap. 224 MU would deliver about 177.5 cGy per fraction to the 90% isodose instead of 200. The plan goes back to Lucas Alvarez for correction and must be cleared by Andre Nichols before the first treatment on Tuesday 2026-03-17; the MU are not changed by the checker.
   - The work **agrees**
8. Prescription check: dose per fraction, fractions and total agree with the signed prescriptions for all six plans. The lung plan is prescribed to the 97% isodose, so its reference point dose is 300 / 0.97 = 309.3 cGy per fraction (3093 cGy total), which its three field doses add up to.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
