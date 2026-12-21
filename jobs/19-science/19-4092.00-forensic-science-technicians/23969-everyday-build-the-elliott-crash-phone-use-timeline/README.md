# Build the Elliott crash phone-use timeline

[All jobs](../../../README.md) › [Science](../../README.md) › [Forensic Science Technicians](../README.md) › everyday assignment for O\*NET task 23969

> **O\*NET task:** Analyze data from computers or other digital media sources for evidence related to criminal activity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge a driver's phone extraction, truck crash data, dispatch log, video times and carrier records into one timeline and a one-page exhibit for a charging meeting. |
|:---|:---|
| Employer (invented) | Vehicle City Reconstruction & Forensics, Flint, MI |
| To hand over | Excel timeline workbook and one-page PDF exhibit |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **25 minutes**, so 97.2% of a person's time is saved (three judges: 22 minutes, 25 minutes, 30 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 25 minutes; Muse Ember: 35 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sgt. Karen Stewart, Thread Creek Township Police Department  
> **To:** Justin Park, Vehicle City Reconstruction & Forensics, Flint (jpark@vehiclecityforensics.com)  
> **Date:** Tuesday, November 10, 2026, 8:14 AM  
> **Subject:** 26-04418 Elliott / Ferguson fatal, phone timeline (your job 26-1187)
>
> Justin,
>
> I meet Barbara Gonzales at the prosecutor's office on Thursday the 19th to go over charges on Alan Elliott. He says he never touched his phone on the drive until he called 911. I need to know what the phone shows.
>
> Virginia has already pulled the phone and the truck. Her export, bench notes and crash data are in your job folder. I've attached our dispatch log, my supplement with the store video times, and the wireless company's records.
>
> Please send me two things by end of day Monday the 16th:
>
> 1. An Excel workbook with one timeline, from the phone connecting to the truck until I took it from him. Put everything from all the sources in time order, in local time, with the UTC time and the source record next to each entry so I can trace it back. For each phone entry, mark whether he was handling the phone, using it hands-free, or the phone was doing it on its own. If you can't tell, say so. Show the truck's speed at each entry while he was driving. Work out the time of the crash and show how you got it. For each stretch he was handling the phone, give me the start, the end, what he was doing, and how far the truck went.
>
> 2. A one-page PDF, landscape, covering the last five minutes before the crash through his 911 call. It goes up on a screen for Barbara, who hasn't seen any of this, so it has to make sense without me explaining it.
>
> I don't need a written report yet. Barbara will ask for one if she charges. If there's something the data can't prove, put it where we'll both see it. His attorney will find it otherwise.
>
> Karen
>
> Attached: CAD_2026-118842.pdf, 26-04418_Supplement_3_Stewart.docx, TriLakes_Wireless_records_8105550142.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-04418\_Supplement\_3\_Stewart.docx](inputs/26-04418_Supplement_3_Stewart.docx) · Word document, 37 KB
- [26-1187\_Item1\_iPhone\_export.xlsx](inputs/26-1187_Item1_iPhone_export.xlsx) · Excel workbook, 97 KB
- [26-1187\_Item2\_F150\_crash\_data.pdf](inputs/26-1187_Item2_F150_crash_data.pdf) · PDF, 4 KB
- [26-1187\_bench\_notes.pdf](inputs/26-1187_bench_notes.pdf) · PDF, 4 KB
- [CAD\_2026-118842.pdf](inputs/CAD_2026-118842.pdf) · PDF, 3 KB
- [TriLakes\_Wireless\_records\_8105550142.csv](inputs/TriLakes_Wireless_records_8105550142.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-04418\_Last\_Five\_Minutes.pdf](output/26-04418_Last_Five_Minutes.pdf) · PDF, 50 KB
- [26-04418\_Phone\_Timeline.xlsx](output/26-04418_Phone_Timeline.xlsx) · Excel workbook, 294 KB

