Dakota, I've done the workbook, the two conf files and a three-page change record for you. Page 3 of the record is Arjun's steps and the rollback. I ran those steps and the rollback on two small PostgreSQL 16 test servers, without real huge pages.

**Elizabeth's report has to move.** It should start at 00:30 instead of 05:22, from Mon 31 Aug and no later than Fri 4 Sep.
- **Landing time:** once Jack loads Rock Hill's history on 5–6 Sep, its longest run would land about 08:45.
- **What it blocks:** it also stops vacuum on the item table every morning, and dead rows reached 42% in July. The new settings end that.
- **Until it moves:** if icdb01 failed around 08:00 on a Monday, icdb02 could need about 50 minutes to catch up before taking over. If the report can't move, the record gives a fallback.

**Tagwell's guide: don't paste it in.** Crash recovery would take about 21 minutes against your limit of 10, and acknowledged scans could be lost. Four of its lines would also be ignored because old values on both servers override them, and a database setting overrides a fifth. Those old values would have blocked four of our lines too, so the steps clear them.

**You are signing for three misses:**
- **icdb02 down for 4 hours (4.2):** from the worst start time, the reserved WAL covers 2 h 04 min. After that icdb02 catches up from the backup archive, so Arjun needs to confirm how many days it keeps.
- **pg_wal under 80% in every case (4.1):** no setting limits it if archiving stops. Arjun needs to add an alert.
- **No acknowledged scan lost (3.2):** this holds for a crash, but not if icdb01 and its disks are gone for good.

**Crash recovery passes, barely.** The worst case is 9 min 57 s, on cautious assumptions. Rock Hill traffic has never been replayed, so Jack should repeat the power-off test before 5 Oct.

**What the others can expect:**
- **Gabriel:** slow board loads on staging went from 842 to 561 ms with the larger cache.
- **Wanda:** the close gets more parallel workers, but it has never been tested, so I can't promise a time.
- **Jack:** the item table stops bloating, but its file won't shrink without a separate rewrite.
- **You:** icdb01's processor peaked at 70% in July. At full Rock Hill volume I estimate about 91%, and no setting fixes that.

My main assumptions are the service name `postgresql-16`, the conf.d path (step 1 checks both), and the report growing 24% with Rock Hill. The rest are on the workbook's Assumptions sheet.

Files are in output/:
- REQ-20814_parameter_workbook.xlsx
- REQ-20814_change_record.docx
- icdb01.conf
- icdb02.conf
