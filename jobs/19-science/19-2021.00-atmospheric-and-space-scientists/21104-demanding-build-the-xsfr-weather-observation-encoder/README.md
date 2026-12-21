# Build the XSFR weather observation encoder

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 21104

> **O\*NET task:** Develop computer programs to collect meteorological data or to present meteorological information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that turns raw weather station minute data into coded METAR and SPECI reports, run it on three stormy days, and explain what was withheld. |
|:---|:---|
| Employer (invented) | Salt Fork Flight Range, Enid, OK |
| To hand over | Python program with config file, coded report text file, and one-page cover note |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 32) |
| Left for a person after the AI | **2 hours**, so 92.9% of a person's time is saved (three judges: 1 hour 30 minutes, 2 hours, 2 hours 20 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#met-desk, Friday 20 November 2026**
>
> **Janet Graham** 8:12 AM  
> Rachel, the XSFR encoder is yours. I need a program that turns our minute files into proper METARs and SPECIs. Customers' ground stations read these with software, so every character has to be right.
>
> **Janet Graham** 8:14 AM  
> Use the 17, 18 and 19 November files as the first run. All three days, 0000Z on the 17th to 2359Z on the 19th. The 16th is in there for lead-in only, don't send me reports for it. Pawnee Aerial had aircraft tied down here through all of it and they get the coded file for their test record.
>
> **Aaron Wang** 8:21 AM  
> Files are in the folder: logger and PWX files for four days, the ICD (Rev C, go by that and FMH-1), site data sheet, and the tech log for November.
>
> **Janet Graham** 8:26 AM  
> What I want back:
> 1. The program. Python 3, standard library only, the control PC has nothing else on it and no internet. It runs as
> `python xsfr_encode.py <input folder> <first day> <last day> <output file>`  
> with days as YYYYMMDD. It has to work on any other days in the same format, because I will be running it on them. No dates or station constants buried in the code. Put those in a config file next to it.
> 2. `xsfr_obs.txt`, the coded reports for the three days, straight out of the program. No hand edits.
> 3. A cover note to me, one page, Word or PDF. Tell me which reports have something left out or thrown away and why, and what I have to decide before this goes live on 1 December.
>
> **Janet Graham** 8:27 AM  
> I don't want a number in there that we can't stand behind. I also don't want good data missing because the program got nervous.
>
> **Janet Graham** 8:29 AM  
> Tuesday noon.
>
> **Rachel Guerrero** 8:31 AM  
> Got it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SFR-MET-002\_site\_data\_sheet.pdf](inputs/SFR-MET-002_site_data_sheet.pdf) · PDF, 5 KB
- [SFR-MET-004\_XSFR\_coded\_obs\_ICD\_RevC.docx](inputs/SFR-MET-004_XSFR_coded_obs_ICD_RevC.docx) · Word document, 40 KB
- [XSFR\_Met1min\_20261116.dat](inputs/XSFR_Met1min_20261116.dat) · DAT file, 130 KB
- [XSFR\_Met1min\_20261117.dat](inputs/XSFR_Met1min_20261117.dat) · DAT file, 130 KB
- [XSFR\_Met1min\_20261118.dat](inputs/XSFR_Met1min_20261118.dat) · DAT file, 128 KB
- [XSFR\_Met1min\_20261119.dat](inputs/XSFR_Met1min_20261119.dat) · DAT file, 128 KB
- [XSFR\_PWX\_20261116.csv](inputs/XSFR_PWX_20261116.csv) · CSV table, 68 KB
- [XSFR\_PWX\_20261117.csv](inputs/XSFR_PWX_20261117.csv) · CSV table, 71 KB
- [XSFR\_PWX\_20261118.csv](inputs/XSFR_PWX_20261118.csv) · CSV table, 71 KB
- [XSFR\_PWX\_20261119.csv](inputs/XSFR_PWX_20261119.csv) · CSV table, 69 KB
- [range\_tech\_log\_Nov2026.xlsx](inputs/range_tech_log_Nov2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [xsfr\_config.ini](output/xsfr_config.ini) · INI file, 4 KB
- [XSFR\_cover\_note.docx](output/XSFR_cover_note.docx) · Word document, 38 KB
- [xsfr\_encode.py](output/xsfr_encode.py) · Python code, 41 KB
- [xsfr\_obs.txt](output/xsfr_obs.txt) · text, 11 KB

XSFR\_cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="XSFR_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Janet, the XSFR encoder is finished, and the coded reports for 17 to 19 November are straight out of it with no hand edits: 71 METARs and 46 SPECIs. All times below are UTC. **Please hold the file back from Pawnee until decisions 1 and 2 below are settled.**
>
> **Left out or thrown away**
> - **Wind, 18th, 0932 to 1727 (24 reports):** the vane froze at 0912 and the propeller then slowed to a false calm. These reports have no wind group and end in `$`. Tell Pawnee that means no data, not calm. I also threw out readings up to 42 kt from when Aaron freed the sensor by hand.
> - **Hourly rain, 18th, 0744 to 1953 (31 reports):** the gauge was iced, so these carry PNO and no P group. The 3-, 6- and 24-hour totals affected are sent as `6////` and `7////`. Ice melt and a hand tip were not counted as rain.
> - **Calibration water, 17th:** the 0.12 in Aaron poured through the gauge was not counted.
> - **2053 METAR, 19th:** missed because the logger was off for the battery change. The 2353 report therefore has no 3-hour pressure change.
> - **Kept:** the calm winds on the 19th are real. The data and the tech log both show the sensor was free.
>
> **What you have to decide before 1 December**
> 1. **How do we check sea-level pressure?** I used the standard reduction but had no approved station table to check it against. Until it is checked, one line in the config file sends SLPNO instead.
> 2. **Who checks the output against FMH-1?** There was no copy in the folder, so I coded its rules from working knowledge.
> 3. **When does freezing rain end?** The ICD only says when it begins. I hold it until the rain stops or changes, or the temperature goes above 0.0. Without that, there would be 25 false SPECIs on the 18th.
> 4. **Is snow graded by visibility or by rate?** I used visibility, as FMH-1 does, and recommend keeping it.
> 5. **Who enters sensor work from the tech log into the config file?** Also decide whether reports already sent get reissued when a late entry changes them.
> 6. **Who runs it live?** The program turns files into reports. Nothing yet runs it every minute or sends them.
> 7. **Do we accept losing wind and rain in the next ice storm, or fit heated sensors?**
>
> Keep `xsfr_config.ini` in the same folder as the program. The input folder also needs the files for the day before your first day. After each run, the screen lists what was left out and why.
>
> Files are in output/:
> - xsfr_encode.py
> - xsfr_config.ini
> - xsfr_obs.txt
> - XSFR_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The three days of reports are nearly all sound and the note is candid. But the program must run on other days, and one lost minute during rain makes it throw away good rainfall, which Janet specifically ruled out.
  - Change the program so one missing logger minute during rain no longer discards the hourly, 6-hour and 24-hour rain, then test it with minutes removed. (40 minutes)
  - Make the program flag and list the hourly rain when a weather-sensor dropout removes it, or keep the amount the gauge measured. (20 minutes)
  - Make the program flag peak wind as missing when most of the hour's wind is unusable, so the 1753Z report on the 18th ends with \$. (15 minutes)
  - Rerun the three days, check that only the intended reports changed, and update the cover note, including the 1753Z entry and the 0855Z peak-wind time. (15 minutes)
- **2 hours** (counts). The program runs, reproduces the reports exactly and handles the ice storm well. But one lost minute throws away good rain totals, which she specifically ruled out, and two reports mislead software that reads them.
  - Change the program so one missing logger minute during rain no longer discards the hourly, 6-hour and 24-hour rain, then test it on files with gaps. (35 minutes)
  - Check the coding rules and sea-level pressure against the published handbook and a nearby station, or switch sea-level pressure off, before customers get the file. (40 minutes)
  - Make the program mark the report as incomplete, and list it on screen, when a weather sensor dropout removes the hourly rain amount. (10 minutes)
  - Make the program add the missing-data mark when peak wind cannot be judged, as in the 1753 report on the 18th. (10 minutes)
  - Stop the 0703 report on the 18th claiming zero rain while freezing rain fell into an icing gauge; show the gauge as unavailable. (15 minutes)
  - Run the three days again, compare with the old reports, and correct the cover note, including the time of the highest wind before the freeze. (10 minutes)
- **2 hours 20 minutes**. The program runs, reproduces its reports exactly and handles the ice storm well. But one lost minute wipes out good rain totals, two reports mislead, and the author's own pre-release checks are still outstanding.
  - Fix the program so one missing logger minute during rain no longer throws away the hourly, 6-hour and 24-hour rain totals, then test it with gaps. (30 minutes)
  - Check the coded reports against the federal coding handbook, which the author worked from memory and says must be checked before the customer gets the file. (45 minutes)
  - Check the sea-level pressure calculation against an approved source, or switch those figures off in the settings until that is done. (15 minutes)
  - Make the program flag the report and list it on screen when a weather-sensor outage causes the hourly rain to be dropped. (15 minutes)
  - Make the program add the missing-data flag when too little wind data exists to judge peak wind, which corrects the 1753 report on the 18th. (10 minutes)
  - Correct the 0703 report on the 18th so it says the iced rain gauge was unavailable instead of reporting zero rain. (15 minutes)
  - Rerun the three days, compare with the old output, and update the cover note, including the time of the 26-knot peak wind (0855, not 0911). (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the logger drops a single minute while rain is falling, the program declares the rain gauge unable to measure and discards the hourly, 6-hour and 24-hour rain. Its own settings promise to tolerate 15 missing minutes. *(does not work)*
2. If the weather sensor's data drop out for more than 15 minutes, the hourly rain amount disappears from the report with no missing-data flag and no line in the screen summary, although the gauge measured it. *(does not work)*
3. The 1753Z report on the 18th has no peak wind and no missing-data flag, though wind was usable for only 4 of the 60 minutes. It reads as if no strong gust occurred; it should end with \$. *(missing)*

Slips that would do no harm:

1. The 0703Z freezing-rain report on the 18th still gives rainfall as P0000, though the note says the gauge's last good reading was 0648Z. It should say the gauge was unavailable (PNO). *(fact or figure)*
2. The cover note says the highest wind before the sensor froze was 26 knots at 0911Z. The logger shows the highest was at 0855Z, also 26 knots; only the time is wrong. *(fact or figure)*

The verdict: The three days of coded reports are almost entirely right, and the one-page note is clear and candid about the ice storm. But on other days the program can discard good rain data after brief sensor gaps, sometimes without saying so.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It keeps frozen-sensor wind, ice melt and calibration water out of the reports, keeps the genuine calm winds, and tells Janet exactly why. | It separates bad data from good: frozen wind, ice melt and calibration water are rejected, while the genuine calm in fog is kept. | It catches the frozen wind sensor, iced rain gauge, calibration water and self-clearing ice detector, yet keeps the genuine calm winds on the 19th. |
| What holds it back | One dropped logger minute during rain makes the program discard good hourly and longer rain totals, despite its stated 15-minute tolerance. | One missing logger minute during rain makes the program discard good hourly, 6-hour and 24-hour rainfall, which Janet specifically did not want. | One missing logger minute during rain makes the program discard good hourly and longer rain totals, which Janet specifically did not want. |
| Why this grade | The program runs as asked and reproduces the file exactly. It handles nearly all the bad-sensor periods correctly, and the one-page note is candid. Its gap-handling faults need fixing before launch but barely affect these three days. | The program runs and reproduces the 117 reports exactly, handling the storm's sensor failures well. The one-page note is candid and useful. Faults with dropped minutes need fixing before live use, but most professionals would make more errors. | The program reruns to exactly the submitted file, and the three days' reports are nearly all right despite several sensor traps. The note is honest and useful. The dropped-minute rain fault needs fixing before 1 December, but most would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the program as Janet's command specifies: output is byte-identical to the submitted xsfr\_obs.txt (71 METAR, 46 SPECI). Running the 17th, 18th and 19th as separate days gives the same lines.
- Wrote a separate decoder for wind (352.4° vane offset), gusts, visibility, sky, temperature, dew point, altimeter and sea-level pressure. Every report agreed apart from winds during the iced or hand-moved period.
- Rescanned every minute for visibility, ceiling, low-layer, freezing rain, snow and thunderstorm SPECIs: same 45 times, plus the wind-shift SPECI at 2133Z on the 17th.
- Recomputed peak winds, hourly, 6-hour and 24-hour rain, max/min temperatures and 3-hour pressure changes. All coded values match. The 1753Z METAR on the 18th has a missing peak wind that is not flagged.
- Checked the tech log conversions (calibration pour, mast lowering, funnel tip, battery change) against the data: handled correctly in UTC.
- Tested the cover note's what-if claims: 25 extra SPECIs without the freezing-rain hold, snow graded by rate, and an empty service log. All came out as stated.
- Ran without the previous day's files: the affected groups are left out with \$ and a warning, as stated.
- Removed 21 minutes of PWX1 rows during the rain on the 17th with the gauge data intact: hourly rain disappeared from four reports with no \$, no PNO and no line in the screen summary.
- Checked the cover note's figures (24 no-wind reports, 31 PNO reports, 0.31 in of melt, 42 kt): correct, except the time given for the highest wind before the freeze.

Inspector 2:

- Re-ran the program on 17 to 19 Nov: output is byte-identical to xsfr\_obs.txt (71 METAR, 46 SPECI). Single-day runs joined together give the same file.
- Recomputed wind, gusts, peak wind, temperature, dew point, altimeter and sea-level pressure with separate code. They agree, apart from constant or rounding differences in the altimeter formula. True north offset (352.4) and barometer height (1,354 ft) are applied correctly.
- Checked the traps in the data: calibration water on the 17th, frozen vane and hand-spun readings on the 18th, ice melt, real calm on the 19th, and the missed 2053Z METAR. All handled correctly except the 0703Z P group.
- Read the SPECI logic and its trigger list against ICD 4.2, and spot-checked the raw data at the front, the freezing rain onset and the snow. No wrong or missing SPECI found.
- Checked the pressure-change codes and the maximum/minimum, 3-, 6- and 24-hour groups. All consistent with the data.
- Tested the cover note figures: 25 false SPECIs, 1425Z and 1509Z going away by rate, 0.31 in of melt, 24 and 31 report counts, and the effect of an empty service log. All true.
- Stress runs with NAN values, missing files and dropped lines did not crash. One missing logger minute during rain wipes out the hourly, 6-hour and 24-hour rain groups.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THIS. The reference run gives 71 METARs and 46 SPECIs. There is no METAR at 192053Z: the logger was off for a battery change and the interface document says a missed report is not filled in. Compare the worker's file with the list below. Small differences are normal: 1 kt, 10 degrees where a direction lies near a rounding edge, 0.1 degree, 0.01 inHg, 0.5 to 0.7 hPa in SLP, 1 minute in times. The second character of the group starting with 5 (the shape of the pressure change) depends on method: accept 0 to 3 for a rise and 5 to 8 for a fall. PRESRR is certain at 172153Z and 172253Z; do not penalize it or its absence elsewhere. Begin and end times may be given as two or four digits.
   - The work **agrees**
2. HOW THE KEY VALUES ARE REACHED<br>Direction. The vane's zero mark points to 352.4 true (site data sheet), so true direction is the raw value plus 352.4, which is the raw value minus 7.6. METAR winds are true, so the magnetic variation is not used. Cross-check: the log says the cab display was stuck on 012 while the file holds 19.6.<br>Frozen anemometer. From 0912Z on the 18th the raw direction stays at 19.6 or 19.7 and its deviation is 0.00. The propeller slows over the next hour and reads zero from 1012Z. The log at 04:25 local (1025Z) says the windsock was straight out. It was freed by 11:49 local (1749Z). On the 19th the propeller also reads zero, but the vane still moves every few minutes and the log says dead calm.<br>Gauge. It is not heated (site data sheet). It cannot measure freezing rain or snow, and it releases the melt later, when the processor reports no precipitation. Real rain before the freeze: 0.05 in on the 16th, 0.43 in on the evening of the 17th, 0.07 in from 180141Z to 180553Z.<br>FMH-1 knowledge not in the files: synoptic groups go in the report just before the synoptic hour; the 24-hour maximum and minimum go in the report nearest midnight local standard time (0600Z); the 7 group goes in the 1153Z report; 6//// and 7//// mean an amount that could not be measured; snow intensity goes by visibility; dew point is always over water; M00 is used for temperatures rounding to zero from below; peak wind is remarked when above 25 kt; SPECI visibility limits are 3, 2, 1 and 1/2 mile; ceiling limits are 3000, 1500, 1000, 500 and 200 ft and are judged on the coded height; a SPECI is also due when a layer below 1,000 ft appears and the last report had none.<br>Sea-level pressure at 180853Z: the mean of -1.8 C now and 24.0 C twelve hours earlier is 11.1 C, giving 1018.4 hPa. Current temperature alone gives 1020.7. A running 12-hour average gives 1019.6.
   - The work **agrees**
3. ACCEPTABLE ALTERNATIVES<br>A program that compares measured visibility, not coded visibility, with the limits will send some SPECIs a few minutes early; accept these. The one at 180703Z may come up to 20 minutes early. A SPECI one or two minutes from another on the list may be merged with it. /////KT in place of a missing wind departs from the interface document, but treat it as wind withheld. PK WND at 180953Z may be present (gust at 0855Z, before the freeze) or absent. PNO may be followed by \$ in any report. The wind outage may start anywhere from 0912Z to 0953Z.
   - The work **agrees**
4. SPECI LIST, WITH THE REASON (old value -> new value; cig is ceiling in feet, 99999 means no ceiling; vis is miles)<br>171106Z: cig 99999->800; layer&lt;1000<br>171306Z: cig 900->1000<br>171424Z: cig 1200->1500<br>171536Z: cig 2000->3000<br>172133Z: WSHFT<br>172136Z: TS<br>172142Z: cig 3300->2700<br>172147Z: vis 10.0->2.5<br>172149Z: vis 2.5->1.75<br>172215Z: vis 1.5->2<br>172224Z: vis 2->3<br>172226Z: TS<br>172321Z: cig 1600->1400<br>180203Z: cig 1000->900; layer&lt;1000<br>180611Z: RA light->FZRA light<br>180703Z: vis 3->2.5<br>180744Z: FZRA light->FZRA moderate<br>180746Z: vis 2->1.75<br>180932Z: FZRA moderate->FZRA light<br>181001Z: vis 1.75->2<br>181021Z: cig 500->400<br>181318Z: FZRA light->SN light<br>181328Z: vis 2.5->1.75<br>181359Z: vis 1->0.75<br>181425Z: SN light->SN moderate<br>181509Z: SN moderate->SN light<br>181520Z: vis 0.75->1<br>181555Z: vis 1.75->2<br>181603Z: cig 400->500<br>181614Z: vis 2->3<br>181622Z: SN light->none<br>181639Z: cig 700->1000<br>181703Z: cig 1100->1500<br>181727Z: cig 1500->99999<br>190941Z: vis 9.0->2.5<br>190958Z: vis 2.5->1.75<br>191009Z: vis 1.75->0.75<br>191015Z: cig 99999->200; layer&lt;1000<br>191038Z: vis 0.5->0.25<br>191118Z: cig 200->100<br>191330Z: cig 100->200<br>191347Z: vis 0.25->0.5<br>191405Z: cig 200->99999<br>191418Z: vis 0.5->1<br>191444Z: vis 1->2<br>191503Z: vis 2.5->3
   - The work **agrees**
5. REFERENCE FILE<br>METAR XSFR 170053Z AUTO 17009KT 10SM CLR 16/10 A2988 RMK AO2 SLP119 T01600101<br>METAR XSFR 170153Z AUTO 16010KT 10SM CLR 15/10 A2987 RMK AO2 SLP115 T01530102<br>METAR XSFR 170253Z AUTO 17009KT 10SM CLR 15/10 A2986 RMK AO2 SLP110 T01460100 57011<br>METAR XSFR 170353Z AUTO 17009KT 10SM CLR 14/10 A2985 RMK AO2 SLP105 T01390098<br>METAR XSFR 170453Z AUTO 17009KT 10SM CLR 13/10 A2984 RMK AO2 SLP100 T01320096<br>METAR XSFR 170553Z AUTO 17008KT 10SM CLR 13/10 A2983 RMK AO2 SLP094 T01270097 10166 20127 402080074 57013<br>METAR XSFR 170653Z AUTO 19007KT 10SM CLR 12/09 A2981 RMK AO2 SLP090 T01200095<br>METAR XSFR 170753Z AUTO 18007KT 10SM CLR 12/09 A2981 RMK AO2 SLP086 T01150093<br>METAR XSFR 170853Z AUTO 19007KT 10SM CLR 11/09 A2979 RMK AO2 SLP082 T01110095 57011<br>METAR XSFR 170953Z AUTO 24005KT 10SM CLR 11/09 A2978 RMK AO2 SLP079 T01070093<br>METAR XSFR 171053Z AUTO 19006KT 10SM CLR 10/09 A2977 RMK AO2 SLP077 T01020094<br>SPECI XSFR 171106Z AUTO 18006KT 8SM BKN008 10/09 A2976 RMK AO2 T01010092<br>METAR XSFR 171153Z AUTO 18008KT 4SM BR OVC009 10/09 A2976 RMK AO2 SLP075 70005 T00970089 10126 20097 57011<br>METAR XSFR 171253Z AUTO 18008KT 4SM BR OVC009 10/09 A2974 RMK AO2 SLP069 T00980090<br>SPECI XSFR 171306Z AUTO 18009KT 4SM BR OVC010 10/09 A2974 RMK AO2 T01000094<br>METAR XSFR 171353Z AUTO 18011KT 5SM BR OVC012 11/10 A2973 RMK AO2 SLP063 T01080101<br>SPECI XSFR 171424Z AUTO 18012KT 7SM OVC015 11/10 A2972 RMK AO2 T01140102<br>METAR XSFR 171453Z AUTO 18013KT 9SM OVC020 12/10 A2971 RMK AO2 SLP057 T01190101 57016<br>SPECI XSFR 171536Z AUTO 18016G22KT 10SM OVC030 13/11 A2970 RMK AO2 T01350107<br>METAR XSFR 171553Z AUTO 19015G19KT 10SM BKN031 14/11 A2969 RMK AO2 SLP051 T01410110<br>METAR XSFR 171653Z AUTO 19018G28KT 10SM BKN034 17/12 A2968 RMK AO2 PK WND 19028/52 SLP044 T01660119<br>METAR XSFR 171753Z AUTO 19019G26KT 10SM BKN031 19/13 A2966 RMK AO2 PK WND 20028/13 SLP037 T01920128 10192 20094 57015<br>METAR XSFR 171853Z AUTO 20017G28KT 10SM BKN034 21/13 A2965 RMK AO2 PK WND 19030/29 SLP031 T02100128<br>METAR XSFR 171953Z AUTO 20020G29KT 10SM SCT040 23/14 A2963 RMK AO2 PK WND 20036/41 SLP024 T02280138<br>METAR XSFR 172053Z AUTO 21021G27KT 10SM SCT043 24/15 A2962 RMK AO2 PK WND 20030/1957 SLP018 T02400146 57015<br>SPECI XSFR 172133Z AUTO 27019G29KT 10SM BKN034 OVC065 23/13 A2961 RMK AO2 WSHFT 31 T02270134<br>SPECI XSFR 172136Z AUTO 33023G30KT 10SM TS BKN033 OVC065 21/13 A2962 RMK AO2 WSHFT 31 TSB36 T02090131<br>SPECI XSFR 172142Z AUTO 34025G34KT 10SM TS BKN027 OVC060 17/12 A2964 RMK AO2 WSHFT 31 TSB36 PRESRR T01650120<br>SPECI XSFR 172147Z AUTO 34027G43KT 2 1/2SM TSRA BKN024 OVC041 14/12 A2965 RMK AO2 WSHFT 31 RAB43 TSB36 PRESRR P0001 T01430118<br>SPECI XSFR 172149Z AUTO 34028G43KT 1 3/4SM TSRA BKN023 OVC040 14/12 A2966 RMK AO2 WSHFT 31 RAB43 TSB36 PRESRR P0002 T01380115<br>METAR XSFR 172153Z AUTO 35029G43KT 1 1/2SM +TSRA BR BKN022 OVC040 13/11 A2967 RMK AO2 PK WND 34043/47 WSHFT 31 RAB43 TSB36 PRESRR SLP046 P0008 T01270106<br>SPECI XSFR 172215Z AUTO 35026G34KT 2SM TSRA BR BKN020 OVC037 11/09 A2971 RMK AO2 PRESRR P0027 T01100090<br>SPECI XSFR 172224Z AUTO 35025G37KT 3SM TSRA BR BKN019 OVC036 10/09 A2973 RMK AO2 PRESRR P0030 T01040086<br>SPECI XSFR 172226Z AUTO 35025G37KT 3SM RA BR BKN019 OVC036 10/08 A2973 RMK AO2 TSE26 PRESRR P0031 T01030085<br>METAR XSFR 172253Z AUTO 35022G31KT 6SM -RA BR BKN016 OVC034 09/07 A2977 RMK AO2 PK WND 34040/05 TSE26 PRESRR SLP087 P0034 T00860070<br>SPECI XSFR 172321Z AUTO 35024G30KT 9SM OVC014 07/06 A2980 RMK AO2 RAE12 P0001 T00740059<br>METAR XSFR 172353Z AUTO 35019G30KT 10SM OVC012 06/05 A2983 RMK AO2 PK WND 35033/04 RAE12 SLP107 P0001 60043 T00630049 10242 20063 52068<br>METAR XSFR 180053Z AUTO 01020G26KT 10SM OVC011 05/04 A2985 RMK AO2 PK WND 35031/11 SLP118 T00510038<br>METAR XSFR 180153Z AUTO 01020G28KT 8SM -RA OVC010 04/03 A2988 RMK AO2 PK WND 36029/0054 RAB41 SLP129 P0001 T00410029<br>SPECI XSFR 180203Z AUTO 01018G26KT 7SM -RA OVC009 04/03 A2989 RMK AO2 P0000 T00400028<br>METAR XSFR 180253Z AUTO 36018G26KT 6SM -RA BR OVC009 03/02 A2991 RMK AO2 PK WND 36030/33 SLP138 P0002 60003 T00320020 52028<br>METAR XSFR 180353Z AUTO 01019G25KT 5SM -RA BR OVC008 02/01 A2994 RMK AO2 PK WND 36029/07 SLP147 P0002 T00220012<br>METAR XSFR 180453Z AUTO 36020G28KT 5SM BR OVC007 01/00 A2997 RMK AO2 PK WND 01028/20 RAE37 SLP154 P0001 T00130004<br>METAR XSFR 180553Z AUTO 02023G30KT 4SM -RA BR OVC006 00/M01 A2999 RMK AO2 PK WND 02030/52 RAB40 SLP163 P0001 60007 T00041005 10062 20004 402420004 52027<br>SPECI XSFR 180611Z AUTO 01020G30KT 4SM -FZRA BR OVC006 M00/M01 A3000 RMK AO2 RAE11FZRAB11 T10011009 PNO<br>METAR XSFR 180653Z AUTO 02018G25KT 3SM -FZRA BR OVC005 M00/M01 A3002 RMK AO2 PK WND 01030/06 RAE11FZRAB11 SLP170 T10041013 PNO<br>SPECI XSFR 180703Z AUTO 01018G25KT 2 1/2SM -FZRA BR OVC005 M01/M01 A3002 RMK AO2 T10051014 PNO<br>SPECI XSFR 180744Z AUTO 02019G26KT 2SM FZRA BR OVC005 M01/M02 A3004 RMK AO2 T10111020 PNO<br>SPECI XSFR 180746Z AUTO 02018G26KT 1 3/4SM FZRA BR OVC005 M01/M02 A3004 RMK AO2 T10111020 PNO<br>METAR XSFR 180753Z AUTO 01019G27KT 1 3/4SM FZRA BR OVC005 M01/M02 A3004 RMK AO2 PK WND 02027/50 SLP175 T10121022 PNO<br>METAR XSFR 180853Z AUTO 01021G28KT 1 3/4SM FZRA BR OVC005 M02/M03 A3006 RMK AO2 PK WND 02028/51 SLP184 6//// T10181027 52022 PNO<br>SPECI XSFR 180932Z AUTO 1 3/4SM -FZRA BR OVC005 M02/M03 A3008 RMK AO2 T10211030 PNO \$<br>METAR XSFR 180953Z AUTO 1 3/4SM -FZRA BR OVC005 M02/M03 A3008 RMK AO2 PK WND 01026/0855 SLP201 T10221031 PNO \$<br>SPECI XSFR 181001Z AUTO 2SM -FZRA BR OVC005 M02/M03 A3008 RMK AO2 T10231032 PNO \$<br>SPECI XSFR 181021Z AUTO 2 1/2SM -FZRA BR OVC004 M02/M03 A3009 RMK AO2 T10241033 PNO \$<br>METAR XSFR 181053Z AUTO 2 1/2SM -FZRA BR OVC004 M03/M04 A3011 RMK AO2 SLP213 T10271035 PNO \$<br>METAR XSFR 181153Z AUTO 2 1/2SM -FZRA BR OVC004 M03/M04 A3013 RMK AO2 SLP223 6//// 7//// T10321041 10003 21032 52021 PNO \$<br>METAR XSFR 181253Z AUTO 2 1/2SM -FZRA BR OVC004 M03/M04 A3015 RMK AO2 SLP231 T10341044 PNO \$<br>SPECI XSFR 181318Z AUTO 2 1/2SM -SN BR OVC004 M04/M05 A3015 RMK AO2 FZRAE18SNB18 T10361048 PNO \$<br>SPECI XSFR 181328Z AUTO 1 3/4SM -SN BR OVC004 M04/M05 A3016 RMK AO2 FZRAE18SNB18 T10361049 PNO \$<br>METAR XSFR 181353Z AUTO 1SM -SN BR OVC004 M04/M05 A3016 RMK AO2 FZRAE18SNB18 SLP238 T10371050 PNO \$<br>SPECI XSFR 181359Z AUTO 3/4SM -SN BR OVC004 M04/M05 A3017 RMK AO2 T10371050 PNO \$<br>SPECI XSFR 181425Z AUTO 1/2SM SN FZFG OVC004 M04/M05 A3017 RMK AO2 T10381052 PNO \$<br>METAR XSFR 181453Z AUTO 1/2SM SN FZFG OVC004 M04/M05 A3018 RMK AO2 SLP246 6//// T10391053 52018 PNO \$<br>SPECI XSFR 181509Z AUTO 3/4SM -SN BR OVC004 M04/M05 A3018 RMK AO2 T10381052 PNO \$<br>SPECI XSFR 181520Z AUTO 1SM -SN BR OVC004 M04/M05 A3019 RMK AO2 T10361051 PNO \$<br>METAR XSFR 181553Z AUTO 1 3/4SM -SN BR OVC004 M03/M05 A3020 RMK AO2 SLP252 T10311047 PNO \$<br>SPECI XSFR 181555Z AUTO 2SM -SN BR OVC004 M03/M05 A3020 RMK AO2 T10311047 PNO \$<br>SPECI XSFR 181603Z AUTO 2SM -SN BR OVC005 M03/M05 A3020 RMK AO2 T10301046 PNO \$<br>SPECI XSFR 181614Z AUTO 3SM -SN BR OVC006 M03/M05 A3020 RMK AO2 T10291045 PNO \$<br>SPECI XSFR 181622Z AUTO 4SM BR OVC007 M03/M05 A3021 RMK AO2 SNE22 T10281045 PNO \$<br>SPECI XSFR 181639Z AUTO 6SM BR OVC010 M02/M04 A3021 RMK AO2 SNE22 T10251044 PNO \$<br>METAR XSFR 181653Z AUTO 9SM OVC011 M02/M04 A3022 RMK AO2 SNE22 SLP258 T10231043 PNO \$<br>SPECI XSFR 181703Z AUTO 10SM OVC015 M02/M04 A3022 RMK AO2 T10211042 PNO \$<br>SPECI XSFR 181727Z AUTO 10SM SCT029 M02/M04 A3023 RMK AO2 T10151039 PNO \$<br>METAR XSFR 181753Z AUTO 34014KT 10SM SCT035 M01/M03 A3023 RMK AO2 SLP263 6//// T10081034 11008 21039 52017 PNO<br>METAR XSFR 181853Z AUTO 34013G20KT 10SM CLR 01/M03 A3025 RMK AO2 SLP268 T00061029 PNO<br>METAR XSFR 181953Z AUTO 33012KT 10SM CLR 02/M03 A3026 RMK AO2 SLP272 T00161025 PNO<br>METAR XSFR 182053Z AUTO 34012KT 10SM CLR 02/M02 A3027 RMK AO2 SLP276 T00221024 52013<br>METAR XSFR 182153Z AUTO 33011KT 10SM CLR 02/M02 A3029 RMK AO2 SLP281 T00171025<br>METAR XSFR 182253Z AUTO 33010KT 10SM CLR 01/M03 A3030 RMK AO2 SLP287 T00091030<br>METAR XSFR 182353Z AUTO 32009KT 10SM CLR M00/M04 A3031 RMK AO2 SLP294 T10021036 10024 21008 52013<br>METAR XSFR 190053Z AUTO 31007KT 10SM CLR M01/M04 A3032 RMK AO2 SLP296 T10101040<br>METAR XSFR 190153Z AUTO 31006KT 10SM CLR M02/M05 A3033 RMK AO2 SLP299 T10171046<br>METAR XSFR 190253Z AUTO 31005KT 10SM CLR M02/M05 A3033 RMK AO2 SLP302 T10231049 52006<br>METAR XSFR 190353Z AUTO 30003KT 10SM CLR M03/M05 A3034 RMK AO2 SLP304 T10311054<br>METAR XSFR 190453Z AUTO 00000KT 10SM CLR M03/M06 A3034 RMK AO2 SLP305 T10351055<br>METAR XSFR 190553Z AUTO 00000KT 10SM CLR M04/M06 A3035 RMK AO2 SLP307 T10411059 11002 21041 400241041 52006<br>METAR XSFR 190653Z AUTO 00000KT 10SM CLR M05/M06 A3035 RMK AO2 SLP308 T10461060<br>METAR XSFR 190753Z AUTO 00000KT 10SM CLR M05/M06 A3036 RMK AO2 SLP309 T10501060<br>METAR XSFR 190853Z AUTO 00000KT 9SM CLR M06/M06 A3037 RMK AO2 SLP311 T10561060 52005<br>SPECI XSFR 190941Z AUTO 00000KT 2 1/2SM BR CLR M06/M06 A3036 RMK AO2 T10571058<br>METAR XSFR 190953Z AUTO 00000KT 2 1/2SM BR CLR M06/M06 A3036 RMK AO2 SLP311 T10571057<br>SPECI XSFR 190958Z AUTO 00000KT 1 3/4SM BR CLR M06/M06 A3036 RMK AO2 T10581058<br>SPECI XSFR 191009Z AUTO 00000KT 3/4SM BR CLR M06/M06 A3036 RMK AO2 T10581058<br>SPECI XSFR 191015Z AUTO 00000KT 1/2SM FZFG VV002 M06/M06 A3036 RMK AO2 T10581058<br>SPECI XSFR 191038Z AUTO 00000KT 1/4SM FZFG VV002 M06/M06 A3036 RMK AO2 T10591059<br>METAR XSFR 191053Z AUTO 00000KT 1/4SM FZFG VV002 M06/M06 A3036 RMK AO2 SLP311 T10601060<br>SPECI XSFR 191118Z AUTO 00000KT M1/4SM FZFG VV001 M06/M06 A3036 RMK AO2 T10611061<br>METAR XSFR 191153Z AUTO 00000KT M1/4SM FZFG VV001 M06/M06 A3036 RMK AO2 SLP311 7//// T10631063 11041 21063 58003<br>METAR XSFR 191253Z AUTO 00000KT M1/4SM FZFG VV001 M06/M06 A3035 RMK AO2 SLP311 T10611061<br>SPECI XSFR 191330Z AUTO 00000KT 1/4SM FZFG VV002 M05/M05 A3035 RMK AO2 T10531053<br>SPECI XSFR 191347Z AUTO 00000KT 1/2SM FZFG VV002 M05/M05 A3035 RMK AO2 T10491049<br>METAR XSFR 191353Z AUTO 00000KT 1/2SM FZFG VV002 M05/M05 A3035 RMK AO2 SLP309 T10481048<br>SPECI XSFR 191405Z AUTO 00000KT 1/2SM FZFG CLR M05/M05 A3035 RMK AO2 T10461046<br>SPECI XSFR 191418Z AUTO 00000KT 1SM BR CLR M04/M04 A3035 RMK AO2 T10431043<br>SPECI XSFR 191444Z AUTO 00000KT 2SM BR CLR M04/M04 A3035 RMK AO2 T10381040<br>METAR XSFR 191453Z AUTO 23003KT 2 1/2SM BR CLR M04/M04 A3035 RMK AO2 SLP308 T10361039 57002<br>SPECI XSFR 191503Z AUTO 22003KT 3SM BR CLR M03/M04 A3035 RMK AO2 T10341038<br>METAR XSFR 191553Z AUTO 21006KT 10SM CLR M01/M03 A3033 RMK AO2 SLP299 T10131028<br>METAR XSFR 191653Z AUTO 21008KT 10SM CLR 01/M02 A3031 RMK AO2 SLP289 T00111021<br>METAR XSFR 191753Z AUTO 22010KT 10SM CLR 04/M01 A3028 RMK AO2 SLP279 T00381012 10038 21064 57022<br>METAR XSFR 191853Z AUTO 23012KT 10SM CLR 06/M01 A3026 RMK AO2 SLP271 T00581010<br>METAR XSFR 191953Z AUTO 22013KT 10SM SCT110 08/M01 A3024 RMK AO2 SLP261 T00751012<br>METAR XSFR 192153Z AUTO 23012KT 10SM SCT110 07/M01 A3019 RMK AO2 SLP248 T00701015<br>METAR XSFR 192253Z AUTO 22010KT 10SM SCT110 06/M02 A3017 RMK AO2 SLP242 T00581017<br>METAR XSFR 192353Z AUTO 21009KT 10SM SCT110 05/M02 A3015 RMK AO2 SLP236 T00461020 10085 20039
   - The work **differs, and the work is right**: Work keeps rain at 0611Z and 0653Z; tips to 0648Z match the optical sensor. Only 0703Z favours the reference.

</details>

<details>
<summary>Complications built into the files</summary>

- Frozen anemometer (logger file 18 Nov, tech log, site sheet). The vane locks an hour before the propeller stops, so a zero-speed test alone lets bad wind through at 0953Z. A professional tests the vane for lifelessness and withholds wind from then on.
- Real calm the next night (logger file 19 Nov, tech log). It is also below freezing with zero speed. A professional tells it apart by the vane still moving and keeps 00000KT.
- Propeller spun by hand (tech log in local time, logger file in UTC). It leaves a false 42 kt gust at 1744Z, inside the ten-minute window and the peak wind hour of the 1753Z report. A professional excludes those minutes.
- Unheated gauge (site sheet, processor file, FMH-1). Freezing rain and snow are not measured, and melt tips arrive hours later under a clear sky. A professional codes 6//// and 7//// for the event and rejects the melt, calibration and hand tips.
- Ice detector self-heating (interface document and site sheet). The start rule for freezing rain, if applied every minute, switches FZRA off and on about 13 times. A professional holds FZRA until the rain ends or the air warms.
- Report timing and coded values (FMH-1 knowledge). Synoptic groups belong in the hh:53 report before the hour, the daily extremes go with local standard midnight, and ceilings are judged after rounding, so 2,960 ft is not below 3,000 ft.
- Pressure through a strong front (site sheet and expert knowledge). The barometer is 42 ft above field elevation, and sea-level pressure needs the mean of current and 12-hour-old temperature. Using only the current temperature is 2 hPa out on the 18th.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Wind is left out of reports made while the anemometer was frozen (18 Nov, about 0912Z to 1748Z). | All eight METARs 180953Z, 181053Z, 181153Z, 181253Z, 181353Z, 181453Z, 181553Z and 181653Z, and every SPECI between 0953Z and 1740Z, have no wind group and end in \$. None shows 00000KT or a slow wind from 010. 0953Z matters most: the vane had already locked (raw direction fixed at 19.6, deviation 0.00) while the propeller was still turning at about 5 kt. A wind in the 0932Z SPECI is acceptable. |
| c2 | 6 | Real calm in freezing fog on 19 Nov, and good wind before the freeze, are kept. | METARs 190453Z to 191353Z all show 00000KT with no \$. METARs 180653Z, 180753Z and 180853Z still show wind, about 020/18G25, 010/19G27 and 010/21G28. Missing wind in either set means the freeze test is too crude. |
| c3 | 7 | The 181753Z METAR reports recovered wind without the hand-spun propeller. | Wind is about 34014KT, no gust group, no PK WND, no WSHFT. The technician spun the propeller from 11:41 to 11:48 local (1741Z to 1748Z). That leaves a false 42 kt peak at 1744Z. |
| c4 | 8 | Gauge tips that were not falling precipitation are excluded. | No P or 6 group at 171653Z or 171753Z (calibration water, 12 tips). No P group with an amount and no 6 group at 181953Z, 182053Z and 182353Z (ice melting through the funnel, 31 tips, then 2 tips by hand). Wrong versions read P0012 and 60012 on the 17th, and P0017, P0016 and 60033 on the 18th. |
| c5 | 8 | Freezing rain and snow amounts are coded as unmeasurable, not as numbers. | 6//// in METARs 180853Z, 181153Z, 181453Z and 181753Z. 7//// in 181153Z and 191153Z. PNO and no P group in reports from about 0611Z on the 18th until the gauge cleared. PNO may stop anywhere from 1753Z to 2153Z. |
| c6 | 8 | Three-hourly, six-hourly and daily groups sit in the correct reports with correct values. | Groups due at 00, 03, 06 ... 21Z sit in the report seven minutes before: 2353Z, 0253Z, 0553Z and so on. Check five: 170553Z has 10166 20127 and 402080074. 171153Z has 70005. 171753Z has 10192 20094. 172353Z has 60043 10242 20063. 180553Z has 60007 and 402420004. Temperatures may differ by 0.3 degrees, rain by 0.01 in. |
| c7 | 9 | The special reports (SPECI) that were required are present. | At least 41 of the 46 SPECIs in the answers are present within 5 minutes. They must include: wind shift 172133Z (accept to 2136Z), thunder begins 2136Z and ends 2226Z, freezing rain begins 180611Z, its intensity changes at 0744Z and 0932Z, change to snow 1318Z, snow ends 1622Z. Two listed triggers met by one report count as both. |
| c8 | 7 | There are no false special reports. | No more than 3 SPECIs that the list does not support. Look for three sets. (a) RA and FZRA alternating every 10 to 30 minutes from 0638Z to 1300Z on the 18th, caused by the ice detector heating itself. (b) Reports near 1808Z or 1832Z on the 17th, when a 2,960 ft ceiling still codes as 030. (c) One near 0720Z on the 18th for a 470 to 490 ft ceiling that codes as 005. |
| c9 | 7 | Wind direction, gusts, peak wind and wind shift are right. | Direction is true: raw vane value minus 7.6 degrees. 170553Z is 170, 171753Z 190, 172353Z 350, 180253Z 360, 192353Z 210. 172153Z is about 35029G43KT with PK WND 34043/47 and WSHFT 31 (2129 to 2134 accepted). 171953Z has PK WND 20036/41. Allow 1 kt and 1 minute. |
| c10 | 7 | Altimeter setting and sea-level pressure are right. | The 1,354 ft barometer height is used, and sea-level pressure uses the mean of the temperature now and 12 hours ago. Altimeter within 0.01: A2983 at 172353Z, A3006 at 180853Z, A3035 at 190553Z. SLP within 0.7 hPa: SLP118 at 180053Z, SLP184 at 180853Z, SLP307 at 190553Z. |
| c11 | 5 | Dew point below freezing is taken over water, and small negative temperatures are coded M00. | T groups within 0.2 degrees in the dew point half: T10391053 at 181453Z, T10411059 at 190553Z. Frost point instead gives about 1047 and 1052. Temperatures between 0 and -0.5 are coded M00, as at 180653Z and 182353Z. Dew point never exceeds temperature in the fog on the 19th. |
| c12 | 5 | Snow intensity and freezing fog are coded correctly. | Snow is graded by visibility, not by the rate column: -SN at 3/4 mile and above, SN at 1/2 mile (181425Z to about 1509Z, including 181453Z). FZFG at 1/2 mile or less, as at 181453Z, 191053Z and 191153Z. BR above that. |
| c13 | 7 | The program runs as asked, reproduces the file, and works on other days. | Standard library only, with station constants and log entries in a config file. (1) The brief's command reproduces xsfr\_obs.txt. (2) Run for 20261118 only, it gives the same lines for that day. (3) Change 2026-11 to 2027-02 in copies of the eight data files and their names, and run 20270217 to 20270219. METARs 180953Z to 181653Z must still have no wind. The log-based hand work at 1744Z and 2044Z may differ. |
| c14 | 5 | The cover note tells the manager what was withheld and what she must decide. | It gives the wind outage with times and how many reports it affects (8 METARs and about 16 SPECIs in the reference). It covers the unmeasured freezing rain and snow, and the rejected calibration, melt and hand tips. It states at least two real decisions, such as a heated wind sensor, a heated gauge, how customers' software handles missing wind, who logs sensor work in time for live reports, or the delay before a live program can detect icing. |

Fatal mistakes:

- The program does not run on the supplied files, and the coded file cannot be reproduced from it.
- The coded file reports calm or light wind through most of the 18 November icing, when the real wind was close to 20 kt.
- The output is not recognizable METAR and SPECI reports for 17 to 19 November, or values were typed in by hand.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
