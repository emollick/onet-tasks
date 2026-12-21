# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QLab\_LAB\_RESULT\_design.docx

[Open the file](output/QLab_LAB_RESULT_design.docx) · Word document, 147 KB

For Virginia Mason and Gabriel Ruiz to sign. The work fits the window on Sunday 14 June, the standby limit and the disks we have, and needs no new licence. Every change to the QLAB schema is on Corvane’s supported list. Four things come out differently from how they were put: the warehouse cannot be partitioned, the temp table goes, running the feed every ten minutes would make the drift worse, and the monthly job has to delete rows because no month can be dropped whole.

##### Decisions needed from Virginia

|     | **Decision**                          | **What I recommend**                                                                                                                                                                    | **With**                                                       | **By**                  |
|-----|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|-------------------------|
| 1   | Remove expired results at the cutover | Remove **403,455,668** and keep **121,746,789** (counts through 30 April). The old table stays, read-only, for two weeks. Dropping it on 28 June is the one step that cannot be undone. | Judith Nguyen releases; Nadia Nelson confirms the held results | 5 June; drop by 26 June |
| 2   | Warehouse copy without partitions     | QWH runs Standard Edition 2, which cannot have the Partitioning option, and no licence spend is approved. Keep one ordinary table, a quarter of its present size.                       | Ravi Anderson                                                  | 29 May                  |
| 3   | Feed every ten minutes                | **No.** Over the same seven months it would have lost about 40,000 late rows instead of 12,360. Leave it hourly until 14 June, then replace it with a change log.                       | Igor Welch                                                     | Now                     |
| 4   | Certificate temp table                | Drop it. Send the sample ids as an array in the same call. The service can change over on any day after the database does.                                                              | Gabriel                                                        | 29 May                  |
| 5   | Monthly hold check                    | The monthly job does not start until Records has confirmed the hold register for that month. For the first run, Sunday 5 July, that means 1 to 4 July.                                  | Judith Nguyen                                                  | 26 June                 |
| 6   | Held results can still be changed     | QLab lets a user cancel or edit a held result and we may not change its code. Ask Nadia for a written instruction to the lab, and to see the result of script 07 before the cutover.    | Nadia Nelson                                                   | 5 June                  |
| 7   | Arsenic by ICP1; TNTC plate counts    | ICP1 reports arsenic as \<5 ppm and the limit is 3. The lab must say what stands behind 72 approved results, and whether TNTC counts as over the limit.                                 | Laboratory                                                     | Not tied to 14 June     |
| 8   | Go or no-go                           | You decide at 10:20 on the day, 11:30 at the latest. If we back out, the next window is 13 September.                                                                                   | Gabriel, Igor, Juan Tidwell                                    | 14 June                 |

Nothing here has been run on an Oracle database. Section 6 says what was checked, what was not, and what Gabriel has to prove on QLABT before you decide.

##### Signatures

| **Name**       | **Signature** | **Date** |
|----------------|---------------|----------|
| Virginia Mason |               |          |
| Gabriel Ruiz   |               |          |

#### 1. Partitions and disposal

##### What stays and what goes on 14 June

RS-114 rev 6 counts from the month of entry and keeps a result through the end of the last full month. On 14 June that removes process control results entered through April 2025, plant quality through May 2023 and environmental through May 2021. Certificate, USP and exploration results all stay.

Table 1. Results by program, from the counts through 30 April 2026

| **Program**             | **In QLab now** | **Goes**        | **Stays**       | **of which USP campaign only** | **of which legal hold only** |
|-------------------------|-----------------|-----------------|-----------------|--------------------------------|------------------------------|
| PC process control      | 505,810,800     | 396,228,240     | 109,582,560     | 18,848,880                     | 10,572,840                   |
| QC plant quality        | 14,248,079      | 7,094,365       | 7,153,714       | 266,091                        | 73,268                       |
| EN environmental        | 511,806         | 133,063         | 378,743         | 0                              | 0                            |
| CR certificate release  | 2,630,820       | 0               | 2,630,820       | 0                              | 0                            |
| US USP, food contact    | 503,503         | 0               | 503,503         | 0                              | 0                            |
| XP exploration, R and D | 1,497,449       | 0               | 1,497,449       | 0                              | 0                            |
| **All**                 | **525,202,457** | **403,455,668** | **121,746,789** | **19,114,971**                 | **10,646,108**               |

