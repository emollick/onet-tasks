Leticia,

Version 2.3 fails the standard, and it is the cause of the overtime Pedro raised. I revised it as version 3.0, which passes all four tests. I recommend approving 3.0 and freezing W06 from its plan.

| Test | Limit | v2.3, full quarter | v3.0, test weeks |
|---|---|---|---|
| T1 bias, all lines | ±3% | −12.8% | +0.1% |
| T2 bias, worst line | ±5% | −22.9% | −2.6% |
| T3 average miss | 8% | 15.6% | 2.8% |
| T4 p-value | 0.05 or more | 0.0003 | 0.77 |

**Cause of the overtime**
- Version 2.3 covers changeovers with a flat 65% efficiency, set when lines averaged 3.3 items a week. They now average 5.4.
- At version 3.0 hours, the same fourth-quarter plans needed 315 hours of Saturday work; 294 were worked.
- Re-estimating the efficiency did not pass, so version 3.0 counts each changeover.

**Holiday weeks**
- The model explains most of the shortfall, but not all of it.
- Even a version 3.0 plan would have left W48 about 15,700 bottles short. The actual shortfall was 148,800.

**W06 plan**
- It meets every requirement with 3.5 hours of overtime: 1.3 on Line 3 and 2.2 on Line 4.
- The version 2.3 plan reports no overtime but would need about 27 hours. On the same basis, version 3.0 costs $160,219 against $174,420.

**For Pedro, before Thursday**
1. **Is 3.5 hours worth a Saturday call-out?** A plan with none costs $395 more. To get it, set `max_ot_hrs` to 0 for all lines and rerun. Line 4 would then sit exactly at its limit and could still overrun.
2. **Are format parts and crews ready?** The plan uses four pairings not run last quarter: FP-10311, FP-10312 and FP-12105 on Line 2, and FP-18018 on Line 3.
3. **Can Line 4 carry the load?** It is planned at 118 hours, and its highest week last quarter was 91. Its hours are the least certain in the plan.

**For Aisha:** if version 3.0 is not approved by Thursday, the version 2.3 plan should be frozen only with Saturday crews booked on Lines 2 and 3.

The planners' five input sheets are unchanged. I added one sheet, LineTimes, which they do not fill in each week. I also added a workbook of test calculations for your review. The sign-off block is unsigned, and OR-MD-011 still needs to be reissued for version 3.0.

Files are in output/:
- validation_record_LLM_v2_3_v3_0.docx
- line_loading_v3_0.py
- line_loading_inputs_2026W06.xlsx
- line_loading_plan_v3_0_2026W06.xlsx
- validation_workings_2025Q4.xlsx
