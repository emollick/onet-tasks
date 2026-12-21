# Verify weatherization income eligibility for rental buildings

[All jobs](../../../README.md) › [Construction](../../README.md) › [Energy Auditors](../README.md) › everyday assignment for O\*NET task 19563

> **O\*NET task:** Verify income eligibility of participants in publicly financed weatherization programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 16 tenant applications against weatherization income rules, decide whether three apartment buildings qualify, complete the eligibility form, and write the owner's determination letter. |
|:---|:---|
| Employer (invented) | Pumpkin Creek Public Power District, Bridgeport, NE |
| To hand over | Completed Excel eligibility worksheet and Word determination letter |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Powell, Executive Director, Camp Clarke Homes, Inc.  
> **To:** Noah Owens, Energy Auditor, Pumpkin Creek Public Power District <nowens@pumpkincreekppd.org>  
> **Date:** Monday, September 14, 2026  
> **Subject:** Railroad Avenue Apartments: income eligibility for weatherization
>
> Dear Mr. Owens:
>
> Camp Clarke Homes, Inc. requests a determination of whether the three buildings at Railroad Avenue Apartments in Bridgeport qualify by income for the District's Weatherization Assistance Program. The property has 18 units: eight in Building A, six in Building B and four in Building C. All are rented at market rate.
>
> We have collected household applications and proof of income from our tenants. They are attached as one PDF per building, in unit order, with each page numbered. Sixteen households applied. Unit A-4 is vacant, and the tenant in B-2 chose not to apply. Our September 1 rent roll is also attached, together with the Section 4 procedures and the blank Form WX-12 that your office sent us in July.
>
> Would you please review the applications and prepare the following:
>
> 1. The completed Form WX-12 (Excel), covering every unit and all three buildings. I understand that this form stays in the District's file and does not come back to us.
> 2. A determination letter (Word), addressed to me and ready for your signature, stating the result for each building and what we must do next.
>
> Please date both Friday, September 18, 2026. Our board meets on Tuesday, September 22, and I intend to place your letter before them. They will decide that evening whether to sign the owner agreement, so they will need to understand from the letter where each building stands.
>
> Our mailing address is P.O. Box 318, Bridgeport, NE 69336.
>
> Thank you for your attention to this matter.
>
> Respectfully,
>
> Judith Powell  
> Executive Director  
> Camp Clarke Homes, Inc.  
> 308-555-0162

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Applications\_Building\_A.pdf](inputs/Applications_Building_A.pdf) · PDF, 342 KB · marked "simulated" for this repository
- [Applications\_Building\_B.pdf](inputs/Applications_Building_B.pdf) · PDF, 323 KB · marked "simulated" for this repository
- [Applications\_Building\_C.pdf](inputs/Applications_Building_C.pdf) · PDF, 320 KB · marked "simulated" for this repository
- [Procedures\_Section\_4\_Income\_Eligibility\_PY2026.pdf](inputs/Procedures_Section_4_Income_Eligibility_PY2026.pdf) · PDF, 87 KB
- [Rent\_Roll\_2026-09-01.xlsx](inputs/Rent_Roll_2026-09-01.xlsx) · Excel workbook, 8 KB
- [WX-12\_Multifamily\_Income\_Eligibility\_Worksheet.xlsx](inputs/WX-12_Multifamily_Income_Eligibility_Worksheet.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Determination\_Letter\_Railroad\_Avenue\_Apartments\_2026-09-18.docx](output/Determination_Letter_Railroad_Avenue_Apartments_2026-09-18.docx) · Word document, 38 KB
- [WX-12\_Railroad\_Avenue\_Apartments\_2026-09-18\_DISTRICT\_FILE\_ONLY.xlsx](output/WX-12_Railroad_Avenue_Apartments_2026-09-18_DISTRICT_FILE_ONLY.xlsx) · Excel workbook, 18 KB

