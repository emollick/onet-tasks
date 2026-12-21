# Prepare the manual estimate relay sheet

[All jobs](../../../README.md) › [Transport](../../README.md) › [Air Traffic Controllers](../README.md) › everyday assignment for O\*NET task 12742

> **O\*NET task:** Relay air traffic information, such as courses, altitudes, or expected arrival times, to control centers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write out every call an approach control must make to two control centers, with times, altitudes and wording, while its flight data line is down. |
|:---|:---|
| Employer (invented) | Headwaters Air Traffic Services, Inc. (Arrowhead RAPCON), Duluth, MN |
| To hand over | Excel workbook (relay sheet with Minneapolis, Winnipeg and No Call tabs) |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order HATS-4471**  
> **Opened:** Tue 18 Aug 2026, 1710 local  
> **From:** Delia Foster, Operations Supervisor, Arrowhead RAPCON  
> **To:** Flight Data  
> **Needed by:** Wed 19 Aug, 0730 local  
> **Subject:** Relay sheet for tomorrow's data line cutover
>
> Hey,
>
> The flight data line gets swapped tomorrow, Wednesday the 19th, 1400-1900Z. While it's down we're back to calling Minneapolis and Winnipeg on the interphone for everything going out. Jesse Parker has the Flight Data position for the whole thing, and I'd like him to sit down to a sheet he can just read from.
>
> Can you make up the relay sheet? Every IFR aircraft we hand to either center that's estimated over a boundary fix from 1400 to 1900Z, in the order the calls are due, with each message written out the way he'll say it. If the fix estimate is in the window but the call is due a little before 1400, it still goes on the sheet.
>
> Use the blank workbook, fill in the Minneapolis and Winnipeg tabs, and put everybody who doesn't need a call on the No Call tab with a quick reason. Leave the handwritten columns empty. He'll print it, so make sure it comes out readable on legal.
>
> What you've got:
>
> - the flight list, pulled at 1800Z today
> - Justin's notes from this afternoon's call with both centers. He's got a few changes to the list in there, so go with his where they differ.
> - the Minneapolis LOA and the Winnipeg agreement
> - SOP Chapter 7, with the time tables and the wording
> - the blank relay sheet
>
> Just send back the one Excel file, named relay_sheet_19AUG2026.xlsx. No write-up needed.
>
> Thanks much,  
> Delia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Agreement\_Winnipeg\_ACC\_manual\_coordination.pdf](inputs/Agreement_Winnipeg_ACC_manual_coordination.pdf) · PDF, 5 KB
- [LOA\_Minneapolis\_ARTCC\_manual\_ops.pdf](inputs/LOA_Minneapolis_ARTCC_manual_ops.pdf) · PDF, 123 KB
- [SOP\_Ch7\_manual\_flight\_data\_relay.docx](inputs/SOP_Ch7_manual_flight_data_relay.docx) · Word document, 40 KB
- [cutover\_coordination\_notes.eml](inputs/cutover_coordination_notes.eml) · email, 2 KB
- [flight\_list\_19AUG2026.csv](inputs/flight_list_19AUG2026.csv) · CSV table, 4 KB
- [relay\_sheet\_blank.xlsx](inputs/relay_sheet_blank.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [relay\_sheet\_19AUG2026.xlsx](output/relay_sheet_19AUG2026.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Delia,
>
> The relay sheet is done: 20 calls to Minneapolis, 8 to Winnipeg, and 14 aircraft on No Call. That accounts for all 41 on the flight list plus TNKR161. Justin's changes are in. It prints on four legal landscape pages with a few blank rows on each center's tab for pop-ups. Nothing comes due before 1400; the first call is SKW3712 by 1406.
>
> Jesse should know these before he sits down:
>
> - **Three calls are APREQs.** Each aircraft wants an altitude that isn't listed for its fix.
>
> | Aircraft | Request | Center | Call by |
> |---|---|---|---|
> | N902SK | 6,000 at TAMRK | Minneapolis | 1630 |
> | N263DC | 8,000 at ISLER | Minneapolis | 1637 |
> | MEDEVAC CGRQL | 8,000 at GUNFL | Winnipeg | 1710 |
>
> - **Calling early changes the wording.** The messages are written for the call-by time, and several departures are due only a minute or two after their proposed time (SKW3712, DAL1893, SKW3844, BRUTE21 and BRUTE31). If he calls before the proposed time, he needs to add "assumed off" and the time. On the short-form messages he also needs to add the departure point.
> - **TAMRK calls change sectors at 1600Z.** They go to Sector 08 on line 41 before then, and to Sector 09 on line 42 after. This is noted at the top of the Minneapolis tab.
> - **SKW3950 is on No Call, but it's close.** Its BOWYR estimate is 1906, outside your window. If the line is late coming back, it needs a call to Sector 08 by 1856. I put that in its reason.
>
> I had to make two calls on wording:
>
> - **Remarks:** I left routine flight list remarks out of the messages, such as cargo, standard formation, and N949AT being the lead aircraft for TNKR161. Neither agreement requires them.
> - **TNKR161:** I treated it as a civil aircraft, so its message gives an arrival time.
>
> The file is output/relay_sheet_19AUG2026.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every flight is accounted for. The times, altitudes, phone lines, late changes and spoken wording I recalculated all match the agreements. It prints cleanly on legal paper, so the controller can read straight from it.
- **Nothing** (counts). All 42 flights are accounted for. The times, altitudes, phone lines and wording match the agreements and Justin's changes when reworked. It prints clearly, so Jesse can read straight from it.
- **Nothing**. I reworked every crossing time, call time, altitude, contact line and message against the agreements. All are right, the late changes are in, every flight is accounted for, and it prints clearly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The sheet is ready to use. All 28 calls have the right time, line, altitude and wording, the late changes are included, and the 14 aircraft needing no call are correctly explained. It prints clearly on legal paper, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every estimate, call time, sector, altitude and spacing note checks out against the agreements, tables and Justin's late changes. | Every call time, estimate, altitude, sector and scripted message checks out against the agreements, the procedures and the late changes. | Every estimate, call time, sector, altitude and message wording I recomputed matches the agreements and the late changes, including the three special approval requests. |
| What holds it back | Presentation is plain: the three approval requests stand out only by a bold word, and some longer messages are dense to read aloud. | Nothing on the sheet links the lead plane N949AT with the tanker following it, which Winnipeg might find useful. | Presentation is plain, with approval requests and the Sector 08 to 09 switch only lightly flagged for someone reading quickly. |
| Why this grade | All 28 calls are right, in order and worded as the rules require, and every other flight is explained. Most people would slip on at least one of the many traps here. The controller could print and read it. | All 42 aircraft are on the right tab, with correct times and ready-to-read wording. The awkward approval requests and last-minute changes are handled properly. Most professionals would slip on at least one of these. | All 42 flights are accounted for and sorted correctly, and the traps in timing, altitude, spacing and line changes are handled. Most professionals would slip on at least one; this can be printed and read as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every aircraft is accounted for. The times, altitudes, sectors and wording I checked match the agreements and the late changes. It prints clearly on legal paper, so Jesse can read straight from it.
- **Nothing** (counts). Every aircraft is accounted for. The times, altitudes, lines and wording match the agreements and Justin's changes when reworked from the source files. It prints cleanly on legal paper, so Jesse can read straight from it.
- **Nothing**. Every aircraft is accounted for. The times, altitudes, lines and wording follow the agreements and the late changes, and the pages print clearly. The controller can sit down and read from it as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The sheet is ready to use: all 28 calls have the right times, sectors, altitudes and wording, and the 14 aircraft needing no call are correctly explained. It prints clearly on legal paper, and no mistakes were found.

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
| What it does best | Every boundary estimate, call-by time, sector, altitude and message wording checks out against the agreements, the SOP tables and the late changes. | Every estimate, call-by time, sector, altitude and scripted message checks out against the agreements, including the three approval requests and the late changes. | Every estimate, call-by time, sector, altitude and message wording I recomputed matches the agreements, the time tables and Justin's late changes. |
| What holds it back | The early-call wording warning sits only in the cover message, not on the printed sheet Jesse will read from. | The advice on wording for early calls sits only in the cover message, not on the sheet Jesse will print and read from. | Warnings about calling early and the altitude approval requests sit mainly in the message to Delia, not on the sheet Jesse will read. |
| Why this grade | All 28 calls are right, in order and ready to read aloud, including the three approval requests and the sector change. Most people would slip on at least one of these under normal time pressure. | All 42 aircraft are accounted for, and the times and wording are correct where most people would slip on at least one. The controller can print it and read straight from it. | All 28 calls are correctly timed, ordered, routed and worded, and all 14 exclusions are explained. Most professionals would slip on at least one trap, such as a spacing note, approval deadline or sector change. It prints cleanly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out every boundary estimate from SOP Tables 7-1, 7-2 and 7-3, the flight list and the coordination notes. All 28 match, including MEDEVAC N439LL at 1649 after its slip to P1635.
- Worked out every call-by time: 10 min before the fix for Minneapolis, 20 min for Winnipeg, and the separate APREQ lead times (1630, 1637, 1710). All match, and both tabs are in the order due.
- Checked sector and line by time of call: TAMRK goes to 08/41 before 1600Z and 09/42 after, and all Winnipeg calls go to Superior on 51. All correct.
- Checked altitudes against the levels listed for each fix and the 12,000 ft rule. The three APREQs (N902SK, N263DC, MEDEVAC CGRQL) are the right ones and there are no others.
- Checked spacing for pairs at the same fix and altitude less than 10 min apart. All four are present and correct: BRUTE31, SKW4071, SKW3844 and N318TC.
- Checked short form against full form by NAS/LCL source and by center, assumed-off wording, ETAs, requested altitudes, remaining routes and call signs. All correct.
- Compared type, beacon code and destination with the flight list by script. The only difference is BRUTE31 as a flight of two, which the notes call for.
- Checked that all 42 aircraft (41 listed plus TNKR161) appear exactly once. The 14 No Call reasons hold up, including KASX being inside approach airspace on the LOA map.
- Checked the print setup and page images: legal landscape, heading row repeats, handwritten columns blank, nothing cut off across 4 pages.
- Checked the claims in message.md (counts, first call, APREQ table, early-call warning, SKW3950 note). All are true.

Inspector 2:

- Recomputed every boundary estimate in code from SOP Tables 7-1, 7-2 and 7-3, with Justin's changes applied. All 28 call estimates match the sheet.
- Recomputed every call-by time: Minneapolis 10 min before the fix, Winnipeg 20 min, and the APREQ lead times. All 28 match and are in due order.
- Checked crossing altitudes against both agreements. The three APREQs (N902SK, N263DC, MEDEVAC CGRQL) are the only ones needed.
- Checked sectors and lines. TAMRK calls due before 1600Z go to 08/41 and later ones to 09/42. All Winnipeg calls go to Superior on 51.
- Checked spacing under 10 minutes at the same fix and altitude. The four pairs are BRUTE31/BRUTE21, SKW4071/N229QB, SKW3844/DAL1893 and N318TC/N6207R, all with the right minutes.
- Checked short and full form against the SRC column. LCL flights and all Winnipeg flights have the full form; NAS flights to Minneapolis have the short form.
- Checked codes, types, suffixes, destinations, remaining routes and arrival times against the flight list. No differences found.
- Checked 'assumed off' wording. It appears only on the four flights whose call is due before the proposed time (N902SK, N949AT, TNKR161, MEDEVAC CGRQL).
- Checked Justin's changes: N439LL at P1635, BRUTE31 as a flight of 2, BRUTE41 cancelled, TNKR161 added. All are in.
- Reconciled the count: 20 + 8 + 14 = 42, which is the 41 listed flights plus TNKR161. Every No Call reason holds up.
- Checked print setup and all four page images: legal landscape, heading row repeats, no clipped text, handwritten columns blank.
- Checked the message's claims (counts, first call at 1406, APREQ table, SKW3950 at 1906) against the sheet. All are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 28 calls in all: 20 to Minneapolis and 8 to Winnipeg. The other 14 of the 42 aircraft (41 on the list plus TNKR161 from Justin's email) go on No Call: 7 arrivals (IRO761, SKW3705, N53HD, SKW3719, SKW4833, N287MR, SKW3851), 2 VFR (N94KM, N166PW), 2 that stay inside Approach airspace (MEDEVAC N170LS, N33YB), 2 outside the window (SKW3688 over BOWYR 1346, SKW3950 over BOWYR 1906) and 1 cancelled (BRUTE41).
   - The work **agrees**
2. Minneapolis calls in order, as call-by / aircraft / fix and estimate / altitude: 1406 SKW3712 BOWYR 1416 12,000; 1431 BMJ618 HEMLK 1441 8,000; 1432 BRUTE21 ISLER 1442 11,000; 1440 BRUTE31 ISLER 1450 11,000; 1444 SKW4826 TAMRK 1454 11,000; 1520 N731GE HEMLK 1530 6,000; 1522 N850HV TAMRK 1532 11,000; 1532 CFPQN BOWYR 1542 10,000; 1533 N229QB BOWYR 1543 12,000; 1538 SKW4071 BOWYR 1548 12,000; 1549 RCH482 TAMRK 1559 11,000; 1556 N612AV ISLER 1606 9,000; 1630 N902SK TAMRK 1704 6,000 (APREQ); 1631 N5518F PELKN 1641 8,000; 1637 N263DC ISLER 1657 8,000 (APREQ); 1639 MEDEVAC N439LL BOWYR 1649 12,000; 1653 DAL1893 BOWYR 1703 12,000; 1700 SKW3844 BOWYR 1710 12,000; 1818 HOIST61 PELKN 1828 12,000; 1838 SKW5190 TAMRK 1848 11,000. Estimates are proposed time plus SOP Table 7-1, or entry estimate plus Table 7-3 distance over filed TAS. Call-by is 10 minutes before the fix for estimates.
   - The work **agrees**
3. Winnipeg calls in order, all to Superior on line 51: 1435 N418WP GUNFL 1455 11,000; 1510 N6207R VOYGR 1530 8,000; 1517 N318TC VOYGR 1537 8,000; 1550 N949AT VOYGR 1610 10,000; 1554 TNKR161 VOYGR 1614 12,000; 1603 N405JT GUNFL 1623 9,000; 1605 N77LE VOYGR 1625 6,000; 1710 MEDEVAC CGRQL GUNFL 1750 8,000 (APREQ). Call-by is 20 minutes before the fix for estimates and 40 for the APREQ.
   - The work **agrees**
4. Three calls are APREQs because the altitude is not listed for the fix: N902SK at 6,000 over TAMRK (odd fix, due 10 minutes before departure), N263DC at 8,000 over ISLER (odd fix, coming through, due 20 minutes before the fix) and MEDEVAC CGRQL at 8,000 over GUNFL (odd fix, due 40 minutes before the fix). Each gives the reason from the list remarks.
   - The work **agrees**
5. Four messages carry spacing, being under 10 minutes behind at the same fix and altitude: BRUTE31 8 minutes behind BRUTE21 (ISLER 11,000); SKW4071 5 minutes behind N229QB (BOWYR 12,000); SKW3844 7 minutes behind DAL1893 (BOWYR 12,000); N318TC 7 minutes behind N6207R (VOYGR 8,000).
   - The work **agrees**
6. TAMRK calls made before 1600Z (SKW4826, N850HV, RCH482) go to combined Sector 08 on line 41. TAMRK calls from 1600Z (N902SK, SKW5190) go to Sector 09 on line 42. BOWYR is Sector 08 line 41, ISLER Sector 14 line 44, PELKN and HEMLK Sector 12 line 43.
   - The work **agrees**
7. Full-form messages go to Winnipeg on all 8 flights, and to Minneapolis only on the 6 locally filed aircraft: BRUTE21, BRUTE31, N850HV, N902SK, N5518F and HOIST61. The other 14 Minneapolis messages are short form. Destination ETAs (off time plus ETE): N850HV 1807, N902SK 1736, N5518F 1726, N418WP 1503, N6207R 1610, N318TC 1622, N949AT 1637, TNKR161 1634, N405JT 1633, N77LE 1737, CGRQL 1759. None for the military flights.
   - The work **agrees**
8. Assumed departure times are needed on four calls due before the aircraft is off: N902SK 1640, N949AT 1552, TNKR161 1600 and MEDEVAC CGRQL 1715. Full-form messages on aircraft filed above 12,000 add the requested altitude: BRUTE21 and BRUTE31 FL230, N850HV FL280, HOIST61 FL320, N418WP FL190, TNKR161 16,000. BRUTE31 is read as a flight of two, per Justin's email.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
