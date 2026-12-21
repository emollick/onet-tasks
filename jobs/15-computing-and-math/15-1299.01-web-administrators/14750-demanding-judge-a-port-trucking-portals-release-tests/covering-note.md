Diana, the test report (Word, four pages) and the results workbook (Excel) are ready.

**The answer for George is no, we can't go on the 26th.** The earliest date is Sunday 3 May, approved at the 30 April board.

- **Where we stand:** our verdicts are 7 Pass, 10 Fail and 3 Not proven. Of the 14 gate checks, 9 failed and 2 aren't settled. Randy's sheet had 19 passes, and we agree with 7 of them.
- **Why fixes alone won't save the 26th:** the remaining gate tests need 310 minutes with TOS running. Wednesday has 240, because TOS goes down at 22:00.
- **What 3 May costs:** Monique's email matters here. Tidewater switches off the card service our current portal uses at 23:59 on 30 April. The portal then can't take cards on Friday 1 and Saturday 2 May, about 405 payments worth $57,510. They move to ACH or the cashier windows, or wait. Slipping to 10 May makes it about 2,050 payments worth $291,100.
- **Worst finding:** one trucking company was shown another's account statement. Bookings also go missing, double up or land on the wrong day in TOS.

**Needed from people:**
1. **You:** keep the 28 April test night. Please also name two people to run the tests now Randy has gone, and ask Abebe for a reserve night in the week of 4 May.
2. **Kevin:** hold the 26 April notices and move the gate leads to 3 May, provisionally.
3. **Piotr:** have the fixes in UAT by 17:00 Wednesday. Lists 1 to 4 in the workbook give him and Abebe the individual wrong records.
4. **Abebe:** correct the TOS test clock, which runs 19 seconds slow, and tell us what error E17 means. He and Piotr should also look at posting time together, because TOS only collects bookings once a minute.
5. **Monique:** get the card outage notice out by Tuesday 28 April.

**3 May is tight.** If Wednesday is lost, a gate check still fails after the 28th, or a single test payment fails, the date becomes 10 May.

**Please check these before it goes to George:**
- I made three judgment calls, on PERF-04, SEC-03 and SEC-06. The reasons are in the report's assumptions.
- The 108-second booking wait is an estimate.
- The payment results rest on Randy's own list, because there was no raw file to check them against.

Files are in output/:
- HarborSlot_7.0_UAT_Test_Report.docx
- HarborSlot_7.0_UAT_Results_Workbook.xlsx
