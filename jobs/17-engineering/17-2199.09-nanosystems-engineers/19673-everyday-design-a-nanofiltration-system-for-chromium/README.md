# Design a nanofiltration system for chromium groundwater

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanosystems Engineers](../README.md) › everyday assignment for O\*NET task 19673

> **O\*NET task:** Design nanosystems with components such as nanocatalysts or nanofiltration devices to clean specific pollutants from hazardous waste sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a full-scale nanofiltration system that removes hexavalent chromium and PFOS from groundwater at a former chrome-plating site, with calculations and a process flow diagram. |
|:---|:---|
| Employer (invented) | Ostrander Filtration Corporation, Engineered Membrane Systems, Boise, ID |
| To hand over | Excel process design workbook and 11 x 17 PDF process flow diagram with stream table |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **25 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gerald Carlson, Project Coordinator, Lindahl Chrome Site Remediation Trust  
> **To:** Rachel Alvarado, Engineered Membrane Systems, Ostrander Filtration Corporation, Boise (ralvarado@ostranderfiltration.com)  
> **Cc:** Mark Miller (mmiller@ostranderfiltration.com); Marilyn Hill, P.E., Snowbank Environmental  
> **Date:** Tuesday, August 11, 2026  
> **Subject:** Lindahl Chrome Site, Area 200 nanofiltration system: process design for 30 percent submittal
>
> Dear Ms. Alvarado,
>
> Further to the pilot your group completed in June, the Trust requests the process design of the full-scale nanofiltration system for the Lindahl Chrome Site in Boise. The system will take 240 gpm of extracted ground water containing hexavalent chromium and PFOS, return clean permeate for polishing, and send a small concentrate stream to our existing chromium reduction plant.
>
> Please provide two documents:
>
> 1. The process design calculations, as an Excel workbook (.xlsx).
> 2. The process flow diagram with stream table, drawing PFD-200, as an 11 x 17 PDF.
>
> Section 8 of the Basis of Design sets out what each should contain. The choice of recovery, operating pH, array and pumping arrangement is yours, and the calculations should show the reason for each. Ms. Hill will check the workbook line by line before both documents go to the Idaho Department of Environmental Quality, so please keep the formulas live.
>
> The following are enclosed:
>
> - Basis of Design, SE-2217-BOD-02, Rev. 1
> - Extraction well results, March 2025 to June 2026
> - Pilot PT-26-04 data, as released by Mr. Miller
> - Your NX-400 product data and design guide
> - Antiscalant technical letter from Kestrel Water Chemistries
> - Drawing PFD-100, existing plant and tie-in points
>
> We would be grateful to receive both documents by Friday, August 28, 2026.
>
> Yours sincerely,
>
> Gerald Carlson  
> Project Coordinator  
> Lindahl Chrome Site Remediation Trust

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Basis\_of\_Design\_SE-2217-BOD-02\_Rev1.docx](inputs/01_Basis_of_Design_SE-2217-BOD-02_Rev1.docx) · Word document, 39 KB
- [02\_EW\_Groundwater\_Results\_2025-2026.xlsx](inputs/02_EW_Groundwater_Results_2025-2026.xlsx) · Excel workbook, 45 KB
- [03\_Pilot\_PT-26-04\_Data.xlsx](inputs/03_Pilot_PT-26-04_Data.xlsx) · Excel workbook, 28 KB
- [04\_NX-400\_Product\_Data\_and\_Design\_Guide.pdf](inputs/04_NX-400_Product_Data_and_Design_Guide.pdf) · PDF, 7 KB
- [05\_Antiscalant\_Technical\_Letter\_KWC-26-0583.pdf](inputs/05_Antiscalant_Technical_Letter_KWC-26-0583.pdf) · PDF, 4 KB
- [06\_PFD-100\_Existing\_Treatment\_Plant.pdf](inputs/06_PFD-100_Existing_Treatment_Plant.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Area200\_NF\_Process\_Design\_Calculations.xlsx](output/Area200_NF_Process_Design_Calculations.xlsx) · Excel workbook, 297 KB
- [PFD-200\_NF\_Process\_Flow\_Diagram.pdf](output/PFD-200_NF_Process_Flow_Diagram.pdf) · PDF, 13 KB

