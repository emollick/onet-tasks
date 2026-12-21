Carolyn,

The tracker import workbook and the memorandum to Daniel Martin (two pages) are ready. The workbook has 12 new issues, 5 changes to existing issues, and a disposition for each of the 37 rows.

**Before triage**
- **Tell Cheryl Cunningham today.** Three issues are Restricted: NEW-02, NEW-03 and NEW-09. QA-STD-07 requires notice on the business day an issue is identified. NEW-02 was logged on July 15 and NEW-03 on July 17, and I found no sign she was told. NEW-09 is not in the session log; I found it in the application log.
- **Keep the workbook off the distribution list.** It contains the Restricted details. The memo gives only their references, components and severity. The log files and O-22.png contain Social Security numbers and member names, so neither should be attached unredacted.

**What changes the picture**
- **One QA server never received rc3.** qa-app-02 ran rc2 all week, although testers logged everything as rc3. The RP-1187 fix works in rc3, so I marked it Closed.
- **Do not release the rounding fix without the gateway change.** Correct remittances are being held over half-cent rounding, 110 of 360 in the replay. That same fault now stops the second copy of a doubled upload from posting. With it fixed alone, employers could be debited twice.
- **RP-1201 is not cosmetic.** Evening submissions get the next day's date. In the replay, 16 on-time remittances were charged $90,331.94 in liquidated damages.
- **Production has a fault too.** Due dates ignore federal holidays. In February, 9 on-time employers in the replay set were charged $41,054.67 in liquidated damages. Rebecca Santiago and the fund office need to decide on refunds.

**Recommended for rc4:** NEW-01, RP-1201, NEW-02 and NEW-03. RP-1195 is first reserve. It can wait for August 24 only if employers are told the workaround before July 27.

**Please check**
- The production build string, 6.3.2+b355, comes from the example in QA-STD-07. The build notes do not give the build number.
- I rated NEW-03 S1 for what it may allow. Nobody has tested whether data can be reached that way.
- RP-1201 belongs under Assessments rather than Receipts, but the Updates sheet has no component column. Someone must change it by hand.

What the files could not settle is stated in each issue and summarized in the memo.

Files are in output/:
- RemitPoint_6.4.0_Cycle3_tracker_import.xlsx
- RemitPoint_6.4.0_Cycle3_memo_to_Development.docx
