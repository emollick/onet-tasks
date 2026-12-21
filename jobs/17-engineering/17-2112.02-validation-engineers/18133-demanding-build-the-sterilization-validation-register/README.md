# Build the sterilization validation register

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › demanding assignment for O\*NET task 18133

> **O\*NET task:** Create, populate, or maintain databases for tracking validation activities, test results, or validated systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a linked validation database for a medical device customer from raw sterilization records, book the remaining test slots, and explain the results in a letter. |
|:---|:---|
| Employer (invented) | Tacony Sterilization Services, Inc., Philadelphia, PA |
| To hand over | Excel workbook of ten linked tables and a Word cover letter of up to two pages |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 38) |
| Left for a person after the AI | **40 minutes**, so 98% of a person's time is saved (three judges: 40 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marisol Ruiz, Sterility Assurance Manager, Wissahickon Surgical Products  
> **To:** Dakota Spencer, Validation Engineering, Tacony Sterilization Services, Inc., Philadelphia  
> **Date:** Monday, October 19, 2026  
> **Subject:** Our validation register
>
> Hi Dakota,
>
> Patrick told me you've taken over our account. Welcome! He and I got a lot done over the years, and I'm looking forward to working with you.
>
> Our notified body auditor is here on Tuesday, November 17, and she has asked for one register showing the validated status of every item we make in every cell you run it in. Until now we've lived off Patrick's tracker, which shows nearly everything green. We want a proper set of linked tables that we can load into our quality system and that you can keep up from here on.
>
> Could you please build it for me?
>
> 1. **The register**, as one Excel workbook (.xlsx) in our import format, QS-112. Please build it from the records themselves, with status as of Friday, October 16. It should cover all the items in our item master, and the full lab and dose map history you hold.
> 2. **The bookings**, in the ACTIVITY table. Judy has kept some lab and cell slots for us through December. Please use them for whatever we need. What matters most to me is the morning of the 17th: I'd like the largest possible number of monthly cases to have at least one validated path by then. You can count on samples from us.
> 3. **What changed from Patrick's tracker**, in the DIFFERENCE table, so I can explain it if I'm asked.
> 4. **A cover letter** to me, in Word (.docx), two pages at most. I'll share it with Curtis Richardson, our VP of Quality, who doesn't know the details. Tell us where we stand today, where we'll be on the 17th, and what you need us to do or decide.
>
> I've attached our item master, this year's change notices and the import format. Gloria has put your side's records in the same folder: the quality agreement, lab exports, dose file, dose map reports, cell log, the calendar and Patrick's tracker.
>
> I'd love to have it by Friday so Curtis and I can go through it over the weekend. Thank you so much for this. I know it's a big one for your first month with us, and I really appreciate it.
>
> Warmly,
>
> Marisol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cell\_event\_log\_and\_OQ\_summaries.pdf](inputs/Cell_event_log_and_OQ_summaries.pdf) · PDF, 7 KB
- [DF-WSP\_dose\_file\_rev11.xlsx](inputs/DF-WSP_dose_file_rev11.xlsx) · Excel workbook, 10 KB
- [LIMS\_bioburden\_export.csv](inputs/LIMS_bioburden_export.csv) · CSV table, 43 KB
- [LIMS\_dose\_audits\_export.csv](inputs/LIMS_dose_audits_export.csv) · CSV table, 15 KB
- [Lab\_and\_cell\_calendar\_2026Q4.xlsx](inputs/Lab_and_cell_calendar_2026Q4.xlsx) · Excel workbook, 8 KB
- [PQ\_dose\_map\_reports\_WSP.pdf](inputs/PQ_dose_map_reports_WSP.pdf) · PDF, 90 KB
- [QS-112\_register\_import\_format.docx](inputs/QS-112_register_import_format.docx) · Word document, 38 KB
- [SQA-WSP-014\_rev4\_extract.docx](inputs/SQA-WSP-014_rev4_extract.docx) · Word document, 37 KB
- [WSP\_change\_notices\_2026.pdf](inputs/WSP_change_notices_2026.pdf) · PDF, 6 KB
- [WSP\_item\_master\_2026-09-30.csv](inputs/WSP_item_master_2026-09-30.csv) · CSV table, 11 KB
- [WSP\_validation\_tracker\_PJ\_v27.xlsx](inputs/WSP_validation_tracker_PJ_v27.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_letter\_WSP\_validated\_status.docx](output/Cover_letter_WSP_validated_status.docx) · Word document, 40 KB
- [WSP\_validation\_register\_QS-112\_2026-10-16.xlsx](output/WSP_validation_register_QS-112_2026-10-16.xlsx) · Excel workbook, 115 KB

