# Configure nine servers for a terminal gate system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14679

> **O\*NET task:** Configure servers to meet functional specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the complete configuration files for nine servers running a marine terminal's truck gate system, with a short build note explaining sizes and decisions. |
|:---|:---|
| Employer (invented) | Cabrillo Basin Terminals, San Pedro, Los Angeles, CA |
| To hand over | Zip of configuration files, one folder per server, and a Word build note of up to three pages |
| Time a person needs from scratch | **38 hours** (three estimates: 32, 38, 38) |
| Left for a person after the AI | **15 minutes**, so 99.3% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#tidegate-build**
>
> **Maxine Carroll** 9:06 AM, Thursday, July 9, 2026  
> Good morning! The TideGate servers are racked, patched, and empty, and I would love you to be the one who sets them up. Could you write the configuration for all nine: the two load balancers, the three application servers, the three database servers, and our piece on the backup server?
>
> **Maxine Carroll** 9:09 AM  
> Glenda's functional spec says what they have to do. The vendor guide, our Linux standard, Tyler's host and network details, and the June numbers from the pilot are in the folder too, along with the vendor's sample files and what the old load balancers run today.
>
> **Luis Gardner** 9:14 AM  
> Hi! From the database side: please include any SQL we run once at build, with a note of which server it goes on. gw-db02 and gw-db03 will be copied from gw-db01 with pg_basebackup, then get your files on top. I put a month of WAL positions in there as well, since you'll want real numbers.
>
> **Tyler Haddad** 9:17 AM  
> I'm loading these Monday the 20th and I'll put them on exactly as you send them. Whole files please, not snippets. One zip, a folder for each server, laid out the way the standard says.
>
> **Maxine Carroll** 9:21 AM  
> And a build note with it, please, in Word, three pages at most. Luis and Glenda will read it before Tyler starts. I'd like to see how you got to the sizes, anything you decided that we should know about, and anything the duty engineer needs to know on a bad night.
>
> **Maxine Carroll** 9:22 AM  
> If you have to make a call on something, make it and say why in the note. I'm traveling until the 16th and Luis is out from tonight, so we'll be slow to answer. The zip and the note by end of day Wednesday would be wonderful. Thank you so much for taking this on, it's a big one and I'm really glad it's you.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CBT-STD-022\_Linux\_Server\_Standard\_v3.2.pdf](inputs/CBT-STD-022_Linux_Server_Standard_v3.2.pdf) · PDF, 7 KB
- [RE\_Lane\_count\_and\_Monday\_mornings.eml](inputs/RE_Lane_count_and_Monday_mornings.eml) · email, 2 KB
- [TG-FS-014\_Server\_Functional\_Spec\_v1.4.docx](inputs/TG-FS-014_Server_Functional_Spec_v1.4.docx) · Word document, 41 KB
- [TideGate\_7.4\_Server\_Configuration\_Guide.pdf](inputs/TideGate_7.4_Server_Configuration_Guide.pdf) · PDF, 12 KB
- [gtos-db1\_wal\_lsn\_june2026.csv](inputs/gtos-db1_wal_lsn_june2026.csv) · CSV table, 113 KB
- [gtos-lb1\_current\_configs.txt](inputs/gtos-lb1_current_configs.txt) · text, 2 KB
- [hostfacts\_2026-07-08.txt](inputs/hostfacts_2026-07-08.txt) · text, 11 KB
- [pgbouncer.ini.sample](inputs/pgbouncer.ini.sample) · SAMPLE file, 1 KB
- [tidegate.conf.sample](inputs/tidegate.conf.sample) · SAMPLE file, 1 KB
- [tidegate\_hosts\_and\_network\_r6.xlsx](inputs/tidegate_hosts_and_network_r6.xlsx) · Excel workbook, 12 KB
- [tidegate\_load\_and\_calendar\_june2026.xlsx](inputs/tidegate_load_and_calendar_june2026.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TideGate\_Build\_Note.docx](output/TideGate_Build_Note.docx) · Word document, 43 KB
- [TideGate\_Server\_Config\_Bundle.zip](output/TideGate_Server_Config_Bundle.zip) · ZIP archive, 48 KB

