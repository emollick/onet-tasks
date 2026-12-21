**#yardticket-release** · Thursday, May 14, 2026

**Judy Thomas** 8:52 AM
Sara, 3.4.0-rc2 of the posting engine is in the folder. I need the automated test suite for it. We have never had one and I am not shipping 3.4 to the yards without it.

**Judy Thomas** 8:55 AM
What it has to cover:
1. Every rule in the 3.4 rules document, R-01 to R-21. Where a rule has a limit, test both sides of it.
2. Every refusal code, and proof that the refusal changed nothing in the database.
3. What posting and voiding write to each table.
4. A retest for every Posting bug marked Fixed in the tracker export. Test the rule behind the bug, not only the example in the steps.
5. The 41 Brunot tickets from 3.3, replayed in order in one database and checked line by line, with drawer and inventory checked at the end. The rules document wins over the 3.3 figures. Where your expected figure differs from 3.3, put the rule or bug number beside it.

**Timothy Wallace** 9:03 AM
Standard library only please, so unittest. The build PC is offline. And let me point it at another folder that has posting.py and schema.sql, because rc3 will go through the same suite with no edits.

**Judy Thomas** 9:07 AM
Yes. Also:
- One command runs everything.
- Each test has the rule or bug number in its name.
- Each test stands alone on a fresh database loaded from seed_yard.sql.
- Expected values are worked out from the rules, never copied from what the build returns.
- A failure message says what was expected and what came back, so Timothy can work from it without asking you.

**Judy Thomas** 9:10 AM
If rc2 gets something wrong, that test stays red. No skips, no expected failures, and do not touch posting.py.

**Judy Thomas** 9:12 AM
By Monday noon: `yardticket_tests_3.4.zip` with the suite and a short README on how to run it, and `run_rc2.txt`, the full output of your run against rc2.
