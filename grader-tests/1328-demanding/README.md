# Checks on the graders: State Brierfield's imaging line and storage requirements

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1244.00-network-and-computer-systems-administrators/1328-demanding-state-brierfields-imaging-line-and-storage/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1244.00-network-and-computer-systems-administrators/1328-demanding-state-brierfields-imaging-line-and-storage/) | 2 hours 10 minutes | 5 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 1 hour 35 minutes | 4 | 0 | 4 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, Statement section 3 (archive space table; paragraph 'The clean-up must not run as planned'; 'At the end of 2026'), section 4 growth row; workbook Archive sheet G5:G15 and everything that follows from it (H, I, B50:C55, B65:C68, E73:E84; labels G4 and E72); note.md archive paragraph: Retention rule misapplied to children's exams. Right: only adult exams past seven years may be left behind, because patients under 18 at the exam are kept to their 30th birthday (site survey, Practices no. 5; under-18 column in Archive by year). The work had 8.2 TB of adult exams, formula (B-C)\*F, with a check that the list spares patients who were under 18. Changed to: all 8.5 TB of CT, MR, ultrasound and X-ray exams past seven years may be left behind, formula B\*F, and the under-18 check removed. About 0.27 TB of children's records would be lost when the archive hardware goes back to the lessor. Carried through: must be moved 54.98 to 54.71 TB (both copies 110 to 109), five-year total 160/320 to 159/319 TB, end of 2026 72 to 71 TB.
- **Moderate**, Workbook Costs!C6, carried to Options tried K13 and K14; statement section 2, 'Gastonia: test first, then decide'; note.md Gastonia bullet: Wrong price for new 50 Mbps fiber at Gastonia. Right: \$445 a month (Carolina Loop letter, Prices by speed), which is \$216 more than the \$229 cable, \$1,021 for everything together and \$896 for the fallback. Changed to \$415, the 50 Mbps price of Monroe, Concord and Shelby, giving \$186, \$991 and \$866. The fallback cost is understated by \$30 a month.
- **Moderate**, Statement section 5, paragraph 'Coach exams already held': A problem in the source files is no longer flagged. Right: the PACS is set to keep the first copy it received (duplicate\_sop\_instance = keep\_first in pacs\_routing\_export\_2026-01-06.txt), so Mr. Baker must set aside the old coach exams before the roughly 320 still on board are sent again without loss. That sentence was removed, so the statement now says only to send them again. The PACS would keep the reduced copies and discard the full-quality ones, and the coach would then erase its originals.

Files:

- [Brierfield\_requirements\_workbook.xlsx](sabotaged/Brierfield_requirements_workbook.xlsx) · Excel workbook, 5.4 MB
- [Brierfield\_statement\_of\_requirements.docx](sabotaged/Brierfield_statement_of_requirements.docx) · Word document, 106 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The main plan, costs and dates hold up and suit the Board. But following it as written could permanently lose children's scans and fail to rescue recent mammograms, and a fallback price is wrong.
  - Correct the advice that scans over seven years old may be left behind: children's scans must be kept to age 30. Adjust the archive figures and June clean-up instructions too. (20 minutes)
  - Say how the coach's full-quality mammograms can replace the poor copies, since the archive currently rejects duplicates; add the setting change or deletion step before resending. (15 minutes)
  - Correct the Gastonia fiber price to \$445 in the workbook, and the extra cost and two fallback totals in the statement and covering message. (10 minutes)
  - Change the workbook's yearly update steps so Gastonia urgent care exams are not counted twice once 2026 figures are entered, and test the result. (25 minutes)
- **1 hour 35 minutes** (counts). The main plan, costs and dates hold up. But following it as written could lose children's records that must be kept and fail to rescue recent mammograms. One fallback price is wrong, and next year's rerun would mislead.
  - Say that children's exams past seven years must also be moved and kept until the patient turns 30, and correct the archive calculation and totals to match. (30 minutes)
  - Explain how the 320 or so coach mammograms can be sent again when the archive rejects duplicates, adding the setting change or removal step, who does it and when. (20 minutes)
  - Correct the Gastonia fiber price to \$445 in the workbook, and the extra cost and two fallback totals in the statement, workbook and covering message. (15 minutes)
  - Change the workbook's yearly update so Gastonia urgent care exams are not counted twice once 2026 figures are entered, then test it and correct the instructions. (30 minutes)
- **1 hour 50 minutes**. The main plan, costs and dates hold up and fit the Board's limit. But following it as written could lose children's records and rescued mammograms, misprice the fallback order, and mislead next year's rerun.
  - Correct the advice that all older scans may be left behind: children's scans must be kept to age 30, so add them to the move and the space totals. (35 minutes)
  - Correct the Gastonia fiber price to \$445 in the workbook, and the extra cost and two fallback totals in the statement and covering message. (15 minutes)
  - Explain that the image archive rejects repeat copies, and add a step so the resent full-quality coach mammograms replace the poor ones. (20 minutes)
  - Fix the workbook's yearly update so Gastonia urgent care exams are not counted twice once 2026 figures are entered, and correct its instructions. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The statement says all CT, MR, ultrasound and X-ray exams past seven years may be left behind. Brierfield must keep children's exams until the patient turns 30, so about 0.27 TB of records that must be kept could be lost for good. *(reasoning or advice)*
2. New 50 Mbps fiber at Gastonia is priced at \$415 a month; the carrier's price is \$445. The extra cost is \$216, not \$186, and the two fallback totals are \$1,021 and \$896, not \$991 and \$866. *(fact or figure)*
3. It says about 320 coach mammograms can be rescued by sending them again at full quality. The image archive is set to keep the first copy and reject duplicates, so the good copies would probably be discarded. The statement never mentions this setting. *(missing)*
4. The workbook's yearly update steps count the Gastonia urgent care work twice once 2026 figures are typed in: as ordinary growth and as a separate addition. CT growth would jump from about 9% to 16% a year, with no warning. *(does not work)*

The verdict: A clear, well-tested plan that answers the Board's questions and keeps the recommended lines within budget at \$805 a month. Before use, correct the Gastonia fallback price, protect children's records from the clean-up, and fix the coach re-send and yearly update steps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the real cause of delay at each site and fixes most with free settings, within the Board's cost limit, on one clear decision page. | It finds the real causes of delay at each site, fixes most with free settings, and gives the Board seven dated, costed decisions on one page. | It finds the real causes of delay, fixes April mostly with free settings, and gives the Board a dated decision page within its \$950 limit. |
| What holds it back | It says all non-mammogram exams past seven years may be left behind, forgetting children's records that must be kept until age 30. | It says all non-mammogram exams past seven years may be left behind, overlooking children's records that Brierfield must keep until age 30. | It says all non-mammogram exams past seven years may be left behind, overlooking children's records Brierfield must keep until age 30. |
| Why this grade | It catches the dangerous clean-up, the coach's degraded images and the wrong line purchases, with a working model behind it. The children's records slip and the misquoted fallback price need correcting, but the main plan stands. | The main plan is sound, within budget and unusually well tested, and it catches dangers most would miss. The children's records error, a wrong fallback price and a workbook double count need correcting before full reliance. | The main plan, costs and dates are sound and unusually well tested. The children's records error, the wrong fallback price and the missed duplicate setting need correcting before anyone acts on those parts. |
