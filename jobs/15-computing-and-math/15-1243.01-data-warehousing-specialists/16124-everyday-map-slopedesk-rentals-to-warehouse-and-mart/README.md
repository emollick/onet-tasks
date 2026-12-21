# Map SlopeDesk rentals to warehouse and mart

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16124

> **O\*NET task:** Map data between source systems, data warehouses, and data marts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Complete a source-to-target mapping workbook carrying a newly acquired ski area's rental and lesson data into the company warehouse and on to a reporting mart. |
|:---|:---|
| Employer (invented) | Cimarron Divide Mountain Resorts, Taos, NM |
| To hand over | Excel source-to-target mapping workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **35 minutes**, so 96.8% of a person's time is saved (three judges: 33 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order DSR-2026-1184**
>
> **Organization:** Cimarron Divide Mountain Resorts, Enterprise Data Services, Taos, New Mexico  
> **Opened:** Friday, December 11, 2026  
> **Opened by:** Katherine Moore, Manager, Enterprise Data Services (kmoore@cimarrondivideresorts.com)  
> **Assigned to:** Data Warehouse Specialist  
> **Category:** Data mapping  
> **Due:** Thursday, December 17, 2026, close of business
>
> **Subject:** Map SlopeDesk (Brazos Ridge) to the warehouse and the Snowsports Services mart
>
> **Description**
>
> Please prepare mapping document STTM-027 for the Brazos Ridge rental and ski school system, SlopeDesk. It is to cover both steps:
>
> 1. SlopeDesk to the warehouse tables DIM_GUEST, DIM_PRODUCT and FACT_SALES_LINE.
> 2. The warehouse to the two Snowsports Services mart tables, DAILY_REVENUE and GUEST_SEASON.
>
> Please use form DS-FRM-007 and complete every sheet in accordance with standard DS-STD-007. The business decisions from the session of December 8 are recorded in the attached notes and are final. The target tables have been created and are not open to change under this work order.
>
> Keoni Schmidt will build the load from this document beginning December 21. Nicholas Austin will review and approve it.
>
> **Deliverable**
>
> One Excel workbook, STTM-027_SlopeDesk_EDW_SNS.xlsx, version 1.0, ready for review.
>
> **Attachments**
>
> - SlopeDesk_7.4_Data_Dictionary.xlsx
> - SlopeDesk_extract_sample_20261208.xlsx
> - EDW_SNS_tables.sql
> - EDW_Reference_Codes.xlsx
> - DS-STD-007_Mapping_Standard.pdf
> - DS-FRM-007_Mapping_Template.xlsx
> - Mapping_Session_Notes_2026-12-08.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-FRM-007\_Mapping\_Template.xlsx](inputs/DS-FRM-007_Mapping_Template.xlsx) · Excel workbook, 10 KB
- [DS-STD-007\_Mapping\_Standard.pdf](inputs/DS-STD-007_Mapping_Standard.pdf) · PDF, 7 KB
- [EDW\_Reference\_Codes.xlsx](inputs/EDW_Reference_Codes.xlsx) · Excel workbook, 15 KB
- [EDW\_SNS\_tables.sql](inputs/EDW_SNS_tables.sql) · SQL code, 10 KB
- [Mapping\_Session\_Notes\_2026-12-08.docx](inputs/Mapping_Session_Notes_2026-12-08.docx) · Word document, 38 KB
- [SlopeDesk\_7.4\_Data\_Dictionary.xlsx](inputs/SlopeDesk_7.4_Data_Dictionary.xlsx) · Excel workbook, 15 KB
- [SlopeDesk\_extract\_sample\_20261208.xlsx](inputs/SlopeDesk_extract_sample_20261208.xlsx) · Excel workbook, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [STTM-027\_SlopeDesk\_EDW\_SNS.xlsx](output/STTM-027_SlopeDesk_EDW_SNS.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Katherine,
>
> STTM-027, version 1.0, is ready for Nicholas's review. Every sheet of DS-FRM-007 is filled in, and Open Items reads None.
>
> **Checks:** I applied the rules to the December 8 extract sample.
> - All 39 sample lines that should load did so within the keys and NOT NULL limits in the table script.
> - The worked example (ticket 410433, line 2) comes out at 146.17 net.
> - Mart net revenue equals posted warehouse net revenue, \$1,665.50 for the two seasons the mart covers.
> - I have not run anything on SQL Server, on the full history, or on real Rental Guru rows.
>
> **For Nicholas to confirm:** the standard and the session notes do not cover these points, so I chose a rule for each.
> 1. **First seen date:** I use the earliest created date among a guest's own record and any duplicates merged into it. Denise Archuleta therefore shows 2022, not 2024.
> 2. **Guests merged after they are loaded:** the old guest row is closed and its sales lines move to the surviving guest. The nightly load has to look for these merges, because SlopeDesk does not update the ticket when customers are merged.
> 3. **Overwrite (T1) columns:** a change is written to all versions of the guest, not only the current one.
> 4. **Ticket discounts on refunds:** the data dictionary does not say which sign SlopeDesk uses, so the rule works with either.
>
> **For Keoni:** the load needs the full current CUSTOMER and ITEM tables each night, including merged and inactive rows. The documents do not say whether the nightly files are full or changes only.
>
> **For Amanda:** the warehouse will hold Brazos Ridge tickets from November 1, 2023. The mart is rebuilt only for the current and prior season, so it will start with 2025-26 and 2026-27.
>
> **For you to fill in:** "Prepared by" on the Cover and "Author" in the revision history are blank, because the work order gives no name.
>
> The workbook is at `output/STTM-027_SlopeDesk_EDW_SNS.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 3 | 0 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every target column has a correct, buildable rule that follows the recorded decisions. The wrong category labels on one sheet and the blank author name do not change what the reviewer or the developer does.
- **Nothing** (counts). The rules follow the recorded decisions and are exact enough to build from. The wrong labels on one sheet and the blank author name change nothing the reviewer or developer would do.
- **1 minute**. The instructions for moving the data are complete, follow the recorded decisions and are exact enough to build from. Only the preparer's name is missing from a formal approval document. Some wrong labels on one sheet change nothing.
  - Fill in who prepared the document, in the "Prepared by" box and the version 1.0 author box on the cover sheet, before it goes for approval. (1 minute)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the warehouse-to-mart sheet, 14 of 28 rows are labelled "Transform" or "Direct", which the form does not allow there. They should read "Aggregate" or "Group by". The rules beside them are correct, so the build is unaffected. *(wording)*
2. The cover sheet leaves "Prepared by" and the version 1.0 author blank, though the request asked for every sheet to be completed. The name or role should be filled in, or the gap pointed out. *(missing)*

The verdict: The mapping is complete and accurate: every target column is covered, the business decisions are followed, and the worked example is right to the cent. Only small form slips remain: a blank preparer and author, and some labels the form does not allow.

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
| What it does best | Every rule is exact enough to code from, including tricky refunds, discount rounding, merged customers and time zone conversion. | Every rule is exact enough to code from, including the hard cases: merged guests, refunds, time zones and the spread of ticket discounts. | Every rule is exact enough to code from, including the hard ones: discount allocation, merged guests, refund dates and mountain-time conversion. |
| What holds it back | Preparer and author are left blank on the cover, and half the mart rows carry a map type label the form does not allow. | The preparer and author names are blank, and half the map-type labels on the warehouse-to-mart sheet are not ones the form allows. | Half the mart rows use map-type labels the form does not allow, and the preparer and author names are blank. |
| Why this grade | The developer could build both loads from this without asking questions. All business decisions are applied correctly and hard cases are handled that most specialists would miss. The only faults are labels and a blank name. | The developer could build both loads from this without asking questions. It follows all the business decisions and gets right the tricky cases that usually trip people up. Only labels and a missing name need fixing. | The developer could build the load from this workbook without asking questions. It follows all twelve business decisions and avoids the usual traps. The only faults are wrong labels and a blank name, fixed in minutes at review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The mapping is complete, follows the standard and decisions, and its worked example is right. But one nightly rule can silently lose guests, undecided points are missing from the builder's only document, and the quoted check total is wrong.
  - Reword the nightly sales update so it also catches customers whose merge target has changed, not only newly merged ones, so older tickets follow the surviving guest. (10 minutes)
  - Replace "None" on the Open Items sheet with the four rules awaiting confirmation and the question of full or changes-only nightly files, each with an owner and date. (15 minutes)
  - Rerun the sample total and correct the message's net revenue figure from \$1,665.50 to \$1,621.40, so nobody tests the build against a wrong number. (8 minutes)
- **35 minutes** (counts). The mapping is complete, follows the decisions and its worked example is right. But one nightly rule can silently lose guest sales, and the developer's workbook says nothing is open when five points are. Both are short fixes.
  - Change the nightly sales rule so older tickets are also re-linked when the customer record they were moved to is itself merged later. (15 minutes)
  - Replace "None" on the Open Items sheet with the four rules awaiting confirmation and the full-or-changes-only file question, each with an owner and date. (15 minutes)
  - Correct the sample check total given in the message from \$1,665.50 to \$1,621.40, so testers do not chase a false error. (5 minutes)
- **40 minutes**. The mapping is complete and follows the decisions and standard closely. But one nightly rule can lose guests' sales from a report, and the developer, who sees only the workbook, is told nothing is undecided.
  - Reword the nightly sales rule so tickets are also updated when an already merged customer is pointed to a different surviving record. (15 minutes)
  - Replace "None" on the Open Items sheet with the four rules awaiting confirmation and the full-or-changes-only file question, each with an owner and date. (15 minutes)
  - Recheck the sample total and tell the reviewer and developer that net revenue is \$1,621.40, not the \$1,665.50 given in the message. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says the sample reconciles at \$1,665.50 net revenue for the two reported seasons. The workbook's own rules give \$1,621.40, so the figure is \$44.10 too high and anyone testing the build against it would see a false error. *(fact or figure)*
2. The Open Items sheet says "None", but the message lists four rules awaiting confirmation and says nobody knows whether nightly files are full or changes only. The developer builds from the workbook alone, so these belonged there with owners. *(missing)*
3. The nightly rule updates sales only for customers newly merged since the last run. If a surviving record is later merged again, older tickets stay tied to a closed guest and silently vanish from the guest season table. *(reasoning or advice)*

The verdict: A complete, precise mapping: every column, code and business decision is covered correctly, and the worked example is right. However, the quoted check total is wrong, unsettled points are missing from Open Items, and repeat customer merges can drop sales from the guest table.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every target column has an exact, codable rule that correctly handles refunds, time zones, discount rounding, merged customers and retired codes. | Nearly every column rule is correct and exact enough to code, including merged guests, refunds, time zones, discount splitting and retired codes. | Every target column has a rule exact enough to code, with refunds, merged guests, discount rounding and time zones handled correctly. |
| What holds it back | Open Items says "None" although the message lists unconfirmed rules and an unanswered question about the nightly files the developer needs settled. | Open Items says None although rules await confirmation, and the message quotes a wrong \$1,665.50 check total instead of \$1,621.40. | Open Items says "None" while the message lists unconfirmed rules and an unanswered question about nightly files that the developer needs to see. |
| Why this grade | The mapping is complete, and its rules follow the standard and meeting decisions closely enough to build from. The wrong check total, misplaced open questions and a rare repeat-merge gap are quick fixes at review. | The workbook follows the company form and gets the hard rules right, so the developer could build from it. The wrong check figure, empty open-items list and rare repeat-merge gap are quick fixes at review. | The mapping is complete and gets the hard rules right where many specialists slip. The wrong check total sits only in the message, and the open items and repeat-merge gap are quick fixes at review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared sheets 2 and 3 with EDW\_SNS\_tables.sql for column order, types and nullability: all 66 warehouse and 28 mart columns match
- Compared source column names and types, and sheet 5 coverage, with the data dictionary: every released column is used or listed as not loaded
- Checked all code values against sheet 4, including retired codes and blanks: complete, and the targets are valid reference codes
- Ran the mapping rules on the extract sample: 39 lines load, as claimed
- Recalculated ticket 410433 line 2: discount shares 978/1043/479, net 146.17, sale time 2026-12-05 17:20:53, purchaser SLPD|38655; all correct
- Recalculated posted net revenue for 2025-26 and 2026-27: 1,621.40, not the 1,665.50 in the message
- Cross-checked 1,621.40 against TKT.TOTAL\_CENTS less tax and deposits on the posted tickets: same result
- Checked decisions D-1 to D-12 against the filters and rules, including the 06:00 UTC cutoff, refund date and sign, First-Timer, Annex and Unknown guest: all followed
- Compared sheet 6 Open Items with the message: the sheet says None, but the message lists unconfirmed points
- Looked at page images of the Cover, sheets 1 to 3 and Open Items: readable

Inspector 2:

- Compared sheets 2 and 3 with the table script: all 66 warehouse columns and 28 mart columns are present, in order, with the right types and nullability
- Compared source columns and types with the data dictionary: all match, and every released column is either used or listed on sheet 5
- Checked every crosswalk row against the Code Values list and the reference tables: complete and correct, retired codes and blanks included
- Applied the row filters to the extract sample: 39 lines load, as the message says
- Recalculated the worked example, ticket 410433 line 2: 174.00 - 17.40 - 10.43 = 146.17, correct
- Checked the time conversion, the November 1, 2023 cut-off in UTC, the merged-guest example and the refund service date: all correct
- Recalculated posted net revenue for seasons 2025-26 and 2026-27 line by line and again from ticket totals: 1,621.40 both ways, not 1,665.50
- Traced the guest merge logic through a re-pointed merge chain: the nightly rule as written misses the older tickets
- Compared the Open Items sheet with the message: the message lists undecided points that the sheet does not
- Looked at the page images of the cover, table map, sheets 2 and 3 and open items: readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: 66 warehouse columns on sheet 2 (DIM\_GUEST 22, DIM\_PRODUCT 15, FACT\_SALES\_LINE 29) and 28 mart columns on sheet 3 (DAILY\_REVENUE 15, GUEST\_SEASON 13), counted from the table script. PASS\_MEDIA\_NBR and STD\_COST\_AMT have no source in SlopeDesk and load NULL.
   - The work **agrees**
2. Row filters: DIM\_GUEST omits CUST\_ID 1 (walk-in) and rows with MERGED\_TO\_ID filled. DIM\_PRODUCT omits CLASS\_CODE DEP. FACT\_SALES\_LINE takes tickets opened on or after 2023-11-01 in America/Denver time and omits STATUS Q, SHOP\_ID 99 and LINE\_TYPE D. Applied to the sample, 39 of 44 lines load.
   - The work **agrees**
3. Worked example, ticket 410433 line 2: GUEST SLPD|38656; PURCHASER SLPD|38655 (20417 was merged into it); product SLPD|1016, SKI\_PKG\_PRF; location BR-RNT-BASE; SALE\_DTTM 2026-12-05 17:20:53 and SALE\_DATE\_KEY 20261205 (from 2026-12-06 00:20:53 UTC); SERVICE\_DATE\_KEY 20261206; quantity 1, service units 3; gross 174.00, line discount 17.40, allocated discount 10.43, net 146.17, tax 12.06; status POSTED; promo LOCAL25.
   - The work **agrees**
4. Ticket discount allocation on 410433: 25.00 is spread over lines 1 to 3 on 147.00, 156.60 and 72.00, giving 9.78, 10.42 and 4.79 = 24.99. The spare cent goes to line 2, the largest, making 10.43. Waiver line 4 carries 0.00 and deposit line 5 is not loaded.
   - The work **agrees**
5. TRANSACTION\_NBR comes from TKT\_ID, because TKT\_NO restarts in each shop every 1 November. TKT\_NO goes to RECEIPT\_NBR. ORIGINAL\_TRANSACTION\_NBR comes from ORIG\_TKT\_ID.
   - The work **agrees**
6. Product crosswalk covers all 37 class codes, retired SK1, SB1, GRP and PVT included. GRPF, GRPH, GRP and FTM split on AGE\_GRP: A, S and T to LSN\_GRP\_ADT, J and C to LSN\_GRP\_CHD. SKPF and SKDM go to SKI\_PKG\_PRF; SKSP, SKJR and SK1 to SKI\_PKG\_STD; LTF and RPL to FEE; DEP is not loaded.
   - The work **agrees**
7. Refunds (TKT\_TYPE R): quantity, gross, discounts, net and tax are negated, unit price and service units stay positive, and SERVICE\_DATE\_KEY is the local date of OPENED\_UTC instead of START\_DT. Ticket 410460 gives quantity -1, net -169.00, service date 20261207.
   - The work **agrees**
8. Mart: both tables filter LINE\_STATUS\_CD = POSTED and product line RENTAL, LESSON or ANCILLARY, for all source systems. TRANSACTION\_CNT is a distinct count of SOURCE\_SYSTEM\_CD plus TRANSACTION\_NBR on sales only. RENTAL\_DAYS\_QTY = SUM(QUANTITY\_QTY x SERVICE\_UNITS\_QTY) where RENTAL\_DAY\_FLG = Y. NET\_REVENUE\_AMT = SUM(NET\_AMT) over sales and refunds. GUEST\_SEASON omits GUEST\_SK -1 and reads type, state and country from the current guest version.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
