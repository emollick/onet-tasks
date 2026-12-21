# Revise plant operating limits for renewed permit

[All jobs](../../../README.md) › [Management](../../README.md) › [Biomass Power Plant Managers](../README.md) › everyday assignment for O\*NET task 15471

> **O\*NET task:** Review biomass operations performance specifications to ensure compliance with regulatory requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check every line of a biomass plant's operating specification against its renewed air permit and latest source test, then issue the corrected specification and compliance matrix. |
|:---|:---|
| Employer (invented) | Potrero Point Operating Services, Inc., San Francisco, CA |
| To hand over | Revised operating specification (Word) and completed compliance review matrix (Excel) |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 18) |
| Left for a person after the AI | **10 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER CF-2026-0388**  
> **System:** Compliance Tracker, Potrero Point Operating Services, Inc., San Francisco  
> **Opened:** Tuesday, October 13, 2026  
> **From:** Cheryl Lockhart, Environmental Compliance Manager  
> **Assigned to:** Tunde Duncan, Plant Manager, Cedar Flat Biomass Power Plant  
> **Copy:** Opal Rahman, Vice President, Operations  
> **Due:** Wednesday, October 21, 2026, 17:00  
> **Subject:** OPS-100 review against renewed permit PTO 26-0417
>
> Tunde,
>
> The renewed permit takes effect November 1. OPS-100 Rev 6 was written to the old one. Review every line of Rev 6 against PTO 26-0417 and the August 18 source test, and prepare Rev 7.
>
> Hand over two files:
>
> 1. **OPS-100 Rev 7, Word (.docx).** The complete specification, ready for my check and Opal's signature, effective November 1, 2026. Follow Sections 3 and 6 for settings, rounding, line numbers and the Rev column. Every permit citation must carry the new condition number. Leave the signature and date cells blank.
>
> 2. **Form OPS-F-12, Excel (.xlsx), completed.** Sheet A: every Rev 6 line, including those that do not change, then each line you add. Show the arithmetic for every limit that is converted or taken from test data. Sheet B: all 38 permit conditions.
>
> Where a September average in the DCS tag list falls outside a Rev 7 normal range or setting, say so in Remarks and state what the plant has to change before November 1.
>
> Josiah loads the DCS from Tables 1 and 2 on October 29, exactly as printed. Tag, averaging period, alarm and action limit must be right on every line.
>
> Attached:
> - OPS-100_Rev6_Operating_Performance_Specification.docx
> - PTO_26-0417_Permit_to_Operate.pdf
> - Source_Test_Report_SV-26-0918_Summary.pdf
> - Source_Test_Process_Data_2026-08-18.xlsx
> - DCS_Tag_List_2026-10-09.xlsx
> - OPS-F-12_Compliance_Review_Matrix_blank.xlsx
>
> Cheryl Lockhart  
> clockhart@potreropointops.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DCS\_Tag\_List\_2026-10-09.xlsx](inputs/DCS_Tag_List_2026-10-09.xlsx) · Excel workbook, 7 KB
- [OPS-100\_Rev6\_Operating\_Performance\_Specification.docx](inputs/OPS-100_Rev6_Operating_Performance_Specification.docx) · Word document, 46 KB
- [OPS-F-12\_Compliance\_Review\_Matrix\_blank.xlsx](inputs/OPS-F-12_Compliance_Review_Matrix_blank.xlsx) · Excel workbook, 9 KB
- [PTO\_26-0417\_Permit\_to\_Operate.pdf](inputs/PTO_26-0417_Permit_to_Operate.pdf) · PDF, 53 KB · marked "simulated" for this repository
- [Source\_Test\_Process\_Data\_2026-08-18.xlsx](inputs/Source_Test_Process_Data_2026-08-18.xlsx) · Excel workbook, 9 KB
- [Source\_Test\_Report\_SV-26-0918\_Summary.pdf](inputs/Source_Test_Report_SV-26-0918_Summary.pdf) · PDF, 44 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OPS-100\_Rev7\_Operating\_Performance\_Specification.docx](output/OPS-100_Rev7_Operating_Performance_Specification.docx) · Word document, 46 KB
- [OPS-F-12\_Compliance\_Review\_Matrix\_OPS-100\_Rev7.xlsx](output/OPS-F-12_Compliance_Review_Matrix_OPS-100_Rev7.xlsx) · Excel workbook, 22 KB

