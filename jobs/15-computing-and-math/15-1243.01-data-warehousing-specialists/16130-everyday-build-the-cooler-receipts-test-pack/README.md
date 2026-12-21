# Build the cooler receipts test pack

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16130

> **O\*NET task:** Create plans, test files, and scripts for data warehouse testing, ranging from unit to integration testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the test plan, test data files and SQL test scripts for a new nightly warehouse load at a Miami cold-storage handler, covering unit through integration testing. |
|:---|:---|
| Employer (invented) | Flagler Cold Chain Services, Inc., Miami, FL |
| To hand over | Zipped test pack: Word test plan, CSV test files and SQL test scripts |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **40 minutes**, so 97.4% of a person's time is saved (three judges: nothing, nothing, 35 minutes; three more on the confirmed mistakes: 40 minutes, 40 minutes, 50 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Lucas Freeman, Data Warehouse QA  
> **From:** Samantha Romero, Data Warehouse Manager  
> **Date:** Thursday, November 12, 2026  
> **Re:** Test pack for DW-412, cooler receipts
>
> Hi Lucas,
>
> Kyle's cooler receipts load lands in TEST on Tuesday the 17th, and I'd like the test pack sitting there waiting for it. So write it from the spec, not from his code. You won't have anything to run it against yet, and that's fine.
>
> Three things please:
>
> 1. **Test plan, in Word.** Unit tests for each of the three steps, then integration: the full nightly chain, two nights back to back, and a rerun. Put the case list in there with the expected results. Nancy Perry signs it for Receiving and she doesn't read SQL, so keep the plan in plain English.
> 2. **Test files for the unit cases.** CSVs in the real feed layouts, small, made up for the purpose.
> 3. **The SQL scripts** that run the cases and log pass or fail through Olga's qa helper.
>
> For the two-night run, use the November 3 and 4 extracts as they are (real nights, names and phones scrambled). Work out the expected numbers from the spec ahead of time and put them in the scripts: row counts per step, rejects by code, customer rows, and the summary totals, after each night.
>
> Zip it all up laid out the way it'll sit in /dw/test/packs/DW-412. Olga will drop it on the server and Kyle will run it Tuesday morning, hopefully without having to call you, so include whatever he needs to kick it off in the right order.
>
> Skip performance and security. Olga's doing those separately.
>
> End of day Monday is plenty of time.
>
> Thanks!  
> Samantha
>
> Attached:
> - DW-412_load_spec_v1.2.docx
> - cooler_receipts_ddl.sql
> - TEST_environment_notes.txt
> - TEST_seed_data.xlsx
> - CUST_20261103.csv, CUST_20261104.csv
> - COOLRCPT_20261103.csv, COOLRCPT_20261104.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [COOLRCPT\_20261103.csv](inputs/COOLRCPT_20261103.csv) · CSV table, 11 KB
- [COOLRCPT\_20261104.csv](inputs/COOLRCPT_20261104.csv) · CSV table, 12 KB
- [CUST\_20261103.csv](inputs/CUST_20261103.csv) · CSV table, 3 KB
- [CUST\_20261104.csv](inputs/CUST_20261104.csv) · CSV table, 3 KB
- [DW-412\_load\_spec\_v1.2.docx](inputs/DW-412_load_spec_v1.2.docx) · Word document, 40 KB
- [TEST\_environment\_notes.txt](inputs/TEST_environment_notes.txt) · text, 3 KB
- [TEST\_seed\_data.xlsx](inputs/TEST_seed_data.xlsx) · Excel workbook, 11 KB
- [cooler\_receipts\_ddl.sql](inputs/cooler_receipts_ddl.sql) · SQL code, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DW-412.zip](output/DW-412.zip) · ZIP archive, 122 KB
- [DW-412\_test\_plan.docx](output/DW-412_test_plan.docx) · Word document, 47 KB

