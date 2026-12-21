Michelle,

I've done the Excel workbook and filled in the ECR. The resistor change works with no new layout: all 12 pilots calculate inside ES-2150-07 from -40 to +85 °C. This is calculated from Justin's bare-module data. No Rev E board has been built yet, so the January chamber run is the proof.

**The change**
- **R7:** 8.25k to **14.3k**, P/N 61-1434. Watch out for 61-1433, which is 1.43k.
- **R12:** 681 to **634 ohm**, P/N 61-6342.
- **R8:** seven pilots get R8A, four get R8B, and 26-11410 gets neither. Justin can build from the first sheet, Build table.

| Worst of 12 pilots | Limit | Rev D board | Rev E board |
|---|---|---|---|
| Span error | ±1.0 % | +2.34 % | +0.79 % |
| Zero error | ±0.30 % FS | +1.28 % | -0.12 % |
| Span trim needed | ×0.90 to ×1.10 | ×1.16 to ×1.28 | ×0.95 to ×1.05 |

Justin was right about the span trim: every new module is out of range on a Rev D board.

**340 boards:** these can be reworked by swapping R7 and R12 and retesting, and there are enough parts on hand. I assumed the 12 pilot boards come from this lot. I recommend holding the other 328 until the pilots pass.

**Wei's rule:** it is in section 6 of the ECR, and the workbook has a calculator for it. On the pilots, the three fixture temperatures pick the same R8 as all seven chamber temperatures.

**Before the board meets**
1. **Some production modules won't compensate.** Tamsen's limits are wider than what the pilots showed, and a module at those limits would reach about 1.8 % span error. Wei's rule holds these modules; my rough guess is a few per hundred. Purchasing should ask Tamsen for the actual spread.
2. **Span margin is thin.** With resistor drift stacked against us, the worst pilot goes from 0.79 % to 0.98 %.
3. **The outdoor rating needs one more check.** Amplifier and reference drift are covered by ES-2150-08, which I don't have. Please confirm it covers -40 to +85 °C before Hector promises anything to the mills.

**Questions for you**
- Can Rev E keep part number 2150-0310? Rev D and Rev E boards are not interchangeable. I kept the number, as you asked, and flagged it for the board.
- Are Wei and Quality happy with hold limits of 0.25 % FS zero and 0.90 % span? Those are my proposals, set a little inside the spec.
- Can Wei fill in the document numbers and revs for the final cal instruction and the bare-board test limits? I marked them in section 1.

I dated the ECR today, so change that if you log it Tuesday. Approvals are blank.

Files are in output/:
- 2150_RevE_compensation.xlsx
- ECR-26-0187_2150_RevE_compensation.docx
