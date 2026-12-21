Margaret,

2.6.0-rc1 isn't ready. My recommendation to the board is **Return to development**. I ran 57 test cases: 36 passed and 21 failed, and the failures come down to six defects. Three are severity 2, and the QA-07 rules send a build back for even one. Every load finished without an error, so none of this shows on screen.

**Severity 2**
- **D-01:** The load misses a change to or from a blank plan or route. Last week 13 accounts ended up with the wrong plan or route; 2.5.3 gets all 13 right. One of them (43806) had just moved to pre-buy.
- **D-02:** A delivery made on the last day of the old plan or route, but keyed after the change, goes to the unknown account. That hit 5 tickets last week, worth $2,597.32. Later loads don't correct it.
- **D-05:** The route accounts report counts a customer again after each plan or route change. It shows 1,252 active accounts where there are 1,201.

**Severity 3**
- **D-03:** Old names, phones and credit holds stay on the closed records.
- **D-04:** The "customers updated" count in the load log is wrong.
- **D-06:** An account's opening date can be overwritten. Last week's data didn't trigger this; I found it with a test row of my own.

The upgrade, ordinary plan and route changes, reruns, refused dates and monthly sales totals all work.

**For Dana:** 1 July is still possible, but only if rc2 passes and the board can meet again before then. If go-live slips past 1 July, plan changes made before it will have no history, because the CR rules out rebuilding it.

**Not tested**
- PostgreSQL, which Jerry checks on install night.
- The other plants and full production volume, which aren't in the QA copy.
- Going back to 2.5.3 after the upgrade. The release notes give no steps for it, so Brian should supply them before install night.

**Retest:** The script takes the build as a setting, so rc2 gets the same 57 cases with one command. To check the script, I ran it on a throwaway copy with the six faults corrected, and all 57 passed. Brian's build is unchanged, and that copy isn't included here.

**Please check the date:** I dated the record 15 June, the day of your request, because the test machine's clock is wrong. Correct it if you want a different date on file.

Samir

Files are in /work/output:
- QA-07_release_test_record_2.6.0-rc1.xlsx
- test_cr0417.py
