Hi Latoya,

The defect database, the unresolved anomalies list and the one-page cover note are done. **rc3 is not ready to file.**

It has 23 unresolved defects in the pump and Library Manager. Seven are class A (could contribute to death or serious injury) and one is class B. QP-714 lets those eight stay only with a recorded Risk Review Board decision, and I found none. The other 15 are class C or D, and each has a written reason.

**What matters most**
- **Missed end-of-infusion alarms:** three of the four complaints under KST-188 fit a known RTOS fault that appears after 49.7 days of continuous running. It was closed as "cannot reproduce" because the tests ran only 72 hours. Nobody has reproduced it on the bench yet.
- **Near-silent alarms:** the fourth complaint (CMP-25-091) is a different problem. The alarm was at its lowest volume after a battery change, and Night display showed no red banner.
- **Marked fixed, but not in rc3:** for example, the Quick Start weight fix (KST-108) is only in 4.1.2, so 4.2.0 would bring that fault back. The occlusion bolus fix (KST-205) is only on main.

**What we need to decide**
1. **You and Keisha:** do we fix the class A defects in an rc4 before filing? I recommend yes, and I don't expect March 23 to hold. I have no fix dates from Benjamin.
2. **Keisha:** can you call an extra Risk Review Board meeting by March 20? The regular ones are March 12, too soon to prepare, and March 26, after filing.
3. **Samuel, now:** should CMP-25-045, CMP-25-052, CMP-25-091 and CMP-26-003 be looked at again for FDA reporting and field action? The same defects are in 4.1.2, in hospitals today.

**Before you use these**
- The database is a draft until Keisha approves it. It has 69 records, and all 145 source records are traced.
- The anomalies list is marked as a draft. The yellow fields wait on the board's decisions and on known issues lists for mbedTLS, LVGL and FatFs, which I wasn't sent.
- I set the classes from the hazard analysis, and Ngozi should confirm them.
- Link's status comes from Jira only.
- The other assumptions and proposed actions are in the workbook.

Coffee's on when you're in Charleston.

Alan

Files are in output/:
- Kestrel_KDB_Issue1_DRAFT.xlsx
- Kestrel_4.2.0_Unresolved_Anomalies_DRAFT.docx
- Cover_Note_Kestrel_4.2.0_Known_Defects.docx
