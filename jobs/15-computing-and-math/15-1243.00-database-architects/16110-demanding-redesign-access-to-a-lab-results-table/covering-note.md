Virginia,

The design document (9 pages, your decisions and both signature lines on page 1) and the zip of 26 numbered scripts plus one Java file are ready. The work fits the 14 June window, the standby limit and the disks, with no new licence. None of the scripts has been run on Oracle, so Gabriel should expect to correct a few lines on his first pass.

**1. Partitions.** `LAB_RESULT` gets one partition per month of entry. From the counts through 30 April:

| Program | Stays | Goes |
|---|---|---|
| PC | 109,582,560 | 396,228,240 |
| QC | 7,153,714 | 7,094,365 |
| EN | 378,743 | 133,063 |
| CR | 2,630,820 | 0 |
| US | 503,503 | 0 |
| XP | 1,497,449 | 0 |
| **All** | **121,746,789** | **403,455,668** |

- **Why rows stay:** USP campaign results and Nadia's legal hold are included in what stays. Every month contains some of these, so the monthly job deletes rows rather than dropping partitions.
- **Warehouse:** QWH cannot be partitioned. Its edition does not allow it.

**2. Indexes.** `LAB_RESULT_IX2`, `IX3` and `IX5` go, and so does `SAMPLE_XU1`. In the sample extract, 277 results are outside limits and 106 cannot be decided; the count for each analyte is in Table 5. The trend-web service has to change the text of its numeric search.

**3. Certificates.** The draft would print certificates with no lines, and the usual fix could print another customer's samples. I replaced the temp table with a list of sample ids sent in the same call.

**4. Warehouse feed.** All 15,722 differences have a cause:
- 12,360: batches committed after the feed had passed
- 2,160: the repeated hour on 2 November
- 939: recalculations
- 263: cancellations

Please tell Igor no to ten minutes. It would have lost about 40,000 late rows instead of 12,360. A change log replaces the feed, and the warehouse is reloaded on the afternoon of 14 June.

**5. Cutover.** You decide at about 10:20, and by 11:30 at the latest. It uses 30 GB of disk and puts the standby at most about 17 minutes behind. Backing out takes 15 minutes before the loaders start, and about 1½ hours after that until 28 June. Dropping the old table on 28 June cannot be undone.

**Three things to raise now:**
- **Nadia:** a user can still cancel or edit a held result in QLab. Script 07 must run before 14 June, because the old warehouse copy may hold the only trace of results already cancelled.
- **The lab, arsenic:** 72 approved arsenic results from ICP1 read "<5" against a limit of 3, so they show neither pass nor fail.
- **The lab, E. coli:** one result reads PRESENT and is approved (`RESULT_ID` 692528744).

The times for constraints, statistics and checks are allowances, because nobody has measured them. Gabriel's rehearsal will show whether they hold, and Table 11 lists what he has to prove.

Files are in output/:
- QLab_LAB_RESULT_design.docx
- QLab_LAB_RESULT_scripts.zip
