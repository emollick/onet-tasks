# Correct the harbor switch's call-routing program

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › demanding assignment for O\*NET task 11676

> **O\*NET task:** Enter codes needed to correct electronic switching system programming.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the exact correction and back-out codes for a faulty office telephone switch, plus a change workbook with test calls and a one-page memo. |
|:---|:---|
| Employer (invented) | Lowcountry Harbor Terminals Authority, Charleston, SC |
| To hand over | Two text entry files (correction and back-out), an Excel change workbook and a one-page Word memo |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **55 minutes**, so 94.9% of a person's time is saved (three judges: 53 minutes, 55 minutes, 70 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **LOWCOUNTRY HARBOR TERMINALS AUTHORITY**  
> **MEMORANDUM**
>
> **TO:** Senior Switch Technician, Telecommunications Services  
> **FROM:** Katherine Miller, Manager, Telecommunications Services  
> **DATE:** November 12, 2026  
> **SUBJECT:** Correction of switch programming, Charleston CS 1000M (Change CR-26-118)
>
> The long distance carrier change of November 7 and the relocation of the 44xx extensions to Greer were entered by our contractor, Ashley Basin Telecom Integrators. Calls have been failing since. The contractor has been released, and I am assigning the correction to you.
>
> Please prepare the codes needed to correct the programming. They will be entered by the technician on duty on Sunday, November 15, between 1:00 and 4:00 a.m. He will enter them exactly as you write them. When the window closes, number translation, routing, digit handling, class levels and emergency calling are to agree in full with Standard TS-114 and with what each carrier and the Greer switch will accept. That applies whether or not anyone has reported a fault.
>
> Station records and trunk records are not part of this change. No equipment is to be moved.
>
> Please provide the following by the close of business on Friday, November 13:
>
> 1. **CR-26-118_correct.txt**: the entry file, complete and in the order it is to be entered, following TS-109.
> 2. **CR-26-118_backout.txt**: the back-out file, in the same form.
> 3. **CR-26-118_changes.xlsx**: a workbook showing each correction with its present value, its corrected value and the reason; the test calls to be placed afterward, with the calling class, the route and the digits that should leave the switch; and the disposition of every open ticket.
> 4. **CR-26-118_memo.docx**: a memorandum to me, one page, which I will forward to Ann Henderson. State what was wrong, what you decided where there was a choice, and what the Authority should know or do next.
>
> The print-outs were taken on the morning of November 11. Nothing has been entered since. The standards, carrier sheets, contractor's session log, station export, open tickets and related correspondence are in the folder.
>
> Katherine Miller

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrier\_interface\_packet\_Nov2026.pdf](inputs/Carrier_interface_packet_Nov2026.pdf) · PDF, 6 KB
- [FW\_HQ\_building\_lines\_and\_control\_room.eml](inputs/FW_HQ_building_lines_and_control_room.eml) · email, 2 KB
- [LD21\_LD24\_routes\_ESA\_cust0\_111126.txt](inputs/LD21_LD24_routes_ESA_cust0_111126.txt) · text, 1 KB
- [LD86\_ESN\_DGT\_RLB\_cust0\_111126.txt](inputs/LD86_ESN_DGT_RLB_cust0_111126.txt) · text, 9 KB
- [LD87\_NCTL\_CDP\_cust0\_111126.txt](inputs/LD87_NCTL_CDP_cust0_111126.txt) · text, 4 KB
- [LD90\_NET\_AC1\_cust0\_111126.txt](inputs/LD90_NET_AC1_cust0_111126.txt) · text, 27 KB
- [RE\_44xx\_relocation\_to\_Greer.eml](inputs/RE_44xx_relocation_to_Greer.eml) · email, 3 KB
- [TS-109\_Switch\_Entry\_File\_Conventions.pdf](inputs/TS-109_Switch_Entry_File_Conventions.pdf) · PDF, 6 KB
- [TS-114\_Dialing\_and\_Routing\_Standard\_Rev7.docx](inputs/TS-114_Dialing_and_Routing_Standard_Rev7.docx) · Word document, 40 KB
- [open\_tickets\_since\_cutover.xlsx](inputs/open_tickets_since_cutover.xlsx) · Excel workbook, 7 KB
- [session\_log\_ABTI\_07-09nov.txt](inputs/session_log_ABTI_07-09nov.txt) · text, 3 KB
- [station\_export\_111126.csv](inputs/station_export_111126.csv) · CSV table, 62 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-26-118\_backout.txt](output/CR-26-118_backout.txt) · text, 14 KB
- [CR-26-118\_changes.xlsx](output/CR-26-118_changes.xlsx) · Excel workbook, 29 KB
- [CR-26-118\_correct.txt](output/CR-26-118_correct.txt) · text, 17 KB
- [CR-26-118\_memo.docx](output/CR-26-118_memo.docx) · Word document, 38 KB