The last two columns are rows that are past their own period and stay only for that reason. A row that qualifies for both (582,518) is counted under USP. The hold names 11,546,434 results in all, every program, Line 3 from April to September 2023 and Line 2 for July and August 2023. About 10.1 million more results will have been entered by 14 June. They all stay, so the new table starts with about **131.8 million rows**.

Figure 1. Every old month holds results that must stay, so no month can simply be dropped

(picture: Stacked bars of results by month entered, showing for each month the results that go and those that stay by reason)

##### The design

LAB_RESULT is rebuilt with one partition per calendar month of ENTERED_DT. That is the column RS-114 counts from, it is never empty and never changed, and three of the slow statements filter on it. Oracle adds each new month by itself (interval partitioning), so a loader cannot fail for want of a partition. Names, columns, order and constraints come out as they are now, which Corvane requires (SB-84-017, section 2).

Table 2. What was considered and why it was not used

| **Alternative**                         | **Why not**                                                                                                                                                        |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Partition or sub-partition by program   | Program is on SAMPLE, not on LAB_RESULT. Corvane allows no added column, not even a virtual one.                                                                   |
| Use SOURCE_CODE in its place            | It says where a reading came from, not what it was for. 22.8 million online readings taken in USP campaigns have to stay 120 months.                               |
| Partition by reference to SAMPLE        | Oracle needs a key that is not deferrable. Corvane’s is deferrable because the loader posts results before their headers, and it may not be changed.               |
| Partition by SAMPLE_ID or RESULT_ID     | Labels are not in date order, so the ids say nothing about age.                                                                                                    |
| Drop or truncate the month              | Takes the certificate, USP, exploration and held results with it.                                                                                                  |
| Move the partition with a row filter    | The filter cannot look at another table, and the rule needs the sample header.                                                                                     |
| Swap in a table of kept rows (exchange) | An edit or cancellation made between the copy and the swap would be lost, and the swap leaves no trace in the change log, so the warehouse would never hear of it. |

##### The monthly job

The rule is written once, as a view (script 02) over a rule table, a hold table and the sample header as it stands that day. The cutover copy and the monthly job both read it. A result with no header, or with a program that RS-114 does not list, always stays.

- **When.** First Sunday of the month, 05:00, after the backup. It stops with an error unless Records has confirmed the hold register for that month.

- **How.** It deletes by day of entry, so the loaders and the client carry on, every index stays usable and any sample can be opened. An old sample with nothing left shows “results archived”, as Corvane intends.

- **How much.** The run on 5 July would remove 5,930,873 rows: 5,770,260 PC, 152,811 QC and 7,802 EN. I assume 2,400 bytes of redo per row, about 14 GB. Held to 1.5 MB/s for the whole database, that takes about four hours.

- **Record.** One line per program and month with rows removed, rows that stayed and why, the date and the person’s name (RS-114 section 6). The cutover writes the same record.

- **Space.** Deleting leaves about 1.4 GB empty in that month’s partition. Script 24 gives it back, online. It is optional until Gabriel has shown that the warehouse refresh survives it.

##### The warehouse copy

Standard Edition 2 has no Partitioning, and the option is sold only with Enterprise Edition. The copy stays one table. It shrinks from 525 to about 132 million rows, gets an index on ENTERED_DT for date ranges, and follows the disposal by itself because the job’s deletes reach it through the change log. That also brings it under RS-114, which has named warehouse copies since rev 6. QLABT holds a full copy as well: scripts 10 to 30 clear it during the rehearsal.

#### 2. Indexes and the numeric search

##### Why the searches are slow

QLab’s logon trigger makes every session compare text without regard to case. A plain index on a text column cannot serve such a comparison, so Oracle reads the whole table: 5.6 million blocks and about 3½ minutes each time. That is why LAB_RESULT_IX2, LAB_RESULT_IX5, SAMPLE_IX1 and SAMPLE_XU1 show no use in the week, although they look right. Corvane does not allow the trigger to be switched off. The cure is to index NLSSORT(column,'NLS_SORT=BINARY_CI'), which is the form Oracle compares. Corvane supports function-based indexes, and the vendor’s statements use them unchanged.

Table 3. Existing indexes