DW-412\_test\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DW-412_test_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DW-412_test_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Samantha,
>
> The DW-412 test pack is ready: 54 unit cases and 6 integration cases, 309 checks in all. I've also put a loose copy of the test plan next to the zip for Nancy to sign.
>
> **Getting it running**
> - **Olga:** unzip it in `/dw/test/packs`. The zip already contains the `DW-412` folder.
> - **Kyle:** one command, given in `README.txt`, runs everything in order. It first checks that the database, files, procedures and seed data are in place, and stops with a reason if not. It ends with pass or fail by case, plus expected and actual for every failed check.
> - **Keep the tables free:** the run wipes the DW-412 tables before nearly every case, so it can't overlap with Olga's performance and security tests.
>
> **Expected numbers for the two nights**
>
> | | After Nov 3 | After Nov 4 |
> |---|---|---|
> | Customer lines read / loaded / rejected | 43 / 41 / 2 | 46 / 45 / 1 |
> | Receipt lines read / loaded / rejected | 127 / 121 / 6 | 140 / 134 / 6 |
> | Customer rows, including Unknown | 53 | 59 |
> | Summary rows | 23 | 37 |
> | Lots / still open | 121 / 40 | 221 / 43 |
> | Weight (kg) | 141,120.44 | 265,195.61 |
> | Temperature exceptions / excess hours | 11 / 131 | 21 / 310 |
>
> Rejects by code are in the plan and the scripts. The scripts also compare every customer, lot and summary row, so if a total is off, Kyle can see which rows caused it.
>
> **How I checked it**  
> I haven't seen Kyle's code. I wrote a throwaway load from the spec to try the scripts on, and all 60 cases passed. I then put 43 deliberate faults into it one at a time, and each was caught by at least one case. It is not in the pack. My test setup is still on my own machine because I couldn't clear it off; nothing on the TEST server was touched.
>
> **Questions the spec doesn't answer** (not tested, and they don't change the numbers above)
> 1. Should time in the cooler allow for daylight saving? A lot that sat over the November 1 clock change shows an hour short, which can shift excess hours by one. Winona may want a say.
> 2. What should happen to readable values in the wrong format, such as "12.0" pieces or a time like 11/09/2026 8:00 AM?
> 3. Should the log show a file name when a step fails or is skipped?
>
> **For Nancy:** lot L4418477 was keyed with customer C1O812, letter O. It looks like a typo for C10812. The lot stays under Unknown until someone corrects it in CoolTrack.
>
> Files are in /work/output:
> - DW-412.zip
> - DW-412_test_plan.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 0 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The two-night totals match my own recalculation, the pack starts with one command, and instructions are clear. The loose sign-off sentence is stated correctly in case U-128, and the untested "Unknown customer" line is an unlikely event.
- **Nothing** (the middle answer). Plan, test files, scripts and run instructions are all there and follow the specification. One summary sentence is slightly too broad, but the case list states it correctly. The untested "Unknown customer" situation is unlikely and stops nothing.
- **Nothing**. The plan, test files, scripts and run instructions are all there. My own recount of the receipt and summary totals for both nights matched. The two known gaps are small, and the plan's own case U-128 states the rejected-lot rule correctly.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the 'Lots that are turned away' point: new lots are missing until resent, lots already loaded keep old values and may show open (U-128); replace the zipped copy too.
- **10 minutes** (counts). Reword the rejected-lots point in section 1: new lots stay missing, already loaded lots keep old values until corrected; cite U-128, and replace the plan's copy in the zip.
- **10 minutes**. Reword the page 1 point: new rejected lots are missing, already loaded lots keep old values, possibly still open, until corrected; cite U-128, and replace the plan's copy in the zip.

**Confirmed mistakes**

Mistakes that matter:

1. The sign-off page tells Nancy a rejected lot is missing from the summary until it is resent. That is true only for new lots. A lot already loaded stays in the summary with its old values, possibly still shown as open, as case U-128 expects. *(fact or figure)*

Slips that would do no harm:

1. The plan says five cases test that the "Unknown customer" record never changes, but no test file tries to change it. A load that breaks this rule still passes all 60 cases. One customer line numbered UNKNOWN would have tested it. *(missing)*

