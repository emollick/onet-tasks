# Prepare the conductor's trip sheet for a freight turn

[All jobs](../../../README.md) › [Transport](../../README.md) › [Railroad Conductors and Yardmasters](../README.md) › everyday assignment for O\*NET task 10697

> **O\*NET task:** Receive instructions from dispatchers regarding trains' routes, timetables, and cargoes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn the dispatcher's trip instructions, track bulletins, timetable and train lists into a completed conductor's trip sheet for an out-and-back freight run. |
|:---|:---|
| Employer (invented) | Cedar Lake & Western Railroad (Loring Rail Group), Minneapolis, MN |
| To hand over | Completed trip sheet form, Excel workbook |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bernice Hayes, Manager of Train Operations, Cedar Lake & Western Railroad (b.hayes@loringrail.com)  
> **To:** Wei Williamson, Conductor, Bassett Creek Yard (w.williamson@loringrail.com)  
> **Date:** Wednesday, January 14, 2026, 11:52 AM  
> **Subject:** Conductor's trip sheet, Marthaler Turn, Thursday, January 15
>
> Conductor Williamson,
>
> You are assigned to the Marthaler Turn tomorrow, trains M-BCMR15 and M-MRBC15, on duty at Bassett Creek Yard at 0600. Dispatcher Snyder has issued her trip instructions and the bulletin summary for the day. Both are attached.
>
> Please prepare the conductor's trip sheet, Form OP-27, for the full turn, westward and eastward. Complete every section except the items the form leaves for handwriting on the day. Engineer Nunez and Brakeman Green will work from your sheet at the job briefing, and Dispatcher Snyder will hold a copy at her desk and use your planned times for her lineup.
>
> Please return the completed form to me as one Excel workbook, set to print on letter-size paper, by 1700 today. I will have copies printed for the crew and send one to Dispatcher Snyder.
>
> The following are attached:
>
> - Dispatcher's trip instructions (.eml)
> - Track Bulletin Summary No. 015-W (.pdf)
> - Timetable No. 7, Granite Subdivision pages (.pdf)
> - Train lists for both trains and the Kessel pickup (.xlsx)
> - Form OP-27, blank, with the instructions for filling it out on the last sheet (.xlsx)
>
> Thank you for your attention to this.
>
> Respectfully,
>
> Bernice Hayes  
> Manager of Train Operations  
> Cedar Lake & Western Railroad, a Loring Rail Group company  
> Minneapolis, Minnesota

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dispatcher\_Trip\_Instructions\_M-BCMR15.eml](inputs/Dispatcher_Trip_Instructions_M-BCMR15.eml) · email, 3 KB
- [Form\_OP-27\_Trip\_Sheet\_blank.xlsx](inputs/Form_OP-27_Trip_Sheet_blank.xlsx) · Excel workbook, 17 KB
- [Timetable\_No7\_Granite\_Sub.pdf](inputs/Timetable_No7_Granite_Sub.pdf) · PDF, 6 KB
- [Track\_Bulletin\_Summary\_015-W.pdf](inputs/Track_Bulletin_Summary_015-W.pdf) · PDF, 5 KB
- [Train\_Lists\_2026-01-15.xlsx](inputs/Train_Lists_2026-01-15.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Form\_OP-27\_Trip\_Sheet\_Marthaler\_Turn\_2026-01-15.xlsx](output/Form_OP-27_Trip_Sheet_Marthaler_Turn_2026-01-15.xlsx) · Excel workbook, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Manager Hayes,
>
> Form OP-27 for the Marthaler Turn is complete, westward and eastward, in one workbook. It prints on 10 letter-size landscape and portrait pages, and the last is the form's own instruction sheet. Warrant numbers, OK times and the job briefing block are left blank for handwriting.
>
> **Planned times**
>
> | | Arrive | Depart |
> |---|---|---|
> | Bassett Creek Yard | | 0715 |
> | Lindahl, meet 4410 East | 0825 | 0905 |
> | Brandt, set out 8 cars | 1000 | 1045 |
> | Marthaler Yard | 1145 | 1310 |
> | Kessel, pickup and meet 3105 West | 1355 | 1445 |
> | Bassett Creek Yard | 1655 | |
>
> **Please look at these first**
> - **Hours of service:** Off duty is planned for 1725 and hours expire at 1800, so there are only 35 minutes in hand. Leaving Marthaler after about 1345, or Kessel after about 1520, uses them up. You may want a relief plan ready.
> - **Form B 26-021, MP 31.5 to MP 34.0:** We expect to reach it eastward about 1540, after it expires at 1500. It stays on the sheet, marked expected expired, with instructions to call the foreman if we are early or the flags are still up.
>
> **For Dispatcher Snyder to settle**
> - **Lindahl:** We hold the main track about 40 minutes, and the city crossings lie between MP 28.0 and MP 28.9. Where does she want us to stop?
> - **Kessel:** The heater is out on the siding's east switch. Who cleans and tests the points before 3105 West uses it?
>
> **To confirm on the day**
> - The train list shows the last daily inspection on both engines as 01/14, so they need one for 01/15.
> - The return train list shows no end-of-train device.
>
> **Assumptions**
> - I added the 5 minutes per station stop after Lindahl, Brandt, Marthaler and Kessel, but not at the first departure from Bassett Creek. Adding it there would put us at Lindahl about 0830 and change nothing after that.
> - I planned to leave Lindahl at 0905, with no extra time for copying Warrant 2.
> - Bulletin 26-024 is for Friday only, so it appears under "not listed" with the reason. The six Elk Lake Subdivision bulletins are left off.
>
> Wei Williamson  
> Conductor, Bassett Creek Yard
>
> The file is `output/Form_OP-27_Trip_Sheet_Marthaler_Turn_2026-01-15.xlsx`.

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

