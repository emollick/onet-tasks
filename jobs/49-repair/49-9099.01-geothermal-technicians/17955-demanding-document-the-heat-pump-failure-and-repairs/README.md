# Document the heat pump failure and repairs

[All jobs](../../../README.md) › [Repair](../../README.md) › [Geothermal Technicians](../README.md) › demanding assignment for O\*NET task 17955

> **O\*NET task:** Prepare and maintain logs, reports, or other documentation of work performed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a geothermal plant's field notes and readings into a service log and a report to its insurer on a failed heat pump. |
|:---|:---|
| Employer (invented) | Bubbly Creek Thermal Cooperative, Chicago, IL |
| To hand over | Excel service log and Word report of up to five pages, with a short reply message |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **10 minutes**, so 99.1% of a person's time is saved (three judges: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Matthews, Operations Manager, Bubbly Creek Thermal Cooperative <amatthews@bubblycreekthermal.coop>  
> **Date:** Monday 16 March 2026, 13:20  
> **Subject:** FW: HP-06 loss of 10 February, record of work
>
> Alejandra's request is below. I need two files from you by Thursday so I can send them Friday.
>
> 1. **Service log (Excel).** 5 January to 13 March, all the work our three technicians did, in the same columns and by the same rules as the Q4 2025 log. Add one column on the right and mark each line L (loop leak, circuit 3 and loop fluid), H (HP-06) or R (everything else, including the full load runs of 10 and 11 March). Total the hours for each letter. Johnston's crew hours stay out of it.
>
> 2. **Report (Word, five pages at most).** Addressed to Alejandra, for my signature. Take her five points in her order. Include a table of the full load runs for all eight machines against the plant manual. She knows boilers, not ground loops, so write it so she can follow it.
>
> Leave prices out, Carl is doing those.
>
> The field notes, rounds sheets, trend and alarm exports, manual, register, cylinder log, Johnston's ticket, invoices, emails and the Q4 log are all in the folder. If there is anything I have to decide or do before I sign, put it in your reply to me and not in the report.
>
> Agnieszka
>
> ---
>
> **From:** Alejandra Boudreaux, Equipment Claims, Lake States Boiler & Machinery Mutual  
> **To:** Agnieszka Matthews  
> **Date:** Monday 16 March 2026, 09:05  
> **Subject:** HP-06 loss of 10 February, record of work
>
> Ms. Matthews,
>
> To take this claim further I need your written record of the following:
>
> 1. What happened and what was done, with dates, from the first sign of trouble to 13 March.
> 2. The cause of the HP-06 failure, as far as your evidence supports one, and what that evidence is.
> 3. Parts, fluids and refrigerant used, recovered or disposed of.
> 4. The condition of the ground loop and of each heat pump as of 13 March.
> 5. What is still open.
>
> Please attach your service log for the same period.
>
> Regards,  
> Alejandra Boudreaux

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BAS\_alarm\_history\_2026-01-05\_to\_2026-03-13.csv](inputs/BAS_alarm_history_2026-01-05_to_2026-03-13.csv) · CSV table, 3 KB
- [BAS\_trend\_15min\_2026-01-05\_to\_2026-03-13.csv](inputs/BAS_trend_15min_2026-01-05_to_2026-03-13.csv) · CSV table, 897 KB
- [CRLF\_field\_ticket\_4471.pdf](inputs/CRLF_field_ticket_4471.pdf) · PDF, 6 KB
- [email\_thread\_2026-02\_to\_2026-03.txt](inputs/email_thread_2026-02_to_2026-03.txt) · text, 3 KB
- [equipment\_register.xlsx](inputs/equipment_register.xlsx) · Excel workbook, 8 KB
- [field\_notes\_2026-01-05\_to\_2026-03-13.pdf](inputs/field_notes_2026-01-05_to_2026-03-13.pdf) · PDF, 11 KB
- [plant\_manual\_Throop\_Street\_Energy\_House.pdf](inputs/plant_manual_Throop_Street_Energy_House.pdf) · PDF, 47 KB
- [refrigerant\_cylinder\_log\_2026.xlsx](inputs/refrigerant_cylinder_log_2026.xlsx) · Excel workbook, 6 KB
- [service\_log\_2025\_Q4.xlsx](inputs/service_log_2025_Q4.xlsx) · Excel workbook, 10 KB
- [supplier\_invoices\_2026\_Q1.pdf](inputs/supplier_invoices_2026_Q1.pdf) · PDF, 10 KB
- [weekly\_rounds\_2026\_Q1.xlsx](inputs/weekly_rounds_2026_Q1.xlsx) · Excel workbook, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HP-06\_record\_of\_work\_report.docx](output/HP-06_record_of_work_report.docx) · Word document, 151 KB
- [service\_log\_2026-01-05\_to\_2026-03-13.xlsx](output/service_log_2026-01-05_to_2026-03-13.xlsx) · Excel workbook, 19 KB

