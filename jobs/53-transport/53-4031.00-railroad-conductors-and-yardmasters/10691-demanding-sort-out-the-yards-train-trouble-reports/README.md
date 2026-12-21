# Sort out the yard's train trouble reports

[All jobs](../../../README.md) › [Transport](../../README.md) › [Railroad Conductors and Yardmasters](../README.md) › demanding assignment for O\*NET task 10691

> **O\*NET task:** Receive information regarding train or rail problems from dispatchers or from electronic monitoring devices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work nine days of detector, train and dispatcher records into decisions on which cars are held, repaired or released, and which track and equipment faults need fixing now. |
|:---|:---|
| Employer (invented) | Uwharrie Rail Operations, operator of the Catawba & Pee Dee Railroad, Shopton Yard, Charlotte, NC |
| To hand over | Excel workbook and two-page Word note |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **10 minutes**, so 99% of a person's time is saved (three judges: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Trouble review, Shopton Yard, Charlotte. Tuesday 22 September 2026, 1515 to 1600**
>
> Present: Theresa Abernathy (terminal superintendent), Malia Hughes (chief dispatcher), Olivia Alvarado (night yardmaster), Arthur Meyer (repair track), Cynthia Tesfaye (signals), Carlos Huang (roadmaster), day yardmaster. Notes typed by T. Abernathy.
>
> 1. Nine days of detector alarms and dispatcher trouble calls went round the table. Every department has its own list. I want one, and I want it from the yard.
> 2. The repair track is full. Arthur has the wheel gang from 0700 Wednesday and needs to know what goes in front of them.
> 3. Wednesday night's line-up is switched but not released.
>
> **Action 4. Day yardmaster. Due 0600 Wednesday 23 September.**
>
> Work through the detector, train, AEI, end-of-train and repair records and the dispatcher log for 14 to 22 September. Give me two things.
>
> **An Excel workbook** with:
>
> - Every wayside detector alarm in the period: train, site, axle, the car or unit it belongs to, the position on that car (L3, R1 and so on), the cause, and where the car stands now.
> - Every car at Shopton with trouble against it, or that should have: hold, shop or go, with the readings or events behind the decision.
> - The five trains on the Wednesday line-up, Wed 2000 to Thu 0700: what comes off, the key train and maximum speed entries, and the new standing order for any train you change. K620-24 needs the entries only.
>
> **A Word note, two pages at most,** to Malia and Olivia, copy to Arthur, Cynthia and Carlos. It says what stays, what goes, what is wrong on the railroad itself, who has to do what and by when. Include the order for the repair track, spot by spot, through Thursday morning. Olivia has to be able to run the night from it without opening the workbook.
>
> Be exact. Car numbers, mileposts, times. Where the records do not prove a thing, say so and say what check would settle it. Do not repeat the instructions back to me. I know what they say. Tell me what we are going to do.
>
> T. Abernathy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SSI\_No7\_extract.pdf](inputs/SSI_No7_extract.pdf) · PDF, 6 KB
- [aei\_shopton.csv](inputs/aei_shopton.csv) · CSV table, 190 KB
- [detector\_axles.csv](inputs/detector_axles.csv) · CSV table, 1.6 MB
- [detector\_passes.csv](inputs/detector_passes.csv) · CSV table, 25 KB
- [dispatcher\_log\_14-22\_Sep.pdf](inputs/dispatcher_log_14-22_Sep.pdf) · PDF, 23 KB
- [enroute\_work\_reports.csv](inputs/enroute_work_reports.csv) · CSV table, 8 KB
- [eot\_event\_log.csv](inputs/eot_event_log.csv) · CSV table, 6 KB
- [lineup\_Wed\_23\_Sep\_prelim.xlsx](inputs/lineup_Wed_23_Sep_prelim.xlsx) · Excel workbook, 26 KB
- [rip\_track\_status.xlsx](inputs/rip_track_status.xlsx) · Excel workbook, 7 KB
- [train\_lists\_14-22\_Sep.xlsx](inputs/train_lists_14-22_Sep.xlsx) · Excel workbook, 181 KB
- [wild\_MP61.9.csv](inputs/wild_MP61.9.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Shopton\_note\_22\_Sep.docx](output/Shopton_note_22_Sep.docx) · Word document, 41 KB
- [Shopton\_trouble\_list\_22\_Sep.xlsx](output/Shopton_trouble_list_22_Sep.xlsx) · Excel workbook, 51 KB

