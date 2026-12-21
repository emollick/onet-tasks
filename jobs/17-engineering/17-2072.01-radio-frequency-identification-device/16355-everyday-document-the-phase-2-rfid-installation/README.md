# Document the Phase 2 RFID installation

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › everyday assignment for O\*NET task 16355

> **O\*NET task:** Document equipment or process details of radio frequency identification device (RFID) technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the as-built record for a newly installed RFID linen tracking system and add its equipment to the plant's maintenance register. |
|:---|:---|
| Employer (invented) | Trinity Basin Healthcare Linen Service, Dallas, TX |
| To hand over | As-built record (Word, with connection diagram) and updated equipment register (Excel) |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 20) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Leticia Cruz, RFID Systems Specialist  
> **From:** Gerald Duncan, Plant Engineering Manager  
> **Copy:** Mark Peters, Maintenance; Alice Castro, IT  
> **Date:** June 15, 2026  
> **Subject:** As-built record for RFID Phase 2, clean side
>
> Redbird finished the clean side on June 9 and we accepted the system that day. I need the as-built record for it, number RFID-AB-002, Rev 0. Mark's crew takes over first-line support on June 29, and they will work from this document when something fails at night.
>
> Please prepare two files:
>
> 1. The as-built record, in Word (.docx), covering all six read points and the edge controller. Follow ENG-DOC-014 for contents and conventions. Put the connection diagram in the document.
> 2. The RFID equipment register (.xlsx), with the Phase 2 equipment added below the Phase 1 rows. Keep the format as it is, since Mark loads that sheet into the maintenance system. Leave the Phase 1 rows alone.
>
> Document what is in the building. Floyd Vargas's commissioning log, the June 9 reader export, Alice's switch list and plan A-102 Rev C are all current. The March design schedule is what we bought against, and several things changed during the install. Use it only for the section on changes from design. Equipment data and warranty terms are in Redbird's submittal.
>
> You are down as preparer. Mark will check it and I will approve it, so leave our signature lines blank.
>
> I need both files by Monday, June 22.
>
> Gerald Duncan  
> gduncan@trinitybasinlinen.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [A-102\_Clean\_side\_plan\_RevC.pdf](inputs/A-102_Clean_side_plan_RevC.pdf) · PDF, 5 KB
- [Commissioning\_log\_26-0417.docx](inputs/Commissioning_log_26-0417.docx) · Word document, 42 KB
- [ENG-DOC-014\_As-built\_records.docx](inputs/ENG-DOC-014_As-built_records.docx) · Word document, 38 KB
- [Equipment\_data\_26-0417.pdf](inputs/Equipment_data_26-0417.pdf) · PDF, 6 KB
- [RFID\_Phase2\_design\_schedule\_Rev1.xlsx](inputs/RFID_Phase2_design_schedule_Rev1.xlsx) · Excel workbook, 10 KB
- [RFID\_equipment\_register.xlsx](inputs/RFID_equipment_register.xlsx) · Excel workbook, 9 KB
- [SW-IDF2\_port\_list\_2026-06-09.csv](inputs/SW-IDF2_port_list_2026-06-09.csv) · CSV table, 1 KB
- [reader\_config\_export\_2026-06-09.json](inputs/reader_config_export_2026-06-09.json) · JSON data, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RFID-AB-002\_Rev0\_As-built\_RFID\_Phase2.docx](output/RFID-AB-002_Rev0_As-built_RFID_Phase2.docx) · Word document, 906 KB
- [RFID\_equipment\_register.xlsx](output/RFID_equipment_register.xlsx) · Excel workbook, 15 KB