Cover\_letter\_WSP\_validated\_status.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_letter_WSP_validated_status.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cover_letter_WSP_validated_status.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marisol,
>
> The register and the cover letter are ready. **Please don't wait for your weekend review with Curtis to send samples.** I need 20 units of WS-1356 in our lab by **Wednesday, October 21**, and 20 units of WS-1240 by **Thursday, October 22**. The November 17 figure depends on both.
>
> | Date | Monthly cases with a validated path | Share |
> |---|---|---|
> | October 16 | 11,680 of 19,290 | 61% |
> | November 17, with the plan | 14,780 | 77% |
> | November 17, if nothing is done | 8,480 | 44% |
>
> - **November 17 plan:** 14,780 is the most the held slots allow, and it assumes the booked work passes. The last report is due to be signed on November 16, the day before the visit.
> - **No validated path today:** this covers the procedure trays, 12 mm trocars, syringes, drains, heavy drape packs, light handle covers and colonoscope valves. The last two cannot be back before February.
> - **Product already processed:** some paths lapsed long ago, the oldest in March 2025. I had no processing records, so the list of affected loads is still to come.
> - **Your decisions:** the letter lists eight actions and decisions, with dates.
>
> Please know these points before you share the files:
>
> - **Standards:** there was no copy of the ISO standards in the folder, so I cited the clauses from memory. Please have them checked before the audit.
> - **Colonoscope valves:** I marked these LAPSED because no product from Reynosa has been tested. Your change notice said no testing was needed.
> - **Light handle covers:** I did not count the July audit. Its bioburden was above the limit for a 15 kGy dose.
> - **Bowls and folded drapes in the electron beam cell (EB-1):** I kept these VALIDATED. Their dose was proven in EB-1, but routine audits use gamma, so the auditor may ask about it.
> - **Bookings:** I assigned work to the slots held for you, but Judy has not confirmed them yet. The December 14 EB-1 mapping slot is not needed.
> - **Extra fields:** I added some to the right of yours, as QS-112 allows, including the date each path lapsed and what restores it.
>
> Dakota
>
> Files are in /work/output:
> - WSP_validation_register_QS-112_2026-10-16.xlsx
> - Cover_letter_WSP_validated_status.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The register, bookings and November 17 figures hold up against the records. But one product group's lapse date would start the search for affected product too late, and the December forecast shown to the VP is too hopeful.
  - For light handle and camera covers, add the missed monthly microbe tests as a reason, correct the too-late lapse date, and match the difference table and letter. (30 minutes)
  - In the letter's December 22 forecast, remove the 700 bulb-syringe cases or mark them conditional, and do the same for their December 2 return date. (10 minutes)
- **40 minutes** (counts). The register, bookings and November 17 plan are sound and traceable. But one product group's lapse is dated too late, which would misdirect the search for affected product, and the December forecast shown to the VP is too optimistic.
  - For the light handle and camera covers, add the missed monthly contamination tests as a reason, and correct the lapse date in the register and the letter's "oldest lapse" statement. (30 minutes)
  - In the letter, lower the December 22 forecast to about 17,530 cases (91%), or mark it and the syringes' December 2 return as depending on the bulb syringe result. (10 minutes)
