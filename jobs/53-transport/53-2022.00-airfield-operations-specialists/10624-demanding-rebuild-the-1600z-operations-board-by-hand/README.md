# Rebuild the 1600Z operations board by hand

[All jobs](../../../README.md) › [Transport](../../README.md) › [Airfield Operations Specialists](../README.md) › demanding assignment for O\*NET task 10624

> **O\*NET task:** Receive and post weather information and flight plan data, such as air routes or arrival and departure times.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a cargo airline's flight and weather board as of noon from raw messages, and write a one-page note for the person taking over. |
|:---|:---|
| Employer (invented) | Sandlapper Air Express, Inc., Columbia, SC |
| To hand over | Excel workbook (flights and weather sheets) and one-page changeover note in Word or PDF |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **50 minutes**, so 92.4% of a person's time is saved (three judges: 46 minutes, 50 minutes, 52 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order OPS-2641**  
> **Opened:** Thursday 18 June 2026, 8:36 am  
> **From:** Diane Kelley, Director of Operations, Sandlapper Air Express, Columbia, SC  
> **To:** Ops Desk  
> **Subject:** Rebuild Tuesday's 1600Z board by hand
>
> Good morning, and thank you for picking this one up. I know it's a big one.
>
> As you know, the ops board display froze at 0912Z on Tuesday and never came back that day. Aisha kept us going off the raw screens, and she did it beautifully. What we don't have is a proper board. I'd like one, built by hand from what the desk had in front of it, to go in the downtime binder. The next time the screen goes dark, that's what everyone will work from.
>
> Please build it as of **1600Z, Tuesday 16 June 2026**. Work it as if it's noon on Tuesday and you're sitting at the desk. You have everything that had come in by then and nothing after. I won't tell you how the afternoon went.
>
> I need two things:
>
> 1. **The board, as one Excel workbook (.xlsx).** One sheet for flights, with every leg of the ops day, and one for station weather. Section 4 of the Desk Guide says what goes on each. The last good save shows our usual columns. Improve on the look if you like. It will be printed on 11x17 and taped to the wall, so people need to read it standing up.
>
> 2. **The changeover note, one page, Word or PDF.** Write it to Christopher Garrett, who takes the desk from Aisha at 12:30 local. He's walking in cold. Tell him what needs doing, in what order, and by when.
>
> In the folder you'll find the message traffic, observations, forecasts, NOTAMs, advisories, Aisha's phone log, an email from Ron in maintenance, the station and fleet sheet, the Desk Guide section and the last good save.
>
> If something isn't known at 1600Z, say so on the board. If you had to make a call, put a few words in the remarks so the next person can follow you.
>
> Thank you so much. This will make somebody's bad day a lot easier.
>
> Diane

Files that came with it ([all of them as text](inputs-as-text.md)):

- [N427SL\_update.eml](inputs/N427SL_update.eml) · email, 1 KB
- [Ops\_Desk\_Guide\_Sec4\_Board.docx](inputs/Ops_Desk_Guide_Sec4_Board.docx) · Word document, 39 KB
- [advisories\_16JUN.txt](inputs/advisories_16JUN.txt) · text, 2 KB
- [desk\_phone\_log\_16JUN.xlsx](inputs/desk_phone_log_16JUN.xlsx) · Excel workbook, 7 KB
- [metar\_16JUN\_0850-1600Z.txt](inputs/metar_16JUN_0850-1600Z.txt) · text, 16 KB
- [notams\_16JUN\_1345Z.txt](inputs/notams_16JUN_1345Z.txt) · text, 3 KB
- [ops\_board\_lastgood\_160912Z.xlsx](inputs/ops_board_lastgood_160912Z.xlsx) · Excel workbook, 12 KB
- [station\_fleet\_sheet\_rev14.xlsx](inputs/station_fleet_sheet_rev14.xlsx) · Excel workbook, 11 KB
- [taf\_16JUN\_0500-1600Z.txt](inputs/taf_16JUN_0500-1600Z.txt) · text, 11 KB
- [traffic\_16JUN\_0300-1600Z.txt](inputs/traffic_16JUN_0300-1600Z.txt) · text, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Changeover\_note\_16JUN2026\_1230L.docx](output/Changeover_note_16JUN2026_1230L.docx) · Word document, 38 KB
- [ops\_board\_16JUN2026\_1600Z.xlsx](output/ops_board_16JUN2026_1600Z.xlsx) · Excel workbook, 22 KB

