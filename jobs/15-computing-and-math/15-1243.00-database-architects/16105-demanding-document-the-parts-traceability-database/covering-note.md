Randy,

The TRACE documentation is finished: the diagrams, the data dictionary and the two-page note to Corliss. I worked from the scripts and the July 6 copy, and ran nothing on the production server.

**Crystal's answer:** 28 cars have metal from the RC-2026-004 heats on them today, and they belong to 8 owners. 26 are clear and 2 are doubtful, **GBKX 1518 and OBTY 7941**. The same emergency portion is recorded in the valves of both cars, so both need looking at. Her full list is the "Cars RC-2026-004" tab. Two more tabs cover 19 cars I left off and why, and seven recalled parts not on any car.

**Two production problems shouldn't wait until you're back on the 20th.** I documented both and fixed neither.
1. **The one-assembly check is off.** Release 7.4 switched off the trigger that stops a part being recorded in two assemblies, and never switched it back on. Nine parts were double-recorded between June 29 and July 2, all at Altoona, including the one behind the two doubtful cars. It will keep happening until the trigger is back on.
2. **The nightly recall job still reads the old single-heat column.** TRACE's own recall list is missing 39 of the 60 recalled units for RC-2026-004, and is empty for RC-2026-005. Nobody should work from it.

**Calls I made**
- Heat 235717 was withdrawn from the recall on July 2, so I didn't count it. Twelve cars carry metal from that heat and no recalled one. They are on the "Cars left off" tab if Crystal wants them back.
- Where Wei's email and the scripts disagreed, I followed the scripts. The main cases are the foreign keys, the one-assembly rule, time zones, and whether a unit can have more than one side table.
- The meanings of three code columns aren't written down anywhere, so I worked them out from the data. HR's employee table wasn't scripted, so its keys are shown as not known. The note to Corliss says both.

**Limits**
- Row counts come from the cut-down copy (6,687 of about 2.3 million units). They show that a problem exists, not how common it is.
- I tested the recall query on the copy in SQLite form. The SQL Server version needs one run before anyone relies on it.

**Before it goes to Corliss**
- Fill in "Author" on the seven sheets and "Prepared by" in the workbook. I left both blank because Olga's standard makes whoever signs answerable for the contents.
- Is it all right for Corliss to see the recall cars and owners by name? They are in the workbook, in the note and, for one car, on sheet 1.
- The note names you for questions. If someone else is covering while you're out, change the name.

Crystal's inspectors only need sheet 1 of the diagrams, which follows one real heat to one real car in five steps.

Files are in /work/output:
- TRACE_Data_Model_2026-07-06.pdf
- TRACE_Data_Dictionary_2026-07-06.xlsx
- TRACE_Cover_Note_Corliss.docx
