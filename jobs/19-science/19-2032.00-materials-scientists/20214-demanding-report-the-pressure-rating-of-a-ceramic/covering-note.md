Floyd,

I've attached the liner report (Word, 10 pages) and the calculation workbook (Excel). It isn't the easy one you hoped for: we can't support 2,000 psi and 20 years.

**Nameplate: 1,500 psi.**
- **Why not 2,000:** your spec wants a proof test hard enough that any liner that passes will last. For 2,000 psi that takes a 5,836 psi proof, and your stand stops at 4,800. 1,750 doesn't fit either.
- **Margin at 1,500:** it is thin. On best-fit values, the weakest liner that passes has 29 years of your specified duty in it. The 95% lower bound is only about 3 years.
- **Going higher:** it takes electrode holes without drill cracks, a stronger stand and new burst tests.

**Why 88 against 374 MPa misleads:** 374 is for smooth bars broken in seconds in air. The liners break from core-drill cracks in the electrode holes, at about 230 MPa. Those cracks also grow slowly in brine.

**Proof test: 4,700 ± 50 psi on the bare liner.** Ramp at 500 psi/s, hold 2 seconds, then dump. A 3,000 psi proof is gentler than your own assembled test at 2,000 psi, so it would prove nothing. Bryan's steel-body recipe would break about 16% of the liners instead of about 4%.

**Losses: about 4 in 100.** Buy 264 for the 240 meters, with an option on 16 more. The estimate rests on 12 liners, so the true rate could be as high as 14%.

**Changes needed on your side**
1. Do the electrode fitting and lapping (op 30) before the proof test (op 20). Lapping afterwards can add cracks that no test has seen.
2. Put an upper limit of 18.5 kN on the clamp load. The spec gives only a nominal 18.

**Questions for you**
1. Is a best-fit rating enough for the review? I followed the spec, which says yes. If you want the lower bound to clear 20 years too, use the 1,250 psi label with the same proof test. On a header run like HDR-3, the 1,500 psi liner clears it as well.
2. Can you hold the clamp to 18.5 kN? I assumed exactly 18. If you can't, use 1,250 psi.

**Before it goes to Cimarron**
- The Reviewed and Approved lines are blank and need signing here.
- Report number 26-031 was the next free one on May 1 and needs checking against our log.
- HDR-3 ran slightly above your 65 °C limit for 707 hours last year, so settle that with Lori.
- Section 7 has your loss rate and buying numbers. Decide whether you want Cimarron to see them.

For Brian: the workbook runs on live formulas from the raw data. The few results that came from code are marked in amber.

Files are in output/:
- TCTC-R-26-031_HP-2_liner_report.docx
- TCTC-R-26-031_calculations.xlsx
