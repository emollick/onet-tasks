# Write the data warehouse naming and design standard

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16127 of [Data Warehousing Specialists](../../../jobs/15-computing-and-math/15-1243.01-data-warehousing-specialists/README.md)

> **O\*NET task:** Develop or maintain standards, such as organization, structure, or nomenclature, for the design of data warehouse elements, such as data architectures, models, tools, and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-1243.01-data-warehousing-specialists/16127-everyday-issue-the-next-warehouse-naming-standard/README.md).

| What was asked | Write version 2.0 of a shared arts data warehouse's naming and design standard, with a workbook of abbreviations, data types and new names for every table and column. |
|:---|:---|
| Employer (invented) | Brush Park Arts Services Cooperative, Detroit, MI |
| To hand over | Word standard and companion Excel workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 36) |
| Left for a person after the AI | **15 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 15 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Jordan, Director of Information Services, Rouge River Museum of Industry  
> **To:** Darnell Morris, Brush Park Arts Services Cooperative <dmorris@brushparkarts.coop>  
> **Date:** Monday, March 9, 2026  
> **Subject:** Data Warehouse Standard, version 2.0
>
> Dear Mr. Morris,
>
> I write as chair of the Members' Data Standards Working Group. At our meeting on February 24 the group settled the main points of a new standard for the shared warehouse and left the remaining details to the Cooperative. I should be grateful if you would now prepare version 2.0, complete and ready for adoption, so that I may circulate it on Friday, March 20, ahead of our meeting on March 26.
>
> We ask for two files:
>
> 1. **The standard, as a Word document.** It should cover everything listed in item 7 of the minutes and settle the points the group left to you. The readers will be the analysts at member organizations and the Northline Reporting team, who will build from it beginning in May.
>
> 2. **A companion Excel workbook**, with one sheet each for the approved abbreviations, the class words with their PostgreSQL data types, and the new names. The last should list every table, view and column that is to be migrated, with its present name, its new name and, for each column, the new data type. Where the values themselves must change in the move, please say so beside the column.
>
> I enclose the minutes with the agreed business terms, the present conventions (version 1.1), and the inventory you exported on March 2.
>
> The group will vote on the documents as they stand, so please word the points left to you as settled rules rather than as options.
>
> Yours sincerely,
>
> Agnieszka Jordan  
> Director of Information Services  
> Rouge River Museum of Industry, Detroit
>
> **Enclosures:**  
> Working_Group_Minutes_2026-02-24.pdf  
> BPASC_DW_Naming_Conventions_v1.1.docx  
> BPASC_DW_object_inventory_2026-03-02.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BPASC\_DW\_Naming\_Conventions\_v1.1.docx](inputs/BPASC_DW_Naming_Conventions_v1.1.docx) · Word document, 38 KB
- [BPASC\_DW\_object\_inventory\_2026-03-02.xlsx](inputs/BPASC_DW_object_inventory_2026-03-02.xlsx) · Excel workbook, 26 KB
- [Working\_Group\_Minutes\_2026-02-24.pdf](inputs/Working_Group_Minutes_2026-02-24.pdf) · PDF, 77 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BPASC\_DW\_Standard\_v2.0.docx](output/BPASC_DW_Standard_v2.0.docx) · Word document, 60 KB
- [BPASC\_DW\_Standard\_v2.0\_Workbook.xlsx](output/BPASC_DW_Standard_v2.0_Workbook.xlsx) · Excel workbook, 29 KB

BPASC\_DW\_Standard\_v2.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BPASC_DW_Standard_v2.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BPASC_DW_Standard_v2.0.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Dear Ms. Jordan,
>
> Version 2.0 of the standard and its companion workbook are ready to circulate on March 20. The points the group left to the Cooperative are written as settled rules. A rule that carries out a decision from your minutes shows its number (D1 to D17), and a rule without one is the Cooperative's.
>
> The standard follows the order of item 7 and draws its right and wrong examples from our own tables. Annex A gives Mr. Papadakis's team 12 checks to run before handing a table over, and Annex B is a worked example. The workbook covers all 23 tables, the one view and their 290 columns. In 132 of those columns the values themselves change in the move, and each says how.
>
> I created the new tables, without live data, on a test PostgreSQL 16 database. The names, data types and checks all worked.
>
> **Choices the members may wish to look at before the vote**
> - **Abbreviations:** the list has only two entries, org and gl. With every other word spelled out, all the names fit in 30 characters.
> - **Identifiers:** promotion codes, ticket type codes and membership level codes now end in `_id`, because each picks out one record in a source system.
> - **Gift memberships:** these become `bought_as_present_flag`, because the group kept "gift" for money or property given.
> - **Household shares:** these stay as shares that add to 1 and are not turned into percentages.
> - **Old-name views:** these show the new values, so reports that test for key 0 or for Y/N must be changed before the move. Two fractions are converted back, so that old reports are not wrong by a factor of 100.
> - **Figures I set myself:** the work area is cleared on Sundays at 10:00 p.m. A summary stays a view unless it takes more than 30 seconds to open.
>
> **Points the inventory does not settle**
>
> These do not hold up adoption, but the Cooperative must settle them before the June move:
> - It does not say whether the "day sent" for emails follows UTC or Detroit time. The workbook requires the Detroit day.
> - It does not explain the sales channel code GR.
> - It does not show whether any stored money values carry fractions of a cent. Any that do will be rounded and listed.
>
> The files are in output/:
> - BPASC_DW_Standard_v2.0.docx
> - BPASC_DW_Standard_v2.0_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The standard covers every requested topic with firm rules, and the workbook renames every item to be moved. The advice to report owners is incomplete, but the workbook states those value changes beside each column.
- **15 minutes** (counts). The standard and workbook are complete, consistent and ready to build from. But one binding rule gives report owners too short a list of changes, so some old reports would come up empty without any warning.
  - Widen rule 17.5 so report owners also change tests for blank end dates, for numbers that become text, and for email times that now show Detroit time. (15 minutes)