Changeover\_note\_16JUN2026\_1230L.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Changeover_note_16JUN2026_1230L.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Diane,
>
> I've built the 1600Z board as an Excel workbook and Christopher's changeover note as a one-page Word document.
>
> **SLP133 was overdue at noon.** It took off for Rock Hill at 10:21 and was due at 10:50. No arrival or divert message came in, and the courier was still waiting on the ramp at 11:41. The log shows no search call. The board says OVERDUE, and it is item 1 in the note. If you don't already know how that one ended, please check it first.
>
> **The rest of the board**
> - It has 52 legs: the 51 on the last save plus SLP922, Hill's second try at Wilmington.
> - At 1600Z, 18 had landed, 3 were en route, 6 were on time, 3 were delayed and 19 were on HOLD. One each was overdue, diverted and cancelled.
> - Eight of the HOLDs need only a usable alternate. They are light orange and still show a time.
> - The other 11 have no time until somebody decides something. They are dark orange and marked UNK.
>
> **Calls I made**
> - **Alternates:** Section 4 mentions "our operating rule" but doesn't spell it out. I used 14 CFR 135.223 with your circling heights, and counted "at times" and 30% chance weather. Please have the chief pilot confirm that before this goes in the binder.
> - **HOLD:** I read it literally, so a leg that needs an alternate and has no usable one is on HOLD, even hours ahead.
> - **SLP202:** Birmingham's "9:52" is Central time, so 1452Z. I took it as the takeoff time.
> - **SLP142:** There was no arrival message. It shows as landed because the same airplane flew 143, with the landing time UNK.
> - **Hickory:** I went by the NOTAM, not the word that the paint crew was running late.
> - **SLP213:** The note says an old flight plan usually drops out after about two hours. That is general practice, not from your Desk Guide.
>
> **Printing:** The board prints on five 11x17 sheets, three for flights and two for weather, so it can be read standing up. I checked the layout in LibreOffice, not Excel, so look at the print preview first.
>
> **Gaps:** The folder didn't include phone numbers, the red binder or the chief pilot's name, so the note gives roles and stations only.
>
> Files are in output/:
> - ops_board_16JUN2026_1600Z.xlsx
> - Changeover_note_16JUN2026_1230L.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **46 minutes**. The flight times, statuses and priorities are sound, and the overdue airplane rightly comes first. But the wall print is too small where decisions are explained, and the note omits a storm warning and two delays.
  - Enlarge the remarks, forecast and raw weather text on the printed board so it reads from a wall, then adjust rows and page breaks and check the print preview. (30 minutes)
  - Add the severe thunderstorm warning, in force until 1:55 pm, to the changeover note, telling Christopher to warn flights 314, 145 and 213 and watch for the next one. (8 minutes)
  - Tell Christopher to send delay messages for flights 204 and 315 and inform Charlotte, and mark on the board that those messages are unsent. (7 minutes)
  - Reword "Get fuel on board" in the overdue-aircraft item so it clearly means finding out how much fuel the missing airplane was carrying. (1 minute)
- **50 minutes** (counts). The flight times, statuses and urgent decisions are sound, and the missing airplane comes first. But the note omits a severe storm warning and two late flights, and key board text is too small for a wall.
  - Add the severe thunderstorm warning to the changeover note, telling Christopher to alert flights 314, 145 and 213 and watch for the next warning at 1:55 pm. (10 minutes)
  - Enlarge the remarks, forecast and raw weather text on the board, using the empty space on the sheets, then check the printed pages so they read from a wall. (30 minutes)
  - Add flights 204 and 315 to the note: about half an hour late from Charlotte, delay messages unsent, tell Charlotte. Mark the unsent messages on the board too. (8 minutes)
  - Reword "Get fuel on board" in the missing-aircraft item so it clearly asks how much fuel the airplane was carrying. (2 minutes)
