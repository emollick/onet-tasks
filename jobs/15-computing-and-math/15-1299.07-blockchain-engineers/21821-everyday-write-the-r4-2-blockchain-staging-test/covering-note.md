Hi Natalie,

The R4.2 test report and its results workbook are ready for your review on Monday. My recommendation is **go with conditions**. Every Must is met, one Should is missed, and three security findings are open: one High, one Medium and one Low.

**Charlotte's question:** yes, the ledger will cope once Sligo Ridge and Bodcau join. It kept up at 30 transactions a second, three times the peak we expect with them on board. The first page says this in plain terms. R4.2's ceiling is about 9% lower than R4.1's, because creating a ticket now stores more.

**Conditions before October 24:**
1. **Open port on rpc-02 (High).** Port 8546 answers from the partner VPN with no token and allows admin commands.
2. **rpc-02 staging certificate (Medium).** It expires November 9. Production certificates are fine.
3. **Restart after losing two validators (the missed Should).** The next block took 133 seconds against a limit of 60. Nothing was lost. My explanation fits the timing exactly, but I haven't checked it against the node logs. The proposed fix, restarting all validators together, is untested.

The Low finding is the val-03 metrics port, still open from R4.1. It doesn't hold up the cut-over.

**Before this goes to Opal:**
- **Can Hassan check port 8546 on the production gateways now?** The test files only cover staging. The setting came from an August ticket map trial marked "gpeters", so Gabriel may know whether it is still needed.
- **Are you comfortable sending members a report that names an open port?** I set that fix for Monday the 19th so it can be closed before Tuesday's packet.
- **Do the owners and dates work?** They are my proposals; Hassan and Grace haven't confirmed them.

**Worth knowing:**
- I used L4R for 30 TPS and left out L4, as Hassan's notes say. The soak totals also come from his notes, because the per-transaction file wasn't kept.
- Memory growth on rpc-02 was 8.9% against a 10% limit. It passes, but should be watched after cut-over.
- The report is marked as a draft for your approval, so that line needs changing once you sign off.

Files are in output/:
- RTL-TR-042_R4.2_test_report.docx
- RTL-TR-042_results.xlsx
