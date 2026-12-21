Katherine,

The review is done and the outcome is **Approved with changes**. Bradley can start Monday, building from v0.4.

v0.3 had serious problems. Run as written on Abebe's August extract, it gets 15 of the 16 facility-level counts wrong and 12 of the 16 statuses. I logged 31 findings: 19 Blockers, 8 Majors and 4 Minors. Every Blocker and Major is fixed in the document, including the BRD v1.1 changes.

**August results:** table 11.2 is filled in from the corrected SQL. All 24 rows match the manual scorecards on counts, percentages, targets and status.

**What I tested:** I ran the SQL on Postgres with Snowflake's functions emulated, so Bradley should expect a first check in Snowflake. The DAX, the refresh timing and the Power BI access roles have not been run. Section 11.3 has tests for them.

**Decision for Christine, before go-live:** should past months show the figures clients were sent, or figures rebuilt from the EDW?
- The EDW doesn't keep the month-end position, so the two can differ. For example, Pinecrest's August fill rate could move from 98.3% (Missed) to 99.8% (Met) if its open orders later ship in full.
- The design uses rebuilt figures until she decides, and the build is the same either way.
- If the report isn't live by October 2, please ask Abebe to save the September close data that morning. Otherwise September has the same problem.

**Please confirm two assumptions:**
- BI enters the business day 2 dates once a year, because the EDW has no business calendar.
- A facility stays on a client's scorecard, showing "n/a", for 12 months after its last activity there.

**For you to fill in:** I left the reviewer name and sign-off blank in both files. I dated the review September 18, the ticket's due date.

The changes are Word tracked changes, with comments pointing to the log numbers. Bradley should switch to No Markup before copying code.

Files are in output/:
- TDD-0417_Client_SLA_Scorecard_v0.4.docx
- TDR_review_log_TDD-0417_v0.3.xlsx
