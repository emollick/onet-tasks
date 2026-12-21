# Recommend fixes for failing steam-vault monitor boards

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 20498

> **O\*NET task:** Recommend repair or design modifications of electronics components or systems, based on factors such as environment, service, cost, or system capabilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find why a steam utility's vault monitor boards keep failing, choose between repairing, modifying and replacing them, and issue the revised parts list and marked-up schematic. |
|:---|:---|
| Employer (invented) | Aramingo Instrument & Electronics, Philadelphia, PA |
| To hand over | Word recommendation report, Rev D parts list in Excel, and marked-up schematic PDF |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 27) |
| Left for a person after the AI | **20 minutes**, so 98.8% of a person's time is saved (three judges: 16 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nadia Richardson, Maintenance Superintendent, Callowhill Steam Company  
> **To:** Dmitri Reed, dreed@aramingoie.com  
> **Date:** Tuesday, February 10, 2026  
> **Subject:** VM-2 vault monitors: fix them properly or replace them?
>
> Dmitri,
>
> We keep paying you to fix the same VM-2 boards. You have 11 on the shelf and I have seven dark vaults. Before I release any of them I want an engineering answer: keep repairing as we do now, modify the board, or buy Brandywine's new VM-3. Whatever we do has to last through summer 2031.
>
> Send me:
>
> 1. Your recommendation as a Word document, about 3 to 5 pages. Tell me what is failing and why, what you would change on the board, which part goes in each place and why it will hold up in our vaults. Put the numbers behind it. Compare the cost of the three choices through summer 2031. Tell me what to do with the 11 on your shelf and the 29 still running, and in what order. It goes to Virginia Parker, our operations director, so put the answer on page one.
> 2. If you recommend changing the board, a Rev D parts list in Excel, same layout as Rev C, with the changed lines marked. Your shop will build from it.
> 3. The schematic marked up to match, PDF.
>
> Attached:
>
> - our site data sheet and the 2025 vault temperatures
> - Brandywine's VM-3 quote
> - the Rev C schematic and parts list
> - Igor Ford's repair log and bench measurements
> - Soo-ah Bennett's candidate parts and your shop rates
>
> Pick from Soo-ah's list. She has prices and lead times on all of it.
>
> I need this by Friday, February 20. Inspection starts April 6 and I want good units going into the vaults by then.
>
> Nadia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Brandywine\_quote\_BT-26-0118\_VM-3.pdf](inputs/Brandywine_quote_BT-26-0118_VM-3.pdf) · PDF, 3 KB
- [Candidate\_parts\_and\_shop\_rates.xlsx](inputs/Candidate_parts_and_shop_rates.xlsx) · Excel workbook, 9 KB
- [PCA-2140\_RevC\_BOM.xlsx](inputs/PCA-2140_RevC_BOM.xlsx) · Excel workbook, 7 KB
- [PCA-2140\_RevC\_schematic.pdf](inputs/PCA-2140_RevC_schematic.pdf) · PDF, 44 KB
- [VM-2\_bench\_notes\_2026-02-04.docx](inputs/VM-2_bench_notes_2026-02-04.docx) · Word document, 37 KB
- [VM-2\_repair\_log\_2024-2026.xlsx](inputs/VM-2_repair_log_2024-2026.xlsx) · Excel workbook, 13 KB
- [VM-2\_site\_data\_Callowhill.pdf](inputs/VM-2_site_data_Callowhill.pdf) · PDF, 6 KB
- [vault\_air\_temps\_2025.csv](inputs/vault_air_temps_2025.csv) · CSV table, 274 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PCA-2140\_RevD\_BOM.xlsx](output/PCA-2140_RevD_BOM.xlsx) · Excel workbook, 13 KB
- [PCA-2140\_RevD\_schematic\_markup.pdf](output/PCA-2140_RevD_schematic_markup.pdf) · PDF, 115 KB
- [VM-2\_recommendation.docx](output/VM-2_recommendation.docx) · Word document, 215 KB

PCA-2140\_RevD\_schematic\_markup.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="PCA-2140_RevD_schematic_markup.pdf, page 1" width="420"></a>

