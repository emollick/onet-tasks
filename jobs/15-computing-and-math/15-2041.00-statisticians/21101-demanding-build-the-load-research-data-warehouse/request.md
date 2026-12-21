**From:** Charlotte Hayes, Tallgrass Utility Economics, Lincoln
**To:** Wei Perkins, Load Research, Wood River Valley Public Power District (wperkins@wrvppd.org)
**Cc:** Gary Davis (gdavis@wrvppd.org)
**Date:** Thursday, 14 May 2026
**Subject:** Load research warehouse for the cost-of-service study

Wei,

Gary said you are the person to build the load research warehouse for our cost-of-service study. Your 2025 archive, the customer system extract and the sample workbook should be everything you need. I have added our acceptance questions.

We need these by Friday, 29 May:

1. **The warehouse**, as one SQLite database file. It should cover 1 June to 30 November 2025, with the 15-minute and hourly readings at the detail they were recorded. Our intake server takes a single file of up to 25 MB, not zipped.
2. **The build script** (Python or SQL) that makes it from the source files. You will use it to add 2026 and 2027, and we don't want the tables to change when you do.
3. **A design note**, Word or PDF, eight pages at most. Include a diagram of the tables, what one row means in each, how history is kept, and the checks you ran. My two analysts will work from this without you in the room, so tell us anything we should know before we rely on the numbers.
4. **Answers to the acceptance questions**, as an Excel workbook with one sheet per question. Save each one in the database too, as a view named Q1 to Q6, so that we can run them ourselves.

Some points on how we will use it:

- We need class loads on your records as they stand today, and also as they stood on 15 October 2025. The October date is the basis of Gary's interim letter to James Wang, which is already quoted in our first report. I will put Q2 next to that letter.
- Please give us one customer table, one row per sample customer, with the rate class, stratum and expansion weight on it. My analysts would like to join once and multiply.
- Please carry the meter number on every reading, so we can trace any figure back to the line it came from in your files.
- We will be asking new questions of this for the next two years, so don't build it only around these six.

If you have to settle something one way or another, pick the way you think is right and say so in the note.

Thanks,

Charlotte Hayes
Senior Consultant
Tallgrass Utility Economics
