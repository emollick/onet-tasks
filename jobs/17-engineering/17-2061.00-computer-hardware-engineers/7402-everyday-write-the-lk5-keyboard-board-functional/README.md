# Write the LK5 keyboard board functional specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7402

> **O\*NET task:** Write detailed functional specifications that document the hardware development process and support hardware introduction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the complete hardware functional specification for a trading-terminal keyboard's main board so firmware, test and the contract manufacturer can build from it. |
|:---|:---|
| Employer (invented) | Ashgrove Lorrimer Financial Data, Inc., New York, NY |
| To hand over | Hardware functional specification (Word document) |
| Time a person needs from scratch | **46 hours** (three estimates: 38, 46, 46) |
| Left for a person after the AI | **23 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 23 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HWE-3381** | Project: LK5 Terminal Keyboard | Type: Controlled document | Priority: High  
> **Opened by:** Regina Grant, Director, Terminal Hardware Engineering  
> **Assigned to:** Hardware Engineer, Terminal Hardware  
> **Opened:** Tue, September 8, 2026 | **Due:** Thu, September 17, 2026, 5:00 PM  
> **Watchers:** Maria Hollis, Gloria Hussain
>
> **Write HFS-0512 Rev A, Hardware Functional Specification, LK5-MB main board**
>
> We need the full specification for the LK5 main board as it will be built at DVT. Document Control has to have it before Ravi releases the board files to Talbrook on September 25. Emma's firmware group, Brian's fixture design and Talbrook will all work directly from it, so nobody should have to go back to the PRD or the measurement file to find out what the board does.
>
> Write it to HW-STD-014 Rev F, all sections and appendices, complete and ready to circulate for signature.
>
> Be exact on these:
>
> 1. The power budget for each state, including the backlight limit at USB Default current (decision D5). Firmware will code whatever number you publish.
> 2. The review decisions in DR-0512-03. They are final. Carry them as written.
> 3. Section 10. Brian's email says what he and Talbrook need.
> 4. Traceability. Every PRD requirement accounted for, with an honest status. EVT2 results do not cover what changed for DVT.
>
> Approvers: Ravi Bryant, Emma Stone, Hector Perkins, Brian Washington, Randy Ortiz, Maria Hollis, and me. Gloria Hussain releases. Author is Terminal Hardware Engineering. Date it September 17, 2026, status "For approval".
>
> **Hand over:** one Word file, `HFS-0512_RevA.docx`.
>
> **Attachments**
> - PRD-0512_RevC_LK5_Product_Requirements.pdf
> - HW-STD-014_RevF_Functional_Specifications.pdf
> - DR-0512-03_DVT_Entry_Review_Minutes.docx
> - DD-0512_r4_LK5-MB_Design_Data.xlsx
> - TR-0512-EVT2_Measurements.xlsx
> - MD-0512-03_RevD_LK5-MB_Board_Outline.pdf
> - 2026-09-04_Washington_factory_test_LK5-MB.eml
>
> R. Grant

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-09-04\_Washington\_factory\_test\_LK5-MB.eml](inputs/2026-09-04_Washington_factory_test_LK5-MB.eml) · email, 3 KB
- [DD-0512\_r4\_LK5-MB\_Design\_Data.xlsx](inputs/DD-0512_r4_LK5-MB_Design_Data.xlsx) · Excel workbook, 25 KB
- [DR-0512-03\_DVT\_Entry\_Review\_Minutes.docx](inputs/DR-0512-03_DVT_Entry_Review_Minutes.docx) · Word document, 41 KB
- [HW-STD-014\_RevF\_Functional\_Specifications.pdf](inputs/HW-STD-014_RevF_Functional_Specifications.pdf) · PDF, 63 KB
- [MD-0512-03\_RevD\_LK5-MB\_Board\_Outline.pdf](inputs/MD-0512-03_RevD_LK5-MB_Board_Outline.pdf) · PDF, 7 KB
- [PRD-0512\_RevC\_LK5\_Product\_Requirements.pdf](inputs/PRD-0512_RevC_LK5_Product_Requirements.pdf) · PDF, 134 KB
- [TR-0512-EVT2\_Measurements.xlsx](inputs/TR-0512-EVT2_Measurements.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HFS-0512\_RevA.docx](output/HFS-0512_RevA.docx) · Word document, 640 KB