- **20 minutes**. Both files are complete, consistent and match the minutes and inventory. But one binding rule tells report owners too little to change, so some old reports would come up empty without warning after the move.
  - Extend rule 17.5 so report owners also change tests for blank end dates, numeric tests on identifiers that become text, and email times now shown in Detroit time. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Report owners are told to change only tests on certain keys and yes/no flags. Blank end dates also become 9999-12-31, so old reports looking for current households or membership levels by a blank date will silently find nothing. *(missing)*
2. The same instructions do not warn that customer, event, venue and order numbers become text, which makes old numeric tests fail, or that email send and open times will show in Detroit time instead of UTC. *(missing)*

Slips that would do no harm:

1. The model script is said to follow the standard, but its note on the organization code says only 'Three-letter code of the member.' The standard's own rule 16.4 requires the meaning of every code to be given. *(reasoning or advice)*

The verdict: A complete, firm standard with an accurate workbook covering all 290 columns and checking queries that run. Its one serious gap is the advice on old reports: it misses changes, notably blank end dates, that would make some silently return nothing.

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
| What it does best | All 290 columns are mapped with consistent names, types and value changes, and the firm rules come with ready-to-run checks. | It turns every decision in the minutes into firm, checkable rules and maps all 290 columns with new types and exact value changes. | It turns every committee decision into firm, numbered, checkable rules and maps all 290 columns, with careful notes wherever stored values must change. |
| What holds it back | Rule 17.5 tells report owners to change too little, so old reports testing blank end dates or numeric identifiers could break or return nothing. | Its advice to owners of old reports omits blank end dates, numbers turned into text and shifted email times, so some reports could fail or mislead. | Its instructions to report owners omit blank end dates, identifiers turned to text and shifted email times, so some old reports could fail or silently return nothing. |
| Why this grade | It covers every requested topic, settles the open points as firm rules and maps every column correctly. The warning to owners of old reports is incomplete, but one added sentence fixes it. Few professionals would be this thorough. | Both files are complete, settled and ready to vote on, with ready-made checks few professionals would supply. The gap in the old-report instructions matters, but the workbook shows those changes and one added sentence fixes it. | Both files are complete and ready to vote on, with traps in the old data caught and ready-made checks for builders. The incomplete warning to report owners matters, but one added rule fixes it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the workbook with the inventory: 23 tables, 1 view and 290 columns. All present names and data types match, and 132 columns have a change, as the sheet says.
- Checked every new column name for length (30 or fewer), form, class word, data type, duplicates and one type per name across tables: no failures.
- Checked the Annex A business terms against the minutes and the 34 short forms against version 1.1: complete and correct.
- Checked the rule cross-references and the rule 17.8 list of added load columns against the inventory: all correct.
- Ran the Annex B scripts and Annex A checks 1 to 6 on PostgreSQL 16. All ran without error. The mart example passes all six, and the checks flag incomplete test tables.
- Compared the minutes' decisions D1 to D17 and the item 7 coverage list with the standard: every listed topic has a section.
- Built an old-name view as rules 17.3 and 17.4 describe and ran old-style queries on it. The null-end-date test returned no rows, and the integer test on an order number failed with an error.
- Rendered the document (21 pages; contents page numbers agree) and looked over the workbook pages: nothing overlapping or unreadable seen.

Inspector 2:

- Workbook 'New names' against the March 2 inventory: all 23 tables, 1 view and 290 columns are present, in order, with the correct present types. The two 'Do not migrate' objects are left out, as they should be.
- The stated counts hold: 132 columns change value, 15 class words, 34 old short forms with 33 withdrawn.
- Names: none is over 30 characters (the longest is fiscal\_year\_start\_month\_number at 30). Every column ends in a listed class word with one type each. No duplicates within a table, and no name has two types.
- Value conversions: keys 0 and -1 to -1 and -2, fractions to percentages, UTC against Detroit times, midnight datetimes to dates, flags and money all match the inventory descriptions.
- Built all migrated tables in PostgreSQL 16 from the workbook names and types. Annex A checks 1 to 3 returned no rows in core and in all three marts used.
- Ran the Annex B script in PostgreSQL 16. It builds without error, and the summary table passes checks 1 to 6. The fact table passes the same checks when they are pointed at core.
- Decisions D1 to D17, the Annex A business terms and the item 7 coverage list were compared with the standard. All are covered, and the rule cross-references I traced are correct.
- The rule 17.8 list of added load columns agrees with the inventory and with the workbook notes.
- Contents page numbers and page layout were checked in a render. They are correct and readable.
- Built sample old-name views as rules 17.3 and 17.4 describe and ran unchanged-style queries. The test EXP\_DT is null returned 0 rows, CustomerID = 1234 raised an error, and sent\_at showed Detroit time instead of UTC.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The new-names sheet covers 24 objects (21 from dbo to the core layer, 3 from rpt to the mart layer) and 290 columns. FactTicketSales\_BAK\_20220614 and tmp\_gala\_2023\_list are marked Do not migrate and are left out (26 objects and 315 columns in the full inventory).
   - The work **agrees**
2. Every new table and column name is lower snake\_case, singular, 30 characters or fewer, unique within its table, and needs no quotation marks; every column ends in a listed class word whose data type matches. Abbreviations hold to D6: words of nine or more letters only, one form per word, org included, short form used everywhere. Constraint and index patterns must stay within PostgreSQL's 63-byte limit; fk\_&lt;table>\_&lt;column> can reach 64 with two 30-character names, so the pattern or a shortening rule must allow for that.
   - The work **agrees**
3. Annex A terms carry through (constituent, membership etc. may be in their approved short forms): DimCustomer to dim\_constituent, FCT\_CONTRIBUTION to fact\_gift, DIM\_SOLICITOR to dim\_gift\_officer, dim\_email\_campaigns to dim\_mailing (its campaign\_key becomes mailing\_key, not campaign\_key), fact\_attendance\_scans to fact\_admission, DimPriceType.TktTypeCd to price\_type\_code, DimPerformance.ShowTitle to production\_name. In DimCustomer, CustomerID and DonorID both become constituent identifiers and need the source system in front to stay distinct.
   - The work **differs, and the work is right**: Only TktTypeCd differs: price\_type\_id. Ticketing issues it, so D7's 'whatever the source calls them' supports \_id.
4. The same thing has one name throughout: the load time (LoadDate, LOAD\_DTTM, dw\_loaded\_at, RefreshDt, RUN\_DTTM; 22 columns), the load run (BatchID, BATCH\_NO; 12 columns), and the history columns of DimCustomer (RowStartDate, RowEndDate, IsCurrent) and DIM\_MBR\_LVL (EFF\_DT, EXP\_DT, CURR\_IND). EXP\_DT in FCT\_MBR\_TRANS is the membership expiration date, so it takes a different name from the end-of-version column. One open-end convention is fixed, since today it is 9999-12-31 in one table and null in the other.
   - The work **agrees**
5. Key and identifier endings follow D7 and D8: all Key and \_SK columns end in \_key with the role in front where needed (RecipCustKey, SOFT\_CR\_CUST\_SK, PRIOR\_MBR\_LVL\_SK, DUE\_DT\_SK, PD\_DT\_SK, SaleDateKey); source numbers such as OrderNo, FacilityNo, EventID, FUND\_NO, CONTRIB\_NO, PLDG\_NO and MBR\_NO end in \_id.
   - The work **agrees**
6. Values that change in the move: promo discount\_rate (float) and RNW\_PCT are fractions and are multiplied by 100, while DiscPct already holds 15.00 for 15 percent; 10 Y/N columns become boolean (and 11 bit columns, true for 1); key 0 is recoded to -1 (unknown) or -2 (not applicable), for example PromoKey 0 and general-entry performance\_key 0 to -2, and 'none' values held as -1 today (SOFT\_CR\_CUST\_SK, SOLIC\_SK, PD\_DT\_SK, PRIOR\_MBR\_LVL\_SK) to -2.
   - The work **agrees**
7. Type by content, not by old name: 5 datetime columns hold days only and become date (DimOrganization.JoinDt, DimDate.FullDate, DimCustomer.FirstPurchDt, DimCustomer.RowStartDate, DimCustomer.RowEndDate); PerfDate, OnSaleDt, SaleDt and LoadDate are moments and become timestamptz, reading Detroit local values as America/Detroit and sent\_at and first\_open\_at as UTC. The eight money columns become numeric with two decimals.
   - The work **agrees**
8. The standard covers all sixteen topics in item 7 of the minutes and carries D1 to D17 unchanged. It settles the points left open: schema names, summary-table prefix, class words and types, abbreviations, history columns and load columns. It has right and wrong examples from the present tables and rules firm enough to check a table against, with key dates 26 March, 27-28 June and 31 December 2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
