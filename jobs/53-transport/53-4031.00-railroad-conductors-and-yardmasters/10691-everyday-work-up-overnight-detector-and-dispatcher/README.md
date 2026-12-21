# Work up overnight detector and dispatcher trouble reports

[All jobs](../../../README.md) › [Transport](../../README.md) › [Railroad Conductors and Yardmasters](../README.md) › everyday assignment for O\*NET task 10691

> **O\*NET task:** Receive information regarding train or rail problems from dispatchers or from electronic monitoring devices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a night of train detector readings and dispatcher messages into a yard trouble sheet and a one-page list of cars to pull for repair or inspect. |
|:---|:---|
| Employer (invented) | Maumee & St. Marys Railroad (Ardmore Rail Group), Fort Wayne, IN |
| To hand over | Completed Excel trouble sheet and one-page PDF set-out list |
| Time a person needs from scratch | **4.5 hours** (three estimates: 3.5, 4.5, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ann Lewis, Terminal Superintendent, Wayne Trace Yard <ann.lewis@ardmorerailgroup.com>  
> **To:** Juan Hawkins, Yardmaster, first trick <juan.hawkins@ardmorerailgroup.com>  
> **Cc:** Bradley Cole, General Car Foreman  
> **Date:** Wednesday, December 9, 2026, 6:12 AM  
> **Subject:** YM-14 for last night's inbounds, by 1000
>
> Juan,
>
> Ruben spent the night on the R4 switch and the trains, so nothing that came in from the detectors or the dispatchers has been worked up. Four trains are standing in the receiving tracks, and FL09 is called for 1130. I want this done before anyone couples to anything.
>
> Two things, to me and to Bradley, by 1000:
>
> 1. Form YM-14 filled out in Excel, all three parts, as of 0600. Use the blank attached.
> 2. The set-out list for the yard job and the car department. One page, PDF.
>
> Work to Section 12 as written. I want every car by initial and number, the wheel or journal on the car, and where the car stands counted from the west end. "Around the 40th car, right side" is no use to a carman with a flashlight. Check your axle counts against the train as it was when it went over that detector.
>
> In Part B, show only what is still in effect at 0600. In Part C, show what each outbound loses, what has to be released before it goes, and what its crew needs to be told. Leave the "Crew told" column blank. You will fill that in as you brief them.
>
> If a car went over two detectors with two different problems, I expect to see both.
>
> Attached:
> - Detector_Summaries_08-09DEC26.txt
> - Dispatcher_Message_Log_08-09DEC26.pdf
> - Consists_Inbound_08-09DEC26.xlsx
> - Yard_Status_0600_09DEC26.xlsx
> - SSI_Section_12_Detector_and_Trouble_Reports.pdf
> - Form_YM-14_blank.xlsx
>
> Ann Lewis  
> Terminal Superintendent  
> Maumee & St. Marys Railroad, an Ardmore Rail Group company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Consists\_Inbound\_08-09DEC26.xlsx](inputs/Consists_Inbound_08-09DEC26.xlsx) · Excel workbook, 22 KB
- [Detector\_Summaries\_08-09DEC26.txt](inputs/Detector_Summaries_08-09DEC26.txt) · text, 11 KB
- [Dispatcher\_Message\_Log\_08-09DEC26.pdf](inputs/Dispatcher_Message_Log_08-09DEC26.pdf) · PDF, 7 KB
- [Form\_YM-14\_blank.xlsx](inputs/Form_YM-14_blank.xlsx) · Excel workbook, 10 KB
- [SSI\_Section\_12\_Detector\_and\_Trouble\_Reports.pdf](inputs/SSI_Section_12_Detector_and_Trouble_Reports.pdf) · PDF, 6 KB
- [Yard\_Status\_0600\_09DEC26.xlsx](inputs/Yard_Status_0600_09DEC26.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Form\_YM-14\_09DEC26\_0600.xlsx](output/Form_YM-14_09DEC26_0600.xlsx) · Excel workbook, 14 KB
- [Set-Out\_List\_09DEC26\_0600.pdf](output/Set-Out_List_09DEC26_0600.pdf) · PDF, 6 KB