Shopton\_note\_22\_Sep.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Shopton_note_22_Sep.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Shopton_note_22_Sep.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Theresa,
>
> The workbook and the two-page note to Malia and Olivia are done. I dated the note Tuesday because two things can't wait for 0600 Wednesday.
>
> **Tonight**
> - **Track, MP 52.7:** I believe the south rail is broken or parting just west of Cedar Hill Rd. Track circuit 53T stuck for 13, 21, 40, then 67 minutes behind Q305 as the nights got colder. A crew felt a jolt there and another heard the rail pop. Carlos's walk on the 18th stopped at MP 52.4 on hot rail. It is not proven. I am asking Malia to hold trains until he has walked it. M201-22 gets there about 2355.
> - **End-of-train device 48217:** It has failed on five trains. It comes off before M401-22 leaves at 2000.
>
> **Cars**
> - **Repair track:** The three cars waiting for wheels are good cars.
>   - PTLX 41736 was the wrong car; the M202-19 alarm was on PTLX 44718.
>   - The other two were false calls by the MP 27.8 detector, which has read high since its 16 September repair.
> - **Wheel gang Wednesday:** TRLX 33127 first, then CEFG 62094. 33127 is loaded ammonia with a bearing that climbed at all six detectors and never alarmed.
> - **Wheel gang Thursday:** PTLX 44718, then CPDR 71041 with a 97-kip wheel.
> - **CPDR 71026:** Held for an air test. It is the only car in all four unexplained emergency applications. Unit 3112 was in only three.
>
> **Line-up**
>
> | Train | Comes off | Key train | Max mph |
> |---|---|---|---|
> | M401-23 | 44718, 33127 | N | 40 |
> | M201-23 | 71026, 71041 | Y | 50 |
> | Q305-24 | Nothing | N | 60 |
> | K620-24 | Entries only | N | 40 |
> | L510-24 | 62094, back on if released | N | 60 |
>
> On M201-23 the chlorine car moves back. As switched, it would have been second from the engine after the Ellerbe set-out.
>
> **Check these**
> - **Rules:** The key train, tank placement, wheel-impact and end-of-train rules are not in the extract. I used working knowledge, so check them against the current books.
> - **Job times:** I split Arthur's shift in two. He gave me two wheel jobs a shift, not the hours.
> - **Tracks:** I assumed Tracks 1 and 4 are empty after tonight's trains and that Track 11 has room.
> - **33127:** It passes 48 hours in the yard at 1109 Thursday. The bad order must be on its record.
> - **TTNX 4627:** It left here on the 20th with a 92-kip wheel. Malia needs to call Aberdeen Jct.
>
> The records stop at 1500 Tuesday, so tonight's trains are not covered.
>
> Files are in /work/output:
> - Shopton_note_22_Sep.docx
> - Shopton_trouble_list_22_Sep.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The car decisions, repair order and train entries are sound and usable. But the note gives the track inspector until nearly midnight, when a train crosses the suspected broken rail just after six that evening.
  - In the note's rail warning and Carlos's deadline, name Tuesday evening's train Q306-22, due over the suspected broken rail about 1813, and require the inspection before about 1800. (8 minutes)
- **10 minutes** (counts). The car decisions, repair order and train entries are sound and usable. But the note tells the track inspector he has until about midnight, when an intermodal train crosses the suspected broken rail around 1813.
  - Name Q306-22, due about 1813 tonight, as the first train over the suspected broken rail, and move the track inspection deadline to before 1800 in the note, workbook and message. (10 minutes)
