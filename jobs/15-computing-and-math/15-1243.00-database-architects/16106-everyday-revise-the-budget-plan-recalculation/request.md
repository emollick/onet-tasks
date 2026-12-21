**From:** Kavita Li, Director of Customer Accounts, Sebec Valley Oil & Propane Co.
**To:** Database Services, Norumbega Systems Group, Bangor (database.services@norumbegasystems.com)
**Cc:** Debra Yoshida, Norumbega Systems Group; Richard Berry, Sebec Valley
**Date:** Tuesday, June 9, 2026
**Subject:** CR-2026-041: budget plan recalculation function for the 2026-27 season

Good morning,

Under our support agreement, I am writing to request a revision to the database function that recalculates our customers' budget plan payments each June, fuelops.budget_plan_recalc.

Our rules have changed considerably for the coming season, and the approved rules are attached. The function has had only its prices updated for several years. It also clears reviews our branches have already approved, which caused some embarrassment with customers last June, and it has become too slow for the Budget Review screen. Mr. Berry's note sets out what the screen and the nightly job expect, including two new options for looking at a single account.

Please provide the following:

1. The deployment script for the revised function, CR-2026-041_budget_plan_recalc.sql, ready for Mr. Berry to run in test and then in production. It should meet our change standard.
2. The list the function returns for plan year 2026, all branches, when run against the attached test copy, as CR-2026-041_test_results.csv with a header row. The branch managers will check it against their own figures before we approve the change.

Attached are the table definitions, the current function, the test data, the 2026-27 rules, Mr. Berry's interface note and our change standard. The database is PostgreSQL 16.

We would be grateful to have both files by the end of the day on Friday, June 12. Customer letters are to be printed on June 22, and the first payment falls due on July 15.

Thank you for your assistance.

Yours sincerely,

Kavita Li
Director of Customer Accounts
Sebec Valley Oil & Propane Co.
Dover-Foxcroft, Maine
