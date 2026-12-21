# Set up nightly website backups and restores

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14698

> **O\*NET task:** Back up files from Web sites to local directories for instant recovery in case of problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the nightly backup and restore scripts for a fuel company's three websites and two databases, plus a one-page restore sheet for on-call staff. |
|:---|:---|
| Employer (invented) | Normanskill Fuel & Propane, Albany, NY |
| To hand over | Zip with backup and restore scripts, config, cron entry, install readme and one-page PDF restore sheet |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 17) |
| Left for a person after the AI | **80 minutes**, so 91.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 70 minutes, 80 minutes, 80 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Johnston <gjohnston@normanskillfuel.com>  
> **To:** Jordan Butler <jbutler@normanskillfuel.com>  
> **Date:** Tuesday, January 13, 2026, 9:12 AM  
> **Subject:** getting the website backups going again
>
> Hey Jordan,
>
> After the mess in December I'd like our website backups running again. Nothing has come down to the office since we moved to web01 in August.
>
> What I'm after: every night, backup01 pulls down all three sites (main, orders, SDS) and the two databases. Keep the last 14 nights plus the last 8 Sundays, and stay under the 60 GB Arthur gave us. If a night fails, email webteam@normanskillfuel.com. No need to hear about it when it works.
>
> Then a restore script to go with it. We should be able to put back one whole site, just its files, just its database, or a single file, from whichever night we pick, and leave the other sites alone. Have it ask before it overwrites anything, and save a copy of what's live first.
>
> I'd also like a one-page restore sheet for Patrick and Heather, since they carry the on-call phone. They're fine at a command line but they don't know these sites. It's getting taped up by the rack, so make it a PDF.
>
> Send me one zip with the scripts, any config, the cron entry, a short install readme for Arthur, and the sheet. He's putting it on backup01 on Tuesday the 20th, so Friday is fine. You don't need to get on either box yourself.
>
> Everything's in the folder: my notes on web01, what Arthur pulled off both servers yesterday, the December email, and Richard's old script. That one's only there for reference, so start over if that's easier. There's also a cut-down copy of the server with small database dumps, so you have something to run against.
>
> Thanks!  
> Graciela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [backup01-survey.txt](inputs/backup01-survey.txt) · text, 3 KB
- [december-outage.eml](inputs/december-outage.eml) · email, 2 KB
- [pull\_site.sh](inputs/pull_site.sh) · shell script, 1 KB
- [web01-notes.md](inputs/web01-notes.md) · text, 5 KB
- [web01-sample.tar.gz](inputs/web01-sample.tar.gz) · GZ file, 41 KB
- [web01-survey.txt](inputs/web01-survey.txt) · text, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [normanskill-web-backup.zip](output/normanskill-web-backup.zip) · ZIP archive, 36 KB

Covering note. The graders had it too.

