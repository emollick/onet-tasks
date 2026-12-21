# Build metadata tag release for customer mart

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16131

> **O\*NET task:** Create or implement metadata processes and frameworks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Classify every table and column in a retailer's customer data mart and write the Snowflake scripts and sign-off register that put the metadata tags in place. |
|:---|:---|
| Employer (invented) | Stonefence Farm & Home Supply, Inc., Lexington, KY |
| To hand over | Snowflake deploy script, backout script and Excel tag register |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Bennett, Manager, Enterprise Data Warehouse <rbennett@stonefencefarm.com>  
> **To:** Tyler Alvarez <talvarez@stonefencefarm.com>  
> **Date:** Tuesday, February 10, 2026, 8:42 AM  
> **Subject:** CUST_MART tags for release 2026.02.3
>
> Tyler,
>
> CUST_MART is the next schema to go onto the tagging standard, DG-014. It ships in release 2026.02.3 on Thursday, February 19. Please build the release files for it.
>
> I need three files:
>
> 1. `V2026.02.3__tag_cust_mart.sql`, the deploy script
> 2. `U2026.02.3__tag_cust_mart.sql`, the backout script
> 3. `CUST_MART_tag_register.xlsx`, the tag register
>
> Cover all 18 tables and 3 views, and every column in them. Section 5 of the standard gives the layout for each file, and Appendix A has a piece of the INV_MART script to match. The scripts and the register have to agree with each other.
>
> What's attached:
>
> - DG-014 v2.1, the standard
> - `governance_tags.sql`, the tags and allowed values as they stand in production
> - `cust_mart_columns_20260209.csv`, every column in the schema
> - `cust_mart_tag_references_20260209.csv`, the tags on it today, mostly from the 2024 pilot. This is from ACCOUNT_USAGE.
> - `cust_mart_text_profile_20260209.csv`, pattern counts for the text columns
> - `cust_mart_views.sql`, the view definitions
> - `CUST_MART_steward_intake.xlsx`, what the stewards told us about each object and about the columns we asked them to explain
>
> The pilot tagged columns by searching on their names, so don't carry its answers forward.
>
> Send me all three by end of day Friday the 13th. The register goes to the stewards on Monday for sign-off, and Delia Khoury reads it for Privacy. Most of them don't write SQL, so keep the Basis column short and plain. The release team runs the scripts exactly as you send them.
>
> Thanks,  
> Rachel
>
> Rachel Bennett  
> Manager, Enterprise Data Warehouse  
> Stonefence Farm & Home Supply, Inc., Lexington, KY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CUST\_MART\_steward\_intake.xlsx](inputs/CUST_MART_steward_intake.xlsx) · Excel workbook, 10 KB
- [DG-014\_Warehouse\_Tagging\_Standard\_v2.1.docx](inputs/DG-014_Warehouse_Tagging_Standard_v2.1.docx) · Word document, 42 KB
- [cust\_mart\_columns\_20260209.csv](inputs/cust_mart_columns_20260209.csv) · CSV table, 29 KB
- [cust\_mart\_tag\_references\_20260209.csv](inputs/cust_mart_tag_references_20260209.csv) · CSV table, 3 KB
- [cust\_mart\_text\_profile\_20260209.csv](inputs/cust_mart_text_profile_20260209.csv) · CSV table, 8 KB
- [cust\_mart\_views.sql](inputs/cust_mart_views.sql) · SQL code, 4 KB
- [governance\_tags.sql](inputs/governance_tags.sql) · SQL code, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CUST\_MART\_tag\_register.xlsx](output/CUST_MART_tag_register.xlsx) · Excel workbook, 27 KB
- [U2026.02.3\_\_tag\_cust\_mart.sql](output/U2026.02.3__tag_cust_mart.sql) · SQL code, 49 KB
- [V2026.02.3\_\_tag\_cust\_mart.sql](output/V2026.02.3__tag_cust_mart.sql) · SQL code, 61 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rachel,
>
> The deploy script, backout script and tag register for CUST_MART are ready. They cover all 18 tables, 3 views and 325 columns.
>
> **Checks:** I replayed both scripts against the 2/9 extracts. The deploy result matches the register on every tag, and the backout returns the schema to its starting tags. Every value is on the allowed list. I had no Snowflake connection, so please have the release team run both scripts in non-production before the 19th.
>
> **Check query:** It's the last statement in the deploy script, and every row should say OK. It also shows CHECK if a column was added after 2/9 or if GOV_TAG_ADMIN can't see the tables.
>
> **For Delia before Monday**
> - **Social Security numbers:** 14 of the bank underwriter notes (`FACT_CREDIT_APP.UW_NOTES_TXT`) match a Social Security number pattern.
> - **Card numbers:** 2 of the pharmacy notes (`FACT_PET_RX_ORDER.PHARM_NOTE_TXT`) match a payment card pattern.
> - **Both columns are tagged RESTRICTED.** Tagging doesn't remove or mask the numbers, so someone needs to look at those rows.
>
> **For stewards to confirm**
> - **`DIM_CUSTOMER` owner:** This changes from MKT_DIGITAL to MKT_LOYALTY, following Christina's intake. The register has no column for the old owner, so Ebony should be told.
> - **`DIM_HOUSEHOLD` retention:** Christina said 24 months under the vendor contract. The standard rounds that up to R3Y. If the contract says the data must be deleted at 24 months, the tag overstates what we're allowed to keep.
> - **Other retention periods:** Seven more tables were rounded up the same way: points balance, credit applications, credit accounts, pets, pet prescriptions, farm exemptions and surveys.
> - **`FACT_CONSENT_EVENT` source:** I used WEB_COMMERCE for the web preference center, which supplies about 85% of the rows. Delia should confirm that is the right system.
>
> **Judgment calls**
> - **Tier name in `V_CUSTOMER_360`:** It's PUBLIC because the standard says a view column takes its base column's tag. Delia may question that, since here it sits beside a named customer.
> - **`V_CREDIT_APP_SUMMARY_MTH`:** Its totals and averages are INTERNAL because every row covers at least 10 people. The averages skip blanks, so one could rest on fewer than 10 scores or incomes.
>
> **Backout:** It restores the 25 live PII_FLAG values and both earlier DATA_OWNER values. It leaves out three extract rows for `TMP_CUST_DEDUP_2024`, which was dropped in 2024.
>
> In the register, a blank RETENTION_CLASS or PII_CATEGORY means no tag is set. If a steward changes anything at sign-off, both scripts and the register need to be reissued together.
>
> Tyler
>
> Files are in /work/output:
> - V2026.02.3__tag_cust_mart.sql
> - U2026.02.3__tag_cust_mart.sql
> - CUST_MART_tag_register.xlsx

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

