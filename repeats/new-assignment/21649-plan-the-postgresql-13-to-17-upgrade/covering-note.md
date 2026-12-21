Lisa, Vikram: the runbook, the config for 17 and the three cron scripts are ready. The upgrade fits the July 18 window. If it goes to plan, Caleb finishes about 12:45 am.

I haven't been able to run a real 13 to 17 upgrade. I rehearsed the night, both back-outs and the scripts with your schema and made-up data, but only on PostgreSQL 16 and without PostGIS. Prep steps P3 to P7 test the real thing on kc-db1 without taking anything down. **Please have Caleb do them by Wednesday July 15**, while Vikram is still around.

**How late he can back out**
- **Until 11:50 pm:** going back to 13 takes about 10 minutes, plus reopening.
- **After 17 has started:** the only way back is restoring that night's backup, and he has to start that by **12:30 am**. There isn't room to copy 224 GB, so 17 takes over 13's files.
- **After ingest restarts:** there's no going back without losing readings. He tests the portal before that point.

**Lisa**
- Riders get no alarm texts from 9 pm until about 12:30 am, 2:45 at the latest. Someone should tell them.
- Caleb needs your phone number on page 1, and the portal staff login from the safe. He'll have nobody technical to call that night.

**Vikram**
- **The check:** it stopped on `array_accum`, which P6 fixes. PostGIS for 17 isn't installed either and would have stopped it next; that's P3.
- **Cron:** the Saturday dump and the 2:00 am weekly backup both fall inside the window, so Caleb turns cron off and puts it back.
- **`postgresql.conf`:** two of the old settings would have stopped 17 from starting, so they're gone. Old values and reasons are beside each line.
- **`kc_dbstat.sh`:** the checkpoint query is rewritten because those counters moved in 17. The other two scripts only needed paths changed.

**The slow portal:** the new config should help, but I don't expect it to be the whole fix. The five-minute refresh of `mv_latest_reading` reads all of this year's data each time. It accounts for 92% of the disk reads in your top 15 statements. A small index should fix most of it, and I'd add it the week after; details are on the last page.

Everything is in `output/`. Caleb needs the `sql` folder too, because the runbook uses those files:
- kc-db1_PG17_runbook.docx
- postgresql.conf
- scripts/
- sql/
