# Model the ash tree program data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 21652

> **O\*NET task:** Develop data model describing data elements and their use, following procedures and using pen, template or computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a logical data model and full data dictionary that move a small firm's ash tree treatment and removal spreadsheet into its existing tree inventory database. |
|:---|:---|
| Employer (invented) | Boulevard Tree Data LLC, Minneapolis, MN |
| To hand over | One-page data model diagram (PDF) and data dictionary workbook (Excel) |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 28) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **BTD-418: Data model for the ash program**
>
> Type: Database  
> Opened: Mon May 11, 2026  
> Requested by: Kimberly Cooper  
> Assigned to: Igor Boyd  
> Needed by: Fri May 15, 2026  
> Priority: Normal
>
> Hi Igor,
>
> The ash spreadsheet has outgrown itself and we'd like the whole emerald ash borer program living in the database next to the tree inventory. Could you work up the data model for it? Assessments, decisions, injections, removals, stumps, who pays, the lot.
>
> Usual two files, following your procedure:
>
> - `ash_program_model_v0.1.pdf`: the logical model diagram, one page
> - `ash_program_data_dictionary_v0.1.xlsx`: our template, every tab filled in
>
> Jin will build the tables from these the week after, so he can have it all in place before injections start in July. Gerald, Rachel and I will read the dictionary for the definitions, so plain English please.
>
> You missed a good sit-down on Wednesday. I typed up how everything works, and nobody has open questions left. Where the spreadsheet and my notes differ, go with the notes. For rows at load, count from the spreadsheet as it stands. I've stopped touching it until we switch over.
>
> Attached:
>
> - `Ash_Program_Notes_2026-05-06.docx`: the notes
> - `Ash_Tracking_2023-2026.xlsx`: the spreadsheet
> - `Treatment_Record_T-25-0032.pdf`: a filled-in injection form
> - `Harmon_Lake_2025_Season_Summary.pdf`: the report Rachel builds by hand each January. We want to be able to pull all of it from the database.
> - `Data_Modeling_Procedure_v3.1.docx` and `Data_Dictionary_Template.xlsx`
> - `core_data_dictionary_v4.2.xlsx` and `core_model_v4.2.pdf`: what's already in core
>
> Just attach the two files here when they're ready. No rush before Friday.
>
> Thanks!  
> Kimberly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Ash\_Program\_Notes\_2026-05-06.docx](inputs/Ash_Program_Notes_2026-05-06.docx) · Word document, 40 KB
- [Ash\_Tracking\_2023-2026.xlsx](inputs/Ash_Tracking_2023-2026.xlsx) · Excel workbook, 80 KB
- [Data\_Dictionary\_Template.xlsx](inputs/Data_Dictionary_Template.xlsx) · Excel workbook, 17 KB
- [Data\_Modeling\_Procedure\_v3.1.docx](inputs/Data_Modeling_Procedure_v3.1.docx) · Word document, 39 KB
- [Harmon\_Lake\_2025\_Season\_Summary.pdf](inputs/Harmon_Lake_2025_Season_Summary.pdf) · PDF, 3 KB
- [Treatment\_Record\_T-25-0032.pdf](inputs/Treatment_Record_T-25-0032.pdf) · PDF, 3 KB
- [core\_data\_dictionary\_v4.2.xlsx](inputs/core_data_dictionary_v4.2.xlsx) · Excel workbook, 17 KB
- [core\_model\_v4.2.pdf](inputs/core_model_v4.2.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ash\_program\_data\_dictionary\_v0.1.xlsx](output/ash_program_data_dictionary_v0.1.xlsx) · Excel workbook, 51 KB
- [ash\_program\_model\_v0.1.pdf](output/ash_program_model_v0.1.pdf) · PDF, 68 KB

