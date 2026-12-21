Latoya,

The final check file (1.0), the validation workbook and the memo to Martha are done. My answer to her is yes, open on March 2 with version 1.0. Version 0.9 should not go live.

**Please do one thing before you leave for Hastings.** Ask Bonnie to run 1.0 on the test copy and give Jack Castillo the findings sent to the dosing nurses and the research pharmacist (routes UBN and UDM). They include six doses given when the hold rule was met, and ferritin results over the safety limit. Martha and Debra are blinded, so the memo and workbook give only counts for these. Don't forward that list to them.

**What I found**
- **Version 0.9:** on the 44 real participants it raised 248 queries. 206 should not have been sent, and it missed 36 real problems. Four checks sent masked iron results to blinded staff.
- **Version 1.0:** it raises 78 queries, and each one breaks a protocol rule as written. It runs under run_checks.py unchanged, with no errors. All 261 scripted tests passed.
- **Number of checks:** 64 are active, 45 of them for coordinators against the limit of 46. I added six and retired five that another check already covers.
- **Bonnie's log:** two of her passes, SC-03 and HD-09, don't hold. Her open item, RN-03, was a fault in the check and is fixed.

**Calls I made**
- **Time zone:** I treated Ogallala, Sidney and Scottsbluff as Mountain time. The files don't say so, but the recorded times fit.
- **ESA ranges:** I set weekly ranges for darbepoetin and Mircera because the spec has none. Dr. Pierce needs to confirm them.
- **Ferritin above 1,000:** this query now goes to Jack, as the protocol says. Dr. Pierce asked for that check and should be told.

**Still open**
- Broken Bow's version 2.0 date has to be typed into the file on the day the clinic activates.
- The file needs a trial run on the server, without the 12 made-up casebooks.
- Someone has to own the file while you and Abigail are away. I suggested Bonnie in the memo.
- Nobody but me has read the corrected checks, so a second reader would help.

The memo's "From" line and the workbook sign-off are blank for you to fill in. The memo is dated February 12.

Files are in /work/output:
- edit_checks_v1.0.sql
- check_validation.xlsx
- go_live_memo.docx
