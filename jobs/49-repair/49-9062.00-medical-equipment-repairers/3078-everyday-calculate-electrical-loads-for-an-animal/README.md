# Calculate electrical loads for an animal hospital wing

[All jobs](../../../README.md) › [Repair](../../README.md) › [Medical Equipment Repairers](../README.md) › everyday assignment for O\*NET task 3078

> **O\*NET task:** Make computations relating to load requirements of wiring or equipment, using algebraic expressions and standard formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the electrical load of 42 pieces of veterinary equipment, check each circuit and the panel, and list the new circuits the electrician must install. |
|:---|:---|
| Employer (invented) | Curtis Bay Veterinary Equipment Service, Baltimore, MD |
| To hand over | Excel load calculation workbook and one-page PDF circuit list |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Burke <janet@curtisbayvetequip.com>  
> **To:** Sanjay Brown <sanjay@curtisbayvetequip.com>  
> **Cc:** Ethan Nunez <ethan@curtisbayvetequip.com>  
> **Date:** Tue, Jan 13, 2026, 7:52 AM  
> **Subject:** FW: Rear wing power, job 26-004
>
> Sanjay,
>
> Yours. Need two things by noon Thursday:
>
> 1. Load calc workbook (.xlsx) for the rear wing. Amps for every item. Every LP-2 circuit as Bernice has it laid out, then as we'd wire it. Phase totals, voltage drop, and the X-ray feed from the MDP. Live formulas, so I can change a number if she swaps something.
> 2. Circuit list for Gerald (.pdf, one page). New circuits and any changes to existing ones: space, breaker, wire, ground, run, outlet or hardwire, what it feeds. He works straight from this.
>
> Use our LC-2 rules. Ethan's survey, plates and plan are attached.
>
> Janet
>
> ---------- Forwarded message ----------  
> **From:** Bernice Castro, Wilkens Ridge Animal Hospital  
> **Date:** Mon, Jan 12, 2026, 4:18 PM  
> **Subject:** Rear wing power
>
> Hi Janet,
>
> Ethan has my layout and the hours we run things. Equipment has to stay where the plan shows it, because the cabinets are already in.
>
> Can the panel back there carry it all? Gerald Rivera is our electrician. He charges for each new circuit, so please add only the ones we really need. He orders wire Friday and is here Saturday, January 24 to pull it. We move in the week after.
>
> The outlets that are there now should all stay working.
>
> Thanks,  
> Bernice
>
> **Attachments:**  
> equipment_list_job_26-004.xlsx  
> equipment_plates_job_26-004.pdf  
> floor_plan_rear_wing.pdf  
> LP-2_panel_survey_2026-01-08.pdf  
> VX-20_generator_site_data.pdf  
> LC-2_load_calc_rules.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LC-2\_load\_calc\_rules.pdf](inputs/LC-2_load_calc_rules.pdf) · PDF, 47 KB
- [LP-2\_panel\_survey\_2026-01-08.pdf](inputs/LP-2_panel_survey_2026-01-08.pdf) · PDF, 47 KB
- [VX-20\_generator\_site\_data.pdf](inputs/VX-20_generator_site_data.pdf) · PDF, 44 KB
- [equipment\_list\_job\_26-004.xlsx](inputs/equipment_list_job_26-004.xlsx) · Excel workbook, 10 KB
- [equipment\_plates\_job\_26-004.pdf](inputs/equipment_plates_job_26-004.pdf) · PDF, 46 KB
- [floor\_plan\_rear\_wing.pdf](inputs/floor_plan_rear_wing.pdf) · PDF, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Circuit\_list\_G\_Rivera\_job\_26-004.pdf](output/Circuit_list_G_Rivera_job_26-004.pdf) · PDF, 5 KB
- [LP-2\_load\_calc\_job\_26-004.xlsx](output/LP-2_load_calc_job_26-004.xlsx) · Excel workbook, 56 KB

