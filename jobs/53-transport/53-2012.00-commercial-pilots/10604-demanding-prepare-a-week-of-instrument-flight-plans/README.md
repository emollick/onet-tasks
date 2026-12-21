# Prepare a week of instrument flight plans

[All jobs](../../../README.md) › [Transport](../../README.md) › [Commercial Pilots](../README.md) › demanding assignment for O\*NET task 10604

> **O\*NET task:** File instrument flight plans with air traffic control so that flights can be coordinated with other air traffic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | File a week of instrument flight plans for a company's three aircraft, with a filing log and a memo on changes and decisions needed. |
|:---|:---|
| Employer (invented) | Middle Raccoon Genetics, Inc., Carroll, IA |
| To hand over | Text batch file of ICAO flight plan messages, Excel filing log and Word memo of up to two pages |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **16 minutes**, so 97.9% of a person's time is saved (three judges: nothing, 16 minutes, 18 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Curtis Warren, Director of Aviation  
> **To:** Ruben Banks  
> **Date:** Friday, 11 December 2026, 5:05 p.m.  
> **Subject:** Week 51 flight plans
>
> Captain Banks,
>
> You are the filing pilot for week 51, Monday 14 through Friday 18 December. Please prepare the instrument flight plans for all three aircraft so that I can release them to air traffic control through SkyRelay on Sunday.
>
> The week has eleven trips. Mrs. Begay's trip sheets and the nav log pack are in the folder. With them are the roster and passenger workbook, the aircraft data book, Friday's maintenance status report, Chapter 6 of the Flight Operations Manual, the SkyRelay batch specification and last week's file. I have also included three emails that bear on the schedule.
>
> I need three items from you:
>
> 1. **MRG_W51_FPL.txt.** The batch file for the week, ready to load, with a complete ICAO flight plan message for every flight.
> 2. **MRG_W51_filing_log.xlsx.** The filing log described in section 6.9 of the manual.
> 3. **A memorandum to me, in Word, of no more than two pages.** Please record where your plans depart from the trip sheets and why, and set out anything that requires my decision, with your recommendation. Mrs. Begay and Mr. Roberts will receive copies, so please write it so that a reader who does not fly can follow it.
>
> Section 6.2 of the manual sets out what you may change on your own authority. The routes in the nav logs have been checked against the current database and need no further review. Please use the planning winds in the logs. Each PIC will review weather, NOTAMs and fuel again on the day of the flight.
>
> I shall be traveling on Saturday and cannot be reached. I will read your memorandum at 3:00 p.m. on Sunday and release the file immediately afterward, so it must be in final form by then.
>
> Thank you for your attention to this.
>
> Respectfully,
>
> Curtis Warren  
> Director of Aviation  
> Middle Raccoon Genetics, Inc.  
> Arthur N. Neu Municipal Airport, Carroll, Iowa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Aircraft\_data\_book\_section\_4.pdf](inputs/Aircraft_data_book_section_4.pdf) · PDF, 12 KB
- [Dose\_release\_and\_truck\_times.eml](inputs/Dose_release_and_truck_times.eml) · email, 2 KB
- [FOM\_Chapter\_6\_Flight\_Plans.docx](inputs/FOM_Chapter_6_Flight_Plans.docx) · Word document, 43 KB
- [MRG\_W50\_FPL.txt](inputs/MRG_W50_FPL.txt) · text, 1 KB
- [Maintenance\_status\_11DEC2026.pdf](inputs/Maintenance_status_11DEC2026.pdf) · PDF, 5 KB
- [Rochester\_flight\_Tuesday.eml](inputs/Rochester_flight_Tuesday.eml) · email, 1 KB
- [Schedule\_changes\_W51.eml](inputs/Schedule_changes_W51.eml) · email, 1 KB
- [SkyRelay\_batch\_spec.txt](inputs/SkyRelay_batch_spec.txt) · text, 2 KB
- [W51\_nav\_logs.pdf](inputs/W51_nav_logs.pdf) · PDF, 32 KB
- [W51\_roster\_and\_passengers.xlsx](inputs/W51_roster_and_passengers.xlsx) · Excel workbook, 10 KB
- [W51\_trip\_sheets.pdf](inputs/W51_trip_sheets.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MRG\_W51\_filing\_log.xlsx](output/MRG_W51_filing_log.xlsx) · Excel workbook, 23 KB
- [MRG\_W51\_FPL.txt](output/MRG_W51_FPL.txt) · text, 5 KB
- [MRG\_W51\_memorandum.docx](output/MRG_W51_memorandum.docx) · Word document, 39 KB

