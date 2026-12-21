# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FlowDeck\_move\_Concord\_recommendation\_and\_plan.docx

[Open the file](output/FlowDeck_move_Concord_recommendation_and_plan.docx) · Word document, 48 KB

Uwharrie Grocers Supply, Concord. Recommendation and installation plan, for the meeting of Thursday 3 December 2026. Pages 1 and 2 are for Arthur Reyes. The rest is for Kwame, Linh and Piotr.

#### What we recommend

**Move on the night of Saturday 6 to Sunday 7 February 2027**, by copying the database to the new server while the warehouse works, and switching over in the Sunday window. For the week after, the old server follows the new one so that you can go back within two hours.

One smaller night has to come first: **Saturday 9 January**, to bring FlowDeck from 7.6 to 7.9. Version 7.6 does not run on the new servers; 7.9 runs on both. FlowDeck 8.4, with the dock screens, gets its own night later.

| **The date**             | **Sat 6 – Sun 7 February 2027.** Reserve: Sat 20 – Sun 21 February. Before it, Sat 9 January (reserve 16 January) for FlowDeck 7.9.                                                                                                                                                                                                       |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **How long we are down** | About **3 hours 40 minutes** on 6 February: from 22:00 to about 01:40, and never past 03:30. This is inside the Saturday night gap with no trucks; receiving opens at 04:00 as usual. 9 January takes about the same, 22:00 to about 01:50.                                                                                               |
| **What could go wrong**  | **Ice** cancels the night: we use the reserve. **A step runs late, or a check fails:** we stop. The last moment to decide is **02:25 Sunday**; from there we can still be back on the old server by 03:30. **A fault that only shows on Monday:** we go back, see next line. The plan has 45 spare minutes.                               |
| **Can we go back**       | **Yes, for seven days**, through Sunday 14 February. At most two hours, and nothing lost if the new server is still running. If it is dead, normally less than a minute of work is lost; the agreement allows 15. This is what was missing in 2019. After that week the old servers are shut down, and unplugged on Thursday 18 February. |

##### Is it still 20 minutes?

No. The 20 minutes was the database step alone, for a method that leaves part of the new database wrong without saying so. The two generations of Red Hat sort text differently. A byte-for-byte copy keeps the old sort order in its indexes, and look-ups by carton, location or order number then miss rows that are there. Putting that right takes about 4 hours 25 minutes, which does not fit in a six hour window. Kwame's test started and answered a few queries; this fault does not show in a few queries.

##### Why this weekend, right before the big game

Linh would rather not, and she has a point: the following week is about 9% busier than a normal one. But it is the only choice that leaves a second chance. Your cyber policy ends all Red Hat 7 use after Sunday 28 February, and the week of safety after the move has to fit before that date. The last weekend that fits is 20 February. January and February have each lost a weekend to ice in recent winters. If we plan for the 20th and it ices over, there is no date left that the policy allows. If we plan for the 6th, there is.

##### Why not 8.4 on the same night

It would remove the way back. 8.4 cannot be undone except by restoring a backup, and it takes 150 minutes on its own. Our agreement also keeps a FlowDeck release and a server change 14 days apart. We propose the 30 hour Easter window, Saturday 27 March, for the dock screens.

##### What we ask you to approve

- The two nights, 9 January and 6 February, and their reserves, 16 January and 20 February.

- Overtime for two supervisors and four checkers on each night used. Linh needs your yes **by Saturday 12 December** to give four weeks' notice for 9 January. The agreement itself allows until 10 January for the move.

- Linh Rivera (floor) and the Sugaw Creek lead (system) decide go or no-go on the night. Both must say go. No answer by 02:25 means no.

**One thing to settle early.** If both February nights are lost there is no date that meets both the policy and the agreement. Please ask Carmen Williams now what the insurer would want to see in that case.

| **Approved, Arthur Reyes, VP Supply Chain** |     |
|---------------------------------------------|-----|
| **Date**                                    |     |

#### 1. How we move: the ways we looked at

|                                                | **Byte copy and pg_upgrade (Kwame)**                              | **Live copy, table by table (as at Greer)**            | **Dump and restore**            |
|------------------------------------------------|-------------------------------------------------------------------|--------------------------------------------------------|---------------------------------|
| **Minutes to the decision on the night**       | 441, of which 264 rebuilding text indexes                         | 220                                                    | Over 15 hours (5 h 38 + 9 h 52) |
| **Plus 65 minutes to go back; window has 330** | Too long by 176                                                   | Fits, 45 to spare                                      | Does not fit                    |
| **Way back with new work kept**                | None in the proposal. --link also uses up the copy it starts from | Yes, changes flow back to the old server               | None                            |
| **Photos**                                     | Come along                                                        | Do **not** come along; own script                      | Come along                      |
| **What it needs from us**                      | Little knowledge of the tables                                    | Knowledge of every table: the workbook and the scripts | \-                              |
| **Verdict**                                    | No                                                                | **Yes, with changes for Concord**                      | No                              |

Kwame's way would fit on paper into the 12 hours of 27 February. But the conveyor panels are dead until 08:00 that night, so the floor cannot check anything. And the week of fallback would end on 7 March, after the policy date. His idea of a standby in Statesville is right and we keep it for the new pair. His copy would also stumble on two smaller things: the new cluster has data checksums on and the old one off, which pg_upgrade refuses, and the tables that hold tote positions arrive empty.

We also considered starting the new server from a byte copy and then following live. It brings the photos along, but the old server would have to keep its log for the hours it takes to upgrade and rebuild, and if that overruns everything starts again. Table by table, only one load is at risk.

##### Why Alexander's Greer scripts cannot be used as they are

- **They would stop work at Concord.** He put all tables in the live copy at once. Six tables here have no primary key, and PostgreSQL refuses updates and deletes on such a table once it is in the copy. ERP acknowledgements (intf.host_ack) and the wave release queue would fail at once. The monthly purge of the exception log would fail too.


… (the rest is in the original file)

## FlowDeck\_move\_Concord\_schedule\_runsheet\_inventory.xlsx

[Open the file](output/FlowDeck_move_Concord_schedule_runsheet_inventory.xlsx) · Excel workbook, 74 KB

**Sheet: Schedule**

| Schedule: from now until the old servers are unplugged |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = a night with FlowDeck down. Amber = a decision or a last possible day. Dates marked (reserve) are used only if the first date is lost. All times local. Red Hat 7 must be off the network after Sunday 28 February 2027. |   |   |   |   |   |
| From | To | What happens | Who | Depends on / why this date | Done? |
| 2026-11-19 | 2026-12-02 | Read the plan. Collect questions. Sample who is connected to the database (11\_old\_check.sql has the query; it only reads) at 03:45, 05:05, 06:05 and noon, to find the analyst PCs nobody has listed. | Sharon, Kwame | Freeze is on since 16 Nov: nothing in production changes until Mon 4 Jan. Reading is fine. |   |
| 2026-12-03 | 2026-12-03 | DECISION: Arthur's meeting. Approve both nights and their reserves. | Arthur Reyes | Agreement C.3 wants written approval four weeks before go-live: by Sun 10 Jan for 7 Feb. Overtime needs it sooner, next line. |   |
| 2026-12-04 | 2026-12-11 | Carmen confirms in writing: (1) the voice relay may be a separate small server outside the signed build; (2) two extra SCRAM-only lines for the standby are within the build. | Carmen Williams, Kwame | VoxPick cannot log in to the new server directly. Needed before anything is built. |   |
| 2026-12-07 | 2026-12-08 | Refresh the test server cdc-wes-tst1 from last night's backup. | Piotr | Takes a day. Test server is outside the freeze. |   |
| 2026-12-07 | 2026-12-11 | Collect the current password of every database login and prove them with 12\_old\_check\_passwords.sql (reads only). | Kwame, system owners | The new server cannot use the stored MD5 passwords. |   |
| 2026-12-07 | 2026-12-18 | New servers: 20\_new\_server.sql, the standby lines in pg\_hba.conf, server certificate carrying the name wes-db.uwharrie.lan. Build the voice relay (PgBouncer, not Red Hat 7) and a replacement for cdc-mon1 (CentOS 7). | Kwame | Machines not in production are outside the freeze. |   |
| 2026-12-09 | 2026-12-11 | Rehearse 9 January on the test server: 10\_old\_prepare.sql, FlowDeck 7.9, sha256 index, then the uninstaller. Time each step. Check FlowDeck is happy with the extra column on intf.host\_ack. | Piotr | Must end with no open Severity 1. |   |
| 2026-12-12 | 2026-12-12 | LAST DAY for the approval and for overtime notice for Sat 9 Jan (and give notice for the reserve, Sat 16 Jan, at the same time; its last day is 19 Dec). | Arthur, Linh | House rule: four weeks' notice. Two supervisors and four checkers each night. |   |
| 2026-12-14 | 2026-12-18 | Bench test each new client driver against the new server from a spare PC: LabelWright ODBC, Crystal ODBC, claims portal library, Dockline 2.8, Power BI, ERP, a copy of VoxPick's driver through the relay. Also against PostgreSQL 11 on tst1, because clients must work on both. | System owners, Piotr | Finds login and encryption problems while there is still time. No production client is touched. |   |
| 2026-12-18 | 2026-12-18 | Check each item on the Connections sheet has an owner and a tested answer. Anything without one goes to Sharon. | Piotr, Sharon |   |   |
| 2026-12-19 | 2027-01-03 | Nothing. Peak. |   | Freeze ends Sunday 3 Jan at midnight. |   |
| 2027-01-04 | 2027-01-07 | Firewall: cdc-wes-tst1 to and from cdc-wes-db1n on 5432; voice appliance 10.40.14.60 to the relay on 5432 (its admin page has no port field). wes-db.uwharrie.lan time-to-live from 86400 to 60 seconds. | Kwame | Three working days, and not during the freeze. If tst1 can already reach the new server, the full rehearsal can start in December. |   |
| 2027-01-08 | 2027-01-08 | Noon: weather and go/no-go for Saturday. | Linh, Piotr | Ice or heavy snow cancels a window. |   |
| 2027-01-09 | 2027-01-09 | LAST DAY for overtime notice for Sat 6 Feb. Give notice for the reserve, Sat 20 Feb, by 23 Jan. | Linh | Four weeks. |   |
| 2027-01-09 | 2027-01-10 | NIGHT 1, 22:00-04:00. FlowDeck 7.9.2 or later and RF Gateway 5.3 on the OLD server, plus the database settings the copy needs. See sheet "Night 1". | Piotr, Kwame, Linh | 7.6 cannot run on the new server (FD-IN-0412). 7.9 runs on both. Must be at least 14 days before the move (C.5). |   |
| 2027-01-11 | 2027-01-11 | Run flowdeck-collect again and 11\_old\_check.sql. Update the "Everything" sheet with what 7.9 added. make\_partitions.sh on the old server: CREATE TABLE IF NOT EXISTS. | Piotr, Kwame | The November listings no longer describe the database after 7.9. |   |
| 2027-01-11 | 2027-01-12 | Refresh tst1 from Sunday night's backup, so that it has 7.9. | Piotr | One day. |   |
| 2027-01-11 | 2027-01-15 | Office systems, one evening each, agreed with the owner: claims portal library, Crystal ODBC, analyst PCs. They stay on the old database and must keep working there. | Uwharrie IT |   |   |
| 2027-01-12 | 2027-01-13 | Load the rehearsal copy from tst1 to the new server (loads 1-4, photos, indexes). About 18 hours of machine time. | Piotr | Also tells us the true speeds before we do it to production. |   |
| 2027-01-14 | 2027-01-14 | FULL REHEARSAL, timed, with the "Run sheet" and both ways back ("Return" sheet), Kwame and Linh on the call. | Piotr, Kwame, Linh | Agreement C.4. |   |
| 2027-01-15 | 2027-01-15 | Put the rehearsal times into the Run sheet (column "Minutes") and look at the latest decision time again. | Piotr |   |   |
| 2027-01-15 | 2027-01-15 | Noon: weather and go/no-go for Saturday. | Linh, Piotr |   |   |
| 2027-01-16 | 2027-01-17 | Client window, 22:00-04:00: VoxPick to the relay (still the old database), plus ten minutes against the rehearsal copy; LabelWright ODBC; Dockline 2.8; PLC bridge address changed from 10.40.12.21 to wes-db.uwharrie.lan. (Reserve for Night 1: then both are done this night.) | Piotr, Kwame, Uwharrie IT, Dockline | Three fewer changes on the big night, each with three weeks of real use behind it. |   |
| 2027-01-20 | 2027-01-20 | Second rehearsal, if the first had findings. | Piotr, Kwame |   |   |
| 2027-01-21 | 2027-01-21 | Wipe the rehearsal copy (71, then 21). Fresh schema from production. 07:30 load 1 (22 GB), then load 2 (262 GB, about 2 hours). Evening: their indexes. Guard 36\_old\_guard.sql into cron first. | Piotr | Not between 23:00 and 07:00: the nightly dump uses the same network card. One table at a time keeps the copy under 40 MB/s. |   |
| 2027-01-22 | 2027-01-22 | 07:30 load 3, the monthly tables (about 500 GB, 4 hours). Evening: their indexes, about 5 hours, finished before 06:00 Saturday. | Piotr | January 2026 is not copied: the purge on 3 February removes it. |   |
| 2027-01-23 | 2027-01-25 | Annual physical count, Sat 06:00 to Mon 04:00. Hands off. The live copy only follows. | Linh |   |   |
| 2027-01-25 | 2027-01-25 | 07:30 load 4, audit.change\_log on its own (345 GB in November; 3 hours). Evening: its indexes. Check free space on the old /pgdata: if under 40 GB, see Workings, part 4. (The 25 January partition job does nothing new: the partitions exist.) | Piotr, Kwame | Started at 07:30 the old server keeps about 21 GB of log for it. Overnight it would be up to 32 GB. |   |
| 2027-01-26 | 2027-01-26 | 07:30 photos (about 240 GB by then; under 3 hours). Then triggers and foreign keys, then 23\_new\_check.sql with final=1. | Piotr | Not on a Monday, when the claims portal is busiest. |   |
| 2027-01-27 | 2027-01-29 | Spare loading days. Then: VACUUM ANALYZE on the new database; standby on cdc-wes-db2n from cdc-wes-db1n; nightly backup job for the new pair; restore one backup and open it. | Kwame, Piotr | C.7: a verified backup and a running standby at go-live. |   |
| 2027-01-28 | 2027-01-28 | LAST DAY a rehearsal can count for 7 Feb. Rehearsing this late eats into the loading days. | Piotr | C.4: finished at least ten days before go-live. For the reserve date the last day is 11 Feb. |   |
| 2027-01-30 | 2027-01-31 | Nothing. Period 1 close. |   | Window is only 4 hours: too short for the move and a way back. |   |
| 2027-02-03 | 2027-02-03 | 05:10 monthly purge on the old server, as usual. Then 24\_new\_drop\_expired.sql on the new one. | Piotr | Do NOT skip this purge: the old disk needs the space. |   |
| 2027-02-04 | 2027-02-04 | Compare closed months and the settled part of the large tables (37, plan then before). First run of 52\_new\_matviews.sql. Last backup of the new server checked. Tell all report and portal users about Saturday. | Piotr, Sharon | Leaves 40 minutes of comparing for the night. |   |
| 2027-02-05 | 2027-02-05 | Noon: weather, final check (23, final=1), standby and backup seen, names for the night. Go/no-go for Saturday. | Linh, Piotr, Kwame | If ice is forecast: stop here, use the reserve. Nothing is lost, the live copy carries on. |   |
| 2027-02-06 | 2027-02-07 | THE MOVE, Sat 22:00 to Sun 04:00. See "Run sheet". | Everyone | 27 days after Night 1. Leaves one reserve weekend before the policy date. |   |
| 2027-02-07 | 2027-02-14 | FALLBACK WEEK. Old server follows the new one, never more than minutes behind. Nobody changes anything: no purge, no new partitions, no FlowDeck or database changes, no vacuumlo. See "Return". | Kwame watches | C.6: seven days, through the end of Sunday 14 Feb. |   |
| 2027-02-08 | 2027-02-08 | First Monday, and big-game orders start. Piotr on the floor from 05:00. Jean's team opens ten load photos and ten damage photos, old and new, before 08:30. | Piotr, Jean Warren |   |   |
| 2027-02-11 | 2027-02-11 | LAST DAY a rehearsal can count for the reserve date. | Piotr | Only matters if the move has not happened. |   |
| 2027-02-15 | 2027-02-15 | Linh and Piotr agree the week is over, in writing. 70\_cleanup.sql on the old server, then the new. From here there is no way back. | Linh, Piotr |   |   |
| 2027-02-16 | 2027-02-16 | Shut down cdc-wes-db1 and rdc-wes-db2. One last backup of the old database kept on the NAS. | Kwame |   |   |
| 2027-02-18 | 2027-02-18 | UNPLUG cdc-wes-db1 (Concord) and rdc-wes-db2 (Statesville). Tell Carmen. | Kwame, Carmen | Ten days before the policy date. |   |
| 2027-02-20 | 2027-02-21 | (reserve) THE MOVE, Sat 22:00 to Sun 04:00, if 6 February was lost. The fallback week then ends at midnight on Sunday 28 Feb, the same midnight the policy allows. The old pair must be disconnected at that midnight, with nothing to spare. | Everyone | There is no third date that meets both the agreement and the policy. |   |
| 2027-02-25 | 2027-02-25 | Unplug the other two Red Hat / CentOS 7 machines: test server cdc-wes-tst1 and monitoring cdc-mon1. Check the system version of rf-gw1/2, plc-br1, voxpick1, uwh-int2 and uwh-web3: the list does not say. | Kwame, Carmen | The policy covers these too. They are not in anybody's plan yet. |   |
| 2027-02-28 | 2027-02-28 | POLICY DATE. Nothing on Red Hat or CentOS 7 connected after today. | Carmen | Condition 4. |   |
| 2027-03-27 | 2027-03-29 | (proposed) FlowDeck 8.4, in the 30 hour Easter window. Its own plan, its own approval. A test server on Red Hat 9 is needed first, and the claims portal and reports must be changed, because 8.4 moves the photos. | Linh, Benjamin | Cannot be undone except by restoring a backup. See the Word document, section 6. |   |

