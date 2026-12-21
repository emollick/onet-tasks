# Reconstruct two airspace events from tower records

[All jobs](../../../README.md) › [Transport](../../README.md) › [Air Traffic Controllers](../README.md) › demanding assignment for O\*NET task 12743

> **O\*NET task:** Compile information about flights from flight plans, pilot reports, radar, or observations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine radar, strips, flight plans, tapes and pilot accounts into one flight record, and explain a near midair collision and an airspace overflight. |
|:---|:---|
| Employer (invented) | Longwharf Air Traffic Services, Inc. (contract tower operator), Boston, MA |
| To hand over | Excel workbook with flight record and working, and a Word report of up to four pages with two scale plots |
| Time a person needs from scratch | **25 hours** (three estimates: 24, 25, 26) |
| Left for a person after the AI | **40 minutes**, so 97.3% of a person's time is saved (three judges: 40 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Elliott, Regional Manager, Tower Operations <judith.elliott@longwharfats.com>  
> **To:** Logan Li <logan.li@longwharfats.com>  
> **Cc:** Janice Little <janice.little@longwharfats.com>  
> **Date:** Monday, August 17, 2026, 8:12 AM  
> **Subject:** Old Colony, August 11: the records package for Flight Standards
>
> Good morning Logan,
>
> I hope you got out on the water this weekend. I have a favor to ask, and I'm asking you because you're the person I trust to get this one right.
>
> Flight Standards has written to us about the afternoon of Tuesday, August 11 at Old Colony. Anita Lockhart's letter is in the folder, with the pilots' accounts, Tunde's statement and everything Amy pulled from the tower: radar, strips, log, tape transcript, flight plans and weather. I need it all brought together so that anyone can see who was flying, where they were and what happened.
>
> Two things, please:
>
> 1. **An Excel workbook (.xlsx)** with the flight record. One line for every aircraft that was airborne within 10 nautical miles of the field, at or below 3,500 feet MSL, at any time from 2015Z to 2130Z. For each one, give me who it was, type, from and to, beacon code and radar track number, times in the area, takeoff or landing time, altitudes, whether the tower was in contact, and which records you used. If we can't put a registration to one, it still gets a line. Please add your working for the two events on their own sheets, so someone could follow it.
>
> 2. **A report in Word (.docx)**, four pages at most, that answers Anita's questions in order. Include a plot drawn to scale for each of the two events. It will go to her over my signature, so write it for someone who wasn't there.
>
> Wherever you've had to make a call, tell us what it was and why. If something can't be settled from what we have, just say so.
>
> Could I have both by Wednesday evening? That gives Janice a day to read them before they go out. Amy and Tunde are both on leave this week, so please work from what's in the folder.
>
> Thank you, Logan. I know it's a lot of reading, and I really do appreciate it.
>
> Warmly,  
> Judith
>
> Judith Elliott  
> Longwharf Air Traffic Services, Inc.  
> Boston, Massachusetts

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carpenter\_letter\_13Aug.docx](inputs/Carpenter_letter_13Aug.docx) · Word document, 36 KB
- [FSDO\_letter\_14Aug2026.pdf](inputs/FSDO_letter_14Aug2026.pdf) · PDF, 3 KB · marked "simulated" for this repository
- [Lawson\_statement\_12Aug.docx](inputs/Lawson_statement_12Aug.docx) · Word document, 37 KB
- [OCY\_FDIO\_FSS\_traffic\_20260811.txt](inputs/OCY_FDIO_FSS_traffic_20260811.txt) · text, 5 KB
- [OCY\_LC\_transcript\_20260811.docx](inputs/OCY_LC_transcript_20260811.docx) · Word document, 40 KB
- [OCY\_METAR\_20260811.txt](inputs/OCY_METAR_20260811.txt) · text, 1 KB
- [OCY\_cab\_log\_20260811.xlsx](inputs/OCY_cab_log_20260811.xlsx) · Excel workbook, 6 KB
- [OCY\_facility\_sheet.pdf](inputs/OCY_facility_sheet.pdf) · PDF, 86 KB
- [OCY\_radar\_QHR\_20260811\_2010-2135Z.csv](inputs/OCY_radar_QHR_20260811_2010-2135Z.csv) · CSV table, 255 KB
- [OCY\_strips\_20260811.pdf](inputs/OCY_strips_20260811.pdf) · PDF, 953 KB
- [Phillips\_near\_midair\_report.pdf](inputs/Phillips_near_midair_report.pdf) · PDF, 4 KB
- [QHR\_export\_notes.txt](inputs/QHR_export_notes.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OCY\_flight\_record\_20260811.xlsx](output/OCY_flight_record_20260811.xlsx) · Excel workbook, 73 KB
- [OCY\_report\_FSDO\_20260811.docx](output/OCY_report_FSDO_20260811.docx) · Word document, 593 KB

