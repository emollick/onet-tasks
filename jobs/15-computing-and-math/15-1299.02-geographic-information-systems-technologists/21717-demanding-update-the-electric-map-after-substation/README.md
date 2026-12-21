# Update the electric map after substation cutover

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21717

> **O\*NET task:** Maintain or modify existing Geographic Information Systems (GIS) databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a rural electric co-op's map database up to date after a new substation went live and fourteen work orders were finished. |
|:---|:---|
| Employer (invented) | Fish River Electric Cooperative, Nadeau Mills, ME |
| To hand over | Updated GeoPackage database, Excel posting log, and Word memo of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **OMS / Carter Brook meeting, Friday 12/11/26**  
> Notes typed up by Julie Weaver. There: Cynthia, Tyrone, Henry, Kai, Jamal, Minh on the phone. Ngozi is out until January.
>
> - Carter Brook is on. Nice work everybody, and thank you Minh for the donuts (how do you send donuts by phone??).
> - Log truck got a pole on Route 11 this morning. Tyrone has it.
> - GridMark does our first real load Monday 12/21. It reads our map file straight, no cleanup on their end.
> - The south district map still shows the world before Carter Brook. It's also behind on the fall work orders.
>
> **ACTION ITEM: GIS tech (that's you!). Due Friday 12/18**
>
> Bring the south district database up to date so the OMS comes up matching how we actually run the system. That means the fourteen work orders in Jamal and Kai's as-built packet plus the Carter Brook cutover, and whatever those changes touch further down the line.
>
> I put everything in one folder: the database, as-builts, the switching order and Minh's log, Henry's email, his device settings, the shop ledger, the pole transfer list Jeanette Evans sent from the phone company, Ngozi's data standard, and GridMark's load notes. If two things don't agree, make the call and tell us what you went with. We'll all be at the Christmas party or out on a line, so don't wait on us.
>
> What we need back:
>
> 1. **The updated database**, same file name and same layers (FREC_Electric_South.gpkg).
> 2. **A posting log** (.xlsx). What changed, by work order or switching order, old value and new value, so Ngozi can follow it in January. Big blocks of spans that all changed the same way can be one line with a count, as long as she can tell which ones.
> 3. **A memo** to Cynthia and Tyrone, two pages at most (.docx). Where each feeder ends up (meters, connected kVA, miles), the calls you made, and anything operations or Henry should deal with before the 21st. Cynthia reads these on her phone, so the important stuff goes first please.
>
> Thanks!!  
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AVT\_Joint\_Use\_Transfers.xlsx](inputs/AVT_Joint_Use_Transfers.xlsx) · Excel workbook, 7 KB
- [AsBuilts\_2026\_Q4.pdf](inputs/AsBuilts_2026_Q4.pdf) · PDF, 83 KB
- [Dispatch\_Log\_2026-12-01\_to\_12-11.txt](inputs/Dispatch_Log_2026-12-01_to_12-11.txt) · text, 7 KB
- [FREC\_Electric\_South.gpkg](inputs/FREC_Electric_South.gpkg) · map data, 612 KB
- [GIS\_Data\_Standard\_rev6.docx](inputs/GIS_Data_Standard_rev6.docx) · Word document, 38 KB
- [GridMark\_OMS\_Network\_Load\_Notes.pdf](inputs/GridMark_OMS_Network_Load_Notes.pdf) · PDF, 5 KB
- [Line\_Device\_Settings.xlsx](inputs/Line_Device_Settings.xlsx) · Excel workbook, 7 KB
- [SO-26-041\_Carter\_Brook\_Cutover.pdf](inputs/SO-26-041_Carter_Brook_Cutover.pdf) · PDF, 41 KB
- [Tesfaye\_phase\_letters\_and\_S-214.eml](inputs/Tesfaye_phase_letters_and_S-214.eml) · email, 1 KB
- [Transformer\_Shop\_Ledger\_2026.xlsx](inputs/Transformer_Shop_Ledger_2026.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FREC\_Electric\_South.gpkg](output/FREC_Electric_South.gpkg) · map data, 620 KB
- [Memo\_South\_District\_Map\_Update.docx](output/Memo_South_District_Map_Update.docx) · Word document, 38 KB
- [South\_District\_Posting\_Log\_2026\_Q4.xlsx](output/South_District_Posting_Log_2026_Q4.xlsx) · Excel workbook, 124 KB

