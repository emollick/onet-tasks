Diane,

I've built the model, filled in Schedule A with the priced equipment list, and written the four-page report. The quotation should change. The equipment we recommend costs **$11,291**, which is $3,473 more than the quotation and $709 under your limit.

| | Quotation | Recommended |
|---|---|---|
| Shipping, design cart (482 pieces, 6.23 ft/s): pieces read | 64.2% | 99.8% |
| Shipping, design carts at 99.5% or better | none | 93 in 100 |
| Pieces credited to the wrong lane, per cart | 135 | 0 |
| Soiled linen: pieces read | 32.8% at the scale | 99.98% at the sort belt |

**What changes**
- **Shipping:** each lane gets its own reader and four wider-beam antennas, with a screen between the lanes. The readers run in RF Mode 1, Session 2, and are started by your beams.
- **Pillowcases:** first shift must turn every other one, as second shift does now. Without that the design cart reads 97.2%.
- **Soiled linen:** the read point moves to the sort belt. The best the scale can do within your budget is 56.9%.

**What is not met:** condition 2.1 is not met on every shipping cart. Seven design carts in 100 fall short, most of them by one piece. Setting the posts 4 ft 6 in apart instead of 5 ft 7 in brings that to about 1 in 100 at no cost, if Pedro confirms the tug clears. The report also says what would meet the need outside section 5.

**Our errors:** the quoted power setting is over the US radio limit, and so was the May trial. The quotation also left out the power supply its setting needs.

**Before we order:** ask the board to approve the money on June 23. We will hold the order until four checks are done:
1. **Mode 1 read speed.** It is calculated, not measured. If it falls well short, the 99.8% does not hold.
2. **Full carts.** Five loads of about 480 pieces, run at tug speed. The heaviest trial load was 318.
3. **The reader's FCC approval.** We need to confirm how it counts antenna gain. If it goes against us, the setting drops and 54 carts in 100 pass, not 93.
4. **Pedro's site measurements.** These cover tug clearance, post and screen positions, and where full trucks wait near the sort belt.

Section 3 of the report gives Judy Stevens the reason for each item and, for the main ones, what happens without it. Tax, installation, beam wiring and software are not in the price.

To run the model, your staff change the cream cells in the input workbook and double-click `Run_model.bat`. It needs Python, which is free. The full list takes about 7 minutes. I tested the script but not the double-click file on a Windows computer.

RFID desk, Panhandle Scale & Controls

Files are in output/:
- RFID_model_report_26-0417.docx
- Schedule_A_cases.xlsx
- model/ (start with HOW_TO_RUN.txt)