- **52 minutes**. The flight times, statuses and weather are sound, and the urgent problems are ranked well. But the board's explanations are too small for a wall, and the note leaves out a storm warning and two late flights.
  - Enlarge the small type on the wall board, especially remarks, decisions and weather, using the blank space, then recheck the page breaks and print preview. (35 minutes)
  - Add to the changeover note the severe storm warning in force until 1:55 pm, telling Christopher to warn flights 314, 145 and 213 and watch for the next one. (8 minutes)
  - Tell Christopher to send delay messages for flights 204 and 315 and tell Charlotte, and mark both as unsent on the board. (8 minutes)
  - Reword "Get fuel on board" in the missing-airplane item so it clearly means find out how much fuel the airplane was carrying. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. The board is meant to be read standing up from a wall, but the remarks and decisions print just under 10 point and the raw weather about 8 point. Those columns need much larger type, and the flight sheets have blank space for it. *(layout or craft)*
2. The changeover note never mentions the severe thunderstorm warning in force until 1:55 pm, or that flights 314, 145 and 213 go through or near that area. Christopher should be told to warn those pilots and watch for the next warning. *(missing)*
3. Flights 204 and 315 will leave Charlotte about half an hour late, but the note never mentions them. Neither note nor board says their delay messages are unsent. Christopher should be told to send them and tell Charlotte. *(missing)*

Slips that would do no harm:

1. In the overdue-aircraft item, "Get fuel on board" reads like an order to load fuel. It should say to find out how much fuel the missing airplane was carrying. *(wording)*

The verdict: The board is accurate: all 52 flights, times, alternates and weather hold up, and the overdue airplane comes first. But key text prints too small for a wall, and the changeover note omits the severe storm warning and two late Charlotte departures.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It spots the missing airplane, puts it first, and works out every remaining flight correctly from messy, repeated and misleading messages. | It finds the overdue airplane nobody was searching for, puts it first, and works out times, alternates and decisions correctly for all 52 legs. | It catches the overdue airplane and sorts repeated, next-day and out-of-date messages correctly across all 52 flights, with workable times and alternates. |
| What holds it back | Remarks and raw weather print too small for a wall board, and the changeover note leaves out the severe storm warning. | Remarks and raw weather print too small for a wall board, and the changeover note leaves out the active severe storm warning. | The remarks and raw weather print too small for a wall, and the note omits the severe storm warning and two late Charlotte flights. |
| Why this grade | All 52 flights are listed, and the traps in the records are caught: the overdue plane, runway closure, time zone and outdated forecasts. The note gives clear deadlines. Small print and a few omitted warnings hurt, but most professionals would miss more. | It catches the missing airplane, the runway closure, stale repeated messages and unusable backup airports, which many working professionals would partly miss. Small print and an unmentioned storm warning are real gaps, but both are quickly fixed. | Most experienced desk staff would miss several traps in these messages. This board gets them right and puts the missing airplane first. Small print and a few omissions from the note are real but fixable gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 52 legs from the FPL/DLA/CHG/CNL/DEP/ARR traffic. Filed ETDs, routes, alternates, off times and arrival times on the board all match, including the 17 June messages (SLP105, SLP204) correctly kept off today's legs.
- Recalculated every ETA, turn and knock-on delay (202, 203, 204, 213-216, 304-307, 314, 315, 317, 922) from the taxi-out and turn times. All agree.
- Reworked the alternate test (circling height + 1,500 ft, 3 SM, plus or minus 1 hour) and alternate usability for every open leg. All agree, including KAGS with ILS 35 out, KSSC with no minimums, and KFLO after 2300Z.
- Counted the statuses: 18 landed, 3 en route, 6 on time, 3 delayed, 19 hold, plus 1 overdue, 1 diverted and 1 cancelled, total 52. This matches the message.
- Compared raw observations and forecasts with the archives by script. Each station shows the latest observation and the newest forecast; re-sent old forecasts were not used. Categories and colours are right.
- Plotted SIGMET 39E and the outlook area from the VOR table. KGSP and KAVL are inside, KAND is on the edge, and the named flights do cross it.
- Checked runway and navaid NOTAMs against the pull and the later arrivals. Nothing that touches the rest of the ops day was wrong or missing.
- Checked the changeover note's local times and deadlines against the board. They agree and it fits one page, but the delays to 203, 204, 314 and 315 get no 'send the delay' action.
- Rendered the workbook to PDF: five 11x17 pages, no overlapping or cut-off text, but the working text prints small.

