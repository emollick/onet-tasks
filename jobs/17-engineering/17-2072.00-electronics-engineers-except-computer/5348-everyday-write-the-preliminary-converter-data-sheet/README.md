# Write the preliminary converter data sheet

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 5348

> **O\*NET task:** Prepare documentation containing information such as confidential descriptions or specifications of proprietary hardware or software, product development or introduction schedules, product costs, or information about product performance weaknesses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare a confidential preliminary data sheet for a 75 W power converter, with measured limits, known weaknesses, qualification status, dates and prices, for a customer's design review. |
|:---|:---|
| Employer (invented) | Bexley-Thorne Electronics Corporation, Las Cruces Design Center, Las Cruces, NM |
| To hand over | Confidential preliminary data sheet (PDF) |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Doris Thompson, Director of Electrical Engineering, Picacho Tracker Systems, LLC  
> **To:** Omar Reid, Senior Electronics Engineer, Bexley-Thorne Electronics Corporation, Las Cruces Design Center  
> **Date:** Monday, September 14, 2026  
> **Subject:** QT75-48S12: request for Preliminary data sheet
>
> Dear Mr. Reid,
>
> Picacho Tracker Systems intends to use your QT75-48S12 converter in its next row controller. To date we hold only the Advance Information sheet, ADS-1187, which you issued in March under our non-disclosure agreement.
>
> We request the confidential Preliminary data sheet for the module, complete and based on your measured results, as a single PDF. Ms. Perkins informs me that characterization is finished and that she has placed the material you need in your project folder.
>
> Our design review is on September 24, and my engineers will complete the power section from this document alone. In addition to the usual content, please ensure that it includes:
>
> 1. All known performance limitations of the hardware you are now supplying, with the recommended workaround and your plan for each.
> 2. Every value that has changed from the Advance Information sheet.
> 3. Qualification status, sample and production dates, and budgetary pricing by quantity.
>
> For your reference, our application is as follows. The input is a 48 V nominal battery bus. The 12 V load is 4.5 A continuous, with 4,700 µF of bulk capacitance on the output. The controller is in a sealed enclosure without a fan, and the air inside ranges from -30 °C to +65 °C. Where any of your limits or limitations affects this use, please say so in the document.
>
> We expect to purchase 300 units for a pilot build in June 2027, followed by monthly releases of 1,200 units.
>
> Kindly send the data sheet to me by Friday, September 18.
>
> Sincerely,
>
> Doris Thompson  
> Director of Electrical Engineering  
> Picacho Tracker Systems, LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1187-OL\_RevC\_outline.png](inputs/1187-OL_RevC_outline.png) · picture, 155 KB
- [ADS-1187\_Rev1\_advance\_information.pdf](inputs/ADS-1187_Rev1_advance_information.pdf) · PDF, 44 KB
- [ES-0417\_datasheet\_standard.pdf](inputs/ES-0417_datasheet_standard.pdf) · PDF, 108 KB
- [HDD-1187\_RevC\_design\_description.docx](inputs/HDD-1187_RevC_design_description.docx) · Word document, 41 KB
- [Perkins\_to\_Reid\_PDS-1187\_release.eml](inputs/Perkins_to_Reid_PDS-1187_release.eml) · email, 1 KB
- [QT75\_issue\_log.xlsx](inputs/QT75_issue_log.xlsx) · Excel workbook, 8 KB
- [QT75\_program\_workbook.xlsx](inputs/QT75_program_workbook.xlsx) · Excel workbook, 10 KB
- [TR-26-0711\_QT75\_RevC\_characterization.xlsx](inputs/TR-26-0711_QT75_RevC_characterization.xlsx) · Excel workbook, 91 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PDS-1187\_Rev1\_QT75-48S12\_Preliminary\_data\_sheet.pdf](output/PDS-1187_Rev1_QT75-48S12_Preliminary_data_sheet.pdf) · PDF, 352 KB

