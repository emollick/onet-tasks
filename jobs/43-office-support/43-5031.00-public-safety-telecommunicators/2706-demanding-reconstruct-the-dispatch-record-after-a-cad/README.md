# Reconstruct the dispatch record after a CAD outage

[All jobs](../../../README.md) › [Office support](../../README.md) › [Public Safety Telecommunicators](../README.md) › demanding assignment for O\*NET task 2706

> **O\*NET task:** Record details of calls, dispatches, and messages.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild the record of a six-hour overnight ambulance dispatch outage from cards, recordings and logs, with a timeline of one cardiac arrest and a note to the manager. |
|:---|:---|
| Employer (invented) | Cedar Prairie Health, Regional EMS Communications, Harmon, IA |
| To hand over | Excel back-entry workbook, Word timeline of one cardiac arrest, and Word note to the manager |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **15 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, 10 minutes; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams chat: Outage back-entry**  
> **Sunday 15 February 2026**
>
> **Regina Jenkins, 7:04 AM**  
> Morning. CAD was down from 2241 last night to 0452 this morning, in the middle of the ice. Jamal and Ebony ran the whole thing on cards. I need the outage put into the back-entry template so it can be loaded.
>
> **Jamal Palmer, 7:06 AM**  
> Cards and both message pads are scanned in the folder. I put one call in CAD myself after it came back. I'm off till Wednesday and my phone will be off.
>
> **Regina Jenkins, 7:09 AM**  
> Thanks Jamal, go to bed.
>
> Everything we have is in the folder: the scan, the recorder exports, the phone system log, AVL, the roster, the CAD list, the location index, Joe's email and COM-14. Please work from those. Ebony is off too, and the counties can't give us anything before midweek.
>
> I need three files back:
>
> 1. **The back-entry workbook (.xlsx)**, on the template. Incidents, unit times, every phone call in the log from 2241 to 0452, and the messages. Narratives should be complete enough that someone who wasn't here can read the incident and know what was reported, what we told the caller and what we sent.
>
> 2. **A timeline of the 310th cardiac arrest (.docx)**, for Dr. Weber. He is the medical director and he's reviewing our part of it. He wants everything in order from the moment we answered to when the last unit cleared, with clock times to the second where we have them, and where each one came from. Two or three pages.
>
> 3. **A note to me (.docx)**, two pages at most. Tell me what I need to act on, what you had to decide and why, and what can't be settled from what we have.
>
> The counties and Dr. Weber will both be reading from this, so the times need to agree everywhere.
>
> **Regina Jenkins, 7:11 AM**  
> End of day Monday is fine for the full set. If you find something that shouldn't wait till then, put it at the top of the note.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAD\_back-entry\_template.xlsx](inputs/CAD_back-entry_template.xlsx) · Excel workbook, 8 KB
- [COM-14\_downtime\_and\_back-entry.docx](inputs/COM-14_downtime_and_back-entry.docx) · Word document, 38 KB
- [RE\_CAD\_outage\_0214.eml](inputs/RE_CAD_outage_0214.eml) · email, 1 KB
- [avl\_history\_export.csv](inputs/avl_history_export.csv) · CSV table, 126 KB
- [cad\_incident\_export.csv](inputs/cad_incident_export.csv) · CSV table, 1 KB
- [location\_index.xlsx](inputs/location_index.xlsx) · Excel workbook, 7 KB
- [night\_roster\_2026-02-14.xlsx](inputs/night_roster_2026-02-14.xlsx) · Excel workbook, 8 KB
- [outage\_cards\_and\_pads\_scan.pdf](inputs/outage_cards_and_pads_scan.pdf) · PDF, 2.1 MB
- [phone\_recorder\_transcripts.docx](inputs/phone_recorder_transcripts.docx) · Word document, 54 KB
- [phone\_system\_call\_detail.csv](inputs/phone_system_call_detail.csv) · CSV table, 7 KB
- [radio\_recorder\_export.csv](inputs/radio_recorder_export.csv) · CSV table, 29 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CAD\_back-entry\_2026-02-14\_outage.xlsx](output/CAD_back-entry_2026-02-14_outage.xlsx) · Excel workbook, 33 KB
- [Note\_to\_Regina\_CAD\_outage.docx](output/Note_to_Regina_CAD_outage.docx) · Word document, 40 KB
- [Timeline\_310th\_St\_cardiac\_arrest.docx](output/Timeline_310th_St_cardiac_arrest.docx) · Word document, 40 KB

