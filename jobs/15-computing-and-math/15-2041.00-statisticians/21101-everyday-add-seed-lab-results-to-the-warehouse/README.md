# Add seed lab results to the warehouse

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 21101

> **O\*NET task:** Prepare and structure data warehouses for storing data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design, build and load new warehouse tables for a seed company's germination, vigor and purity test results, with two views and an updated data dictionary. |
|:---|:---|
| Employer (invented) | Owyhee Bench Seed Co., Boise, ID |
| To hand over | Loaded SQLite database, rerunnable build-and-load script, and updated Excel data dictionary |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#biometrics-data** · Monday, November 9, 2026
>
> **Raul Stewart** 8:14 AM  
> Malia, next up for the warehouse is the seed lab. I want the germ, vigor and purity results from the LIMS stored in obs_wh, so the storage-life models run off the warehouse and not off Keith's exports. Please design the tables, load the history, and tie it to the lot and variety dimensions we already have.
>
> **Keith Ivanova** 8:21 AM  
> Friday's extract is in the folder: samples, tests, reps and purity, July 2023 to now. Layouts, code lists and control totals are in lims_layout_codes.xlsx. Skip the pending tests until they're read. Load the voids, but mark them void so nobody uses them.
>
> **Raul Stewart** 8:26 AM  
> Keep the individual reps, I need the variation between them. Date each result by its read date. I also want a view with one row per count test: percentages from the summed counts, and the spread between the high and low rep in percent normal.
>
> **Shirley Hudson** 8:33 AM  
> Could I get each lot's latest germ next to what we have on hand?
>
> **Raul Stewart** 8:37 AM  
> Yes, make that a second view. One row for every lot on hand at the latest month-end, with total pounds and its most recent reportable standard germ. Leave the germ blank if there isn't one.
>
> Follow Julia's standards (wh_standards.docx). Keith sends the same four files every month, so the script has to run again in December with only the file names changed.
>
> By Friday the 13th I need:
> - obs_wh.db with the new tables and views, loaded
> - the build and load script (.py or .sql), which I'll run against the current obs_wh.db
> - wh_data_dictionary.xlsx with the new tables, views and columns added

Files that came with it ([all of them as text](inputs-as-text.md)):

