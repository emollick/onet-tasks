Priya, Ruben,

The Rate Quote & Pickup suite is updated for 26.9. With Elijah's local build running, plain `pytest` gives **89 passed, 1 skipped**. I had no access to QA, so please do one run there before it goes back on the nightly.

- **Prices:** I worked out every expected price from Ann's tariff workbook, separately from the service, then compared the two. They agree.
- **Same freight, new classes:** I kept the weights and dimensions of the existing cases. Density rating moves 14 of the 25 remaining cases to a different class; Q-001, for example, goes from 70 to 92.5.
- **Dates:** They are now worked out from today, so there is nothing to bump. I ran the suite on simulated dates, including weekends, New Year and a leap day, and it passed each time.
- **On hold:** Only the second-cancel test (RQ-2240) is still skipped, until 26.11. The two RQ-2188 cases are back on and pass.
- **Does it catch mistakes?** I put about 40 deliberate faults into a copy of the local build, such as old fees, a wrong rate and shifted limits. The suite failed on every one.

**Before you merge**
1. **Rate coverage is partial.** The nightly prices about 30 of the 260 tariff rates, so a wrong rate elsewhere would not show. I checked all 260 once on the local build and they match the workbook.
2. **CSV columns changed.** `class` is gone because 26.9 refuses it. `exp_class`, `exp_break` and `exp_deficit` are new, and `exp_accessorial` now lists each charge. File names and layout are the same.
3. **The history line in `conftest.py` has no name or exact date.** Please fill those in.

**Question for Elijah**
- Which error should a quote get when the origin or destination has no postal code? The service answers LANE_NOT_SERVED, but the notes and spec point to FIELD_REQUIRED. It has no ticket, and I added no test for it.

`CHANGES.md` lists what was updated, retired, added and held, with the ticket for each.

Files are in output/:
- conftest.py
- test_quotes.py
- test_pickups.py
- quote_cases.csv
- CHANGES.md