ash\_program\_model\_v0.1.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ash_program_model_v0.1.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Hi Kimberly,
>
> The ash program model and data dictionary are ready, both v0.1. There are 18 new entities next to core, and no core table has to change.
>
> To check the model, I built it in a scratch database and loaded your spreadsheet. The row counts match the dictionary, and every figure in Rachel's Harmon Lake 2025 summary came out the same, including the class and zone tables.
>
> **I need two dates from you before Jin loads the data.** Stump work orders WO-25-02 and WO-26-04 have no date in the spreadsheet, and the date decides which price applies. The stump prices you entered fit if WO-25-02 is dated September 30, 2025 or earlier and WO-26-04 is dated October 1, 2025 or later. Jin can build the tables without them.
>
> **Please check these choices:**
> - **Dose rounding:** When a dose lands exactly on a half, your spreadsheet rounds to the even number, so 60.5 mL becomes 60. I kept that so the database matches the treatment rows on file. Ordinary rounding up would put 11 of the 200 treatments off by 1 mL. Gerald or Christian should confirm it.
> - **Agreed prices:** Four removals cost more than the contract rate, so they load as agreed prices: HL-1641, HL-1426, HL-1358 and HL-0676. The note on HL-1641 says only "backyard side, crane", so please confirm that price was agreed.
> - **EAB signs:** I added a yes/no for whether signs were recorded on a visit. Without it, the 303 older assessments would look as if no signs were seen.
> - **Keeping treatment records:** We keep these 7 years, but core keeps trees and sites only while the city is under contract. If a city leaves, its treated trees and their sites have to stay until the 7 years are up.
>
> **My assumptions**, also listed on the Cover tab:
> - Product lots and license numbers are kept for good.
> - You maintain the DBH classes, and you wipe sponsor details when they are due.
> - The stewards for the new entities are only proposals.
>
> Both files are dated May 15 and list Igor as modeler. Version 1.0 follows your sign-off.
>
> Files are in output/:
> - ash_program_model_v0.1.pdf
> - ash_program_data_dictionary_v0.1.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The tables can be built from it now. It covers the whole program and matches the spreadsheet and notes. The loose date range for one work order changes nothing, because its own rules reject a date after the work.
- **Nothing** (counts). The design covers the whole program, follows the house procedure and reproduces the sample report. The loose date range for one undated work order changes nothing: the missing date is flagged, and the design's own rules would reject a wrong one.
- **Nothing**. Tables can be built from it now, and row counts match the spreadsheet. The loose date range for one work order is harmless: the missing date is flagged, and the model's own rules reject a date after the work.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. For work order WO-25-02, which has no date, the source map says any date up to September 30, 2025 gives the right prices. Its stumps were ground from May 19, 2025, so the date must fall between September 1, 2024 and May 19, 2025. *(fact or figure)*

The verdict: A complete, careful data model: the diagram and dictionary agree, the row counts match the spreadsheet, and the season summary figures checked can be reproduced. The one slip is too loose a date range for one undated work order, which needs a real date before loading.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every spreadsheet column and form box is mapped with exact load counts and rules, and the season report is shown to reproduce from the model. | Every spreadsheet column and form box is traced to its new home, with exact row counts and the odd cases settled so Jin can build directly. | Every spreadsheet column and form box is traced to a sound table design, with row counts and the season summary figures reconciled. |
| What holds it back | Two work orders lack a required date; this is noted deep in the file, with too loose a date range given for one. | Two work orders lack dates the model requires; this sits in the source map rather than being put to Kimberly, and one suggested date range is too loose. | Two work orders lack required dates; this is noted in the source map, but one suggested date range is too loose. |
| Why this grade | The developer could build and load from these two files as they stand. They follow the house procedure closely, catch oddities in the old data that most would miss, and contain only one harmless slip. | Both files are complete, follow the house procedure and agree with each other. The row counts I checked match the spreadsheet, and subtle traps such as rounding, returned trees and changing sponsors are handled. Only a trivial date slip was found. | The builder could create the tables straight from these files. The design follows the meeting notes and house procedure, catches traps such as odd rounding and misspelt names, and has only one harmless slip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The design covers everything in the notes, its counts match the spreadsheet, and the tables can be built from it. The two loose wordings mislead nobody, because the real order date comes from Kimberly's records.
- **Nothing** (the middle answer). The tables can be built from these files as they stand. Counts, prices and report figures hold up. The two confirmed slips are loose wording: Kimberly will supply the actual order date, and the diagram shows removal lines as optional.
- **Nothing**. The diagram and dictionary cover the whole program, and the row counts I checked match the spreadsheet. The two wording slips would not change what gets built, and the missing order dates are openly requested before loading.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. In the message and the source map's stump price note, change the WO-25-02 date range to September 1, 2024 through May 19, 2025, after checking the spreadsheet's stump and price dates.
- **10 minutes** (counts). Reword the date condition for WO-25-02 in the message and in the Source Map note on stump prices: dated September 1, 2024 to May 19, 2025.
- **10 minutes**. In the message and the Source Map's stump-price note (cell G74), change the WO-25-02 date condition to September 1, 2024 through May 19, 2025, after checking the spreadsheet's stump and price dates.