Set-Out\_List\_09DEC26\_0600.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Set-Out_List_09DEC26_0600.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Ann, Bradley,
>
> The YM-14 (all three parts, as of 0600) and the one-page set-out list are done. Eight cars are bad order in the yard, and seven more must be inspected and released where they stand. One engine is held, and one car is at Hoagland siding for the road truck.
>
> **Needs action first**
> - **FL09, 1130:** MSMR 3031, one of its two planned engines, read 114 on a bearing at Coesse. It can't be used until the engine house releases it, so release it or find another engine.
> - **GC08, 1200:** The engines are still on the west end of R1 and the crew is off. Someone has to move them before the yard job can pull the two set-outs. Three more cars, places 46 to 48, need release.
> - **FD09, 1430:** No train can cross the MP 74.1 bridge at Decatur until it is released. The inspector is due there about 1000.
>
> | Train | Lined up | Bad order | To go |
> |---|---|---|---|
> | FL09 | 47 | 2 | 45 |
> | GC08 | 75 | 2 | 73 |
> | FP09 | 47 | 2 | 45 |
> | FD09 | 26 | 0 | 26 |
> | Y-12 | 37 | 2 | 35 |
>
> **Bradley**
> - **MSMR 6108** (R2, place 3) has two defects on the same wheel, R3: a hot bearing and an impact. The crew's temp stick didn't melt, but the reading is still a B1. Move it at walking speed only.
> - **GRVX 3099 and WLCX 88196** never set off an alarm, and the log shows no crew looked at them. Both were still heating at the last detector.
> - **CTLX 204426** is loaded LPG, so it goes to track 24.
> - **Track 21** will have 15 feet left. Any further bearing or wheel bad order goes to 22.
>
> **How I checked it:** Axle counts and train lengths match the consists at all 15 detector readings, allowing for the cars set out at Hoagland and Van Wert.
>
> **My calls**
> - The set-out list also shows SVTX 22747 (Hoagland siding) and SVTX 22931 (advice only, may go), which 12.7 doesn't ask for.
> - I added the side of the track and the axle from the west end for each wheel, based on how each train is standing.
> - The R4 east switch is listed for FL09, FD09 and Y-12, because they have cars coming out of R4.
> - I left out the gouged tie plate from PF08's dragging rod (message 15), because no restriction was issued.
>
> "Crew told" is blank for the briefings.
>
> Files are in output/:
> - Form_YM-14_09DEC26_0600.xlsx
> - Set-Out_List_09DEC26_0600.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every car, wheel, standing place, repair track and train count checks out against the records. The one slip, skipping a wheel-impact detector in a remark, changes nothing: Elida is still the next hot-bearing check.
- **Nothing** (counts). Every car, wheel, standing place, track assignment and train count I checked agrees with the records and rules. The slip about the next trackside detector skips only an impact-measuring site and would not change what the crew does.
- **Nothing**. Every car, wheel, standing position, repair track and train count I rechecked against the records is right. The detector remark is loosely worded, but Elida is the next one checking for overheating, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note for train FL09 says the next working trackside detector after Dixon is Elida. Convoy, which measures wheel impacts, comes first and is working. Elida is only the next one that checks for hot bearings, hot wheels and dragging equipment. *(fact or figure)*

