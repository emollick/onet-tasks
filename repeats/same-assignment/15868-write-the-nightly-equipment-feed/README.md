# Write the nightly equipment feed specification

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 15868 of [Logistics Engineers](../../../jobs/13-business-and-finance/13-1081.01-logistics-engineers/README.md)

> **O\*NET task:** Prepare or validate documentation on automated logistics or maintenance-data reporting or management information systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/13-business-and-finance/13-1081.01-logistics-engineers/15868-everyday-write-the-nightly-equipment-feed/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Write a complete replacement interface specification, with field and code mapping, so a hospital can load a medical equipment supplier's nightly data files into its new maintenance system. |
|:---|:---|
| Employer (invented) | Wachusett Clinical Equipment, Worcester, MA |
| To hand over | Interface specification, version 2.0 (Word document) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **19 minutes**, so 98.7% of a person's time is saved (three judges: 19 minutes, 19 minutes, 20 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

Covering note. The graders did not see it.

> Walter,
>
> The v2.0 spec for Greendale is ready. It is one Word document, 29 pages, in the HTM-IT-07 section order, and it replaces v1.3 in full. It describes job version 31 as it runs today. I ran the mapping rules against the files for the 13th. Every row maps, and the control totals agree.
>
> **What Judy will notice**
> - **Two fields don't fit their layouts.**
>   - Software version can be 15 characters and they allow 10. Seven pumps are over on the 13th. I recommend they widen the field, because a cut version number reads as a different version.
>   - Description can be 50 and they allow 40. That affects 107 of the 175 units, and cutting it is safe.
> - **Three fields are marked "not supplied":** acquisition cost, warranty end and requested by. DepotTrak does hold our purchase cost, but the data dictionary says it is not released to clients. The spec says only that we don't release unit cost.
> - **Released units just disappear from the equipment file.** Their loader has to mark them as removed, and the spec gives the rule.
> - **Go-live needs action now.** Our feed has no history, so movements for units that have already left would fail in an empty CMMS. I recommend they keep every nightly set from now on and load them in order before March 2.
>
> There are eight open points for Greendale, each with a recommendation. Most need an answer by January 26, when Hassan starts.
>
> **Please have Igor confirm before it goes out**
> 1. On a night with no rows, does the control file show a hash total of 0? The spec tells Hassan to accept 0 or empty.
> 2. Is the first resend of a night that was missed completely named `_R1`? I read the job file that way.
> 3. Can a GRH-owned unit drop out of the feed because its contract ended or it went out on a swap? The spec tells Greendale to check these by hand and not mark them removed.
>
> **Other points**
> - The 10% row-count drop that stops a load is my suggestion, and the spec labels it that way.
> - Richard and Timothy are gone from the document. Support goes to the feeds desk, with Igor named as owner.
> - We have no phone or e-mail for Hassan, so I ask for them in the open points.
> - The document is dated January 14. Change the date if you issue it later; it appears in the footer, document control, the revision history and the file name.
>
> Omar
>
> Files are in /work/output:
> - WCE-IS-GRH_v2.0_2026-01-14.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The specification is complete, and its counts and examples match the real files. But the programmer builds from it alone, and one loading rule would leave false equipment moves in the hospital's records after a missed night.
  - Change the loading rules so a cancellation arriving before the move it cancels is held and retried, not rejected, and correct the claim that late nights load safely. (15 minutes)
  - Correct the note on finding when a unit reached its present location, so that cancelled moves and their cancellation rows are left out. (4 minutes)
- **19 minutes** (counts). The specification is complete, follows the hospital's standard and matches the real files. But the programmer builds from it alone, and one loading rule would leave false moves in the records after a missed night.
  - Change the loading rules so a cancellation that arrives before the move it cancels is held and retried, not rejected, wherever the checks and resend steps cover it. (15 minutes)
  - Correct the note on finding when a unit reached its present location: cancelled moves must be left out before taking the latest move. (4 minutes)