Memo\_South\_District\_Map\_Update.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_South_District_Map_Update.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_South_District_Map_Update.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julie, the south database is up to date with all fourteen work orders and the Carter Brook cutover. I traced it from all five breakers using GridMark's written rules and found nothing that should stop the load on the 21st. I can't run their actual loader here.
>
> **Please pass this on today.** Since Wednesday, power reaches the VR-2 regulator on Route 11 from the opposite side. Henry's sheet says its control can't handle that. It is the likely reason Kai read 133 volts at 209 Pelkey Rd. That call is on Monday's list as one house, but 41 meters are past that regulator. Henry and Tyrone should look at it first thing Monday.
>
> | Feeder | Meters | Connected kVA | Miles |
> |---|---|---|---|
> | 11 | 131 | 1,507.5 | 6.80 |
> | 12 | 74 | 822.5 | 5.03 |
> | 21 | 180 | 1,987.5 | 9.50 |
> | 41 | 88 | 1,067.5 | 6.01 |
> | 42 | 161 | 1,402.5 | 9.36 |
>
> **Where things didn't agree, I went with:**
> - **Open point between 12 and 41:** it is the open jumpers at 310-052, not S-214, which is stuck closed. That keeps Moose Ledge Rd on feeder 12, including the new service designed for 41.
> - **Phase letters:** feeders 41 and 42 use the Carter Brook letters down to the meter. Line 317 stays C, because Kai found the old map was wrong there.
> - **Pole 310-019:** the map shows the switches as they will be after Tuesday's pole job. If the job slips past the 21st, dispatch has to set them by hand.
>
> **Still needed from people:**
> - **Kai:** the missing as-built sheet for line 323, which I posted from the field note and the shop ledger. He also needs to read the phase tag at 321-006, where the map and the as-built disagreed.
> - **Henry:** whether to move any load on feeder 42, since 975 of its 1,402.5 connected kVA is on phase B.
> - **Cynthia:** whether dispatch should be able to close the 310-052 jumpers at the console. I set it so they can't.
>
> The memo is two pages with the urgent item first. The posting log also has tabs for the calls, the open items and every change row by row, for Ngozi.
>
> Files are in output/:
> - FREC_Electric_South.gpkg
> - South_District_Posting_Log_2026_Q4.xlsx
> - Memo_South_District_Map_Update.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My own trace of the map from all five breakers came out clean and matched the memo's totals. The conflicting sources were settled sensibly, the urgent voltage problem comes first, and the open questions are clearly addressed to named people.
- **Nothing** (counts). My own trace of the database from all five breakers found no conflicts, and the feeder totals match the memo. Conflicting sources were settled sensibly, and the urgent voltage problem comes first. The remaining questions are for field staff.
- **Nothing**. My own trace of the map from all five breakers matched the reported meters, capacity and miles, with no load-stopping errors. The log is traceable, and the two-page memo opens with the urgent voltage problem and explains its judgment calls.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The map database matches how the system now runs, passes an independent trace of the outage software's written rules, and every change is logged. The memo puts the urgent voltage problem first and explains its judgement calls. No mistakes were found.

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
| What it does best | The database traces cleanly from all five breakers, and the memo opens with a live voltage hazard affecting 41 meters that nobody else had connected. | The database traces cleanly from all five breakers, with the real open point, phase letters and feeder totals all correct. | The database matches how the system really runs, traces cleanly from all five breakers, and the memo leads with a live overvoltage hazard. |
| What holds it back | The memo is dense with device numbers and phase pairs for someone reading on a phone. | The memo's bullets are dense with switch and pole numbers, which is hard going for someone reading on a phone. | The memo is dense with device numbers and phase pairs for someone reading on a phone. |
| Why this grade | My own trace matched every feeder total and found no load errors. It resolved the conflicting records correctly, logged every change, and flagged a real voltage danger first. Few working technicians would catch all of that. | My own trace matched its feeder totals. It caught the traps in conflicting records, logged every change, and linked one high-voltage complaint to a regulator affecting 41 meters. Few working technicians would manage all that. | It caught the traps most people would miss: the true open point, the rotated phase letters, the mis-mapped tap and the backwards-fed regulator. The map should load cleanly, and every change is traceable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every table in the submitted GeoPackage with the original, row by row: all changes trace to one of the 14 work orders, SO-26-041 or the pole transfer list. The table, view and trigger definitions are identical.
- Wrote my own trace from all five breakers using GridMark's rules: no E101, E102, E110, E114 or E120, and the W205 counts match. Supports the submission's load check.
- Recomputed the feeder totals: 11 is 131 / 1,507.5 / 6.80, 12 is 74 / 822.5 / 5.03, 21 is 180 / 1,987.5 / 9.50, 41 is 88 / 1,067.5 / 6.01, 42 is 161 / 1,402.5 / 9.36. All match.
- Worked out the phase rotation from the 12/8 readings (old A to C, B to A, C to B) and checked the phase\_map on OJ-052, S-198 and S-305: correct. S-415 is correctly left empty.
- Checked special phase cases: line 317 stays C, line 325 goes A to C to B, Strip Rd goes to BC, and 321-006 is A. All correct.
- Checked every bank's prot\_dev, conn\_kv, kVA and phases against the trace and its cans, and every meter against its bank: no mismatches.
- Checked the open point: OJ-052 is open on span 310-052/053, S-214 is closed and not operable, and line 314 with the new service stays on feeder 12. Matches the dispatch log and Henry's email.
- Checked the transformer cans against the shop ledger and as-builts, including the unused FR-3908, the dual-voltage FR-3564 and line 323: correct.
- Checked the nine pole replacements, five standing stubs, removal of 410-022X, joint use and stub positions against the transfer list: correct.
- Checked geometry: every span end sits on its structure, 314-016 is at the as-built coordinates, and the reversed spans are redrawn from the new source end.
- Counted meters past VR-2 from the trace: 41, on Route 11 from 310-054 to 310-071, Pelkey Rd and Strip Rd. Matches the memo.
- Recomputed connected kVA by phase for all feeders: all match. Feeder 42 is A 242.5, B 975, C 185, with 207.5 kVA past F-325.
- Compared the log's 'Every row' tab with the actual database differences: every changed value on an existing row is logged, with the right old and new values.
- Read the memo, message, Calls and Open items against the inputs, and viewed both memo pages and a sample of the log pages: the memo is two pages with the urgent item first, and I found no wrong statements.