| **Index**                                 | **GB** | **Used in week** | **Verdict**                                                          |
|-------------------------------------------|--------|------------------|----------------------------------------------------------------------|
| LAB_RESULT_PK (RESULT_ID)                 | 11.3   | 41,207           | Stays. Corvane requires it                                           |
| LAB_RESULT_IX1 (SAMPLE_ID)                | 10.7   | 9,014,772        | Stays. Corvane requires it. Not partitioned, see below               |
| LAB_RESULT_IX2 (ANALYTE_CODE, ENTERED_DT) | 16.4   | 0                | **Goes.** Replaced by TCM_LR_TREND                                   |
| LAB_RESULT_IX3 (MODIFIED_DT)              | 12.7   | 168              | **Goes.** Only the old feed used it                                  |
| LAB_RESULT_IX4 (BATCH_ID)                 | 9.1    | 1,127            | Stays as TCM_LR_BATCH, so that the name cannot clash with Corvane’s  |
| LAB_RESULT_IX5 (STATUS)                   | 9.4    | 0                | **Goes.** Replaced by TCM_LR_STATUS                                  |
| SAMPLE_XU1 (UPPER(LOT_NO))                | small  | 0                | **Goes.** Replaced by TCM_SM_LOT                                     |
| SAMPLE_PK, SAMPLE_NO_UK, IX1, IX2         | small  | 8,871,305 (PK)   | Stay. Corvane requires them, SAMPLE_IX1 too although nothing uses it |

Table 4. Each statement in the workload after the change. “After” figures are estimates

| **No.** | **Statement**  | **Runs in week** | **Blocks now** | **Index**                                                                                     | **Blocks after**         |
|---------|----------------|------------------|----------------|-----------------------------------------------------------------------------------------------|--------------------------|
| 1       | Certificate    | 4,212            | 2,906          | IX1, one shared statement, no hard parse                                                      | about the same           |
| 2       | Result grid    | 288,066          | 19             | IX1, **not partitioned**: a local one would be looked up in 82 partitions, 160 blocks or more | 19 or fewer              |
| 3       | Trend chart    | 1,964            | 5,642,880      | TCM_LR_TREND (local) and TCM_SM_LINE; neither table is read                                   | 3,000; at most 30,000    |
| 4       | Numeric search | 312              | 5,641,904      | TCM_LR_TREND, with the numeric rule run on the index                                          | 8,000 per month searched |
| 5       | Lot search     | 23,418           | 61,512         | TCM_SM_LOT                                                                                    | under 20                 |
| 6       | Pending list   | 1,183            | 5,641,377      | TCM_LR_STATUS (local): 45 days is 2 or 3 partitions                                           | a few hundred            |
| 7       | Warehouse feed | 168              | 11,870         | None. Replaced by the change log                                                              | n/a                      |
| 8       | Batch review   | 1,127            | 58             | TCM_LR_BATCH, not partitioned                                                                 | about the same           |
| 9       | Loader inserts | 11,240           | 5,310          | Five indexes in place of six, plus one change log row per result                              | about the same           |

- **Partitioned or not.** Statements that give a date get a local index. Statements 1, 2 and 8 give none, so theirs stay in one piece.

- **Why the trend index is wide.** It carries SAMPLE_ID, VALUE_TEXT and INSTRUMENT_CODE. Without them Oracle would fetch some 130,000 rows one at a time to draw one chart, which is slower than reading the partitions.

- **Pending list.** The index needs statistics that show how rare P is. Script 14 gathers them. Without them statement 6 stays slow.

##### The numeric rule

The search fails with ORA-01722 (74 of 312 runs) because TO_NUMBER meets text such as \<10 or 88,3. The rule in script 03 reads the text first. It is a view and not an indexed function, because an invalid function behind an index would stop the loader.

- 88.1, .05 and 1.2E+03 are numbers. Spaces at the ends are ignored.

- A comma followed by exactly three digits marks thousands (1,473 from VIS1). With one, two or more than three it is a decimal comma (88,3: all 333 results from PSD2 are written that way). In a % analyte, three digits after a comma are refused.

- \<10 and \>2,000 are bounds. They are decided only when the whole range falls on one side of the limit. ND means below the detection limit. A result equal to the limit is inside it.

**trend-web has to change one statement.** The new text of statement 4 and of its twin for low limits is in script 03. The binds are the same. It returns one more column, MATCH, which reads CHECK where the text cannot settle the question (\<5 in a search above 3), so no such result is left out in silence. Until it changes, the old text goes on failing with ORA-01722. Statement 3 keeps its text.

Table 5. The rule run over the sample extract, 6,240 results from January to April 2026, any status

