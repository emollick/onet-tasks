Janet, the XSFR encoder is finished, and the coded reports for 17 to 19 November are straight out of it with no hand edits: 71 METARs and 46 SPECIs. All times below are UTC. **Please hold the file back from Pawnee until decisions 1 and 2 below are settled.**

**Left out or thrown away**
- **Wind, 18th, 0932 to 1727 (24 reports):** the vane froze at 0912 and the propeller then slowed to a false calm. These reports have no wind group and end in `$`. Tell Pawnee that means no data, not calm. I also threw out readings up to 42 kt from when Aaron freed the sensor by hand.
- **Hourly rain, 18th, 0744 to 1953 (31 reports):** the gauge was iced, so these carry PNO and no P group. The 3-, 6- and 24-hour totals affected are sent as `6////` and `7////`. Ice melt and a hand tip were not counted as rain.
- **Calibration water, 17th:** the 0.12 in Aaron poured through the gauge was not counted.
- **2053 METAR, 19th:** missed because the logger was off for the battery change. The 2353 report therefore has no 3-hour pressure change.
- **Kept:** the calm winds on the 19th are real. The data and the tech log both show the sensor was free.

**What you have to decide before 1 December**
1. **How do we check sea-level pressure?** I used the standard reduction but had no approved station table to check it against. Until it is checked, one line in the config file sends SLPNO instead.
2. **Who checks the output against FMH-1?** There was no copy in the folder, so I coded its rules from working knowledge.
3. **When does freezing rain end?** The ICD only says when it begins. I hold it until the rain stops or changes, or the temperature goes above 0.0. Without that, there would be 25 false SPECIs on the 18th.
4. **Is snow graded by visibility or by rate?** I used visibility, as FMH-1 does, and recommend keeping it.
5. **Who enters sensor work from the tech log into the config file?** Also decide whether reports already sent get reissued when a late entry changes them.
6. **Who runs it live?** The program turns files into reports. Nothing yet runs it every minute or sends them.
7. **Do we accept losing wind and rain in the next ice storm, or fit heated sensors?**

Keep `xsfr_config.ini` in the same folder as the program. The input folder also needs the files for the day before your first day. After each run, the screen lists what was left out and why.

Files are in output/:
- xsfr_encode.py
- xsfr_config.ini
- xsfr_obs.txt
- XSFR_cover_note.docx
