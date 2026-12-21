# Redesign a gold nanoparticle purification step

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nanosystems Engineers](../README.md) › everyday assignment for O\*NET task 19670

> **O\*NET task:** Design nano-based manufacturing processes to minimize water, chemical, or energy use, as well as to reduce waste production.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The changeover steps tell the crew to remove the old filter module without first draining the skid, which still holds 14 L of caustic. A drain to the neutralizing tank must come first, or workers open a caustic-filled loop. *What could happen:* Workers following step A unfasten the old filter while the equipment still holds 14 litres of caustic cleaning liquid, which can spill or splash onto skin and into eyes.

| What was asked | Redesign a diagnostics plant's gold nanoparticle filtration step to cut water, chemicals, energy and hazardous waste, and draft the operating instruction for it. |
|:---|:---|
| Employer (invented) | Pedernales Diagnostics, Inc., Austin, TX |
| To hand over | Excel process design workbook and revised Word process instruction |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 30) |
| Left for a person after the AI | **33 minutes**, so 97.9% of a person's time is saved (three judges: 33 minutes, 33 minutes, 35 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Pedernales Diagnostics, Inc.**  
> **MEMO**
>
> **To:** Hassan Pierce, Nanoparticle Process Engineering  
> **From:** Folake Richards, Manufacturing Engineering, Building 3  
> **Date:** May 11, 2026  
> **Re:** CR-26-052, GC-40 purification redesign
>
> Hassan,
>
> GC-40 purification uses too much water and ships too much azide waste. The Rev F settings were scaled over from the bead line and nobody has revisited them since. Larry's characterization is finished, so redesign the step on the existing skid.
>
> What I need:
>
> - At least 65 % less purified water per batch than Rev F.
> - Azide waste to the WT-12 tote as close to zero as you can get it.
> - Less caustic, BSA and energy wherever the data supports it.
> - Every limit in QS-2208 still met, including at the top of the feed IgG range and with a module near the end of its life.
>
> Send me two files by Wednesday, May 20:
>
> 1. **Process design workbook (.xlsx).** Membrane sizing and run time, diafiltration and free IgG clearance, then a step-by-step volume and materials balance for Rev F and your design side by side. Show water, chemicals, energy, each waste stream and cost, per batch and per year at plan volume. Keep the formulas live. Check your run time against the batch log, not just the pilot data.
> 2. **MPI-0417 draft Rev G (.docx).** Same layout as Rev F, with settings, flow diagram, procedure steps, waste routing and revision entry all updated. Mark it DRAFT. Jacob Armstrong's crew will run the engineering batches from it the week of June 8, so it has to stand on its own at the skid.
>
> Use what we have on the shelf. There is no capital for this and no time to wait on an order.
>
> Attached: MPI-0417 Rev F, DR-26-031, EQ-310, QS-2208, the SK-310 batch log for January to April, and Susan Stone's utility and waste factors.
>
> Folake

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bldg3\_utility\_waste\_factors\_FY26.xlsx](inputs/Bldg3_utility_waste_factors_FY26.xlsx) · Excel workbook, 7 KB
- [DR-26-031\_TFF\_characterization.xlsx](inputs/DR-26-031_TFF_characterization.xlsx) · Excel workbook, 14 KB
- [EQ-310\_TFF\_skid\_data\_sheet.pdf](inputs/EQ-310_TFF_skid_data_sheet.pdf) · PDF, 78 KB
- [MPI-0417\_RevF\_GC-40\_TFF\_purification.docx](inputs/MPI-0417_RevF_GC-40_TFF_purification.docx) · Word document, 93 KB
- [QS-2208\_GC-40\_purification\_limits.pdf](inputs/QS-2208_GC-40_purification_limits.pdf) · PDF, 6 KB
- [SK-310\_GC40\_batch\_log\_2026.csv](inputs/SK-310_GC40_batch_log_2026.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-26-052\_GC-40\_process\_design.xlsx](output/CR-26-052_GC-40_process_design.xlsx) · Excel workbook, 111 KB
- [MPI-0417\_RevG\_DRAFT\_GC-40\_TFF\_purification.docx](output/MPI-0417_RevG_DRAFT_GC-40_TFF_purification.docx) · Word document, 108 KB

