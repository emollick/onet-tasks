# Build a disposal company's production database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1311

> **O\*NET task:** Select and enter codes to monitor database performance and to create production databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the scripts that create and monitor a PostgreSQL production database for a saltwater disposal company, and explain the choices to its operations manager in a memo. |
|:---|:---|
| Employer (invented) | Sligo Road Software, LLC, Bossier City (Shreveport area), LA; client Bistineau Water Disposal, LLC, Shreveport |
| To hand over | Numbered SQL build scripts with a settings file, monitoring scripts with cron lines, and a Word memo of up to three pages |
| Time a person needs from scratch | **46 hours** (three estimates: 42, 46, 48) |
| Left for a person after the AI | **1 hour 40 minutes**, so 96.4% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 40 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Adams, Operations Manager, Bistineau Water Disposal, LLC (Shreveport)  
> **To:** Database Administration, Sligo Road Software, LLC  
> **Cc:** Melissa Bergstrom, Duane Wood  
> **Date:** Tuesday, July 14, 2026  
> **Subject:** Our production database
>
> Hello, and thank you for taking this on! Melissa says we're in good hands, and after the year James has given us with the pilot I believe her.
>
> On September 1 we go from twelve pilot wells to all 46, with ten more by the end of January. That's about 1,150 truckloads a day to start and 1,400 by next summer, two photos each. The new server is racked and empty. I'd love for you to build the production database for it and the monitoring that goes with it.
>
> By Friday, July 24, could you send me:
>
> 1. **The build scripts** (.sql, plus a .conf settings file), numbered in the order Duane runs them with psql. He'd like to go straight from the empty server to a finished database, Robert's tag list loaded, without editing anything. Please include whatever has to run every day or month afterward.
> 2. **The monitoring scripts** (.sql or .sh, with the cron lines), with the alarm levels filled in and each one marked as a text or a morning email.
> 3. **A memo to me** (Word, three pages at most) that I can follow without a computer degree.
>
> In the memo, please tell me how full the disk will be at the end of 2029, because that server has to last us until then, and how long we can keep things. I'd like the ticket photos on screen as far back as they'll go, and never less than six months.
>
> Please also tell me why the dispatch board gets so slow by the end of the week. Duane has been restarting the pilot every Monday, and we run trucks around the clock, so I'd rather not do that on the real one. And if you need anything from us or from James before September 1, put it in there with a name beside it.
>
> About the texts: the old monitor sent me 392 of them in June, and I finally muted it. Please text us only for something that truly can't wait until morning. Duane saved June's readings, so tell me what yours would have sent that month, and when.
>
> One last thing. If that server ever died, I wouldn't want to lose more than about fifteen minutes of tickets.
>
> Everything we could think of is attached: Duane's server sheet, Robert's gateway notes and tag list, Olga's contract exhibit, James's notes, and the files off the pilot.
>
> With thanks, and there's coffee here whenever you're on our side of the river,
>
> Agnieszka

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BISTPG01\_server\_sheet.docx](inputs/BISTPG01_server_sheet.docx) · Word document, 38 KB
- [exhibit\_C\_measurement\_records.pdf](inputs/exhibit_C_measurement_records.pdf) · PDF, 3 KB
- [gateway\_notes.docx](inputs/gateway_notes.docx) · Word document, 37 KB
- [james\_app\_notes.eml](inputs/james_app_notes.eml) · email, 3 KB
- [old\_monitor.sql](inputs/old_monitor.sql) · SQL code, 1 KB
- [pilot\_metrics\_june2026.csv](inputs/pilot_metrics_june2026.csv) · CSV table, 734 KB
- [pilot\_postgresql.conf](inputs/pilot_postgresql.conf) · CONF file, 1 KB
- [pilot\_postgresql\_jul06-10.log](inputs/pilot_postgresql_jul06-10.log) · log, 196 KB
- [pilot\_schema.sql](inputs/pilot_schema.sql) · SQL code, 19 KB
- [pilot\_stats\_2026-07-10.xlsx](inputs/pilot_stats_2026-07-10.xlsx) · Excel workbook, 19 KB
- [tag\_register.csv](inputs/tag_register.csv) · CSV table, 71 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [app\_changes\_for\_James.sql](output/app_changes_for_James.sql) · SQL code, 4 KB
- [build/00\_swdprod.conf](output/build/00_swdprod.conf) · CONF file, 3 KB
- [build/01\_create\_database.sql](output/build/01_create_database.sql) · SQL code, 1 KB
- [build/02\_tables.sql](output/build/02_tables.sql) · SQL code, 9 KB
- [build/03\_sites\_and\_tags.sql](output/build/03_sites_and_tags.sql) · SQL code, 59 KB
- [build/04\_partitions.sql](output/build/04_partitions.sql) · SQL code, 3 KB
- [build/05\_housekeeping.sql](output/build/05_housekeeping.sql) · SQL code, 9 KB
- [build/07\_check\_build.sql](output/build/07_check_build.sql) · SQL code, 4 KB
- [Memo\_Bistineau\_database.docx](output/Memo_Bistineau_database.docx) · Word document, 115 KB
- [monitoring/06\_monitoring.sql](output/monitoring/06_monitoring.sql) · SQL code, 19 KB
- [monitoring/crontab\_BISTADM01.txt](output/monitoring/crontab_BISTADM01.txt) · text, 1 KB
- [monitoring/disk\_sample.sh](output/monitoring/disk_sample.sh) · shell script, 1 KB
- [monitoring/june\_2026\_replay.csv](output/monitoring/june_2026_replay.csv) · CSV table, 3 KB
- [monitoring/monitor.sh](output/monitoring/monitor.sh) · shell script, 2 KB
- [monitoring/morning\_email.sh](output/monitoring/morning_email.sh) · shell script, 2 KB
- [monitoring/ticket\_copy.sh](output/monitoring/ticket_copy.sh) · shell script, 1 KB
- [monitoring/ticket\_restore.sql](output/monitoring/ticket_restore.sql) · SQL code, 1 KB
- [README\_for\_Duane.txt](output/README_for_Duane.txt) · text, 8 KB
- [scheduled/crontab\_BISTPG01.txt](output/scheduled/crontab_BISTPG01.txt) · text, 1 KB
- [scheduled/nightly.sh](output/scheduled/nightly.sh) · shell script, 5 KB
- [scheduled/photo\_copy.sh](output/scheduled/photo_copy.sh) · shell script, 3 KB

