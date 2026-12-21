**#cf650-fan-drive** · Monday, June 8, 2026

**Judy Jones** 8:12 AM
Morning Ashley! Hope the weekend was good and the basement finally dried out. The stand runs on the new viscous fan drive are finished, so the CF650 fan speed controller is ready for you to design. I'm really glad it's going to you.

**Judy Jones** 8:15 AM
What I need back:
- `fan_ctl.c` and `fan_ctl_cal.h`, the whole controller, written to Lawrence's header `fan_ctl.h`
- `CF650_fan_control_design.xlsx`, the design workbook behind it: the drive model you fit from the stand runs, the gain schedule with margins, the slip heat limits, the step results against our targets, and the grade loop run with plots and the energy numbers

Our targets and the fault behavior are in VC-CF650-117 rev B. The Norvane sheet covers the drive itself. Soo-ah's request curves are r3, and Eric and Peggy's stand data is the workbook plus the CSV. The tuning method is your call.

**Soo-ah Kelley** 8:21 AM
Hi Ashley! The curves come from the cell 2 test, so you can use them as they are. The Rules tab says how I'd like them to behave when things cool down. 😊

**Lawrence King** 8:26 AM
I'll drop your two files straight into the B-sample build, so please make sure they compile clean against the header. Thank you!

**Judy Jones** 8:29 AM
William and I go through the workbook with the truck team on Thursday morning, so Wednesday end of day would be perfect. If a target can't be met, just tell us in the workbook which one and by how much. Thanks so much, Ashley!