**Sheet: Run sheet**

| Run sheet: the night of Saturday 6 to Sunday 7 February 2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Change the minutes after the rehearsal and every time below follows. "Latest" is the last moment each step can end and still leave room to go back. Write the real times in. Scripts are in the sql folder. Same sheet for the reserve night: change the date in C4. |   |   |   |   |   |   |   |   |   |   |   |
|   | Saturday | 2027-02-06 |   |   |   |   |   |   |   |   |   |
|   | Window opens | 22:00 |   |   |   |   |   |   |   |   |   |
|   | Window closes (Sunday) | 04:00 |   |   |   |   |   |   |   |   |   |
|   | Minutes at the end that belong to Controls | 30 |   |   |   |   |   |   |   |   |   |
|   | Minutes to go back (40 from Piotr's estimate + 25 for the PLC bridge to register again, which that estimate does not mention) | 65 |   |   |   |   |   |   |   |   |   |
|   | FlowDeck must be up and left alone by | 2027-02-07 03:30 |   |   |   |   |   |   |   |   |   |
|   | LATEST DECISION TIME (Sunday) | 2027-02-07 02:25 |   |   |   |   |   |   |   |   |   |
|   | Planned decision / spare time before the latest | 01:40 / 45 min |   |   |   |   |   |   |   |   |   |
| # | Step | Minutes | Start | End | Latest end | Who | Script | How we know it worked | If not | Real start | Real end |
| 0a | From 19:00, nobody waits on these: weather and roads; people here; backup of the new server from today; standby cdc-wes-db2n following; live copy under 1 minute behind; photos to fetch under 100; tonight's 23:00 dump on the old server switched off. |   |   |   |   | Piotr, Kwame, Linh | 34, 35, 33 | Every item on the "Checks" sheet, part 1 | Do not start. Use the reserve weekend. |   |   |
| 0b | 21:45 call opens. Roll call. Read the latest decision time out loud. |   |   |   |   | Sharon or Benjamin chairs |   | Linh, Piotr, Kwame, Controls, label and ERP owner, VoxPick contact on the line | Wait up to 15 minutes for Linh, Piotr, Kwame. Without all three, do not start. |   |   |
| 1 | Close waves, stop the ERP interface, run the conveyor empty | 25 | 2027-02-06 22:00 | 2027-02-06 22:25 | 2027-02-06 23:10 | Linh, Piotr |   | Last outbound trailer closed, no open waves, belts empty | Wait. Every minute comes off the spare time. |   |   |
| 2 | Stop FlowDeck, scheduler, RF gateways, voice relay, PLC bridge, labels, yard app, claims portal, reports, slotting. Comment out the postgres crontab on the old server (jobs at 02:00, 03:30, 04:40). | 10 | 2027-02-06 22:25 | 2027-02-06 22:35 | 2027-02-06 23:20 | Piotr, Kwame, owners |   | Handhelds show "no connection" | Find the one still running: 50 will name it |   |   |
| 3 | Close the old database and let the new one catch up | 10 | 2027-02-06 22:35 | 2027-02-06 22:45 | 2027-02-06 23:30 | Piotr | 50\_old\_close.sql on OLD | Says OLD DATABASE CLOSED. THE NEW SERVER HAS EVERYTHING. | Over 10 minutes behind: call off. Cheap: the live copy carries on. |   |   |
| 4 | Last photos, tote positions, PLC heartbeat, sequences | 10 | 2027-02-06 22:45 | 2027-02-06 22:55 | 2027-02-06 23:40 | Piotr | 51\_new\_finish.sql on NEW | 0 photos missing, 0 sequences wrong | Run it again, it picks up where it stopped. Twice: call off. |   |   |
| 5 | Compare old and new: counts and sums. At the same time refresh the three materialized views (35 minutes). | 40 | 2027-02-06 22:55 | 2027-02-06 23:35 | 2027-02-07 00:20 | Piotr (4 windows), Kwame (1) | 37\_new\_compare.sql step=night; 52\_new\_matviews.sql | Report step shows no row | One small table differs: copy it again and compare it again. More than that, or not clean by the latest end: call off. |   |   |
| 6 | Open the return path, then let clients in. POINT OF CHANGE: after this, calling off means copying again before the reserve weekend. | 10 | 2027-02-06 23:35 | 2027-02-06 23:45 | 2027-02-07 00:30 | Piotr | 53 on NEW, 54 on OLD, 55 on NEW, 60 into cron | RETURN PATH READY, then NEW DATABASE OPEN | Return path cannot be made: call off. We do not go without a way back. |   |   |
| 7 | Point every client at the new server and start FlowDeck: wes-db.uwharrie.lan to 10.40.12.31; relay target to 10.40.12.31; restart ERP pool, RF gateways, PLC bridge, labels, yard app, portal, reports. Flush DNS on each. | 30 | 2027-02-06 23:45 | 2027-02-07 00:15 | 2027-02-07 01:00 | Kwame, owners | "Connections" sheet, one tick each | Every login on the sheet seen on the new server | A client that cannot log in: 15 minutes on it. Essential ones: FlowDeck, RF, voice, PLC, labels, ERP, yard. |   |   |

… (the rest is in the original file)

## sql/00\_settings.sql

[Open the file](output/sql/00_settings.sql) · SQL code, 1 KB

```
-- 00_settings.sql   Read by every other script (\ir 00_settings.sql). Change addresses here and nowhere else.
-- FlowDeck move, Concord. Case 41872.
--
-- OLD = cdc-wes-db1  (10.40.12.21, PostgreSQL 11.22)      NEW = cdc-wes-db1n (10.40.12.31, PostgreSQL 16.15)
-- For the rehearsal OLD is cdc-wes-tst1: edit old_conn on your copy, nothing else changes.
--
-- Who runs what: every script starts with "RUN ON: OLD" or "RUN ON: NEW". Log on to that machine, then
--   sudo -iu postgres;  cd /var/lib/pgsql/move;  psql -X -d flowdeck -f <script>
-- Scripts stop at the first error. Nothing after an error has been run.
--
-- No password appears in these files. On both machines ~postgres/.pgpass (mode 0600) holds one line per target:
--   10.40.12.21:5432:*:fd_move:<password>
--   10.40.12.31:5432:*:fd_move:<password>

\set ON_ERROR_STOP on
\set QUIET on
\pset pager off
\set old_conn 'host=10.40.12.21 port=5432 dbname=flowdeck user=fd_move sslmode=require connect_timeout=10 passfile=/var/lib/pgsql/.pgpass'
\set new_conn 'host=10.40.12.31 port=5432 dbname=flowdeck user=fd_move sslmode=require connect_timeout=10 passfile=/var/lib/pgsql/.pgpass'
\set pwfile   '/var/lib/pgsql/move/passwords.sql'
```

## sql/01\_tools\_both.sql

[Open the file](output/sql/01_tools_both.sql) · SQL code, 18 KB

```
-- 01_tools_both.sql
-- RUN ON: OLD in the 9-10 January window (called by 10_old_prepare.sql), and
--         NEW after the schema is loaded (called by 22_new_after_schema.sql).
-- Safe to run again. Everything lives in its own schema, "mig", and 70_cleanup.sql removes it.
-- Works on PostgreSQL 11 and 16. Uses no MD5, because the new server refuses it.

SET client_min_messages = warning;
CREATE SCHEMA IF NOT EXISTS mig;
REVOKE ALL ON SCHEMA mig FROM PUBLIC;

-- ---------------------------------------------------------------- what moves, and in which load
CREATE TABLE IF NOT EXISTS mig.move_table (
  tab   text PRIMARY KEY,              -- schema.table
  wave  int,                           -- 1 small and reference, 2 large open, 3 monthly partitions, 4 change log; null = not copied
  how   text NOT NULL);                -- live copy / copied on the night / expires

TRUNCATE mig.move_table;
INSERT INTO mig.move_table(tab, wave, how)
SELECT t, 1, 'live copy' FROM unnest(ARRAY[
  'audit.login_history',
  'cfg.device','cfg.label_template','cfg.location','cfg.operator','cfg.parameter','cfg.printer','cfg.printer_map_legacy',
  'cfg.reason_code','cfg.site','cfg.sorter','cfg.sorter_lane','cfg.user_account','cfg.user_role','cfg.wave_template','cfg.zone',
  'cust.uw_claim','cust.uw_slot_result','cust.uw_store_calendar',
  'event.alert','event.battery_swap',
  'intf.host_ack','intf.item_staging','intf.job_run','intf.order_staging',
  'inv.adjustment','inv.cycle_count','inv.hold','inv.item','inv.item_slot','inv.item_uom','inv.lot','inv.lot_alias','inv.on_hand','inv.replen_task',
  'lab.label_queue','lab.serial_block',
  'ord.allocation','ord.customer','ord.order_header','ord.order_note','ord.route','ord.substitution',
  'pick.assignment','pick.labor_std','pick.short_pick','pick.tote','pick.voice_session','pick.wave','pick.wave_order','pick.wave_release_queue',
  'recv.appointment','recv.damage_photo','recv.po_line','recv.purchase_order','recv.receipt','recv.receipt_line',
  'rpt.daily_lane_totals','rpt.hourly_throughput','rpt.operator_day',
  'ship.bol','ship.load_photo','ship.load_plan','ship.stop','ship.trailer',
  -- added by FlowDeck 7.9
  'intf.outbound_retry','event.lane_balance','cfg.dock_profile']) t
UNION ALL
SELECT t, 2, 'live copy' FROM unnest(ARRAY[
  'intf.inbound_message','intf.outbound_message','inv.movement','inv.lpn','lab.label_print_log',
  'ord.order_line','ship.carton','event.exception_log']) t
UNION ALL SELECT 'audit.change_log', 4, 'live copy'
UNION ALL SELECT t, NULL, 'copied on the night' FROM unnest(ARRAY['rt.plc_heartbeat','rt.tote_position']) t;

-- Monthly partitions are read from the database, because the list changes every month.
-- January 2026 is dropped by the monthly purge on 3 February, before the move, so it is not copied.
INSERT INTO mig.move_table(tab, wave, how)
SELECT format('%I.%I', n.nspname, c.relname),
       CASE WHEN c.relname LIKE '%\_p2026\_01' THEN NULL ELSE 3 END,
       CASE WHEN c.relname LIKE '%\_p2026\_01' THEN 'expires' ELSE 'live copy' END
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid AND c.relkind = 'r' JOIN pg_namespace n ON n.oid = c.relnamespace
 WHERE i.inhparent IN ('event.scan_event'::regclass,'event.divert_event'::regclass,'event.conveyor_fault'::regclass,'pick.pick_task'::regclass);

-- One look at every table: is it on the list, does it exist, can changes to it be copied?
CREATE OR REPLACE VIEW mig.table_check AS
WITH here AS (
  SELECT c.oid, format('%I.%I', n.nspname, c.relname) AS tab, c.relpersistence, c.relreplident
    FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE c.relkind = 'r' AND n.nspname NOT IN ('pg_catalog','information_schema','mig') AND n.nspname !~ '^pg_')
SELECT coalesce(h.tab, m.tab) AS tab, m.wave, m.how,
  CASE
    WHEN m.tab IS NULL THEN 'NOT ON THE LIST'
    WHEN h.tab IS NULL THEN 'ON THE LIST BUT NOT IN THE DATABASE'
    WHEN h.relpersistence <> 'p' AND m.wave IS NOT NULL THEN 'UNLOGGED TABLE IN A LIVE COPY'
    WHEN m.wave IS NOT NULL AND h.relreplident <> 'f'
     AND NOT EXISTS (SELECT 1 FROM pg_index x WHERE x.indrelid = h.oid AND x.indisvalid
                       AND ((h.relreplident = 'd' AND x.indisprimary) OR (h.relreplident = 'i' AND x.indisreplident)))
      THEN 'NO ROW IDENTITY: updates would fail on the old server'
    ELSE 'ok' END AS verdict
  FROM here h FULL JOIN mig.move_table m ON m.tab = h.tab;

-- ---------------------------------------------------------------- client logins
CREATE TABLE IF NOT EXISTS mig.client_role (rolname text PRIMARY KEY);
INSERT INTO mig.client_role VALUES
  ('flowdeck_owner'),('flowdeck_app'),('rf_gateway'),('plc_bridge'),('labelwright'),('voxpick'),
  ('host_erp'),('ugs_bi'),('yardapp'),('claims_portal'),('slotting')
ON CONFLICT DO NOTHING;                -- monitor, repl and fd_move stay open

-- Shut: clients are refused loudly. A program that was missed cannot write to the wrong side unnoticed.
CREATE OR REPLACE FUNCTION mig.close_doors() RETURNS int LANGUAGE plpgsql AS $$
DECLARE r text; n int;
BEGIN
  FOR r IN SELECT rolname FROM mig.client_role LOOP EXECUTE format('ALTER ROLE %I NOLOGIN', r); END LOOP;
  SELECT count(pg_terminate_backend(a.pid)) INTO n FROM pg_stat_activity a
   WHERE a.usename IN (SELECT rolname FROM mig.client_role);
  RETURN n;
END $$;
CREATE OR REPLACE FUNCTION mig.open_doors() RETURNS void LANGUAGE plpgsql AS $$
DECLARE r text;
BEGIN FOR r IN SELECT rolname FROM mig.client_role LOOP EXECUTE format('ALTER ROLE %I LOGIN', r); END LOOP; END $$;

-- ---------------------------------------------------------------- marks and heartbeat
CREATE TABLE IF NOT EXISTS mig.mark (name text PRIMARY KEY, lsn pg_lsn, at timestamptz NOT NULL DEFAULT clock_timestamp());
CREATE TABLE IF NOT EXISTS mig.heartbeat (id int PRIMARY KEY, at timestamptz NOT NULL);

-- ---------------------------------------------------------------- copy one small table over the wire
CREATE OR REPLACE FUNCTION mig.copy_table_from(p_conn text, p_tab text) RETURNS bigint LANGUAGE plpgsql AS $$
DECLARE v_cols text; v_defs text; n bigint;
BEGIN
  SELECT string_agg(quote_ident(attname), ',' ORDER BY attnum),
         string_agg(quote_ident(attname) || ' ' || format_type(atttypid, atttypmod), ',' ORDER BY attnum)
    INTO v_cols, v_defs FROM pg_attribute WHERE attrelid = p_tab::regclass AND attnum > 0 AND NOT attisdropped;
  EXECUTE format('TRUNCATE %s', p_tab::regclass);
  EXECUTE format('INSERT INTO %s(%s) SELECT * FROM public.dblink(%L, %L) AS t(%s)',
                 p_tab::regclass, v_cols, p_conn, format('SELECT %s FROM %s', v_cols, p_tab), v_defs);
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;

-- ---------------------------------------------------------------- sequences
-- Sets every local sequence to the other side's value plus p_gap. Never moves a sequence backwards.
CREATE OR REPLACE FUNCTION mig.sync_sequences(p_conn text, p_gap bigint)
RETURNS TABLE(seq text, other_side bigint, set_to bigint) LANGUAGE plpgsql AS $$
DECLARE r record; v_here bigint; v_left int;
BEGIN
  CREATE TEMP TABLE IF NOT EXISTS seq_other(s text PRIMARY KEY, v bigint);
  DELETE FROM seq_other;
  INSERT INTO seq_other SELECT * FROM public.dblink(p_conn,
     $q$SELECT format('%I.%I', schemaname, sequencename), last_value FROM pg_sequences WHERE schemaname <> 'mig'$q$) AS t(s text, v bigint);
  SELECT count(*) INTO v_left FROM (
     SELECT format('%I.%I', schemaname, sequencename) AS s FROM pg_sequences WHERE schemaname <> 'mig') l FULL JOIN seq_other o USING (s)
     WHERE l.s IS NULL OR o.s IS NULL;
  IF v_left > 0 THEN RAISE EXCEPTION '% sequence(s) exist on one side only', v_left; END IF;
  FOR r IN SELECT s, v FROM seq_other WHERE v IS NOT NULL ORDER BY s LOOP
    SELECT p.last_value INTO v_here FROM pg_sequences p WHERE format('%I.%I', p.schemaname, p.sequencename) = r.s;
    IF coalesce(v_here, 0) < r.v + p_gap THEN PERFORM setval(r.s::regclass, r.v + p_gap, true); END IF;

… (the rest is in the original file)
```

## sql/10\_old\_prepare.sql

[Open the file](output/sql/10_old_prepare.sql) · SQL code, 5 KB

```
-- 10_old_prepare.sql
-- RUN ON: OLD (cdc-wes-db1), in the Saturday 9 January window, with FlowDeck stopped, BEFORE the 7.9 installer.
-- Reserve: 16 January. Nothing in here may run during the freeze (to Sunday 3 January).
--   psql -X -d flowdeck -v fd_move_pw="$(cat ~/move/fd_move.pw)" -f 10_old_prepare.sql
--   then:  sudo systemctl restart postgresql-11        (needed for wal_level)
--   then:  psql -X -d flowdeck -f 11_old_check.sql     (again after the 7.9 installer)
\ir 00_settings.sql
\if :{?fd_move_pw} \else \echo 'Give the password: -v fd_move_pw=...' \quit \endif

-- 1. Settings. wal_level and the two limits take effect at the restart.
--    max_worker_processes is left alone on purpose: raising it here would stop the Statesville standby.
--    Also left alone: wal_keep_segments (Statesville needs it), password_encryption, bytea_output.
ALTER SYSTEM SET wal_level = 'logical';
ALTER SYSTEM SET max_replication_slots = 10;        -- was 2
ALTER SYSTEM SET max_wal_senders = 12;              -- was 5

-- 2. The login used only for the move. Its password is stored as SCRAM because the new server is in FIPS mode
--    and cannot answer an MD5 request. The existing pg_hba.conf line (hostssl flowdeck all 10.40.12.0/24 md5)
--    already lets it in: PostgreSQL uses SCRAM on an "md5" line when the stored password is SCRAM.
SET password_encryption = 'scram-sha-256';
SET log_statement = 'none';
SELECT 'CREATE ROLE fd_move' WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'fd_move') \gexec
ALTER ROLE fd_move LOGIN REPLICATION PASSWORD :'fd_move_pw';
RESET password_encryption;
SELECT format('GRANT USAGE ON SCHEMA %I TO fd_move', nspname), format('GRANT SELECT ON ALL TABLES IN SCHEMA %I TO fd_move', nspname),
       format('GRANT SELECT ON ALL SEQUENCES IN SCHEMA %I TO fd_move', nspname)
  FROM pg_namespace WHERE nspname NOT IN ('information_schema') AND nspname !~ '^pg_' AND nspname NOT IN ('mig') \gexec
-- photos: fd_move must be able to read every photo, so it joins whichever logins own them
SELECT DISTINCT format('GRANT %I TO fd_move', pg_get_userbyid(lomowner)) FROM pg_largeobject_metadata
 WHERE pg_get_userbyid(lomowner) <> 'postgres' \gexec
SELECT format('GRANT SELECT ON LARGE OBJECT %s TO fd_move', oid) FROM pg_largeobject_metadata WHERE pg_get_userbyid(lomowner) = 'postgres' \gexec
GRANT flowdeck_owner, flowdeck_app TO fd_move;

-- 3. February and March 2027 partitions, made now so that both servers have them before copying starts.
--    A partition made later would exist on one side only, and its rows would be left behind without any error.
--    From here on /opt/flowdeck/jobs/make_partitions.sh must say CREATE TABLE IF NOT EXISTS, or it fails on 25 January.
SELECT format('CREATE TABLE IF NOT EXISTS %s_p%s PARTITION OF %s FOR VALUES FROM (%L) TO (%L)',
              p, to_char(m, 'YYYY_MM'), p, m::date, (m + interval '1 month')::date),
       format('ALTER TABLE %s_p%s OWNER TO flowdeck_owner', p, to_char(m, 'YYYY_MM'))
  FROM unnest(ARRAY['event.scan_event','event.divert_event','event.conveyor_fault','pick.pick_task']) p,
       unnest(ARRAY['2027-02-01','2027-03-01']::timestamp[]) m \gexec

-- 4. Tables without a primary key. Once a table is in a live copy, PostgreSQL REFUSES updates and deletes on it
--    unless it can name the row. At Concord that would stop the ERP acknowledgements and the wave release queue.
--    intf.host_ack: its only unique index is partial (status <> 'X'), which cannot be used. A numbered column gives it a key,
--    and lets the OLD server (version 11) find rows fast enough if changes have to flow back. About 4.1 million rows; a minute or two.
SELECT NOT EXISTS (SELECT 1 FROM pg_attribute WHERE attrelid = 'intf.host_ack'::regclass AND attname = 'row_id' AND NOT attisdropped) AS need_row_id \gset
\if :need_row_id
  ALTER TABLE intf.host_ack ADD COLUMN row_id bigint GENERATED BY DEFAULT AS IDENTITY;
  ALTER TABLE intf.host_ack ADD CONSTRAINT host_ack_pkey PRIMARY KEY (row_id);
\endif
ALTER TABLE pick.wave_release_queue REPLICA IDENTITY USING INDEX ux_wave_release_queue_wave_id_seq_no;
ALTER TABLE inv.lot_alias           REPLICA IDENTITY FULL;   -- unique index allows empty alias_code, so it cannot be used
ALTER TABLE cfg.printer_map_legacy  REPLICA IDENTITY FULL;   -- no index at all; 311 rows
ALTER TABLE event.exception_log     REPLICA IDENTITY FULL;   -- "append only", but purge.sh deletes from it on the 3rd
ALTER TABLE rpt.daily_lane_totals   REPLICA IDENTITY FULL;   -- emptied and refilled at 03:30

-- 5. Helper for reading the other server, and the move tools.
CREATE EXTENSION IF NOT EXISTS dblink WITH SCHEMA public;
\ir 01_tools_both.sql
GRANT USAGE ON SCHEMA mig TO fd_move;
GRANT SELECT ON ALL TABLES IN SCHEMA mig TO fd_move;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA mig TO fd_move;
REVOKE EXECUTE ON FUNCTION mig.close_doors(), mig.open_doors() FROM PUBLIC, fd_move;

\echo 'Done. Restart PostgreSQL 11 now, then run 11_old_check.sql.'
```

## sql/11\_old\_check.sql

[Open the file](output/sql/11_old_check.sql) · SQL code, 3 KB

```
-- 11_old_check.sql
-- RUN ON: OLD. After the restart, again after the FlowDeck 7.9 installer, and before every load. Reads only, apart from
-- refreshing the table list and the read permission for the move login.
\ir 00_settings.sql
\ir 01_tools_both.sql
SELECT format('GRANT SELECT ON ALL TABLES IN SCHEMA %I TO fd_move', nspname), format('GRANT SELECT ON ALL SEQUENCES IN SCHEMA %I TO fd_move', nspname)
  FROM pg_namespace WHERE nspname <> 'information_schema' AND nspname !~ '^pg_' \gexec
GRANT USAGE ON SCHEMA mig TO fd_move;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA mig TO fd_move;
REVOKE EXECUTE ON FUNCTION mig.close_doors(), mig.open_doors() FROM PUBLIC, fd_move;

\echo '--- settings'
SELECT name, setting FROM pg_settings WHERE name IN ('wal_level','max_replication_slots','max_wal_senders','wal_keep_segments','server_version','TimeZone') ORDER BY 1;
\echo '--- tables with a problem (must be empty)'
SELECT tab, verdict FROM mig.table_check WHERE verdict <> 'ok' ORDER BY 1;
CREATE TEMP VIEW unreadable AS
SELECT p.tab, p.photo_id, p.image_lo FROM mig.photo_row p JOIN pg_largeobject_metadata m ON m.oid = p.image_lo
 WHERE NOT pg_has_role('fd_move', m.lomowner, 'USAGE')
   AND NOT EXISTS (SELECT 1 FROM aclexplode(m.lomacl) e WHERE e.grantee IN (0, (SELECT oid FROM pg_roles WHERE rolname = 'fd_move')) AND e.privilege_type = 'SELECT');
\echo '--- photos by owner, and photos the move login cannot read (must be 0)'
SELECT pg_get_userbyid(lomowner) AS owner, count(*) FROM pg_largeobject_metadata GROUP BY lomowner;
SELECT count(*) AS unreadable FROM unreadable;
\echo '--- columns that hold a photo handle (expected: ship.load_photo and recv.damage_photo only)'
SELECT attrelid::regclass, attname FROM pg_attribute a JOIN pg_class c ON c.oid = attrelid JOIN pg_namespace n ON n.oid = relnamespace
 WHERE atttypid = 'oid'::regtype AND attnum > 0 AND NOT attisdropped AND relkind IN ('r','p') AND nspname <> 'information_schema' AND nspname !~ '^pg_' AND nspname <> 'mig';
\echo '--- settings tied to a login or database (carry any row over by hand into 20_new_server.sql)'
SELECT coalesce(d.datname, '(all)') AS db, coalesce(r.rolname, '(all)') AS login, s.setconfig FROM pg_db_role_setting s
  LEFT JOIN pg_database d ON d.oid = s.setdatabase LEFT JOIN pg_roles r ON r.oid = s.setrole;
\echo '--- login memberships (same)'
SELECT r.rolname AS login, g.rolname AS member_of FROM pg_auth_members m JOIN pg_roles r ON r.oid = m.member JOIN pg_roles g ON g.oid = m.roleid
 WHERE g.rolname !~ '^pg_' AND r.rolname <> 'fd_move';
\echo '--- who is connected now (compare with the connections list; repeat at 03:45, 05:05, 06:05 and a weekday noon)'
SELECT usename, application_name, client_addr, count(*) FROM pg_stat_activity WHERE backend_type = 'client backend' GROUP BY 1,2,3 ORDER BY 1,3;

DO $$ DECLARE v text;
BEGIN
  IF current_setting('wal_level') <> 'logical' THEN RAISE EXCEPTION 'wal_level is %, PostgreSQL has not been restarted', current_setting('wal_level'); END IF;
  SELECT string_agg(tab || ' (' || verdict || ')', '; ') INTO v FROM mig.table_check WHERE verdict <> 'ok';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, do not start copying: %', v; END IF;
  IF EXISTS (SELECT 1 FROM unreadable) THEN RAISE EXCEPTION 'STOP: fd_move cannot read some photos'; END IF;
END $$;
\echo 'OLD SERVER CHECK PASSED'
```

## sql/12\_old\_check\_passwords.sql

[Open the file](output/sql/12_old_check_passwords.sql) · SQL code, 1 KB

```
-- 12_old_check_passwords.sql
-- RUN ON: OLD, any time (reads only, allowed in the freeze).
-- The old server stores passwords as MD5. The new one cannot use those, so each password has to be set again there, as SCRAM,
-- from the real password. This checks that the passwords collected from the system owners are the ones in use,
-- so that no client needs a new password on the night. Passwords come from passwords.sql (see 20_new_server.sql).
\ir 00_settings.sql
\i :pwfile
SELECT a.rolname, CASE WHEN a.rolpassword = 'md5' || md5(p.pw || a.rolname) THEN 'ok' ELSE 'WRONG PASSWORD IN FILE' END AS verdict
  FROM (VALUES ('flowdeck_owner', :'pw_flowdeck_owner'), ('flowdeck_app', :'pw_flowdeck_app'), ('rf_gateway', :'pw_rf_gateway'),
               ('plc_bridge', :'pw_plc_bridge'), ('labelwright', :'pw_labelwright'), ('voxpick', :'pw_voxpick'), ('host_erp', :'pw_host_erp'),
               ('ugs_bi', :'pw_ugs_bi'), ('yardapp', :'pw_yardapp'), ('claims_portal', :'pw_claims_portal'), ('slotting', :'pw_slotting'),
               ('monitor', :'pw_monitor')) p(rolname, pw)
  JOIN pg_authid a USING (rolname) ORDER BY 2 DESC, 1;
```

## sql/20\_new\_server.sql

[Open the file](output/sql/20_new_server.sql) · SQL code, 5 KB

```
-- 20_new_server.sql
-- RUN ON: NEW (cdc-wes-db1n) connected to "postgres". Not in production, so allowed during the freeze.
--   psql -X -d postgres -f 20_new_server.sql     then:  sudo systemctl restart postgresql-16
-- passwords.sql (mode 0600, never mailed) holds one line per login:   \set pw_flowdeck_app 'the-current-password'
\ir 00_settings.sql
\i :pwfile

-- 1. Settings carried over from the old server. The new cluster was left "as installed", which means UTC and 100 connections.
ALTER SYSTEM SET timezone = 'America/New_York';      -- 55 time columns carry no zone and FlowDeck schedules by server time: UTC would shift them 5 hours
ALTER SYSTEM SET log_timezone = 'America/New_York';
ALTER SYSTEM SET datestyle = 'iso, mdy';
ALTER SYSTEM SET bytea_output = 'escape';            -- LabelWright needs it
ALTER SYSTEM SET max_connections = 400;
ALTER SYSTEM SET work_mem = '32MB';
ALTER SYSTEM SET effective_cache_size = '512GB';
ALTER SYSTEM SET shared_preload_libraries = 'pg_stat_statements';
ALTER SYSTEM SET checkpoint_timeout = '15min';
ALTER SYSTEM SET max_wal_size = '64GB';
ALTER SYSTEM SET autovacuum_max_workers = 6;
ALTER SYSTEM SET autovacuum_vacuum_cost_limit = 2000;
ALTER SYSTEM SET log_min_duration_statement = 2000;
ALTER SYSTEM SET jit = off;                          -- on by default since version 12; FlowDeck has always run without it
-- 2. For the move itself, the way back and the Statesville standby
ALTER SYSTEM SET wal_level = 'logical';
ALTER SYSTEM SET max_wal_senders = 12;
ALTER SYSTEM SET max_replication_slots = 12;
ALTER SYSTEM SET max_worker_processes = 24;
ALTER SYSTEM SET max_logical_replication_workers = 8;
ALTER SYSTEM SET max_sync_workers_per_subscription = 1;   -- one table at a time: at most 38 MB/s, under the 40 MB/s the floor can stand
ALTER SYSTEM SET max_parallel_maintenance_workers = 4;
ALTER SYSTEM SET maintenance_work_mem = '8GB';            -- 2GB again after the move, see 70_cleanup.sql
ALTER SYSTEM SET wal_keep_size = '32GB';
ALTER SYSTEM SET max_slot_wal_keep_size = '500GB';        -- /pgwal is 900 GB
ALTER SYSTEM SET archive_mode = on;
ALTER SYSTEM SET archive_command = '/bin/true';           -- PLACEHOLDER. Kwame sets the real one with the backup job; 23_new_check.sql warns until then
-- Not carried over, because version 16 does not have them and would not start:
--   default_with_oids, operator_precedence_warning, stats_temp_directory, wal_keep_segments (now wal_keep_size)
-- Left as built and signed: FIPS, ssl, password_encryption (SCRAM), pg_hba.conf "hostssl all all 10.0.0.0/8 scram-sha-256".
-- pg_hba.conf needs one more line of the same kind on each new server, for the standby ("all" does not include replication):
--   cdc-wes-db1n:  hostssl replication repl 10.60.4.31/32 scram-sha-256
--   cdc-wes-db2n:  hostssl replication repl 10.40.12.31/32 scram-sha-256

-- 3. Logins, with the passwords they already use, stored as SCRAM
SET log_statement = 'none';
SET log_min_duration_statement = -1;
SET password_encryption = 'scram-sha-256';
SELECT format('CREATE ROLE %I', r) FROM unnest(ARRAY['flowdeck_owner','flowdeck_app','rf_gateway','plc_bridge','labelwright','voxpick','host_erp',
       'ugs_bi','yardapp','claims_portal','slotting','monitor','repl','fd_move']) r
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) \gexec
ALTER ROLE flowdeck_owner LOGIN CREATEDB    PASSWORD :'pw_flowdeck_owner';
ALTER ROLE flowdeck_app   LOGIN             PASSWORD :'pw_flowdeck_app';
ALTER ROLE rf_gateway     LOGIN             PASSWORD :'pw_rf_gateway';
ALTER ROLE plc_bridge     LOGIN             PASSWORD :'pw_plc_bridge';
ALTER ROLE labelwright    LOGIN             PASSWORD :'pw_labelwright';
ALTER ROLE voxpick        LOGIN             PASSWORD :'pw_voxpick';        -- used by the voice relay, which speaks SCRAM for it
ALTER ROLE host_erp       LOGIN             PASSWORD :'pw_host_erp';
ALTER ROLE ugs_bi         LOGIN             PASSWORD :'pw_ugs_bi';
ALTER ROLE yardapp        LOGIN             PASSWORD :'pw_yardapp';
ALTER ROLE claims_portal  LOGIN             PASSWORD :'pw_claims_portal';
ALTER ROLE slotting       LOGIN             PASSWORD :'pw_slotting';
ALTER ROLE monitor        LOGIN             PASSWORD :'pw_monitor';
ALTER ROLE repl           LOGIN REPLICATION PASSWORD :'pw_repl';
ALTER ROLE fd_move        LOGIN REPLICATION PASSWORD :'pw_fd_move';
GRANT flowdeck_owner, flowdeck_app TO fd_move;

SELECT rolname, CASE WHEN rolpassword LIKE 'SCRAM-SHA-256$%' THEN 'ok' ELSE 'NOT SCRAM' END AS password FROM pg_authid WHERE rolcanlogin AND rolname <> 'postgres' ORDER BY 1;
\echo 'Restart PostgreSQL 16 now.'
```

## sql/21\_new\_database.sql

[Open the file](output/sql/21_new_database.sql) · SQL code, 2 KB

```
-- 21_new_database.sql
-- RUN ON: NEW, connected to "postgres". Also used to start again from nothing after a rehearsal or an abandoned night:
--   first on NEW  psql -X -d flowdeck -f 71_new_forget_copy.sql ,  then  dropdb flowdeck ,  then this.
--   psql -X -d postgres -f 21_new_database.sql
\ir 00_settings.sql
-- The new cluster's own default is C.UTF-8, which would sort names and codes in a different order. FlowDeck has always run en_US.UTF-8.
CREATE DATABASE flowdeck OWNER postgres TEMPLATE template0 ENCODING 'UTF8' LC_COLLATE 'en_US.UTF-8' LC_CTYPE 'en_US.UTF-8';

-- Next, at the shell on NEW (Piotr). Take the schema from the OLD server AFTER FlowDeck 7.9 is on it; the 16 November file no longer fits.
-- Three things are left out on purpose and dealt with in 22_new_after_schema.sql:
--   the old Python language, the slotting function written in it, and the MD5 index (the new server refuses MD5).
--
--   export PGPASSFILE=/var/lib/pgsql/.pgpass
--   OLD='host=10.40.12.21 dbname=flowdeck user=fd_move sslmode=require'
--   /usr/pgsql-16/bin/pg_dump -Fc --schema-only -N mig --no-publications --no-subscriptions -d "$OLD" -f flowdeck.schema
--   pg_restore -l flowdeck.schema | grep -vE 'plpythonu|uw_slot_score|ux_inbound_message_payload_md5' > all.lst
--   grep -E ' (TABLE|SEQUENCE|IDENTITY|DEFAULT|VIEW|FUNCTION|SCHEMA|EXTENSION|COMMENT|ACL|TYPE|MATERIALIZED) |SEQUENCE OWNED BY|TABLE ATTACH' all.lst | grep -vE 'VIEW DATA' > 1_tables.lst
--   grep -E '[0-9] CONSTRAINT |INDEX ATTACH [^ ]+ [^ ]+_pkey|INDEX [^ ]+ ux_wave_release_queue_wave_id_seq_no' all.lst > 2_keys.lst
--   grep -E ' TRIGGER |FK CONSTRAINT ' all.lst > 3_last.lst
--   pg_restore --exit-on-error -d flowdeck -L 1_tables.lst flowdeck.schema
--   pg_restore --exit-on-error -d flowdeck -L 2_keys.lst  flowdeck.schema
--   psql -X -d flowdeck -f 22_new_after_schema.sql
-- After the last load and its indexes (32_new_indexes.sql):
--   pg_restore --exit-on-error -d flowdeck -L 3_last.lst  flowdeck.schema
```

## sql/22\_new\_after\_schema.sql

[Open the file](output/sql/22_new_after_schema.sql) · SQL code, 2 KB

```
-- 22_new_after_schema.sql
-- RUN ON: NEW, in flowdeck, after lists 1 and 2 have been restored (see 21_new_database.sql).
\ir 00_settings.sql
CREATE EXTENSION IF NOT EXISTS dblink WITH SCHEMA public;

-- Kwame's slotting function. The old one is Python 2 (plpythonu), which version 16 and Red Hat 9 do not have.
-- Two changes: has_key() is gone from Python 3, and Python 3 rounds exact halves to the even digit where Python 2 rounded them up.
-- The rounding is done explicitly so scores stay the same. 23_new_check.sql compares it with the old server.
CREATE EXTENSION IF NOT EXISTS plpython3u;
CREATE OR REPLACE FUNCTION cust.uw_slot_score(velocity numeric, cube numeric, level text) RETURNS numeric
    LANGUAGE plpython3u
    AS $$
# UGS slotting score - K. Sandoval 2018-03; Python 3 version for the move to PostgreSQL 16
from decimal import Decimal, ROUND_HALF_UP
w = {'A': 1.0, 'B': 0.82, 'C': 0.55}
if velocity is None or cube is None:
    return None
base = float(velocity) / max(float(cube), 0.01)
if level not in w:
    plpy.notice("no weight for level " + str(level))
score = base * w.get(level, 0.4)
return float(Decimal(score).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
$$;
ALTER FUNCTION cust.uw_slot_score(numeric, numeric, text) OWNER TO flowdeck_owner;

-- No MD5 index here. FlowDeck 7.9 must be set to intf.dedupe.hash = sha256 (done on the old server on 9 January).
\ir 01_tools_both.sql
GRANT USAGE ON SCHEMA mig TO fd_move;
GRANT SELECT ON ALL TABLES IN SCHEMA mig TO fd_move;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA mig TO fd_move;
REVOKE EXECUTE ON FUNCTION mig.close_doors(), mig.open_doors() FROM PUBLIC, fd_move;
SELECT format('GRANT SELECT ON ALL TABLES IN SCHEMA %I TO fd_move', nspname), format('GRANT SELECT ON ALL SEQUENCES IN SCHEMA %I TO fd_move', nspname)
  FROM pg_namespace WHERE nspname <> 'information_schema' AND nspname !~ '^pg_' \gexec

-- While copying, no client may write here. Client tests on the new server are finished before this point.
SELECT mig.close_doors() AS sessions_closed;
\echo 'Schema in place, client logins shut. Run 23_new_check.sql.'
```

## sql/23\_new\_check.sql

[Open the file](output/sql/23_new_check.sql) · SQL code, 7 KB

```
-- 23_new_check.sql
-- RUN ON: NEW, in flowdeck, after the schema is loaded, after the last load, and on Friday 5 February.
-- Compares what the two databases contain, object by object. Reads only. "final" adds the checks that only hold once loading is finished:
--   psql -X -d flowdeck -f 23_new_check.sql            psql -X -d flowdeck -v final=1 -f 23_new_check.sql
\ir 00_settings.sql
\if :{?final} \else \set final 0 \endif
SELECT dblink_connect('old', :'old_conn') AS old_server;

CREATE TEMP TABLE expected_gone(kind text, name text, why text);
INSERT INTO expected_gone VALUES
 ('index', 'intf.ux_inbound_message_payload_md5', 'MD5 is refused in FIPS mode; the sha256 index replaces it'),
 ('language', 'plpythonu', 'Python 2 does not exist on the new server; plpython3u replaces it'),
 ('language', 'plpython3u', 'replaces plpythonu'),
 ('extension', 'plpythonu', 'same'), ('extension', 'plpython3u', 'same');

\set objects 'SELECT CASE relkind WHEN ''r'' THEN ''table'' WHEN ''p'' THEN ''partitioned table'' WHEN ''i'' THEN ''index'' WHEN ''I'' THEN ''partitioned index'' WHEN ''S'' THEN ''sequence'' WHEN ''v'' THEN ''view'' WHEN ''m'' THEN ''materialized view'' END, format(''%I.%I'', nspname, relname), relpersistence::text || '' owner '' || pg_get_userbyid(relowner) FROM pg_class c JOIN pg_namespace n ON n.oid = relnamespace WHERE relkind IN (''r'',''p'',''i'',''I'',''S'',''v'',''m'') AND nspname NOT IN (''information_schema'',''mig'') AND nspname !~ ''^pg_'' AND NOT EXISTS (SELECT 1 FROM pg_depend e WHERE e.objid = c.oid AND e.classid = ''pg_class''::regclass AND e.deptype = ''e'') UNION ALL SELECT ''column'', format(''%I.%I.%I'', nspname, relname, attname), format_type(atttypid, atttypmod) || attnotnull::text || coalesce(pg_get_expr(d.adbin, d.adrelid), '''') FROM pg_attribute a JOIN pg_class c ON c.oid = attrelid JOIN pg_namespace n ON n.oid = relnamespace LEFT JOIN pg_attrdef d ON d.adrelid = attrelid AND d.adnum = attnum WHERE relkind IN (''r'',''p'') AND attnum > 0 AND NOT attisdropped AND nspname NOT IN (''information_schema'',''mig'') AND nspname !~ ''^pg_'' UNION ALL SELECT ''function'', format(''%I.%s'', nspname, p.oid::regprocedure), '''' FROM pg_proc p JOIN pg_namespace n ON n.oid = pronamespace WHERE nspname NOT IN (''information_schema'',''mig'',''public'') AND nspname !~ ''^pg_'' UNION ALL SELECT ''trigger'', format(''%s.%s'', tgrelid::regclass, tgname), tgenabled::text FROM pg_trigger WHERE NOT tgisinternal UNION ALL SELECT ''constraint'', format(''%s.%s'', conrelid::regclass, conname), replace(pg_get_constraintdef(oid), '' NOT VALID'', '''') FROM pg_constraint WHERE conrelid <> 0 AND contype IN (''p'',''f'',''u'',''c'',''x'') UNION ALL SELECT ''extension'', extname, '''' FROM pg_extension UNION ALL SELECT ''permission'', format(''%I.%I %s %s'', nspname, relname, CASE WHEN e.grantee = 0 THEN ''PUBLIC'' ELSE pg_get_userbyid(e.grantee) END, e.privilege_type), '''' FROM pg_class c JOIN pg_namespace n ON n.oid = relnamespace CROSS JOIN LATERAL aclexplode(relacl) e WHERE nspname NOT IN (''information_schema'',''mig'',''public'') AND nspname !~ ''^pg_'' AND e.grantee <> relowner'
CREATE TEMP TABLE o AS SELECT * FROM dblink('old', :'objects') AS t(kind text, name text, detail text);
CREATE TEMP TABLE n AS SELECT * FROM (:objects) AS t(kind, name, detail);

\echo '--- how many of each kind, old and new'
SELECT kind, count(o.kind) AS old, count(n.kind) AS new FROM o FULL JOIN n USING (kind, name) GROUP BY kind ORDER BY kind;

CREATE TEMP VIEW diff AS
SELECT kind, name, CASE WHEN n.kind IS NULL THEN 'MISSING ON NEW' WHEN o.kind IS NULL THEN 'ONLY ON NEW' ELSE 'DIFFERENT: ' || o.detail || ' | ' || n.detail END AS finding
  FROM o FULL JOIN n USING (kind, name)
 WHERE (o.kind IS NULL OR n.kind IS NULL OR o.detail IS DISTINCT FROM n.detail)
   AND NOT EXISTS (SELECT 1 FROM expected_gone g WHERE g.kind = kind AND g.name = name AND (g.kind, g.name) = (coalesce(o.kind, n.kind), coalesce(o.name, n.name)));
\echo '--- differences other than the ones we chose (indexes, triggers and foreign keys are missing until loading is finished)'
SELECT * FROM diff WHERE :final = 1 OR kind NOT IN ('index','partitioned index','trigger','constraint') ORDER BY 1, 2;

\echo '--- settings that must match the old server'
SELECT s.name, o.setting AS old, s.setting AS new, CASE WHEN o.setting = s.setting THEN 'ok' ELSE 'DIFFERENT' END AS verdict
  FROM pg_settings s JOIN dblink('old', $$SELECT name, setting FROM pg_settings WHERE name IN ('TimeZone','DateStyle','bytea_output','max_connections','lc_collate','lc_ctype')$$) AS o(name text, setting text) USING (name) ORDER BY 1;
SELECT datname, datcollate, datctype, datcollversion FROM pg_database WHERE datname = 'flowdeck';

\echo '--- encryption settings as built'
SHOW password_encryption;
\echo '    MD5 must be refused. An error on the next line is the right answer:'
\set ON_ERROR_STOP off
SELECT md5('x') AS "PROBLEM: MD5 works, this machine is not in FIPS mode";
\set ON_ERROR_STOP on

\echo '--- slotting score, old against new (must be 0 differences). Uses the last 20,000 slotting results as input'
WITH s AS (SELECT * FROM dblink('old', $$SELECT result_id, v, c, l, cust.uw_slot_score(v, c, l) FROM (
              SELECT result_id, (result_id % 9973) * 0.37 AS v, (item_id % 211) * 0.0125 AS c, (ARRAY['A','B','C','D'])[1 + result_id % 4] AS l
                FROM cust.uw_slot_result ORDER BY result_id DESC LIMIT 20000) x$$) AS t(id bigint, v numeric, c numeric, l text, old numeric))
SELECT count(*) AS compared, count(*) FILTER (WHERE old IS DISTINCT FROM cust.uw_slot_score(v, c, l)) AS differences FROM s;

\echo '--- indexes that did not finish building (must be empty)'
SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid AND (:final = 1 OR (SELECT relkind FROM pg_class WHERE oid = indexrelid) = 'i');
\echo '--- backup: the archive command must no longer be the placeholder'
SELECT current_setting('archive_command') AS archive_command, CASE WHEN current_setting('archive_command') = '/bin/true' THEN 'NOT SET YET' ELSE 'set' END AS verdict;

SELECT set_config('mig.final', :'final', false);
DO $$ DECLARE v text;
BEGIN
  IF NOT EXISTS (SELECT 1 FROM o WHERE name = 'intf.ux_inbound_message_payload_sha256') THEN
    RAISE EXCEPTION 'STOP: the sha256 duplicate-message index is not on the old server. Run flowdeck-admin dedupe-index there first'; END IF;
  SELECT string_agg(kind || ' ' || name, '; ') INTO v FROM diff WHERE current_setting('mig.final') = '1' OR kind NOT IN ('index','partitioned index','trigger','constraint');
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, old and new differ: %', left(v, 2000); END IF;
END $$;
SELECT dblink_disconnect('old');
\echo 'NEW SERVER CHECK PASSED'
```

## sql/24\_new\_drop\_expired.sql

[Open the file](output/sql/24_new_drop_expired.sql) · SQL code, 1 KB

```
-- 24_new_drop_expired.sql
-- RUN ON: NEW, on Wednesday 3 February after the 05:10 purge on the old server.
-- The purge drops January 2026 on OLD. Dropping a table is not carried by the live copy, so it is repeated here.
\ir 00_settings.sql
SELECT format('DROP TABLE %s', n.t) FROM (SELECT inhrelid::regclass::text AS t FROM pg_inherits JOIN pg_class c ON c.oid = inhrelid WHERE c.relkind = 'r') n
 WHERE n.t LIKE '%\_p2026\_01'
   AND NOT EXISTS (SELECT 1 FROM dblink(:'old_conn', $$SELECT inhrelid::regclass::text FROM pg_inherits$$) AS o(t text) WHERE o.t = n.t) \gexec
DELETE FROM mig.move_table WHERE how = 'expires' AND to_regclass(tab) IS NULL;
SELECT * FROM mig.move_table WHERE how = 'expires';
\echo 'Empty list = done. A row above means the purge did not run on the old server: tell Kwame, /pgdata there needs the space.'
```

## sql/30\_old\_add\_load.sql

[Open the file](output/sql/30_old_add_load.sql) · SQL code, 1 KB

```
-- 30_old_add_load.sql
-- RUN ON: OLD. Adds one load to the live copy. Follow at once with 31_new_start_load.sql on NEW.
--   psql -X -d flowdeck -v wave=1 -f 30_old_add_load.sql
-- wave 1 small and reference tables | 2 large open tables | 3 monthly partitions | 4 audit.change_log on its own
-- Why in loads: while a table is being copied the old server must keep all its log files. /pgwal has 71 GB free and cannot grow.
\ir 00_settings.sql
\ir 11_old_check.sql
SET lock_timeout = '5s';         -- never make the floor wait for us; run again if this gives up
SELECT 'CREATE PUBLICATION fd_move' WHERE NOT EXISTS (SELECT 1 FROM pg_publication WHERE pubname = 'fd_move') \gexec
SELECT 'ALTER PUBLICATION fd_move ADD TABLE ' || string_agg(m.tab, ', ' ORDER BY m.tab)
  FROM mig.move_table m
 WHERE m.wave = :wave AND NOT EXISTS (SELECT 1 FROM pg_publication_tables p WHERE p.pubname = 'fd_move' AND format('%I.%I', p.schemaname, p.tablename) = m.tab)
HAVING count(*) > 0 \gexec
SELECT m.wave, count(*) AS on_the_list, count(p.tablename) AS in_the_live_copy FROM mig.move_table m
  LEFT JOIN pg_publication_tables p ON p.pubname = 'fd_move' AND format('%I.%I', p.schemaname, p.tablename) = m.tab
 WHERE m.wave IS NOT NULL GROUP BY 1 ORDER BY 1;
```

## sql/31\_new\_start\_load.sql

[Open the file](output/sql/31_new_start_load.sql) · SQL code, 1 KB

```
-- 31_new_start_load.sql
-- RUN ON: NEW, straight after 30_old_add_load.sql on OLD. Then keep 34_old_watch.sql (OLD) and 35_new_watch.sql (NEW) open.
\ir 00_settings.sql
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_move') AS have_sub \gset
\if :have_sub
  ALTER SUBSCRIPTION fd_move REFRESH PUBLICATION WITH (copy_data = true);
\else
  CREATE SUBSCRIPTION fd_move CONNECTION :'old_conn' PUBLICATION fd_move WITH (copy_data = true, create_slot = true, slot_name = 'fd_move');
\endif
SELECT srsubstate AS state, count(*) FROM pg_subscription_rel GROUP BY 1;
\echo 'i or d = waiting or copying, r = following live. The next load starts only when every table here is r.'
```

## sql/32\_new\_indexes.sql

[Open the file](output/sql/32_new_indexes.sql) · SQL code, 3 KB

```
-- 32_new_indexes.sql
-- RUN ON: NEW, when a load has reached state r. Builds the indexes of that load from the definitions on the old server.
-- Built here from scratch, so they are in the right order for Red Hat 9. Run up to 8 windows at once (lane 0..7):
--   for l in 0 1 2 3 4 5 6 7; do psql -X -d flowdeck -v wave=3 -v lane=$l -v lanes=8 -f 32_new_indexes.sql & done; wait
-- Then once, for the partitioned tables, after wave 3:   psql -X -d flowdeck -v wave=parents -f 32_new_indexes.sql
\ir 00_settings.sql
SELECT :'wave' = 'parents' AS parents \gset
SELECT dblink_connect('old', :'old_conn') AS old_server;
CREATE TEMP TABLE old_index AS
SELECT * FROM dblink('old', $$
  SELECT format('%I.%I', n.nspname, c.relname), format('%I.%I', n.nspname, i.relname), c.relkind::text, pg_get_indexdef(x.indexrelid), pg_relation_size(i.oid),
         (SELECT format('%I.%I', pn.nspname, pi.relname) FROM pg_inherits h JOIN pg_class pi ON pi.oid = h.inhparent JOIN pg_namespace pn ON pn.oid = pi.relnamespace WHERE h.inhrelid = i.oid)
    FROM pg_index x JOIN pg_class i ON i.oid = x.indexrelid JOIN pg_class c ON c.oid = x.indrelid JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE n.nspname NOT IN ('pg_catalog','information_schema','mig') AND n.nspname !~ '^pg_' AND c.relkind IN ('r','p','m')$$)
   AS t(tab text, idx text, kind text, def text, size bigint, parent text);
DELETE FROM old_index WHERE idx = 'intf.ux_inbound_message_payload_md5';     -- refused by FIPS; sha256 index takes its place
SELECT dblink_disconnect('old');
SET maintenance_work_mem = '8GB';

\if :parents
  -- the umbrella index on each partitioned table, then each month's index attached to it
  SELECT def FROM old_index WHERE kind = 'p' AND to_regclass(idx) IS NULL ORDER BY idx \gexec
  SELECT format('ALTER INDEX %s ATTACH PARTITION %s', parent, idx) FROM old_index o
   WHERE parent IS NOT NULL AND kind = 'r' AND to_regclass(idx) IS NOT NULL
     AND NOT EXISTS (SELECT 1 FROM pg_inherits h WHERE h.inhrelid = to_regclass(o.idx)) ORDER BY parent, idx \gexec
  -- materialized views and the tables filled on the night
  SELECT def FROM old_index o WHERE to_regclass(idx) IS NULL AND (kind = 'm' OR tab IN (SELECT tab FROM mig.move_table WHERE wave IS NULL)) ORDER BY idx \gexec
  \echo '--- indexes on the old server that are still not here (must be empty)'
  SELECT idx, tab FROM old_index WHERE to_regclass(idx) IS NULL ORDER BY 1;
\else
  -- a half-built index from an interrupted run is removed first
  SELECT format('DROP INDEX %s', x.indexrelid::regclass) FROM pg_index x JOIN old_index o ON to_regclass(o.idx) = x.indexrelid
    JOIN mig.move_table m ON m.tab = o.tab AND m.wave = :wave
   WHERE NOT x.indisvalid AND o.kind = 'r' AND abs(hashtext(o.tab)) % :lanes = :lane \gexec
  -- months: plain build. Tables that are being written to: CONCURRENTLY, so the live copy does not stall.
  SELECT CASE WHEN m.wave = 3 THEN o.def ELSE regexp_replace(o.def, '^CREATE (UNIQUE )?INDEX ', 'CREATE \1INDEX CONCURRENTLY ') END
    FROM old_index o JOIN mig.move_table m ON m.tab = o.tab
   WHERE m.wave = :wave AND o.kind = 'r' AND to_regclass(o.idx) IS NULL AND abs(hashtext(o.tab)) % :lanes = :lane
   ORDER BY o.size DESC \gexec
\endif
SELECT to_char(clock_timestamp(), 'HH24:MI') AS finished;
```

## sql/33\_new\_photos.sql

[Open the file](output/sql/33_new_photos.sql) · SQL code, 1 KB

```
-- 33_new_photos.sql
-- RUN ON: NEW, after load 1 is in state r. About 215 GB in November, growing 0.3 GB a day. Load and damage photos, every one of them.
-- Copies what is missing and stops. Safe to stop with Ctrl-C and run again; run it daily until the night.
--   psql -X -d flowdeck -v mb_s=35 -v minutes=600 -f 33_new_photos.sql
-- Do not run it at the same time as a load: together they would pass the 40 MB/s the floor can stand.
\ir 00_settings.sql
\if :{?mb_s} \else \set mb_s 35 \endif
\if :{?minutes} \else \set minutes 600 \endif
CALL mig.pull_photos(:'old_conn', :mb_s, :minutes);
\echo '--- photo rows here, photos still to fetch, photos already missing on the old server'
SELECT (SELECT count(*) FROM mig.photo_row) AS photo_rows, (SELECT count(*) FROM mig.photo_missing) AS still_to_fetch,
       (SELECT count(*) FROM mig.photo_bad) AS missing_at_source, (SELECT pg_size_pretty(sum(bytes)) FROM mig.photo_done) AS copied;
\echo '--- photos on the old server that no row points to (vacuumlo removes these on Sundays; they are not copied)'
SELECT o.n - (SELECT count(*) FROM pg_largeobject_metadata) AS not_referenced FROM dblink(:'old_conn', 'SELECT count(*) FROM pg_largeobject_metadata') AS o(n bigint);
```

## sql/34\_old\_watch.sql

[Open the file](output/sql/34_old_watch.sql) · SQL code, 1 KB

```
-- 34_old_watch.sql
-- RUN ON: OLD, every few minutes while a load is running, then hourly. Reads only.
-- /pgwal is 112 GB with 41 GB in use. Monitoring pages at 95 GB. Finish no new load above 60 GB; 36_old_guard.sql acts at 80 GB.
\ir 00_settings.sql
SELECT pg_size_pretty(sum(size)) AS log_files_kept,
       CASE WHEN sum(size) > 80*2^30 THEN 'GUARD POINT' WHEN sum(size) > 60*2^30 THEN 'WARNING: start nothing new' ELSE 'ok' END AS verdict FROM pg_ls_waldir();
SELECT slot_name, active, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS held,
       pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), confirmed_flush_lsn)) AS behind FROM pg_replication_slots ORDER BY restart_lsn;
SELECT application_name, client_addr, state, replay_lag FROM pg_stat_replication;
SELECT pg_size_pretty(pg_database_size('flowdeck')) AS database_size;
\! df -h /pgdata /pgwal 2>/dev/null
```

## sql/35\_new\_watch.sql

[Open the file](output/sql/35_new_watch.sql) · SQL code, 1 KB

```
-- 35_new_watch.sql
-- RUN ON: NEW. State of the copy. Reads only.
\ir 00_settings.sql
SELECT m.wave, count(*) AS tables, count(*) FILTER (WHERE r.srsubstate = 'r') AS following, count(*) FILTER (WHERE r.srsubstate IN ('d','s','f')) AS copying,
       count(*) FILTER (WHERE r.srsubstate = 'i') AS waiting, count(*) FILTER (WHERE r.srsubstate IS NULL) AS not_started
  FROM mig.move_table m LEFT JOIN pg_subscription_rel r ON r.srrelid = to_regclass(m.tab) WHERE m.wave IS NOT NULL GROUP BY 1 ORDER BY 1;
SELECT relid::regclass AS copying_now, pg_size_pretty(bytes_processed) AS done FROM pg_stat_progress_copy;
SELECT subname, pid IS NOT NULL AS running, latest_end_time, now() - latest_end_time AS since FROM pg_stat_subscription WHERE relid IS NULL;
SELECT subname, apply_error_count, sync_error_count FROM pg_stat_subscription_stats;      -- both must stay 0; details are in the server log
SELECT count(*) AS photos_to_fetch FROM mig.photo_missing;
\echo '--- months that exist on one side only (must be empty after 3 February, once 24_new_drop_expired.sql has run)'
SELECT coalesce(o.t, n.t) AS month_table, CASE WHEN o.t IS NULL THEN 'only on new' ELSE 'ONLY ON OLD' END AS finding
  FROM dblink(:'old_conn', $$SELECT inhrelid::regclass::text FROM pg_inherits JOIN pg_class c ON c.oid = inhrelid WHERE c.relkind = 'r'$$) AS o(t text)
  FULL JOIN (SELECT inhrelid::regclass::text AS t FROM pg_inherits JOIN pg_class c ON c.oid = inhrelid WHERE c.relkind = 'r') n ON n.t = o.t
 WHERE o.t IS NULL OR n.t IS NULL;
```

## sql/36\_old\_guard.sql

[Open the file](output/sql/36_old_guard.sql) · SQL code, 1 KB

```
-- 36_old_guard.sql
-- RUN ON: OLD, from cron every 5 minutes, from the first load until the night:
--   */5 * * * *  psql -X -d flowdeck -f /var/lib/pgsql/move/36_old_guard.sql >> /var/log/flowdeck/move_guard.log 2>&1
-- If the kept log files pass 80 GB this gives up the copy to save the warehouse. PostgreSQL 11 has no setting that does it for us,
-- and a full /pgwal stops FlowDeck. After it fires: start again from 21_new_database.sql.
\ir 00_settings.sql
SELECT sum(size) > 80*2^30 AS too_much FROM pg_ls_waldir() \gset
\if :too_much
  \echo 'GUARD: log files over 80 GB, dropping the copy slots'
  ALTER ROLE fd_move NOLOGIN;
  SELECT pg_terminate_backend(active_pid) FROM pg_replication_slots WHERE slot_type = 'logical' AND active;
  SELECT pg_sleep(3);
  SELECT slot_name, pg_drop_replication_slot(slot_name) FROM pg_replication_slots WHERE slot_type = 'logical' AND NOT active;
  CHECKPOINT;
\endif
```

## sql/37\_new\_compare.sql

[Open the file](output/sql/37_new_compare.sql) · SQL code, 1 KB

```
-- 37_new_compare.sql
-- RUN ON: NEW. Compares old and new, reading both at once.
-- In the days before:  psql -X -d flowdeck -v step=plan -f 37_new_compare.sql          (Thursday 4 February, after the 3 February purge)
--                      for l in 0 1; do psql -X -d flowdeck -v step=before -v lane=$l -v lanes=2 -f 37_new_compare.sql & done; wait
-- On the night:        for l in 0 1 2 3; do psql -X -d flowdeck -v step=night -v lane=$l -v lanes=4 -f 37_new_compare.sql & done; wait
-- Then:                psql -X -d flowdeck -v step=report -f 37_new_compare.sql
-- "before" runs while the floor works. A table that is being changed can differ for a moment: run the report, then "before" again.
-- A difference that stays the same is real. Closed months must match first time.
-- Do not reset the statistics on the old server between "before" and the night: they tell us if a closed month was touched.
\ir 00_settings.sql
SELECT :'step' = 'plan' AS is_plan, :'step' IN ('before','night') AS is_run, :'step' = 'report' AS is_report \gset
\if :is_plan
  SELECT * FROM mig.make_compare_plan();
\endif
\if :is_run
  CALL mig.compare(:'old_conn', :'step', :lane, :lanes);
\endif
\if :is_report
  \echo '--- differences and anything not compared yet (must be empty for the phase you are in)'
  SELECT * FROM mig.compare_open ORDER BY 1, 2;
  SELECT phase, count(*) AS compared, sum(new_n) AS row_count, round(sum(seconds)/60, 1) AS minutes_of_work FROM mig.compare_result WHERE ok GROUP BY 1;
\endif
```

## sql/50\_old\_close.sql

[Open the file](output/sql/50_old_close.sql) · SQL code, 2 KB

```
-- 50_old_close.sql                                                          THE NIGHT, step "Close the old database"
-- RUN ON: OLD, once FlowDeck, RF gateways, voice, PLC bridge, ERP interface, labels, yard app, portal and reports are stopped
-- and the postgres crontab on this server is commented out (Sunday 02:00, 03:30 and 04:40 jobs would otherwise run here).
--   psql -X -d flowdeck -f 50_old_close.sql
\ir 00_settings.sql
\timing on
SELECT mig.close_doors() AS sessions_ended;
SELECT pg_sleep(2);
\echo '--- anyone still connected (only monitor may appear)'
SELECT usename, application_name, client_addr FROM pg_stat_activity
 WHERE backend_type = 'client backend' AND pid <> pg_backend_pid() AND usename NOT IN ('fd_move');
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM mig.client_role)) THEN RAISE EXCEPTION 'STOP: a client is still connected'; END IF;
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE query ILIKE 'COPY %' AND application_name LIKE 'pg_dump%') THEN RAISE EXCEPTION 'STOP: the nightly dump is running. Cancel it first'; END IF;
END $$;
INSERT INTO mig.mark(name, lsn) VALUES ('old_closed', pg_current_wal_lsn()) ON CONFLICT (name) DO UPDATE SET lsn = excluded.lsn, at = clock_timestamp();
CHECKPOINT;
\echo 'Waiting for the new server to have everything written up to this moment (at most 10 minutes)...'
DO $$ DECLARE v_mark pg_lsn := (SELECT lsn FROM mig.mark WHERE name = 'old_closed'); v_to timestamptz := clock_timestamp() + interval '10 minutes'; v pg_lsn;
BEGIN
  LOOP
    SELECT confirmed_flush_lsn INTO v FROM pg_replication_slots WHERE slot_name = 'fd_move';
    IF v IS NULL THEN RAISE EXCEPTION 'STOP: the copy slot fd_move does not exist'; END IF;
    EXIT WHEN v >= v_mark;
    IF clock_timestamp() > v_to THEN RAISE EXCEPTION 'STOP: the new server is still % bytes behind', pg_wal_lsn_diff(v_mark, v); END IF;
    PERFORM pg_sleep(1);
  END LOOP;
END $$;
\echo 'OLD DATABASE CLOSED. THE NEW SERVER HAS EVERYTHING. Go to 51_new_finish.sql.'
```

## sql/51\_new\_finish.sql

[Open the file](output/sql/51_new_finish.sql) · SQL code, 2 KB

```
-- 51_new_finish.sql                                                         THE NIGHT, step "Finish the copy"
-- RUN ON: NEW, after 50_old_close.sql has said CLOSED. Last photos, tote positions, sequences.
--   psql -X -d flowdeck -f 51_new_finish.sql
\ir 00_settings.sql
\timing on
DO $$ DECLARE v text;
BEGIN
  SELECT string_agg(m.tab, ', ') INTO v FROM mig.move_table m LEFT JOIN pg_subscription_rel r ON r.srrelid = to_regclass(m.tab)
   WHERE m.wave IS NOT NULL AND r.srsubstate IS DISTINCT FROM 'r';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, not in the live copy: %', v; END IF;
END $$;
-- Paused, not dropped. If the night is called off before step 53, 58_new_nogo.sql starts it again and nothing has to be copied twice.
ALTER SUBSCRIPTION fd_move DISABLE;

\echo '--- last photos'
CALL mig.pull_photos(:'old_conn', 0, 15);
DO $$ DECLARE n bigint; BEGIN SELECT count(*) INTO n FROM mig.photo_missing; IF n > 0 THEN RAISE EXCEPTION 'STOP: % photos still missing', n; END IF; END $$;
SELECT (SELECT count(*) FROM mig.photo_row) AS photo_rows, 0 AS missing, (SELECT count(*) FROM mig.photo_bad) AS were_already_missing_on_old;

\echo '--- tote positions and PLC heartbeat (unlogged tables: no copy method carries them)'
SELECT t AS tab, mig.copy_table_from(:'old_conn', t) AS row_count FROM unnest(ARRAY['rt.tote_position','rt.plc_heartbeat']) t;

\echo '--- sequences: old value + 1000, as at Greer'
CREATE TEMP TABLE s AS SELECT * FROM mig.sync_sequences(:'old_conn', 1000);
SELECT count(*) AS sequences_set, count(*) FILTER (WHERE set_to < other_side + 1000) AS wrong FROM s;

\echo '--- closed months touched since they were compared, added to tonight''s list'
SELECT mig.add_touched_months(:'old_conn') AS added;
\echo 'DONE. Now in parallel: 52_new_matviews.sql in one window, 37_new_compare.sql (step=night, four lanes) in others.'
```

## sql/52\_new\_matviews.sql

[Open the file](output/sql/52_new_matviews.sql) · SQL code, 1 KB

```
-- 52_new_matviews.sql                                                       THE NIGHT, at the same time as the comparison
-- RUN ON: NEW. Materialized views are not carried by the live copy; they are worked out again here.
-- Also run once on Thursday 4 February so that the first time is not the night.
\ir 00_settings.sql
\timing on
SET work_mem = '1GB';
REFRESH MATERIALIZED VIEW rpt.mv_claims_by_route;
REFRESH MATERIALIZED VIEW rpt.mv_item_velocity;
REFRESH MATERIALIZED VIEW rpt.mv_lane_accuracy;
ANALYZE rpt.mv_claims_by_route; ANALYZE rpt.mv_item_velocity; ANALYZE rpt.mv_lane_accuracy;
ANALYZE event.scan_event; ANALYZE event.divert_event; ANALYZE event.conveyor_fault; ANALYZE pick.pick_task;   -- partitioned parents are not analyzed automatically
```

## sql/53\_new\_point\_of\_change.sql

[Open the file](output/sql/53_new_point_of_change.sql) · SQL code, 2 KB

```
-- 53_new_point_of_change.sql                                                THE NIGHT, step "Open the return path", part 1 of 3
-- RUN ON: NEW, when the comparison report is empty.
-- Up to here an abandoned night costs nothing: the live copy carries on. After this, an abandoned night means copying again.
\ir 00_settings.sql
DO $$ DECLARE v text;
BEGIN
  SELECT string_agg(tab || ' ' || verdict, '; ') INTO v FROM mig.compare_open;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, comparison not clean: %', left(v, 2000); END IF;
  IF (SELECT count(*) FROM mig.compare_plan WHERE phase = 'night') = 0 THEN RAISE EXCEPTION 'STOP: nothing has been compared'; END IF;
  SELECT string_agg(tab || ' ' || verdict, '; ') INTO v FROM mig.table_check WHERE verdict <> 'ok';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP: %', v; END IF;
  IF current_setting('wal_level') <> 'logical' THEN RAISE EXCEPTION 'STOP: wal_level is not logical, there would be no way back'; END IF;
END $$;
DROP SUBSCRIPTION fd_move;             -- also removes its slot on the old server
SELECT 'CREATE PUBLICATION fd_return' WHERE NOT EXISTS (SELECT 1 FROM pg_publication WHERE pubname = 'fd_return') \gexec
SELECT 'ALTER PUBLICATION fd_return SET TABLE mig.heartbeat, ' || string_agg(tab, ', ' ORDER BY tab) FROM mig.move_table WHERE wave IS NOT NULL \gexec
GRANT SELECT ON mig.heartbeat TO fd_move;
SELECT count(*) AS tables_in_return_copy FROM pg_publication_tables WHERE pubname = 'fd_return';
\echo 'Now 54_old_return_path.sql on OLD. No client may connect to the new server until that is done.'
```

## sql/54\_old\_return\_path.sql

[Open the file](output/sql/54_old_return_path.sql) · SQL code, 1 KB

```
-- 54_old_return_path.sql                                                    THE NIGHT, step "Open the return path", part 2 of 3
-- RUN ON: OLD. Makes the new server keep every change from this moment, for the old one. Switched off until GO,
-- so that after a NO-GO the old database is exactly as it was when it was closed.
\ir 00_settings.sql
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'fd_move') THEN RAISE EXCEPTION 'STOP: the forward copy still exists, changes would go round in a circle. Run 53 first'; END IF;
END $$;
DELETE FROM mig.heartbeat;
CREATE SUBSCRIPTION fd_return CONNECTION :'new_conn' PUBLICATION fd_return
  WITH (copy_data = false, create_slot = true, slot_name = 'fd_return', enabled = false);
SELECT count(*) AS tables_in_return_copy FROM pg_subscription_rel;
\echo 'RETURN PATH READY. Now 55_new_open.sql on NEW.'
```

## sql/55\_new\_open.sql

[Open the file](output/sql/55_new_open.sql) · SQL code, 1 KB

```
-- 55_new_open.sql                                                           THE NIGHT, step "Open the return path", part 3 of 3
-- RUN ON: NEW. Lets the clients in. Then repoint them.
\ir 00_settings.sql
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'fd_return') THEN RAISE EXCEPTION 'STOP: no return path. Run 54 on OLD first'; END IF;
END $$;
INSERT INTO mig.heartbeat VALUES (1, clock_timestamp()) ON CONFLICT (id) DO UPDATE SET at = excluded.at;
SELECT mig.open_doors();
SELECT rolname, rolcanlogin FROM pg_roles WHERE rolname IN (SELECT rolname FROM mig.client_role) ORDER BY 1;
\echo 'NEW DATABASE OPEN. Start 60_new_heartbeat.sql from cron now (every minute).'
```

## sql/56\_old\_go.sql

[Open the file](output/sql/56_old_go.sql) · SQL code, 1 KB

```
-- 56_old_go.sql                                                             THE NIGHT, straight after GO is spoken
-- RUN ON: OLD. Switches on the flow of changes from new to old and proves it works. If this does not say RUNNING
-- by the latest decision time, it is a NO-GO: without it there is no way back during the week.
\ir 00_settings.sql
ALTER SUBSCRIPTION fd_return ENABLE;
DO $$ DECLARE v_to timestamptz := clock_timestamp() + interval '5 minutes'; v timestamptz;
BEGIN
  LOOP
    SELECT at INTO v FROM mig.heartbeat WHERE id = 1;
    EXIT WHEN v > clock_timestamp() - interval '90 seconds';
    IF clock_timestamp() > v_to THEN RAISE EXCEPTION 'STOP: last heartbeat %, return path not working. Read the PostgreSQL log on this server', v; END IF;
    PERFORM pg_sleep(1);
  END LOOP;
END $$;
INSERT INTO mig.mark(name) VALUES ('go') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp();
\ir 61_old_follow.sql
\echo 'RETURN PATH RUNNING. Put 61_old_follow.sql in cron here, every 2 minutes.'
```

## sql/58\_new\_nogo.sql

[Open the file](output/sql/58_new_nogo.sql) · SQL code, 1 KB

```
-- 58_new_nogo.sql                                                           THE NIGHT, after NO-GO, part 1 of 2
-- RUN ON: NEW, after the client programs have been stopped. If the new server cannot be reached, go straight to 59 with new_alive=0.
\ir 00_settings.sql
SELECT mig.close_doors() AS sessions_ended;
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_move') AS still_following \gset
\if :still_following
  ALTER SUBSCRIPTION fd_move ENABLE;
  \echo 'Called off before step 53: the live copy carries on and the reserve weekend needs no new copy.'
\else
  \echo 'Called off after step 53: this database has test transactions in it. Before the reserve weekend, start again from 21_new_database.sql.'
\endif
```

## sql/59\_old\_nogo.sql

[Open the file](output/sql/59_old_nogo.sql) · SQL code, 1 KB

```
-- 59_old_nogo.sql                                                           THE NIGHT, after NO-GO, part 2 of 2
-- RUN ON: OLD. Puts the old database back to work, exactly as it was when it was closed. Then repoint the clients and restart FlowDeck.
--   psql -X -d flowdeck -v new_alive=1 -f 59_old_nogo.sql        (0 if the new server cannot be reached)
\ir 00_settings.sql
\if :{?new_alive} \else \set new_alive 1 \endif
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_return') AS have_return \gset
\if :have_return
  \if :new_alive
  \else
    ALTER SUBSCRIPTION fd_return DISABLE;
    ALTER SUBSCRIPTION fd_return SET (slot_name = NONE);
  \endif
  DROP SUBSCRIPTION fd_return;
\endif
SELECT mig.open_doors();
SELECT rolname, rolcanlogin FROM pg_roles WHERE rolname IN (SELECT rolname FROM mig.client_role) ORDER BY 1;
\echo 'OLD DATABASE OPEN AGAIN. Take the comment marks off the postgres crontab here.'
```

## sql/60\_new\_heartbeat.sql

[Open the file](output/sql/60_new_heartbeat.sql) · SQL code, 1 KB

```
-- 60_new_heartbeat.sql
-- RUN ON: NEW, from cron every minute, from step 55 until the end of the fallback week:
--   * * * * *  psql -X -q -d flowdeck -f /var/lib/pgsql/move/60_new_heartbeat.sql
\ir 00_settings.sql
INSERT INTO mig.heartbeat VALUES (1, clock_timestamp()) ON CONFLICT (id) DO UPDATE SET at = excluded.at;
```

## sql/61\_old\_follow.sql

[Open the file](output/sql/61_old_follow.sql) · SQL code, 1 KB

```
-- 61_old_follow.sql
-- RUN ON: OLD, from cron every 2 minutes for the whole fallback week. Keeps the old server ready to take over:
-- table changes arrive by themselves; photos, sequences and tote positions are fetched here.
--   */2 * * * *  psql -X -q -d flowdeck -f /var/lib/pgsql/move/61_old_follow.sql >> /var/log/flowdeck/move_follow.log 2>&1
-- It ends with an error, and so a page, when the old server is more than 5 minutes behind. The agreement allows 15.
\ir 00_settings.sql
CALL mig.pull_photos(:'new_conn', 0, 10);
SELECT count(*) AS sequences_followed FROM mig.sync_sequences(:'new_conn', 0);
SELECT mig.copy_table_from(:'new_conn', 'rt.tote_position') AS tote_positions;
SELECT mig.copy_table_from(:'new_conn', 'rt.plc_heartbeat') AS plc_rows;
DO $$ DECLARE v interval := clock_timestamp() - (SELECT at FROM mig.heartbeat WHERE id = 1); n bigint := (SELECT count(*) FROM mig.photo_missing WHERE taken_at < now() - interval '5 minutes');
BEGIN
  IF v IS NULL OR v > interval '5 minutes' THEN RAISE EXCEPTION 'PAGE: old server is % behind', v; END IF;
  IF n > 0 THEN RAISE EXCEPTION 'PAGE: % photos older than 5 minutes are not on the old server', n; END IF;
  RAISE NOTICE 'old server is % behind', v;
END $$;
```

## sql/62\_new\_close.sql

[Open the file](output/sql/62_new_close.sql) · SQL code, 1 KB

```
-- 62_new_close.sql                                                          RETURN TO THE OLD SERVER (fallback week), part 1 of 2
-- RUN ON: NEW, after the clients are stopped. If the new server is dead, skip this and run 63 with new_alive=0.
\ir 00_settings.sql
SELECT mig.close_doors() AS sessions_ended;
INSERT INTO mig.mark(name, lsn) VALUES ('new_closed', pg_current_wal_lsn()) ON CONFLICT (name) DO UPDATE SET lsn = excluded.lsn, at = clock_timestamp();
CHECKPOINT;
DO $$ DECLARE v_mark pg_lsn := (SELECT lsn FROM mig.mark WHERE name = 'new_closed'); v_to timestamptz := clock_timestamp() + interval '10 minutes'; v pg_lsn;
BEGIN
  LOOP
    SELECT confirmed_flush_lsn INTO v FROM pg_replication_slots WHERE slot_name = 'fd_return';
    EXIT WHEN v >= v_mark;
    IF v IS NULL OR clock_timestamp() > v_to THEN RAISE EXCEPTION 'The old server does not have everything. Decide whether to go on with new_alive=0 (loses what is missing, at most what 61 reported)'; END IF;
    PERFORM pg_sleep(1);
  END LOOP;
END $$;
\echo 'THE OLD SERVER HAS EVERYTHING. Now 63_old_reopen.sql on OLD with new_alive=1.'
```

## sql/63\_old\_reopen.sql

[Open the file](output/sql/63_old_reopen.sql) · SQL code, 2 KB

```
-- 63_old_reopen.sql                                                         RETURN TO THE OLD SERVER (fallback week), part 2 of 2
-- RUN ON: OLD. Stop the 61 cron line first.
--   psql -X -d flowdeck -v new_alive=1 -f 63_old_reopen.sql        (0 if the new server is dead)
\ir 00_settings.sql
\if :{?new_alive} \else \set new_alive 1 \endif
\if :new_alive
  CALL mig.pull_photos(:'new_conn', 0, 15);
  DO $$ DECLARE n bigint; BEGIN SELECT count(*) INTO n FROM mig.photo_missing; IF n > 0 THEN RAISE EXCEPTION 'STOP: % photos still missing here', n; END IF; END $$;
  SELECT count(*) AS sequences_set FROM mig.sync_sequences(:'new_conn', 1000);
  SELECT mig.copy_table_from(:'new_conn', 'rt.tote_position') AS tote_positions;
  SELECT mig.copy_table_from(:'new_conn', 'rt.plc_heartbeat') AS plc_rows;
  DROP SUBSCRIPTION fd_return;
\else
  ALTER SUBSCRIPTION fd_return DISABLE;
  ALTER SUBSCRIPTION fd_return SET (slot_name = NONE);
  DROP SUBSCRIPTION fd_return;
  -- Numbers handed out in the last minutes on the dead server may be printed on labels and paperwork. Jump well past them
  -- (the busiest sequence, scans, uses about 94,000 in 15 minutes), so no number is ever used twice.
  SELECT count(setval(format('%I.%I', schemaname, sequencename)::regclass, last_value + 200000, true)) AS sequences_jumped
    FROM pg_sequences WHERE schemaname <> 'mig' AND last_value IS NOT NULL;
  SELECT count(*) AS photos_lost FROM mig.photo_missing;
\endif
SELECT mig.open_doors();
\echo 'OLD DATABASE OPEN. Repoint clients, restart FlowDeck, uncomment the postgres crontab here.'
\echo 'When the floor is running: REFRESH MATERIALIZED VIEW for the three views in rpt (they are up to a week old).'
```

## sql/70\_cleanup.sql

[Open the file](output/sql/70_cleanup.sql) · SQL code, 1 KB

```
-- 70_cleanup.sql
-- RUN ON: OLD first, then NEW, on Monday 15 February when the fallback week has ended and Linh and Piotr have both said so.
-- After this there is no way back to the old server.
--   psql -X -d flowdeck -v sure=yes -f 70_cleanup.sql
\ir 00_settings.sql
\if :{?sure} \else \echo 'Add -v sure=yes' \quit \endif
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_return') AS is_old \gset
\if :is_old
  DROP SUBSCRIPTION fd_return;
  DROP PUBLICATION IF EXISTS fd_move;
  \echo 'OLD is finished. Run this on NEW, then shut the old server down.'
\else
  DO $$ BEGIN IF EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'fd_return') THEN RAISE EXCEPTION 'Run this on OLD first'; END IF;
              IF current_setting('server_version_num')::int < 160000 THEN RAISE EXCEPTION 'This is the old server and it has no return copy'; END IF; END $$;
  DROP PUBLICATION IF EXISTS fd_return;
  DROP SCHEMA mig CASCADE;
  DROP EXTENSION dblink;
  DROP OWNED BY fd_move;
  DROP ROLE fd_move;
  ALTER SYSTEM SET maintenance_work_mem = '2GB';
  SELECT pg_reload_conf();
  \echo 'NEW is finished. intf.host_ack.row_id stays: dropping it needs a moment without traffic. Do it in the 8.4 window if you want it gone:'
  \echo '   ALTER TABLE intf.host_ack DROP COLUMN row_id;   then   ALTER TABLE intf.host_ack REPLICA IDENTITY DEFAULT;'
\endif
```

## sql/71\_new\_forget\_copy.sql

[Open the file](output/sql/71_new_forget_copy.sql) · SQL code, 1 KB

```
-- 71_new_forget_copy.sql
-- RUN ON: NEW, only to start the copy again from nothing (after a rehearsal, after the guard fired, or after a night called off late).
--   psql -X -d flowdeck -v old_alive=1 -f 71_new_forget_copy.sql      (0 if the slot on the old server is already gone)
--   then:  psql -X -d postgres -c 'DROP DATABASE flowdeck'   and   21_new_database.sql
-- If the guard fired on OLD, first run there:  ALTER ROLE fd_move LOGIN;
\ir 00_settings.sql
\if :{?old_alive} \else \set old_alive 1 \endif
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_move') AS have_sub \gset
\if :have_sub
  \if :old_alive
  \else
    ALTER SUBSCRIPTION fd_move DISABLE;
    ALTER SUBSCRIPTION fd_move SET (slot_name = NONE);
  \endif
  DROP SUBSCRIPTION fd_move;
\endif
DROP PUBLICATION IF EXISTS fd_return;
\echo 'On OLD, before loading again:  DROP PUBLICATION IF EXISTS fd_move;'
```