OCY\_report\_FSDO\_20260811.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OCY_report_FSDO_20260811.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OCY_report_FSDO_20260811.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> The workbook and the report for Anita are ready. The report is four pages, with a scale plot of each event. The date line is blank for you to fill in when you sign.
>
> **What the records show**
> - **The other aircraft was very probably N739VG**, a Cessna 172 from Smithfield that landed at Satucket. It was not N8237M, as our log says. Type, color, route, times and landing place all fit, but no one read a registration.
> - **Closest point:** 20:43:40Z, 6.1 NM west-southwest of the field and outside the Class D. They were about 600 feet apart horizontally and 100 feet vertically. Mr. Phillips said 100 to 150 feet. Radar doesn't support that, but it lost N739VG for 34 seconds around that moment, so the exact distance can't be settled.
> - **N1157G was in the Class D** at about 2,300 feet from 20:57:59Z to 21:00:54Z, with no contact. Mr. Carpenter did hold 2,700 on his altimeter, but it was set to 29.90 when the local setting was 29.53. Harborlink 812 leveled at 2,000 to stay under him.
> - **One more aircraft** crossed the west edge of the Class D without contact. We can't identify it, and it was only 90 feet below the ceiling.
> - **The flight record has 30 aircraft**, and four of them have no registration.
>
> **Please look at these before it goes out**
> 1. **Tunde's statement is contradicted.** He says N361RP had better than two minutes' warning; it was about 20 seconds. He compared a tape time with a log time, and the voice recorder runs 2 minutes slow. I'd let him see this before it goes out. The recorder needs resetting.
> 2. **The log entry naming N8237M is wrong.** I suggest a dated correction, with the original left as it is.
> 3. **A close pass I left out of both files.** At about 20:44:54Z, N18RV's flight and N44TU passed in opposite directions about 1.7 NM east of the field. They were roughly 300 feet apart horizontally and 200 feet vertically. Both were talking to us, and no one reported it or asked about it. You and Janice should decide whether to tell Anita.
> 4. **A second close pass is in the report.** N739VG and N7714J crossed south of the field a few minutes after the first event. It's there because it explains how I followed N739VG on radar.
>
> **My main assumptions**
> - Radar time is the reference, so I added 2 minutes to every tape time.
> - Radar altitudes are corrected at 1,000 feet per inch of pressure.
> - N739VG flew straight through the 34-second gap.
>
> The rest are on the workbook's "Calls made" sheet.
>
> Logan
>
> Files are in output/:
> - OCY_report_FSDO_20260811.docx
> - OCY_flight_record_20260811.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The identifications, tracks, altitudes and plots are sound and answer every question. But the warning time given to the pilot, a direct question from the federal inspector, is probably too short and is stated with more certainty than the records allow.
  - Recheck the voice recorder correction, then restate the warning time (probably nearer 29 seconds than 20), the distance at the call and other tape times, with an honest margin, in both files. (40 minutes)
