# Write a dig-ticket screening program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21734

> **O\*NET task:** Develop specialized computer software routines, internet-based Geographic Information Systems (GIS) databases, or business applications to customize geographic information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python program that checks each day's dig tickets against a fiber company's buried cables and decides which ones need a locator. |
|:---|:---|
| Employer (invented) | Sugar Creek Utility Locating, Inc., Charlotte, NC |
| To hand over | Zip with Python program, settings file, three output files and a one-page run note |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **30 minutes**, so 97.2% of a person's time is saved (three judges: 30 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Armstrong, Damage Prevention Manager, Richardson Creek Communications  
> **To:** Adaeze Ward, GIS Technician, Sugar Creek Utility Locating (award@sugarcreeklocating.com)  
> **Cc:** Kevin Graham (kgraham@sugarcreeklocating.com); Isabella Crabtree, RCC IT; Reggie Lynch, RCC  
> **Date:** Wednesday, March 11, 2026, 8:17 AM  
> **Subject:** Ticket screening program, Exhibit C, due March 18
>
> Adaeze,
>
> Kevin tells me you are writing the ticket screening program under our agreement. I need it by noon on Wednesday, March 18. Isabella will install it on our server that afternoon, and it goes live on April 1.
>
> Exhibit C, Rev 2 is the specification. Please follow it to the letter, including file names, column names and column order, because our billing import reads them as written.
>
> Send me one zip file containing:
>
> 1. The program, screen_tickets.py, and its settings file.
> 2. The three output files from running it on the March 9 day file against our March 2 facility file.
> 3. A run note of one page or less (.md or .txt) for Isabella: what to install, the command to run, and how to change a distance. She knows servers and Python, not GIS.
>
> Reggie screened 14 of the March 9 tickets by hand. Your results must agree with his on all 14: disposition, reason, nearest facility, hit count, and distance to within a foot. If one does not, find out why before you send anything.
>
> We will run this every night on files you have not seen, with a new facility file each month, so nothing in it may be particular to March 9. A ticket marked CLEAR gets no locator. If the program clears one it should not have, somebody cuts our cable.
>
> Attached:
> - Exhibit_C_Ticket_Screening_Rev2.pdf
> - RCC01_tickets_20260309.json
> - RCC_facilities_20260302.gpkg
> - Hand_screened_20260309.xlsx
>
> Virginia Armstrong  
> Damage Prevention Manager  
> Richardson Creek Communications, Monroe, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exhibit\_C\_Ticket\_Screening\_Rev2.pdf](inputs/Exhibit_C_Ticket_Screening_Rev2.pdf) · PDF, 9 KB
- [Hand\_screened\_20260309.xlsx](inputs/Hand_screened_20260309.xlsx) · Excel workbook, 6 KB
- [RCC01\_tickets\_20260309.json](inputs/RCC01_tickets_20260309.json) · JSON data, 108 KB
- [RCC\_facilities\_20260302.gpkg](inputs/RCC_facilities_20260302.gpkg) · map data, 164 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RCC\_ticket\_screening.zip](output/RCC_ticket_screening.zip) · ZIP archive, 28 KB

Covering note. The graders had it too.