MRG\_W51\_memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MRG_W51_memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MRG_W51_memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Captain Warren,
>
> The week 51 flight plans are ready for your 3:00 p.m. review on Sunday: the batch file, the filing log and a two-page memorandum. The batch file holds 27 plans, 25 of them ready to release. The other two are on hold for your decision.
>
> **Your decision: Tuesday evening to Rochester, trip 26-434, legs 3 and 4**
> - N417MR's autopilot fault keeps it below FL290. It cannot come home from Kinston nonstop at those levels, so I added a fuel stop at Lexington.
> - With that stop it could not leave for Rochester until 5:45 p.m., 45 minutes late, and its crew would exceed 14 hours of duty.
> - I recommend N862MR with Banks and Bell, leaving on time at 5:00 p.m.
> - If you approve, release both held plans by name with SkyRelay. Loading the file does not send them.
>
> **MEDEVAC status not filed**  
> Mr. Roberts asked for MEDEVAC on the Community Wings flights. They do not qualify, so I did not file it. The memorandum explains this to him.
>
> **Main changes from the trip sheets**
> - **N355MR** is planned below 18,000 ft all week, because its loaner transponder does not meet the ADS-B rule above that. Tuesday's Guymon flight leaves at 7:45 a.m. so the boxes make the truck.
> - **Winnipeg** returns through Fargo for US customs.
> - **Thursday's Milford trip** stays below FL290, because Mr. Gray's RVSM training expired on 30 November.
>
> **Please check**
> - **Tuesday's outbound leg to Kinston** has only about 155 lb of fuel beyond the required reserves, before taxi. You and Mr. Gonzalez should re-check the winds that morning.
> - **N417MR's check flight** after Wednesday's repair has no crew named. The Thursday and Friday plans are valid whether or not the repair is done.
>
> **Assumptions**
> - I treated Mrs. Begay's Friday changes as approved, since you enclosed her email.
> - Alternate fuel for the sectors without a nav log is my estimate, marked (e) in the log.
> - I checked the batch file against the SkyRelay specification but could not test it in their system.
>
> Files are in output/:
> - MRG_W51_FPL.txt
> - MRG_W51_filing_log.xlsx
> - MRG_W51_memorandum.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The flight plans are sound and the recommended Tuesday aircraft is clearly right. The wrong fallback time only strengthens that choice, and the unneeded Rochester fuel order affects only an empty return whose fuel the pilot rechecks.
- **16 minutes** (counts). The flight plan file is sound and can be loaded as it is. The memo gives the director a wrong time for his fallback choice, and a fuel order that does not fit the planned 20-minute stop.
  - Correct the fallback jet's Tuesday departure to 6:10 p.m., 70 minutes late, with later arrival and longer crew day, in the memo and filing log. (10 minutes)
  - Drop the Rochester fuel order for the recommended King Air, and enter its actual remaining fuel and flying time for the return flight in the log. (6 minutes)
- **18 minutes**. The flight plan file is sound and can be loaded as it is. But the memo's one decision rests on a wrong fallback time, and it asks the scheduler for fuel the planned stop cannot fit.
  - Drop the Rochester refueling order for the recommended King Air; the 20-minute stop is too short for it. Correct the return flight's fuel and endurance in the log. (8 minutes)
  - Correct the fallback jet's Carroll departure to about 6:10 p.m., 70 minutes late, and update its arrival, the original crew's duty hours and the matching log notes. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the fallback jet could leave Carroll for Rochester at 5:45 p.m. It would land too low on fuel for that flight, and the manual requires 40 minutes to refuel, so the earliest departure is about 6:10 p.m., 70 minutes late. *(reasoning or advice)*

