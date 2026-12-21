# Service a genetics lab's database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17708

> **O\*NET task:** Monitor database performance and perform any necessary maintenance, upgrades, or repairs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and test a monthly maintenance script that repairs a small environmental DNA lab's database, speeds up four slow screens and clears old data. |
|:---|:---|
| Employer (invented) | Tinaja Environmental Genomics, Las Vegas, NV |
| To hand over | SQL maintenance script, serviced SQLite database and short reply email |
| Time a person needs from scratch | **7 hours** (three estimates: 6, 7, 7) |
| Left for a person after the AI | **5 minutes**, so 98.8% of a person's time is saved (three judges: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Munoz <ruth@tinajagenomics.com>  
> **To:** Samir Matthews <samir@tinajagenomics.com>  
> **Date:** Monday, March 16, 2026, 8:52 AM  
> **Subject:** March service on the database
>
> Good morning Samir,
>
> I hope you got out to Red Rock on Sunday. It was perfect weather for it.
>
> Could you get the March database service ready? I'd like to run it this Saturday evening, the 21st, so please send it to me by Thursday.
>
> It needs more than the usual this month. The nightly check has been failing since your Virgin River load, and I only opened the log on Friday, so that one is on me. Hannah gets an empty page when she opens any Virgin River plate in Plate review. Four screens have also been painfully slow since Reggie's new version went in on February 23. He's on leave until April 6, so please fix the speed in the database and leave the app alone.
>
> Please send me:
>
> 1. **service_2026-03.sql**, which I can run from start to finish on the live file, same as last month's. More plates will go in before Saturday, so have it find its rows from the data and not from fixed row numbers.
> 2. **tinaja_2026-03-16_serviced.db**, last night's backup after your script has run on it.
> 3. **A short reply** I can forward to everyone. Tell us how long the four screens take before and after, timing both on your machine. List the plates and wells that went on hold too, so Hannah can look for them in the Virgin River notebooks.
>
> I've attached last night's backup, the two logs, February's script and our service sheet. The raw curves moved to the NAS on March 2, so the file should come out a good bit smaller.
>
> Thank you for looking after this. Lunch is on me Friday.
>
> Ruth

Files that came with it ([all of them as text](inputs-as-text.md)):

- [database\_service\_sheet.docx](inputs/database_service_sheet.docx) · Word document, 37 KB
- [nightly\_check.log](inputs/nightly_check.log) · log, 9 KB
- [service\_2026-02.sql](inputs/service_2026-02.sql) · SQL code, 1 KB
- [slow\_query.log](inputs/slow_query.log) · log, 68 KB
- [tinaja\_2026-03-16.db.gz](inputs/tinaja_2026-03-16.db.gz) · GZ file, 2.5 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [service\_2026-03.sql](output/service_2026-03.sql) · SQL code, 7 KB
- [tinaja\_2026-03-16\_serviced.db](output/tinaja_2026-03-16_serviced.db) · SQLite database, 9.1 MB

Covering note. The graders had it too.

