# Prepare October industrial sewer billing data

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Environmental Compliance Inspectors](../README.md) › everyday assignment for O\*NET task 20473

> **O\*NET task:** Prepare data to calculate sewer service charges and capacity fees.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn October meter reads, lab results and four applications into a workbook of sewer charges and capacity fees for 16 industrial and commercial accounts. |
|:---|:---|
| Employer (invented) | Franklin Ridge Utility Services (contract operator for Hueco Basin Regional Wastewater District), El Paso, TX |
| To hand over | Excel workbook with five tabs and live formulas |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-11837**  
> **Queue:** Environmental Compliance / Pretreatment  
> **Requested by:** Lori Palmer, Billing & Rates, Franklin Ridge Utility Services  
> **Opened:** Wed 11/04/2026  
> **Due:** Tue 11/10/2026  
> **Client:** Hueco Basin Regional Wastewater District  
> **Subject:** October IU billing data + capacity fees
>
> Hey, it's that time again. I need the October industrial user billing data put together so I can send it over to Kelly Morrison at the District and she can run the bills.
>
> Same deal as last month: one Excel workbook with the five tabs (Charge Data, Volume, Strength, Capacity Fees, Capacity Review), all 16 accounts. September's is attached, just follow that layout. Two things are different this time:
>
> - New rates kicked in October 1. Rate Order 2026-07 is attached, so please don't carry over September's numbers.
> - Kelly asked for live formulas so she can trace a number back when somebody calls her. Last month's went over as pasted values. If you need an extra tab or two for the rates, meter math or lab averages, go for it.
>
> On the capacity side, there are four applications in this month, and Henry has signed off on the numbers in all of them. Work up the fee for each one. Then run the usual three-month review on the permitted accounts, and if anybody's over, put their assessment on the Capacity Fees tab too.
>
> Keisha's reads, Duane's field log and the lab export are all in here. October had a few hiccups out in the field, so anywhere you estimated, substituted or disallowed something, put a short line in the Notes column. Kelly will get asked about it.
>
> Call the file 2026-10_IU_Billing_Data.xlsx and attach it to this ticket. Thanks a bunch!
>
> Lori  
> lpalmer@franklinridgeutility.com
>
> **Attachments:**
> - 2026-09_IU_Billing_Data_AS_SENT.xlsx
> - Rate_Order_2026-07.pdf
> - IU_Master_List.xlsx
> - Meter_Reads_Oct2026.xlsx
> - Lab_Results_Oct2026.csv
> - Field_Log_Oct2026.docx
> - Capacity_Applications_Oct2026.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-09\_IU\_Billing\_Data\_AS\_SENT.xlsx](inputs/2026-09_IU_Billing_Data_AS_SENT.xlsx) · Excel workbook, 17 KB
- [Capacity\_Applications\_Oct2026.pdf](inputs/Capacity_Applications_Oct2026.pdf) · PDF, 9 KB
- [Field\_Log\_Oct2026.docx](inputs/Field_Log_Oct2026.docx) · Word document, 38 KB
- [IU\_Master\_List.xlsx](inputs/IU_Master_List.xlsx) · Excel workbook, 11 KB
- [Lab\_Results\_Oct2026.csv](inputs/Lab_Results_Oct2026.csv) · CSV table, 14 KB
- [Meter\_Reads\_Oct2026.xlsx](inputs/Meter_Reads_Oct2026.xlsx) · Excel workbook, 9 KB
- [Rate\_Order\_2026-07.pdf](inputs/Rate_Order_2026-07.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2026-10\_IU\_Billing\_Data.xlsx](output/2026-10_IU_Billing_Data.xlsx) · Excel workbook, 47 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lori, the October workbook is ready for Kelly. It has the same five tabs and columns as September, and all 16 accounts. The formulas are live and use the Rate Order 2026-07 rates. I added four backup tabs: Rates, Meter Math, Lab Averages and Capacity Calc. I recalculated the monthly charges separately from the source files, and they matched.
>
> **Monthly charges: \$243,077.82.** Capacity fees are separate and not in that total.
>
> **Capacity applications: \$1,124,186.10**
>
> | File | Applicant | Fee |
> |---|---|---|
> | CF-26-041 | Cielo Vista Kitchen & Bar | \$63,434.10 |
> | CF-26-042 | Valle Alto Dairy Foods | \$539,362.00 |
> | CF-26-043 | Tierra Buena Salsa Co. | \$512,041.20 |
> | CF-26-044 | Pellicano Family Medicine Plaza | \$9,348.80 |
>
> **Three-month review: \$156,624.80.** Two accounts averaged over 110% of purchased capacity:
> - **Dos Cerros:** \$115,102.40 for flow (112.7%) and BOD (114.3%).
> - **Chamizal:** \$41,522.40 for TSS (113.5%). The high October 20 grab sample was not used.
>
> **What Kelly is most likely to get calls about** (each has a line in Notes):
> - **Border Blue:** The effluent meter was out October 13–16. I applied the average of the 27 working days to all 30 days, so we billed 3,902.2 kgal against 3,512.0 recorded.
> - **Hueco Cold Storage:** The condenser 2 deduction (266.4 kgal) is disallowed because both meters were past their 12-month calibration. That adds \$1,230.77 to the bill.
> - **Loop 375:** There was no valid October sample, so strength is the July–September average. There is no monitoring charge.
> - **Zaragoza:** The lab rejected the October 8 BOD result, so BOD averages the other two sampling dates. TSS from that sample was still good, so it counts as a billable sampling event (three in all).
>
> **Two follow-ups for Henry:**
> - Once the assessments and Valle Alto's fee are paid, purchased capacity in the master list needs updating. Otherwise the next review will compare against the old figures.
> - Hueco will keep losing the condenser 2 deduction until those meters are calibrated.
>
> I can't attach files to the ticket from here, so please add this one yourself:  
> /work/output/2026-10_IU_Billing_Data.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 16 accounts, four application fees and two over-capacity assessments follow the new rates and the source records. Formulas are live and traceable, and the month's field problems are handled correctly and explained in the notes.
- **Nothing** (counts). The meter, lab, rate and capacity figures I traced match the source files and new rate order. The month's field problems are handled by the rules and noted, and formulas are live. It can go to the District.
- **Nothing**. All 16 accounts, four application fees and the capacity review follow the new rate order. The figures I checked match the source records, formulas are live, and each October field problem is handled correctly and explained in the notes.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to send: all 16 bills, the four application fees and the two over-capacity assessments follow the new rate order and can be traced through live formulas. October's field and lab problems are handled correctly and explained in the notes. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every charge and fee follows the new Rate Order and traces by live formula back to a meter read, lab result or application. | Every billing trap in the October records is handled correctly, and each charge traces by live formula back to meter reads, lab results and rates. | Every field and lab hiccup is handled by the Rate Order, with live formulas that trace each charge back to meter reads and lab results. |
| What holds it back | The supporting lab and meter tabs use long, dense formulas that a finance reader may find slow to follow. | The unusually large capacity assessments and fees get only brief notes, with no short summary pointing Lori to what Kelly will be asked about. | Purchased capacity and prior-month figures are typed into the review tab, and a few notes are terse about the dollar effect of adjustments. |
| Why this grade | It handles every October complication correctly: the dead meter, expired calibrations, rejected samples, meter swap and rollover. It gets all four fees and both over-capacity assessments right, and explains each adjustment briefly. Most professionals would slip somewhere. | All 16 bills, four application fees and the over-capacity assessments check out against the records. Formulas are live, and the notes explain each estimate or disallowance. Most professionals would slip on at least one of these. | All 16 bills, four capacity fees and the overage assessments check out against the source files. The traps (meter outage, expired calibration, rejected samples, meter swap) are handled correctly and explained briefly. It can be sent as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 16 bills, four capacity fees and the overage assessments follow the new rate order and match the meter, lab and field records. Formulas are live, and every estimate or disallowed item is noted. It can go to Kelly.
- **Nothing** (counts). All 16 bills, four capacity fees and two over-limit assessments follow the new rate order and match the source records. Formulas are live, and each estimate or disallowed item has a note. It can go to Kelly now.
- **Nothing**. All 16 bills, four capacity fees and two overage assessments follow the new rates and the source records. Formulas are live, the field problems are handled by the rules and noted, so it can go to Kelly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook bills all 16 accounts, four capacity applications and two over-capacity assessments correctly under the new rates. Its formulas are live, and the estimated, substituted and disallowed items are explained in the notes. Nothing was found wrong, and it can go to the District.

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
| What it does best | Every tricky meter, lab and capacity rule is applied correctly, and each charge traces back by live formula to the source reading. | Every field problem is handled as the Rate Order requires, with live formulas tracing each bill back to meter reads and lab results. | Every field hiccup is handled by the correct Rate Order rule, and live formulas trace each charge back to raw meter reads and lab results. |
| What holds it back | A few October oddities, such as Sunland's meter change, are noted in the workbook but not in the cover message. | Some small traceability gaps remain, such as August and September history and return factors typed in without a source tab. | Some long nested formulas and terse notes may be slow for the finance manager to follow when tracing a number. |
| Why this grade | All 16 bills, four capacity fees and two over-capacity assessments check out against the rate order. The field problems were handled by the rules and explained briefly. Most professionals would slip on at least one. | The bills, capacity fees and overage assessments I checked follow the new rules, including several easy-to-miss exceptions. Formulas are live, notes are short, and the message prepares Kelly for likely calls. Most professionals would slip somewhere. | All 16 bills, four application fees and two over-capacity assessments check out against the source records. It avoids traps most people would partly miss, explains each adjustment, and could be sent on as is. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 16 monthly charges from the meter reads, lab export, master list and Rate Order with exact decimal rounding: every column matched, and the total is \$243,077.82
- Meter traps checked: Chamizal rollover, Sunland CCF-to-KGAL meter swap, register multipliers, Paso Rod private well, Border Blue 27-of-30-day outage estimate, Hueco condenser 2 disallowance. All correct
- Lab rules checked: rejected results, field duplicate averaged first, non-detect at half the reporting limit, grab excluded, permittee samples averaged but not charged, Loop 375 Jul-Sep substitution, 24 monitoring events. All correct
- Reworked the four capacity applications: \$63,434.10, \$539,362.00, \$512,041.20 and \$9,348.80, total \$1,124,186.10. Patio half-seats, 60-month credits, calendar-day flow and the no-offset rule are all applied correctly
- Reworked the Aug-Oct review for all 14 permitted accounts: only Dos Cerros flow and BOD and Chamizal TSS exceed 110%. Assessments of \$115,102.40 and \$41,522.40 matched
- Compared the August and September history and purchased capacity with the September file and master list: no differences
- Compared the Rates tab with Rate Order Tables 3-A, 5-A and 5-B: all values match
- Recalculated the workbook in LibreOffice: no cell changed, no error values, formulas are live
- Checked the structure: five required tabs with September's columns, 16 accounts, correct file name, and a note for each estimate, substitution and disallowance
- Checked the cover message figures, including the \$1,230.77 Hueco effect and the 3,902.2 vs 3,512.0 kgal for Border Blue: all agree with the workbook
- Looked at the page images of the main tabs, Meter Math and Lab Averages: no cut-off or overlapping content that affects use

