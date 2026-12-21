# Write the nightly equipment feed specification

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 15868

> **O\*NET task:** Prepare or validate documentation on automated logistics or maintenance-data reporting or management information systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete replacement interface specification, with field and code mapping, so a hospital can load a medical equipment supplier's nightly data files into its new maintenance system. |
|:---|:---|
| Employer (invented) | Wachusett Clinical Equipment, Worcester, MA |
| To hand over | Interface specification, version 2.0 (Word document) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Walter Lynch, Operations, Wachusett Clinical Equipment  
> **To:** Omar Mensah, Logistics Engineering  
> **Date:** Wednesday, January 14, 2026, 11:20 AM  
> **Subject:** FW: Interface spec for your nightly feed
>
> Omar, yours please. Along with Judy's requirements, the folder has our v1.3, the live job file, Igor's data dictionary (code sets and change log are in it) and last night's production set for the 13th. Igor owns the feed now. Richard's name should come off.
>
> ---
>
> **From:** Judy Hudson, Clinical Engineering Systems, Greendale Regional Hospital  
> **To:** Walter Lynch  
> **Date:** Wednesday, January 14, 2026, 10:52 AM  
> **Subject:** Interface spec for your nightly feed
>
> Walter,
>
> Our new CMMS goes live Monday, March 2. Your nightly equipment, movement and work order files will load straight into it. Hassan Payne starts writing the loader on Monday, January 26.
>
> The only spec we hold from you is v1.3 from September 2022. Hassan opened one of your files against it and the columns don't line up.
>
> I need a current one. Specifics:
>
> - A complete replacement spec, v2.0, as a single Word document. Not a patch to the old one.
> - Follow HTM-IT-07 Rev C, attached. Section 3 is the contents list. Keep that order.
> - It must describe what you send today. We are not asking you to change the feed, and the SFTP drop stays where it is.
> - The mapping to our import layouts (Appendix A) matters most. Every field, every code. If you don't have something, say so. If something won't fit, say that too.
> - Hassan will build from this document alone. He won't have your system in front of him and I don't want him guessing.
> - Use real rows from your files for the examples.
>
> If you need a decision from us, put it in the open points section with what you recommend. Hassan is our contact for the feed from here on. Timothy Simmons has left.
>
> I need it by end of day Wednesday, January 21.
>
> Judy Hudson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DepotTrak\_Data\_Dictionary\_2026-01.xlsx](inputs/DepotTrak_Data_Dictionary_2026-01.xlsx) · Excel workbook, 17 KB
- [GRH\_NIGHTLY\_job.json](inputs/GRH_NIGHTLY_job.json) · JSON data, 11 KB
- [HTM-IT-07\_RevC\_Vendor\_Interface\_Documentation.pdf](inputs/HTM-IT-07_RevC_Vendor_Interface_Documentation.pdf) · PDF, 168 KB
- [WCE-IS-GRH\_v1.3\_2022-09-12.docx](inputs/WCE-IS-GRH_v1.3_2022-09-12.docx) · Word document, 42 KB
- [WCE\_GRH\_CTL\_20260113.txt](inputs/WCE_GRH_CTL_20260113.txt) · text, 1 KB
- [WCE\_GRH\_EQM\_20260113.txt](inputs/WCE_GRH_EQM_20260113.txt) · text, 35 KB
- [WCE\_GRH\_MOV\_20260113.txt](inputs/WCE_GRH_MOV_20260113.txt) · text, 2 KB
- [WCE\_GRH\_WOR\_20260113.txt](inputs/WCE_GRH_WOR_20260113.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WCE-IS-GRH\_v2.0\_2026-01-14.docx](output/WCE-IS-GRH_v2.0_2026-01-14.docx) · Word document, 78 KB