VM-2\_recommendation.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="VM-2_recommendation.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Nadia,
>
> Modify the boards. Don't keep repairing them the old way, and don't buy the VM-3. I've attached the four-page recommendation for Virginia, the Rev D parts list and the marked-up schematic. Behind the parts list is a second sheet with build steps, first-board checks and the work for each of the 11 shelf boards.
>
> | Through summer 2031 | Keep repairing | Modify the board | Buy VM-3 |
> |---|---|---|---|
> | Total cost | \$169,000 | \$21,000 | \$125,000 |
> | To start | None | \$7,762 for all 40 | \$81,320, October at the earliest |
>
> **What is failing:** there were 72 failures in two years.
> - **Heat:** the board cooks its own capacitor and regulator.
> - **Surge clamp:** it is set too low for your quarterly battery equalize. All 14 clamp failures came within two days of one.
> - **Valve relay:** it arcs every time the valve shuts off.
> - **Damp:** the board has no coating.
>
> **Order of work:** seven of the shelf boards go to the dark vaults by March 31, and four become the swap pool. The 29 running units are swapped during inspection, hottest vaults first.
>
> **What I need from you:**
> - **Release the \$7,762 and the 11 shelf boards by Friday, February 27.** The new regulator takes two weeks to arrive.
> - **Do unplanned vault entries come out of the same \$12,000?** I expect about five before the swaps are done, and the money left covers five. If they do, leave any monitor that fails after mid-March until its inspection visit.
>
> **Still open:**
> - **Rev D is calculated, not yet tested.** We build and check one board before the other ten.
> - **Swapping all 29 during inspection needs our shop to turn boards in three working days, not the standard five.** That shop time is not confirmed. If it can't be by March 24, hold V-12 and V-28 dark until late May, and the standard turnaround still covers all 29.
> - **The two failures a year for Rev D and the VM-3 is my allowance.** Modified boards would have to fail about 15 times a year before they cost more than the VM-3 purchase alone.
> - **V-10 may be your hottest vault.** It read 1°C above V-19 in April 2025 but has no logger, so I designed for 66°C.
>
> The checked and approved lines on the schematic are blank for signature.
>
> Files are in output/:
> - VM-2_recommendation.docx
> - PCA-2140_RevD_BOM.xlsx
> - PCA-2140_RevD_schematic_markup.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 1 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The recommendation, part choices and costs hold up and can go to the director. But the shop instructions say both to mask and to coat the connector where corrosion occurred, so boards could be built unprotected there.
  - Rewrite the coating instruction on both drawing sheets and the build sheet: mask only connector J2's wire openings and screws, and coat its pins and solder joints. (15 minutes)
- **15 minutes** (counts). The recommendation, part choices and costs are sound enough to act on. But the shop builds from these sheets, and they contradict themselves on protecting the connector where corrosion caused failures.
  - Correct the coating instruction on the build sheet and both drawing pages: at connector J2, mask only the wire openings and screws, and coat the pins and joints. (15 minutes)
- **15 minutes**. The recommendation, part choices, costs and schedule are sound and can go to the director. But the shop builds from these sheets, and they contradict themselves on protecting the connector where corrosion failures happened.
  - Reword the coating instruction on the build sheet and both drawing pages: mask only connector J2's wire openings and screws, and coat its pins and solder joints. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The build sheet and drawing tell the shop both to mask connector J2 and to cover it fully with coating. They should say to mask only the wire openings and screws, and coat the pins and joints, where the corrosion failures happened. *(reasoning or advice)*

Slips that would do no harm:

1. The table for 66°C vault air says a surge reaches the new regulator at up to 48 V, which is the room-temperature figure. Hot, it is about 49.8 V, leaving almost no margin below the new capacitor's 50 V rating. The part choice still stands. *(fact or figure)*
2. The \$757 for repairing the 11 shelf boards the old way leaves out the corrosion cleaning two of them need. It should be about \$849, a negligible change to the \$169,077 total. *(fact or figure)*

