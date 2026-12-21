Ms. Howard,

I have prepared the two-page letter and the workbook, which has one row for each of SAS-01 to SAS-44.

**The summary cannot be signed on 31 July.** The data supports 25 of the 44 statements, supports 3 in part, and does not support 16.

**Dates**

| Scope | Earliest signature | Against the authority's date (Tuesday 18 August) |
|---|---|---|
| Parameter file -101 only | Tuesday 18 August | Met, on the last possible day |
| Both parameter files | Monday 31 August | Nine working days late |

I recommend taking -102 out of this submission. The -101 plan needs 653 of the 654 staff hours available, so one lost day misses the date. The letter gives the four conditions it depends on. One is the authority's agreement to a revised Plan for Software Aspects of Certification (PSAC). The package gives no time for that agreement, so I have allowed none.

**Please read this first.** Two open problem reports, PR-0412 and PR-0437, are each recorded as having no safety effect. Together they mean that a normal electrical bus transfer can leave the cabin altitude warning and the limit closure using a frozen altitude for up to 75 seconds, with no caution to the crew. Both were found in build 2.3.0. If any aircraft is flying with this software, its safety team should be told now; the package does not say.

**Assumptions to check**
- **The correction:** I assumed PR-0437 can be corrected in one software unit, `mon_sens.c`. The package does not prove this.
- **Test authorship:** I took "Author of item" in the code review records to mean the person who wrote the code. On that reading, 45 low-level test cases were written by the author of the code they test. The hours to rewrite them, about 312, are not in the plan.
- **DO-178C and related guidance:** these documents are not in the package. I cited their objectives from working knowledge, so your reviewer should check the references against the published text.

**To complete before filing:** the reviewer's name on the letter is blank, and I dated it 14 July 2026, the date of your request.

The workbook's "Gaps" sheet lists what I needed and did not find, including tool qualification records and which parameter file was loaded for each test run.

Files are in /work/output:
- CPC-4100_SAS_RevB_review_letter.docx
- CPC-4100_SAS_RevB_statement_check.xlsx