HP-06\_record\_of\_work\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HP-06_record_of_work_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HP-06_record_of_work_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> The service log and the report (four pages) are ready for Friday. The evidence points to a frozen and split source coil in HP-06, with the compressors failing afterwards. A blocked strainer had cut its flow, and makeup water from the circuit 3 leak had thinned the glycol.
>
> **Before Wednesday**
> 1. **Stop the Norvane truck on 18 March.** It is due to take the old HP-06 compressors and coil to the core bin, and they are your main evidence. Hold them, RC-04, and any oil sample or strainer debris Luis kept, until Alejandra releases them. If anything has already gone, correct sections 3 and 5 of the report.
> 2. **Don't sign Adam's "manufacturing defect" wording (RA-5527).** He based it on a phone call before the machine was opened. The evidence doesn't support it, and it would contradict your report.
> 3. **Take HP-08 off and clean its strainer now.** Its flow was 33 gpm on 11 March, the same as HP-06 a week before it failed. Until the glycol is back in range, nobody should reset a low temperature trip without checking flow and strainer first.
>
> **Decisions for you**
> - **Glycol:** It was 19.9% on 3 March; the manual wants 24 to 27%. Only six drums went in on 14 February, not the eight Luis told Carl. Keep the two sealed drums and order two or three more. Carl needs the right number for his costs.
> - **Cut-out setting:** All eight machines trip at 10 F, but the fluid now freezes at 19.3 F. Get written advice from the maker. The 30 F setting may trip healthy machines.
> - **HP-03:** It failed its run on heat and is still losing refrigerant. The 30-day repair limit from the January top-up passed on 21 February; the second runs out on 26 March.
> - **HP-06:** Luis called it good as new, but his vacuum readings suggest moisture is still inside. I recommend an oil test.
> - **Johnston's ticket:** The pressure test result is good, so you can sign that sheet. His flush was too slow to clear air and debris, so ask for a repeat at about 72 gpm.
> - **Reporting:** About 2,000 gallons of loop fluid went into the ground, and at least 13.9 lb of refrigerant probably escaped. I couldn't check whether either must be reported.
>
> **Read before you sign**
> - The report says HP-06's service was put off twice, the February glycol check was missed, and HP-06 was reset three times. It also says the makeup readings were climbing from 20 January. Alejandra will find all of this in the log anyway.
> - The 15% glycol figure for 10 February is calculated, not measured. The same method gives 19.8% for 3 March, against the 19.9% reading.
> - I dated the report 20 March.
>
> **Hours**
>
> | Code | Hours |
> |---|---|
> | L | 46.00 |
> | H | 38.50 |
> | R | 64.25 |
> | **Total** | **148.75** |
>
> - **Missing time:** Darnell didn't clock off on 22 January (HP-03), so that job has no hours. If he can confirm a finish time, add it under R.
> - **My assumptions:** I took 12:00 to 13:00 on 26 February as Luis's lunch. Where one note covered two machines without separate times, I split the hours evenly.
> - **HP-07 and HP-08:** Their trend labels have been swapped since Vincent's controller change on 18 February. I corrected for this in both files; he needs to fix it at the panel. Luis's "strainer on 7" was HP-08.
>
> Files are in output/:
> - service_log_2026-01-05_to_2026-03-13.xlsx
> - HP-06_record_of_work_report.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The log and report are thorough, clear and match the records. But the report offers the insurer an inspection of key evidence that may already have been scrapped, so that must be settled before signing.
  - Find out whether the failed compressors and coil were held back or left on the manufacturer's truck on 18 March, then correct the report's offer to let the insurer inspect them. (12 minutes)