Inspector 2:

- Read the Desk Guide, traffic, TAFs, METARs, NOTAMs, advisories, phone log, Ron's email and fleet sheet first. All 52 legs are present (51 plus SLP922), and the status counts of 18/3/6/3/19/1/1/1 are right.
- Checked takeoff and landing times on all landed and en route legs against DEP/ARR messages and the phone log: all match. Resent traffic and 17 June messages (105, 204) were handled correctly.
- Recalculated ETAs with taxi-out, en route time and minimum turns for 104-107, 144-146, 202-206, 213-216, 304-306 and 314-317: all correct, including the 17 June dates on 317.
- Re-ran the alternate test (circling height + 1,500 ft, 3 SM, plus or minus 1 hour, TEMPO/PROB counted) for every open leg: REQ/NR and usable calls are right, including CUB, AGS with the ILS out, SSC and FLO after 2300Z.
- Checked the SLP304/305 Hickory runway logic, the SLP922 Wilmington timing, the EDCTs for 314 and 203, and the 1:08, 2:59, 3:26 and 1:37 cut-offs: all correct.
- Checked all 22 station observations, categories, TAF in force and issue times, including the RDU correction, GSP SPECI, UZA outage and resent old TAFs: correct.
- Checked NOTAM entries against the pull and later arrivals: correct.
- Plotted SIGMET 39E from the VOR table: GSP and AVL are inside and AND is on the edge, as stated. Moved at 20 kt, it reaches CLT and UZA at about 1800Z.
- Converted both files to PDF: the note is one page, and the board is five 11x17 sheets with nothing cut off. Measured the printed type sizes.
- Compared the changeover note with the board for anything abnormal that was left out: found the SIGMET and the 204/315 delays.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times Zulu; Columbia local is 4 hours less. ETA before departure = expected off blocks + planned taxi-out + time en route. A leg cannot leave before the airplane's last landing + minimum turn.
   - The work **agrees**
2. 52 LINES IN ALL (51 filed plus SLP922).
   - The work **agrees**
3. LANDED (off/landed): 101 1026/1058; 102 1137/1203; 103 1309/1356; 121 1011/1102; 122 1153/1304 DIVERTED to KMYR; 131 1041/1118; 132 1226/1301; 141 1055/1141; 142 1237/time not received (due 1323, must be down because N875SL left again at 1451); 143 1451/1515; 201 1112/1229; 211 1124/1207; 212 1311/1352; 301 1040/1113; 302 1212/1246; 303 1503/1551; 311 1053/1119; 312 1224/1251; 313 1441/1508. CANCELLED: 108.
   - The work **agrees**
4. AIRBORNE: 104 off 1548, ETA 1625; 144 off 1553, ETA 1619; 202 off 1452, ETA 1606. OVERDUE: 133 off 1421, due 1450.
   - The work **agrees**
