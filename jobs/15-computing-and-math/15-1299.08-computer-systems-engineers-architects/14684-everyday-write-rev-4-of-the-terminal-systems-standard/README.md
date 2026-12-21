# Write Rev 4 of the terminal systems standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14684

> **O\*NET task:** Establish functional or system standards to address operational requirements, quality requirements, and design constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a freight carrier's systems standard for its 64 terminals so it meets new operating requirements within fixed power, security and cost limits, with a sizing workbook behind it. |
|:---|:---|
| Employer (invented) | Seven Mountains Freight System, Inc., Milroy, PA |
| To hand over | Word standard (SIS-014 Rev 4) and Excel sizing workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **50 minutes**, so 97.9% of a person's time is saved (three judges: 50 minutes, 50 minutes, 60 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patrick Li, Director, Infrastructure Engineering <pli@sevenmtnfreight.com>  
> **To:** Ingrid Garcia <igarcia@sevenmtnfreight.com>  
> **Cc:** Arjun Yazzie <ayazzie@sevenmtnfreight.com>  
> **Date:** Monday, March 9, 2026, 7:52 AM  
> **Subject:** FW: Terminal requirements signed, need the new standard
>
> Ingrid,
>
> Yours. Latoya's requirements are below and attached. Rev 3 of SIS-014 can't meet them, so write Rev 4. I need two files by end of day Wednesday, March 18. They go to the Standards Board that Friday.
>
> 1. **SIS-014 Rev 4, Word.** The full standard, ready to approve. Keep Rev 3's sections, clause layout and both appendices, and keep clause numbers where the subject carries over. Add a source column so every clause traces to an OR number, a constraint number, Arjun's data, a waiver or Rev 3.
> 2. **Sizing workbook, Excel.** One row per terminal with its class and its loads, the class values that feed Appendix A, and a reference build for the most demanding terminal in each class, priced against Daniel's ceilings. Live formulas.
>
> Ground rules:
>
> - Any clause we've waived three or more times is a bad clause. Rewrite it so the waivers aren't needed.
> - The February 24 constraints are fixed. So are Arjun's planning numbers.
> - The standard says what a terminal must do. Model numbers stay in the workbook.
>
> Patrick
>
> ---
>
> **From:** Latoya Weber, VP Terminal Operations <lweber@sevenmtnfreight.com>  
> **To:** Patrick Li  
> **Date:** Friday, March 6, 2026, 4:18 PM  
> **Subject:** Terminal requirements signed, need the new standard
>
> Patrick,
>
> Signed requirements attached, plus the updated terminal profile. The regional directors have all agreed to them.
>
> Nicholasville opens September 14 and Facilities wants to order for it in April. I need the new standard approved before then.
>
> Latoya
>
> **Attachments:**  
> Terminal_Operations_requirements_2026.pdf  
> service_center_profile_2026-02.xlsx  
> SIS-014_Rev3_Service_Center_Systems_Standard.docx  
> SIS-014_Rev3_waiver_log.xlsx  
> Rev4_constraints_meeting_2026-02-24.docx  
> network_planning_data_2026-02.xlsx  
> approved_equipment_2026Q1.xlsx  
> terminal_incidents_2025.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Rev4\_constraints\_meeting\_2026-02-24.docx](inputs/Rev4_constraints_meeting_2026-02-24.docx) · Word document, 38 KB
- [SIS-014\_Rev3\_Service\_Center\_Systems\_Standard.docx](inputs/SIS-014_Rev3_Service_Center_Systems_Standard.docx) · Word document, 41 KB
- [SIS-014\_Rev3\_waiver\_log.xlsx](inputs/SIS-014_Rev3_waiver_log.xlsx) · Excel workbook, 7 KB
- [Terminal\_Operations\_requirements\_2026.pdf](inputs/Terminal_Operations_requirements_2026.pdf) · PDF, 4 KB
- [approved\_equipment\_2026Q1.xlsx](inputs/approved_equipment_2026Q1.xlsx) · Excel workbook, 8 KB
- [network\_planning\_data\_2026-02.xlsx](inputs/network_planning_data_2026-02.xlsx) · Excel workbook, 12 KB
- [service\_center\_profile\_2026-02.xlsx](inputs/service_center_profile_2026-02.xlsx) · Excel workbook, 14 KB
- [terminal\_incidents\_2025.csv](inputs/terminal_incidents_2025.csv) · CSV table, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SIS-014\_Rev4\_Service\_Center\_Systems\_Standard.docx](output/SIS-014_Rev4_Service_Center_Systems_Standard.docx) · Word document, 46 KB
- [SIS-014\_Rev4\_Sizing\_Workbook.xlsx](output/SIS-014_Rev4_Sizing_Workbook.xlsx) · Excel workbook, 171 KB

