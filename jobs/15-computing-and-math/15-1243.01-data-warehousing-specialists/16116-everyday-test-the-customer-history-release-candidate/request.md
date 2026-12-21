**From:** Margaret Morrison, IT Manager <mmorrison@chisholmplains.com>
**To:** Samir Khoury, Data Warehouse Analyst <skhoury@chisholmplains.com>
**Cc:** Brian Silva <bsilva@chisholmplains.com>
**Date:** Monday, June 15, 2026, 8:12 AM
**Subject:** Test dwload 2.6.0-rc1 before Thursday's change board

Samir,

Brian has the customer history build ready (CR-0417). I need it tested before it goes to the change board Thursday at 9:00. Please have it to me by noon Wednesday.

Test the release candidate against every requirement in the CR, then check it against 2.5.3 so we know the existing reports still hold. The QA database has last week's five nights of extracts sitting in landing, ready to load. Last week won't cover every case, so add your own rows where you need them. Brian's release notes tell you how to run both versions.

Send me two things:

1. The QA-07 test record, filled in (.xlsx). That means the summary with your recommendation, the test cases with actual results, the defect log and the coverage tab. The rules are in the workbook, along with an example from the 2.5.3 test.
2. The script you used to set up and run the tests (.py or .sql). If there's an rc2 I want the same tests run on it without starting over.

Jerry Chavez chairs the board and will go by your summary tab, so make the recommendation plain. Brian will work straight from the defect log, so give him steps he can repeat and real account and ticket numbers. Don't patch the build yourself.

Dana's pre-buy sign-up opens July 1 and she wants this live before then. If it isn't ready, say so.

Margaret

Attached:
- CR-0417_customer_history.docx
- release_notes_2.6.0-rc1.txt
- dwload_2_6_0_rc1.py
- dwload_2_5_3.py
- dw_qa.db
- QA-07_release_test_record.xlsx
