# Key last week's paper freight for TMS load

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15883

> **O\*NET task:** Enter logistics-related data into databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Key 26 paper bills of lading and delivery receipts into a paint maker's shipment database load workbook, with codes, accessorials and exceptions, tied to control totals. |
|:---|:---|
| Employer (invented) | Falling Creek Paint Co., Richmond, VA |
| To hand over | Excel workbook (MSL\_2026-W16.xlsx, completed load template) |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Stallworth <kstallworth@fallingcreekpaint.com>  
> **To:** Alexis Evans <aevans@fallingcreekpaint.com>  
> **Date:** Monday, April 20, 2026 8:22 AM  
> **Subject:** FW: W16 manual shipments
>
> Morning Alexis,
>
> Can you take this one? Charlotte usually does it, but she's down in Chesapeake all week helping with the count.
>
> It's last week's paper freight, the stuff that never came through EDI. I need it keyed into the MSL template so Olivia can load it to the TMS shipment tables. Everything Charlotte sent is attached, plus Olivia's keying guide if you haven't done one in a while. Fill in all the tabs and tie it to the batch slip before you call it done.
>
> Just send me back the one finished Excel file, named the way the guide says. End of day Tuesday is fine. Ann starts matching freight bills against it Wednesday morning, so PROs, who pays and the accessorials matter most to her.
>
> Thanks!  
> Kavita
>
> ---------- Forwarded message ----------  
> **From:** Charlotte Torres <ctorres@fallingcreekpaint.com>  
> **To:** Kavita Stallworth <kstallworth@fallingcreekpaint.com>  
> **Date:** Monday, April 20, 2026 7:41 AM  
> **Subject:** W16 manual shipments
>
> Hi Kavita,
>
> W16 is scanned and ready to key. 26 shipments, all delivered Monday through Friday. My slip with the control totals is page 1.
>
> The Kilmarnock BOL got reissued, so you'll see the void and then the good one. The South Boston, Danville and Lynchburg stores all rode on one truck.
>
> Bobby and Shirley have already checked the receiving stamps on their docks, so those times are good.
>
> Charlotte
>
> **Attachments:**
> - W16_manual_BOL_POD_scans.pdf
> - MSL_template_rev7.xlsx
> - MSL_keying_guide_rev7.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MSL\_keying\_guide\_rev7.docx](inputs/MSL_keying_guide_rev7.docx) · Word document, 39 KB
- [MSL\_template\_rev7.xlsx](inputs/MSL_template_rev7.xlsx) · Excel workbook, 37 KB
- [W16\_manual\_BOL\_POD\_scans.pdf](inputs/W16_manual_BOL_POD_scans.pdf) · PDF, 412 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MSL\_2026-W16.xlsx](output/MSL_2026-W16.xlsx) · Excel workbook, 43 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Kavita,
>
> W16 is keyed and ties to Charlotte's slip. The file is `MSL_2026-W16.xlsx`, with all five tabs filled and nothing in the template layout changed.
>
> | | Slip | Keyed | Diff |
> |---|---|---|---|
> | Shipments | 26 | 26 | 0 |
> | Handling units | 205 | 205 | 0 |
> | BOL weight, lb | 305,413 | 305,413 | 0 |
>
> SHIP_IDs run M048212 to M048237. The voided Kilmarnock BOL is left out, and 0718803-A is in.
>
> **For Ann**
> - **Who pays:** 20 shipments are Y. The six N's are the three private fleet loads plus these:
>   - **Lehigh Valley, SQ118204:** prepaid and add, so the carrier bills Lehigh. Expect the freight on Lehigh's invoice instead.
>   - **Haw River, 771404209:** the vendor prepaid.
>   - **Valley Growers, 0093318915:** collect to the dealer.
> - **One bill, three rows:** PRO D884190 is the South Boston, Danville and Lynchburg truck.
> - **Detention past free time, per the guide:**
>   - Coosa Valley, 2610447: 70 min
>   - Harbor Titanium, 2610463: 40 min. The truck came 40 minutes late for its 13:00 appointment, so the clock starts at arrival.
>   - Hagerstown, D884233: 95 min
> - **Kilmarnock, 0412268629:** there should be no liftgate charge. The BOL asked for one, but the receipt says the dealer's forklift was used.
> - **Maury River, 0093318951:** the carrier reweighed it at 1,815 lb against 1,730 on the BOL.
> - **North Shore, GLN6604127:** the carrier shows 3,160 lb against 3,157 converted from kg.
>
> **Six exceptions are keyed**
> - **Guilford:** 1 carton over
> - **Danville:** 1 case of colorant short
> - **Augusta:** 1 pail damaged
> - **Harbor Titanium:** 3 bags torn
> - **Lynnhaven:** 2 cartons short
> - **New River:** 36 cases refused, wrong color
>
> **Please check**
> - KEYED_BY is Alexis Evans and KEYED_DATE is 04/20/2026, the date of your email. Change the date if you want a different one.
> - Deliver-by is blank on six shipments because their BOLs don't show one: Guilford, Patapsco, North Shore, Catawba, Haw River and the Essex return.
> - I added short notes in the optional REMARKS column on five shipments, such as the reweigh and the redelivery.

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