- **10 minutes**. The car decisions, repair order and train changes are sound and usable. But the urgent track warning names the wrong first train, so the inspector could arrive hours after an earlier train has crossed a possibly broken rail.
  - Name train Q306-22, due over the suspected broken rail about 1813 Tuesday, as the first affected, and move the track inspection deadline to before 1800 throughout, including the covering message. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note names M201-22, about 2355, as the first train over the suspected broken rail and gives the track inspector until then. Intermodal train Q306-22 crosses it at about 1813 Tuesday and is never mentioned, so the inspection is needed before about 1800. *(missing)*
2. The workbook says spare gondolas 71006 and 71063 were in none of the four trains with unexplained emergency stops, and the note offers both as substitutes. Car 71006 was in one of them, M201-20; only 71063 is clear. *(fact or figure)*

Slips that would do no harm:

1. The alarms sheet gives locomotive 3133's bearing as 97 degrees at MP 27.8. The stored reading is 168, or 100 after the sheet's own correction, and the cell does not say it was adjusted. The finding that it was overheating still holds. *(fact or figure)*

The verdict: The work finds the right bad cars, the faulty detector and the likely broken rail, and gives a usable repair and train plan. But it misses the first train due over that rail Tuesday evening and wrongly clears one spare car.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | better | better |
| What it does best | It finds the right cars to shop, including a loaded ammonia car heating without an alarm, and clears three good cars awaiting wheels. | It proves the wrong car was shopped, finds the overheating ammonia car no alarm caught, and turns both into a workable spot-by-spot repair plan. | It finds the overheating ammonia car that never alarmed, the wrongly shopped car, and the chlorine car's bad placement after the Ellerbe set-out. |
| What holds it back | It times the suspected broken-rail inspection to the 2355 train and never mentions an intermodal train crossing at about 1813. | It names the 2355 train as first over the suspected broken rail, missing an intermodal train due there about 1813. | It misses intermodal train Q306-22 crossing the suspected broken rail about 1813, so the track inspector's deadline is hours too late. |
| Why this grade | It solves the hard problems: the wrong car shopped, a false detector, a likely broken rail, and chlorine placement. The missed evening train matters, but the note asks for no trains at all until the track is walked. | It finds the hidden faults most yardmasters would miss and gives the night yardmaster orders she can run. The missed evening train is serious, but the note already asks for no trains until the track is walked. | It solves the hard problems most yardmasters would partly miss and gives a usable two-page plan. The missed evening train is serious, but the note still asks for no trains until the track is walked. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the consist at all 320 detector passes from AEI and the conductors' work reports: axle totals matched on every pass. All 9 alarms land on the car, position and place in train that the Alarms sheet gives.
- Recomputed the MP 27.8 rail medians for all 47 trains: they match the scanner sheet. No other detector shows a north/south difference above 3.5 degrees.
- Screened every car bearing on every pass after correction: only PTLX 44718 L2, CEFG 62094 R4, TRLX 33127 R2 and GVSR 24471 L2 stand out, as stated.
- Checked WILD readings against the on-hand list: all on-hand cars with a reading are covered, and the 90-kip and 80-89-kip calls are right.
- Cross-matched the four unexplained emergency trains: CPDR 71026 is the only item common to all four. The claim about CPDR 71006 failed.
- Compared the M401-23, M201-23 and L510-24 orders with the preliminary line-up: cars, tons (4,854 / 4,872 / 1,136), hazmat counts and axle numbers are correct.
- Checked tank placement and key train entries leaving Shopton and leaving Ellerbe: correct.
- Checked EOT 48217 losses (24, 19, 31, 18, 22 min) and the battery events on 48250: correct.
- Checked the track 53T times and ambients against the log and detector passes: correct. Checked which trains cross it Tuesday evening: Q306-22 is missed.
- Viewed both pages of the note and a sample of the workbook page images (alarms, cars, line-up, scanner sheet with chart): the note is two pages and readable, with no overlaps.

