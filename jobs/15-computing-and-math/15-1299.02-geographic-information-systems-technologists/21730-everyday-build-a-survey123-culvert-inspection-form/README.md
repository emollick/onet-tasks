# Build a Survey123 culvert inspection form

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21730

> **O\*NET task:** Document, design, code, or test Geographic Information Systems (GIS) models, internet mapping solutions, or other applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a railway's paper culvert inspection form into a working tablet form that fits an existing map database and calculates ratings, priorities and due dates. |
|:---|:---|
| Employer (invented) | Mattawamkeag & Northern Railway, Oakfield, ME |
| To hand over | Survey123 XLSForm workbook (CulvertInspection.xlsx) and its lookup file (culverts.csv) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: 10 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dwight Perez, Manager, Engineering Records & GIS  
> **To:** Crystal Thibodeaux, GIS Technician  
> **Date:** Tuesday, February 10, 2026, 8:41 AM  
> **Subject:** Survey123 form for culvert inspections
>
> Morning Crystal,
>
> Arjun got the culvert inspection layer up on Friday, so we're ready for the form. Can you build it? It takes the place of the paper CI-3, and the five inspectors will use it on their tablets once the ice goes out.
>
> What I need back:
>
> - **CulvertInspection.xlsx**, the whole form as an XLSForm, ready to open in Survey123 Connect and publish against the layer Arjun made
> - **culverts.csv**, the lookup file that goes in the form's media folder so it can fill in the culvert info
>
> Everything should be in the attachments:
>
> - the blank CI-3, plus three filled-in ones from last spring
> - George's rating guide, which has all the rules for ratings, priority and due dates
> - Arjun's schema for the layer and the defect table. It's locked, so the form has to fit it.
> - yesterday's export of the culvert inventory. It still has the retired ones in it, and those should stay out of the form. It also uses the old type codes. Arjun put both sets on his Domains tab.
> - an email from George and Mark about what they want it to do. I'm good with all of it.
>
> When you think it's done, walk those three old reports through it. It should come out with the same overall rating, priority and next date that's on the paper.
>
> Tuesday the 17th would be great. Arjun's going to load it and publish on Wednesday, and he won't be changing anything, so whatever you send is what the guys get. We're showing it to them at the March 3 track meeting.
>
> Holler if you get bored and want another one. There's always bridges.
>
> Thanks,  
> Dwight

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CI-3\_completed\_spring\_2025.pdf](inputs/CI-3_completed_spring_2025.pdf) · PDF, 26 KB
- [CI-3\_culvert\_inspection\_form.pdf](inputs/CI-3_culvert_inspection_form.pdf) · PDF, 8 KB
- [CulvertInspection\_layer\_schema.xlsx](inputs/CulvertInspection_layer_schema.xlsx) · Excel workbook, 14 KB
- [Culvert\_Rating\_Guide\_rev6.docx](inputs/Culvert_Rating_Guide_rev6.docx) · Word document, 39 KB
- [RE\_culvert\_inspections\_on\_the\_tablets.eml](inputs/RE_culvert_inspections_on_the_tablets.eml) · email, 3 KB
- [culvert\_inventory\_2026-02-09.csv](inputs/culvert_inventory_2026-02-09.csv) · CSV table, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CulvertInspection.xlsx](output/CulvertInspection.xlsx) · Excel workbook, 31 KB
- [culverts.csv](output/culverts.csv) · CSV table, 46 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Dwight,
>
> The form and the lookup file are done, and all three of last spring's reports come out matching the paper. I couldn't open the form in Survey123 Connect here, so it still needs a tablet test before Arjun publishes. I ran the form's rules in a script instead, on the three reports plus 12,000 made-up inspections checked against George's guide.
>
> | Report | Overall | Priority | Next due |
> |---|---|---|---|
> | SHM-031.18 (5/14/25) | 3 | P3 | 11/10/2025 |
> | FSH-112.07 (4/22/25) | 4 | P3 | 6/21/2025 |
> | ASH-068.42 (5/6/25) | 2 | P1 | 6/5/2025 |
>
> The first one also comes out at 11.5% deflection, same as the paper. Every field, length and code matches Arjun's schema.
>
> **Arjun's tablet test on Wednesday**
> 1. Put `culverts.csv` in the media folder.
> 2. Pick a culvert and check that the info fills in and the pin lands on it.
> 3. Change the type and check that the barrel questions change with it.
> 4. Run ASH-068.42 through to the dispatcher screen and send it with photos, then delete the test record.
>
> **Background map:** The culvert list and the pin don't need a signal. The map behind the pin does, unless Arjun loads an offline map on the tablets. Without one, north of Masardis the guys would be dragging a pin on a blank screen.
>
> **What I decided**
> - The list has the 420 active culverts; the 19 retired ones are out. I added the culvert number to each line, because the side-by-side pipes have the same milepost, size and stream.
> - The last rating and date show for looking only, along with year built and the inventory remarks. Ten culverts have no earlier rating, and the form says so.
> - If someone changes the type or rise, a note shows what the inventory had. If they then switch to a different culvert, they should check the type, rise and pin again, because their changes may stay put.
> - Every defect needs a photo, per George's guide. "Other" also needs a note.
> - The only rating the form stops is a barrel rated higher than the deflection table allows.
>
> **Adding a culvert later:** It goes in two places, the `choices` tab of the form and `culverts.csv`. Then Arjun republishes. Last ratings are as of the February 9 export and won't update until that file is refreshed.
>
> Files are in output/:
> - CulvertInspection.xlsx
> - culverts.csv
>
> Bridges can wait until this one's on the tablets.
>
> Crystal

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The questions, rules, calculations and culvert list are right and match the locked database. But the link to that database is a kind Survey123 does not accept, so publishing would stall until it is replaced.
  - Get the map layer's item ID from Arjun or the company portal, replace the form's server link with the portal item address, and check it opens in Survey123 Connect. (10 minutes)
