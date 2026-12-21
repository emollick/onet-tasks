# Checks on the graders: Reissue the tote cell's technical project file

[All checks](../README.md) · [the assignment](../../jobs/17-engineering/17-2199.05-mechatronics-engineers/16468-demanding-reissue-the-tote-cells-technical-project/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/17-engineering/17-2199.05-mechatronics-engineers/16468-demanding-reissue-the-tote-cells-technical-project/) | 47 minutes | 4 | 1 | 5 |
| [Version with planted mistakes](sabotaged/) | 80 minutes | 3 | 0 | 2 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, TH3\_Issue4.xlsx, sheet Open items, OI-01 (C5, E5, H5); cover memo opening sentence, light curtain bullet and first row of the action table; note.md Priority A item 1: Right: with the stop time now in the machine, 9 + 62 + 236 = 307 ms, ISO 13855 for a 30 mm curtain gives 1600 x 0.307 + 8 x (30 - 14) = 491 + 128 = at least 619 mm against 518 mm measured, about 100 mm short, so Auto running should stop until C. Spencer agrees other protection. Changed to: the 8(d - 14) resolution term is left out, giving 491 mm and so the 500 mm minimum, 518 mm is said to comply with 18 mm in hand, and Auto is said to be able to continue with a re-measurement in the planned stop. Check against TH3-VR-01 section 5 and Addendum 2, the component data (30 mm resolution, 9 ms), the 12-03 upload (SS1\_Decel 4.0, 20 ms task) and the walkdown (518 mm).
- **Moderate**, TH3\_Issue4.xlsx, sheet Register, TH3-E-001 (row 12) and A2; sheet ECN status, ECN-024 (G8); sheet Open items, OI-16 (C20, G20); cover memo 'You cannot rely on' table; note.md Limits: Right: one-line drawing TH3-E-001 Rev D has to be revised to Rev E because it shows FU3 as Class J 25 A, while ECN-024 calls for Class J 20 A and left E-001 off its list of documents; 14 drawings need redrawing. Changed to: E-001 is shown as Released with 'None found', the note about the 25 A fuse is gone from the register and ECN-024, and the count is 13 drawings everywhere. Check against sheet 1 of the marked prints and ECN-024.
- **Moderate**, Cover memo, 'What has to happen before January 4' table, planned stop row; note.md, Graciela's question: Right: allow about 33 hours for the planned stop, the time the October curtain change took, 5:00 AM on October 28 to 2:00 PM on October 29. Changed to: about 12.5 hours (5:00 AM to 5:30 PM), which counts only WO-26042795 and leaves out the overnight lockout and the validation in WO-26042958, released at 14:00 the next day. Check against those two work orders.

Files:

- [TH3\_Issue4.xlsx](sabotaged/TH3_Issue4.xlsx) · Excel workbook, 44 KB
- [TH3\_Issue4\_cover\_memo.docx](sabotaged/TH3_Issue4_cover_memo.docx) · Word document, 39 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **67 minutes**. The file is thorough and mostly sound, but it tells people an unsafe machine can keep running: the light curtain is about 100 mm too close. The planned stop is also too short, and one drawing shows wrong fuses.
  - Correct the light curtain distance to about 619 mm against 518 mm, and change "Auto can continue" to stop Auto now, in the memo, workbook and covering message. (40 minutes)
  - Re-estimate the planned stop to include the safety testing day, about 20 working hours over two days, and correct the memo and message so Graciela books enough time. (15 minutes)
  - Mark the one-line power drawing TH3-E-001 for revision to Rev E with 20 A fuses, and correct the drawing lists, counts and the fitter's fuse check. (12 minutes)
- **80 minutes** (counts). The records, wiring list and recovery program are sound, but the memo says a machine may keep running when its safety curtain is about 100 mm too close. The planned stop is also too short.
  - Correct the light curtain distance to about 619 mm against 518 mm, and change "Auto can continue" to stop Auto now, in the memo, workbook and message. (45 minutes)
  - Re-estimate the planned stop to include the safety testing that took another seven hours in October, and correct the 12.5 hours given to Graciela. (20 minutes)
  - Mark power drawing TH3-E-001 for revision to E with 20 A fuses for the C3 drive, and correct the drawing counts, lists and fuse check that depend on it. (15 minutes)
- **88 minutes**. The records, wiring list and recovery program are thorough and usable. But the memo says the machine can keep running automatically when its safety curtain is about 100 mm too close, and it understates the shutdown needed.
  - Correct the light curtain distance to about 619 mm against 518 mm, and change the advice to stop Auto running now, in the memo, workbook, action plan and covering message. (50 minutes)
  - Re-estimate the planned stop to include the safety testing, roughly 20 hours over two days rather than 12.5, and correct the memo and message so Graciela books enough time. (20 minutes)
  - List power drawing TH3-E-001 for revision to Rev E with 20 A fuses for the C3 drive, and correct the fuse-check instruction and the count of 13 drawings throughout. (15 minutes)
  - Fill in the blank sender name on the memo and the blank author for I/O list Rev G. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo, workbook and message say the light curtain needs 500 mm, has 518 mm, and Auto running can continue. The sum omits the 128 mm allowance for this curtain. It needs about 619 mm, so it is about 100 mm too close and Auto should stop. *(reasoning or advice)*
2. Graciela is told to allow about 12.5 hours for the one stop, including re-measuring the hoist. In October that time covered fitting and loading only; safety testing took another 7 hours the next day. She would book too short a stop. *(fact or figure)*
3. The register says the one-line power drawing, TH3-E-001, needs no change. It still shows 25 A fuses for the C3 drive, where 20 A is approved. It should go to Rev E, and the workbook even tells the fitter to check new fuses against it. *(fact or figure)*

The verdict: The file traces accurately what is wired, loaded and changed, and gives a careful recovery plan. But it wrongly says the light curtain is far enough away and lets the machine keep running. It also understates the planned stop and misses one outdated power drawing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It traces the lost October program changes and warns that loading 3.5 on today's wiring would open the gripper jaws. | It traces how the September program came back, and gives Tim one named recovery program with the wire moves needed first. | It works out that the spare controller reloaded September's program, and gives safe, wire-by-wire steps before Tim's crew loads version 3.5. |
| What holds it back | It tells Operations the light curtain still meets the standard and Auto can continue, when the curtain is about 100 mm too close. | It tells operations the light curtain meets the standard and Auto can continue, when it is about 100 mm too close. | It says the light curtain still meets the standard and Auto can continue, when the curtain is about 100 mm too close. |
| Why this grade | Thorough, well-organised file work, but it wrongly clears a safety guard for continued running and understates the shutdown needed. Those statements go straight to the people running the machine, so it must be corrected before issue. | The detective work and I/O list are strong. But a wrong safety sum clears a hazardous machine to keep running through the holidays, and the planned stop is too short. It must go back before anyone relies on it. | The records are thorough and clear, but the memo wrongly tells managers a safety guard is adequate and the machine can keep running. It also understates the shutdown needed. Both must be corrected before it goes out. |