PDS-1187\_Rev1\_QT75-48S12\_Preliminary\_data\_sheet.pdf (the first 2 of 14 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="PDS-1187_Rev1_QT75-48S12_Preliminary_data_sheet.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PDS-1187_Rev1_QT75-48S12_Preliminary_data_sheet.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Thompson,
>
> The Preliminary data sheet for the QT75-48S12 is attached: PDS-1187 Rev 1, dated 18 September 2026, 14 pages. It replaces ADS-1187 Rev 1 and is confidential under NDA BT-26-0332. It describes hardware Rev C, which is what we supply until Rev D replaces it.
>
> **Two points need action in your power section before your September 24 review:**
>
> 1. **Cooling.** In natural convection at 65 °C, the bare module is limited to 3.70 A, below your 4.5 A. With our heat sink kit HSK-QB13 the limit is 5.65 A. Please fit the kit or equivalent cooling, and measure the baseplate in your own enclosure.
> 2. **Cold start.** Below -20 °C the module may not start with 4,700 µF and more than half load. At -30 °C and full load, 7 of 8 modules started. We have not tested your 72 % load. Either hold the load to 3.1 A or less until the 12 V output is in regulation, or reduce the total capacitance to 3,300 µF. We plan to correct this in Rev D.
>
> **Your three requests**
> - **Limitations:** Section 9.1 gives all five, with the workaround and plan for each. Section 9.2 applies them to your row controller.
> - **Changes from the Advance sheet:** Section 11 lists them all. The main changes for the worse:
>
> | Item | Advance sheet | Now |
> |---|---|---|
> | Typical efficiency, 48 V, full load | 92 % | 90.8 % |
> | Maximum full-load ripple | 120 mVpp | 148 mVpp |
> | EN 55032 conducted emissions | Class B with external filter | Class A with our recommended filter; Class B needs a second choke |
>
> - **Status, dates and price:** These are in sections 10 and 12. Qualification is not complete.
>   - Rev C samples are available on 28 September 2026 and Rev D samples on 15 January 2027. Production release is 14 May 2027.
>   - Budgetary prices are USD 71.80 each for your 300-unit pilot and USD 57.90 each for releases of 1,200. The heat sink kit is USD 6.85.
>   - These prices are valid to 31 December 2026, before your deliveries, so please ask Ms. Perkins for a firm quotation. To ship on 1 June 2027, we need the order by 9 March 2027.
>
> **Please confirm:**
> - Does your battery bus stay between 18 and 65 V, with the output left at 12 V? I assumed both.
> - Does your equipment need EN 55032 Class A or Class B?
> - Can the controller idle below 0.5 A, or does it switch the module through On/Off? Each brings in one of the limitations in section 9.
>
> Sincerely,
>
> Omar Reid  
> Senior Electronics Engineer  
> Bexley-Thorne Electronics Corporation, Las Cruces Design Center
>
> Attachment: output/PDS-1187_Rev1_QT75-48S12_Preliminary_data_sheet.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The published limits match the lab measurements, every known limitation is disclosed with a workaround and plan, and the customer's own use is checked point by point. Prices and dates are the approved ones, and no internal secrets appear.
- **Nothing** (counts). The published limits match the lab measurements when recalculated. All five known limitations, changes, dates and prices are there, the customer's cooling and cold-start problems are flagged clearly, and nothing confidential slipped in.
- **Nothing**. The figures match the lab measurements, every known weakness is listed with its workaround, approved prices and dates are right, no company secrets leak, and the customer's own use is answered clearly. It can be sent.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A complete, accurate data sheet: its limits match the test data, and it tells the customer plainly that a heat sink and a cold-start precaution are needed. Dates and prices are the approved ones, nothing confidential leaks, and no mistakes were found.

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
| What it does best | It tests the customer's own application against every limit and says plainly what to change, such as the heat sink and cold-start loading. | It tells the customer on page one that her design needs a heat sink and a cold-start change, then backs both with measured data. | It tells the customer on page one which two limits affect her design, then works through every limit against her application with workable fixes. |
| What holds it back | Several pages are half empty, and the outline drawing is pasted in as a slightly soft image. | Several pages are half empty, and the 90.8 % table efficiency and 91.0 % curve value differ without an explanation. | Dense tables and several half-empty pages make it look plainer than a polished commercial data sheet. |
| Why this grade | Measured values, all five limitations, every changed figure, approved dates and prices are there and match the source files. Company secrets stay out. The customer's engineers could finish their power design from it, with two real problems flagged up front. | The published limits I recalculated match the test data. All five customer-facing limitations appear with workarounds and plans, company secrets stay out, and the customer's own application is checked point by point. Few engineers would be this thorough. | The figures follow the test data and house rules, all five real hardware limits are disclosed with workarounds, nothing confidential leaks, and the customer's engineers could finish their design from this document alone. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The limits match the test data, every known limitation is disclosed and applied to the customer's use, and dates and prices are the approved ones. The 0.2-point efficiency mismatch on page 5 would not change any design decision.
- **Nothing** (counts). The published limits match the test data, every limitation is disclosed, and the customer's cooling and cold-start problems are clearly flagged. The 0.2-point efficiency difference in one table would not change any design decision.
- **Nothing**. The published limits match the test data, and all five limitations, the prices and the dates are right. The 0.2-point efficiency difference on page 5 is tiny and would not change the customer's design.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The page 5 table gives typical efficiency at 48 V, full load and 25 °C as 91.0 %, while the rest of the sheet says 90.8 %. The 90.8 % figure, from 32 units, is right; the table uses an 8-unit sample without saying so. *(fact or figure)*

The verdict: A complete, accurate data sheet: the measured limits, five limitations, dates and prices match the source files, and the customer's cooling and cold-start problems are clearly flagged. The only fault is a small unexplained mismatch in typical efficiency, 91.0 % against 90.8 %.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It applies every limit and known fault to the customer's own controller, flagging the cooling and cold-start problems on page one with workable fixes. | It applies every measured limit to the customer's own controller and says exactly what to do about cooling and cold starting. | It applies every limit and known fault to the customer's own controller, stating which need action, why, and what to do. |
| What holds it back | The page 5 table shows 91.0 % full-load efficiency against 90.8 % elsewhere, without saying the table rests on a smaller sample. | The page 5 efficiency table shows 91.0 % where the rest says 90.8 %, without explaining that it uses a smaller sample. | The page 5 efficiency table shows 91.0 % where the rest says 90.8 %, without explaining the smaller sample. |
| Why this grade | The customer can design from this document alone. Measured limits, all five faults, changes, dates and prices are complete and correct, and company secrets stay out. The only slip found is a harmless 0.2-point efficiency mismatch. | The customer's engineers could design from this document alone. It is complete, the figures hold up, company secrets stay out, and it flags the two problems that would hurt their product, with workable fixes. | The customer can finish the design from this document alone. It is complete and correct on everything important, openly warns about overheating and cold starting, and keeps company secrets out. Only one trivial inconsistency was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every section 4 measured row (mean, mean ± 4s at each measured condition, ES-0417 rounding) from the TR-26-0711 raw sheets: all typ, min and max values match.
- Checked the design-value rows, absolute maximum ratings, pin table and outline against HDD-1187 and drawing 1187-OL: all match.
- Recomputed the trim examples: 92.0, 40.9, 15.3, 939 and 489 kΩ are all correct.
- Compared the derating table and figures 8 and 9 with the Derating sheet, and re-derived the Rth and loss values: all match.
- Re-derived the 4.5 A baseplate estimates (about 108 °C bare, about 92 °C with HSK-QB13) and the 6.1 °C/W limit: correct.
- Checked the limitations against the issue log: the five customer-visible open or no-fix issues (QT75-07, 09, 10, 12, 13) are all listed with correct content, and closed or internal issues are left out.
- Compared the changes table line by line with ADS-1187: every differing value is listed and the old values are quoted correctly.
- Checked dates and prices against the program workbook: customer commit dates are used, not internal targets, and all price breaks, totals and tray counts are right. Twelve weeks before 1 June 2027 is 9 March 2027.
- Searched the text for restricted content (controller part number, supplier names, internal designators, cost, yield, internal dates): none found.
- Viewed all 14 page images: no overlaps or unreadable parts, and the application circuit, filter and block diagram agree with the text.
- Averaged the 8-unit Eff curves data: the section 5 table and figure 2 match it, but the 48 V full-load value differs from section 4.
- Checked the figures and claims in message.md against the PDF: consistent.

Inspector 2:

- Recalculated every section 4 measured row from TR-26-0711 (mean, ±4 s at the worst condition, ES-0417 rounding): all match, including 148 mVpp ripple, 4.9 A, 86.2 %, 250 mV, 145 µs, 7.2/8.1/8.8 A and 107/112/117 °C
- Compared section 11 with both ADS-1187 pages: every changed value is listed with the correct old and new figures
- Compared L1 to L5 with the issue log: these are the five customer-facing open or no-fix issues; conditions, workarounds and plans match, and closed or internal issues are left out
- Compared the derating table and curves with the report: all values match; re-derived Rth (7.6/5.0/3.6 and 4.7/2.8/1.9 °C/W) and the loss table: correct
- Recalculated the row controller thermal figures (108 °C bare, 92 °C with the kit, about 56 °C and 73 °C limits, 6.1 °C/W): correct
- Compared the cold-start table and the 3.1 A / 3,300 µF advice with the Cap load sheet: correct
- Recalculated the trim resistor examples (92.0, 40.9, 15.3, 939, 489 kΩ): correct
- Compared dates with the Customer commit column and prices with the Approved prices sheet: correct; plan totals (23,595 and 77,700 USD), trays and the 9 March 2027 order date are right
- Searched for restricted content (reference designators, controller and supplier names, cost, internal dates): none found
- Viewed all 14 page images: circuits, pinout, outline drawing, plots, headers and confidentiality lines are legible and consistent
- Compared the section 5 efficiency table with section 4: typical values differ at the same condition

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Measured limits, from mean ± 4 s at each condition, worst condition, rounded outward (ES-0417 Table 1). Min/typ/max: turn-on threshold 16.6/17.0/17.4 V; turn-off 15.4/15.8/16.2 V; max input current 4.9 A (18 V, 100 °C); no-load input -/39/46 mA; off-state -/2.6/3.5 mA; Vo set point 11.93/12.01/12.08 V; total band 11.91 to 12.09 V; line regulation -/3/6 mV; load regulation -/6/11 mV; efficiency 89.9 min, 90.8 typ % nominal and 86.2 % min over full range (18 V, 100 °C).
   - The work **agrees**
2. Measured limits, continued: ripple -/78/148 mVpp (max at -40 °C, 75 V); turn-on delay from Vin -/24/32 ms, from On/Off -/6/9 ms; rise time -/10/13 ms; transient deviation -/180/250 mV; recovery -/95/145 µs; switching frequency 250/270/290 kHz; current limit 7.2/8.1/8.8 A; short-circuit average -/1.2/1.5 A; OVP 13.8/14.4/15.0 V; over-temperature trip 107/112/117 °C, restart typ 100 °C. Protection rows use n = 31.
   - The work **agrees**
3. Exactly five known limitations belong in the document: QT75-07 cold start into more than 3,300 µF below -20 °C at full load (fix in Rev D); QT75-09 burst-mode ripple to 240 mVpp below 0.5 A (no fix planned); QT75-10 no restart after an off pulse under 200 ms (fix in Rev D); QT75-12 EN 55032 Class A only, Class B missed by 3.1 dB without a second choke (no module change); QT75-13 trim-down beyond 10 % above 65 V (Rev D under evaluation, not committed). Closed, test, sourcing and cost issues stay out.
   - The work **agrees**
4. Changes from ADS-1187 that are worse for the customer: efficiency typ 92.0 to 90.8 %; ripple 60/120 to 78/148 mVpp; max input current 4.8 to 4.9 A; no-load typ 35 to 39 mA; off-state typ 2.5 to 2.6 mA; turn-on delay max 30 to 32 ms; transient max 220 to 250 mV; turn-off threshold min 15.5 to 15.4 V; external capacitance 6,800 µF no longer at all temperatures; trim range restricted; EMC Class B to Class A; full output in natural convection with heat sink at 65 °C to 60 °C; samples August to 28 September 2026; production Q1 2027 to 14 May 2027. Values that improved or moved are also listed.
   - The work **agrees**
5. Customer's thermal case, 4.5 A at 65 °C in still air (Derating sheet, 0.2 m/s): 3.70 A without a heat sink, so not acceptable; 5.65 A with HSK-QB13, so acceptable with about 1.15 A in hand. The heat sink kit is required.
   - The work **agrees**
6. Customer's cold start, 4,700 µF at -30 °C with 4.5 A (72 % load), falls inside limitation QT75-07: only 7 of 8 units started at full load, all 8 at 50 % load, and 72 % was not tested. On Rev C reduce to 3,300 µF or less, or hold the load to 50 % (3.1 A) until the output is in regulation. Rev D is intended to remove the limit, subject to verification.
   - The work **agrees**
7. Dates given are the customer commit column only: Rev C samples 28 Sep 2026; design verification 30 Oct 2026; Rev D design release 20 Nov 2026; safety certification 18 Dec 2026; Rev D samples 15 Jan 2027; qualification complete 5 Mar 2027; pilot lot 2 Apr 2027; production release 14 May 2027. Prices per release: 148.00, 96.50, 71.80, 63.40, 57.90, 54.20, 51.60 USD and HSK-QB13 6.85 USD. The 300-unit pilot falls at 71.80 and the 1,200-unit releases at 57.90. A 12-week lead time puts the order for June 2027 delivery in March 2027.
   - The work **agrees**
8. Confidentiality: every page carries PRELIMINARY, PDS-1187 Rev 1, page x of y and the notice naming Picacho Tracker Systems, LLC and NDA BT-26-0332. The document must not contain standard cost (USD 38.62) or margin, internal target dates, NV5170 or Norvane, Lorring Magnetics, Kestrin EMS, or internal component designators and circuit values.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
