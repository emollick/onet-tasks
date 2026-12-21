# Write the proposal's environmental section for a MEMS sensor

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 19656

> **O\*NET task:** Consider environmental issues when proposing product designs involving microelectromechanical systems (MEMS) technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assess three MEMS ultrasonic hand-sensor concepts against a client's environmental standard, recommend one configuration, and supply the proposal section and calculation workbook. |
|:---|:---|
| Employer (invented) | Tregaron University, Center for Microsystems, Washington, DC |
| To hand over | Proposal section in Word and an Excel calculation workbook |
| Time a person needs from scratch | **25 hours** (three estimates: 22, 25, 25) |
| Left for a person after the AI | **55 minutes**, so 96.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 55 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Yazzie, Director of Product Sustainability, Larkmoor Washroom Products  
> **To:** Deepa Armstrong, Center for Microsystems, Tregaron University  
> **Cc:** Gabriel Luna  
> **Date:** Tuesday, August 11, 2026  
> **Subject:** Environmental section for the TS-4 proposal
>
> Hi Deepa,
>
> Thank you for such a good visit in June. Our faucet team is still talking about the demo with the dark sleeves.
>
> Gabriel sent me Rev B of your TS-4 proposal last week, and it reads very well. The one piece we still need is section 5, Environmental considerations. He tells me you are the right person to write it. Our design review committee meets on Thursday, August 20, and it will choose the transducer concept from that section, so I would love to have it by Monday the 17th.
>
> Could you please send me:
>
> 1. Section 5 as a Word document, ready to drop into Rev C. Please follow the contents list in section 6 of our standard, LW-ES-014 Rev D, and keep the numbering and table style of the rest of the proposal. Six to eight pages is about what the committee is used to.
> 2. The calculation workbook behind it, in Excel with live formulas.
>
> Please cover all three concepts and finish with one recommended configuration, including any of the section 4 alternates it needs. Seven of the nine committee members are engineers, but none of them work in MEMS, so a short explanation of where the wafer process figures come from would be a kindness.
>
> So that everything is in one place, I have attached:
>
> - our standard, LW-ES-014 Rev D
> - your proposal, Rev B
> - Leticia's material declaration workbook
> - the process flow data from Logan Hicks at Catoctin
>
> If one of the concepts doesn't suit us, please just say so plainly. We would much rather know now than after the housing tool is ordered.
>
> With thanks and warm wishes to the whole team,
>
> Monique
>
> Monique Yazzie  
> Director of Product Sustainability  
> Larkmoor Washroom Products, Hagerstown, MD

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CMF-PD-2217\_TS-4\_process\_flow\_data.xlsx](inputs/CMF-PD-2217_TS-4_process_flow_data.xlsx) · Excel workbook, 19 KB
- [LW-ES-014\_RevD\_Environmental\_Design\_Requirements.pdf](inputs/LW-ES-014_RevD_Environmental_Design_Requirements.pdf) · PDF, 42 KB
- [TU-CMS-P26-118-MD\_material\_declarations.xlsx](inputs/TU-CMS-P26-118-MD_material_declarations.xlsx) · Excel workbook, 16 KB
- [TU-CMS-P26-118\_RevB\_design\_proposal.docx](inputs/TU-CMS-P26-118_RevB_design_proposal.docx) · Word document, 152 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TU-CMS-P26-118\_RevC\_Section5\_calculations.xlsx](output/TU-CMS-P26-118_RevC_Section5_calculations.xlsx) · Excel workbook, 74 KB
- [TU-CMS-P26-118\_RevC\_Section5\_Environmental.docx](output/TU-CMS-P26-118_RevC_Section5_Environmental.docx) · Word document, 244 KB

