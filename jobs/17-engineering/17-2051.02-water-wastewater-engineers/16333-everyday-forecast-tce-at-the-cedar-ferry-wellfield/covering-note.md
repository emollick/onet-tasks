Theresa,

The memorandum, the results workbook and the model files are ready. **We recommend Plan D (Well 5 off, Well 7 at 230 gpm), provided Well 7 passes a pumping test at 230 gpm before July 1.** It is the only plan that adds the 100 gpm and keeps every pumping well under the MCL.

| Plan | EP-001 peak (ug/L) | EP-001 under MCL through 2055 | Highest well peak (ug/L) | All pumping wells under MCL |
|---|---|---|---|---|
| A | 0.78 | Yes | 2.10 (Well 3) | Yes |
| B | 6.67 | **No**, reaches it Jan 14, 2038 | 10.87 (Well 5) | **No** |
| C | 4.17 | Yes, by dilution | 15.19 (Well 5) | **No** |
| D | 0.16 | Yes | 0.62 (Well 3) | Yes |

Plan B fails at all three Kd values. It reaches the MCL at EP-001 in 2036 with Kd halved and in 2041 with Kd doubled.

**Before this goes to Council**
- **Well 7 may not be able to carry Plan D.** It tested at 260 gpm. If demand follows the 2025 seasonal pattern, it would need about 302 gpm in August. At 230 gpm, the pumping level sits at about the top of the screen. The memo gives the test and operating conditions.
- **Do not count on Well 5 as the backup under Plan D.** The plume edge ends up beside it. Our checks put TCE there anywhere from 0.5 to 11 ug/L, depending on the solution method.
- **Plan D is not clean forever.** Carried past 2055 as a check, it reaches 0.5 ug/L at EP-001 in 2071.

**Before this goes to TCEQ**
- **The runs did not use MODFLOW.** It was not available, so we used CFGWM-FV 1.0, a Python code written for this task order that solves the same equations. It matches all 32 calibration heads to within about 0.005 ft and every water budget line to within 1 ft3/d.
- **A second, separately written solver gave the same MCL result for every plan.** The zip also has MODFLOW 6 input files for all six runs. They have not been run, and should be before anyone seals the memo.
- **Treat the dates as good to a few years at best, not to the day.** The transport parameters were used as given and have never been calibrated to the plume's history. Plan D staying under the MCL is firm, but staying under 0.5 ug/L is less certain.

Assumptions are in Section 7 of the memo. The memo is marked as an unsealed draft and dated February 24.

Files are in output/:
- TO11_Technical_Memorandum.docx
- TO11_Results_Workbook.xlsx
- TO11_Model_Files.zip
