Teresa,

Attached is RD_import_2026-02-13.xlsx, ready for Christian to load at 2:30. It has 10 new issues and 3 existing ones, and all 16 Fails are accounted for. Tabs and column names are unchanged. Nothing was rerun.

**For Ann's decision on the 24th**
- **N-01 (S1):** Two portal customers can buy the same hour and both get charged. It happened on 3 of 10 tries. The day view shows both bookings with no warning.
- **N-02 (S1):** Refunding a part cash, part card sale says complete, but no money goes back. It can't be redone. Austin's run sheet says the $48.00 went to the card, but his notes and the log show the gateway refused it.
- **RD-3240 (reopen):** The contract deposit fix works for one rink but not for two.
- **S2:**
  - N-03: series times are an hour late after Mar 8.
  - N-04: tax is charged before the discount. This is RD-2871 back again, so it's a new issue linked to that one.
  - N-05: the late fee is charged on cancellations made more than 48 hours ahead.
  - N-06: Front Desk can void invoices.

N-07 to N-09 are S3 and N-10 is S4. RD-3188 (Safari drag) and RD-3102 (export commas) get comments only. N-06 and N-10 are the two from Austin's notes that weren't on the run sheet.

**Not filed**
- **SCH-009:** The case is out of date with the release notes and needs its expected result changed.
- **INT-002:** The QA2 mail catcher was down, and the case passed on rerun.

**Please check these calls**
- **N-05 is S2** because the front desk could refund the rest. Staff get no prompt that the fee was wrong, so you could argue S1.
- **N-03 may be worse than it looks.** Austin fixed Mar 10 by hand, but the contract PDF he printed later still shows the wrong time. I asked Wei to check.
- **N-06 is one issue** covering both the role check and the missing void reason. Nobody tried the row menu as Manager or Admin. If it skips the reason for them too, that should be split out.

**Also for triage**
- The draft release notes describe RD-3240, RD-3144, RD-3158, RD-3161 and RD-3170 as working. In rc2 they don't fully work.
- RPT-009 was not run, and INT-008 was blocked because there is no card reader.
- N-01 and N-02 were not compared with 7.3.2, so we don't know if customers have these problems today.

Log times in the file are UTC. Because QA2 is being rebuilt, the steps tell developers to create new records.