SIS-014\_Rev4\_Service\_Center\_Systems\_Standard.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SIS-014_Rev4_Service_Center_Systems_Standard.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SIS-014_Rev4_Service_Center_Systems_Standard.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished SIS-014 Rev 4 in Word and the sizing workbook in Excel. All 64 terminals come in under Daniel's ceilings, at approved prices that hold until September 30.
>
> | Class | Terminals | Reference terminal | Build | Ceiling | Primary / backup circuit, Mbps |
> |---|---|---|---|---|---|
> | A | 15 | Carlisle | \$135,270 | \$159,500 | 100 / 50 |
> | B | 28 | York | \$61,100 | \$74,000 | 50 / 12 |
> | C | 21 | Clearfield | \$39,930 | \$44,000 | 25 / 6 |
>
> - **Scanning with no circuit:** the dock has to keep scanning for 8 hours, up from 2. That rides out 76 of the 80 circuit outages in 2025.
> - **Waivers:** 4.4, 5.3 and 6.1 each had three or more, 19 in all. I rewrote them so those waivers aren't needed. Clause 7.2 (access point height) has only two, so I left it alone.
> - **Not priced:** fiber optics for the uplinks, because they aren't on the approved list.
>
> **To settle before the Board meets on Friday, March 20**
>
> 1. **Patrick: can 56 terminals be off MPLS by December 31?** The contract ends then, but OR-11 gives terminals until 2029. I added clause 6.6, which moves them to fiber by December 31 whether or not they have been refreshed.
> 2. **Doris: do Bethlehem, Cheektowaga, Milton and Richfield have what Class A needs?** They move up from Class B. They need a second equipment room circuit, 12,000 BTU/h of exhaust and a second cable entry. Their builds would overload a single circuit and the Class B exhaust.
> 3. **Fatima: is the list of traffic allowed between segments right?** S-1 calls for a list but doesn't give one. I drafted it under section 9 from what the devices need.
> 4. **Piotr: can Class C terminals keep one spare dock and one spare yard access point on the shelf?** P-2 doesn't list them, but OR-5 wants a failed one working again within 4 hours. They are in the Class C price. Someone on site also has to be able to reach the mount.
>
> **Nicholasville:** it is Class B with one IDF, and its build is \$55,710 against a \$74,000 ceiling. Test cellular there before ordering, because it needs 12 Mbps. It is one of 25 Class B and C terminals with no test yet.
>
> **My assumptions**
> - The three-month backup circuit test in clause 6.13 is my figure.
> - I took "working week" in OR-7 to mean all hours outside the OR-8 windows.
> - I took "everything waiting" in OR-4 to mean scans and photos. Dimensioner images also clear within the hour if software distribution and camera viewing pause.
>
> The approval line in the standard reads "Pending" until the Board acts.
>
> Files are in /work/output:
> - SIS-014_Rev4_Service_Center_Systems_Standard.docx
> - SIS-014_Rev4_Sizing_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 3 | 1 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The sizing, prices and clauses hold together and the equipment already copes. But one signed operations requirement was narrowed in the standard without saying so, and that should be corrected before the Board approves it.
  - Reword clause 6.11 so freight-measuring camera images must also reach headquarters within 60 minutes of the main circuit returning, and match the workbook note to it. (10 minutes)
- **10 minutes** (counts). The standard and workbook are complete, agree with each other and fit the cost ceilings. One signed Operations requirement is narrowed without the standard saying so, which should be corrected before the Board approves it.
  - Extend the 60-minute deadline in clause 6.11 to freight-measuring camera images, which the workbook already shows is achievable, and correct the matching workbook note. (10 minutes)
