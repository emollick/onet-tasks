Judy, Timothy: the 3.4 test suite is ready, and rc2 does not pass it. 341 of 366 tests are green and 25 are red. The red tests come from four faults in `posting.py`, and I don't think rc2 should go to the yards.

| Fault in rc2 | Rule | `posting.py` line | Red tests |
|---|---|---|---|
| An exact half pound of percent deduction goes to the even number, not up. 38.5 lb comes off as 38, not 39. The tracker's own example (45.5 to 46) passes only because 46 is even. | R-07, YT-421 | 123 | 11 |
| The cash limit is checked after nickel rounding. Totals of $1,000.01 and $1,000.02 are paid in cash, and so are $100.01 and $100.02 with restricted material. | R-14 | 284 | 4 |
| Voiding a ticket with the same commodity on two lines takes only the last line off stock. Brunot ticket 004438 leaves 23,220 lb of HMS1 on hand that should be gone. | R-20 | 325 | 4 |
| Voiding a cash ticket puts the exact total back in the drawer, not the rounded payout, so the drawer ends up 1 or 2 cents off. | R-20, R-21 | 333 | 6 |

**Tracker:** YT-421 is marked Fixed and should be reopened. The other three faults are not in the tracker and need new numbers. The retests for the other eight fixed Posting bugs are all green.

**Brunot replay:** my expected figures differ from 3.3 on 25 of the 41 tickets. Each difference has its rule or bug number beside it in `brunot/expected_lines.csv`. The drawer should end at $3,746.10, assuming no top-ups; rc2 ends at $3,746.01.

**To run it:** `python run_tests.py FOLDER`, where FOLDER holds `posting.py` and `schema.sql`. rc3 needs no edits to the suite. It uses only the standard library, and I ran it on Python 3.11, 3.12 and 3.13 on Linux, not on Windows.

**How I checked the suite:** I corrected the four faults in a scratch copy and all 366 tests went green. I then broke that copy in 67 different ways, and each one turned at least one test red. Your `posting.py` is untouched.

**Please confirm, Judy:** the rules leave a few small points open, such as whether a void reason made only of tabs counts as blank (I said yes). My readings are listed in the README. There is no test for a truck tared after its ticket was opened, because R-05 does not say what should happen.

Files are in output/:
- yardticket_tests_3.4.zip
- run_rc2.txt
