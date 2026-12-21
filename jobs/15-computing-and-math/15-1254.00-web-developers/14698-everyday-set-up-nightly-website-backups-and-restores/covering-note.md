Graciela,

The backup kit is ready for Arthur: both scripts, the settings file, the cron entry, his install readme and the one-page restore sheet. **It hasn't run against the real servers yet.** I tested it on the sample copy, with stand-ins for rsync, ssh, mail and MariaDB because I didn't have the real ones here.

In those tests it handled failed nights, a replay of the December plugin problem, every kind of restore, and 80 nights of clearing out old copies.

**On Tuesday the 20th:** have Arthur do the short practice restore in the readme before the sheet goes up. It includes the main site, which will be down briefly while its database reloads, so please agree on a time with him.

**Backups**
- **Schedule:** it runs at 3:30 AM Eastern all year. That is after the orders export and Arthur's file server pull, and before his 5:00 AM offsite copy.
- **What's kept:** 14 nights plus 8 Sundays comes to 20 copies, because two of the Sundays fall inside the 14 nights.
- **Space:** I estimate 18 GB for the first copy and about 26 GB once all 20 are there. It won't go past 60 GB, and it emails a warning on Sundays once it reaches 54 GB.
- **No email isn't proof it ran:** you also won't hear anything if the job never starts. `sudo web-restore list` on backup01 shows the latest copies, so check it now and then.

**Restores**
- **Newer tickets and photos stay:** putting back the orders files never removes tickets, photos or exports added since that night, because those are the only copies. On main and SDS, files added since that night are removed, after being saved.
- **Orders database:** it asks whether Janice and Emeka have been called before it goes on. The sheet says to try orders files first, since that loses no orders.
- **Saved copies:** what was live before a restore is kept for 60 days, and the script prints the command to undo.
- **Jerry's old zips:** they stay on web01 and don't come down.
- **Apache configs:** they're backed up, but Arthur has to put them back by hand.

**Question for Arthur:** is he happy with this going offsite? His 5:00 AM job will pick up customer paperwork, both databases and the site passwords, so the far end needs about 26 GB free.

Files are in /work/output:
- normanskill-web-backup.zip