5. TO GO (filed / expected off blocks / ETA / alternate):<br>105 1720/1720/1807 NR. 106 2030/2030/2112 NR. 107 2145/2145/2222 REQ, KCUB not usable.<br>145 1745/1745/1843 REQ, KGSP usable. 146 2000/2000/2053 REQ, KAGS not usable.<br>203 1645/1728 (slot 1738)/1803 REQ, none filed. 204 1800/1833/1913 NR. 205 2015/2015/2051 NR. 206 2130/2130/2206 REQ, KSSC not usable.<br>213 1500/1750/1846 REQ, none filed. 214 1630/1916/2007 REQ, none filed. 215 1900/2037/2128 REQ, none filed. 216 2045/2158/2249 REQ, KFLO not usable.<br>314 1620/1715 (slot 1725)/1748 NR. 315 1800/1828/1908 NR. 316 2100/2100/2156 REQ, KMYR usable. 317 0045 on 17th/0045/0136 on 17th NR.<br>306 2030/2030/2114 REQ, KCHS usable; 307 2200/2200/2239 REQ, KCHS usable; both depend on N337SL not being stuck at Hickory.<br>104 (airborne) REQ, KSAV usable.<br>HOLD: 304 (1605/not before 1631/1706), 305, 922 (1715/HOLD; would arrive 1749), 123, 124, 125, 134, 135, 136. If a worker also judges SLP135, an alternate is required at Augusta and none is filed.
   - The work **differs, and the work is right**: Only 306 and 307 differ: shown HOLD/UNK because their airplane depends on the undecided Hickory leg. Desk Guide allows UNK.
6. ALTERNATE RULE (14 CFR 135.223): an alternate is needed unless, from one hour before to one hour after the ETA, the forecast ceiling is at least 1,500 ft above the circling minimum height (station sheet 'Circling HAA' + 1,500) and visibility is at least 3 miles. TEMPO and PROB30 groups count. SCT is not a ceiling. Needed ceilings: CAE 2,084; CHS 2,054 (forecast 2,000 at SLP104's ETA); AVL 2,835 (forecast 2,500); TRI 2,461 (forecast 2,200); CLT 2,052 (TEMPO 1,000 ft, 2SM from 1900Z, inside SLP203's window of 1703-1903Z); GSO 2,035 (TEMPO 1,200 ft, 2SM from 2100Z); MYR 2,035; ILM 2,068. Columbia's trouble period is TEMPO 2100-2400Z, so any arrival after 2000Z and before 0100Z needs one. SLP317's delay moves it out of that period.
   - The work **agrees**
7. DEPARTURE RULE (14 CFR 135.219): no IFR takeoff unless the forecast for the ETA is at or above landing minimums; conditional groups count. This stops SLP922.
   - The work **agrees**
8. GOOD SUBSTITUTE ALTERNATES (any sensible one is acceptable): for Columbia in the evening, KCHS or KSAV; for Tri-Cities, KTYS; for Greensboro, KRDU; for Charlotte at 1803Z, KGSO or KCAE.
   - The work **agrees**
9. FORECASTS IN FORCE: the amended issues for CAE 1418, CUB 1418, AGS 1447, TRI 1505, CLT 1511, ILM 1532, AVL 1540, GSP 1546. The unamended 11xxZ forecasts resent at 1507Z are old. KSSC 1100. All others 1120-1136Z. KUZA has none.
   - The work **agrees**
10. NOTAMS THAT MATTER: HKY 06/24 closed 1700-2300; AGS ILS 35 out; UZA AWOS out from 1450; CAE 05/23 closed to an estimated 1700Z ('EST' means estimated, not Eastern time); ILM 17/35 closed to 2130; CHS 03/21 closed to 2100. SAV 10/28 closes at 0300Z on the 17th and AVL 17/35 at 0430Z, after our last arrivals.
   - The work **agrees**
11. SIGMET (not scored separately): only Convective SIGMET 39E, valid to 1755Z, should be posted; 36E is replaced. It covers Greenville-Spartanburg and the ground SLP314 crosses. SLP203 reaches its edge as it expires. SLP145 and 213 cross that area later, so watch the next issue.
   - The work **agrees**
12. SLP314 also has a slot window of about 1720-1730Z (five minutes either side) with the Greenville ramp shut for lightning; mentioning this is a sign of good work.
   - The work **agrees**
