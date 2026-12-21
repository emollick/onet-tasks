Debra,

**No-go for Thursday.** Lars's first build of 4.7.0 loses the owner on 1,482 of Pumpkin Creek's old tickets, so please call Rachel tomorrow. I ran 43 tests on copies of their file: 34 passed and 9 failed. The failures come from four defects.

**What has to be fixed first**
1. **Lost owners (severity 1).** These are single-owner tickets from July 2019 to June 2021, when the percent was left blank. The upgrade drops the owner, and 1,107 lines disappear from settlement. Rolling back does not restore them; only Jacob's copy of the file would. Lars's demo data starts in 2023, so he couldn't have seen this.
2. **New discounts start a day late (severity 1).** Corn and millet going out Monday, February 2 would get the old, smaller discount, so owners would be overpaid.
3. **Audit gap (severity 2).** A grade filled in or blanked out after closing leaves no audit record. Beans are routinely graded after closing.
4. **Tickets can be deleted again (severity 2).** The upgrade removes the block that protects the number run.

As a check, I corrected these four in a throwaway copy of the upgrade, and all 43 tests passed. Lars doesn't have that copy, and his scripts and the .db file are unchanged.

**For Rachel**
- The five-way split itself works. She'll need to keep writing two tickets per load until a fixed build passes.
- The fixed build should be in before February 2. On 4.6.0, changing the schedule changes the discount on every old ticket too.

**Before the next install date**
- **February schedule:** nothing in Lars's package loads Rachel's discounts. Someone needs to own that step. Her file itself loaded cleanly in the test.
- **Backing out:** once a ticket with four or more owners is entered, the rollback refuses to run. The change request asks for that, but Jacob should know.

**The files**
- **Test log:** the decision and install conditions are on the Release tab. The Defects tab gives Lars steps and ticket numbers to see each problem himself. I put Kavita as tester and January 13 as the date, going by your email.
- **Test script:** it takes its counts from whichever site's file you give it, and how to run it is at the top. Run it on each site's own copy, because a site with no tickets from before mid-2021 won't show the first defect.

Files are in /work/output:
- test_log_4.7.0.xlsx
- test_4.7.0.py