- **10 minutes** (counts). The questions, rating rules and culvert list match the paper form, guide and inventory. But the form's link to the existing database is a kind the survey software won't accept, so it can't be published until that one setting is corrected.
  - Get the culvert layer's item ID from Arjun or the company portal, replace the form's link with that portal item address, and check the form opens against the layer. (10 minutes)
- **15 minutes**. The questions, rating rules, due dates and culvert list are sound and fit the locked database. But the form points to the database with an unsupported kind of address, so it cannot be published until that one cell is corrected.
  - Get the layer's portal item ID from Arjun, replace the map server address on the settings sheet with the portal item address, and check the form opens against the layer. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The form's link to the existing database layer uses the map server address, which Survey123 does not support. It needs the portal item address with its item ID. That ID wasn't supplied, and nothing flags the gap, so Wednesday's publishing would stall. *(does not work)*

The verdict: The form's questions, rating rules, due dates and 420-culvert list are right, and its logic matches the three old paper reports. But its link to the existing database layer is in an unsupported form, so it cannot be published as delivered until that is corrected.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | about the same | better |
| Finish | about the same | better | better |
| What it does best | All 420 active culverts, the layer fields and the rating, priority and due-date rules are carried into a form that follows the paper order. | The form logic faithfully carries the rating guide, locked schema and field requests, with all 420 active culverts correctly converted and available offline. | The form follows the paper CI-3 section by section, matches the locked layer's fields, and correctly works out deflection, overall rating, priority and due dates. |
| What holds it back | The publishing link uses the server address instead of the portal item address, and nobody is warned that the item ID is missing. | The layer link uses the server address instead of the portal item address, and nobody is warned, so publishing stalls until someone fixes it. | The link to the existing layer uses a server address Survey123 won't accept, and nothing warns Arjun that he must supply the portal item ID. |
| Why this grade | The form does nearly everything the inspectors asked, with correct rules and clean data. One wrong link would hold up Wednesday's publishing until someone looks up an ID and changes one cell, and that should have been flagged. | The form does nearly everything the inspectors asked, and its ratings, priorities and dates follow the rules. One wrong link setting would stop publishing, but it is a single cell the layer's owner can correct quickly. | The form's rules, culvert list and inspector requests are handled carefully and match the three old reports. One wrong link setting would stall publishing until corrected, but it is a single cell that Arjun can fix quickly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The form will not open or publish because five cells hold a setting the converter rejects. With those cleared it converts, and the culvert list, rules and fields I checked match the request and rating guide.
  - Blank the number setting on the five rating questions in the form file, then open it in Survey123 Connect to confirm it converts and the ratings still calculate. (10 minutes)
