Svetlana,

The memo for Jose (three pages) and the workbook for Dmitri are ready. The workbook gives every test with the runs and builds behind it.

1. **Better or worse:** worse. On the same 128 checks, PoolLine averaged about two failures every five nights from September to January. It has averaged six a night since July. Our monthly reports climbed to 100 percent because of how we counted: we left out "parked" tests, and since April we counted a pass on a retry as a pass.

2. **Whose fault:** 39 tests failed on three or more nights. 17 were PoolLine, 9 were the test and 13 were our bench. The 17 come down to 15 faults: eight open, six fixed, and one with a fix not yet proven. The builds they came in with are in the workbook, as ranges where that is all the record supports.

3. **Closed defects:** of 18 closed against nightly tests, the record backs eight, backs three in part and does not back seven. Some of those closures were ours.

4. **Releases:** 7.2 as it stands carries eight known faults. The memo has the table from 6.8.0 on.

5. **Heading for failure:** the month close. It has slowed in four steps, and our faster bench hides it. I estimate 14 minutes on an older server, about twice last September's time, but nobody has timed it there yet.

**The three fixes I would make:** the deductions cap, the 1099 totals, and the lab value that comes in blank. No co-op has any of these today, and 7.2 would give them all three. The cap was fixed in 7.1.1, but the fix never went into 7.2.

**You would be living with** five faults co-ops already have, plus the double-posting fix that is not yet proven.

Two things should not wait for 7.2:
- **Before November 30,** tell all 21 co-ops to finish posting settlements by 7 pm Eastern on the last day of the month. Anything later goes into the next month's pool.
- **Go back to Co-ops 06, 07 and 15.** Their complaints fit faults in our record. The match is on symptom and date, which is not proof.

**What I can't tell you:**
- How large any error is, because we did not keep the figures.
- Whether 7.1 or 7.2 is sound on SQL Server 2016, which 14 co-ops run. We have tested nothing on it since April 26. I propose running 7.2 on the old bench before it ships.

**One decision for you:** do you want the month-end fault fixed in 7.2 as well? I put it fourth because the notice avoids it. If you want it in, give up the 1099 fix, and tell co-ops not to print 1099s from 7.2 until a January patch.

Ethan

Files are in output/:
- PoolLine_memo.docx
- PoolLine_test_evidence.xlsx