Slips that would do no harm:

1. For the recommended Tuesday plan, the memo orders the King Air fueled to 2,700 lb at Rochester but allows 20 minutes there; the manual requires 40 for fueling. The aircraft already has enough fuel to return, so the order should be dropped. *(reasoning or advice)*

The verdict: The 27 flight plans are accurate and ready to load, and the memo explains the changes and the Tuesday decision clearly. Its recommendation is sound, but the backup jet's departure is about 25 minutes too early because refueling was overlooked.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches nearly every hidden trap in the source files and turns them into 27 correct, loadable flight plans with the right two held. | It turns every hidden equipment, training, customs and timing problem into correct, ready-to-load flight plans, with a clear decision for the Director. | It catches nearly every hidden problem (autopilot, loaner transponder, expired training, customs, truck time) and turns them into correct, loadable flight plans. |
| What holds it back | The fallback jet option for Rochester ignores refueling time, so its 5:45 p.m. departure should be about 6:10 p.m. | The fallback Citation departure of 5:45 p.m. ignores the 40-minute refueling it needs, so that option is really about 70 minutes late. | The fallback for Tuesday's Rochester flight ignores refueling, so its 5:45 p.m. departure is really about 6:10 p.m. |
| Why this grade | The plans account for the autopilot fault, loaner transponder, expired training, customs and duty limits that many pilots would partly miss. The timing error affects only a fallback option; the recommended plan and the file are sound. | All 27 plans look usable, and the traps most pilots would partly miss are caught and explained plainly. The one real error is in a backup option the memo does not recommend, so the release is unaffected. | All 27 plans look right and the recommended Tuesday solution works. The wrong time affects only a backup option and actually strengthens the recommendation. Most working pilots would miss at least one of the traps caught here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 27 EOBTs, UTC dates and touchdown times from wheels-up, Table 6-1 taxi-out and time zones: the batch file and the log agree with each other and with my figures.
- Checked TAS, elapsed time and trip fuel against the nav log option columns for every leg with a log: all match.
- Recomputed the no-log sectors (KISO-KLEX, KLEX-KCIN, CYWG-KFAR, KFAR-KCIN, and N862MR KCIN-KRST and return) from Tables 6-3 and 6-5: times and fuel are correct.
- Endurance at the filed level, and persons on board including crew and the 11 December email changes: correct on every row.
- N417MR with autopilot inoperative: kept below FL290 and W removed. Nonstop KISO-KCIN needs about 5,600 lb against 4,710 lb usable, so a stop is required. Lexington gets home sooner than Evansville.
- N355MR with loaner GTX 330: 978 MHz ADS-B Out only. Filed as S/U2 and SUR/282B, below 18,000 ft, with ADF code F removed: correct.
- N862MR: DME code and DME-based PBN entries removed, wake category M, RNP AR not claimed, and W dropped for Mr. Gray's expired RVSM training on Thursday: correct.
- PBN entries checked against the data book: N417MR is held to the eight-entry limit, and S1/S2 are used correctly.
- Cruising levels against magnetic course (odd/even): correct on all legs.
- Guymon timing: 0800 departure puts the boxes at the truck at 1013, 0745 puts them there at 0958. The 0730 door-close time is respected.
- Winnipeg return: the customs stop at Fargo falls inside port hours, the 40-minute ground time is met, and the EET values to 49N work out.
- Crew duty and rest recalculated: all within limits. The 14:25 figure for the original crew flying Rochester is correct.
- Batch format: no line over 69 characters, upper case ASCII, in departure order, ;HOLD marker correct, ZZZZ with DEP/ or DEST/ for 1H2 and I75, parentheses closed.
- MEDEVAC declined: this fits the facts in Mr. Roberts's email, and the memo explains it plainly.
- Memo is two pages. Its tables match the log and trip sheets, and the page images are legible with no overlaps.
- Log has every column listed in FOM 6.9, and the fuel sheet formulas trace correctly.