MPI-0417\_RevG\_DRAFT\_GC-40\_TFF\_purification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MPI-0417_RevG_DRAFT_GC-40_TFF_purification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MPI-0417_RevG_DRAFT_GC-40_TFF_purification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Folake,
>
> The workbook and the MPI-0417 Rev G draft are done. Rev G cuts purified water 80 % and sends no azide to WT-12. On paper it meets every QS-2208 limit, at 3.6 µg/mL feed IgG and with a module at 70 % permeability.
>
> | Per batch | Rev F | Rev G |
> |---|---|---|
> | Purified water | 625 L | 125 L |
> | Azide waste to WT-12 | 503 L | 0 |
> | NaOH | 29.4 mol | 2.1 mol |
> | BSA | 550 g | 110 g |
> | Electricity | 10.5 kWh | 2.9 kWh |
> | Operating cost, modules not included | \$1,812 | \$220 |
>
> At 120 batches a year, that saves about \$191,000 and 60,000 L of azide waste.
>
> **What changes**
> - **Module:** the 1.4 m² HF750-14 replaces the 2.8 m² module.
> - **Diafiltration:** it runs at OD 40, with 6 diavolumes at 6 L.
> - **Azide:** it goes in only at BV-320, so permeate can go to PS-3.
> - **Cleaning:** 0.1 N NaOH replaces 0.5 N, and the flush after CIP is gone.
>
> **Run time is the tight limit**
> - The skid delivers about 82 % of the pilot flux, and less as a module ages.
> - Corrected for that, Rev G takes about 4.5 h on a mid-life module, against about 3.3 h for Rev F.
> - At 70 % permeability with the largest feed in the log, it takes 4.95 h against the 5.0 h limit. A slow batch would go over.
> - The draft therefore holds the batch for process engineering below 75 %, not 70 %.
> - The times include my 15-minute estimate for valve changes, drain and chases, which the log doesn't record.
>
> **Before June 8**
> 1. **Will the bead line release its two HF750-14 spares?** If not, the HF750-28 with the Rev G approach still saves 67 % of the water with no azide waste. The MPI settings would need changing.
> 2. **Can someone bench-test adding 5 % azide stock to OD 20 bulk?** Nobody has tried it on GC-40.
> 3. **Is there a site method for the water permeability test?** Rev F gives no pressure, so I set 0.10 bar.
>
> **Also worth knowing**
> - **Module supply:** I estimate 15 to 24 batches per module, so the two spares last about 3 to 5 months. Order more early. Module spend could rise from about \$11,000 to as much as \$19,000 a year.
> - **Aged modules:** we have no data on IgG clearance through an old module. The June batches take extra samples, but on new modules they can't settle it.
> - **Rev F compliance:** its rinse before CIP carries about 0.25 g of azide per batch to GR-07 and PS-3, which EHS-114 doesn't allow. Susan should hear about this now, because it continues until Rev G starts.
> - **Changeover:** the first Rev G batch needs a one-time flush of about 50 L to WT-12 to clear old azide from the lines.
>
> I put H. Pierce as author in the revision entry.
>
> Files are in output/:
> - CR-26-052_GC-40_process_design.xlsx
> - MPI-0417_RevG_DRAFT_GC-40_TFF_purification.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 33 minutes | 3 | 2 |
| Without it | 25 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The design meets the water, waste and quality targets, and the figures hold together. But the crew's procedure would have them open a skid full of caustic, and omits a trial needed before dosing a whole batch.
  - Add a first changeover step telling the crew to drain the 14 L of caustic to the neutralization tank, with a caustic warning, before removing the old filter. (10 minutes)
  - Add a hold to the crew's procedure: no azide goes into a full batch until the small bench trial the workbook calls for has passed. (5 minutes)
- **25 minutes** (counts). The design is sound, meets every target and is checked against real batches. But the crew's instructions would have them open equipment full of caustic, and omit a test the designer says must come before the first batch.
  - Add a first changeover step to drain the old caustic cleaning liquid from the equipment to the neutralization tank, with a caustic warning, before the old filter is removed. (10 minutes)
  - Add a hold to the crew's procedure: no preservative goes into a full batch until the small bench test of that addition has passed and been signed off. (10 minutes)
  - Replace the fixed 234-liter check in the concentration step with actual feed volume less 6 liters, plus or minus 3, so normal batches do not appear to fail. (5 minutes)
- **38 minutes**. The design is sound, meets the savings targets and checks run time against real batches. But the crew works from the procedure alone, and it misses a caustic drain, an azide trial hold and a clear filter-change rule.
  - Add a first changeover step: drain the 14 L of caustic from the skid to the neutralization tank before removing the old filter, with a caustic and protective-gear warning. (10 minutes)
  - Put a hold in the crew's procedure: no azide goes into a full batch until the small bench trial of that addition has passed. (8 minutes)
  - Make the procedure say to change the filter at 75 % permeability, matching the workbook, instead of only calling engineering between 70 and 75 %. (5 minutes)
  - Add a water-temperature correction to the filter permeability test, so a warm or cold day does not pass a worn filter or reject a good one. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The changeover steps tell the crew to remove the old filter module without first draining the skid, which still holds 14 L of caustic. It should be drained to the neutralization tank first, with a caustic warning. *(missing)*