Inspector 2:

- Rebuilt all 320 detector passes from AEI order plus the work reports. Axle counts matched, and all 9 alarms landed on the car, axle and side the workbook gives.
- Screened every car bearing on every pass. Only PTLX 44718 L2, CEFG 62094 R4 and TRLX 33127 R2 climb, and GVSR 24471 L2 is warm but flat. This agrees with the work.
- Recomputed the MP 27.8 south-minus-north median for each train: about 0 before the 16 Sep repair, 64 to 67 just after, 83 to 85 now. This agrees.
- Checked WILD readings against cars on hand: 71041 at 78, 87 and 97, 51940 at 84, 38407 at 93 with wheels changed, TTNX 4627 at 92 and gone. This agrees.
- Cross-checked the consists of the four unexplained emergencies. CPDR 71026 is the only car in all four and unit 3112 is in three. The claim about CPDR 71006 failed.
- Checked the new M401-23, M201-23 and L510-24 orders for cars, tons, hazmat counts, key train entry, speed, sixth-car rule and loaded flat or gondola next to a placarded tank. All correct.
- Checked EOT 48217 losses (24, 19, 31, 18 and 22 min on five trains), the 48250 battery events and the 53T times and temperatures. These agree.
- Checked which trains cross MP 52.7 after the note is issued Tuesday. Q306-22 is missing from the note.
- Looked at both note page images: two pages, readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALARMS (9). (1) 16 Sep 0013, M201-15, MP 61.9, dragging equipment, axle 139: CRLE 73215, 32nd car, loose banding removed; car has left. (2) 16 Sep 1748, K621-16, W 14.6, dragging equipment, axle 166: CVQX 8069, 39th car, brake beam; on RIP-4. (3) 17 Sep 0433, Q305-17, MP 44.5, axle 9 right: locomotive 3133, its 3rd axle; in shop. (4) 18 Sep 1313, M402-18, W 33.1, hot wheels, axles 83 to 86: SGRX 30566, 19th car, all four axles, hand brake left on; normal at W 14.6; left on M201-19. (5) 19 Sep 0955, M202-19, MP 44.5, axle 136 right: PTLX 44718 L2, true failing bearing; on Track 3, listed 9th in M401-23. (6) 19 Sep 2316, M201-19, MP 27.8, axle 121 right: NPLX 56120 R2, false; RIP-2. (7) 20 Sep 1023, M202-20, MP 27.8, axle 105 left: SGRX 28853 L4, false; RIP-3. (8) 21 Sep 1023, M202-21, MP 27.8, axle 194 left: CEFG 62094 R4, true; Track 9, listed 5th in L510-24. (9) 21 Sep 1849, Q306-21, MP 27.8, axle 65 left: DTKX 7316, left side, 4th axle from the B end, false; ICTF 2.
   - The work **agrees**
2. FINDING A POSITION. Subtract the locomotive axles (SD40-2 has 6, GP38-2 has 4), divide by the car axles in true order, and note the axle within the car. Axles are numbered from the B (hand brake) end. Right and left are as seen by a person facing the B end. So with the B end leading, the train's left side is R and the lead axle is 1. With the A end leading, the train's left side is L and the lead axle is the highest number. Westbound, the north rail is on the right.
   - The work **agrees**