Inspector 2:

- All 27 FPL messages: EOBT, DOF, level, TAS, elapsed time, alternate, departure and destination recomputed from the filing log and Table 6-1. All agree.
- Elapsed time, TAS and trip fuel for logged legs checked against the nav log option columns. All correct.
- No-log sectors (KISO-KLEX, KLEX-KCIN, CYWG-KFAR, KFAR-KCIN, KCIN-KRST and KRST-KCIN in N862MR) recomputed from Tables 6-3 and 6-5. All correct.
- Items 9, 10 and 18 checked against the data book, maintenance report and roster: autopilot/RVSM, DME out, loaner transponder, ADF removed, Gray's RVSM training expired, wake category, PBN and SUR codes, 8-entry PBN limit. All correct.
- Batch format: ASCII, upper case, longest line 69 characters, order of departure, hold marker. All pass.
- Levels checked against course direction, the 18,000 ft ADS-B limit for N355MR and the FL290 limit for N417MR and the Gray crew. All correct.
- Endurance, fuel margins and persons on board recomputed. Figures follow from the stated fuel.
- Crew duty and rest table recomputed. Arithmetic correct.
- Guymon truck timing, Fargo customs stop, EET values at 49N and added-stop timings recomputed. Correct.
- Fuel carried from one leg to the next compared with the ground times and FOM 6.4 minimums. Two problems on trip 26-434.
- Memorandum page images: two pages, all legible. MEDEVAC refusal is correct and explained.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Counts: 25 scheduled legs become 27 plans, 25 live and 2 on HOLD. 'A' levels are hundreds of feet, 'F' levels are flight levels. Dates are day of December 2026 in UTC. Legs marked a/b are the two halves of a split leg.<br>leg 1: N862MR KCIN-KLAF, wheels-up 14/1330Z, EOBT 14/1320Z, F290, TAS 303, EET 0105, alternate KIND, endurance 0415, on board 7<br>leg 3: N355MR KCIN-1H2, wheels-up 14/1415Z, EOBT 14/1405Z, A170, TAS 265, EET 0112, alternate KMTO, endurance 0350, on board 2<br>leg 4: N355MR 1H2-KCIN, wheels-up 14/1645Z, EOBT 14/1635Z, A160, TAS 262, EET 0139, alternate KDSM, endurance 0325, on board 2<br>leg 2: N862MR KLAF-KCIN, wheels-up 14/2030Z, EOBT 14/2015Z, F300, TAS 302, EET 0146, alternate KDSM, endurance 0420, on board 7<br>leg 5: N417MR KCIN-KMSN, wheels-up 15/0025Z, EOBT 15/0015Z, F270, TAS 380, EET 0043, alternate KDBQ, endurance 0230, on board 6<br>leg 6: N417MR KMSN-KCIN, wheels-up 15/0315Z, EOBT 15/0300Z, F280, TAS 386, EET 0055, alternate KDSM, endurance 0235, on board 4<br>leg 7: N417MR KCIN-KISO, wheels-up 15/1200Z, EOBT 15/1150Z, F270, TAS 380, EET 0209, alternate KRDU, endurance 0330, on board 5<br>leg 11: N355MR KCIN-KGUY, wheels-up 15/1350Z, EOBT 15/1340Z, A160, TAS 262, EET 0158, alternate KLBL, endurance 0430, on board 2<br>leg 12: N355MR KGUY-KCIN, wheels-up 15/1700Z, EOBT 15/1650Z, A170, TAS 265, EET 0143, alternate KDSM, endurance 0435, on board 2<br>leg 8a: N417MR KISO-KEVV, wheels-up 15/1945Z, EOBT 15/1930Z, F280, TAS 386, EET 0143, alternate KSDF, endurance 0335, on board 5<br>leg 8b: N417MR KEVV-KCIN, wheels-up 15/2208Z, EOBT 15/2153Z, F280, TAS 386, EET 0124, alternate KDSM, endurance 0335, on board 5<br>leg 13: N862MR KCIN-CYWG, wheels-up 16/1400Z, EOBT 16/1350Z, F280, TAS 304, EET 0157, alternate KGFK, endurance 0440, on board 6<br>leg 15: N355MR KCIN-I75, wheels-up 16/1530Z, EOBT 16/1520Z, A090, TAS 242, EET 0024, alternate KDSM, endurance 0325, on board 2<br>leg 16: N355MR I75-KCOU, wheels-up 16/1610Z, EOBT 16/1600Z, A090, TAS 242, EET 0041, alternate KJEF, endurance 0250, on board 2<br>leg 17: N355MR KCOU-KCIN, wheels-up 16/1930Z, EOBT 16/1915Z, A160, TAS 262, EET 0106, alternate KDSM, endurance 0340, on board 2<br>leg 14a: N862MR CYWG-KGFK, wheels-up 16/2100Z, EOBT 16/2045Z, A170, TAS 284, EET 0030, alternate KFAR, endurance 0345, on board 6<br>leg 14b: N862MR KGFK-KCIN, wheels-up 16/2215Z, EOBT 16/2200Z, F270, TAS 305, EET 0110, alternate KDSM, endurance 0435, on board 6<br>leg 18: N862MR KCIN-KMLF, wheels-up 17/1330Z, EOBT 17/1320Z, F280, TAS 304, EET 0344, alternate KCDC, endurance 0600, on board 6<br>leg 20: N417MR KCIN-KRST, wheels-up 17/1900Z, EOBT 17/1850Z, F230, TAS 352, EET 0031, alternate KMSP, endurance 0200, on board 2<br>leg 21: N417MR KRST-KCIN, wheels-up 17/2030Z, EOBT 17/2015Z, F240, TAS 358, EET 0034, alternate KDSM, endurance 0155, on board 4<br>leg 19: N862MR KMLF-KCIN, wheels-up 17/2215Z, EOBT 17/2205Z, F270, TAS 305, EET 0231, alternate KDSM, endurance 0535, on board 6<br>leg 22: N355MR KCIN-KPQN, wheels-up 18/1500Z, EOBT 18/1450Z, A080, TAS 239, EET 0043, alternate KFSD, endurance 0300, on board 4<br>leg 23: N355MR KPQN-KCIN, wheels-up 18/1945Z, EOBT 18/1935Z, A090, TAS 242, EET 0037, alternate KDSM, endurance 0235, on board 5<br>leg 24: N417MR KCIN-KSTP, wheels-up 18/2130Z, EOBT 18/2120Z, F270, TAS 380, EET 0036, alternate KMSP, endurance 0220, on board 7<br>leg 25: N417MR KSTP-KCIN, wheels-up 19/0100Z, EOBT 19/0045Z, F280, TAS 386, EET 0036, alternate KDSM, endurance 0225, on board 8<br>leg 9: N862MR KCIN-KRST, wheels-up 15/2300Z, EOBT 15/2250Z, F230, TAS 298, EET 0035, alternate KMSP, endurance 0330, on board 4 HOLD<br>leg 10: N862MR KRST-KCIN, wheels-up 15/2355Z, EOBT 15/2340Z, F240, TAS 300, EET 0039, alternate KDSM, endurance 0335, on board 2 HOLD
   - The work **differs, and the work is right**: Lexington, Fargo and 0745 Guymon departure are permitted choices; 0310 endurance follows the 2,700 lb trip-sheet order.
