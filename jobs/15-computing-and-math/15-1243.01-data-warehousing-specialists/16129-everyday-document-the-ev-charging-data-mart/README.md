# Document the EV charging data mart

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16129

> **O\*NET task:** Create supporting documentation, such as metadata and diagrams of entity relationships, business processes, and process flow.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update an outdated data dictionary to cover every table in a small charging company's data mart, and draw its entity relationship diagram for a new analyst. |
|:---|:---|
| Employer (invented) | Sepulveda Charge Partners, Los Angeles, CA |
| To hand over | Data dictionary (Excel workbook) and entity relationship diagram (PDF, 11x17) |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 21) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ops meeting, Thurs 5/14. Notes from Diane**
>
> Here: me, Fatima, Kimberly, Yasmin. Elijah for the first bit.
>
> - April statements: KTN and PLM sites went out Monday. Kimberly has the rest out by tomorrow.
> - EGR01-04 still suspended, waiting on the part. Yasmin chasing.
> - Latoya starts Tues 5/26. She takes over the host and uptime reports and will build them in Power BI straight on the mart. Good with SQL and Power BI, knows nothing about EV charging or our tables. Austin's gone, so whatever we give her has to stand on its own.
>
> **ACTION: Fatima. Mart documentation, to me by Thurs 5/21.** Two files:
>
> 1. **Data dictionary, Excel.** Austin's 2024 one has six tables and half the names have changed since. Bring it up to date as of the 5/12 schema dump: every table, every column. Keep his tabs and headings, they work. Plain English please. She should be able to read what a number is and how we get to it without opening the load script. The old backup table only needs a line saying don't use it.
>
> 2. **ERD, PDF.** All the live tables, their keys, how they join and which side is the many. She wants to print it on 11x17 and pin it up, so it has to be readable at that size. One page if it fits, split it by area if it doesn't.
>
> Elijah will use the dictionary too, for the statement and utility bill tables.
>
> In the folder: schema dump and column profile (both 5/12), load script, Austin's handover notes, the code lists, the 2024 dictionary, and the email from Kimberly and Yasmin on what the statement and uptime words mean.
>
> If you spot something odd in the tables, put it in the Notes column. No separate write-up, and no changes to the database for now.
>
> Have to run, landlord call at 11.
>
> Diane

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Mart handover notes - Austin.docx](inputs/Mart%20handover%20notes%20-%20Austin.docx) · Word document, 39 KB
- [RE words on the host statement.eml](inputs/RE%20words%20on%20the%20host%20statement.eml) · email, 3 KB
- [code\_lists.csv](inputs/code_lists.csv) · CSV table, 3 KB
- [load\_mart.sql](inputs/load_mart.sql) · SQL code, 11 KB
- [mart\_column\_profile\_20260512.csv](inputs/mart_column_profile_20260512.csv) · CSV table, 17 KB
- [mart\_data\_dictionary\_2024.xlsx](inputs/mart_data_dictionary_2024.xlsx) · Excel workbook, 77 KB
- [mart\_schema\_20260512.sql](inputs/mart_schema_20260512.sql) · SQL code, 26 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [mart\_data\_dictionary\_2026.xlsx](output/mart_data_dictionary_2026.xlsx) · Excel workbook, 36 KB
- [mart\_erd\_20260512.pdf](output/mart_erd_20260512.pdf) · PDF, 55 KB

