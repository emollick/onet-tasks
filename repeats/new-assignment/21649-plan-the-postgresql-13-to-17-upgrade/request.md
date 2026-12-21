**Kannah Creek Flow Services, #database, Tue July 7**

**Lisa Contreras** 8:52 AM
morning! ok so the database thing. Vikram tells me Postgres 13 is out of support, and I can tell you the portal has been a dog ever since we signed the new ditch companies. Can we get the upgrade done this month please 🙏

**Vikram Murray** 8:58 AM
13 to 17, same box (kc-db1). 17 not 18, I've run the portal, ingest and alarms against 17 on my laptop all June and they're happy. Also we put 64 GB in db1 in March and nobody touched the config, it's still set up for the old 16 GB machine, so that's half the point of this

**Vikram Murray** 9:01 AM
I put the 17 packages on last week and ran the pg_upgrade check. It stopped on something, output's in the folder. Didn't go any further

**Lisa Contreras** 9:04 AM
Window is Sat July 18, 9pm. Everything has to be back up by 3am Sunday, riders start looking at their gates around 4:30. The loggers hold 24 hrs of readings and send them when we're back so being down is ok, just not late

**Lisa Contreras** 9:05 AM
oh and Caleb Jimenez will be the one at the keyboard! You're away that weekend and Vikram's up on the Flat Tops with no signal. Caleb's good on Linux and has sudo on both machines but he's not a database person, so write it so he can just follow it

**Vikram Murray** 9:11 AM
so from you:
- the runbook, Word doc, from the prep that week through Sunday morning. Actual commands, what he should see, how to back out and how late he can still do it
- postgresql.conf for 17, sized for the box as it is now
- our three cron scripts (kc_*.sh), changed where 17 needs it

In the folder: facts from both machines, the current conf, schema dump, top statements, the check output, the scripts

**Lisa Contreras** 9:12 AM
by end of day Friday if you can, Caleb wants to read it over the weekend. thank you!!
