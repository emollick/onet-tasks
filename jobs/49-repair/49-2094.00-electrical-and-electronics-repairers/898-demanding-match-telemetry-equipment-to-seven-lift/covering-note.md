Ruth, the report to Crystal (4 pages), the LS-4 panel spec and the calculations workbook are done. The answer isn't seven SP-200s. It's six with options and a built-to-order panel at LS-4, for **$96,008**. That leaves $492 of the $96,500.

| Station | Answer | Price |
|---|---|---|
| LS-1, LS-5 | SP-200 with float backup, EXP-A4, EN-30, BX-35 and current sensors | $11,720 each |
| LS-2 | SP-200 with float backup, EXP-D8 and a control transformer | $10,615 |
| LS-3 | SP-200 with float backup only | $9,070 |
| LS-4 | Doesn't fit: three pumps, 22 inputs, 5 outputs. Priced at the NS-3P allowance | $20,520 |
| LS-6 | SP-200 with float backup, relay set and new cable | $10,975 |
| LS-7 | SP-200 with float backup, EN-30, BX-35 and ANT-O5. It is the repeater for LS-5 and LS-6 | $10,416 |
| Office | BASE-1 | $10,972 |

**What will surprise people**
- **No station takes the kit as it comes.** If the controller quits, nothing starts the pumps, so each SP-200 needs a BK-1. The LS-4 panel has its own float backup.
- **Miguel can't use remote stop as a lockout.** The report tells him no, plainly. The float backup will start a pump that was stopped from the office.
- **The repeater is LS-7, not LS-3.** The battery a repeater needs won't fit on the LS-3 frame. Abebe's yagi idea for LS-5 goes over the FCC power limit and still falls short.
- **The Delmar sensor doesn't work at LS-7 on battery.** The LS-4 panel is specified so it can be the spare there.
- **Motor current is only at LS-1 and LS-5.** The other stations get pump run times.

**Before Monday**
1. Are you comfortable with $492 of slack when LS-4 is only an allowance? The report says any overrun on LS-4 goes back to the District before we build.
2. LS-2 makes 24.5 hours at 28 below on old batteries. The larger battery and box would add $1,206, which breaks the budget unless something else comes out.
3. Keith needs to confirm the RT-900 port and protocol. Our data sheet doesn't give them, so the spec assumes Modbus for pricing.
4. LS-4 needs a site check before drawings. Section 13 of the spec lists nine open points, and most of the float levels in it are my starting values.
5. The 15 dB radio margin and the leaf and corn losses are my working figures. They can be changed in the workbook.

**Cheaper way to get amps:** one sensor around both pumps' leads, into the spare input, is about $313 a station at LS-2, LS-3 and LS-6. I found no record of us doing it, so it's only in the workbook notes. Ask Keith.

The spec has no prices in it, and our costs aren't in any of the three files. The sign-off lines on the spec are blank for you.

Files are in output/:
- LASSD_telemetry_report_Q-2614.docx
- LS-4_panel_specification_Q-2614.docx
- LASSD_calculations_Q-2614.xlsx
