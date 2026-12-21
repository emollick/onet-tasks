# Revise and validate the maintenance reporting guide

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 15868 of [Logistics Engineers](../../../jobs/13-business-and-finance/13-1081.01-logistics-engineers/README.md)

> **O\*NET task:** Prepare or validate documentation on automated logistics or maintenance-data reporting or management information systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/13-business-and-finance/13-1081.01-logistics-engineers/15868-everyday-write-the-nightly-equipment-feed/README.md).

| What was asked | Bring a ground equipment company's maintenance data reporting guide up to date with its changed software, and prove the guide's definitions against live configuration and May data. |
|:---|:---|
| Employer (invented) | Stono Ramp Equipment Services, LLC, North Charleston, SC |
| To hand over | Revised guide in Word (MDR-G-01\_RevD.docx) and validation record in Excel (MDR-G-01\_RevD\_VAL.xlsx) |
| Time a person needs from scratch | **25 hours** (three estimates: 22, 25, 27) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Pamela Valdez <pvaldez@stonoramp.com>  
> **To:** Joshua Lopez <jlopez@stonoramp.com>  
> **Date:** Tuesday, June 9, 2026, 7:52 AM  
> **Subject:** The reporting guide (finally)
>
> Morning Joshua,
>
> So, our Maintenance Data Reporting Guide is still Rev C from last March, and WrenchLine has changed a lot since, mostly with the 4.2 release in April. Kavita Davis at Sandpiper has her station audit on June 24 and wants the current guide on file. She also pointed out, very nicely, that she can't get our May numbers using the one she has. Tamika's crew looks codes up in it too, so it isn't only for the auditors!
>
> Could you do Rev D? I need the whole guide, ready for Joyce to sign, plus the validation record that goes with it. Word for the guide, Excel for the record. Our document control sheet, DOC-001, says how both should be done.
>
> Gabriel pulled the configuration out of the live system yesterday afternoon, so go by that for what's really running. His change log is there too. I've also put in the May extract, the May fleet availability report and the equipment register so you can prove the report math. Please swap the old worked examples for new ones, with May belt loaders for the availability one. The downtime one can stay made up.
>
> If the system itself turns out to be wrong somewhere, don't write around it. Put it in the open items with a name and I'll chase it. Gabriel handles anything in WrenchLine, Alejandra is our inspector, and Tamika has the shop floor.
>
> Oh, and the status diagram in Section 3 needs redoing, I nearly forgot.
>
> Both files by end of day Tuesday the 16th, please. Joyce is out from that Thursday.
>
> Thank you!!  
> Pam
>
> Pamela Valdez  
> Director of Maintenance, Stono Ramp Equipment Services

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DOC-001\_Controlled\_Documents\_RevB.pdf](inputs/DOC-001_Controlled_Documents_RevB.pdf) · PDF, 4 KB
- [Equipment\_Register\_2026-06-08.csv](inputs/Equipment_Register_2026-06-08.csv) · CSV table, 3 KB
- [M-2\_Fleet\_Availability\_2026-05.pdf](inputs/M-2_Fleet_Availability_2026-05.pdf) · PDF, 3 KB
- [MDR-G-01\_RevC.docx](inputs/MDR-G-01_RevC.docx) · Word document, 68 KB
- [MDR1\_ALL\_202605.csv](inputs/MDR1_ALL_202605.csv) · CSV table, 27 KB
- [WrenchLine\_Change\_Log.xlsx](inputs/WrenchLine_Change_Log.xlsx) · Excel workbook, 7 KB
- [WrenchLine\_Config\_Export\_2026-06-08.xlsx](inputs/WrenchLine_Config_Export_2026-06-08.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MDR-G-01\_RevD.docx](output/MDR-G-01_RevD.docx) · Word document, 113 KB
- [MDR-G-01\_RevD\_VAL.xlsx](output/MDR-G-01_RevD_VAL.xlsx) · Excel workbook, 81 KB