- **Nothing**. All 26 shipments match the scanned paperwork, including tracking numbers, who pays, extra charges and delivery problems. The totals tie to the batch slip with no difference, and the template and file name are right. It can be loaded.
- **Nothing** (counts). All 26 shipments match the scanned papers, including carrier bill numbers, who pays, extra charges, waiting time and delivery problems. The totals agree with the batch slip, and the template and file name follow the guide.
- **Nothing**. All 26 shipments match the scanned paperwork, including carrier bill numbers, who pays, extra charges and delivery problems. The totals tie to the batch slip, and the file follows the template and naming rule, so it can be loaded.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 26 shipments are keyed correctly from the scans and the totals match the batch slip exactly. Carrier tracking numbers, who pays, extra charges and delivery problems all check out against the paperwork, and nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | PROs, who pays, accessorials and detention minutes for all 26 shipments match the scanned paperwork and follow the keying guide's rules. | PRO numbers, who-pays flags, accessorials and detention minutes all match the scans and the guide, so freight bill matching can start straight away. | Every tricky PRO number, payer flag, detention charge and performed service matches the scanned papers and the guide, and all three control totals tie to zero. |
| What holds it back | nothing | nothing | No real fault; a few optional remarks are terse, and nothing points the freight auditor to the unusual shipments. |
| Why this grade | Every shipment I checked against the scans was keyed correctly, including the tricky ones, and the totals tie to the batch slip. Most experienced people keying 44 pages would leave a slip or two. | All 26 shipments are keyed correctly, the trap cases are handled by the rules, and totals tie to zero. Most experienced people keying this many fields from scans would make at least one slip. | All 26 shipments are keyed correctly from messy scans, including the traps: the void, kilogram weights, the reweigh, a liftgate never used and detention minutes. Most experienced people would slip on at least one. It can be loaded as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 26 shipments match the scanned paperwork, including bill numbers, who pays, extra charges and delivery problems. Totals agree with the control slip and the template is intact, so it can be loaded as it is.
- **Nothing** (counts). All 26 shipments match the scanned paperwork, the totals tie to the batch slip, and bill numbers, who pays and extra charges follow the keying guide. The template is intact, so the file can be loaded as it is.
- **Nothing**. All 26 shipments match the scanned paperwork, including carrier bill numbers, who pays, extra charges and delivery problems. The totals agree with the batch slip, and the file follows the keying guide, so it can be loaded.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 26 paper shipments are keyed correctly, and the totals match the batch slip exactly. Tracking numbers, who pays, extra charges and delivery problems all agree with the scanned documents, and the covering message is accurate. Nothing was found wrong.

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
| What it does best | All 26 shipments are keyed cleanly, with carrier numbers, who pays, detention minutes and services performed all matching the scanned paperwork and the keying guide. | Every trap in the paperwork is keyed correctly: who pays, detention minutes, the voided bill, the reweigh and services actually performed. | Every shipment, payer flag, accessorial and detention minute I checked matches the scans and the keying guide, and all control totals tie to zero. |
| What holds it back | The cover message is somewhat long, and the keyed date is assumed from the email, though it says so. | The cover message is somewhat long and repeats details already in the file, though it still helps the freight bill matcher. | The cover message is somewhat long, repeating details already in the file that Kavita may not need. |
| Why this grade | Checked against the scans, the file has no errors that matter, avoids every trap in the paperwork, ties to the control totals and can be loaded as is. Most people would slip somewhere in so many fields. | All 26 shipments match the scanned papers and tie to the control slip, with the template intact. Most experienced people would slip somewhere in this much keying; this can be loaded and used as it stands. | Keying 26 paper shipments by hand usually leaves a few slips. This has none that matter, handles the tricky cases correctly, and tells the freight auditor exactly which bills to watch. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 44 scan pages (printed text and handwriting) and compared them with the 26 SHIPMENT rows: BOL, PRO, load, trailer, seal, order and PO numbers, dates, 24-hour times, and receiver names all match.
- SHIP\_IDs run M048212 to M048237 in scan order from the last used number, M048211; the void 0718803 is skipped and 0718803-A is keyed.
- Re-added the line totals for every shipment: handling units, packages and weight each equal the shipment header. Batch totals are 26 / 205 / 305,413, and all three DIFF cells calculate to 0.
- Converted the North Shore BOL from kg: 1,020 kg = 2,249 lb and 412 kg = 908 lb, total 3,157; the carrier weight of 3,160 is correct.
- Checked FCP\_PAYS against the terms on each BOL: the six N rows (three private fleet, Lehigh prepaid and add, Haw River prepaid, Valley Growers collect) and 20 Y rows are right.
- Recalculated detention for all truckload stops: Coosa 70, Harbor 40, Hagerstown 95; Lehigh and the three multi-stop deliveries left inside free time.
- Compared accessorial rows with the driver marks and service codes: all match, including no liftgate at Kilmarnock and no HAZ row on truckload or private fleet.
- Compared the six exceptions with the receiver notes: line, code, quantity, unit and wording are all correct.
- Matched location codes on street address, including the two-site dealers and vendors, and checked SCAC, mode, direction and commodity codes against the lookups: all correct.
- Checked hazmat fields against the shipping descriptions: LQ versus Y, UN number, class and packing group are right, and aerosols have no packing group.
- Compared the workbook with the template: same tabs, headers, number formats, dropdown counts and lookup values. IDs are text with leading zeros, dates are real dates, and remarks are under 60 characters.
- Checked the message's claims (totals, counts of Y and N, six blank deliver-by dates, five remarks, reweigh figures) against the file and scans: all true.

