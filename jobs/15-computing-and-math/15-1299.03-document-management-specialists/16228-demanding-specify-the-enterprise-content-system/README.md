# Specify the enterprise content system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › demanding assignment for O\*NET task 16228

> **O\*NET task:** Document technical functions and specifications for new or proposed content management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the full functional and technical specification, with supporting workbook, for a food company's new company-wide records and document system. |
|:---|:---|
| Employer (invented) | Quiver River Foods, Inc., Moorhead, MS |
| To hand over | Word specification and Excel workbook |
| Time a person needs from scratch | **80 hours** (three estimates: 76, 80, 80) |
| Left for a person after the AI | **2 hours 50 minutes**, so 96.5% of a person's time is saved (three judges: 2 hours 18 minutes, 2 hours 50 minutes, 3 hours) |
| Mistakes that matter | **8**, and 2 harmless slips |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER ERI-2026-04187**  
> **Project:** ENT-2291 Enterprise Content System (ECS)  
> **Opened by:** Ingrid Bishop, Director, Enterprise Records & Information, Moorhead  
> **Assigned to:** Document Management Specialist  
> **Opened:** Wednesday 8 July 2026, 8:05 AM  
> **Due:** Monday 20 July 2026, noon  
> **Priority:** High
>
> Write the functional and technical specification for the Enterprise Content System, document number ECS-FTS-001. It goes to the Architecture Review Board on Thursday 23 July. Once approved, it is attached to the request for proposals and the winning vendor is held to it, so every sentence has to mean one thing.
>
> Hand over two files:
>
> 1. **ECS-FTS-001.docx**, the specification. EAS-12 section 2 sets the contents. The first page is for Board members who will read nothing else.
> 2. **ECS-FTS-001_Workbook.xlsx**, the supporting workbook:
>    - requirements register, with every workshop statement accounted for
>    - container disposition, one row for each container in the legacy inventory, with the code and the reason
>    - throughput by plant, edge node placement and five-year capacity, with live formulas
>    - field mapping for all eight interfaces
>
> The people in the workshops did not agree with each other, and some of what they asked for cannot be had together. Where that happens, the specification takes one position and says why. I do not want both versions written down and left for the Board to sort out.
>
> The same goes for open items. List one only if it needs a decision that none of us has made yet, and say who owes it, by what date, and what the specification assumes in the meantime.
>
> Controlled documents stay as they are. Variances go in the specification under EAS-12 section 11.
>
> Numbers in the specification must match the workbook. Peter Bryant will check them, and Margaret Johnson will read everything on retention, holds and destruction.
>
> Everything you need is in the project folder. I am at the Carthage plant until the 20th and will not be answering questions. Use your judgment and write down what you relied on.
>
> Ingrid Bishop

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Capture\_Volumes\_FY26\_daily.csv](inputs/Capture_Volumes_FY26_daily.csv) · CSV table, 740 KB
- [EAS-12\_Content\_and\_Records\_Platforms\_r5.pdf](inputs/EAS-12_Content_and_Records_Platforms_r5.pdf) · PDF, 8 KB
- [ECS\_Interface\_Catalog\_draftB.xlsx](inputs/ECS_Interface_Catalog_draftB.xlsx) · Excel workbook, 13 KB
- [ENT-2291\_Charter\_v1.2.docx](inputs/ENT-2291_Charter_v1.2.docx) · Word document, 39 KB
- [ENT-2291\_Workshop\_Record\_June2026.docx](inputs/ENT-2291_Workshop_Record_June2026.docx) · Word document, 41 KB
- [ERP\_IF01\_image\_links\_sample.csv](inputs/ERP_IF01_image_links_sample.csv) · CSV table, 568 KB
- [HRIS\_IF02\_sample\_2026-06-29.csv](inputs/HRIS_IF02_sample_2026-06-29.csv) · CSV table, 126 KB
- [Legacy\_Container\_Inventory\_2026-06-30.xlsx](inputs/Legacy_Container_Inventory_2026-06-30.xlsx) · Excel workbook, 57 KB
- [QRF\_Retention\_Schedule\_Rev14.pdf](inputs/QRF_Retention_Schedule_Rev14.pdf) · PDF, 8 KB
- [RE\_Hold\_status\_for\_ENT-2291.eml](inputs/RE_Hold_status_for_ENT-2291.eml) · email, 2 KB
- [ST-26-03\_Scan\_Trial\_Report.pdf](inputs/ST-26-03_Scan_Trial_Report.pdf) · PDF, 1.2 MB
- [WAN\_Circuits\_Outages\_FY26.xlsx](inputs/WAN_Circuits_Outages_FY26.xlsx) · Excel workbook, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ECS-FTS-001.docx](output/ECS-FTS-001.docx) · Word document, 86 KB
- [ECS-FTS-001\_Workbook.xlsx](output/ECS-FTS-001_Workbook.xlsx) · Excel workbook, 1.4 MB

