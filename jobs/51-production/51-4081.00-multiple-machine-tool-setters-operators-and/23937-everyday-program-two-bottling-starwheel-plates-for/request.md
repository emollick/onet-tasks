**Ticket NC-0642** | Queue: CNC Programming | Priority: Normal
**Opened:** Wed 02/11/2026 8:12 AM
**Opened by:** Silvia Medina, Production Control
**Assigned to:** Jesse Foster
**WO:** 26-0318, Okeefe Springs Bottling, Line 2 infeed starwheel
**Need by:** Fri 02/13, before second shift

**New programs: SW-4417-U and SW-4417-L**

Hey Jesse,

Got a 12-pocket starwheel for Okeefe's new 500 mL bottle, upper and lower plate, and neither one has a program yet. Can you write them for VF-3SS #2?

- Upper, SW-4417-U: **O04471.nc**
- Lower, SW-4417-L: **O04472.nc**

Both Rev B. Same pocket profile on both, the hub holes and slots are different. They should be ready to load, posted for the Haas and written to our shop standard. Ngozi is running them Friday night and she's got plenty going on, so she should be able to load one, set her zeros and go without editing anything.

Agnieszka already worked out the process and picked the tools. Please stick with her sequence, speeds and feeds. The tools are in the carousel and the comp values are already on the control. Blanks are cut and planed.

Attached:
- SW-4417_RevB.pdf: print, sheet 1 upper, sheet 2 lower
- SW-4417-U_RevB.dxf and SW-4417-L_RevB.dxf: Deepa's geometry, full size, zero at the bore center
- PS-4417_process_and_tools.xlsx: process, tool list, D offsets
- FX-2231_setup_sheet.pdf: Nick's fixture sheet with the clamps
- CNC-STD-03_RevE_mill_programming.docx: shop standard
- O04388.nc: the neck guide spacer Nick programmed last month. It ran great, so copy the layout if you like.

Just attach the two .nc files to this ticket when you're done. No setup sheet needed, we have Nick's.

Thanks!
Silvia
