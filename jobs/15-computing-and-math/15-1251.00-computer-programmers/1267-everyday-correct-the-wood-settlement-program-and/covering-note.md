Denise,

The corrected program, version 3.1, is attached with both weeks' registers and statements, the new advances.csv and the make-up list. Luna's November 7 settlement matches your hand sheet on all 26 loads, 13,599.36. Your other "Correct" figures match too, except the 108,736.26 in item 2. That was the issued column, and the correct gross for the week is 113,909.19.

**Make-up checks for November 7 come to 11,689.06.** Ten payees are owed, two have no difference, and nobody was overpaid. The largest was not on your list: Bailey Family Trust is owed 5,359.62. Their advance was paid back by the week ending October 3, and the program took half their check anyway.

**What was wrong**

1. **Rates:** Every load was priced at the rates in effect on the Saturday that ended the week. It now uses the rates on the day the load was scaled. This had overpaid 14 loads on 26-118.
2. **Rounding:** Amounts were carried unrounded and only rounded when printed, so columns did not add. Each load, share and recovery is now rounded to the cent, half up, before it is added.
3. **Saturday loads:** The week stopped at 12:00 a.m. Saturday, so all Saturday loads were left out without being listed. There were five on November 7.
4. **False duplicates:** Tickets were matched by number alone. They are now matched by mill and number. This had also dropped Kowalski's KCM 40700. I also made the program catch a ticket keyed again under a different week's date; there are none now.
5. **Fuel:** A computer rounding error made 0.40 over the base count as three steps instead of four. Steps are now counted exactly. November 7 was not affected.
6. **Advances:** Ledger dates were compared as text, so September recoveries were not counted as paid back. They are now compared as dates. This hit Kowalski and Bailey.

**Before Friday:** Put the new woodpay.py and advances.csv in the program folder together, replacing the old ones. November 7 is already posted in that ledger. November 14 is run but not posted, with a net of 102,550.22. Selam can run it with `--post` when she cuts the checks.

John

Files are in output/:
- woodpay.py
- register_2026-11-07.csv
- statements_2026-11-07.txt
- register_2026-11-14.csv
- statements_2026-11-14.txt
- advances.csv
- makeup_checks_2026-11-07.xlsx