- **Nothing**. All 21 objects and 325 columns are labelled in line with the standard. The register matches the deploy script exactly, and a simulated run of the undo script restored the original labels. The explanations are short and plain.
- **Nothing** (counts). All 21 tables and views and all 325 columns are labelled in line with the company standard. The two scripts and the register agree, the undo script restores earlier values, and the explanations are short and plain.
- **Nothing**. All 21 objects and 325 columns are labelled in line with the standard and the stewards' answers. The scripts match the register, the undo script restores the earlier labels exactly, and the explanations are short and plain.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The two scripts and the register cover all 21 objects and 325 columns, agree with each other, and follow the tagging standard, including the sensitive columns hidden behind vague names. The backout script restores the earlier tags correctly. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 325 columns are tagged by the right rule, and the deploy script, backout script and register agree exactly. | All 325 columns are classified correctly under the standard, and the deploy script, backout script and register agree with each other exactly. | All 325 columns are classified correctly, including the disguised ones, and the scripts and register agree line for line. |
| What holds it back | No short note tells Rachel which judgment calls to check, such as rounded-up retention periods or notes containing Social Security numbers. | It gives stewards no short list of the surprising or judgment-call columns, so they must find those among 325 rows. | It arrives without a short note flagging judgment calls, such as the Social Security and card numbers found in free-text notes. |
| Why this grade | The files can be run and signed off as sent. They catch the hidden traps, such as a disguised Social Security field and an old owner value to restore, where most professionals would slip at least once. | It catches the hidden traps, such as disguised Social Security digits and card numbers in notes. It restores the old tags exactly and explains each choice plainly. Most professionals would slip somewhere across 325 columns. | Every table, view and column is labelled correctly, hidden traps are caught, and the undo script restores the earlier values exactly. The built-in check is careful and the register reads plainly. Most professionals would slip somewhere across 325 columns. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 21 tables and views and all 325 columns are labelled according to the standard. The scripts and register agree, the undo script restores the earlier labels, and the message flags the points stewards should confirm.
- **Nothing** (counts). All 325 columns are labelled as the standard requires. The scripts and register agree exactly, and the undo script restores the starting state. The message clearly flags the points stewards should confirm at their planned sign-off.
- **Nothing**. All 325 columns are labelled as the standard requires. Replaying the scripts showed they match the register exactly, and the undo script restores the starting point. Open questions are clearly flagged for the sign-off already planned.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 325 columns and 21 tables and views are labelled as the standard requires. The scripts and register match exactly, and the undo script restores the original labels. No mistakes found; the message openly says the scripts still need a trial run in Snowflake.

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
| What it does best | All 325 columns are tagged correctly under the standard, and the deploy script, backout script and register match each other exactly. | All 325 columns are classified correctly, including the disguised ones, and the scripts and register agree on every tag. | Every one of 325 columns is classified correctly under the standard, including the disguised ones, and the scripts and register agree. |
| What holds it back | The scripts were never run on a live Snowflake system, so a trial run is still needed; the message says so openly. | The scripts were never run in Snowflake, so the long check query still needs a non-production test, which the message openly says. | The scripts were never run on Snowflake, and the suggested non-production test ignores that they are hard-coded to the production database. |
| Why this grade | It avoids the hidden traps, such as disguised Social Security digits and a dropped table. The files agree fully, the register reads plainly for non-technical reviewers, and the message flags the decisions people need to confirm. | Every table, view and column is tagged by the rules, the backout restores the old values exactly, and the register reads plainly. The message also flags real privacy and retention concerns most people would miss. | All three files are complete, consistent and ready to use. It avoids the traps most people would hit somewhere, explains each column in plain words, and flags real privacy and retention questions before sign-off. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed every ALTER statement in both scripts: all parse, use fully qualified names, use TABLE or VIEW correctly, name real columns and use only allowed tag values
- Replayed the deploy script on the live rows of the 2/9 tag extract: the resulting 558 tags match the register exactly and no PII\_FLAG is left
- Replayed the backout script after the deploy: it returns exactly the 27 starting tags (25 PII\_FLAG, 2 DATA\_OWNER), and the dropped TMP table is rightly left out
- Coverage: 18 tables, 3 views and 325 columns, each tagged once in ordinal order; register ordinals, data types, column counts and prior PII\_FLAG all match the inputs
- Rule-to-tag mapping: every rule number in the register gives the SENSITIVITY and PII\_CATEGORY that DG-014 section 4 sets, and HIGHEST\_SENSITIVITY recalculates correctly for all 21 objects
- Judged each column against the steward answers, comments, text profile and view SQL, including ALT\_ID\_TXT, REF\_CD\_2, FEIN\_NBR, SRC\_CUSTOMER\_ID, the R6 notes, pet columns, offer and tier public columns and the 10-person floor: no wrong tags found
- Object tags against the steward intake: owner, steward, source, cadence and retention rounding are all correct, and the message's count of seven more rounded-up tables is right
- Read through the check query's logic (not run in Snowflake): it reports the column count, the own-tag count and the untagged column names for each object, as section 5.1 asks
- Viewed three of the eight register page images (Objects, and Columns pages 2 and 5): layout matches section 5.3, text is readable and the approval and date columns are blank
- Checked the message's figures (14 SSN hits, 2 card hits, 85% web, 25 and 2 restored values, owner change) against the inputs: all correct