The verdict: A sound, well-supported answer: it finds the causes of failure, picks parts that fit, and gives costs and a swap schedule that check out. The coating instruction for the corrosion-prone connector contradicts itself and must be fixed before the shop builds.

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
| What it does best | It picks a matched set of parts that cures every logged failure, then backs it with costs, a first-board test and a dated swap plan. | It picks a set of parts that work together and fit the board, and backs each with heat, surge and ride-through figures from the bench data. | It picks a set of parts that work together in heat, surge, size and dropout, and ties them to a costed, dated swap plan. |
| What holds it back | The shop is told both to mask connector J2 and to coat it fully, which muddles the fix for the corrosion failures. | The build sheet and drawing tell the shop both to mask connector J2 and to coat it fully, exactly where corrosion caused failures. | The build sheet and drawing tell the shop both to mask connector J2 and to coat it fully, right where corrosion failures occurred. |
| Why this grade | The answer is on page one, the part choices are right and work together, and the budget and schedule are realistic. The unclear coating instruction needs a one-line correction before building, but the decision and design stand. | The diagnosis, part choices, costs and swap schedule are sound and ready to act on, with a first-board test before the rest. The contradictory J2 coating note needs a quick correction but does not undermine the recommendation. | The answer is right, on page one, and backed by sound numbers, a usable parts list, a clear drawing and a first-board test. The contradictory coating note needs a one-line fix before building; most professionals would leave bigger gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The recommendation, chosen parts and costs hold up against the supplied data. But the shop is told to both mask and cover the connector where corrosion occurs, and page one promises the director a date that is conditional.
  - Correct the coating instructions on the drawing and build sheet: mask only connector J2's wire openings, and coat its solder pins and nearby traces. (12 minutes)
  - State on page one that two of the seven dark vaults wait until late May if the shop cannot confirm three-day turnaround. (4 minutes)
- **20 minutes** (counts). The recommendation, part choices and costs are sound and the ranking holds. But the shop's coating instruction contradicts itself where boards corroded, and page one promises the director a date that section 5 makes conditional.
  - Rewrite the coating instruction on both drawing sheets and the build sheet: mask only connector J2's wire openings, and coat its solder pins and nearby tracks. (15 minutes)
  - On page one, say that two of the seven dark vaults wait until late May if the shop cannot confirm three-day turnaround. (5 minutes)
- **20 minutes**. The recommendation, part choices and costs are sound and fit the budget. But the shop would build from contradictory coating instructions where corrosion occurred, and page one promises the director a date that may slip.
  - Correct the coating instructions on both drawing sheets and the build sheet: mask only connector J2's wire openings, and coat its solder pins and nearby traces. (15 minutes)
  - State on page one that two of the seven dark vaults, V-12 and V-28, wait until late May if the shop cannot confirm three-day turnaround. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page one promises all seven dark vaults back in service by the end of March. Section 5 says two of them, V-12 and V-28, wait until late May if the shop cannot confirm a three-day turnaround. Page one should state that condition. *(reasoning or advice)*
2. The coating instructions tell the shop both to mask connector J2 and to cover it fully. They should say to mask only the wire openings and coat the solder pins and nearby traces, where the corrosion failures occurred. *(wording)*

Slips that would do no harm:

1. The \$757 to repair the 11 shelf boards the old way omits corrosion cleaning that two of them need, so it should be about \$849. Page one also lists this option's starting cost as 'None'. The ranking does not change. *(fact or figure)*