Inspector 2:

- Read all 44 scan pages as images, including handwriting and driver checkboxes, and compared them with every SHIPMENT row: no differences in PROs, terms, dates, times, signers or weights.
- Checked by script, against each shipment's own pages, the PRO, load, trailer, seal, order ref, customer PO, carrier, street addresses and dates: all 26 match. Locations match on street address.
- Compared the 53 SHIP\_LINE rows with the BOLs for commodity, handling units, packages, weight, class and hazmat data: all match. Line sums equal the shipment totals, and shared-pallet lines are keyed 0 PLT.
- Converted the North Shore kg weights line by line: 1,020 kg = 2,249 lb and 412 kg = 908 lb, total 3,157 lb, as keyed.
- Recalculated detention: Coosa Valley 70 min, Harbor Titanium 40, Hagerstown 95. The Lehigh Valley load and the three-stop truck stayed inside free time. All correct.
- Compared accessorials with the services marked on the delivery receipts: all 18 rows are right. Kilmarnock correctly has no liftgate, and there are no HAZ rows on truckload or private fleet.
- Checked FCP\_PAYS against terms and bill-to: 20 Y and 6 N, all right, including prepaid and add, third party, and the collect return.
- Compared exceptions with the receivers' notes: six rows, with the right line, code, quantity, unit and wording.
- Checked control totals: 26 shipments, 205 handling units and 305,413 lb tie to the slip with zero differences. The mode split also matches at 16 LTL, 7 truckload and 3 private fleet.
- Compared the file with the template: tabs, headers, formulas, dropdowns and formats are unchanged. IDs are text, dates are real dates, remarks are under 60 characters, and the file name is right.
- Checked the message's claims against the file and scans, including the N list, the six blank deliver-by dates, the five remarks and the reweigh: all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch control ties: 26 SHIPMENT rows (M048212 to M048237, in scan order, void BOL 0718803 skipped and 0718803-A keyed), 205 handling units, 305,413 lb; all three DIFF cells are 0. SHIP\_LINE has 53 rows; PKG\_QTY totals 14,315.
   - The work **agrees**
2. Modes are 16 LTL, 7 TL, 3 PF. Directions are 13 OB, 7 IB, 4 XF, 1 DS (CB-77104), 1 RT (0718829). Terms are 17 PPD, 7 COL, 1 PPA, 1 TPB. Piedmont & Western LTL freight is PWTL and its truckload freight is PWDD.
   - The work **agrees**
3. FCP\_PAYS is Y on 20 and N on 6: private fleet 0718819, 0718831, 0718833; vendor-prepaid HR-60952; prepaid-and-add LV0088213; customer collect 0718826. The drop ship CB-77104 (third party) and return 0718829 (collect) are Y.
   - The work **agrees**
4. ACCESSORIAL has 18 rows. Detention: CVC118830 = 70 min (clock from 07:00 appt, out 10:10, 120 free), HT2604-0719 = 40 (clock from late arrival 13:40, out 16:20, 120 free), 0718836 = 95 (14:00 appt, out 17:05, 90 free). No detention on LV0088213 or load L61173.
   - The work **agrees**
5. Other accessorials: 0718790 LFT, APT; PSC-26-1140, HR-60952 and 0718826 HAZ; 0718808 LAD, INS; 0718805 HAZ, LFT, RDL; 0718822 RES, LFT, APT; 0718825 SSG; 0718829 LFP. No LFT on 0718803-A: the BOL asked for it but the receipt shows no liftgate used.
   - The work **agrees**
6. EXCEPTION has 6 rows: GL-30518 line 1 OVR 1 CTN; 0718813 line 3 SHT 1 CS; 0718806 line 1 DMG 1 PAIL; HT2604-0719 line 1 DMG 3 BAG; 0718825 line 2 SHT 2 CTN; 0718827 line 1 RFS 36 CS. BOL quantities stay as shipped.
   - The work **agrees**
7. HAZ\_FLAG is Y on 6: PSC-26-1140, 0718805, 0718831, HR-60952, 0718826, 0718836. Limited-quantity lines (on 0718790, 0718814, 0718819, 0718833) are LQ and leave the flag N.
   - The work **agrees**
8. NSP44721 converts from kg: 1,020 kg = 2,249 lb and 412 kg = 908 lb, total 3,157 lb; CARR\_WT\_LB is 3,160. 0718834 has BOL weight 1,730 and reweighed carrier weight 1,815. HR-60952 SHIP\_DATE is 04/14/2026 (driver pickup), not the 04/13 BOL date.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