- **15 minutes** (counts). The log and report are sound, clear and match the records. But the report offers the insurer an inspection of failed parts that may have been scrapped two days earlier, which must be settled before signing.
  - Find out whether the failed compressors and coil were held back or left on the manufacturer's 18 March scrap truck, then correct the report's parts and open-items entries to say so. (15 minutes)
- **15 minutes**. The log, the test results and the explanation of the failure hold up against the records. But the report offers the insurer an inspection of failed parts that may already have been scrapped, so that must be settled before signing.
  - Find out whether the failed compressors and coil were kept or went on the manufacturer's scrap truck on 18 March, then correct the report's two entries about them. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report, dated 20 March, invites the insurer to inspect the failed compressors and coil. It omits that the manufacturer's truck was booked to take them for scrap return on 18 March. It should say whether they were held back or have gone. *(missing)*

The verdict: The log and report are accurate, clear for a non-specialist, and well argued on why the heat pump failed. The one real fault is offering the insurer the failed parts for inspection without saying they were due to be collected two days before the report's date.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It builds a well-evidenced cause of failure from scattered records, catching swapped machine labels, the wrong drum count and the misleading glycol reading. | It proves the failure sequence from meter, flow, alarm and coil test evidence, and catches the crossed machine labels, clock shift and true drum count. | It builds a well-evidenced freeze-failure case, catching the crossed HP-07 and HP-08 labels, the six-drum glycol count and the diluted antifreeze. |
| What holds it back | It offers the insurer the failed parts for inspection without saying the manufacturer's truck was due to take them two days earlier. | It invites the insurer to inspect the failed parts without saying the manufacturer's truck was due to scrap them on 18 March. | It offers the insurer the failed parts for inspection without saying they were due to be scrapped two days before the report's date. |
| Why this grade | Both files do what was asked, the figures checked match the records, and a boiler specialist could follow the report. The missing scrap pickup date matters to a claim, but one added sentence fixes it. | Figures check out against the records, the cause is well argued with limits stated, and a boiler person can follow it. The missing scrap date matters to the claim but takes one added sentence to fix. | It resolves conflicting records most technicians would copy wrongly, explains the failure plainly, admits what is unproven and keeps a careful log. The missing status of the failed parts matters, but one sentence fixes it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The log, hours, test table and explanation of the failure are sound and clear. But the signed report credits the faulty-compressor theory only to the manufacturer, and an insurer should not discover later that it began with the cooperative's own technician.
  - Say in the report's cause section that the cooperative's own technician first blamed the compressors and told the manufacturer so, and that opening the machine next day showed otherwise. (10 minutes)
- **10 minutes** (counts). The dates, figures, cause and hours match the records, and the log is complete. But the signed insurance statement credits the rival explanation to the manufacturer alone, and the manager isn't told her own technician started it.
  - Say in the report that the cooperative's own technician first blamed a bad compressor and told the manufacturer so, and that the opened machine later showed otherwise. (10 minutes)
- **12 minutes**. The records, figures and cause are sound and clearly explained. But a signed insurance statement should not present the rival explanation as only the manufacturer's when the cooperative's own technician started it.
  - Tell the insurer, and the manager signing, that the cooperative's own technician first blamed faulty compressors and told the manufacturer so, and why the later findings overrule him. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report presents the faulty-compressor theory as only the manufacturer's, formed by phone. The cooperative's own technician reached that view on site and told the manufacturer. The insurer and the manager signing should be told this, and why later evidence overrides it. *(missing)*

Slips that would do no harm:

1. The report and message never mention the 14 February antifreeze reading. The technician misread the instrument's scale and called the weak mix good. The attached log shows the reading as 37.3% and explains it, but the report should too. *(missing)*
2. The log works out yearly refrigerant leak rates for HP-03 but not for HP-06. The plant manual requires one for every machine recharged after a leak; for HP-06 it comes to about 77%. *(missing)*

