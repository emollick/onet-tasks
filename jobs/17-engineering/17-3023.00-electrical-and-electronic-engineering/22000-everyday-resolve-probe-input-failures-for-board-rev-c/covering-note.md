Hi Delia,

I've filled in the ECR on the form and built the analysis workbook with plots. There are two design faults, plus one bad resistor on one board. Both design faults can be fixed on the board, with no change to firmware 2.3, connectors or harnesses.

**What's wrong**
1. **Clamp leakage, all channels.** The clamps on the probe inputs (410-20518) leak when the control box is hot, so cold readings come out warm. At 60 °C box air, the error at -20 °C is +1.7 to +2.3 °C against a ±0.5 °C limit. When Willie lifted one clamp, that channel dropped to -0.05 °C.
2. **Barrel probe ground, CH3 and CH4.** These returns share copper with the 24 V load return. With all four loads on, the barrels read 1.2 to 1.4 °C low at 66 °C, against ±0.8 °C.
3. **One bad board, 0104 CH2.** R21 was hand-replaced from the lab drawer and works out to about 10.33 kΩ. Willie should measure it, fit the correct part and retest. The steps are in section 7.

**What changes on Rev C**
- D11, D21, D31 and D41 become 410-20771. The package is smaller, so Kwame needs a new land pattern.
- J6-2 and J6-4 move from PGND to AGND on their own copper run.
- Worst-case error is then 0.44 °C against 0.5, and 0.53 °C against 0.8. Parts cost drops about $0.26 per board.

**Brandon's 4.99k idea:** no. It barely changes the leakage error (2.0 to 1.9 °C). With firmware 2.3 locked, every reading would be at least 11 °C low. It also breaks the self-heating limit.

**Before Thursday**
- **Hold the board order.** The change board meets before Willie's chamber time on Monday 23 March. I wrote the ECR so layout starts on approval, but the Rev C boards aren't ordered until his cut-and-jumper tests and the layout review pass. A sketch for him is included.
- **Hot with loads on was never tested.** I calculated that case for Rev B and added it to Willie's tests.
- **Door switch inputs D51 and D52 use the same leaky clamp.** I didn't have sheet 5, so I left them unchanged and listed them as an open item. Someone should check them.

I put Lars as originator and 18 March as the submission date; change these if they're wrong. The ECR number and approvals are blank for Judith.

Files are in output/:
- ECR_MCB-4410_RevB_to_RevC_probe_inputs.docx
- MCB-4410_RevC_probe_input_analysis.xlsx