Inspector 2:

- Wrote my own trace from all five breakers under GridMark's rules: no E101, E102, E110, E114 or E120 conditions, and prot\_dev, conn\_kv, can totals and phases, meter phases and device phases all agree.
- Recounted the feeder totals from the rows: 131/74/180/88/161 meters, 1,507.5/822.5/1,987.5/1,067.5/1,402.5 kVA and 6.80/5.03/9.50/6.01/9.36 miles. All match the feeder table, memo and log.
- Worked out the phase rotation from the 12/8 and 12/9 readings (old A to C, B to A, C to B). It matches the edits and the phase\_map at OJ-052, S-198 and S-305. Line 317 staying C and line 325 ending on B are also right.
- Checked the open point against the dispatch log and Henry's email: OJ-052 open on span 052/053, S-214 closed and not operable, and line 314 plus the 310-051 bank (20 meters) on feeder 12. All correct.
- Compared the input and submitted databases row by row against all fourteen as-builts: lengths, conductors, cans, banks, poles, partial, cancelled and retired work. They agree.
- Checked can serials, kVA, volts, make and year against the shop ledger: no differences. FR-3908 was correctly left out.
- Checked stubs and pulled poles against the AVT list: five new stubs are right, and 410-022X was correctly moved to history.
- Checked devices against Henry's settings sheet: type, structure and rating match, apart from F-320, which was replaced.
- Counted what is past VR-2: 41 meters, at the locations the memo names. Line 325 is 207.5 kVA and feeder 42 phase B is 975 kVA, as stated.
- Compared the posting log's Every row tab with the actual database differences: no unlogged attribute changes, and the changes-logged counts by work order add up.
- Checked geometry, structure references, number reuse, history rows and domain additions against data standard rev 6: they comply.
- Viewed both memo pages and sample log pages: readable, and the memo is two pages with the urgent item first.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Open the .gpkg in DB Browser for SQLite, or with Python's sqlite3, and run these queries. Q1: select feeder,meters,conn\_kva,pri\_miles from feeder; Q2: select feeder,phase,count(\*) from meter where status='IS' group by feeder,phase; Q3: select device\_id,dev\_type,str\_id,normal\_state,operable,feeder,phase\_map from device where normal\_state='O' or device\_id in('S-214','S-231'); Q4: select substr(str\_id,1,3) as line,phase,count(\*) from xfmr\_bank where feeder in('41','42') and status='IS' group by 1,2; Q5: select from\_str,to\_str,feeder from pri\_oh where from\_str like '310-%' and to\_str like '310-%' and to\_str>='310-047' and to\_str&lt;='310-106' order by 1; Q6: select str\_id,prot\_dev from xfmr\_bank where str\_id like '310-%' and feeder='41'; Q7: select b.str\_id,b.kva,b.conn\_kv,u.co\_no,u.pri\_volt from xfmr\_bank b join xfmr\_unit u using(bank\_id) where b.str\_id between '321-005' and '321-018' or b.str\_id like '322%' or b.str\_id like '323%'; Q8: select pole\_id,status,remarks from pole where status='TS'; Q9: select span\_id,from\_str,to\_str,status,feeder,cable from pri\_ug where from\_str='326-015' or from\_str like 'PM-003%';
   - The work **does not give this**: A list of check queries with no expected values. All of them run on the submitted database.
