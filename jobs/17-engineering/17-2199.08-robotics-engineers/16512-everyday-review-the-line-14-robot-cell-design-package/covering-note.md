Monique,

The EF-118 and the check calcs are done. My return code is C, with nothing released, so Jerry can't start cutting the gripper or the guarding on Friday. Seven Cat 1 and five Cat 2 comments are open.

The main problem is that Tri-Basin added a quick changer to the gripper in Rev B but ran their calculations on the Rev A tool, which is 1.83 kg lighter and 40 mm shorter.

**With the tool as drawn**

| Check | Tri-Basin | Mine | Limit |
|---|---|---|---|
| Wrist moment, 75 mL jars | 40.9 Nm | **49.0 Nm** | 46.8 Nm |
| Light curtain distance needed | 824 mm | **936 mm** | 830 mm shown |

**Other Cat 1 comments**
- **Cycle time:** VC-1030 and VC-1034 need 3.60 s, and the only cycle submitted is 3.95 s. Tri-Basin checked only the 12-up format.
- **Fence gap:** they answered 150 mm, but the drawing still says 230 mm against a limit of 180 mm.
- **Simulation:** it was run at too low a payload. The effect is small, but the URS requires a rerun.
- **Format change (A-03) and light curtain access (B-05):** see the questions below.

**Albert's 11 comments**
- **Closed (7):** A-02, A-04, A-05, A-07, A-08, A-09 and A-11.
- **Still open (2):** A-03 and A-06.
- **Replaced by new comments (2):** A-01 by B-01, and A-10 by B-03.

**If Jerry pushes on schedule:** 936 mm works for any load up to 25 kg, so he can fix the guarding without waiting for the gripper redesign.

**Questions for you**
1. Are you comfortable leaving A-03 open? The changer is there, but it releases the whole tool, not the cup plate, and the parts list has no second tool. Moving the quick release to the cup plate could remove the changer, which would also fix the wrist moment.
2. Do you agree with Cat 1 on B-05? Someone can step through the light curtain opening and stand inside undetected, and no reset is shown. The URS doesn't spell this out, so Bernice may want a say.

**Before you send it**
- I put 01/15/2026 as the return date; change it if it goes out another day. Your approval line is blank.
- The clamp comment (B-06) uses dimensions I scaled off the drawings, so it asks them to confirm.
- The mesh distances in B-10 are from memory of ISO 13857, so check them against our copy.
- The simulation report, the tunnel guard drawing (GA-02) and the supplier data sheets weren't in the package.

Igor

Files are in /work/output:
- EF-118_DRR-25-114-03.xlsx
- DRR-25-114-03_R2_Check_Calcs.xlsx