Circuit\_list\_G\_Rivera\_job\_26-004.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Circuit_list_G_Rivera_job_26-004.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Janet,
>
> The load calc workbook and Gerald's one-page circuit list are attached. LP-2 can carry the rear wing, but not on the circuits as Bernice has them laid out. It takes six new circuits from LP-2, one from the MDP for the X-ray, and one re-pull.
>
> | Design amps | Phase A | Phase B | Phase C |
> |---|---|---|---|
> | As laid out (floor autoclave, compressor and vacuum pump have no feed yet) | 81.3 | 52.0 | 69.2 |
> | As we'd wire it, everything fed | 92.8 | 92.0 | 90.0 |
>
> That leaves 7.2 A on the heaviest phase of the 100 A main, so there is little room for later additions.
>
> **What fails as laid out**
> - **Circuit 5 (Prep/Dental):** 24.1 A on a 20 A breaker. The dental cart gets its own circuit. Dropping the wet table instead doesn't fix it; the circuit is still at 20.1 A.
> - **Circuit 7 (Treatment):** 25.0 A on 20 A. The ICU cage plate also calls for a separate circuit, so it gets one.
> - **Circuit 11 (Pack):** 24.0 A on 20 A. The tabletop autoclave plate also calls for a separate circuit, so it gets one.
> - **Circuit 8 (Treatment):** voltage drop only, 3.57%. Re-pulling it in #10 brings it to 2.24%, with no new circuit.
>
> The floor autoclave, compressor, vacuum pump and X-ray have no feed today, so those four circuits can't be avoided. The vacuum pump uses the spare breaker in space 16.
>
> **X-ray feed:** 60 A breaker, #4 wire, #8 ground. The usual #6 comes to 0.121 ohm against the maker's 0.10 limit; #4 comes to 0.087.
>
> **To tell Bernice**
> - The floor autoclave will work on 208 V, but at about 75% of its rated heat. Expect heat-up to take at least a third longer.
> - The ICU cage, tabletop autoclave and dental cart plug into new outlets beside R9, R16 and R6. All existing outlets stay live.
> - Nothing more should go on R9 or R10, because circuit 7 is close to the drop limit.
>
> **Before Gerald orders Friday**
> 1. How far is it from the X-ray wall disconnect to the generator? The survey stops at the disconnect. #4 is good for another 21 ft; beyond that he needs a larger size.
> 2. What make and series are LP-2 and the MDP? The survey doesn't say, and he needs it to buy breakers.
>
> Please send Gerald the floor plan with his list, since it uses the outlet and equipment numbers.
>
> In the workbook, change only the blue cells. The "why" and "fix" wording and Gerald's PDF won't update if you do.
>
> Sanjay
>
> Files are in output/:
> - LP-2_load_calc_job_26-004.xlsx
> - Circuit_list_G_Rivera_job_26-004.pdf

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

- **Nothing**. The loads, circuits, wire sizes and X-ray feed follow the shop rules and match the survey. The electrician can order and wire from his page. The one known flaw affects only a small motor this job doesn't have.
- **Nothing** (counts). Loads, breakers, wire sizes, voltage drops and X-ray feed match the shop rules and survey, and the electrician's sheet is complete. The small-motor glitch affects nothing on this job and shows a visible error.
- **Nothing**. Loads, breakers, wire sizes, runs and the X-ray feed match the survey, plates and shop rules, and the electrician's page agrees with the workbook. The small-motor glitch affects nothing on this job and shows a visible error.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If someone swaps in a small motor, such as 1/6 HP at 115 V, the workbook's breaker check shows an error, yet the circuit is still marked OK and the summary reports no failures. It should flag the circuit. No motor on this job is affected. *(does not work)*

The verdict: The load figures, new circuits, wire sizes and X-ray feed are all correct, and the electrician's one-page list matches the workbook. The only fault is that swapping in a very small motor breaks one breaker check while the circuit still reads OK.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every circuit, breaker, wire size and phase total follows the shop rules correctly, and the electrician gets a one-page list he can order from. | Every circuit, wire size and phase total follows the shop rules, and the one-page list gives the electrician everything he needs to order and install. | It finds the fewest new circuits that work, sizes every wire and breaker correctly, and gives the electrician one clear page. |
| What holds it back | If a small motor is swapped in, the workbook's breaker check shows an error but the circuit is still marked OK. | The workbook can still mark a circuit OK if someone later swaps in a very small motor, and its text notes do not update. | If someone later swaps in a small motor, the workbook's breaker check can error while the circuit still shows OK. |
| Why this grade | It avoids the easy errors on motors, X-ray wire and the 208 V autoclave, and adds only the circuits needed. The workbook recalculates and the electrician's page is ready to use. The one flaw affects nothing here. | It catches the traps: motor table amps, the 240 V autoclave on 208 V, thicker X-ray wire, and re-pulling one circuit instead of adding one. Phases balance within the limit, and both documents are ready to use. | The figures check out against the shop rules, including easily missed ones like the heavier X-ray wire and re-pulling one circuit instead of adding another. The electrician can order and work from it. The only flaw affects nothing here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The loads, breakers, wire sizes and panel positions follow the shop rules and survey, and the electrician's page matches the workbook. The missing Summary warning affects only future additions, and the Items sheet already flags those.
- **Nothing** (counts). The loads, breakers, wire sizes and X-ray feed agree with the shop rules and survey, and the electrician's page is complete. The missing Summary warning affects only equipment added later, and the Items sheet already flags that.
- **Nothing**. The loads, breakers, wire sizes and voltage drops I checked match the shop rules and site survey, and the electrician's page agrees with the workbook. The missing Summary warning affects only future additions, which the Items sheet still flags.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If someone adds equipment to the workbook without giving it a circuit, the Summary still says the panel can carry everything and leaves that load out. It should warn there too; only the Items sheet flags it. Today's figures are unaffected. *(does not work)*