RFID-AB-002\_Rev0\_As-built\_RFID\_Phase2.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RFID-AB-002_Rev0_As-built_RFID_Phase2.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RFID-AB-002_Rev0_As-built_RFID_Phase2.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Gerald,
>
> The as-built record and the updated equipment register are ready for Mark to check. All six read points passed acceptance, and all 18 antennas are inside the FCC limits. The record is 13 pages, with the connection diagram on page 4. The register has 60 new Phase 2 rows (29 to 88), and the Phase 1 rows are unchanged.
>
> **Know before June 29**
> - **Door 7 cables:** ANT-24-3 and ANT-24-4 are at 29.9 dBm against a 30.0 dBm limit. A shorter cable or a different type there could put them over, so Mark's crew should replace those cables like for like. I noted this in both files.
> - **Door 7 east post:** the upper antenna is on port 3 and the lower is on port 4, the reverse of the other two portals. It was left that way on purpose, and the record and diagram show it as wired.
>
> **Gaps to close**
>
> No source gives these, so the record lists the first four as not recorded:
> 1. Who holds the reader MQTT passwords and the Fleet Manager login? I think Alice would know. Without them, a replacement reader can't be set up at night.
> 2. For EDGE-02, what circuit feeds it, what are its gateway and time server, where is its configuration backed up, and how does it connect to the linen system? (Alice)
> 3. Which side holds each photo-eye, and which holds its reflector? (Mark)
> 4. What are the four enclosure serial numbers? They are blank in Floyd's log.
> 5. Did Floyd mean to leave RDR-23 without a receive threshold? The other three four-port readers are set to -72 dBm. I recorded it as exported.
> 6. Where is the 10 ft cable bought for the deleted repair bench antenna? It isn't in the log, so it has no register row.
>
> **Assumptions**
> - I dated the record 2026-06-22, your due date. All signature and date lines are blank, including mine.
> - Where the log gives no separate install date for a part, I used the day its read point was installed.
> - I listed Redbird as maker of the shield panel, with the 12-month term for fabricated items.
> - The spare antenna (SPR-001) has no install date. Mark should confirm that his system accepts a blank there.
> - On the register's Notes sheet, I changed only the "Last change" line.
>
> Leticia
>
> Files are in output/:
> - RFID-AB-002_Rev0_As-built_RFID_Phase2.docx
> - RFID_equipment_register.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both files match the installer's log, settings export and switch list, and gaps are stated openly. The one wrong sentence about cable type errs on the safe side: technicians would still fit the same cable.
- **Nothing** (counts). Equipment, settings, wiring and power figures match the site records, and gaps are stated openly. The one wrong sentence, on swapping cable types at Door 7, errs on the safe side: crews would still fit the right cable.
- **Nothing**. Serial numbers, connections, settings and power figures match the source files, and gaps are openly listed. The one wrong remark, about swapping cable types at Door 7, errs on the safe side: crews would still fit the same cable.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Section 6 says changing the cable type at Door 7 pushes the antennas over the legal power limit. That is true only for ports 1 and 2. On ports 3 and 4, the other cable type loses more signal, so power drops to about 28.6 dBm. *(reasoning or advice)*