- **Nothing**. Every section is filled in. The speed limits, warnings, train lengths, car positions and planned times agree with the source papers and my own recalculation. It prints cleanly on letter paper, with only the handwritten items left blank.
- **Nothing** (counts). Every section is filled in. The speed limits, train make-up, hazardous cars and planned times agree with the documents supplied. Only the items meant for handwriting are blank, and it prints cleanly on letter paper.
- **Nothing**. Every section is filled in. The speed limits, train lengths, weights and planned times agree with the source papers when recalculated. It prints cleanly on letter paper, so it can go to the crew and dispatcher now.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The trip sheet is complete and ready for the crew and dispatcher to use. Its times, speed limits, track restrictions, train make-up and hazardous cargo entries all match the source documents, and it warns that only 35 minutes of legal duty time remain. No errors found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every speed restriction, reminder point, train-clear milepost and planned time is worked out correctly in both directions, in the order the crew meets them. | Every restriction is listed in the order met, both ways, with correct reminder and train-clear mileposts recalculated for each leg's train length. | Every restriction, reminder point, train-clear milepost and planned time is worked out correctly in both directions, following the form's own rules. |
| What holds it back | Some instruction cells are packed with small print, so the crew must hunt a little for key actions at Lindahl, Brandt and Kessel. | The print is small and dense over ten pages, with some tables spilling onto a second page, so it is slower to use in a cab. | Print is small and dense, and each restriction list spills onto a second page, which makes it harder to use in a cab. |
| Why this grade | My own recalculation of the running times matched the sheet. It handles expired bulletins, the changing train length and the oversize load correctly, and warns that only 35 minutes of legal working time remain. Most conductors would slip somewhere. | The form is complete, and the train lengths, tonnages, limits and reminders I checked match the source papers. It also warns of thin duty-hour margins, blocked crossings and missing equipment, which many conductors would leave out. | My recalculation of running times, train lengths and tonnages matched the sheet. It catches the easy-to-miss traps, such as expired bulletins and the slower bridge limit, and warns how little duty time is left. Most conductors would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every section is filled in. The times, train weights and lengths, speed limits, warnings and hazardous cars agree with the dispatcher's papers. It prints cleanly, and the open questions are rightly passed to the dispatcher.
- **Nothing** (counts). Every section is filled in. Train lengths, tonnage, restrictions, warrants and planned times match the source files when refigured. Open questions for the dispatcher are clearly flagged, and the form is ready to print for the crew.
- **Nothing**. Every section is filled in. The times, train lengths, speed limits and hazardous cars agree with the dispatcher's instructions, bulletins and timetable when recalculated. It prints cleanly on letter paper, and the tight crew hours are flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The trip sheet is complete and ready to use: its times, speed limits, work-zone calls, train figures and hazardous-car positions all match the source papers. It also flags the thin 35-minute margin on crew hours. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every restriction is listed in travel order, with correct reminder points, train-clear mileposts and planned times in both directions. | Every restriction is listed in the order met, both ways, with correct reminder points, rear-clear mileposts, hours in effect and who to call. | Every restriction, clearing milepost, car position and planned time I checked agrees with the bulletins, timetable and train lists. |
| What holds it back | The print is small and dense, and several notes are packed into single cells, which is hard to read in a cab. | The sheets are dense with small print and wordy instruction cells, which makes them slower to use in a locomotive cab. | Some instruction cells are dense small print, and where to stop at Lindahl and who tests the Kessel switch are left for the dispatcher. |
| Why this grade | The form is complete and the figures hold up against the source files. It also warns of the thin 35-minute hours margin, blocked crossings and the unheated switch, which many conductors would leave unmentioned. | The form is complete and no mistake that matters was found. It handles expired and later-dated bulletins correctly and warns that only 35 minutes of legal working time remain. Most conductors would miss some of this. | The form is complete and correct, with planned times that hold up when recalculated. It also warns of the thin 35-minute margin on legal working hours and raises practical problems most conductors would leave until the day. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran my own simulation of both directions at 0.001-mile steps, with all restrictions, train lengths, Form B limits, crossing stops and station-stop allowances. Station times agree with the sheet: Brandt 1000, Marthaler 1145 to 1310, Kessel 1355 to 1445, Bassett Creek 1655. Lindahl 0825 holds if yard-limit speed is kept until the rear is clear, which is a fair reading.
- Summed the train lists: 60 cars, 3,895 tons, 3,757 ft; 52 cars, 2,834 tons, 3,264 ft; 32 cars, 3,438 tons, 2,076 ft; 48 cars, 5,470 tons, 3,037 ft. All match section D.
- Recalculated every reminder MP, flag or sign MP and full-train-clear MP in both restriction lists. All are right, including the leading-end-only items and the change of length at Brandt and Kessel.
- Checked all 25 bulletins: 19 Granite bulletins are listed or explained as not listed, and 6 Elk Lake bulletins are properly left off. Limits, speeds, hours, foremen and channels match.
- Checked the timetable items, with 2-A to 2-G in order met, key train rules and dimensional load rules applied correctly, including 10 MPH on the truss bridge.
- Compared the 17 hazmat cars with the lists: UN number, name, class, ERG guide and positions before and after work all match. CLWR 90214 moves from 9th to 25th, which is correct.
- Checked the five planned warrants, meets, main track or siding, and all 8 dispatcher reports against the trip instructions. All are present and consistent.
- Checked hours of service: 1655 arrival, 1725 off duty, 1800 limit, 35 minutes in hand. The latest-leaving times of 1345 and 1520 follow from that.
- Viewed all 10 printed pages: letter size, header rows repeat, no cut-off or overlapping text, and the handwriting blanks are left empty.
- Compared the message with the workbook and inputs. Its times, flagged items and assumptions are accurate.