> Virginia,
>
> The zip holds the program, its settings file, the three March 9 output files and Isabella's one-page run note. **The program agrees with Reggie on all 14 tickets**, including every distance to within a foot.
>
> | March 9 result | Tickets |
> |---|---|
> | LOCATE | 55 (49 hits, 6 emergencies) |
> | REVIEW | 10 (5 dig site missing or invalid, 5 past the service area) |
> | CLEAR | 80 |
> | CANCEL | 5 |
> | **Total** | **150** (155 records, 5 older revisions passed over) |
>
> I checked all 150 tickets, plus 1,500 made-up ones, against a second, separately written calculation and found no differences. The closest CLEAR on March 9 is 5.2 ft beyond its screening distance. I ran it on Python 3.11 under Linux. If your server runs Windows, Isabella should repeat the March 9 test described in the run note.
>
> **Planned cable is the main risk.** Exhibit C says proposed facilities do not count. Twelve of the 80 CLEAR tickets are on or close to cable your March 2 file shows as proposed:
>
> - **Larkmeadow Dr:** 260680550, 260681462
> - **Bobolink Ct:** 260680316, 260680588
> - **Vesper Ln:** 260681537
> - **Pressley Bottom Rd:** 260680468, 260681249, 260681285, 260681323, 260681502, 260681655, 260681925
>
> If any of that cable has gone in the ground since March 2, those CLEARs are wrong. The same gap opens whenever cable is buried between monthly files, so you may want a mid-month facility file when that happens.
>
> Exhibit C does not cover these cases, so I chose. Please tell me before April 1 if you want any handled differently:
>
> 1. **Facilities with no location.** If a facility that counts has no usable location, or a facility layer is empty, the run stops and names the problem. No ticket gets a result that night until the file is fixed. I chose this because any CLEAR could be wrong.
> 2. **Blasting left blank or unreadable.** It is read as Y, which adds 75 ft, and the log names the ticket. There were none on March 9.
> 3. **Damaged ticket records.** They still get a row, and the log names them. A record with no readable dig site goes to REVIEW unless it is an emergency or a cancellation.
> 4. **Crew map.** For structures, I read "CLASS (TYPE for structures)" to mean the property itself is named TYPE. Blank codes stay blank on the map.
>
> Isabella should set an alert for failed runs, because a failed run means no tickets were screened. The run note covers this.
>
> Files are in output:
> - RCC_ticket_screening.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 0 |
| Without it | 40 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 150 ticket results matched an independent recalculation, and all 14 hand-checked tickets agree. The settings fault only appears if buried structures are excluded, which the contract currently forbids, and the program then stops safely with a message.
- **Nothing** (the middle answer). It runs, reproduces its own files and matches all 14 hand-checked tickets. The settings fault appears only if someone stops counting pedestals, handholes or vaults, which the contract counts; then it halts with a message and clears nothing wrongly.
- **20 minutes**. The screening is right: it matches all 14 hand-checked tickets and reran identically. But the contract lets the client change the ignore lists through settings alone, and adding any of the three main structure types stops the program.
  - Change the program so pedestals, handholes or vaults can be added to the settings file's ignore list without stopping the run, then retest and confirm the March 9 results are unchanged. (20 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Change the settings checks so any structure type can be ignored, still treat blank types as vaults that count, then test each type and correct the settings notes.
- **40 minutes** (counts). Change the program's settings check so ignored structure types are accepted, with or without a distance, while blank or unknown types still count as vaults; then retest and update the instructions.
- **40 minutes**. Make the program accept any structure type on the ignore list, with or without a distance, still treat blank types as vaults, then update the instructions and retest.

**Confirmed mistakes**

Mistakes that matter:

1. The settings file offers a list of structure types to ignore, but adding pedestals, handholes or vaults stops the program, even with their distance removed. The contract says the client must be able to change these lists without touching the program. *(does not work)*