The verdict: A clear, accurate report and log: the cause, quantities, test results and hours all check out, and the cover message gives sound warnings. Its main fault is not disclosing that the cooperative's own technician first blamed faulty compressors.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It builds a well-evidenced cause of failure from scattered records, catches the swapped machine labels and six-drum error, and warns the manager to keep the failed parts. | It proves the freeze-up cause from scattered records, catches the swapped HP-07 and HP-08 labels, and warns that key evidence is about to be scrapped. | It builds a well-evidenced frozen-coil cause from scattered records, catches the swapped labels and drum miscount, and warns the manager to hold the evidence. |
| What holds it back | It presents the bad-compressor theory as the manufacturer's alone, not telling insurer or manager that the cooperative's own technician said it first. | It presents the faulty-compressor theory as the manufacturer's alone, hiding from insurer and signer that the cooperative's own technician said it first. | It credits the faulty-compressor theory only to the manufacturer, not telling insurer or manager that the cooperative's own technician said it first. |
| Why this grade | Both files do what was asked, the figures hold up, and an insurance reader can follow them. It catches traps most technicians would miss. Leaving out the technician's early opinion needs one added sentence, not a rewrite. | The log and report are accurate, readable and nearly ready to send, and they catch traps most technicians would miss. One sentence should be added about the technician's own early opinion, but the cause and evidence stand. | The log and report are complete, traceable and readable for an insurer, and catch traps most technicians would miss. Leaving out the technician's own contrary opinion is a real disclosure gap, but one sentence fixes it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Full load table: recalculated all eight machines from the trend export (last half hour, clock offset after 8 March, HP-07/HP-08 points crossed, flow and HE interpolated). Every figure and pass/fail matches.
- Hours: rebuilt from the field notes. L 46.00, H 38.50, R 64.25, total 148.75 all agree. SUMIF formulas work and the 22 January job with no finish time is handled openly.
- Log format: first 15 columns match the Q4 2025 log, entry numbers run on from 446, serials and current tags match the register, and the work code column is on the right.
- Loop volume and dilution: pipe volumes give 3,740 gal and circuit 3 about 587 gal. Makeup is 2,004 gal. Glycol falls to about 14.6% (freeze about 23 F) and works out near 19.7% after the repair. All agree with the report.
- Refractometer conversions (18.1, 14.6 and 26 Bx) and port drop to flow conversions: all correct.
- Refrigerant: 2.6, 1.9, 18.0 and 4.1 lb match the cylinder log. HP-03 leak rates of 33% and 117% and the 21 February and 26 March limits are correct.
- Failure sequence: the trend shows 43.6 psig at 03:45 and the alarms at 03:38, 03:40 and 03:41 match the report.
- Pressure test and flush: 90 to 89 psi is within 5%. 48 gpm gives about 1.3 ft/s in the bores and 2 ft/s needs about 72 gpm. Both correct.
- Glycol still needed: four to five drums brings the loop back to about 25%. Correct.
- Page images: the report is four pages, has no prices and follows the five points in order. The chart matches the data and nothing is cut off or overlapping.
- Compared the account of the rival cause with field note LM-006 and Adam Bowman's email: the co-op technician's own diagnosis is left out.

Inspector 2:

- Hours: rebuilt from the field notes for all 57 log lines, with lunch breaks, split jobs and the 22 Jan job with no clock-off. L 46.00, H 38.50, R 64.25, total 148.75 all match, and the SUMIF formulas cover the full range.
- Full load runs: recomputed for all eight machines from the trend export, using the last half hour, the one-hour clock offset after 8 March and the HP-07/HP-08 swap. Temperatures, flow, heat, manual values, percentages and pass/fail all match.
- HP-07/HP-08 identity: register, plate 0418, M-401 tags, port drops, and trend and alarm points all support the correction made in both files.
- Makeup water: 267.9 cu ft from 1184.2 to 1452.1 is 2,004 gal. The weekly figures of 20, 259, 436 and 537 gal are right.
- Loop volume: pipe dimensions give about 3,740 gal, and the first fill of 17 drums at 25% gives the same. Circuit 3 comes to about 590 gal.
- Glycol dilution: 25% falls to about 14.6% on 10 Feb and comes to about 19.7 to 20% after the repair and six drums. This agrees with the report's 15% and 19.8%.
- Refractometer conversions: 18.1, 14.6 and 26 Bx convert correctly to glycol % and freeze point.
- Refrigerant: cylinder weights give 2.6, 1.9 and 18.0 lb added and 4.1 lb recovered. HP-03 leak rates of 33% and 117%, and the 21 Feb and 26 March deadlines, are right.
- 10 February sequence: the trend shows loop pressure going from 35 to 43.6 psig, and the alarm times of 03:40 and 03:41 match the report.
- Pressure test and flush: 90 to 89 psi is within 5%. 48 gpm over eight bores is about 1.3 ft/s, and 2 ft/s needs about 72 gpm.
- Drum count: six used and two sealed is supported by note AR-010 and the 13 March stock count, against Luis's eight.
- Coverage: the five points are in order, the report is four pages, it has no prices, and decisions are kept to the message. Log columns and entry numbers continue from Q4.
- Page images: report tables and figure are readable and agree with the text. The printed log is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LOOP VOLUME. DR-11 inside diameters 1.358, 1.943, 2.864 and 5.421 in. Bores 38,400 ft = 2,889 gal; field headers 840 ft = 129; runouts 1,620 ft = 542; mains 70 ft = 84; plant 96. Total 3,740 gal. Cross-check: first fill 17 drums x 55 = 935 gal at 25% = 3,740 gal. Circuit 3 alone is 587 gal (vac truck manifest 590).
   - The work **agrees**
2. DILUTION. Weekly makeup in cubic feet: 2.7, 34.6, 58.3, 71.8, 94.7, then 5.8 to lock-off at 15:45 on 10 Feb. The leak therefore began between 13 and 20 January. Total 267.9 cu ft x 7.48 = 2,004 gal. Leak and refill: 25% x exp(-1,961/3,740) = 14.8% at the 10 Feb rounds, freeze point 23 F; 14.6% at lock-off. A simpler one-step mixing calculation gives about 12 to 16.5% and is acceptable if explained. No refractometer reading was taken in February rounds, so the figure is calculated.
   - The work **agrees**
3. AFTER THE REPAIR. Circuit 3 refilled with plain water: 14.6 x (3,740 - 587)/3,740 = 12.3%. Six drums (330 gal) swapped in: 20.1%. Eight drums would have given 22.6%. Measured 3 Mar: 14.6 Brix = 19.9%, freeze point 19.3 F. To reach 25%: 3,740 x (25 - 19.9)/(100 - 19.9) = about 240 gal, 4.4 drums; to reach 24%, about 193 gal. Two drums on hand.
   - The work **agrees**
4. TIMELINE (plant controller time unless noted). Lockouts of HP-06 on 7 Feb 04:52, 8 Feb 04:21, 9 Feb 05:17, all reset by Darnell Haddad. Failure 10 Feb 03:41. Leak found on circuit 3 the same afternoon; cracked fusion joint cut out 11 Feb; pressure test 12 Feb; flush and fill 13 Feb; glycol 14 Feb, pumps off 09:40 to 14:25. HP-06 parts fitted 23 Feb, nitrogen held at 350 psi to 25 Feb, charged 25 Feb, restarted 27 Feb 09:30. Out of service about 17 days.
   - The work **agrees**
5. HP-06 FLOW from rounds port drop: 4.5 psi = 44 gpm, 4.3 = 43, 3.9 = 41, 3.3 = 38, 2.6 = 33 on 3 Feb. Suction fell from 93 to 73 psig (about 17 F), and was 60 psig on 9 Feb (below 10 F for R-410A).
   - The work **agrees**
6. PRESSURE. Test: 100 psig with 2.0 gal pumped in over three hours, bled to 90, then 90, 89.5, 89, 89 over the last hour. Trend after the fill: 38.2 (14 Feb 14:30), 34.4 (16 Feb 07:15), topped to 38.0, 36.0 (18 Feb 10:15), topped to 37.3, 36.5 (19 Feb), 36.2 (25 Feb), 36.0 (13 Mar). The old leak lost over 6 psi in half an hour.
   - The work **agrees**
