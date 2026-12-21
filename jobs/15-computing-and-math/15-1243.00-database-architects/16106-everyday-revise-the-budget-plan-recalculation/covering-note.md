**Subject: CR-2026-041: deployment script and test results**

Dear Ms. Li,

Both files are ready: the deployment script for Mr. Berry, and the 2026 list for the branch managers to check.

**Please act on this first.** Ask Mr. Berry to keep the nightly job BUDGET_RECALC switched off in production until the new script is in. The old function still clears approved reviews. When I ran it on the test copy, it wiped both approvals already on file. If the job has run since June 5, please check that those approvals are still there.

**The list**

There are 55 accounts:

| Branch | Approved | Held | Pending | Total |
|---|---|---|---|---|
| Bangor | 1 | 10 | 14 | 25 |
| Dover-Foxcroft | 0 | 5 | 12 | 17 |
| Millinocket | 1 | 3 | 9 | 13 |

Of the 18 held accounts:
- 11 are held for a change of more than 25 percent.
- 3 are held for estimated gallons.
- 2 are held for a balance over $750.
- 1 is held for a credit.
- 1 is held because it has no automatic-delivery tank.

**Points for the branch managers**

- **B2-025197 (Bangor, approved at $240):** this review was approved on May 27 using the April 30 balance. The rules would now give $250. I left it as approved, as rule 6.2 requires.
- **M3-025250 (Millinocket, approved at $285):** this one also used the April balance, but the payment comes out the same.
- **D5-025384 (Dover-Foxcroft):** the unapproved review keyed at $290 is replaced by a calculated $220.
- **B1-025433 (Bangor):** the unapproved review keyed at $210 is removed, because the plan is cancelled.
- **B3-020513 and B4-024489 (Bangor):** each has a correction ticket of +22.5 gallons (885479 and 885552), but the table notes say corrections are negative. I counted them as recorded. If the sign is wrong, the payments fall from $330 to $315 and from $450 to $435.

**Testing**

- The function reproduces the worked example in section 7 of the rules. A separate calculation written from the rules matched all 55 accounts.
- On a made-up database of about 9,400 accounts and 6.2 million tickets, a full run took about 2 seconds. Your server will differ, so Mr. Berry should time a full run in test.
- Account previews, the four error messages, repeat runs and an approval made during a run all behaved as his note asks.

**Where the rules left room, I assumed**

- The 25 percent test uses the change as shown, to one decimal. No account here is affected.
- Corrections that cancel out all of a tank's deliveries count as "no gallons delivered". No account here is affected.
- From next season, a customer moving from a $0 payment to any payment shows as 100 percent and is held.

**Questions**

1. Will pending reviews be marked approved when the letters print on June 22? Only approved reviews are locked. A later nightly run could change a pending figure already mailed if a ticket or balance is corrected. Otherwise, please stop the nightly job that day.
2. Whose name should go in the script's history? Your standard asks for a person. I entered "Norumbega" dated June 12, so please have it completed before the script is archived.

For Mr. Berry: the script replaces the function but does not run it. The steps for backing it out are at the top of the file.

Files are in output/:
- CR-2026-041_budget_plan_recalc.sql
- CR-2026-041_test_results.csv
