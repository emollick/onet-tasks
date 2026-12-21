# Replace the nightly web server backup job

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14731

> **O\*NET task:** Back up or modify applications and related data to provide for disaster recovery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the backup, hourly order dump and restore scripts, settings and cron file that protect five live web applications on two backup sites. |
|:---|:---|
| Employer (invented) | Seven Mountains Breeders Cooperative, Centre Hall, PA |
| To hand over | Zip of shell scripts, settings/exclude files and a cron file |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **45 minutes**, so 95.3% of a person's time is saved (three judges: 20 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Web Administrator  
> **From:** Sandra Williams, IT Manager, Seven Mountains Breeders Cooperative, Centre Hall  
> **Date:** Tuesday, June 9, 2026  
> **Re:** New backup job for web01
>
> Hi there,
>
> You'll remember the disk scare in May. We got lucky. Afterward Tariq and I looked at his old backup script and it only covers www and members. Nothing we've added since is in it: not orders, not sires, not the call-in board. So I'd like it replaced.
>
> What I'm after:
>
> - Every night, everything that's live on web01: files, databases, and whatever server setup we'd need to put it all on a fresh machine. Isabella's register says what's live and what isn't worth keeping.
> - One copy on the NAS and one at the Reedsville depot. Emeka's email has the details and the limits.
> - On the NAS, keep 14 nights, 8 Sundays and 12 firsts of the month. At Reedsville, the last 7 nights and the 12 monthlies.
> - Orders every hour as well. Peggy says her desk could retype an hour of orders but never a day. Just the database is fine. Keep two days of those in both places.
> - An email to webalerts when something fails. The old one says "backup complete" no matter what happened!
> - A restore script, so we can bring back one app, or all of it, from whatever night we pick, using either copy. Tariq did it from memory in May and I don't want to see that again.
>
> Oh, and the passwords shouldn't sit in the script anymore. Emeka set up a login for it.
>
> Please send me one zip with the scripts, any settings or exclude files they use, and the cron file, laid out so Emeka can drop it onto web01 on Thursday the 18th. Comments at the top of each script on how to install and run it are plenty. Isabella is writing the recovery plan itself, so no need for a document.
>
> Dana brought whoopie pies, they're in the break room. Go soon.
>
> Thanks so much,  
> Sandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_room\_for\_web\_backups.eml](inputs/RE_room_for_web_backups.eml) · email, 3 KB
- [app-config-excerpts.txt](inputs/app-config-excerpts.txt) · text, 2 KB
- [nginx-sites-enabled.conf](inputs/nginx-sites-enabled.conf) · CONF file, 5 KB
- [nightly-backup.log](inputs/nightly-backup.log) · log, 11 KB
- [nightly-backup.sh](inputs/nightly-backup.sh) · shell script, 1 KB
- [web-app-register.xlsx](inputs/web-app-register.xlsx) · Excel workbook, 7 KB
- [web01-cron.txt](inputs/web01-cron.txt) · text, 1 KB
- [web01-survey-2026-06-08.txt](inputs/web01-survey-2026-06-08.txt) · text, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [web01-backup.zip](output/web01-backup.zip) · ZIP archive, 24 KB

Covering note. The graders had it too.

> Sandra, the new backup job is ready. Emeka can load it on Thursday the 18th by following the steps at the top of `web01-backup-nightly`.
>
> **Not tested on real systems:** I had no NAS, depot or MariaDB here, nor rsync or ssh, so I used stand-ins for those. The PostgreSQL and call-in database restores ran for real. My tests passed, including dropped mounts, a depot outage, failed dumps and a rebuild from the depot copy. Emeka's steps therefore include a real restore of www before the schedule goes on. That takes www offline for some minutes.
>
> **How it runs**
> - **Nightly, 12:20 am:** All five live apps and the server setup go to both places. If one place is down, the other still gets its copy.
> - **First Reedsville copy:** This should take about 2.5 hours and finish around 3:15 am. Copying stops at 4:30 if it isn't done, then carries on the next night. Later nights should take minutes.
> - **Space:** Unchanged files aren't stored twice. I expect roughly 95 GB on the NAS and 75 GB at Reedsville, plus whatever new files come in.
> - **Orders:** These are copied at quarter past every hour, day and night.
> - **Passwords:** None are in the scripts.
>
> **Choices I made**
> - If a Sunday or a 1st fails, the next good night is kept in its place.
> - Staging and the retired sites are left out, as Isabella's register says.
> - I added a 5:05 am check. It emails webalerts if either place lacks a good copy, or if web01 has an app or database nobody added to the backup.
> - A restore first saves what it is about to replace. If it fails partway, that app stays offline until someone reruns it.
>
> **For Emeka**
> - Switch off the old job on Thursday, or it will keep deleting the old backups you want left alone.
> - Once the new job has had two good nights, delete the old script, because the database root password is in it. I'd change that password too, and update `/root/.my.cnf` to match.
>
> **For Isabella's plan**
> - Keep a copy of the depot key somewhere other than web01. I left it out of the backups on purpose.
> - The depot only accepts web01, so a replacement machine has to be let in first.
> - A rebuilt machine also needs internet access for sires and callin.
>
> The zip is `output/web01-backup.zip`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 2 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The backup, alerts and restore cover everything asked for and are ready to load. But one recovery instruction could silently leave a day's orders missing, the very loss Sandra said must never happen.
  - Rewrite the new-machine recovery steps so they say to list the hourly orders copies and load the last one made before the failure, not "latest". (10 minutes)