The verdict: The program screens the March 9 tickets correctly, matches all 14 hand-checked ones, and copes with bad tickets and missing files. Its one fault is that the client cannot switch off a buried structure type through the settings file, as the contract requires.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It matches all 14 hand-screened tickets, reproduces its own outputs exactly, and stops or flags for review rather than wrongly clearing a ticket. | Every March 9 ticket is screened correctly, all 14 hand-checked tickets match, and doubtful data stops the run or is flagged rather than quietly cleared. | Every March 9 screening result matched an independent recalculation, including all 14 hand-checked tickets, and bad inputs stop the run instead of clearing tickets. |
| What holds it back | Adding pedestals, handholes or vaults to the "do not count" list stops the program, though the contract says RCC can change those lists. | RCC cannot add pedestals, handholes or vaults to the do-not-count list without editing the program, which the contract says it must be able to do. | Adding pedestals, handholes or vaults to the ignore list stops the program, so that contract-promised change needs a code edit. |
| Why this grade | The program ran first time, agreed with every hand check and handled damaged records safely. The one contract fault affects a rare settings change and stops with a clear message, so it cannot cause a cut cable. | My independent recalculation matched all 150 tickets, and the outputs reproduce exactly. The one settings fault stops with a clear message instead of wrongly clearing a dig, and affects a change RCC would seldom make. | The program installs easily, gives correct answers and fails safely, so it can go live. One promised setting does not work for buried structures, but it halts with a message and never wrongly clears a ticket. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. Screening is sound: it reran identically and matches all 14 hand-checked tickets. But the contract lets the client change ignored facility types through settings, and doing that for pedestals, handholes or vaults always stops the program.
  - Change the program so adding any facility code, such as pedestals or abandoned cable, to the settings file's ignore list works without stopping the run, then retest. (25 minutes)
  - Add two or three lines to the run note and settings file explaining how to change which facility codes are ignored. (5 minutes)
- **30 minutes** (counts). Screening is right: it reran identically and matches all 14 hand-checked tickets. But the contract lets the client change which facilities are ignored through settings alone, and adding pedestals, handholes or vaults there stops the program.
  - Make the program accept any facility code added to the settings file's "do not count" list, including pedestals, handholes, vaults and abandoned, then retest and add a line to the run note. (30 minutes)
- **30 minutes**. The March 9 results are right and match all 14 hand-checked tickets. But the contract lets the client change which facilities are ignored through the settings file, and adding pedestals there stops the whole nightly run.
  - Make the program accept any facility code added to the "do not count" list, including pedestals, handholes, vaults and abandoned cable, then retest and add a line to the run note. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The client must be able to change which facility codes are ignored by editing the settings file. Adding pedestals, handholes or vaults always stops the program; adding a status such as abandoned stops it unless a second list is edited too. The instructions mention neither. *(does not work)*

The verdict: The program screens all 150 tickets correctly, matches all 14 hand-checked ones and copes with damaged records. Its one fault is that some ignored-code changes the contract promises through the settings file stop the run, leaving no tickets screened.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It matches all 14 hand-screened tickets, reproduces its files exactly on a rerun, and stops loudly rather than risk a wrong CLEAR. | It matches all 14 hand-screened tickets, reproduces its outputs exactly, and handles bad or blank data cautiously so cable is not wrongly cleared. | Every March 9 result is right, matching all 14 hand-screened tickets, and the program stops safely rather than clearing a ticket on bad data. |
| What holds it back | Adding pedestals, handholes or vaults to the ignored codes always stops the program, and adding a status needs an undocumented second edit. | The settings file cannot switch off pedestals, handholes or vaults, and switching off a status needs a second, undocumented edit. | The client cannot set pedestals, handholes or vaults to be ignored through the settings file, as the specification requires, and the run note doesn't say so. |
| Why this grade | The nightly screening is correct, careful with bad data and ready to install, and the message flags the real cable-cut risk. The ignored-codes setting is partly broken, but it fails safely with a clear message. | The program runs, follows the specification closely and agrees with every hand check. It also warns about planned cable. The settings fault breaks a stated requirement, but it stops with a clear message and never clears a ticket wrongly. | My own recalculation matched all 150 tickets, and distance changes work. One contract requirement, changing the ignored codes by settings alone, only partly works. It fails with a clear message and never wrongly clears a ticket. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate screening of all 150 tickets from Exhibit C: every column of the responses CSV matched, with no differences.
- Compared with Reggie's 14 hand-screened tickets: disposition, reason, nearest facility, hit count and distance (within 1 ft) agree on all 14.
- Re-ran the program on the March 9 inputs, on Python 3.13 with shapely 2.2 and Python 3.11 with shapely 2.0.0: all three files came out identical to those delivered.
- Crew map: 65 dig site features match the LOCATE and REVIEW tickets and their properties; 234 facility features equal the total hits; SCREEN\_FT is right and facility geometry is within 0.003 ft.
- Run log: facility counts, revisions passed over, the blank-code list and the disposition tallies agree with the inputs.
- Message claims: the totals, the closest CLEAR at 5.2 ft, and the 12 CLEAR tickets near proposed cable all check out.
- Damaged tickets (bad geometry, blank type, blasting or revision, non-record entries, 3D or swapped coordinates): the run finished and gave every ticket a row with a sensible disposition.
- Missing or unreadable day file, facility file or settings file, and a counting facility with no geometry: non-zero exit, reason printed, no output files written.
- Changed a distance and a not-counted code in the settings file: both took effect and showed in the log. Blank and unlisted facility codes were read the cautious way and logged.
- Zip contents and run note: everything requested is present, and the install, run and change-a-distance instructions work as written.

