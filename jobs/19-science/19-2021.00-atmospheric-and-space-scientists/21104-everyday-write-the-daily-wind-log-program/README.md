# Write the daily wind log program

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 21104

> **O\*NET task:** Develop computer programs to collect meteorological data or to present meteorological information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python program that checks construction-site weather station data and produces daily one-page wind logs, then run it for one week. |
|:---|:---|
| Employer (invented) | Potrero Site Weather, Inc., San Francisco, CA |
| To hand over | Python program, one-page README, three PDF wind logs and two CSV files |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Fisher, Director of Operations <mfisher@potrerositewx.com>  
> **To:** Kyle Castillo, Staff Meteorologist <kcastillo@potrerositewx.com>  
> **Cc:** Jeanette Shaw, Client Services; Samuel Lopez, Meteorological Technician  
> **Date:** Tuesday, October 13, 2026, 8:42 AM  
> **Subject:** Program for the daily wind logs
>
> Dear Kyle,
>
> Please write the Python program that will produce our daily wind logs. Samuel now prepares them by hand in Excel, which takes him most of each morning. With a fourth site starting in November, this can no longer continue.
>
> The program should read the logger files for our active stations, check the data, and produce the one-page log for each site and day, together with the two data files. The requirements are set out in procedure PSW-PR-014, attached. The station register, with the service log on its second sheet, is also attached, as are the logger files as collected on Monday morning and our logo.
>
> I have included Samuel's log for PSW-07 for October 5. He and I checked it by hand, and your program should arrive at the same figures. You need not copy the appearance of his sheet, provided the content and order are kept.
>
> Jeanette will run the program every morning at 06:00 and will send the logs to the client superintendents. She does not write code, so please make any messages plain.
>
> By the end of Friday, October 16, please send me:
>
> 1. The program, as Python source.
> 2. A one-page README for Jeanette (.md or .txt) covering how to run it, how to schedule it, and how to add a station.
> 3. The output of a run for Monday, October 5 through Sunday, October 11: one PDF per site, the hourly CSV and the exceptions CSV.
>
> We will send the logs for that week to the clients as soon as I have reviewed them, so please treat them as final copies.
>
> Sincerely,
>
> Marilyn Fisher  
> Director of Operations  
> Potrero Site Weather, Inc.  
> San Francisco, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PSW-07\_wind\_log\_2026-10-05.xlsx](inputs/PSW-07_wind_log_2026-10-05.xlsx) · Excel workbook, 32 KB
- [PSW-PR-014\_Daily\_Wind\_Log.docx](inputs/PSW-PR-014_Daily_Wind_Log.docx) · Word document, 58 KB
- [PSW07\_TenMin.dat](inputs/PSW07_TenMin.dat) · DAT file, 116 KB
- [PSW12\_TenMin.dat](inputs/PSW12_TenMin.dat) · DAT file, 120 KB
- [PSW15\_TenMin.dat](inputs/PSW15_TenMin.dat) · DAT file, 117 KB
- [PSW\_logo.png](inputs/PSW_logo.png) · picture, 19 KB
- [station\_register.xlsx](inputs/station_register.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [logs/exceptions\_2026-10-05\_2026-10-11.csv](output/logs/exceptions_2026-10-05_2026-10-11.csv) · CSV table, 7 KB
- [logs/hourly\_2026-10-05\_2026-10-11.csv](output/logs/hourly_2026-10-05_2026-10-11.csv) · CSV table, 38 KB
- [logs/PSW-07\_2026-10-05\_2026-10-11.pdf](output/logs/PSW-07_2026-10-05_2026-10-11.pdf) · PDF, 265 KB
- [logs/PSW-12\_2026-10-05\_2026-10-11.pdf](output/logs/PSW-12_2026-10-05_2026-10-11.pdf) · PDF, 259 KB
- [logs/PSW-15\_2026-10-05\_2026-10-11.pdf](output/logs/PSW-15_2026-10-05_2026-10-11.pdf) · PDF, 258 KB
- [README.md](output/README.md) · text, 3 KB
- [wind\_log.py](output/wind_log.py) · Python code, 43 KB

logs/PSW-07\_2026-10-05\_2026-10-11.pdf (the first 1 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="logs/PSW-07_2026-10-05_2026-10-11.pdf, page 1" width="300"></a>

logs/PSW-12\_2026-10-05\_2026-10-11.pdf (the first 1 of 7 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="logs/PSW-12_2026-10-05_2026-10-11.pdf, page 1" width="300"></a>

logs/PSW-15\_2026-10-05\_2026-10-11.pdf (the first 1 of 7 pages):

<a href="preview/3.webp"><img src="preview/3.webp" alt="logs/PSW-15_2026-10-05_2026-10-11.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Marilyn,
>
> The program, Jeanette's README and the logs for October 5 through 11 are finished. For PSW-07 on October 5, the program matches Samuel's log on every figure: the day summary, the hourly table and all 144 ten-minute rows. I also recalculated the hourly tables and day summaries for all three sites a second way, and they agree.
>
> I could not test it on Windows. I ran it on Linux under Python 3.13 and only checked that the code compiles under 3.12. Please have Jeanette do one run on the office PC before scheduling it.
>
> **Please look at these pages before the logs go out**
>
> | Site and day | What the page shows |
> |---|---|
> | PSW-15, Oct 7 and Oct 10 | One false gust was rejected each day: 96.4 m/s at 14:38 on Oct 7, and 41.16 m/s at 11:11 on Oct 10. There was another on Oct 4, so the sensor or its wiring should be checked. |
> | PSW-15, Oct 6 | The vane was stuck from 19:00 to 21:50, so direction prints M for three hours. Remarks still says "None" (see question 1). |
> | PSW-12, Oct 8 | There was no temperature or humidity from 16:20 to 17:40, and Remarks also says "None". No service entry explains the gap. |
> | PSW-07, Oct 7 and Oct 8 | The gaps are the power failure and the anemometer check. The drive-motor readings, up to 59 mph, are excluded. |
> | PSW-12, Oct 5 | The single stop period was logged at 34.96 mph. It counts because the procedure rounds to 35.0 first. |
>
> **How the program behaves**
> - If a station's file is missing or unreadable, no page is made for that station and Jeanette is told why. A readable file with no data for the day still gets a page.
> - Each run saves its messages in `last_run.txt`, because a scheduled run may leave nothing on the screen. The README tells Jeanette to read it before sending.
> - The program keeps the two 01:00 to 02:00 hours on November 1 separate, marked PDT and PST. I tested this, and adding a station through the register alone.
>
> **Questions for you**
> 1. Should Remarks also explain missing direction, temperature, humidity or rain? I followed the procedure, which asks only for missing gusts and the client remark.
> 2. Should the stuck-speed check ignore zero wind? As written, an hour of true calm logged as 0 would be rejected and print M instead of Calm. It did not happen this week.
>
> Everything is in `output/`:
> - `wind_log.py`
> - `README.md`
> - `logs/PSW-07_2026-10-05_2026-10-11.pdf`
> - `logs/PSW-12_2026-10-05_2026-10-11.pdf`
> - `logs/PSW-15_2026-10-05_2026-10-11.pdf`
> - `logs/hourly_2026-10-05_2026-10-11.csv`
> - `logs/exceptions_2026-10-05_2026-10-11.csv`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 40 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The week's logs follow the procedure and match the hand-checked day. The program reruns cleanly. A failed sensor raises no warning, but the page shows the gaps honestly and the run message shows the percentage of good readings.
- **Nothing** (the middle answer). The week's figures match the raw readings and the hand-checked sample. The program runs and follows the procedure. A failed sensor gets no warning, but the page itself plainly shows the missing readings, and the procedure still wants it sent.
- **20 minutes**. The week's logs are right and can go to clients. But the daily program tells a non-technical operator all is well even when a wind sensor was dead nearly all day, so failures would go unnoticed.
  - Make the program list a station for checking when most of a day's wind readings are missing or bad, instead of saying nothing needs attention, then test it. (20 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Make the program check each station's day for missing or failed wind readings, list any serious gap under "check before sending", test with deliberately broken files, and update the README.
- **40 minutes** (counts). Make the program check each station's wind readings day by day, flag failed sensors or long gaps under "check before sending", test with broken files, and update the README.
- **45 minutes**. Make the program check each station's day for missing or failed readings, list poor ones under "check before sending", test with a dead sensor and a missing day, and update the README.

**Confirmed mistakes**

Mistakes that matter:

1. If a wind sensor fails or a day's readings are missing, but the file has later records, the program still reports the station "OK" and "Nothing needs attention", and the README says to send. It should list that station for checking first. *(does not work)*

The verdict: The week's logs and data files are accurate, match the hand-checked sheet and are ready to send. The program's weak point is daily use: it tells the operator all is well even when a station recorded almost no wind data.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It reproduces the hand-checked October 5 log exactly and handles clock offset, service exclusions, repeated blocks and stuck sensors correctly across all three sites. | The week's logs follow the procedure closely, match the hand-checked October 5 figures, and look clean enough to send to clients now. | The week's figures are right: the October 5 page matches Samuel's hand-checked log, and faulty readings are caught and coded as the procedure requires. |
| What holds it back | A failed wind sensor or missing day is still reported "OK, nothing needs attention" if later records exist, so Jeanette could send a blank log. | A day with most wind readings missing is still reported as "OK" and "Nothing needs attention", so Jeanette could send a nearly empty log. | A station with a dead wind sensor or a missing day still shows "OK. Nothing needs attention", so Jeanette would send a nearly blank log. |
| Why this grade | The week's logs are correct, clean and ready for clients, and the program follows the procedure closely with plain messages. The missing warning for a dead sensor needs fixing, but the page itself still shows the gap. | The program runs, reproduces the checked figures, and handles clock shifts, bad readings and repeats correctly. The missed warning matters, but the page itself shows low data recovery and the gap times. Most professionals would leave more errors. | The logs for the week are correct, clean and ready to send, and the program runs as asked. The false all-clear on failed sensors needs a small fix before daily use, though the page itself shows the gaps honestly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked every hourly figure and day summary from the raw logger files and they hold. The program reran cleanly, accepted a new station, survived a missing file, and the pages are clear enough to send.
- **Nothing** (counts). The program runs, reproduces the delivered files, and matches the hand-checked log. Bad readings, clock differences and units are handled as the procedure asks. The pages are clean, the instructions plain, and open points honestly flagged.
- **Nothing**. I re-ran the program and it reproduced both data files. A separate recalculation agreed, and the October 5 figures match Samuel's checked log. Bad readings are handled as the procedure says, and the pages and instructions are clear.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program follows the written procedure, and its gusts, times, counts and hourly figures match an independent recalculation from the raw station files. The pages are clear, station and clock-change handling work, and nothing wrong was found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It matches the hand-checked log exactly and correctly handles clock offset, mixed units, vane correction, false gusts and repeated records. | It applies every data check and clock rule correctly, matches the hand-checked log, and produces clean one-page logs ready for clients. | It applies every check and clock rule in the procedure correctly, and produces clean one-page logs that are ready for clients. |
| What holds it back | The run tells Jeanette "Nothing needs attention" despite a stuck vane, false gusts and low battery, and it was never tested on Windows. | The run tells Jeanette nothing needs attention even when a stuck vane or missing temperatures leave unexplained gaps, and it was not tested on Windows. | The run message says "Nothing needs attention" even when a vane stuck or false gusts were rejected, so Jeanette would not be alerted. |
| Why this grade | The program reran cleanly and reproduced the data files it delivered. The figures match the checked sample, the pages are ready for clients, and the message flags which days to review. Most professionals would miss at least one trap. | The program runs, reproduces its delivered data files and handles faulty readings, clock changes and missing files properly. The pages are clear, and the message flags what to review. Few professionals would be this thorough in four days. | The program ran cleanly and reproduced the delivered data files exactly. The logs follow the written procedure, the instructions suit a non-programmer, and the cover note honestly flags odd readings and the missing Windows test. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I wrote a separate version of PSW-PR-014 and compared it with the hourly CSV: all 504 rows were identical in every column.
- I compared the exceptions CSV with my own checks: all 103 rows matched (SERVICE, RANGE, RATIO, STUCK, NAN, MISSING, REPEAT, LOWBATT).
- I recalculated the day summaries for all 21 site-days (peak gust, time and direction, top mean, caution and stop counts, first and last stop, temperatures, rain, recovery). All agreed with the PDFs.
- I compared PSW-07 for Oct 5 with Samuel's log: the hourly table, the summary and all 144 ten-minute rows had no differences.
- I compared the PDF hourly tables with the CSV, including M, Calm, asterisks and compass letters: 504 of 504 rows were consistent.
- I viewed every PDF day layout: one Letter page per day, 7 pages per site. Charts break at gaps, both limits are labelled and remarks are correct. I found no overlaps or unreadable parts.
- I re-ran the submitted program on the inputs: both CSVs came out byte-identical.
- I ran it with one data file missing and one corrupt: the other stations were still processed, and the messages were plain and correct.
- I added PSW-18 through the register only and ran Oct 31 to Nov 2 on made-up data: Nov 1 showed 25 hours with separate PDT and PST rows, and the service exclusion was right before and after the clock change.
- I ran it with no dates and on days with no data: it chose yesterday, made pages filled with M, and warned that the data file had stopped.
- I checked the facts in the message against the logger files (96.4 m/s at 14:38, 41.16 m/s at 11:11, the Oct 4 spike, the vane stuck 19:00 to 21:50, 34.96 mph, 59 mph drive motor, the temperature and humidity gap): all were true.
- I checked the README against the program's behaviour (commands, messages, station set-up, sensor words): it was accurate.

Inspector 2:

- Wrote a separate pandas calculation from PSW-PR-014 and compared it with the hourly CSV. Of 504 rows, 503 matched on every field. The other is the all-missing 05:00 hour for PSW-07 on Oct 7, which is correctly blank with 0 good gusts.
- Rebuilt the exceptions list independently (SERVICE, RANGE, RATIO, STUCK, NAN, MISSING, REPEAT, LOWBATT). All 103 rows matched on site, time, field and code.
- Recalculated all 21 day summaries: peak gust, time and direction, highest mean, caution and stop counts, first and last stop, temperatures, rain and recovery. All agree with the PDF pages.
- Compared PSW-07 for Oct 5 with Samuel's log. All 144 ten-minute rows and all 24 hourly rows are identical, and the day summary agrees.
- Re-ran the program for Oct 5 to 11. Both CSVs came out byte-identical and the PDF text was the same as the submitted files.
- Looked at all 21 pages. Each is US Letter, one page per day, with logo, summary, charts that break at gaps, hourly table, remarks and footer. Nothing overlaps or is unreadable.
- Added PSW-18 through the register only and ran Nov 1. The page shows 25 hours, with the two 02:00 rows marked PDT and PST, and the In service date is respected. The time functions give 23 hours for Mar 14, 2027.
- Tried a missing file, an empty file, a file that stops early, a cut-off last line and a day with no data. The other stations still ran, the messages were plain, and the no-data day still got a page.
- Ran with no dates. It chose yesterday in Pacific time.
- Checked the message's claims against the logger files: the false gusts on Oct 4, 7 and 10, the stuck vane on Oct 6, the PSW-12 temperature and humidity gap, the 59 mph drive-motor readings and the PSW-12 stop gust that rounds to 35.0. All are true.
- Read the README against the program's behaviour: commands, messages, scheduling and adding a station. They are consistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Daily peak gust (mph, local time, direction), from good 10-minute gusts in each local day, PST clocks moved to PDT, +13 deg on PSW-12. PSW-07: Oct 5 37.1 at 17:12 278 W, Oct 6 40.7 at 17:27 267 W, Oct 7 25.7 at 15:57 270 W, Oct 8 34.3 at 23:58 168 SSE, Oct 9 49.4 at 05:50 224 SW, Oct 10 28.9 at 09:20 17 NNE, Oct 11 28.5 at 02:57 31 NNE; PSW-12: Oct 5 35.0 at 16:20 274 W, Oct 6 36.3 at 17:21 278 W, Oct 7 23.1 at 15:24 269 W, Oct 8 27.8 at 21:16 172 S, Oct 9 39.8 at 04:38 183 S, Oct 10 26.0 at 06:10 9 N, Oct 11 22.8 at 05:18 34 NE; PSW-15: Oct 5 31.4 at 17:14 266 W, Oct 6 35.6 at 16:07 259 W, Oct 7 23.6 at 15:28 260 W, Oct 8 25.7 at 21:45 151 SSE, Oct 9 38.5 at 04:42 171 S, Oct 10 22.4 at 05:56 358 N, Oct 11 20.6 at 04:56 11 N.
   - The work **agrees**
2. Ten-minute periods at or above caution / stop, limits from the register (25/35, 25/35, 20/30 mph). PSW-07: Oct 5 32/3, Oct 6 53/14, Oct 7 4/0, Oct 8 15/0, Oct 9 127/29, Oct 10 14/0, Oct 11 1/0; PSW-12: Oct 5 20/1, Oct 6 42/3, Oct 7 0/0, Oct 8 6/0, Oct 9 103/8, Oct 10 2/0, Oct 11 0/0; PSW-15: Oct 5 29/1, Oct 6 49/8, Oct 7 5/0, Oct 8 18/0, Oct 9 123/18, Oct 10 15/0, Oct 11 2/0.
   - The work **agrees**
3. Highest 10-minute mean (mph, period ending). PSW-07: Oct 5 25.7 at 17:00, Oct 6 28.0 at 17:30, Oct 7 16.1 at 16:00, Oct 8 21.7 at 24:00, Oct 9 32.5 at 06:00, Oct 10 18.1 at 08:40, Oct 11 16.3 at 03:40; PSW-12: Oct 5 20.9 at 17:20, Oct 6 23.5 at 18:00, Oct 7 14.4 at 15:30, Oct 8 17.9 at 23:50, Oct 9 25.0 at 04:40, Oct 10 15.3 at 05:10, Oct 11 14.3 at 02:00; PSW-15: Oct 5 17.0 at 17:10, Oct 6 20.8 at 16:20, Oct 7 12.6 at 16:10, Oct 8 14.5 at 24:00, Oct 9 20.3 at 05:10, Oct 10 12.5 at 06:00, Oct 11 11.5 at 01:50.
   - The work **differs, and the work is right**: Only PSW-12 Oct 11 differs: logged mean is 14.35 mph, which rounds to the printed 14.4, not 14.3.
4. Rain: none except Oct 9, when totals are PSW-07 0.48 in, PSW-12 0.55 in, PSW-15 0.51 in. The 0.69 in logged at PSW-12 on Oct 6 is a gauge calibration (service log 13:32 to 13:58) and is excluded, so that day totals 0.00 and the hour ending 14:00 prints M for rain.
   - The work **agrees**
5. Data recovery is 100% except PSW-07 Oct 7 91.0% (131 of 144, 13 records missing, periods ending 03:20 to 05:20), PSW-07 Oct 8 96.5% (139, service visit), PSW-15 Oct 7 and Oct 10 99.3% (143 each).
   - The work **agrees**
6. False gusts removed: PSW-07 Oct 8 59.2 mph during the 09:24 to 10:06 service (true day peak 34.3), PSW-15 Oct 7 period ending 14:40, 96.4 m/s (RANGE), PSW-15 Oct 10 period ending 11:20, 41.16 m/s (RATIO).
   - The work **agrees**
7. Exceptions rows for Oct 5-11: PSW-07 SERVICE 30 (5 periods, 6 values each), MISSING 13, LOWBATT 4; PSW-12 SERVICE 3 (rain), NAN 16 (temperature and humidity, 8 periods on Oct 8), REPEAT 18; PSW-15 STUCK 17 (direction, periods ending 19:10 to 21:50 on Oct 6), RANGE 1, RATIO 1.
   - The work **agrees**
8. Hourly M values: PSW-07 hours ending 04:00, 05:00, 06:00 on Oct 7 and 10:00 on Oct 8 (gust starred 11.6, M, starred 12.7, starred 12.2); PSW-12 temperature and humidity for hours ending 17:00 and 18:00 on Oct 8; PSW-15 direction for hours ending 20:00, 21:00, 22:00 on Oct 6. All three sites are Calm for hours ending 03:00, 04:00, 05:00 on Oct 8. Hourly CSV has 504 rows; each PDF has 7 pages; PSW-07 Oct 5 matches the supplied hand log.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