- **10 minutes** (counts). The backup covers everything live, keeps the right copies and reports failures. But someone following the rebuild steps after a disaster could lose a day's orders without noticing, the one loss the memo rules out.
  - Change the new-machine instructions so the last orders step names the final hourly copy made before the failure, not "latest", which may hold only last night's orders. (10 minutes)
- **10 minutes**. It covers every live site, both locations, the retention rules, alerts and restores. One rebuild instruction could quietly lose a day's orders, the loss Sandra most wanted to avoid. Correcting that line makes it ready to install.
  - Correct the new-machine instructions so they name the last hourly orders copy made before the failure, not "latest", which may by then hold only last night's orders. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The new-machine steps end by loading the "latest" hourly orders copy. The full restore has already restarted the hourly job, which may have just copied last night's orders. A day's orders could stay missing while it says "Done". The steps should name the last pre-failure copy. *(reasoning or advice)*

Slips that would do no harm:

1. The notes say no backup runs during a restore, but practice restores into a separate folder skip that safeguard. One from Reedsville can overlap a backup and briefly exceed the 50 Mbit/s line limit. It should wait its turn or run slower. *(does not work)*

The verdict: A thorough backup package that covers every live app, keeps the right copies in both places and reports failures honestly. Its main flaw is in the new-machine rebuild steps, which can silently bring back last night's orders instead of the most recent hourly copy.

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
| What it does best | Covers every live app, database and server setting, checks each copy before trusting it, and restores one app or everything from either location. | Backs up every live app correctly, verifies each copy at both sites, and gives a careful restore script that saves current data first. | Backs up every live app correctly to both places, verifies each copy, reports real failures, and includes a careful restore script covering one app or everything. |
| What holds it back | The new-machine steps say to load the "latest" hourly orders copy, which could by then be a fresh copy of last night's data. | The new-machine steps say to load the "latest" hourly orders, which could be a copy of last night's data and hide a lost day. | The new-machine steps load the "latest" hourly orders copy, which may by then be last night's data, quietly leaving a day of orders missing. |
| Why this grade | It meets every request, respects the space, timing and line limits, and gives a careful, tested-style restore. The orders trap is real but confined to a full rebuild, shows the copy's time, and is recoverable. | It covers everything asked: all five apps, both sites, retention, honest alerts and tested-style install steps. One rebuild instruction is risky, but the right orders copy still exists for two days. Most professionals would leave bigger gaps. | It meets every request and limit, with safeguards most administrators would skip. One rebuild instruction could reload stale orders, but the right copy stays available for two days and the wording is easily fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. It covers everything asked and is careful and well explained. But following the written rebuild steps could silently lose up to a day of orders, the one loss Sandra ruled out. The other faults are rare or easily noticed.
  - Change the full-rebuild steps so the newest hourly orders copy is noted and restored before hourly backups restart, instead of trusting "latest" afterwards. (20 minutes)
- **45 minutes** (counts). The backups cover everything asked for, respect the limits in normal running and report failures honestly. But after a full rebuild, recent orders could be missed without warning, the one loss the request said must never happen.
  - Keep the hourly orders backup off during a rebuild until the newest orders are recovered, and correct the written rebuild steps, so a day's orders cannot be silently missed. (25 minutes)
  - Make restoring the sire directory or call-in board rebuild its software packages to match the restored night, or clearly warn when they may not match. (20 minutes)
