# Write an access control construction specification

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Security Management Specialists](../README.md) › everyday assignment for O\*NET task 21488

> **O\*NET task:** Develop or review specifications for design or construction of security systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the complete bid-ready access control specification section for a new toxicology laboratory, including how each of its 25 controlled or monitored doors operates. |
|:---|:---|
| Employer (invented) | Sims Bayou Engineers, Houston, TX |
| To hand over | Word specification section with door schedule |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **61 minutes**, so 95.4% of a person's time is saved (three judges: 51 minutes, 61 minutes, 65 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Luz Ramirez, P.E.  
> **To:** Kai Jenkins  
> **Date:** Tuesday, November 17, 2026, 10:52 a.m.  
> **Subject:** Lockwood 28 10 00, need it Friday noon
>
> Kai,
>
> Between meetings, so quickly. I need you to write Section 28 10 00 Access Control for the Lockwood Toxicology job (26-0417). It goes out Issued for Bid on Monday the 23rd and Angela Patel at Ybarra Stroud is compiling the project manual over the weekend.
>
> I want the complete three-part section in Word, ready to drop into the manual, with the sequences of operation and the door-by-door schedule at the back. Every controlled and monitored opening gets a row. The three GCs' access control subs will price from this and then build from it, and the architect is not describing door operation anywhere else, so it all has to be in there.
>
> Don't start from our old master. It's Wiegand readers and standalone panels and you'd spend longer stripping it than writing. Follow TS-04 for format and wording.
>
> What you have:
>
> - Roger and Terry's decisions from the November 5 meeting (Chidi's minutes, final)
> - Door schedule, Rev. C
> - Aisha's hardware sets
> - TY-101, which is done. Don't change it, just match it.
> - Ruben and Luis on fire alarm release and power
> - Project data sheet with codes and the manual's section list
> - TS-04
>
> Cameras and intercom are their own sections and already written. Just handle the interfaces.
>
> One file, 28 10 00 - Access Control.docx, by noon Friday. I'll read it Friday afternoon and seal it over the weekend before it goes to Angela, so send it as you'd want it to go out, not as a draft with notes to me in it.
>
> Thanks,  
> Luz

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0417\_Project\_Data\_Sheet.pdf](inputs/26-0417_Project_Data_Sheet.pdf) · PDF, 4 KB
- [26-0417\_Security\_Meeting\_Minutes\_2026-11-05.docx](inputs/26-0417_Security_Meeting_Minutes_2026-11-05.docx) · Word document, 40 KB
- [26-0417\_TY-101\_Security\_Plan\_95CD.pdf](inputs/26-0417_TY-101_Security_Plan_95CD.pdf) · PDF, 14 KB
- [2614\_08\_71\_00\_Hardware\_Sets\_Extract.pdf](inputs/2614_08_71_00_Hardware_Sets_Extract.pdf) · PDF, 7 KB
- [2614\_A-601\_Door\_Schedule\_RevC.xlsx](inputs/2614_A-601_Door_Schedule_RevC.xlsx) · Excel workbook, 10 KB
- [RE\_26-0417\_FA\_release\_and\_power.eml](inputs/RE_26-0417_FA_release_and_power.eml) · email, 2 KB
- [SBE\_TS-04\_Specification\_Writing\_Standard.docx](inputs/SBE_TS-04_Specification_Writing_Standard.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [28 10 00 - Access Control.docx](output/28%2010%2000%20-%20Access%20Control.docx) · Word document, 57 KB

28 10 00 - Access Control.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="28 10 00 - Access Control.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="28 10 00 - Access Control.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Luz,
>
> Section 28 10 00 is done: three parts, 16 pages, with no notes or blanks. It covers 25 openings, 20 controlled and 5 monitored. The schedule matches Rev. C and TY-101 opening by opening. The sequences are in 3.10 and 3.11, and the schedule is 3.12.
>
> **Please check before you seal**
> 1. **Intercom release (27 51 23).** I didn't have that section. I assumed it furnishes one dry, momentary contact each for 109A and 137C at the Receiving master station, and we cable from there to ACP-1. If it says otherwise, fix the table in 1.09.
> 2. **Product models and code citation.** I had no data sheets or code text, so model numbers and the IBC 1010.2.12 citation for 101A are from memory. Three to look at first:
>    - OnGuard 8.2 support for the controller
>    - whether the Detex sounder can be started and silenced from the panel
>    - the 30-second timer in the Securitron exit button
> 3. **Holidays.** The minutes mention holidays only at 101A, so 100A and 137B keep their weekday hours on holidays. Roger should confirm.
>
> **Where I had to make a call**
> - **Reader licenses:** one block of 16. Twelve of the 64 are free and we need 21.
> - **101A fire alarm release:** Ruben's 2 A contact carries only the 101A lock circuit (0.60 A). All locks together draw up to 7.15 A, and his email keeps every other door locked on alarm.
> - **101A exit button:** holds the doors unlocked at least 30 seconds, for code. The 5-second unlock applies to cards.
> - **101A morning unlock:** takes a staff card used at or after 7:30. An earlier card doesn't count.
> - **Courier interlock:** also blocks the intercom release of 109A while 109B is open or unlocked.
> - **122A:** someone who leaves without a card is still let back in. E-mails include refused cards and PINs.
> - **Exterior door e-mails:** cover the exit-only doors, 130B and 137B as well as forced card doors.
> - **Power:** the lock supply is at least 9.0 A. Batteries are sized with every lock on for the full 4 hours, which is conservative.
> - **Circuits:** LP-1/22 feeds the controller and readers, and LP-1/24 feeds the locks.
> - **Plywood backboard:** no one had claimed it, so it is in this section.
>
> Kai

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 61 minutes | 4 | 0 |
| Without it | 40 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The section is complete, matches the owner's decisions and drawings, and is properly formatted. But two named products cannot do what the text demands, and bidders would price them, so those should be corrected before sealing.
  - Replace the alarm sounder named for the three exit-only doors with one that security software can silence remotely, plus a key switch at the door. (20 minutes)
  - Name an emergency exit button for the main entrance that has the two sets of contacts the text requires, or add a small relay. (10 minutes)
- **40 minutes** (counts). The section is complete, and its door operations, counts and power sizing match the source files. But two named products cannot do what the text demands, which would mislead bidders, so they need swapping before it is sealed.
  - Replace the alarm sounder named for the three exit-only doors with one the security software can silence, plus a key switch, and check the related wording still fits. (25 minutes)
  - Name an emergency exit button for the main entrance with the two sets of contacts the section requires, or add a relay to provide the second. (15 minutes)
- **40 minutes**. The section is complete and matches the owner's decisions, door schedule and drawings. But two named products cannot do what the text requires, and bidders would price them. Both are short fixes before it is sealed.
  - Replace the alarm sounder named for the three exit-only doors with one that can be silenced from the security software, plus a separate key switch at the door. (25 minutes)
  - Name a main entrance exit button with two sets of contacts, or add a relay, so it can both cut lock power and signal the panel. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The alarm sounder named for the three exit-only doors (Detex EAX-2500) resets by its own key or a timer. It has no input for silencing it from the security software, which the owner required. A remotely controlled sounder with a separate key switch is needed. *(does not work)*
2. The emergency exit button named for the main entrance (Securitron EEB) has one set of contacts, but the section requires two: one to cut lock power, one to signal the panel. Name a two-contact button or add a relay. *(does not work)*

Slips that would do no harm:

1. The work-split table powers the main entrance exit button at 12 volts, but the list of equipment on the 12-volt supply leaves it out. The two should match; the load is very small. *(missing)*
2. The cable article names only a manufacturer, Belden, as the reference product. The office writing standard requires a product series as well. Cable types and wire sizes are given, so bidders can still price it. *(missing)*

The verdict: A complete, well-organized section: all 25 doors, their operation, reader and license counts, power sizing and fire alarm release match the project files. But two named products, the main entrance exit button and the exit-door sounder, cannot do what the section requires and need replacing before bid.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every one of the 25 doors has a clear written operation and schedule row that match the owner's decisions, drawings and hardware sets. | Every one of the 25 doors gets a clear written operation and schedule row, matching the owner's decisions, hardware and fire alarm release. | It turns scattered owner, hardware, fire alarm and power decisions into a buildable operating sequence and schedule row for all 25 openings. |
| What holds it back | Two named products, the exit-door sounder and the main-entrance exit button, cannot do what the section's own text requires of them. | Two named products, the exit-door sounder and the main-entrance exit button, cannot do what the section's own text requires. | Two named products, the exit-door sounder and the main entrance exit button, cannot do what the section's own requirements say. |
| Why this grade | It is complete, well coordinated and nearly ready to issue, with licence counts, power sizing and fire release right. Two wrong product names are quick fixes, because the required performance is stated correctly beside them. | It is complete, correctly calculated and ready to issue, catching traps such as license shortfall and battery sizing. Two wrong product names need fixing, but the written requirements are right, so product review should catch them. | Door operation, license count, power sizing and fire release are right and ready to bid. Two named devices don't fit their stated requirements, but those requirements are written out, so submittal review or a short addendum fixes it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **51 minutes**. The door operations, schedule and coordination are complete and match the client's decisions. But two named products cannot do what the section demands, and two wiring instructions at the main exit are wrong, in a document bidders will price and build from.
  - Replace the named main-entrance exit button with one that has two separate sets of contacts and a 30-second timer, as the section itself requires. (20 minutes)
  - Name a different door sounder for the three exit-only doors, one the control panel can start and silence and a key can reset. (20 minutes)
  - Move the main-entrance exit button from 12-volt to the 24-volt lock supply, in the responsibility table and the power supply paragraphs. (8 minutes)
  - Delete the instruction to fit a surge diode at each main-entrance magnetic lock, because it slows the doors' release. (3 minutes)
- **61 minutes** (counts). The door operations, schedule and scope match the client's decisions and are ready to price. A few named products and wiring instructions at the main entrance and exit doors would not work as written, so they need correcting before sealing.
  - Name a main-entrance exit button that has two separate sets of contacts and a 30-second timer, replacing the named model that has only one switched output. (20 minutes)
  - Move the exit button from 12-volt to the 24-volt lock supply in the work-split table, and check the power supply descriptions and loads agree. (8 minutes)
  - Replace the named exit-door sounder with one the control panel can start and silence, keeping the key reset, and check the alternative makers and power wording. (20 minutes)
  - Delete the instruction to add a surge diode at each main-entrance magnetic lock, because it slows the release of the doors. (3 minutes)
  - Check the already written intercom section to confirm it supplies the two door-release contacts this section assumes, and correct the work-split table if not. (10 minutes)
- **65 minutes**. The section is complete and matches the door schedule, drawing and client decisions. But contractors will price and build from it, and two named products cannot do what it requires, while one wiring instruction slows the front-door release.
  - Replace the named exit-only door sounder with one the control panel can start and silence, and check that its loudness, key reset and power wording still fit. (25 minutes)
  - Name a main-entrance exit button with two separate contact sets and a 30-second timer, and move it from 12-volt to the 24-volt lock supply throughout. (25 minutes)
  - Delete the instruction to add a surge diode at each main-entrance magnetic lock, because it slows the lock's release. (5 minutes)
  - Open the firm's finished intercom section and confirm it provides the two door-release contacts this section relies on; align the responsibility table if not. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The section tells the installer to add a surge diode at each magnetic lock on the main entrance. That slows the lock's release, and the named lock already has its own quick-release circuit. The instruction should be removed. *(does not work)*
2. The main-entrance exit button is put on 12-volt power while the locks it releases run on 24 volts. The named button's maker warns this can damage it. It should share the lock supply, and the 12-volt load list omits it. *(does not work)*
3. The named door sounder, Detex EAX-2500, is a stand-alone alarm normally reset by key at the door. It has no remote silencing input, yet the section and the client require reset from the security software. A panel-controlled sounder should be named. *(does not work)*
4. The exit button must have two sets of contacts, one for the locks and one for the control panel. The named Securitron button's wiring shows only one switched output, so it cannot meet the section's own requirement. *(does not work)*

The verdict: A complete, well-organized specification that gets all 25 doors, the reader licenses, power sizing and fire alarm release right. Three equipment details need fixing before bid: a diode that slows the main-door locks, the exit button's power and contacts, and an unsuitable door sounder.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every one of the 25 doors has a clear operating sequence and schedule row that match the client's decisions and the drawings. | Every one of the 25 doors has a correct schedule row and a clear written sequence that matches the client's decisions and the drawings. | Every one of the 25 openings has a clear operating sequence and schedule row matching the client's decisions, door schedule and drawing. |
| What holds it back | Several named parts at the main entrance and exit-only doors cannot do what the section requires, and the lock diode instruction is wrong. | Some main-entrance and sounder details are wrong: named products cannot do what the text requires, and an added diode slows the lock release. | Several named products and wiring details at the main entrance and exit-door sounders do not work as the section itself requires. |
| Why this grade | Complete, well-organized and nearly ready to issue, with licenses, power and door operation worked out correctly. The product errors are real but few, quickly corrected, and partly flagged for checking. Most professionals would leave more gaps. | Complete, well-organised and faithful to the meeting decisions, with sound licence, power and fire-release reasoning. A few product and wiring errors need fixing before sealing, but they are short edits, and the cover message flagged two of those products. | Complete, well organized and faithful to nearly every client decision, so contractors can price it. A few product and wiring errors need correcting before sealing; the cover message flagged some, but not the diode or button voltage. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Openings: compared all 25 rows of 3.12 with A-601 Rev. C, TY-101 and the 08 71 00 sets for from/to, reader side, set, devices and facing. All match: 20 controlled, 5 monitored.
- Readers and licenses: 21 readers counted on TY-101. 64 - 38 - 14 = 12 free, so one block of 16 is right. 13 two-reader modules give 26 ports and 5 spares, which is at least 20 percent of the 21 readers.
- Lock load: recalculated 4.60 A holding and 7.15 A maximum, 8.94 A with 25 percent added. The 9.0 A supply and the 23 Ah battery (4.60 x 4 x 1.25) are right.
- Fire alarm release: matches Ruben's email. Only 101A releases, directly in hardware, with 0.60 A through the 2 A contact, held until the panel is reset, and tested jointly.
- Held-door, unlock and schedule times: all match minutes sections 2 to 4, including the doubled times.
- Sequences for 100A, 101A, 101C/D, 105A, 109A/B, 114A, 122A, 130B, 137A/B/C and the exit-only doors: checked against minutes section 3. They agree, and the interpretations made are disclosed in the message.
- Work split with Divisions 08, 26, 27 and 28 46 00: agrees with the emails and 08 71 00 article 3.06. The assumed intercom contact is disclosed.
- Warranty, training, spares, turnover, point naming, e-mails and testing: all the minutes' requirements are present.
- TS-04 format: header, footer, three parts, automatic numbering, landscape schedule and end line are correct. The file renders to 16 pages as claimed. No brackets, blanks or personal names.
- Internal article references (1.05, 1.06, 1.08, 3.05, 3.07, 3.09 to 3.12): all point to the right article.
- 12 VDC loads: compared the 1.09 table with 2.11.C. The exit push button is missing from 2.11.C.
- Product models: not confirmed against manufacturer data sheets. The message says they are from memory.

Inspector 2:

- Openings: built my own list from A-601 Rev. C, TY-101 and the hardware sets. All 25 are in 3.12 (20 controlled, 5 monitored). From/to sides, hardware sets and devices match.
- Counts: 21 readers; licenses 64 - 38 - 14 = 12 free, so one block of 16 is right; 20 percent spare gives 26 ports on 13 modules. All correct.
- Lock power: 4.60 A holding, 7.15 A maximum, 8.94 A with 25 percent, 23 Ah battery. All correct.
- Minutes items 1.1 to 7.2 against Parts 1 to 3: schedules, held-open times, interlock, e-mails, warranty, training, spares and turnover are all carried through. The choices made on first-card unlock, holidays and e-mail scope are disclosed in the message.
- Fire alarm and power e-mails: only 101A releases, directly in hardware, with 0.60 A on the 2 A contact. Circuits LP-1/22 and LP-1/24 and the work split are correct.
- IBC 2021 Section 1010.2.12 is the right section and title for sensor release. The 30-second button and the 5-foot and 44-inch mounting are consistent with it.
- TS-04 format: header, footer, automatic numbering, first and last lines, file name, banned phrases and personal names checked with no fault found. It renders to 16 pages, as the message says.
- All pages viewed, including landscape pages 15 and 16 rendered from the .docx. Nothing is cut off or overlapping.
- Named products checked against makers' instructions: Securitron Magnalock (M62), Securitron EEB2/EEB3N, Detex EAX-2500 and Bosch DS160. The DS160 fits. The other three conflict with the section as listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The opening schedule has 25 rows: 20 card-controlled (100A, 101A, 101C, 101D, 105A, 109A, 109B, 110A, 110B, 113A, 114A, 120A, 120B, 121A, 121C, 122A, 130A, 136A, 137A, 137C) and 5 monitored only (100B, 115A, 115B, 130B, 137B). The other 12 of the 37 doors, including 121B, are not in the system.
   - The work **agrees**
2. 21 readers: 18 card-only and 3 with keypad (100A, 114A, 122A entry). 122A has two, keypad outside and card-only inside. 26 door contacts, because 101A is a pair.
   - The work **agrees**
3. Installed reader capacity is at least 26 ports: 21 x 1.20 = 25.2, rounded up. That is 13 two-reader modules if one reader is wired per port.
   - The work **agrees**
4. Reader licenses: 38 San Antonio + 14 current Houston lab (still running for 60 days) + 21 new = 73 against 64 owned, so 9 short. They are sold in blocks of 16, so the contract includes one block of 16, giving 80.
   - The work **agrees**
5. 101A is the only fail-safe opening and the only one released by fire alarm. The relay from 28 46 00 drops lock power directly in hardware, not through software, and the doors stay released until the fire alarm panel is reset. Under the 2021 IBC sensor-release rules (1010.2.12): egress-side sensor, unlock on loss of power to sensor or lock, push button 40 to 48 in. above the floor and within 5 ft of the door, marked PUSH TO EXIT, directly interrupting lock power for at least 30 seconds, UL 294 listed.
   - The work **agrees**
6. All other electrified openings are fail-secure with mechanical free egress at all times and are not released on fire alarm. The 45-minute doors 120A, 120B and 130A stay latched.
   - The work **agrees**
7. Lock power with every lock energized at once: 101A 0.60 A + three latch-retraction devices at 1.0 A inrush = 3.00 A + 15 mortise locks x 0.22 A = 3.30 A + 109B strike 0.25 A = 7.15 A. Plus 25 percent = 8.94 A at 24 VDC, so 10 A is the next common size. Batteries carry the panel, readers and locks for 4 hours.
   - The work **agrees**
8. Operation by opening follows the minutes: 101A unlocks 7:30 a.m. to 5:00 p.m. Monday to Friday only after a staff card; 100A needs card and PIN outside 6 a.m. to 6 p.m. weekdays; 109A and 109B interlock by refusing entry only, never egress; held-open alarms are 45 s (101A), 20 s (109A, 109B), 15 s (114A, 122A), 90 s (137A, 137C) and 30 s for the other card doors, doubled for extended-access cardholders.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
