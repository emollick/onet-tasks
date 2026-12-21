**Rate Quote regression sync, Tuesday, September 15, 2026**
Notes by Priya Weber (priya.weber@fortindustryfreight.com)
There: Priya, Ruben Jackson, Elijah Santos, Ann Salazar

Thanks, everyone, for a quick and cheerful half hour.

- Elijah's 26.9 build went onto QA yesterday. It goes to production Sunday, September 27.
- The nightly went red as expected: 45 failed, 2 passed, 3 skipped. The service is fine. Our scripts are still written for 26.6, and some of the dates in them have gone by.
- Ann confirmed the 500-L tariff extract is final.
- Elijah kindly made us a local build, so nobody has to queue for QA.

**Action item (you, please, by Friday the 18th)**

Bring the Rate Quote & Pickup regression suite up to date for 26.9, so we can put it back on the nightly and trust it.

- Update the four files we have: `conftest.py`, `test_quotes.py`, `test_pickups.py` and `quote_cases.csv`. Keep the names and layout, since the nightly job picks them up as they are.
- Take expected prices from the tariff, not from whatever the service answers. That's how we'd catch a bad rate.
- Where 26.9 brings in a rule no script covers yet, add a test in the same style.
- Please sort out the dates so we aren't bumping them by hand every month.
- It should run clean against the local build with plain `pytest`.

Ruben will review and merge. He'd like a short `CHANGES.md` with it: what was updated, retired, added or left on hold, and the ticket behind each. A page or so is plenty.

So, back to Ruben and me: the four updated files plus `CHANGES.md`.

Everything is in the folder: the current suite, Elijah's release notes and API spec, Ann's tariff workbook and the local build. Thank you for taking this one. I know it's a fiddly release, and I'm really glad it's with you!

Priya