> Hi Ruth,
>
> The March service is ready for Saturday. On a copy of last night's backup, `integrity_check` says ok and `foreign_key_check` returns nothing. All 60 Virgin River plates now return wells in the Plate review lookup.
>
> **What went wrong**
> - The February 21 load stopped partway and was rerun from the start, so 3,500 wells went in twice.
> - The well index was off during both loads, so it had no Virgin River wells in it. That is why Hannah's pages were empty.
>
> **What the script does**
> - It deletes the 3,500 second copies, which were identical to the first.
> - It points 333 wells at their merged extractions and puts 54 wells on hold.
> - It clears 7,734 `app_event` rows and drops `stg_vra_plates`. `stg_mb_2603` stays because its load is still open.
> - It swaps three repeat indexes for three that the slow screens need.
> - The file goes from 12.61 MB to 9.05 MB.
>
> **Screen times**
>
> I used the searches in the slow log, with both versions on my machine:
>
> | Screen | Before, typical (slowest) | After, typical (slowest) |
> |---|---|---|
> | Project board | 1.8 s (2.3 s) | 4 ms (5 ms) |
> | Site history | 0.65 s (1.1 s) | 4 ms (6 ms) |
> | ASV browser | 2.0 s (3.2 s) | 3 ms (3 ms) |
> | Freezer rack map | 1.1 s (1.3 s) | 1 ms (1 ms) |
>
> These are database times only. The lab box is slower (its log shows up to 9.9 s), but all four should still open well under 500 ms.
>
> **Wells on hold, for Hannah**
>
> Six extraction numbers are in neither the extraction table nor the merge list. Each covers the same three wells on three plates:
>
> | Extraction | Wells | Plates | Sample to check first |
> |---|---|---|---|
> | 7221 | E04, E05, E06 | VRA_220829_07, VRA_220913_08, VRA_220928_09 | VRA-22-0072 |
> | 7281 | F10, F11, F12 | VRA_221128_13, VRA_221212_14, VRA_221227_15 | VRA-23-0002 |
> | 7296 | C10, C11, C12 | VRA_230111_16, VRA_230126_17, VRA_230210_18 | VRA-23-0017 |
> | 7448 | A04, A05, A06 | VRA_231009_34, VRA_231023_35, VRA_231107_36 | VRA-23-0169 |
> | 7570 | D10, D11, D12 | VRA_240405_46, VRA_240422_47, VRA_240506_48 | VRA-24-0045 |
> | 7642 | B07, B08, B09 | VRA_240819_55, VRA_240902_56, VRA_240917_57 | VRA-24-0117 |
>
> The last column is a lead, not a match. Those are the only six Virgin River samples with no extraction, and they fit the gaps in the numbering. The notebooks need to confirm them. 23 of the 54 wells are detections, and none of the 54 will show on the plates or in exports while on hold.
>
> **Please redo after Saturday**
> - **Full exports:** the ones mboyd ran on February 27 and March 13 have no Virgin River wells in them.
> - **Site history:** detection counts for Virgin River sites have been wrong since February 21. Some were doubled, and merged tubes showed zero.
>
> **Running it on Saturday**
> - Stop the app and take a fresh copy first.
> - The script prints some failures at the start, which is expected. If it stops before "Repair committed", nothing has changed.
> - It finds its rows from the data. I tested it with an extra plate added, and it ends by listing every well it put on hold.
> - I tested on SQLite 3.45.1, and the lab box has 3.40.1. I expect no difference, but I couldn't test that version here.
> - I dated the serviced copy March 16. The live file will get Saturday's date.
>
> Files are in output/:
> - service_2026-03.sql
> - tinaja_2026-03-16_serviced.db

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | 30 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The repair script and repaired database work: a rerun passed both checks and the slow screens became fast. But the reply Ruth asked to forward, with timings and the held wells for Hannah, was never written.
  - Time the four slow screens on the old and repaired databases, then write the short reply with those times and the 54 held wells on 18 plates. (25 minutes)
- **30 minutes** (counts). The repair script runs cleanly, the repaired database passes both checks and the slow screens are now fast. But the reply Ruth asked to forward, with timings and the held wells, was never written.
  - Time the four slow screens before and after the fix, then write the short reply to forward, including the list of 54 held wells on 18 plates for Hannah. (30 minutes)
- **30 minutes**. The script runs cleanly, repairs the database and makes all four slow screens fast, and the serviced copy matches it. But the forwardable reply, one of three things asked for, was never written.
  - Write the short reply for everyone: time the four slow screens before and after on one machine, and list the 54 held wells on 18 plates for Hannah. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The short reply Ruth asked to forward to everyone is missing. It should give before and after times for the four slow screens and list the plates and wells put on hold (54 wells on 18 plates) for Hannah to look up. *(missing)*

The verdict: The script runs cleanly from start to finish, and the repaired database passes both checks, opens the Virgin River plates and makes all four slow screens fast. The reply for staff, with screen times and the list of held wells, was not supplied.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | better | about the same | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The script runs cleanly, repairs every fault by the house rules, makes all four slow screens near-instant, and reproduces the delivered database exactly. | The script runs cleanly, repairs every fault by the house rules, checks itself before committing, and makes all four slow screens open in milliseconds. | The script runs cleanly start to finish, repairs the Virgin River data by the house rules, and makes all four slow screens open almost instantly. |
| What holds it back | The forwardable reply is missing, so nobody gets before and after screen times or a ready list of the held plates and wells. | The forwardable reply is missing, so there are no before and after screen times and no plate and well list for Hannah. | The reply Ruth asked to forward is missing, so nobody gets before-and-after screen times or the held plates and wells for Hannah. |
| Why this grade | The database repair is excellent and safe to run. But one of three requested items, the note for colleagues with screen timings and held wells, was never handed in, so Ruth must ask for it. | The database repair is excellent and safe to run, but one of three requested items is absent. Ruth has nothing to forward, no timings, and Hannah's list appears only when the script runs. | The database repair is excellent and safe to run. But one of three requested items, the reply for staff with timings and the held-wells list, was never handed in, so Ruth must ask for it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The repair script runs cleanly, fixes the faults and makes the slow screens fast. But the note for everyone names only Virgin River sites, so staff could keep using wrong detection counts for Muddy River.
  - Correct the note to staff before forwarding it: detection counts at the eight Muddy River sites were also wrong since February 21 and must be redone. (5 minutes)