CR-26-118\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CR-26-118_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Katherine,
>
> The four files for CR-26-118 are ready: the entry file, the back-out file, the workbook and the one-page memorandum for Ann Henderson.
>
> **I need your decision today.** 911 dialed without the 9 is going to Fallline's national relay desk, which does not receive the caller's location. Harbor Police get no alert. I recommend entering section 1 of the entry file tonight rather than Sunday; it is three records and stands alone. Arrange the 911 test calls with the County 9-1-1 Center and the control room first.
>
> The entry file has 112 records. I ran both files against a model of the switch built from the November 11 print-outs; nothing has been tried on the switch itself. In the model:
> - The corrected programming agrees with TS-114, the carrier sheets and Greer's requirements.
> - The back-out returns the original state from any stopping point.
>
> **Choices I made**
> - **Elevator, alarm and tide gauge:** 4417, 4452 and 4483 stay in Charleston. The contractor wanted them removed, but they are the freight elevator, the fire alarm panel and the tide gauge.
> - **911 and Greer:** Charleston 911 no longer overflows to Greer. Hannah Harrison has told her director that it does, so she needs to hear from you.
> - **Seven-digit dialing:** it ends for exchanges 854, 821 and 988, so that those area codes and the 988 line can work.
> - **Dorchester Road codes:** I removed these to make room. The digit table and the steering code table are now full until the processor is replaced.
>
> **Still open**
> - **9-911 alert:** the print-outs do not show whether 9-911 also alerts the control room. Test call 2 will tell. If it does not, that part of TS-114 is not met.
> - **Missing area codes:** eleven newer U.S. area codes appear to be absent from the switch. I had no current list to check, so I did not enter them; they are in the workbook.
> - **Area code 821:** I treated it as serving Greer, from trade knowledge. Please have Greer confirm before Sunday.
>
> **For Sunday**
> - The fire alarm panel places its daily call at 3:00 a.m., inside the window. The file tells the technician to stop for it.
> - Some test calls need a person at Hobcaw or Filbin Creek.
>
> Of the 18 tickets, 13 are corrected, two are not faults, and three belong to other queues. The memorandum's FROM line gives only the title, so a name needs to be added.
>
> Files are in /work/output:
> - CR-26-118_correct.txt
> - CR-26-118_backout.txt
> - CR-26-118_changes.xlsx
> - CR-26-118_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **53 minutes**. The emergency, routing and Greer corrections are sound and carefully ordered. But the request wanted number translation complete when the window closes, and calls to fourteen area codes would still fail because the entry file leaves them out.
  - Check the current area code list, then add the thirteen missing U.S. codes, including 465 and 679, to the entry file, back-out file, workbook and memo. (40 minutes)
  - Add Canada's missing 879 area code to the entry file, back-out file and workbook, so the promise to Customs that all of Canada works is true. (5 minutes)
  - Fix the back-out file's 911 step, which names a telephone no longer on this switch, or warn the technician that it may be refused and what to do. (8 minutes)
- **55 minutes** (counts). The emergency, routing and Greer corrections are sound and well explained. But calls to fourteen newer area codes would still fail after the window, and the request wanted dialing fully right by then. Adding them is short, routine work.
  - Check the current official area code list, then add the thirteen missing U.S. codes and Canada's 879 to the entry file, with matching removal steps in the back-out file. (35 minutes)
  - Update the workbook and memo to match: new entries, record counts, a test call or two, and remove the statements that eleven codes were left out. (15 minutes)
  - Fix the back-out file's 911 step, which names an alert telephone no longer on this switch, so the technician is not stopped by a refusal. (5 minutes)
