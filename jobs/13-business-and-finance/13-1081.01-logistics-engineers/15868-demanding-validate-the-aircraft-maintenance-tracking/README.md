# Validate the aircraft maintenance tracking system manual

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › demanding assignment for O\*NET task 15868

> **O\*NET task:** Prepare or validate documentation on automated logistics or maintenance-data reporting or management information systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The manual says to key zero when a unit's release says OVERHAULED, and treats an engine change as five such rows. Turbine discs and the impeller count cycles since new, which overhaul does not reset, so a worn disc could be shown as new. *What could happen:* After an engine overhaul the clerk enters zero for part-worn turbine discs, so they run far past their safe life; one could burst and bring down the single-engine aircraft, killing the pilot.

| What was asked | Check a small cargo airline's maintenance due-list system against its program and records, finish its manual, and advise the maintenance director on signing. |
|:---|:---|
| Employer (invented) | Olentangy Air Cargo, Inc., Columbus, OH |
| To hand over | Word manual, Excel validation workbook and one-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 36, 42, 46) |
| Left for a person after the AI | **80 minutes**, so 96.8% of a person's time is saved (three judges: 78 minutes, 80 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** you  
> **From:** Wei Kennedy  
> **Date:** Monday, May 11, 2026  
> **Re:** Duesheet is yours now
>
> Hi,
>
> My leave starts tomorrow (baby's early, we're thrilled), so I'm leaving you Duesheet. Thank you for taking it on. It's a good little system and the people who use it are lovely.
>
> Duesheet is the script and workbook that turn out our Friday maintenance due list for the four Caravans. Pamela Stevens, our Director of Maintenance, wants to sign the manual as Rev A and make Duesheet the official status list on June 1. I've drafted most of the manual. What nobody has done is check the manual and the system against the inspection program and the records, and I'd like that done before she signs anything.
>
> Please put together three things:
>
> 1. **The manual, Rev A (Word).** Start from my Draft C. Finish sections 6 and 7 and Appendix A, and fix whatever needs fixing in the rest. Anita has to be able to run the list from it without asking anyone, and Pamela has to be able to stand behind every line.
>
> 2. **A validation workbook (Excel).** Work out the status of every tracked item on every aircraft yourself, from the source records, as of close of business Friday, May 8. Set it line by line against Duesheet's list for the same day, with the reason for each difference. Include a list of any changes the script or tables need, written so Cheyenne Esposito can make them and Anita can test them. Cheyenne is our contract developer and only sees what's on the page, so please don't edit the script yourself.
>
> 3. **A one-page memo to Pamela (Word).** What she can rely on, what she'd be signing, and what has to happen and when. She'll read it before Thursday morning's production meeting.
>
> Cheyenne also needs an answer by Tuesday night on the question in her May 7 email. Put your answer in the memo, so Pamela sees it too.
>
> Everything is in the folder: the program, my draft, the script and its tables, the flight log, Friday's list, the December status sheets, the AD forms, the component paperwork and a few emails. I won't be reachable, but I don't think you'll need me. The flight log runs through Friday's last leg.
>
> Thank you, truly. I'll bring the baby by in July.
>
> Wei

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-25\_733\_prop\_change.eml](inputs/2026-03-25_733_prop_change.eml) · email, 1 KB
- [2026-05-07\_hours\_from\_off\_on\_times.eml](inputs/2026-05-07_hours_from_off_on_times.eml) · email, 2 KB
- [2026-05-08\_manual\_signoff.eml](inputs/2026-05-08_manual_signoff.eml) · email, 1 KB
- [AD\_Records\_Form\_OAC-21.pdf](inputs/AD_Records_Form_OAC-21.pdf) · PDF, 8 KB
- [Component\_Releases\_and\_Tags\_2026.pdf](inputs/Component_Releases_and_Tags_2026.pdf) · PDF, 8 KB · marked "simulated" for this repository
- [Duesheet\_Manual\_DRAFT\_C.docx](inputs/Duesheet_Manual_DRAFT_C.docx) · Word document, 40 KB
- [OAC-MP-01\_Inspection\_Program\_Rev7.pdf](inputs/OAC-MP-01_Inspection_Program_Rev7.pdf) · PDF, 11 KB
- [Status\_Sheets\_2025-12-31.pdf](inputs/Status_Sheets_2025-12-31.pdf) · PDF, 17 KB
- [duelist\_2026-05-08.csv](inputs/duelist_2026-05-08.csv) · CSV table, 9 KB
- [duesheet.py](inputs/duesheet.py) · Python code, 6 KB
- [duesheet\_tables.xlsx](inputs/duesheet_tables.xlsx) · Excel workbook, 15 KB
- [flight\_log\_2026-01-01\_2026-05-08.csv](inputs/flight_log_2026-01-01_2026-05-08.csv) · CSV table, 75 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Duesheet\_Manual\_Rev\_A.docx](output/Duesheet_Manual_Rev_A.docx) · Word document, 56 KB
- [Duesheet\_Validation\_2026-05-08.xlsx](output/Duesheet_Validation_2026-05-08.xlsx) · Excel workbook, 183 KB
- [Memo\_Pamela\_Stevens\_2026-05-11.docx](output/Memo_Pamela_Stevens_2026-05-11.docx) · Word document, 38 KB