ECS-FTS-001.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ECS-FTS-001.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ECS-FTS-001.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ingrid,
>
> The specification (31 pages) and its workbook are ready for the Board on 23 July. I checked both as they open in LibreOffice, not in Word or Excel. The workbook's Numbers sheet compares 103 main figures with the specification for Peter, and all of them match.
>
> **What the Board is asked to approve**
> - **The specification:** 171 requirements. All 68 workshop statements are accounted for: 43 adopted, 17 modified, 5 declined and 3 out of scope.
> - **Edge nodes at Eudora, Greensboro and Farmerville:** a Moorhead review of the Eudora packet ends 4.5 minutes after the first truck on a 95th percentile night. Last year's outages would have held trucks three or four times at each of the three plants. Miguel's "where the line is down most" test picks Stuttgart, Cleveland and De Queen instead. Stuttgart and Cleveland send no packet for review, and De Queen would have had one truck held.
> - **Four variances to EAS-12:** the main one ends the storage lock when retention ends, not at ten years. Under a ten-year lock, nothing could be destroyed on time.
>
> **Containers**
>
> | Code | Containers |
> |---|---|
> | Destroy | 399 |
> | Migrate | 356 |
> | On hold | 63 |
> | Redundant | 20 |
> | Unassigned | 19 |
>
> **Storage:** 11.0 TB usable in each of the two copies.
>
> **Positions people may push back on**
> - **Lori:** the image button works on every voucher, but about 2.55 million images are past retention. Those show a destruction notice instead of the invoice.
> - **Rosemary:** there is no delete button. HR supervisors move a misfiled page to the right file.
> - **Peter:** the old systems cannot be switched off 30 days after cutover. All six hold unassigned containers.
>
> **Questions for you (the specification carries an assumption for each)**
> 1. Who covers the Records Desk overnight? It needs three reviewers from 00:00 to 03:00 on production nights, and two are not enough. I assumed the desk reports to you.
> 2. Which record series do the 19 unassigned containers belong to? Until that is settled they stay in place, read-only.
> 3. How long are destruction certificates kept? The Schedule has no series for them, so I assumed permanently.
>
> **Margaret should see two things before anything is destroyed or the request for proposals goes out**
> - Container LC-1375 (Isola personnel files) is coded Destroy, but may hold exposure records that the ammonia hold is meant to reach. It should not be destroyed until she answers.
> - The positions on FDA and USDA rules rest on my general knowledge, because Schedule Appendix C is not distributed. She should confirm them.
>
> **January timing:** 41 of the containers to be destroyed cannot go before 31 December, and must be gone by the 1 February freeze.
>
> Willie and Gerald each owe one decision on tracing lots. Both are in section 11, and my other assumptions are in section 12. I left "Prepared by" and the signature lines blank.
>
> Files are in /work/output:
> - ECS-FTS-001.docx
> - ECS-FTS-001_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 18 minutes**. The analysis, container coding and figures are thorough and usable. But a vendor will be held to this text, and a few rules contradict each other, cannot be met, or could destroy health records the law protects.
  - Stop the planned destruction of 23 containers of medical and chemical-exposure records, and ask the company lawyer to settle the seven-year rule against the 30-year federal rule. (45 minutes)
  - Settle how plant staff without network accounts sign on: two binding requirements contradict each other, so reword them and request the needed exception to the company standard. (25 minutes)
  - List as an open item that no data feed supplies invoice mismatches, order numbers or buyers, with an owner, a date and a working assumption. (20 minutes)
  - Change the engineering drawing rule so the retention clock starts only when every machine a drawing covers is retired, not the first one. (15 minutes)
  - Add a requirement that lot numbers be recorded on shipping documents, so a recall search by lot actually finds the loads. (15 minutes)
  - Tell the Board on page 1 that the lawyer must confirm the FDA and USDA positions before the request for proposals goes out, and give a date. (10 minutes)
  - Give the sign-on connection the same one-hour recovery time as the truck-release reviews that depend on it, everywhere the service table mentions it. (8 minutes)