The verdict: The load figures, six new panel circuits, one re-pull and X-ray feed are all correct, and the electrician can work straight from his one-page list. The only flaw is a Summary line that misses equipment added later without a circuit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every circuit, wire size and phase total follows the shop rules, including the upsized X-ray feed, and the electrician can order from one clear page. | Every circuit, wire size and phase total follows the shop rules, and the electrician's single page can be ordered and wired from directly. | Every circuit, wire size and phase total follows the shop rules, including the traps on the X-ray feed, motors and voltage drop. |
| What holds it back | Equipment added later without a circuit is flagged only on the Items sheet, while the Summary still says the panel can carry everything. | If someone adds equipment without assigning a circuit, the Summary still says the panel can carry everything; only the Items sheet flags it. | The workbook Summary gives no warning if added equipment has no circuit assigned, so a later change could be missed. |
| Why this grade | The numbers check out, only necessary circuits are added, and the usual traps are caught: motor amps, X-ray wire resistance, and the autoclave on lower voltage. It also raises the right open questions before wire is ordered. | It gets the tricky parts right: motor sizing, the autoclave on lower voltage, thicker X-ray wire and the cheap re-pull. It adds only needed circuits, balances the panel and flags what to confirm before ordering. | The numbers hold up, only necessary circuits are added, and the electrician can order and work from one clear page. It also flags the unknown X-ray distance and panel make before wire is bought. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 42 equipment items and the existing LP-2 loads with the equipment list, plate sheet and survey: ratings, quantities, hours and circuits match.
- Checked design amps against LC-2 rules 1-5 (power factor, 208 V heat, Table 2 motors, X-ray 50% rule, 3 h continuous): all correct.
- Checked as-laid-out circuits: 5 (24.1 A), 7 (25.0 A) and 11 (24.0 A) are over 20 A, and 8 fails on drop only (3.57%). Phase totals 81.3 / 52.0 / 69.2 are correct.
- Checked as-wired phase totals 92.8 / 92.0 / 90.0 A, the 7.2 A margin, feeder drop 1.40%, and every branch and total drop: correct and within limits.
- Checked space-to-phase mapping for new spaces 16 to 23 against the survey pattern: correct.
- Checked motor breakers: the compressor at 33 A max gives 30 A, the vacuum pump at 24.5 A max gives 20 A. Both correct.
- Checked the X-ray feed: 117.7 A momentary, 58.8 A design, #6 = 0.121 ohm, #4 = 0.087 ohm, #8 upsized ground, 21.9 ft left past the disconnect. All correct.
- Checked whether the dental cart circuit is needed: dropping the wet table instead leaves circuit 5 at 20.1 A, and circuit 6 has no room for the cart. The new circuit is justified.
- Checked Gerald's PDF against the workbook and survey runs: spaces, breakers, wire, grounds, runs and outlets agree. Breaker counts and wire footage (684 / 300 / 95 / 190 ft) add up.
- Recalculated the workbook in LibreOffice with an added item, larger loads, a longer X-ray run, a different X-ray wire size and an item moved to an open space: results and FAIL flags updated, with no formula errors.
- Viewed the PDF page and the main workbook page images: readable, one page for Gerald as asked, no overlaps.
- Checked message.md claims and dates (Friday 1/16, Saturday 1/24) against the files: consistent.

Inspector 2:

- Worked out amps for all 42 items and the 5 existing loads from the plates, list, survey and LC-2 rules: all match the Items sheet, including E32 at exactly 3 h counted as continuous, the E06 power factor, E38 at 10.83 A on 208 V, and motors from Table 2.
- Recalculated the as-laid-out circuits: circuit 5 is 24.1 A, circuit 7 is 25.0 A, circuit 11 is 24.0 A, and circuit 8 fails on drop only at 3.57%. Phases are 81.3 / 52.0 / 69.2 A. All match.
- Recalculated the as-wired circuits: phases 92.8 / 92.0 / 90.0 A, feeder drop 1.40%, every branch at or under 3% and every total at or under 5%. All match.
- Checked the phase of each new space (16 B, 17/19 C-A, 18 C, 20 A, 21/23 B-C, 22 B) against the survey phasing: correct.
- Checked breaker, wire and ground sizes: compressor 30 A (250% of 13.2 A), vacuum pump 20 A (250% of 9.8 A), circuit 8 re-pull #10 with #10 ground. All follow the rules.
- X-ray feed: 117.7 A momentary gives 58.8 A design. #6 gives 0.121 ohm and #4 gives 0.0865 ohm against the 0.10 limit. Ground is #8, and 21.9 ft is left past the disconnect. All match.
- Gerald's PDF: read the page image and checked every row against the survey runs, plugs and plates. Wire totals (684 / 300 / 95 / 190 ft) and the breaker purchase count are correct, and it is one page.
- Checked claims in the message: 20.1 A with the wet table dropped, 75% heat, a third longer to heat, 7.2 A margin, dates, and the missing disconnect-to-generator distance and panel make. All are true.
- Recalculated the whole workbook in LibreOffice: no value differed from the saved ones and there were no errors.
- Swap tests on the blue cells (3 HP compressor, larger warmer, 25 ft extra X-ray wire, added item on space 24, moved circuit): totals and FAIL flags followed correctly.
- Added an 1800 W item with no circuit number: the Items check fails, but the Summary headline still says Yes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. As laid out, three LP-2 circuits exceed their 20 A breakers: ckt 5 = 24.1 A, ckt 7 = 25.0 A, ckt 11 = 24.0 A design (125% continuous + 100% rest). The others pass on load: ckt 2 = 17.1, 4 = 18.5, 6 = 15.9, 8 = 16.6, 9 = 10.3, 10 = 8.0 A. Dental X-ray E16 counts 5 A (50% of 10 A momentary).
   - The work **agrees**
2. Circuit 8 passes on load but fails voltage drop: 14.63 A over 74 ft of #12 = 4.29 V, 3.6%. Re-pull with #10 and a #10 ground on the same 20 A breaker gives 2.68 V, 2.2%. Circuits 5 (3.5%) and 7 (5.2%) also fail drop as laid out, but pass on #12 after the split (5 about 2.0%, 7 = 2.8%).
   - The work **agrees**
3. Fewest new LP-2 circuits is six, using eight spaces: one in Prep/Dental (dental cart E14, 9.2 A design; taking the 7 A warmer off instead also works), one for the ICU cage or the rest of ckt 7 (cage 11.25 A), one for the tabletop autoclave or the rest of ckt 11 (autoclave 14.9 A), vacuum pump, floor autoclave, compressor. The 1-pole circuits and the floor autoclave are 20 A with #12 and #12 ground.
   - The work **agrees**
4. Floor autoclave E38 on 208 V: R = 240^2/3000 = 19.2 ohm, 10.83 A, 2,253 W (75% of plate), 13.5 A design; 20 A 2-pole, #12, 6-20R, 38 ft. 208 V is in the 198-254 V range, but heating takes about a third longer, and the customer should be told.
   - The work **agrees**
5. Motors by Table 2: compressor 2 HP at 208 V = 13.2 A, design 16.5 A, 250% = 33 so 30 A 2-pole with #10 and #10 ground, 26 ft. Vacuum pump 1/2 HP at 115 V = 9.8 A, design 12.25 A, 250% = 24.5 so 20 A 1-pole with #12, 28 ft.
   - The work **agrees**
6. Panel LP-2 carries it if the new circuits are spread. Loads staying on existing circuits after the splits are A 70.1, B 52.0, C 45.1 A; all three phases add to about 275 A design, 92 A average. Best heaviest phase is about 93 A of 100 A. Example: cart 19 (A), cage 16 (B), autoclave 17 (C), pump 20 (A), floor autoclave 21/23 and compressor 22/24 (both B-C) gives A 91.5, B 93.3, C 90.0. Poor placement goes over 100 A. Very little room is left for later additions.
   - The work **agrees**
7. Feeder drop, #3 Cu, 85 ft, about 78.5 A running on the heaviest phase in that example = 2.8 V, 1.4% of 208 V. Worst feeder plus branch is about 4.2%, under 5%.
   - The work **agrees**
8. X-ray generator at 208 V: momentary 102 x 240/208 = 117.7 A, long-time 10.4 A, design 58.8 A; 60 A 2-pole from the MDP, 95 ft. #6 is enough for ampacity but gives 0.028 + 0.0933 = 0.121 ohm, over the 0.10 ohm limit. #4 gives 0.028 + 0.0585 = 0.0865 ohm, which passes. Ground goes up one size, #10 to #8. Generator line tap 1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