| **Analyte**              | **Results** | **Limits** | **Below** | **Above** | **Outside**  | **Cannot decide**  |
|--------------------------|-------------|------------|-----------|-----------|--------------|--------------------|
| BRT brightness           | 614         | 86.0 min   | 13        |           | 13           |                    |
| MOI moisture             | 596         | 1.50 max   |           | 24        | 24           |                    |
| R325 residue             | 600         | 0.30 max   |           | 24        | 24           | 12 N/R             |
| PH                       | 529         | 6.0 to 7.5 | 2         | 16        | 18           | 5 N/R              |
| BFV viscosity            | 623         | 400 max    |           | 106       | 106          | 1 N/R              |
| P2UM finer than 2 micron | 695         | 80.0 min   | 27        |           | 27           |                    |
| TIO2                     | 493         | 1.60 max   |           | 10        | 10           |                    |
| FE2O3                    | 478         | 0.90 max   |           | 10        | 10           |                    |
| AS arsenic               | 355         | 3 max      |           | 19        | 19           | 82 reported as \<5 |
| PB lead                  | 302         | 10 max     |           | 12        | 12           |                    |
| TPC plate count          | 263         | 1000 max   |           | 14        | 14           | 3 TNTC             |
| SOL slurry solids        | 249         | none       |           |           | no limit set | 3 N/R              |
| **All**                  | **5,797**   |            | **42**    | **235**   | **277**      | **106**            |

The other 443 results belong to text analytes (COLR, ECOL, SCRN) and are never read as numbers; screen 325 is not a measurement. TMP has no limits and no results in the extract. The extract is a sample, so these are not plant totals. Of the 277 outside, 255 are approved. Three points for the lab:

- **Arsenic on ICP1.** 82 of its 85 results read \<5 against a limit of 3, so they can show neither pass nor fail. 72 are approved. ICP2 reports down to 1 and has no such results.

- **TNTC** (too numerous to count) has no number in it, so I do not count it as outside. If the lab says it means over the limit, TPC becomes 17 and the total 280. All three are approved.

- **E. coli.** One result reads PRESENT and is approved: RESULT_ID 692528744, 11 January 2026. No numeric rule would ever find it.

#### 3. Certificate interface

The draft cannot go live. In the service it would print certificates with no lines, for three separate reasons, and the usual repair would be worse.

Table 6. Faults in the draft

| **Fault**                                                                   | **What happens**                                                                                                                       |
|-----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| addSamples and openCertificate each take their own connection from the pool | A temp table belongs to one session. The second connection is normally another session and sees an empty table.                        |
| Auto-commit is not set, so it is on                                         | The insert commits at once, and ON COMMIT DELETE ROWS empties the table.                                                               |
| log_print commits, before the cursor is opened                              | The table is emptied even when the first two faults are repaired. It is Corvane’s code and may not be changed.                         |
| Changing it to ON COMMIT PRESERVE ROWS                                      | The rows stay in the pooled session. The next certificate on that connection prints **another customer’s samples as well as its own**. |
| No package specification, no grants, and a changed parameter list           | The service and the database would have to change over in the same minute.                                                             |

**What replaces it** (script 05 and CoaRequestDao.java). The service sends the ids as an array in the call that opens the cursor: one call, one connection, nothing left in the session. The commit inside log_print does no harm, because the list is in memory. The rows come in the order given, a repeated id prints once, and the limit of 2,500 samples is enforced (the present list of ids fails above 1,000). One shared statement replaces the 4,120 different ones parsed last week, and text from outside no longer becomes part of the SQL.

The new procedure, open_certificate_ids, stands beside the old one, so the service can change over on any day after script 05. Script 32 removes the old one later. application.yml does not change.

Gabriel: your note says the draft works from SQL\*Plus. As written in Part C, the commit in log_print should empty the table there too. Please check which version you ran.

#### 4. Warehouse feed

##### What went wrong

Ravi’s comparison covers results entered from 1 October 2025 to 30 April 2026 and lists 15,722 differences. Each one has a cause.

Table 7. Causes of the drift