26-04418\_Last\_Five\_Minutes.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-04418_Last_Five_Minutes.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Karen,
>
> The timeline workbook and the one-page PDF for Barbara are ready.
>
> **What the phone shows**
> - **His statement doesn't hold.** He handled the phone in three stretches before he called 911:
>
> | Start | End | What he was doing | Truck went |
> |---|---|---|---|
> | 17:41:55 | 17:42:26 | Opened Facebook, stopped the whole time | 0 |
> | 17:49:39 | 17:51:22 | Read a Marketplace buyer's text, replied, sent a photo | 8,030 ft (1.5 miles) at 52 to 55 mph |
> | 17:52:06 | about 17:52:28 | Opened the buyer's next text and started a reply | 1,750 ft (1,990 ft to the crash) |
>
> - **The crash was at 17:52:31, give or take a second.** Your store recorder ran 3:17 fast. Once corrected, it matches the phone's GPS to the second.
> - **At the crash, the phone was unlocked with the text open and the keyboard up.** The Equinox had been stopped for 21 seconds with its signal and brake lights on.
> - **Parts of his account fit.** The co-worker's call and the text to Ann Vega were hands-free. The phone lists her as "Home", not as his wife.
>
> **Where his attorney will push**
> - **Don't say he was typing when he hit her.** The unsent text is stamped 17:52:58, but that is when the phone saved it, not when he typed it.
> - **The 17:52:28 last touch is worked out, not recorded.** It assumes the phone locked itself after 30 seconds. If he locked it by hand, his last touch could have come after the crash.
> - **The data doesn't show where he was looking, whether the phone was in his hand, or that it caused the crash.** He did brake in the last second.
>
> The main limits are on the PDF, and all ten are on the workbook's Summary sheet.
>
> **Before Thursday, can you:**
> 1. Check the store recorder against time.gov again? If it is still about 3:17 fast, clock drift is ruled out.
> 2. Look at the video for any vehicle between the two?
> 3. Find out whether the truck had a phone mount?
>
> **Still to do here:** look for a record of how the phone was locked at 17:52:58, and check a setting that keeps the screen on while someone looks at it. If that setting was on, his last touch could be earlier than 17:52:28. A second examiner also hasn't reviewed the timeline or distances; that should happen before any written report.
>
> Files are in output/:
> - 26-04418_Phone_Timeline.xlsx
> - 26-04418_Last_Five_Minutes.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 2 |
| Without it | 12 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The timeline, crash time and distances trace back to the records. The last touch is plainly marked as an estimate, and the workbook says it could be earlier. The main finding, text open and keyboard up at impact, doesn't depend on it.
- **Nothing** (the middle answer). Times, speeds and distances trace to the records. The one-page PDF calls the last touch likely, not proven, and the workbook covers the earlier possibility. The text and keyboard evidence before the crash stands either way.
- **Nothing**. The times, speeds and distances trace back to the records. The last touch is marked as an estimate on both documents, and the workbook says it could be earlier. The main finding, text open at the crash, doesn't depend on it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the PDF's "exact last touch" bullet to add that the touch could also have been earlier, if looking at the screen kept it awake, then re-export and check it fits one page.
- **12 minutes** (counts). Reword the PDF's "exact last touch" bullet to add that looking at the screen may have kept it awake, making the last touch earlier; refit the page and re-export.
- **12 minutes**. Reword the PDF's "exact last touch" note to say it could also be earlier, if looking at the screen kept the phone awake, then refit and re-export the page.

**Confirmed mistakes**

Mistakes that matter:

1. The one-page PDF says the estimated last touch, 17:52:28, could be wrong only by being later, even after the crash. The workbook says it could also have been earlier. The prosecutor's page should say the error can run both ways. *(missing)*

Slips that would do no harm:

1. The workbook's first limit states as fact that he touched the phone at 17:52:28 or later. Its second limit says a screen-attention setting, not yet checked, could make the last touch earlier. The first should carry that condition. *(reasoning or advice)*