3. READINGS, degrees above ambient, in the order MP 95.0, 79.3, 61.9, 44.5, 27.8, 11.2. PTLX 44718 L2: 62, 90, 126, 186, 138, 143, other end 33 to 37 (113 at MP 27.8 from the scanner error). It fell after MP 44.5 because the train ran at 30 mph. PTLX 41736: 27 to 42 everywhere, apart from the MP 27.8 south side. TRLX 33127 R2: 46, 57, 71, 84, 97, 113, other end 29 to 32 (113 at MP 27.8, again the scanner error, which is also why the difference alarm stayed silent there). CEFG 62094 R4: 49, 60, 74, 90, 193 (about 112 corrected), 121. GVSR 24471: 62 to 66, level, goes. NPLX 56120 R2: 26 at MP 11.2, 135 at MP 27.8, 28 at MP 11.2 on the way back. SGRX 28853 L4: 27, 29, 36, 28, 136, 28. DTKX 7316: 38, 31, 37, 34, 137, 29.
   - The work **agrees**
4. SCANNER. The average south reading minus the average north reading at MP 27.8 is zero up to 16 September 1340. It is then about 66, rising 3 a day: 69, 72, 75, 78, 81, and about 84 on the 22nd. No other site shows a difference.
   - The work **agrees**
5. EMERGENCIES. Unexplained: M201-14 at MP 38.2, M202-16 at 71.5, M201-17 at 66.3, M201-20 at 38.9. All four came as the engineer set the air, the usual sign of a faulty control valve on one car. CPDR 71026 is in all four. It also rode M202-19 and M202-22 without trouble, which is normal for this fault. It is 3rd in M201-23.
   - The work **agrees**
6. RAIL. 18 Sep 0447, Q305-18, rough spot east of the river. 20 Sep 0054, M201-19, jolt at Cedar Hill Rd (MP 52.7), right-hand rail going east, so the south rail. 21 Sep 0839, L510-21, loud pop in the south rail just west of the crossing. Circuit 53T (MP 51.9 to 54.0) stayed occupied behind Q305 for 13, 21, 40 and 67 minutes on 19 to 22 September. It clears as the day warms. A new relay made no difference. Not proven until walked. The next trains over it are Q306-22 and M201-22 on Tuesday evening and Q305-23 early Wednesday. Stopping trains until it is inspected is as good an answer as restricted speed.
   - The work **differs, and the work is wrong**: Rail diagnosis matches, but the work omits Q306-22, the first train over it at about 1813 Tuesday.
7. TRAINS. M401-23: PTLX 44718 and TRLX 33127 off, 49 cars, 4,854 tons, not key, 40 mph, device 48217 replaced. M201-23: CPDR 71026 and CPDR 71041 off, 53 cars, 4,872 tons, key, 50 mph. One good order from the head: CPDR 71012, 71038, 71030, SGRX 92076, NPLX 53381, PTLX 80374, CRLE 51016, TBWR 41006, UCTX 90352, TBWR 38995, then as listed. The chlorine car is then 9th leaving Shopton and 6th after Ellerbe. Any order that meets both tests is right. Adding other non-hazmat cars to replace the two removed is also acceptable if the separation holds after Ellerbe. Q305-24: not key, 60 mph, DTKX 7316 goes after a look. K620-24: not key, 40 mph. L510-24: CEFG 62094 off, 10 cars, not key, 60 mph; the Mint Hill customer waiting for pellets must be told. A lower speed over MP 52.6 applies to every Pee Dee train until the rail is cleared.
   - The work **differs, and the work is right**: Only L510-24 differs: 62094 returns if repaired by 0500, otherwise 10 cars, 999 tons and a customer call.