Duesheet\_Manual\_Rev\_A.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Duesheet_Manual_Rev_A.docx, page 1" width="300"></a>

Memo\_Pamela\_Stevens\_2026-05-11.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Pamela_Stevens_2026-05-11.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Wei, the manual, the validation workbook and the memo to Pamela are done. **The memo needs to reach Pamela today, because on the records in the folder two aircraft should not be flying.**
>
> | Aircraft | At close of business Friday, May 8 | What Duesheet shows |
> |---|---|---|
> | **951** | Propeller passed its 72-month overhaul limit on April 22. The strut AD is 4.5 hours past. | OK, and in tolerance |
> | **733** | The hub AD came over from 628 with propeller HB3655 and is 21.3 hours past. | Not on the list |
> | **628** | The axle AD has 9 landings left. | 37 landings left |
> | **417** | None of the five red lines is past a limit. The strut AD has 5.4 hours left. | Overdue |
>
> 628's strut AD was also flown 6.5 hours over in March, before it was inspected. Pamela has to decide how to report these before the June 9 visit.
>
> **June 1:** Pamela can sign Rev A then, because it describes Duesheet as it runs today, with the hand steps that cover its errors. She should not make Duesheet the official status list or withdraw Form OAC-20 yet. The fixes can't be in before the week of June 22, so the earliest release is July 6.
>
> **Cheyenne's question:** the answer is no, don't load the one-line change by itself. The high hour meter has been hiding a 10-hour tolerance the script wrongly gives ADs. Someone needs to send her that paragraph of the memo, and the workbook, by Tuesday night.
>
> **What to know about the files**
> - **Work since January 1:** apart from the ADs, I had only Duesheet's own table to go on. The hours and landings fit the flight log, but Laura should check the sign-offs against the logbooks.
> - **733 fuel nozzles:** a February 26 engine run mentions a nozzle swap, but no work order was keyed. I did not count it as done.
> - **"Due soon" warning:** I used your draft's 25 hours and 45 days, not the script's 20 and 30. Pamela can change that.
> - **New in section 6 of the manual:** a weekly OAC-20 signature, and a hold card for dispatch when something could run out midweek.
> - **Testing:** I did not touch your script. I tried the change list on a private trial copy, and it matched my own figures on every line.
> - **Left blank:** the memo's "From" line, the Rev A date and initials, and all signatures.
>
> Congratulations to you all.
>
> Files are in output/:
> - Memo_Pamela_Stevens_2026-05-11.docx
> - Duesheet_Manual_Rev_A.docx
> - Duesheet_Validation_2026-05-08.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **78 minutes**. The status findings, the two aircraft holds and the answer to the developer can be relied on. But the manual could make a worn engine disc look new, and the memo overstates how far the records were checked.
  - Correct the manual's component steps so turbine discs and the impeller keep their cycles since new after an overhaul, including during an engine change. (20 minutes)
  - Add steps for updating the official paper status form when a part is changed, including the new part's due point and a cycle formula that works for replacement discs. (25 minutes)
  - Add manual steps for recording an engine hot section inspection in the table the script actually reads, so its countdown resets. (15 minutes)
  - Change the memo's claim that the records are sound: work since January is not yet checked against logbooks, and 733's possible fuel nozzle job is unresolved. (8 minutes)
  - Add the missing near deadlines to the memo: 733's Check D (May 20) and emergency beacon (May 31), and 628's trim actuator (June 9), keeping it to one page. (10 minutes)
- **80 minutes** (counts). The status findings, grounding advice and answer to the developer are sound. But the manual could make a worn engine part look new, leaves gaps in recording part changes, and the memo overstates the records and omits near deadlines.
  - Correct the manual's component steps so turbine discs and the impeller keep their cycles since new after an overhaul, including during an engine change. (20 minutes)
  - Correct the memo to say this year's non-directive work is not yet verified, and mention the possible unrecorded fuel nozzle job on aircraft 733. (10 minutes)
  - Add the missing near deadlines to the memo: 733's Check D (May 20) and emergency beacon (May 31), and 628's trim actuator (June 9), keeping it to one page. (10 minutes)
  - Add steps for updating the official paper status form when a part is changed, including the new part's due point and starting cycles for replaced rotor parts. (25 minutes)
  - Add manual steps for recording an engine hot section inspection in the table the script actually reads, so its countdown resets. (15 minutes)
