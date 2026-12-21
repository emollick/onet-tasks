Timothy,

The test workbook, the procedure (four pages) and the one-page cover note are done. I haven't run anything on staging.

**Get these to Randy this week.** I checked his settings file against the rules, and three settings are wrong. If they aren't fixed first, three cases will fail on the 29th.
- **Early-order discount:** it shuts off at 6:59 pm on January 31, not 11:59. This is the same fault the Bangor customer called about last January.
- **Wednesday noon cutoff:** it becomes 1:00 pm once the clocks change on March 14. It needs fixing before the 29th, because a code fix made that day would come too late to re-check.
- **Two-box orders:** the card can only be charged once, so the second box would ship unpaid.

**The question that worries me most:** how long does Harborline hold a card authorization? A January order for a May box gets charged four months later. If the hold runs out first, we ship and can't collect. We can't test that on staging, and I wouldn't open until Randy has the answer.

**The 29th**
- It fits Luz's and Deepa's hours, with under half an hour to spare for each of them in the morning. Luz has an hour for re-checks after 2:15.
- Every order has to be placed before noon. Once the site's clock moves, new orders get stuck.
- Staging now sends real e-mail, so the cases use only our test addresses, never a customer's account.

**The old checklist and the trouble log**
- Of the 38 old cases, 3 stay as they are, 32 change and 3 drop. There are 14 new ones; one of them, potatoes closing in June, waits for the next release.
- The log has 24 real faults in taking orders, and only 6 were closed as "Site bug". Each one is matched to a case, along with five faults on other pages.

**Please check two things I wrote myself:** the list of what stops the release, and what the order e-mail must say. The rules only cover the ship week in the e-mail.

The cover note has the questions for Brian and Michael, two more for you, and what won't be tested by the 4th.

Files are in output/:
- order-site-27.1-test-workbook.xlsx
- order-site-test-procedure.docx
- cover-note-to-timothy.docx
