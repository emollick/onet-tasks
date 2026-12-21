**#gauging-eng, Tuesday, March 10, 2026**

**Virginia Watkins** 9:52 AM
Arjun, between meetings so quick. Console firmware 3.4 still treats every tank as dead level with flat ends, scaled to whatever full volume got keyed in. Derita Asphalt's tank has 5 in of fall and reads about 350 gal low over most of the top half. Told them we're fixing it properly.

**Virginia Watkins** 9:54 AM
Need you to work out a real volume method. Pitched tank, any of our four head types, probe anywhere along the shell. Level to gallons, and gallons back to level. Requirements are in ENG-118, please stick to the interface and the compute limits.

**Ronald Rojas** 9:58 AM
I'm porting it to C starting Friday morning. Plain Python I can follow line by line, and a note with the formulas and constants so I'm not reverse engineering it from code again

**Virginia Watkins** 10:41 AM
ok out of that one, 5 min. By end of day Thursday:

1. `tankvol.py`
2. `strapping_charts.xlsx` for the 8 tanks on Harold's schedule. He'll load them at the sites by hand until 4.0 ships
3. method note, Word or PDF, 4 pages max. Put in the checks against the Yadkin chart and Harold's water fill

**Virginia Watkins** 10:43 AM
Also in the note, a small table: for each of the 8 tanks, the biggest change from the 3.4 reading at any whole inch, which way, and at what height. Judith's support line gets the calls when the numbers move

**Virginia Watkins** 10:44 AM
Files: ENG-118_revB.docx, D-0412_tank_geometry.pdf, tank_schedule.xlsx, volcalc_34.c, yadkin_chart_PT-4072.pdf, water_fill_2618-01.xlsx. Back in meetings til 3