PFD-200\_NF\_Process\_Flow\_Diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PFD-200_NF_Process_Flow_Diagram.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Mr. Carlson,
>
> The process design calculations and drawing PFD-200 are ready for the 30 percent package. The design meets every criterion in Sections 4, 5 and 7 of the Basis of Design in both operating cases. Points 1 to 3 below need a reply from the Trust or Snowbank.
>
> **Design**
>
> | Item | Selected | Reason |
> |---|---|---|
> | Recovery | 80 %: 192 gpm permeate, 48 gpm concentrate | Below 79.2 % the concentrate exceeds 50 gpm. Above 81.25 % the flux exceeds 13 gfd. |
> | pH | As received, about 7.6, no acid | Scale limits are met without acid. At pH 7.0, permeate chromium would reach about 0.15 mg/L. |
> | Antiscalant | 3.0 mg/L, 0.90 gal/d | This is the supplier's dose at this recovery, and the dose used in the pilot. |
> | Array | 6:3, six elements per vessel, 54 NX-400 | This is the fewest elements that stay under 13 gfd and fit the bay. |
> | Feed pump P-201 | 240 gpm at 108 psi, 25 hp | Sized on the end of year 3 case. |
> | Booster pump P-202 | 104.5 gpm at 20 psi, 3 hp | Without it, stage 1 flux would be about 1.7 times stage 2; the guide limit is 1.3. |
> | Cartridge filter F-201 | 18 cartridges, 40 in, 5 micron | 3.3 gpm per 10 in. |
>
> **Water quality, end of year 3**
>
> | Stream | Parameter | Result | Limit |
> |---|---|---|---|
> | Permeate | Total chromium | 0.065 mg/L | 0.10 mg/L |
> | Permeate | PFOS | 15 ng/L | 25 ng/L |
> | Permeate | PFOA | 2.0 ng/L | 10 ng/L |
> | Permeate | TDS | 330 mg/L | 500 mg/L |
> | Concentrate | Total chromium | 10.2 mg/L | 15 mg/L |
>
> The concentrate is above 5.0 mg/L total chromium, so it is D007 waste. The drawing shows double-contained pipe from the skid to T-301.
>
> **Please confirm**
>
> 1. **Is there about 4 ft of clear space at one end of the skid?** The skid is 22 ft 6 in long in a 24 ft bay. Elements are 40 in long and load from the vessel end, so a door, wall panel or aisle is needed.
> 2. **Can the existing plant take the concentrate load?** It carries about 2.8 times the chromium and PFOS that EW-1 sends now at 50 gpm. It is also above gypsum saturation. Snowbank should check the ferrous sulfate feed, solids handling, gypsum deposits, IX-501 life and sewer permit IU-0417.
> 3. **Is it acceptable to have no installed spare pumps?** I read the standby waiver for the membrane skid as covering the pumps and the cartridge filter.
>
> **For Ms. Hill's review**
>
> - **Pilot permeate:** The pilot permeate at 80 % recovery was 0.107 mg/L chromium, over the limit, and DEQ may ask about it. The pilot recycled its concentrate, so every element saw near-final brine. The staged plant does not. Sheet 3 shows the comparison.
> - **Gypsum:** The pilot scaled at 85 % recovery at a calculated 229 % of saturation, just under the supplier's 230 % limit. That limit has no real margin on this water. The design runs at 169 %.
> - **Booster pump:** It needs about 24 psi at start-up, more than the 20 psi at year 3. The drawing calls for selection at 25 psi, and the 3 hp motor covers both.
> - **Lead element flux:** At start-up it is 16.7 gfd against a limit of 17, so new membrane should be brought up to flow slowly.
> - **Assumptions:** The static mixer loss (1 psi) and fluoride passage are assumed and marked as such. Neither changes a selection.
>
> The workbook formulas are live with no circular references, and each input carries its source. I recalculated it in LibreOffice, not in Excel itself. The written reasons on each sheet describe this design and will not update if inputs change. The drawn and checked fields on PFD-200 are blank for signature.
>
> Files are in /work/output:
> - Area200_NF_Process_Design_Calculations.xlsx
> - PFD-200_NF_Process_Flow_Diagram.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 2 |
| Without it | 40 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The issued design meets every limit, its figures trace to the client's data, and the drawing matches the calculations. The faults only affect what-if trials nobody is proposing, plus a loosely worded note about sources.
- **Nothing** (the middle answer). The design itself is right: water data, recovery, membrane layout, pumps and drawing agree with the client's documents and each other. The faults only appear when someone tries other settings, and the workbook already explains why acid fails.
- **Nothing**. The issued design is sound: it follows the client's rules, meets every limit and matches the drawing. The known faults appear only when someone tries other settings, or concern standard constants, and change no equipment or result.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Make chromium leakage on the pilot sheet follow the chosen pH, using the pilot results at 7.6, 7.0 and 6.6, then confirm pH 7.0 shows about 0.15 and FAIL throughout.
- **40 minutes** (counts). Make the chromium leakage rates follow the chosen pH, using the pilot results at 7.6, 7.0 and 6.6, then confirm pH 7.0 fails everywhere and 7.6 is unchanged.
- **40 minutes**. Make the two chromium leakage design values on the pilot sheet follow the chosen pH using the pilot results, adjust the pH sheet and notes, then retest at 7.6, 7.0 and 6.6.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook invites users to change feed pH, but chromium leakage through the membrane stays fixed at the pH 7.6 value. An acid case at pH 7.0 still shows 0.065 mg/L and PASS, when the workbook's own pH sheet gives 0.15, over the 0.10 limit. *(does not work)*