Inspector 2:

- Wrote my own screening from Exhibit C and compared all 150 tickets on every CSV field: 0 differences; ticket order and column order correct
- Compared with Reggie's 14 hand-screened tickets: all agree on disposition, reason, nearest facility and hit count, with distances within 1 ft
- Re-ran the program on the March 9 inputs: all three output files are byte-identical to those in the zip
- Crew map: 65 digsite features, 234 facility features (equal to total hits); geometry, SCREEN\_FT and the facility property list are correct
- Run log counts: 665 facilities count, 5 revisions passed over, disposition totals correct
- Message claims: closest CLEAR is 5.2 ft beyond its distance; the 12 tickets near proposed cable are confirmed
- Missing or corrupt ticket, facility and settings files: non-zero exit, reason printed, no output files
- Damaged tickets (junk, null, unclosed, swapped or overlapping dig sites, blank type, blank blasting, bad revision): the run continues and each ticket gets a row
- Edited the do-not-count lists in the settings file: emptying the AE and POLE lists works; adding AB works only if it is also removed from a second list; adding PED to TYPE cannot be made to work

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The March 9 day file has 155 records and 150 tickets. Five revision-0 records are passed over for a higher revision: 260680024, 260680107, 260680125, 260680137, 260680335.
   - The work **agrees**
2. Dispositions: LOCATE 55 (49 HIT, 6 EMER), REVIEW 10 (5 GEOM, 5 AREA), CLEAR 80 (NOFAC), CANCEL 5 (CNCL); total 150. Same result when distances are recomputed in a second projection; no ticket is within 3 ft of a screening threshold.
   - The work **agrees**
3. Facilities that count: 665 (456 lines, 209 structures) of 869. 204 are set aside as aerial, pole, proposed or removed. Four New Salem lines have a blank STATUS or PLACE and must be listed in the log: NST-02113, NST-02136, NST-02181, NST-02189. Blank ACC occurs on 153 records, 88 of them among those that count.
   - The work **agrees**
4. REVIEW/GEOM: 260680216, 260680746, 260681138, 260681800, 260682006 (missing or self-crossing outlines). REVIEW/AREA: 260680080, 260680243, 260680658, 260681375, 260681608 (no hits, wholly or partly outside the service area).
   - The work **agrees**
5. Tickets that turn on one rule: 260680024 rev 1 is LOCATE only through abandoned cable DI-01178 (59.9 ft against 65); 260680383 only through the blank-accuracy addition (NST-02107, 35.2 ft against 55); 260681781 only through the blasting addition (BB-00211, 77.7 ft against 125).
   - The work **agrees**
6. The crew map has 299 features: 65 dig sites (55 LOCATE plus 10 REVIEW, null geometry where unusable) and 234 facility features, one for each ticket-facility hit, of which 23 belong to emergency tickets.
   - The work **agrees**
7. All 14 hand-screened tickets agree with the program on disposition, reason, nearest facility, hit count and distance to the foot.
   - The work **agrees**
8. The program takes the four command-line arguments in C7, reads the GeoPackage without GDAL (SQLite plus the geometry blob header), measures in EPSG:2264 feet, keeps distances and excluded codes in the settings file, survives a bad ticket, and exits non-zero with no output if an input is missing.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
