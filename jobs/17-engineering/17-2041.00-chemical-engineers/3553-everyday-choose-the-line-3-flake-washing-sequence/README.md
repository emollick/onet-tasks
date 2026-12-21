# Choose the Line 3 flake washing sequence

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Chemical Engineers](../README.md) › everyday assignment for O\*NET task 3553

> **O\*NET task:** Determine most effective arrangement of operations such as mixing, crushing, heat transfer, distillation, and drying.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare four possible orders for a plastic-bottle flake washing and drying line, pick the best one, and issue its heat and material balance and process flow diagram. |
|:---|:---|
| Employer (invented) | Haw Fork Fibers, Inc., Greensboro, NC |
| To hand over | Excel workbook and process flow diagram (PDF) |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Haw Fork Fibers, Inc. – Line 3 wash and dry, process review**  
> Fri 11 Dec 2026, Greensboro, Room 214  
> Present: D. Wagner (notes), A. Kaplan, S. Gardner, K. Kennedy, E. Long, A. Gilbert, Y. Ward
>
> **Where we are**
> - Eight main machines bought from Martinsville, one of each service. No more capital. The order they run in is still open.
> - Andre's separation trials are done. Joan has confirmed utilities.
> - Rate is 8,000 lb/h of ground flake.
>
> **Arrangements on the table**
> - A: air classifier, hot wash, sink-float, friction washer, rinse, centrifuge, dryer, crystallizer. Same as Line 2. Kevin's preference.
> - B: as A, but sink-float ahead of the hot wash, so we don't heat caps.
> - C: hot wash, sink-float, friction washer, rinse, centrifuge, dryer, air classifier, crystallizer.
> - D: as C, but dryer straight into the crystallizer to keep the heat, air classifier last.
>
> **Agreed**
> - The arrangement has to make Emeka's flake spec and stay inside nameplate and Joan's utilities.
> - Of those that do, we take the lowest hourly total of PET lost, steam, caustic, water and sewer, at the rates in the files.
>
> **ACTION – Yasmin, by Fri 18 Dec**  
> Work all four and pick one. Hand over:
> 1. Excel workbook. The four arrangements side by side on the same basis: flake quality, loading against limits, hourly cost, and which one we run and why. Then the full heat and material balance for the one you pick, stream by stream. Live formulas, so Alejandra can check it and change the feed.
> 2. PFD of the picked arrangement, PFD-3-001 Rev A, one 11 x 17 sheet, PDF. Match the Line 2 sheet. Stream numbers and flows to agree with the workbook.
>
> Samuel starts P&IDs from these on Mon 21 Dec, so they need to stand on their own.
>
> Files: process basis, equipment list, trial report, Joan's utilities email, Line 2 PFD.
>
> DW

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EL-3-001\_Equipment\_List\_Rev2.xlsx](inputs/EL-3-001_Equipment_List_Rev2.xlsx) · Excel workbook, 8 KB
- [PB-3-001\_Process\_Basis\_Rev1.docx](inputs/PB-3-001_Process_Basis_Rev1.docx) · Word document, 40 KB
- [PFD-2-001\_RevD\_Line\_2.pdf](inputs/PFD-2-001_RevD_Line_2.pdf) · PDF, 52 KB
- [TR-26-118\_Separation\_Trials.pdf](inputs/TR-26-118_Separation_Trials.pdf) · PDF, 6 KB
- [Utilities\_for\_Line\_3.eml](inputs/Utilities_for_Line_3.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line3\_Wash\_Dry\_Arrangements\_and\_HMB.xlsx](output/Line3_Wash_Dry_Arrangements_and_HMB.xlsx) · Excel workbook, 71 KB
- [PFD-3-001\_RevA\_Line\_3.pdf](output/PFD-3-001_RevA_Line_3.pdf) · PDF, 52 KB