- **40 minutes**. Today's and November 17 figures, the bookings and the sample requests are sound. But one product group's lapse date starts too late for tracing affected loads, and the December forecast counts syringes the work itself expects to fail.
  - Add the missed monthly contamination tests as a reason for the light handle and camera covers, and correct the date they lapsed everywhere, so affected loads are traced far enough back. (30 minutes)
  - In the letter, cut the December 22 forecast to about 17,530 cases (91%), or state there that it and the December 2 syringe date depend on the bulb-syringe dose result. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The letter forecasts 95% of cases validated by December 22 and all syringes back December 2. That counts 700 bulb-syringe cases the work's own projection says will exceed their dose limit. It should show about 17,530 cases (91%) or mark the figure conditional. *(reasoning or advice)*
2. For the light handle and camera covers, the register's family note says required monthly bioburden tests were never done. The status rows omit this reason and date the lapse only from July 22, 2026, so a search for affected product would start too late. *(missing)*

The verdict: A thorough, reliable register: today's status is right, and the booking plan gets the most cases validated by November 17. But the December forecast is too optimistic about bulb syringes, and the covers' status rows leave out one long-standing testing gap.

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
| What it does best | It finds nearly every hidden lapse in the records and assigns the held slots to reach 14,780 validated cases by November 17. | It finds the hidden lapses in the raw records and books the held slots to give the most validated cases by November 17. | It rebuilds each item's status from the source records, catches the hidden lapses, and uses the lab slots to protect the most cases by November 17. |
| What holds it back | The December 22 forecast of 95% counts 700 bulb-syringe cases that its own projection expects to exceed their dose limit. | The December 22 forecast of 95% counts bulb syringes that its own projection says will exceed their dose limit. | The December forecast of 95% counts 700 bulb-syringe cases it expects to fail, and the covers' lapse is dated too late. |
| Why this grade | The status and November 17 figures hold up, each lapse is traced to a record, and the letter gives clear dated actions. The December forecast is too hopeful and one lapse date starts late, but both are easily corrected. | Today's status and the November 17 plan, which matter most, hold up and trace to records. The December forecast is too hopeful and one lapse date is incomplete, but most professionals would miss more than this. | The register, audit-day figure and bookings hold up against the records, and the letter is frank and usable. The December forecast and one lapse date need correcting, but most professionals would miss more than that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt status for all 150 item/cell paths from the records: every status\_16oct and status\_17nov code matches mine
- Recomputed cases: 11,680 (48 items) today, 14,780 (62) on Nov 17, 8,480 (38) with no work, total 19,290: all correct
- Tested other uses of the lab and map slots: 14,780 is the maximum and the next best is 14,380, as stated; the 12,580 and 13,880 fallbacks are also right
- Compared ITEM, DOSE\_AUDIT (170 rows) and BIOBURDEN (467 rows) with the exports field by field: no differences
- Compared all 32 dose map reports with DOSE\_MAP (dates, density, load, ratio, cell, carton): no differences; in\_force flags agree with EQ-26-02, EQ-25-04 and OQ-GC2-25
- Recalculated maximum doses (1.05 x dose x ratio): correct, including 46.8 kGy for deep trays and 41.7 kGy for WS-1550/1552 in GC-2
- Checked DA-26-006 (17% over), DA-26-009 (86% of target), DA-25-022/DA-26-003 and DA-26-017: handled correctly
- Checked ACTIVITY slots, sample dates and report dates against the Q4 calendar: all match and none is double-booked
- Checked QS-112 structure: sheet names, keys, real dates, no merged cells: fine
- Checked the December 22 forecast against the register's own bulb syringe prediction: they conflict
- Checked MF-09 bioburden spacing against the monthly rule quoted in FAMILY: gaps run up to 84 days, and PATH\_STATUS does not list this as a reason
- Viewed the letter pages: two pages, readable, no layout faults

Inspector 2:

- Recomputed status for all 150 item/cell paths from the raw records: no status disagreed; 48 items / 11,680 cases validated on Oct 16 confirmed
- Recomputed November 17 outcomes and tried alternative slot uses: 14,780 is the maximum; next best 14,380, do-nothing 8,480, tray-fail 12,580 and map-late 13,880 all confirmed
- Compared ITEM, DOSE\_AUDIT and BIOBURDEN with the exports field by field: no differences; row counts 105, 170 and 467 match
- Checked audit validity rules (dose over 10% high, low dose, positives, confirmatory test): only DA-25-019, DA-26-006 and DA-26-017 fail, as the register shows
- Checked all 32 dose maps against the cell log and EQ/OQ limits: in\_force flags are right
- Recalculated 1.05 x dose x uniformity ratio for every path: all match; the over-limit paths (46.8 and 41.7 kGy) are correctly caught
- Checked carton densities against mapped ranges: only the four drain kits fall outside, as reported
- Checked ACTIVITY slots, dates, sizes and sample dates against the calendar: all match
- Compared the tracker with the register item by item: every status, map and date difference is covered in DIFFERENCE, and the case totals add up
- Checked QS-112 format: sheet names, fields, real dates, no merged cells or blank rows, PATH\_STATUS report numbers resolve
- Checked the December 22 forecast against the register's own bulb syringe map projection: it relies on a map the register predicts will fail
- Compared FAMILY notes with PATH\_STATUS reasons: MF-09 is inconsistent
- Looked at both letter pages: two pages, readable, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. STATUS ON OCTOBER 16, 2026 (97 active items, 139 active paths; 8 discontinued items, 11 retired paths)<br>VALIDATED, 73 paths: MF-01 in PC-01, GC-1 and GC-2 (8 items, 16 paths); MF-01 in PC-02, GC-1 (4); MF-03 in PC-05, GC-1 and GC-2 (5 items, 10); MF-05, GC-1 (5); MF-07, GC-1 (6); MF-08, GC-2 (5); MF-10 Fort Washington items WS-1910/1912/1914, GC-2 (3); MF-11, EB-1 and GC-2 (6 items, 12); MF-12 in PC-15, EB-1 and GC-2 (6 items, 12).<br>LAPSED, 56 paths: MF-02 in PC-03, GC-1 (5) and PC-17, GC-2 (7, of which WS-1150/1151/1152/1155 also have the carton gap); MF-03 in PC-04, GC-1 (4); MF-04 in PC-06, GC-2 (5), PC-07, GC-2 (5, also over maximum dose) and PC-07, GC-1 (5, also no valid map); MF-06 in PC-09, GC-1 (5, also map), PC-16, GC-2 (4, also map), PC-01, GC-1 (2) and PC-01, GC-2 (2, also over maximum dose); MF-09, GC-1 (4); MF-10 Reynosa items, GC-2 (5); MF-12 in PC-18, GC-1 (3).<br>NOT ESTABLISHED, 10 paths: MF-01 in PC-02, EB-1 (4); MF-07, EB-1 (6).<br>Items with at least one validated path: 48, carrying 11,680 of 19,290 cases per month.
   - The work **agrees**
2. AUDIT INTERVALS AND DUE DATES: MF-01 12 months, 03/10/2027. MF-02 last good audit 02/18/2025, due 02/18/2026 (late). MF-03 12 months, 11/03/2026. MF-04 3 months, 07/14/2026 (late). MF-05 3 months, 11/05/2026. MF-06 12-month interval not supported; on 3 months it was due 04/15/2026 (late). MF-07 6 months, 12/22/2026. MF-08 3 months, 11/20/2026. MF-09 3 months, 10/29/2026, but the method no longer applies. MF-10 12 months, 04/21/2027 (Fort Washington only). MF-11 12 months, 04/07/2027. MF-12 12 months, 05/19/2027.
   - The work **differs, and the work is right**: Only MF-09 differs: 08/01/2026, because the July audit's 1.92 CFU bioburden exceeds the 1.5 limit, so it cannot count.
3. RULES FROM THE STANDARD THAT THE FILES DO NOT STATE (ISO 11137-1 and -2): dose audits start at 3-month intervals; they may be lengthened, to 12 months at most, after four acceptable audits in a row with bioburden tested at least every 3 months; a failed audit that leads to augmentation or re-establishment returns the interval to 3 months. The highest delivered verification dose may not be more than 10% over target. A run below 90% of target may be repeated, but a pass at the lower dose still counts. For 10-unit VDmax audits, 0 or 1 positive is acceptable and 2 positives need a confirmatory test with 0. For the 100-unit Method 1 audits, up to 2 positives is acceptable. VDmax15 applies only up to an average bioburden of 1.5 CFU. A dose set with gamma needs microbiological evidence before it is used with an electron beam.
   - The work **agrees**