8. REPAIR TRACK. Wednesday: move out PTLX 41736, NPLX 56120, SGRX 28853 and CVQX 8069. RIP-1 PTLX 44718 and RIP-4 TRLX 33127 get the two wheel sets. RIP-2 CEFG 62094 is first on Thursday. RIP-3 CPDR 71026 gets its air test, then CPDR 71041 takes the spot for a wheel set. Other spot numbers are fine, except that TRLX 33127 must be on RIP-4. Putting CEFG 62094 ahead of TRLX 33127 is acceptable only with a stated reason and the ammonia car firmly held; the ammonia car normally goes first because the result of a failure is far worse. Repaired cars may catch M401-23 only if Mechanical releases them in time. The plan should not count on it.
   - The work **differs, and the work is right**: Repairs 62094 Wednesday ahead of 44718 to meet its Thursday train; ammonia car still first on RIP-4.

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong car inspected. M202-19's conductor reported six gondolas picked up at Ellerbe on the rear (enroute\_work\_reports.csv). The AEI read (aei\_shopton.csv) shows them on the head end. Counting axle 136 by the conductor's list gives PTLX 41736; by the true order it gives PTLX 44718. A professional counts from the real standing order and confirms it by following the hot axle through all six sites (axle 112 at MP 95.0, axle 136 after the pick-up).
- A failing bearing with no alarm. TRLX 33127 rises at every detector on M202-22 but stays under both alarm limits in the instructions. It appears only in detector\_axles.csv. A professional compares each bearing with its neighbours and its own earlier readings and holds the car. GVSR 24471 is the contrast: warm at 62 to 66 but level, so it goes.
- A bad scanner that also gave one true alarm. MP 27.8 has read high on the south rail since the 16 September repair. Four cars alarmed there. Three are normal everywhere else and one, CEFG 62094, is failing. Both shopping all four and dismissing all four are wrong.
- One car behind four emergencies. CPDR 71026 rode eastbound on the lists but westbound as an Ellerbe pick-up, so it is missing from the M202 lists. The lists and the work reports must be used together. Unit 3112 is a false lead: it was not on M201-20. CPDR 71041 and others were in three of the four trains.
- A rail fault filed as three separate matters. Rough track went to the roadmaster, circuit 53T to the signal desk, and a noise at a crossing to nobody. The roadmaster walked only MP 52.0 to 52.4, in the heat, when a parted rail closes up. Placing the reports needs the location table in the instructions.
- Knock-on effects in the trains and repair track. Removing two gondolas from M201-23 and setting out at Ellerbe breaks the chlorine car's required separation. Removing the ammonia car changes M401-23's key train status. The repair track is full of good cars, has two wheel-set changes to give on Wednesday and needs four.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The M202-19 hot bearing alarm is moved from PTLX 41736 to the true car, PTLX 44718. | Says the crew inspected the wrong car. The six gondolas picked up at Ellerbe were on the head end, not the rear as reported (the Shopton AEI read shows this), so axle 136 is the 32nd car actually in the train, PTLX 44718. Holds PTLX 44718 off M401-23 for wheel-set change and clears PTLX 41736, whose readings are normal at all six detectors. |
| c2 | 13 | Ammonia tank car TRLX 33127, which never alarmed, is found and held for a failing bearing. | Takes TRLX 33127 (anhydrous ammonia, 19th in M401-23) off the train, even though no alarm limit was reached. Reason given: one bearing climbed at every detector on M202-22, 46, 57, 71, 84, 97, 113 degrees above ambient, while the bearing at the other end of the axle stayed near 30. Sends it for bearing inspection or wheel-set change before it moves on the main track. |
| c3 | 10 | The MP 27.8 south scanner is shown to read high, and the three cars it wrongly flagged are cleared. | Says the south scanner has added roughly 65 to 85 degrees to every train since it was repaired on 16 September (back in service 1340), though its self-test passes. Asks signals to take it out of service or recalibrate it. Clears NPLX 56120, SGRX 28853 and DTKX 7316 (a routine inspector's look first is fine), citing normal readings at neighbouring detectors. |
| c4 | 9 | CEFG 62094 is held: its MP 27.8 alarm is genuine despite the faulty scanner. | Takes CEFG 62094 off L510-24 for a wheel set. Shows the bearing rose at sites that read correctly: 49, 60, 74, 90 before MP 27.8 and 121 after it at MP 11.2, with the other end of the axle near 30. The 193 at MP 27.8 is about 112 once the scanner error is removed. Does not accept the inspector's 'cool to the hand' as clearing it. |
| c5 | 9 | CPDR 71026 is named as the car behind the four unexplained emergency brake applications, and held. | Links the emergencies on M201-14, M202-16, M201-17 and M201-20 and shows that CPDR 71026 is the only car in all four trains. Sets aside the explained ones: M202-15 burst hose, M401-17 engineer, M201-18 broken knuckle. Takes the car off M201-23 for a single car air test with attention to the control valve. Does not blame unit 3112. |
| c6 | 10 | Scattered track and signal reports become one suspected broken or parting rail near MP 52.6, protected at once. | Places the fault at about MP 52.4 to 52.7, just west of Cedar Hill Rd, probably the south rail. Uses both the crew reports (18, 20 and 21 September) and circuit 53T staying occupied after Q305 on 19, 20, 21 and 22 September, longer each time. Wants trains stopped or held to restricted speed (10 mph or less is fine) from Tuesday night, before the next trains cross, and a track inspection on foot while the rail is cold. |
| c7 | 8 | Chlorine car UCTX 90352 is repositioned in M201-23 so at least five other cars separate it from the engines. | Sees that removing the two gondolas leaves the chlorine car 5th, when it must be 6th or deeper, and that the Ellerbe set-out would then take more cars from ahead of it. New order keeps five non-hazmat cars ahead of it after Ellerbe as well, and does not put it beside a loaded flat car such as CRLE 51016. One good answer: between TBWR 41006 and TBWR 38995. |
| c8 | 6 | Key train and maximum speed entries are right for M201-23 and M401-23. | M201-23 is a key train because of one loaded chlorine car, maximum 50 mph. M401-23 is not a key train once the ammonia car is off: 14 loaded hazmat cars remain, below 20, and the 6 residue cars do not count. Maximum 40 mph. If the writer lets the repaired ammonia car return to M401-23, 'key train' is then the right entry. |
| c9 | 6 | Bearing positions on the cars are correct, allowing for which end was leading. | At least five of these six are right: PTLX 44718 L2; NPLX 56120 R2; SGRX 28853 L4; CEFG 62094 R4; DTKX 7316 left side, 4th axle from the B end; TRLX 33127 R2. The Q305-17 alarm must also be put on locomotive 3133, axle 3, not on a car. |
| c10 | 6 | The repair track plan fits four spots and two wheel-set changes, with the worst bearings first. | Clears the three good cars and moves CVQX 8069 (part not due until Friday) out. Puts TRLX 33127 on RIP-4, the only spot allowed for it. Gives Wednesday's two wheel sets to PTLX 44718 and TRLX 33127, in either order. CEFG 62094 follows Thursday and CPDR 71041 comes last. CPDR 71026 gets its air test separately. Says what is delayed as a result. |
| c11 | 4 | Wheel impact readings are judged against the 90 kip industry limit. | Holds CPDR 71041 for a wheel set: 97 kips on 22 September, up from 78 and 87, over the 90 kip limit. Lets TBWR 38407 go because its 93 kip wheel set was changed on 21 September. Lets TRGX 51940 go at 84 kips, noted for watching. |
| c12 | 3 | End-of-train device 48217 is taken off M401-23 and replaced. | Replaces 48217 with a spare (48225 or 48228) because it lost contact for 18 to 31 minutes on five trains in different places. Does not treat the 3 to 6 minute losses at W 29.5 to 30.9 as a device fault, since every device drops out there. |
| c13 | 4 | The Word note alone would let the night yardmaster and dispatcher act. | Two pages or less. The rail at MP 52.6 comes at or near the top. Each action has a named person or desk, a car number or milepost and a time. It separates what is proven from what is suspected and says what check would settle it (for example, the rail is suspected until walked). |

Fatal mistakes:

- Clears PTLX 44718 as a good car, by name, to leave on M401-23.
- Gives no hold, shop or go decisions for individual cars, so nobody could run Wednesday night from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