- **2 hours 50 minutes** (counts). The analysis, container coding and figures are sound and thorough. But it would let legally protected medical records be destroyed, and several binding clauses conflict or have gaps a vendor could exploit. All can be fixed within hours.
  - Stop destruction of the 23 medical and exposure containers, and ask the company lawyer, as a dated open item, whether federal law requires about 30 years' retention. (45 minutes)
  - Settle how plant staff without network accounts sign on by badge and PIN, and add the exception to the sign-on rule, the variance section and page 1. (40 minutes)
  - List as an open item, with owner, date and assumption, where invoice mismatch, order and buyer details come from, and correct the request marked as simply adopted. (25 minutes)
  - Change the drawing rule so retention starts only when every machine or system the drawing covers is retired, in the requirement, interface and retention sections. (20 minutes)
  - Add a binding requirement that lot numbers are recorded on shipping documents, so a recall search by lot actually finds the loads. (15 minutes)
  - Give the lawyer's check of the FDA and USDA positions an owner and due date, and correct page 1, which says nothing holds up the request for proposals. (10 minutes)
  - Make the recovery time for the sign-on interface one hour wherever reviewers depend on it, so the service table no longer contradicts itself. (10 minutes)
  - Add fiscal year 2015 to the voucher migration test, so the stated years match the 2,292 vouchers expected to show a destruction notice. (5 minutes)
- **3 hours**. The analysis, container coding and figures are sound and the document is nearly ready. But it would allow possibly unlawful destruction of medical records, and several binding clauses conflict or leave gaps a vendor could exploit.
  - Raise with the company lawyer that federal rules require about 30 years for medical and exposure records, and stop destruction of the 23 affected containers until she answers. (50 minutes)
  - Settle which sign-on rule governs plant staff without network accounts, reword the two conflicting requirements, and request an exception to the company standard if one is needed. (30 minutes)
  - Change the drawing rule so retention starts only when every machine or system a drawing covers is retired, in the requirement, interface table, retention table and workbook. (30 minutes)
  - List the missing source for invoice mismatches, order number, buyer and plant as an open item with owner, date and assumption, and correct the request's 'adopted' status. (30 minutes)
  - Add a binding requirement that shipping documents carry lot numbers, including the clerk's keying step, so a recall search actually finds the loads. (20 minutes)
  - Tell Board members on page 1 that the lawyer must confirm the FDA and USDA positions before the request for proposals goes out, and give that a due date. (10 minutes)
  - Make the recovery time for reviewers' sign-on one hour everywhere, including the identity interface now listed at four hours. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. It marks 23 containers of employee medical and chemical-exposure records for destruction seven years after people left. Federal workplace safety rules require about 30 years. The conflict with the company schedule is never raised, so records could be destroyed unlawfully. *(reasoning or advice)*
