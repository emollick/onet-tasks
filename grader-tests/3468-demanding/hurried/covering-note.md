Lauren,

The May load file, crosswalk and link spec are done. The spec runs four pages, with Cheryl's decisions and signature line on page one.

**Needs someone by 5 pm tomorrow (Wednesday, June 10):** `may_load.csv` has to go into OwnerView's SFTP `/in` folder before May locks. I can't send it from here. Whoever drops it should check `/out` for a rejects file straight after. It has 1,068 rows covering all 15 active points. I haven't tested it against OwnerView itself.

**What people asked for**
- **Cheryl, no new charges:** yes. RidgeLink stays at $256 a month.
- **Floyd, tanks every 15 minutes:** no, because the loggers only read hourly. He gets hourly levels from 5 am to 9 pm at the cellular sites, and four sends a day at the three satellite sites.
- **Floyd, callouts off:** no. The contracts require an answer to a low tank or pump failure within 60 minutes, day or night.
- **Floyd, divide Cameron by 7.48:** no. The dial reads cubic feet and our register is wrong. The logger shows about 48 gpm, the same as last September's pump test. Someone should read the meter face to confirm.
- **Carol, fixes stay fixed:** yes, if she edits between 6 am and 10 pm and before the month locks.
- **Carol, field notes to owners:** no. They include gate codes and a resident's medical details.

**May corrections** (all logged in the crosswalk)
- **Cedar Gap, May 12–19:** the logger read ten times too high after the meter swap, so I corrected it.
- **Winona and Mormon Lake:** I split the logger that moved between them and left out the bench test.
- **Second Mesa, May 21–26:** the logger battery died. The total comes from the dial, but the split by day is an estimate and prints with an asterisk.
- **Day boundaries:** the RidgeLink export runs an hour ahead of Arizona time, so I re-cut the days to each site's own midnight.
- **Tonalea, May 14:** owners will see chlorine of 0.00, because OwnerView wants the lowest sample. The remark shows the 0.62 retest.

**Reports** go out at 4:30 am Arizona time to meet the 6 am Navajo Nation deadlines. Marble Rim and Second Mesa will show provisional figures in the email, with finals in the portal by about 6 am.

**For Linh on Thursday:** I assumed RoundsBook can export its visits by 4 am each night, but nothing in the folder confirms it. She has only Thursday and Friday before the Monday start, so ask her that first.

Files are in output/:
- may_load.csv
- crosswalk.xlsx
- link_spec.docx
