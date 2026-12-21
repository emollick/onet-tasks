# Diagnose phone troubles and plan Saturday repairs

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 11656 of [Telecommunications Equipment Installers and Repairers, Except Line Installers](../../../jobs/49-repair/49-2022.00-telecommunications-equipment-installers-and/README.md)

> **O\*NET task:** Analyze test readings, computer printouts, and trouble reports to determine equipment repair needs and required repair methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/49-repair/49-2022.00-telecommunications-equipment-installers-and/11656-everyday-turn-apartment-coax-readings-into-repair/README.md).

| What was asked | Analyze 22 trouble tickets, line test readings and a switch printout to find each fault, then write the repair job list for a Saturday crew. |
|:---|:---|
| Employer (invented) | Nashaway Electric & Gas Company, Worcester Operations Center, Worcester, MA |
| To hand over | Excel workbook with ticket analysis, repair job list and material pull list |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **20 minutes**, so 95.2% of a person's time is saved (three judges: 19 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-26-02217**  
> **Nashaway Electric & Gas Company – Telecom Operations, Worcester Operations Center**  
> **Opened:** Thu 02/19/2026 11:42  
> **Requested by:** Kavita Nichols, Telecom Supervisor (kavita.nichols@nashawayeg.com)  
> **Assigned to:** Telecom test desk  
> **Due:** Fri 02/20/2026 10:00  
> **Subject:** Analyze open WOC phone troubles, repair sheet for Saturday
>
> Between meetings so this is quick. We're at 22 open tickets on PBX1 at WOC and I have Dwight Mejia, Jordan Guerrero and Chidi Hoffman in Saturday 02/21, 07:00 to 15:30, with the bucket truck and the manhole trailer. I want them fixing, not re-testing.
>
> Jordan and Chidi finished testing yesterday. Go through the tickets, their readings, the T1 print and this morning's switch report and work out what is actually wrong with each one.
>
> Send me one Excel workbook:
>
> 1. Every ticket, one line each: what the trouble is, where it is (give me footage and the splice, terminal or port if it's in the plant or switch), the readings that say so, and the fix.
> 2. Repair jobs for the crew, in the order to do them. One job per actual trouble, not per ticket. Tickets it clears, location, how to repair it, people and hours, and the test it has to pass before we close. If a trouble is hitting lines nobody has called in yet, list those extensions on the job too.
> 3. Material to pull, by job, against what's on the shelf.
>
> If something shouldn't wait for Saturday, put it at the top and mark it. I can send Jordan today. If it won't all fit in the day, show me what rolls to Monday.
>
> Dwight will print the job list and work from it, so write it for him.
>
> Attached: open tickets, line tests, T1 print, switch maintenance report, cable and station record, cable plant diagram, stock list.
>
> KN

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PBX1\_maintenance\_report\_0219.txt](inputs/PBX1_maintenance_report_0219.txt) · text, 5 KB
- [T1\_test\_print\_0218.txt](inputs/T1_test_print_0218.txt) · text, 2 KB
- [WOC\_cable\_and\_station\_record.xlsx](inputs/WOC_cable_and_station_record.xlsx) · Excel workbook, 12 KB
- [WOC\_cable\_plant\_diagram.pdf](inputs/WOC_cable_plant_diagram.pdf) · PDF, 3 KB
- [line\_tests\_0218.xlsx](inputs/line_tests_0218.xlsx) · Excel workbook, 15 KB
- [telecom\_stock\_WOC\_0219.csv](inputs/telecom_stock_WOC_0219.csv) · CSV table, 1 KB
- [trouble\_tickets\_WOC\_open\_0219.xlsx](inputs/trouble_tickets_WOC_open_0219.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO-26-02217\_WOC\_repair\_sheet.xlsx](output/WO-26-02217_WOC_repair_sheet.xlsx) · Excel workbook, 34 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Kavita, the repair workbook is ready. The 22 tickets come down to 12 actual troubles, plus one ticket with nothing wrong. All but two should be closed by the end of Saturday.
>
> **Today, can't wait: Job 1, switch pack 01B03**
> - It died Tuesday at 21:14 and took 13 lines down. One is Bldg 3 fire panel line 1.
> - Another is the **elevator Car 1 emergency phone (2190)**, which nobody has called in. Please tell Facilities now.
> - Send Jordan with one of the two spare packs on the shelf. It should take about 1.5 hours with testing.
>
> **Also on Jordan's list today, about 1.75 hours.** These can slide to Friday.
> - **Will-call window:** replace a shorted protector.
> - **Storm callout line 2358:** move it to a clean pair.
> - **Dispatch T1:** put his temporary cord back up, tied overhead. The house cable is bad, not the carrier's side. This needs your OK, because outside calls drop for about 5 minutes.
>
> **Saturday**
> - **Dwight and Chidi:** the wet splice in MH-3, then the wind-damaged splice at pole P-6. They have no slack. If MH-3 isn't closed by 12:15, P-6 rolls to Monday.
> - **Jordan:** the new T1 cable, then six smaller jobs.
>
> **Rolls past Saturday**
> - **Receiving office 2248 goes to Monday.** It needs two people for about 2.25 hours to pull a new station cable.
> - **Wash bay 2318 will work Saturday, but the ticket stays open.** The weatherproof jack is out of stock and due Wed 02/25.
>
> **Close now:** INC0048121. The conference room phone was down only during the 02/13 UPS battery change.
>
> **Needed from you before Saturday**
> 1. The confined space permit for MH-3, 07:30.
> 2. Yard clearance under the 13.8 kV feeder, P-1 to P-6, 12:15 to 15:15.
> 3. Notice to Facilities and the fire alarm monitoring company for today and Saturday. Both Bldg 3 panel lines run through the MH-3 splice.
> 4. Notice to Dispatch of another 5-minute drop Saturday, about 10:15.
> 5. Lashing wire and clamps for P-6. They aren't on the stock list, so check the truck.
>
> The hours and crew split are my estimates, so have Dwight look them over. He can print the "2 Repair jobs" sheet: page one is the day's schedule, then a card for each job.
>
> The workbook is `/work/output/WO-26-02217_WOC_repair_sheet.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The faults, locations, repairs and materials are right, and the urgent fire panel and elevator job is first. But nobody is scheduled for the tests that prove Saturday's two biggest repairs, so the day's plan needs a short correction.
  - Rework Saturday's schedule so Jordan is at the main frame to test the manhole and pole repairs before each crew packs up, and put that on the job cards. (15 minutes)
  - Change the outside trunk line ticket to close Monday at the earliest, judged on Monday's switch report, because Sunday's report will include Saturday's changeover errors. (4 minutes)
- **20 minutes** (counts). The faults, locations, repairs and parts match the test readings, and the urgent job is flagged. But Saturday's schedule leaves nobody at the main frame to prove the two biggest repairs before the crew leaves.
  - Name who tests the manhole and pole repairs from the main frame before each crew packs up, most likely Jordan, and shift his Saturday jobs to fit. (15 minutes)
  - Change the trunk line ticket from closing Saturday to Monday at the earliest, and judge the repair on Monday's switch report, since Sunday's includes the changeover. (5 minutes)
- **20 minutes**. The faults, locations, repairs and materials are right and clearly written for the crew. But Saturday's two biggest jobs end with tests at the main frame, and the schedule leaves nobody there to do them.
  - Name who tests from the main phone frame before the manhole and pole crews pack up, and shift Jordan's Saturday jobs and times to make room. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The manhole job must be tested from the main frame, 1,420 ft away, before the crew pulls out, but nobody is assigned there. Both men are committed to the manhole and Jordan is booked elsewhere. The pole job's main-frame test has the same gap. *(reasoning or advice)*
2. The trunk line ticket is listed as closing Saturday, but its job card requires error-free Sunday and Monday switch reports first. Sunday's report covers Saturday, when the line is unplugged for the changeover, so a good repair could appear to fail. Monday is the earliest close. *(reasoning or advice)*

Slips that would do no harm:

1. Job 1's closing test says to call 2215 and check that it rings and talks, but 2215 is the Stores counter fax machine. The test should be dial tone plus one fax sent and one received. *(fact or figure)*

The verdict: The sheet correctly traces all 22 tickets to 12 faults, puts the dead fire-panel and elevator phone lines first, and gives clear job cards. Its weak spot is closing tests: nobody is assigned to the main-frame readings, and the trunk line's closing date contradicts its own test.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Correctly boils 22 tickets down to 12 real troubles with footage and readings, and flags the dead elevator emergency phone nobody had reported. | It traces 22 tickets to 12 real faults with correct locations, and spots the unreported dead elevator emergency phone on the failed switch pack. | It traces all 22 tickets to 12 real faults with correct locations, and catches the dead elevator emergency phone nobody had reported. |
| What holds it back | Nobody is assigned at the main frame to run the closing tests while both men are at the manhole or the pole. | Nobody is scheduled at the main frame for the closing tests on the manhole and pole jobs, so Dwight must rearrange people Saturday. | Nobody is assigned at the main frame to run the manhole and pole closing tests, so Saturday's schedule needs a fix. |
| Why this grade | Every fault is correctly found and located, urgent safety lines go first, and the crew gets printable job cards. The unstaffed test position and early trunk-ticket closing date are real but fixable with a quick schedule change. | The fault-finding is right throughout, the fire panel and elevator lines go first, and Dwight can work from the job cards. The tester-staffing gap and early trunk closing date are fixable with a phone call. | The faults, footages, repairs and parts check out against the test records, and the job cards are ready to print. The staffing gap and early T1 closing date are real, but a supervisor could fix both quickly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Diagnosed all 22 tickets from inputs/ before comparing: 12 troubles plus 1 no-trouble (2155). The work matches on every one.
- Recalculated fault footages at 24.10 ohm/kft (40 F) and 25.67 (68 F): MH-3 about 1,407-1,427 ft, rack pinch about 150 ft from BET, IDF 1-2 cross about 120 ft, dock jack 240 ft, P-6 at 2,288 ft. All agree.
- Checked 'not called in' lines against the station record: 9 on pack 01B03, 5 in CA-3 pairs 51-75, 7 on CA-4. All complete and correct.
- Checked spare ports 01B0406, 01B0403 and 01A0609 and spare pairs CA-3 22, 23 and 24. All unassigned, and the pairs tested clean.
- Checked Saturday hours: 21.75 man-hours available, 20.75 used, no overlaps in named crew times. Arithmetic is right.
- Checked who is free to do each job's pass test. Job 3B, and the MDF part of Job 5, have nobody assigned at the MDF.
- Checked material quantities, stock on hand, bins and SUMIF/status formulas against the stock list. All correct; TC-3003 is rightly shown short.
- Compared the closing tests with the promised close dates. Job 4B conflicts.
- Looked at all 10 page images. Nothing cut off or overlapping that affects use.

Inspector 2:

- Worked out the cause of all 22 tickets from the line tests, switch report, T1 print and records before opening the submission. All 22 diagnoses, locations and duplicates match.
- Checked ticket number, extension, location and user priority for all 22 rows against the ticket file. No mismatches.
- Recalculated the resistance-to-fault footages using 24.10 ohm/kft at 40 F outside and 25.67 at 68 F inside. MH-3 comes out at 1,406-1,427 ft, IDF 1-2 at 117-121 ft, mezz cable at about 150 ft past the BET, and dock jack at 240 ft. All match.
- Checked the CA-4 shield open: 1,610 + 678 = 2,288 ft, and the pair 14 tip open reads 2,286 ft. Both land on the P-6 splice at 2,290 ft, as stated.
- Listed every extension on pack 01B03: 13 lines, 4 ticketed and 9 not called in, including elevator phone 2190. The job card list is complete and correct.
- Listed the uncalled lines on CA-3 pairs 51-75 and on all of CA-4. The lists on Jobs 3B and 5 match the station record.
- Checked the spare ports (01B0403, 01A0609, 01B0406) and spare pairs (CA-3 22, 23, 24). All are unassigned, and the three pairs tested clean.
- Checked the pass limits against the Limits sheet: voltage, insulation, noise, balance, loop within 5%, shield resistance and expected opens lengths. All correct.
- Added up the schedule: 21.75 man-hours available, 20.75 used, 3.25 h for Jordan today. There are no overlaps, and the hours agree between the summary and the job cards.
- Checked the material sheet's SUMIF totals, balances and status flags, and its stock quantities, bins and PO date against the CSV. All correct, with TC-3003 the only shortage.
- Checked safety items: confined space permit, 13.8 kV yard clearance, fire panel lines running through the MH-3 closure, and notice to alarm monitoring. All are on the job cards.
- Looked at all 10 page images. The job cards print whole, with no unreadable or missing content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 22 tickets come down to 12 repair jobs plus one no-repair close-out. INC0048121 (ext 2155) was the 02/13 06:08-06:21 carrier C power-down for the UPS battery change; line and port test good, so close it.
   - The work **agrees**
2. Failed analog circuit pack 01B03 causes INC0048196, 48198, 48202 and 48205 (ext 2931, 2215, 2138, 2336): 0 V from the ports, good cable pairs, major alarm, failed self test after two reseats. Replace the pack (2 on hand). It has 13 assigned lines, so 9 are down unreported: 2042, 2140, 2190, 2219, 2231, 2316, 2411, 2704, 2706. Ext 2190 is the elevator emergency phone and 2931 is fire panel line 1, so do this today, not Saturday.
   - The work **agrees**
3. Water in the CA-3 splice at MH-3 causes INC0048156, 48165, 48187 (repeat of 48156) and 48199 (ext 2342, 2347, 2358): resistance to ground 12k-61k, foreign battery, RFL 33.9-34.4 ohm divided by 24.1 ohm/kft at 40 F gives about 1,405-1,430 ft, and the splice is at 1,420 ft. Pump, gas test, open, dry or re-splice binder 3 (pairs 51-75) and reseal. Other working lines at risk: 2344, 2349, 2352, 2360, 2363, with 2352 and 2360 already logging leakage. Spare pairs 22, 23 and 24 tested clean and can carry the three lines, callout line 2358 first, in the meantime.
   - The work **agrees**
4. Damaged CA-4 aerial splice at pole P-6 (2,290 ft) causes INC0048141, 48171 and 48178 (ext 2409, 2405, 2422). Pair 14 tip is open at 2,286 ft. Shield is open 678 ft past P-1 at 1,610 ft, which is 2,288 ft. Power influence is 92-93 dBrnC with 61 dB balance on all CA-4 pairs tested, so hum is induction from the lost shield, not bad pairs. Re-splice tip, restore the shield bond, rehang and close. Bucket work near 13.8 kV needs clearance.
   - The work **agrees**
5. PRI trouble INC0048174 is the 145 ft demarc extension DMX-1, not the carrier or DS1 pack: 1,842 bit errors in 15 min over DMX-1, zero from the NIU toward the carrier, zero over a temporary cord, and receive pair 2 at 8.2k ohm T-R. Replace it with the 22 AWG shielded T1 cable in stock and retest QRSS 15 min with zero errors.
   - The work **agrees**
6. Single faults in plant and wiring: INC0048117 and 48126 (2064, 2071) are one ring-to-ring cross at IDF 1-2 (3.1 ohm is about 120 ft). INC0048133 (2248) is a ring ground in the station cable about 150 ft past the Bldg 2 BET, at the new racking. INC0048173 (2233) is a short at the dock door 6 jack (59.8 ohm matches 985 ft plus 240 ft). INC0048190 (2209) is a shorted 5-pin protector at the MDF, CA-2 pair 31.
   - The work **agrees**
7. Single faults at station or port: INC0048160 (2318) is a corroded wash bay jack, 655 ohm against about 97 ohm calculated, and wire behind the jack is good. INC0048152 (2702) is the Gate 2 set stuck off hook. INC0048180 (2127) is a dead digital set. INC0048211 (2044) is bad port 01A0511, 2.1 mA loop current; move it to a spare port such as 01A0514 or change the pack.
   - The work **agrees**
8. Material: everything needed is on the shelf except the weatherproof gel jack TC-3003 for the wash bay (0 on hand, due 02/25/26), so fit a standard jack in the existing weatherproof box Saturday as a temporary or hold that job.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
