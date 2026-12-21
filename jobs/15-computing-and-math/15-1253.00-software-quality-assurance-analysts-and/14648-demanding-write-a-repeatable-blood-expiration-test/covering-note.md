Astrid,

TP-0118 Rev C, the test data workbook and the note to Walter are done. **Please get Walter's note to him today rather than on June 30.** I have not sent it, and I have not raised a defect or deviation.

**Why it can't wait**
- The March run was right on all six tests. Its four fails came from wrong expected results in Rev B.
- The May run passed a wrong result: an irradiated CPDA-1 unit due to expire June 12 was given June 17.
- The cause is one setting in the rule table. Going by Larry's exports, production used it from April 6. It was corrected June 15 for CPDA-1 but not for leukoreduced CPDA-1.
- I have no production unit records, so I can't say whether any unit was affected.

**What to expect on July 7 and 9**
- Both runs should fail on leukoreduced CPDA-1, in cases 20 and 22. Two matching fails still answer Betty's point. Please don't tell Kevin or Linda; the procedure and workbook don't mention it.
- The plan takes 221 of the 240 minutes. Case 12 has one chance, at a set minute.
- Ten of the 17 requirements are covered only in part. Section 13 gives the reasons. The main one is washing red cells across a clock change: every red cell in VAL expires before November.

**Calls I made**
- Kevin's VAL account is ADMIN, which skips the second-person check. Larry changes each tester's roles during setup.
- Larry stops the ELR interface service the evening before each run. If it signs on overnight, the clock can't go back to June.

**To settle before July 7**
1. Can Sara do both mornings as second person? I also named her as technical reviewer, and I haven't asked her about either. She requested both rule table changes, so you may want someone else to review.
2. Will Larry confirm two things: that he can stop the ELR service, and that the clock can be switched off once VAL holds October 31 entries? The procedure allows for either answer on the clock, but ELR should know.
3. Who will check the steps against the screens? Nothing has been tried in VAL. Section 14 lists the screen behavior I had to assume.

Files are in output/:
- TP-0118_RevC_Component_Modification_and_Expiration.docx
- TP-0118_RevC_Test_Data_Workbook.xlsx
- Note_to_Walter_Davis_TP-0118_Rev_B_results.docx