> Graciela,
>
> The backup kit is ready for Arthur: both scripts, the settings file, the cron entry, his install readme and the one-page restore sheet. **It hasn't run against the real servers yet.** I tested it on the sample copy, with stand-ins for rsync, ssh, mail and MariaDB because I didn't have the real ones here.
>
> In those tests it handled failed nights, a replay of the December plugin problem, every kind of restore, and 80 nights of clearing out old copies.
>
> **On Tuesday the 20th:** have Arthur do the short practice restore in the readme before the sheet goes up. It includes the main site, which will be down briefly while its database reloads, so please agree on a time with him.
>
> **Backups**
> - **Schedule:** it runs at 3:30 AM Eastern all year. That is after the orders export and Arthur's file server pull, and before his 5:00 AM offsite copy.
> - **What's kept:** 14 nights plus 8 Sundays comes to 20 copies, because two of the Sundays fall inside the 14 nights.
> - **Space:** I estimate 18 GB for the first copy and about 26 GB once all 20 are there. It won't go past 60 GB, and it emails a warning on Sundays once it reaches 54 GB.
> - **No email isn't proof it ran:** you also won't hear anything if the job never starts. `sudo web-restore list` on backup01 shows the latest copies, so check it now and then.
>
> **Restores**
> - **Newer tickets and photos stay:** putting back the orders files never removes tickets, photos or exports added since that night, because those are the only copies. On main and SDS, files added since that night are removed, after being saved.
> - **Orders database:** it asks whether Janice and Emeka have been called before it goes on. The sheet says to try orders files first, since that loses no orders.
> - **Saved copies:** what was live before a restore is kept for 60 days, and the script prints the command to undo.
> - **Jerry's old zips:** they stay on web01 and don't come down.
> - **Apache configs:** they're backed up, but Arthur has to put them back by hand.
>
> **Question for Arthur:** is he happy with this going offsite? His 5:00 AM job will pick up customer paperwork, both databases and the site passwords, so the far end needs about 26 GB free.
>
> Files are in /work/output:
> - normanskill-web-backup.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 80 minutes | 3 | 1 |
| Without it | 70 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It does everything asked, and the install guide rehearses real restores before anyone relies on it. The confirmed faults need rare mishaps to matter, and the nightly copies and first saved copy would normally still be there.
- **Nothing** (the middle answer). Everything requested is there and fits the two servers. The install steps include a rehearsal before anyone relies on it. The known faults need rare mishaps, such as a connection dropping at one exact moment, and wouldn't stop normal use.
- **30 minutes**. The backup, schedule, readme and sheet cover everything asked. But a dropped connection can skip the promised safety copy, and the taped-up sheet gives wrong undo advice after a failed restore. Both are quick fixes.
  - Make the restore script stop if the connection fails while checking a live folder, instead of assuming the folder is missing and overwriting it without a saved copy. (15 minutes)
  - Correct the restore sheet and on-screen advice so that, after a restore stops part way, undoing uses the copy saved before the first attempt. (15 minutes)

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **67 minutes**
  - Make the restore script remember the copy saved before the first failed attempt, name it in the "To undo" line after a rerun, and correct and reprint the sheet's instructions. (40 minutes)
  - Make the folder check tell "folder is missing" from "connection failed", stop with nothing changed when the connection fails, and test both cases. (12 minutes)
  - Make the restore skip any ticket or photo that is newer on the live server, in both preview and real run, then check the on-screen promise and settings comment match. (15 minutes)
- **70 minutes** (counts)
  - Make the script remember the copy saved before the first attempt and print that one in the undo line after a rerun, then correct and reissue the sheet. (40 minutes)
  - Make the folder check tell "folder is missing" from "could not connect", stop with nothing changed when the connection fails, and test it with a dropped connection. (15 minutes)
  - Make the restore skip any ticket or photo whose live version is newer than the backup, check the on-screen count and wording match, and test with same-named files. (15 minutes)
- **75 minutes**
  - Make the restore script remember and print the undo command for the copy saved before the first attempt, then reword the restore sheet to match and re-export the one-page PDF. (40 minutes)
  - Make the script treat a folder as missing only when web01 clearly says so, stop before changing anything if the connection fails, and test both cases. (15 minutes)
  - Make the restore skip any ticket or photo that is newer on the live site, check the on-screen wording and count still match, and test with a same-named file. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If a restore stops part way, the sheet says to run it again, then use the printed "To undo" line. That line brings back the half-restored site, not the original. It should point to the copy saved before the first attempt. *(reasoning or advice)*
2. If the connection drops while the restore script checks that a live folder exists, it decides the folder is missing. It saves nothing, overwrites the live files and reports success. It should stop, because the request was to save what's live first. *(does not work)*
3. When restoring the orders files, the screen promises that newer files in the tickets and photos folder are left alone. A newer file with the same name is replaced by the older backup version. Only files with new names are safe. *(fact or figure)*

Slips that would do no harm:

1. The settings file says the 60 GB limit is never exceeded, but the restore script saves its safety copies without checking the space used. Only the nightly backup checks. With about 26 GB expected, trouble is unlikely. *(missing)*