2. The workbook says the procedure changes the filter module at 75 % permeability, which it relies on to stay under the 5-hour limit. The procedure only says to call process engineering between 70 and 75 %. *(reasoning or advice)*
3. The workbook says adding concentrated azide to finished product is untested and needs a bench trial before the first engineering batch. The crew's procedure never mentions this, so a full batch could be dosed untested. *(missing)*
4. The filter permeability test records water temperature but never corrects for it. Across the allowed 18 to 24 °C the reading shifts about 15 %, enough to pass a worn module or stop a good one. *(reasoning or advice)*
5. The workbook says changing a setting updates every sheet, but the quality-limit checks are tied to fixed test results. Entering a flush, rinse, cleaning or shear setting that fails the limits still shows PASS. *(does not work)*

Slips that would do no harm:

1. The concentration step gives a fixed permeate target of 234 ± 3 L beside an instruction to expect feed volume less 6 L. Normal feed variation would put 12 of the 40 logged batches outside the fixed target. *(fact or figure)*
2. Pump energy for the new process includes 15 minutes of handling time, but the old process figure does not. The difference is about one cent per batch and changes no conclusion. *(fact or figure)*

The verdict: The redesign is sound and well supported: 80 % less water, no azide waste and all limits met on paper. The crew's procedure is not ready to run, because it omits a caustic drain, a required bench trial and a firm module-change rule.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | about the same | about the same | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The design cuts water 80 % and azide waste to zero using shelf parts, with run time corrected against the real batch log. | It corrects pilot run times with the real batch log and picks on-shelf equipment that cuts water 80 % and azide waste to zero. | It corrects pilot run time with the real batch log and picks an on-shelf design that cuts water 80 % and azide waste to zero. |
| What holds it back | The crew procedure omits draining caustic before the module swap, the azide bench trial, and the firm 75 % module change the workbook relies on. | The crew's procedure omits draining caustic before the module swap and never mentions the bench trial needed before dosing azide into finished product. | The crew's procedure omits draining caustic before the module swap, the bench trial for azide addition, and the firm 75 % module change-out. |
| Why this grade | The design is sound, beats the water target and meets the quality limits with honest margins. The shop-floor draft needs a few important lines added, including a caustic drain step, before the June batches. | The design is sound, meets every target and is well evidenced. The draft procedure is usable but needs a few corrections before the crew runs it, notably a caustic drain step and an azide trial warning. | The design is sound, beats every target and is checked against real production data. The crew's instructions miss a caustic drain step and two warnings the workbook itself raises, all quick to fix before June. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The design and its figures hold up and meet the request. But the crew will follow the procedure as written, and it has them open caustic-filled equipment, may weaken the cleaning solution, and gives one wrong check value.
  - Add a step at the start of the changeover to drain the 14 L of caustic to the neutralizing tank before the old filter is removed, and update the waste table. (10 minutes)
  - Add instructions to drain the equipment after the last water rinse before cleaning solution is mixed, and again before product enters, with where each drain goes. (15 minutes)
  - Change the step 12 permeate target to actual feed volume minus 6 L, and add a place earlier in the procedure to record the feed volume. (8 minutes)
- **33 minutes** (counts). The design, calculations and savings hold up and meet the request. But the crew will follow the procedure literally, and it omits a caustic drain before the skid is opened, other drains, and a correct volume check.
  - Add a step at the start of the changeover to drain the old caustic to the neutralizing tank before anyone removes the filter, and update the waste-routing table. (10 minutes)
  - Add steps to drain leftover water from the skid before cleaning solution is mixed and before product enters, saying where each drain goes. (15 minutes)
  - Have the crew record the actual feed volume, and change the fixed 234 L target in step 12 to that volume minus 6 L. (8 minutes)
