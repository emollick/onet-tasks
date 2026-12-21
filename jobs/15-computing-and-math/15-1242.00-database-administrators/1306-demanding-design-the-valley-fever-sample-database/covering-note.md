Leilani,

The data model is ready for April 17, and all five files you asked for are in `output/`. I ran the script on an empty PostgreSQL 16 database, loaded all the March 31 files and took the answers from that load. A separate calculation made straight from the files gave the same answers.

**Please look at these before the 17th**
- **15 vials were shipped that the owner's consent did not allow.** In nine of them the owner had withdrawn. Five of those nine withdrawals were already in the tracker on the ship date.
- **120 vials stopped by an owner's withdrawal are still on hand.** Please treat them as on hold until you and Christina decide.
- **F-02 also failed, on July 19, 2025.** I found no sign that anyone noticed. All 568 vials in it count one thaw.
- **Your extract layout cannot take 433 of the 3,872 vials.** Most are older vials whose label was reused, or pooled serum. The extract view leaves them out and a companion view lists each one with the reason.

**The eight answers**

| Question | Answer |
|---|---|
| 1. Different dogs | 171, under 174 subject numbers |
| 2. Draws over 8 hours | 15 |
| 3. Vials thawed when F-03 failed | 635 |
| 4. On hand at 0, 1, 2, 3, and 4 or more thaws | 1,691 / 1,127 / 305 / 165 / 28 |
| 5. Could go to Rincon | 986: 757 serum, 215 whole blood, 14 DNA |
| 6. Shipped against consent | 15 |
| 7. Dogs in pool PL-07 | 14 |
| 8. Month 6 IgG a quarter or less | 72 of the 141 that could be compared |

The memo gives the subject, draw and vial numbers behind these, and the microliters from each dog in PL-07.

**What I assumed**
- Chinle and Gallup write their tube cards in local time with daylight saving. If they do not, question 2 becomes 10.
- TUC-016 and FLG-019 are the same dog. Everything matches except the microchip, because both copies of the number are damaged in the workbook.
- "AC" on a serology report means no titer could be read.
- "Assay development" needs only the owner's tick for other laboratories.

**What we need from you:** page 3 of the memo lists eight decisions and what the model does until you answer. The first is the most pressing: is the companion file acceptable until your August release?

The owner phone number shown as an example in the dictionary has its last four digits masked. My trial load, with owner phone numbers in it, is still on the work machine in `/work/scratch` and a test database. I could not delete them from here, so someone should clear them.