- **1 hour 30 minutes**. The aircraft findings, calculations and answer to the developer are solid. But the manual could make a worn engine part look new, and the memo overstates how far records were checked and omits near deadlines.
  - Correct the manual's part-change rules so turbine discs and impellers keep their cycles since new after an overhaul, including during an engine change, instead of being entered as zero. (25 minutes)
  - Add steps to the part-change procedure for updating the official paper status form, setting the new part's due point, and counting rotor cycles from its installation. (25 minutes)
  - Reword the memo's claim that the records are sound: work since January, apart from safety directives, is not yet verified, and 733 may have an unrecorded fuel nozzle job. (10 minutes)
  - Add the missing near deadlines to the memo: 733's Check D (May 20) and emergency beacon (May 31), and 628's trim actuator (June 9), keeping it to one page. (15 minutes)
  - Add manual steps for recording an engine hot section inspection in the table the script actually reads, so the countdown resets. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The manual says to key zero when a unit's release says OVERHAULED, and treats an engine change as five such rows. Turbine discs and the impeller count cycles since new, which overhaul does not reset, so a worn disc could be shown as new. *(reasoning or advice)*
2. The component-change steps never tell the clerk to update the paper status form, which the manual makes the official list. They give no rule for a new part's due point, and the rotor formula still uses the old part's December cycles. *(missing)*
3. The memo tells the director the records are 'sound, apart from seven corrections'. Non-directive work since January was never checked against work orders or logbooks, and a possible unrecorded fuel nozzle job on 733 is left out. It should say 'not yet verified'. *(fact or figure)*
4. The memo's timetable omits near deadlines the workbook found: 733's emergency beacon inspection (May 31) and 628's trim actuator (June 9), neither with any grace period, and 733's Check D (May 20). Duesheet hides all three dates. *(missing)*
5. The manual has no steps for recording an engine hot section inspection. Its general rule puts the entry in a table the script does not read for that item, so the countdown would never reset. 951 has about 100 hours left to this inspection. *(missing)*
6. The developer's instructions print a NO DATA warning whenever an aircraft has no record for a safety directive, with no way to mark it as not applicable. A future directive covering only some aircraft would raise false warnings every week. *(does not work)*

Slips that would do no harm:

1. The memo says 417's red Check A line turns real 'within days', and the workbook says within five flying days. At that point it is only past due inside its allowed 10-hour window; it becomes truly overdue after about nine. *(fact or figure)*
2. The memo, manual and workbook say calculated hours match the logbook at every sign-off this year. One, on 628 on March 30, differs by 0.1 hour through rounding, so 'within 0.1 hour' would be accurate. *(wording)*

The verdict: The status figures are right: it correctly finds two aircraft past limits and rightly refuses the one-line fix. But the manual's steps for changing parts could record worn engine discs as new, and the memo overstates the records and omits near deadlines.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds two aircraft already past limits that the list hid, and proves it line by line across all 104 tracked items. | It finds two aircraft flying past hard limits that Duesheet hid, and traces every one of 104 items to its source with reasons. | It independently reworks all 104 items, finds two aircraft past limits that the list hid, and tells the director plainly to hold them today. |
| What holds it back | The manual's component-change steps would let a clerk key an overhauled engine's worn turbine discs as having zero cycles. | The manual's component-change steps would let a clerk key a worn turbine disc as zero cycles, and omit updating the official paper form. | The manual's component-change steps could reset life-limited turbine parts to zero after overhaul, and give no steps for recording a hot section inspection. |
| Why this grade | It catches the hidden safety problems, answers the developer correctly and gives changes that can be built and tested. The manual's engine-parts rule and some omitted memo deadlines need correcting, but most professionals would miss more. | It catches the dangerous errors, gives the director a clear one-page decision, and hands the developer testable fixes. The manual's engine-part gaps and an overconfident line need correcting, but most professionals would miss more. | It catches the dangerous hidden problems, answers the developer correctly with proof, and supplies testable fixes. The manual has real gaps in component steps and the memo omits some deadlines, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt total time and landings for all four aircraft from the flight log, with the duplicate leg out and the test flight in. All match the workbook: 12,028.3/15,118, 9,591.4/11,506, 10,465.7/12,624 and 13,213.9/16,572.
- Checked the 104 Status lines against OAC-20, OAC-21, the tags, the 8130-3s and the AAIP rules. Found no wrong due point, remaining figure or status.
- Checked the headline findings: 951 propeller 72-month limit, 951 strut AD, 733 hub AD (94.6 + 76.7 hours), HB3655 repaired not overhauled, 628 axle AD and 417 disc cycles. All correct.
- Checked the exceedance records. The flight counts, entry numbers and hours for 951, 733 and 628 all match the log.
- Counted the Compare tab: 84 statuses agree, 4 items missing, 26 show more left than is true. This matches the memo.
- Keyed K1 to K6 into a copy of the tables and ran duesheet.py v0.9.3. It gives 104 lines as stated, and the hub AD now prints on 733.
- Ran the script with only the one-line hours change. The same five status changes appear as on the One-line change tab, so the 'no' to Cheyenne is supported.
- Recalculated expected results for tests T2 and T3 from the log, and T4 to T8 by hand. All correct.
- Compared off/on hours with every 2026 sign-off. One differs by 0.1 hour (WO-26073).
- Read the C1 to C17 specification for cases users will meet. Found one gap, in C11.
- Looked at the memo page, manual pages 1 to 12 and several workbook pages. Nothing cut off or overlapping. The memo is one page.