- **12 minutes**. The standard and workbook are complete, agree with each other and stay within budget. One signed Operations requirement is only partly written into the standard. The workbook already shows the equipment can meet it, so only wording changes.
  - Extend the 60-minute catch-up rule in clause 6.11 to freight-measuring camera images, as Operations signed for, and match the workbook's note and labels to it. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Operations required everything waiting to reach headquarters within 60 minutes of a circuit returning. The standard applies that limit only to scans and photos, leaving freight-measuring camera images with no deadline. Only a workbook note admits this; the standard should cover them or say so. *(missing)*

Slips that would do no harm:

1. The standard says each clause holds one checkable requirement, but several hold two. Clause 7.3, for example, sets network ports per room and also a site total, so one clause could half pass. Split them or drop the sentence. *(wording)*

The verdict: A thorough, well-sourced standard and live workbook: site classes, circuit sizes, equipment counts and costs all check out against the source files. Its one significant gap is that the 60-minute catch-up deadline after an outage leaves out the measuring-camera images.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every clause traces to a source, and the live workbook tests all 64 terminals for power, heat, runtime, ports and cost ceiling. | Every clause traces to a source, and a live workbook sizes, checks and prices all 64 terminals, not just the three reference builds. | Every clause traces to a source, and the live workbook checks all 64 terminals for power, heat, runtime, ports and cost, not just three. |
| What holds it back | The standard gives freight-measuring camera images no 60-minute delivery deadline, though Operations asked for everything waiting; only a workbook note says so. | The 60-minute catch-up limit covers only scans and photos; freight-camera images have no deadline, and only a workbook note says so. | The 60-minute catch-up limit covers only scans and photos, so dimensioner images have no deadline, and only a workbook note admits it. |
| Why this grade | The board could approve this after a one-line fix to the image deadline. It resolves the repeatedly waived rules, respects the fixed limits, and proves the equipment fits budget at every terminal, which most professionals would not do. | The standard is nearly ready to approve, repeatedly waived rules are properly rewritten, and the figures I checked hold up. The gap on freight-camera images needs a one-line fix, and the workbook shows the circuits can cope. | The standard keeps the old structure, fixes the clauses that kept needing waivers, and is backed by a workbook proving every site fits its limits and budget. The one real gap, image deadlines, is a one-line fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The sizing, pricing and nearly all the clauses are sound and complete. Three clauses need short corrections before approval, because people will order circuits, open network access and test recovery from the exact wording.
  - Make clause 6.6 require the new Appendix A circuit speeds, so the 56 terminals moving to fiber this year do not order lines that are too slow. (10 minutes)
  - Replace the equipment management segment's access to "all segments" with a short list of the connections it really needs, and confirm it with Information Security. (25 minutes)
  - Extend the 60-minute limit in clause 6.11 to freight-measuring images, as Operations required, and correct the matching assumption note in the workbook. (15 minutes)
- **50 minutes** (counts). The sizing, pricing and structure are sound and nearly every requirement is met. But three rules, as written, would allow undersized circuits, leave a security hole and miss a signed operations deadline, so fix them before the Board approves.
  - Change clause 6.6, and its exception in 2.6, so terminals moving to fiber by December 31 must order the new Appendix A speeds, not the old lower ones. (10 minutes)
  - Replace "All segments" for equipment management in the allowed-traffic table with the few specific connections it needs, and confirm the list with Information Security. (25 minutes)
  - Extend the 60-minute catch-up limit in clause 6.11 to freight-measuring images, and correct the matching assumption and check wording in the workbook. (15 minutes)
