Kelly, the program, the eight csv files and the two-page note are done. The new program gives a Q2 accrual of **$11,521,171**, which is what SAS would have given. I don't think that number should be booked as it stands.

**Why not to book it yet**
- **Two sets of Q2 counts were misread.** Midland's 14 Illinois stores came in whole dollars, and the program reads those as cents. The lines Luz typed for seven Missouri stores stop short, so their shrink reads as zero. With both fixed, the same program gives $12,644,718.
- **Larry's program has errors of its own.** It treats the Halvorsen stores as new, gives dept 60 Prepared food's past rates, and mishandles voided tags. With those fixed too, Q2 is **$12,472,677**, or $951,506 above the SAS number.
- **April's $9,539,200 was about $678,000 too low.** The program counted the 90-day quarter as 12 weeks.

Both differences are over $250,000, so Graciela's write-up sends them to the Controller. Please get the note to her and Marisol soon, since Marisol books on Monday the 20th.

**How I checked it**
- The Q1 run matches April's printed tables, rates and 60 detail lines, over 1,000 values, with no differences.
- A separately written calculation gave the same accruals for both quarters.
- The problems above that are new in Q2 never came up in the Q1 files. For those I followed SAS's rules, with no SAS run to compare against.

**What I decided**
- The program and csv files match SAS, errors included. The corrected figures are only in the note.
- The program prints CHECK lines for problems SAS let through silently. They don't change any numbers.
- Blanks in the "99" row are written as empty fields. I had no SAS csv to check that against.

**For Judy**
- The folders are settings at the top of `shrinkq.py`, or she can use `--in` and `--out`. She should put in full paths for a scheduled job.
- I ran it on Python 3.13 and only checked that the code compiles on 3.11, so she should run Q1 first and look for 9,539,200.
- Last quarter's rates still have to be added to `ratehist.csv` by hand. Hold off on Q2's until Graciela decides which ones to use.

**Not in the note:** the store master shows 1,464 stores last counted in January–March, but the Q1 count file has only 216. I used the dates as given. Can Reggie explain the gap?

Everything is in `output/`; the note is `Q2_2026_shrink_note.docx`.
