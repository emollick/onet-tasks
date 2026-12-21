Teresa,

I've finished the written review (three pages) and the workbook.

**The testing is not good enough.** Of the 21 serious faults (Severity 1 or 2) that came with this year's releases, testing caught 4. The other 17 reached parks, including your five at Severity 1. Four of those five were in functions that had no test at all. The fifth happened only on iPhones, and nothing is tested on a phone.

**It can be fixed with the same two testers and the same afternoon.** The new set is 43 test cases and 375 planned minutes, against the 380 allowed. Each of the 24 faults parks reported this year now has a case that looks for it. Four functions are still tested only in part, and the review names them. The procedure changes are worded for Matthew to paste in. They also take some of his time: an hour before each test, and a check of the release notes each month.

**Nobody has run the new cases yet.** The minutes are my estimates from this year's log, and January 11 will be their first real use.

**Please act on these before January 15:**
1. **The 8:00 a.m. rush.** Two testers cannot show whether the rebuilt opening page will hold up under a crowd. Ask Matthew for load test results before January 11; there were none in the folder.
2. **Your own rates.** We test on a made-up park, not yours. Confirm your 2027 rates and taxes have been sent. From January 12, have someone check your rates, taxes, minimum stays, deposits and opening date on the live site.
3. **A fallback.** Agree one with Matthew now. I recommend moving your opening date if the release has not passed by noon on Thursday, January 14.

**Matthew needs to confirm my assumptions before January 11.** They are on the workbook's first tab. The main ones are that the test park can be given its own opening date, that its clock keeps running once set, and how the deposit on a group booking is worked out. If any is wrong, some cases will need changing.

You asked for every fault that reached a park. Besides the 24 that parks reported, five minor ones were found in testing and released anyway. They are listed separately on the Faults tab.

Files are in output/:
- Release_Testing_Review.docx
- Release_Test_Cases_v4.0.xlsx
