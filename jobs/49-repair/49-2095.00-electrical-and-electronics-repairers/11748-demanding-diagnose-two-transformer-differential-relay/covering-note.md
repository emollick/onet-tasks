Keith, the report for Rebecca (four pages) and the calculation workbook for Amber are done. Both trips were false: T1 had no fault either time.

**What caused them**
- **8/7 was wiring.** The phase B CT on breaker 462 is on the 500:5 tap, not 300:5, so the relay sees only 60 % of the phase B current. The error reached the trip level at 7.0 MVA. The relay records, Kyle's utility readings and Keoni's loop resistance all agree.
- **6/23 was a setting.** With W1CTC = 0, the relay counts current T1 feeds to outside ground faults as an internal fault. That day it was the line 4623 fault.
- **The relay is fine.** It did what its wiring and settings told it to do.

**Is T1 fit to energize?** Yes, after one test. The high exciting current fits a core left magnetized by the DC resistance test run just before it. Keoni should demagnetize T1 and repeat the exciting-current test before closing. The oil gases are old gas coming back after the April degas.

**Your one-unit plan: no, not as is.** Only one unit was on for the 6/23 trip. The repair needs the bank dead, and it is dead now. I estimate about one working day on site, then both units can run without waiting for October.

**What to change**
- Move the phase B CT to the 300:5 tap (X2-X4).
- Set W1CTC to 12, IHBL to N and VWDG1 to 48.30.
- Make the changes together. Fixing only the wiring or only the settings still trips on a fault like 6/23. Changing W1CTC without IHBL would have tripped on the 6/24 closing.

**Before work starts**
- **Rebecca** needs to release the work.
- **Amber** needs to approve the settings, since they revise her calc. She also has one optional item: 50P11 is set too high ever to operate.
- **Keoni** must see the phase B tap before moving it. I worked it out from measurements, and nobody has reported opening that cabinet since April. If it is already on X2-X4, stop and call.
- **Keoni** must also restore the CT grounds and test switches opened for Monday's tests.

There are only two closings on record, and a harder inrush than 6/24 is possible. The margins are in the report.

Files are in /work/output:
- Brushy_Shoals_T1_Trip_Report.docx
- Brushy_Shoals_T1_Calculations.xlsx
