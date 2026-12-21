**#web-ops-release** | Tuesday, January 20, 2026

**Stephanie Hansen** 8:12 AM
@Madison Henry I need the Release Test Record for portal 26.1 from you today. David ran the full suite in preprod Saturday night. His raw output, his run log, the standard, the blank form and the 25.4 record are in the folder.

**David Austin** 8:15 AM
Raw files are exactly as the tools wrote them. First load attempt died on a full disk and JMeter appended the second one to the same file. The log has the times.

**Stephanie Hansen** 8:21 AM
What I expect:
- All five sheets of the blank form completed. Do not type over the 25.4 record.
- Every line has a result and its evidence. No blank lines, no "see file".
- WEB-STD-014 rev 6 applied as written. If a number misses the limit, it misses.
- Performance figures worked from the .jtl, not estimated.
- Findings log complete, including what comes forward from 25.4.

**Ruben Crawford** 8:26 AM
CAB is tomorrow at 10:00. I read the gate result and the basis out loud, so write the basis for people who have not seen the test data. Keep it under 150 words. No fixes or suggestions in it. Development gets the findings log separately and will work those out.

**Stephanie Hansen** 8:29 AM
One file, `Release_Test_Record_26.1.xlsx`. Sign the "Prepared by" line and leave the other two for Ruben and me. I want it by 4:00 so I can check it tonight.