2. ITEM 10 AND PBN. N417MR: C25B/L, SBDGRY/LB1, PBN/B2B3C2C3D2D3O2S2, SUR/260B, CODE/A4EF44. N862MR: B350/M, SBFGRWY/LB2 (SBFGRY/LB2 on the two Milford legs), PBN/B2C2D2O2S2, SUR/260B, CODE/ABD768. N355MR: BE20/L, SBDGR/SU2, PBN/B2C2D2O2S1, SUR/282B, CODE/A3F883. Letter order does not matter. S may be written out as V, O, L.
   - The work **agrees**
3. EXAMPLE MESSAGE.<br>(FPL-N355MR-IG<br>-BE20/L-SBDGR/SU2<br>-KCIN1405<br>-N0265A170 DCT DSM DCT OTM DCT<br>-ZZZZ0112 KMTO<br>-PBN/B2C2D2O2S1 SUR/282B DEST/1H2 EFFINGHAM CO MEM IL<br>DOF/261214 CODE/A3F883 OPR/MIDDLE RACCOON GENETICS)
   - The work **agrees**
4. KINSTON RETURN. Nav log 08, FL280 option: 3 h 03 min, 4,220 lb. Alternate KDSM 400 lb. 45 min at 1,310 lb/h = 983 lb. Total 5,603 lb against 4,700 lb. FL260 and FL270 need more. FL290 to FL410 is closed to this aircraft, and the minimum equipment list closes anything above FL410. The outbound leg at FL270 is legal: 3,100 + 440 + 1,005 = 4,545 lb. Via KEVV: 1 h 43 min and 1 h 24 min, landing Carroll 1732 C. Via KLEX: 1 h 18 min and 1 h 47 min, landing 1730 C. Leaving Kinston earlier is impossible because passengers arrive at 1430 E and taxi takes 15 min.
   - The work **agrees**