- **20 minutes**. The specification is complete, follows the hospital's required order and matches the real files. But the programmer will build from it alone, and two instructions would put false moves or wrong dates in equipment histories. Both are quick corrections.
  - Change the loading rules so a cancellation arriving before the move it cancels is held and retried, not rejected, and correct the claim that late nights load safely. (15 minutes)
  - Correct the note on finding when a unit reached its present location: cancelled moves and the cancellation entries themselves must be left out. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec says a missed night can safely be loaded after a later one. If the later night cancels a move from the missed night, the cancellation is rejected for good and the false move stays in the history. It should be held and retried. *(reasoning or advice)*
2. The spec says the latest movement time gives the date a unit reached its present location. That is wrong when the latest move was cancelled: WC004959 would show January 13, 2026 instead of November 13, 2025. Cancelled moves must be left out. *(fact or figure)*

The verdict: A complete, accurate replacement spec: layouts, codes, mappings, totals and the worked example all match the source files. Its weak spot is cancelled moves: after a missed night the loading rules can leave a false move in the history, and one date shortcut is wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Maps every import field and code, spells out the multi-field rules, and gives checked expected totals the programmer can test the loader against. | Maps every import field and code with exact rules, then gives worked examples and expected totals the programmer can test the loader against. | Maps every hospital field and code with explicit rules, real rows and expected test counts, so the loader can be built without guessing. |
| What holds it back | Its claim that a missed night can safely be loaded late is wrong: a cancellation could be permanently rejected, leaving a false move in history. | Its rule for loading a missed night late permanently rejects some cancellations, leaving false moves in the equipment's location history. | Loading a missed night after a later one can permanently drop a cancellation, leaving a false move in the history, though the spec calls this safe. |
| Why this grade | It follows the hospital's required contents fully, and the counts I checked match the real files. The two confirmed errors affect uncommon situations and are quick to fix. Most professionals would leave more for the programmer to guess. | A programmer could build from this document alone: every field, code and awkward case is covered, and the counts I checked match the files. The two errors affect uncommon cancelled-move cases and need only small corrections. | It follows the hospital's required contents in full, its figures match the live files, and it flags what won't fit. The two errors affect uncommon recovery and history cases, not the nightly load. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed row counts and hash totals for EQM, MOV and WOR: 175/974056, 20/6368348, 17/989414, all agree with the document and CTL
- Compared every sample row and header line quoted in the document with the production files: all match character for character
- Checked all record layouts (position, name, max length, required/conditional) against the job file and data dictionary: correct
- Checked every code table, retired code and location against the dictionary: complete and correct
- Checked all Appendix A fields, crosswalks and length conflicts: all covered; 107 descriptions over 40, 7 software versions over 10, 15 descriptions still distinct at 40
- Recomputed the section 9.3 expected counts (status, owner, device type, transaction type, work order type, priority, outcome): all agree
- Checked section 10 changes and dates against the change log, and the 1.3-to-2.0 position map: correct, other-client changes left out
- Walked the load and resend rules through a missed night loaded after a later night: a reversal is lost
- Tested the section 8.7 statement on LOC\_DATE against the MOV and EQM rows: fails for a reversed move
- Rendered all 29 pages: header, footer, page numbers, section order and tables are in order; Nichols and Simmons no longer appear

Inspector 2:

- Recomputed the CTL row counts and hash totals from the January 13 files (175/974056, 20/6368348, 17/989414): all match the document
- Checked every quoted header and sample row against the production files: all exact
- Checked the four record layouts (position, name, length, format) against job file v31: they match
- Checked all code sets and locations against the data dictionary: complete, with NFF and IU marked retired
- Checked the Appendix A mapping field by field, including not-supplied fields and the two that do not fit (Description, SoftwareRev): complete and correct
- Recounted the section 9.3 expected totals and the 107 long descriptions, 7 long software versions, 5 movements and 1 work order with no EQM row: all match
- Checked the WC004417 trace and the section 9.2 harder rows, including labor hours and UTC offsets: correct
- Checked the change list, effective dates and old-to-new field positions against the change log and v1.3: correct
- Rendered the document: 29 pages, contents page numbers match, section order follows HTM-IT-07, number/version/date/page on every page, no Nichols or Simmons left
- Walked the load and resend rules through a missed night followed by a reversal: the cancelled move ends up un-voided
- Compared the LOC\_DATE substitute in section 8.7 with WC004959: it gives the wrong date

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
