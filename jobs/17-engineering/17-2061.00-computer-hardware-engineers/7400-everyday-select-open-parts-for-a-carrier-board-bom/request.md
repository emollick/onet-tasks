**To:** Justin Begay
**From:** Svetlana Marquez
**Date:** Friday, April 17, 2026
**Re:** 610-0487 Rev C, the ten open parts

Hi Justin,

Thank you so much for picking this up. I'm on leave from Monday, and it's a relief to know the carrier board is with you.

The Rev C BOM is done except for ten lines: the laminate, F1, D1, Q1, C1/C2, the eMMC, the camera magnetics, the camera connectors, the PHY oscillator and the SoC gap pad. Please select a primary and an alternate for each, show that they meet the HRS and our derating standard, and finish the workbook so it can go to release.

What I need back is one file, the completed BOM workbook (.xlsx), saved as `610-0487_RevC_BOM.xlsx`:

- **BOM tab:** all ten lines filled in and closed.
- **Selection Record tab:** every check for each part, with the numbers.
- **Candidates tab:** every library part in those ten classes, and why it was used or not.

I did the battery (BT1) and the coating (MP5) first, so you can follow those two as the pattern. Just carry on below them.

In the folder:

- `610-0487_RevC_BOM_draft.xlsx`
- `HRS-0487_RevC_Hardware_Requirements.docx`
- `ES-0412_RevF_Component_Selection_and_Derating.pdf`
- `component_library_export_2026-04-15.xlsx`, which Joshua pulled this week. Please stay within it, as there's no time to qualify anything new before the pilot.
- `610-0487_RevC_open_positions.xlsx`, my notes on what each part sees
- `610-0487_RevC_input_stage_and_SoC_stack.pdf`, which has the input schematic and Kevin's gap stack

Start with D1, because Q1 and C1/C2 depend on its clamp voltage. If a part turns out to have no alternate, the standard says how to note it.

Donald reviews it on Thursday the 23rd, and Carlos places the pilot orders for 25 boards on Friday the 24th. Donald likes to follow the arithmetic, so please keep the working in the record.

Thanks again, Justin. I know it's in good hands.

Svetlana