Memo\_Bistineau\_database.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Bistineau_database.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Bistineau_database.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> Your database, the monitoring and the memo are ready. I built everything on a test copy set up like your server, sent it a full day of readings from all 56 wells, and restored it from a backup. It has not been run on your own server yet.
>
> - **Disk at the end of 2029:** about 81 percent full. This assumes loads level off at 1,400 a day.
> - **Photos:** every photo stays on screen until about mid-2028, then the oldest months start to leave. At the end of 2029 you would still see about the last 11 months. It never goes under six, and every photo is kept on the NAS.
> - **The slow board:** an Excel sheet on the front-office PC was left partway through reading a list, which kept the database from cleaning up after itself. The new server disconnects anything like that after ten minutes, so you can stop the Monday restarts.
> - **Texts in June:** you would have had two.
>   - **Saturday, June 13, 9:55 PM:** backups to the NAS had stopped, and they stayed stopped until Monday morning.
>   - **Thursday, June 25, 2:25 PM:** the database wasn't answering. I'm inferring this one from an 80-minute gap in Duane's readings.
> - **If the server died:** you would lose about five minutes of tickets. Getting running again would take most of a day, because there is no spare machine.
>
> **What can't slip before September 1:**
> - **Duane:** take a full backup as soon as the database is built. Until he does, nothing on the NAS can be restored.
> - **Duane and Robert:** test one gateway early, by August 7. The old gateways may not be able to log in to the new version without a small fix, which is in Duane's notes.
>
> **Two decisions for you by August 28:**
> 1. Who acts on a night text when Duane is at the lake?
> 2. Where should a second copy of the older photos live? Once a photo leaves the screen, the NAS has the only one, and your contract says to keep it 36 months.
>
> The memo has the full list, with names and dates. Please pass `README_for_Duane.txt` to Duane. It has the run order, the daily jobs and how to restore. `app_changes_for_James.sql` goes to James, who needs it before his August 14 freeze.
>
> Thank you for the coffee offer.
>
> Everything is in `output/`:
> - Memo_Bistineau_database.docx
> - README_for_Duane.txt
> - app_changes_for_James.sql
> - build/
> - monitoring/
> - scheduled/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The database, monitoring and memo are sound and answer what was asked. But recovering the last minutes of tickets after a server failure, an explicit requirement, can fail as written, and one contract check can hide \$150 deductions.
  - Make the five-minute spare copy include new customers, haulers and drivers, load them before the tickets on recovery, and test it, so one new driver cannot block every ticket. (60 minutes)
  - Change the recovery instructions so the spare ticket copy is set aside and its copying job paused before the recovered database starts, otherwise the newest tickets are overwritten. (10 minutes)
  - Correct the contract check so a well starting mid-month is judged on its own scheduled readings, not a full month's, and the morning email stops wrongly passing it. (20 minutes)
  - Correct the memo's to-do dates so network access and login permissions are finished before the August 7 gateway test that depends on them. (5 minutes)