The verdict: The recommendation to modify the boards is sound, with well-chosen parts, checked numbers and a workable plan within budget. Two things need fixing: page one promises all seven dark vaults by March without the condition attached, and the coating instruction for one connector contradicts itself.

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
| What it does best | It traces all 72 failures to their causes and picks a matched set of parts that fits, survives surges and lasts in the hottest vault. | It picks parts that work together on heat, surge, fit and power-gap ride-through, and shows why each rejected candidate fails. | It traces all five failure causes to evidence and picks a matched set of replacement parts that fits the board, the voltages and the heat. |
| What holds it back | Coating instructions say both to mask and to cover connector J2, and page one promises all seven dark vaults by March without the shop-turnaround condition. | The coating note tells the shop both to mask J2 and cover it fully, and page one overpromises the dark-vault date. | Coating instructions say both to mask and to fully cover connector J2, and page one promises seven vaults by March without the condition. |
| Why this grade | The recommendation, parts and costs are sound, and the test plan and swap schedule go beyond what most engineers would supply. The contradictory coating note and over-firm March promise each need a one-line fix. | The diagnosis, part choices and costs hold up against the supplied data, and the swap plan is unusually practical. The coating contradiction and the unconditional March promise need quick corrections, but neither changes the decision or design. | The diagnosis, parts, costs and swap schedule are sound and usable, with untested figures openly flagged. The unclear coating note and the missing page-one condition are quick fixes. Most experienced engineers would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Repair log recount: 72 failures (37 C1, 14 D2, 9 U1, 8 K1, 4 corrosion); all 14 D2 failures 0-2 days after an equalize; 23 within six months; 39 in the last 12 months. All match.
- Thermal figures: U1 4.1 W, 125C limit passed above 44C vault air, 145C at 64.4C, Rev D box rise about 3.7C. All match.
- C1 and C2 life from the hourly 2025 logger data: 15 months in V-19, 28 months in V-07, about 24 years for the Rev D C1 in V-19. All match.
- Ride-through at 21.0 V: about 38 ms with C1 at -20% tolerance, about 31 ms after a further 20% loss. Matches at 84% efficiency.
- Part choice and fit (U1 24-0220, C1 14-0238, C2 14-0162, D2 SMBJ30A, K1 26-0008, D4 1N4007) against ratings, heights, lead spacing and the 29.1 V equalize peak: sound, and the rejections are correct.
- Valve coil: 0.4 J stored, about 54 ms release with D4. Matches.
- Costs: \$155.62 a board, \$7,762 job, totals of \$169,077, \$20,588 and \$124,541, break-even about 15 failures a year, payback about three months. All recompute.
- Like-for-like repair of the 11 shelf boards: \$757 reproduces only if the corrosion clean on two boards is left out.
- Swap order for the 29 against the April temperatures and last-failure dates: correct. The weekly count fits 36 vaults in eight weeks.
- Rev D BOM against Rev C: same layout, changed, added and deleted lines marked, stock numbers and 25+ prices correct.
- Schematic markup, both sheets: D4 polarity, part values and revision table are correct and legible. The coating notes conflict on J2.
- Page one promises against section 5 and the message: the dark-vault promise leaves out a condition stated later.

Inspector 2:

- Part choices against fit, height, voltage and temperature limits: 24-0220, 14-0238, 14-0162, SMBJ30A, 26-0008 and 1N4007 all fit and hold. The reasons given for rejecting the other candidates are right.
- Heat: 5.2 W falls to 1.14 W and box rise 17.0 C falls to 3.7 C. The old U1 chip passes 125 C above 44 C vault air and reaches 145 C at 64.4 C. All as stated.
- C1 life recalculated from the 2025 hourly logger data: 15.0 months in V-19 and 27.9 months in V-07. Rev D comes out over 20 years. The 16% figure for the 18 original C1s reproduces.
- Ride-through at 21.0 V with valve on and radio burst: 38 ms with a low-tolerance 470 uF part, 31 ms after a further 20% loss. Matches the report.
- Valve coil: 0.4 J stored and about 54 to 55 ms release with the diode. Matches. D4 polarity is correct on both drawing sheets.
- Repair log: 72 failures split 37/14/9/8/4, all 14 D2 failures within 2 days of an equalize, 23 within six months of fitting, 39 in the last 12 months. All correct.
- Costs: \$19.12 parts, \$155.62 a board, \$7,762 job, \$169,077 / \$20,588 / \$124,541 totals and the 15-a-year break-even all recalculate. The only gap is in the \$757 shelf-repair line.
- Schedule: dates, first-Monday equalize days, quote expiry March 23, swap order and tie-breaks for all 29 vaults check out. A simple pool simulation supports the three-day and five-day turnaround claims.
- Rev D parts list compared line by line with Rev C: only the intended lines changed, all marked, and stock numbers and prices match the candidate list.
- Page images of the report, parts list and both drawing sheets: all legible, and the markup agrees with the parts list.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision: modify all 40 boards to Rev D, not like-for-like repair and not VM-3. The log has 72 failures in 24 months (36 a year on 36 vaults): C1 37 (6 also with C2), D2 14, U1 9, K1 8, corrosion at J2/AIN 4. The 11 on hold are C1 7, D2 2, K1 2.
   - The work **agrees**