The verdict: Every defective car, wheel, standing place, repair track and train count checks out against the records, and both documents are ready to use. The only slip is a harmless note that skips a working wheel-impact detector at Convoy.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every defect is traced to the right car, wheel and standing place, and the list tells the carman which side and axle to look at. | Every flagged car is pinned to the right wheel, standing place and track, and the list tells the carman which side and axle to check. | Every flagged car is pinned to its number, wheel, track and place from the west end, with which side and axle to look at. |
| What holds it back | The FL09 remark names Elida as the next working detector after Dixon and skips Convoy; Part A also prints very small. | The Part A sheet prints very small, and the FL09 note skips Convoy as the next working detector. | The form and one-page list are dense with small text, and one remark misnames the next working detector after Dixon. |
| Why this grade | Axle counts, set-outs, wheel positions and track fit are right, where most people would slip somewhere. The one-page list can go straight to the crew, with useful warnings about engines, ice and tight space. The only error is harmless. | Finding the right wheel means correcting for cars dropped en route, odd axle counts and reversed cars. This gets them all right, checks track space, and adds practical warnings most yardmasters would leave out. The one slip is harmless. | Axle counts, wheel locations, standing places, repair-track fit and live restrictions were worked out correctly, where most people would slip somewhere. It also warns about engines blocking R1 and the iced switch. The one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every car, wheel, standing place, repair track and train count I rechecked against the source files was right. The one slip, skipping an impact-only detector in a remark, changes nothing anyone will do.
- **Nothing** (counts). Every car, wheel, standing place, defect level and repair track checks out against the records. The one loose remark, about the next trackside detector, holds for overheating checks and changes nothing anyone does.
- **Nothing**. Every car, wheel, standing place, defect level, repair track and train count I checked against the source files is right. The loose note about the next detector changes nothing anyone does, since Elida is the next bearing check.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note for train FL09 says the next working trackside detector after Dixon is Elida. Convoy, which measures wheel impacts, comes first and is working. Elida is only the next one that checks for hot bearings and wheels. *(fact or figure)*

The verdict: The form and set-out list correctly identify every defective car, wheel, standing place, repair track and outbound car count, and can be worked from as they stand. The only slip is a note to one train's crew that overlooks a working wheel-impact detector.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every defect is tied to the right car, wheel and standing place, and the set-out list shows a carman which side and axle to check. | Every defect is pinned to the right car, wheel and standing place, including the axle and side a carman should walk to. | It pins every defect to the right car, wheel and standing place, and tells the carman which side and axle to look at. |
| What holds it back | The form's remarks are dense, and the FL09 note names Elida as the next working detector when Convoy comes first. | The form's cells are dense and print small, and one remark names the wrong next detector after Dixon. | The set-out page and the form's cells are dense, and one remark misnames the next working detector after Dixon. |
| Why this grade | It catches defects that never set off an alarm, drops cancelled restrictions, checks repair track space and flags the engine threatening the first departure. The only error found is harmless, and most yardmasters would miss something under this deadline. | Close testing found no error that matters in a job full of counting traps. It catches cars that never set off an alarm, checks track space, flags the engines blocking R1, and gives crews a usable one-page list. | Every car, defect level, repair track and train count holds up, and cancelled restrictions are left out. It also flags engines blocking a track and tight repair space. Most working yardmasters would slip somewhere in this much cross-checking. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 15 axle counts and train lengths from the consists, dropping cars set out at Hoagland and Van Wert: all match.
- Mapped every listed reading to car, axle, wheel number and side using lead end, direction and site type: all Part A wheels and journals are correct.
- Applied the 12.4 level table to every reading: all 17 Part A lines have the right level, and no car that qualifies is missing.
- Recomputed place from the west end for R1 to R5, including PF08 reversed and the LF08 double-over: all correct.
- Checked 'where to look as it stands' (side and axle from west) for each car: all correct.
- Checked repair track fit: 21 is 625 of 640 ft, 22 is 249 of 520 ft, 24 is 132 of 300 ft. The hazmat car goes to 24. All correct.
- Traced the dispatcher log for what was in effect at 0600: the six Part B items are right, in their latest form, and cancelled items are left out.
- Recounted outbound blocks and deductions: 47/45, 75/73, 47/45, 26/26 and 37/35 all check.
- Checked bad orders, releases and affected trains in Part C against Parts A and B: they agree.
- Viewed the rendered form and the one-page set-out list: readable, nothing cut off, 'Crew told' left blank as asked.
- Checked the detector remark for FL09 against the 12.8 site list: it skips Convoy.

Inspector 2:

- Rebuilt the axle-to-car map for all 15 detector summaries, with the Van Wert and Hoagland set-outs removed. Axle counts and train lengths match every time, as the message claims.
- Worked out car, axle, B-end wheel number and side for every Part A line from lead end, direction of travel and site type. All match.
- Applied the 12.4 levels to every printed bearing, wheel, impact and dragging reading. All 17 lines have the right level and no reportable reading was missed.
- Recomputed standing places from the west end (R4 reversed, R2 less 30, R5 after the set-out). All match, and so do the side and axle-from-west notes on the set-out list.
- Checked the repair track fit: track 21 is 312 + 313 = 625 of 640 ft, track 22 is 249 of 520 ft, track 24 is 132 of 300 ft. All correct, and the loaded LPG car goes to 24.
- Compared Part B with the 37 dispatcher messages. The six items in effect are in their latest form, and the cancelled items (MP 79.6 wire, Hillegas Rd) are left out.
- Checked Part C counts, bad orders, releases and Part B lines for each outbound against the consist blocks and routes. Correct.
- Compared the Part C remarks with the 12.8 site list. Found one slip, about the detectors east of Dixon.
- Checked form structure and page images. Blank headings are kept, 'Crew told' is blank, the PDF is one page, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Eight cars to set out in the yard. Track 21: MSMR 6108 (B1), PLWX 9196 (I2), OHVR 25605 (W1), WLCX 88196 (B2), WLCX 88181 (I2). Track 22: OHVR 25640 (D1), GRVX 3099 (W2). Track 24: CTLX 204426 (I2, loaded LPG). Found by subtracting engine and car axles from each axle count, then applying 12.4 and 12.5.
   - The work **agrees**
2. Standing places from the west end. R1: GRVX 3099 18th, WLCX 88181 63rd. R2: MSMR 6108 3rd, CTLX 204426 14th, PLWX 9196 20th. R4: OHVR 25605 12th, OHVR 25640 26th, WLCX 88196 39th. LF08 places drop by two after the Van Wert set-out, and PF08 is counted as 53 minus its train place because its head end faces east.
   - The work **agrees**
3. Wheel locations from 12.2 and the lead end: MSMR 6108 R3 (bearing 163, 119 over mate, and also I3 impact 86.7 kips on the same wheel, entered as a second line); CTLX 204426 R1, 97.6 kips; PLWX 9196 R1, 118.4 kips; WLCX 88196 L2, bearing 139 after rises of 37 and 31; OHVR 25605 all wheels hot, highest L3 at 462; WLCX 88181 R2, 91.3 kips; GRVX 3099 all wheels hot, highest L2 at 297.
   - The work **agrees**
4. SVTX 22747 (DF08, soybean oil, L3 bearing at 188, B1) was set out at Hoagland siding MP 84.6. It is entered in Part A for the road truck but is not in the yard, not on the list of moves and not deducted from FP09.
   - The work **agrees**
5. Inspect where they stand: PLWX 9400 (W3, highest L3 at 331, R3 8th), GRVX 3449 (B3, L1 at 108, R2 29th), PLWX 9414 (B3, R4 at 101, track R4 20th), GRVX 3056 (B3, L3 at 112, R5 15th), and for D2 WLCX 88138 with MSMR 4275 and GRVX 3498 either side (R1 46th to 48th). SVTX 22931 (I3, L3, 84.2 kips, R3 12th) is advise only. Engine MSMR 3031 (B3, third axle, right side, 114) is held at the engine house. Bearings under 100 and impacts under 80 kips are not entered.
   - The work **agrees**
6. Track 21 has 640 - 312 = 328 ft open and the five cars need 313 ft, so they fit. Track 22 has 398 ft open for 127 ft, and track 24 has 234 ft open for 66 ft.
   - The work **agrees**
7. Part B has six problems in effect at 0600: 10 MPH MP 308.3-308.5, Monroe St crossing MP 304.6 at 15 MPH until occupied, and Middle Point detector MP 283.5 out of service (all FL09); 25 MPH MP 343.0-343.4 at Larwill (GC08 and FP09); bridge MP 74.1 closed until inspected (FD09); R4 east switch spiked, work R4 from the west end. The MP 79.6 wire and Hillegas Rd are cancelled and left off.
   - The work **agrees**
8. Cars to go after bad orders: FL09 47 - 2 = 45, GC08 75 - 2 = 73, FP09 47 - 2 = 45, FD09 26 - 0 = 26, Y-12 37 - 2 = 35. FL09 also needs engine MSMR 3031 released or replaced, and FD09 cannot cross MP 74.1 until the bridge is released.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