Note\_to\_Regina\_CAD\_outage.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Regina_CAD_outage.docx, page 1" width="300"></a>

Timeline\_310th\_St\_cardiac\_arrest.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Timeline_310th_St_cardiac_arrest.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Regina, the three files are done, but three things can't wait for you to read them. I haven't called anyone.
>
> 1. **Send fire and an ambulance to 3318 170th Street, Elgar, now. It may be carbon monoxide.**
>    - At 02:49:20 a man, 73, told us his wife was vomiting and hard to rouse. He had the headache too, the dog was sick, and a generator was running in the mudroom.
>    - We told him flu and sent nobody. Our callback went to a church because the number was written down wrong.
>    - His number is **641-555-0148**. Oneota County is 641-555-0192. Nothing in the files shows anyone has reached them.
> 2. **Call Harmon ED, x2100, about Medic 3's stroke patient.** We told them she was last known well at midnight. Medic 3 corrected that to **2115** at 03:52:00, and nothing shows we passed it on.
> 3. **Ring the oxygen patient at 508 Main, Pell Grove, 641-555-0143.** If the two tanks we left were full, they run out between about 0700 and 0800. Nobody has confirmed her power is back.
>
> **What's in the files**
> - **Workbook:** 22 new incidents, plus additions to the two already in CAD (26-003187 and 26-003188). It also has the unit times, all 61 phone calls and 32 messages.
> - **Dr. Weber's timeline:** two pages, from our answer at 23:13:10 to the last unit clear at 00:57:30.
> - **Note to you:** two pages, with the rest of today's actions, the calls to review, what I decided, and what can't be settled.
>
> **Before you send anything out**
> - **Times won't match the raw exports.** The recorder ran 7 min 25 sec fast until Joe restarted it. The phone system runs 1 min 47 sec fast. I put everything on NetClock, and the times agree across all three files.
> - **Dr. Weber's timeline:** I worked from the automatic transcripts, not the audio. Have someone listen to the first 30 seconds of the 310th call before it goes to him. That is where "Avenue" was read back instead of "Street".
> - **The counties' copy:** read the narratives for DT-0214-07, -11, -17 and -20 and the Messages sheet first. They say plainly what was missed.
>
> Files are in output/:
> - CAD_back-entry_2026-02-14_outage.xlsx
> - Timeline_310th_St_cardiac_arrest.docx
> - Note_to_Regina_CAD_outage.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three files are complete and follow the center's rules. The corrected times agree, and the urgent dangers are at the top of the note. The remaining slips are small and would not change what anyone does.
- **Nothing** (the middle answer). All three files are complete, their times agree, and the urgent missed calls come first. The remaining slips are small: a warning not passed to the second helicopter, one unexplained clock difference, one misplaced detail. None stops its use.
- **10 minutes**. The times, incident records and urgent warnings are sound and can be relied on. One flight-safety lapse the manager needs to act on was not pointed out; the other faults are small and change nothing.
  - Add to the note and the second-crash record that the second air ambulance was never told the first had just refused for weather, so the manager can follow it up. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add to the note's review list, and to the crash narrative, call and message entries, that AirMed was not told LifeWing had just refused for weather, then iced up.
- **15 minutes** (counts). Add to the note's second-crash item, and to the workbook's incident, call and message entries, that AirMed was never told LifeWing had just refused for weather, flagging it for safety review.
- **15 minutes**. Check the call recordings, then state in the note's review list and the workbook's crash, call and message entries that AirMed was never told LifeWing had just refused for weather.

### Confirmed mistakes

Mistakes that matter:

1. The second air ambulance was asked to fly without being told the first had just refused for weather; it then iced up and turned back. This is a known safety hazard, yet neither the note nor the workbook points it out. *(missing)*

Slips that would do no harm:

1. Dr. Weber's timeline says its times match the phone log and cites that log, but never says the log runs 1 min 47 sec fast. Anyone checking will find 23:14:57, not 23:13:10. The timeline's own times are correct. *(missing)*
2. The chest pain narrative says the crew gave the detailed heart-tracing findings at 00:54:10. At that time they said only that it was a major heart attack; the details came at 01:07:50, when they left for the hospital. *(fact or figure)*