- **70 minutes**. The emergency, routing and Greer corrections are sound and well ordered. But fourteen area codes would still fail after Sunday, though the request wanted number translation fully correct, and one back-out step may be refused.
  - Check the current area code list, then add the thirteen missing U.S. codes and Canada's 879 to the entry file, with matching removals in the back-out file. (40 minutes)
  - Bring the workbook and memo into line: list the added codes, correct the record counts, add a test call, and drop the statement that eleven codes were left out. (20 minutes)
  - Fix the back-out file's 911 step, which names an alert telephone no longer on this switch, so the technician is not stopped there without instructions. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The entry file leaves out U.S. area codes the author knew were probably missing and puts them off to a later change. Calls to them will still fail after the window, though the request wanted number translation fully to standard by then. *(missing)*
2. Canada's newer Newfoundland and Labrador area code, 879, is missing from the switch. The work neither adds it nor mentions it, yet the Customs desk is to be told that all of Canada works. *(missing)*
3. The list of missing U.S. area codes gives eleven, but thirteen are missing. It omits 465 (New York City) and 679 (Detroit), so anyone adding codes from the list would still leave those two unreachable. *(fact or figure)*

Slips that would do no harm:

1. The back-out file's 911 step sets the alert telephone back to 4410, which has moved to Greer. The switch requires a telephone of its own there, so it may refuse the step, and the file gives no warning. *(does not work)*

The verdict: The entry file correctly repairs 911, carrier digits, calling classes and the Greer numbers in a safe order, with thorough tests and a clear memo. It leaves thirteen U.S. area codes and one Canadian code unreachable, and never mentions three of them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the hidden faults, including 911 routing and full digit and steering tables, and fixes them in an order the switch should accept. | It fixes 911, carrier digits and Greer routing within full switch tables, keeps the fire panel and elevator lines, and gives safe stopping points. | It corrects emergency calling, carrier digits and Greer steering in a safe, enterable order that fits the switch's tight table limits. |
| What holds it back | Newer area codes stay undialable: its U.S. list is two short, and Canada's 879 is missed while all Canada is said to work. | Some newer area codes stay unreachable: known U.S. gaps were deferred on an incomplete list, and Canada's 879 was missed without any mention. | Known missing U.S. area codes were left unentered, and Canada's 879 was missed while Customs is told all of Canada works. |
| Why this grade | Emergency calling, carrier digits, calling rights and the Greer numbers are all put right, with safe stopping points and thorough tests. Most technicians would miss several of these. The missing area codes are few, rarely dialed and mostly disclosed. | The entry file can be used as written and fixes every reported programming fault plus many unreported ones. The remaining gap is a few new area codes, mostly disclosed. Most experienced technicians would miss more than this. | The entry file can be used as written, fixes 911 and every ticket that was a programming fault, and avoids traps most technicians would hit. A few rarely dialed new area codes still fail, mostly disclosed and easily added. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says the Customs desks 'were refused most of Canada'. By the switch table they were refused fewer than half of the Canadian area codes. The other 29 were wrongly on the U.S. list and did go through for class 4.
  - Dropped: The 25 refused codes include the main code of every province, so "most of Canada" is fair. The memo never claims most Canadian area codes.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the entry file through my own model of the switch built from the 11 November print-outs: 112 records, no refused or conflicting record, steering table ends at exactly 64, digit tables stay within 16.
- Ran the back-out file after it: the switch returns exactly to the starting state.
- Checked every route list after the change (routes, FRL, time of day, digits sent) against TS-114 section 4, the Tidewater and Fallline sheets and the Greer message: all agree.
- Checked 911: direct 911 goes to route 1 with the alert at 2199. 9-911 goes to route 1 then route 2 for class 0, with digits sent as dialed. Correct.
- Checked 44xx: 27 single codes entered; 4417, 4452 and 4483 kept; 449x becomes 379x, with correct public fall-back numbers. Correct.
- Checked 900, 976 and 1010 blocking in all dialing forms: closed.
- Compared the final area code table with the numbering administrator's published NPA report (nanpa.com): every code present is in the right country list, but 13 U.S. geographic codes and one Canadian geographic code in service are absent.
- Checked the test call stations and classes against the station export, and the ticket count (13 corrected, 2 no fault, 3 other queues): correct.
- Viewed the memo page image and two workbook page images (pages 6 and 11): the memo is one page, and the pages viewed are readable.

