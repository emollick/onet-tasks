Melissa,

TS-BB-022 is ready for you, Carmen and Jean to sign. It's one Word document, about 93 pages printed: cover page, run list, 38 test cases on F-QA-118, and the traceability matrix. I rechecked every expected expiration against the config workbook. Nothing has been tried on the VAL screens.

- **Time:** The first run is about 22 tester-hours against the 24 allowed. That assumes 2 minutes a step, the same pace as TC-RC-07. It fills Tuesday to Thursday and leaves Friday for repeats.
- **Testers:** Kimberly runs TC-ML-01 to 18 on VALTECH1. Austin runs TC-ML-19 to 38 on VALTECH2. I chose that split.
- **Diana:** She is needed for the Lead account Wednesday from about 08:20 to 10:00, and Thursday from about 08:10 to 09:50.
- **Units:** No unit is used up that another test needs. I added a table of reserve units for repeats, with their new expirations worked out.

**Wayne, please confirm before the 23rd.** If any of these is wrong, a good system will show a Fail:
1. Does M121 print the group as "(A)"? (TC-ML-29 step 5)
2. How is an override confirmed, what happens if the physician name is left blank, and does M300 then show straight away? (TC-ML-13 steps 11 and 13)
3. Do the binder sheets include the expiration bar code? (TC-ML-16 step 15)

**Melissa, Jean and Carmen, please decide or note:**
1. **Pools can't be repeated.** A pool needs 5 A Pos cryo and only 4 are left after the two planned pools. If a completed pool fails, we need another load.
2. **Platelets and the Irradiated block (ISS-03, high risk) are not tested.** I don't have the ABO rule for issuing platelets. If you send it, I can add a case using a spare unit. The matrix states the gap.
3. **Reprinting a quarantined or issued unit is not covered by the URS.** As LAB-03 is written, a reprint and verify could return a quarantined unit to Available. I wrote no test for it. Should it be blocked?

**Michelle:** do TC-IF-01 and TC-IF-02 use units from this load? Only two platelets are free of both the run list and the reserves: W2068 26 510790 B and W2068 27 103538 *. Please also keep the test clock off 07 JAN 2027, because TC-ML-38 counts every modification made on that date.

The file is output/TS-BB-022_Rev1_ModifyLabel_TestCases.docx.