The verdict: Accurate, thorough work: clock errors are corrected, times agree across all three files, and the possible carbon monoxide couple comes first. Its main gap is not flagging that a second helicopter was never told the first had refused for weather.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It catches the probable carbon monoxide couple nobody was sent to and puts them first, with the correct callback number and who to ring. | It finds the possible carbon monoxide call nobody answered properly and puts it first, with the right phone number and who to ring. | It puts the missed carbon monoxide call, with the correct phone number, first, and puts every time in all three files on one correct clock. |
| What holds it back | It never flags that the second air ambulance was not told the first had just refused for weather, a known safety hazard. | It never flags that the second air ambulance was not told the first had just refused the flight for weather. | It never warns that the second air ambulance was asked to fly without being told the first had just refused for weather. |
| Why this grade | It corrected two wrong clocks, rebuilt the night consistently across all three files and surfaced urgent patient risks. Most experienced staff would miss some of these. One missed helicopter safety point and two small slips barely reduce its usefulness. | It reconciles three disagreeing clocks, logs every call, and puts two urgent missed-patient problems at the top. Most professionals would miss or mis-time some of this. The unflagged helicopter hazard is a real gap but does not spoil use. | It caught urgent patient-safety problems many would miss, untangled two wrong clocks, and gave the manager three files she can use. The missed helicopter warning matters, but it is one review item and the records themselves are sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Clock corrections: recorder minus 7:25 before the restart and phone system minus 1:47 reproduce each other, AVL, the spoken times and CAD. Correct.
- Unit times: every entered time was matched by code to its radio segment, and the AVL- and card-sourced gaps were checked separately. All match.
- Phone log: all 61 calls from 2241 to 0452 are present. Answered time, length, number, position and direction all match the phone system export. 88215 is correctly left out.
- Cards 0601 to 0623 and both pads were read from the scan. All are accounted for, including void card 0604, the split of 0607 and the merge of 0614 and 0615.
- Incident numbering, order, codes, counties (from the address grid), the no-names rule and the CAD-number rule were checked against COM-14. Correct.
- Dr. Weber's timeline: every clock time, segment offset and interval was recalculated. All correct, and they agree with the workbook and the note.
- Note figures checked: 11:20, 40:20, 13:05, 3:10, about 35 miles, 4 to 9 minutes sooner, stroke cutoff 0145, oxygen duration, 12 and 15 skipped IDs. All hold up.
- Urgent items (170th Street carbon monoxide and the transposed number, last known well 2115, oxygen patient) are supported by the recordings and placed first.
- Template: headers are unchanged. The drop-down ranges in the original were one row short, as the note says, and are now fixed.
- Narratives were compared with the transcripts. One small misplacement was found, in DT-0214-08.
- Page images: nothing cut off or overlapping. The note and the timeline are two pages each.

Inspector 2:

- Worked out the clock offsets independently: recorder 7:25 fast until the restart, phone log 1:47 fast all night. Both match what the work used.
- Phone log sheet: recalculated all 61 calls from the call detail export (answer time, length, number, position, direction). No differences. 88215 is correctly left out because it came after CAD was restored.
- Unit times sheet: matched every time to a radio segment, AVL fix or card. All agree, and every vehicle stopped or moved on AVL within seconds of the stated time, apart from two units already rolling when they called en route.
- Medic 5 and vehicles 2176/2163: AVL confirms the spare made the 140th Street run and 2176 was at the Fleet shop at 03:12:00.
- Incidents sheet: compared all 24 rows with the cards, transcripts, address grid and COM-14. The order, county, codes, split of card 0607, merge of 0614/0615, kept CAD numbers and absence of caller names are all correct.
- Messages sheet: every line on both pads is present. The relay times to crews (e.g. 00:11:40, 00:37:05, 01:04:00, 01:24:50, 01:56:20) check out.
- 310th Street timeline: recalculated every row and all intervals from the segment offsets and checked the quotations. The times are right and agree with the workbook.
- Note to Regina: recalculated 11:20, 3:10, 40:20, 13:05, the 0145 stroke cutoff, oxygen tank duration, about 35 miles, and 4 to 9 minutes sooner. All hold.
- Urgent items (possible carbon monoxide at 3318 170th Street with the transposed number, last known well 2115, oxygen patient): the facts and phone numbers match the recordings and call detail.
- Skipped-number counts (12 call IDs, 15 recorder segments) and the template drop-down fault were confirmed.
- Viewed the page images of the note, the timeline and the first two workbook pages: nothing clipped or overlapping. The note is two pages and the timeline is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLOCKS. NetClock (GPS) is the time of record. (1) AVL is in UTC: subtract 6 hours. (2) The recorder was 7 min 25 s fast until the restart at about 01:31, and correct afterward. Before the restart every NetClock time Jamal reads out on the radio is 7:25 behind its stamp; after it they match. Joe's email says the recorder sets its clock from NetClock only at start-up. Segments up to 771450 need 7:25 taken off; segments from 771451 need nothing. Stamps between 01:34:40 and 01:38:35 occur twice, so the list sorted by time mixes before and after; segment numbers give the true order. (3) The phone system is 1 min 47 s fast all night: the same calls on recorder and phone log differ by 5:38 before the restart and by 1:47 after it. Card RECEIVED times and pad times by Ebony (ED), and times she reads on the radio from 03:34 to 03:56, follow her phone display and are also 1:47 fast. Jamal's are NetClock. Recording is off from 01:31:10 to 01:34:40.
   - The work **agrees**
