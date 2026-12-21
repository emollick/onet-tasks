**To:** Diane Hill
**Copy:** Bruce Valdez
**Subject:** OUTORD-07 version 4.0 for review (CR-2026-0148)

*(This note has not been sent. It is ready to go out with the three files before noon on Monday, June 22.)*

Diane,

Version 4.0 of OUTORD-07 is ready for your review, with all nine items of your request in place. On the Region 3 test extract as of June 12, it lists 214 orders, one line each. Version 3.2 gave 58 lines for the same date.

| Change | Lines |
|---|---|
| Version 3.2 | 58 |
| Repeated lines removed | −20 |
| Training patients removed | −3 |
| New order type codes | +142 |
| Not sent, returned or date missing | +17 |
| Discharged patients | +17 |
| Homerville, now under Valdosta | +3 |
| **Version 4.0** | **214** |

An order that fits more than one change is counted once, under the lowest item number, as LIB-01 requires. All seven of Luz Ramos's orders come out right. I also recalculated the list separately from the query, and all 214 lines agreed.

**For you and Frances Sanchez**
- **Claims already billed:** 12 listed orders affect a period that has been billed or paid, 11 Medicare and 1 Medicare Advantage. Six of them came back signed but undated.
- **BILLED can hide an unbilled period:** your rule shows one status per order, with BILLED first. Plans of care 4418010 (April 21 to May 20) and 4418017 (May 21 to June 10) each also have an ended period not yet billed. Billing should check both periods on any BILLED plan of care.
- **Medical director referrals:** 42 orders are 30 days old or more, which is step 4 under HIM-410.

**For Bruce, before June 29**
- **Parameters:** version 3.2 had none, so the scheduler job must now supply them. For the first run, `:as_of_date` is 2026-06-26. `:branch_id` is the branch code, or NULL for all branches.
- **Extract date:** please confirm that the Monday run reads an extract ending on Friday. If it includes weekend entries, those orders will show negative ages.
- **SQLite version:** I tested on 3.45 and 3.53, not the scheduler's 3.40. I used no feature that I know to be newer than 3.40, but please run it there once.
- **First list size:** the test copy covers only Region 3 and orders entered since January 1. The full list will reach back further and now includes discharged patients, so please check the line count before it goes to all 94 branches.

The status is "Pending approval", and the approval names and dates are blank for you both to complete.

Danielle Kelley
Clinical Information Systems

**Files are in /work/output:**
- OUTORD-07_v4.0.sql
- OUTORD-07_v4.0_test_20260612.xlsx
- OUTORD-07_v4.0_record.docx
