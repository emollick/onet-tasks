Emeka, congratulations! The test report (four pages), the test log and the test scripts are ready for Arthur by 10:00 on Wednesday the 11th.

**rc2 should not go live. I recommend option C, with cutover on Saturday 11 April on a corrected build, rc3.**

- **Faults:** seven new faults put money, weight or payee wrong while the run says OK. Two have a work-around I ran and saw work. Five have none, so Ruth's release rule stops rc2. Over the eleven nights:
  - $520,389 of catch never loaded.
  - $247,847 went to the owner, not the lender, on one boat.
  - A late agreement worth $124,830 was dropped without a word.
- **Option B:** Arthur will ask, so I ran it. It fails on any date, because 2.6.4 can't read a migrated warehouse. On the first night it skipped 102 of 175 ticket rows ($1.10 million) and reported OK.
- **Why 11 April:** on Dmitri's own timings, rc3 arrives on 19 March and full testing ends on the 24th. That misses the 21 March window, and then the freeze starts.

**Needs action this week**
- **By noon on Friday the 13th:** Jonathan needs the request to keep LL-APP02 to 30 April ($11,400). Without it nothing can run the nightly load from 31 March. The cutover plan doesn't mention this.
- **Also by Friday:** Linda needs to know that 25 March is keyed by hand. So far that is $147,115 net across 111 boats, listed boat by boat in the log.

**Other things I found**
- **2.6.4 is losing settlement charges now.** About every second night it drops the last adjustment of the night before. Four are known ($47,569), and the run log points to 27 more since 5 January. Settlement should check the ledger before the 25th.
- **The runbook can't be signed off as written.** Its way back to 2.6.4 loses data, and no usable backup is taken. Janice's R-114 report must also change the same evening, or it reads $3.39 million too high. A suggested runbook is in the log.

**Assumptions and limits**
- I assumed Dmitri can agree the fix list on the 12th and that none of the five late agreements has been keyed yet.
- Production speed is untested and has to be timed on rc3.
- rc2 is untouched. I tried the suggested fixes only on a private copy, which is not in the zip.

For Pedro: unzip and run `python run_all.py`, which takes about a minute. Add `--build` for the next version, and `--views` for Janice's report change.

Files are in /work/output:
- Longline_3.0_rc2_Test_Report.docx
- Longline_3.0_rc2_Test_Log.xlsx
- Longline_UAT_scripts.zip