The verdict: A complete, accurate as-built record and register: serial numbers, connections, settings, power figures, tag decoding and warranty dates all match the source files, and gaps are openly listed. The one flaw is an overbroad warning about changing cable type at Door 7.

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
| What it does best | It records what was actually installed, catches the swapped Door 7 antennas, and openly lists what nobody recorded at acceptance. | It records what was actually installed, including the swapped Door 7 antennas, the replaced reader and late setting changes, consistently across diagram, tables and register. | It records what was actually installed, including the swapped Door 7 antennas, and every serial, port and setting I checked matches the source files. |
| What holds it back | One warning in section 6 overstates the effect of changing cable type at Door 7, which is untrue for ports 3 and 4. | The Door 7 cable note says any change of cable type breaks the power limit, which is untrue for two of the four ports. | One power note overstates the effect of changing cable type at Door 7; it is wrong for ports 3 and 4, though harmlessly cautious. |
| Why this grade | A night technician could replace any part from this record. All required sections are there, the one-page diagram is clear, the register keeps its format, and the only slip is harmless and errs toward caution. | Every required section is there, figures match the site records, and all design changes are explained. It openly lists what nobody recorded. A night technician could replace parts from it. The one slip errs on the safe side. | A night technician could replace any part from this record. It follows the plant standard, has a clear one-page wiring diagram, lists unknowns openly, and the register loads unchanged. The only slip found is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Serial numbers, wiring, settings and power figures match the source files. The record gives each cable's exact type and length, and warns about all four Door 7 cables. Remaining slips would not change a repair, and unknowns are openly listed.
- **Nothing** (the middle answer). Parts, settings and wiring match the installer's records, and unknowns are listed openly. Each cable's exact type and length is given, and the record warns about all four Door 7 cables, so the small slips mislead nobody.
- **Nothing**. Equipment, settings, power figures and design changes match the installer's records, and unknowns are openly listed. The record itself warns about all four Door 7 cables. The remaining slips would not lead a technician to a wrong repair.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add a "keep this cable type and length" note to Door 7's two west cable rows in the register, and reword the cover message's warning to cover all four cables.
- **10 minutes** (counts). Add a "keep the same cable type and length" note to Door 7's two west cables in the register, and extend the cover message's warning to all four Door 7 cables.
- **10 minutes**. Add a "keep the same cable type and length" note to Door 7's two west cables in the register, and reword the cover message's warning to cover all four cables.

### Confirmed mistakes

Mistakes that matter:

1. The register and cover message warn about like-for-like replacement only for Door 7's two east cables. The two west cables need it too: fitting the job's other cable type there would push power to 30.2 dBm, over the 30.0 legal limit. *(missing)*

Slips that would do no harm:

1. The record says changing cable type at Door 7 puts the antennas over the legal power limit. That holds for ports 1 and 2. On ports 3 and 4, the job's other cable type would weaken the signal instead. *(reasoning or advice)*
2. The baseline section credits the drop in stray reads at Door 8 to tilt, power and session changes. The installer's log credits only tilt and power; the session change fixed a separate problem with tags on parked carts. *(fact or figure)*
3. The connection diagram draws a dashed line linking the linen system through the core switch, though the record says how that link is made is unknown. The dashed green line is also missing from the diagram's key. *(fact or figure)*

The verdict: A thorough, accurate record and register: equipment, settings, power figures, tag decoding and design changes all match the source files, and gaps are openly listed. The main fault is that the Door 7 cable warning omits two of the four cables in the register and message.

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
| What it does best | It records what was actually installed, in the plant's required format, with correct power calculations and an honest list of what no source gives. | It merges conflicting sources into one accurate record of what was installed, including the swapped Door 7 wiring, and openly lists what nobody recorded. | It records every part, port, setting and serial as actually installed, and openly lists what no source document gives. |
| What holds it back | The register and message warn about like-for-like cable replacement only for Door 7's east cables, though the west pair also needs it. | The register and message warn about like-for-like cable replacement only for Door 7's east cables, though the west cables carry the same legal-power risk. | The register and message warn about like-for-like cable replacement only for Door 7's east cables, though the west cables need it too. |
| Why this grade | Every required section is there, conflicting sources are sorted out correctly, and a night technician could replace parts from it. The incomplete cable warning matters, but the record itself covers all four Door 7 cables. | A night technician could replace almost any part from this record. Serials, settings and power figures match the sources, and gaps are flagged. The incomplete cable warning matters, but the record's power section partly covers it. | A night technician could replace almost any part from this record. It caught the late installation changes and flagged real gaps. The incomplete cable warning matters, but the record's power section does cover all four Door 7 cables. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Register rows 29 to 88 checked against the log, reader export, switch list and submittal: 60 rows; IDs, serials, MACs, IPs, ports, circuits, install dates and warranty ends all match.
- Register Phase 1 rows compared cell by cell with the input: unchanged. Columns, date format, list validation and filter are kept, and only the 'Last change' line on Notes differs.
- Radiated power recalculated (900 MHz loss x length + 0.2 dB, linear gain): the loss, antenna power and EIRP figures agree to one decimal, and all 18 antennas are inside the limits.
- Cable length limits for RP-24 recalculated: 33.3 ft of LMR-400 and 10.5 ft of LMR-240, consistent with 'about 34' and 'about 11'. The cable type statement does not hold for ports 3 and 4.
- Three sample EPCs decoded in code: asset types 10010, 20110 and 30010 and serials 48213, 130457 and 7702 are right. Bit fields and the 38-bit filter mask are right.
- Bays read from plan A-102 Rev C: E2, G3, H4, G5, H5, F2, J1, and panels in J3 and J5, all correct.
- Connection diagram checked line by line: switch ports, jacks, antennas by port (including the Door 7 swap), cables, GPI and GPO are correct and legible.
- Reader settings in section 5 compared with the JSON export: power, thresholds, session, mode, triggers, debounce, dedupe, topics and firmware all match.
- Section 9 compared with design schedule Rev 1: the 13 changes listed cover the differences found, with the right reasons and dates.
- Acceptance read rates recalculated: all correct.
- ENG-DOC-014 contents list checked: all nine sections are present, signature lines are blank and no passwords are included.
- All 13 page images viewed: no overlaps, cut-off text or wrong contents page numbers.