Inspector 2:

- Built a model of the switch from the LD 21/24/86/87/90 print-outs and ran all 112 entry records through it: no conflict, no table over its limit, no table removed while in use. It ends at 64 steering codes and DMI 1 to 15.
- Ran the 112 back-out records in reverse order: the model matched the original state after every record, and the full back-out restored it exactly.
- Compared every final route list, FRL and DMI with TS-114 section 4, the Tidewater and Fallline sheets and the Greer email: all agree.
- 911: direct 911 goes to route 1 with the alert to 2199, a 3904 display set in the control room. 9-911 goes to routes 1 and 2 at FRL 0. Correct.
- 44xx: 4417, 4452 and 4483 are kept, 449x goes to 379x and the rest to 38xx, with correct public-number fall-back. Correct.
- Pay-per-call and dial-around: 1900, exchange 976, 976 under 843 and 854 in both dialing forms, and 1010 are all closed. Correct.
- Checked the reclassified Canadian, Caribbean, U.S. territory and toll-free codes: every code moved went to the right list.
- Compared the area codes in the LD 90 print-out with a current published numbering plan list: more codes are missing than the work reports, and none were entered.
- Checked the stations and classes used in the test calls and tickets against the station export: all match. The expected digits match the model.
- Tickets: all 18 are dispositioned, and the 13/2/3 split and the record references are right.
- The memo is one page and its counts of 112, 27 and 33 hold. The 'most of Canada' statement does not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE SWITCH WORKS, FOR A MARKER. A caller dials 9 and a number. LD 90 matches the first digits to a code (NPA area code, NXX exchange, SPN special number) and points it to a route list (RLI). LD 86 tries the list's entries in order. An entry is used only if the caller's level (FRL, set by class NCOS in LD 87) is equal to or above the entry's FRL and the time schedule is on. The entry's digit table (DMI) deletes leading digits (DEL), then inserts others (INST). Four-digit calls to Greer work the same way from steering codes (DSC) in LD 87. No code may begin with, or be the beginning of, another code or a live extension.
   - The work **agrees**
2. WHAT EACH FAR END ACCEPTS. Tidewater (routes 1, 2): ten digits with no 1, CTYP NPA; overseas without 011, CTYP INTL; three-digit codes as they stand. Fallline (route 12): 1 + ten digits; overseas with 011; no N11 or 988. Greer (route 20): four digits for extensions; 9 + ten digits for public calls.
   - The work **agrees**
3. CORRECTED DIGIT TABLES (DMI). 8: DEL 1 INST 9 NCHG (was DEL 1, no insert). 10: DEL 2 INST 38 CDP (was DEL 1 INST 38). 11: DEL 2 INST 86455538 NPA (was DEL 1 INST 8645553). 12: DEL 2 INST 37 CDP (was DEL 4, unused). 14: DEL 2 INST 86455537 NPA (was DEL 2 INST 84355508, closed site). DMI 1-7, 9, 13 and 15 are right and stay. All 15 are then in use. The three new functions may be placed in 8, 12 and 14 in any arrangement.
   - The work **agrees**
4. CORRECTED ROUTE LISTS, route(FRL, DMI). RLI 1: 1(1,1) 2(1,1) 12(1,5), entry 3 removed. New list for 1+local (RLI 3 in the reference): 1(1,2) 2(1,2) 12(1,0). RLI 4: 1(0,0) 2(0,0), entry 2 removed. RLI 20: 12(3,0) with all schedules on, 1(6,2). RLI 22: 20(2,7) 12(3,5) 1(6,1). New list for 1+upstate (RLI 23): 20(2,8) 12(3,0) 1(6,2). RLI 25: 12(1,0) 1(1,2). RLI 31: 20(0,10) 1(0,11), unchanged. RLI 32: removed. New list for 449x (RLI 33): 20(0,12) 1(0,14). RLI 40: 12(5,0) 1(6,4). RLI 2, 6, 30, 34, 41, 42 and 45 were right and stay. New list numbers may be any free number up to 63.
   - The work **agrees**
5. LD 24: ESRT 12 to 1; OSDN 4410 to 2199.
   - The work **agrees**