TU-CMS-P26-118\_RevC\_Section5\_Environmental.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TU-CMS-P26-118_RevC_Section5_Environmental.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TU-CMS-P26-118_RevC_Section5_Environmental.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Monique,
>
> Section 5 is ready for Rev C (seven pages), with the calculation workbook behind it.
>
> **We recommend concept B, the AlScN PMUT.** It needs six of the section 4 alternates:
> - the woven PET vent (V2)
> - the 280 µm wafer (D1)
> - the DMSO-based remover (S1)
> - the LCP connector (J2)
> - the gasketed housing (H2), with a material mark added to both halves
> - the adaptive measurement schedule (F2)
>
> | Recommended configuration | Result | Requirement |
> |---|---|---|
> | Unit cost | \$2.60 | \$2.75 or less |
> | Signal margin | 4.1 dB | 3.0 dB or more |
> | Process gas per unit | 56.2 g CO2e | 60 g or less |
> | Average power | 53.6 µW | 150 µW or less |
> | Ten-year carbon figure per unit | 331.5 g CO2e | no limit (565.4 g as first drawn) |
>
> **Concepts A and C do not suit you**, and nothing in section 4 changes that.
> - **Concept A:** its active film is 64 % lead by weight, and your standard accepts no exemption in a custom part. It also needs two solvents your standard bars from new processes. With its usable changes its ten-year figure would be lower than B's (264.6 g), but clause 3.3 only compares configurations that meet every requirement.
> - **Concept C:** its bias supply alone draws 190 µW, over the limit for the whole module.
>
> **Please settle these before the housing tool is ordered:**
> 1. The gasketed housing and the new vent have each been shown to reach IPX5, but never together. The plan puts ingress tests after the tool order, so this one should move forward.
> 2. The material marks need to go on the housing drawing, where they are still free.
>
> **The process gas result is the one to watch.** It relies on Catoctin's gas abatement running 97 % of the time, and below about 96.2 % concept B would go over your limit. We propose asking Catoctin for an interlock on the etcher, which would bring the figure to about 41 g. Section 5.9 lists this and the other open points.
>
> **For Gabriel, when Rev C is assembled:**
> - The new tables are numbered 5 to 14, so the stages table in section 6 becomes Table 15.
> - The workbook should be added to the references in section 7.
>
> Section 5.4 explains where the wafer process figures come from, for readers outside MEMS. The workbook also has a "Trial" column where the committee can try other combinations.
>
> With warm wishes to you and the team
>
> Files are in /work/output:
> - TU-CMS-P26-118_RevC_Section5_Environmental.docx
> - TU-CMS-P26-118_RevC_Section5_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 2 | 2 |
| Without it | 17 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures agree with the source files, all three concepts are judged correctly, and the recommendation is clear with its risks stated. The table numbering clash and workbook gaps are minor and change no result or decision.
- **Nothing** (the middle answer). The figures I checked match the source files, all three concepts are judged against every rule, and the recommendation is sound with its risks stated. The table-number clash and workbook shortcuts change no result or decision.
- **Nothing**. The figures trace back to the source data, every required topic is covered, and the recommendation is clear and sound. The duplicate table number and workbook shortcuts are small slips that change no result or decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **16 minutes**
  - On the "Foundry data" sheet, link the repeated yields and die counts for each wafer option to that concept's main row, then test with 70 % yield and restore it. (12 minutes)
  - Tell the reader, in a short note with the section, to renumber section 6's "Table 5. Stages" as Table 15, after checking nothing else in the proposal refers to it. (4 minutes)
- **17 minutes** (counts)
  - On the Foundry data sheet, link the alternate wafer rows' yields and unchanged die counts to each concept's main row, then test with 70 % and restore 82 %. (12 minutes)
  - Renumber the "Stages" table in section 6 of the proposal as Table 15, check nothing else refers to its old number, and tell the recipient in a short insertion note. (5 minutes)
- **17 minutes**
  - On the "Foundry data" sheet, link the repeated die counts and yields for A and B wafer options to each concept's main row, relabel them, then test with 70 %. (12 minutes)
  - Tell the reader, in a short note with the section, to renumber the "Stages" table in section 6 from Table 5 to Table 15, after checking nothing else cites it. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says changing an input updates all results, but yields and die counts are typed separately for each wafer option. Lowering concept B's main yield to 70 % leaves the recommended design at 56.2 g and "Meets", when it should be about 65.8 g and fail. *(does not work)*