### Confirmed mistakes

Mistakes that matter:

1. The message and source map say stump order WO-25-02 fits if dated September 30, 2025 or earlier. Its first stump was ground May 19, 2025 and its prices began September 1, 2024, so the date must fall between those two. *(fact or figure)*

Slips that would do no harm:

1. The Relationships tab says every tree 'has one' removal line that was not returned. It should say 'at most one', because most ash trees are still standing and have no removal line. *(wording)*

The verdict: A thorough, buildable design: the row counts match the spreadsheet and the Harmon Lake 2025 summary figures checked can be reproduced. The main fault is that the date range offered for one undated stump order is too wide and would allow a date after the work began.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every spreadsheet column and form box is mapped to a sound model, with row counts and the season report proven by a test load. | Every spreadsheet column and form box is traced to a home, with row counts and Rachel's report figures reported as tested by a trial load. | Every spreadsheet column and form box is mapped to a sound, normalized model, with loading rules and row counts Jin can build from directly. |
| What holds it back | The advice on dating stump order WO-25-02 gives only a latest date, leaving out the earliest date the records allow. | The guidance on dating stump order WO-25-02 gives only a latest date, omitting that it must fall between September 2024 and May 2025. | The advice on dating stump order WO-25-02 gives only a latest date, omitting that it must also fall after prices began and before work started. |
| Why this grade | Both files are complete, follow the house procedure and can be built from directly. It caught rounding, missing dates and record-keeping conflicts most people would miss. The incomplete date advice is minor, since Kimberly must supply the real date anyway. | Jin could build from it as it stands. It follows the house procedure closely and catches traps like rounding, missing dates and unexplained prices. Its one real error concerns a date Kimberly must supply anyway. | The design covers the whole program, follows the house procedure and catches traps such as rounding, missing dates and agreed prices. The one real slip concerns a date Kimberly must supply anyway, so little harm follows. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The cost rule picks the rate where work\_order\_date is 'between price\_start\_date and price\_end\_date', and the class rule picks the class where dbh\_in is 'from minimum\_dbh\_in to maximum\_dbh\_in'. Neither says what to do when the upper end is empty. The rules should say that an empty end means no upper limit.
  - Dropped: The dictionary defines an empty price\_end\_date as still current and an empty maximum\_dbh\_in as no upper limit. Read together, the rules are complete.
- Shows ORDER only reading returned\_ind and CLOSE creating it. ORDER creates the line, so ORDER should have the C and CLOSE should update it.
  - Dropped: The notes list 'returned and why' as entered at CLOSE. The false value at ORDER is a stated default, so the marking is defensible.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted every new entity's rows at load from the spreadsheet (7 plans, 543 assessments, 208 signs, 279 decisions, 200 treatments, 208 treatment lots, 10 sponsors, 11 sponsorships, 13 work orders, 162 lines, 50 rates, and so on): all match the Entities tab.
- Rebuilt the main Harmon Lake 2025 summary figures from the sheet using the dictionary's rules (114/18/96, 88/8/0, 109, 14.7%, 47, 881.4, 48, 1, 3,109 mL, 13 stumps waiting): all match.
- Recalculated all 200 doses: half-to-even matches every row and ordinary rounding is off on 11, as the message says.
- Checked lot totals, lot dates, products, licenses and return visits: no conflicts. The remaining\_ml example of 0 for A10-25492 is right.
- Re-derived last treatment and next due for all 240 trees: no differences.
- Priced every removal and stump line from the Rates tab: only the four removals named in the message differ, and the stump prices fit the stated rate periods.
- Checked the grant examples for ASH-24-017: 12 trees and \$9,360 are right.
- Checked sponsor start dates and the Kowalczyk/Osterhaus handover against the treatments and the notes: right.
- Checked names, endings, data types and key rules against procedure v3.1: the only departure is treated\_dbh\_in, which is explained in the dictionary.
- Checked that every foreign key has a Relationships row and that all 37 relationships are drawn with matching cardinality: they agree.
- Compared the diagram's entities, elements and key marks with the dictionary, and viewed it enlarged: it matches and is readable.
- Checked that every sheet column and form box is on the Source Map, and that every new stored element is created and read by some use: complete.
- Tested the line\_cost\_amt and dbh\_class\_nbr rules against rows with an empty end date or an empty upper limit: the rules do not cover them.
- Tested the suggested WO-25-02 date range against the dictionary's own done\_date rule: the range is too wide.

