Donna,

The N-400 package is ready for Friday: a 7-page design report, the engineering workbook, and the P&ID on one 11x17 sheet. I also included the drawing's CAD file for Igor.

**Recommendation:** approve an order of **$52,131.50 with freight**, which leaves $3,868.50 in the AFE. If Jennifer orders April 24, the last item (the acid meter) arrives June 5. An order placed after May 1 misses June 12.

**How it runs:** Three flow meters set the recipe, and two pH electrodes just after the mixer fine-tune the caustic. The day and night rates, and the change between them, need no adjusting. If caustic stops, acid shuts off by itself in about 10 seconds.

**What you give up**
- **No online active analyzer for Steven.** The infrared unit costs more than the whole AFE and would arrive in September. Reading active from density doesn't work on this paste. The report gives him a line he can use with Delta instead.
- **No running below about 2,200 lb/h.**
- **After a trip, production stays down** until someone restarts it by hand.
- **PLC-4 has no empty slots left** after this.

**Changes from Paul's concept:** page 2 covers each one. The biggest is his pH setting of 8.5, which would have put product right on Delta's low limit. The electrode in the loop reads about 0.5 higher than QC, so we set it at 9.0.

**Must be settled**
1. **Before the order:** Gulf Crescent confirms the acid meter's pressure drop on cold acid, and that items 14 and 16 can be supplied fail-closed.
2. **Before first acid:** Igor tests whether the new motor power meter can tell when the P-403 coupling has failed. If it can't, we need a speed switch, which isn't on this quote.
3. **Before first acid:** Igor confirms the loop's pressure rating. I found none in the folder.
4. **Before the first Delta truck:** Regina measures viscosity at 75 F. All our paste data are at 125 F.

The tuning numbers are calculated starting points. My model matched the pilot closely, but N-400 itself hasn't been tested. All 15 assumptions are in the workbook, most with who checks them. The preparer and checker lines are blank for you to fill in.

Files are in output/:
- N-400_Control_Design_Report.docx
- N-400_Engineering_Workbook.xlsx
- N-400-PI-01_PID_RevA.pdf
- N-400-PI-01_PID_RevA.dxf