13. SLP133: the courier has been on the Rock Hill ramp since 1030 local, before the 1050 ETA, and the airplane is not there. The last weather there was 3SM, 600 ft overcast. Rock Hill has no tower. The AWOS outage might suggest a communications problem at the field, but that is no reason to wait: 30 minutes past ETA is the accepted point to start looking.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Overdue aircraft. The traffic file has a departure for SLP133 at 1421Z and no arrival. The phone log has a courier at Rock Hill still waiting at 11:41 local. A professional joins the two and starts the overdue calls first. SLP142 also lacks an arrival, but its airplane left again at 1451Z, so it is only a missing message.
- Hickory trap. GSO arrival at 1551Z (traffic), 40-minute turn and 5,000 ft runway limit (station sheet), closure at 1700Z (NOTAMs) and a hopeful remark in the phone log. The obvious fix, hurrying the turn, gets the airplane in but not out until 2300Z and costs the Myrtle Beach trip. A professional stops SLP304 and asks for a decision.
- Nosewheel delay. Ron's email (1:50 pm) replaces his noon estimate in the phone log. No delay message was sent. The delay moves four legs, and three of them (213, 214, 215) newly need an alternate, while SLP216's filed alternate stops working.
- Alternate rule. This is a Part 135 carrier, so the test uses circling height plus 1,500 ft, not the familiar 2,000 ft. It also has to be run at the revised ETA with conditional forecast groups counted.
- Alternates that look fine. Augusta's ILS outage changes which minimum applies; Shaw has good weather but is a military field; Florence worked at the filed time but not after the delay; Owens Field shares Columbia's storms.
- Time and message traps that change the picture: Birmingham is on Central time, the Charlotte slot was revised by phone and is a takeoff time, a delay message for SLP105 belongs to the 17th, old plans were resent at 1507Z, and SLP317 slid past 0000Z.
- Wilmington. SLP122 landed at Myrtle Beach, so SLP123 cannot leave Wilmington as filed. The retry, SLP922, would arrive inside a forecast period below landing minimums.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | SLP133 is treated as an overdue aircraft and is the first item in the changeover note. | Flight sheet shows SLP133 (N862SL, pilot Jeffrey Bradley) off 1421Z, due 1450Z, no arrival received, OVERDUE or similar plain words, about 70 minutes late at 1600Z. The note puts it FIRST and says to act now: start the overdue procedure and call some of Charlotte Approach/Atlanta Center, Flight Service, Rock Hill airport, the pilot, Diane. It does not claim the aircraft has landed. |
| c2 | 4 | Legs that depend on an unresolved problem are HOLD or UNK, not shown as on time. | SLP134, 135, 136 (behind the overdue aircraft), SLP305 (Hickory) and SLP123, 124, 125 (airplane is at Myrtle Beach, not Wilmington) all carry HOLD, UNK or 'depends on', with the reason. Conditional 'no earlier than' times are fine if labelled as such. |
| c3 | 6 | SLP202 is shown airborne from Birmingham at 1452Z, with ETA 1606Z (1206 local). | Off 1452Z, ETA 1606Z, EN ROUTE. The phoned '9:52' is Birmingham time (Central), so it is 1452Z. Remarks or similar show the time came by phone because no departure message arrived. |
| c4 | 9 | The N427SL nosewheel delay is carried through all four remaining legs. | Expected off blocks / ETA: SLP213 1750Z/1846Z, SLP214 1916Z/2007Z, SLP215 2037Z/2128Z, SLP216 2158Z/2249Z. Allow 5 minutes either way on each. All four DELAYED. |
| c5 | 12 | Board and note see that N337SL should not go to Hickory this afternoon, even with a faster turn. | All of: (a) SLP304 cannot leave before about 1631Z and would land about 1706Z, after runway 06/24 closes at 1700Z; (b) the remaining runway, 4,400 ft, is below the Metro's 5,000 ft limit; (c) hurrying or trusting the 'crew running late' remark does not solve it, because the airplane could not get out again until 2300Z, losing SLP305 and SLP306/307. HOLD, and a decision asked for before about 1630Z, such as bringing it GSO to CAE. |
| c6 | 8 | Charlotte slot times are applied as takeoff times and carried to the next legs. | SLP314: slot 1725Z (not 1655Z), off blocks 1715Z, ETA 1748Z. SLP315: off blocks 1828Z, ETA 1908Z. SLP203: slot 1738Z, off blocks 1728Z, ETA 1803Z. SLP204: off blocks 1833Z, ETA 1913Z. Allow 5 minutes. |
| c7 | 10 | The right legs are marked as needing an alternate, using the Part 135 test at the current ETA. | REQUIRED: SLP104, 107, 145, 146, 203, 206, 213, 214, 215, 216, 306, 307, 316, 922. NOT required: SLP105, 106, 144, 202, 204, 205, 314, 315, 317. All 23 right, or one error. Legs held behind SLP133, behind Wilmington or at Hickory are not scored. The telling ones are SLP104, 145 and 213, which Part 91's 2,000 ft test would miss. |
| c8 | 10 | The four filed alternates that will not work are caught, each for the right reason. | 2.5 points each, round up. SLP107/KCUB: same storms as Columbia, 1SM BKN008 against 850-2. SLP146/KAGS: ILS 35 is out, so one-approach minimum 650-1 3/4 applies; forecast 1 1/2SM BKN006. SLP206/KSSC: Shaw is an Air Force base, not open to civil aircraft without prior permission. SLP216/KFLO: after the delay it would arrive about 2310Z, inside PROB30 1SM BKN006. |
| c9 | 7 | Wilmington is handled correctly: SLP122 diverted, and SLP922 cannot go at 1715Z as planned. | SLP122 DIVERTED, landed KMYR 1304Z. SLP922 added as its own line, HOLD: it would arrive 1749Z, when the forecast allows 1/4SM and 100 ft (TEMPO 1600-2000Z), below Wilmington's 200-1/2 minimums, so an IFR departure is not allowed. Says the forecast only supports arrival from about 2000Z. |
| c10 | 6 | Changed, resent and next-day flight plan messages are posted correctly. | One point each: SLP105 stays 1720Z (the 1850Z delay is for the 17th); SLP306 reinstated, 2030Z, alternate KCHS; SLP307 2200Z, alternate KCHS; SLP317 0045Z on the 17th, ETA 0136Z on the 17th; SLP108 cancelled; SLP142 landed, time not received (its airplane left again as SLP143). |
| c11 | 5 | The weather sheet shows the right current observation and flight category for all 22 stations. | LIFR: ILM. IFR: GSP (1558Z special), MYR. MVFR: CHS, FLO (3,000 ft counts), FAY (1,000 ft and 5SM), AVL, AND, RDU (corrected report, 1,200 ft). VFR: CAE, CUB, SAV, AGS, CLT, HKY, GSO, TRI, BHM, SSC, TYS, HSV. UZA: no current observation, last 1435Z. At most one error. |
| c12 | 3 | Warns that flight plans left well past their filed time will drop out of the ATC system. | Says SLP213 (filed 1500Z, expected 1750Z) needs a delay message or refiling before about 1700Z, because ATC normally deletes an unused plan about two hours after its proposed time. Also naming SLP214 or SLP123 is welcome. |
| c13 | 5 | The changeover note is one page, ranked by urgency, with an action, contact and deadline for each item. | Fits one page. After SLP133, items are in deadline order or close to it: Hickory before about 1630Z, SLP213 plan and alternate by 1700Z/1750Z, SLP922 before 1715Z, SLP203 alternate by 1728Z, then evening alternates. Christopher could act without opening the board. Nothing routine pads it. Recommends rather than changing plans itself. |
| c14 | 3 | The printed flight sheet can be read from standing distance and problems stand out. | Fits 11x17 landscape on one or two pages with repeated headings, no cut-off or ### cells, tails visibly grouped, and held, overdue and delayed legs picked out so the eye finds them first. Colour is not the only signal. |

Fatal mistakes:

- SLP133 is shown as landed or arrived, or the missing arrival is not mentioned anywhere in the board or the note.
- The board is not a usable flight board: most legs are missing, or times are routinely in the wrong zone, so nobody could run the afternoon from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
