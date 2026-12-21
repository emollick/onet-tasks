Ms. Munoz, Mr. Castro,

The updated suite, the Test Register and the two-page memo are ready. **Release candidate 2 (rc2) does not pass: the suite ends with exit code 1.** Of 133 tests, 111 pass, 21 fail, and 1 stays skipped as Mr. Castro agreed in September (EOB_05).

The 21 failures come from seven faults in rc2. Each one contradicts a signed or issued document:

1. The deductible and maximum follow the date a claim was received, not the date of service. This affects 2026 services received from January 1.
2. A service already paid is paid again if it arrives under a new claim number.
3. Group 1187 has lost its alternate benefit on composites. The signed amendment does not remove it.
4. Group 1533's amendment, signed December 4, is not loaded.
5. Group 1040 has lost its alternate benefit for 2026 services as well as 2027.
6. D4341 (scaling) is $263.00 in the 2027 fee schedule; it was issued as $236.00.
7. Half cents are not always rounded up.

**Before Friday**
- **The zero:** it needs a new release candidate. I advise against skipping any of these tests, because every fault changes what we pay. If a corrected build cannot be ready by Friday at 3:00 PM, I would move the gate.
- **2025 claims:** 27.1 returns every claim for a 2025 service, even one received on time in December. Those need to be finished in 26.2 before the cut-over.
- **Mr. Moretti's notes:** I did not follow them on the rejection tests, the 1187 composites, the 2026 composites for 1040, or the BEN_10 seed date. The memo gives the reasons.
- **Open questions:** four are in the memo for Ms. Carroll and Mr. Moretti on Thursday. None affects the exit code.

To check the suite itself, I corrected the seven faults in a scratch copy of rc2, and the suite ended with zero. Putting any one fault back brought the exit code back to 1. The result does not depend on the day it is run, so it is safe for the nightly run. Your build is unchanged.

**For you to complete**
- **Defect Log:** the seven faults are not entered yet. The register has a sheet with the details and a blank column for the defect numbers.
- **"Reviewed by":** I left this column in the register blank.

Files are in output/:
- claimcore-regression-27.1.zip
- Test_Register_27.1.xlsx
- Memo_ClaimCore_27.1_rc2.docx
