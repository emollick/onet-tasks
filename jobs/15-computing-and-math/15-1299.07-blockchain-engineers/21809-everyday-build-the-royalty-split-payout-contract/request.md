**From:** Oscar Richards
**To:** Willie Novak
**Date:** Tuesday, September 15, 2026, 8:12 AM
**Subject:** FW: August parallel run through SplitPayout

Willie,

This is yours. By noon Monday, September 21, I want three files:

1. **SplitPayout.sol**: the complete contract, built to CTD-REQ-031 v1.2. It goes to the outside auditors on the 28th, so no stubs and no TODOs.
2. **SplitPayout.t.sol**: the Foundry tests. They must cover every numbered requirement, reproduce the four worked examples to the base unit, and run Kathleen's August set end to end. If the tests read a fixture file, include it.
3. **SplitPayout_August_results.xlsx**: what Kathleen asks for below.

PayeeRegistry is live and is not changing. Build to it as it stands. The house rules apply as written. Where the requirements leave a design choice open, make it and record it in the NatSpec. I don't want a separate memo.

Oscar

---

**From:** Kathleen Gray
**To:** Oscar Richards
**Cc:** Peter Brown, Alexis George
**Date:** Monday, September 14, 2026, 4:47 PM
**Subject:** August parallel run through SplitPayout

Oscar,

The August set is attached: 32 lines, 18 payees, gross 13,701.325623 USDC. Use the split sheets, registry records, advances and holds exactly as they stand in the workbook.

I need an Excel workbook with two sheets:

- **By payee.** All 18, one row each: gross share, recouped, withheld, payable, and advance balance after the statement. Show parked money on its own row, and tie the total to the control gross.
- **By line.** The same breakdown for each payee on each statement line, so that Peter can trace any difference from the ACH run himself.

Six decimals throughout. Nothing rounded to cents.

Kathleen Gray
Director, Royalty Operations
Crosstimber Media Services, Inc., Dallas, TX
kathleen.gray@crosstimbermedia.com