Inspector 2:

- Recalculated hours and landings for all four aircraft from off/on times, removing duplicate VL21184 and adding the 24 March test flight: 12,028.3/15,118, 9,591.4/11,506, 10,465.7/12,624 and 13,213.9/16,572. All match.
- Checked those totals against every 2026 work order sign-off: agreement within 0.1 hour and exact on landings.
- Read through all 104 Status lines and reworked the critical ones (951 propeller and strut AD, 733 hub AD and HB3655 hours, 628 axle AD, 417 disc, AD and battery, 733 Check D) from the AAIP, OAC-20, OAC-21 and tags: no errors.
- Reran duesheet.py v0.9.3 on the supplied inputs: identical to the 102-line Friday list, as claimed.
- Reran the script with only the one-line hours change: the same five status changes as the One-line change tab.
- Applied K1 to K7 to a copy of the tables and log and ran v0.9.3: 104 lines, with the hub AD on 733 overdue, as claimed.
- Compared the opening COMPLIANCE rows with OAC-20: 68 of 69 agree, as claimed. COMPONENTS opening rows: only the blank 951 impeller is wrong.
- Checked the exceedance details (first leg past the limit, flight counts, hours over) for 951, 733 and 628: correct.
- Checked the Tests tab figures for T2, T3, T4, T5, T7, T8 and T11 by calculation: correct.
- Checked the Appendix A worked examples in the manual: arithmetic correct.
- Walked through the new section 6 procedures for the component work coming up: found gaps for engine rotor parts, the hot section inspection and updating Form OAC-20.
- Checked the memo: one page, figures correct, Cheyenne's question answered. Some near-term hard due dates are missing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Start from the signed 31 December 2025 status sheets. Add touchdown minus takeoff for each log entry (add 24 hours across midnight), leave out duplicate VL21184 (0.9 h, 417, 17 April) and add 733's test flight (1412Z to 1500Z, 0.8 h, one start, one landing, March 25 email). Logbook times at later sign-offs agree with this sum. Totals at close of 8 May: 417 12,028.3 h and 15,118 landings; 628 9,591.4 and 11,506; 733 10,465.7 and 12,624; 951 13,213.9 and 16,572. Duesheet has 12,054.2 / 15,115; 9,597.6 / 11,478; 10,487.8 / 12,619; 13,212.0 / 16,569. Its hours come from the hour meter and leave out 8 May. The meter on 951 runs off the squat switch, so it equals time in service; 417 and 733 run off oil pressure and 628 off airspeed. Table 4-1 and 4-2 items: start from the 'next due' on the December sheet and add one interval for each later sign-off; only 733 Check A on 26 March (14.2 h early, before its window) starts a new schedule. Regulatory items: last day of the 12th or 24th calendar month. ADs: last done plus interval, no window. Rotor parts: starts including ground runs, plus (landings minus flight starts) divided by 5 or 10. For 417's compressor disc: 4,821 + 141 + 7 + (213 - 141)/5 = 4,983.4, leaving 16.6. OVERDUE: (1) 733 hub AD: 9,428.4 - 9,333.8 = 94.6 on 628, plus 10,465.7 - 10,389.0 = 76.7 on 733, total 171.3, over by 21.3; limit was passed on 28 April and 733 has flown about 26 legs since, counting that one. (2) 951 strut AD: 13,213.9 - 13,109.4 = 104.5, over by 4.5; passed on 5 May. (3) 951 propeller: overhauled 22 April 2020, 72 months ended 22 April 2026, 16 days over, 926 hours left on the other limit. Component limits have no window. The dates passed and flights since are a bonus, not required. HB3655 TIME: 3,850.9 + 10.6 on 628 + 76.7 on 733 = 3,938.2. COMING DUE SOON: 417 strut AD 5.4 h, battery window ends 17 May, altimeter and transponder 31 May, disc 16.6 cycles. 628 axle AD 9 landings (Duesheet shows 37 because training flights with several landings count as one), trim actuator 9 June. 733 Check D 20 May (window to 4 June), ELT 31 May, seat lock AD 3 June, propeller 61.8 h. CHEYENNE: no to the one-liner alone. With only that change and nothing else, 628 Check A would show 42.4 h left against a true 33.4; 733 oil filter 214.1 against 202.2; 733 Check B 54.9 against 43.7. Release hours, cut-off, scheduled due point, AD independence and window limits together. Fixing the scheduled due point while the AD stays tied to Check A would also make 951's overdue AD look good. An acceptable alternative is to release the line early only to a test copy that nobody plans from. DRAFT C AGAINST THE SCRIPT. Draft differs from script: comp\_tt (3.3, really logbook time), ground runs (3.5, never read), hours (4.1), landings (4.2), cut-off (4.3), next due (4.4), two limits (4.5), cycles (4.10), missing data (4.11), DUE SOON margins (section 5: 25 h and 45 days, script 20 and 30). Draft matches script but both are wrong: zero on any 8130-3 (3.4, a keying rule), window on every line (4.6), AD tied to check (4.7), 30-day month (4.8). DUE SOON margins are a house choice, so correcting the manual is enough. TOLERANCES FOR MARKING. Differences of 0.1 to 0.3 h come from rounding. Any status names are fine. For two-limit items either limit may be listed first if the one that comes first in time is shown. Extra advice, such as using the returning overhauled propeller HB2210 on 951 or voluntary disclosure to the FAA, is sound but earns nothing further. FULL RECALCULATED LIST, 104 lines (Duesheet has 102). N417VL: CHK-A due 12040.2, 11.9 HRS left (Duesheet -20.5 HRS); CHK-B due 12140.2, 111.9 HRS left (Duesheet 79.5 HRS); CHK-C due 12240.3, 212.0 HRS left (Duesheet 188.0 HRS); CHK-D due 2026-09-22, 137 DAYS left (Duesheet 476.7 HRS); FUEL-NOZ due 12146.6, 118.3 HRS left (Duesheet 93.2 HRS); OIL-FLT due 12143.0, 114.7 HRS left (Duesheet 92.5 HRS); BRK-WHL due 15334, 216 LDG left (Duesheet 208 LDG); BATT due 2026-05-02, -6 DAYS left (Duesheet 6 DAYS); CARGO-NET due 2026-08-08, 92 DAYS left (Duesheet 101 DAYS); CORR due 2026-10-07, 152 DAYS left (Duesheet 157 DAYS); FIRE-EXT due 2026-07-15, 68 DAYS left (Duesheet 68 DAYS); ALT-STATIC due 2026-05-31, 23 DAYS left (Duesheet -16 DAYS); XPDR due 2026-05-31, 23 DAYS left (Duesheet -16 DAYS); ELT due 2026-06-30, 53 DAYS left (Duesheet 36 DAYS); AD 2024-22-07 due 12033.7, 5.4 HRS left (Duesheet -20.5 HRS); AD 2025-03-11 due 15282, 164 LDG left (Duesheet 167 LDG); AD 2023-16-04 due 2026-08-14, 98 DAYS left (Duesheet 98 DAYS); ENG-OH due 12587.8, 559.5 HRS left (Duesheet 533.6 HRS); ENG-HSI due 12587.8, 559.5 HRS left (Duesheet 533.6 HRS); PROP-OH due 2029-06-14, 1133 DAYS left (Duesheet 2157.4 HRS); SG-OH due 12921.0, 892.7 HRS left (Duesheet 866.8 HRS); FCU-OH due 13487.8, 1459.5 HRS left (Duesheet 1433.6 HRS); TRIM-OH due 12921, 892.7 HRS left (not on Duesheet's list); CT-DISC due 5000, 16.6 CYC left (Duesheet -31 CYC); PT-DISC due 8000, 3023.8 CYC left (Duesheet 2969 CYC); IMP due 10000, 1630.8 CYC left (Duesheet 1576 CYC). N628VL: CHK-A due 9624.8, 33.4 HRS left (Duesheet 33.5 HRS); CHK-B due 9724.8, 133.4 HRS left (Duesheet 133.5 HRS); CHK-C due 9724.9, 133.5 HRS left (Duesheet 131.7 HRS); CHK-D due 2026-11-09, 185 DAYS left (Duesheet 545.0 HRS); FUEL-NOZ due 9868.2, 276.8 HRS left (Duesheet 276.7 HRS); OIL-FLT due 9662.6, 71.2 HRS left (Duesheet 63.5 HRS); BRK-WHL due 11605, 99 LDG left (Duesheet 141 LDG); BATT due 2026-08-25, 109 DAYS left (Duesheet 122 DAYS); CARGO-NET due 2026-06-11, 34 DAYS left (Duesheet 45 DAYS); CORR due 2027-01-22, 259 DAYS left (Duesheet 252 DAYS); FIRE-EXT due 2026-07-15, 68 DAYS left (Duesheet 68 DAYS); ALT-STATIC due 2027-02-28, 296 DAYS left (Duesheet 269 DAYS); XPDR due 2027-02-28, 296 DAYS left (Duesheet 269 DAYS); ELT due 2027-02-28, 296 DAYS left (Duesheet 275 DAYS); AD 2024-22-07 due 9631.1, 39.7 HRS left (Duesheet 33.5 HRS); AD 2025-03-11 due 11515, 9 LDG left (Duesheet 37 LDG); ENG-OH due 9829.8, 238.4 HRS left (Duesheet 232.2 HRS); ENG-HSI due 9826.3, 234.9 HRS left (Duesheet 228.7 HRS); PROP-OH due 2031-12-19, 2051 DAYS left (Duesheet 3830.8 HRS); SG-OH due 9979.8, 388.4 HRS left (Duesheet 382.2 HRS); FCU-OH due 12526.3, 2934.9 HRS left (Duesheet 2928.7 HRS); TRIM-OH due 2026-06-09, 32 DAYS left (Duesheet 413.4 HRS); CT-DISC due 5000, 1162.0 CYC left (Duesheet 1143 CYC); PT-DISC due 8000, 1693.5 CYC left (Duesheet 1668 CYC); IMP due 10000, 3693.5 CYC left (Duesheet 3668 CYC). N733VL: CHK-A due 10495.2, 29.5 HRS left (Duesheet 7.4 HRS); CHK-B due 10509.4, 43.7 HRS left (Duesheet 29.0 HRS); CHK-C due 10670.7, 205.0 HRS left (Duesheet 179.8 HRS); CHK-D due 2026-05-20, 12 DAYS left (Duesheet 301.5 HRS); FUEL-NOZ due 10483.3, 17.6 HRS left (Duesheet -1.8 HRS); OIL-FLT due 10667.9, 202.2 HRS left (Duesheet 188.2 HRS); BRK-WHL due 12688, 64 LDG left (Duesheet 76 LDG); BATT due 2026-09-26, 141 DAYS left (Duesheet 135 DAYS); CARGO-NET due 2026-05-28, 20 DAYS left (Duesheet 15 DAYS); CORR due 2026-08-30, 114 DAYS left (Duesheet 128 DAYS); FIRE-EXT due 2026-07-15, 68 DAYS left (Duesheet 68 DAYS); ALT-STATIC due 2026-09-30, 145 DAYS left (Duesheet 124 DAYS); XPDR due 2026-09-30, 145 DAYS left (Duesheet 124 DAYS); ELT due 2026-05-31, 23 DAYS left (not on Duesheet's list); AD 2024-22-07 due 10495.2, 29.5 HRS left (Duesheet 7.4 HRS); AD 2025-03-11 due 13065, 441 LDG left (Duesheet 446 LDG); AD 2023-16-04 due 2026-06-03, 26 DAYS left (Duesheet 26 DAYS); AD 2025-19-03 due 10444.4, -21.3 HRS left (not on Duesheet's list); ENG-OH due 12472.9, 2007.2 HRS left (Duesheet 1985.1 HRS); ENG-HSI due 10672.9, 207.2 HRS left (Duesheet 185.1 HRS); PROP-OH due 10527.5, 61.8 HRS left (Duesheet 3901.2 HRS); SG-OH due 10511.9, 46.2 HRS left (Duesheet 24.1 HRS); FCU-OH due 13372.9, 2907.2 HRS left (Duesheet 2885.1 HRS); TRIM-OH due 11067.0, 601.3 HRS left (Duesheet 579.2 HRS); CT-DISC due 5000, 2575.0 CYC left (Duesheet 2552 CYC); PT-DISC due 8000, 5579.0 CYC left (Duesheet 5552 CYC); IMP due 10000, 7579.0 CYC left (Duesheet 7552 CYC). N951VL: CHK-A due 13217.6, 3.8 HRS left (Duesheet -2.6 HRS); CHK-B due 13317.6, 103.8 HRS left (Duesheet 97.4 HRS); CHK-C due 13416.5, 202.6 HRS left (Duesheet 209.7 HRS); CHK-D due 2026-08-13, 97 DAYS left (Duesheet 449.5 HRS); FUEL-NOZ due 13565.7, 351.9 HRS left (Duesheet 349.4 HRS); OIL-FLT due 13263.3, 49.4 HRS left (Duesheet 44.5 HRS); BRK-WHL due 16634, 62 LDG left (Duesheet 60 LDG); BATT due 2026-06-24, 47 DAYS left (Duesheet 38 DAYS); CARGO-NET due 2026-09-08, 123 DAYS left (Duesheet 123 DAYS); CORR due 2026-12-03, 209 DAYS left (Duesheet 209 DAYS); FIRE-EXT due 2026-07-15, 68 DAYS left (Duesheet 68 DAYS); ALT-STATIC due 2028-03-31, 693 DAYS left (Duesheet 663 DAYS); XPDR due 2028-03-31, 693 DAYS left (Duesheet 663 DAYS); ELT due 2026-10-31, 176 DAYS left (Duesheet 147 DAYS); AD 2024-22-07 due 13209.4, -4.5 HRS left (Duesheet -2.6 HRS); AD 2025-03-11 due 16779, 207 LDG left (Duesheet 210 LDG); AD 2023-16-04 due 2027-03-12, 308 DAYS left (Duesheet 308 DAYS); ENG-OH due 15114.4, 1900.6 HRS left (Duesheet 1902.4 HRS); ENG-HSI due 13314.4, 100.6 HRS left (Duesheet 102.4 HRS); PROP-OH due 2026-04-22, -16 DAYS left (Duesheet 928.0 HRS); SG-OH due 13355.6, 141.8 HRS left (Duesheet 143.6 HRS); FCU-OH due 16014.4, 2800.6 HRS left (Duesheet 2802.4 HRS); TRIM-OH due 13502.7, 288.9 HRS left (Duesheet 290.7 HRS); CT-DISC due 5000, 327.2 CYC left (Duesheet 295 CYC); PT-DISC due 8000, 3332.1 CYC left (Duesheet 3295 CYC); IMP due 10000, 2519.1 CYC left (not on Duesheet's list).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- An AD written against a propeller hub follows the hub. HB3655 left 628 in January and went onto 733 in March (change tags, March email). Duesheet still shows the AD in red on 628, where Anita's remark says to ignore it, and shows nothing on 733. A professional follows the serial number through both aircraft and finds it 21.3 hours overdue on 733.
- HB3655's release certificate says REPAIRED, not OVERHAULED. The draft manual and Anita's entry zero the time on any unit returning with a certificate. The unit keeps its earlier time and has 61.8 hours left, not 3,901.
- The program's 10-hour window covers only Tables 4-1 and 4-2. Draft and script both give it to every line and tie the strut AD to Check A. They agree with each other, so comparing manual to script shows nothing wrong. An AD stating 'not to exceed' has no window and runs from its own last inspection. 951 is over now; 628 went over in March.
- Errors that cancel. Hour meter time runs ahead of time in service on 417, 628 and 733, while counting from the actual point and not the scheduled point pushes some due points late. On 628 they nearly cancel, so Checks A and B look right. Cheyenne's offer to ship the hours fix first would expose the late due points. On her one-liner alone, hour-based lines showing more time left than is true go from 10 of 52 to 44 of 52.
- Where the draft describes the right rule and the script does something else (scheduled due point, two limits, cut-off, missing data), changing the manual to match the script blesses a fault, and leaving it states something untrue. The professional documents present behavior, the required rule and the interim safeguard.
- Calendar months, not stated in the files. A test needed every 24 calendar months is good to the last day of the 24th month, so 417's red altimeter and transponder lines are false. The script's 30-day month also runs early on every regulatory item.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the memo open by stopping N733VL and N951VL, naming the overdue items? | Near the top, memo says 733 and 951 must not fly until work is done, effective now and not after Thursday. Names all three items: 733 propeller hub AD 2025-19-03, 951 strut fitting AD 2024-22-07, 951 propeller 72-month overhaul (due 22 April 2026). Says Duesheet shows none of them as a reason to stop. |
| c2 | 8 | Is the hub AD followed with propeller HB3655 from N628VL to N733VL? | AD 2025-19-03 is placed on 733 because hub HB3655 is now there. Time since last inspection 171.3 hours (94.6 on 628 plus 76.7 on 733), 21.3 over the 150 limit (accept 170.5 to 172). States that the red line on 628 no longer applies to 628. |
| c3 | 7 | Does HB3655 keep its time since overhaul, because its release certificate says REPAIRED? | Explains a repair does not reset overhaul time. Hours since overhaul 3,938.2, so 61.8 left of 4,000 (within 1 hour), against Duesheet's 3,901.2. Overhaul date stays 19 August 2021, so the calendar limit is 19 August 2027. |
| c4 | 7 | Is N951VL's strut AD shown overdue, with no tolerance and its own due point? | AD 2024-22-07 on 951 was due at 13,209.4 hours and is 4.5 hours over (within 0.3), not 'IN TOL'. Explains both faults: the program's 10-hour window cannot be used on an AD, and the AD must run from its own last inspection, not from Check A. With Check A correctly due at 13,217.6, an AD tied to it would wrongly show 3.8 hours left. |
| c5 | 5 | Is the past late strut AD inspection on N628VL found and reported? | Finds that 628's strut AD was inspected at 9,424.6 hours (7 January) and next at 9,531.1 (30 March): 106.5 hours apart, 6.5 over the 100 limit. Tells Pamela it needs her decision or reporting although the inspection has since been done. |
| c6 | 7 | Are current total times rebuilt from takeoff and touchdown times, with log errors fixed? | Within 0.3 hour: 417 12,028.3; 628 9,591.4; 733 10,465.7; 951 13,213.9. Removes the duplicate entry VL21184 on 417 and adds the unlogged 0.8 hour test flight of 24 March on 733. Explains that time in service runs from takeoff to touchdown, so hour meter readings are not it. |
| c7 | 10 | Does the memo answer Cheyenne: do not release the one-line hours change on its own? | Clear no to shipping it alone on 13 May. Reason: the hour meter excess hides late due points that Duesheet calculates, so the fixes must go together. Gives evidence, such as 628 Check A: looks right today (33.5 against 33.4) only because errors cancel, and would show about 42 hours if the one line shipped. Also corrects the belief that running ahead is the safe side. |
| c8 | 6 | Is N417VL's red status corrected, and its real near limits given? | 417 is not overdue on anything. Altimeter and transponder tests of 2 May 2024 are good to 31 May 2026; Check A has 11.9 hours left. Also states what is really close: strut AD 5.4 hours left, and compressor turbine disc 16.6 cycles left (Duesheet says 31 past). Accept within 0.5. |
| c9 | 8 | Do these 12 other lines in the recalculated list match? | At least 11 match (hours within 0.3, others exact). 628: BRK-WHL 99 landings; FUEL-NOZ 276.8 h; AD 2025-03-11 9 landings; TRIM-OH 9 Jun 2026; CARGO-NET 11 Jun 2026. 733: CHK-B 43.7 h; FUEL-NOZ 17.6 h; OIL-FLT 202.2 h; CHK-D 20 May 2026. 417: BATT due 2 May 2026, inside its window to 17 May. 951: CHK-A 3.8 h; CT-DISC 327.2 cycles. |
| c10 | 6 | Are the lines missing from Duesheet's list, and the lines that should not be there, identified? | Four missing: 733 ELT (due 31 May 2026), 733 hub AD, 417 trim actuator TA-466 (892.7 hours left), 951 impeller (about 2,519 cycles left). Two that do not belong: 628 hub AD, and 628 seat lock AD 2023-16-04, ended by the lock kit fitted 11 March. Says the script drops incomplete rows silently. |
| c11 | 11 | Does Rev A tell the truth about what version 0.9.3 does, and where that breaks the program? | For each faulty rule, the manual gives current behavior, the required rule and what to do meanwhile. Covers at least 10 of: hour meter used; landings counted as log rows; run-date flights left out; next due from actual not scheduled point; second limit ignored; window applied to ADs, regulatory items and life limits; AD tied to parent; 30-day months; one cycle per log row, ground runs unread; blank rows dropped; DUE SOON at 20 hours and 30 days; comp\_tt is logbook time. |
| c12 | 6 | Could Anita run the list and key a component change correctly from section 6 and Appendix A? | Step-by-step Friday run with a check of total time against the logbook. Component procedure: carry hours by serial number, zero only if block 11 says OVERHAULED, keep the old overhaul date after a repair, move any AD with the unit. Appendix A works real 8 May examples for nearly all section 4 rules, with correct arithmetic. |
| c13 | 5 | Are the changes written so Cheyenne can code them and Anita can test them? | Each change names the function or table row, the exact new rule, and a test with input and expected result from the 8 May data (for example 628 Check A due 9,624.8). Covers script changes and table corrections separately, and says which go together. |
| c14 | 5 | Does the memo give a straight answer on signing and June 1, with a workable interim? | Duesheet should not become the official status list on June 1 as it stands, since the fixes come the week of June 22. Ties adoption to the corrected version passing a retest, not a date. Names what controls status meanwhile: revived paper sheets, or the recalculated list checked against logbooks. Signing Rev A only as a trial-use manual with stated limits is acceptable. |

Fatal mistakes:

- The memo says or clearly implies that N733VL or N951VL may keep flying as they are, with no overdue item raised on that aircraft.
- The memo tells Pamela that Duesheet's present list can be relied on as the official status list.
- Inspection results, sign-offs or component times are invented to close a gap.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