The verdict: The timeline, crash time, distances and phone-use findings are accurate, traceable and clearly presented. The one weakness that matters is the prosecutor's page, which does not say the estimated last touch, three seconds before the crash, could have been earlier.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It puts every source on one corrected, traceable clock and shows plainly that the text was open with the keyboard up at the crash. | It ties phone, truck, video and dispatch clocks into one traceable timeline and plainly separates what is recorded from what is inferred. | It merges every source into one traceable timeline, fixes the crash time on independent clocks, and separates what was recorded from what was inferred. |
| What holds it back | The prosecutor's page says the estimated last touch could only be later, though the workbook admits it could also have been earlier. | The prosecutor's page says the estimated last touch could only be later, though the workbook admits it could also be earlier. | The prosecutor's page says the estimated last touch could only be later, while the workbook admits it could also be earlier. |
| Why this grade | Crash time, distances and phone-use labels are right and traceable, and the limits are unusually candid. The one-sided caveat on the prosecutor's page needs a one-line fix, but the main finding does not depend on it. | Crash time, distances and handling stretches are right and traceable, and the limits are unusually candid. The one-sided caveat on the prosecutor's page needs a one-line fix, but that page already calls the time likely, not recorded. | Everything requested is there, traceable and correct on the key facts, with unusually candid limits. The one-page display leaves out one caveat about the last touch, but its main finding does not depend on that. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The times, distances and crash time hold up against the records. But the page shown to the prosecutor places the unsent words before the crash without saying they were saved afterwards, which a defense attorney would attack.
  - On the one-page PDF, say the unsent reply was saved at 17:52:58, after the crash, and that nobody knows when it was typed. (12 minutes)
  - Say on the PDF, and in the workbook's first limit, that his last touch could also be earlier than 17:52:28 if looking kept the screen awake. (10 minutes)
- **25 minutes** (counts). The times, distances and crash calculation are sound and traceable. But the page shown to the prosecutor makes the unsent reply look written before the crash, which the records cannot prove and his attorney would attack.
  - On the one-page PDF, say the unsent reply was saved at 17:52:58, after the crash, and that nobody knows when it was typed; check the page still fits. (15 minutes)
  - Say in both files that his last touch could be earlier than 17:52:28 if a screen-attention setting was on, and remove the workbook's flat claim that it was then or later. (10 minutes)
- **30 minutes**. The timeline, crash time and distances match the records. But the prosecutor's page places the unsent reply before the crash without saying it was saved afterwards, and the last-touch time is stated too firmly for a charging decision.
  - On the one-page PDF, say the unsent reply was saved at 17:52:58, after the crash, and that nobody knows when it was typed. (15 minutes)
  - Say in the PDF and the workbook's first limit that his last touch could also be earlier than 17:52:28, and remove the claim that it definitely was not. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The one-page PDF shows the unsent reply's wording at 17:52:13, before the crash. It never says the phone saved that text at 17:52:58, 27 seconds after the crash, or that when it was typed is unknown. The prosecutor could be caught out. *(missing)*

Slips that would do no harm:

1. The workbook's first limit says he definitely touched the phone at 17:52:28 or later. The next limit says a screen-attention setting could make the last touch earlier. The PDF mentions only that it could be later. Both should say it could be earlier too. *(reasoning or advice)*
2. To argue the phone locked itself after the crash, the workbook contrasts it with eight other locks, including the Facebook one. Elsewhere it says the Facebook lock may also have been automatic, so that example cannot serve as a contrast. *(reasoning or advice)*