OPS-100\_Rev7\_Operating\_Performance\_Specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OPS-100_Rev7_Operating_Performance_Specification.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OPS-100_Rev7_Operating_Performance_Specification.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Cheryl,
>
> OPS-100 Rev 7 and the completed OPS-F-12 are ready for your check. Of the 58 Rev 6 lines, 21 do not meet PTO 26-0417. Rev 7 adds four lines: 18A CO lb/h, 19A daily opacity, 23A ammonia slip and 27A quarterly urban wood metals sample. Signature and date cells are blank.
>
> **The plant cannot start November 1 the way it ran in September**
>
> | Line | September average | Rev 7 normal | Alarm / action / limit | Change needed before November 1 |
> |---|---|---|---|---|
> | 16 NOx, lb/MMBtu | 0.094 | 0.065 – 0.074 | 0.075 / 0.079 / 0.083 | **Over the new limit.** Raise urea. |
> | 17 NOx, lb/h | 5.6 | 3.7 – 4.7 | 5.1 / 5.4 / 5.7 | Over the action limit. Same fix. |
> | 10 Urea, gph | 11.5 | 15.5 – 17.0 | 17.4 / 17.9 / 18.3 | Start at about 16.3. |
> | 3 Heat-to-steam constant | 1.590 | 1.625 (fixed) | – | Enter the new constant in the DCS. |
>
> - **Urea range:** it is narrow, and I set it from September and August 18 test data. At 16.3 gph I estimate NOx near 0.069. Prove that with full 24-hour blocks in October.
> - **Upper end of urea:** in the test, more urea came with less ESP power, so do not go above 17.0 to chase NOx.
>
> **DCS load on October 29**
> - Lines 13, 16, 17 and 18 move to new tags because their averaging periods changed. Lines 18A and 19A put alarms on two more tags.
> - PTO 21-0417 stays in force until 00:00 on November 1. Josiah should keep the old alarms on JI-5200.24B, NOX-RATE.3H, NOX-MASS.3H and CO-CORR.3H until then, and clear them afterward.
>
> **Other work before November 1**
> - Clear plywood and OSB from the yard, since storing it is now prohibited too. Get new supplier certifications.
> - Change the start-up procedure: 12 hours maximum, ESP on by 250 °F, urea in service at 1,600 °F.
> - Set up every shift to phone the District within two hours.
> - Stop deleting records at three years. The permit now requires five.
>
> **Please check; these figures were not in the papers I had**
> - Rolling 12-month wood fired, against 31,990 BDT
> - Monthly urban wood share, against 15%
> - EG-1 test hours so far in 2026, against 30
> - Monitor data availability, against 95%
> - Ash silo filter readings, against 6.0 in. w.c.
>
> **My judgment calls**
> - **Lines 1 and 15:** I reset both normal ranges so steam, heat input and generation can all be held together. Steam is now 35.1 – 39.0 klb/h and generation 3.45 – 3.80 MW.
> - **Line 11 (multiclone):** its permit condition is gone, so it stays as an operating setting.
> - **Line 30 (ash moisture):** it stays at 20%, tighter than the permit's 15%.
> - **Line 32:** I matched the wording to the permit, so a reading of exactly 20% opacity counts. I left it at Rev 3 as a clarification.
> - **Lines 6, 7 and 14:** they now print "instant", as in the tag list. The settings are unchanged.
>
> **Questions for you**
> 1. Should Section 5.2 change? It requires recovery within one hour, which a 24-hour or 30-day average cannot show. I left it as written and suggest crews judge recovery on the live reading.
> 2. Do you want a hearing on any condition? By my count the request must reach the District by November 4, 30 days from its October 5 letter.
>
> Files are in output/:
> - OPS-100_Rev7_Operating_Performance_Specification.docx
> - OPS-F-12_Compliance_Review_Matrix_OPS-100_Rev7.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 3 |
| Without it | 8 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every control-system tag, averaging period, alarm and action limit is right, and all permit conditions are covered. The remaining slips are small side remarks or an openly explained labelling choice; none changes what the plant does.
- **Nothing** (the middle answer). Every tag, averaging period, alarm and limit to be loaded into the control system agrees with the permit and test data. The remaining slips are in remarks and one revision mark, and change nothing anyone would do.
- **Nothing**. Every tag, averaging period, alarm and action limit to be loaded matches the permit and test data. The remaining slips are in remarks, one openly explained revision mark and a rounded normal range; none changes what anyone does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. In the Remarks for line 17 on Sheet A, restate September's NOx mass with the new 1.625 constant as about 5.8 lb/h, over the 5.7 limit; keep the urea instruction.
- **8 minutes** (counts). In the Remarks for line 17 on Sheet A, recalculate September's NOx with the new constant (0.094 × 61.3 = about 5.8 lb/h) and say it exceeds the 5.7 limit.
- **10 minutes**. In the line 17 remark on Sheet A, restate September's NOx mass with the new constant (0.094 × 61.3 = about 5.8 lb/h) and say it exceeds the 5.7 limit.