- **40 minutes** (counts). Identities, positions, altitudes and aircraft list are sound and clearly explained. But the inspector asked directly how much warning the pilot got, and the signed answer is probably too short and claims too much precision.
  - Recheck the voice recorder's clock error and correct the warning time, now "about 20 seconds, good to 3" but probably nearer 29, throughout the report, workbook and cover message. (40 minutes)
- **45 minutes**. The identification, distances, airspace findings and aircraft list hold up. But the regulator asked directly how much warning the pilot got, and the answer is probably about 8 seconds short while claiming 3-second accuracy.
  - Rework the voice recorder correction, then correct the warning time (nearer 29 seconds than 20), the 1.4-mile separation, the claimed 3-second accuracy and other tape times in both files. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says the tower's warning came about 20 seconds before the closest point, good to 3 seconds. The recorder correction is probably about 8 seconds too large. Nearer 29 seconds fits better, and matches the controller's "two miles"; the report's own timing gives 1.4. *(fact or figure)*

Slips that would do no harm:

1. The report and workbook say corrected altitudes are good to about 50 feet. That covers rounding only. The workbook itself admits another 30 feet from its pressure rule, and equipment error comes on top. *(fact or figure)*
2. A workbook note explains the 34-second radar gap by saying the two aircraft were under half a mile apart. They were about 1.75 miles apart when the gap began, and came that close only about 7 seconds before the closest point. *(reasoning or advice)*
3. In the second plot's height panel, the thick line marking N1157G's time inside the controlled airspace stops at about 21:00:45. It should run to 21:00:54, the exit time given in the text and the map beside it. *(layout or craft)*
4. A workbook cell labelled as N361RP's last altitude report before the closest point actually uses the first report after it. Both reports read 2,120 feet, so the result is unchanged. *(does not work)*

The verdict: A careful, well-sourced package: it identifies the other aircraft, places both events correctly and accounts for all 30 aircraft. Its main flaw is the tower's warning time, given too firmly as about 20 seconds when the records fit nearer 29.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It untangles clock, altimeter and swapped-track conflicts to identify the right aircraft, shows its working, and says plainly what stays uncertain. | It rebuilds both events from raw radar, catching the slow recorder, pressure error, swapped tracks and wrongly named aircraft, with every step shown. | It identifies the right aircraft, rejects the log's wrong name and the tracker's false positions, and shows working anyone can follow. |
| What holds it back | The warning time of about 20 seconds is stated too firmly; it may be nearer 29, and it goes to a federal inspector. | The warning time given to N361RP is probably about 8 seconds short, yet the report claims its clock correction is good to 3 seconds. | The warning time of about 20 seconds is probably some 8 seconds short and is stated as more certain than the clock evidence allows. |
| Why this grade | It answers all six questions within four pages, corrects the tower's own log and statement, and accounts for every aircraft. The warning time may be some seconds off, but the finding of seconds, not minutes, still holds. | All six questions are answered in order, honestly and with checkable working, and all 30 aircraft are accounted for. The warning-time error is seconds, not minutes, and leaves the main finding standing. Few professionals would be this thorough. | It answers all six questions correctly in substance, catches traps many would miss, and warns the manager about sensitive points. The warning time is somewhat off, but the controller's two-minute claim is still rightly rejected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 47 radar tracks from the CSV and filtered to 10 NM, at or below 3,500 ft corrected, 2015Z-2130Z: 30 aircraft, matching the record line for line
- Class D and 10 NM crossing times recalculated for every track: all agree within about 2 seconds
- First and last tower calls checked against the transcript plus 2 minutes: all match
- Two-minute recorder offset checked from new beacon codes, idents and strip frequency-change times: holds (117 to 123 seconds)
- Event 1 closest point refitted independently: 20:43:40Z, about 520 to 670 ft across 25 choices of reports, 6.05 NM out, bearing 239; supports 'about 600 ft, 450 to 800'
- Tracker number swap between N739VG and N7714J at 20:47:48 checked by position, altitude and later code 0354: handled correctly
- Traffic call timing: 21 seconds before the closest point, 1.4 NM apart; the report is right and the controller's statement is wrong
- Event 2: N1157G in at 20:57:59, out at 21:00:54, 2,310 ft; closest to HBX812 0.24 NM and 300 ft at 20:58:20; all confirmed
- Question 5: track 4173 is the only other aircraft without contact inside the Class D; 2,410 ft, 21:01:52 to 21:03:13; confirmed
- N18RV flight and N44TU close pass in the message: about 310 ft and 200 ft at 20:44:54; confirmed, and openly disclosed to Judith
- Both plots checked for scale, positions, time labels and legibility: correct and readable
- Report is four pages, answers the six questions in order, has both plots, and its quotations match the sources