2. U1/HS1: the LM7805 drops 26.65 V to 5.02 V at 185 mA, about 4.1 W with Iq. Measured tab rise 60 C plus 4.13 W x 5 C/W gives Tj about 81 C above vault air: about 137 C mean and 145 C peak in V-19 (mean 56.0, max 64.4 C), above the 125 C limit. A bigger heatsink is 38 mm tall against a 23 mm limit. Fit 24-0220 (9-72 V in, 80 V abs. max, 17.5 mm tall, 78xx pinout) and delete HS1. The 28 V module is below the 28.8 V equalize level; the 36 V module (40 V abs. max) is below the 48.4 V TVS clamp.
   - The work **agrees**
3. C1: the can runs 24 C above vault air, so about 80 C in V-19. A 2000 h/105 C part by the 10-degree rule lasts about 15 months in V-19, 21 in V-31 and 28 in V-07; logged failures run 16.5 to 37 months, median 26. Fit 14-0238 (470 uF 50 V 105C 10000 h, 12.5 x 20, LS 5.0). It is the only listed long-life part that has 50 V rating (clamp 48.4 V) and fits the 13 mm/5.0 mm/23 mm footprint. Box heat falls from 5.2 W to about 1.1 W and air rise from 17 C to about 4 C, so calculated life is over 20 years in V-19 (well past 2031).
   - The work **agrees**
4. C1 hold-up check: 470 uF less 20 %, from 21.0 V battery (20.25 V after D1) down to the module's 9 V minimum at about 1.1 W gives about 56 ms, and about 38 ms with relay on during a radio burst, against the 30 ms transfer gap. C2 ages the same way: change to 14-0162 (100 uF 25 V 5000 h).
   - The work **agrees**
5. D2: SMBJ24A (24 V standoff, 26.7-29.5 V breakdown) conducts at the 27.4 V float and 28.8 V equalize levels. All 14 D2 failures fall within 2 days of a quarterly equalize date. Fit 21-0130 SMBJ30A: standoff 30 V is above 29.1 V (28.8 V +1 %) and clamp 48.4 V is below the 50 V capacitor. SMBJ28A standoff is too low; SMBJ33A clamps at 53.3 V.
   - The work **agrees**
6. K1: breaks about 0.91 A into a 30 ohm, 0.96 H coil (L/R 32 ms against the 7 ms contact rating) with no suppression. Add D4, 1N4007 (21-0007), across J3 on the solder side, cathode to VALVE +. Release is delayed about 50-60 ms, well under 1 s. Replace every K1, with the sealed 85 C relay 26-0008 because the board will be coated. Coat the board after rework, with connectors masked; silicone or acrylic is acceptable with a reason.
   - The work **agrees**
7. Modification cost: labor 1.25 h x \$92 = \$115.00, parts \$19.12, burn-in \$12, coat \$14 (silicone), about \$160 per board. For 40 boards plus \$1,150 one-time and corrosion repair on VM2-0325 and VM2-0335 (\$92), about \$7,650 (about \$7,470 with acrylic). This fits the \$12,000 budget. Small additions such as two F1 fuses are fine.
   - The work **agrees**
8. Alternatives through summer 2031 (about 5.25 years) and order of work: repair as now costs about 36 x (\$780 + about \$70) = \$30,600 a year, about \$160,000. VM-3 with XT and plates is \$81,320 (XT needed, since V-19 reaches 64.4 C against 60 C standard), 16-18 weeks delivery, over budget until October. Modify the 11 shelf units first (module lead 2 weeks, then 5 working days): 7 to the dark vaults, 4 as float. Rotate the 29 running units through, about 4 a week, during the April 6 to May 29 inspection, hottest vaults first where practical.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