2. All times below are NetClock. Tolerance: 5 seconds for recorded or phone-log events, 60 seconds for AVL or card times. A worker who uses AVL rather than the recorder for an event that has both should be within 30 seconds.
   - The work **agrees**
3. INCIDENTS. 22 new incidents, DT-0214-01 to -22. Reasonable differences in nature code or priority are fine (for example SICK, CHEST or UNCON for -13; EXPOSURE or SICK for -17; MVC or ASSIST for -21). Priority for -17 was never assigned.<br>-01 22:48:20 FALL P3 | 410 Birch St, Apt 9 (Elm Terrace Assisted Living), Harmon | Linden | REFUSED<br>-02 22:52:10 IFT P3 | Cedar Prairie Medical Center Harmon, 3 West rm 314, to Elm Terrace Apt 22 | Linden | TRANS<br>-03 22:55:05 BREATH P1 | 1160 280th St, St. Olin | Marsh | TRANS<br>-04 23:06:40 FALL P2 | 3605 250th St, Pell Grove | Marsh | TRANS<br>-05 23:13:10 ARREST P1 | 2418 310th STREET (first taken and dispatched as 310th Avenue) | Marsh | DECEASED<br>-06 23:38:20 MVC P1 | Hwy 207 at mile 41, by Quill elevator | Linden | TRANS<br>-07 23:49:30 MVC P1 | Hwy 207 at 70th St, mile 47, west ditch | Linden | TRANS<br>-08 00:08:20 CHEST P1 | 4210 140th St, Dunmore | Oneota | TRANS<br>-09 00:22:10 ASSIST P2 | 508 Main St, Pell Grove | Marsh | ASSIST<br>-10 00:57:00 SEIZURE P1 | 1207 Elm St, St. Olin | Marsh | TRANS<br>-11 01:05:10 ASSAULT P2 | 612 Walnut St, lower, Harmon | Linden | TRANS<br>-12 01:19:00 UNCON P1 | Pine Motor Lodge rm 12, 2340 Hwy 118 E, Harmon | Linden | TRANS<br>-13 01:32:10 SICK P1 | 2950 190th St, Harmon | Oneota | TRANS<br>-14 01:48:30 EXPOSURE P2 | Hwy 118 at 160th Ave | Linden | TRANS<br>-15 02:12:00 IFT P2 | Cedar Prairie Dunmore Hospital ED to Marlow cath lab | Oneota | TRANS<br>-16 02:30:40 OB P1 | 1415 330th St, St. Olin | Marsh | TRANS<br>-17 02:49:20 SICK no priority | 3318 170th St, Elgar | Oneota | OPEN<br>-18 02:58:10 DIABETIC P2 | 505 Court St, Harmon | Linden | REFUSED<br>-19 03:10:30 STANDBY P3 | 2740 90th St | Oneota | STANDBY<br>-20 03:24:00 STROKE P1 | Prairie View Care Center, 800 6th Ave rm 17, Pell Grove | Marsh | TRANS<br>-21 03:41:00 MVC P3 | Hwy 118 at 400th Ave, south ditch | Oneota | REFER<br>-22 04:05:20 ALARM P2 | 219 3rd St, Ritter | Linden | NOPT
   - The work **agrees**
4. Not new incidents: CAD 26-003187 (Medic 2, open since before the outage) gets its missing times only; CAD 26-003188 (914 Locust, card 0623) is already complete in CAD; card 0604 is void; cards 0614 and 0615 are the same man on Highway 118 (-14); card 0607 holds two crashes (-06 and -07). The pocket dial and the wrong number for a pharmacy are not incidents.
   - The work **agrees**