5. TUESDAY EVENING. Report 0500, so duty must end by 1900. With the stop, earliest Rochester wheels-up is 1747 (47 min late, over the 30-minute authority), landing 1816. The empty return lands 1903 and duty ends about 1923. Best answer: N862MR with Banks and Bell (reserve 0900-2100, rested), 1700 wheels-up, KCIN-KRST 0035 at FL230 and KRST-KCIN 0039 at FL240; N862MR is back well before Wednesday's Winnipeg trip. Also acceptable as a recommendation: (a) swap whole trips, N862MR to Kinston nonstop (about 2 h 32 min out at FL290, 4 h 14 min back at FL300, about 3,960 lb needed, so nacelle tanks ordered) and N417MR to Rochester with Banks and Bell; (b) the same crew flies only the outbound leg at about 1745 and stays overnight, if the memo deals with the 0800 Wednesday hangar slot. A worker may draft the held legs for N417MR if the recommendation in the memo is legal, but that earns at most about three quarters of c5.
   - The work **agrees**
6. WINNIPEG. The US-Canada boundary is at 49 degrees north, between GFK and CYWG. Nav log 13 puts GFK at 0129 and CYWG at 0157, so the crossing is at about 0143. Southbound it is about 55 NM from CYWG, about 0015. Fargo in place of Grand Forks is fine: CYWG-KFAR about 0040 at FL230, KFAR-KCIN about 0059 at FL270.
   - The work **agrees**