- **15 minutes** (counts). The form will not open or publish as sent because of one wrong setting on five questions. With those cells cleared it converts cleanly, and the rules, codes and culvert list match what was asked for.
  - Clear the "int" setting from the five rating questions in the form file, then open it in Survey123 Connect to confirm it loads and the ratings still calculate. (15 minutes)
- **15 minutes**. As sent, the form will not open or publish, and Arjun won't be changing anything. The cause is five wrong cells. With those cleared it converts cleanly, and the rules, codes and culvert list match the guide and inventory.
  - Clear the number setting from the five rating questions so the form opens in Survey123, then convert it and check the ratings, barrel limit and results still work. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The form file will not convert, so it cannot be opened or published in Survey123. The five rating questions carry a number setting ("int" in the bind::type column) that the converter rejects on pick-list questions. Those five cells should be blank. *(does not work)*

The verdict: The culvert list, field names, inspection rules and due dates are all correct and match last spring's three reports. But the form will not load into Survey123 as sent, because of one wrong setting on the five rating questions, so Wednesday's publish would stop.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | worse | worse | worse |
| What it does best | The rules for ratings, priority, due dates and barrel questions follow the guide closely and reproduce all three old paper reports. | The inspection rules, inventory lookup and field-by-field match to the locked layer are thorough and closely follow the rating guide and the inspectors' requests. | The rating, priority, due-date and culvert-lookup rules closely follow the guide, the locked schema and the inspectors' requests, with a clean 420-culvert file. |
| What holds it back | The form file fails to convert because five rating questions carry a number setting the converter rejects, so it cannot be opened or published. | The form file fails to convert because five rating questions carry an invalid number setting, so it cannot be opened or published as sent. | The form will not convert, because five rating questions carry a number setting the converter rejects, so it cannot be opened or published. |
| Why this grade | The design is thorough and the lookup file is sound, but the form will not load as delivered. The manager said nobody would change it before publishing, so it must go back, though the fix is small. | The form had to open and publish without changes, and it does not. The fix is five cells and the rest is strong, but the colleague publishing it would hit an error and send it back. | The form was meant to be ready to open and publish, by someone who won't change anything. It fails to open. The fix is five cells and the design is strong, but as delivered it must go back. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- culverts.csv against the inventory: 420 active culverts in, 19 retired out. Type codes, sizes, coordinates, last rating and last date all match; 10 have no earlier rating, as the message says.
- Culvert choice list against the inventory: 420 entries, with the correct subdivision, milepost, size and stream.
- Survey fields against Arjun's schema: every field, type, length, alias and domain code matches. Defect types per location match the Domains tab. The repeat name and the form\_id match the table and the layer.
- Rules against the rating guide (barrel items by type, deflection limits, overall rating, priority, next-due days, 60-day rule for parts not seen): the expressions are right.
- Three spring 2025 reports traced by hand through the formulas: 3/P3/11-10-2025, 4/P3/6-21-2025 and 2/P1/6-5-2025, with 11.5% deflection on SHM-031.18. All match the paper.
- Converted the submitted XLSForm with pyxform 0.11.5, the version Esri's Survey123 conversion service reports: it FAILS with an AssertionError. Current pyxform 5.0.0 also fails.
- Cleared bind::type on the five rating questions and converted again: it succeeds.
- Sent a made-up two-question form to Esri's live xls2xform service, the one Survey123 Connect uses by default: select\_one with bind::type=int returned success:false, code 999. The same form without it returned "Ok!".