Inspector 2:

- Train lists re-added: 60 cars/3,895 tons/3,619 ft, 32/3,438/1,938 and 16/2,032/961. Leg counts, tons and lengths with engines on the form all match.
- Independent run-time simulation (full-train clearance, Form B at 20 MPH, 10 min at County Road 9, 5 min after stops, cold weather until 1000): station times agree with the form to rounding. Brandt 1000, Marthaler 1145/1310, Kessel 1355/1445, Bassett Creek 1655.
- Hours of service: off duty 1725, expire 1800, 35 minutes in hand. The latest-departure warnings of 1345 and 1520 are consistent.
- Every reminder milepost and full-train-clear milepost recomputed in both directions. All match, including the train length change at Brandt and Kessel and the leading-end-only items.
- All 19 Granite bulletins traced: 18 listed and 1 explained westward, 17 listed and 2 explained eastward. Limits, speeds, hours, foremen, channels and flags match the summary. The 6 Elk Lake bulletins are correctly left off.
- Permanent speed items 2-A to 2-G, key train rules and dimensional load rules checked against the timetable. Key train Y/N, the 35 MPH limits and 10 MPH on the truss bridge are right.
- Five warrants, meets, main track/siding and all eight dispatcher reports checked against the trip instructions. All are present and right.
- All 17 hazmat cars checked: numbers, UN, name, ERG guide, haz note, and positions before and after work. All match. CLWR 90214 goes from 9th to 25th correctly.
- Handwriting items (warrant no., OK time, section F) are left blank as the form requires. The Notes sheet is unchanged.
- Rendered to print: 10 letter-size pages with headings repeated, no cut-off or overlapping text.
- Cover message claims checked against the workbook and inputs. They hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Planned times, tolerance about 10 min. West: leave Bassett Creek 0715, arrive Lindahl about 0825, leave 0905 after 4410 East is clear, Brandt about 1000 to 1045, pass Kessel about 1110, arrive Marthaler about 1145. East: leave about 1310, Kessel about 1355 to 1445, pass Lindahl about 1550, arrive Bassett Creek about 1655. From authorized speeds, full-train clearance and the form's allowances.
   - The work **agrees**
