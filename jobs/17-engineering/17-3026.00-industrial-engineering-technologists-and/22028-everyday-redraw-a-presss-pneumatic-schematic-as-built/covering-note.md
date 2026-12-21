Tamika,

HS2-P-001 Rev B is ready: one PDF with both 11 x 17 sheets, plus the DXF. Drawn is signed. Checked and Approved are blank, so it needs both before Russell sends it out Thursday.

**For Russell: trapped air after V1 is shut and locked**
- **Where:** Air stays in one place, between the clamp pilot check (POC1) and the cap end of CYL-1, at up to 45 psi. It is hatched on sheet 1.
- **When:** It happens only if V1 is shut, or air is lost, while the clamp is closed. The clamp then stays closed. At rest, as drawn, nothing is trapped.
- **Release:** Push the bleed button on POC1. SV1's hand override will not work, because that valve needs air to shift.
- **Dump valve:** One at the inlet will not release this air either. The controls shop should know that before they price it.
- **Crimp ram (not trapped air, but a hazard):** CYL-3 is mounted rod down and only air holds it up. It can drop when V1 is shut or the dump valve opens, so it should be blocked before anyone reaches in.

**Sheet 2 results**
- The machine cycle averages 4.32 s over 11 good cycles. I left out cycle 6, the E-stop.
- Cylinder air is 0.290 cu ft per cycle, or **2.32 SCFM at 480 brushes an hour**.

| Cylinder | psi | Force out, lbf | Force back, lbf | SCFM |
|---|---|---|---|---|
| CYL-1 clamp | 45 | 141 | 128 | 0.11 |
| CYL-2 push | 85 | 150 | 137 | 0.64 |
| CYL-3 crimp | 85 | 1,068 | 1,001 | 1.53 |
| CYL-4 eject | 85 | 32 (after spring) | 3 to 6 (spring only) | 0.04 |

**Please check**
- **R1 pressure:** It is drawn at 85 psi per Keith. Rev A says 80. If 85 is not what you want, the setting and the numbers above both change.
- **CYL-4 out time:** It has no switch and Keith did not time it. That stroke is a dashed line across the 0.50 s its solenoid is on.
- **SV1 at rest:** It stays in its last position, so I drew it with the clamp open, where the program leaves it at the end of a cycle.
- **Dates:** I used 07/13/26 for both Drawn and the Rev B line. Rev A's revision date matched its approval date, so change the Rev B date if you follow that practice.

In the DXF, both sheets are side by side in model space, with a layout tab for each.

Jonathan

Files are in output/:
- HS2-P-001_RevB.pdf
- HS2-P-001_RevB.dxf
