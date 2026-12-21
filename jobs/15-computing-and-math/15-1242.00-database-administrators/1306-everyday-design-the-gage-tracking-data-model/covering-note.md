Glenda,

The three files for REQ-48213 are ready for Soo-ah to review. The model has 14 new tables in schema `gage`, tied to the existing department, location, employee, supplier and work order tables.

**The create script has not been run on SQL Server 2019.** I didn't have an instance here, so I tested it on PostgreSQL with the data types and functions swapped:
- It built cleanly, and Bonnie's whole extract loaded with no rejects.
- Next due dates matched the sheet on all 262 gages and standards, and last good cal matched on all 20 out of tolerance notices.
- Soo-ah should run it once on a clean copy of PlantOps before signing off.

**Two things Gary should know first**
- The etched gage ID is in a column called `GageNo`. `GageID` is the system key our standard requires.
- For each source column in the workbook and on MF-114, the dictionary shows where it goes or why it isn't carried.

**Needed before the load**
1. **Steven:** what are the badge numbers for the quality engineers? The notice log only has names.
2. **Bonnie:** who are any other techs or labs in the log back to 2019? The LISTS tab only has three techs.
3. **Bonnie:** is the list of 11 makers right, with the different spellings merged? The full sheet may have more.
4. **Gary:** do all the older outside-lab lines have a cert number, PO and cost? All 193 in the extract do, so I made them required. Lines missing any of these will be rejected.

**Needed for the screens**
1. **Bonnie:** when is a brand-new gage due if it has never been calibrated? I left it with no due date and listed separately.
2. **Richard:** can someone review their own calibration? Bonnie both calibrates and reviews, so I allowed it.
3. **Logan:** should the crib block or only warn on an overdue gage, or a calibrate-before-use gage with no fresh cal? The notes don't say, so nothing in the model blocks it.

My other calls, and the rules the screens must enforce, are on the Assumptions tab. I left "Prepared by" and the review lines on the dictionary cover blank for you to fill in.

Files are in output/:
- REQ-48213_Gage_ERD_v1.0.pdf
- REQ-48213_Gage_DataDictionary_v1.0.xlsx
- REQ-48213_Gage_DDL_v1.0.sql