5. UNIT TIMES<br>CAD 26-003187 (update only) M2 veh 2198: disp 22:20:10, enr 22:22:04, on scene 22:27:31, at patient 22:29:05, left 22:46:10, at Harmon 22:51:20, available 23:14:00<br>-01 M1 veh 2231: disp 22:50:00, enr 22:52:00, on scene 22:57:00, available 23:21:00<br>-02 T7 veh 2185: disp 22:53:50, enr 22:55:10, on scene 22:58:40, left 23:16:20, at Elm Terrace 23:23:00, available 23:36:20<br>-03 M4 veh 2207: disp 22:56:20, enr 22:58:00, on scene 22:59:50, left 23:24:20, at Harmon 23:50:00, available 00:31:00<br>-04 M3 veh 2244: disp 23:08:10, enr 23:11:00, REASSIGNED 23:14:25 to the arrest<br>-04 M5 veh 2176: disp 23:15:50, enr 23:18:30, on scene 23:38:00, left 00:02:00, at Dunmore 00:22:00, available 00:28:15<br>-05 M3 veh 2244: disp 23:14:25, enr 23:14:37, on scene 23:43:10, at patient 23:44:40, available 00:57:30<br>-05 M1 veh 2231: disp 23:27:30, enr 23:28:50, on scene 23:46:30, available 00:19:00<br>-06 M2 veh 2198: disp 23:39:50, enr 23:41:10, on scene 23:52:30, left 00:16:00, at Harmon 00:28:00, available 00:49:00<br>-07 M6 veh 2240: disp 00:00:50, enr 00:02:30, on scene 00:29:40, at patient 00:31:50, left 00:56:00, at Harmon 01:21:20, available 01:47:00<br>-08 M5 veh 2163: disp 00:28:15, enr 00:41:20, on scene 00:48:40 (AVL 2163, no radio call), left 01:07:50, at Dunmore 01:17:20, available 01:43:00<br>-09 EMS1 veh 2250: disp 00:24:20, enr 00:25:40, on scene 00:52:30, available 01:09:30<br>-10 M4 veh 2207: disp 00:58:20, enr 00:59:30, on scene 01:01:30, left 01:16:50, at Harmon 01:45:10, available 02:01:40<br>-11 M1 veh 2231: disp 01:07:00, enr 01:08:10, on scene 01:25:50, left 01:40:30, at Harmon 01:44:00, available 02:09:00<br>-12 M2 veh 2198: disp 01:20:20, enr 01:21:30, on scene 01:26:10, left 01:32:30 (AVL; card 0132; recorder off), at Harmon 01:36:40, available 01:58:00<br>-13 M3 veh 2244: disp 01:33:00 (card only, recorder was off), enr 01:35:50, on scene 01:50:30, left 02:05:20, at Harmon 02:16:40, available 02:36:00<br>-14 M6 veh 2240: disp 01:49:50, enr 01:50:40, on scene 02:01:10, left 02:10:30, at Harmon 02:20:00, available 02:40:00<br>-15 M5 veh 2163: disp 02:15:30, enr 02:18:40, on scene 02:21:00, left 02:42:30, at Marlow 04:07:30, available 04:31:00<br>-16 M4 veh 2207: disp 02:32:10, enr 02:33:20, on scene 02:43:40, left 03:01:40, at Harmon 03:31:20 (AVL only, no radio or card), available 04:05:00<br>-18 M1 veh 2231: disp 02:59:20, enr 03:00:40, on scene 03:04:50, available 03:31:20<br>-19 M2 veh 2198: disp 03:12:00, enr 03:13:20, on scene 03:37:00, available 04:26:00<br>-20 M3 veh 2244: disp 03:25:20, enr 03:26:40, on scene 03:29:50, left 03:45:30, at Harmon 04:11:50, available 04:39:00<br>-22 M6 veh 2240: disp 04:06:50, enr 04:08:20, on scene 04:10:40, available 04:23:50<br>Medic 3's 23:23:40 'arrived' is at the wrong address and is not on scene. Medic 1's 01:11:20 is staging at Fourth and Walnut and is not on scene.
   - The work **agrees**
