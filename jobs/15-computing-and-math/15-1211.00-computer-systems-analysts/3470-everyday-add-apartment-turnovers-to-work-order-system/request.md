**From:** Wei Ross <wross@conventhillhousing.org>
**To:** Sara Reid <sreid@conventhillhousing.org>
**Cc:** Kai Jacobs
**Date:** Tue, Jan 13, 2026, 9:34 AM
**Subject:** Turnovers in WOTS

Hey Sara,

Doris and Jack want WOTS to handle apartment turnovers, not just repairs and PMs. Right now Doris runs them off a spreadsheet and emails each crew when it's their turn. She also keys the punch list and paint jobs in as repairs, so Jack's repair aging looks worse than it really is.

What we're after: somebody opens a turnover on an apartment, and the work orders go out by themselves, one step after another, as each gets closed. Nightly can do that, same as it does the PMs. Doris wrote up the steps and Jack's email says what he wants on Mondays. Her tracker comes in too, finished ones included.

Can you send me back:

- an upgrade script (SQL or Python, your call) that takes the current database to the new version and loads the tracker
- nightly.py and monday_report.py, updated
- README.txt, updated. Kai's building the turnover screen from it, so he needs to see the new tables and what the screen has to write
- the Monday report for 1/12 as .xlsx, run off an upgraded copy, so I can hold it up next to the one that went out yesterday

workorders.db is a copy from Monday morning, right after nightly ran. Doris isn't touching the tracker again until we've switched over, and she'll keep going by email till then. I'll back up the live one and run your upgrade Thursday night, so it should go through clean in one shot or not at all.

Other than Doris's turnover jobs coming out of the repairs, none of Jack's existing numbers should move.

Keep it to plain Python and openpyxl like the rest of it. Nothing fancy.

Thanks!
Wei
