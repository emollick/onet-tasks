# Genomics / IT sync, Tue 11 Aug 2026

Typed up by Heather between meetings, sorry for the shorthand.
There: Heather, Marvin, Julie, Emeka, Jack

- Jack overwrote a sample sheet last Wednesday and asked for the copy from the night before. The newest copy anywhere is 24 July. So hangman has had no backup since the server move, and nobody got an alert. Jack is redoing the sheet by hand.
- Emeka: the NextSeq 2000 does two runs a week from now on, same size as the finished ones so far. Everything else together adds about 150 GB a week to the NAS.
- Julie: IT-014 rev 3 is in force and hangman has to meet it starting this week. She also wants to know if it all fits on palouse.
- Marvin has the server Thursday at 5 pm. He has root, so he installs. He wants finished files, nothing left to fill in.

**ACTION (you), by end of day Wednesday:** get the nightly backup on hangman working again and up to IT-014 rev 3.

Please hand over:

1. The complete files, ready to drop in: `backup_hangman.sh`, `backup_hangman.conf`, `backup_hangman.exclude` and the full root crontab. Same names as now. If it needs anything else on the server, include that too.
2. An install note for Marvin, Word, two pages at most. What was broken, what he does on Thursday and in what order (including clearing up whatever the failed nights left behind), and how he checks the first night and does the restore test. At the bottom put the answer for Julie: does it fit, and roughly when do we get down to 10% free.

Marvin pulled everything off the server this morning: the script, its config and exclude list, root's crontab, the log, and a snapshot of disks and folders. His email from the move and the standard are in there too. You won't have a login on hangman before Thursday, so try what you can on dummy folders at your end.

Heather