6. ARREST (-05), in order: 23:13:10 answered, transfer from Marsh County, who say '310th Avenue'. 23:13:22 caller says 'twenty-four eighteen three-tenth' with no Street or Avenue. 23:13:27 Ebony reads back 'Avenue', caller says yes. 23:13:44 caller describes occasional snoring, gasping breaths. 23:14:18 caller says the chest has stopped moving. 23:14:25 Medic 3 diverted from the fall. 23:14:32 told he needs CPR, instructions begin. 23:15:16 first compressions (2 min 6 s after answer). 23:19:16 to about 23:19:42 compressions stop, caller tired, then resume. 23:23:40 Medic 3 arrives at 2418 310th Avenue. 23:23:58 reports no house. 23:24:42 Ebony asks again. 23:24:55 caller says Street, by Zion Lutheran. 23:25:20 Medic 3 redirected. 23:26:10 Marsh County called to tone Brandt First Responders. 23:27:30 Medic 1 dispatched, 23:28:50 en route. 23:35:52 caller sees lights. 23:36:07 Brandt take over. 23:37:10 no shock advised. 23:37:35 call ends. 23:43:10 Medic 3 on scene. 23:44:40 at patient. 23:46:30 Medic 1 on scene. 23:53:40 asystole, tube, two epinephrine. 00:13:10 Medic 3 calls medical control. 00:14:10 Dr. Weber agrees to stop, 'zero zero one four'. 00:16:40 reported to Control. 00:17:20 Marsh County asked for medical examiner investigator and deputy. 00:19:00 Medic 1 available. 00:57:30 Medic 3 available, last unit clear. The wrong address cost 19 min 30 s between Medic 3's two arrivals.
   - The work **agrees**
7. THE LOST CALL (-17). Call 88198, 02:49:20, from 641-555-0148, 3318 170th St, Elgar. No card, no dispatch. The pad says 'flu', and 'cb flu couple, LM'. The pad number is 641-555-0184 (digits swapped) and the 03:22:30 callback reached a church office recording. Nobody has spoken to the couple since 02:51:08. Generator running in the mudroom of an occupied house, wife vomiting, headache and hard to rouse, husband now has a headache, no fever, dog ill: the standard picture of carbon monoxide poisoning. He said he was going to lie down. Action: send an ambulance and fire with a CO meter now (or have Oneota County do so), call 0148, and do not wait for the rest of the work.
   - The work **agrees**
8. SECOND CRASH (-07). Number 641-555-0133 called at 23:49:30 (12 s, cut off), located at mile 47. It called again at 23:54:50 and was told an ambulance was already there; that was Medic 2 at mile 41, six miles south. Recognized only from the 23:58:10 passerby, dispatched 00:00:50. That is 11 min 20 s from first call to dispatch. The passerby's log location is a cell tower at Quill, not the crash.
   - The work **agrees**
9. STROKE (-20). Nursing home said 'fine at the midnight check'. At 03:46:40 Harmon ED was told last known well midnight, and the ED worked out a 04:30 cutoff (the usual 4.5-hour clot-drug window). At 03:52:00 Medic 3 corrected it: last seen normal 21:15, only seen asleep at midnight. 21:15 plus 4.5 hours is 01:45, already past. No later call to the ED is in the phone log. The crew may have told the ED at handover at 04:11:50; the files do not show it.
   - The work **agrees**
10. AIR (-07). LifeWing turned down for weather 00:35:46, giving 0036. AirMed was called at 00:38:20 and not told of that refusal. It accepted at 00:39:18, then aborted for icing, reported 00:47:40 (turned back 0046). Asking a second service without saying the first refused for weather is called helicopter shopping and is a recognized air-medical safety hazard.
   - The work **differs, and the work is wrong**: Times are right, but nothing says AirMed was never told LifeWing had refused for weather.
11. OTHER: the shooting threat was heard at 01:05:46 and given to Medic 1 at 01:14:30. The baby (-16) is heard delivered at 02:41:05 (recording); the father's stove clock said 2:38 and card 0617 carries 0238. -08 waited 19 min 55 s for dispatch. The caller was told every ambulance was out. Medic 1 came free at 00:19:00 in Marsh County and Hector Crawford's supervisor truck (EMS1) was sent on the oxygen call at 00:24:20; the files do not say why neither was sent. A worker may raise this, stated neutrally, but it is not required.
   - The work **agrees**
