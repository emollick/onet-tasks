# Check a chemical load's papers before departure

[All jobs](../../../README.md) › [Transport](../../README.md) › [Heavy and Tractor-Trailer Truck Drivers](../README.md) › everyday assignment for O\*NET task 20693

> **O\*NET task:** Check all load-related documentation for completeness and accuracy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A truck driver checks tomorrow's seven-stop chemical load papers against the dock tally, orders and product list, then fills in the check form with every correction. |
|:---|:---|
| Employer (invented) | Duwamish Pacific Chemical Supply, Inc., Seattle, WA |
| To hand over | Completed load document check form (Excel workbook, three tabs) |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3, 3.5, 3.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Bowman <cbowman@duwamishpacificchem.com>  
> **To:** Jamal Esposito <jesposito@duwamishpacificchem.com>  
> **Cc:** Sean Davis <sdavis@duwamishpacificchem.com>  
> **Date:** Tuesday, July 14, 2026, 3:05 PM  
> **Subject:** Check papers for 418 tomorrow, Seattle to Ferndale
>
> Jamal,
>
> You have the north run tomorrow, 418 and trailer 5327, seven stops. Wheels rolling 5:30. It's loaded, sealed and weighed. The papers were printed this morning before Tariq finished loading, and the new order system has been spitting out bad ones since it went live. Stop 5 had to be typed on the old template. I want the whole packet checked today, not at the gate.
>
> Go through the manifest, all seven shipping papers and the return paper for the empties. Check them against the dock tally, the orders, the product list and the COAs. What's on the tally is what's on the truck. Go through the cab book for 418 too.
>
> Fill in the FL-22, all three tabs:
>
> - Tab 1: trip and cab documents, weights, placards.
> - Tab 2: each paper, stop by stop.
> - Tab 3: every correction. Write the "should read" exactly the way it has to print, full description and weights. Sean is in at 4:00 tomorrow and will retype straight from your list, so he can't be guessing. Anything that isn't Sean's, put down who has to fix it. Jennifer Hawkins has the hazmat registration and insurance files, Tariq Luna has the dock, the QA lab prints COAs.
>
> Mark which ones have to be fixed before you leave. Leave the recheck, "Done" and signature boxes blank. You'll do those in the morning with the reprints.
>
> Send back the one Excel file, named FL-22_418_071526.xlsx, to me and Sean by end of day.
>
> Orders file has all three of tomorrow's trucks in it. Yours is 418-0715.
>
> Carol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [COAs\_418\_071526.pdf](inputs/COAs_418_071526.pdf) · PDF, 10 KB
- [Cab\_book\_tractor\_418.pdf](inputs/Cab_book_tractor_418.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [Dock\_tally\_418\_071526.xlsx](inputs/Dock_tally_418_071526.xlsx) · Excel workbook, 7 KB
- [FL-22\_Load\_document\_check\_BLANK.xlsx](inputs/FL-22_Load_document_check_BLANK.xlsx) · Excel workbook, 11 KB
- [Orders\_ship\_071526.csv](inputs/Orders_ship_071526.csv) · CSV table, 6 KB
- [Product\_list\_shipping\_descriptions\_Rev14.xlsx](inputs/Product_list_shipping_descriptions_Rev14.xlsx) · Excel workbook, 8 KB
- [Trip\_packet\_418\_071526.pdf](inputs/Trip_packet_418_071526.pdf) · PDF, 26 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FL-22\_418\_071526.xlsx](output/FL-22_418_071526.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carol, Sean,
>
> The FL-22 for 418 is done. **The papers are not OK to roll as printed.** Tab 3 has 21 corrections, all marked Y for before leaving. The return paper is included because I pick up those empties before I'm back in the yard.
>
> **Carol, two of these need someone tonight. Sean can't fix them at 4:00:**
> - **Hazmat registration (Jennifer):** the one in the cab book expired 06/30/2026. I need the current certificate on board, or the truck stays in the yard.
> - **COA for hypochlorite lot SH-2607-121 (QA lab):** the third tote for stop 2 came from this lot, and the order wants a COA for every lot. Without it, that tote can't be left there.
>
> **Sean, reprint 7 sheets (lines 1–18).** Stops 1 and 4 are good as they are. Sign and date the new shipping papers and pull the old ones.
>
> | Paper | What's wrong |
> |---|---|
> | Manifest | Seal number, stop 2, stop 3 and total weights, HM weight on the return row, OXIDIZER placard missing |
> | Stop 2 | 3 totes on the truck, not 2; second lot number missing |
> | Stop 3 | 5 drums of BrightKleen, not 6; technical names missing |
> | Stop 5 | Old Plant 1 address, no RQ on the caustic tote, emergency number blank |
> | Stop 6 | No packing group on the phosphoric; caustic shows UN1823, should be UN1824 |
> | Stop 7 | Subsidiary class (8) missing on the peroxide |
> | Return | Unrinsed totes listed as non-hazardous; must ship as residue |
>
> **Weights and loading:** axles and gross are legal at 76,940 lb. The tally comes within 60 lb of the scale, but the manifest is 2,322 lb light. Nothing is loaded where it shouldn't be, and Tariq has nothing to fix.
>
> **For the morning:**
> - I worked from the papers and scans, not the truck. I'll check the seal, ERG and original cab card, and hang OXIDIZER on all four sides if it isn't up (line 21).
> - The time checked is blank along with the recheck, "Done" and signature boxes. I'll fill those in.
>
> **My assumptions:**
> - Stop 5 can stay on the old template once its three lines are fixed.
> - Stop 2 can show both lots on one line.
>
> Skagit Flats (stop 3) will be one drum short. It's on backorder, and someone should let them know before I get there.
>
> Jamal
>
> File: output/FL-22_418_071526.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every error in the packet is caught, the corrected wording and weights match the source files, and each fix has a name against it. Two remarks overstate what was cross-checked, but the results they support are right.
- **Nothing** (counts). Every real error in the packet is caught, with correct replacement wording, weights and the right person to fix it. Two remarks overstate what was cross-checked, but the OK marks are right and nobody would act differently.
- **Nothing**. Every real error in the packet is caught, and the replacement wording and weights agree with the tally, orders and product list. Two remarks overstate what was checked, but the results are right and nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Two remarks on tab 1 claim checks the files cannot support. The dock tally does not show the tractor, and the tally, orders and scale ticket do not name the driver. The OK marks themselves are still correct. *(wording)*

The verdict: The check catches every error in the packet and gives the office exact wording and weights to retype, with the right person named for each fix. Its only flaw is two remarks that overstate which documents confirm the tractor and driver, which does no harm.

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
| What it does best | It catches every planted paper, weight, placard and permit error and gives Sean exact replacement wording with corrected totals. | It catches every planted error across the papers and cab book, and gives exact replacement wording and weights the shipping office can retype directly. | Finds every real fault in the packet and gives Sean exact retype wording, weights and the evidence for each correction. |
| What holds it back | Two tab 1 remarks claim cross-checks the source files cannot support, and the corrections tab is dense and prints small. | Two remarks overstate what was checked, and the corrections tab is dense, with some lines repeating boxes that do not change. | Two tab 1 remarks say the driver and tractor were checked against papers that do not show them. |
| Why this grade | Every real error was found, including the swapped seal digits, missing oxidizer placard, expired registration and mislabeled empties. The fixes can be retyped directly and the weights reconcile. Most working drivers would miss one or two. | Every real error was found, including the expired registration, missing oxidizer placard and mislabeled empties. Weights add up, each fix has an owner, and wording is ready to retype. Most drivers would miss one or two. | It catches the wrong seal, missing tote, expired registration, missing placard and every faulty chemical description, with weights that add up. Sean can retype straight from it. Most drivers would miss something or word a fix loosely. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Checked against the source papers, it catches every error I could find, gives exact replacement wording and correct weights, and names who fixes each. Two overstated remarks about cross-checking change nothing, since the details are right.
- **Nothing** (counts). I found no missed paper errors, and the replacement wording and weights match the source files. Each fix has an owner. Two remarks overstate what was cross-checked, but the details are correct and nobody would act differently.
- **Nothing**. Every planted paperwork error I could trace is caught, the retype wording and weights match the source files, and each fix has an owner. The two overstated remarks concern details that are correct, so nobody would act differently.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Two remarks on tab 1 overstate what was cross-checked. They say the tractor matches the dock tally and the driver matches the tally, orders and scale ticket, but the tally lists no tractor and none of the three names a driver. The details themselves are correct. *(fact or figure)*

The verdict: The check catches every error in the packet, gives exact wording and weights for the reprints, and names who must fix each item before departure. The only flaw is two remarks citing the wrong source for correct tractor and driver details.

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
| What it does best | It catches every planted paper error and gives Sean exact replacement wording and weights he can retype without guessing. | Catches every planted and real paperwork error and gives the clerk exact replacement wording, weights and the source for each one. | It catches every error in the packet and gives Sean exact replacement wording and weights he can retype without guessing. |
| What holds it back | Two remarks on the first tab claim cross-checks of tractor and driver that the source documents could not support. | Two remarks claim the tractor and driver were cross-checked against documents that do not list them. | Two remarks claim the tractor and driver were matched to documents that do not actually list them. |
| Why this grade | Every wrong seal number, count, weight, address, description, missing certificate and expired registration was found, correctly fixed and assigned. The message flags what needs action tonight. Most drivers would miss one or two or word fixes loosely. | I checked it against the source files: every wrong count, weight, description, address, seal and expired certificate was found and correctly fixed. Most drivers would miss a few or write vaguer corrections. Only two harmless remarks overreach. | Every planted fault was found, including the expired registration, missing test certificate and missing placard. Weights reconcile, each fix has the right owner, and the urgent items are flagged tonight. Most drivers would miss one or two. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every stop's units, HM lb and total lb from the dock tally: 4/23/8/8/22/33/84 units, 36,445 HM lb, 43,840 total lb. All match tabs 1-3.
- Recalculated section B: scale cargo 44,800, tally 44,740, manifest 42,478, differences 60 and 2,322, axle and gross margins. All correct.
- Recalculated section C: 2,160 lb class 5.1, 34,285 lb class 8, 7,395 lb not regulated. Totals are right, and CORROSIVE, OXIDIZER and IDs 1791/1824/2582 are right.
- Compared all seven shipping papers with orders, tally and product list Rev 14 (address, PO, window, count, lot, weight, ID, name, class, PG, RQ, emergency number). Every discrepancy I found is on tab 3, and none are false.
- Checked each 'should read' description against product list column I and the HM order note. They match, including RQ, technical names, 5.1 (8) and RESIDUE: LAST CONTAINED.
- Checked COAs by lot, order and spec. Only lot SH-2607-121 is missing, and it is reported correctly.
- Checked the cab book: hazmat registration expired 06/30/2026, and the other documents are current. Reported correctly with the right owner.
- Checked load positions against both loading rules. The peroxide and hypochlorite separation statements are right.
- Compared the workbook with the blank form: no form text changed, all three tabs are filled in, and the recheck, Done and signature boxes are blank as asked.
- Viewed the page images: no text needed for the retype is cut off or unreadable.
- Checked the message against the workbook: 21 lines, 7 reprints, owners and weights agree.

Inspector 2:

- Compared every manifest row, all seven shipping papers and the return paper with the tally, orders and product list. The errors I found were the same ones logged on tab 3, with none missed and none false.
- Recalculated units and weights. Corrected total is 182 units, 36,445 lb HM and 43,840 lb gross. Stop 2 is 9,720 lb and stop 3 is 5,085 lb. All match the submission.
- Recalculated axles, gross and cargo: 76,940 lb gross, 44,800 by scale, 44,740 by tally, 42,478 by manifest, 2,322 lb light. All correct.
- Compared each 'should read' description with product list column I and the residue and RQ notes. Each matches.
- Checked hazmat class totals (2,160 / 34,285 / 7,395 lb), the OXIDIZER and CORROSIVE placards, and ID numbers 1791, 1824 and 2582. All correct.
- Checked loading positions against the oxidizer and hypochlorite rules. No conflicts, as stated.
- Checked COAs by lot, order and spec. Five are present and good; only SH-2607-121 is missing, as reported.
- Checked the cab book. The hazmat registration expired 06/30/2026; tractor, trailer and insurance are current. All recorded correctly.
- Compared the workbook with the blank form. All form text is intact, and the recheck, Done and signature boxes are blank as asked.
- Viewed all four page images. Every entry can be read and nothing important is cut off.
- Compared message.md with the workbook. The correction count, 7-sheet reprint list, weights and who-fixes assignments agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Counts: SP-714022 (stop 2) shows 2 hypochlorite totes, 5,800 lb; the tally and order show 3, 8,700 lb, lots SH-2607-118 (2) and SH-2607-121 (1), so the paper total becomes 23 units, 9,720 lb. SP-714023 (stop 3) shows 6 drums BRK30, 3,828 lb; 5 were loaded (leaker pulled), 3,190 lb, so the paper total becomes 8 units, 5,085 lb. The COA for lot SH-2607-121 is not in the packet (QA lab to print).
   - The work **agrees**
2. Hazmat descriptions: stop 3 BRK30 lacks technical names, should read 'UN3266, Corrosive liquid, basic, inorganic, n.o.s. (sodium hydroxide, potassium hydroxide), 8, PG II'. Stop 5 CS50 tote lacks RQ, should read 'RQ, UN1824, Sodium hydroxide solution, 8, PG II'. Stop 6 CS50 drums show UN1823, should be UN1824; stop 6 phosphoric acid lacks PG III. Stop 7 peroxide shows class 5.1, should be 5.1 (8), PG II.
   - The work **agrees**
3. SP-714025 (stop 5, old template) also has the superseded Plant 1 address, 901 Fidalgo Reach Ln; the order has 2275 Havekost Plant Rd (Plant 2), Anacortes 98221. Its 24-hour emergency contact is blank; should be PacResponse 24-Hour 1-800-555-0137 (Contract No. 20417). Papers for stops 1 and 4 are clean.
   - The work **agrees**
4. Return paper RT-30918 calls 4 unrinsed hypochlorite totes non-hazardous with no HM mark; should have X in HM and read 'RESIDUE: LAST CONTAINED UN1791, Hypochlorite solutions, 8, PG III', no RQ. The manifest return line should then carry the 540 lb as HM.
   - The work **agrees**
5. Manifest: placards must be CORROSIVE and OXIDIZER (class 8 is 34,285 lb, 5.1 is 2,160 lb, total Table 2 hazmat over 1,001 lb); ID numbers 1791, 1824, 2582 are right for the totes. Seal should be 4471826 (tally and scale ticket), not 4471862. Stop 2 should be 23 units, HM 8,700, total 9,720; stop 3 should be 8 units, HM 5,085, total 5,085. Outbound total stays 182 units because the two count errors cancel; HM is 36,445 (not 34,183) and total 43,840 lb (not 41,578).
   - The work **agrees**
6. Cab book: the hazmat certificate of registration expired 06/30/2026; Jennifer Hawkins must supply the current certificate or registration number before departure. Tractor and trailer registration, insurance and the guidebook are in order.
   - The work **agrees**
7. Weights are legal: steer 11,420, drives 32,560, trailer 32,960, gross 76,940 lb. Cargo by scale is 44,800 (76,940 less 32,140); by tally 44,740 (43,840 plus 18 pallets at 50 lb), within 60 lb; by manifest 42,478, short 2,322 lb, which supports the tally.
   - The work **agrees**
8. Loading passes: the peroxide at 1L has only salt beside and behind it, and no acid is next to hypochlorite. Not regulated freight is 7,395 lb. The packet is not OK to roll as printed; the hazmat paper, count, emergency number, placard and registration fixes must be in hand before leaving.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