- **35 minutes**. The design and its figures hold up and meet the request. But the crew will work directly from the procedure, and it omits draining caustic before opening the skid, two other drains, and a correct volume check.
  - Add a first changeover step to drain the skid's 14 L of caustic to the neutralizing tank before anyone removes the old filter, and update the waste table. (10 minutes)
  - Add steps to drain leftover water from the skid before cleaning solution is mixed, and to empty the loop before the gold feed enters. (15 minutes)
  - Change step 12's fixed permeate target to actual feed volume minus 6 L, and add a place earlier for the crew to record the feed volume. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The changeover steps tell the crew to remove the old filter module without first draining the skid, which still holds 14 L of caustic. A drain to the neutralizing tank must come first, or workers open a caustic-filled loop. *(missing)*
2. No step drains the skid after the last water rinse, before cleaning solution is mixed. Leftover water could thin the caustic to about 0.08 N, below the 0.1 N minimum tested. The same drain is missing before feed enters. *(missing)*
3. Step 12 gives a fixed permeate target of 234 ± 3 L, but the right figure is actual feed volume minus 6 L. About 3 in 10 past batches would miss it when run correctly, and no step records the feed volume. *(fact or figure)*

Slips that would do no harm:

1. The workbook says three times that the draft procedure changes the filter module at 75 % permeability. The procedure only tells the crew to call process engineering between 70 and 75 %, and to stop below 70 %. *(wording)*
2. The Settings sheet says changing a yellow cell updates everything. Changing wall shear leaves crossflow and pump energy unchanged, and changing the module leaves tank level setpoints wrong. The submitted design's own figures are unaffected. *(does not work)*

The verdict: The redesign is sound and well checked: it cuts purified water 80 %, ends azide waste and meets the quality limits on paper. The shop-floor procedure needs fixing before use, because it omits two skid drains, one a caustic hazard, and gives a wrong fixed target.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It corrects pilot run times with the real batch log and finds a design cutting water 80 % with no azide waste. | It corrects pilot run times with the batch log and shows a design cutting water 80 % and azide waste to zero within every limit. | The design cuts water 80 % and azide waste to zero, with run time honestly corrected against the real batch log and every limit checked. |
| What holds it back | The procedure omits skid drains, including before removing the old caustic-filled module, so it cannot safely go to the crew unedited. | The skid procedure omits key drain steps, including emptying 14 L of caustic before crews remove the old filter module. | The floor procedure omits key drain steps, including emptying 14 L of caustic before the crew removes the old filter module. |
| Why this grade | The design beats every target, respects the equipment's real limits and openly flags its risks. The draft instructions need a few drain steps and one corrected target, quick fixes in review before the June batches. | The design is sound, uses shelf parts, beats the targets and is honest about its tight run time. The crew procedure needs a few drain steps and one corrected target before use, which are quick but important fixes. | The engineering is sound, beats every target and flags its own risks. The crew procedure needs a few added drain steps and one corrected target before June, which a normal draft review would fix quickly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the pilot flux model in Python (finer grid, OD-dependent TMP correction, batch-log fit). Rev G came out at 4.17 / 4.46 / 4.94 h for new / mid-life / 70 % with largest feed. This matches the workbook's 4.17 / 4.47 / 4.95 h.
- Recalculated the whole workbook in LibreOffice. All cached values reproduce and there are no error cells.
- Compared the batch log and pilot data sheets in the workbook with the source files. They match.
- Checked free IgG clearance at 3.6 µg/mL feed, 6 DV and the slowest sieving. It gives about 0.022 µg/mL against the 0.050 limit, so it passes.
- Checked water, NaOH, BSA, azide, citric acid, energy and cost against the FY26 factors. 625 to 125 L, \$1,812 to \$220 and about \$191,000 a year all hold.
- Checked the flush, rinse, CIP, storage, TMP, shear, load and level choices against DR-26-031, QS-2208 and EQ-310. All are within limits.
- Checked the stock and lead-time claims and the EHS-114 waste routes for a normal Rev G batch. They are correct.
- Walked through the MPI Rev G procedure step by step from the state Rev F leaves the skid in. The changeover has no drain of the caustic storage fill.
- Tested the MPI step 12 permeate target against the 40 logged feed volumes. 12 of the 40 fall outside it.
- Viewed all MPI pages and the main workbook pages. The flow diagram volumes match the balance, and nothing is unreadable.

Inspector 2:

- Rebuilt the flux model independently (ln OD interpolation, Rev F raised to 0.60 bar, fitted to 38 logged batches). Rev F pilot rate is 149.9 min. Rev G comes to 4.46 h mid-life and 4.94 h at 70 % with the largest feed. This agrees with the workbook.
- Recalculated free IgG clearance at 3.6 µg/mL feed, slowest sieving and 5.94 DV: 0.022 µg/mL in the bulk. Agrees and passes.
- Checked the water, buffer, NaOH, BSA, azide, waste, energy and cost balances for Rev F and Rev G. 625 L against 125 L, 503 L against 0 L, and \$1,812 against \$220 all hold.
- Compared the workbook's copied pilot data and batch log with inputs/ cell by cell. No transcription differences and no error cells.
- Checked module stock, volumes, LIC-310 range, pump range, TK-305 minimum, waste routes and QS-2208 limits. The chosen settings comply.
- Checked the flush, rinse and CIP selections against DR-26-031 sheets 5 and 6. The choices are supported.
- Walked the MPI Rev G procedure step by step against EQ-310 and Rev F. Found missing drain instructions and a permeate target that is too narrow.
- Traced the Settings sheet formulas. Crossflow does not follow the wall shear cell, and the level setpoints do not follow the module.
- Looked at all four MPI pages and the main workbook pages. Layout, flow diagram and DRAFT marking are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rev F baseline: about 625 L purified water per batch (112 flush + 275 buffer prep + 56 rinse + 56 CIP + 112 flush + 14 storage); about 608 L if only buffer actually used is counted. The batch log meter averages 642 L. Azide waste to WT-12 is about 503 L per batch (14 + 216 + 240 + 16 + 17 unused); the log averages 507 L. At 120 batches: about 75,000 L water and 60,400 L azide waste per year.
   - The work **agrees**
2. Plant flux runs at about 0.86 of the pilot curves (lowest batch about 0.80). Integrating the 6000 s-1 flux data for Rev F predicts about 61 min concentration and 89 min diafiltration; the log averages 71 and 104 min. Run time for the new design must carry this derate.
   - The work **differs, and the work is right**: It gets 0.82 because it first corrects pilot flux from 0.30 to Rev F's 0.60 bar, a fairer comparison.
3. Concentrate 240 L to about OD 40 (6 L) before diafiltration. At 4000 s-1 OD 40 grows 2.1 nm in 4 h (limit 3.0), while OD 60 grows 3.7 nm in 2 h. OD 40 at 6000 s-1 grows 4.1 nm in 4 h. 6 L is above the minimum recirculated volume of about 3.6 L (2.0 + 1.3 + 0.26).
   - The work **agrees**
4. About 6 diavolumes (5 is the bare minimum, 5 to 7 defensible), so about 36 L of buffer instead of 240 L. The washout slope at OD 40 gives sieving of about 0.82. From 3.6 ug/mL in the feed, free IgG is about 4.8 ug/mL at the start of diafiltration. After 6 DV it is about 0.034 at OD 40 and 0.017 in the OD 20 bulk (limit 0.050); 5 DV gives about 0.039.
   - The work **agrees**
5. Module HF750-14 (1.40 m2, two on the shelf) at about 4000 s-1 (9.8 L/min) and TMP about 0.30 bar, where flux has nearly levelled off. Concentration plus diafiltration takes about 3.4 h at pilot flux, 4.0 h at average plant flux and 4.3 h at the worst logged flux, before about 0.2 h of chase; limit 5.0 h. Load is 171 L/m2, inside the tested 200. HF750-09 fails on time (about 6.0 h) and load (258 L/m2), and is not in stock.
   - The work **agrees**
6. Azide waste can go to zero: make the diafiltration buffer without azide and dose the bulk in BV-320 only. 11.6 L at 0.05 % w/v needs about 5.8 g, or about 116 mL of the 5 % stock. Permeate then goes to PS-3. Azide-free buffer is allowed by QS-2208 section 4 because the run is under 8 h.
   - The work **agrees**
7. Flush and cleaning: pre-use flush about 25 L/m2 (35 L; the 60-cycle module first passes at 20 L/m2), rinse about 10 L/m2 (14 L, first 7 L to GR-07), CIP 0.1 N NaOH at 45 C for 30 to 60 min at 10 L/m2 (93 to 95 %, limit 90 %), or 0.25 N at 22 C for 60 min (91 %). The post-CIP water flush can be dropped, since the module is stored in fresh 0.1 N NaOH and permeability can be measured on the pre-use flush. NaOH falls from about 29.4 to 2.1 mol per batch.
   - The work **agrees**
8. New design totals with these choices: about 125 L purified water per batch (35 flush + 55 buffer prep + 14 rinse + 14 CIP + 7 storage), about 80 % below Rev F and past the 65 % target. BSA falls from 550 to 110 g and energy from about 11 to 3 kWh per batch. Cost of the listed items falls from about \$1,810 to \$220 per batch, about \$190,000 per year at 120 batches. Other sound choices move these figures somewhat.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