2. The new section numbers its tables from Table 5, but the existing proposal already has a Table 5 in section 6. Dropped in as supplied, Rev C would have two. The later one should become Table 15, and nothing tells the reader so. *(layout or craft)*

Slips that would do no harm:

1. The workbook says its "Section 5 figures" sheet lists every calculated figure quoted in the proposal. It leaves out many, including all the annual chemical quantities, the battery masses and the 140 t saving. Those figures have to be traced through other sheets. *(missing)*

The verdict: The section reaches the right recommendation, with correct figures, plain rejections of concepts A and C, and honest open points. Its flaws are a duplicate table number once inserted, and a workbook that does not carry a yield change through to the recommended design.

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
| What it does best | It reaches the right recommendation, rejects two concepts plainly, and shows exactly how thin the process gas margin is and what could break it. | It reaches the right compliant design, rejects A and C plainly, and shows how thin the gas margin is and what could break it. | It reaches the one compliant, lowest-carbon configuration, rejects A and C plainly, and shows how thin the gas margin is. |
| What holds it back | The workbook claims every input updates all results, but separately typed yields can leave the recommended design wrongly showing as compliant. | The workbook claims one input updates everything, but yields are typed separately per wafer option, so a yield check can wrongly still show "Meets". | The workbook repeats yields for each wafer option, so changing one yield leaves the recommended design wrongly showing as compliant. |
| Why this grade | The committee can decide from it: the figures I checked hold, every required topic is covered, and risks are tied to the tool order. The duplicate table number and the workbook's yield inputs are quick fixes. | The committee can choose from this section: figures follow the customer's rules, every required topic is covered, and the risks are candid. The duplicate table number and the workbook's repeated yield inputs are quick fixes that change no reported result. | The figures I checked follow the source data and the recommendation is sound. The section follows the required contents, within the page range. The duplicate table number and repeated yield inputs are quick fixes that leave the decision unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation is sound, its figures follow the customer's rules and match the source data, and the main risks are listed with owners. The lead exemptions are already flagged; the spreadsheet quirks change no result the committee needs.
- **Nothing** (the middle answer). The figures match the source data, the recommendation follows the customer's own rules, and the real risks are flagged with owners and dates. The workbook's small gaps change no result and would not alter the committee's choice.
- **Nothing**. The figures follow the customer's rules and the recommendation is sound. The expiring lead exemptions are already an open point with an owner and fallback. The workbook slips change no reported result or the committee's choice.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Check the published end dates, state them in the section and covering message, and replace the "if" with an assigned, dated action: confirm renewal or switch to lead-free resistors and diodes. (40 minutes)
  - Link the thinner-wafer and wet-etch die counts and yields to each concept's main entry wherever they are meant to match, then test that 70 % yield gives 65.8 g and a fail. (15 minutes)
- **55 minutes** (counts)
  - Confirm the published 2027 end dates, then state them wherever the exemptions appear and replace the "if" with a firm action, owner and deadline: confirmed renewal or lead-free parts. (40 minutes)
  - Link the thinner-wafer and wet-etch rows' repeated die counts and yields to the original foundry entries, recolor them as links, then test that 70 % yield gives 65.8 g and a fail. (15 minutes)
- **60 minutes**
  - Check the published EU end dates, state them wherever the section relies on these exemptions, and replace the "if" with a firm action, owner and deadline: lead-free parts or confirmed renewal. (45 minutes)
  - Link the typed-in die counts and yields for the thinner-wafer and wet-etch versions to the original wafer's inputs, then recalculate and test that 70 % yield gives 65.8 g, a fail. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The recommended module relies on two EU exemptions for lead, in its resistors and diodes. The section says only "if" they lapse. Published law already ends them during 2027, before 2028 supply, so renewal or lead-free parts should be a stated action. *(missing)*
2. The workbook says changing an input updates every result. Die counts and yields for the recommended thinner wafer are typed in separately, so lowering concept B's yield to 70 % still shows 56.2 g and a pass, when it should show about 65.8 g, a fail. *(does not work)*

Slips that would do no harm:

1. The workbook invites the committee to "pick any combination" in the Trial column. Switching only the concept to C, or pairing A with the wet etch, gives #N/A errors. Nothing tells users to set two other cells to "none" for C. *(does not work)*
2. The workbook says one sheet lists every calculated figure quoted in the proposal. It leaves out many, including three ten-year carbon totals, all the chemical quantities, the battery masses and the 140-tonne saving. They are calculated on other sheets. *(missing)*

The verdict: The recommendation is sound, its figures are correct, and it says plainly why two concepts fail. It does not say that the lead exemptions it relies on end in 2027, and the workbook's recommended result ignores changes to concept B's main yield entry.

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
| What it does best | It reaches the right, fully checked recommendation and shows how narrow the process gas pass is, with a practical fix. | It reaches the correct single configuration, rejects A and C plainly, and shows how thin the process gas margin is. | It recommends one compliant build, rejects A and C plainly, and warns which untested points must be settled before the housing tool is ordered. |
| What holds it back | Lead exemptions ending before 2028 are treated as a possibility, and the workbook's yield inputs do not update the recommended configuration. | The workbook's retyped yields for the thinner wafer can show a false pass, and the lead exemption expiry is left as an "if". | The workbook does not carry a changed concept B yield into the recommended build, and the lead exemptions' 2027 end is left as an "if". |
| Why this grade | The committee can choose from this safely. It follows the required contents, rejects two concepts plainly, and raises test and tooling risks many would miss. The workbook flaw and soft exemption wording need fixing but leave the choice unchanged. | The committee can choose from it: figures match the source files, every clause is covered, and hidden risks are flagged with owners and dates. The workbook flaws and soft exemption warning need fixing but don't change the recommendation. | The committee can decide from it: the confirmed errors do not change the figures or the choice, every required topic is covered, and the risks are unusually well spotted. The workbook and lead exemption flaws need a quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated process gas per wafer and per unit for A, B and C, and for D1 and D2, from the foundry flows and factors in separate code: all of Table 8 and Figure 3 match (67.7, 71.8, 56.2, 29.6, 9.8 g).
- Recalculated average power, AA cells, battery carbon, fab electricity and the ten-year totals: Tables 10 and 11 match (331.5 g recommended, 565.4 g for B as drawn).
- Checked signal margin, unit cost, response time and ingress sums for the recommended build: 4.1 dB, \$2.60, 540 ms and IPX5 are correct.
- Checked the uptime and yield break-evens (96.2 %, 73.7 %) and the interlock figure (41.3 g): correct.
- Compared material findings, Candidate List percentages, lead in PZT, halogens and PFAS with the declarations: correct.
- Compared Table 9 chemical quantities and waste routes with the foundry sheet: correct.
- Checked contents order, table and figure numbering, styles and all seven pages against LW-ES-014 section 6 and Rev B: in order and readable.
- Looked up the two RoHS exemptions relied on in the published EU directives: both have expiry dates before the 2028 supply start.
- Recalculated the workbook with changed inputs: abatement uptime carries through, but B's yield does not reach the recommended configuration.
- Tried the Trial column: setting concept C or A with D2 gives #N/A in the gas and ten-year carbon rows.
- Compared the 'Section 5 figures' sheet with the document: many quoted figures are not listed.

Inspector 2:

- Rebuilt clause 5.1 process gas for all three flows from CMF-PD-2217 in Python: A 67.7, B 71.8, C 9.8, A+D1 53.6, B+D1 56.2, B+D2 29.6 g per unit. All match Table 8, including per-tool and annual totals.
- Recalculated average power, AA cells, fab electricity and ten-year carbon for every configuration in Tables 10 and 11. All match (recommended 331.5 g, B as drawn 565.4 g).
- Rechecked margin (4.1 dB), cost (\$2.60; D2 \$3.26), response (540 ms) and ingress rating against proposal Tables 2 to 4. Correct.
- Rechecked Table 9 chemical quantities, waste routes and Table B flags against the foundry sheet. Correct.
- Checked lead in PZT (63.6 %), the Candidate List article percentages (1.2, 2.4, 0.17 %), and halogen and PFAS findings against the declarations. Correct.
- Checked the abatement and yield thresholds (96.2 %, 41.3 g, 73.7 %) and the 140 t saving. Correct.
- Traced the workbook formulas, named ranges and Materials rows. They are live, and the inputs are copied correctly.
- Changed inputs and the Trial selections and recalculated in LibreOffice. Most cases work; some Trial selections return #N/A.
- Viewed all seven Word pages. Nothing is unreadable or overlapping, table numbers 5 to 14 are right, and clause 6 items (a) to (i) are all present in order.
- Checked RoHS exemptions 7(a) and 7(c)-I against the current EU delegated directives on EUR-Lex. Both have published expiry dates before 2028.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: concept B (AlScN PMUT) with V2 PET mesh vent, D1 280 um wafer, S1 DMSO remover, J2 LCP connector, H2 gasketed housing with ISO 11469 marks added, and F2 two-rate measurement. All of 4.1 to 4.9 are then met. F2 is not needed to pass 4.8 but is preferred under 3.3 (lowest ten-year carbon).
   - The work **agrees**
2. Concept A cannot be brought into line: the PZT film is about 63.6 % Pb by weight (636,000 ppm against 1,000 ppm, judged on the film as a homogeneous material) in a custom part, where 4.2(a) accepts no exemption. It also uses 2-methoxyethanol, and NMP for TiW/Au lift-off, for which S1 is not qualified. Film mass is 0.097 mg PZT, 0.062 mg Pb per die; PZT is about 0.17 % of the 57.7 mg packaged transducer, so also a Candidate List declaration.
   - The work **agrees**
3. Concept C fails 4.8: 284 uW at 5 measurements/s and 235 uW with F2, against 150 uW, because the 190 uW bias stays on. Life use is 9.57 AA cells (7.92 with F2).
   - The work **agrees**
4. Process gas, baseline, per wafer and per shipped unit: A 152.7 kg CO2e and 67.7 g (2,255.6 units/wafer); B 146.0 kg and 71.8 g (2,033.3 units); C 24.8 kg and 9.8 g (2,527.9 units). Limit is 60 g, so A and B fail as drawn. For B the DRIE tool gives 115.6 kg and unabated RIE-OX1 23.3 kg. B with D1 is 56.2 g (114.2 kg per wafer); B with D2 is 29.6 g (1,025.7 units/wafer). Annual at 600,000 units: B baseline 43.1 t, B with D1 33.7 t, about 295 wafer starts.
   - The work **agrees**
5. Average power and AA cells over ten years: at 5/s A 69 uW and 2.32 cells, B 114 uW and 3.84 cells. F2 mean rate is 2.125/s (2/s plus 8/s for 1,800 s/day), giving A 34.5 uW and 1.16 cells, B 53.6 uW and 1.81 cells.
   - The work **agrees**
6. Ten-year carbon per unit (gas + fab electricity + batteries), as drawn: A 404 g, B 565 g, C 1,091 g. B with D1 and F2: 56 + 82 + 193 = 332 g. B with D2 and F2: 30 + 167 + 193 = 390 g, so D1 is preferred; D2 also breaks the \$2.75 cost limit. Batteries are the largest item, and A would have the lowest figure if its lead were acceptable.
   - The work **agrees**
7. Failures common to all concepts as drawn: ePTFE vent (PFAS, 4.4), PBT connector at 5.9 % Br = 59,000 ppm (4.5), potted board and unmarked housing parts over 5 g (4.9). V3 vent is IPX4 and misses R4. B also uses NMP (4.7).
   - The work **agrees**
8. Recommended configuration against functional needs: signal margin 6.1 - 1.4 - 0.6 = 4.1 dB (needs 3.0); response 540 ms (needs 600); IPX5; unit cost 2.38 + 0.03 + 0.05 + 0.01 + 0.04 + 0.09 = \$2.60 (limit \$2.75). Exemptions relied on, catalog parts only: 7(c)-I chip resistors (PbO about 1.2 % of article) and 7(a) Schottky diodes (Pb about 2.4 % of article); both are Candidate List declarations.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