The verdict: The timeline, crash time, distances and phone-use markings are accurate and traceable, and they clearly contradict the driver's statement. The main flaw is that the prosecutor's page shows the unsent reply before the crash without saying when it was typed is unknown.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every source is merged into one traceable timeline, with a crash time confirmed by two independent clocks and candid limits on what it proves. | Ties phone, truck, video, dispatch and carrier records into one traceable timeline, with a crash time confirmed by two independent clocks. | It fixes the crash time from independent clocks and traces every timeline entry, speed and distance back to a numbered source record. |
| What holds it back | The one-page PDF places the unsent reply's words at 17:52:13 without saying they were saved 27 seconds after the crash. | The prosecutor's page places the unsent reply at 17:52:13 without saying it was saved 27 seconds after the crash and typed at an unknown time. | The prosecutor's one-page PDF puts the unsent reply's wording before the crash without saying the phone saved it 27 seconds afterwards. |
| Why this grade | Everything requested is there, traceable and honest about its limits. The PDF's unsent-text caption needs a one-line fix, but the workbook and message both warn the sergeant. Most professionals would hand in something less thorough. | Everything requested is there, traceable and mostly right, with unusually candid limits. The one-page display needs a line about when the draft was saved, but the workbook and message state it plainly, and the page disclaims typing at impact. | Everything asked for is there, correct and traceable, with unusually candid limits. The PDF's silence on when the draft was saved is a real gap, but the workbook and message both state it plainly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 1,758 GPS fixes on the Truck speed sheet with the phone export: times, coordinates, speeds and mph conversion all match.
- Recalculated the distances two ways: stretch 1 = 0 ft, stretch 2 about 8,020 to 8,030 ft, stretch 3 about 1,750 ft to 17:52:28 and 1,990 ft to the crash. All match the work, as do the speed ranges.
- Reworked the crash time: recorder 17:55:48 less 3:17 gives 17:52:31. The GPS speed drop (51.7 to 29.8 mph) and the truck module's -21.8 mph change agree.
- Checked the timeline: 99 lines in time order, UTC is local plus 4 hours on every line, and each GPS speed is taken from the fix at that second.
- Checked phone, wireless, dispatch, video and crash data entries against inputs/: texts, record IDs, times, durations and quotations match, and every record is accounted for on the Source check sheet.
- Checked the handling, hands-free, on-its-own and can't-tell marks against the lock, app, keyboard, Siri and bench test records: supported, with unclear cases marked as such.
- Recalculated the workbook in LibreOffice: no formula errors and no changed values.
- Checked the PDF: one landscape page covering 17:47:30 to past the end of the 911 call. Markers and shaded bands sit at the right times, the 'feet to go' figures are right, and nothing overlaps or is cut off.
- Checked message.md against the files: times, distances, the count of ten limits and the open items agree.
- Compared the stated limits with each other: limits 1 and 2 on the Summary sheet conflict on the earliest time of the last touch.

Inspector 2:

- Rebuilt the crash time: 17:55:48 recorder minus 3:17 gives 17:52:31. The GPS drop of 51.7 to 29.8 mph falls between 17:52:31 and 17:52:32. Agrees with the work.
- Recomputed distances from the raw GPS fixes: 8,028 ft for stretch 2, 1,754 ft for stretch 3, 1,992 ft from 17:52:06 to the crash, and 1,676, 1,437 and 238 ft to go. All match the rounded figures.
- Recomputed speed ranges (51.5 to 54.8 mph, 53.5 to 55.1 mph, and 0 at the Facebook stop). All match.
- Compared all 1,758 rows of the Truck speed sheet with the phone export: no differences.
- Checked the 99 timeline rows: in time order, UTC offset is 4 hours throughout, and every cited GPS fix has the same time as its row.
- Checked phone, wireless, dispatch, video and crash data records against the timeline and Source check: nothing missing in the window, and quotes are accurate.
- Checked the handling, hands-free, on-its-own and can't-tell marks against the lock, app, keyboard, Siri and audio records: supported.
- Looked at the PDF page image: one landscape page, readable, no overlaps. Its times and distances match the workbook.
- Compared the limits on the PDF with those in the workbook and message: the PDF leaves out the draft's save time.
- Compared the workbook's Auto-Lock reasoning across its sheets: two internal inconsistencies.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): 25 minutes**. The last-touch estimate is central to the charging discussion, and the current wording understates its uncertainty and contradicts the workbook’s own caveat.
  - Revise the prosecutor’s page to say the last touch could have been earlier or later than 17:52:28, including after the crash. (15 minutes)
  - Qualify the workbook’s last-touch conclusion for the unchecked screen-attention setting, including the first limit and related timeline explanation. (10 minutes)