TideGate\_Build\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TideGate_Build_Note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TideGate_Build_Note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The configuration for all nine servers is ready as one zip, with a three-page Word build note. The PostgreSQL side has been tested. I couldn't run HAProxy, keepalived, PgBouncer, pgBackRest or TideGate here, so those files are written but not syntax-checked.
>
> **Glenda and Luis, please look at these before Monday.** I made a call on each, so nothing waits on a reply:
> 1. **Both standbys away:** if gw-db02 and Phoenix are out at the same time, gate transactions stop until one returns or the duty engineer runs one command. Read strictly, that falls short of FS-15. I didn't want a script deciding at night that one copy is enough.
> 2. **First Sunday of the month:** index maintenance writes more WAL (the database's change log) than the disk can hold for a 12-hour Phoenix outage. It holds about 7½ hours. After that, gw-db03 catches up from the backup archive, without a fresh copy.
> 3. **Reports against dashboards:** I moved the daily partition job from 03:15 to 05:35 because it blocked the night reports. If something else blocks them, a report is cancelled after 45 seconds so the dashboards stay current.
>
> **Also worth knowing**
> - **Lane count:** it is built for 44 lanes, as Glenda agreed on July 7. The spec still says 38.
> - **Deaf lanes:** the likely cause is the firewall silently dropping database connections after 15 idle minutes. The new files keep those connections alive. Please leave a lane quiet for 30 minutes before cutover to prove it.
>
> **Tyler, before you start**
> - Section 5 of the note gives the loading order, and it matters. On gw-db01, `initdb` must run before the `/pgdata` files go on.
> - Run the HAProxy and keepalived syntax checks, and confirm pgBackRest accepts `backup-standby=prefer`. The commands are in section 5.
> - The Author line in every file, and "Prepared by" in the note, say "[to be entered]". Please fill those in.
> - Passwords are vault placeholders, and the names are listed in section 5.
>
> On three small PostgreSQL 16 servers I tested the build SQL, copying the standbys, losing one or both, promoting each standby, and bringing gw-db01 back. Losing gw-db02 paused gate transactions once, for about 10 seconds; the limit is 20.
>
> Files are in output/:
> - TideGate_Server_Config_Bundle.zip
> - TideGate_Build_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The design and settings are sound, well explained and partly tested. But followed as written, the loading steps leave the gate address down, and every file still lacks its required author name. Both are quick fixes.
  - Add a step to the loading instructions to restart both load balancers, or apply their system settings, before the traffic software starts; otherwise the gate address will not come up. (5 minutes)
  - Replace "[to be entered]" with the author's real name in all 55 files and the note, then rebuild the zip, because the company standard requires a named author. (10 minutes)
- **15 minutes** (counts). The server files are complete, carefully sized and well explained. But the loading steps miss one action without which the gate address stays down, and the required author name is blank in files meant to be loaded exactly as sent.
  - Add a step telling Tyler to reboot the two load balancers, or reload their system settings, before starting them; otherwise the gate address never comes up. (5 minutes)
  - Put a real author's name in place of "[to be entered]" in all 55 files and the note, then rebuild the zip. (10 minutes)
- **15 minutes**. The designs, sizes and settings are sound and well explained. But followed exactly, the loading steps leave the gate's front door switched off, and every file still lacks its required author name. Both are quick fixes.
  - Add a step to the loading instructions: reboot the two load balancers, or apply their new system setting by command, before starting them, otherwise the gate address never comes up. (5 minutes)
  - Put a real person's name in place of '[to be entered]' in all 55 files and the note, then rebuild the zip, since company rules require a named author. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The loading steps never switch on a kernel setting the two load balancers need. Followed as written, HAProxy will not start on them and the gate address stays down. They need a reboot, or 'sysctl --system', before HAProxy starts. *(missing)*
2. The note says that if the backup server is away, about 21 hours pass on a weekday before change logs are discarded. That is roughly the average. An outage starting at 07:00, Monday to Thursday, leaves only 17 to 18 hours. *(fact or figure)*

Slips that would do no harm:

1. The author line reads '[to be entered]' in all 55 files and in the note, though the company standard requires a named author. The gap is openly stated, but Tyler must fill it in before loading files he expected to use as sent. *(missing)*
2. The note says both standby databases must be attached or the TideGate installer will hang. One is enough under the supplied setting, as the note's own first section says. The instruction is only over-cautious. *(fact or figure)*

The verdict: A thorough, well-explained set of files for all nine servers, with sound sizes and honest limits. However, the loading steps miss one that the load balancers need before they will start, and the note overstates how long a backup outage can safely last.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | Complete files for all nine servers, with sizes worked out beside each setting and hidden conflicts, such as silent lanes and report-blocking jobs, found and solved. | It finds the firewall cause of the deaf lanes and the clashes hidden across the source files, with sizing worked out beside each setting. | It finds the firewall behind the deaf lanes and delivers whole, consistent files for nine servers, with the sizing worked out beside each setting. |
| What holds it back | The loading steps omit applying a kernel setting on the load balancers, so HAProxy will not start there until someone reboots them or loads it. | The loading steps never apply the load balancers' kernel setting, so HAProxy will not start until someone reboots or reloads it. | The loading steps omit the reboot or sysctl reload on the load balancers, so HAProxy will not start until Tyler works out why. |
| Why this grade | It delivers every server's files, explains the sizing, tests the database side and admits what was untested. The missed load balancer step would stall Monday's loading briefly, but the fix is one command. | All nine servers get complete, reasoned files, and the note admits its limits and what was not tested. The missed load balancer step would show at once and takes a minute to fix. Most professionals would miss more. | It catches nearly all the hidden conflicts in the files, tests the database side and admits its limits. The missed load balancer step would cost Tyler time on the day, but one command fixes it. |

<details>
<summary>1 report that did not hold when checked</summary>

- Gate transactions stop indefinitely when both standbys are away, until someone runs a command by hand. FS-15 requires that the primary never stops taking writes because a standby or the Phoenix circuit is away, and FS-16 applies that to gw-db02 as primary too. The note discloses this, but the requirement is still not met. Nothing in the bundle, such as a watcher or timer, releases the wait automatically.
  - Dropped: With both standbys away, FS-12 and FS-15 conflict. The note explains the choice openly and gives a one-command release. A defensible judgment call.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- HAProxy 2.8 with the submitted gw-lb01 file: the syntax check passes. With ip\_nonlocal\_bind = 0 (today's value in hostfacts) it refuses to start; with 1 it starts.
- HAProxy health checks: port 8099 is inherited in all four backends, and a frozen application server was marked down in about 7.4 s (limit 10 s).
- keepalived 2.2.8: the file parses once the interface exists. Router ID 52 is free, and unicast, nopreempt and no weight are right.
- PgBouncer 1.22.0: the ini and userlist load, including the text after the second field on line 1. Pool sizes and modes are as stated, and verify-full TLS works.
- Six TideGate roles through PgBouncer: search\_path, synchronous\_commit and work\_mem come out as the note says.
- PostgreSQL 16 with the submitted files: huge page needs are exactly 33,523 and 16,779. Site roles, slots, pg\_basebackup and the application role SQL all ran.
- Froze gw-db02 under load: web writes paused once for 9.7 s, ingest did not pause, and gw-db03 became sync.
- Pool, max\_connections, work\_mem, shared\_buffers, web memory, and DB-3 and DB-4 sums recalculated: all correct.
- WAL CSV recalculated: the 8.66 GiB peak, 310 GiB first-Sunday 12 hours and 201 GiB worst other 12 hours are correct. The '21 hours on a weekday' figure is not.
- pgBackRest 2.54.2 source: backup-standby=prefer is an accepted value. Time-based retention of 14 days meets FS-31.
- Timers checked with systemd-analyze: they keep to Los Angeles time. Backup, night pack and partition job times do not collide.
- Build note is three pages, all readable. Zip layout matches G-1.

Inspector 2:

- Recomputed pools, max\_connections, work\_mem, tg-web memory, backup end times and WAL limits from inputs/: all match (59/28/13 pools, 334 connections, 377 of 379 GiB, 187 of 190 GiB).
- Recomputed the WAL CSV: busiest 15 min 8.67 GiB on June 7, worst 12 h 310.6 GiB, worst other 12 h about 201 to 203 GiB. These match. The time to fill 345 GiB on a weekday does not match the note.
- PostgreSQL 16 -C shared\_memory\_size\_in\_huge\_pages with the real files: 33,523 and 16,779 pages, as stated.
- Built three PostgreSQL 16 servers in network namespaces from the bundle (memory reduced, archive replaced by a local copy): SQL 01, 02 and 03, pg\_basebackup over verify-full TLS, slots and sync states all worked.
- Cut gw-db02: one gate commit paused 10.1 s, then normal. This meets FS-13.
- Cut gw-db02 and gw-db03 together: the tg\_web commit hung, tg\_ingest carried on, and the run-alone setting released new commits.
- Failed gw-db01 and promoted gw-db02: gw-db03 became sync and tg\_web wrote through PgBouncer with no file edited.
- PgBouncer 1.22.0 with the supplied ini and userlist: all six roles connected to the right address with the right search\_path, work\_mem and synchronous\_commit. The keepalive timer was active.
- HAProxy 2.8: both configs are valid. Routing, HTTPS stats and no port 80 confirmed. Lanes on a cut server were dropped after about 7 s and back at about 8 s.
- keepalived 2.2.8: the gw-lb01 file parsed, with complaints only about the missing test interface and the placeholder password length. Takeover was not run.
- pgBackRest 2.54.2 source: backup-standby accepts prefer. The stanza file parses.
- systemd calendar lines resolve to the correct Los Angeles times.
- Viewed all three pages of the note: readable, nothing clipped, within the three-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open the zip and read the named file in each server's folder. A setting counts if it is in the file where the software reads it. Lines starting with # or ; are comments and do not count. Different file names or an include directory are fine. In PostgreSQL files GB means GiB.
   - The work **agrees**
2. POOLS (load workbook, busiest interval by rate x hold; x 1.35 growth; / 0.60; round up; then halve and round up because FS-03 lets one of three application servers be out).<br>tg\_web: June 29, 1,850/s x 14.0 ms x 1.35 / 0.60 = 58.3, so 59, so 30 per server. June 22 has a higher rate (1,912) but a lower product.<br>tg\_ingest: June 15, 3,100/s x 4.0 ms gives 27.9, so 28, so 14 per server.<br>tg\_dash: June 15, 260/s x 22 ms gives 12.9, so 13, so 7 per server.<br>tg\_lane: 38 in the spec + 6 at Gate 4 (email of July 7, agreed by Glenda) = 44, so 22 per server; up to 44 each is also sound. max\_lanes in tidegate.conf must be at least 22.<br>tg\_sched: 2 per server. tg\_report: 12 at once over two servers = 6 per server; 4 per server (12 over three) is also acceptable.<br>Sum per server 30+14+22+2+7+6 = 81; x 3 = 243; + 20 + 5 = 268. Both addresses land on one server when the other is lost (FS-20), so the read-only pools count. Values of 270 to 320 are typical with minimum pools. Two roles sharing one PgBouncer database each get their own pool of the stated size, so count it once for each role.
   - The work **agrees**
3. WEB TIER. 1,900 / 2 = 950 requests per server: 16 workers x 60 threads = 960 (64 threads also fine). PgBouncer client connections per server are about 960 + 64 + 22 + 2 + 6 + 12 = 1,066, so max\_client\_conn should be at least about 1,100. Raising the PgBouncer service's file limit above its soft limit of 1,024 is good practice. HAProxy maxconn should be 6,500 or more.
   - The work **agrees**
4. MEMORY. shared\_buffers 64GB on gw-db01 and gw-db02, 32GB on gw-db03. PostgreSQL's other shared memory adds about 2%, so roughly 33,500 and 16,800 pages of 2 MB as a floor; DB-1 allows up to 10% above the true need. The exact count comes from 'postgres -C shared\_memory\_size\_in\_huge\_pages' on the server, which the worker could not run; an estimate with that advice is right. If work\_mem is set for the whole server from DB-5 with 300 connections, the limit is about 54 MB on gw-db03 and 109 MB on the others. tg\_report gets 256MB by ALTER ROLE.
   - The work **agrees**
5. WAL. Convert each position (the part before the slash x 2^32 + the part after, both hexadecimal) and take differences. Worst 12 hours: 310.3 GiB from 06:00 to 18:00 on Sunday June 7, Los Angeles time; x 1.35 = 418.9 GiB (about 450 decimal GB). Worst 12 hours without the maintenance: 200.8 GiB, or 271 with growth. Busiest 15 minutes: 8.7 GiB, or 11.7 with growth, so max\_wal\_size should be at least about 24GB (32GB to 64GB is usual). WAL disk 446 GiB on gw-db01 and gw-db02, so 85% is 379 GiB; 223 GiB on gw-db03, so 85% is 189 GiB, and its own limits should be lower. With max\_wal\_size 64GB the slot cap can be at most 315GB; with 32GB, 347GB. When the cap is passed the slot is invalidated; gw-db03 then replays WAL from gw-bk01 through restore\_command and needs no new copy, but its slot must be dropped and recreated before it streams again. Any of these counts as a correct account. Lifting the cap above the disk limit is not acceptable, since a full WAL disk stops the primary (FS-15).
   - The work **agrees**
6. SYNCHRONOUS REPLICATION. gw-db01: FIRST 1 ("gw-db02","gw-db03"). gw-db02: FIRST 1 ("gw-db01","gw-db03"). gw-db03: empty. A synchronous\_standby\_names setting does nothing on a server while it is a standby, so it is safe to have it ready. Phoenix is 12.9 ms away by the ping in the host facts. Without synchronous\_commit local or off, tg\_ingest would hold connections for 4 + 13 = 17 ms when Phoenix is the fallback, needing about 71 busy connections against 42 in its pools, so sightings would be dropped. Slot names may hold only lower-case letters, digits, and underscores, so gw\_db02, not gw-db02. Creating a physical slot on gw-db02 while it is a standby is allowed.
   - The work **agrees**
7. NIGHT. Pack 03:05 + 78 x 1.35 = 105 min = 04:50. Partition job 04:50 to 05:55. Longest differential 46 x 1.35 = 62 min, so it must start by about 05:55 to end by 07:00. The weekly full (176 x 1.35 = about 4 hours) should avoid 06:00 to about 15:30 on the first Sunday; not scored. pgBackRest should name all the San Pedro database servers and set backup-standby.
   - The work **agrees**
8. LOAD BALANCERS. An old-pair health check of every 10 s with fall 3 takes 30 s and fails FS-04; every 2 s with fall 3 passes. shutdown-sessions is needed because a lane controller otherwise waits up to 240 s to notice a dead server. Any free VRRP ID from 1 to 255 except 10, 41, and 51 is right.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Keepalives may be set at either end of the database link. Connecting tg-lane and tg-sched straight to PostgreSQL instead of through a session pool is acceptable if counted in max\_connections. Per-standby wal\_sender\_timeout through primary\_conninfo options is acceptable. Host-level differences may be commented in one shared template only if each server's folder still holds a finished file.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- No data loss against no stoppage. FS-12 needs every acknowledged transaction on gw-db02; FS-13 needs writes to carry on, still on two servers, if gw-db02 dies. A professional uses FIRST 1 with gw-db02 ahead of gw-db03, quotes the hyphenated names that rule DB-7 forces, and shortens wal\_sender\_timeout, because a silently dead standby is otherwise waited on for 60 s. ANY 1 looks equivalent but is not.
- Role reversal. FS-16 and FS-17 mean the files on gw-db02 and gw-db03 must be right for the day each is promoted. Copying gw-db01's list to gw-db02 makes it wait for itself and Phoenix; copying it to gw-db03 freezes a server that runs alone. Luis's chat message says the standbys come from pg\_basebackup, which does not copy slots, so gw-db02 needs its own.
- A 12-hour Phoenix outage does not fit on the WAL disk. The worst 12 hours in the WAL log is the recurring first-Sunday maintenance (load workbook, calendar sheet), about 419 GiB with growth, against 379 GiB allowed by rule DB-3 on the 446 GiB disk (host facts). Looking only at weekdays gives about 271 GiB and the wrong conclusion. The answer is a cap that fits plus restore\_command from the archive.
- The house rule that breaks the standby. Rule DB-6 says max\_worker\_processes equals physical cores, which is 16 on gw-db03 and 32 on the primary. PostgreSQL will not run a hot standby with a lower value than its primary. The standard allows exceptions if they are recorded.
- Reports, dashboards, and the partition job. Reports last up to 30 minutes and dashboards may lag 60 s, so hot\_standby\_feedback is needed rather than a long replay delay. Feedback does not protect against the exclusive lock from the 03:15 partition job (vendor guide section 8), which falls inside the night pack (load workbook), so that job must move to after about 04:50 Los Angeles time.
- The deaf lanes. Josh's email describes quiet lanes failing on Monday mornings. The cause comes from joining three facts: tg-lane waits on an idle LISTEN connection (vendor guide 3.2), the zone firewall silently removes sessions idle for 15 minutes (network workbook), and Linux sends its first keepalive after 2 hours (host facts). The cure is keepalives well under 15 minutes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | gw-db01's postgresql.conf waits for gw-db02 first and falls back to gw-db03, with names that parse | On gw-db01, synchronous\_standby\_names = 'FIRST 1 ("gw-db02", "gw-db03")' or the equivalent '1 (...)' or plain list in that order, with gw-db02 first. synchronous\_commit is on (or remote\_apply), or left at its default of on. The names match the application\_name (or cluster\_name) set in each standby's file. Because the names contain hyphens, each is in double quotes inside the single quotes; un-hyphenated names that match on both sides are also fine. |
| c2 | 9 | gw-db02 and gw-db03 files are right for the day each becomes primary, with no editing | All four: (a) gw-db02's synchronous\_standby\_names lists gw-db01 first, then gw-db03, not itself; (b) gw-db03's list is empty, since it runs alone and would otherwise freeze every write; (c) SQL creates replication slots on gw-db02 for gw-db01 and gw-db03, as well as those on gw-db01 (pg\_basebackup does not copy slots); (d) gw-db03 follows whichever server is primary, by connecting to gwdb-rw or to a list of both San Pedro servers. |
| c3 | 6 | Losing gw-db02 stalls gate writes 20 seconds at most, and tg\_ingest never waits for a standby | wal\_sender\_timeout is set to 20 s or less, and above about 3 s, on gw-db01 and gw-db02 (the default is 60 s), or per standby through the connection options. AND tg\_ingest has synchronous\_commit set to local or off, by ALTER ROLE or an equivalent that works with transaction pooling. No other writing role is exempted. |
| c4 | 11 | WAL kept for Phoenix is capped to fit the disk, and gw-db03 can catch up from the archive | Three parts. (1) The worst 12 hours in the WAL log is found: about 310 GiB from 06:00 on Sunday June 7, the monthly maintenance, or about 419 GiB with 35% growth (accept 405 to 435). (2) It is seen not to fit: 85% of the 446 GiB WAL disk is 379 GiB, less max\_wal\_size. So on gw-db01 and gw-db02 max\_slot\_wal\_keep\_size + max\_wal\_size is 379 GiB or less, for example 300GB + 64GB. (3) gw-db03 has a restore\_command using pgBackRest archive-get from gw-bk01, so it can catch up after its slot is dropped. The note explains this. |
| c5 | 7 | gw-db03's connection, worker, sender, and lock limits are no lower than the primary's | On gw-db03, max\_connections, max\_worker\_processes, max\_wal\_senders, max\_locks\_per\_transaction, and max\_prepared\_transactions are each equal to or above the values on gw-db01 and gw-db02. In particular max\_worker\_processes is at least 32 although the server has only 16 cores, which breaks rule DB-6, and the exception is recorded in a comment or the note. PostgreSQL refuses to run as a hot standby otherwise. |
| c6 | 10 | PgBouncer pools are sized for two surviving hosts, and max\_connections covers every pool on one server | On each application server: tg\_web at least 30 (platform total 59), tg\_ingest at least 14 (total 28), tg\_lane at least 22 (44 lanes, not 38), tg\_sched at least 2, tg\_dash at least 7 (total 13), tg\_report 4 to 6. max\_connections, the same on all three database servers, is at least three times the sum of one server's configured limits (reserve pools included, read-only pools included) + 20 + 5. With the minimum pools that is 268 (262 with 4 report workers). Larger pools are fine if max\_connections covers them. |
| c7 | 8 | Each TideGate service gets a PgBouncer pooling mode it can work with | All three: (a) tg\_lane and tg\_sched use session pooling (or connect directly), because LISTEN, session advisory locks, and temporary tables break under transaction pooling, while tg\_web, tg\_ingest, and tg\_dash use transaction pooling; (b) max\_prepared\_statements is above 0 in pgbouncer.ini, or prepared = off; (c) session\_init is blank and search\_path is carried by ALTER ROLE or ALTER DATABASE. db\_url names in tidegate.conf point to the matching PgBouncer databases. |
| c8 | 7 | Standby settings let 30-minute reports finish while dashboards stay within 60 seconds | On gw-db02 hot\_standby\_feedback = on and max\_standby\_streaming\_delay is 60 s or less. gw-db01 has the same two settings, as it is the standby after a switch. |
| c9 | 5 | The daily partition job runs after the night pack and before 06:00, Los Angeles time | In tidegate.conf partition\_roll\_at is moved from 03:15 to between about 04:50 and 05:55, and sched timezone is America/Los\_Angeles. Reason: dropping a partition takes an exclusive lock that is replayed on the standby and cancels running reports, which hot\_standby\_feedback does not prevent. June's longest pack was 78 minutes; with 35% growth it is 105 minutes, ending about 04:50. |
| c10 | 7 | Quiet lanes stay connected: keepalives beat the 15-minute firewall, and HAProxy outlasts 240-second pings | (a) TCP keepalives on the link from application server to database start at under 15 minutes idle (900 s), for example tcp\_keepidle in pgbouncer.ini, tcp\_keepalives\_idle in postgresql.conf, or net.ipv4.tcp\_keepalive\_time. The Linux default is 7200 s. (b) In haproxy.cfg the lane WebSocket timeout (timeout tunnel) is above 240 s, and timeout server for web traffic is above the 90 s kiosk wait. The note ties (a) to the lanes that go deaf on Monday mornings. |
| c11 | 8 | The load balancer pair fails over once, stays put, and drops dead application servers | All five: (a) both keepalived files say state BACKUP and nopreempt (it is ignored with state MASTER); (b) the HAProxy check has no weight, or weight 0, so a failure puts that server in FAULT; with nopreempt, lowering priority by a weight does not move the address; (c) unicast\_src\_ip and unicast\_peer are used, as multicast is blocked; (d) the router ID is not 10, 41, or 51; (e) HAProxy marks a dead application server down within 10 s and has on-marked-down shutdown-sessions on the lane servers. |
| c12 | 4 | Backups kept on gw-bk01 really cover 14 days, and the timers follow Los Angeles time | repo1-retention-full is 3 or more with weekly fulls, or repo1-retention-full-type = time with repo1-retention-full = 14 or more. Two weekly fulls cover only 7 days just after a new full. AND the daily systemd timer starts after about 04:50 and by about 05:55, written with America/Los\_Angeles in OnCalendar. |
| c13 | 5 | Enough huge pages are reserved on each database server for PostgreSQL to start | vm.nr\_hugepages is above the bare shared\_buffers figure by about 2% to 13%. With 64GB on gw-db01 and gw-db02, the bare figure is 32,768 pages and a good value is about 33,500 to 37,000. With 32GB on gw-db03, the bare figure is 16,384 and a good value is about 16,800 to 18,500. huge\_pages = on. With exactly the bare figure the server will not start. |
| c14 | 4 | The build note tells the duty engineer what these settings do on a bad night | The note plainly gives at least three of these: if gw-db02 and Phoenix are both away, gate writes freeze until the synchronous list is cleared; while gw-db02 is out each gate commit waits about 13 ms on Phoenix; after a long outage gw-db03's dropped slot must be recreated before it streams again; if gw-db03 runs alone the archive on gw-bk01 is gone, so archiving must be switched off or pointed elsewhere before its WAL disk fills; if gw-bk01 is down, WAL builds up on the primary despite the slot limit. |

Fatal mistakes:

- No usable configuration files: the work only describes settings, or gives fragments with the rest left to the reader.
- Gate transactions would freeze for good when one standby is lost (only one standby named, or both required to confirm), or are not replicated synchronously at all.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