- **1 hour 40 minutes** (counts). The database, monitoring and memo are sound and answer what was asked. But the emergency ticket recovery could lose more than fifteen minutes of tickets, and one contract check can wrongly pass. Both are short repairs.
  - Change the restore steps so the five-minute ticket copy is paused and the spare file set aside before the recovered database starts, or the newest tickets get overwritten. (15 minutes)
  - Make the spare copy include new customers, haulers and drivers, load them before tickets in a restore, and test it, so one new driver cannot block every ticket. (50 minutes)
  - Correct the contract check so a well starting mid-month is judged on its own scheduled readings, and test that the morning email then flags shortfalls. (25 minutes)
  - In the memo's to-do list, put opening the network and setting login permissions before the August 7 gateway test, and match the order in Duane's notes. (10 minutes)
- **1 hour 45 minutes**. The build, monitoring and memo are sound and answer the request. But the ticket recovery steps could lose the very tickets she asked to protect, one contract check can wrongly pass, and two dates are out of order.
  - Change the recovery instructions so the five-minute ticket copy is paused and set aside before the recovered database starts, otherwise it overwrites the newest tickets. (10 minutes)
  - Add new drivers, haulers and customers to the five-minute spare copy and load them before tickets, then test, so one unknown driver cannot block the whole ticket recovery. (60 minutes)
  - Correct the contract check so a well starting or stopping mid-month is judged on its own scheduled readings, not a full month's allowance. (30 minutes)
  - In the memo's to-do table, move network access and login permissions ahead of the August 7 gateway test that depends on them. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The restore steps start the recovered database before fetching the spare ticket copy. The copy job runs every five minutes and overwrites that file with the older data, losing the newest tickets. The steps should first pause the job or set the file aside. *(does not work)*
2. The five-minute spare copy holds tickets but not new drivers, haulers or customers. If one ticket names a driver the restored database lacks, the whole ticket restore fails and nothing comes back. Those records should be copied and loaded first. *(does not work)*
3. The contract check allows missing readings as if every well ran the whole month. A well starting mid-month can be below 99.9 percent, at \$150 a point, while the morning email says it passes. It should use the well's own scheduled readings. *(reasoning or advice)*
4. The memo's to-do list has the gateway test due August 7, but the network access and login permissions it needs are not due until August 14. Followed as written, the test would fail. Those steps should come first. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the June 26 morning email would flag the previous day's outage. The delivered script never flags an outage that has cleared, so the subject would read 'all clear', with the outage shown only in the list of texts sent. *(does not work)*