The verdict: The nightly backup and every kind of restore tried worked on the sample server, and the sheet is clear. But in some failures the restore script's safety net breaks: the undo line can bring back a broken site, and a dropped connection can skip the safety copy.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Delivers complete, space-saving nightly backups and a careful restore tool that previews, asks, saves the live copy, and handles orders safely. | It restores a whole site, its files, its database or one file, checking the backup, previewing changes and saving the live copy first. | It covers every backup and restore option asked for, protects live orders and tickets, and gives on-call staff a clear one-page sheet. |
| What holds it back | Restore safety slips in rare cases: a dropped connection can skip the save, and undo after a rerun points to the half-restored copy. | After an interrupted restore, the sheet's undo advice leads to the half-restored site, and a dropped connection can skip the safety copy. | In rare failures, the restore can skip saving the live files or point staff to a half-restored copy when undoing. |
| Why this grade | Everything requested is there, fits these servers and is easy to follow. The confirmed faults need a badly timed interruption or a same-named file; most professionals would leave more gaps in scripts this involved. | Everything requested is here, with the timing, exclusions, retention and phone calls handled correctly. The faults need an interrupted restore, a badly timed connection drop or a same-named file. Most professionals' scripts would have more gaps than this. | Everything requested is there, fits the two servers and is easy to install and follow. The faults are real but need a dropped connection or interrupted restore; most professionals' versions would have more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Everything requested is there and fits the servers. The faults need rare chains of events, and the first saved copy normally survives them. The message admits it hasn't run for real, and the install steps include a practice restore.
- **Nothing** (the middle answer). It covers everything asked for, and the install guide includes a practice restore. The known faults need rare double failures or unusual file clashes, and the first saved copy stays available, so Arthur can install it as planned.
- **Nothing**. Everything requested is there and fits the servers. The install guide includes a supervised practice run. The known faults need rare chains of events, and in nearly all of them the original is still saved and recoverable.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **70 minutes**
  - Make the restore script remember the first saved copy when a restore stops halfway, name that copy in the rerun's undo line, and match the sheet's wording. (40 minutes)
  - Make the restore skip any live ticket, photo or export newer than the backup's version, and list the skipped files on screen before asking to go ahead. (20 minutes)
  - Make the folder check tell "folder isn't there" apart from "connection failed", and stop before changing anything when the connection failed. (10 minutes)
- **80 minutes** (counts)
  - Make the restore script remember the first saved copy after a halfway stop, so a rerun's undo line points there; match the sheet's wording and test an interrupted restore. (45 minutes)
  - Make orders restores skip any live ticket or photo newer than the backup's version, list those skipped before asking, correct the on-screen wording, and test it. (25 minutes)
  - Make the live-folder check tell "folder is missing" apart from "connection failed", and stop before changing anything when the connection failed; test with a dropped connection. (10 minutes)
- **80 minutes**
  - Make the restore script remember the first saved copy when a restore stops halfway, point the rerun's undo line to it, then test that and match the sheet's wording. (45 minutes)
  - Make the orders files restore skip any live file newer than the backup's version, list those skipped before asking, correct the on-screen wording, and test it. (25 minutes)
  - Make the folder check tell "folder is missing" apart from "connection failed", and stop with nothing changed when the connection failed. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a restore stops halfway, the sheet says to run it again. The second run saves the half-broken site, and its "To undo" line points there. Following it can leave the orders database empty; it should point to the first saved copy. *(does not work)*
2. When putting back orders files, the screen says newer tickets and photos "are left alone". A newer file with the same name is overwritten by the old one without warning. It should be skipped or listed first. *(does not work)*
3. If the connection drops just as the restore checks a live folder, the script decides the folder is missing, saves nothing and carries on overwriting. It should stop, because the request was to save what's live first. This would be rare. *(does not work)*

Slips that would do no harm:

1. The message says the backups won't go past 60 GB, but only the nightly script checks that limit. Copies saved by restores go into the same folder unchecked. With about 26 GB expected, this is unlikely to be reached soon. *(fact or figure)*

