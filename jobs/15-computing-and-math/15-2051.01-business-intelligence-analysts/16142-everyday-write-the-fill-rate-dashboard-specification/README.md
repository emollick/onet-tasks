# Write the fill rate dashboard specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16142

> **O\*NET task:** Document specifications for business intelligence or information technology reports, dashboards, or other outputs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full build-ready specification for a food distributor's new fill rate dashboard, defining every measure, page, rule and expected test value. |
|:---|:---|
| Employer (invented) | Tijeras Provision Company (regional foodservice distributor), Albuquerque, NM |
| To hand over | Word report specification, BI-SPEC-2026-041 |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 25 minutes, 25 minutes, 28 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Jimenez, Manager, Business Intelligence <ljimenez@tijerasprovision.com>  
> **To:** Soo-ah Dubois <sdubois@tijerasprovision.com>  
> **Cc:** Marcus Howell  
> **Date:** Tuesday, July 14, 2026, 8:22 am  
> **Subject:** BR-2026-041 Fill Rate Dashboard: specification due Friday noon
>
> Soo-ah,
>
> I need the full report specification for the Fill Rate Dashboard, in Word, on our template (BI-TPL-04), every section filled in. It's due by noon Friday, July 17. It goes to Hector, Carl, Samuel and Jamal for the design review on Monday the 20th, and Marcus starts building from it on the 21st.
>
> Marcus should be able to build the whole thing from your document without opening the meeting notes or asking you a question. The four owners have to be able to read the definitions and sign them. Write for both.
>
> What I'll be checking:
>
> - Where Hector's request and the July 9 notes differ, the notes win. Say what changed.
> - Every measure on the mock-up has a definition and a formula down to table, column and code. That includes the variances, the status colors, and the period and quarter figures on page 3.
> - Every visual on all four mock-up pages is specified.
> - Section 10: each difference from the Shorts Report, with the old and new week 27 results side by side, by DC and for the company.
> - Section 11: expected week 27 values from Tyrone's validation extract, for the company, each DC and each contract, and short cases by reason group. Run them yourself. Marcus has to match them, so they must be right to the second decimal.
>
> Mark it version 1.0, draft for review. Leave the sign-off block blank apart from the names. Send me the one Word file, named BI-SPEC-2026-041. I don't need your workings.
>
> Attached: Hector's request, the meeting notes, Marcus's mock-up v2, the data dictionary, the validation extract, the Shorts Report SQL and the template.
>
> Leticia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BI-TPL-04\_report\_specification\_template.docx](inputs/BI-TPL-04_report_specification_template.docx) · Word document, 40 KB
- [BR-2026-041\_meeting\_notes\_2026-07-09.docx](inputs/BR-2026-041_meeting_notes_2026-07-09.docx) · Word document, 41 KB
- [BR-2026-041\_mockup\_v2.pdf](inputs/BR-2026-041_mockup_v2.pdf) · PDF, 76 KB
- [BR-2026-041\_report\_request.pdf](inputs/BR-2026-041_report_request.pdf) · PDF, 4 KB
- [EDW\_data\_dictionary\_Sales\_Orders\_v3.4.xlsx](inputs/EDW_data_dictionary_Sales_Orders_v3.4.xlsx) · Excel workbook, 16 KB
- [EDW\_validation\_extract\_FY26W27.xlsx](inputs/EDW_validation_extract_FY26W27.xlsx) · Excel workbook, 168 KB
- [RPT-117\_Shorts\_Report.sql](inputs/RPT-117_Shorts_Report.sql) · SQL code, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BI-SPEC-2026-041.docx](output/BI-SPEC-2026-041.docx) · Word document, 191 KB