Inspector 2:

- Replayed the deploy script statement by statement against the 2/9 column and tag extracts: 21 object statements, 325 column statements in ordinal order, 25 PII\_FLAG removals. Names, object kinds and allowed values are all valid.
- Compared the deploy end state with the register on every tag: no differences.
- Replayed the backout script on the deployed state: it returns exactly the live rows of the tag extract, including DIM\_CUSTOMER owner MKT\_DIGITAL. Leaving out the dropped TMP table is right.
- Worked through the DG-014 section 4 rules for all 325 columns using the comments, text profile, steward answers and view SQL: every sensitivity, category and rule number holds, including ALT\_ID\_TXT, REF\_CD\_2, UW\_NOTES\_TXT, PHARM\_NOTE\_TXT, FEIN\_NBR and SRC\_CUSTOMER\_ID.
- Checked view columns against the view definitions: the 10-person floor is there for the credit summary, and the age band, vendor chargeback and tier name pass-through tags follow section 4.2.
- Checked owner, steward, source, cadence and retention for all 21 objects against the steward intake and section 3: all correct, with retention rounded up where needed.
- Recomputed HIGHEST\_SENSITIVITY, column counts, data types and Prior PII\_FLAG in the register: all match.
- Read through the check query (no Snowflake available to run it): it returns per-object column count, own-level SENSITIVITY count and untagged names, as section 5.1 asks.
- Checked the message's figures (325 columns, 25 flags, 14 SSN hits, 2 card hits, seven other rounded-up tables, 85% web) against the inputs: all correct.
- Looked at register page images 1, 2 and 8: readable, no cut-off text, and the sheet layout matches section 5.3.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: 21 object-tag statements (18 ALTER TABLE, 3 ALTER VIEW) and 325 column-tag statements (298 table columns, 27 view columns), from the columns extract. RETENTION\_CLASS is on the 18 tables only, and SENSITIVITY is never set on an object.
   - The work **agrees**