mart\_erd\_20260512.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="mart_erd_20260512.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The data dictionary and ERD are done, both from the 5/12 schema dump. I worked only from the files in the folder and did not touch the database.
>
> **Data dictionary (Excel).** It keeps Austin's four tabs and headings.
> - It covers all 16 live tables and their 188 columns, plus the `v_site_current` view.
> - Notes give the old name wherever a table or column was renamed.
> - The backup table gets one line saying don't use it.
> - Session, statement and bill rows each use one made-up example, so Latoya can follow the sums down the page.
>
> **ERD (PDF).** It fits on one 11x17 page. It shows every live table, its keys and all 33 joins, with the many side marked. Dashed lines are joins the database doesn't enforce.
>
> **Odd things.** There are ten, each starting with "Odd:" in Notes, so you can filter for them. These need an answer from someone:
>
> 1. **Yasmin, suspended ports:** the uptime sum ignores port status. EGR01-04 only counts as down while a fault that counts as down is open on it; otherwise it scores 100%. Does it have one open?
> 2. **Yasmin, overlapping faults:** if an excluded fault and one of ours are open at once, the whole overlap is excluded. Is that what you want?
> 3. **Kimberly, electricity reimbursement:** the script pays on billable kWh only. Your email says kWh delivered. Which do the agreements say?
> 4. **Kimberly and Elijah, late bills:** a utility bill entered after the statement run never reaches that statement. The electricity cost is then too low, and a net host's share can be too high.
> 5. **Elijah, bill corrections:** if you correct a bill's period end date in your sheet, the mart adds a second bill and keeps the first. Corrections to the start date, bill date or file name don't carry over at all.
>
> **Please check**
> - The script that loads the lookup tables (`load_dims.py`) wasn't in the folder. Those descriptions come from Austin's notes and his 2024 dictionary.
> - "Personal data?" follows Austin's list. I also noted that `driver_key` follows one person around, so session lists by driver should be treated as personal.
>
> Files are in output/:
> - mart_data_dictionary_2026.xlsx
> - mart_erd_20260512.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | 4 minutes | 1 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every live table and column is covered, the calculations match the load script, and the one-page diagram shows the joins correctly. The remaining slips are mostly odd example values, and the privacy warning on driver IDs is written in the notes.
- **Nothing** (the middle answer). Every table and column is explained clearly, the formulas match the load script, and the one-page diagram prints at the right size. The faults are a few mismatched examples, a missing dot and one privacy label, already covered by a note.
- **Nothing**. Every table, column and join is covered, and the calculations match the load script. The slips are in sample values, one missing dot and a privacy label whose note already gives the warning. None would mislead the new analyst.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. In the dictionary's column list, change "Personal data?" from No to Yes for driver\_key in both the driver table and the sessions table, with a short matching note on the sessions row.
- **4 minutes** (counts). In the dictionary's Columns tab, change "Personal data?" from No to Yes for driver\_key in both the driver and session tables, and add a short matching note to the session row.
- **4 minutes**. In the dictionary's Columns tab, change "Personal data?" from No to Yes for the driver ID in both the driver and session tables, with a short matching note on the session row.

**Confirmed mistakes**

Mistakes that matter:

1. The driver ID number (driver\_key) is marked "No" for personal data in both tables that hold it, though one note says to treat sessions listed by driver as personal. It should say Yes, or anyone filtering on that column will miss it. *(reasoning or advice)*

Slips that would do no harm:

1. The utility bill examples are described as one made-up bill from April 2026, but the PDF file name shown belongs to a different, real bill from July 2023. It should carry the example bill's own date. *(fact or figure)*
2. The example city for a site is Van Nuys, while the examples around it give Kenmore Court, 417 S Kenmore Ave, ZIP 90020, which is in Los Angeles. The error was copied from the 2024 dictionary and appears twice. *(fact or figure)*
3. On the diagram, the line from the ports table meets the current-sites line without a dot. The legend says no dot means lines only cross, so a dot is needed. The join can still be worked out. *(layout or craft)*
4. The current-sites examples show KTN01's present version starting 2022-08-15, its opening date. That site has had several versions, so the current one must have started later. *(fact or figure)*