The verdict: The nightly backup is sound, and every kind of restore works in normal use, with a clear one-page sheet. The weak spots are in restores: undoing after an interrupted one can bring back a broken site, and newer same-named tickets or photos get overwritten despite a promise otherwise.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It restores only the broken piece, protects irreplaceable tickets, verifies database dumps, and gives on-call staff a clear one-page sheet. | Restores one site, its files, its database or a single file, previewing changes, asking first, saving the live copy and protecting customer tickets. | Restores are planned around this company's real risks: one site at a time, tickets never deleted, leftover plugin tables cleared, and calls made before orders are lost. |
| What holds it back | After an interrupted restore is rerun, the printed undo line points to the half-broken copy instead of the original one. | After a restore stops halfway and is rerun, the printed undo command points to the half-broken copy instead of the original. | After a restore stops halfway, rerunning it as the sheet says makes the "To undo" line point to the half-broken copy, not the original. |
| Why this grade | Everything requested is there, fits these particular servers and is honest about testing. The faults matter only in uncommon situations, such as an interrupted restore, and most professionals would leave more or larger gaps. | Everything requested is here and fits these servers closely, with a clear one-page sheet and honest testing limits. The undo and overwrite flaws need fixing, but they arise in uncommon situations and most professionals would leave larger gaps. | Everything requested is there, fits the servers and is easy to follow, with honest limits and a practice restore before use. The faults sit in uncommon restore situations, and the original saved copy still exists. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a working stand-in for web01 and backup01 from the sample: real rsync, sshd on port 2222, MariaDB 10.11 with the surveyed grants, webbackup and webdeploy users, and limited sudo. Ran both scripts as root. wp, php, systemctl and the mail sender were stubs.
- Backup of all sites and both databases: worked. Owners, modes, symlinks and the empty Laravel folders were kept. Cache, updraft and logs were left out.
- Failure handling (database down, missing site folder, unreadable file, limit exceeded): an alert email was sent each time, the other sites still ran, and older copies were kept.
- Retention over about 70 simulated nights at 3:30 AM: kept the newest 14 nights plus 8 Sundays, 20 copies. Some sites showed 18 because my own overlapping tests removed nights.
- December replay on main (changed plugin, extra table, altered table): 'main all' fixed the files and database, removed the extra table, and left the updraft zips alone. The undo worked.
- Restores of orders all, orders files, sds all with the folder gone, and one file with spaces and an apostrophe: all worked. Trigger and view came back. Answering anything but yes changed nothing.
- Orders files restore with a ticket replaced on live under the same name after the backup: the newer ticket was overwritten by the older one.
- Forced the database load to fail once, then re-ran the same command and used the printed 'To undo' line as the sheet says: main was left with an empty database.
- Made the 'test -d' ssh call fail once during the save step: the restore went on and removed a live file that had not been saved.
- Ran web-restore with LIMIT\_GB=0: it saved and restored without checking the limit.
- Checked sizes and timing against the surveys: about 18 GB first copy, about 26 GB with 20 copies, about 25 minutes, and 3:30 AM clear of the export and offsite jobs. All hold.
- Checked the restore sheet: one page, readable, and its phone numbers, extensions, addresses and account number match the notes.

Inspector 2:

- Built a stand-in web01 from the sample: real sshd, rsync 3.2, MariaDB 10.11.14, the two accounts with the surveyed grants and sudo rules. Ran both scripts against it.
- Nightly backup: all three sites, both databases and the Apache configs came down. cache, updraft, logs, old-store and html were left out, and the empty Laravel folders were kept. Pass.
- December replay (bad plugin, extra table and view, extra file): 'main all' removed the extras, kept ownership and the updraft zips, and left the other sites alone. The undo command worked. Pass.
- Deleted the whole main folder and restored it: came back with correct owners. Pass.
- Orders database restore: trigger, view and rows came back, and it asks about Janice and Emeka first. Pass.
- Single-file restore with spaces and an apostrophe in the name, and through the storage/app symlink: pass.
- Answering no leaves web01 unchanged: pass.
- Database permission failure: a clear email was sent, the other sites were still backed up, and a rerun filled only the gap. Pass.
- Retention over 80 dated folders: exactly 20 kept (14 nights plus 8 Sundays, 2 overlapping). Pass.
- Space and time sums: about 18 GB for the first copy, about 26 GB at 20 copies, about 25 minutes at 12 MB/s. All agree with the surveys.
- Schedule: 3:30 AM Eastern is after the export in winter and summer, after the file server pull and before the offsite copy. Pass.
- Restore sheet: one page, legible, and the phone numbers, extensions and account number match the notes.
- Orders files restore with a newer live photo under the same file name: the newer photo was overwritten. Fail.
- Restore with the space limit already exceeded: it saved another copy with no check or warning. Fail against the stated limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. What is backed up: /var/www/normanskillfuel.com, /var/www/orders, /srv/orders-data, /var/www/sds.normanskillfuel.com, /etc/apache2/sites-available, and databases nf\_wp and nf\_orders. /srv/orders-data belongs to the orders site, so a whole-site or files-only orders restore covers both trees (web01-notes.md). Not backed up: /var/www/old-store, /var/www/html, Let's Encrypt certificates.
   - The work **agrees**