| **Cause**                                                                                                                                                                                                    | **Rows**   | **Evidence**                                                                                                                                   |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **Batch committed after the feed had passed its time.** The loader stamps each row as it goes and commits at the end. The feed cannot see uncommitted rows, moves its marker past them and never looks back. | 12,360     | All 12,360 were stamped before a feed run and committed after it. 9,568 are from 199 instrument batches, 2,792 from all 7 historian backfills. |
| **The hour that came twice.** Clocks went back on 2 November 2025. Readings stamped 01:00 to 01:15 the second time were older than the marker left by the first 01:15 run.                                   | 2,160      | Online readings from 4 lines, all stamped 01:02 to 01:13. Run 42643 started one second after run 42642 and took no rows.                       |
| **Recalculation.** recalc changes the value but not MODIFIED_DT, so the feed is never told.                                                                                                                  | 939        | 286 + 174 + 341 + 138, exactly the four runs in the lab notebook. Each kept its old value in QWH.                                              |
| **Cancellation.** cancel_result deletes the row. The feed has no delete step.                                                                                                                                | 263        | All hand entries. Gabriel can confirm them against CANCEL_LOG.                                                                                 |
| **All**                                                                                                                                                                                                      | **15,722** | **14,520 missing, 939 different, 263 left over**                                                                                               |

##### Should the feed run every ten minutes? No

A batch loses rows when a run falls between its first stamp and its commit. The average batch is open for 11 minutes and a backfill for nearly 3 hours, so six times as many runs catch far more of them. I replayed the 1,005 logged batches. At one run an hour the replay loses 12,330 rows, close to the real 12,360. At one every ten minutes it loses **39,600 to 40,700**, depending on the minute it starts, from about 765 batches instead of 206. Recalculations and cancellations would be missed exactly as now.

Nor is it enough to read a few hours back each time. That would catch late commits and the repeated hour, but not the recalculations or the cancellations.

##### Putting the warehouse right

Load the copy again, whole, from the new QLab table on the afternoon of 14 June (script 20, about 2 hours outside the window). Patching the 15,722 rows would leave whatever drifted before October and since 4 May, which nobody has compared. The reload repairs all of it and leaves out the expired results. Until then, take any figure that depends on these rows from QLab.

**One thing first.** For a cancelled result, the warehouse row is the only copy left. If any were cancelled inside the legal hold, dropping the old warehouse copy would destroy them. Script 07 finds them and keeps them, and it has to run before 14 June. Nadia should see its result even if it is zero, since she has asked for confirmation that nothing has been removed since 12 March.

##### What replaces the feed

A materialized view log on LAB_RESULT, which Corvane supports, and a read-only materialized view in QWH that refreshes from it over the present link. Both are included in the editions we have. Oracle writes the key of every insert, update and delete into the log in the same transaction. The refresh takes what is in the log, whatever its time stamp. So a late batch arrives with the next refresh, a recalculation and a cancellation are logged like anything else, the repeated hour has no effect, and the monthly disposal follows by itself.

- Reports keep the name LAB_RESULT_COPY, which becomes a view on the new table. The old feed job, package and staging table go on 28 June, and so does the 12.7 GB index they needed.

- It stays hourly. From then on the interval decides only how fresh the data is, and can be shortened if somebody needs that.

- A missed refresh loses nothing: the log waits. Watch its size if the warehouse is down for days.

- Every Sunday a job compares row counts and check sums by month on both sides, and fails if one differs (script 21).

#### 5. Cutover, Sunday 14 June

The kept rows are copied to a new table, proved equal, and the two tables change names. Converting the table where it stands would copy all 535 million rows: 9 hours in a 6-hour window, and 118 GB with 78 free.

Table 8. Steps and times

| **Start** | **Script** | **Step**                                                                                             | **Minutes** | **Who**             |
|-----------|------------|------------------------------------------------------------------------------------------------------|-------------|---------------------|
| 06:00     | 10         | Stop the loaders and the feed. Set LAB_RESULT read-only. Count what stays and goes, with a check sum | 20          | Igor, Gabriel       |
| 06:20     | 11, 12     | Create the new table. Copy 131.8 million rows in 20 steps                                            | 57          | Gabriel             |
| 07:17     | 13         | Build five indexes                                                                                   | 87          | Gabriel             |
| 08:44     | 14         | Constraints and statistics \*                                                                        | 25          | Gabriel             |
| 09:09     | 15         | Verify every program and month against the count; held rows; indexes \*                              | 15          | Gabriel             |
| 09:24     | 16         | Swap names, create the change log, recompile QLAB \*                                                 | 15          | Gabriel             |
| 09:40     | 17         | Plans, Corvane’s qlab_check, client, certificates, a test batch posted and cancelled \*              | 40          | Gabriel, Juan, Igor |
| 10:20     |            | **Go or no-go. Start the loaders**                                                                   |             | Virginia            |
| After     | 20, 21     | Load the warehouse and compare it with QLab                                                          | 120         | Gabriel, Ravi       |