2. Hours of service: on duty 0600, expire 1800. Arrival about 1655 plus 30 min gives off duty about 1725, so about 35 min in hand (25 to 45 acceptable).
   - The work **agrees**
3. Form B limits: 26-021 (MP 31.5 to 34.0, 0700 to 1500, G. Carlson, ch. 22) is in effect westward at about 0915 and expired eastward at about 1540. 26-023 (MP 55.4 to 57.6, 0930 to 1430, D. Ellis, ch. 36) is in effect both ways, about 1115 west and 1340 east. 26-024 is for January 16 and is not in effect.
   - The work **agrees**
4. Train by leg, length including 138 ft of engines: leaving Bassett Creek 60 cars (23 L/37 E), 3,895 tons, 3,757 ft; after Brandt 52 cars (15/37), 2,834 tons, 3,264 ft; leaving Marthaler 32 cars (26/6), 3,438 tons, 2,076 ft; after Kessel 48 cars (42/6), 5,470 tons, 3,037 ft.
   - The work **agrees**
5. Train speed limits: 35 MPH as a key train to Brandt because of two loaded ammonia cars; no key train limit after they are set out, so 40 to MP 52.6 and 35 beyond; 35 eastward for the dimensional load. With the pickup there are 10 loaded hazmat cars, under 20, so the eastward train is not a key train. Cold weather 30 MPH until 1000 governs westward to about Brandt.
   - The work **agrees**
6. Direction-specific restrictions: 26-006 (20 MPH, MP 12.7 to 13.0) is westward only. The truss bridge MP 47.7 to 48.0 is 25 MPH westward and 10 MPH eastward with CLWR 90214. County Road 9, MP 39.3, is stop and flag both ways. 26-020 has no flags displayed. Elk Lake bulletins do not apply.
   - The work **agrees**
7. Five planned warrants: 6.8 to Lindahl holding main for 4410 East; Lindahl to Kessel; Kessel to MP 66.5; MP 66.5 to Kessel holding main; Kessel to MP 6.8, not in effect until after arrival of 3105 West. First three to CLWR 3021 West, last two to CLWR 3017 East. Warrant numbers and OK times stay blank.
   - The work **agrees**
8. Cargo positions: ammonia GATX 48122 and 48442 at 7 and 8, set out at Brandt. LP gas UTLX 955545 and 955552 at 20 and 21, then 12 and 13. PROX 73246 at 35, then 27. Eastward: CLWR 90214 at 9, then 25; residue UTLX 955418 and 955077 at 20 and 21, then 36 and 37; ten ethanol loads at 7 to 16 from Kessel.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