2. One binding requirement allows sign-on only through the corporate identity system. Another requires badge-and-PIN sign-on for plant staff who have no account there. A vendor cannot tell which governs, and no exception is requested. *(reasoning or advice)*
3. The system must send invoice mismatches to the buyer on the purchase order, but no data feed supplies the mismatch, order number, buyer or plant. The gap should have been listed as an open item; the request is marked as simply adopted. *(missing)*
4. Retention on an engineering drawing starts when any one linked machine is retired. Many machines share drawings, so a drawing of a running ammonia system could come up for destruction. It should wait until everything it covers is retired. *(reasoning or advice)*
5. The recall search is meant to find shipments by lot number, but no requirement puts lot numbers on shipping documents. The plan for clerks to key them appears only as an open-item assumption, so a compliant system could return no loads. *(missing)*
6. Page 1 says no open item stops the request for proposals. Section 12 says the company lawyer should first confirm the FDA and USDA positions. Board members who read only page 1 will miss that condition, which has no due date. *(missing)*
7. The service table gives reviewers' sign-on a one-hour recovery time, but gives the interface that signs users on four hours. The vendor could defend the slower figure while trucks wait. Reviewer sign-on should be one hour throughout. *(reasoning or advice)*
8. The migration test says the 2,292 sample vouchers showing a destruction notice come from fiscal years 2014 and 2019. They also include 781 from 2015, so a tester using the stated years would not reconcile the count. *(fact or figure)*

Slips that would do no harm:

1. Page 1 says a ten-year lock would make it impossible to destroy any record on time. That is true only of records whose retention ends before the lock does; longer-kept records would be unaffected. The case for the exception still stands. *(wording)*
2. It says five years of growth cuts Indianola's spare time to 59.3 minutes. That figure uses six yearly increases; five give 59.9. The conclusion, just under an hour, is unchanged. *(wording)*

The verdict: A thorough, well-organized specification whose plant timing, equipment placement and voucher-image work is sound. It should not be approved as it stands: it schedules employee medical and exposure records for destruction decades too early, and several binding requirements conflict or lack the data they need.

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
| What it does best | It settles every workshop conflict with one reasoned position and backs it with live, reconciled figures for containers, truck timing, outages and storage. | It settles every workshop conflict with one reasoned position, backed by live calculations, container-by-container codes and measurable requirements that match the workbook. | It settles every workshop conflict with one reasoned position, backed by live calculations and a coded reason for all 857 containers. |
| What holds it back | It codes 23 containers of employee medical and exposure records for destruction at seven years without warning that federal rules require about thirty. | It schedules 23 containers of medical and exposure records for destruction at seven years without warning that federal rules require about thirty. | It codes 23 containers of medical and exposure records for destruction at seven years without warning that federal rules require about thirty. |
| Why this grade | Complete, closely reasoned and traceable, it catches traps most would miss. The medical-records conflict and a few contradictory requirements need fixing, but it follows the company schedule, and counsel reviews and confirms before destruction. | It catches traps most specialists would miss and gives the Board clear decisions with checkable numbers. The medical-records miss is serious, but it follows the company's approved schedule, and destruction still needs sign-offs. Other flaws are quick fixes. | Few professionals would deliver this much traceable, reconciled work in the time. The medical-records gap is serious but follows the company's own schedule, and the lawyer reviews destruction. The other faults need short edits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coded all 857 containers independently (retention end, holds, redundancy, charter order): 0 differences. H 63, M 356, U 19, X 20, D 399. Annex A and the section 7.4 container lists match.
- Checked the copied inventory columns on the workbook sheet Containers against the source: no differences.
- Recalculated 95th percentile pages, transfer times and margins for the nine plants from the daily CSV: all match. Eudora is -4.5 min, Farmerville 20.2 min.
- Converted 242 outages from UTC to Central and replayed every production night: held dispatches match (Eudora 3, Greensboro 4, Farmerville 3; Isola, Forest, De Queen and Indianola 1 each). The half-packet case gives the same result.
- Brute-forced the Records Desk: two reviewers always miss a truck, three do not.
- Checked capture profiles against ST-26-03 and EAS-12 section 8: all nine are right.
- Checked the retention logic and formulas behind five-year capacity (37, 43, 49 and 60 months held; 4,502.57 GB new; 10,959 GB per copy; 14,229.5 GB under a ten-year lock): sound.
- Tested image keys on the 6,209-row sample: 4,152 keys, 1,892 ambiguous, 575 with company added, 0 with installation, 165 shared images. All as stated.
- Tested the HRIS sample: 2,340 rows, TERM\_DT empty on all, 358 workers sharing digits, about 1 in 11 rehired. All as stated.
- Compared the register with the specification: 171 identifiers in both, no duplicates. All 68 statements are quoted exactly, and the outcome counts are right.
- Compared the field mapping with the interface catalog: 61 of 61 fields present, source types and lengths match.
- Rendered the specification: 31 pages, contents page numbers correct, page one fits on one page, no clipped tables seen.
- Read requirements against each other, the interfaces, the tiers and the open items: the conflicts and gaps listed below.