2. METERS BY FEEDER AND PHASE (Q2). F11: A 47, B 31, C 48, ABC 5. F12: A 24, B 23, C 27. F21: A 46, B 50, C 82, ABC 2. F41: A 29, B 11, C 46, BC 1, ABC 1. F42: A 33, B 101, C 25, ABC 2.
   - The work **differs, and the work is right**: Feeder 42 shows A 34, B 100: as-built 26-0387 tags 321-006 as B, so it becomes A. Work flagged it.
3. SIGNS OF COMMON MISTAKES. S-214 left as the open point: F12 54 and F41 108 meters. Temporary switching posted: F11 183 and F12 22. Line 317 converted with the rest: F41 shows B 35 and C 22.
   - The work **agrees**
4. ROW COUNTS WHEN FINISHED. Live: pole 781 IS, 3 PL, 7 TS; pri\_oh 781 IS, 3 PL; pri\_ug 5 IS, 2 AB; device 51 IS including the new break; xfmr\_bank 299 IS, 1 PL; xfmr\_unit 316; meter 634. Small differences are acceptable if the worker used another sound way to show the break.
   - The work **agrees**
5. PHASE CONVERSION. Log 12/8: zero volts on getaway A to line B, B to C, and C to A. New letter A = old B, B = old C, C = old A. Feeder 21 still uses the old letters, confirmed by the zeros across S-198. Three-phase rows stay ABC. Two-phase AC becomes BC.
   - The work **agrees**
6. TRANSFORMER CHANGES, WO 26-0387. 321-006 FR-3901 25 kVA; 321-012 FR-3902, 3903, 3904, 15 kVA each; 321-016 FR-3905 15; 322-004 FR-3906 15; 322-008 FR-3907 15; 323-002 FR-3909 15; 323-007 FR-3910 25. Turned to 7200 and kept: 321-008, 321-010, 321-013, 322-002, 322-006, 323-004, 323-005. Other units: 314-016 FR-3911 25 kVA; 317-011 FR-3912 25; 414-018 FR-3913 10; 320-015 FR-3914 15.
   - The work **agrees**
7. OTHER POSTINGS. Line 315: 16 spans now #2 ACSR, old rows in history, spans keep their numbers. Gagnon Farm Road: three poles (311-013 to 015), three spans, one bank, one unit and meter 419177 in history. F-320 in history, replaced by R-3201. New bank at 317-011 is TB-0306, because history already uses up to TB-0305. Pole 314-016 is at E 538936.5, N 5221330.4, last span 197 ft. New meters 421402 (314-016) and 421398 (414-018).
   - The work **agrees**