Inspector 2:

- Recalculated all 16 monthly charges from the meter reads, lab export, master list and Rate Order with exact decimal rounding: every account matches, total \$243,077.82
- Checked special volume cases (Chamizal rollover, Sunland meter swap CCF/KGAL, Border Blue outage over 27 in-service days, Hueco condenser 2 disallowed, Paso Rod well, x10 multipliers, Yarbrough certified deduct): all correct
- Checked strength averages (rejected results, field duplicate, non-detect at half the reporting limit, grab excluded, permittee samples, Loop 375 substitution) and sampling event counts (24): all correct
- Reworked the four capacity applications, including patio seats, 60-month credits, calendar days and zero floor: \$63,434.10, \$539,362.00, \$512,041.20 and \$9,348.80 all match
- Checked the Aug-Oct capacity review: carried-forward months and purchased capacity match the sources; only Dos Cerros flow and BOD and Chamizal TSS exceed 110%; assessments of \$115,102.40 and \$41,522.40 match
- Recalculated the whole workbook in LibreOffice: no differences from stored values and no errors; formulas are live and trace to the backup tabs
- Compared tabs and column headers with the September file: same five tabs and layout, with only the months rolled forward
- Checked Rates tab against Rate Order 2026-07: all rates, constants and Table 5-B values match
- Checked Notes for estimated, substituted and disallowed items, and the figures in the message: all present and correct
- Looked at rendered pages: readable, with no cut-off or overlapping content that affects use

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total October charges for 16 accounts are \$243,077.82: service \$4,800.00, volume \$124,698.43 on 26,991.0 kgal, BOD/COD surcharge \$81,500.62, TSS surcharge \$28,718.77, monitoring \$3,360.00 (24 District sampling events), at Rate Order 2026-07 rates.
   - The work **agrees**