Slips that would do no harm:

1. The recovery input note allows trial values from 0.75 to 0.86, but at about 0.855 and above two start-up flux ratio cells on the pumping sheet show a divide-by-zero error. The trial table should extend further or the range should stop at 0.85. *(does not work)*
2. The summary says the Inputs sheet holds every typed input with its source. Other sheets also hold typed values, and the formula weights and charges on the influent sheet have no source, though the client asked for one for each input. *(missing)*

The verdict: The design is sound: flows, recovery, membrane layout, pumps and water quality follow the client's data and meet every limit, and the drawing matches the workbook. The main fault is a feed pH input that wrongly shows acid cases passing the chromium limit.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It explains why the pilot's 0.107 mg/L chromium does not predict the plant, then proves compliance element by element with live, cross-checked formulas. | It explains why the pilot's permeate failed the chromium limit while the full-scale plant passes, then proves it with a live element-by-element calculation. | Every design choice is justified with live, traceable calculations, including why the pilot's failing chromium result does not condemn the full-scale plant. |
| What holds it back | Changing the feed pH input leaves chromium passage fixed, so an acid trial would wrongly show PASS on the summary and checks sheets. | Changing the feed pH input does not change chromium leakage, so an acid trial wrongly shows PASS on the permeate limit. | Changing the feed pH input leaves chromium leakage fixed, so an acid case wrongly shows a pass on the key permit limit. |
| Why this grade | The issued design is sound, each choice is justified from the pilot and supplier data, and the drawing matches the calculations. The pH input flaw misleads only someone testing acid, which the workbook itself rejects. | The issued design is sound, fully reasoned, cross-checked and matched by a complete drawing. The pH input fault misleads only someone testing acid, which the workbook itself rejects with correct figures elsewhere. | The issued design is sound, meets every limit, and the drawing matches the workbook. The pH fault affects only an untested alternative, which another sheet correctly rejects. Most professionals would check less and flag fewer open points. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The design meets every limit, and the workbook and drawing agree on the numbers. The spare-pump question is already put openly to the client. The other faults are small notes that change no result or decision.
- **Nothing** (the middle answer). The design is sound, its figures trace to the supplied data, and drawing and workbook numbers agree. The spare-pump question is already put to the client openly. The other faults are notes that change no result.
- **Nothing**. The design meets every limit, the recalculated figures hold, and the drawing matches the workbook. The spare-pump question is already put to the client. The other faults are small notes that change no result or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Reword the workbook's standby note to match the drawing, with feed pump and filter outside the skid, add a matching drawing note, and flag the unspared equipment in the message.
- **25 minutes** (counts). Reword both workbook standby notes to say the feed pump and filter sit outside the skid, match the drawing with a note, and flag the unresolved waiver in the message.
- **35 minutes**. Settle whether the feed pump and cartridge filter belong to the skid, make the workbook's standby note and the drawing agree, and flag the no-spares question accurately in the message.

### Confirmed mistakes

Mistakes that matter:

1. The workbook justifies having no spare pumps by saying the feed pump and cartridge filter are part of the membrane skid, which needs no standby. The drawing shows both outside the skid. The two documents should agree, and the message should have flagged the conflict. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says recovery can be set anywhere from 75 to 86 percent. At 86 percent two pumping cells show a divide-by-zero error, and above 84 percent it still gives an antiscalant dose the supplier does not recommend. The range should stop at 84 percent. *(does not work)*
2. The workbook and message say every typed input is listed with its source. The chemical formula weights on the influent sheet and the pilot membrane area in the log check are typed in with no source. The values are correct. *(missing)*