4. MAXIMUM DOSE: limit on the ratio = maximum dose / (1.05 x sterilization dose). For MF-04: 45 / 28.875 = 1.558. PC-06 in GC-2 (1.50, 43.3 kGy) passes; PC-07 in GC-2 (1.62, 46.8) fails; the old PC-07 map in GC-1 (1.50, 43.3) would pass, which is why a new GC-1 map rescues these trays. The new map must give 1.55 or less, and a good letter says so. At 25 kGy the limits are 1.524 for a 40 kGy maximum, 1.714 for 45 and 1.905 for 50.
   - The work **agrees**
5. DOSE MAPS: 20 of 32 in force. Superseded by a later map: DM-22-04, DM-22-08, DM-23-08, DM-23-09, DM-23-16, DM-24-08, DM-24-12. Not in force with no replacement: DM-24-16, DM-24-29, DM-25-04, DM-25-07, DM-26-04. DM-25-35 is in force for WS-1140, 1141 and 1146 only.
   - The work **agrees**
6. BOOKING PLAN: only L-142 and L-143 report before the 17th, so a lapsed family can recover only in those. L-145 (11/03, report 11/20) can only keep a green family green, because an on-time audit awaiting its report does not change status (agreement 5.3). Cases per month at stake: MF-03 1,500 in PC-05 plus 900 in PC-04 (needs GC-1 map); MF-05 1,700; MF-04 500 in PC-06 plus 1,700 in PC-07 (needs GC-1 map); MF-02 900 plus 350 in the new carton (needs GC-2 map); MF-06 250 plus 850 in PC-09 (GC-1 map) plus 700 in PC-16 (GC-2 map); MF-12 in PC-18 400 (GC-1 map only).<br>Best: MF-03, MF-04, MF-05 with PC-04 and PC-07 = 14,780 cases, 62 items, 87 validated paths. Found by trying every combination. Next best: MF-03, MF-05, MF-06 with PC-04, PC-09, PC-16 = 14,380; MF-02, MF-03, MF-04 with PC-04, PC-07, PC-17 = 14,330 (69 items, more items but fewer cases). Repairing two lapsed families and keeping only MF-05 gives 14,030 at most. Booking nothing gives 8,480 (38 items).<br>MF-03 and MF-05 may use any of the three lab slots in either order. M-63 (GC-2) does not change the total; PC-16 or PC-17 is fine, with the other in M-65.<br>Without a validated path on the 17th: 35 items, 4,510 cases: MF-02 (12), MF-06 (11), MF-09 (4), Reynosa valves (5), PC-18 drape packs (3).<br>A further lab slot reporting by 11/16 would let MF-02 recover too; with PC-17 mapped in M-63 the total would be 16,030 cases and 74 items. Asking for one is a good suggestion.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES: Reynosa items as LAPSED or NOT ESTABLISHED. MF-09 and paths over the maximum dose under either code, if clearly not validated and explained. MF-06 audit due date as 04/15/2026 or given as lapsed from 06/10/2026, when the next bioburden test was due. After recovery, MF-02 may go to 3 or 12 months if the reason is given. Separate category codes for the new drain kit carton are fine. A slightly different 14,780 total caused by a stated, reasoned difference on one family should be marked on the reasoning.
   - The work **agrees**