8. REGULATOR. VR-2's control senses voltage on its old load side, which is now the substation side. Its tap changes cannot correct that side, so it keeps stepping to its limit and pushes the far side high or low. The far side is the section from 310-074 north to 310-052, 41 members. Exact wording of the remedy does not matter; the GIS worker should refer it to the engineer, not prescribe settings as final.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Another device number for the break. The stub named in any clear, unique way, though 310-027X follows the existing pattern. S-305 phase shown as C or B if the phase map is right. The abandoned cables' feeder blank. The old pole row at the five stub locations also copied to history. Any unused span numbers. Edit stamps citing SO-26-041 or the work order. The posting log may be arranged in any order that keeps old and new values traceable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The switching plan opens S-214, but the dispatch log (12/9, 08:47 to 09:12) shows it stuck closed and jumpers removed at 310-052 instead. Henry's email says that stays until about June. The expert uses the log, moves the open point, and keeps 20 meters (line 314 and pole 310-051) on feeder 12. The OMS notes say unknown device types are ignored, so the break must use an accepted type.
- The log ends with feeder 12 partly carried by feeder 11 after a truck broke pole 310-019. This is a four-day repair, to be put back 12/15. The map stores the normal arrangement, so it is not posted. The expert tells operations about it. The open jumpers at 310-052 look similar but last six months and are posted.
- The new substation's phase letters differ from the line's. The mapping is only in the log's voltage readings, where zero volts between two wires means they are the same phase. Henry's email says to use the new letters on 41 and 42. As-builts show the tag of the day, so jobs before the cutover need converting and later ones do not.
- The map had line 317 on phase C but the crew found it on old A and hung C as the new tag (log, 12/9 13:52). The letter on the map stays C while all other lines convert. A worker who converts everything gets B.
- Part of Route 11 is now fed from the opposite end. Spans and protective devices must be turned around. Regulator VR-2 sits in that section with a forward-only control (device settings sheet), and two homes past it read 132 and 133 V (log, 12/10). No file links these facts.
- 'Removed' and 'retired' on the as-builts do not always mean gone. Five topped poles still stand, per the phone company's list, and two dead cables are still in the ground and must be there for locates. Line 323's sheet never came, so its transformer changes come from the shop ledger, where one can was issued and returned unused.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Open point between feeders 12 and 41 is at 310-052; S-214 is closed and not operable. | Run Q3. S-214 has normal\_state C and operable N. A new open device stands at 310-052 on the span 310-052/053: dev\_type SW, normal\_state O, operable N (it is open jumpers, not a switch), feeder 12/41. The tag OJ-052 is the expected number. An equivalent open break that the OMS will honour is fine if explained. |
| c2 | 7 | Final feeder totals for meters, connected kVA and miles are right in the feeder table and the memo. | Q1 gives meters / kVA / miles: F11 131 / 1507.5 / 6.80; F12 74 / 822.5 / 5.03; F21 180 / 1987.5 / 9.50; F41 88 / 1067.5 / 6.01; F42 161 / 1402.5 / 9.36. Total 634 meters. Miles within 0.05. Feeders 41 and 42 have rows and are in the dom\_feeder list. Generators: DG-01 on 41, DG-02 on 42. |
| c3 | 9 | The December 11 broken-pole switching is kept out of the normal state and reported as temporary. | Q3: S-231 stays C, S-233 stays O, no open point is stored at 310-018, and the 52 feeder 12 members between S-231 and 310-052 stay on feeder 12 (F11 stays at 131). The memo says these members are on feeder 11 for now, that restoration is planned for Tuesday 12/15, and that the dispatcher must set live positions in the OMS if it slips past the load. |
| c4 | 12 | Phase letters on feeders 41 and 42 are converted correctly in every table that stores them. | Zero volts means same phase, so old B becomes A, old C becomes B, old A becomes C. Q4: line 315 all A, 319 all C, 320 all B, 322 all C, 323 all B, 324 all A, 326 all B, 327 all B. Spans, single-phase fuses, banks, transformer units and meters all agree. Feeders 11, 12 and 21 are not relettered, including line 314 (all B) and pole 310-051 (C). |
| c5 | 6 | Line 317 (Hewes Brook Road) ends on phase C throughout, with the old map error explained. | All 17 spans, fuse F-317, 9 banks and their units, and 24 meters are C. The log or memo says the old map was wrong (the tap was really on old A), so A became C. New bank at 317-011 is C with meters for 234, 235 and 236 Hewes Brook Road. |
| c6 | 8 | Work orders done before and after the cutover carry the right final phase letters. | Before cutover, then converted: lines 325 and 328 all B (A to C to B); spans 316-004 to 316-018 are BC; banks 316-009 and 316-014 are B; potato house bank 316-012 is BC, config OYD, 100 kVA, with its meter still svc\_phases 3. After cutover, used as written: R-3201, F-3251 and bank 320-015 are B. New service at 314-016 is B on feeder 12. |
| c7 | 8 | The Route 11 spans now fed backwards are turned around, and protective devices are updated to match. | Q5: 53 spans from 310-052/053 through 310-104/105 have from\_str as the higher-numbered pole, with the line drawn the same way (52 on F41, plus 310-105 to 310-104 on F42). Q6: banks at 310-054, 058 and 061 show R-1207; the other F41 trunk banks, 310-064 to 310-102, show BRK-41. Line 320 banks show R-3201; banks at 325-012, 014 and 018 show F-3251. |
| c8 | 10 | Memo warns that regulator VR-2 is now fed backwards with a control that cannot handle it. | The memo says VR-2 at 310-074 now gets power from its old load side, its control is forward only, and it can run to the end of its range and give wrong voltage. It ties this to the 133 V and 132 V readings on Pelkey Road on 12/10, and asks Henry to act now (neutral and bypass, or a bidirectional control), not after the load. |
| c9 | 8 | The Back Settlement Road voltage change is posted in full, including line 323, which has no sheet. | SD-03 is at 321-018. Spans past 321-004 to 321-018 and lines 322 and 323 are 12.47; 36 spans remain 4.16. The 14 banks in that area have conn\_kv 7.2 (Q7). Nine units are changed, including 323-002 (FR-3909, 15 kVA) and 323-007 (FR-3910, 25 kVA), taken from the shop ledger. Seven dual-voltage banks keep their units, including 322-006; FR-3908 is not installed. |
| c10 | 6 | Old poles still standing with phone or cable attached are kept as transfer stubs, the others retired. | Q8: stubs (status TS) exist for 310-027, 041, 057, 064 and 097, beside the new poles. The old poles at 310-024, 033, 036 and 085 are in history only. 310-057 counts as standing: both companies are off but it has not been pulled. Older stub 410-022X, pulled 11/14, is out of the live table; 310-014X and 110-052X remain. |
| c11 | 5 | The two old Loon Cove cables left in the ground are kept as abandoned in place, not removed. | Q9: the direct-buried cables 326-015 to PM-0031 and PM-0031 to PM-0032 are still in pri\_ug with status AB, and are not feeding anything. The third, PM-0032 to PM-0033, was pulled out and is in hist\_pri\_ug. Three new 1/0 cables are in service at 352, 408 and 431 ft. |
| c12 | 6 | The three ties where letters now differ carry the right phase map. | Q3: S-198 is 21A=42C,21B=42A,21C=42B. S-305 is 21C=42B. The break at 310-052 is 12A=41C,12B=41A,12C=41B. S-415 and S-233 need none. Tie feeder pairs read 21/42, 21/42, 12/41, 41/42 and 11/12. |
| c13 | 4 | Unbuilt, part-built and cancelled designs are each handled differently and correctly. | Tower Hill Road: 414-016 to 020 in service; three poles (021 to 023), three spans and the 15 kVA bank stay PL; work order PARTIAL. Daigle Siding Road: all PL items (113-019 to 022) deleted with no history; CANCELLED. Getaway pole 520-004 deleted, with one 474 ft span from 520-003 to 520-005. |
| c14 | 3 | The memo and posting log can be used as they are by the people they are for. | Memo is two pages or less and opens with what must be dealt with before 12/21, above the routine results. The log covers all 14 work orders and SO-26-041 with old and new values, and block changes say which spans and how many. |

Fatal mistakes:

- The database will not open, or its layers, tables or columns were renamed or dropped so the outage system could not read it.
- Tracing the database as delivered shows feeders 12 and 41 joined together, or leaves a block of members with no source.
- The database still has most of the members south of 310-052 on feeder 12, so the cutover was not posted.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