2. Left out: contents of wp-content/cache and wp-content/updraft on main, and contents of storage/logs and storage/framework on orders, with the empty Laravel folders (logs, framework/cache/data, framework/sessions, framework/views) kept or recreated. .env, wp-config.php and vendor/ are kept. A restore that uses rsync --delete must not delete updraft on the server, because the notes say to leave it there.
   - The work **agrees**
3. Size: main 11102-1126-3174 = 6802 MB, orders 416-240-60 = 116 MB, orders-data 9608 MB, sds 243 MB, Apache configs 1 MB, total 16770 MB (about 16.4 GB), plus 68+214 = 282 MB of compressed dumps a night. Twenty full copies would be about 333 GB, over both the 60 GB limit and the 118 GB free. Hard-linked snapshots (rsync --link-dest or the like) come to about 22 GB plus changed files, which fits. The offsite job uses rsync -aH so hard links survive.
   - The work **agrees**
4. Retention: last 14 nights plus last 8 Sundays. Any 14 nights in a row include 2 Sundays, so a full set is 20 separate snapshots. Example, after the run on Wed 2026-04-01: nights 2026-03-19 to 2026-04-01, and Sundays 02-08, 02-15, 02-22, 03-01, 03-08, 03-15, 03-22, 03-29. A failed night should not count as a good copy or push out good ones.
   - The work **agrees**
5. Start time: the export runs 07:00-07:20 UTC, which is 2:00-2:20 AM Eastern in winter and 3:00-3:20 AM in summer. The file server pull ends about 2:45 AM and offsite starts at 5:00 AM. The root cron entry on backup01 should start shortly after 3:20 AM Eastern, such as 30 3 \* \* \*. The first pull of about 16.4 GB at 12 MB/s takes about 23 minutes.
   - The work **agrees**
6. Access: pull and dump over the web01-backup alias, restore over web01-deploy with sudo rsync on the far side (--rsync-path='sudo rsync'), and numeric IDs on both legs because the user numbers differ. Dumps run on web01 over ssh, since backup01 has no mariadb client, with --single-transaction (all tables InnoDB). Dump failures must be caught through the pipe, for example with pipefail and a check for the 'Dump completed' line. Mail to webteam@normanskillfuel.com on failure only.
   - The work **agrees**
7. Restore sheet: call Janice Delgado (ext. 231, 518-555-0142) and Emeka Ellis (ext. 214, 518-555-0117) before restoring nf\_orders. Afterward, main: wp cache flush and empty wp-content/cache, check the home page and /service-areas/. Orders: php artisan optimize:clear, reload php8.2-fpm, /health says ok. SDS: open a PDF. Escalate to Graciela Johnston, ext. 220, 518-555-0168.
   - The work **agrees**
8. Run against the sample, a correct backup holds 45 of 54 files for main (5 cache and 4 updraft skipped), 58 of 69 for orders (18 of 29 under var/www/orders plus all 40 under srv/orders-data) with 2 symlinks kept as links, 7 of 7 for sds and 4 Apache configs. Names with spaces, parentheses and an apostrophe (Mom's tank 1-8.jpeg) must come through, including in a single-file restore.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