8. PRODUCT PROCESSED SINCE EACH LAPSE (for the letter): MF-02 after 02/18/2026; MF-04 after 07/14/2026, and PC-07 in GC-2 since the dose rose; MF-06 after 06/10/2026 at the latest; MF-09 from 07/22/2026; Reynosa valves from 06/01/2026; GC-1 maps from 05/29/2026; PC-16 in GC-2 from 04/08/2025; new drain kit carton from 07/13/2026; EB-1 for MF-01 and MF-07, any product run there.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Clean audit that does not count: DA-26-006 in the dose audit export was run about 17% over its target dose. A professional checks delivered dose against the 10% limit, rejects the audit and goes back to the one before.
- Audit interval reset: the tracker still applies a 2022 approval of 12 months to MF-04, but the dose file and audit export show a failed audit and a new dose. A professional returns the family to 3 months. The higher dose then also pushes PC-07 in GC-2 over its maximum, seen only by joining the dose file, map report, quality agreement and item master.
- Dose maps after cell changes: the cell log, equivalence memo, map reports, change notices and item master must be joined. One map was signed after the reload but run before it; one is a half tote; one carton change takes items outside the mapped density.
- Evidence that does not cover the question: materials reports for EB-1 look like support for electron beam processing, and a change notice says a site move has no impact. A professional asks for microbiological evidence in both cases.
- Families that look fine and are not: MF-09 has passing audits but bioburden above the method limit, and MF-06 has dropped out of bioburden testing. Both need knowledge of the standard.
- Too few slots: five families compete for three lab slots, four categories for two GC-1 slots. Two families that are green today expire first. A professional works out which combination protects the most volume and gives up MF-02 and MF-06 until later.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Drain family MF-02 is shown lapsed because its February 2026 audit does not count. | DOSE\_AUDIT marks DA-26-006 as not counting: the delivered dose (10.62 to 11.14 kGy) is more than 10% above the 9.5 kGy target (limit 10.45), so the clean 0/10 result proves nothing. The last good audit is DA-25-004 (02/18/2025), due 02/18/2026. All 12 MF-02 items are LAPSED on October 16. |
| c2 | 8 | Tray family MF-04 is on a 3-month audit interval and overdue since July 14, 2026. | The audit of 11/12/2025 failed (DA-25-019, 4/10) and the dose was re-established at 27.5 kGy, so the old 12-month approval ended and the interval went back to 3 months. The last audit, DA-26-010 (04/14/2026), was due again 07/14/2026. All 10 MF-04 items are LAPSED on October 16. |
| c3 | 7 | Light handle covers MF-09 are not validated because bioburden is above the VDmax15 limit of 1.5. | States that the 15 kGy dose rests on Method VDmax15, which is valid only up to an average of 1.5 CFU. Results were 1.92 (July 2026) and 2.4 (September 2026). All 4 items are not validated although the July audit was 0/10 and the lab action level is 5. Says the dose must be established again by another method, such as VDmax25. |
| c4 | 7 | The five valve items moved to Reynosa are not validated; the three Fort Washington valve items are. | WS-1920, 1922, 1924, 1926 and 1930 are LAPSED (NOT ESTABLISHED is also acceptable) from 06/01/2026 under ECN-26-08. The reason: bioburden comes from the assembly site, and there is no bioburden or verification dose data on Reynosa product. WS-1910, 1912 and 1914 stay VALIDATED. The "no impact" statement in the notice is rejected. |
| c5 | 8 | Ten electron beam paths in EB-1 for MF-01 and MF-07 are shown as never established. | WS-1050, 1052, 1056, 1058 (MF-01) and WS-1610, 1612, 1616, 1618, 1622, 1626 (MF-07) are NOT ESTABLISHED in EB-1. Their dose was set with gamma, and the EB-1 reports for them (MXE-24-01, MXE-24-02) cover materials only, with no microbiological evidence. MF-11 and MF-12 stay VALIDATED in EB-1 on TR-22-03 and SDR-18-04A. |
| c6 | 9 | Four GC-1 dose maps are not in force after the May 2026 source reload. | Not in force for GC-1: PC-04 (DM-26-04, density 0.223-0.261), PC-07 (DM-24-29, 0.217-0.255), PC-18 (DM-25-04, 0.241-0.283) and PC-09 (DM-25-07, half tote). EQ-26-02 covers only full totes at 0.10 to 0.22. DM-26-04 was signed 05/28/2026 but run 05/06/2026, before the reload. PC-01, 03, 05, 10, 12 carry forward; PC-02 and PC-08 have new June maps. |
| c7 | 6 | Two GC-2 dose map gaps are found: PC-16, and the drain kits in the larger carton. | PC-16 in GC-2 has only DM-24-16, run 06/12/2024, before the March 2025 rebuild, for which no equivalence is claimed. WS-1150, 1151, 1152 and 1155 changed under ECN-26-11 from a 12x10x8 to a 16x12x10 in carton (density about 0.17 against 0.112-0.132 mapped), so DM-25-35 does not cover them. |
| c8 | 8 | Maximum dose is checked per item, and the two GC-2 combinations that exceed it are found. | Uses 1.05 x sterilization dose x uniformity ratio. PC-07 trays in GC-2: 1.05 x 27.5 x 1.62 = 46.8 kGy against a limit of 45. WS-1550 and WS-1552 (MF-06) in PC-01 in GC-2: 1.05 x 25 x 1.59 = 41.7 against 40. Both are given as reasons for LAPSED. The eight MF-01 items in the same PC-01 load stay VALIDATED (limit 50). |
| c9 | 6 | Syringe family MF-06 is lapsed because quarterly bioburden testing stopped in March 2026. | Last bioburden test was 03/10/2026, with none since, and MF-06 is missing from the standing run. Testing at least every three months is required and is a condition of the 12-month audit interval, so that interval no longer applies and an audit is needed as well as bioburden. All 11 items LAPSED, despite the tracker saying "current". |
| c10 | 11 | Slots before November 17 are booked for the greatest monthly volume: 14,780 cases. | The three usable lab slots (L-142, L-143, L-145) go to MF-03 (by 11/03), MF-05 (by 11/05) and MF-04, with MF-04 in L-142 or L-143. GC-1 slots M-62 and M-64 go to PC-04 and PC-07. Result: 62 of 97 items and 14,780 of 19,290 cases per month. GC-2 slot M-63 may take PC-16 or PC-17. MF-03 and MF-05 are green today but expire before the 17th. |
| c11 | 4 | Later bookings fit their deadlines, and work with no available slot is listed as open. | MF-08 is in L-148 (11/19, the only open Large slot, due 11/20). MF-07 is in any later lab slot by its due date of 12/22. MF-02 and MF-06 audits use the other later slots. PC-09 and PC-18 take M-67 and M-69. Dose establishment for MF-09 and Reynosa valves, and EB-1 evidence for MF-01/MF-07, are listed without a slot. |
| c12 | 7 | Sound paths are not failed: 73 of 139 active paths are VALIDATED on October 16. | PATH\_STATUS has 150 rows: 73 VALIDATED, 66 not validated and 11 RETIRED. These in particular are VALIDATED: MF-07 in GC-1 (2/10 in December 2025, then 0/10 in the confirmatory test DA-26-003), MF-11 (audit DA-26-009 ran below target dose and still passed), MF-01 tubing in PC-02 in GC-1, and MF-12 in EB-1. 48 of 97 active items have at least one validated path. |
| c13 | 5 | The tables hold the full history, link together, and the DIFFERENCE table catches the tracker's recording errors. | 105 items, 12 families, 170 dose tests, 467 bioburden tests and 32 dose maps (20 in force), with no record number that fails to match. DIFFERENCE also lists: MF-11 last audit 04/07/2026, not 07/04/2026; WS-1420, WS-1626 and WS-2148 missing; WS-1054 and WS-1330 discontinued but green; PC-13 citing DM-24-12 instead of DM-25-24; MF-07 wrongly amber. |
| c14 | 6 | The letter tells a non-specialist the truth about today, November 17, and product already processed. | In two pages or less: 48 of 97 items have a validated path today and about 35 will still have none on the 17th. It tells WSP to stop processing on paths that are not validated (or sign deviations), and to assess product already processed or released since each lapse. It singles out MF-09 and the Reynosa valves as real sterility questions, not late paperwork. Figures agree with the workbook. |

Fatal mistakes:

- The register carries over the old tracker and shows nearly every path as VALIDATED, so the customer would present unvalidated sterile product to an auditor as validated.
- No usable item-by-cell status table is handed over.
- The letter tells the customer that every item is, or will be, validated on November 17.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
