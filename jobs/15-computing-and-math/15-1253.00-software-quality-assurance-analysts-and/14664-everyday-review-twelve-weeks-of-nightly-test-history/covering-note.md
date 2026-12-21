Christine, I've finished the analysis workbook and the two-page Word readout for Lawrence.

**What the history says:** flaky tests are part of the red, but the bigger part is us breaking things. 47 of 56 valid nights were red, and 38 of those would still have been red without a single flaky test.

| Reason | Red nights it was in | Only reason |
|---|---|---|
| We broke something | 32 | 15 |
| Flaky tests | 22 | 9 |
| QA2 | 13 | 5 |

It is getting worse: 84% of nights were red, against 44% last quarter. Flaky failures per night went down, though.

**Before Tuesday at 10**
- **Martha:** autopay enrolment (PORT-627) has failed every night since Nov 19 and has no ticket. It looks like the old portal flake, but the error is different. The readout says there is no ticket, so she should hear it from you first. Draft ticket text is in the workbook.
- **Liam:** the billing journal ticket, HCIS-4527, is still unassigned. The readout cites his Nov 13 note that he'd look after the stormwater work.
- **Shirley:** batch tests have timed out every Friday since the QA2 backup moved to 9:45 PM. The timing fits exactly, but nobody has confirmed it.
- **Nights since Dec 4:** the results stop there. Please check this week's runs before anyone says "still failing."

**Please check these calls**
- **First-try pass rate:** I used 97.2%, which leaves out the two partial outages. Counting them gives 96.8%. The wiki doesn't say how earlier quarters did it.
- **BILL-231, wrong month at month end:** I counted it as environment because QA2 runs on UTC. If production does too, it is a product bug and real reads may be affected. Liam should check before Dec 31.
- **Six portal tests:** I counted them as flaky, though a deliberate change on Oct 13 set them off.
- **Quarantine:** three tests meet the wiki rule: PORT-611 and PORT-614 (Martha), and SVC-409 (Jerry). Each lead has to agree.

The January list is ordered by how many red nights each fix would remove. Nothing in the files shows effort, so the leads need to size the work.

Files are in output/:
- Nightly_history_review_2026-09-14_to_12-04.xlsx
- Nightly_readout_for_Lawrence_2026-12-15.docx