Determination\_Letter\_Railroad\_Avenue\_Apartments\_2026-09-18.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Determination_Letter_Railroad_Avenue_Apartments_2026-09-18.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've completed the Form WX-12 and the determination letter for Railroad Avenue Apartments, both dated September 18, 2026. **Buildings A and C qualify by income. Building B does not; it is one eligible unit short.**
>
> | Building | Dwelling units | Eligible units | Share | Required | Result |
> |---|---|---|---|---|---|
> | A, 412 Railroad Avenue | 8 | 6 | 75% | 66% | Qualifies |
> | B, 418 Railroad Avenue | 6 | 3 | 50% | 66% | Does not qualify |
> | C, 105 W 9th Street | 4 | 2 | 50% | 50% | Qualifies |
>
> - **Before the board meets on September 22:** the letter tells the board it can act on the owner agreement for A and C without waiting for B. Further applications for B are due by December 17, 2026, and one more eligible unit would qualify the building.
> - **No margin in A and C:** each has exactly the number of eligible units it needs. The unit findings there deserve a second look before the letter is signed.
>
> **Still to do at the District**
> - Mr. Owens needs to sign the letter and the WX-12. His name is typed on both, but neither is signed.
> - The Program Manager's initials on the WX-12 are blank. They are needed before work is scheduled.
> - The letterhead is plain text, so use District stationery if you have it.
>
> **Confidentiality:** only the letter should go to Camp Clarke Homes. The WX-12 names households and shows their income and benefits, so it stays in the District's file. The letter and this note give building totals only.
>
> **Assumptions**
> - I read "good for 12 months" as expiring September 18, 2027.
> - I counted the 90 days for Building B from the letter's date.
> - The owner agreement (Form WX-20) was not in the materials. The letter refers to it but does not describe its terms or enclose it.
> - The letter covers income eligibility only. It says that building condition, prior weatherization and fuel information are reviewed separately.
>
> Files are in output/:
> - Determination_Letter_Railroad_Avenue_Apartments_2026-09-18.docx
> - WX-12_Railroad_Avenue_Apartments_2026-09-18_DISTRICT_FILE_ONLY.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The income figures match the tenants' papers, the right rule is applied to each building, and the letter tells the board clearly where each stands without revealing any household's details. It is ready to sign and send.
- **Nothing** (counts). Household incomes, limits and building results match the applications and the District's rules. The one-page letter tells the board clearly where each building stands and what comes next, without revealing any tenant's details. It only needs signing.
- **Nothing**. The household incomes, limits and building results match the applications and the program rules. The one-page letter tells the board clearly where each building stands, gives correct dates and next steps, and reveals no household's details.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form and letter are sound. Every household's income and eligibility matches the applications and the District's rules. The letter tells the board where each building stands and what to do next, without revealing any tenant's details. No mistakes were found.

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
| What it does best | Every household income, special case and building result follows the procedures, and the one-page letter gives the board a clear answer without exposing any tenant. | Every household's income and eligibility is worked out correctly, with page references and checks, and the one-page letter gives the board a clear result. | Every household's income is worked correctly from the proof, traced to page numbers, and the three building results follow the District's rules exactly. |
| What holds it back | The worksheet prints small with dense notes, and the letter is plain; neither affects its use. | The letter does not say whether a Building B household already found over income may reapply if its circumstances change. | The Building B section limits new applications to households that have not applied, without saying whether an over-income household could reapply if circumstances change. |
| Why this grade | All sixteen applications were worked out correctly, including the tricky ones most people slip on. The letter tells the board which buildings qualify, what to sign and how to fix Building B, while keeping tenants' details private. | All 18 units and three building results match the source papers and rules, including the tricky cases. The letter tells the board exactly what to do and protects tenants' privacy. Most professionals would slip somewhere. | It avoids the traps in the files, such as benefit-based eligibility, twice-monthly pay and one-time bonuses. The one-page letter tells the board plainly where each building stands and protects tenants' privacy. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The household incomes, eligibility findings and building results match the applications and the District's rules. The one-page letter tells the board where each building stands without revealing anyone's details. It only needs the normal signature.
- **Nothing** (counts). The household incomes, eligibility findings and building results match the applications and the District's rules. The letter tells the board clearly where each building stands without revealing private details. It only needs the normal signature.
- **Nothing**. Every household's income and eligibility matches the applications and the District's rules. The building results are right, and the letter tells the board what it needs without revealing private details. It only needs the normal signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form and letter are accurate and ready for signature. Every household's income matches the documents supplied, all three building results are right, and the letter gives the board clear next steps without revealing any tenant's details. No mistakes were found.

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
| What it does best | Every income source is traced to a packet page with correct methods and checks, giving the right result for all 18 units and three buildings. | Every household's income is worked out correctly from the proofs, with page references, pay checks and reasons, leading to the right result for each building. | Every household's income is worked correctly from the proofs, with page references and checks, leading to the right result for all three buildings. |
| What holds it back | The letter does not warn that A and C pass with no margin, and its letterhead is plain typed text. | The letter limits Building B's fix to households that have not applied and does not say what happens if none of them qualifies. | The letterhead is plain, and the letter does not mention that Buildings A and C qualify with no units to spare. |
| Why this grade | All the traps in the tenant files were handled correctly. The one-page letter tells the board plainly where each building stands and what to do next, without exposing any tenant's private information. Most professionals would slip somewhere. | All three building results and all sixteen household findings match the rules and documents, including the tricky cases. The one-page letter tells the board what to do and protects tenants' privacy. Most professionals would slip somewhere. | All three building results are right, and the tricky income cases were handled correctly. The one-page letter tells the board what it can sign and how to fix Building B, without exposing any tenant's details. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated annual income for all 16 applicant households from the stubs, benefit letters, tax form and employer letters; every WX-12 household total matches to the dollar
- Checked the 200% limits and eligible or over-income result for every unit against Table 4-1, including the categorical cases A-5 (SSI) and C-1 (ADC within 12 months); all correct
- Checked the likely traps: A-2 bonus added once, A-7 five-person household and actual 12-month seasonal pay plus unemployment, B-6 at 24 periods, B-4 gross pay, C-3 children's benefits, C-4 per diem excluded; all handled correctly
- Retested the buildings: A 6 of 8 (75% against 66%), B 3 of 6 (50% against 66%, one short), C 2 of 4 (50% against 50%); the WX-12, letter and message all agree
- Traced the WX-12 formulas for counts, shares, units needed, results, sums and limits; ranges and cached values are correct
- Recomputed the year-to-date checks in the notes, including pay-date counts and percentages; all agree within rounding and none is over 10%
- Checked packet page references, application numbers, application dates, names and household sizes against the PDFs and rent roll; no errors found
- Compared the WX-12 with the blank form: labels, sheets, drop-downs and footers intact, all 18 units listed, and counted and uncounted sources entered
- Checked dates: 90 days from 9/18/2026 is Thursday 12/17/2026, and the 12-month expiration of 9/18/2027 is reasonable
- Checked the letter against Section 4.8: units, eligible units, required share, result, dates, WX-20 and audit next step, shortfall and resubmission are all present, and no unit or household is identified
- Viewed all page images; nothing unreadable or overlapping that affects use