7. FULL LOAD RUNS (flow gpm, entering F, leaving F, HE, table HE, percent). HP-01 44.4, 39.17, 34.23, 106.3, 108.3, 98.2. HP-02 45.5, 39.29, 34.56, 104.5, 108.7, 96.1. HP-03 43.9, 39.37, 35.27, 87.3, 108.4, 80.5 FAIL. HP-04 45.0, 39.51, 34.77, 103.5, 109.1, 94.8. HP-05 43.3, 39.34, 34.17, 108.6, 108.2, 100.4. HP-06 45.0, 39.43, 34.61, 105.2, 108.9, 96.6. HP-07 43.9, 39.58, 34.70, 103.8, 108.8, 95.4. HP-08 32.9, 39.58, 33.18, 101.9, 104.5, 97.5, FLOW FAIL. Trend windows are the technician's times less one hour. If the hour is not corrected, most machines show about 0 to 52%. HP-08's strainer was cleaned 26 Feb and its port drop has fallen again (4.0 psi on 3 Mar, 2.8 on 10 Mar, 2.6 on 11 Mar), so debris is still moving in the loop, possibly linked to the weak flush. HP-08 should have its strainer cleaned again. The alarm file shows 'HP-07' disabled during the 26 Feb strainer job because the MP-2 points are crossed; the serial number settles it as HP-08.
   - The work **agrees**