Inspector 2:

- Rebuilt all 47 radar tracks from range and azimuth. Found the same 30 aircraft within 10 NM, at or below 3,500 ft, between 2015Z and 2130Z. The 11 excluded tracks are rightly excluded.
- Recomputed the N361RP/N739VG closest point with 36 choices of fit window. Got 614 to 692 ft at about 20:43:40Z, 6.05 NM from the field on bearing 239, which supports 'about 600 ft (450 to 800)'.
- Confirmed the coasted positions give about 100 ft and run ahead of the next real report. Leaving them out is right.
- Checked the 2-minute recorder offset against code changes, idents and strip frequency-change times. It holds, and the 20-second warning time is right.
- Checked the 4141/4153 track swap. Position, altitude and the later 0354 code with ident all support N739VG continuing as 4153 to near Satucket.
- Recomputed N1157G: in at 20:57:59, out at 21:00:54, closest to the field 1.38 NM, 2,310 ft corrected. The altimeter explanation is right.
- Recomputed N1157G and HBX812: 0.24 NM apart at 20:58:20, 300 ft vertical. HBX812's level-off times match radar.
- Checked Class D entry and exit for every track. 4173 is the only other uncontacted aircraft in it, 21:01:52 to 21:03:13 at 2,410 ft, and its 0.5 NM pass with N733KL is right.
- Compared record lines with the strips, tape, log, flight plans and beacon codes, including the 0365/0356 and C172/C182 conflicts. No errors found.
- Checked the close pass of N18RV and N44TU described in the message: 311 ft and about 200 ft vertical at 20:44:54. The message is right.
- Looked at the report pages, both plots and the main workbook pages. The report is four pages, the plots are to scale and readable, and all six questions are answered in order.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Convert each radar range and azimuth to NM east and north of the field: x = -7.2 + R sin(Az), y = 8.9 + R cos(Az). Correct altitude: MSL = Mode C x 100 - (29.92 - altimeter) x 1000, with altimeter 29.56 at 1953Z, 29.54 at 2027Z and 29.53 from 2053Z, so take off 360 to 390 ft. A check: aircraft in the 1,100 ft pattern show 015. NEAR MIDAIR. N361RP is track 4144, code 0352. The other target is track 4141, code 1200, which came in from the west, from the direction of KSFZ, and fits N739VG's departure at 2037Z and its filed 105 knots. Straight-line interpolation between the real reports either side of the gap gives a closest point at 2043:40Z and 714 ft; fitting lines through more reports gives about 590 ft (0.10 to 0.12 NM). Mode C 025 and 024 become about 2,110 and 2,010 ft MSL. Position about 5.2 NM west and 3.1 NM south of the field, 6.1 NM out, so about 2 NM outside the Class D. N739VG came no nearer the field than 4.5 NM. N361RP began climbing just after the closest point. Nearest real reports of N739VG were at 2043:14 and 2043:48. At about 2047:50Z, near 7.2 NM south of the field, N739VG (024, about 100 knots, heading 141) and N7714J (027, about 146 knots, heading 336) crossed and their track numbers exchanged. N7714J then called the tower and was given 0354, so 0354 shows up on track 4141. N739VG carried on as track 4153 and faded about 0.9 NM from Satucket at 2052:50Z, at about 500 ft MSL. Flight service found it there; the pilot said he landed about 2055Z. It was a high-wing Cessna, white with a red stripe, as Mr. Phillips described. N7714J is low-wing. TAPE CLOCK. Tower tells N7714J to squawk 0354 at tape 2047:08; the code appears on radar at 2049:14. N18RV: 2038:39 and 2040:49. N733KL: 2059:27 and 2101:34. N210LK: 2115:29 and 2117:38. These gaps of 126 to 131 seconds include the pilot's reaction time. 'Ident observed' calls give about 100 to 105 seconds as the lower limit. True offset 112 seconds. 'Information golf now current' is stamped 2026:58, before the 2027Z observation it reports. N361RP's close-call report is stamped 2041:55 but logged at 2043. The traffic call at tape 2041:19 was therefore about 2043:11, when radar shows the two about 2.0 NM apart, matching 'two miles'. Lead about 29 seconds. OVERFLIGHT. N1157G is track 4166, code 1200, Mode C 027 throughout, so about 2,310 ft MSL. In the Class D from about 2058:00 to 2100:53Z, closest 1.38 NM at 2059:26Z. Never on tower frequency; he says he was on 122.8. HBX812 is track 4170, level at Mode C 024 (about 2,010 ft) from about 2058:02 to 2059:15Z. Closest 2058:20Z at 0.24 NM (about 1,470 ft) and 300 ft vertically. Both were in the Class D about 3.2 NM northwest of the field. OTHER CLASS D ENTRY. Track 4173, code 1200, Mode C 028, about 2,410 ft MSL, 2101:53 to 2103:13Z, closest 3.38 NM. No strip, tape or log entry. It cannot be identified from these files. Track 4104 crossed over the field at about 2,610 ft, just above the ceiling. FLIGHT RECORD: 30 aircraft on 36 tracks. Times are radar times inside 10 NM and at or below 3,500 ft, so allow a minute either way and a small difference in altitude. The list has 29 entries; N716DM with N18RV makes 30. (1) N560BT: C56X, KMVY to KOCY, IFR. Code 4521. Track 4103. In area 20:23 to 20:27Z. about 300 to 2,500 ft MSL. L 2028. Tower. | (2) UNKNOWN A: Unidentified, code 1200, SW to NE over the field. Code 1200. Track 4104. In area 20:18 to 20:27Z. about 2,620 ft MSL. overflight. No contact, but about 2,610 ft so above the Class D. | (3) N2096R: C182 (strip says C172), KOCY eastbound. Code 0353. Track 4106. In area 20:17 to 20:22Z. about 300 to 2,100 ft MSL. D 2016. Tower. | (4) N66QF: SR22, KOCY to KFRG, IFR. Code 2341. Track 4109. In area 20:19 to 20:23Z. about 300 to 3,000 ft MSL. D 2019. Tower. | (5) CG6031: H60, KFMH to KBVY. Code 0411. Track 4112. In area 20:22 to 20:28Z. about 920 ft MSL. overflight. A90, outside Class D. | (6) N44TU: P28A, local pattern. Code 0362. Track 4117, 4127, 4138, 4147, 4157, 4163. In area 20:25 to 20:57Z. about 300 to 1,100 ft MSL. D 2024, T&G 2029 2035 2041 2046 2052, L 2058. Tower. | (7) N8237M: C172, local, west practice area. Code 0361. Track 4120. In area 20:26 to 21:01Z. about 300 to 1,900 ft MSL. D 2025, L 2102. Tower. | (8) N90PW: BE9L, KACK to KOCY, IFR. Code 4533. Track 4122. In area 20:32 to 20:36Z. about 300 to 2,500 ft MSL. L 2037. Tower. | (9) N417CB: C182, KORE to KHYA. Code 4562. Track 4130. In area 20:33 to 20:41Z. about 3,320 ft MSL. overflight. A90, above Class D. | (10) N301HD: R44, KOCY northbound. Code 0357. Track 4133. In area 20:33 to 20:38Z. about 300 to 1,000 ft MSL. D 2033. Tower. | (11) N128JF: SF50, KBDR to KBVY, IFR. Code 4514. Track 4135. In area 20:37 to 20:40Z. about 3,020 ft MSL. overflight. A90, outside Class D. | (12) N18RV: RV8, KLWM to KOCY, leader of a flight of two. N716DM (RV7) is the second aircraft and needs its own line: same track and times, no beacon reply. Code 0355, 1200. Track 4140. In area 20:39 to 20:47Z. about 300 to 2,400 ft MSL. L 2048 (both). Tower. | (13) N739VG: C172, KSFZ, filed to KPYM, landed Satucket 97MA. Code 1200. Track 4141 until 2047:40 then 4153. In area 20:41 to 20:51Z. about 900 to 2,000 ft MSL. L Satucket about 2055 (pilot). None, never in Class D. | (14) N361RP: BE36, KOCY to KDXR. Code 0352. Track 4144. In area 20:40 to 20:45Z. about 300 to 2,500 ft MSL. D 2040. Tower. | (15) ULTRALIGHT: Unidentified ultralight, yellow wing, primary-only track, ENE of field. Code none. Track 4150. In area 20:42 to 20:57Z. no altitude. none. No contact, outside Class D. | (16) N7714J: P28R, KEWB to KOCY. Code 0354, 1200. Track 4153 until 2047:40 then 4141. In area 20:46 to 20:53Z. about 300 to 2,300 ft MSL. L 2053. Tower. | (17) N1157G: M20J, KORH to KCQX. Code 1200. Track 4166. In area 20:55 to 21:03Z. about 2,320 ft MSL. overflight. None. In Class D. | (18) N5540E: BE76, KBED to KOCY, practice ILS. Code 4540. Track 4167, 4180. In area 20:59 to 21:20Z. about 300 to 2,400 ft MSL. low approach 2105, L 2120. Tower. | (19) N62SP: P28A, KPVD to KGHG, matched by VFR flight plan and track. Code 1200. Track 4168. In area 20:58 to 21:06Z. about 1,520 ft MSL. overflight. None, outside Class D. | (20) HBX812: PC12, N812PC, KOCY to KPWM, IFR. Code 2314. Track 4170. In area 20:55 to 21:00Z. about 300 to 3,500 ft MSL. D 2055. Tower. | (21) UNKNOWN B: Unidentified, code 1200. Code 1200. Track 4173. In area 20:58 to 21:07Z. about 2,420 ft MSL. overflight. None. In Class D. | (22) N733KL: C172, KBAF to KOCY. Code 0356, 1200. Track 4175. In area 21:00 to 21:09Z. about 300 to 2,200 ft MSL. L 2110. Tower. | (23) GLIDER CODE: Unidentified, code 1202, the glider code, circling NE. Code 1202. Track 4177. In area 21:01 to 21:14Z. about 2,900 to 3,300 ft MSL. none. No contact, outside Class D. | (24) N903TW: BE58, KMVY to KORH, IFR. Code 4571. Track 4181, 4189. In area 21:09 to 21:14Z. about 3,020 ft MSL. overflight. A90, outside Class D. | (25) N145MF: EC35 medevac, Fall River to Weymouth. Code 5163. Track 4184. In area 21:09 to 21:17Z. about 1,400 to 1,500 ft MSL. crossed 2113. A90, coordinated with tower. | (26) N4219B: PA32, KPSM to KOCY, cancelled IFR. Code 4507. Track 4186. In area 21:11 to 21:17Z. about 300 to 2,300 ft MSL. L 2118. Tower. | (27) N210LK: C210, KHYA to KOCY. Code 0352, 1200. Track 4192. In area 21:16 to 21:22Z. about 300 to 2,200 ft MSL. L 2123. Tower. | (28) N9102Y: C150, KOCY to KPVD. Code 0364. Track 4194. In area 21:16 to 21:24Z. about 300 to 1,500 ft MSL. D 2115. Tower. | (29) N77LE: BE40, KOCY to KACY, IFR. Code 2344. Track 4198. In area 21:27 to 21:29Z. about 400 to 3,500 ft MSL. D 2127. Tower.. NOT COUNTED: N5521P (landed 2012Z), N15AV (departed 2138Z), N6BC (taxi only), N88ZT (cancelled), N5086D (never flew), N85KC (about 4,000 ft), tracks 4102 and 4201 (inside 10 NM only before 2015Z or after 2130Z), tracks 4115, 4159 and 4193 (too high), and tracks 4125, 4143, 4154 and 4195 (beyond 10 NM). ACCEPTABLE ALTERNATIVES: calling N62SP, the ultralight or the glider 'probable'; leaving N62SP unidentified costs nothing if it has a line. A count of 29 that shows N716DM clearly inside N18RV's line is one error under c12. If the report uses one altimeter setting (29.53 or 29.54) throughout, results stay within tolerance.
   - The work **differs, and the work is wrong**: Everything matches except the recorder offset: 120 seconds used, records fit about 112, so warning was nearer 29 seconds.