BI-SPEC-2026-041.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BI-SPEC-2026-041.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BI-SPEC-2026-041.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Leticia,
>
> The Fill Rate Dashboard specification is done: BI-SPEC-2026-041, version 1.0, draft for review, dated July 17. It's on BI-TPL-04 with all 13 sections filled in, and the sign-off block has names only.
>
> **Week 27, old against new (Tyrone's extract)**
>
> | | Shorts Report | New fill rate | Target | Status |
> |---|---|---|---|---|
> | Company | 98.94% | 96.33% | 96.5% | Amber |
> | Albuquerque | 99.41% | 96.38% | 97.0% | Amber |
> | El Paso | 98.37% | 95.55% | 96.5% | Amber |
> | Lubbock | 99.05% | 97.36% | 95.0% | Green |
>
> - **Why it drops:** Measuring against the cutoff quantity takes off 2.66 points. Taking out the customers' own cuts gives 0.86 back, and not counting substitutes takes off 0.84. Section 10 walks through all 11 steps, by DC.
> - **Don't quote these as company results:** The extract covers only 65 customers.
> - **Contracts:** C-2231 (High Mesa) is red at 94.89% against 96%, C-2252 is amber, and the other four are green.
>
> **How far it's tested:** I worked out the section 11 values two separate ways and they agree. The source query reproduces them, but I ran it in SQLite, not SQL Server. The DAX has not been run. Week 27 is the first week of both the period and the quarter, so it can't test the period and quarter figures. Section 11 has Marcus check those on week 26.
>
> **For Monday's review**
> 1. **Adjusted fill rate (Carl, Jamal):** I took "leaves out" to mean vendor shorts come off the cases ordered. Adding them to shipped instead gives 98.06% rather than 98.03%, and no week 27 status changes. Jamal should check the wording in C-2252 and C-2263.
> 2. **Contract Sales access (Jamal):** The team has six people, but only Sean's and Jamal's sign-ins are in the contract table. Anyone else in the contract group would see an empty report.
> 3. **EDW connection (Marcus, Tyrone):** They need to confirm Power BI can reach the EDW. It's the only open item that holds up the build.
> 4. **Tuesday PDF (Marcus):** He should confirm our Power BI license can email page 1 alone as a PDF. This could hold up go-live.
>
> Section 12 lists my other readings where the notes were silent, each with someone to approve it. It also marks the owners and dates I proposed, including you as owner of the two page-header items.
>
> Soo-ah

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 0 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The main week 27 figures I recalculated match, and every mock-up page is specified. The two faults are small: the document states the intended result elsewhere, and a competent developer would fix both while building.
- **Nothing** (the middle answer). Company, distribution center, contract and reason figures matched my recalculation, and every mock-up visual is covered. The two confirmed gaps are small: the text already states the intended result, and the developer would settle both while building.
- **Nothing**. I re-ran the main week 27 figures and they match. Every measure and visual is specified. The two gaps are small: the text already says what those visuals must show, and a developer would load the test data himself.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite section 11's "How to run it" paragraph: load the workbook tabs and the calendar table into a test database, add the load-time column set to 2026-07-13 04:10, and connect there.
- **20 minutes** (counts). Rewrite section 11's "How to run it": load the workbook tabs and calendar table into a test database, add a load-time column set to 2026-07-13 04:10, and point the model there.
- **20 minutes**. Rewrite section 11's "How to run it" paragraph: load the workbook tabs and calendar table into a test database, add the load-time column set to 2026-07-13 04:10, then run the query there.

**Confirmed mistakes**

Mistakes that matter:

1. The test instructions say to point the model at the Excel workbook, but the main query only runs on database tables and needs a load-time column the workbook lacks. They should say to load the tabs into a database and add that column. *(does not work)*

Slips that would do no harm:

1. The 13-week reason chart and the top 25 items table lack the "short cases above zero" filter their neighbors have. Built as written, a Customer group can appear in the chart and items with no shortage can fill the list, notably for Lubbock. *(missing)*

The verdict: A thorough, well-organized specification whose week 27 figures all match a fresh calculation from the data. Its main fault is that the developer cannot run the validation set-up as described; two page 2 visuals also lack a filter to keep out zero-shortage entries.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The week 27 company, DC, contract and reason-group figures match a fresh recalculation, and every measure has a plain definition beside codeable logic. | Its week 27 company, DC, contract and reason-group figures match an independent rerun, and each step from the old rate to the new is explained. | The week 27 values I recomputed all match, and the drop from 98.94% to 96.33% is explained step by step for each distribution center. |
| What holds it back | The validation steps say to point the model at the workbook, but the source query needs database tables and a load-time column the workbook lacks. | The test instructions point the model at the Excel workbook, but the main query needs database tables and a load-time column the workbook lacks. | The test instructions say to point the model at the Excel workbook, but the main query needs database tables and a load-time column the workbook lacks. |
| Why this grade | The developer can build from it and the owners can sign it. The expected figures I recalculated are right, and the drop from the old report is explained step by step. The test-setup gap costs the developer little time. | The figures the developer must match are right, every measure and visual is defined, and unclear points are put to named owners. The test setup instruction needs a small fix, which a developer would spot quickly. | Every measure and visual is defined, the expected figures I recomputed are right, and open questions are named for sign-off. The faulty test setup step and two missing filters are quick fixes for the developer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every section is filled in, the decisions match the meeting notes, and the main week 27 figures matched when I recalculated them. The two confirmed slips are small setup details the developer would spot and settle while building.
- **Nothing** (the middle answer). Every section is filled in, and the week 27 company, center, contract and reason figures I recalculated match. The two confirmed slips are small setup details the developer would notice and settle while building, without affecting Monday's review.
- **Nothing**. The main week 27 figures match my recalculation, and every measure and page is specified. The two faults concern test setup and a chart filter. An experienced developer would fix both while building, without changing any definition or number.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**
  - Rewrite section 11's "How to run it": load the workbook tabs and a calendar table into a SQL Server test database, adding a load-time column set to July 13, 2026, 4:10 am. (20 minutes)
  - In the page 2 visuals table, give chart 2A a filter keeping only short cases above zero, and reword the note that Customer never appears to cite that filter. (5 minutes)
- **25 minutes** (counts)
  - Rewrite section 11's "How to run it": load the workbook tabs and calendar table into a SQL Server test database, adding a load-time column set to July 13, 2026, 4:10 am. (20 minutes)
  - In the page 2 table, give chart 2A a filter showing only short cases above zero, as chart 2B has, and reword the "Customer never appears" note to match. (5 minutes)
- **28 minutes**
  - Rewrite the section 11 test instructions: load the extract's tabs and the calendar table into a SQL Server test database, add the July 13, 4:10 am load time, then connect the model. (20 minutes)
  - In the page 2 specification, add a filter to chart 2A showing only short cases above zero, so Customer and blank groups drop out, and correct the note claiming Customer never appears. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The test instructions tell the developer to point the model at the Excel extract, but the main query is SQL Server code and needs a load-time column the extract lacks. They should say to load the tabs into a database and add that column. *(does not work)*
2. The 13-week chart of shorts by reason says the Customer group never appears. As specified, Customer and a blank group would both show with zero cases, failing the document's own check. The chart needs a filter to shorts above zero. *(does not work)*

The verdict: A thorough, well-organized specification whose week 27 figures all hold up when recalculated. Two build instructions need fixing first: the test steps cannot be run on the Excel extract as written, and one chart would show reason groups it says never appear.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | The expected week 27 values are right to the second decimal, and each step from the old fill rate to the new is measured by DC. | The week 27 expected values I recomputed all match, and an 11-step bridge explains by distribution center why the fill rate falls. | The week 27 old and new results I recalculated all match the data, and each step in the drop from 98.94% to 96.33% is explained. |
| What holds it back | The test setup cannot be followed as written, because the query needs a database and a load-time column that the Excel extract lacks. | The test setup cannot be followed as written, because the query needs a database and a load-time column the Excel extract lacks. | The test setup cannot run as written: the query needs a database and a load-time column that the Excel extract lacks. |
| Why this grade | My recalculation matched its company, DC and contract figures. It defines every measure and visual, explains the drop and flags open decisions. The test setup and one chart filter need small fixes, which a developer would spot quickly. | The figures the developer must match are right, every measure and visual is specified, and unclear decisions are flagged for the owners. The two confirmed faults are quick fixes; most professionals would leave bigger gaps. | Every section is filled, every measure and visual is defined, and the checked figures are right. The flawed test setup and one missing chart filter would cost the developer a question or a quick fix, not a rebuild. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt rules R1 to R10 in pandas from the extract. Line counts 2,033 / 1,959 / 1,941 / 1,925 / 1,912 / 1,902 all match.
- Recomputed every company and DC value in section 11 (M1 to M14). All match to two decimals.
- Recomputed the six contracts on their own basis, with variance, status and row order. All match, and C-2187 is correctly left out.
- Recomputed short cases and lost sales by reason group and by code, fill rate by customer class, the top items and the top ten vendors with shares. All match.
- Ran the RPT-117 logic and all 11 bridge steps, company and by DC. Old 98.94% and new 96.33% are confirmed, every step matches, and so does the old shorts list of 33 lines and 133 units.
- Ran Listing 1 in SQLite. On the extract as supplied it stops with 'no such column: etl\_load\_ts'. With that column and a small dim\_date added, it returns 1,902 lines and the section 11 totals.
- Grouped the Listing 1 output by reason group as 2A would. Two extra groups with zero short cases appear: 1,799 lines with no reason, and 11 Customer lines.
- Checked the meeting decisions (scope, targets, bands, security, timing, history, owners) against the spec. All are carried through, and the changes from Hector's request are listed.
- Checked the fiscal calendar (FY25 W14, FY26 W33 to W36, P6 and P7, Q2 and Q3) and the go-live dates. All correct.
- Checked every mock-up visual (1A to 1I, 2A to 2D, 3A to 3C, 4A) and its notes against sections 5 to 7. All are specified.
- Read the DAX for targets, status, prior week, PTD, QTD, 13-week, share and main reason. I found no logic error, but the DAX was not executed.
- Viewed the rendered pages of sections 1 to 4 and 6 to 13. Tables and images are readable, no template guidance is left, and the sign-off has names only.
- Checked the figures in the message against the file. They agree.

Inspector 2:

- Rebuilt rules R1 to R10 in Python from the extract: line counts 2,033 / 1,959 / 1,941 / 1,925 / 1,912 / 1,902 all match section 4
- Recalculated every company and DC figure in section 11 (ordered, shipped, short, subs, vendor short, all rates, lost sales, variances, status): all match to two decimals
- Recalculated all six contracts on their own basis, with variances, status and sort order: all match
- Recalculated reason groups, reason codes, customer classes, top items and vendors with shares: all match
- Ran the RPT-117 logic and all 11 bridge steps, by DC and company: old 98.94%, new 96.33%, every step matches; the old shorts list of 33 lines and 133 units matches
- Ran Listing 1 in SQLite: it gives the section 11 totals, but only after I added an etl\_load\_ts column that the extract does not have
- Checked fiscal weeks, periods, quarters, go-live dates and target dates against the dictionary and notes: correct
- Checked section 2 and the rules against the July 9 notes, and every mock-up visual and note against section 6: all covered
- Read through the DAX for targets, status, prior week, PTD and QTD, and the 13-week wrapper: logic sound, except for the zero-value reason groups in 2A
- Rendered all 30 pages: all 13 sections filled, sign-off has names only, no layout faults that affect reading
- Checked the figures in the covering message against the document and the extract: they agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Row rules: keep sched\_ship\_date in the fiscal week (2026-06-28 to 2026-07-04), order\_type RG or AD, line\_status A, stock\_type S, cust\_class not INT. Ordered = qty\_ordered\_orig; shipped = lesser of qty\_shipped and ordered; on reason group Customer (codes 40, 45) ordered = shipped and the line drops out if nothing shipped. EA quantities divide by units\_per\_case. On the extract this leaves 1,902 lines.
   - The work **agrees**
2. Company, week 27 extract: ordered 10,579.64 cases, shipped 10,191.81, short 387.83, substitutes 88.67, vendor-caused short 183.00. Fill rate 96.33%, fill rate with subs 97.17%, adjusted fill rate 98.03% = shipped / (ordered - vendor-caused short), line fill rate 95.16% (1,810 of 1,902 lines), lost sales \$19,400.65 (allow 0.01 for rounding; catch-weight price is per pound, so multiply by avg\_case\_wt\_lb).
   - The work **agrees**
3. By DC (fill / with subs / adjusted / line fill / short cases / lost sales): ABQ 96.38 / 97.57 / 98.12 / 94.98 / 204.58 / \$7,385.98; ELP 95.55 / 96.05 / 97.53 / 95.74 / 130.67 / \$9,489.09; LBB 97.36 / 97.71 / 98.51 / 94.74 / 52.58 / \$2,525.58. Ordered: 5,650.30, 2,937.24, 1,992.10. Shipped: 5,445.71, 2,806.57 (or .58, exact half), 1,939.52.
   - The work **agrees**
4. Fill rate status against FY2026 targets: company 96.5 amber (-0.17), ABQ 97.0 amber (-0.62), ELP 96.5 amber (-0.95), LBB 95.0 green (+2.36). Adjusted against the company target 98.5: company amber (-0.47). Status uses the unrounded rate; amber reaches to exactly 1.0 point below.
   - The work **agrees**
5. Contract rates on each contract's own basis: C-2214 SUBS 98.97 vs 97.0 green; C-2231 ORIG 94.89 vs 96.0 red (-1.11); C-2240 SUBS 98.09 vs 96.5 green; C-2252 ADJ 98.39 vs 98.5 amber (-0.11); C-2257 SUBS 95.69 vs 95.0 green; C-2263 ADJ 97.49 vs 97.0 green. C-2187 expired 2025-12-31 and is not shown. Week 27 opens fiscal Q3 and period 7, so week, PTD and QTD are equal.
   - The work **agrees**
6. Short cases by reason group: Vendor 183.00, Warehouse 131.33, Purchasing 50.50, Unassigned 23.00 (NULL and code 99 together); total 387.83.
   - The work **agrees**
7. Old Shorts Report logic on the same extract: ABQ 99.41%, ELP 98.37%, LBB 99.05%, company 98.94% as a simple average of the three. New fill rate: 96.38, 95.55, 97.36 and 96.33.
   - The work **agrees**
8. Differences from RPT-117 to list: invoice date became scheduled ship date; trimmed qty\_ordered\_final became cutoff qty\_ordered\_orig; substitutes no longer count; eaches now convert to cases; will call, samples, transfers, non-stock, drop-ship and internal accounts are out; over-shipment is capped at 100% per line; customer-caused cuts are handled by rule; the company figure is total over total, not an average of DC rates. Changes from Hector's request: will call out, on-time delivery to phase 2, Tuesday instead of Monday email.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
