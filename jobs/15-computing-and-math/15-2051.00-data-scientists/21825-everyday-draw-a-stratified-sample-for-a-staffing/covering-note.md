Janet, Noah, the sample is drawn. The workbook, the Northside mail file and the script are ready. We mail 1,631 of 3,534 establishments and hold 206 in reserve. With the seed record that uses 1,838 of our 1,900 kits.

**What we expect to get**
- If the 2024 yields hold, we get about 515 usable completes. That gives margins of ±4.7 points for the state, ±6.0 for lodging and ±5.8 for food and drink.
- Three strata come out wider than 10 points even though we mail everyone in them:
  - Lodging with 20 to 49 employees: ±11.7
  - Lodging with 50 or more: ±16.1
  - Food and drink with 50 or more: ±12.2
- The totals of 1,631 mailed and 515 completes match 2024 exactly. That is a coincidence, as the strata differ.

**Frame**

| Step | Removed | Left |
|---|---|---|
| Meridian list as delivered | | 3,876 |
| Out-of-scope industries | 265 | 3,611 |
| Duplicate phone numbers | 41 | 3,570 |
| Do-not-sample list | 36 | 3,534 |

The other two businesses on Willie's list are caterers, so they were already out of scope.

**Janet**
- Please send Nicole only the "Design table" tab, as a one-page PDF. The other tabs name the selected businesses and those that asked not to be contacted.
- Each main-sample record has two weights: its base weight, and the one that applies if the whole reserve is released.
- For strata of 50 or more, the plan sets no target. The completes needed are shown there only for comparison.

**Noah**
- The mail file has 1,632 rows: 601 version L and 1,031 version F, including your seed record as the last line.
- I shortened 24 names in the mail file and one in the reserve. They are listed side by side on the "Shortened names" tab, so please look them over before Monday.
- For 73 establishments the list had an out-of-state head office, so I used the street address.
- Please don't open and re-save the .csv in Excel. It can garble the accented names.

**Floyd**
- Keep the script in a folder next to `inputs/` and run it with no arguments. It rebuilds both files and overwrites the copies in its own folder.
- The random seed is 20261117. My rerun gave an identical mail file, even with the Meridian rows shuffled.
- The starts and intervals are on the "Draw record" tab.

Files are in output/:
- staffing_housing_2026_sample.xlsx
- 26-2291_drop1.csv
- draw_sample.py
