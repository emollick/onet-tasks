# Select materials for a lock gate drive

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 23946

> **O\*NET task:** Identify materials appropriate for mechatronic system designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose grade, finish and stock for 18 parts of a motorized museum water-table gate, then complete the buy list for five modules. |
|:---|:---|
| Employer (invented) | Park River Exhibit Works, Hartford, CT |
| To hand over | Excel material schedule with buy list |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#rtl-210-lock-gates**  
> Wednesday, July 15, 2026
>
> **Victoria Tran** 9:12 AM  
> Morning. The RTL-210 lock gate module for Thames Landing is ready for materials. Could you take the material schedule?
>
> **Victoria Tran** 9:14 AM  
> There are 18 lines in RTL-210_material_schedule_revA.xlsx and the material side is blank on all of them. For each line I need the exact grade or compound, the spec and condition, the finish, the stock size and cut, and where it comes from (shelf tag or quote item).
>
> **Victoria Tran** 9:15 AM  
> In the Basis column, put the reason that decided it. Where the design basis gives a load or a limit, show your number against it. If there was an obvious cheaper or usual choice that you passed over, say why in a few words. Evelyn's service log is in the folder, and we have been burned by some of these before.
>
> **Jesse Phillips** 9:21 AM  
> Please fill in the Buy list tab too. I order straight from it, so it needs quote item numbers, whole pieces, and a total. Quantities are for 5 modules, which is 4 plus the spare. Roger walked the racks yesterday, so the shelf tab is current.
>
> **Amy Simpson** 9:26 AM  
> I put Tammy's email from the museum in there as well. It has their cleaning routine and what they will not allow.
>
> **Victoria Tran** 9:30 AM  
> Sizes and shapes are fixed, so please don't redesign anything. The purchased items are already picked.
>
> **Victoria Tran** 9:31 AM  
> Send back the same workbook, filled in, by 10 AM Friday. I'll check it and Jesse will place the orders that afternoon.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PREW\_material\_properties\_2026.xlsx](inputs/PREW_material_properties_2026.xlsx) · Excel workbook, 11 KB
- [RTL-210-DB\_design\_basis\_revB.pdf](inputs/RTL-210-DB_design_basis_revB.pdf) · PDF, 6 KB
- [RTL-210\_material\_schedule\_revA.xlsx](inputs/RTL-210_material_schedule_revA.xlsx) · Excel workbook, 10 KB
- [RTL-210\_part\_sheets\_revB.pdf](inputs/RTL-210_part_sheets_revB.pdf) · PDF, 65 KB
- [RTL-210\_stock\_and\_quotes\_2026-07.xlsx](inputs/RTL-210_stock_and_quotes_2026-07.xlsx) · Excel workbook, 10 KB
- [Thames\_Landing\_cleaning\_and\_materials.eml](inputs/Thames_Landing_cleaning_and_materials.eml) · email, 2 KB
- [water\_table\_service\_log.csv](inputs/water_table_service_log.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RTL-210\_material\_schedule\_revA.xlsx](output/RTL-210_material_schedule_revA.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The RTL-210 workbook is filled in: all 18 material lines, plus a buy list of 15 quote items totaling **\$1,585.85** for 5 modules. I left "Prepared by" and "Checked by" blank, and added a Checks tab with the working behind the Basis column.
>
> If orders go out Friday afternoon, the longest lead is 7 working days (the shaft bar). Everything lands by about Tuesday, July 28, ahead of the July 31 dock date.
>
> **Choices that may surprise you**
> - **Shaft:** 2205 duplex. 316L only reaches a factor of 1.42 against the required 2.0, and it bent twice on RTL-165.
> - **Pinion and magnet carrier:** 303 and acetal off the shelf, at no cost. Both are fine inside the dry box.
> - **Bushings:** the PET-P on the shelf makes 4 of the 10, so one new rod covers the rest.
> - **Box, lid and flag:** all three nest on one 316L sheet.
>
> **Victoria, before you release it**
> 1. **Can the gear backlash be opened up?** The acetal gear passes the strength check. But by my estimate, full moisture growth uses 0.0044 in of the 0.006 in backlash, and a 40 F rise on top could close the rest. The design basis has no check for this, and PET-P doesn't cure it.
> 2. **Is the deck aluminum?** The files don't say. If it is, the 316 cartridge flange needs isolating from it.
> 3. **Can the prox gap be held?** The 316 flag clears the 2.2 mm worst case by only 0.07 mm.
>
> **Jesse, before you order** (also noted under the buy list)
> 1. **Shaft bar (N-4474, N-4475):** we use it as ground, so put OD .6250 +.0000/-.0005 and 16 Ra max on the PO. The quote only says PGS.
> 2. **Cartridge bar (N-4480):** the flange finishes at 2.250 in from 2-1/4 bar, so have Nutmeg confirm it measures at least 2.250.
> 3. **Clear epoxy:** it is needed for the window and isolator edges and the magnet bond. It isn't on any quote or the shelf list, and it isn't in the total.
> 4. **Plastics specs:** the ASTM and NEMA numbers for the rod and sheet plastics are my additions, not the vendor's. Confirm them with Farmington Valley.
>
> The workbook is `output/RTL-210_material_schedule_revA.xlsx`.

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

- **Nothing**. All 18 materials meet the design rules, the quantities cover five modules, and the order prices and total are right. The slip about leftover steel and aluminum sheets changes nothing that gets bought or made.
- **Nothing** (counts). All 18 materials meet the rules, the pieces fit the stock ordered, and the \$1,585.85 order list matches the quotes and delivery date. The wrong remarks about two leftover sheets change nothing that gets bought or made.
- **Nothing**. Every part has a suitable material with sound numbers behind it, and the order list has the right items, quantities and total. The one wrong remark concerns leftover sheets that were rejected anyway.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The box body and lid notes call leftover shelf sheets S-005 and S-002 free alternatives. S-005 makes no bodies and only two of five lids; S-002 makes one of five bodies. Both are still rightly rejected for corrosion, so the order is unaffected. *(fact or figure)*

The verdict: All 18 material choices hold up against the loads, chlorine limits and service history, and the \$1,585.85 buy list is correct and ready to order. The only slip is calling two undersized shelf sheets free alternatives for the box, which changes nothing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every one of the 18 material choices is right, backed by a number against its limit and the shop's own failure history. | All 18 material choices are right, each backed by a number against its limit and a short reason for rejecting the cheaper option. | Every one of the 18 material choices meets the rules, with a calculated number against its limit and the tempting cheaper option ruled out. |
| What holds it back | Basis cells are dense, and two notes call leftover sheets free alternatives though they are too small for all five boxes. | The Basis notes are dense and clipped, and two call undersized shelf sheets free alternatives although they could not make all the parts. | The Basis cells are dense and clipped, and two notes call leftover sheets free alternatives though they are too small for all five parts. |
| Why this grade | All 18 lines are correctly filled, the buy list totals properly at \$1,585.85 and can be ordered from, and it flags real risks such as gear backlash and bar size. The only slips change nothing. | Every part has a suitable material, the calculations hold up, and the \$1,585.85 buy list can be ordered from directly. It also flags gear clearance and purchase-order risks many engineers would miss. The slips change nothing. | All materials, cut counts and the \$1,585.85 order total hold up, so orders can go out Friday. It also adds live calculations, purchase order notes and a useful gear clearance warning. The only slips are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 18 material choices meet the design rules, the cut quantities work, and the order list matches the quotes and adds up. The two wording slips change no material, order or cut.
- **Nothing** (counts). All 18 material choices meet the design rules, and the order quantities, prices and total are right. The clamp hub note repeats the drawing's own wording, and the missing size remark on rejected leftovers changes no order.
- **Nothing**. All 18 material choices follow the rules, the quantities cover five modules, and the order total is correct. The hub note repeats the part drawing's own wording, and the leftover-sheet remarks change no choice or order.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The clamp hub finish note says the 1.50 x 1.00 faces may stay as rolled. Those are the sawn ends, which must be machined to length. The faces that can stay as rolled are the long sides of the bar. *(fact or figure)*
2. For the drive box and lid, leftover 304 and aluminum sheets are described as free alternatives, rejected only for corrosion or coating. They are also too small to make the five sets. Rejecting them is still correct. *(reasoning or advice)*

The verdict: All 18 material choices are sound and backed by correct numbers, and the \$1,585.85 buy list can be ordered from as it stands. The only faults are two harmless notes: one names the wrong hub faces, the other overlooks that leftover sheets are too small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | All 18 material picks are right, each backed by a number against its limit, the service history and a reason for rejecting the cheaper choice. | All 18 material choices meet the rules, with calculated numbers against each limit, service-log evidence and reasons for passing over cheaper options. | Every line has a correct, lowest-cost material, backed by a checked number, the service log and the reason cheaper options were rejected. |
| What holds it back | The Basis cells are crammed with terse shorthand, and the clamp hub finish note names the wrong faces to leave as rolled. | The Basis notes are dense and clipped, and the clamp hub finish note names the wrong faces as fit to stay as rolled. | The Basis notes are dense shorthand, and the clamp hub finish note names the wrong faces as fit to leave as rolled. |
| Why this grade | Every material choice holds up, and the order list is correct, economical and arrives on time. It also warns of real risks, such as gear binding, that most engineers would miss. The slips are trivial. | Every part gets a suitable material at the lowest workable cost, and the \$1,585.85 order list can be used directly. It also flags real risks, such as tight gear clearance, that many engineers would miss. The slips are trivial. | All 18 materials are right, and the \$1,585.85 buy list can be ordered from directly. It also warns of tight gear clearance, unquoted epoxy and bar tolerances, which many engineers would miss. The slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated C1 to C10 from the design basis and PREW properties (shaft 21.2 ksi / 3.07, bushing 288 psi and PV 177, clearance .0023, leaf .052 in, gear 2.32, pinion 4.94, plate 5.1 C, isolator 6,128 psi, flag 2.268 mm, gasket 7 psi): all match
- Checked each of the 18 materials against rules 4.1 to 4.10, the compatibility table, PREN, the museum email and the purchased-item limits: every selection holds and is the lowest-cost one that passes
- Recalculated bar, rod and sheet yields using rules 5.1 and 5.2, including the 16 ga nest for lines 07, 12 and 13 on one 48 x 96 sheet: all quantities cover 5 modules
- Compared all 15 buy list rows with the quotes for item, vendor, size, price and lead: all match; the total is \$1,585.85
- Checked the delivery claim: 7 working days from Friday, July 17 is Tuesday, July 28, ahead of July 31
- Checked the service log citations (months, findings, units): they agree with the CSV
- Compared the workbook with the original: no supplied cell was changed, all 18 lines are filled, and the buy list is complete
- Recalculated the added backlash estimate (.0044 in from moisture, closes with a 40 F rise): the arithmetic is right
- Checked the shelf pieces named as free alternatives against part blank sizes: S-005 and S-002 are too small for the jobs they are cited for
- Looked at the Schedule and Buy list page images: no overlapping or cut-off content found

Inspector 2:

- Recalculated C1 to C10 from the design basis (3.07, 288 psi and PV 177, .0023, .052 in, 2.32, 4.94, 5.1 C, 6,128 psi, 2.27 mm, 7 psi): all match the schedule and pass
- Checked all 18 materials against the compatibility ratings, PREN, lead, coating, carbon steel and lowest-cost rules: all choices hold
- Recalculated cuts and sheet yields, including the shared 316L sheet (87.0 in used) and the 4 + 6 bushing split: quantities are enough for 5 modules
- Checked the 15 buy list rows against the quotes for item, size, price and lead time: all match, total \$1,585.85 is right
- Checked lead times from a Friday, July 17 order: the 7-day bar lands July 28, ahead of July 31
- Checked the service log claims (months, findings, replacements) against the CSV: all match
- Compared the returned workbook with the original: no given cells were changed, all 18 lines are filled in
- Checked whether shelf pieces named as free alternatives are big enough: S-005 cannot make a box blank, S-002 makes only one
- Checked finish notes against the part sheets: the clamp hub note names the wrong faces

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 101 gate shaft: 2205 duplex (S32205, annealed, PGS). M = 60 x 7.00 = 420 in-lb, T = 60 x 5.50 = 330 in-lb, von Mises about 21.2 ksi. Factor 3.07 on 65 ksi. Annealed 316 gives only 1.42 against the 2.0 limit; 17-4 is strong enough but fails PREN (16 vs 23). Duplex is ferromagnetic, but the 0.25 in (6.35 mm) carrier web keeps it beyond the encoder's 5 mm. Cut 5 at 17.50 from one 72 in and one 36 in bar (\$182).
   - The work **agrees**
2. 103 bushings: unfilled PET-P. Lower reaction 180 lbf, 288 psi, PV about 177 psi-fpm. Moisture growth closes the bore about 0.0007, leaving about 0.0023. Moist nylon closes about 0.0074 and would seize; acetal is C-rated in chlorinated water; UHMW and PTFE cannot hold the bore; bronze is leaded; PEEK passes but costs far more. 10 pieces at 1.25 in: 4 from shelf P-011, 6 from one 12 in rod.
   - The work **agrees**
3. 105 leaf: PVC Type I, dark gray, 1/2 in. Deflection about 0.052 in against 0.080. HDPE is about 0.12 and B-rated, acrylic fails Izod and is clear, polycarbonate is clear.
   - The work **agrees**
4. 109 sector gear: acetal copolymer. Tooth load 110 lbf, Lewis stress about 4.09 ksi, factor about 2.3. Moist nylon gives about 1.6 and grows; UHMW about 0.76; PET-P passes but costs more. 110 pinion: 303 SS from shelf R-014, stress about 6.07 ksi, factor about 4.9. 108 magnet carrier: acetal rod from shelf P-003, nonmagnetic.
   - The work **agrees**
5. Remaining wet and splash metals (102, 106, 107, 112, 113) are 316/316L, passivated or #4 brushed; 304 fails PREN. For the 107 flag, 316L gives 0.81 x 4 x 0.70 = 2.27 mm assured range against a 2.2 mm gap; aluminum gives 1.30 mm. 107, 112 and 113 all nest on one 48 x 96 sheet. 117 fasteners: 316 set.
   - The work **agrees**
6. 111 motor plate: 6061-T651, about 5.1 C drop against 15 C; 304 would be about 53 C. 116 isolators: G-10/FR-4, sustained stress about 6.13 ksi against a 15 ksi allowable; PVC (2.4), PET-P (3.75) and HDPE (1.15) fail.
   - The work **agrees**
7. 104 seal: peroxide-cured EPDM with 118 silicone grease (NSF/ANSI 61); the shelf petroleum grease swells EPDM. 114 gasket: EPDM closed-cell sponge 2A2, 7 psi against 10; solid EPDM needs 250 psi. 115 window: hard-coated polycarbonate, because acrylic crazes with alcohol and uncoated polycarbonate hazes.
   - The work **agrees**
8. Buy list total \$1,585.85: N-4474 x1, N-4475 x1, N-4480 x1, N-4485 x1, N-4487 x1, N-4491 x1, F-20620 x1, F-20624 x1, F-20628 x1, F-20634 x1, F-20635 x1, Q-1183-3 x5, Q-1183-6 x1, Q-1183-8 x1, B-7752-B x5. Longest lead is 7 working days, inside the July 31 dock date for a July 17 order.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