MDR-G-01\_RevD.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MDR-G-01_RevD.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MDR-G-01_RevD.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Pam, Rev D of the guide and its validation record are done. The guide is ready for Joyce once two wording points are confirmed. All 81 printed figures on the May M-2 match when reworked from the extract using the Rev D definitions.
>
> **Please chase these before Kavita's audit on June 24**
> 1. **Missing inspector names.** CR-049 says brake, steering and tow coupling jobs must not complete without an inspector's name. The live system only warns, so they can. Gabriel needs to fix that; the guide describes the warning, as DOC-001 requires.
> 2. **Three May jobs closed with no inspector.** Alejandra needs to confirm who inspected each one, or inspect the unit now:
>    - W26-00767 (PBT-01, brakes)
>    - W26-00788 (TUG-01, steering), a Sandpiper unit
>    - W26-00872 (CDL-02, steering), a Sandpiper unit
> 3. **Wrong footnote on the M-2.** It says scheduled hours are x 24, but the system uses x 20 and the figures are right. This would trip Kavita up even with Rev D, so Gabriel should correct it and reissue May.
> 4. **Two inspector numbers.** May jobs were released under both T1009 and T1014, but you named only Alejandra. Gabriel should confirm who they are.
> 5. **Overdue PM on TUG-01 (Sandpiper).** It was due May 31 and still open on June 8. This one is Tamika's.
>
> **Confirm before Joyce signs**
> - **Tamika:** on inspected jobs, does a technician or shop lead enter Returned to service before the inspector sets Complete? That is my reading of the settings (Section 4, step 10).
> - **Gabriel:** are cancelled orders left out of the M-2, and can a shop lead set Complete? The export doesn't settle either one.
>
> **Your decision**
> - What can we show Kavita for the May numbers? Her file holds only Sandpiper units, so from it she can rework only the air start, lavatory and cargo loader lines. The "B M-2 recheck" sheet in the record would show her the rest.
>
> The other open items can wait until after release. They include several live changes with no CR.
>
> The preparation date on both files is June 9; change it if you want another. The signature and effective date are blank for Joyce. I checked the files in LibreOffice, not Word or Excel, so glance at the page breaks before printing.
>
> Files are in output/:
> - MDR-G-01_RevD.docx
> - MDR-G-01_RevD_VAL.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The guide matches the live system, and all 81 May report figures were reproduced. System problems are listed with names to chase. Step 10's loose wording was in the old guide too, and the field table gives the right rule.
- **Nothing** (counts). The guide matches the live system, the May figures all recompute, and system faults are logged with names. Step 10's loose wording is cleared up by step 3 and the field table, so it can go for signature.
- **Nothing**. The guide matches the live system, every May figure reproduces, and system faults are listed with names. The loose wording in step 10 is settled by step 3 and the field table, and changes no reported number.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Step 10 of the work order instructions tells everyone to enter a return-to-service time before completing a job. That time belongs only on jobs where the unit was taken out of service; running repairs should leave it blank, as the guide's own field table shows. *(reasoning or advice)*

The verdict: The guide matches the live system, its May figures agree with the issued report, and system faults are listed with named owners. The one slip is a work order step that forgets to exempt running repairs from the return-to-service time.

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
| What it does best | It matches the guide to the live system, reproduces all 81 printed May figures with formulas, and assigns each real system fault to a named person. | It reproduces all 81 printed May figures with live formulas and catches the safety gap where brake jobs can close without an inspector. | It matches the guide to the live system and reproduces all 81 printed May figures with working formulas. |
| What holds it back | Step 10 tells everyone to enter a return-to-service time, though running repairs should leave it blank. | Step 10 tells everyone to enter a return-to-service time, though running repairs should leave it blank. | Step 10 tells everyone to enter a return-to-service time, though running repairs should leave it blank. |
| Why this grade | Both files are complete, follow the company's document rules and are ready to sign. They catch the unenforced inspector check, three uninspected safety jobs and the wrong report footnote. The only confirmed slip is harmless. | The guide matches the live system, follows the company's document rules and is ready to sign. The checking record is unusually thorough, with system faults assigned to named people. Only one small instruction is loosely worded. | The guide is ready to sign and follows the company's document rules. The record catches real system faults, such as brake and steering jobs closed without an inspector, and names who should act. Only one harmless wording slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 81 figures on the May M-2 in my own code from the extract and register, using the live report definitions: every one matches the printed report and sheet B
- Recomputed DOWN\_HRS and DOWN\_HRS\_RPT for all 111 orders on the 04:00-24:00 window: no differences, same as sheet C
- Compared the Rev D field dictionary, code tables, statuses, roles, settings and report rules with the configuration export: all agree, and deferred, withdrawn and approved-only requests are left out
- Checked retired codes: delay codes 1-5 and 9, system 13 and priority 4 are kept and marked retired. SCH is properly dropped because all orders were converted
- Compared Figure 1 with the Next/Set by attributes in the export: all moves are present, none are extra, and the drawing is readable
- Worked both guide examples: the Section 5 example gives 6.50, 3.00 and 3.50; belt loaders give 143.16 + 7.82 + 1.32 = 152.30 of 5,580, or 97.3%. Both are correct
- Ran my own field-rule checks on the extract: the only blank inspector names are W26-00767, W26-00788 and W26-00872, as reported. The low meter reading on LSV-02 and the open PM on TUG-01 are also noted
- Checked the open items against the files: the QA\_BY warning versus CR-049, the x 24 footnote, the 20 orders on systems 03/04/07, and T1009 with 7 and T1014 with 10 are all correct, and each item has a named person
- Compared Rev C and Rev D text with the change bars: every changed paragraph and row is barred, unchanged ones are not, and there are no tracked changes or comments
- Checked DOC-001 rules: file names, blank signature and effective date, revision history with CR numbers, and validation parts a to d are all present
- Recalculated the workbook in LibreOffice: no errors and no change from the stored values. The source data sheets match the input files
- Looked at all nine guide page images and ten of the fourteen workbook page images: nothing in the guide overlaps or cannot be read, and no layout fault was seen in the workbook pages

Inspector 2:

- M-2 recheck: recomputed all 81 May figures from the extract and register with my own code. All match the printed report and Sheet B.
- Down hours: recomputed DOWN\_HRS and DOWN\_HRS\_RPT for all 111 orders on the 04:00-24:00 window. No differences.
- Belt loader example: 143.16 + 7.82 + 1.32 = 152.3 hours, 5,580 scheduled hours and 97.3% are right. The excluded ACC (70.40) and MOD (12.83) orders are right.
- Section 5 downtime example: 6.50 hours, split 3.00 in May and 3.50 in June, is right.
- Field dictionary, code tables, status moves, roles, calendar and report definitions compared with the configuration export. They agree.
- Figure 1 compared with the allowed status moves. All moves are shown and the figure is readable.
- Deferred, withdrawn and approved-only requests (CR-050, 054, 058, 059) are left out of the guide, as DOC-001 requires.
- Retired codes: those that can still appear in an extract are kept and marked with their replacements. SCH and GATE\_LOC are properly removed.
- Change bars compared with Rev C line by line. Every changed paragraph, row and figure has a bar. No tracked changes or comments remain.
- Extract exceptions: found the same three orders with no inspector (W26-00767, W26-00788, W26-00872) and no others.
- Validation workbook: the May extract and register sheets match the input files. A full recalculation changed no values and gave no errors.
- Open items checked against the files: the QA\_BY warning, the x 24 footnote, the late TUG-01 PM, inspector counts and Sandpiper-only classes are all correct.
- File names, blank signature and effective date, and page images checked. No faults found.
- Section 4 steps followed for a running repair (Out of service? = N). Step 10 does not fit that case.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Field dictionary: 30 active fields, 28 of them in MDR-1 in extract column order (VENDOR\_PO and PARTS\_COST are not). Added since Rev C: OOS\_FLAG, DOWN\_HRS\_RPT, PARTS\_WAIT\_HRS, QA\_BY, WARR\_FLAG. Retired: GATE\_LOC. Changed rules: PRIORITY 1-3, DOWN\_HRS on the 04:00-24:00 window, DELAY\_CODE when down over 8 h on UNS/ACC only, METER\_HRS required at CM. Changed with no CR in the log: LABOR\_HRS steps 0.1 (was 0.25; 5.1 format), TECH\_ID 5 characters (was 4), CORR\_ACTION 500 (was 250).
   - The work **agrees**
2. Codes and statuses: statuses WV and QI added with their allowed moves (IP to WV/QI, WV to IP, QI to CM/IP); order type SCH retired to PM, MOD added; delay codes PL, PF, LB, VN, CU, WX, TL replace 1-5 and 9 (1 to PL or PF, 2 to LB, 3 to VN, 4 to CU, 5 to WX, 9 none); system 13 retired into 06, 15 and 16 added; cause 60 added; priority 4 retired to 3; class ETG added; roles Inspector and Customer viewer added.
   - The work **agrees**
3. Monthly rules in force: 20 scheduled hours a unit-day; only UNS, PM and INS count against availability (ACC and MOD do not); month share of down hours; MTTR = (DOWN\_HRS - PARTS\_WAIT\_HRS) / UNS out-of-service orders returned in the month; PM on time within 7 days after due; lock 23:59 on the 7th; M-2 and MDR-1 run on the 8th; portal download; MDR1\_{CUST\_CODE}\_{YYYYMM}.csv; ISO dates; new order selection rule.
   - The work **agrees**
4. May M-2 recomputed from extract and register ties to every printed figure. Fleet: 44 units, 26,840 scheduled h, 1,065.7 down h, 96.0% available, 74 unscheduled, MTTR 15.7 h, 15 PM due, 12 on time, 80.0%. TUG-06 counts 19 days (retired May 19) and ETG-05 counts 21 days (in service May 11).
   - The work **agrees**
5. Belt loader worked example for May: 9 x 31 x 20 = 5,580 scheduled h; down 152.3 h (UNS 143.16 + PM 7.82 + INS 1.32); availability 97.3%. Rev C rules would have given 6,696 h, 276.9 h and 95.9%, which is why the customer could not match. Rev C's downtime example (21:00 to 07:30) becomes 6.50 h, not 10.50.
   - The work **agrees**
6. System open item, inspector release: CR-049 asked that brake, steering and tow coupling orders not complete without QA\_BY, but the live edit check only warns. Closed May orders with system 03/04/07 and no inspector: W26-00767 (PBT-01), W26-00788 (TUG-01), W26-00872 (CDL-02). Guide describes the warning; Gabriel Padilla fixes the check, Alejandra Moore follows up the three orders.
   - The work **agrees**
7. System open item, M-2 footer: the printed note still says unit-days x 24, while the figures use 20 (for example belt loaders 5,580, not 6,696). Gabriel Padilla to correct the report text.
   - The work **agrees**
8. Extract exceptions explained by age: W26-00690 (delay 3), W26-00693 (delay 1), W26-00704 (delay 1, system 13) carry retired codes because they were coded before April 20. CR-050, CR-054, CR-059 (planned for 4.3) and CR-058 (withdrawn) stay out of Rev D.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
