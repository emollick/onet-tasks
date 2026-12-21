Helen,

The LabTrack 7.4 schema diagram and data dictionary are finished and follow IT-07 rev 4. I checked the tables, columns, keys and codes against Monday's production script and counts, and they match.

**Diagram:** six 11 x 17 sheets: an overview, then one sheet per subject area. It shows 28 tables and 44 relationships. Liam's three joins with no foreign key are tagged NE, with the join columns written on the area sheets.

**Dictionary:** 31 tables, including the three left off the diagram, and 189 columns.
- **Henry's descriptions:** I kept 122 as written and reworded 24. Most of those 24 had changed or moved since 6.2. A few only repeated the column name, which IT-07 doesn't allow.
- **New descriptions:** I wrote 43, mostly from Liam's notes.

**My choices to check:**
- I put the seven new tables in Henry's five subject areas, following Liam's notes where he named one.
- The three unenforced columns are marked "FK NE" in the Key column, so nobody takes them for real foreign keys.
- "Drawn by" and the new revision line say N. Vasquez, dated December 11.

**Questions for Liam:** the sources don't answer these, and all three affect Stephanie's reports. The joins are right as documented. I'd get the answers before January 4.
1. Were invoice lines from before 7.3 (January 12, 2026) given a `submission_no`? If not, joining older invoices to submissions will drop rows. The dictionary says only that the column was added in 7.3.
2. When a sample and method have more than one run, which run goes on the customer's report? The documents warn that there can be several rows, but not which to use.
3. What unit are the `sufficiency_range` values in? The table doesn't store one, and an analyte can have several methods with different units.

Files are in output/:
- LabTrack_ERD_v7.4.pdf
- LabTrack_Data_Dictionary_v7.4.xlsx