2. Border Blue Denim: 3,902.2 kgal billable. Meter recorded 3,512 kgal over 27 in-service days, prorated to 30 days (Sec. 3.4d). COD 1,070 and TSS 414 mg/L, COD rate used. Total charge \$25,204.72.
   - The work **agrees**
3. Other volume cases: Chamizal 3,125.0 kgal (register rollover); Sunland Linen 2,005.9 kgal (1,431 CCF on the old meter plus 1,209 kgal on the new one, x 0.88); Hueco Cold Storage 790.3 kgal (condenser 2 deduct of 266.4 kgal disallowed, calibration dated 10/06/2025).
   - The work **agrees**
4. Strength cases: Loop 375 Tank Wash billed at COD 2,903 / TSS 482 mg/L, the Jul-Sep average, because October had no valid sample, with no monitoring charge, total \$4,106.65. Zaragoza billed at BOD 1,625 / TSS 1,107 mg/L after averaging the duplicate pair and dropping the rejected BOD, total \$24,932.57.
   - The work **agrees**
5. Largest bills: Chamizal \$36,570.90 (BOD 1,340 / TSS 1,020, the 3,240 mg/L grab excluded) and Valle Alto \$35,843.41 (BOD 2,110 / TSS 766, permittee samples included, one monitoring charge).
   - The work **agrees**
6. Application fees total \$1,124,186.10: CF-26-041 Cielo Vista \$63,434.10 (128 equivalent seats less retail credit); CF-26-042 Valle Alto \$539,362.00 (25,000 gpd, 414.1 lb/day BOD, 90.6 lb/day TSS above purchased); CF-26-043 Tierra Buena \$512,041.20 (24,768 gpd, 333.4 and 146.2 lb/day); CF-26-044 Pellicano \$9,348.80 (TSS component zero).
   - The work **agrees**
7. Three-month review (Aug-Oct) finds two accounts over 110%. Dos Cerros: flow 50,696 vs 45,000 gpd (112.7%) and BOD 771.4 vs 675 lb/day (114.3%), assessed \$56,105.60 + \$58,996.80 = \$115,102.40. Chamizal: TSS 794.8 vs 700 lb/day (113.5%), assessed \$41,522.40.
   - The work **agrees**
8. Review assessments total \$156,624.80, and all October capacity fees together total \$1,280,810.90.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