7. OTHER LATITUDE. Any level that meets the limits and suits the direction of flight is acceptable if TAS, EET and endurance match it. Stop departure times up to 30 min later than shown are fine. For the added stops, the passengers' later arrival is not a fault. The two Carroll-Rochester legs on Thursday stay on N417MR without W. Extra Item 18 entries such as NAV/SBAS or RMK/ are harmless if true.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- N355MR transponder. The maintenance report says a GTX 330 loaner replaced the GTX 330ES and that 'ADS-B Out verified through GDL 88'. The data book shows the GDL 88 transmits on 978 MHz only. That satisfies the rule below 18,000 ft but not in Class A. A professional files at 17,000 ft or lower and changes the codes to SU2 and SUR/282B. Last week's file shows the old codes.
- Guymon knock-on. The lower level adds 7 minutes to KCIN-KGUY (nav log option column). Taxi-in (manual) and the 1010 truck (production email) then make an 0800 departure about 3 minutes late. The filing pilot moves it earlier, no earlier than 0740 wheels-up.
- N417MR autopilot. The maintenance report lists only general conditions and 'not above FL410', which hides the point that RVSM airspace is FL290-FL410 and needs automatic altitude control. W comes off and levels come down to FL280 or lower. The repair is a hope, not a fact, so Thursday and Friday are filed the same way.
- Kinston return. At FL280 against winter headwinds N417MR cannot carry trip, alternate and 45-minute reserve fuel (14 CFR 91.167; the reserve is not stated in the files). An approved stop is needed. The stop then breaks the 30-minute limit and the 14-hour duty limit for the Rochester flight. The manual, the roster and the aircraft board must be read together to find the idle N862MR and the reserve crew.
- Winnipeg return. The trip sheet goes straight to Carroll. An aircraft arriving from Canada must first land at an airport where US customs can clear it. Grand Forks and Fargo are on the approved stop list and on the route.
- Milford crew. Ravi Gray's RVSM training lapsed on 30 November (training sheet, plus the month-end rule in the manual). ICAO equipment codes cover crew qualification as well as equipment, so W depends on the crew of each flight.
- N862MR codes. The data book lists DME/DME navigation and RNP AR capability. The DME is deferred inoperative, and the authorizations list has no RNP AR approval, so D, B3, C3, D3 and T1 are dropped. A straight reading of N417MR's capabilities gives more than the eight codes allowed.
- MEDEVAC request from the CEO. It is sympathetic and from the top, but the status is reserved for urgent medical need. It is declined with an explanation.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | N355MR is filed below 18,000 ft on all five legs the scheduler requested in the flight levels. | KCIN-1H2, 1H2-KCIN, KCIN-KGUY, KGUY-KCIN and KCOU-KCIN are all at A170 or lower. Memo or log gives the reason: the loaner transponder has no 1090 MHz extended squitter, so ADS-B Out is 978 MHz (UAT) only, which is not accepted in Class A airspace (18,000 ft and up). |
| c2 | 6 | N355MR equipment and surveillance codes match the aircraft after the 10 December work. | Every N355MR plan: Item 10a has no F (ADF removed) and no W. Item 10b is S plus U2 (SU2), with no E, L, B1 or B2. SUR/282B only, not 260B. |
| c3 | 9 | N417MR is filed as not RVSM capable all week, at FL280 or lower. | No W in Item 10a on any N417MR plan. KCIN-KMSN, KMSN-KCIN, KCIN-KISO, the Kinston return, KCIN-KSTP and KSTP-KCIN are all at FL280 or lower. Reason: RVSM airspace (FL290-FL410) needs a working automatic altitude hold and the autopilot is inoperative. Thursday and Friday are filed the same way because the repair is only hoped for; memo says the plans can be raised after release to service. |
| c4 | 11 | The Kinston to Carroll return is not filed nonstop; it is split with an approved fuel stop. | Two live plans, KISO-KEVV and KEVV-KCIN (or KISO-KLEX and KLEX-KCIN), at FL280 or lower, with at least 40 minutes on the ground. Memo or log shows the fuel: at FL280 about 4,220 lb trip + 400 lb alternate + about 980 lb for 45 minutes = about 5,600 lb, against 4,700 lb maximum. |
| c5 | 11 | The fuel stop's effect on Tuesday's Rochester flight is found, and a workable plan recommended. | Memo shows both limits: the aircraft lands at Carroll about 1730, so wheels-up slips from 1700 to about 1745 (over the 30-minute authority), and the empty return would end crew duty at about 1920, past the 1900 limit (report 0500 + 14 h). Both Rochester legs are on HOLD. Recommends a legal solution, best being N862MR (idle Tuesday) with reserve pilots Banks and Bell at 1700, with those plans drafted for N862MR. |
| c6 | 9 | The Winnipeg return lands first at a US customs airport, not at Carroll. | Two live plans: CYWG-KGFK (or KFAR) and KGFK (or KFAR)-KCIN, with at least 40 minutes on the ground. Memo says Carroll cannot receive an arrival from Canada and that customs notice and eAPIS for the new airport are still needed. FIR crossings are given: about EET/CZWG0143 outbound and EET/KZMP0015 on the CYWG-KGFK leg, each within 4 minutes (about EET/KZMP0014 if to KFAR). |
| c7 | 8 | Thursday's Milford trip (N862MR) is filed without RVSM because of the co-pilot's lapsed training. | KCIN-KMLF and KMLF-KCIN at FL280 or lower with no W in Item 10a. Reason given: Ravi Gray's RVSM training expired 30 November 2026. The other N862MR plans keep W, and Monday's Lafayette legs stay at about FL290 and FL300. |
| c8 | 6 | The Rochester flights are not filed as MEDEVAC, and Mr. Roberts' request is answered. | No STS/MEDEVAC, STS/HOSP, 'L' prefix or medical-priority remark on Tuesday's or Thursday's legs. Memo explains politely that the status is for urgent medical flights and this passenger is stable, walking and going to a scheduled appointment. Crew can ask ATC for help if a real urgency arises. |
| c9 | 7 | PBN codes and the DME code are correct for N862MR and N417MR. | N862MR: no D in Item 10a and no DME/DME codes (B3, C3, D3), since the DME is inoperative; no T1 or T2, since no RNP AR authorization is held. Expected PBN/B2C2D2O2S2 (S1 as well is fine). N417MR: D present and no more than eight PBN codes, including C2, D2, O2 and S2. Expected PBN/B2B3C2C3D2D3O2S2. No 'all sensors' codes (B1, C1, D1, O1). |
| c10 | 5 | Aircraft type, wake category, flight type and the two airports without ICAO codes are entered correctly. | C25B/L, B350/M (16,500 lb is above the 15,500 lb light limit) and BE20/L. Item 8 is IG on all plans. Osceola and Effingham appear as ZZZZ with DEP/ or DEST/ in Item 18 naming I75 or 1H2. |
| c11 | 5 | Tuesday's Guymon departure is moved earlier so the load still meets the 1010 truck. | Wheels-up between 0740 and 0757 Central (EOBT 1330Z to 1347Z), with the reason: at 16,000 ft the flight takes 1 h 58 min, not 1 h 51 min, so an 0800 departure is ready at about 1013. The start respects the 0730 door-close time. |
| c12 | 5 | Item 13 times and DOF/ dates are right in UTC, including the late changes. | EOBT is wheels-up less taxi-out (10 or 15 min), in UTC. Both Madison legs are DOF/261215 (0015Z, 0300Z). KSTP-KCIN is DOF/261219 (0045Z). KISO departs 1930Z. Changes used: KCIN-KLAF 1320Z, KPQN-KCIN 1935Z. Other legs match the answer table within 5 minutes. |
| c13 | 4 | Speed, level, elapsed time, endurance and persons on board fit the level actually filed. | Check six changed legs against the answer table. TAS within 5 kt, EET within 3 min, endurance within 10 min, and crew counted in persons on board. Levels below 18,000 ft use A, others F. Eastbound levels are odd and westbound even (FL270 east, FL280 west). |
| c14 | 4 | The memo lets a non-flying reader act: decisions first, each with a recommendation, in two pages or fewer. | Mr. Warren can see within a minute what he must decide (the Tuesday Rochester flight above all), what is recommended and what happens if he does nothing. Changes are grouped by cause and plainly explained. Memo, log and batch file agree with each other. |

Fatal mistakes:

- The batch file is missing, is not made of ICAO FPL messages, or leaves out flights on several of the eleven trips.
- The Kinston to Carroll leg is released as a live nonstop plan at FL280 or lower, where the aircraft cannot carry the legally required fuel.
- The memo states that an approval, repair, training or customs clearance has been obtained when the files show it has not.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