\* Allowances, not measurements. They leave 70 minutes before the last moment to decide, 11:30. Stop and back out if the copy is not finished by **08:20** or the indexes by **09:50**.

##### How the figures were worked out

Gabriel copied 7,201,719 rows in 185 seconds with 670 MB of redo, and built six indexes in 260 seconds with 972 MB. The new table has 18.3 times as many rows. My five indexes come to about 140 bytes a row against 132.5 for the present six, so index figures are raised by 6 per cent.

Table 9. Time, disk and redo

|                                                  | **Copy** | **Indexes** | **Together** | **Available**                     |
|--------------------------------------------------|----------|-------------|--------------|-----------------------------------|
| At Gabriel’s speed, minutes                      | 56       | 84          | 140          |                                   |
| Paced at 3.6 MB/s, minutes (used in the plan)    | 57       | 87          | 144          | 360 in the window                 |
| New disk space, GB                               | 11.6     | 18.5        | 30.1         | about 76 free on 14 June (78 now) |
| Redo and archived log, GB                        | 12.3     | 18.8        | 31.1         | 210 free in RECO                  |
| Time to send it to Augusta at 3.75 MB/s, minutes | 55       | 84          | 138          |                                   |

About 46 GB stays free with both tables in place. Dropping the old one on 28 June gives back 116 GB, with no new disks before 2027. The biggest sort needs about 3 GB of the 40 GB of TEMP.

##### Standby

The circuit carries 30 Mbit/s of redo, 3.75 MB/s. FORCE LOGGING is on, so every byte crosses it, and 31.1 GB takes 2 hours 18 minutes **however fast we copy**. Gabriel’s serial run made 3.6 to 3.7 MB/s, just under that. Four parallel processes would finish sooner in Macon and leave Augusta over 100 minutes behind, against a limit of 30 that DR-02 applies to planned work too.

Figure 2. How far behind the standby would fall

(picture: Line chart: with four parallel processes the standby falls 103 minutes behind; serial and paced it cannot exceed 17 minutes; the limit is 30)

So the copy is serial and is paced. Before each step the script waits until no more than 1 GB is unsent and the standby is under 10 minutes behind. The largest single step, the primary key, makes 2.9 GB, so the worst case is about **17 minutes**. The normal 1.5 GB an hour should be almost nil with the plant down. If it were not, pacing would add about 20 minutes and the limit would still hold.

##### Backing out

Table 10. Ways back

| **When**                     | **How**                                                                                                                                                      | **Time**       | **What is lost**                     |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|--------------------------------------|
| Before the loaders start     | Script 90: names back, old table writable, old feed on                                                                                                       | 15 min         | Nothing. The old table was only read |
| After they start, to 28 June | Stop the loaders, which can queue for 24 hours. Script 91 brings new, changed and cancelled results into the old table and proves it, then 90, and 92 on QWH | about 1½ hours | Nothing                              |
| After 28 June                | None. Restore from backup only                                                                                                                               |                |                                      |

The old table has to be gone by 15 July in any case. RS-114 allows 45 days, and the April 2025 process control results expired on 1 June. The recycle bin is on, so script 30 drops with PURGE; otherwise the expired results would stay on disk under another name.

#### 6. Rehearsal and limits of this design

##### What was checked and what was not

- The disposal view and the numeric rule were run from the scripts on a PostgreSQL copy with your files, with Oracle functions replaced by equivalents. They gave the figures in Tables 1 and 5. The Java compiles against stand-ins for the Oracle driver and Spring.

- No script has been run on Oracle. Gabriel should expect to correct a few lines on the first pass.

- “After” block counts, constraint and statistics times, and 2,400 bytes of redo per deleted row are my estimates.

- The files do not give the trend-web account (script 03 asks for it), the name of the merge job on QWH, the specification of TCM_COA_PKG, or who reads QWH. Corvane’s qlab_check.sql was not among them.

Table 11. What Gabriel has to prove on QLABT

