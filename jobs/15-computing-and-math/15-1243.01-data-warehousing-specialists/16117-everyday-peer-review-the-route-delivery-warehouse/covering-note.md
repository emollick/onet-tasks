Hi Layla,

The review record for R26-09B is filled in. The decision is **Rework and re-review**, with 9 Critical, 11 Major and 2 Minor findings.

**TC-07:** Yuki's 6 lines do matter, and the test is a Fail. It isn't timing. Those lines have items that aren't in the item master, and the load drops them when it should use ItemKey -1. Production stage has 22 lines like that. Finding 13 covers the test and finding 6 the fix.

**The two most serious findings**
- **Ticket lines are joined without the plant (finding 5).** Houston and Corpus Christi share 4,912 ticket numbers, so those tickets would pick up each other's lines. Testing used Houston data only, so it couldn't show this.
- **The view bills $0.00 for practically every site (finding 9).** The loss percentage is calculated with whole-number division. In Yuki's own evidence, 6 of the 8 sites shown should be billed, $4,911.82 in total.

**For Abebe:** every code fix has its line numbers and replacement SQL. Findings 1 and 2 are one edit. Findings 3 and 7 must go in together, and finding 8 needs the SQL from finding 4. None of the SQL has been run on SQL Server, so please treat it as untested until DEV is back.

**The 26th is at risk.** The code fixes are short, but Beaumont and Corpus Christi data has to be loaded to DEV and every test run again. To leave a day for the re-review, the package would need to be back by Thursday the 24th. Please let Kelly know.

**A question for Beatriz and Kelly, not a finding:** the spec doesn't say what happens when a missing item is keyed later. Its lines stay at ItemKey -1 with no loss value unless the ticket is touched again, so that loss is never billed. Is that acceptable?

**Still blank:** date reviewed, hours spent and reviewer sign-off are for Priya to complete, and Kelly's line is for Kelly. The two author columns are empty, as you asked. I couldn't check whether PR-2026-031 is already taken.

The file is `output/PR-2026-031_Peer_Review_Record.xlsx`.
