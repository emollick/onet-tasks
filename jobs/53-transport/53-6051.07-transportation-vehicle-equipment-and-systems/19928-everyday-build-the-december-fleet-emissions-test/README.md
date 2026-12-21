# Build the December fleet emissions test sheet

[All jobs](../../../README.md) › [Transport](../../README.md) › [Transportation Vehicle, Equipment and Systems Inspectors, Except Aviation](../README.md) › everyday assignment for O\*NET task 19928

> **O\*NET task:** Identify emissions testing procedures and standards appropriate for the age and technology of vehicles.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which emissions test and pass standard applies to each of a touring freight company's 54 vehicles, and build the testers' printable assignment sheet. |
|:---|:---|
| Employer (invented) | North Portland Fleet Testing LLC, Portland, OR |
| To hand over | Excel workbook with a test assignment sheet and a load-out tab |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#sellwood-dec**, Thu Nov 19, 2026
>
> **Samir James** 8:41 AM  
> Sellwood Stage & Freight is confirmed for Wed Dec 2 and Thu Dec 3, whole list in their Columbia Blvd yard. I need you to build the test assignment sheet. Kwame and Harold work straight off it.
>
> **Samir James** 8:43 AM  
> One row per unit, Excel. For each:
> - program and test
> - pass standard
> - the model year you went by (engine or vehicle)
> - what to hook up or key into the meter
> - controls to check, if it gets a visual
> - where the certificate comes from on the DEQ ones
>
> Group it by test so they can set up once and run through.
>
> **Kwame Davis** 8:46 AM  
> Put the stack setup on there too please. And keep it printable, we'll have it on clipboards.
>
> **Samir James** 8:47 AM  
> Units that need nothing stay on it, in their own group with the reason. Christine wants that for her insurance people, and she gets a copy.
>
> **Tammy Reid** 8:52 AM  
> Her changes came in last night, I put the email in the folder. The California deadlines are all good for those dates, no need to check them.
>
> **Wayne Patel** 8:55 AM  
> Label walk is in there as well. 304's label is rough but I got the year off it.
>
> **Samir James** 8:58 AM  
> Go by TR-04 Rev. 9. Second tab: load-out, how many units per test and what goes in the van. Split the scanner leads out, we came up short on green ones at the last job.
>
> Just the one workbook. Need it by noon Monday so Kwame can load before Thanksgiving.
>
> **Files**
> - Sellwood_equipment_list_winter_2026-27.xlsx
> - Wood_list_changes_2026-11-18.eml
> - Label_walk_Sellwood_2026-11-12_13.csv
> - TR-04_Test_Selection_Reference_Rev9.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Label\_walk\_Sellwood\_2026-11-12\_13.csv](inputs/Label_walk_Sellwood_2026-11-12_13.csv) · CSV table, 6 KB
- [Sellwood\_equipment\_list\_winter\_2026-27.xlsx](inputs/Sellwood_equipment_list_winter_2026-27.xlsx) · Excel workbook, 11 KB
- [TR-04\_Test\_Selection\_Reference\_Rev9.pdf](inputs/TR-04_Test_Selection_Reference_Rev9.pdf) · PDF, 8 KB
- [Wood\_list\_changes\_2026-11-18.eml](inputs/Wood_list_changes_2026-11-18.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Sellwood\_test\_assignments\_2026-12-02\_03.xlsx](output/Sellwood_test_assignments_2026-12-02_03.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Samir, the Sellwood workbook is ready. The assignment sheet prints on 8 landscape letter pages with a page break at each main setup change, and the load-out is one page.
>
> **Needs an answer before Dec 2: unit 308.** Christine made it a California truck in her Nov 18 email. Tammy's deadline check went out Nov 17, when 308 was still listed as Oregon only, so it wasn't covered. Tammy, can you look up its Clean Truck Check deadline? The row is marked to hold until that's confirmed.
>
> | Test | Units |
> |---|---|
> | California OBD scan | 13 |
> | California smoke opacity + visual | 15 |
> | California visual only (209, CNG) | 1 |
> | DEQ OBD II, certified in the yard | 9 |
> | DEQ OBD II pre-check, then Clean Air Station | 3 |
> | DEQ two-speed idle pre-check, then Clean Air Station | 2 |
> | Nothing needed, with reasons | 11 |
> | **Total** | **54** |
>
> 118 is off (sold) and 420 is on.
>
> **Scanner leads, by number of trucks:** 4 green, 4 black, 5 16-pin. I suggested two of each, one to use and one spare. Add one of each if Kwame and Harold will both be scanning at once.
>
> **Where the engine label changed the answer**
> - **102, 106 and 201** are 2013 trucks with 2012 engines, so they get smoke and visual, not a scan.
> - **301** has a 2006 engine, so its limit is 20%, not 5%.
> - **304** goes by 1996, so its limit is 30%, not 20%. The year rests on Wayne's reading of the first letter and the 08/96 build date. The label is faded, and the visual needs a label present, so Christine may want to replace it.
> - **306** goes by the 2001 engine now in it, so its limit is 20%.
> - **302** is held to 5% because of its retrofit particulate filter.
>
> **Also worth knowing**
> - **420** came after the label walk. Its year and weight are from Christine's email, and its stack setup still has to be checked on the day.
> - **Clean Air Station:** 410, 411, 412, 417 and 418 still have to go to one for their certificates. 417's tags expire 12/26, so it should go first.
> - **Weather:** the 15 smoke tests can't be done in rain or fog, so run them whenever it's dry.
> - **Christine's copy:** the load-out tab is in the same file, so delete it from hers if you don't want her to have it.
>
> The file is `output/Sellwood_test_assignments_2026-12-02_03.xlsx`.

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

- **Nothing**. Every vehicle is on the sheet with the right test, limit and setup under the shop's rules. The customer's late changes are included, the van list adds up, and it prints cleanly for clipboards.
- **Nothing** (counts). Every vehicle is in the right test group with the right limit, settings and reason. The customer's late changes are in, the packing list adds up, and it prints cleanly. The one open deadline question is clearly flagged.
- **Nothing**. All 54 vehicles have the right test, limit, meter setting and certificate route when checked against the shop's rules and the client's lists. The late changes are included, the load-out counts add up, and it prints cleanly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 54 vehicles get the right test, pass limit, hookup and certificate source, and the 11 needing nothing have correct reasons. The load-out counts match, the scanner leads are split out, and it prints cleanly. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 54 units gets the right test, limit and setup, including the trap cases, with short notes explaining the surprising ones. | Every unit gets the right test, limit and meter setting, including the repowered, retrofitted and engine-older-than-truck units that commonly trip people up. | Every one of the 54 units gets the right test, limit and meter setting, including the trucks whose engine year differs from the chassis year. |
| What holds it back | The printed assignment sheet runs eight landscape pages in small type with repeated wording, which is a bit dense for a clipboard. | Print is small and dense across nine pages, and the open question on truck 308's California deadline sits only in its row note. | The printed sheet is small and dense for a clipboard, with a narrow space for writing results and some half-empty pages. |
| Why this grade | All vehicles are sorted to the correct test with correct limits and equipment. It handles the tricky engine-year, repower and retrofit cases, flags truck 308's unchecked deadline, and gives a usable packing list. Most professionals would slip somewhere. | All 54 units are sorted to the correct test with correct limits and equipment, late changes are included, exemptions are explained for the insurers, and testers could use it as is. Most professionals would slip on at least one trap. | All the tricky trucks are assigned correctly, and the late-added truck's unchecked California deadline is flagged. Testers can work straight from it and load the van. Most professionals would slip on at least one unit. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every vehicle has the right test, limit and setup under the company's own rules. The counts add up and it prints cleanly. The one open question, truck 308's California deadline, is clearly marked as a hold.
- **Nothing** (counts). Every unit has the right test, limit, meter setting and lead under the shop's own reference, the client's changes are included, and it prints cleanly. The one open deadline, truck 308, is clearly flagged for the office.
- **Nothing**. Every vehicle has the right test, limit and setup under the shop's own rules, and the sheet prints cleanly. The one open question, truck 308's California deadline, is clearly flagged for the office and doesn't hold up using the sheet.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 54 vehicles get the right test, pass limit and setup under the shop's own rules, and the packing list matches. It also catches that truck 308's California deadline was never checked. Nothing was found wrong with it.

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
| What it does best | All 54 units get the right test, limit and setup, including the trucks whose engine year differs from the vehicle year. | Every one of 54 units gets the right test, limit and meter setting, including the trucks whose engine year differs from the chassis year. | Every one of the 54 units gets the right test, limit and setup, including the tricky engine-year, retrofit and repower trucks. |
| What holds it back | The print is small and dense for a clipboard, with a narrow results column and some half-empty pages. | The printed sheet is dense, with small type and repeated pass-standard text across eight landscape pages, which is a little hard to read on a clipboard. | The printed sheet runs to eight pages of small type with repeated pass-standard text, which is a bit heavy for a clipboard. |
| Why this grade | Every assignment I checked matches the shop's rules, including the tricky ones. It also catches that truck 308's California deadline was never checked, which most people would miss. Crews could work straight from it. | All the tricky vehicles are assigned correctly, the list changes are applied, and the load-out splits leads properly. It also catches that truck 308's California deadline was never checked, which many professionals would miss. | All the traps in the truck list were handled correctly, and it caught that one truck's California deadline had never been checked. The testers could work straight from it, and the packing list is ready to use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out program, test, model year and limit for all 54 units from TR-04 Rev. 9, the equipment list, the label walk and the Nov 18 email: every assignment matches
- Decoded engine-family year characters (including 102/106/201 as 2012, 301 as 2006, 304 as 1996, 305 as 1989, 306 as 2001, 308 as 2002): all correct
- Checked opacity limits and J1667 path lengths against rated hp on the 15 smoke units: all correct, 9 at 5 in and 6 at 4 in
- Compared vehicle descriptions, VINs, plates, DEQ tag dates, engine families, control lists, leads and stack setups with the inputs by script and by reading: no mismatches
- Checked unit coverage: 54 unique rows, 118 removed, 420 added, 308 moved to California with a hold note
- Checked DEQ logic (Medford 20-year limit, Salem, IRP plates, 8,500 lb diesels, 2025 van, 409 and 410 labels, 2005 certification cutoff, incomplete monitors allowed): correct
- Checked the reasons given for all 11 units that need nothing: correct
- Checked load-out counts, unit lists and COUNTIF formulas: 13/15/1/9/3/2/11 = 54; leads 4 green, 4 black, 5 16-pin; kit matches TR-04 section 6
- Looked at all 9 page images: 8 landscape pages plus 1 load-out page, headers repeat, no clipped or unreadable content
- Checked the message's claims (counts, 308 deadline gap, 417 tags, label-driven changes) against the files: supported

Inspector 2:

- Worked out program and test for all 54 units from TR-04 Rev. 9, the equipment list, the label walk and the 11/18 email: 13 / 15 / 1 / 9 / 3 / 2 / 11, all matching the sheet
- Decoded engine model year from the engine family first character for every CTC unit (including 305 K=1989, 304 T=1996, 306 repower 2001): all match
- Checked opacity limits, including 301 at 20%, 302 at 5% (PM3+ retrofit), 304 at 30%, 305 at 40% and 308 at 20%: all match TR-04 section 3
- Checked path length against rated hp: 9 units at 5 in and 6 units at 4 in, correct
- Compared VIN, plate, year, make, model, body, tag dates, engine family, controls list, hp, diagnostic connector and exhaust with the inputs by script: no differences (the plates only use a non-breaking space)
- Checked the DEQ edge cases: 405, 409, 410, 414, 415, 403, 420 and 214 are all treated correctly
- Checked the incomplete-monitor allowances, idle screen limits and certificate source for each DEQ unit: correct
- Checked the 11/18 changes: 118 removed, 308 moved to California, 420 added with its VIN, plate, GVWR and tags correct
- Traced the load-out counts and formulas: leads are 4 green, 4 black and 5 16-pin, pole needed on 10 units, total 54; every kit item in TR-04 section 6 is listed
- Looked at all 9 page images: 8 landscape pages plus 1 load-out page, header row repeats, nothing cut off or unreadable
- Checked the message's claims against the workbook and inputs, including the 308 deadline gap and 417's tags expiring first: they hold up

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 54 units on the sheet: 54 on the client list, less 118 (sold), plus 420 (added by email). 43 need a test and 11 need none. 308 changes to a California unit per the email.
   - The work **agrees**
2. CTC OBD scan, 13 units (over 14,000 lb, run in California, diesel engine 2013+ or CNG engine 2018+): 16-pin lead 109, 110, 205, 206, 210; 9-pin black 103, 105, 108, 202; 9-pin green 112, 114, 115, 208.
   - The work **agrees**
3. CTC opacity plus visual, 15 units, limit by engine year from the engine family: 5% for 101, 102, 106, 117, 201, 204, 207, 307 (2007 engine) and 302 (2004 engine with PM3+ retrofit DPF); 20% for 301 (2006 engine in 2007 chassis), 303 (1998), 306 (repowered with 2001 ISM), 308 (2002); 30% for 304 (1996 engine in 1997 chassis); 40% for 305 (1989).
   - The work **agrees**
4. 102, 106 and 201 are 2013 chassis with 2012 engines (family starts with C), so they get opacity and visual; 103 is a 2013 chassis with a 2013 engine (D), so it gets OBD.
   - The work **agrees**
5. Opacity path length by rated hp: 4 in for 201, 204, 207, 305, 307, 308 (201 to 300 hp); 5 in for 101, 102, 106, 117, 301, 302, 303, 304, 306 (over 300 hp). Duals are 106, 301, 302 and 304; 304 has two separate stacks.
   - The work **agrees**
6. CTC visual only, 1 unit: 209 (CNG, 2015 engine, before 2018 so no OBD, and no opacity test on alternative fuel). Visual controls come from the label ECS list; 117 and 204 and 307 have no SCR, and 302 adds the retrofit DPF.
   - The work **agrees**
7. Oregon DEQ, 14 units. OBD II certified in the yard by DEQ Too (2005+), 1 incomplete monitor allowed: 401, 402, 406, 407, 408, 409 (label OBD II certified), 414, 419, 420. OBD II pre-check, certificate at a Clean Air Station: 411 and 418 (2 monitors allowed), 417 (1 allowed). Two-speed idle pre-check, station certificate, screen 1.2% CO, 220 ppm HC, CO+CO2 at least 6%: 410 (12,300 lb, label not OBD II certified) and 412 (1989).
   - The work **agrees**
8. No test, 11 units: 211 (Oregon-only diesel over 8,500 lb), 212 (same, and Salem), 213 (gasoline so not CTC, IRP plates so not DEQ), 214 (GVWR exactly 14,000 so not CTC, diesel over 8,500 so not DEQ), 320 and 404 (electric), 403 (2025, first four registration years), 405 (diesel, 8,550 lb), 413 (1972), 415 (2004, over 20 years old in Medford), 416 (Salem).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
