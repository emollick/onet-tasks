Heather, the backup files for hangman and Marvin's install note are ready for Thursday. I couldn't get rsync here, so the job hasn't run with the real one, or on palouse. I tested it on dummy folders with a stand-in for rsync and a real PostgreSQL 16.

The tests covered good nights, about a dozen kinds of failure, and over a year of nights for the retention rules. Step 4 of the note is a quick check with the real rsync and palouse. Marvin should only install the new crontab if that check ends in "All good."

**What was wrong**
- **Wrong place:** the job was still writing to latah's old folder, which is now just a folder on hangman's own system disk. It filled that disk to 100%, and the note covers clearing it.
- **LIMS database:** every dump since the move is empty.
- **NextSeq 2000:** its runs have never been backed up, because the folder wasn't on the list. Please don't delete any of those runs before Friday's backup is confirmed.
- **No alert:** the mail said "OK" every night regardless, and went to the deleted list.

**For Julie**
- **Does it fit?** Yes, until about early February 2027, when palouse reaches 10% free. The standard then stops new backups, so more space is needed by January.
- **Her decision:** the 24 July snapshot holds 4.7 TB of Nextflow work folders that rev 3 says not to keep. Deleting those would move the date to about mid-April 2027. I left them alone.

**What will change**
- The backup starts at 23:45, or 20:00 on Saturdays to stay clear of the Sunday reboot.
- One mail a night goes to genomics-ops, marked OK, WARNING or FAILED. If no mail arrives, treat that as a failure too.
- I added a WARNING when palouse drops below 15% free, about four weeks before backups would stop.
- Mail from root's other cron jobs now goes to genomics-ops as well.
- The first night copies about 1.3 TB and should finish around 04:30 on Friday, if palouse is as fast as latah was.

I added two files: a log rotation file, because the old one could fall a day short of 90 days, and a script for the restore test. Hangman meets rev 3 once the first night is complete and Marvin has recorded a passed restore test.

Files are in output/:
- backup_hangman.sh
- backup_hangman.conf
- backup_hangman.exclude
- crontab_root.txt
- backup_hangman.logrotate
- restore_test_hangman.sh
- hangman_backup_install_note.docx