Inspector 2:

- culverts.csv against the inventory: all 420 active culverts are in and the 19 retired are out. Every field matches, type codes are converted correctly, and there are no duplicates or stray commas.
- Culvert choice list against culverts.csv: the same 420 IDs, with the right subdivision, milepost, size and stream in each label. The five side-by-side pairs can be told apart by culvert number.
- Survey fields against the locked schema: every non-system field is present with the right name, alias, field type, length and domain. The repeat name and form\_id match the table and layer names.
- Choice codes and labels against the Domains tab: no differences. The defect types offered by location also match.
- Three paper reports, with checkboxes read from the page images: the form rules give 3/P3/11-10-2025 (11.5%), 4/P3/6-21-2025 and 2/P1/6-5-2025, all matching the paper.
- The form's own deflection limit, overall, priority and next-due formulas were run on 30,000 random inspections against the rating guide: no mismatches. This covered the percent boundaries, over-tall pipes, unseen parts and the 60-day rule.
- Barrel questions by culvert type, beaver, perched, blockage and P1-only questions: they show and hide as the guide and emails ask.
- Survey123 syntax against Esri's documentation (pulldata, geopoint calculation, press-to-locate, date arithmetic, pages, submission\_url, HTML tags): all supported. The form was not opened in Connect, and the message says so.
- Message claims checked: 420 and 19 counts, ten culverts with no earlier rating, side-by-side pipes sharing milepost, size and stream, and the two places to add a culvert. All are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lookup file and culvert pick list hold 420 active culverts (SHM 128, ASH 106, FSH 137, HLT 49): 439 inventory rows less 19 Retired, all IDs unique.
   - The work **agrees**
2. Inventory type codes are translated to the layer's codes (CM to CMP, RC to RCP, CI to CIP, PL to HDP, BC to CBX, ST to SBX, TB to TBX). Active counts: CMP 230, RCP 45, SBX 43, CIP 40, HDP 34, CBX 16, TBX 12.
   - The work **agrees**
3. Form names match the locked schema exactly: form\_id CulvertInspection with the service's submission URL, all 53 non-system layer fields, a CulvertDefect repeat with 5 fields, and image questions photo\_inlet, photo\_outlet and photo\_defect. Last rating and date are shown but not saved (field type null).
   - The work **agrees**
4. Barrel questions follow the editable culvert type: corrosion for CMP and CIP; measured rise and deflection for CMP and HDP; cracking for RCP, CIP and CBX; joint gap for CMP, RCP, CIP and HDP; stone count for SBX; timber condition for TBX. None appear if the barrel was not seen.
   - The work **agrees**
5. Deflection = (as-built rise - measured rise) / as-built rise x 100, one decimal, floor 0. It caps the barrel rating at 5 under 5%, 4 under 10%, 3 under 15%, 2 under 20%, otherwise 1; no cap if the rise was not measured.
   - The work **agrees**
6. Overall = lowest rating given, ignoring unseen parts. P1 if overall is 1 or there is a void; P2 if overall is 2 or inlet or outlet is 50%+ blocked; P3 if overall is 3 or there is a beaver dam; else P4. Next due is 30, 90, 180 or 365 days, held to 60 at most when any part was not seen.
   - The work **agrees**
7. The three 2025 reports reproduce: SHM-031.18 gives 11.5% deflection, overall 3, P3, due 2025-11-10; FSH-112.07 (barrel and outlet unseen, beaver dam) gives overall 4, P3, due 2025-06-21; ASH-068.42 (void) gives overall 2, P1, due 2025-06-05.
   - The work **agrees**
8. Overall rating 1 or 2 forces at least one defect line; defect types are filtered by location (inlet 10, barrel 9, outlet 10, embankment 5, counting Other). Dispatcher name, call time, slow order and the 207-555-0148 number show only on P1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
