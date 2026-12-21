Hi Pam,

The workbook and the two-page memo are done. **My call is no-go on 26.2 as it stands, but we can still make July 1.** Two faults have to be fixed first, for the June 20-21 window, and the time-of-use rate should stay switched off until July 18-19.

Of the 498 test bills, 174 pass and 324 fail. Four faults explain every failure:

| Fault | Customers | Rough money |
|---|---|---|
| June 30 is billed at the July prices | 681,540, once each | $280,000 overcharged |
| Net energy credits are used newest first, so older ones expire | up to 14,860 | $160,000 lost at each summer month-end |
| Time-of-use: July 3 is loaded as a holiday | 3,412 | $3,300 undercharged |
| Time-of-use: the clock doesn't go back in November | 3,412 | $6,900 undercharged |

**Before you read them:**
- **Christina's report shows 43 failures, not 324.** Its calculator used the proposed prices, allowed a tolerance and took the time-of-use hours from CBS itself. You may want a word with her before Thursday. My method matches all 354 of the non-time-of-use bills from 26.1 to the cent.
- **The Rate M demand floor is unproven.** The deck was built for the proposed 80%, so no account falls below the approved 60%. I've asked for extra tests on May 22 and 26.
- **The schedule is tight.** There are three spare working days and no time for a second round of testing. Missing June 20-21 means about $1.6 million that we can't bill later.
- **The net energy fault came from a speed-up that isn't in the change request.** Igor should expect questions about it.

**What I assumed:**
- July 3 is an ordinary weekday under the tariff's holiday list. The list wasn't in the folder, so Soo-ah should confirm. If I'm wrong, the 48 July time-of-use failures go away, but the recommendation doesn't change.
- A wrong credit balance counts as a fail even when the bill total is right. That applies to 14 bills.
- The dollar figures are estimates from average use and the test accounts.

**One judgment you may want to weigh in on:** the time-of-use rate could go live July 1 with only the holiday fixed. I advise against it because too much of it is untested. Waiting costs those customers about $18 each in July, and someone needs to write to them.

Judy's team can type any Test ID into the "Look up a bill" tab to see how that bill was worked out.

Files are in output/:
- CBS_26.2_test_results.xlsx
- CBS_26.2_change_board_memo.docx

Andre