HFS-0512\_RevA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HFS-0512_RevA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HFS-0512_RevA.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> HFS-0512 Rev A is ready to circulate, but two open items should close before Ravi releases the board files on September 25. It is 39 pages to HW-STD-014 Rev F, with all sections and appendices and the signatures blank.
>
> **Backlight limit at USB Default: 50%**
>
> | State | Budget at 4.50 V | Source limit | Unallocated |
> |---|---|---|---|
> | Before configuration | 66.3 mA | 100 mA | 33.7% |
> | Default, backlight 50% | 470.1 mA | 500 mA | 6.0% |
> | 1.5 A or 3.0 A | 1,416.1 mA | 1,500 mA | 5.6% |
> | Suspend, with 1.0 mA port allowance | 2.21 mA | 2.5 mA | 11.8% |
>
> At 60% only 3.8% is left, below the 5% the standard requires.
>
> **Traceability:** of the 49 requirements, 11 are Met, 22 are Verify at DVT, 11 are Open, 1 is Withdrawn and 4 belong to other documents.
>
> **Needs an answer before September 25**
> - **OI-10, Hector:** the outline drawing adds only the K45 key for UK. Left Shift, # and Enter also sit in different places on a UK layout. If the board has no footprints for them, the 20 UK units cannot be built correctly.
> - **OI-9, Ravi:** at worst tolerance, an overloaded downstream port can push input current to 1,656 mA, while the input eFuse may limit from 1,518 mA. The EVT2 short test passed, but the keyboard load during it was not recorded.
>
> **Other points for approvers**
> - **Speaker current (OI-11, Ravi):** the recorded 92 mA is too low for 0.5 W. A corrected figure could take the 1.5 A budget below the 5% margin. The 50% limit is not affected.
> - **Mute line in suspend:** the new pull-up would use up the suspend margin if the microphone were left unmuted. I require firmware to hold the line muted in suspend and restore the user's setting on resume, which still carries D8.
> - **Section 10:** the fixture limits with ports empty are 66.4 mA before configuration and 1.21 mA in suspend. Brian still needs off-state voltage limits and test-point coordinates from Ravi (OI-12). He also has to set audio and light limits and confirm the S3 list fits in 95 s (OI-15).
> - **Firmware (OI-13, OI-14, Emma):** these cover the test UART after the debug lock, the HID report layout and several undefined behaviors.
>
> **Please confirm**
> 1. Are the owners and dates I proposed for OI-9 to OI-15 acceptable?
> 2. Do the approvers accept the 11 requirements marked "Derived"? No source states them in those words.
> 3. Can Gloria supply the current revisions of MD-0512, MD-0512-07 and SRS-2207? The inputs don't give them.
>
> I checked the layout in LibreOffice, not Word. Update the contents table once in Word before you circulate it.
>
> The file is `output/HFS-0512_RevA.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 23 minutes | 2 | 1 |
| Without it | 55 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The specification is complete, and its power figures, backlight limit and review decisions are sound. But three results are claimed as proven on old boards, which the request warned against, and the factory test section needs small corrections before signature.
  - Change three requirements (signed-only firmware, safe updates, 60 ms current cut) from "Met" to "Verify at DVT", correct the totals, and add the missing repeat test for the current cut. (20 minutes)
  - Complete the list of functions not tested on every board, deciding on wake by an attached device, backlight level after power loss and a normal firmware update. (20 minutes)
  - Give UK boards their own suspend-current limit of about 1.24 mA wherever the single 1.21 mA limit appears, so good boards are not held. (10 minutes)
- **55 minutes** (counts). The power figures, backlight limit, review decisions and wiring data are sound and complete. But three test statuses claim more than was proven, which the request specifically warned against, and the factory test instructions have two gaps.
  - Change three requirements (signed firmware, safe updates, 60 ms current cut) from "Met" to "Verify at DVT", correct the totals, and add a repeat current-cut test to the re-test list. (20 minutes)
  - Sort every function missing from both factory test lists, such as wake by an attached device and backlight restore, into "test every board" or "samples only". (25 minutes)
  - Give UK boards their own suspend-current limit of about 1.24 mA wherever the 1.21 mA limit appears, and adjust the hold instruction to match. (10 minutes)
- **65 minutes**. The specification is complete, and its power figures and backlight limit are sound. But three requirements are called proven when this build changed them, and the factory test list has gaps. The request stressed both points.
  - Sort every function missing from both factory test lists, such as wake by an attached device and normal firmware update, into tested on every board or not. (35 minutes)
  - Change the signed-firmware, safe-update and 60 ms current-cut requirements from "Met" to "Verify at DVT", correct the totals, and add a repeat current-cut test to the plan. (20 minutes)
  - Give UK boards their own sleep-current test limit of about 1.24 mA wherever the single 1.21 mA limit appears, so good boards are not held. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The two firmware requirements, signed-only firmware and safe updates, are marked "Met". The permanent debug lock is new in this build and updating a locked board has never been tested, so both should read "Verify at DVT". *(reasoning or advice)*
2. The factory test section says every function not tested on each board is listed after the table. Several are in neither list, including wake by an attached device, backlight level restored after power loss, and a normal firmware update. The factory cannot tell whether to test them. *(missing)*

Slips that would do no harm:

1. The requirement to cut current within 60 ms when the host lowers its supply is marked "Met" on old tests. The sequence now includes a new step down to 50% backlight, which was never tested, and no repeat test is planned. *(reasoning or advice)*
2. One suspend-current test limit, 1.21 mA, applies to every board, though the document says UK boards can draw 0.03 mA more. A good UK board at the top of its budget would be put on hold; the UK limit should be about 1.24 mA. *(fact or figure)*

The verdict: A thorough, accurate specification: the power budgets, 50% backlight limit, review decisions and pin data all check out. Its weak spots are two firmware requirements marked as proven too early and a factory test list that leaves several functions unassigned.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The power budget is worked correctly for every state, gives the right 50% backlight limit, and is checked against the measured results. | It works the power budget correctly to a 50% backlight limit and flags real design problems before the board files are released. | The power budget is worked correctly for every state, giving a sound 50% backlight limit that firmware can code directly. |
| What holds it back | Signed firmware and safe updates are marked "Met" though never tested on a locked board, and some functions are missing from both factory test lists. | Signed-only firmware and safe updates are marked "Met" although never tested on a locked board, and the factory's untested-function list is incomplete. | Signed firmware and safe update are marked "Met" although the new permanent debug lock was never tested with them. |
| Why this grade | The key numbers, review decisions and factory data are right and complete, and it catches real design problems others would miss. A few status labels and test-list gaps need quick fixes during sign-off, not a rewrite. | The critical numbers are right, every requirement and decision is carried, and it catches problems others would miss. A few status labels and a short test list need correcting, which is quick to do during sign-off. | The key numbers are right, all review decisions are carried, and it catches real design problems others would miss. A few over-generous statuses and an incomplete untested-functions list are quick fixes before signature. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The power figures, backlight limit, review decisions and factory data are right and complete. The firmware update row already says the test must be repeated on a locked board, and the other gaps would not mislead anyone.
- **23 minutes** (counts). The power figures, review decisions and factory data are sound and usable. But one safety-net requirement is called proven when it isn't, despite the request for honest status, and firmware engineers get no instruction for the lock lights.
  - Change the failed-update requirement (R-091) from "Met" to "Verify at DVT", and correct the totals to 10 and 23 in the specification and covering message. (8 minutes)
  - Add a numbered requirement that the Num, Caps and Scroll Lock lights follow the host computer, and link it to the report table and factory light test. (15 minutes)
- **40 minutes**. The power figures, decisions, pin data and factory limits are sound and complete. Three short corrections are needed first, because firmware and factory teams work directly from this document and the request demanded honest test status.
  - Add a requirement saying the Num, Caps and Scroll Lock lights follow the host computer, and link it to the factory light test and USB report description. (20 minutes)
  - Change the failed-update requirement from "Met" to "Verify at DVT", correct the totals to 10 and 23, and list the locked-board update check. (10 minutes)
  - Complete the list of functions not tested on every board: normal USB update, backlight level restored after power loss, and wake-up by an attached device. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The requirement that a failed firmware update never leaves the keyboard dead is marked "Met" from tests on unlocked boards. The permanent debug lock is new in this build and untested with updates, so it should read "Verify at DVT", giving 10 Met and 23 to verify. *(reasoning or advice)*
2. Nothing says what turns on the Num Lock, Caps Lock and Scroll Lock lights, or that they follow the host computer. They appear only in pin data and a factory light test, so firmware engineers lack a requirement for a function the board has. *(missing)*

Slips that would do no harm:

1. The factory section says every function not tested on each board is listed after the test table. That list is incomplete: normal USB firmware update, backlight level restored after power loss, and wake-up by an attached device appear in neither place. *(missing)*

The verdict: A thorough, accurate specification: the power budget, 50% backlight limit, review decisions and factory data all check out, and it raises useful new design risks. It overstates one firmware-recovery requirement as already met and never defines how the keyboard's lock lights behave.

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
| What it does best | It works the power budget correctly to a 50% backlight limit and catches real design risks before the board files are released. | The power budget is worked correctly for every state, giving firmware a justified 50% backlight limit and the factory separate ports-empty current limits. | The power budget is correct and fully shown, giving a 50% backlight limit that firmware can code directly, with fixture limits derived from it. |
| What holds it back | It never specifies how the Num, Caps and Scroll Lock lights behave, and marks firmware-update recovery as Met before locked boards are tested. | It marks safe firmware update as already met despite the new untested debug lock, and never says what drives the keyboard lock lights. | The failed-update requirement is marked Met though never tested on a locked board, and no requirement covers what drives the lock lights. |
| Why this grade | Complete, correctly calculated and usable by firmware, fixture and factory teams. It spots problems most engineers would miss. One optimistic status, which its own note qualifies, and one missing lights requirement are quick fixes before signature. | Every section is complete, the critical numbers are right, and it catches real design risks before board release. One overstated status and one missing lights requirement are quick fixes that most engineers' drafts would match or exceed. | It is complete to the company standard, gets the critical power figures right, gives the factory usable limits and catches real design risks before release. One overstated status and one missing lock-light requirement are quick fixes. |

<details>
<summary>2 reports that did not hold when checked</summary>

- R-065 (within the new limit 60 ms after a source drop) is marked Met on EVT2 test F10. It should be Verify at DVT, because the sequence now includes a step down to the new 50% Default backlight limit, which did not exist at EVT2. Table 57 does not list the source drop test for repeat either.
  - Dropped: R-065 concerns current only. F10 measured 44 ms directly, and section 5.7 shows 324 mA even at 100% backlight, so the new 50% step cannot undermine it.
- The single suspend limit of 1.21 mA leaves out the extra current of the UK strap R88. A worst-case good UK board would fail the published fixture limit. The UK variant needs its own limit of about 1.24 mA, or the common limit should include the strap current.
  - Dropped: The note discloses the 0.03 mA and gives a hold-not-scrap band to 1.37 mA. The 1.21 mA limit follows the measured maxima; a defensible choice.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the power budget from TR Loads and TR Backlight: 66.3, 470.1, 1,416.1 and 2.205 mA. 50% is the highest backlight step that keeps the 5% margin. All correct.
- Compared the pin, key, rail, hub register, I2C and test point tables with DD-0512 r4 by script: no differences in values.
- Compared Appendix D (D1 to D14) and OI-1 to OI-8 with the review minutes: text, owners and dates match word for word.
- Recomputed the EEPROM example CRC: 0xC53D, and the check value 0x29B1. Both correct. 19 Oct 2026 falls in week 43.
- Added up the power-up timing (396.4 ms max, 383.8 ms typical) and key latency (6.3 ms). Both correct.
- Checked the traceability matrix: 49 PRD rows, status totals 11/22/11/1/4 correct, and HFS cross-references consistent in both directions.
- Tested each 'Met' status against what changes for DVT: R-091 and R-065 do not hold up.
- Checked connector, hole and label positions against MD-0512-03 Rev D: all match, including the scaled label position.
- Checked the OI-9 (1,656 mA), OI-11 (about 131 mA and 1,455 mA) and mute pull-up (0.29 mA) figures: all correct.
- Rendered the document: 39 pages, US Letter, contents page numbers correct, four figures legible.
- Searched for the behavior of every U1 output: the Num, Caps and Scroll Lock indicators have no functional requirement.

Inspector 2:

- Reworked the power budget from TR Loads and Backlight. Got 66.3 mA before configuration, 470.1 mA Default at 50%, 1,416.1 mA at 1.5 A and 2.205 mA in suspend. The 60% level fails the 5% margin, so the 50% limit is right.
- Summed the power-up step maxima: 396.4 ms. Key latency worst case: 6.3 ms. Both match.
- Compared all 100 U1 pins and all 117 key-matrix rows with DD-0512 r4 by script: no differences.
- Read the connector, hub image, I2C, rail, test point and hole tables against the inputs: all match.
- Recomputed the worked EEPROM CRC: 0xC53D, with check value 0x29B1. Both correct.
- Checked the traceability matrix by script: 49 PRD rows and status counts of 11/22/11/1/4 as claimed. HFS links agree with the requirement sources.
- Read decisions D1 to D14 in Appendix D against the minutes: carried as written. OI-1 to OI-8 owners and dates match.
- Scaled the 2D label centre from the outline drawing: about X 159, Y 156, as stated.
- Viewed all four figures and thumbnails of all 39 pages: legible, with nothing clipped or overlapping.
- Compared the Met statuses with the DVT change list in Table 57: R-091 is inconsistent.
- Searched for requirements on every indicator: none for the Num, Caps and Scroll Lock LEDs.
- Checked the fixture suspend limit against the document's own UK strap current: a worst-case UK board exceeds it.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Backlight limit at USB Default current is 50%. 3V3 running max 199 mA -> 3.3\*199/(0.90\*4.50)=162.1 mA; + codec 52 + quiescent 1 + backlight 55 + ports 2x100 = 470.1 mA, margin 29.9 mA (6.0%). At 60% the total is 481.1 mA, margin 18.9 mA (3.8%), below the required 25 mA (5%). Speaker off.
   - The work **agrees**
2. Budget at 1.5 A or 3.0 A source: 162.1 + 52 + 1 + backlight 109 + speaker 92 + ports 2x500 = 1416.1 mA, margin 83.9 mA (5.6%) against 1500 mA. Full backlight allowed. Below the eFuse minimum limit of 1.52 A.
   - The work **agrees**
3. Before configuration: 64 mA at 3V3, 88% efficiency -> 53.3 mA; + codec 12 + quiescent 1 = 66.3 mA against 100 mA. This is the fixture limit with ports empty.
   - The work **agrees**
4. Suspend: 0.705 mA at 3V3, 84% -> 0.615 mA; + 0.21 + 0.38 = 1.21 mA for the board (fixture limit, ports empty); + 2x0.5 mA port allowance = 2.21 mA against 2.5 mA, margin 0.29 mA (11.8%). EVT2 measured 1.18 mA max.
   - The work **agrees**
5. Power-up: cumulative maxima 6.2, 8.0, 18.4, 254.4, 374.4, 395.4, 396.4 ms from VBUS above 4.25 V to attach, against 1.0 s. Keys usable 1.81 s max measured against 2.5 s.
   - The work **agrees**
6. Key latency worst case: 1.0 + 4.0 + 0.3 + 1.0 = 6.3 ms against 8 ms; measured 6.1 ms. Matrix 16x8 = 128 positions, 117 used (116 US, 117 UK), 11 spare.
   - The work **agrees**
7. Review decisions override the PRD: R-022 ambient light sensor withdrawn (D1, U12 not fitted); R-071 ESD becomes +/-8 kV contact, +/-15 kV air (D2); backlight PWM 25 kHz +/-2% (D3); 3.0 A treated as 1.5 A (D4); FP\_IRQ on PA8 and LED\_CAPS on PB0 (D9); J7 only on ten unlocked DVT engineering units (D11).
   - The work **agrees**
8. Traceability covers all 49 PRD requirements: R-014, R-073, R-093 go to MD-0512, R-036 to SRS-2207, R-022 withdrawn, the rest in the HFS. ESD, EMC, safety, RoHS/REACH, USB-IF, MTBF and backlight noise are not Met: they stay open or Verify at DVT, tied to OI-2 to OI-8. Eight open items with owner and date. Rail limits at test points include 3V3 3.20-3.40 V and 3V3\_SW 3.17-3.40 V.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