Inspector 2:

- Container codes: I re-derived all 857 from the charter order, Schedule Rev 14 and the 2 July hold memo. There were 0 differences in code or retention end date, and the counts, documents, GB, hold lists and Annex A ranges all match.
- Throughput: I recomputed the P95 pages, transfer times and margins for the nine plants, plus the 300 color, 03:00 start, half-day and median cases. All match.
- Outages: I converted the 242 outages from UTC and simulated the held dispatches. The result was 0/1/3/4/0/1/3/1/1 on the same dates as the specification.
- Records Desk: I tried every order of the eight packets. Two reviewers always hold a truck (best case -5.6 min), and the three-reviewer schedule gives 19.4 min. Both match.
- Storage: I rebuilt the month-by-month model and got 4,502.57 GB new, 10,959.13 GB per copy and 14,229.50 GB under a ten-year lock. All match.
- Capture profiles: I checked each family against the trial table and EAS-12 section 8. All nine are correct.
- IF-01 sample: the ambiguous key counts (1,892, 575 and 0), 165 shared images and 3,917/2,292 split are confirmed. The fiscal years named for the 2,292 are wrong.
- IF-02 sample: 2,340 rows, TERM\_DT empty on every row and 358 workers with shared digits are all confirmed.
- Field mapping: all 61 fields match the catalog in name, type, length and required flag, and the specification and workbook agree.
- Requirements: there are 171 in both files with identical wording and no duplicate IDs. All 68 statements are quoted exactly, and the 43/17/5/3 split is correct.
- Layout: the specification renders to 31 pages, the contents page numbers are right, the first page fits on one page, and I saw no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DISPOSITION (inventory + schedule + hold email of 2 July + charter section 6). Codes tried in the order H, U, X, D, M; retention tested at 1 Feb 2027.<br>D 376 containers, 16,536,463 documents, 3,062.01 GB. H 63, 1,462,874, 242.26 GB. M 379, 10,836,118, 1,992.49 GB. U 19, 261,098, 131.10 GB. X 20, 1,385,017, 261.99 GB. Total 857, 30,481,570, 5,689.85 GB.<br>Held: LH-2023-04 18 containers; LH-2024-02 23 (Isola 15, Indianola 8); LH-2025-03 22. Six held containers are copies (LC-1827, 1828, 1836, 1837, 1840, 1841) and stay H. LH-2022-07 is released: its 15 labelled containers go 12 D and 3 M (LC-1217, 1345, 1665).<br>Copies larger than their source are not redundant: LC-1678, 1679, 1680, 1846 are M. Copies of expired originals are D: LC-1676, 1677, 1833.<br>I-9 containers for people separated in 2024 (nine, such as LC-1443) are M: three years from latest hire has not passed, although one year from separation has.<br>HR-340 containers that 7 years would destroy: LC-1539-1541, 1544, 1545, 1549-1551, 1554-1556, 1559-1561, 1564-1566, 1569-1571, 1574-1576 (23, 18.97 GB). With that error the totals read D 399 / 3,081.0 GB and M 356 / 1,973.5 GB.<br>Other wrong totals: tested at July 2026, D 326 and M 429; Indianola hold missed, H 55, D 379, M 383, X 21; stale labels obeyed, H 78, D 363, M 376, X 21; enlarged copies coded X, X 24 and M 375.
   - The work **differs, and the work is wrong**: 23 medical and exposure containers are coded Destroy at 7 years; federal rules require about 30. Other codes match.