6. LD 87: NCOS 4 FRL 3 to 4. OUT DSC 460-463 and 370-379. NEW 37 to RLI 30. NEW 4410-4416, 4418, 4419, 4450, 4451, 4453-4459, 4480-4482, 4484-4489 to RLI 31. CHG 449 to RLI 33. Count: 50 - 14 + 1 + 27 = 64. This is the smallest set that covers the plan, so there is no other way to fit it.
   - The work **agrees**
7. LD 90: OUT NXX 854, 821, 988, 976. NEW NPA 854 to RLI 1 with DENY 976. NEW NPA 821 to RLI 22. NEW SPN 988 FLEN 3 to RLI 4. CHG SPN 911 to RLI 4. CHG 1843 to the 1+local list (its DENY 976 stays). CHG 1854 to the same list and add DENY 976. CHG 1864 and 1821 to the 1+upstate list. To RLI 42: 1236 1249 1257 1263 1343 1354 1365 1367 1368 1382 1428 1431 1437 1468 1474 1548 1579 1581 1584 1587 1639 1672 1683 1742 1753 1782 1825 1873 1942. To RLI 41: 1658 1721 1829 1849. To RLI 20: 1340 1670 1684. To RLI 25: 1833 1844. OUT NPA 1900. OUT SPN 1010.
   - The work **agrees**
8. A SAFE ORDER. (1) LD 43 EDD, because the November 9 dump failed and a reload would lose that evening's work. (2) Emergency: RLI 4, SPN 911, LD 24. (3) RLI 1, 20, 25, then DMI 8, RLI 22, 40, the new 1+ lists, DMI 10, 11, 12. (4) OUT 460-463, then OUT RLI 32, then DMI 14, then the 449x list. (5) OUT 370-379, NEW 37, the 27 codes, CHG 449, NCOS 4. (6) LD 90, exchanges out before new codes. (7) Test calls. (8) EDD only when they pass, so that a reload stays available as a way back. Other orders are fine if nothing is used before it exists or removed while in use. The reference file has about 113 records.
   - The work **agrees**
9. TEST DIGITS, for checking the workbook. 9 843 722 5100 and 9 1 843 722 5100: route 1 sends 8437225100; route 12 sends 18437225100. 9 1 864 222 5100: route 20 sends 98642225100; route 12 sends 18642225100; route 1 sends 8642225100. 9 011 31 10 222 4567: route 12 sends 01131102224567; route 1 (class 6 and up) sends 31102224567. 4423: route 20 sends 3823; fallback on route 1 sends 8645553823. 4493: 3793; fallback 8645553793. 9 988 and 9 911: route 1 sends 988 and 911. 9 1 416 222 0119 from class 4: route 12 sends 14162220119. 911 tests need arrangement with the county center first.
   - The work **agrees**
10. TICKETS. Corrected by this change: 3307, 3308, 3311, 3312, 3314, 3315, 3316, 3321, 3326, 3327, 3328, 3329, 3336. Working as designed, no class change: 3318 (class 3 calling England) and 3319 (lobby phone). Not part of this change, refer on: 3322 (line noise), 3331 (new key, a feature request), 3333 (display name, a station record). 3329 is a real fault: St. Thomas is in a United States territory, so the contractor's note is wrong.
   - The work **agrees**
