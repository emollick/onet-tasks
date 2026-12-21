Kathryn,

I've finished first drafts of the 4710 criteria document (DC-4710-01 Rev A, Word) and its loads workbook (DC-4710-01L, Excel with live formulas). I worked quickly and nobody has independently checked the numbers, so Leticia's check matters. Both are marked as drafts for check.

**Needs a decision before Caleb starts on the 15th**

Side-to-side stiffness looks like it can't meet EP-210. The rule requires 28.9 Hz. Even a perfectly rigid rack on the floor hardpoints comes out at about 28 Hz in the balloon pump and neonatal setups. The adult setup is at 29.0 Hz, which leaves no margin. A real frame will be lower, so stiffening it won't fix this. EP-210 9.1 sends it to Structures, so please raise it with Leticia now rather than on Friday.

**Results**

| | Adult (A) | Balloon pump (B) | Neonatal (C) |
|---|---|---|---|
| Design weight, lb | 183 | 219 | 204 |
| Highest floor utilization (limit 0.90) | 0.754 | 0.875 | 0.833 |

- **Caleb's structure weight:** the limit is 58 lb as weighed, or 50 lb while it is still an estimate, because estimates carry 15% growth. He is at 46 lb now, and the balloon pump setup sets the limit.
- **Overall weight limit:** the floor governs, not San Gorgonio's 230 lb. The limit is 224 lb with the center of gravity (CG) at or below 22.3 in, or 215 lb at or below 23.5 in.
- **Earl's actuators:** 5,000 lb is enough except for the downward floor-fitting test, which needs 5,825 lb, or 6,117 lb at the +5% tolerance. Forward passes with only 2% to spare at +5%.

**To confirm** (full list in section 17)
- **Balloon pump weight:** this is vendor data until San Gorgonio releases the unit in July.
- **Floor latches:** the rack base on the layout sits lower than the 4.0 in clearance the floor ICD asks for, so it needs cut-outs.
- **Service life:** I read "900 flight hours and 400 mission changes a year" as both being per year. Miguel should confirm.

The "Prepared" name and all signatures are blank. Miguel's copy should be the document only, and you may want the stiffness question settled before it goes to him.

Files are in output/:
- DC-4710-01_RevA_Structural_Design_Criteria.docx
- DC-4710-01L_RevA_Loads_Workbook.xlsx