WCE-IS-GRH\_v2.0\_2026-01-14.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WCE-IS-GRH_v2.0_2026-01-14.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WCE-IS-GRH_v2.0_2026-01-14.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Walter,
>
> The v2.0 spec for Judy is ready: one Word document, 27 pages, in the section order HTM-IT-07 asks for. It describes the feed as it runs today and replaces v1.3 in full.
>
> I converted every row of the set for the 13th with the mapping rules in section 8, and all the fields they require came out valid. The row counts and control totals match the control file too.
>
> **What GRH has to decide (section 12)**  
> Each point has a recommendation and an interim rule, so Hassan can start on January 26.
> 1. **Software version:** their field takes 10 characters and we can send 15. Seven pumps are over the limit now. I recommend they widen it.
> 2. **Description:** their field takes 40 and we can send 50. That affects 107 of the 175 units, and their system rejects long text rather than cutting it.
> 3. **Units that leave:** we send no removal row, so the loader has to infer it when a unit drops out of the equipment file. For GRH-owned units I recommend their staff decide each case.
> 4. **Starting history:** movements and work orders can arrive for units that left before their first load.
> 5. **Open recalls:** three units with an open recall are still in use on the floors.
>
> The spec also says plainly that we don't supply acquisition cost, warranty end or the requester's name. We do hold purchase cost, but the data dictionary marks it as not for release to clients.
>
> **For Igor to confirm before it goes out**
> - The first resend of a night is `_R1`, and a night that was missed entirely is also sent under an `_R` name.
> - The feeds desk starts resends only when asked. A failed Saturday or Sunday run therefore waits until Monday at 07:00.
> - A data file with no rows shows 0 for both count and total in the control file.
>
> **Please check**
> - Richard and Timothy Simmons are both out. I put myself as author and Igor as feed owner.
> - The issue date is January 14. If you send it later, change it on page 1, in section 1 (including the revision history) and in the footers.
> - I had no phone number for Hassan or Igor, so Igor is listed through the feeds desk.
>
> Judy needs it by end of day Wednesday, January 21.
>
> Omar
>
> Files are in /work/output:
> - WCE-IS-GRH_v2.0_2026-01-14.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It covers every field, code and rule the hospital asked for, and its figures match the real files. One loosely worded sentence about released units is explained properly later and would not change what the programmer builds.
- **Nothing** (counts). The specification covers every required section, field and code, and its figures match the real files. One loose sentence about released units is explained correctly later, and the loading rule works, so the programmer would build the same thing.
- **Nothing**. The specification covers every file, field and code, and the figures I recomputed match the real files. One loose sentence about released units is explained properly later, and the loading instructions work as written.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Section 2 says no row ever tells the hospital a unit has been released. End-of-rental pickup rows and outgoing swap rows in the movement file do, as section 6.2 itself explains. The loading rule given still works correctly. *(fact or figure)*

The verdict: A complete, accurate specification the hospital's programmer can build from: layouts, codes, field conversions, totals and the worked example all match the source files. Its one slip is a sentence saying released units are never flagged, which a later section corrects.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Maps every hospital import field and code to its source, with explicit rules for tricky cases such as removals, swaps, reversals and reopened orders. | Maps every hospital import field and code with explicit rules, including released units, swaps, reversals and reopened orders, all backed by real rows. | Maps every hospital field and code with explicit rules, including the tricky cases, so the loader can be built from this document alone. |
| What holds it back | Section 2 says no row shows a unit's release, which loosely contradicts section 6.2, though the loading rule still works. | One sentence in the scope section says no row signals a release, which loosely contradicts the later explanation of pickup and swap rows. | Section 2 says no row signals a unit's release, which section 6.2 contradicts, though the loading rule given still works. |
| Why this grade | The programmer could build the loader from this document alone. It follows the required order, uses real rows, catches values that won't fit, gives test totals and recommends answers to open decisions. Only a harmless wording slip was found. | The hospital's programmer could build the loader from this document alone. It follows the required contents order, catches the traps most people miss, gives test totals and offers workable interim rules. Only one harmless wording slip was found. | It follows the hospital's required contents in order, matches the live feed, and settles awkward cases such as swaps, reversals, resends and over-long values. Real examples and test totals support it. Only one harmless wording slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The document covers every field and code, and its figures match the real files. The overlooked 90-day archive affects only one optional way to load older history, which can be offered later without changing the loader.
- **Nothing** (the middle answer). It describes the live feed accurately, maps every field and code, and its counts match the real files. Not mentioning the vendor's 90-day file archive is a small gap that doesn't stop the hospital building its loader.
- **Nothing**. The spec covers every field and code the hospital asked for, and the figures I checked match the real files. Not mentioning the vendor's 90-day file archive is a small gap that doesn't affect building the loader.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Say the vendor archives sent files for 90 days, correct the "no equipment history" statement, and recommend requesting those originals before they expire to build starting history, confirming with Igor.
- **25 minutes** (counts). State that the vendor archives sent files for 90 days, correct the "no history" wording, and recommend requesting those original files before they expire, with hand-keying only as last resort.
- **25 minutes**. Say the vendor archives sent files for 90 days, confirm with the feed owner they can be supplied, and make them the source for starting history, correcting related wording throughout.

