Jeanette,

RCV210 is charted and coded, and it ran on the 06/09 file. The scale file balanced to its trailer and the counts are in balance. Net pay is **$369,583.15 on 150 tickets**. Edward hasn't tied the dollars to his hand figures yet.

**Hold the settlement.** The run ended with return code 4, and the spec has Operations release the settlement on a 4. Please have Olivia keep GRSETTLE away from AP until Edward signs off.

| 06/09 run | Count |
|---|---|
| Detail records read | 176 |
| Superseded | 12 |
| Voided | 3 |
| Rejected | 11 |
| Accepted | 150 (3 with the over-legal-weight warning) |

**For Edward**
- Contracts 26-0111 and 26-0160 filled during the day. The loads that crossed the line, tickets 2031904 and 1048250, are split between base and overage.
- 26-0126 was already full, so all of its tickets are at the overage price.

**For Alejandra**
- **Missing ticket numbers:** 1048231, 2031884 and 3017420, one per scale house, are not in the file at all. The trailer still balances, so the program can't catch this. Someone should ask the scale houses.
- **Likely keying errors:**
  - 3017430 has grower 10346; contract 26-0190 belongs to 10364.
  - 1048268 has contract 26-0180; its block matches tickets on 26-0108.
  - 1048233 is a CJ load on a CP contract; that grower's CJ contract is 26-0197.
- **Prior-day ticket:** 3017402 weighed in at 05:47 on 06/09, before the day started. It goes through Grower Accounting by hand.

**Where the spec was silent, I assumed:**
- A bad line in the contract extract or RCV210.ini stops the run with code 16.
- So does a ticket whose number, revision or type can't be read.
- Acreage contracts print NONE for the overage price on the register.

**Before Monday**
- There are 12 charts on 11 x 17. Print them at full size, because letter would shrink the type below the 8-point minimum.
- The box numbers on the charts and in the program match, ready for Winona's check.
- I also tested a short file, a wrong trailer count, a missing trailer, a missing file and a rain day. The bad files stopped with code 16 and wrote nothing. The rain day printed zero totals.
- The PRINTED date on both reports shows 12/11/2026 because that is this machine's clock. The receiving date is correct, and a rerun on the job server will print the right one.

Everything is in output/:
- RCV210_flowcharts.pdf
- RCV210.py
- GRSETTLE_20260609.DAT
- RCV210-1_20260609.txt
- RCV210-2_20260609.txt