- [lims\_layout\_codes.xlsx](inputs/lims_layout_codes.xlsx) · Excel workbook, 14 KB
- [lims\_purity\_20261106.csv](inputs/lims_purity_20261106.csv) · CSV table, 19 KB
- [lims\_reps\_20261106.csv](inputs/lims_reps_20261106.csv) · CSV table, 266 KB
- [lims\_samples\_20261106.csv](inputs/lims_samples_20261106.csv) · CSV table, 107 KB
- [lims\_tests\_20261106.csv](inputs/lims_tests_20261106.csv) · CSV table, 202 KB
- [obs\_wh.db](inputs/obs_wh.db) · SQLite database, 800 KB
- [wh\_data\_dictionary.xlsx](inputs/wh_data_dictionary.xlsx) · Excel workbook, 15 KB
- [wh\_standards.docx](inputs/wh_standards.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_seed\_lab.py](output/load_seed_lab.py) · Python code, 46 KB
- [obs\_wh.db](output/obs_wh.db) · SQLite database, 2.2 MB
- [wh\_data\_dictionary.xlsx](output/wh_data_dictionary.xlsx) · Excel workbook, 31 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The seed lab results are loaded in obs_wh, with the script and the updated data dictionary. Every one of Keith's control totals agrees. A second run on the same files changes no data. I also ran a mock December file with pending tests finished, one test newly voided, and new codes, and it loaded correctly.
>
> **What's in the warehouse**
>
> | Object | One row per | Rows |
> |---|---|---|
> | `fact_seed_test_replicate` | rep of a count test | 10,518 |
> | `fact_seed_purity_test` | purity test | 549 |
> | `vw_seed_test` (Raul's view) | count test | 2,560 |
> | `vw_lot_on_hand_germination` (Shirley's view) | lot on hand at October 31 | 380 |
>
> There are also four small dimensions (sample, test type, treatment, analyst) and a reporting view for each fact. Lots, varieties, facilities and dates use the existing tables. The only change to those is nine added lots, covered below.
>
> **Before you use it**
> - **Filter on `is_reportable = 1`:** The facts and `vw_seed_test` hold 59 void tests and 107 tests replaced by a retest, all flagged. Shirley's view already leaves them out.
> - **Rep spread:** Sweet corn germ went from 8 x 50 to 4 x 100 in September 2024. The average spread on reportable tests is 9.5 points before and 5.2 after. Much of that comes from the rep size and number, so don't model it as a change in the seed.
> - **Tetrazolium (TZ):** "Normal" means viable seeds for this test, so filter by test code before averaging.
> - **Treatment:** Samples from before January 16, 2024 show Unknown, not Untreated, because the old system didn't record it.
>
> **Shirley's view**
> - Seven lots (106,388 lb) have a blank germ. All seven have a germ test pending.
> - For 16 lots, the latest germ was read after October 31.
>
> **Needs follow-up**
> - **Lots missing from the lot master:** Nine lots with lab results weren't in it, so I added them as inferred, per Julia's standards. Three are new November blends. Six are stock lots tested between March 2024 and March 2026 that never reached it: S240004, S240006, S250009, S250011, S250012 and S260007. Someone should check those with ERP.
> - **Pending lot:** N260247 will be added once its test is read.
>
> **Running it**
> - Put the script, `obs_wh.db`, the four extracts and the layout workbook in one folder. In December, change the four file names at the top.
> - If Keith updates the Control totals sheet, the script checks against it. If not, it still runs and says so in the log.
> - It stops and changes nothing if a file breaks the layout, or if rows already loaded are missing from it.
>
> **Dates and name to check:** My computer's clock reads December 11, so the load log in this copy does too; your own run will stamp the right time. I dated the dictionary entries November 9 under Malia's name; change them if the release date differs.
>
> Files are in /work/output:
> - obs_wh.db
> - load_seed_lab.py
> - wh_data_dictionary.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script rebuilds the delivered database exactly, totals match the lab's, repeat and simulated December runs work, both requested views give correct figures, and the dictionary covers every new table and column.
- **Nothing** (counts). I ran the script on the original database: it matched the delivered one, agreed with the lab's totals, and changed no data when repeated. Both requested views are right, and the dictionary covers every new table and column.
- **Nothing**. I rebuilt the database from the original files and it matched. Totals agree with the lab's, both requested views are right, a repeat run changes no data, and a mock December file loaded correctly. The dictionary is complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The seed lab results are loaded completely and match the lab's own totals. Both requested views give correct figures, the script reruns safely and handled a simulated December file, and the dictionary covers every new table, view and column. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | The load script runs cleanly, matches every lab control total, changes no data on a second run, and follows the house standards closely. | The load script rebuilds the delivered tables exactly, changes no data when run twice, and matches every one of the lab's control totals. | The load reruns cleanly, matches every lab control total, and follows the house standards down to inferred lots, retired codes and variety versions. |
| What holds it back | The script is long, and code lists are typed into it, so new lab codes mean editing more than the file names. | No covering note tells Raul about nine added lots, seven lots without a germ, or germs read after month-end; he must find these himself. | No short cover note points Raul to the nine inferred lots or the seven on-hand lots with no germination result. |
| Why this grade | I ran the script on the original database and it reproduced the delivered row counts. Both requested views are right, voids are flagged, and the dictionary lists every column. Most professionals would miss some of these rules. | I reran the script, recalculated both requested views and simulated a December load; everything matched. It handles retired codes, voids, retests, missing lots and variety versions correctly, with a full dictionary. Most professionals would miss something here. | I ran the script on the original database: it reproduced the delivered tables, changed no data on a second run, and handled a simulated December file. Both requested views are right, and the dictionary matches every column. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the script on the original files: it rebuilt the same database, matched the lab's totals, and changed no results on a second run. Both requested views are right. The miscounted void tests in the message affect nothing.
- **Nothing** (counts). The script runs cleanly on the original database, reproduces the delivered tables, and changes no data when repeated. Both requested views and the dictionary are right. The message's miscounted void tests affect nothing, because every test is flagged correctly.
- **Nothing**. The script rebuilt the same data, repeated cleanly and handled a trial December file. Both views matched an independent recalculation, and the dictionary is complete. The one miscounted figure in the message changes nothing anyone would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the view of count tests holds 59 void (thrown-out) tests. It holds 52; the other 7 are purity tests, kept in a separate table and view. The void flags and the advice to filter on them are correct. *(fact or figure)*

The verdict: The database, load script and data dictionary do what was asked: every lab control total matches, a repeat run changes no data, and both requested views are correct. The only fault is one miscounted figure in the covering message, which does no harm.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | The script reruns cleanly, matches every lab control total, follows the house standards closely, and undoes everything if a check fails. | The load script runs cleanly, matches every lab control total, changes no seed data on a second run, and follows the warehouse standards closely. | The load script rebuilds the delivered tables exactly, changes no data on a second run, and matches every lab control total. |
| What holds it back | The message says the count-test view holds 59 void tests; it holds 52, and the other seven are purity tests. | The message puts 59 void tests in the count-test view when it holds 52; the other seven are purity tests. | The message miscounts void tests in the count-test view, saying 59 when it holds 52, and packs in a lot of detail. |
| Why this grade | I ran the script on the original database and it loaded everything correctly; a second run changed no data. Both requested views work, odd lots are flagged for follow-up, and the only error is one harmless miscount in the message. | I ran the script and everything requested loaded correctly and can be repeated next month. It also warns about traps that would mislead the storage models. The only confirmed error is a harmless miscount in the message. | Everything requested is there and works when run. It follows the house standards closely, handles old codes, retests and missing lots correctly, and warns users about real traps. The only error found is one harmless miscount in the message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 2,560 count tests from the CSVs in pandas and compared them with vw\_seed\_test: percent normal, high-low spread, read date, test code, and void and reportable flags all match
- Keith's 11 control totals: the load log shows all agreed, and row counts, seeds and weights match the files
- Ran the script on a clean copy of inputs/obs\_wh.db: every table and view matches the delivered database except the run time in the load log
- Second run on the same files: all dimensions, facts and views unchanged; only load log rows added
- Mock December run (pending tests finished, one new void, a new retest, new analyst, new treatment, new lot) with only the file names changed: loaded correctly, and only changed rows took the new load\_id
- Older files run after that: the load stopped and rolled back as described
- Variety version on the read date: all rows fall inside eff\_from to eff\_to and match the lot's variety; QC samples use -2
- Shirley's view: 380 lots and 3,527,050 lb, latest reportable SG matches my own pick for every lot; 7 blanks (106,388 lb), all with SG pending; 16 read after October 31
- Inferred lots: nine added with the right variety, crop year and type; N260247 is the only lot held back
- Sweet corn spread on reportable tests: 9.53 points at 8 x 50 and 5.19 at 4 x 100, matching the message
- Existing tables unchanged apart from the nine lots; foreign key and integrity checks clean
- Data dictionary: every column name, order, nullability and row count matches the database; original rows kept; change log present
- Void count by object: 52 in fact\_seed\_test\_replicate and vw\_seed\_test, 7 in fact\_seed\_purity\_test

Inspector 2:

- Ran the script on a clean copy of inputs/obs\_wh.db: it builds and loads, and every table and view matches the submitted obs\_wh.db except for run\_at in the load log
- Ran it again on the same files: 0 inserted and 0 updated; only 9 log rows were added
- Compared the original and submitted databases: existing tables are unchanged except for 9 inferred lots and 9 log rows; integrity\_check and foreign\_key\_check are clean
- Recalculated vw\_seed\_test in pandas: all 2,560 tests present; normal %, dead % and high-low spread all match
- Recalculated vw\_lot\_on\_hand\_germination: 380 lots and 3,527,050 lb; latest reportable germ, test number and pounds match for every lot; 7 blanks (106,388 lb), all with SG pending; 16 germs read after Oct 31
- Checked that each test joins to the variety version in effect on its read date: 0 mismatches; sample variety codes agree with lot varieties
- Checked the 9 inferred lots and the pending-only lot N260247: lots, variety, crop year and lot type are correct
- Control totals: row counts, F/V/P status, seeds, normals and purity weights all agree with Keith's sheet
- Sweet corn spread before and after the change to 4 x 100: 9.53 and 5.19 points, as stated
- Mock December files with pending tests finished, one new void, one newly superseded, and a new analyst and treatment code: loaded correctly; N260247 was added
- Partial tests file: the load stopped and made no changes
- Data dictionary against the database: every new table, view and column is listed in order with the right types and row counts; change log entries are present
- Counted void tests by object: 52 in vw\_seed\_test and 7 in the purity fact

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Two facts at different grains are needed: one row per replicate for count tests (SG, CT, AA, TZ; key test\_no + rep) and one row per purity test (weights; key test\_no). Standards section 4 forbids mixing grains or units and forbids stored percentages.
   - The work **agrees**
2. Replicate fact holds 10,518 rows from 2,560 count tests, sum of seeds 909,297, sum of normal 810,206. Purity fact holds 549 rows, sum of pure\_g 168,813.771 and init\_wt\_g 169,282.758. All tie to the Control totals sheet.
   - The work **agrees**
3. Of 3,159 tests, 3,109 load (3,050 final, 59 void and flagged) and 50 pending are skipped. Voids account for 214 replicate rows and 7 purity rows. A further 107 final tests are not reportable because a retest replaced them.
   - The work **agrees**
4. Nine inferred lots are added to dim\_seed\_lot: B260041, B260042, B260044, S240004, S240006, S250009, S250011, S250012, S260007. N260247 has only a pending test, so no fact row needs it yet. Lab check (QC) samples use key -2 for lot and variety: 372 replicate rows.
   - The work **agrees**
5. Variety joins to the dim\_variety version in effect on read\_date, found through the lot's variety\_id. 2,830 replicate rows and 173 purity rows land on a version that is not current. For 20 loaded tests the version on the read date differs from the version on the sample's received date.
   - The work **agrees**
6. Retired codes map WG to SG and CD to CT (2,200 replicate rows), leaving 1,987 SG, 355 CT, 33 AA and 185 TZ tests. Old site codes map to the same four facilities. Blank treatment (before 16 Jan 2024) is Unknown, key -1: 2,340 replicate rows and 146 purity rows, including QC.
   - The work **agrees**
7. The lot view has 380 rows at 2026-10-31 totalling 3,527,050 lb, 373 with a germ and 7 blank (B260022, B260025, B260031, B260033, B260037, N260236, N260242). Example: P250256, 12,257 lb, test T044640 read 2026-09-23, 338/398 = 84.92% normal. The count-test view has 2,560 rows if voids are kept with a flag, 2,508 if they are left out; T044640 has a rep spread of 12.0 points.
   - The work **agrees**
8. A second run on the same files adds and changes no dimension or fact rows, writes new etl\_load\_log rows only, and the first run uses load\_id 2122 (highest existing is 2121). Existing receipt and inventory rows stay at 860 and 11,991.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
