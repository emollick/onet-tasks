**#hut-hvac** · Tuesday, July 14, 2026

**Monique Lee** 11:52 AM
hey, between meetings so this is in pieces. need you to write the hut HVAC controller, the program that goes on the new RTUs and replaces the thermostats

**Monique Lee** 11:53 AM
Pamela's rev 3 sequence is final, build to that. Sven's template shows how the RTU calls it and what's in sites.json. points and alarm codes are in the workbook

**Monique Lee** 11:54 AM
three things back, all in one folder:
- `hut_controller.py`, one file, same program for all nine huts
- `sites.json` filled in for all nine, from the June survey
- `grb_replay.csv`, what you get running it through Sven's simulator on the June 27-30 weather with your Grabill settings

**Randy Novak** 11:58 AM
that replay has the storm in it. Sunday the 28th both compressors came on together on generator at Grabill and took the generator out. I was out there till almost midnight. please not again

**Monique Lee** 12:01 PM
^ yes, that's the one I'll look at first. sim prints run hours and kWh at the end too, we're paying for these units to run all summer so I don't want them on more than they need to be

**Randy Novak** 12:03 PM
and comment it so Mason and I can follow it, we're the ones standing in a hut at 2am with it open on a laptop

**Monique Lee** 12:04 PM
need it Friday noon. Sven loads Grabill on Tuesday the 21st, other eight the week after. he's on vacation till Monday so just go with what's in the folder. in the board thing till 3, thx