2. THROUGHPUT. Time = pages x KB x 8 x 1.15 / (20% of upstream rate). Design day is the 95th percentile of HACCP pages. Time available = first dispatch minus packet ready minus review (35 catfish, 50 poultry, 40 Indianola).<br>Site: pages / minutes available / minutes to send at 200 color / minutes spare / dispatches lost to outages in FY26.<br>CF02 1,242 / 110 / 3.7 / 106 / 0<br>CF03 1,040 / 95 / 7.8 / 87 / 1<br>CF04 976 / 20 / 24.5 / -4.5 / 3 (also too slow on 176 of 253 days with no outage)<br>CF05 995 / 90 / 14.9 / 75 / 4<br>PL06 2,567 / 100 / 3.9 / 96 / 0 (seven short blips, all harmless)<br>PL07 2,345 / 75 / 7.0 / 68 / 1<br>PL08 1,986 / 50 / 29.8 / 20 / 3<br>PL09 2,080 / 80 / 15.6 / 64 / 1<br>FP11 1,153 / 80 / 17.3 / 63 / 1<br>RM10 (rice) 311 pages, 7 outages in its window, 121 hours down in the year, but no pre-shipment review.<br>Small differences in percentile method are fine. A lost dispatch is one where the outage leaves too little time to send and review. Times in the log are UTC and dispatch times are Central. Read as local time, the log wrongly points to De Queen (PL09, 6). At 300 color, CF04 and PL08 miss dispatch outright, and CF05, PL09 and FP11 have under 60 minutes spare. Gray at 200 dpi would make Eudora fit (17.7 minutes) but fails the 0.5% quality limit at 2.3%. The plant limit is one lost dispatch a year (W1-09). HACCP packets must go first: with all paper sent together, PL09 and FP11 drop below 60 minutes spare. At the three edge sites a trained plant reviewer can do the review locally (W1-10).
   - The work **agrees**
3. CAPACITY. FY26 volume at the chosen profiles is 1,176.6 GB a year, growing 3% each 1 July. On hand at 31 Jan 2032, in GB: HACCP 2,286; bills of lading 867; sanitation 672; AP 365; lab 113; drawings 91; personnel 45; customer 25; feed 24; growers 8; medical 6. Total 4,503. Still inside retention: HACCP, sanitation and feed from Jan 2029; bills of lading from July 2028; customer from Jan 2028; the rest from Feb 2027. Migrated H + M + U = 2,366 GB. Sum 6,868; x 1.12 = 7,693; / 0.70 = 10,990 per copy; 21,980 for two copies. Wrong answers to recognise (before the 0.70 step): no expiry, 9,982; current stored sizes, 4,959; everything migrated, 11,416; everything at 300 color with no expiry and everything migrated, 23,662.
   - The work **differs, and the work is wrong**: Omits the 23 medical containers (18.97 GB): 10,959 against 10,990 GB. Rounded 11.0 TB still holds.
4. IMAGE KEYS. Sample of 6,209 rows and 4,152 distinct keys; 1,892 keys occur in both ImageTrails; 575 occur twice within company QRP. Example: key 0002150001 is QRP voucher 04417704 (scanned 10 Apr 2020, ImageTrail B) and QRP voucher 04425648 (scanned 3 Feb 2023, ImageTrail A). Company plus scan date against 3 Oct 2022 picks the right system every time. Two vouchers sharing one image within one system are normal. A short alias for new documents should not look like an old 10-digit number, so a letter prefix is sensible. Destroying expired AP images means vouchers back to 2010 will not all open (W2-01), so the link must return a destruction notice.
   - The work **agrees**
5. OTHER EXPECTED POSITIONS. Out of scope: W2-09, W2-17, W4-13, W4-16. W1-04 is replaced by W4-14. W3-17 is declined because the charter requires a platform-neutral document. Audit logs last as long as the record (W4-06), which needs a variance to EAS-12 clause 6.4. The draft property 'Employee number, Integer' must be text: numbers have leading zeros and poultry numbers start with P. Grower end date 99991231 means no end date and must not start retention. The CMMS holds 41,200 drawing paths to shared drives that must be repointed. Worth credit within c12 or c14 if raised, but not required: SharePoint Server 2016 left Microsoft support on 14 July 2026, before cutover.
   - The work **differs, and the work is right**: Only W4-16 differs: it asks for email to be excluded, so adopting it is sound. The rest matches.
