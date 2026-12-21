Heather,

The RIDGE rules workbook and Jacob's upload file are ready. There are 78 rules: 71 Query and 7 Confirm, with 26 running in real time. All 265 test cases came out as expected, but I ran them by script against Denise's export. REDCap hasn't seen the logic yet, so Jacob's load is the first real check.

**What fired on Denise's 14 participants:** 33 hits, from 33 different rules. The other 45 rules are covered by made-up cases.

| Record | Rules that fire (all start RG-) |
|---|---|
| T-01, T-02, T-07, T-08, T-12 | none |
| T-03 | EL-01, VI-02, VI-06 |
| T-04 | MW-01, MW-06, SP-01 |
| T-05 | HS-01, RN-02, VS-01 |
| T-06 | AE-03, AE-08, EL-07, SP-02 |
| T-09 | EL-03, MW-04, SP-03 |
| T-10 | CS-01, MW-03, MW-05, VS-02 |
| T-11 | ES-01, EX-05, EX-06 |
| T-13 | AE-09, RN-01, SP-04, VI-01 |
| T-14 | AE-01, AE-02, AE-05, ES-04, EX-02, VI-07 |

Four of T-14's hits (AE-02, ES-04, EX-02, VI-07) come from one date. End of study is 2026-05-11, but the date of death is 2026-06-11.

**For Jacob**
- RG-EX-07 and RG-ES-05 are long because REDCap can't follow an entry number typed in a field. They list adverse event entries 1 to 40 one by one.
- Neither should fire on T-14. If one does, REDCap is reading the entry numbers differently from my script.

**Questions for you**
1. Is Kathryn happy with RG-MW-04? It queries a lowest SpO2 that is higher than the resting one. She said the only low reading she cares about is below 80% with the test not stopped. I kept this rule because it catches swapped entries (T-09), not low readings.
2. Do you want to keep three Confirm rules nobody asked for? I took them from the protocol, and they are easy to drop:
   - RG-VS-03: oxygen flow doesn't match the home oxygen answer.
   - RG-HS-04: sessions average under 20 minutes.
   - RG-AE-11: a grade 4 event isn't marked serious.
3. Should the Home Sessions limits go up by one day? The dictionary stops at 63 sessions and 2,835 minutes. Ben counts Day 0, so a Week 8 visit on Day 63 could properly have 64 sessions and 2,880 minutes. REDCap's range check would flag that. I wrote to the dictionary as it is.

The Read me tab lists what I left out and why, including Borg lower after the walk. I dated the workbook and tests October 13, the day of your email.

Files are in output/:
- RIDGE_DQ_Rules_v1.0.xlsx
- RIDGE_DataQualityRules_upload.csv