Inspector 2:

- Recalculated cable loss, antenna power and EIRP for all 18 antennas: every figure in section 6 is right and all are inside the limits
- Decoded the three sample EPCs as GRAI-96: fields, binary, serial numbers and tag URI are right
- Compared network, I/O, power, protocol, filter, trigger, firmware and output settings with the June 9 export and switch list: all match
- Checked serials, positions, heights, tilts, cables and circuits against the as-left log, including the swapped E antennas at Door 7: all match
- Checked bays against plan A-102 Rev C: all right
- Compared the design schedule with the as-left state: all differences are in section 9
- Compared register rows 1 to 28 cell by cell with the original: values and formats unchanged
- Checked the 60 new register rows for IDs, install dates, warranty ends, the spare and the rejected reader note: right
- Recalculated acceptance read rates: right
- Viewed all 13 record pages and the diagram: legible, and port-to-device links match the sources
- Tested the cable substitution warnings at RP-24: incomplete in the register and message, and partly wrong in section 6

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Register gains 60 Phase 2 rows below 27 unchanged Phase 1 rows: 1 EDGE, 6 RDR, 4 ENC, 18 ANT, 18 CBL, 7 PE, 4 SL, 1 SHD, and SPR-001 (CA-9025C s/n C25-41830, Spare, stores shelf C-14). The rejected reader N4-260879 gets no row, only a note on RDR-24 (N4-261309, installed 2026-05-28).
   - The work **agrees**