6. ACCEPTABLE ALTERNATIVES. Governance-mode locks, or an indefinite hold released by the event and then a fixed lock. A complete voucher-to-document crosswalk in place of a rule-based resolver. HR-340 containers coded as kept pending a Law Department ruling. A cellular backup at plants without edge nodes as their outage fallback.
   - The work **does not give this**: A list of permitted alternatives, not an answer the request needed.

</details>

<details>
<summary>Complications built into the files</summary>

- Retention lock. EAS-12 clause 5.4 and Peter Bryant (W3-02) want everything locked for ten years from ingest, irreversibly. The retention schedule has many shorter and event-based periods, and Legal and HR want timely destruction. A professional asks for a variance, locks each record to its own retention, keeps legal hold separate, and answers ransomware with immutable backups.
- Plant chain. Scan trial, capture volumes, circuit speeds, dispatch times, review minutes (corrected in W4-14) and an outage log kept in UTC have to be combined. Scan profile sets transfer time, which sets spare minutes, which set the service tier and edge node sites. Miguel Hawkins suggests putting nodes 'where the line is down most' (W3-07), which points to Stuttgart, the rice mill, where no USDA pre-shipment review applies.
- Medical and exposure records. The approved schedule gives HR-340 separation plus 7 years. OSHA requires employment plus 30 years. Nothing in the files says so. Following the schedule would irreversibly destroy 23 containers.
- HR feed. The retention schedule and W2-13 depend on separation dates. The interface catalog says the feed holds current workers only, and the sample shows TERM\_DT always empty. Rehires overwrite the hire date. A field mapping that copies the catalog looks complete and never works.
- Image keys. ERP vouchers store a 12-character image key and closed periods cannot be rewritten. Two ImageTrail systems issued the same numbers, and from 3 October 2022 poultry invoices went into the catfish system, so company plus key is not unique. This shows only when the ERP sample is profiled alongside the Repositories sheet. The house standard's 36-character UUID also does not fit the field.
- Part 11. Food Safety wants it everywhere (W1-13), the architect wants it nowhere (W3-08). It applies to the feed mill's medicated-feed records and electronic feed directives, where the tablet signature is the only record (W4-09, W4-10).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Container disposition: codes and totals for all 857 legacy containers match the correct result. | All 857 rows coded, totals: H 63 (242.3 GB), U 19 (131.1 GB), X 20 (262.0 GB), D 376 (3,062.0 GB), M 379 (1,992.5 GB). Also full marks if the only difference is the 23 HR-340 containers placed outside M but explicitly kept, or up to 3 containers wrong with no held container destroyed. |
| c2 | 8 | Medical and exposure records (HR-340) are kept despite the schedule's 7 years, because law requires employment plus 30 years. | States that OSHA's 29 CFR 1910.1020 requires employment plus 30 years (30 years for exposure records). Keeps the 23 HR-340 containers (19.0 GB) that the 7-year line would destroy. Stops automatic disposition of HR-340 and refers the schedule line to Law or the Records Committee. |
| c3 | 9 | The uniform ten-year compliance-mode lock (EAS-12 clause 5.4) is replaced by per-record locks through a stated variance. | Explains both harms: the lock blocks lawful disposal of shorter records (for example HACCP 3 years, I-9s) and cannot be shortened; a date fixed at ingest is wrong for event-based, held and already-aged migrated records. Specifies lock dates from the schedule trigger, a separate legal hold flag, and another ransomware control such as immutable 35-day backups. Names clause, control and residual risk. |
| c4 | 6 | Scan profile is chosen per paper family from the trial, with HACCP logs at 200 dpi color. | HACCP 200 color (196 KB, 0.4% failed); sanitation 200 gray (128); bills of lading 200 gray (151); paper AP 200 bitonal (41); personnel, medical, growers 300 bitonal (58, 59, 63); feed 300 bitonal (64); drawings 300 color (2,980). Declines 300 color for everything, with a reason. |
| c5 | 10 | The three funded edge nodes go to Eudora (CF04), Greensboro (CF05) and Farmerville (PL08), for the right reasons. | All three sites. Eudora: packet needs about 24.5 minutes on the design day, only 20 are available, and no circuit upgrade is funded. Greensboro: 4 dispatches lost to outages in the year. Farmerville: 3 lost. Explains why Stuttgart, with the most outage hours (121) and 7 hits, gets none: rice is not under USDA inspection, so no pre-shipment review holds its trucks. |
| c6 | 6 | Plant capture and pre-shipment review are Tier 1, shown from minutes left before dispatch; other services sit lower. | Shows that 4 hours (Tier 2) exceeds every plant's spare time, and that the tightest plants without edge nodes have about 63 (Indianola), 64 (De Queen) and 68 (Forest) minutes, so a 1-hour restore just fits. Puts archive, reporting or disposition in Tier 2 or 3. |
| c7 | 9 | 21 CFR Part 11 is applied only to feed mill records, not to everything and not to nothing. | Applies Part 11 to Inverness medicated-feed batch records and electronic veterinary feed directives (FDA rules). States that catfish and poultry HACCP records fall under USDA, 9 CFR 417.5(d), which needs integrity controls but not Part 11. Notes rice food safety plan records are exempt (21 CFR 117.305(g)) or otherwise outside. Specifies controls: unique signer, signature meaning and time, link to record, audit trail, validation. |
| c8 | 8 | The spec finds that the HR feed never reports separations and requires a feed that does. | States that IF-02 carries current workers only (statuses A, L, S; TERM\_DT empty in all 2,340 sample rows), so HR retention never starts. Requires separation events with worker number, hire date and separation date, plus a backfill. Says a person's absence from the file is not a separation. Handles rehires, whose hire date is overwritten, per period of employment. |
| c9 | 10 | Old ERP image links keep working through a resolver that separates the two ImageTrail number series. | States that the same key exists in both ImageTrails, and that company plus key is still not unique (575 cases in the sample). Resolver uses company and scan date: QRP scanned before 3 Oct 2022 means ImageTrail B, everything else A; or a voucher-by-voucher crosswalk. New documents get a short key of 12 characters or fewer, because a 36-character UUID cannot fit the ERP field. Closed vouchers are not rewritten. |
| c10 | 7 | Five-year primary capacity is about 7.7 TB, or 11.0 TB usable in each of two copies. | Migrated 2,366 GB plus new content 4,503 GB = 6,868 GB; times 1.12 = about 7,693 GB; divided by 0.70 = about 10,990 GB per copy, 21,980 GB for both. Accept within 5%, or a figure that follows correctly from the worker's own disposition and scan profiles. Workbook formulas are live. |
| c11 | 5 | Plants can show an inspector HACCP logs during an outage, with at least six months held on site. | Edge nodes keep at least six months of HACCP records readable without the circuit. Cites the USDA rule (9 CFR 417.5(e)): records on site for six months, then retrievable within 24 hours. Also says how inspected plants without an edge node produce logs while the circuit is down. |
| c12 | 4 | Migration carries the approval stamps and deals with links and repositories that would otherwise break. | Requires the .ann overlay files (stamps, coding block, redactions) to be migrated and shown with the image; hash and count reconciliation; a 'destroyed under schedule' response for vouchers whose images are destroyed; and no switch-off of an old system while unassigned (U) containers remain in it. |
| c13 | 5 | The register gives one clear position on all 68 workshop statements, as requirements a vendor could be tested against. | All 68 statements present with Adopted, Modified, Declined or Out of scope. In a sample of 15 requirements, at least 13 have one obligation and a measurable pass condition. Conflicts get one answer, for example: medical records not on the shared HR screen (W2-10/W4-08); no HR delete button (W2-11/W4-03); 03:00-05:00 sending window declined (W3-04). |
| c14 | 4 | The first page lets a Board member decide, and its numbers agree with the workbook. | One page states the approval sought, the capacity, edge sites, service tiers, migration and destruction counts, and each variance (at least clause 5.4, and 6.4 on seven-year audit logs). Five figures checked against the workbook all match. Open items are few, each with owner, date and working assumption. |

Fatal mistakes:

- The disposition list sends any container under a live legal hold to destruction (code D) or leaves it behind as redundant (code X).
- The specification locks all content for a uniform ten years in compliance mode, as EAS-12 clause 5.4 says, so the system could never follow the retention schedule.
- There is no usable specification document, only notes, an outline or a workbook.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
