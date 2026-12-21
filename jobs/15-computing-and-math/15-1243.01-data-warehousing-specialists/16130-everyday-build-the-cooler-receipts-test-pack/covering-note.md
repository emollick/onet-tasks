Samantha,

The DW-412 test pack is ready: 54 unit cases and 6 integration cases, 309 checks in all. I've also put a loose copy of the test plan next to the zip for Nancy to sign.

**Getting it running**
- **Olga:** unzip it in `/dw/test/packs`. The zip already contains the `DW-412` folder.
- **Kyle:** one command, given in `README.txt`, runs everything in order. It first checks that the database, files, procedures and seed data are in place, and stops with a reason if not. It ends with pass or fail by case, plus expected and actual for every failed check.
- **Keep the tables free:** the run wipes the DW-412 tables before nearly every case, so it can't overlap with Olga's performance and security tests.

**Expected numbers for the two nights**

| | After Nov 3 | After Nov 4 |
|---|---|---|
| Customer lines read / loaded / rejected | 43 / 41 / 2 | 46 / 45 / 1 |
| Receipt lines read / loaded / rejected | 127 / 121 / 6 | 140 / 134 / 6 |
| Customer rows, including Unknown | 53 | 59 |
| Summary rows | 23 | 37 |
| Lots / still open | 121 / 40 | 221 / 43 |
| Weight (kg) | 141,120.44 | 265,195.61 |
| Temperature exceptions / excess hours | 11 / 131 | 21 / 310 |

Rejects by code are in the plan and the scripts. The scripts also compare every customer, lot and summary row, so if a total is off, Kyle can see which rows caused it.

**How I checked it**
I haven't seen Kyle's code. I wrote a throwaway load from the spec to try the scripts on, and all 60 cases passed. I then put 43 deliberate faults into it one at a time, and each was caught by at least one case. It is not in the pack. My test setup is still on my own machine because I couldn't clear it off; nothing on the TEST server was touched.

**Questions the spec doesn't answer** (not tested, and they don't change the numbers above)
1. Should time in the cooler allow for daylight saving? A lot that sat over the November 1 clock change shows an hour short, which can shift excess hours by one. Winona may want a say.
2. What should happen to readable values in the wrong format, such as "12.0" pieces or a time like 11/09/2026 8:00 AM?
3. Should the log show a file name when a step fails or is skipped?

**For Nancy:** lot L4418477 was keyed with customer C1O812, letter O. It looks like a typo for C10812. The lot stays under Unknown until someone corrects it in CoolTrack.

Files are in /work/output:
- DW-412.zip
- DW-412_test_plan.docx