Inspector 2:

- Recalculated annual income for all 16 applicant households from the stubs, benefit letters, Schedule C, 1099-INT and employer letters: every figure on the WX-12 matches to the dollar.
- Tested the hard cases against Section 4: gross versus net Social Security, bonus added once, semi-monthly x 24, seasonal wages plus unemployment over 12 months, Schedule C line 31, per diem, child support, SNAP, vehicle sale, ended ADC. All handled correctly.
- Checked household sizes against the applications, including the A-7 baby not yet on the lease and the unrelated roommates in A-6: correct.
- Checked the 200 percent limits against Table 4-1 and both categorical findings (A-5 SSI, C-1 ADC within 12 months): correct.
- Checked the building test: A 6 of 8 (75% against 66%), B 3 of 6 (50% against 66%), C 2 of 4 (50% against 50%). Counts, shares, units needed and results are right.
- Traced the workbook formulas on all three sheets: ranges cover every row, the totals tie, and the blank form's labels and layout are unchanged.
- Checked packet page references, application numbers, application dates and year-to-date checks in the notes against the PDFs: they agree.
- Checked dates: 90 days from September 18, 2026 is Thursday, December 17, 2026; the 12-month expiration is September 18, 2027; all applications are under 90 days old.
- Checked the letter against Section 4.8: it has each required item for each building and the next steps, and names no unit, household, income or benefit.
- Viewed every page image: the letter fits one page with a clean table, and the WX-12 pages are readable.
- Checked the message's claims: the unsigned lines, blank Program Manager initials and missing Form WX-20 are all stated accurately.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Building A qualifies: 6 of 8 units eligible = 75.0% against 66% (6 needed). A-1, A-2, A-3, A-5, A-7, A-8 eligible; A-6 over income; A-4 vacant but stays in the total.
   - The work **agrees**
2. Building B does not qualify: 3 of 6 units eligible = 50.0% against 66% (4 needed), one unit short. B-1, B-5, B-6 eligible; B-3, B-4 over income; B-2 no application. One more eligible unit would make 4 of 6 = 66.7%; further applications are accepted within 90 days of the letter (by December 17, 2026).
   - The work **agrees**
3. Building C qualifies: 2 of 4 units eligible = 50.0% against the 50% share for four-unit buildings. C-1, C-3 eligible; C-2, C-4 over income.
   - The work **agrees**
4. Annual countable income, Building A (household size, 200% limit): A-1 \$22,768 (1, \$31,920); A-2 \$60,608 (4, \$66,000; \$600 bonus added once); A-3 \$47,065 (3, \$54,640; child support excluded); A-5 \$47,190 (2, \$43,280; over on income but categorically eligible through SSI); A-6 \$62,176 (2, \$43,280; roommates are one household); A-7 \$55,854 (5, \$77,360; 12-month seasonal wages \$27,619.79 + unemployment \$10,296 + wages \$17,938.27); A-8 \$38,432 (2, \$43,280; truck sale excluded, Social Security at gross).
   - The work **agrees**
5. Annual countable income, Building B: B-1 \$35,456 (2, \$43,280; Schedule C net \$22,615 + cafe wages and tips \$12,840.75); B-3 \$79,911 (2, \$43,280); B-4 \$36,855 (1, \$31,920; gross pay, not take-home); B-5 \$32,506 (2, \$43,280; disability + VA compensation, spouse's no-income form); B-6 \$30,342 (1, \$31,920; semi-monthly pay x 24).
   - The work **agrees**
6. Annual countable income, Building C: C-1 \$29,575 (3, \$54,640; also categorical through ADC paid November 2025 to April 2026, ended ADC entered at zero, SNAP excluded); C-2 \$71,593 (3, \$54,640); C-3 \$31,475 (3, \$54,640; children's survivor benefits counted); C-4 \$62,377 (2, \$43,280; per diem excluded).
   - The work **agrees**
7. Totals: 18 units, 17 occupied, 16 applications reviewed, 11 eligible, 5 over income, 1 no application, 1 vacant.
   - The work **agrees**
8. Determination date September 18, 2026; good for 12 months, to September 18, 2027 (September 17 also acceptable). The letter gives counts, shares, results and next steps (Form WX-20 and energy audit for A and C; resubmission for B) and does not identify eligible or ineligible units or households, or disclose income or benefits.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