**Confirmed mistakes**

Mistakes that matter:

1. The review form says September's NOx mass of 5.6 lb/h was 0.1 under the new limit. That uses the old heat-to-steam constant; with the new one it is about 5.8 lb/h, over the 5.7 limit. The fix given, more urea, is still right. *(fact or figure)*

Slips that would do no harm:

1. The yard visible-emissions rule (line 32) was tightened so that exactly 20% opacity now counts. The specification still marks it as last changed in Revision 3 and leaves it out of the change list. Its own rules require Revision 7. *(fact or figure)*
2. The form says the normal range for carbon monoxide mass, 7.0–14.5 lb/h, matches the concentration and heat input ranges. Those ranges actually give about 6.7–14.9 lb/h. The alarm, action and limit values are unaffected. *(fact or figure)*
3. The low end of normal power output was raised from 3.40 to 3.45 MW. The work's own sum gives about 3.42 MW at the lowest normal steam flow, so the two normal ranges do not quite fit together. *(reasoning or advice)*

The verdict: A complete, careful revision: every alarm, action and permit limit to be loaded into the control system is right, and all 38 permit conditions are covered. Its main error is saying September's NOx mass was just under the new limit when it was over.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every control-system tag, averaging period, alarm and action limit is right, with the arithmetic shown and the urea, NOx and precipitator trade-off worked through. | Every alarm, action limit, tag and averaging period to be loaded into the control system is right, with the arithmetic shown. | Every tag, averaging period, alarm and action limit the technician will load is right, with the arithmetic shown line by line. |
| What holds it back | It says September NOx mass was just under the new limit, when the corrected heat constant puts it slightly over. | It says September NOx mass was just under the new limit, when the new heat constant puts it slightly over. | It says September NOx mass was just under the new limit, when the corrected heat constant puts it slightly over. |
| Why this grade | The settings to be loaded exactly as printed are all correct, every line and permit condition is covered, and the needed plant changes are spelled out. The one real error sits in a remark whose remedy is still right. | The control settings can be loaded as printed, all 38 permit conditions are traced, and the needed plant changes are spelled out. The errors sit in remarks and minor ranges and change no limit or action. | The control settings can be loaded as printed, all 38 permit conditions are traced, and the urea change needed before November is spelled out. The one real error sits in a remark and leaves the settings and the fix unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every tag, averaging period, alarm and limit to be loaded matches the permit and test data. The small slips in two normal ranges, one revision number and one September remark change nothing anyone would do.
- **Nothing** (the middle answer). Every limit, alarm, tag and averaging period to be loaded is right, and all permit conditions are covered. The confirmed slips are small and change no alarm, limit or action; the plant is already told to cut NOx.
- **Nothing**. Every limit, alarm and tag to be loaded into the control system is right, and the required plant changes are clearly stated. The remaining slips are small, change no action, and the yard-dust revision choice was openly flagged.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Recalculate September's hourly NOx with the new heat constant (about 5.8 lb/h), then correct the line 17 remark and the cover message to say it exceeds the 5.7 limit.
- **10 minutes** (counts). Recalculate September's hourly NOx with the new heat constant (0.094 × 61.3 = about 5.8) and state it is over the 5.7 limit, on form line 17 and in the message.
- **10 minutes**. Recalculate September's hourly NOx with the new heat constant (about 5.8 lb/h), then correct the form's line 17 remark and the message's table to say it exceeds the 5.7 limit.

### Confirmed mistakes

Mistakes that matter:

1. The form says September's hourly NOx output, 5.6 lb/h, was just under the new 5.7 limit. That figure uses the old heat constant; with the new one the form itself adopts, it is about 5.8, over the limit. *(fact or figure)*

Slips that would do no harm:

1. The message says steam and generation can be held in their normal ranges together. At the lowest normal steam flow the plant makes about 3.42 MW, below the new 3.45 MW floor. The old 3.40 floor fitted. *(fact or figure)*
2. The yard dust and smoke rule (line 32) was reworded more strictly, so exactly 20% opacity now counts. It still shows Revision 3 and is missing from the change list; the document's own rules call for Revision 7. *(reasoning or advice)*
3. The normal range for carbon monoxide in pounds per hour, 7.0 to 14.5, is said to match the concentration range on line 18. The matching range is about 6.7 to 14.9. The alarms and limit are correct. *(fact or figure)*

The verdict: Every alarm, action setting, limit and permit citation is right, and it warns clearly that September's operation would break the new NOx limit. It wrongly says hourly NOx output was just under its limit; the other slips are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every tag, averaging period, alarm, action and limit to be loaded into the control system is right, with the arithmetic shown. | Every alarm, action limit, tag and averaging period in Tables 1 and 2 is right, with the arithmetic shown for checking. | Every tag, averaging period, alarm and action limit to be loaded into the control system is right, with the arithmetic shown line by line. |
| What holds it back | It reports September's hourly NOx as just under the new limit, when the new heat constant puts it slightly over. | It says September's hourly NOx was just under the new limit, when the corrected heat constant puts it slightly over. | It says September's hourly NOx output was just under the new limit, when the corrected heat constant puts it slightly over. |
| Why this grade | All settings to be loaded are correct, all 38 permit conditions are covered, and it warns clearly that September operation would break the new NOx limit. The NOx slip leaves the required fix unchanged. | The settings to be loaded into the control system are correct, and all permit conditions are covered. It warns clearly that the plant must change before November. The NOx misstatement does not alter the settings or the fix. | Settings can be loaded as printed, all 38 permit conditions are traced, and the plant's NOx problem is caught with a workable fix. The misread NOx figure changes no setting and needs the same remedy. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated hourly urea averages from the 15-min data: highest is 18.35 gph (Run 2 hour 2), giving 18.3 / 17.4 / 17.9. Matches line 10.
- Recalculated ESP power (kV x mA, both fields): lowest hour is 13.557 kW, giving 13.6 / 14.3 / 13.9 on the 30-day tag. Matches line 13.
- Steam limit: 110% x 37.85 = 41.635 governs over 68.0/1.62483 = 41.85, giving 41.6 / 39.5 / 40.8. Matches line 1. Constant 1.625 is correct.
- Method 19: 65 ppm NOx = 0.08374 lb/MMBtu and 0.30 lb/MMBtu CO = 382.5 ppm. Limits, alarms and actions on lines 16 and 18 are correct.
- Margins and rounding on lines 2, 17, 18A, 19 and 19A are correct. The 12-month wood limit, 31,990 BDT, is correct.
- Tags and averaging periods in Tables 1 and 2 checked against the DCS tag list: all correct, including the moves to .24B, .30D and OPAC.DAY.
- Every Rev 7 permit citation checked against PTO 26-0417: all condition numbers are correct.
- Rev column checked line by line against Rev 6. The revision history list matches the Rev 7 entries. Only line 32 has changed requirement wording without a Rev change.
- Sheet A has all 58 Rev 6 lines plus 18A, 19A, 23A and 27A. Sheet B has all 38 conditions. There are 21 'Does not comply' findings, as the message says.
- September averages compared with the Rev 7 ranges: lines 3, 10, 16 and 17 fall outside, and all four are reported. The line 17 remark uses the old-constant figure.
- Normal ranges cross-checked against each other: small mismatches at the low end of lines 1 and 15, and between line 18A and lines 2 and 18.
- Page images viewed: nothing cut off or overlapping. Signature and date cells are blank. The November 4 hearing date is correct.

Inspector 2:

- Recalculated hourly averages from the 15-minute test data: highest urea 18.35 gph, lowest ESP power 13.557 kW. Lines 10 and 13 limit, alarm and action settings are all correct.
- Recalculated steam limit (110% x 37.85 = 41.635 governs over 41.85), ratio 1.625 and 31,990 BDT. Lines 1, 3 and 28 are correct.
- Recalculated Method 19 conversions: 65 ppmvd NOx = 0.08374 lb/MMBtu and 0.30 lb/MMBtu CO = 382.5 ppmvd. Lines 16 and 18 settings and rounding are correct.
- Checked every Table 1 and 2 tag, averaging period, alarm and action against the DCS tag list and Section 3 rules. All are correct.
- Traced every Rev 7 permit citation and quoted condition to PTO 26-0417. No wrong condition number found.
- Checked Table 3, 4 and 5 requirements against the permit (15% monthly, 30 h, 12 h, 250 °F, 1,600 °F, 95%, 5 years, 2 h and others). All match.
- Counted Sheet A: 58 Rev 6 lines plus 4 added, with 21 'Does not comply', as the message says. Sheet B has all 38 conditions.
- Compared September averages with Rev 7 ranges. Lines 10, 16 and 17 are outside and are flagged with actions; the NOx interpolation, 115 gal/day and 73 ppmvd figures check.
- Tested Section 3.6 consistency between normal ranges. Found small mismatches at the low end of line 15 and at both ends of line 18A.
- Checked the Rev column against Section 6.2. Line 32 wording changed but is still shown as Rev 3.
- Viewed Rev 7 pages 1, 2, 3 and 5 and one matrix page. They are legible, and the signature and date cells are blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Line 1 steam flow: limit 41.6 klb/h, alarm 39.5, action 40.8 (24-h block). 110% of the test average 37.85 = 41.635 (Cond. 15) governs over 68.0 / 1.625 = 41.85 (Cond. 13). Line 3 ratio constant becomes 61.5 / 37.85 = 1.625 MMBtu/klb. Line 2 stays at 64.6 / 66.6 / 68.0.
   - The work **agrees**
2. Line 13 ESP power: minimum 13.6 kW, alarm 14.3, action 13.9, moved to the 30-day rolling tag JI-5200.30D. Lowest hourly average in the test runs is run 2 hour 2, 13.557 kW (sum of kV x mA over both fields); x1.05 and x1.02, rounded up.
   - The work **agrees**
3. Line 10 urea: maximum 18.3 gph, alarm 17.4, action 17.9. Highest hourly average is run 2 hour 2, 18.35 gph, in a test that met the NH3 limit (9.7 against 20 ppmvd); x0.95 and x0.98, rounded down.
   - The work **agrees**
4. Lines 16 and 17 NOx move to 24-h block tags. Rate: 65 ppmvd at 3% O2 = 0.0837 lb/MMBtu by Method 19 (Fd 9,240), so limit 0.083, alarm 0.075, action 0.079. Mass: limit 5.7 lb/h, alarm 5.1, action 5.4.
   - The work **agrees**
5. Line 18 CO moves to the 24-h block tag: 0.30 lb/MMBtu = 382.5 ppmvd at 3% O2, so limit 382, alarm 344, action 363. Line 28 fuel: 540,000 MMBtu / (8,440 Btu/lb x 2,000) = 31,990 BDT per rolling 12 months (was 33,450).
   - The work **agrees**
6. Four requirements are missing from Rev 6 and need lettered lines: CO mass 20.4 lb/h (alarm 18.3, action 19.3, CO-MASS.24B); daily opacity 10.0% (alarm 9.0, action 9.5, OPAC.DAY); NH3 slip 20 ppmvd at 3% O2 (last result 9.7); quarterly urban wood sample for As, Cr, Cu, Pb (Cond. 11).
   - The work **agrees**
7. Other lines that fail and their new values: 21 PM10 2.4 lb/h; 24 and 26 plywood, OSB and other resin-bonded wood prohibited; 25 urban wood 15% per calendar month; 31 silo filter 0.5-6.0 in. w.c.; 36 EG-1 30 h/yr; 39 start-up 12 h; 41 ESP on by 250 °F; 42 urea on at 1,600 °F; 43 monitor availability 95%; 53 records 5 years; 54 first notice within 2 hours. Line 58 names the new permit. Line 11 keeps its settings but becomes Operating with no regulatory limit; line 30 keeps its tighter 20%.
   - The work **agrees**
8. September operation would not meet the new permit: NOx averaged 0.094 lb/MMBtu at 11.5 gph urea, above the 0.083 limit, and NOx mass of 5.6 lb/h is above the new action limit (about 5.8 lb/h once the 1.625 constant is loaded). Urea must rise before November 1. Interpolating to the test (0.066 at about 16.9 gph) puts the 0.075 alarm at about 15.2 gph, so the normal urea range should sit at roughly 15.5-17.0 gph and the NOx normal range below 0.075.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