Inspector 2:

- Rows at load recounted from the spreadsheet: 543 assessments, 208 signs, 279 decisions, 200 treatments, 208 treatment lots, 13 work orders, 162 lines, 50 rates, 10 sponsors, 11 sponsorships, 43 codes. All match.
- Harmon Lake 2025 season summary rebuilt from the dictionary's rules, including the class and zone tables: every figure matches.
- Dose rule on 200 treatments: half-to-even gives 0 differences and half-up gives 11, as stated.
- Last treatment (144 trees) and next year due (138 trees): the rules reproduce every sheet value.
- Contract rate lookup on all removal and stump lines: only the four named removals differ from the rate. Stump prices fit the two stated rate periods.
- Grant ASH-24-017: 12 trees and \$9,360, matches the example.
- Lots: every use falls between received and expiry dates, the product matches, and no lot is overdrawn.
- Diagram against dictionary: 18 new entities with the same elements and order, 37 relationships on both, every FK has a relationship row. One page, 11 x 17, readable.
- Element Use: every stored non-key new element has a C and an R. All names are within 30 characters and all code sets are named.
- Source Map: every spreadsheet column and all 29 form boxes are present, and the targets exist.
- The scratch database build could not be confirmed from the files, but its stated results reproduce.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. About 17 to 19 new entities attached to core, none duplicating core: yearly plan (client + year), ash assessment (0..1 per core inspection), assessment sign (assessment + sign code), decision, treatment, treatment lot, product, product rate, product lot, applicator license, work order, work order line, contractor rate, DBH class, disposal yard, grant or funding source, sponsor, tree sponsorship. Grouping may vary slightly. Tree, site, species, zone, inspection DBH and date, staff, city foresters and contractors are reused from core.
   - The work **agrees**
2. Lists with more than a code and meaning are entities under procedure section 6: DBH class (limits), product and rate (mL per inch), disposal yard (address, agreement number), grant (number, dates, award). Decision, reason, EAB sign, 2023 rating, rate level, result, soil, wind direction, work type, payer type and line status are code sets.
   - The work **agrees**
3. Rows at load from the spreadsheet: plans 7; assessments 543 (non-empty DB 23, 24 and 25 cells); signs 208 (latest visit only); decisions 279 (240 current + 39 previous); treatments 200; treatment lots 208 (8 visits used two lots); work orders 13; work order lines 162 (83 removal + 79 stump); contractor rates 50.
   - The work **agrees**
4. Smaller entities at load: products 2, product rates 6, lots 10, DBH classes 5, yards 3, grants 2, applicator licenses 3 (Spencer has two, Mills one), sponsors 10 and sponsorships 11 (9 sponsors on 10 trees in the sheet, plus Kowalczyk from the notes).
   - The work **agrees**
5. Derived, not stored: next treatment year (last complete treatment year + interval in the city's current-year plan, or this year if never treated, standing trees marked treat only); current decision (latest by date); calculated dose (DBH x mL per inch, rounded); total mL (sum of lots); line DBH class; line cost (agreed price if any, otherwise the rate in force on the work order date; zero if returned).
   - The work **agrees**
6. Work order line is unique on work order + tree + work type, because removal and stump are separate lines, can sit on different work orders and contractors (Nordby), and a returned tree is reissued on a later order (HL-0676, ND-1535). Four removal lines carry an agreed price above the rate: HL-1641, HL-1426, HL-1358, HL-0676.
   - The work **differs, and the work is right**: Key and agreed prices match, but the second returned tree is ND-1771, not ND-1535, per the Removals tab.
7. Repeating and history columns are broken out: DB 23 to DB 26 become assessment rows with the 2023 rating kept separately from dieback percent; Prev decision becomes a decision row with empty reason; Lot 1/mL 1/Lot 2/mL 2 become treatment lot rows; Return of becomes an optional link from treatment to treatment. Sponsor name, phone and email are Restricted and kept out of core person.
   - The work **agrees**
8. Source map covers all 28 Ash List, 29 Treatments and 19 Removals columns, the Rates, Plan, Grants, Product, Lots and yard columns, and 29 form boxes; photo box and signature are dropped with the reason. The stored elements reproduce the Harmon Lake 2025 summary: 96 standing on December 31, 47 trees treated, 881.4 inches, 3,109 mL, 18 removals at \$11,785, 17 stumps at \$2,055, 13 stumps waiting.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
