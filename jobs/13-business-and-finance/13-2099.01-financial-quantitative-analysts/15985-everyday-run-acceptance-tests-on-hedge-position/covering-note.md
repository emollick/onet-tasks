Samantha,

The completed Cycle 2 workbook is attached. **I recommend returning RC2 for RC3, and keeping the hedge desk on HedgeBook until RC3 has passed a full retest.** All 34 cases were run: 17 passed and 17 failed. Exit criteria 2, 3 and 4 are not met.

These are the main figures on the February 27 test pack:

| | Correct | RC2 |
|---|---|---|
| UMBS15 limit | 105.2%, BREACH | 96.6%, WARNING |
| Total limit | 85.3%, WARNING | 74.5%, OK |
| Total net DV01 | $4,693 | $4,096 |
| Total coverage | 85.8% | 54.5% |
| Net result at -50 bp | -$15,877 | +$161,770 |
| Net result at +50 bp | -$524,106 | -$247,841 |

**Open defects, Sev 2**
- **D002 (reopened):** Par and DV01 on BUY trades are fixed, but mark-to-market still has the wrong sign.
- **D005:** Locks expiring on the as-of date are dropped from the position. This is what hides the UMBS15 breach.
- **D007:** CONV15 loans behave as if they use the CONV30 spread. All 34 in RC2's loan detail have the wrong excess, and 11 have the wrong coupon.
- **D008:** Total coverage is a simple average of the rows.
- **D009:** Pull-through is not reworked in the rate shocks.

**Open defects, Sev 3**
- **D006:** The wrong reason code is reported when a loan meets more than one exception condition.
- **D010:** The parameter set version is missing from the run log.

The other three Cycle 1 defects (D001, D003 and D004) passed retest and are closed. Together, the logged defects account for RC2's position, limit and scenario errors to within about $1. I inferred the causes from the output, as I have not seen the code.

**Before Friday**
- **The UMBS15 breach is on test data, not the live book.** The pack includes 20 artificial QA loans; without them UMBS15 is at 89.7%.
- **Four rules could not be tested because the pack has no case for them.** They are a blank loan amount, a note rate outside the duration table, a trade settling on the as-of date, and daylight-time stamps. I suggest Danielle adds these for RC3.
- **Please check the dates.** I dated the tests, new defects and Liam Shaw's sign-off line March 9, 2026. Change them if testing should show a later day. The other sign-off lines are blank.

Christopher should start at the Calc_Guide tab. The expected values are live formulas, and they reproduce the worked example in FRS Appendix A. I also added a key-figures table and RC3 notes below the sign-off block on the Summary tab.

Files are in output/:
- HPE_UAT_workbook_RC2_completed.xlsx