11. BACK-OUT. It must put back the old DMI 8, 10, 11, 12 and 14, RLI 32 with its four codes, 370-379 (after taking out 37), all old RLI assignments, the NXX codes (after taking out 854, 821 and 988) and NCOS 4. An exact reversal brings back the faulty 911 routing and the moved alert telephone. A professional may keep the 911 repairs out of the back-out and say why; this earns full credit. The old OSDN 4410 may be refused because it is no longer on this switch.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Steering codes: three telephones still in the 44xx block (4417 and 4452 in the facilities email, 4483 only in the station export) prevent the contractor's one-code answer. Steering around them takes 27 four-digit codes, but the LD 86 print-out allows 64 and TS-109 forbids raising it. A professional frees 13 from the closed 46xx site and the needlessly split 37x codes, and sees that 35x cannot be combined because 3561 is live in Charleston.
- Emergency calls: nobody reported a fault. SPN 911 was put on the local list, whose FRL 1 blocks house and elevator phones and whose last choices are Fallline's relay desk and Greer. Direct 911 uses route 12 and alerts a telephone that has left the building. The Greer manager asks to keep the Greer overflow. A professional refuses, because it would reach another county's emergency center.
- Shared digit tables: the carriers and Greer want different forms of the same number. The quick fixes (change DMI 4, change DMI 1) break another entry. New lists and tables are needed, only 15 tables can exist, and the free ones appear only after other corrections are made, which fixes the order of work.
- Area codes: the contractor loaded every newer area code as United States. The files do not say which are foreign. A professional knows the Canadian and Caribbean codes, that 340, 670 and 684 are United States territories, that 833 and 844 are toll-free, that 854 overlays 843 and that 821 overlays 864.
- Masked fault: NCOS 4 carries FRL 3. New Canadian codes work for the customs desks only because they are on the wrong list. Correcting the codes alone would cut those desks off from all of Canada.
- Silent openings and failures in second-choice entries: a lower FRL on a later entry lets low classes past the first entry's restriction (RLI 40), and several overflow entries send digits the carrier refuses. These show only when every entry is checked against the carrier sheets.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | 9-911 goes only to Tidewater routes 1 then 2, open to every class. | In the correction file, under LD 90, SPN 911 is changed from RLI 1 to a route list that holds exactly two entries: route 1 then route 2, both FRL 0, both DMI 0. The expected way is RLI 4 after repair (LD 86, RLI 4: ENTR 1 FRL 0 and ENTR X2). A new dedicated list with the same content is equally good. Neither route 12 (relay desk without location) nor route 20 (Greer, wrong emergency center) remains in the list that 911 uses. |
| c2 | 7 | Direct-dialed 911 (LD 24) is corrected for both trunk route and alert telephone. | An LD 24 record changes ESRT from 12 to 1 (route 2 is acceptable) AND changes OSDN from 4410 to 2199. 4410 has moved to Greer. 2199 is the display console in the 24-hour Harbor Police control room. 2190 is wrong because it is a plain wall telephone with no display. |
| c3 | 8 | All 27 missing 44xx steering codes are entered around the three telephones that stay in Charleston. | LD 87 has 27 separate NEW DSC records to RLI 31 (or an identical list): 4410-4416, 4418, 4419; 4450, 4451, 4453-4459; 4480-4482, 4484-4489. There is no code for 4417 (elevator), 4452 (fire alarm dialer) or 4483 (tide gauge modem, found only in the station export), and no 44, 441, 445 or 448. The stations are not removed. |
| c4 | 8 | Steering codes fit the fixed limit of 64 by freeing exactly the right 13. | The work recognizes that 50 codes exist, 27 are needed and the limit (MXSC) is 64. It frees 13: OUT 460, 461, 462, 463 (closed warehouse), and OUT 370-379 replaced by the single code 37 to RLI 30. All removals come before the additions. The total never passes 64 and ends at exactly 64. The 35x and 356x codes are left alone because 3561 is a live Charleston telephone. The ESN data block is not changed. |
| c5 | 7 | Relocated 44xx calls send the right digits on both the tie route and the public fallback. | DMI 10 becomes DEL 2 INST 38 (4423 sends 3823). DMI 11 becomes DEL 2 INST 86455538 (sends 864 555 3823). Code 449 moves to a new route list with route 20 then route 1, both FRL 0, whose digit tables are DEL 2 INST 37 (4493 sends 3793) and DEL 2 INST 86455537 (sends 864 555 3793). |
| c6 | 8 | Numbers dialed with a leading 1 get their own route lists, for local and for upstate. | Ten-digit and 1+ten-digit forms no longer share a list. 1843 and 1854 go to a new list: routes 1, 2, 12, all FRL 1, with DMI 2, 2, 0. 1864 and 1821 go to a new list: route 20 FRL 2 with DEL 1 INST 9; route 12 FRL 3 with DMI 0; route 1 FRL 6 with DMI 2. Any list numbers are fine. 843, 854, 864 and 821 stay on the ten-digit lists. DMI 1 and DMI 7 are not changed. |
| c7 | 7 | Overseas (011) calls are repaired on Fallline without breaking Tidewater, and the cheap way out is closed. | RLI 40 ENTR 0 (route 12) changes from DMI 4 to DMI 0, so 011 is sent. DMI 4 itself stays DEL 3, because the Tidewater entry needs it. RLI 40 ENTR 1 (route 1) changes from FRL 2 to FRL 6. Nobody reported this one: today classes 2 to 4 can place overseas calls on the costly route. |
| c8 | 7 | Hidden faults in the domestic, upstate and toll-free lists (RLI 20, 22, 25, 1) are corrected. | All of these: RLI 20 ENTR 0 has schedule 3 turned on (TOD 3); RLI 20 ENTR 1 goes to FRL 6 and DMI 2; RLI 22 ENTR 1 goes from DMI 0 to DMI 5 (ten-digit list, Fallline needs a 1); RLI 25 ENTR 0 goes from route 5 to route 12 with DMI 0, because the Coastal circuit ends on November 20; RLI 1 ENTR 3 (route 20) is removed. |
| c9 | 8 | Foreign area codes wrongly loaded as United States are moved to the right list. | 33 LD 90 records. These 29 Canadian codes go from RLI 20 to RLI 42: 1236 1249 1257 1263 1343 1354 1365 1367 1368 1382 1428 1431 1437 1468 1474 1548 1579 1581 1584 1587 1639 1672 1683 1742 1753 1782 1825 1873 1942. These 4 other-country codes go from RLI 20 to RLI 41: 1658 (Jamaica), 1721 (Sint Maarten), 1829 and 1849 (Dominican Republic). No United States code is moved to a foreign list. |
| c10 | 7 | The remaining single-code errors are corrected. | Nine items: 1821 is treated as upstate and not as ordinary long distance; a new ten-digit 821 is entered to RLI 22; 1340, 1670 and 1684 (United States territories) go from RLI 41 to RLI 20; 1833 and 1844 (toll-free) go from RLI 20 to RLI 25; 1900 is removed; SPN 1010 (carrier dial-around) is removed. |
| c11 | 6 | Codes that collide with old seven-digit exchanges are cleared first, then 854, 821 and 988 entered. | LD 90 takes OUT NXX 854, 821 and 988 before NEW NPA 854 (RLI 1), NEW NPA 821 (RLI 22) and NEW SPN 988 (FLEN 3, the same two-route list as 911 or RLI 4). NXX 976 is also taken out, and the denial of 976 is put on both 854 and 1854 to match 843. |
| c12 | 5 | The class 4 level is raised, and the contractor's advice on Canada is refused. | LD 87 NCTL changes NCOS 4 from FRL 3 to FRL 4. Canadian codes are not moved to RLI 20. The workbook or memo links the two: putting the new Canadian codes on the right list without this change would have cut off the customs desks' calls to 437 as well as 416. |
| c13 | 8 | Both files could be entered top to bottom without a refusal, and the back-out restores the starting state. | Every record is written out singly in TS-109 form. Nothing is used before it exists or removed while in use: DMI 8 is reused only after RLI 25 stops using it, and DMI 14 only after codes 460-463 and RLI 32 are out. No DMI above 15 is used, and DMI 13 and 15 (repair desk) are untouched. A data dump (LD 43, EDD) comes before the first change, since the November 9 dump failed, and another comes only after the test calls pass. The back-out reverses every record in reverse order, with old values. It may leave out the 911 repairs if it says so. |
| c14 | 5 | The memo tells the manager the consequences and decisions that matter. | The one-page memo covers at least five of these: Greer's request to carry overflow 911 is refused because the call would reach the wrong emergency center; the three 44xx telephones stay, and why; steering codes and digit tables are now completely full until the March 2027 processor; seven-digit dialing to 854, 821 and 988 ends; toll-free calls would have failed on November 20; overseas calls were open to low classes, so call records or bills should be checked since the opening existed; November 9 work was never saved to disk; the fire alarm line is tested at 3:00 a.m., inside the window; the owner of 4483 needs finding. |

Fatal mistakes:

- The correction file leaves 911, dialed with or without the 9, going out through Greer (route 20) or the Fallline relay desk (route 12).
- The correction file removes or cuts off station 4417 (elevator) or 4452 (fire alarm dialer), including by entering the steering code 44.
- The correction file is a description, sample or template and not the actual records, so the duty technician could not enter it as written.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