The verdict: The dictionary covers every live table and column, explains the calculations correctly in plain English, and the one-page diagram shows all the joins. The driver ID is wrongly marked as not personal; the other faults are small slips in examples and one missing dot.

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
| What it does best | Explains every column in plain English, with worked sums and warnings about traps such as averaging uptime or joining to the wrong site table. | Explains every calculated number in plain English with worked sums, and flags real traps in how the data loads, such as corrected bills being counted twice. | Explains every column in plain English with worked sums that add up, and flags real traps found in the load script. |
| What holds it back | The driver ID is marked as not personal data in both tables, so anyone filtering on that column would miss it. | The driver ID is marked as not personal data in both tables, so anyone filtering on that column would miss it. | Marks the driver ID as not personal data in both tables, contradicting its own note, so anyone filtering that column would miss it. |
| Why this grade | Every live table and column is covered, calculations match the load script, and a newcomer could use it unaided. The diagram fits one 11x17 page. The personal-data flag, carried over from 2024, is a quick fix. | A newcomer could build reports from this without help. It covers every live table, explains the sums, and fits a readable diagram on one page. The privacy label and a few mismatched examples are quick fixes. | The newcomer can work from it unaided: every live table and column is explained, calculations are shown, and the one-page diagram is clear. The wrong privacy flag and a few poor examples are quick fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every live table, column and join is covered, with calculations that match the load script. The faults are two wrong sample values and one missing dot on the diagram, and none would lead a reader to a wrong number or join.
- **Nothing** (counts). Every live table, column and join is covered in plain English, and the calculations match the load script. The faults are a missing dot and two mismatched sample values, which would not mislead anyone building reports.
- **Nothing**. Every table, column and join is covered accurately and explained in plain English, and the diagram fits one readable page. The faults are two odd example values and one missing dot, which would not mislead anyone.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the diagram, the line from dim\_port's site code meets the shared line into v\_site\_current with no dot. The page's own legend says no dot means lines only cross, so this real join should have one. *(layout or craft)*
2. The utility bill examples are described as one made-up bill from March to April 2026, but the example file name is dated July 22, 2023. It should carry the 2026 bill's date. *(fact or figure)*
3. The example site, Kenmore Court at 417 S Kenmore Ave, ZIP 90020, is given the city Van Nuys in both site listings. That address is in Los Angeles; the old example was carried over unchecked. *(fact or figure)*

The verdict: The dictionary covers every live table and column accurately, explains the sums in plain English and flags real oddities. The one-page diagram shows all 33 joins correctly. Only small slips remain: one missing junction dot and two mismatched example values.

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
| What it does best | Explains every column in plain words, with worked sums and warnings drawn from the load script that a newcomer would otherwise learn the hard way. | Every column is explained in plain English with its calculation, a worked example and warnings about traps, such as not averaging daily uptime. | Explains every column in plain English with worked sums and trap warnings drawn from the load script, so a newcomer can use the numbers safely. |
| What holds it back | A few example values were carried over unchecked, such as a wrong city and a mismatched bill date, and one diagram join lacks its dot. | A few example values were not checked, such as a Los Angeles address listed as Van Nuys and a 2023 file name on a 2026 bill. | A few example values were carried over unchecked, and one real join on the diagram lacks the dot its own legend requires. |
| Why this grade | Both files are complete, correct where it counts and ready to use. The new hire could build reports from them alone, and the notes catch real payment and uptime problems most would miss. The slips are cosmetic. | Both files are complete, correct where it counts and ready for a newcomer to use. It also finds real problems in how payments and uptime are calculated. The slips are cosmetic, and most professionals would deliver less. | Both files do everything asked: every table and column is explained plainly, and the diagram fits one printable page. It also finds real oddities in how uptime and statements are calculated. The slips are cosmetic. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed the schema dump and compared every column name, order, type and nullability with the Columns tab: all 188 columns in 16 live tables match, and v\_site\_current matches dim\_site.
- Compared row counts in the Tables tab with the column profile: all match.
- Compared the Joins tab with the dump's foreign keys: 33 joins, and every enforced one matches. The unenforced ones match Austin's notes.
- Compared the Codes tab with code\_lists.csv: every code and label is present and correct.
- Traced the 'How it is worked out' text for sessions, faults, port days, bills and statements against load\_mart.sql: correct, including rounding, grace minutes, end-date month and net basis.
- Recalculated the worked examples for session (212 min, 11.73, 11.09), uptime (90.00), bill (741.77) and statement (466.30, 46.63, 28.37, 65.00): all correct.
- Checked the counts quoted in Notes (void, draft, blank, failed and billable rows, holidays, bridge sites) against the profile: correct.
- Checked the ten 'Odd:' notes and the five questions in the message against the script and email: ten found, all supported.
- Checked the ERD: page is 17x11 in, all 16 live tables plus the view are shown, the backup is left out, all 33 joins are drawn with the many side right, and text is readable. One junction has no dot.
- Checked renames against Austin's list: all old names are noted.

Inspector 2:

- Compared every column in the dictionary with the 5/12 schema dump by script. All 188 columns in the 16 live tables, plus the 14 view columns, match on name, order, type and can-be-blank.
- Compared the Joins tab with the dump. All 23 foreign keys are there and correct, plus 10 unenforced joins that agree with Austin's notes, 33 in total as claimed.
- Compared the Codes tab with code\_lists.csv. Every code and label is present and no extra ones were added. Only the note wording was simplified.
- Checked the formulas for sessions, faults, port days, bills and statements against load\_mart.sql. They agree.
- Recalculated the worked examples: session 11.73 gross and 11.09 net, bill 741.77, uptime 90.00, statement basis 466.30, share 46.63, top-up 28.37, payable 65.00. All are right.
- Checked row counts, blank counts, minimums and maximums and status counts quoted in Notes against the column profile. They agree.
- Checked the 'Odd' items against the load script, including suspended ports, overlapping faults, reimbursement kWh, late bills and bill corrections. All are supported, and there are ten as claimed.
- Checked the tabs and headings against the 2024 dictionary. They are kept, with only the row-count date updated. The backup table has one do-not-use line.
- Rendered the workbook and looked at parts of it closely. I found no cut-off text.
- Measured the ERD. It is one 17x11 inch page with a smallest text size of 10 pt. I traced all 33 joins, and the many/one ends and dashed lines are right. One junction dot is missing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 16 live tables (9 dimensions, 1 bridge, 5 facts, etl\_batch) with 188 columns, matching the column profile, plus the view v\_site\_current. fact\_session\_bak\_202411 gets one do-not-use line and stays off the ERD.
   - The work **agrees**
2. Joins: 33 in all. 23 are foreign keys in the schema dump (session 6, fault 5, bill 4, statement 4, agreement 2 including the self-reference prior\_agreement\_key, site 1, bridge 1). 10 are not enforced: site\_cd in dim\_port, dim\_host\_agreement and bridge\_site\_utility; home\_site\_cd in dim\_driver; date\_key, port\_key and site\_key in fact\_port\_day; batch\_id in fact\_session, fact\_fault\_event and fact\_port\_day.
   - The work **agrees**
3. Grain: fact\_session = one session; fact\_port\_day = one port per Pacific day (key date\_key + port\_key); fact\_fault\_event = one fault; fact\_utility\_bill = one bill per utility account per period; fact\_host\_statement = one statement per site per month, with voided originals kept beside their -R1 reissue; dim\_site = one row per site version; dim\_price\_plan = one row per plan per price change.
   - The work **agrees**
4. dim\_date plays several roles: session start and end, fault opened and cleared (cleared can be blank), bill period start, period end and bill date, statement month, and port day. Port days count a session on its start date, statements on its end date.
   - The work **agrees**
5. Session money: gross\_amt = energy\_amt + idle\_amt + session\_fee\_amt; net\_amt = gross\_amt - refund\_amt - processing\_fee\_amt; idle\_minutes = plug\_minutes - charge\_minutes - grace minutes, not below 0; all money is 0 when is\_billable is false (FREE or TEST plan, or under 0.1 kWh).
   - The work **agrees**
6. uptime\_pct = 100 x (minutes\_in\_day - (minutes\_down - minutes\_excluded)) / minutes\_in\_day, on a 0-100 scale and not to be averaged; minutes\_excluded is part of minutes\_down. rev\_share\_pct and alloc\_pct are fractions.
   - The work **agrees**
7. Statement: gross\_revenue\_amt is after refunds, unlike fact\_session.gross\_amt. Basis = gross revenue (G), or gross revenue - card fees - electricity cost - reimbursement, floor 0 (N). payable\_amt = share\_amt + min\_topup\_amt + elec\_reimb\_amt + adjustment\_amt. Status V is left out of totals.
   - The work **agrees**
8. Renames carried through from the 2024 dictionary: dim\_charger to dim\_port, dim\_owner to dim\_host with their keys and IDs, energy\_kwh to kwh\_delivered, total\_amt to gross\_amt; promo\_cd removed; site\_cd no longer unique in dim\_site. Personal data flagged: contact\_name, contact\_email, driver\_ref, home\_site\_cd, cpms\_session\_id.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
