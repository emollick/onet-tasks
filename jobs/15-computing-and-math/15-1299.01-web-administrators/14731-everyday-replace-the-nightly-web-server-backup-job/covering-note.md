Sandra, the new backup job is ready. Emeka can load it on Thursday the 18th by following the steps at the top of `web01-backup-nightly`.

**Not tested on real systems:** I had no NAS, depot or MariaDB here, nor rsync or ssh, so I used stand-ins for those. The PostgreSQL and call-in database restores ran for real. My tests passed, including dropped mounts, a depot outage, failed dumps and a rebuild from the depot copy. Emeka's steps therefore include a real restore of www before the schedule goes on. That takes www offline for some minutes.

**How it runs**
- **Nightly, 12:20 am:** All five live apps and the server setup go to both places. If one place is down, the other still gets its copy.
- **First Reedsville copy:** This should take about 2.5 hours and finish around 3:15 am. Copying stops at 4:30 if it isn't done, then carries on the next night. Later nights should take minutes.
- **Space:** Unchanged files aren't stored twice. I expect roughly 95 GB on the NAS and 75 GB at Reedsville, plus whatever new files come in.
- **Orders:** These are copied at quarter past every hour, day and night.
- **Passwords:** None are in the scripts.

**Choices I made**
- If a Sunday or a 1st fails, the next good night is kept in its place.
- Staging and the retired sites are left out, as Isabella's register says.
- I added a 5:05 am check. It emails webalerts if either place lacks a good copy, or if web01 has an app or database nobody added to the backup.
- A restore first saves what it is about to replace. If it fails partway, that app stays offline until someone reruns it.

**For Emeka**
- Switch off the old job on Thursday, or it will keep deleting the old backups you want left alone.
- Once the new job has had two good nights, delete the old script, because the database root password is in it. I'd change that password too, and update `/root/.my.cnf` to match.

**For Isabella's plan**
- Keep a copy of the depot key somewhere other than web01. I left it out of the backups on purpose.
- The depot only accepts web01, so a replacement machine has to be let in first.
- A rebuilt machine also needs internet access for sires and callin.

The zip is `output/web01-backup.zip`.