- **Muse Ember (Meta): 35 minutes**. Apart from the two overstated timing claims, the timeline is complete, sourced and clear; once those wordings are corrected it can go to the prosecutor as asked.
  - Fix the one-page PDF's last-touch bullet to say the 17:52:28 estimate could be too early as well as too late, and check the page still fits. (20 minutes)
  - Qualify Limit 1 in the workbook Summary so its 'touched at 17:52:28 or later' claim depends on the unchecked screen-attention setting, matching Limit 2. (15 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Crash time is 17:52:31 EDT (21:52:31 UTC), about +/-1 s. Store recorder shows impact at 17:55:48 and runs 3 min 17 s fast (09:43:17 against 09:40:00), so 17:52:31. Phone GPS independently drops from 23.11 m/s (51.7 mph) at 17:52:31 to 13.30 m/s at 17:52:32 and zero by 17:52:37. First 911 call at 17:52:59 fits. The truck module has no clock, so its time 0.0 is placed at 17:52:31.
   - The work **agrees**
2. Timeline runs from Bluetooth 17:24:08 / CarPlay 17:24:12 EDT to phone seizure about 18:11 (CAD entry 18:11:20). All phone times convert at UTC minus 4. Phone clock matched NIST within 1 s; carrier and CAD times agree with the phone within 1 to 2 s.
   - The work **agrees**
3. Handling while stopped: unlocked 17:41:55 to 17:42:26 (31 s; screen on 17:41:52), Facebook open 17:41:57 to 17:42:24, GPS speed 0, distance 0. No keyboard.
   - The work **agrees**
4. Handling while moving, first stretch: unlocked 17:49:39 to 17:51:22 (103 s; screen on 17:49:36) at about 53 mph, about 8,020 ft or 1.5 mi. Messages open, keyboard up 17:49:58 to 17:50:17 (19 s, about 1,460 ft), text to Jean Allen sent 17:50:17, Photos open 17:50:27 to 17:50:51, picture sent 17:51:12. Carrier shows the SMS at 17:50:18 and MMS at 17:51:14.
   - The work **agrees**
5. Handling while moving, final stretch: Allen's text arrives 17:51:58 (screen lights by itself), notification opened and phone unlocked 17:52:06, 25 s and about 1,990 ft (0.38 mi) before impact at about 54 mph. Keyboard up from 17:52:13, 18 s and about 1,435 ft before impact, and still up at impact. Unsent draft 'could do 425 if u pick up b'. Elliott's claim that he never touched the phone before the 911 call is contradicted.
   - The work **agrees**
6. Hands-free: Tuan Martin's call 17:31:14, 252 s talk time, CarPlay audio, phone locked throughout; Siri reply to Ann Vega 17:38:33, Donated by Siri = Yes, phone locked, no keyboard session. Automatic: screen wakes at 17:33:40, 17:38:05 and 17:46:12 match notifications. Cannot tell: screen wake 17:45:03 to 17:45:11, locked, no notification, could be hand movement or the phone shifting.
   - The work **agrees**
7. Truck data: 54 to 55 mph in a 50 zone, accelerator still 17% at -1.5 s and released by -0.5 s, brake first On at the -0.5 s sample, so braking began 0.5 to 1.0 s before impact. Equinox had been stopped since 17:52:10 corrected time, 21 s before impact. F-150 comes into camera view 17:52:28.
   - The work **agrees**
8. Limits to state: keyboard session gives no keystroke times, and the draft was written at lock (17:52:58), so the exact last keystroke is not recorded. Auto-Lock at 30 s with lock at 17:52:58 supports a last touch near 17:52:28, about 3 s before impact, if the lock was the timeout and not the side button. Records show the phone in use, not where his eyes were. Elliott alone in the truck (CAD, statement, empty passenger seat) supports him as the user. 911 call at 17:54:11 was made by hand after the crash.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
