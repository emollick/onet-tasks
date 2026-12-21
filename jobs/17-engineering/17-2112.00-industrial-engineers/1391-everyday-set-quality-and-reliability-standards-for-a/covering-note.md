Winona,

FPS-240 Rev A and its calculation workbook are attached. The standard is ready for signature, but **it can only issue as Preliminary**. Flow is class A and misses its capability objective. Under QP-14 section 9, product may ship only with 100% final test to the production test limits until that gap closes.

**Objectives set**

| Item | Pilot or test result | Objective |
|---|---|---|
| First-pass yield | 96.7% (116 of 120) | 96.5% |
| B10 life, actuations | 582,007 lower bound | 550,000 (the specification requires 500,000) |
| Warranty reliability, heavy duty | 98.3% lower bound | 98% |
| 12-month returns per 1,000 | 16.96 for the SF-200 | 10.9 |

Sensing range, shut-off delay and leak rate meet their Ppk objectives. The production test limits are in section 2 of the standard.

**Gaps, with proposed owners and dates**

- **Flow, Ppk 1.46 against 1.67.** The average is too high, at 0.462 gpm. It needs to be 0.4568 or less.
  - Adam checks the supply pressure and flow meter on test station FT-03 by 27 March. An error of about 1 psi would be as large as the shift needed.
  - If the station is right, Caleb re-targets the regulator insert, with the gap closed by 15 May. I have no supplier lead time behind that date.
- **Standby current, Ppk 0.96 against 1.33 (class B).** The average is on design, but the unit-to-unit spread is too wide. Caleb finds and tightens the part that varies, probably the voltage regulator, by 29 May.

**To raise at the review**

- **FT-03 limits:** In the pilot, FT-03 judged units against the PS-240 limits. The production test limits must be loaded before the first shipment. This has no owner yet; I suggest Adam.
- **Control module:** The humidity report (VR-2607) is due 30 April, ten days after production starts. I took no reduction for that cause. If it passes, the returns objective becomes 10.0.
- **Life test unit 7:** The lab logged it as flooded by a burst hose, not a product failure, so I kept it as suspended. Counted as a failure, the B10 lower bound would be 494,913, below the requirement.

**Data left out:** Lot P1 is excluded from sensing range and yield because it was built with the earlier firmware. Section 8 lists everything else left out.

I left the signatures and approval dates blank, and the issue date reads "On signature".

Files are in output/:
- FPS-240_RevA.docx
- FPS-240_calculations.xlsx
