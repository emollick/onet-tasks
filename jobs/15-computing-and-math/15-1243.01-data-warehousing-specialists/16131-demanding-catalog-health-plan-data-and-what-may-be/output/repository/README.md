# BDW metadata repository

Meets section D.4 of Exhibit D, SA-2023-041. Holds releases 26.04 and 26.05.

## Run it

    python build_repository.py RELEASE_FOLDER

Needs Python 3.10 or later, pandas and openpyxl.

**For 26.06:** put the new files in the same folder as the old ones, let the new catalog export, field list and job control replace the old copies, and run the same command. 26.04 and 26.05 stay. They also stay if the folder holds only 26.06. Keep the steward register in the folder either way.

The same files give the same repository, byte for byte. If something is missing the program says what, and leaves the repository as it was.

## What is here

| File | What it is |
|---|---|
| `build_repository.py` | The program. It reads the release files and writes the repository. |
| `bdw_metadata.sqlite` | The repository. Opens in any SQLite viewer. |
| `review_decisions.xlsx` | What people decided, which no release file says: the D.5 decisions and reasons, class rules, what counts as substance use disorder (SUD), findings on approvals, proposed definitions, open items. Change decisions here, not in the program. |

## Where to look in the repository

| D.4 | Table or view |
|---|---|
| (a) tables, views, columns, types | `db_object`, `db_column` |
| (b) what each column is made from, back to the first file | `lineage_step` (one step), `lineage_origin` (all the way), `row_rule`, `program`, `job` |
| (c) name, definition, steward | `definition` |
| (d) class, what set it, approval | `column_class`, `approval`, `approval_status` |
| (e) fields, columns behind them, decisions | `file_field`, `file_finding`, `file_recipient`; view `v_field_lineage` |
| (f) changes from the release before | `change`, `ticket` |

`check_result` lists what the program could not settle. Read it after every run. Start with `v_column` and `v_decisions` for a quick look.

## How it decides

- **Lineage** comes from the SQL script. Only programs that a job runs count, so v3 of the stop-loss load and the 2024 benchmark load are recorded but marked as not running.
- **Class** is the highest class of anything a column is made from. The steward register can raise it. Only an approval that still fits can lower it. Columns on the way in start from the `class_rules` sheet.
- **Approvals** are compared with the oldest release here that has them. If the column is made differently now, the approval is marked Lapsed. Nothing before 26.04 can be compared.
- **Decisions** carry forward to a new release only if the field is still made the same way. Otherwise the field reads NOT DECIDED until someone fills it in. When the 26.05 changes go in, those fields will need a fresh decision, and the program will list them.
- **No live data.** From the column profile only counts and patterns are kept, never the values. Examples are made up.
- **No other client's terms.** The rows of the client table and the plan table are left out, because they name every Tortue client. Their columns are recorded. Which tables to leave out is set in `class_rules`.

## Limits

- The 26.04 decisions were made in May 2026, after those files had gone. They show what should have changed, not what was decided at the time.
- Column counts are from the test run of May 10 and cover all groups, not only 4170.
- The program reads the kind of SQL in these scripts. A statement it cannot read is listed in `check_result` under "Script read in full", and the fields behind it lose their decisions.
- The package has no reference values for 26.04, so those of 26.05 are used for both.
- The staging tables and internal views have no steward entries. Their names and definitions are marked "Same as" another column, or "Proposed" until a steward confirms them.
- The release files name the BenTrak and COBRA files only. The other source files are described, not named.