The verdict: A thorough, ready-to-run test pack: its expected numbers for both real nights are right, and all 60 cases pass against a load built from the specification. One sign-off point misdescribes what happens to already-loaded lots, and one minor rule is not really tested.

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
| What it does best | The expected results for both real nights are right, down to every lot and summary row, and one command runs and reports everything. | Expected results for both real nights are right and checked down to every customer, lot and summary row, all started with one command. | The expected numbers for both real nights are correct when recalculated, and the scripts check them down to each customer, lot and summary row. |
| What holds it back | The sign-off page wrongly tells Nancy any rejected lot is missing from the summary, when an already loaded lot stays with old values. | The sign-off page wrongly implies every rejected lot disappears from the summary, when an already loaded lot stays with its old values. | The sign-off page wrongly tells Nancy every rejected lot is missing from the summary, though an already loaded lot stays with old values. |
| Why this grade | Everything requested is there, and the receipt and summary figures matched an independent recalculation. Kyle can run it unaided and Nancy can read it. One misleading sentence on the sign-off page needs a quick correction; the tests themselves are right. | Kyle can run it unaided, and the receipt and summary numbers I recalculated all matched. The plan is readable for a non-technical signer. One sign-off sentence needs correcting and one protection rule is barely tested, but neither breaks the pack. | All three requested pieces are there and ready to run, with 60 clear cases and correct expected totals. One misleading sentence on the sign-off page needs fixing, but the tests themselves expect the right result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The pack is complete and easy to run, and its expected two-night totals matched my own recalculation. The loose sign-off sentence is stated correctly in case U-128, and the untested "Unknown" rule needs a very unlikely input.
- **Nothing** (the middle answer). Everything requested is there, and my own recalculation of both real nights matched its totals. The loosely worded sign-off sentence is stated correctly in case U-128, and the untested "Unknown customer" change never occurs in the supplied files.
- **35 minutes**. The pack is thorough, well ordered and nearly ready to run. But Receiving would sign a statement that is wrong for lots already loaded, and one written rule is listed as tested when a faulty load would still pass.
  - Correct the sign-off page: a lot already loaded keeps its old values in the summary when a later entry is rejected. Replace the plan in both places. (10 minutes)
  - Add a test with a customer line numbered UNKNOWN, checking that the record stays unchanged, and update the plan and the case, check and file counts. (25 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - Reword the sign-off point to say a rejected new lot is missing, but one already loaded keeps its old values until corrected; replace both copies of the plan. (10 minutes)
  - Add a customer line numbered UNKNOWN with changed details to a test file, check the record stays untouched, and update the file's line count, expected results and plan. (30 minutes)
- **40 minutes** (counts)
  - Reword the sign-off point on turned-away lots: new lots are missing until corrected, but already loaded lots stay with old values. Replace both copies of the plan. (10 minutes)
  - Add a customer line numbered UNKNOWN with changed details to a test file, check the record stays unchanged, update counts and plan, and prove a rule-breaking load fails. (30 minutes)
- **50 minutes**
  - Reword the sign-off bullet to say a never-loaded lot is missing until corrected, but an already loaded lot stays with its old values; update both copies of the plan. (10 minutes)
  - Add a customer test line numbered UNKNOWN with changed details, script a check that the record stays untouched, update the plan, case list and counts, then try it and re-zip. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The sign-off page tells Receiving that a lot rejected for a bad entry is missing from the summary until corrected. If the lot was already loaded, it stays in the summary with its old values, for example still shown as open. *(fact or figure)*
2. The plan lists the rule that the "Unknown customer" record is never updated as tested, but no test file tries to change it. A load that breaks this rule still gets ALL PASS. It needs a customer line numbered UNKNOWN. *(missing)*

The verdict: The test pack runs in order with one command, and its expected numbers for both nights are right. But the sign-off page misdescribes what happens when an already loaded lot is rejected, and one rule listed as tested is not really tested.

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
| What it does best | The receipt and summary figures for both real nights match my own recalculation exactly, and one command runs all 60 cases and explains any failures. | Expected receipt and summary numbers for both real nights are right, and the scripts name the exact rows that differ when a total is off. | Every expected two-night total I recalculated matched, and the scripts name the exact customer, lot or summary row that is off. |
| What holds it back | The sign-off page misstates what happens when an already loaded lot is later rejected, and the "Unknown customer never changes" rule is not really tested. | The sign-off page misstates what happens when an already loaded lot is later rejected, and the "Unknown customer never changes" rule is claimed but not truly tested. | The plan claims the Unknown customer rule is tested when no file challenges it, and one sign-off sentence misleads Receiving about rejected lots. |
| Why this grade | Everything requested is there, the expected numbers I recalculated are right, and Kyle can run it unaided. One misleading sentence for Receiving and one untested rule are quick fixes; most professionals would leave more gaps. | One command runs 60 well-chosen cases, and the receipt and summary totals I recalculated for both nights matched exactly. The two confirmed faults are a sentence and one missing test line; most professionals would deliver less. | Everything asked for is here: a plain-English plan, test files, scripts and one-command instructions. The pre-calculated results are right. One untested rule and one misleading sentence are quick fixes, and most professionals would deliver less thorough testing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own CUSTOMER, RECEIPT, SUMMARY and run\_batch load from spec v1.2 on PostgreSQL 16 with the supplied DDL and seed data, then ran the pack's run\_all.sql. All 60 cases and all 309 checks passed with no script errors.
- While my own load still had a bug (excess hours 0 instead of NULL on open lots), the pack failed 7 cases and named the affected lots correctly.
- Two-night numbers (rows per step, rejects by code and line, 53 and 59 customer rows, summary totals by date and overall, every lot, customer and summary row) all match my results. The plan, message and scripts agree with each other.
- Checked the named lots and customers in Tables B and C and 'Lots worth knowing' against the CSVs: all correct.
- Compared the four extracts in the zip with inputs/: byte-identical. The test plan in the zip is identical to the loose copy. There are 70 feed files, as the preflight expects.
- Read every unit and I-001 to I-003 feed file against its case text and expected result: layouts, trailers and expected values are right.
- Tried the preflight with the wrong database, a missing pack folder and a missing procedure: each time it stopped and gave the reason.
- Ran a single script followed by the report: it gave PARTIAL RUN, as the README says.
- Put deliberate faults into my load. Wrong received date, state not overwritten and phone not overwritten were all caught. A load that overwrites the Unknown customer row was not caught.
- Looked at all 7 page images of the plan: readable, with no overlaps or cut-off text.

Inspector 2:

- I wrote my own load from spec v1.2 on PostgreSQL 16 with Olga's DDL and the seed workbook, then ran sql/run\_all.sql: 60 of 60 cases and 309 of 309 checks passed. No script errors.
- Two-night numbers: step counts, rejects by code, customer rows 53 and 59, and all summary totals, including 141,120.44 kg and 265,195.61 kg, match my independent calculation. Every customer, lot and summary row matches too.
- Plan tables A to D and 'Lots worth knowing about' were checked against the extracts and my loaded tables. All are correct.
- I read all the unit and I-001 to I-003 CSVs against the feed layouts, trailer counts and the plan wording. They are consistent.
- The November 3 and 4 extracts in the zip are byte-identical to the inputs, and the plan in the zip is identical to the loose copy.
- Zip layout, file permissions, the 70-file preflight count, the README command and the pack override all work. I ran it from another folder with -v pack.
- Page images of the plan: all 7 pages are readable, with no overlaps or cut-off text.
- Rule C-07: my load has no guard for the Unknown customer, and the pack still reported ALL PASS.
- U-128 files followed by a summary build: the rejected resend leaves the lot in the summary with its old values, shown as open.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. After the Nov 3 batch, etl.batch\_control (read/loaded/rejected): CUSTOMER 43/41/2, RECEIPT 127/121/6, SUMMARY 121/23/0, all OK. Rejects: E02 x1 (C10563, line 18), E03 x1 (C10712, line 36), E12 x1 (line 83), E14 x1 (line 37), E15 x1 (line 27), E16 x1 (line 107), E18 x2 (lines 89 and 96). Found by applying spec rules F-04 to F-06 to the extracts.
   - The work **agrees**
2. After the Nov 3 batch, dim\_customer holds 53 rows including Unknown (seed 47 + 2 new customers C10803, C10806 + 4 type 2 versions C10494, C10551, C10613, C10712), 44 of them current. C10674, absent from the file, and C10563, rejected, are unchanged.
   - The work **agrees**
3. After the Nov 3 batch the fact has 121 lots, 2 on customer\_key -1 (L4418377 blank customer, L4418472 customer C10811 not yet in the master). Summary totals: 23 rows, 121 lots, 40 open, 10,767 pieces, 141,120.44 kg, 11 temperature exceptions, 131 excess hours. Fact flags: 105 N, 11 Y, 5 U.
   - The work **agrees**
4. After the Nov 4 batch, etl.batch\_control: CUSTOMER 46/45/1, RECEIPT 140/134/6 (100 new lots, 34 updated), SUMMARY 221/37/0. Nov 4 rejects: E01, E11, E13, E14, E15, E17 and E18, one each.
   - The work **agrees**
5. After the Nov 4 batch, dim\_customer holds 59 rows including Unknown (53 + 3 new C10811, C10812, C10817 + 3 type 2 versions C10530, C10652, C10803), 47 of them current. C10478 is absent from the file and unchanged.
   - The work **agrees**
6. After the Nov 4 batch the fact has 221 lots, 1 on key -1 (L4418477, customer sent as C1O812 with a letter O); L4418377 and L4418472 now resolve to C10630 and C10811. Summary totals: 37 rows, 221 lots, 43 open, 20,445 pieces, 265,195.61 kg, 21 temperature exceptions, 310 excess hours. L4418473 moves from Nov 3 to Nov 2 when its received time is corrected.
   - The work **agrees**
7. Rerunning Nov 4 with the same files leaves the customer, fact and summary rows, the batch counts and the Nov 4 rejects exactly as after the first run (rule B-02).
   - The work **agrees**
8. Unit boundary results fixed by the spec: dwell exactly at free time gives 0 excess hours and one minute more gives 1; a temperature equal to the minimum or maximum is flagged N; released at the same minute as received loads with dwell 0; a trailer count mismatch gives FAILED with 0/0/0 and, under run\_batch, SKIPPED for later steps; a TRL,0 file gives OK 0/0/0.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
