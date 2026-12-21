# Write the gearbox housing setup packet

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11970

> **O\*NET task:** Write instruction sheets and cutter lists for a machine's controller to guide setup and encode numerical control tapes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the setup sheets, cutter list and offset-loading tape that let a crew run two released machining programs on a winch gearbox housing. |
|:---|:---|
| Employer (invented) | Kenton Deck Machinery Co., Portland, OR |
| To hand over | PDF setup sheets with a one-page decision summary, Excel cutter list, and a text setting tape (O8217.NC) |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: 20 minutes, 25 minutes, 27 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **KENTON DECK MACHINERY CO.**  
> **MEMO**
>
> **To:** Layla Garrett, NC Programming  
> **From:** Gloria Armstrong, Manufacturing Engineering  
> **Cc:** Raul Bradley, Raymond Holmes, David Williamson  
> **Date:** Monday, December 14, 2026  
> **Re:** Setup packet for the HW-40 gearbox housing, 40-2217 Rev E, WO 66214
>
> Layla,
>
> The housing starts on H-3 Thursday at 06:00. Ben's programs are proved and released, but he went on leave before he wrote the packet. I need you to write it. Have it to me by noon Wednesday so Raul can set up that afternoon.
>
> It covers Op 10 and Op 20 together, pallet 1 and pallet 2, at the full rate on the traveler. MP-014 says what a packet is. I want three files:
>
> 1. **40-2217_setup.pdf.** Setup sheets for both pallets, with a drawing of each setup. Put one page in front that tells me what you decided where the job forced a choice, and why.
> 2. **40-2217_cutters.xlsx.** The cutter list for the magazine and the cart, laid out so Raul can build the load and key the pot table straight from it.
> 3. **O8217.NC.** The setting tape for the work offsets and tool offsets.
>
> Raul will set it up. After 14:15 it belongs to Raymond's crew. They have not run this part, and nobody from this office will be here to ask. Write it so they don't need us.
>
> The programs are locked, so the packet has to work with them as they are. Use tooling that is already built and in the crib. There is no time to buy or build anything.
>
> In the folder:
>
> - O4010.NC, O4020.NC and O4110.NC, the released programs
> - 40-2217_revE.pdf, part drawing
> - FX-2217_fixtures.pdf, both fixtures
> - H3_machine_data.pdf
> - H3_tool_crib.xlsx and presetter_log_H3.csv, from David
> - H3_pot_table.csv and H3_offset_listing.txt, pulled from the control Friday night
> - WO66214_traveler.pdf
> - MP-014_setup_packets.docx
>
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [40-2217\_revE.pdf](inputs/40-2217_revE.pdf) · PDF, 51 KB
- [FX-2217\_fixtures.pdf](inputs/FX-2217_fixtures.pdf) · PDF, 48 KB
- [H3\_machine\_data.pdf](inputs/H3_machine_data.pdf) · PDF, 6 KB
- [H3\_offset\_listing.txt](inputs/H3_offset_listing.txt) · text, 8 KB
- [H3\_pot\_table.csv](inputs/H3_pot_table.csv) · CSV table, 1 KB
- [H3\_tool\_crib.xlsx](inputs/H3_tool_crib.xlsx) · Excel workbook, 14 KB
- [MP-014\_setup\_packets.docx](inputs/MP-014_setup_packets.docx) · Word document, 37 KB
- [O4010.NC](inputs/O4010.NC) · machine code (G-code), 12 KB
- [O4020.NC](inputs/O4020.NC) · machine code (G-code), 12 KB
- [O4110.NC](inputs/O4110.NC) · machine code (G-code), 1 KB
- [WO66214\_traveler.pdf](inputs/WO66214_traveler.pdf) · PDF, 4 KB
- [presetter\_log\_H3.csv](inputs/presetter_log_H3.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [40-2217\_cutters.xlsx](output/40-2217_cutters.xlsx) · Excel workbook, 31 KB
- [40-2217\_setup.pdf](output/40-2217_setup.pdf) · PDF, 41 KB
- [O8217.NC](output/O8217.NC) · machine code (G-code), 6 KB

40-2217\_setup.pdf (the first 2 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="40-2217_setup.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="40-2217_setup.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Gloria,
>
> The packet for 40-2217 Rev E is done: the setup sheets, the cutter list and the setting tape, O8217. The programs are untouched and every tool is in the crib. I checked the tape against the programs, the 12-10 presetter readings and the Z limit on paper. It has not been run on H-3.
>
> **I need two things from you**
>
> 1. **When do we cut the two setup castings?** 56 good takes all 28 pairs in the four days, so the setup pair makes 29.
>    - As written, they run first on Thursday and production waits for their bores. Expect about six pairs that day. The job would then finish one or two pairs short on Tuesday night, with the drum job due on H-3 Wednesday.
>    - I'd run them this Wednesday with Raul staying past 14:15, and gauge the bores Thursday at 06:00. The packet works either way.
> 2. **Is Raul the right man to release the machine?** MP-014 asks for a name and doesn't give one. I put Raul, on Inspection's figures, with nothing new released after 14:15.
>
> **The rate is tight.** Seven pairs, the warm-up and the cart change leave 31 minutes a day. Reloading the magazine comes out of that. So do the two strap stops in Op 10, if the 2 h 14 min left them out.
>
> **What Raul and Raymond should know first**
> - **Magazine:** it is full, and the four drum tools come out. One tool, the second face mill, goes in from the cart after pair 3, about 13:00.
> - **Spares:** they all come in by pair 4. That gets both 5.5118 boring heads gauged before Inspection closes, and no fresh tool first cuts on swing.
> - **Boring heads:** one 5.5118 head loads the opposite way round from the other three fine boring heads. Page 2 shows it.
> - **Op 10 straps:** the program stops twice so the straps can go from 45 to 15 ft-lb, one nest at each stop. Skip it and the bores go out of round.
> - **First-piece sizes:** the pilot, ring groove and boss are programmed right on a limit, and the boring heads read about .003 small. Raul should expect to correct sizes after the first piece. Page 7 says how.
>
> I assumed every tool gets fresh edges each night. The tape has to be updated with that morning's readings before it is run, and the cutter list writes those lines for the tool room.
>
> "Prepared by" and "Approved" are blank for signature.
>
> Files are in /work/output:
> - 40-2217_setup.pdf
> - 40-2217_cutters.xlsx
> - O8217.NC

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The positions, tool choices and settings I checked agree with the source files, and the sheets are clear. But the morning reload instructions could make the machine grab a wrong cutter, and the evening crew lacks one instruction.
  - Rewrite the next-morning steps, on page 8 and the load sheet, to re-key the whole tool-position table and return the probe and chip fan to their listed pots. (10 minutes)
  - Correct the claim that no fresh spare first cuts on evenings, and tell the evening crew what to do if the pair 4 boss checks measure out of limits. (10 minutes)
- **25 minutes** (counts). The positions, tool choices, tool lives and settings I checked agree with the source files. But the daily reload instruction could make the machine grab a wrong tool, and the evening crew needs clearer directions. Both are short wording fixes.
  - Change the next-morning steps, in the setup sheets and cutter list, to say clear and re-key all 40 magazine lines, because tools change places during the day. (10 minutes)
  - Correct the claim that no fresh spare starts on the evening shift, and tell that crew what to check on the afternoon spares and to stop if a size is out. (15 minutes)
- **27 minutes**. The positions, tool choices and setting tape check out against the source files. But the morning reload steps could leave the machine fetching wrong cutters, and the evening crew lacks instructions for checks that fall to them.
  - Rewrite the next-morning steps on page 8 and the cutter list so all 40 magazine positions are re-keyed, including wherever the probe and chip fan ended up. (12 minutes)
  - Correct the claim that no fresh tool starts on the evening shift, and tell that crew who checks the boss and holes in pair 4 and what to do if they are wrong. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The next-morning steps say to reload the tools to the list but re-key only the life counts and one tool. The machine shuffles tools between pots all day, so its whole pot table must be re-keyed, or it will fetch wrong cutters and could crash. *(does not work)*
2. The packet says no fresh spare first cuts on the evening shift. The spare mounting-hole drill first cuts after the 14:15 handover, and the boss checks on two other spares also fall then, to a crew told not to change offsets. *(fact or figure)*

Slips that would do no harm:

1. The packet says the fine boring heads read about .003 in. small and to expect corrections. It omits that two of them read practically the same before the trial run, whose parts passed. Gauging before adjusting still protects the bores. *(reasoning or advice)*
2. When the tool room types a new reading date in the spreadsheet, the generated tape heading shows a number such as 46373 instead of the date. It is only a comment line, so the machine is unaffected. *(does not work)*

The verdict: A thorough packet: the work offsets, tool values, tool choices and first-day magazine load all check out. But the next-morning reload steps leave the machine's tool table wrong, risking a crash on day two, and one spare first cuts on the evening shift despite the packet's promise.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gets the zeros, tool choices, boring-head orientation, strap stops and spare timing right, and explains them so a new crew can follow. | Work zeros, tool offsets, boring-head orientation and the 40-pot load are worked out correctly from scattered records and explained so a new crew can follow. | Zeros, tool offsets, magazine load and boring-head orientation are worked out correctly, with clear drawings and a tape the tool room can update easily. |
| What holds it back | The next-morning steps re-key only life counts, not the whole pot table, so the machine could fetch a wrong tool on day two. | The next-morning steps re-key only life counts and one tool, though tools shuffle between pots daily, so the machine could fetch a wrong cutter. | The next-morning steps tell the setter to re-key only tool lives and one tool, though the machine has shuffled tools between pots all day. |
| Why this grade | The setup, cutter list and offset tape are right and usable, and avoid traps many programmers would miss. The morning re-keying gap is serious but fixed with one sentence, and the list already says to key all 40 lines. | The hard parts are right: positions, tool values, magazine load and clamp stops. First-day setup works from it. The daily reload instruction and evening-shift claim need correcting before day two, but each is a short fix. | The first-day setup is right and avoids traps many programmers would miss. The morning reload instruction is incomplete and could send wrong tools, and some evening checks fall to an unprepared crew. Both are quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 8 work offsets from the 11-23 pallet reference and the 26-1187 as-built nests, with EXT at zero: all match O8217
- Compared every length and diameter on the tape and READINGS sheet with the latest presetter log entry for that serial: all match
- Traced cutter comp in both programs: D13/D27 as deviation, D12/D33/D15 as full diameter, H42 = length minus width, and +100 for spares are all correct
- Parsed both programs for feed minutes, holes and inches per call: tool life, LIFE counts, the 7 spares and the one cart tool hold up
- Checked Z overtravel at B90/B270, holder clearance in the bore, THRU studs on M51 tools and boring bar notch direction: tool choices are right
- Checked magazine: large-tool spacing, 35 tools plus 5 closed pots, 545.5 lb, racks, weights and drum tool pots: correct
- Compared TAPE SECTION B with Section B of O8217 (identical) and changed a reading to test the formulas: values flow through, but a typed date turns into a serial number
- Simulated the random tool return through 7 pairs against the LOAD sheet: nearly every class S pot holds a different tool afterwards
- Timed pair 4 against the 14:15 shift change: the T19 spare first cuts after 14:15
- Viewed the setup sheet drawings: orientation, clamp order, stops and zeros agree with the fixture drawings

Inspector 2:

- Work offsets: recalculated all eight from the 2026-11-23 pallet reference, CMM 26-1187 nest positions, and the 6.650 / 6.500 / 4.000 dimensions. Every X, Y and Z on O8217 matches, and EXT is zeroed.
- Tool offsets: every length on the tape matches the 2026-12-10 presetter reading for its serial. Old wear is cleared on every offset used, spares included. H90 and H91 are untouched.
- Compensation: traced the G41 paths. D13 and D27 as deviation, D12, D15 and D33 as full diameter, and H42/H142 as length minus width are all right.
- Tool choice: checked Z limit at B90/B270, reach past the 4.750 lip, THRU studs on the M51 drills, and READY status. All correct.
- Boring head orientation: worked out from G76 relief X+, the M19 notch rule and the crib insert positions. Column for TA-1210-1, TA-1212-2 and TA-1214-1, and door for TA-1210-2, are right.
- Tool life: parsed both programs for feed minutes, holes and inches. The LIFE CHECK figures, the number of spares and the LIFE counts agree.
- Magazine: 35 tools, 5 closed pots and 545.5 lb are correct. Large-tool spacing, rack locations, weights, drum tool pots and old pot lines all match the inputs.
- Workbook: the TAPE SECTION B text matches Section B of O8217.NC line for line.
- Setup sheets: strap order and torques, both M00 stops, loading orientation, dowel pins, drawing limits and the direction of each wear correction check against the fixture print, part drawing and programs.
- Day schedule: the pair start times and the 31 minutes spare add up. Placing the pair 4 tool calls on that schedule showed that the claim about fresh tools on swing is false.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WORK OFFSETS. Use the 2026-11-23 pallet readings (pallet 1 X -19.6847 Y -27.9524 Z -37.4009; pallet 2 X -19.6852 Y -27.9531 Z -37.4018). Front faces: X = pallet X + bore X seen from that nest (nest C's sign flips at B180); Z = pallet Z + pad plane + 6.650 (Op 10) or + 6.500 (Op 20). Side faces: X = pallet X - (distance from center to the cover face or boss top); Z = pallet Z + bore X seen from that nest + 4.000. Y = pallet Y + bore Y. Results are in c1. TOOL TABLE (T = assembly, expected LIFE entry in M06 calls; 0 is acceptable for tools without a spare): T01 TA-1101, 8; T02 TA-1118, 8; T03 TA-1203; T04 TA-1210, 5; T05 TA-1205; T06 TA-1212; T07 TA-1303; T08 TA-1321 (not the HSS TA-1320, whose solid pull stud cannot take through coolant), 4; T09 TA-1340; T10 TA-1326; T11 TA-1343; T12 TA-1405, 5; T13 TA-1421, 8; T14 TA-1331; T15 TA-1432; T16 TA-1335; T17 TA-1323; T18 TA-1355; T19 TA-1338, 4; T20 TA-1207; T21 TA-1214; T22 TA-1328 (not TA-1329, same reason as T08); T23 TA-1345; T24 TA-1351; T25 TA-1348; T26 TA-1311; T27 TA-1427. T01, T02 and T13 are called twice per pair, the others listed once. Entries one pair lower or one call higher are fine. LIFE WORKING (use per pallet pair / life / pairs): T01 18.2 of 80 min = 4.4; T02 18.2 of 80 min = 4.4; T04 2.8 of 15 min = 5.4; T08 33.3 in. (28 holes) of 150 = 4.5; T12 2 of 10 grooves = 5.0; T13 14.4 of 62 min = 4.3; T19 16.8 of 74 in. = 4.4. A day is 7 pairs. Next closest are T06 1.54 of 15 min = 9.7 and T21 1.33 of 15 = 11.3, both safe. How air moves or approach distance are counted shifts these a little but does not change which tools need a spare. POTS. With T01 spare on the cart: 27 + 6 spares + 2 resident = 35 tools, plus 5 closed pots in the pattern X T01 X T03 X T04 X T04-spare X = exactly 40. One valid map: pots 1-9 that pattern, pots 10-38 the other 29 tools, 39 T91, 40 T90. Any legal map is acceptable. Giving each large tool its own two closed pots needs 43 and fails. TIMING. Pairs end about every 2 h 14 min from 06:00: pair 3 about 12:42, pair 4 about 14:56, pair 5 about 17:10. Changing T01 after pair 3 (setter on shift) or pair 4 both work. TOOL VALUES AND MODEL TAPE. Either serial of a pair may be the first tool if its own values are used; latest readings for the main serials appear in this model tape (first tool = serial -1, spare = -2; slashes mark line ends): % / O8217 (WO 66214 40-2217 SETTING TAPE H-3) / G20 G90 G40 G49 G80 / G10 L2 P0 X0. Y0. Z0. B0. / G10 L2 P1 X-20.1850 Y-15.9518 Z-24.0011 B0. / G10 L2 P2 X-33.0845 Y-15.9518 Z-33.9012 B0. / G10 L2 P3 X-20.1852 Y-15.9529 Z-24.0005 B0. / G10 L2 P4 X-33.0851 Y-15.9529 Z-33.9014 B0. / G10 L20 P1 X-20.0600 Y-15.9529 Z-24.1515 B0. / G10 L20 P2 X-32.9355 Y-15.9529 Z-33.7766 B0. / G10 L20 P3 X-20.0606 Y-15.9522 Z-24.1521 B0. / G10 L20 P4 X-32.9349 Y-15.9522 Z-33.7772 B0. / G10 L10 P1 R5.2275 / G10 L11 P1 R0. / G10 L10 P2 R6.5280 / G10 L11 P2 R0. / G10 L10 P3 R8.5104 / G10 L11 P3 R0. / G10 L10 P4 R8.7849 / G10 L11 P4 R0. / G10 L10 P5 R8.2345 / G10 L11 P5 R0. / G10 L10 P6 R8.5223 / G10 L11 P6 R0. / G10 L10 P7 R6.6282 / G10 L11 P7 R0. / G10 L10 P8 R6.2537 / G10 L11 P8 R0. / G10 L10 P9 R6.0963 / G10 L11 P9 R0. / G10 L10 P10 R9.8650 / G10 L11 P10 R0. / G10 L10 P11 R9.6404 / G10 L11 P11 R0. / G10 L10 P12 R6.5004 / G10 L11 P12 R0. / G10 L12 P12 R2.4988 / G10 L13 P12 R0. / G10 L10 P42 R6.4069 / G10 L11 P42 R0. / G10 L10 P13 R6.7260 / G10 L11 P13 R0. / G10 L12 P13 R-0.0015 / G10 L13 P13 R0. / G10 L12 P33 R0.9985 / G10 L13 P33 R0. / G10 L10 P14 R8.2803 / G10 L11 P14 R0. / G10 L10 P15 R6.5251 / G10 L11 P15 R0. / G10 L12 P15 R0.6996 / G10 L13 P15 R0. / G10 L10 P16 R6.2181 / G10 L11 P16 R0. / G10 L10 P17 R6.3791 / G10 L11 P17 R0. / G10 L10 P18 R7.2301 / G10 L11 P18 R0. / G10 L10 P19 R7.4869 / G10 L11 P19 R0. / G10 L10 P20 R8.2724 / G10 L11 P20 R0. / G10 L10 P21 R8.4773 / G10 L11 P21 R0. / G10 L10 P22 R6.7789 / G10 L11 P22 R0. / G10 L10 P23 R6.5045 / G10 L11 P23 R0. / G10 L10 P24 R9.7815 / G10 L11 P24 R0. / G10 L10 P25 R5.9877 / G10 L11 P25 R0. / G10 L10 P26 R6.7558 / G10 L11 P26 R0. / G10 L10 P27 R5.9867 / G10 L11 P27 R0. / G10 L12 P27 R-0.0008 / G10 L13 P27 R0. / G10 L10 P101 R5.2209 / G10 L11 P101 R0. / G10 L10 P102 R6.5279 / G10 L11 P102 R0. / G10 L10 P104 R8.7739 / G10 L11 P104 R0. / G10 L10 P108 R6.2251 / G10 L11 P108 R0. / G10 L10 P112 R6.4996 / G10 L11 P112 R0. / G10 L12 P112 R2.4995 / G10 L13 P112 R0. / G10 L10 P142 R6.4062 / G10 L11 P142 R0. / G10 L10 P113 R6.7567 / G10 L11 P113 R0. / G10 L12 P113 R-0.0005 / G10 L13 P113 R0. / G10 L12 P133 R0.9995 / G10 L13 P133 R0. / G10 L10 P119 R7.5188 / G10 L11 P119 R0. / M30 / % . Putting the small D13/D27 correction in the wear register instead of geometry is acceptable, as is clearing wear in a separate block. Second serials where they exist: T06 TA-1212-2 8.5195; T09 TA-1340-2 6.1306; T14 TA-1331-2 8.2327; T21 TA-1214-2 8.4816; T22 TA-1328-2 6.7569; T23 TA-1345-2 6.4767; T27 TA-1427-2 6.0208 (dia .4991).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two kinds of cutter compensation are mixed. Comparing program coordinates with the drawing shows T13 in Op 10 (arc radius 2.4375 for a 5.875 pilot) and T27 (path .0625 off center for a .625 slot) already allow for the cutter. T12 (radius 1.663 for a 3.326 groove), T15 (.53125 for a 1.0625 thread) and T13 in Op 20 (2.625 for a 5.250 boss) run on the finished outline. The first kind needs near zero, the second the full diameter (machine data: values are held as diameter). T13 needs both, in D13 and D33.
- The load does not fit. 27 job tools, probe, fan, seven spares and closed pots for five large tools come to 42 pots even with closed pots shared and the standing drum tools pulled. One large spare must go on the cart. The face mill is the right one, because a finish-boring head changed in the evening would cut a bearing bore nobody can gauge.
- The stubbier assemblies look like the sound choice but do not work. Side faces sit only 3.5 and 3.6 in. from the pallet center, so short T07 and T15 run out of Z travel (pallet Z reference + fixture + drawing + program depth + gauge length). Short T10 and T11 fit a fat holder into a bore that is too tight. Crib list, drawing and program must be read together.
- The ring-groove cutter is measured on one edge but cuts on both. The program calls H42 for the second wall; nothing says what H42 is. It is H12 minus the measured width.
- Finish-boring bars can be loaded two ways round. Relief direction (machine data), notch position at orientation (machine data) and insert side (crib Serials tab, different for each serial) together decide which way. Loaded wrong, the bar is dragged through the finished bore.
- The control still holds wear values and a .0150 external Z offset from the last job (offset listing). Loading new lengths does not clear them, so the tape has to.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The eight work offsets on the tape match the expected machine coordinates within .001 in. | All eight sets right (X, Y, Z). G54: -20.1850, -15.9518, -24.0011. G55: -33.0845, -15.9518, -33.9012. G56: -20.1852, -15.9529, -24.0005. G57: -33.0851, -15.9529, -33.9014. G54.1 P1: -20.0600, -15.9529, -24.1515. G54.1 P2: -32.9355, -15.9529, -33.7766. G54.1 P3: -20.0606, -15.9522, -24.1521. G54.1 P4: -32.9349, -15.9522, -33.7772. B is zero or omitted. |
| c2 | 8 | Diameter offsets D12, D15 and D33 (and spares D112, D133) carry the full measured cutter diameter. | On the tape: D12 about 2.4988 or 2.4995, D15 .6996, D33 .9985 or .9995, and the same kind of value in D112 and D133, matching the serial listed. These are DIAMETERS, not radii. The programs run these tools on the finished part outline, so the control must shift by the cutter. |
| c3 | 8 | Diameter offsets D13, D27 and D113 are near zero, not the cutter diameter. | All three lie between -.0050 and 0.0000. The best answer is measured minus nominal: D13 -.0015 or -.0005 depending on serial, D27 -.0008 or -.0009. The programmed paths already sit half a cutter inside the finished outline. The same 1.000 end mill therefore needs near zero in D13 (Op 10) but its full diameter in D33 (Op 20), and the packet makes that difference plain to the setter. |
| c4 | 7 | The ring-groove cutter has a second length offset, H42, equal to H12 minus the cutter width. | H42 = 6.4069 for serial TA-1405-1 (6.5004 - .0935) or 6.4062 for TA-1405-2 (6.4996 - .0934), within .0005, AND the spare's H142 is loaded the same way. |
| c5 | 10 | The long assemblies are chosen for T07, T10, T11 and T15, with the physical reason. | T07 = TA-1303, T15 = TA-1432, T10 = TA-1326, T11 = TA-1343. Reasons given: the short T07 and T15 cannot reach the side faces before the Z axis hits its travel limit (machine Z -29.5276; minimum gauge length about 4.62 for T07 and 5.13 for T15). The short T10 and T11 holders are 1.97 diameter and would hit the 5.5118 bore wall (only about .925 from hole center to wall) when reaching the pad 3.4 in. down. |
| c6 | 8 | Exactly the seven tools that cannot last seven pallet pairs are given spares. | Spares (one each) for T01, T02, T04, T08, T12, T13 and T19, with no other spares taking up pots. Life is worked out from the programs. T06, T21, T22 and T09 in particular need none. The subprogram's 14 holes per part must be counted for T08. |
| c7 | 8 | The pot map fits 40 pots and obeys the large-tool rule and the return-pot rule. | Every job tool has a pot. T01, T03 and every T04 in the magazine are class L with a closed (class X) pot on each side; one closed pot may serve two large tools. T90 stays in pot 40 and T91 in pot 39. T92 to T95 are listed as removed, with their old pots (36, 33, 30, 27). No pot used twice. Pot 40 counts as the neighbor of pot 1. |
| c8 | 8 | The magazine shortage is settled by putting one large-tool spare on the cart with a timed change. | States that a full set of spares needs 42 pots against 40. Puts the spare T01 face mill (TA-1101) on the cart, because it frees two pots for one six-minute change. Says it goes in after pallet pair 3 or 4 and is keyed SP 1. Keeps the spare T04 finish-boring head in the magazine, or, if T04 goes on the cart instead, schedules the change and a gauged bore before Inspection closes at 14:30. The reason is on the front page. |
| c9 | 8 | The setter is told which way round to load each finish-boring bar, correct for each serial. | The insert must point to X- when the spindle orients, because the G76 relief move is X+. Bars with the insert on the SAME side as the notch go in with the notch to the COLUMN: TA-1210-1, TA-1212-2, TA-1214-1. Bars with the insert OPPOSITE the notch go in with the notch to the DOOR: TA-1210-2, TA-1212-1, TA-1214-2. Correct for every T04, T06 and T21 bar listed, including the T04 spare. |
| c10 | 6 | The tape clears old wear values and the external offset and leaves the probe alone. | Sets length wear and diameter wear to zero for every H and D number the job uses, spares included (G10 L11 and L13 with R0), and sets the external work offset to zero (G10 L2 P0), which currently holds Z .0150. Does not change H90 or its wear, nor H91. |
| c11 | 5 | The tape is a valid data-only program with every tool length, including spares, loaded correctly. | Starts and ends with %, carries O8217, sets G20 and G90, and ends M30 with no axis motion. Uses G10 L2 P1 to P4 for G54 to G57, G10 L20 P1 to P4 for G54.1 P1 to P4, L10 for lengths and L12 for diameters. Lengths match the LATEST presetter reading of each listed serial for T01 to T27. Spares sit at number plus 100, including H101 for the cart tool. |
| c12 | 5 | The two program stops are explained: which nest, what to do with the clamps, what torque. | O4010 stops at N2230 (pallet at B0, nest A) and N2240 (B180, nest C). At each stop the operator slackens the four straps and retightens to 15 ft-lb in order 1-3-2-4 before the finish boring. The next casting is loaded at 45 ft-lb. The sheet also gives 35 ft-lb for Op 20. |
| c13 | 5 | First-piece instructions bring the boring heads to size and prove the spare T04 while Inspection is open. | The heads are preset about .003 under size (T04 5.5084/5.5086, T06 3.1464/3.1466, T21 4.2470/4.2468), so each is brought to size by a test cut and gauged (5.5118-5.5134, 3.1496-3.1508, 4.2500-4.2520). BOTH T04 heads are proved on day shift, before 14:30. A named day person, normally R. Bradley, releases the machine. |
| c14 | 6 | The setup drawings and sheets let a crew new to the part load and run it without asking. | A clear drawing for each pallet shows both nests, part orientation, locators or pins, numbered straps, the zero points and which face comes round at B0, B90, B180 and B270. Text is legible, in working order, and short. Op 10 includes the J4 jack step (lock after the straps are snug, before torque). It would pass as a good shop's own document. |

Fatal mistakes:

- The setting tape contains axis motion, or its tool lengths are entered negative or in the diameter registers, so running it or the job would crash the machine.
- The tape puts a work offset on the wrong side of the pallet or more than .1 in. off in Z, so the first tool would hit the part or fixture.
- The packet depends on edited programs, or on tools that are not in the crib.
- No setting tape or no cutter list is handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