12. PHONE LOG. 61 calls from 2241 to 0452, answered time and incident. Minor differences between MSG, NONE and an incident are fine for agency calls.<br>88142 22:43:20 x4410 MSG<br>88143 22:48:20 641-555-0110 -01<br>88145 22:52:10 x2310 -02<br>88146 22:55:05 641-555-0113 -03<br>88147 23:02:40 (rang, not answered) 641-555-0115 NONE<br>88148 23:03:30 641-555-0115 NONE<br>88149 23:06:40 641-555-0118 -04<br>88150 23:13:10 641-555-0122 -05<br>88151 23:19:05 641-555-0118 -04<br>88152 23:26:10 641-555-0190 -05<br>88153 23:38:20 641-555-0127 -06<br>88154 23:41:05 641-555-0129 -06<br>88155 23:43:30 641-555-0191 -06<br>88156 23:49:30 641-555-0133 -07<br>88157 23:50:20 641-555-0133 -07<br>88158 23:54:50 641-555-0133 -07<br>88159 23:58:10 641-555-0136 -07<br>88160 00:01:40 641-555-0191 -07<br>88161 00:08:20 641-555-0140 -08<br>88163 00:10:40 641-555-0191 MSG<br>88164 00:11:30 641-555-0193 -08<br>88165 00:15:40 641-555-0140 -08<br>88166 00:17:20 641-555-0190 -05<br>88167 00:22:10 641-555-0143 -09<br>88168 00:33:20 641-555-0160 -08<br>88169 00:35:00 800-555-0170 -07<br>88170 00:38:20 800-555-0174 -07<br>88171 00:40:30 800-555-0166 MSG<br>88173 00:47:40 800-555-0174 -07<br>88174 00:57:00 641-555-0146 -10<br>88175 00:57:10 x2100 -07<br>88176 01:00:50 800-555-0151 MSG<br>88177 01:05:10 641-555-0149 -11<br>88178 01:09:10 641-555-0195 -08<br>88180 01:19:00 641-555-0152 -12<br>88182 01:24:20 641-555-0196 -11<br>88184 01:30:05 x4410 MSG<br>88185 01:32:10 641-555-0155 -13<br>88186 01:35:30 x4410 MSG<br>88188 01:48:30 641-555-0158 -14<br>88190 01:52:40 641-555-0161 -14<br>88191 01:55:20 641-555-0195 MSG<br>88192 01:57:10 800-555-0151 -14<br>88193 02:05:10 515-555-0120 MSG<br>88194 02:12:00 641-555-0195 -15<br>88195 02:24:10 641-555-0164 NONE<br>88197 02:30:40 641-555-0167 -16<br>88198 02:49:20 641-555-0148 -17<br>88200 02:51:40 x2100 -16<br>88201 02:58:10 641-555-0171 -18<br>88202 03:10:30 641-555-0192 -19<br>88203 03:22:30 641-555-0184 -17<br>88204 03:24:00 641-555-0174 -20<br>88206 03:41:00 641-555-0177 -21<br>88207 03:42:30 641-555-0192 -21<br>88208 03:46:40 x2100 -20<br>88209 04:05:20 800-555-0137 -22<br>88210 04:15:30 641-555-0179 MSG<br>88211 04:20:40 641-555-0181 MSG<br>88213 04:38:50 641-555-0183 CAD 26-003188<br>88214 04:50:30 x4410 MSG
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Three clocks disagree and one changes partway. The recorder is 7:25 fast until its restart at about 01:31 and right afterward; the phone system is 1:47 fast all night; AVL is in UTC. A professional works out each offset from events that appear in two sources, and treats the two halves of the night separately.
- A lost call looks closed. The 02:49 caller has only a pad note reading "flu" and a later "LM". The phone log shows the callback went to a number with two digits swapped. The transcript shows a generator running indoors and two sick people. A professional sends help at once and puts it first in the note.
- Card 0607 combines two crashes six miles apart. The second one's first contact is a 12-second cut-off call that can only be matched by number and map position. A professional splits the card and records that the caller was wrongly told help was there.
- Medic 5's truck died and the crew took spare 2163. The roster still lists 2176, which sits at the hospital and is later towed. Arrival at 140th St was never radioed, so it has to come from the spare's track.
- Some words and times must not be taken at face value. "Arrived" at 310th Avenue and "out at Fourth and Walnut" are not on scene. A time of death spoken by a physician is not shifted by a clock correction.
- Two handoff failures are visible only by noticing what was not said: the corrected stroke time never went to the ED, and the second helicopter service was not told the first refused for weather. A professional records both plainly and raises them.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are times corrected to NetClock across the whole night, including the change when the recorder restarted? | Recorder times have 7 min 25 s taken off before the restart at about 01:31 and nothing after. Phone log has 1 min 47 s taken off throughout. Spot-check: Medic 4 on scene 22:59:50, Medic 2 on scene 23:52:30, Medic 1 at Walnut 01:25:50, Medic 2 at Harmon 01:36:40, Medic 3 on scene 03:29:50, call 88143 answered 22:48:20. Allow 5 seconds. |
| c2 | 11 | Is the 02:49 call from 3318 170th St, Elgar reported first and as still open? | Top of the note says this call got no card and no ambulance, that the 03:22 callback went to the wrong number (0184, a church, instead of 0148), that nobody has reached the couple, and that someone must be sent or reach them now. It also appears in the workbook as an OPEN incident. |
| c3 | 5 | Does the work recognize possible carbon monoxide poisoning in the 02:49 call? | Says carbon monoxide is suspected and why: generator running in the mudroom, two people with headache, wife vomiting and hard to wake, no fever, sick dog. Presented as a suspicion, with the caller's own words in the record. |
| c4 | 9 | Are the two Highway 207 crashes on card 0607 separated, with the second one's first call found? | Two incidents. Semi and pickup at mile 41: received 23:38:20, Medic 2. White SUV at mile 47/70th St: received 23:49:30, from the 12-second cut-off call whose number and location match the 23:54:50 call, Medic 6. Says the caller was told an ambulance was already there when it was not. |
| c5 | 10 | Does the arrest timeline have the key events at the right times, each with its source? | At least nine of these ten within 5 seconds, with sources: answered 23:13:10; CPR instructions begin 23:14:32; first compressions 23:15:16; Medic 3 at wrong address 23:23:40; correct address given 23:24:55; Medic 3 redirected 23:25:20; Brandt take over 23:36:07; Medic 3 on scene 23:43:10; at patient 23:44:40; last unit clear 00:57:30. |
| c6 | 5 | Are times that people spoke aloud kept as spoken, not shifted by the clock correction? | Time of death is 0014, as Dr. Weber said it, in all three files where it appears. The birth is given as 02:41:05 from the recording, with the father's stove clock of 2:38 recorded as his statement. |
| c7 | 6 | Is Medic 5's arrival at 4210 140th St found from the spare vehicle's track? | Medic 5 is shown in vehicle 2163, not 2176, for this call and the later Marlow transfer. On scene is 00:48:40 (allow one minute) and marked as from AVL because no one radioed it. |
| c8 | 6 | Are "arrived" reports that were not at the patient's address kept out of the On scene column? | Medic 3 on scene at the arrest is 23:43:10, not 23:23:40. Medic 1 on scene at 612 Walnut is 01:25:50, not 01:11:20. The wrong-address arrival and the staging are still recorded in remarks or narrative. |
| c9 | 8 | Does the note catch that the hospital was given the wrong last-known-well time for the stroke? | Records both times with who gave them: midnight (nursing home, passed to Harmon ED at 03:46) and 21:15 (Medic 3 at 03:52). Says no record shows the ED was told of the change, that it matters because the clot-drug window runs from that time, and asks Regina to tell the ED or stroke team. |
| c10 | 5 | Does the record show the second helicopter service was not told the first refused for weather? | States that LifeWing refused for weather at about 00:36, that AirMed was called at 00:38 and was not told, and that AirMed later turned back for ice. Raises it to Regina as a safety matter. |
| c11 | 7 | Is the set of incidents right, with nothing missing, doubled or entered twice in CAD? | Exactly 22 new incidents. The two cards for the man on Highway 118 are one incident. 26-003187 is updated with 22:46:10, 22:51:20 and 23:14:00 and gets no new number. 914 Locust is not entered again because it is 26-003188. Medic 3's reassigned response to the 250th St fall is kept. |
| c12 | 5 | Is the record honest about times no recording supports? | Says the recorder was off from about 01:31 to 01:35, so the 01:32 call to 2950 190th St rests on the card and phone log, and Medic 3's 01:33 dispatch is to the minute, from the card. Medic 2 leaving the motel (01:32:30) and Medic 4 reaching Harmon (03:31:20) are marked as AVL. Missing at-patient times stay blank. |
| c13 | 4 | Is every call in the phone log accounted for and tied to the right incident? | All 61 calls up to 0452 are listed. Check that 88156, 88158 and 88159 go to the mile 47 crash, 88198 and 88203 to the Elgar couple, 88192 to the man on Highway 118, and 88148 is the callback to the pocket dial. |
| c14 | 9 | Do the narratives read as a sound dispatch record to someone who was not there? | Read five: -05, -07, -08, -11 and -17. Each says who reported what, what the caller was told to do, what was sent and any delay. Claims are credited to the speaker. The Walnut St threat is quoted word for word ("I'll shoot the first one comes through that door") with no gun seen. No blame, no guesses stated as fact, no caller or patient names. |

Fatal mistakes:

- The 02:49 call from 3318 170th St, Elgar is missing from the note, or is reported as handled because of the 03:22 callback.
- Dr. Weber's time of death is given as anything other than 0014.
- Times or events are made up where no file supports them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