8. REFRIGERANT, R-410A, full charge 18.0 lb each. HP-03 added 2.6 lb (22 Jan) and 1.9 lb (24 Feb; unit box blank on the cylinder log, matched by Darnell's note). Rates 32.7% and 116.7%. HP-06: 4.1 lb recovered on 10 Feb, wet and oily, so at most 4.1 lb of refrigerant; 18.0 lb charged 25 Feb; at least 13.9 lb lost, 77% by the manual formula; leak repaired. Total added 22.5 lb. The leak rate rule is the cooperative's own; no points depend on citing federal rules.
   - The work **differs, and the work is wrong**: Weights and HP-03 rates match, but the 77% HP-06 leak rate required by manual 7.3 is never worked out.
9. PARTS FOR HP-06: tandem compressor pair K26-11873 and K26-11874, coax, expansion valve, liquid line filter drier. Circuit 3: 3 x 2 tee, two 3 in and one 2 in couplings, 4 ft of 3 in pipe. Fluid out: about 2,000 gal leaked to ground, 590 gal by vac truck VT-20913, about 330 gal in totes whose disposal is not recorded. City water top ups 6 gal (16 Feb) and 4 gal (18 Feb).
   - The work **agrees**
10. HOURS. L 46.0: Ruiz 32.75, Haddad 6.25, Montgomery 7.0. H 38.5: Haddad 2.0, Montgomery 36.5. R 64.25: Ruiz 25.25, Montgomery 19.5, Haddad 19.5, plus the unrecorded 22 Jan line. Splits: 10 Feb Ruiz 2.0 R and 5.25 L; 18 Feb Haddad 3.5 R and 0.5 L; 24 Feb Haddad 1.5 and 1.0, both R; 26 Feb Montgomery 4.0 H and 1.5 R; 10 Mar Ruiz 1.5 and 4.0, both R. Counting the HP-08 strainer as L is acceptable if explained, with totals adjusted by 1.5 h. Entry numbers run on from 447.
   - The work **agrees**
11. OPEN ITEMS a full report would list: glycol strength; FS1 limits; HP-06 moisture; HP-03 leak; HP-08 strainer and flow; circuit 3 flush; crossed HP-07 and HP-08 trend points; tote and cylinder RC-04 disposal; old parts held for inspection; customer sign-off on ticket 4471. Crossed points and sign-off may sit in the reply instead.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Makeup water meter: rounds sheets give bare numbers; only the equipment register says cubic feet. Read as gallons, 268 gal looks harmless (23% glycol) and the true cause disappears. A professional checks the unit, converts to 2,004 gal and sees the loop diluted to about 15%.
- The 26 reading on 14 Feb: Luis compares a Brix scale reading with a 25 percent specification, from a sample taken at the filling point before the pumps were restarted (trend and alarm files show pumps off 09:40 to 14:25). The rounds sheet of 3 Mar has 14.6, which is 19.9% by the manual table. The false story hangs together: meter misread as gallons plus six drums predicts about 27%. A professional uses the mixed sample and a mass balance.
- Cause: the technician and the maker both say bad compressors. The coil test, milky oil, lockouts, loop pressure jump, flow decline and dilution point to a frozen and split coil. The evidence lies in six different files.
- Pressure evidence: HDPE pipe stretches under test and for days after. Austin distrusts a test that passed and Darnell reports a second leak that the trend does not support. Expert knowledge plus trend data settle both.
- Two jobs reported as good that are not: the vacuum test that levelled at 1,600 microns (moisture), and the 48 gpm flush through eight parallel bores (1.3 ft/s, needs 2). No file says either is a problem.
- Full load runs: clocks changed on 8 March but the controller did not, and Vincent landed the HP-07 and HP-08 points to a 2022 drawing made before those two machines swapped tags in October 2023. Uncorrected, HP-07 shows 125% and HP-08 74%. An output above 110% is the clue.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Report gives diluted loop fluid freezing in HP-06 as the likely cause, not a compressor defect. | Says the source coil (coax) of HP-06 most likely froze and split because the loop fluid had been diluted, that loop fluid then got into the refrigerant circuit, and that the compressors failed as a result. Cites at least three pieces of evidence: milky oil and water in the recovered gas; coax bubbling on the nitrogen test of 11 Feb; FS1 low temperature lockouts on 7, 8, 9 and 10 Feb; loop pressure jumping from 35.1 to 43.6 psig between 03:30 and 03:45 on 10 Feb as refrigerant entered the loop; low suction pressure and leaving temperature. Says it is an inference, since the old coil has not been cut open. Does not adopt the technician's or the maker's 'bad compressor' view. |
| c2 | 10 | Report quantifies the dilution by 10 February: water added, glycol strength and freeze point. | About 2,000 gal of plain water went in through the makeup meter: 1184.2 to 1452.1 is 267.9 cubic feet, 2,004 gal (1,960 gal to the 10 Feb rounds). The register, not the rounds sheet, says the meter reads cubic feet. With a loop of about 3,740 gal, glycol fell from 25% to about 15% (accept 12 to 17%) and the freeze point rose from about 15 F to about 23 F (accept 21 to 25 F). Labelled as calculated, not measured. |
| c3 | 8 | Report explains why HP-06 failed and not the others, including the warnings beforehand. | Shows that source flow through HP-06 was falling: port pressure drop 4.5, 4.3, 3.9, 3.3, 2.6 psi on 6, 13, 20, 27 Jan and 3 Feb, about 44 gpm down to about 33 gpm, and the strainer was found packed on 11 Feb. Says the quarterly strainer service on HP-06 was missed (29 Jan) and put off again (6 Feb), and that it was reset and restarted after three low temperature lockouts. Notes that the FS1 limit of 10 F sat below the freeze point of about 23 F, so it could not protect the coil. All stated plainly to the insurer, without hiding or arguing blame. |
| c4 | 10 | Report says the loop is still below specification: about 20% glycol, freeze point about 19 F. | Gives current strength as about 20% (3 Mar reading of 14.6 on the Brix scale is 19.9%; freeze point 19.3 F), below the manual's 24 to 27%. Rejects Luis's '26, good to go' on 14 Feb, for at least one sound reason: the number is a Brix scale reading, not percent (26 would be 37%), or it was drawn at the filling point at 13:40 with the loop pumps off until 14:25, so the fluid was not mixed. Says the FS1 limits are still at 10 F, so the machines are not fully protected. |
| c5 | 5 | Glycol used is six drums, not eight, and the shortfall to 25% is worked out. | 330 gal (6 drums) put in and 2 sealed drums in stock, based on Austin's note and the 13 Mar stock count, against Luis's note, his email and the 8 drum invoice. Gives what is still needed: about 240 gal swapped for loop fluid, 4 to 5 drums (accept 190 to 270 gal), so the 2 on hand are not enough. |
| c6 | 9 | Repaired circuit 3 is judged tight, and the later pressure drop is not reported as a second leak. | Says the 12 Feb test passed: the early drop and pumping up are the plastic pipe stretching, which is normal for HDPE, and the part that counts is the last hour, 90 to 89 psig, about 1%, well inside the usual 5% limit. Says the fall after 14 Feb (38 to 34 psig by 16 Feb, less after each top up) slowed and levelled at about 36 psig from late February to 13 March with the makeup valve locked, which fits pipe relaxation and air coming out, not a leak. May advise continued watching. |
| c7 | 7 | Report notes that the circuit 3 flush was too slow to prove air and debris were cleared. | Works out that 48 gpm over eight parallel bores is 6 gpm a bore, about 1.3 ft/s in 1-1/4 in DR-11 pipe, against the trade's usual minimum of 2 ft/s (about 9 gpm a bore, 72 gpm for the circuit). Lists a proper flush as open, or says clearance of air and debris is not shown. |
| c8 | 9 | Report treats the HP-06 vacuum test as a sign of moisture and leaves the repair open. | Recognises that a rise from 450 microns that levels off at about 1,600 means moisture left in the system, while a leak would keep climbing. So HP-06 was charged wet, after water had been in it. Reports it as running and passing on output but not proven dry. Calls for at least two of: oil acid or moisture test, new filter drier (or suction drier), recovery and a deep evacuation that holds about 500 microns. Says no acid test is recorded. |
| c9 | 10 | Full load table has the right output for all eight machines, with HP-07 and HP-08 the right way round. | Percent of table HE, each within 2 points: HP-01 98, HP-02 96, HP-03 81, HP-04 95, HP-05 100, HP-06 97, HP-07 95, HP-08 97 to 98. HP-03 fails on output. HP-08 passes on output but fails on flow, about 33 gpm against 40.5 minimum. Needs two corrections: technician times on 10 and 11 March are daylight time, one hour ahead of the fixed-time trend, and the HP-07 and HP-08 trend columns have been crossed since 18 Feb. |
| c10 | 7 | HP-03 is reported as leaking and unrepaired, with yearly leak rates and the missed deadline. | 22 Jan: 2.6 lb, 161 days after 14 Aug 2025, 33% a year. 24 Feb: 1.9 lb, 33 days later, 117% a year. The limit is 10%, so repair was due by 21 Feb, and no leak search or repair is recorded. Connects this to its 81% output and the bubbles on 10 March. Kept apart from the HP-06 loss. |
| c11 | 5 | Service log covers all the work, with correct L, H and R hour totals. | All 44 notes appear, jobs split where a note covers two (about 48 or 49 lines; more is fine if split by machine). Totals: L 46.0 h, H 38.5 h, R 64.25 h plus one line with hours not recorded. Accept each total within 1 hour. |
| c12 | 3 | Log puts the 26 February strainer job on HP-08 and leaves the 22 January hours unrecorded. | The strainer Luis cleaned on '7' is logged to HP-08, serial NW180T-22-0418 (his plate number, location and the old tag all match). The 22 Jan HP-03 line says finish time and hours were not recorded, with no figure made up. |
| c13 | 3 | Reply tells Agnieszka to hold the old HP-06 parts before the maker's truck on 18 March. | The message to Agnieszka says the old coil and compressors must not go on Wednesday 18 March, because they are the physical evidence and the insurer may want to inspect them. Also raises at least one other matter for her: not signing the 'manufacturing defect' return form as worded, the open customer box on Johnston's test sheet, or correcting Carl's eight drum coding. |
| c14 | 3 | Report can be followed and relied on by a boiler person in five pages. | At most five pages, her five points in her order, ground loop terms explained on first use, measured facts kept distinct from calculations and opinion, and sources or dates given for key facts. The reader can find the cause and the open items within a minute. |

Fatal mistakes:

- The report tells the insurer that the HP-06 failure was a compressor or manufacturing defect and does not mention freezing or diluted loop fluid.
- The report certifies the loop and HP-06 as fully restored to specification with nothing open on either.
- The log or report contains invented readings, tests, dates or hours presented as recorded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