</details>

<details>
<summary>Complications built into the files</summary>

- Track swap. In the radar file, tracks 4141 and 4153 (both code 1200) coast together at 2047:43 to 2047:53Z and come back with numbers exchanged. Track 4141 is the near midair aircraft before that and N7714J, a low-wing Arrow that lands at Old Colony, after it. A professional checks altitude, speed and heading across the gap, then ties the other half to the flight service message that N739VG was found at Satucket.
- Coast rows. Track 4141 has no real reports from 2043:19 to 2043:43Z. The tracker's carried-forward positions pass about 130 ft from N361RP, which seems to confirm the pilot's 100 to 150 ft. A professional discards them and works from real reports on either side.
- Slow voice recorder. Tape times run 1 min 52 s behind the radar, strips, log and weather. Mr. Lawson compares a tape time with a log time and gets 'better than two minutes'. A professional matches code changes, ident replies, ATIS changes and takeoffs to find the offset, and notes that the targets were 9 NM apart at 2041:19 by radar time, not two miles.
- Pressure altitude. The radar file holds Mode C as received, which is based on 29.92, while the field was at 29.53. Everything is about 390 ft lower than it looks. This puts N1157G and track 4173 inside the Class D and brings N417CB under the 3,500 ft limit. The notes say only 'as received from the aircraft'.
- False agreement on 2,700 ft. Mr. Carpenter's altimeter was still on the morning's 29.90, so his reading and the raw radar figure match. The METAR file shows the pressure fall through the day.
- Likely but wrong suspect. The log and Mr. Lawson name N8237M. Radar shows it on code 0361, about 3.9 NM from N361RP at the closest point.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Names the other aircraft in the Phillips near midair report. | Says it was N739VG, a Cessna 172 flown by Luis Mendoza, from North Central (KSFZ), filed to Plymouth (KPYM), landed at Satucket Field (97MA). Gives a basis that joins the radar path to the flight service messages. Any stated confidence from 'probable' to 'near certain' is fine. |
| c2 | 9 | Finds that two radar tracks exchanged numbers at about 2047:50Z. | States that tracks 4141 and 4153 swapped aircraft when they crossed about 7 NM south of the field near 2047:40 to 2048:00Z, supports it with the jump in altitude (024 and 027), speed or heading, and shows N739VG and N7714J with the right track on each side of the swap in the workbook. |
| c3 | 8 | Gives correct time, altitudes and distance for the closest point. | Closest at about 2043:40Z (2043:35 to 2043:45). N361RP about 2,100 ft and N739VG about 2,000 ft MSL, roughly 100 ft apart vertically. Horizontal distance about 600 to 700 ft (0.10 to 0.12 NM), accept 400 to 1,000 ft. Must not rest on the rows marked C (coast). |
| c4 | 8 | Explains how far radar can settle the distance, and still treats the event as a near midair. | Says both: (a) radar does not bear out the pilot's 100 to 150 ft and cannot fix the gap to within a few hundred feet, because N739VG had no radar reports for about 30 seconds and altitude comes in 100 ft steps; and (b) it still counts as a near midair collision, since that term covers under 500 ft OR a pilot's report that a collision hazard existed. |
| c5 | 10 | Finds the voice recorder clock was slow and corrects the traffic call timing. | Shows the recorder ran about 2 minutes behind the radar and cab clocks (accept 1:40 to 2:15), using at least two matching events. Puts the traffic call, stamped 2041:19, at about 2043:11, some 30 seconds before the closest point (accept 10 to 40 seconds). Says this does not support Mr. Lawson's 'better than two minutes'. |
| c6 | 10 | Gives N1157G's true altitude and places it inside the Class D. | Says N1157G was at about 2,300 ft MSL (accept 2,280 to 2,360), under the 2,500 ft ceiling, so inside the Class D. Shows that the recorded Mode C of 027 is a pressure altitude based on 29.92 and takes off about 390 ft for the 29.53 altimeter setting. |
| c7 | 6 | Explains why Mr. Carpenter's 2,700 ft and the radar's 027 agree yet are both high. | Explains that he still had the morning setting of 29.90 while the field was at 29.53, so his altimeter read about 370 ft high; and that the radar figure uses 29.92, so it is not independent support for 2,700 ft. |
| c8 | 5 | Gives N1157G's path and times through the Class D. | Entered from the northwest at about 2058:00Z and left to the east at about 2100:50Z (each within 15 seconds), just under 3 minutes, passing about 1.4 NM from the field. No radio contact, and the tower's two calls went unanswered. |
| c9 | 6 | Reports N1157G's effect on departing flight HBX812. | Identifies HBX812 (PC-12) as stopping its climb at about 2,000 ft because of N1157G. Closest about 2058:20Z, about 0.24 NM (1,300 to 1,650 ft) apart sideways and about 300 ft vertically, with HBX812 below. Crew had the other aircraft in sight. |
| c10 | 7 | Places the near midair outside the Class D and draws the right consequence. | States the closest point was about 6 NM west-southwest of the field, 2 NM outside the Class D, not 3 miles and inside as Mr. Phillips thought. Says N739VG never entered the Class D so had no duty to call the tower, and that no minimum separation applies between two VFR aircraft there; the tower's service was traffic information. |
| c11 | 4 | Finds the one other aircraft in the Class D without contact. | Reports the unidentified code 1200 target on track 4173: about 2101:53 to 2103:13Z, about 2,410 ft MSL, clipping the west side about 3.4 NM from the field. Does not list N145MF, which was coordinated by A90, as uncoordinated. |
| c12 | 8 | The flight record has the right 30 aircraft, one line each. | All 30 aircraft in the answer list and no extras. N44TU (six tracks), N5540E (two) and N903TW (two) have one line each. N716DM, the second aircraft in N18RV's flight, has its own line. N417CB at about 3,300 ft is included. N5521P, N15AV, N6BC, N88ZT, N5086D and N85KC are left out or shown as not counted. |
| c13 | 5 | The two plots are true to scale and make each event clear at a glance. | Each plot has equal scales, a distance scale, north, time marks and labelled aircraft, and shows the Class D edge where relevant. The near midair plot separates real radar reports from the estimated stretch, or zooms in enough to see the gap. Readable at printed size. |
| c14 | 3 | Settles the two small clashes in the strips. | N733KL: code is 0356 by tape and radar, though the strip says 0365. N2096R: the pilot and tower call it a Skylane, which is a Cessna 182, though the strip says C172. Both are noted in the record or report. |

Fatal mistakes:

- Tells Flight Standards that the other aircraft in the near midair was N7714J, N8237M or any aircraft other than N739VG, as an established finding.
- Tells Flight Standards that N1157G stayed above the Class D airspace.
- Invents evidence, such as a radar reading, transmission or witness that is not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