### Confirmed mistakes

Mistakes that matter:

1. For starting history, the spec relies only on files the hospital happened to keep, otherwise keying records by hand or dropping them. It says the vendor keeps no equipment history, but the vendor archives sent files for 90 days and could supply them. *(missing)*

The verdict: A complete, accurate specification: layouts, codes, mappings, control totals and the worked example all match the source files. Its one real gap is not telling the hospital that the vendor holds 90 days of past files, which could fill missing history.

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
| What it does best | Maps every hospital import field and code to the feed, with explicit rules for removals, reversals, reopened orders and over-long values, all illustrated with real rows. | Every import field and code is mapped with explicit rules, including how to infer removed units, so the loader can be built without guessing. | Maps every hospital field and code with explicit rules, flags what will not fit, and proves them on real rows with expected test totals. |
| What holds it back | For starting history it relies on files the hospital kept, overlooking the vendor's own 90-day archive of sent files. | The starting-history advice overlooks the vendor's 90-day archive of sent files, leaving the hospital to rely on whatever files it kept. | The starting-history advice relies on files the hospital kept and never mentions the vendor's own 90-day archive of sent files. |
| Why this grade | The programmer could build the loader from this document alone. It follows the required order, catches the awkward cases and gives interim rules for open decisions. The missed archive affects only one start-up recommendation and is easily corrected. | It follows the hospital's required contents, and the counts I checked match the real files. It handles tricky cases most specialists would miss. The overlooked archive affects one start-up recommendation and is easily fixed. | A programmer could build the loader from this document alone. Counts I checked match the source files, and tricky cases like swaps, reversals and departed units are settled. The missed archive affects only the one-time history load. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed control counts and hash totals: 175/974056, 20/6368348 and 17/989414 all match CTL and sections 4.4 and 7.1. The first-three-row worked sums are also right.
- Compared every position, name, maximum length and format in section 4 with GRH\_NIGHTLY\_job.json and the data dictionary: all match. The required/conditional flags agree with the nullable rules.
- Compared every code table and the 19 GRH locations plus DEPOT with the dictionary: complete. Retired NFF is marked as still able to arrive, and IU is explained.
- Matched every sample row printed in the spec to the production files: all are exact.
- Checked all Appendix A fields and the list crosswalks (A-1, A-2, owner, risk, transaction type, work order type, priority, status, PM outcome): all present and correct.
- Recounted over-length values: 107 of 175 descriptions are over 40 and 7 of 175 software versions are over 10. The per-model counts match, and no two models become the same when cut to 40.
- Recounted the section 9.3 totals for the whole set: all match, including the five movements and one work order for units not in EQM.
- Checked the traced example for WC004417 field by field, including UTC offset, 0.58 labor hours and the 40-character cut: correct.
- Checked the change history and the old and new field positions against v1.3 and the ChangeLog: every GRH-relevant change is listed with the right date, and changes for other clients are left out.
- Checked the late entry, reversal, swap, reopen, release, repair pickup, resend and missed-night rules against the job file and dictionary: consistent.
- Rendered the document: 27 Letter pages, contents page numbers correct, and number, version, date and page on every page. No clipped or overlapping text, and the section order follows HTM-IT-07.
- Checked the figures and claims in message.md against the spec and the data: the ones that can be tested hold.

Inspector 2:

- Recomputed CTL counts and hash totals from the raw files: 175/974056, 20/6368348, 17/989414. All match the spec, as do the three-row partial sums.
- Compared every production row quoted in the spec with the input files. All are verbatim.
- Checked all field positions, names, lengths and formats in 4.1-4.4 against the job file. All correct.
- Checked code tables 5.1-5.15 against the data dictionary. Complete; NFF is marked as retired but still able to arrive, and IU is correctly excluded.
- Checked every Appendix A field and list value against section 8. All are covered, and the crosswalks (OWNED for C, VOID for CN, SW split by direction, PMOutcome, OUT OF SERVICE for IT/RP/PM) are sound.
- Recounted the 9.3 totals by converting the set. All match.
- Counted over-limit values: 107 descriptions over 40 characters, with the stated model split, and 7 software versions over 10. Both match. Cutting to 40 leaves all 15 descriptions distinct.
- Checked units missing from EQM: five movements and one work order, as stated. The three open-recall units in use are correct.
- Checked the traced example WC004417. It is in all three data files and every import value is right.
- Checked the section 10 changes and the 1.3-to-now positions against the change log and v1.3. All GRH-relevant changes are present with the right dates.
- Rendered the document: 27 Letter pages, contents page numbers match, number/version/date/page in every footer, no clipped or overlapping content seen on the pages viewed.
- Compared the resend, support and retention settings in the job file with sections 3, 11 and 12. The 90-day local archive is not mentioned anywhere.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Current layouts are EQM 20 fields, MOV 12, WOR 16 and CTL 5, in the order of the job file and file headers. v1.3 had 17, 10 and 14 and no CTL. Added: EQM UDI\_DI (7), SW\_VERSION (8), RECALL\_FLAG (19); MOV REV\_MOVE\_ID (11), SWAP\_ASSET (12); WOR WO\_REV (2), EST\_RESULT (13). LABOR\_HRS became LABOR\_MIN. Location fields grew from 6 to 8 characters; timestamps from 16 to 19.
   - The work **agrees**
2. Transport today: SFTP push to the same folder, daily at 03:15 Eastern for the previous calendar day; the date in the file name is the business date. Pipe-delimited .txt, UTF-8 without BOM, CRLF, header row, no quoting, ISO dates, local time with no offset. CTL is sent last, so its arrival marks a complete set. v1.3 said 05:00 weekdays, quoted comma .csv, MM/DD/YYYY.
   - The work **agrees**
3. Control totals for 2026-01-13 recompute and agree with CTL: EQM 175 rows, hash 974056; MOV 20 rows, hash 6368348; WOR 17 rows, hash 989414. Header rows are not counted. Hashes sum the numeric part of ASSET\_TAG, MOVE\_ID and WO\_NO.
   - The work **agrees**
4. Status crosswalk: DP = IN USE, SB = AVAILABLE, PM, RP and IT = OUT OF SERVICE, QH = HOLD, MS = MISSING. REMOVED is never sent as a code: it is inferred when a unit is absent from the full EQM snapshot, normally after a PU with reason ER or the outgoing side of an SW. A PU with reason RP leaves the premises but stays assigned and stays in EQM. DEPOT becomes OFFSITE-WCE.
   - The work **agrees**
5. Movement crosswalk: DL = INSTALL, PU = REMOVE, TR = MOVE, CN = VOID with REV\_MOVE\_ID as VoidsTransactionID. SW depends on direction: FROM\_LOC DEPOT = INSTALL, TO\_LOC DEPOT = REMOVE. MoveDateTime uses MOVE\_TS, not POSTED\_TS, with the Eastern offset added (-05:00 standard, -04:00 daylight).
   - The work **agrees**
6. Work order rules: key is WO\_NO plus WO\_REV and the highest revision wins. C = COMPLETED, X = CANCELLED, R = OPEN. LaborHours = LABOR\_MIN / 60, a running total that replaces the earlier value. PMOutcome: P and A = PASS, F = FAIL, N = NOT DONE, filled only on a completed PM. Types PM, CM, II, RC = PM, REPAIR, INSPECTION, RECALL. Priorities 1 to 4 = EMERGENCY, URGENT, ROUTINE, SCHEDULED. Retired failure code NFF can still arrive, as on W0057702 rev 1.
   - The work **agrees**
7. Not supplied: AcquisitionCost, WarrantyEnd, RequestedBy. Constants: VendorCode WCE, PMFreqUnit MO. Too long for GRH: MODEL\_DESC (50 sent, 40 allowed; 107 of 175 rows exceed 40 on the sample night) and SW\_VERSION (15 sent, 10 allowed; 7 rows exceed 10). GRH rejects over-length text, so each needs a cut rule or a wider field, raised as an open point.
   - The work **agrees**
8. Only WC004417 and WC007001 appear in EQM, MOV and WOR on 2026-01-13, so the traced example uses one of them. WC004417: PM order W0058211 closed 09:41:18, 35 minutes (0.58 h), PASS; move 318414 from M1-EQRM to M4-ICU at 10:55:03; EQM shows DP at M4-ICU, next PM 2027-01-31. Six units in MOV or WOR are not in that night's EQM (WC002868, WC005719, WC007150, WC007481, WC009398, WC007601), so such rows must be loaded against the existing record and not rejected.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/15868-write-the-nightly-equipment-feed/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/15868-revise-and-validate-the-maintenance/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
