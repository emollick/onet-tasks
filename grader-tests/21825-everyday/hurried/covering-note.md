Janet, Noah, the sample is drawn and all three files are ready. This is a first draft: I haven't independently re-checked the draw, so please look it over before it goes out.

**The design**
- **Mailing:** 1,631 pieces go out in the main mailing (601 lodging, 1,030 food and drink). Another 206 are held in reserve. With the seed record, that uses 1,838 of our 1,900 kits. The main total happens to match 2024's 1,631 exactly; that is a coincidence.
- **Frame:** the list goes from 3,876 records to 3,611 in scope, 3,570 after duplicates, and 3,534 after the do-not-sample list.
- **What we expect back:** about 517 completes if 2024 yields hold.

| | Expected margin (± points) |
|---|---|
| Montana | 4.6 |
| Lodging | 6.0 |
| Food and drink | 5.8 |

**Wider than 10 points**

We are mailing every establishment in these three groups, and the design table marks them in red:

| Group | Expected margin (± points) |
|---|---|
| Lodging, 20 to 49 employees | 11.6 |
| Lodging, 50 or more | 15.8 |
| Food and drink, 50 or more | 12.1 |

Lodging with 20 to 49 employees is a take-all because reaching the goal would need 125 pieces and there are only 104 places.

**Before you send anything**
- **Nicole:** send only the "Design table" tab, as a PDF or a copy. The other tabs name the selected businesses.
- **Northside:** the mail file has the main sample plus Noah's seed record as the last line. It is due before noon on Monday, November 23. Avoid opening and re-saving it in Excel, which can garble accented names such as "La Piñata".
- **Label names:** I shortened 26 names that ran over 40 characters, mostly by dropping endings like "and Conference Center". The full and label versions are side by side in the sample tabs.
- **Addresses:** 84 establishments had an out-of-state mailing address, so theirs go to the street address, as the plan says.

**My choices where the plan left room**
- The main sample and reserve come from one systematic draw, and the reserve is then a systematic subset of it.
- I rounded up the completes needed and the pieces mailed, but did not round the 2024 yields.
- Reserve records carry only the weight that applies if the whole reserve is released.

**For Floyd:** the random seed is 20261117, recorded in the script and the workbook. From the folder holding the script, he can run `python draw_sample.py <inputs folder> <output folder>`. It rebuilds both the workbook and the mail file.

Files are in output/:
- staffing_housing_2026_sample.xlsx
- 26-2291_drop1.csv
- draw_sample.py
