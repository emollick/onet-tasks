Peggy,

The milk tables are designed and built: the production script, the pilot, the answers workbook and the design note (three pages). The pilot's July final matches Anita's July register for all 62 members, in pounds and all three components. August is ready for her to check on tabs Q3a and Q4a.

**The main call:** nothing is ever overwritten. A changed ticket or a lab rerun goes in as a new row, booked in the next final. That lets George lock closed months, Keisha pull any final as issued, and Josh's reps see only the latest number.

**Who isn't getting what they asked for** (reasons are in section 4 of the note):
- **Josh:** old numbers are kept, but a view shows his reps only the latest.
- **Diane:** she gets one flat table with no joins, but it has more than one row per farm per month. Many farms have several payees and plants.
- **Keisha:** she gets every key except the one from pickup to lab result, which would stop George dropping old months. The test results sit on the pickup row instead and can't be blank.
- **Willie:** I left out tax IDs, bank routing numbers and account numbers. Some of the tax IDs look like Social Security numbers.
- **George:** I used row storage, not columnstore, because the months are too small for columnstore. That needs his sign-off.

**Before George runs the script:** by his calendar, the July, August and September filegroups are already closed. He has to set them writable first, or the script stops with a message saying so.

I ran the script top to bottom on a test copy of SQL Server 2022, and its views gave the same answers as the pilot. It has not been run in CBDW. The nightly load job still has to be written.

**For Vincent before November:** Barnet Center Trucking is short 0.69% for the quarter. The other haulers run 0.14% to 0.24%. It was short on all 138 of its loads.

Questions:
1. Who may open the analytics share? The pilot names each member's lenders and their percentages, so please settle this before Lisa posts it. Willie's `producer_master.xlsx` should come off the share too, since it holds the tax IDs and bank accounts.
2. Can Anita give us the October final's cutoff? October milk can't load without it.
3. What does Anita pay when a sample is lost and no result ever comes? PP-07 doesn't say. As built, that pickup stays out of the tables until there is a result.

On Q3b, Lisa's columns don't quite fit because everything waiting is an adjustment. I put August-milk adjustments in the August columns and July-milk adjustments in the PPA columns.

Files are in output/:
- milk_ddl.sql
- milk_pilot.sqlite
- standing_answers.xlsx
- design_note.docx
