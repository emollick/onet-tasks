Joyce,

I've finished the Word report (7 pages) and the Excel workbook with live formulas. **Don't sign on Friday.** Four of our twelve requirements are not met: AR-03, AR-04, AR-06 and AR-07. AR-01 is not proven either way, and AR-08 is not proven for the Wateree accounts.

**Dates**
- **January 31:** no. The earliest date for our own accounts is Saturday, February 7.
- **February 14:** yes, it holds for Wateree if the changes are ordered Friday and the retests pass.

**What is wrong:** if we lost Bush River Road:
- Greenville would not take over.
- If it did take over, it could not save signals. Harbison's own test log shows this: signals cleared only after a Columbia server was switched back on.
- Operators could not sign in at Greenville.
- Signals we had already acknowledged could be lost.
- 258 of our commercial fire accounts would not reach Greenville in time (385 with Wateree).

**Cost:** $20,091.50 of the $21,300 contingency, which leaves $1,208.50.

**Decisions for Friday**
1. **Will you order the changes that day?** There is one business day to spare. After that, the dates become February 14 and 21, the last pair that works before the Wateree lease ends.
2. **Will Amanda approve up to $691.50 over the contingency?** It is needed only if we need a second retest visit.
3. **Do you agree to reverse the October 21 "no write without a second copy" setting?** You were in that review. It is what stops Greenville from working alone.
4. **How much of this will Harbison pay for?** I priced everything at our cost because I haven't seen the contract.

**What I assumed or couldn't confirm**
- I worked only from the files. The storm-load fix is a calculation until Lucas runs the replay test.
- One of the three Greenville takeover faults rests on how the database failover software (Patroni) is documented to behave, which isn't in the folder. The site-loss retest checks it.
- I assumed one retest visit covers all the tests that need Harbison on site. Lucas should confirm that on Friday.
- Even after the fixes, 444 accounts stay outside the time limit, and 198 of those would never reach Greenville. That is within the 2% allowance and none are commercial fire, but their dealers should be told.

The retests for Lucas are in section 4 of the report. Maria's list of accounts to correct is in the workbook.

Files are in output/:
- CCS_Platform_Verification_Report.docx
- CCS_Platform_Verification_Workbook.xlsx
