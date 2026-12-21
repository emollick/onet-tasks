# Verify nine patients' radiation dose calculations: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/29-healthcare/29-2036.00-medical-dosimetrists/22833-demanding-verify-nine-patients-radiation-dose/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/29-healthcare/29-2036.00-medical-dosimetrists/22833-demanding-verify-nine-patients-radiation-dose/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [WRO\_Linac1\_Independent\_Verification.xlsx](output/WRO_Linac1_Independent_Verification.xlsx) · Excel workbook, 84 KB
- [WRO\_Linac1\_Verification\_Letter.docx](output/WRO_Linac1_Verification_Letter.docx) · Word document, 42 KB

## The covering note the AI wrote with it

Dear Dr. Moore:

Attached are my letter report (three pages) and the Excel workbook. Five of the nine patients may proceed Tuesday, one of them only on a condition. Three need a correction first, and one I could not verify.

**On receipt.** Please check with Mr. Miller whether WRO-25097 and WRO-26011 must be reported under the state rules, and by what deadline. I have not assessed that.

**Needed by the close of Friday, January 16.** Please ask K. Reid, CMD, to do two things:
1. Send me the WRO-25121 plan export (DICOM RT plan) together with contour or depth data. I need both. With them I will report by noon Monday.
2. Recalculate WRO-25097 fractions 14 to 21 as they were treated.

**No one should be treated Tuesday until Mr. Miller has told Mr. Gomez in writing which outputs are in effect.** On December 27 the 6X output appears to have been set about 2.9% below what the planning system expects. This affects every 6X patient treated since, including any not on this list. I recommend restoring it and leaving planned MU alone.
- **If it is restored:** WRO-26003, and WRO-25097 once its wedges are corrected, are treated at planned MU.
- **If it is left as it is:** hold WRO-26003, WRO-25097 and WRO-25121 unless you and Mr. Miller accept the difference in writing. All three are within 0.3% of the PP-14 limit, too close for an output measurement to settle.

Mr. Miller made the December 27 adjustment, so please also arrange a check by a second physicist or mailed dosimeters.

**May proceed at planned MU, after the output notice:** WRO-25104, 26008, 26005 and 26007. **WRO-26003** may proceed only if the notice clears it by number.

**Do not treat until corrected, on written order:**
- **WRO-25097, left breast:** The two tangent wedges have been exchanged in record and verify since fraction 14. The breast point total looks normal only because the two errors offset. The plan is W15 medial and W30 lateral, with MU unchanged. Fraction 22 may be given Tuesday once the wedges are corrected, the order is signed and the output notice clears this patient by number.
- **WRO-26011, T-spine:** The hand calculation left out the distance correction, so each fraction gave about 358 cGy, not 400. I support 498 MU at the present 6X output, or 483 MU if it is restored. Tuesday is the third fraction, so please write this order first.
- **WRO-26009, preauricular skin:** The sheet did not divide by the 90% line and used the wrong effective distance. I support 365 MU, not 311. Record and verify does not record the 5 x 5 insert, so a second person should check it at the machine.

**The January 3 wedge edit.** Record and verify shows it under the initials FG. The output log notes a record and verify software update that same weekend, so I cannot say how the change came about. Please have K. Reid re-enter the wedges from the approved plan, and have someone other than the user who made that edit verify them. Other patients with wedges should be checked against their plans as well.

**Not verified, please hold:** WRO-25121, prostate. Release needs the 6X output restored, one passed check, and Mr. Miller's written release. The check is either mine of the plan, or his chamber measurement with both arcs combined within 3% of plan. Your procedure PP-17 governs that measurement and was not enclosed; if its limit is tighter, it applies.

**Your decisions**
1. Do you wish to recover the 85 cGy shortfall on WRO-26011? The MU for that option are in the letter.
2. How should the last three fractions of WRO-25097 be given? Please review the recalculation before fraction 23 on Wednesday, January 21.
3. Do you accept WRO-26009 without bolus? At 365 MU the skin surface receives about 229 cGy per fraction, 92% of the 250 prescribed. Please confirm before the first fraction.

Dose delivered through January 14 is in Table 2 of the letter; the WRO-25121 figure is an estimate. The letter also lists what was not enclosed and what I assumed. The main assumption is that this week's service does not change any output.

The attached letter is unsigned. I will send you a signed copy for the physics QA binder; please file that one.

Respectfully,

Patricia Stewart, CMD
Gandy Dosimetry Associates, LLC

Attachments:
- WRO_Linac1_Verification_Letter.docx
- WRO_Linac1_Independent_Verification.xlsx