The verdict: The design is sound: influent, recovery, membrane layout, pumps and water quality all check out against the source files and meet the limits. The main fault is that the no-spare-pump argument relies on a skid boundary the drawing contradicts.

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
| What it does best | It works the design element by element with live, sourced formulas and explains why the pilot's failing chromium result does not carry over to the plant. | It works the design element by element for both cases, with live formulas, and correctly explains why the pilot's over-limit chromium will not recur at full scale. | It justifies recovery, pH, array and pumping with live element-by-element calculations, and explains why the pilot's failing chromium result does not condemn the plant. |
| What holds it back | The no-spare-pumps reasoning treats the feed pump and cartridge filter as part of the skid, while the drawing shows them outside it. | The workbook justifies having no spare pumps by calling the feed pump and filter part of the skid, while the drawing shows them outside it. | It excuses missing spare pumps by calling the feed pump and filter part of the skid, while its own drawing shows them outside it. |
| Why this grade | The design meets every limit, the calculations can be followed line by line, and the drawing is complete. The spare-pump reasoning is inconsistent, but the message openly asks the client to decide that point. | Every requested calculation is there, traceable and consistent with the drawing's stream table. It raises real site problems early. The spare-pump reasoning conflicts with the drawing, but the message asks the client to confirm that point. | The design is sound, meets every limit and can be checked line by line. It raises site problems many would miss. The spare-pump inconsistency is real, but the message already asks the client to confirm that point. |

<details>
<summary>1 report that did not hold when checked</summary>

- The drawing shows the booster pump raising pressure from 99 to 117 psig, about 17 to 18 psi, but lists its duty as 20 psi. The 3 psi interstage loss that explains the gap is not noted on the drawing.
  - Dropped: Values are correct: stream 5 is the stage 1 outlet, and the 3 psi line allowance explains the 20 psi duty, as sheet 9 states.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the design influent by the BOD Sec. 3 rule (max for Cr/PFOS/PFOA, mean for the rest, duplicates handled, EW-5 three rounds): matches sheet 2 (Cr 2.089 mg/L, PFOS 621.5 ng/L, PFOA 38.9 ng/L, Ca 126.8, SO4 416).
- Compared Data\_EW, Data\_Pilot\_Lab and Data\_Pilot\_Log cell by cell with inputs/: no differences.
- Recalculated the workbook in LibreOffice: no change from stored values and no error cells. With recovery changed to 81 %, the results followed the input.
- Wrote a separate element-by-element model for both cases. It agrees on stage inlet pressures (99.5/103.3 and 117.3/116.6 psig), booster rise (24.3 and 20.1 psi), lead flux (16.73 and 15.86 gfd), permeate Cr 0.065 mg/L, PFOS 15.0 ng/L, TDS 330 mg/L and concentrate Cr 10.2 mg/L.
- Checked solute passage, specific flux, gypsum, barite, silica and LSI against the pilot data, design guide and antiscalant letter: correct, including 229 % gypsum for the 85 % pilot run and 169 % for the design.
- Checked recovery window, array choice, pump horsepower and motor sizes, cartridge count, antiscalant dose, gal/d and drum days: correct.
- Compared the PFD-200 stream table and equipment list with sheets 9 and 10, and checked its mass balance: values match and balance. Page is 11 x 17 and legible.
- Checked the PFD against BOD Sec. 8: tags, sizes, duties, tie-ins, valves, instruments, all required stream parameters and double-contained concentrate pipe are present.
- Checked the figures in the cover message against the workbook: they agree.

Inspector 2:

- Design influent: rebuilt the flow-weighted blend from the raw well export using BOD Sec. 3 rules. All parameters match (total Cr 2.089 mg/L, PFOS 621.5 ng/L, PFOA 38.9 ng/L, Ca 126.8 mg/L, SO4 416 mg/L).
- Source data: compared Data\_EW, Data\_Pilot\_Lab and Data\_Pilot\_Log with the input files row by row. No differences.
- Pilot passage and specific flux: recomputed solute passage for every phase. Matches (Cr 1.19 %, PFOS 0.93 %, design A25 0.354).
- Element-by-element model: wrote an independent solver for both cases. Pressures, lead flux, booster rise, permeate and concentrate all match (year 3 inlet 117.3 psig, booster 20.15 psi, permeate Cr 0.0646 mg/L, concentrate Cr 10.19 mg/L).
- Scale checks, antiscalant dose and storage, motor sizes, cartridge loading and Cv: traced the formulas against the guide and supplier letter. Correct.
- Full recalculation in LibreOffice: no cell changed and there are no error values in the issued case.
- Changed inputs: recovery 0.75, 0.81, 0.83 to 0.86, stage ratio 1.0, 1.3 and 1.7, and 7 stage 1 vessels. Works except at 0.86 recovery, which gives #DIV/0!.
- PFD-200: 11 x 17 page confirmed. Stream table, equipment list and notes agree with the workbook. Tags, tie-ins, double-contained pipe, sample valves and cleaning connections are present and legible.
- Message figures checked against the workbook: all agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design influent at 240 gpm (flow-weighted; well maxima for Cr/PFAS, means for the rest, rounds Q3-25 to Q2-26): total Cr 2.09 mg/L, Cr(VI) 2.06 mg/L, PFOS about 622 ng/L, PFOA about 39 ng/L, Ca 127, SO4 416, HCO3 246, Cl 105, NO3-N 7.2, SiO2 38 mg/L, Ba 0.028 mg/L, pH 7.6; summed TDS about 1,170 mg/L.
   - The work **agrees**
2. Recovery 80% (192 gpm permeate, 48 gpm concentrate). The 50 gpm limit at T-301 needs at least 79.2%; gypsum reaches its 230% limit at about 84%, and the pilot scaled with gypsum at 85% but was stable at 80%. At 80% the concentrate is at about 170% gypsum saturation (up to about 190% if full Ca and SO4 rejection is assumed), barite about 3,500%, LSI about +1.9 to +2.0, silica about 65 to 83 mg/L, all within limits.
   - The work **agrees**
3. Run at the natural pH of about 7.6 with no acid. Pilot Cr passage, permeate over mean feed/concentrate, is about 1.2% at pH 7.6, 2.8% at pH 7.0 and 4.7% at pH 6.6. With the 1.3 year 3 factor, pH 7.0 gives about 0.15 mg/L Cr and pH 6.6 about 0.25 mg/L, both over the 0.10 mg/L limit.
   - The work **agrees**
4. Array 6:3 vessels with six NX-400 elements each, 54 elements, 21,600 sq ft, 12.8 gfd average. The 13 gfd cap needs at least 53.2 elements; seven-element vessels (25 ft 10 in) do not fit the 24 ft bay. Stage 2 concentrate is 16 gpm per vessel against a 14 gpm minimum.
   - The work **agrees**
5. Pressure at year 3 and 12.5 C (A25 about 0.355 gfd/psi, TCF 0.678, flow factor 0.80): stage 1 inlet about 114 to 116 psig with 25 to 30 psi interstage boost. Without boost the inlet is about 124 psig and the stage flux ratio about 1.65, over the 1.3 limit, so a booster or stage 1 permeate back pressure is needed. With 30 psi boost the fluxes are about 13.0 and 12.4 gfd. Start-up at 15 C needs about 98 to 99 psig with the same boost.
   - The work **differs, and the work is right**: Work holds a 1.20 flux ratio, so 20 psi boost and 117 psig inlet; valid under the 1.3 limit.
6. Permeate at year 3: total Cr about 0.065 mg/L (limit 0.10), PFOS about 15 ng/L (25), PFOA about 2 ng/L (10), NO3-N about 6.9 mg/L (10), SO4 about 16 mg/L, Cl about 71 mg/L, TDS about 330 mg/L (500). All criteria are met.
   - The work **agrees**
7. Concentrate at year 3: 48 gpm, total Cr about 10.2 mg/L, PFOS about 3,050 ng/L, TDS about 4,500 mg/L. Cr is within the 15 mg/L limit of T-301 and above 5.0 mg/L, so the stream is D007 and the pipe to T-301 is double-contained.
   - The work **agrees**
8. Equipment: feed pump 240 gpm at about 104 to 106 psi rise (about 240 ft; suction 15 psig after a fouled cartridge filter, discharge about 119 to 121 psig), about 20 bhp, 25 hp motor. Booster about 110 gpm at 25 to 30 psi, about 3 bhp, 3 to 5 hp motor. Antiscalant 3.0 mg/L, about 8.7 lb/day or 0.9 gal/day, so one 55 gal drum covers 30 days. Cartridge filter of 60 to 80 ten-inch equivalents.
   - The work **differs, and the work is right**: 108 psi includes 1 psi mixer loss and lower boost; booster 20 psi follows the chosen ratio. Same 25 and 3 hp motors.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