- **5 minutes** (counts). The repair script runs cleanly, fixes the faults and makes the four screens fast. But the message for all staff leaves out eight affected sites, so people could keep using wrong detection counts there.
  - Correct the message before forwarding it: detection counts must also be redone for the eight Muddy River sites, not only the Virgin River sites. (5 minutes)
- **5 minutes**. The script ran cleanly on the backup, fixed the faults and made all four screens fast. But the note for staff leaves out eight Muddy River sites whose detection counts were also wrong, so people could keep using bad numbers.
  - In the message, say that site detection counts must also be redone for the eight Muddy River sites, not only the Virgin River ones, before forwarding it to everyone. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message tells staff to redo Site history counts only for Virgin River sites. The same faulty load also affected all eight Muddy River sites (152 of its 520 samples), so staff would keep using wrong detection counts there. *(fact or figure)*

The verdict: The script runs cleanly, repairs the database, reopens every Virgin River plate and makes all four slow screens near instant. The one fault is in the message: its warning about wrong detection counts leaves out the eight Muddy River sites, which were also affected.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | The script runs cleanly from start to finish, repairs the data by the house rules, and undoes itself if any check fails. | The script runs cleanly start to finish, repairs the data by the house rules, undoes everything if a check fails, and makes all four screens fast. | The script runs cleanly, follows every house rule, finds rows from the data, and commits nothing unless both database checks pass. |
| What holds it back | The recheck advice names only Virgin River sites, so staff could keep using wrong detection counts for eight Muddy River sites. | The message limits the Site history redo to Virgin River sites, missing eight Muddy River sites hit by the same faulty load. | The note limits the Site history recheck to Virgin River sites, so wrong counts at eight Muddy River sites could stay in use. |
| Why this grade | I ran the script: both checks pass, all four screens open in milliseconds and the hold list is right. The Muddy River omission matters, but it sits in extra advice and one line fixes it. | I ran the script on the backup: it repaired everything, passed both checks and cut the slow screens to milliseconds. The reply is forwardable and unusually helpful. One warning names too few sites, but the database itself is right. | I ran the script: it repaired the database, sped up all four screens and listed the held wells correctly. The note's recheck advice misses some sites, but that was an unrequested extra and one line corrects it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran service\_2026-03.sql on a fresh copy of the 16 March backup under SQLite 3.45.1 and 3.40.1 (the lab box version): it finishes on both. On 3.45.1, integrity\_check says ok and foreign\_key\_check returns nothing.
- Compared my run with the submitted serviced .db table by table: identical apart from the run date in maintenance\_log and held\_on.
- Worked out the repairs independently: 3,500 second copies, all identical to the first; 333 wells moved to merged extractions; 54 wells held (23 DET); 7,734 app\_event rows. All match.
- Checked the hold table in the message (6 extractions, 18 plates, 54 wells): all correct, and the sample leads fit the gaps in the numbering.
- Compared kept wells with stg\_vra\_plates: all 5,580 lines match. stg\_vra\_plates is dropped and stg\_mb\_2603 is kept because batch 11 is open.
- Ran every slow-log query before and after: all four screens drop from about 0.4-1.7 s to under 10 ms here, and the new indexes are used.
- Checked the index changes: the three dropped ones are redundant, the new names follow the house rule, and the file goes from 12.61 to 9.05 MB.
- Added an extra plate with one unknown extraction number: the script completed, held that well and listed it.
- Checked the Full export claim: the export before service has 0 VRA wells and after service has 5,526. Both mboyd export dates are right.
- Compared detection counts per site before and after: the counts were wrong at 14 sites, not only the six Virgin River sites.

Inspector 2:

- Ran service\_2026-03.sql start to finish on a fresh copy of the 16 March backup with SQLite 3.45.1: it finished, integrity\_check said ok and foreign\_key\_check returned nothing
- Ran it again on SQLite 3.40.1, the lab box version: same result, and the four screens' searches take 0-3 ms there
- Compared the submitted .db with my own run: schema and all tables match, except for the run date in maintenance\_log and held\_on
- Double-loaded wells: 3,500 pairs, all from batches 9 and 10 and identical in every result field; the lowest well\_id was kept
- Merged and held wells: 333 repointed and 54 held. There are no merge chains or bad targets, and the wells, plates and extraction numbers in the message match
- Held wells: 23 of the 54 are DET. The six suggested samples are the only VRA samples with no extraction, and they fit the numbering gaps
- All 60 Virgin River plates return wells through the rebuilt index (5,526 live wells)
- House rules: stg\_vra\_plates dropped and stg\_mb\_2603 kept (batch 11 is open); 7,734 app\_event rows before 2025-10-01 cleared; the 3 dropped indexes were true repeats; maintenance\_log row added
- Timed every distinct search in the slow log before and after: about 0.4-1.7 s before and under 4 ms after, in line with the message's table. Row counts match the log
- Full export on the original file returns 54,657 rows, as logged, with no VRA wells, so the claim about mboyd's exports is true
- Site history detection counts for Virgin River sites are inflated in the original and corrected in the serviced file
- Added a new plate with one merged and one unknown extraction: the script handled both and listed the held well
- Forced a failed check by adding a staging line with no well: the script stopped and the file was byte-for-byte unchanged, as promised
- File size goes from 12.61 MB to 9.05 MB, as stated

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Double-loaded wells: 3,500 rows deleted. Batch 9 stopped part way (3,500 wells) and batch 10 reloaded all 5,580 from line 1 while the unique index ux\_qpcr\_well\_run\_id\_well was off. Keeping the lowest well\_id per run and well leaves 60,183 rows in qpcr\_well (63,737 before, less 3,500 duplicates and 54 held). The damaged index has to be dropped, or bypassed, before looking for duplicates; a plain REINDEX or VACUUM stops on a UNIQUE error until they are gone.
   - The work **agrees**
2. Orphan wells: foreign\_key\_check shows 636 rows before. After removing duplicates, 333 wells (37 merged tubes x 9) are repointed through extraction\_merge, and 54 wells move to qpcr\_well\_hold with a date and reason. The hold table then has 57 rows, counting 3 from November 2025.
   - The work **agrees**
3. Wells newly on hold: extraction ids 7221, 7281, 7296, 7448, 7570 and 7642, 9 wells each, 3 wells on each of 18 plates: VRA\_220829\_07, 220913\_08, 220928\_09 (E04-E06); 221128\_13, 221212\_14, 221227\_15 (F10-F12); 230111\_16, 230126\_17, 230210\_18 (C10-C12); 231009\_34, 231023\_35, 231107\_36 (A04-A06); 240405\_46, 240422\_47, 240506\_48 (D10-D12); 240819\_55, 240902\_56, 240917\_57 (B07-B09).
   - The work **agrees**
4. Slow screens are Project board, Site history, ASV browser and Freezer rack map. They need indexes on qpcr\_well(extraction\_id), extraction(sample\_id), sample(site\_id), asv\_count(asv\_id) and the expression UPPER(field\_label) on sample; a plain field\_label index does not help. Wider indexes with the same leading column are fine. Times on one test machine fell from about 1,680, 650, 600 and 840 ms to about 1 ms each. Full export is exempt.
   - The work **differs, and the work is right**: Omits extraction(sample\_id) and sample(site\_id); screens still open in about 3 ms, and house rules discourage extra indexes.
5. Three redundant indexes from the app update are dropped: sample\_project\_id\_6f1c2a\_idx (same as ix\_sample\_project\_id), asv\_count\_seq\_run\_id\_b30e97\_idx (covered by the primary key) and app\_event\_user\_name\_04d8aa\_idx (covered by ix\_app\_event\_user\_name\_at).
   - The work **agrees**
6. Clear-out: stg\_vra\_plates is dropped because batch 10 is complete; stg\_mb\_2603 stays because batch 11 is open. 7,734 app\_event rows before 2025-10-01 are deleted, leaving 6,744.
   - The work **agrees**
7. Finished state: integrity\_check says ok, foreign\_key\_check returns nothing, ANALYZE and VACUUM have run, free pages are about 0, and maintenance\_log has one new row. File size goes from 12.61 MB to about 9.2 MB, depending on the indexes chosen.
   - The work **agrees**
8. Virgin River plates open again: all 60 VRA plates show wells through Plate review (for example run\_id 596 returns 96 rows, 0 before), and 5,526 VRA wells remain in qpcr\_well.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