The verdict: The database builds cleanly, and the memo is clear and right about disk space, the slow board and June's texts. But the spare ticket copy can fail or be overwritten during a restore, and the contract check can miss shortfalls at newly started wells.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the real cause of the slow board, an Excel sheet left mid-read, and builds a database suited to the odd gateways, contract and fixed disk. | It finds the real cause of the slow board, an Excel session left open since Monday, and builds a server that disconnects such sessions automatically. | It finds the real cause of the slow board and builds a database fitted to the gateways, the contract, the clock change and the fixed disk. |
| What holds it back | The spare ticket copy, needed when the NAS is down, can be overwritten or fail to load during a restore as the steps are written. | The steps for recovering the newest tickets can overwrite the spare copy or fail on a new driver, weakening the fifteen-minute promise when the NAS is down. | The spare ticket restore can overwrite its own file, or fail on a new driver, just when the server has died. |
| Why this grade | Everything asked for is here, tested and clearly explained, with traps caught that most professionals would miss. The restore flaws matter mainly if the server dies while the backup box is down, and are quick to fix. | Everything asked for is here, ready to run and plainly explained, and it catches traps many would miss, like the clock change. The flaws sit in rare recovery cases, mid-month wells and one date, all quickly fixed. | Everything asked for is here, ready to run, and explained plainly. It catches traps many professionals would miss. The restore steps, mid-month contract check and one due date need fixing, but these are short corrections to sound work. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Build: ran 00-07 in README order on PostgreSQL 16 (SQL\_ASCII cluster, conf.d; only memory lowered to fit the test box). No errors, every check PASS.
- Tag list: all 800 tags and 56 sites match tag\_register.csv exactly. 196 active and 236 total contract points are right, including the five CSG\_PRES sites and three second strings.
- Gateway statement: accepted with the README grants. 1980, 2000, future, duplicate and clocks-back readings are all stored; Nov 1, 2026 counts as 18,000 of 18,000.
- Disk: measured 76.6 bytes per row in the table and modelled daily to Dec 31, 2029. Got about 449 GB contract, 60 GB equipment, first photo month leaving July 2028 and 11 to 12 months on screen. Agrees with the memo's 81 percent.
- June replay: recomputed from the CSV. The old monitor gives 392 texts, 366 of them cache or CPU. The new rules give two texts, June 13 at 21:55 and June 25 at 14:25. The email dates also match.
- Slow board: the log and session sheet confirm pid 2391 (Excel over ODBC, opened Jul 6 at 7:41) holds xmin 658888529. June 16-21 stayed under 1,000 dead rows.
- Retention: equipment readings go 90 days after month end and contract readings 36 months after. Photo months are offered only after six months and a NAS copy.
- nightly.sh, photo\_copy.sh, disk\_sample.sh, monitor.sh, morning\_email.sh and ticket\_copy.sh all ran. The outage text goes once and clears, and the monitor still gets in when ordinary logins are full.
- add\_tag, retire\_tag and site\_goes\_live work as documented.
- WAL: about 288 bytes per reading measured, which supports roughly 4.5 GB a day and about six days on /pgwal.
- ticket\_restore.sql: works when every driver and customer is already in the restored database; fails when a ticket belongs to a driver added after the restore point.
- dba.contract\_month and the morning email: wrong for a well that goes live mid-month.
- Memo: three pages, readable, totals add up. The to-do dates have one ordering conflict.

Inspector 2:

- Ran files 00-07 in README order on a PostgreSQL 16 SQL\_ASCII cluster, with only shared memory and the listening address changed for the test box: no errors, every check line PASS.
- Compared the 800 loaded tags and 56 sites with tag\_register.csv: all match. 196 contract points now and 236 with the ten planned wells is right.
- Ran the gateway statement as gateway\_ingest with the README grants: good, repeat and 1980 readings accepted. The build check also accepts both 1:30s on the clocks-back night.
- Loaded a full day of readings (about 10 million rows) and measured row and index sizes, then modelled the disk: 81-83% at end of 2029, first photo trim June-July 2028, about 11-12 months of photos on screen. Agrees with the memo.
- Replayed the old monitor on June's readings: 392 texts, of which 180 cache + 186 CPU = 366. Agrees.
- Checked June for the new rules: copies to the NAS stopped (text June 13, 9:55 PM, cleared June 15, 7:35 AM), and a gap in readings June 25, 2:15-3:35 PM. The two texts are right.
- Checked the slow-board cause against the session list, log and metrics: the psqlODBC cursor opened Monday 7:41 holds xmin 658888529; DBeaver holds none. Diagnosis is right.
- Ran nightly.sh and photo\_copy.sh: photos copied and verified, old test months trimmed only after they had NAS copies, index repack worked.
- Ran add\_tag, retire\_tag and site\_goes\_live: all worked.
- Measured the log written per single gateway insert: about 290 bytes, consistent with the README's 4.5 GB a day.
- Ran monitor.sh through a simulated outage: one text, no repeats. The next morning email's subject was 'all clear', which is wrong.
- Ran ticket\_copy.sh and ticket\_restore.sql through a simulated server loss: fails in two ways (see mistakes).
- Looked at all three memo pages: readable, within the limit, chart matches the table.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAPACITY. Register: 800 rows, 4 retired, 796 in use. 236 are regulated at 5 s: 236 x 17,280 = 4,078,080 readings a day. The other 560 give 5,967,360. Total 10,045,440 a day (116 a second); 8,288,640 a day with the first 46 sites. Pilot layout costs about 164 bytes a reading (table 93, reading\_id key 22.5, tag+time key 31.6, time index 9.2, tag index 7.3). Dropping reading\_id, ordering columns widest first and keeping only the (tag\_id, reading\_ts) key gives 68.3 + 31.6 = 99.9 bytes, measured on PostgreSQL 16. A BRIN index on reading\_ts for Olga's nightly count costs almost nothing. Regulated: 36 months plus the current month, 1,127 days, 4.60 billion rows, 459 GB. Other: 90 days plus the current month, 121 days, 722 million rows, 72 GB. Keeping the other group 36 months as well would take 671 GB. Photos: 1,400 loads x 2 x about 232,000 bytes (tables sheet, total bytes divided by rows) = 0.65 GB a day. Everything else about 5 GB. Disk: 893 GiB = 959 GB. Totals by months of photos on screen, plus the current month: 6 = 675 GB (70%); 8 = 714 (75%); 10 = 754 (79%); 12 = 793 (83%); 14 = 833 (87%); 15 = 853 (89%); 18 = 912 (95%); 24 = 1,031 (108%); 36 = 1,268 (132%). With the pilot layout even 6 months is 106%. Counting in GB or GiB is fine if consistent. The full-disk alarm should sit above the planned level, or be set as days remaining, or it will never clear. The NAS has room: 36 months of photos is about 730 GB. CLOCK CHANGE. November has 721 hours; one lost hour is 720 of 519,120 readings per point, leaving 99.861%. 196 points active by then x \$150 = \$29,400. DISPATCH BOARD. Session 2391, rpt\_office, psqlODBC, 10.20.4.31, transaction open since Monday July 6 07:41:17, backend\_xmin 658888529. The same number is in the log's autovacuum entries from then on, with 0 rows removed. Session 2217 (DBeaver, 10.20.4.44) is idle in transaction since 06:58 with no backend\_xmin and holds nothing back. A restart cures the board only because it ends the Excel session. Lower autovacuum thresholds, a lower fillfactor, or dropping the heartbeat index on dispatch\_queue are good extras, not the cure. JUNE. 8,620 samples; 20 are missing: one at 06:00 each Monday (June 1, 8, 15, 22, 29) and fifteen on June 25 from 14:20 to 15:30. NAS copies fail from 21:10 June 13 to 07:35 June 15, reaching 114 waiting files. On Sundays June 7, 21 and 28 the longest gap since a good copy was 56, 46 and 42 minutes, so a limit of 60 minutes, or a shorter one that skips Sunday 2-3 a.m., avoids them. One site was silent June 9 11:00 to June 10 13:00, and all sites June 17 03:20 to 06:05: both are morning emails, since gateways hold nine days and pressure callouts come from the site dialer. LOG VOLUME. About 300 bytes a reading in the new layout (the pilot measured 480 for the statement alone) gives 3.0-3.6 GB a day, plus photos 0.65 and dispatch heartbeats 0.3-0.8: 4-5 GB a day, up to 7 if pilot figures are scaled. Over 87 hours that is about 16-25 GB, plus max\_wal\_size, against about 34 GB. CONNECTIONS. 60 + 50 + 6 + 56 + 8 = 180, plus monitoring, backup and reserved. dispatch-worker uses LISTEN, so it cannot sit behind transaction pooling. OTHER SOUND CHOICES. Ticket search from the front of the number is fast with C or C.UTF-8 collation, or with a text\_pattern\_ops index under en\_US. One transaction per reading uses about 10 million transaction ids a day, so freezing closed months and an email on transaction-id age are good practice. Reading partitions may be monthly or weekly. Boundaries should carry an explicit offset or be created in Central Time. Keeping reading\_id as an unindexed column is acceptable and adds about 43 GB.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lost hour at the fall clock change. The pilot schema stores reading\_ts without a time zone, the gateway note shows times sent with an offset, and the fixed statement ignores duplicates. Together they silently lose 1:00-1:59 a.m. once a year. The pilot's daily count for Nov 2, 2025 is a normal 24-hour total though the day had 25 hours. Exhibit C-4 makes it costly. Handle with timestamptz.
- Two retention periods inside one table. Exhibit C wants regulated readings for 36 months, Robert wants the rest for 90 days, and the gateway statement fixes the unique key at (tag\_id, reading\_ts). PostgreSQL requires the partition columns to be in that key, so the split has to be by tag\_id, as plain values. Regulated tags must be picked by meaning, since five are coded CSG\_PRES and twelve are lower-string tags.
- Not everything fits. Readings, photos and the 893 GiB disk conflict, with no money for more. The pilot layout carries three removable indexes and poor column order. Even trimmed, 36 months of photos does not fit. The exhibit lets photos, but not readings, go off line.
- Reset clocks. Gateways sometimes send readings dated 1980 or 2000 and retry any refused reading forever. Partitions by date with no catch-all would block a whole site and eventually lose regulated data.
- The slow dispatch board. Duane's explanation (autovacuum falling behind) is the usual one and is wrong. The log, the activity sheet and the June metrics have to be joined to find the open Excel cursor. A second long-open session (Kevin's) is harmless: its backend\_xmin is empty, and in the week of June 15, when only his was open, dead rows stayed low.
- Alarms people will leave switched on. The promise of 15 minutes of tickets, the NAS reboot each Sunday, gateways that catch up by themselves and a manager who muted the last monitor pull in different directions. Only two events in June deserved a text, and one shows up only as missing rows.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Reading times are stored so both 1 a.m. hours on November 1, 2026 survive. | telemetry\_reading.reading\_ts is declared timestamptz (timestamp with time zone), and the memo or notes say why: the pilot's plain timestamp drops the offset, so at the fall clock change the second 1:00-1:59 a.m. looks like a duplicate and ON CONFLICT DO NOTHING silently discards it. Names a consequence: one hour of 721 in November is 0.139% lost, which alone breaks the contract's 99.9% rule (196 regulated points x \$150 = \$29,400), or that the pilot lost the hour on Nov 2, 2025. |
| c2 | 11 | Pump and tank readings drop at 90 days, regulated ones stay 36 months, and the gateway INSERT still works. | The split is made by tag\_id, the only column that can carry it: for example partition by LIST (tag\_id) into regulated and operational groups, each then split by month of reading\_ts (either order). Old operational months are removed by dropping partitions. The primary key or unique constraint is still exactly (tag\_id, reading\_ts). Also accept a tested month-end job that rewrites each aged month to regulated rows only and swaps it in, giving the disk space back. |
| c3 | 6 | The regulated group is exactly right, and an unclassified new tag is not purged at 90 days. | 236 regulated tags (196 active, 40 planned): TUB\_PRES, ANN\_PRES, INJ\_RATE, INJ\_CUM at every site, plus the five coded CSG\_PRES (an annulus pressure under another name) and the 12 lower-string tags ending \_B at three sites. In addition, a tag Robert adds later is kept long by default, or a check reports any tag whose group is wrong or missing. |
| c4 | 8 | A reading dated 1980 or 2000 is accepted by the new tables, and somebody is told. | There is a DEFAULT (catch-all) partition at every level that is split by date, so a reading with a reset clock is stored instead of raising an error. A check reports rows landing there by morning email. Future months are created automatically well ahead, or all pre-created, with a check on it. Best answers say why: the gateway retries a refused reading forever and blocks everything behind it, then overwrites after about nine days. |
| c5 | 11 | The end-of-2029 disk figure is built from the tag list and is right. | Uses all 56 sites and each tag's own scan rate: about 4.08 million regulated and 5.97 million other readings a day (10.05 million total). With a trimmed table (about 100 bytes a reading including one index; 90-125 acceptable) regulated readings settle near 460 GB (430-560) and the 90-day group near 72 GB (60-100). With photos at about 0.65 GB a day the total is compared with 893 GiB (about 959 GB), giving a stated percentage consistent with the photo period chosen, for example about 79-85% at 10-13 months. |
| c6 | 7 | Photos on screen get a limit that fits the disk, and older ones are moved, not lost. | The memo says not everything fits and that photos are what gives. It picks a period from 8 to 14 months on screen (never under 6), with its cost in disk. A working routine moves older photos to the NAS, confirms the copy before dropping, and keeps 36 months there, retrievable in two business days. Regulated readings are not shortened. Reference: 12 months is about 83% full; 18 months 95%; 24 months 108%. |
| c7 | 9 | The memo names the real cause of the slow dispatch board. | The front-office PC (Maria, 10.20.4.31, Excel through ODBC) opens a report on Monday morning and leaves its transaction and cursor open all week. While it is open PostgreSQL cannot clear dead rows from dispatch\_queue (about 1.1 million dead against 146 live by Friday). Evidence: that session's backend\_xmin 658888529 equals the 'oldest xmin' in every log entry after Monday 07:41. Says more autovacuum will not fix it. Told without blame and in plain words. |
| c8 | 7 | The cause is prevented in the build, and the alarm watches the right thing. | rpt\_office (or the database) gets an idle\_in\_transaction\_session\_timeout of minutes to about an hour, so the Monday restart can stop. A morning-email check measures how far back the oldest snapshot goes (age of backend\_xmin) or dead rows that cannot be removed, and names the session. Kevin's SQL editor session, open all week with an empty backend\_xmin, shows why length of open transaction alone is the wrong measure. |
| c9 | 8 | The June replay reports the right texts with dates and times. | Two texts. (1) Saturday June 13, between about 9:45 and 10:30 p.m.: log copies to the NAS failing since about 9:10 p.m., not fixed until 7:35 a.m. Monday June 15. (2) Thursday June 25, about 2:25 to 2:40 p.m.: database not answering, seen only as missing rows from 2:20 to 3:30 p.m. No texts for the Sunday 2 a.m. NAS reboots (June 7, 21, 28), the Monday 6 a.m. restarts, or the weekly dead-row build-up. |
| c10 | 5 | A dead database or dead server still produces a text. | A check runs from the other box, BISTADM01, connects to the database, and texts after two or three failed tries in a row, so a short restart does not trip it. The scripts also treat no answer as an alarm, not as 'ok'. |
| c11 | 5 | Settings meet the 15-minute promise and the 32 GB log disk survives a holiday weekend. | archive\_mode is on with Duane's command and archive\_timeout is 15 minutes or less (5-10 best). max\_wal\_size is about 4-10 GB, with sums showing that 87 hours (Friday 4 p.m. to Tuesday 7 a.m.) of unarchived log at roughly 4-7 GB a day still fits on /pgwal (about 34 GB). The log-disk alarm is set as time or space remaining. |
| c12 | 5 | James gets exact SQL for every app statement the new layout breaks, dated August 14. | Covers all three uses of reading\_id: the alarm detail lookup (now by tag\_id and reading\_ts = raised\_at), the alarm check that selects reading\_id (found only in the statements sheet), and the INSERT into alarm\_event where reading\_id is required. If reading\_id is kept unindexed, only the lookup needs changing, and saying so earns full marks. James's name and August 14 are in the memo. |
| c13 | 6 | The build runs unedited on this particular server. | On an empty PostgreSQL 16 cluster with the six roles present, the scripts run in order without an error. Things to look for: CREATE DATABASE swdprod uses TEMPLATE template0 with UTF8; none of the pilot settings that stop version 16 starting (stats\_temp\_directory, vacuum\_cleanup\_index\_scale\_factor, vacuum\_defer\_cleanup\_age); max\_connections of about 190-250 for the 180 listed; 800 tags and 56 sites loaded; cron times allow for the server clock being UTC. |
| c14 | 3 | Agnieszka could act on the memo without asking anyone to translate it. | Three pages or fewer, opens with what she gets and what she must decide, explains any technical word it uses, and lists what is needed before September 1 with a name and date on each item. |

Fatal mistakes:

- The gateway's fixed INSERT ... ON CONFLICT (tag\_id, reading\_ts) fails against the tables as built, so no well readings can be stored.
- Regulated pressure, rate or volume readings are deleted, averaged or moved off line before 36 months.
- The build scripts cannot produce a working database on the empty server, even after a trivial correction.
- By the worker's own plan the data disk fills before the end of 2029 and the memo does not say so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