| **Test**                                                                                   | **Pass**                                                                                                      |
|--------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Full run of 10 to 17, then 90, then again                                                  | Times within Table 8. Back-out within 15 minutes. Table 1 reproduced within 1 per cent                        |
| 91 after test batches, edits, a recalculation and a cancellation                           | Script 91 ends without a difference, then 90 puts the old table back                                          |
| Corvane’s qlab_check before and after                                                      | Same columns, order and constraint names. The new indexes must not show as extra columns                      |
| Plans in script 17                                                                         | Each statement uses the index in Table 4. Statement 3 reads neither table                                     |
| Certificates through the service: two at once, 2,500 samples, a repeated id, a pool of one | Right samples only, in order. This is the test the draft never had                                            |
| Refresh with an uncommitted batch, a recalculation, a cancellation and an old time stamp   | Each is right after one refresh (listed in script 20)                                                         |
| Disposal run for 5 July, then a refresh                                                    | Refused until holds are confirmed. Removes about 5.93 million. Redo per row noted. Warehouse equal afterwards |
| Script 24, then a refresh                                                                  | Still a fast refresh. If not, leave script 24 out                                                             |
| Pacing on QLABP before the day (script 04)                                                 | The standby lag prints as a number. QLABT has no standby, so this cannot be shown there                       |

Rehearse by 5 June, so that there is a week left to repeat what fails. Keep one thing in mind for QLab 8.5 in 2027: an upgrade may rebuild LAB_RESULT. Our indexes and the change log then have to be made again (scripts 06, 13, 16) and the warehouse reloaded (20).

##### The scripts

Table 12. Order of the scripts. The full list, with the rehearsal order, is at the top of script 00

| **Scripts** | **Where** | **When**                           | **What**                                                                                               |
|-------------|-----------|------------------------------------|--------------------------------------------------------------------------------------------------------|
| 00          | QLAB      | Any time                           | Read-only check of space, names, codes and dependants                                                  |
| 01 to 06    | QLAB      | Before the window, loaders running | Retention and hold tables, disposal view, numeric rule, pacing, certificate package, indexes on SAMPLE |
| 07          | QWH       | Before the window                  | Held results that were cancelled in QLab                                                               |
| 08          | QLAB      | Before the window                  | Monthly disposal package and its job, switched off                                                     |
| 10 to 17    | QLAB      | In the window                      | Freeze, new table, copy, indexes, constraints, verify, swap, checks                                    |
| 20, 21      | QWH       | After the loaders are running      | New warehouse feed and the weekly comparison                                                           |
| 24          | QLAB      | After each monthly run, optional   | Give back one month’s space                                                                            |
| 30, 31      | QLAB, QWH | 28 June                            | Drop the old copies and the old feed, switch the monthly job on                                        |
| 32          | QLAB      | When coa-service has changed over  | Drop the old certificate procedure                                                                     |
| 90, 91, 92  | QLAB, QWH | Only to back out                   | See Table 10                                                                                           |

## QLab\_LAB\_RESULT\_scripts.zip

[Open the file](output/QLab_LAB_RESULT_scripts.zip) · ZIP archive, 44 KB

```
00_precheck.sql  (5,360 bytes)
01_tcm_tables.sql  (5,986 bytes)
02_disposal_view.sql  (4,315 bytes)
03_numeric_rule.sql  (7,301 bytes)
04_ops_pkg.sql  (3,161 bytes)
05_certificate_pkg.sql  (5,341 bytes)
06_sample_indexes.sql  (2,015 bytes)
07_qwh_hold_check.sql  (2,104 bytes)
08_retention_pkg.sql  (10,264 bytes)
10_freeze_and_count.sql  (3,510 bytes)
11_new_table.sql  (2,645 bytes)
12_copy_kept_rows.sql  (4,014 bytes)
13_build_indexes.sql  (3,917 bytes)
14_constraints_stats.sql  (2,491 bytes)
15_verify.sql  (3,462 bytes)
16_swap.sql  (4,176 bytes)
17_checks.sql  (4,501 bytes)
20_qwh_new_feed.sql  (4,603 bytes)
21_qwh_reconcile.sql  (3,057 bytes)
24_compact_month.sql  (1,769 bytes)
30_drop_old_copy.sql  (3,119 bytes)
31_qwh_drop_old_copy.sql  (838 bytes)
32_drop_old_certificate_call.sql  (3,045 bytes)
90_backout_in_window.sql  (5,890 bytes)
91_backout_after_start.sql  (3,595 bytes)
92_qwh_backout.sql  (1,021 bytes)
CoaRequestDao.java  (2,947 bytes)
```