2. Sensitivity counts under DG-014 section 4: 21 RESTRICTED, 75 CONFIDENTIAL, 218 INTERNAL, 11 PUBLIC (total 325). PII\_CATEGORY is set on 89 columns: all RESTRICTED and CONFIDENTIAL ones except the 7 commercial-terms (C10) columns.
   - The work **agrees**
3. RESTRICTED columns that names alone do not show: DIM\_CUSTOMER.ALT\_ID\_TXT (driver's license, R1) and FACT\_CREDIT\_APP.REF\_CD\_2 (co-applicant SSN last four, R1) from the intake; FACT\_CREDIT\_APP.UW\_NOTES\_TXT (14 SSN hits) and FACT\_PET\_RX\_ORDER.PHARM\_NOTE\_TXT (2 card hits) are R6 from the text profile. COMMENT\_TXT, DELIVERY\_INSTR\_TXT and OVERRIDE\_REASON\_TXT have no such hits and are CONFIDENTIAL FREE\_TEXT (C9).
   - The work **agrees**
4. HIGHEST\_SENSITIVITY: RESTRICTED on 6 (DIM\_CUSTOMER, DIM\_LOYALTY\_ACCOUNT, FACT\_CREDIT\_APP, FACT\_CREDIT\_ACCT\_MTH, FACT\_PET\_RX\_ORDER, DIM\_FARM\_EXEMPTION); INTERNAL on 3 (FACT\_POINTS\_BALANCE\_DLY, DIM\_PET, V\_CREDIT\_APP\_SUMMARY\_MTH); CONFIDENTIAL on the other 12.
   - The work **agrees**
5. Views: V\_CUSTOMER\_360.AGE\_BAND\_CD is CONFIDENTIAL DEMOGRAPHIC (C7), not DOB; MAILING\_ADDR\_TXT is CONFIDENTIAL ADDRESS. All 7 V\_CREDIT\_APP\_SUMMARY\_MTH columns are INTERNAL because HAVING guarantees 10 customers per row. V\_STORE\_OFFER\_DLY.VENDOR\_BILLED\_AMT stays CONFIDENTIAL (C10) with no category.
   - The work **agrees**
6. Retention: ACTIVE3Y for DIM\_CUSTOMER, DIM\_CUSTOMER\_ADDRESS, DIM\_LOYALTY\_ACCOUNT, DIM\_PET; ACTIVE7Y for FACT\_CREDIT\_ACCT\_MTH, DIM\_FARM\_EXEMPTION; R3Y for DIM\_HOUSEHOLD, FACT\_CREDIT\_APP, FACT\_SURVEY\_RESPONSE; R7Y for DIM\_OFFER, FACT\_LOYALTY\_TXN, FACT\_POINTS\_BALANCE\_DLY, FACT\_OFFER\_REDEMPTION, FACT\_PET\_RX\_ORDER; R13M for FACT\_EMAIL\_ENGAGEMENT; R10Y for FACT\_CONSENT\_EVENT; PERM for DIM\_LOYALTY\_TIER, XREF\_CUSTOMER\_ID. In-between periods round up to the next class.
   - The work **agrees**
7. PII\_FLAG comes off 25 live columns. The extract has 28 PII\_FLAG rows, but 3 belong to TMP\_CUST\_DEDUP\_2024, which was dropped 2024-11-22 and has no table to alter. Pet name and pet birth date, flagged Y by the pilot, become INTERNAL (I3).
   - The work **agrees**
8. Backout removes all new tags, resets PII\_FLAG on the 25 columns (22 Y, 3 N: LOYALTY\_NBR, GENDER\_CD, REF\_CD\_2), and restores DATA\_OWNER to MKT\_DIGITAL on DIM\_CUSTOMER (deploy changes it to MKT\_LOYALTY) and MKT\_LOYALTY on DIM\_OFFER, rather than unsetting those two.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