- **60 minutes**. The standard and workbook are complete, and the sizing and prices hold up. But three clauses would let sites order slow circuits, leave a security gap, or fall short of a signed operations requirement. Each is a short wording fix.
  - Make clause 6.6 require the new Appendix A circuit speeds, so the 56 sites moving to fiber this year do not order lines that are too slow. (15 minutes)
  - Replace the equipment management segment's access to "All segments" with only the specific connections it needs, and agree that list with Information Security. (30 minutes)
  - Extend the 60-minute catch-up limit in clause 6.11 to freight-measuring images, and correct the matching assumption and trace notes in the workbook. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Clause 6.6 orders 56 terminals onto fiber by 31 December 2026 but sets no speed, so the old, lower minimums still apply. A small site could order 10 Mbps when it needs about 24. The clause should require the new Appendix A speeds. *(missing)*
2. The table of allowed network traffic lets the equipment management segment connect to every other segment. Security asked for everything to be blocked unless specifically listed. One compromised switch or battery unit could reach every system on site. *(reasoning or advice)*
3. Operations requires everything waiting after an outage to reach Milroy within 60 minutes. Clause 6.11 applies that limit only to scans and photos, leaving freight-measuring images with no deadline. The workbook shows the images would fit, so the clause should include them. *(reasoning or advice)*

Slips that would do no harm:

1. Clause 6.7 bans using the same carrier for main and backup circuits and cites two sources that never mention carriers. It is a sensible rule, but it is the author's own and should be labeled that way. *(fact or figure)*

The verdict: The terminal classes, sizing and costs are correct, and every terminal fits its budget. Before approval, three clauses need fixing: the fiber move sets no minimum speed, one network access rule is far too open, and the one-hour catch-up limit omits some data.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every clause traces to a source, and a live workbook checks ports, power, heat, runtime and cost at all 64 terminals. | The live workbook sizes and prices all 64 terminals, checks every build against its limits, and feeds class values that match the standard. | All 64 terminals are sized and priced with live formulas, and those results feed short, checkable, sourced clauses that remove the need for repeat waivers. |
| What holds it back | The traffic table lets the management segment reach every other segment, which undercuts Security's deny-unless-listed rule. | A few clauses need tightening: the fiber move sets no speed, management can reach every segment, and dimensioner images have no deadline. | Management equipment may connect to every segment, and the fiber-move clause sets no speed, so two clauses need fixing before approval. |
| Why this grade | Both files are complete, consistent and nearly ready for the Board. Three clauses need short wording fixes, and the message already raises two of those topics. Most professionals would leave more sizing errors and fewer checks. | Both files are complete, traceable and nearly ready for the Board, with sizing deeper than most engineers would produce. Three clauses need short fixes, and the cover message already raises two of those subjects for a decision. | Both files are complete, traceable and nearly ready for the Board, with deeper checking than most engineers would do. Three clauses need short wording fixes; the message already flags two of those areas for confirmation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Class split and Appendix B: rebuilt from the profile using OR-1; 15 A, 28 B, 21 C, and the site codes match.
- Busy-hour primary and backup loads for all terminals: class maxima of 78.1 / 37.6 / 23.8 Mbps primary and 26.9 / 11.95 / 5.25 Mbps backup match.
- Ports (292 / 135 / 68), sessions (203 / 85 / 34), cameras and storage: match.
- OR-3: recalculated from all 80 circuit outages in the log; the 76th is 7.43 h, so 8 hours is right.
- IDF counts and dock-length bands from 235 ft of reach: right.
- Incident and profile sheets compared with the source files: no differences. OR-7 replay rules checked: reasonable.
- Reference builds and Build check (formulas traced, stored values read): quantities, circuit watts, UPS runtime, heat and ceilings hold for all 64 terminals.
- Waiver counts: 5.3 has 8, 6.1 has 6, 4.4 has 5, 7.2 has 2. The total of 19 is right.
- Clauses marked 'Rev 3' alone compared with Rev 3: wording unchanged.
- Message claims (56 on MPLS, 25 with no cellular test, Nicholasville \$55,710): all correct.
- All page images viewed: nothing clipped or overlapping in the standard.
- Clauses 2.6, 6.2 and 6.6 read together for terminals not yet refreshed: gap found on circuit rate.
- Segment table compared with S-1 and the devices listed: one over-broad rule found.

Inspector 2:

- Rebuilt all 64 terminal rows from the profile and planning data (class, IDFs, access points, ports per room, MDF PoE, primary and backup load, sessions): every value matched the workbook
- Recomputed the class maxima that feed Appendix A (100/50/25 Mbps primary, 50/12/6 backup, 292/135/68 ports, 203/85/34 sessions, 71/34/16 cameras, 70/34/16 TB): all match the standard and the workbook
- Incident log: 80 circuit outages, the 76th longest is 7.43 hours, so 8 hours is right and rides out 76 of 80
- Waiver counts: 8 on 5.3, 6 on 6.1 and 5 on 4.4, 19 in all; 7.2 has two. Correct, and the waiver numbers cited in the source column match the log
- Profile, Incidents and Prices sheets compared line by line with the input files: no differences
- Full recalculation in LibreOffice: no cell changed value
- Reference builds for CAR, YRK and CLR, plus NCH, BTH, BUF, MIL, RCH, WTN and BRD: the price, circuit load, runtime, heat and ceiling figures reviewed hold up
- Message figures (56 terminals on MPLS, 25 with no cellular test, Nicholasville \$55,710, costs and ceilings): all correct
- Appendix B lists and the changes from Rev 3: correct, 15/28/21, with Shamokin Dam left out
- Clauses sourced to 'Rev 3' alone compared with the Rev 3 text: unchanged
- Standard checked for model numbers: none found
- Page images of the standard: all readable, with no overlaps
- OR, F, S, P and C items traced to clauses: all covered except part of OR-4

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Class counts: 64 terminals, 15 Class A, 28 Class B, 21 Class C. Class A is 100 or more 2027 doors or any breakbulk (OR-1), and Shamokin Dam is left out (OR-12). Changes from Rev 3: MIL, BUF, BTH and RCH move B to A, WLM moves C to B, MTV moves B to C. New terminals: NCH is B, BTL is C.
   - The work **agrees**
2. Scanning with no circuit: 8 hours for all classes. The 2025 log has 80 circuit (CKT) outages. 76 of 80 (95%) lasted 8 hours or less, but only 75 of 80 (93.75%) lasted 7 hours or less. The 95th percentile is about 7.5 hours.
   - The work **agrees**
3. Primary circuit: A 100, B 50, C 25 Mbps. Peak busy-hour load is 54.7 (CAR), 26.3 (YRK) and 16.7 Mbps (CLR). Divided by 0.70 that is 78.1, 37.6 and 23.8, rounded up to the next rate on offer.
   - The work **agrees**
4. Backup circuit: critical load divided by 0.70 is 26.9 Mbps at A, 12.0 at B and 5.2 at C. Cellular, planned at 14 Mbps, is enough for B and C. Class A needs a second wired circuit of 50 Mbps, by the second building entry (F-5).
   - The work **agrees**
5. Switch ports including 25% spare: A 292, B 135, C 68, from 233, 108 and 54 wired devices at CAR, YRK and CLR. Access points come to 32, 16 and 7 at one per 10 doors, one per 30 seats, and 6, 4 or 2 in the yard.
   - The work **agrees**
6. IDFs follow dock length, not door count: 295 - 60 = 235 ft of reach. IDFs = (dock length - 235) / 470, rounded up, or none at 235 ft or less. CAR needs 3, every Class B needs 1, and Class C needs none except WTN and BRD (one-sided docks), which need 1 each.
   - The work **agrees**
7. Clauses waived three or more times: 5.3 (30 A UPS, 8 waivers), 6.1 (MPLS, 6) and 4.4 (64 to 75 °F, 5). Rewrites: a UPS on a 120 V, 20 A circuit with load at or below 1,920 W; encrypted dedicated internet from any carrier; a room or enclosure held inside the equipment's rated range. Clause 7.2 has only 2 waivers.
   - The work **agrees**
8. The reference builds fit the ceilings. Workable builds, MDF and site-wide equipment only: CAR about \$101,300 against \$110,000, YRK about \$53,000 against \$57,500, CLR about \$40,200 including spares against \$44,000. Each Class A or B IDF is about \$14,100 to \$15,000 against \$16,500. Exact totals vary with switch mix. UPS runtime is 30 minutes without a generator and 10 with one; YRK's MDF load of about 1,480 W needs two battery modules.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