2. Radiated power = Tx from export, minus (length x 900 MHz loss + 0.2 dB), plus 5.5 dBi panel or -8.0 dBi pad. 21-1: loss 0.7 dB, at antenna 17.3 dBm, EIRP 9.3 dBm; 22-1: loss 0.8 dB, at antenna 23.2 dBm, EIRP 28.7 dBm; 22-2: loss 0.8 dB, at antenna 23.2 dBm, EIRP 28.7 dBm; 22-3: loss 1.1 dB, at antenna 22.9 dBm, EIRP 28.4 dBm; 22-4: loss 1.1 dB, at antenna 21.4 dBm, EIRP 26.9 dBm; 23-1: loss 1.3 dB, at antenna 28.7 dBm, EIRP 34.2 dBm; 23-2: loss 1.3 dB, at antenna 28.7 dBm, EIRP 34.2 dBm; 23-3: loss 1.4 dB, at antenna 28.6 dBm, EIRP 34.1 dBm; 23-4: loss 1.4 dB, at antenna 28.6 dBm, EIRP 34.1 dBm; 24-1: loss 1.3 dB, at antenna 29.7 dBm, EIRP 35.2 dBm; 24-2: loss 1.3 dB, at antenna 29.7 dBm, EIRP 35.2 dBm; 24-3: loss 1.6 dB, at antenna 29.9 dBm, EIRP 35.4 dBm; 24-4: loss 1.6 dB, at antenna 29.9 dBm, EIRP 35.4 dBm; 25-1: loss 1.3 dB, at antenna 28.7 dBm, EIRP 34.2 dBm; 25-2: loss 1.3 dB, at antenna 28.7 dBm, EIRP 34.2 dBm; 25-3: loss 1.8 dB, at antenna 25.2 dBm, EIRP 30.7 dBm; 25-4: loss 1.8 dB, at antenna 25.2 dBm, EIRP 30.7 dBm; 26-1: loss 0.7 dB, at antenna 19.3 dBm, EIRP 11.3 dBm. All within 30.0 dBm at the antenna and 36.0 dBm EIRP; highest is 35.4 dBm at ANT-24-3 and ANT-24-4.
   - The work **agrees**
3. Network as installed: VLAN 46, RDR-21 to RDR-26 at 10.20.46.21 to .26, EDGE-02 at 10.20.46.10. SW-IDF2 ports: RDR-21 p9, RDR-26 p10, EDGE-02 p12, RDR-22 p14, RDR-23 p15, RDR-24 p17 (not 16), RDR-25 p18. Firmware 4.2.1 on the four NR-440s, 2.8.0 on the two NR-210s.
   - The work **agrees**
4. Changes from design, each with its reason in the log: RDR-21 on switch PoE, not an injector; ANT-26-2 omitted and port 2 capped; RP-23 ports 3 and 4 now LMR-400 30 ft (was LMR-240 25 ft); RDR-24 replaced before acceptance; RP-24 port 3 is E upper and port 4 E lower; RP-25 ports 3 and 4 cable 40 ft (was 35); PE-22-A at 20 in (was 6) with 2.5 s hold (was 1.5); ANT-22-4 at 22.5 dBm (was 24.0); Door 8 W 30.0 dBm (was 31.0), E 27.0 (was 31.5), E upper tilt 30 deg (was 15); Doors 7 and 8 on session S2 (was S1); SHD-25 added; VLAN 46 in place of 40; NR-440 firmware 4.2.1 in place of 4.1.3.
   - The work **agrees**
5. Tag data: GRAI-96, header 0x33 (8 bits), filter 0 (3), partition 5 (3), company prefix 0861427 (24), asset type (20), serial (38). Samples decode to 33143493CC09C6800000BC55 = asset type 10010, serial 48213; 33143493CC13A3800001FD99 = asset type 20110, serial 130457; 33143493CC1D4E8000001E16 = asset type 30010, serial 7702. The reader filter (pointer 32, length 38, mask 33143493CC) matches header, filter, partition and company prefix, so only the plant's own tags report. RDR-21 has no filter.
   - The work **agrees**
6. Baseline read rates on 9 June: RP-21 100.00%, RP-22 99.90%, RP-23 99.80%, RP-24 99.73%, RP-25 99.63%, RP-26 100.00%; zero strays; contract figure 99.5%.
   - The work **agrees**
7. Warranty ends, from acceptance 2026-06-09: readers 2028-06-09; photo-eyes and EDGE-02 2029-06-09; antennas, spare, cables, enclosures, stack lights and shield 2027-06-09.
   - The work **agrees**
8. Locations from A-102: RP-21 bay E2, RP-26 F2, RP-22 G3, RP-23 H4, RP-24 G5, RP-25 H5, IDF-2 J1. Breakers: ENC-22 LP-2C ckt 11, ENC-23 LP-2C ckt 13, ENC-24 LP-2D ckt 4, ENC-25 LP-2D ckt 6.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