PFD-3-001\_RevA\_Line\_3.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PFD-3-001_RevA_Line_3.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> I've built the workbook and the PFD, and the answer is to run arrangement C. It is the cheapest of the arrangements that make Emeka's flake spec and stay inside nameplate and Joan's utilities.
>
> | At 8,000 lb/h | A | B | C | D |
> |---|---|---|---|---|
> | Hourly total | \$133.62 | \$157.89 | **\$99.09** | \$96.46 |
> | PET lost, lb/h | 170 | 240 | 85 | 85 |
> | Steam, lb/h (limit 2,600) | 2,064 | 1,846 | 2,352 | 2,123 |
> | Polyolefin in product, ppm (limit 100) | 86 | **639** | 78 | 78 |
> | Label film in product, ppm (limit 200) | 171 | **1,508** | 94 | 94 |
> | Label film into CR-370, ppm (limit 250) | 171 | **1,508** | 94 | **934** |
> | Result | Passes | Out | **Run** | Out |
>
> - **A (Kevin's preference):** it works, but costs \$34.53/h more than C, about \$273,000 a year. Ahead of the hot wash, the air classifier throws away 114 lb/h of PET on glued labels. After the dryer it throws away 28 lb/h.
> - **B:** it misses the flake spec on polyolefin and label film, and puts too much film into the crystallizer.
> - **D:** it is \$2.63/h cheaper than C, but the crystallizer would see nearly four times its film limit. Andre's trial at 600 ppm fused film on the paddles.
>
> I ran the Line 2 case through the same method. Its steam, water, caustic and key product flows match the Line 2 sheet to within rounding.
>
> **Margins on C**
> - **Feed rate:** SF-310 reaches nameplate at about 8,315 lb/h. Above that C is out, and the workbook switches to A with a warning that the balance and PFD no longer apply.
> - **Polyolefin:** SF-310 has to remove at least 99.81% to hold the spec. The trials averaged 99.85%, and the worst run was 99.83%.
> - **Steam:** 248 lb/h is left under Joan's limit, and CR-370 is at 91% of its steam duty.
>
> **Before Samuel starts on Monday 21 December**
> - **Sign-off:** drawn, checked, approved and "by" are blank on the PFD, and so are prepared and checked on the workbook. I worded Rev A "Issued for design", as on Line 2, and dated it 11 Dec 2026.
> - **Classifier fan:** the files don't say where BL-306 sits relative to the cyclone. I drew it on the cyclone air outlet, so someone should check the skid in Building 4.
> - **Plant air:** no file gives a demand, so I did not check Joan's 120 scfm. It does not affect the choice.
> - **Sewer:** I counted the sink-float overflow plus the liquor in the filter reject. Water in the floats and fines goes out with the rejects. The other assumptions are on the "Notes and checks" sheet.
>
> Files are in output/:
> - Line3_Wash_Dry_Arrangements_and_HMB.xlsx
> - PFD-3-001_RevA_Line_3.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It picks the right arrangement, the numbers balance, the drawing agrees with the workbook, and changing the feed works. The poorly worded heat label already says temperatures were fixed by the company's basis, and it changes no decision.
- **Nothing** (counts). All four arrangements are worked correctly, the choice is sound, and the drawing matches the workbook. The badly worded heat note already says the temperatures were given, and it changes no flow, cost, steam figure or decision.
- **Nothing**. The choice is right and clearly explained, the sums balance and respond to feed changes, and the drawing matches the workbook. The oddly worded heat note already says the temperatures were given, and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The heat balance shows the unheated sink-float tank 57,710 Btu/h short and labels this as heat gained from the surroundings. A 110 °F tank cannot draw heat from a cooler room; the gap comes from the fixed temperatures in the process basis and should say so. *(reasoning or advice)*

The verdict: The work correctly picks arrangement C, with sound quality, loading and cost figures, a workbook that recalculates when the feed changes, and a matching drawing. Its one fault is a wrong explanation of a small heat mismatch on the sink-float tank, which changes no result.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It picks the right arrangement with a live, fully closing balance, and proves its method by reproducing the existing Line 2 figures. | It picks the right arrangement and proves it with live, fully closing balances whose stream numbers and flows match the drawing. | It picks the right arrangement, rejecting cheaper D on the crystallizer film limit, with a live balance that closes and matches the drawing. |
| What holds it back | The heat balance mislabels a shortfall at the sink-float tank as heat gained from the surroundings, which is physically impossible. | Heat-balance gaps in the wet tanks are labelled as heat gained from surroundings, which is physically wrong for a 110 °F tank. | The heat balance labels mismatches from fixed temperatures as heat gained from surroundings, which is physically wrong for a 110 °F tank. |
| Why this grade | It chooses the correct layout, shows why the slightly cheaper one fails, and recalculates when the feed changes. The drawing matches the workbook and the Line 2 sheet. The one wrong label changes no result. | It correctly rejects the cheapest option because film would foul the crystallizer, and shows C saves \$34.53/h over the Line 2 order. Every balance closes, and the drawing matches house style. The one wrong label changes nothing. | All four options are worked correctly on one basis and the right one is chosen for the right reason. The spreadsheet recalculates, and the drawing matches it and the Line 2 sheet. Only a harmless label is wrong. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The choice, costs, limits, stream flows and drawing agree with the source files and each other. The two poorly worded heat-balance labels affect no steam figure, equipment load or decision, and the sheet says those temperatures were given.
- **Nothing** (counts). The choice of arrangement, costs, limits and flows follow the supplied data, and the drawing agrees with the workbook. The two heat-balance label slips come from temperatures the company specified and change no equipment, steam figure or decision.
- **Nothing**. The choice, costs, limits and flows follow the supplied data, and drawing and workbook agree. Two loosely worded heat-balance remainders come from temperatures the company specified and do not change the choice, steam use or drawing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The heat balance shows the unheated 110 °F sink-float tank giving out 57,710 Btu/h more than enters and calls it heat gained from the surroundings. A warm tank loses heat; the sheet should flag that the specified 110 °F is not supported. *(reasoning or advice)*
2. The overall heat balance labels its leftover 107,330 Btu/h as losses in the wet units plus heat to classifying air. The wet units actually show a net gain of about 54,060, which is subtracted from the 161,390 going to the air. *(wording)*

The verdict: The work correctly picks arrangement C at about \$99 an hour, with a live workbook and a matching flow diagram that can be relied on. The only fault is a small heat mismatch at the sink-float tank, wrongly explained, which changes no decision.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It picks the right arrangement from a live, balanced workbook, proves the method against Line 2, and carries the same flows onto the drawing. | It picks the right machine order with a live, fully closing balance, proves the method against Line 2, and states the operating margins. | It picks the right arrangement with a live, fully closing balance, proves the method on Line 2, and matches the drawing to it. |
| What holds it back | The heat balance explains away a warm, unheated sink-float tank gaining heat instead of flagging that its specified temperature is not supported. | The heat balance explains an unheated warm tank's extra heat as gained from surroundings instead of flagging the given temperature as questionable. | Heat balance notes explain leftover heat carelessly, calling an unheated warm tank's shortfall a gain from surroundings instead of questioning the specified temperature. |
| Why this grade | The choice is correct and clearly justified, the balances close, and the drawing closely matches the Line 2 sheet. Margins and open questions are flagged. The only faults are two heat-balance labels that change no decision. | The choice is correct, the cheaper option is rightly ruled out, and the drawing matches the workbook and the Line 2 format. The only slips are two explanatory labels in the heat balance that change nothing. | The choice is correct and well argued, the spreadsheet recalculates and balances, and the drawing matches both it and the Line 2 sheet. Margins and open questions are stated. The only slips are two harmless heat balance labels. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent model of all four arrangements from PB-3-001, TR-26-118, EL-3-001 and Joan's email: quality, loadings, steam, water, sewer, caustic and cost all match the workbook. Totals are A \$133.62, B \$157.89, C \$99.09, D \$96.46 per hour.
- Pass/fail and pick: A and C qualify. B fails on polyolefin and film, D fails on 934 ppm film into CR-370. C is the cheapest that qualifies, so the pick is right.
- Checked the Inputs sheet against the source files: every feed, removal, condition, rate and limit agrees.
- Recalculated the workbook at 7,000, 8,300, 8,320, 8,450 and 8,600 lb/h, at 2.5% moisture and at higher polyolefin: it stays live with no errors. It switches to A just above 8,315 lb/h with the warning, as the message says.
- Repeated the Line 2 case in Calc A: 1,478.5 lb/h steam, stream 24 at 8,080 lb/h, stream 25 at 1,441 lb/h and NaOH at 31.7 lb/h all match PFD-2-001 as claimed.
- Compared the PFD stream table and notes with HMB - C: all 22 streams, temperatures, steam, sewer and film figures agree.
- Viewed the PFD beside the Line 2 sheet: 11 x 17, same layout, correct unit order and tags, counter-current water routing correct, nothing unreadable or overlapping.
- Checked the message's margins (99.81% polyolefin removal, 248 lb/h steam, 91% CR-370 duty, about \$273,000 a year): all correct.
- Checked the unit heat balances: HW-320, DR-360 and CR-370 close. The wet units leave an unexplained heat gain that is mislabeled.

Inspector 2:

- Wrote an independent mass, NaOH and heat balance for A, B, C and D from PB-3-001, TR-26-118, EL-3-001 and the utilities email. Flake ppm, loadings, steam, water, sewer, caustic and hourly cost all match the workbook (A \$133.62, B \$157.89, C \$99.09, D \$96.46).
- Screened all four against spec, nameplate and utilities. B fails on polyolefin and film, D fails on 934 ppm film into CR-370, A and C pass, and C is cheapest. The pick is right.
- Checked the Inputs sheet against the source files: compositions, removals, conditions, temperatures, rates and limits all agree.
- Recalculated the workbook in LibreOffice: no formula errors, and base values reproduce.
- Changed feed to 6,000, 8,300, 8,400 and 8,600 lb/h. C holds to about 8,315, then it switches to A with a warning, then to 'none' above 8,500, as the message says.
- Changed feed moisture to 3% and SF-310 polyolefin removal to 99.8%. The pass/fail results and wording respond correctly.
- Put the Line 2 case through Calc A. Streams, steam and caustic match PFD-2-001 Rev D to within rounding, as claimed.
- Checked the margins: 99.81% minimum polyolefin removal, 248 lb/h steam spare and CR-370 at 91% of steam duty are all correct.
- Compared the PFD stream table and notes with the HMB - C sheet. Stream numbers, flows, temperatures, steam and sewer figures agree.
- Looked at the PFD image at high resolution: 11 x 17, Line 2 layout followed, tags and routing correct for arrangement C, nothing unreadable or overlapping.
- Viewed the Comparison, HMB - C, Inputs and Notes pages: readable and complete. Unit and overall material balances close.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Arrangement C is the one to run (hot wash, sink-float, friction washer, rinse, centrifuge, dryer, air classifier, crystallizer). Only A and C meet the flake spec and every limit, and C has the lower hourly total: about \$99/h against about \$134/h for A, roughly \$35/h or \$270,000/yr at 7,900 h/yr.
   - The work **agrees**
2. B fails the flake spec: polyolefin about 639 ppm (limit 100) and label film about 1,508 ppm (limit 200), because sink-float on unwashed flake removes only 98.9% of PO and 65% of film. Its film also exceeds the crystallizer limit of 250 ppm. Its cost total would be about \$158/h.
   - The work **agrees**
3. D is cheapest on paper (about \$83/h before any classifier PET loss) but is ruled out: label film entering CR-370 is about 934 ppm against the 250 ppm limit, so film fuses in the crystallizer. Classification of crystallized flake was not trialled.
   - The work **agrees**
4. Flake quality, ppm of dry flake as PO / film / glue and paper / dirt / NaOH: A 86 / 171 / 58 / 64 / 1.1; C 78 / 94 / 54 / 67 / 1.2 (limits 100 / 200 / 100 / 100 / 10). Compositions are feed dry solids of 7,880 lb/h times the series of (1 - trial average removal).
   - The work **agrees**
5. PET to SL-380 and PET lost, from 7,139 lb/h PET in feed: A 6,969 and 170 lb/h (97.6% yield); B 6,899 and 240; C 7,054 and 85 lb/h (98.8% yield). At \$0.46/lb the loss is \$78/h for A and \$39/h for C, which outweighs C's higher steam use.
   - The work **agrees**
6. C steam: hot wash 0.758, dryer 0.667, crystallizer 0.591 MMBtu/h, total 2.016 MMBtu/h or about 2,352 lb/h at 857 Btu/lb, within the 2,600 lb/h available (90%). A uses about 2,064 lb/h (0.725 / 0.656 / 0.388 MMBtu/h).
   - The work **agrees**
7. C loading against limits: hot wash 7,880 of 8,200 lb/h dry solids (96%), centrifuge 7,091 of 7,500 lb/h (95%), dryer evaporation 124 of 150 lb/h, dryer duty 89% and crystallizer duty 91% of nameplate, process wastewater about 12,130 lb/h or 24 gpm of 30 gpm.
   - The work **agrees**
8. C caustic and water: 49.5 lb/h NaOH (100% basis, 98.9 lb/h of 50% solution), hot wash makeup water about 2,255 lb/h, total city water about 12,255 lb/h. Hourly costs for C: PET \$39.2, steam \$27.0, caustic \$16.8, water and sewer \$16.0. For A: \$78.3, \$23.7, \$15.7, \$15.8.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
