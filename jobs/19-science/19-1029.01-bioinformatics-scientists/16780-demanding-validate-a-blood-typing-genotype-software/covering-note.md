Dear Mr. Alvarado,

The validation report (six pages), the supporting workbook and the letter to Corvane (two pages, ready for your signature) are finished.

**One matter should not wait for the Board.** The version we use now, 3.8.2, reports some Jk(b+) donors as Jk(b−), and those results go to inventory without serology.
- **Affected donors:** serology contradicts the result for FBS-26-0047 and FBS-26-0454. FBS-26-0562 shows the same read pattern and has not been typed for Jk(b).
- **Action today:** please ask Ms. Lynch to check all three in BECS. If a Jk(b−) result was posted, SOP-IRL-042 section 5.1 requires same-day action.

**Recommendation**
- **Do not release 4.1.0 with database 2025.1.** It meets every numerical limit in the plan. Even so, it would have posted 22 of 618 donors as antigen-negative when serology shows the antigen is present. Today's version would have posted 2.
- **Causes of the 22:** 12 come from a Duffy fault in the new database. Another 8 come from our 20-read minimum, which 4.1.0 dropped without warning. The last 2 are the Jk(b) fault above.
- **U-negative donors:** the proposed version also reports our three U-negative donors as U-positive.
- **On 1 June, run 4.1.0 with database 2023.2 and two corrected settings.** This is conditional on a confirmation run and a BECS interface test both passing by 22 May. Otherwise 3.8.2 stays in service.

**This advice depends on further work.** Nobody has run the version I recommend; its figures are calculated from run B. It is also expected to miss the plan's call-rate limit, as 3.8.2 does now. Ms. Petrov and Dr. Harvey would need to approve that deviation.

**Please check before the report circulates**
- The action dates and owners are my proposals; I have not agreed them with anyone. The BECS interface owner still has to be named.
- I assumed the prospective panel donors were also genotyped in routine production, and that read counts can be exported daily.
- FBS-26-0543 and FBS-26-0544 appear to have been exchanged. I removed both from the second calculation.
- Corvane says it trained its RHD model on a customer series called "FR23", which is the name of our own archive. The letter asks under what agreement the samples were used. You may want Ms. Petrov's view before you sign.

The letter is dated 21 April and asks Corvane for answers on the settings by 28 April, in time for the confirmation run.

Yours sincerely,
Astrid Li

Files are in /work/output:
- VP-2026-011_validation_report.docx
- VP-2026-011_supporting_workbook.xlsx
- Letter_to_Corvane_RedType_4.1.0.docx