- **45 minutes**. The backups cover everything asked for, to both places, with working alerts. But following the rebuild steps after a crash could silently lose up to a day of orders, which the request said must never happen.
  - Keep the hourly orders backup off during a rebuild until the day's orders are recovered, and correct the written step that says to restore "latest". (25 minutes)
  - Make restoring the sire directory or call-in board rebuild its software packages to match the chosen night, or clearly warn when they may not match. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Rebuilding web01 switches the hourly orders backup back on before the day's orders are recovered. The next run saves last night's orders as the newest copy, so the written step to restore "latest" can silently miss up to a day of orders. *(reasoning or advice)*
2. Restoring the sire directory or call-in board to an earlier night brings back old code but keeps the software packages now installed. If those changed or were damaged, the app runs on the wrong ones, with no warning. They should be rebuilt or flagged. *(does not work)*

Slips that would do no harm:

1. Restoring only an app's files for www, members or orders brings back its old database password without resetting the database to match. If the password has changed since, the site cannot connect, yet the script reports it as back. *(does not work)*
2. The settings file says no backup runs during a restore, but practice restores into a separate folder do not block backups. One from Reedsville overlapping a backup can use about 55 to 87 Mbit/s, over the 50 limit. *(fact or figure)*

The verdict: A thorough, well-explained backup package that covers every live app, keeps to the storage and line limits, and reports failures honestly. The restore side needs fixing first: the full-rebuild steps can lose a day of orders, and rolling back two apps can leave mismatched software.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Covers every live app and both sites, with verified copies, honest failure alerts, and a careful restore script that saves current data first. | It backs up every live app to both places, checks each copy, reports failures honestly, and restores any app from either copy with safeguards. | It covers every live app, both storage sites, honest failure alerts and a careful restore that checks dumps and saves current data first. |
| What holds it back | After a full rebuild, the hourly job can save stale orders as "latest", so the written recovery step may silently lose up to a day. | After a full rebuild, the hourly job can save stale orders as "latest", so following the written step could silently lose a day's orders. | After a full rebuild, the hourly orders job can restart early, so restoring "latest" may quietly bring back last night's orders. |
| Why this grade | It does everything asked, respects the limits, and is open about what was not tested. The rebuild flaw with orders is real, but it is rare and recoverable from older hourly copies. Most professionals' restore scripts would be weaker. | Everything Sandra asked for is there and ready to install, with careful checks and clear steps. The rebuild flaw is real but rare, and older hourly copies survive. Most professionals would leave more gaps, especially in the restore script. | Everything asked for is there, with safeguards and install steps most professionals would skip. The rebuild trap with orders is real, but older hourly copies survive for two days and the fix is small. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Installed the package as its header says and ran it against real MariaDB 10.11, PostgreSQL 16, SQLite, rsync and sshd, with stand-ins for findmnt, mail and systemctl. The nightly and hourly jobs both exited 0, with sets in both places.
- Compared the conf and exclude list with Isabella's register, the app settings and Emeka's survey. All five live apps, their data folders and the server setup are covered. Staging, caches, venvs and thumbnails are skipped as the register says.
- Dumped with a read-only backup login holding Emeka's grants. The trigger, procedure, event and database logins were all in the output.
- Damaged all five apps, then restored them from the NAS and again from the depot copy. Files, owners and databases came back, and the app logins still worked.
- Wiped the databases, logins, accounts and folders and rebuilt with `web01-restore all`. The rebuild finished, but the documented next step for newer orders failed (see mistake).
- Simulated 14 months of retention, with and without failed nights. The NAS kept 14 nights, 8 Sundays and 12 monthlies. Reedsville kept 7 nights and 12 monthlies.
- Simulated the NAS being unmounted. Nothing went to the NAS, the depot still got its copy, and an alert was sent.
- Forced a database dump to fail. The set was marked incomplete and an alert was sent.
- Checked the bandwidth figures: 4800 + 980 KiB/s is about 47.4 Mbit/s, under the 50 limit. The first depot copy of about 41 GB works out at about 2.5 hours.
- Not tested: the 04:30 stop and resume of a partly finished depot copy.

Inspector 2:

- Method: installed the package on Ubuntu 24.04 with real rsync 3.2, MariaDB 10.11, PostgreSQL 16, sqlite3 and sshd. The NAS mount check, mail and systemctl were stand-ins.
- Nightly run to NAS and depot over ssh: exit 0. All five databases, seven app folders, server setup and checksums were present in both sets.
- Scope against the register, survey and app configs: all live apps, databases and server paths are covered. Staging, retired sites and junk folders are left out.
- Restored all five apps from the NAS and again from the depot after damaging files and databases. Data, triggers, routines, owners and modes came back correctly.
- Rebuild test: dropped all databases, logins, service accounts and /srv, then ran 'all' from the depot. Everything came back.
- Hourly orders copy, restore with --hour, restore with --to, and list: all work.
- NAS not mounted: nothing written there, the depot still got its copy, and an alert was sent with exit 1.
- Depot copy stopped at the cut-off time: the next run linked the finished files and sent only the rest.
- Retention simulated over 481 nights with failures: NAS keeps 14 nights, 8 Sundays and 12 monthlies; depot keeps 7 nights and 12 monthlies. Stand-ins for failed nights work.
- Size, time and bandwidth figures recalculated: about 41 GB first copy, about 2.5 hours, and 47.5 Mbit/s for nightly plus hourly. All correct.
- Restored sires to a set with a different requirements.txt: the venv was not rebuilt, yet the script reported success.
- Ran the hourly orders job during a depot restore with --to: both ran together, so the combined limit is above 50 Mbit/s.
- Restored orders with --files-only after a database password change: the script said 'back' but the database login was refused.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Live apps to cover: www, members, orders, sires, callin. Files: /srv/www/www, /srv/www/members, /srv/www/orders, /srv/data/members-files (outside the members code folder), /srv/apps/sires, /srv/media/sires, /srv/apps/callin. Left out: staging (copied from www), fair2021 and jobs (retired, removed). The redirects vhost is covered by /etc/nginx.
   - The work **agrees**
2. Databases: MariaDB smbc\_wp, smbc\_members, smbc\_orders using --defaults-extra-file=/etc/mysql/backup.cnf with --single-transaction, --routines, --triggers, --events (members has 3 triggers, 2 procedures, 1 event); PostgreSQL sires with pg\_dump as postgres plus roles (pg\_dumpall --globals-only); callin.sqlite3 with sqlite3 .backup or VACUUM INTO, not a plain copy, because it is live in WAL mode. MariaDB users and grants should be kept too.
   - The work **agrees**
3. Server setup to include: /etc/nginx, /etc/php/8.3, /etc/letsencrypt, /etc/mysql, /etc/postgresql/16, /etc/smbc (sires.env, callin.env), the three systemd units, /etc/cron.d and the user crontabs, /etc/logrotate.d/smbc, /etc/msmtprc, /usr/local/bin.
   - The work **agrees**
4. Excludes from the register: wp-content/cache, wp-content/updraft, members node\_modules, storage/framework and storage/logs for members and orders, both venvs, sires \_thumbs. This takes a nightly set from about 62 GiB to about 40.8 GiB (40,474 MiB files before compression plus 1,340 MiB compressed dumps).
   - The work **agrees**
5. Space: NAS 14+8+12 = at most 34 full sets x 40.8 = about 1,390 GiB, plus 353 GiB old backups and about 7 GiB hourly dumps, fits 2 TB. Depot 7+12 = at most 19 sets = about 833 GB, fits 1 TB. Without the excludes neither fits as full sets (about 2,112 GiB and 1,267 GB). Hard-linked snapshots need far less.
   - The work **agrees**
6. Depot copy: rsync over ssh as webbackup@depot01.int.sevenmtnbreeders.coop with /root/.ssh/id\_ed25519\_depot to /backup/web01, capped at 50 Mbit/s = 6.25 MB/s, so --bwlimit of about 6100 (KiB/s) or less. A full 43.8 GB set takes about 1 h 57 min. With roughly 25 min to build the set, a start after midnight and by about 2:00 am ends before 4:45 am.
   - The work **agrees**
7. Hourly orders job: cron every hour, dump of smbc\_orders only (about 152 MB compressed, about 25 s to send), to NAS and depot, 48 hours kept in each place.
   - The work **agrees**
8. Safety behaviour: stop if /mnt/nas-web is not a mounted share; write under /mnt/nas-web/web01 and never touch /mnt/nas-web/backups; detect failed dumps (pipefail or exit checks); email webalerts@sevenmtnbreeders.coop on any failure and report success only when all steps worked; remove the old 02:00 line from root's crontab. Restore takes app (or all), date and source (NAS or depot), and loads databases with an admin login since the backup login is read-only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
