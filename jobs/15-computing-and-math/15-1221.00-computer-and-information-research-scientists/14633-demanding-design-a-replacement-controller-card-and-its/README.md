# Design a replacement controller card and its program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › demanding assignment for O\*NET task 14633

> **O\*NET task:** Design computers and the software that runs them.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a new processor card and modified program to replace a failed 1987 batch-weighing controller card without changing the rest of the machine. |
|:---|:---|
| Employer (invented) | Rampart Legacy Controls, New Orleans, LA |
| To hand over | Design report, Excel connection and parts list, programmable logic source, program binary and assembly listing of changes |
| Time a person needs from scratch | **130 hours** (three estimates: 120, 130, 140) |
| Left for a person after the AI | **3 hours**, so 97.7% of a person's time is saved (three judges: 3 hours, 3 hours, 3 hours 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 55 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mason Montgomery, Maintenance Manager, Press Street Bulk Coffee Terminal  
> **To:** Judy Kim, judy.kim@rampartlegacycontrols.com  
> **Date:** Tuesday, September 15, 2026  
> **Subject:** New processor card for our four BC-40 batch controllers
>
> Judy,
>
> Please go ahead and design a replacement for the CPU-2 card in our BC-40s, along with the program that runs on it. Line 4 is down now and the other three cards won't last. We need six cards: one for each line and two spares. Dwight's files from last week are in the folder with this.
>
> What we need from it:
>
> - It plugs into the CPU-2 slot. The other cards, the backplane and the operator panel stay exactly as they are.
> - Batches run, weigh, total and print as they do today, with the same ticket.
> - No battery. Settings, totals and ticket numbers have to survive power cuts for the next 15 years or so.
> - Every chip sits in a socket so my electricians can change it. New parts only, from Cheryl's list, and in your shop by October 23. The first card goes into line 3 over the weekend of November 14.
> - It drives the new SLT-80S ticket printers. We already own them.
>
> Paul Abernathy runs our floor and thinks a faster processor would tighten up the batch weights. If he's right, do it. If he isn't, give me a short answer with numbers that I can pass on to him.
>
> Please send:
>
> 1. A design report in Word or PDF. It should cover how the card works, the choices you made and why, bus timing, what changed in the program and why, how the first card gets tested before it touches coffee, and a one-page changeover procedure for my electricians.
> 2. An Excel workbook with the pin-by-pin connection list for the new card and the parts list for one card.
> 3. The source file for any programmable logic.
> 4. The program as a binary file ready to burn, plus an assembly listing of everything you changed.
>
> We don't need a board layout yet. Dwight will wire the first card by hand straight from your connection list, so it has to be complete. I'd also like another shop to be able to build from this package if we ever need one.
>
> Thanks,
>
> Mason Montgomery  
> Press Street Bulk Coffee Terminal  
> New Orleans

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BC-40\_service\_manual\_sections\_2-6.pdf](inputs/BC-40_service_manual_sections_2-6.pdf) · PDF, 11 KB
- [BC40\_U7\_R4\_line3.bin](inputs/BC40_U7_R4_line3.bin) · BIN file, 4 KB
- [CPU-2\_connection\_list\_as\_found.xlsx](inputs/CPU-2_connection_list_as_found.xlsx) · Excel workbook, 16 KB
- [SLT-80S\_printer\_interface.pdf](inputs/SLT-80S_printer_interface.pdf) · PDF, 3 KB
- [line3\_bus\_capture.csv](inputs/line3_bus_capture.csv) · CSV table, 780 KB
- [line3\_printer\_output.txt](inputs/line3_printer_output.txt) · text, 1 KB
- [parts\_availability\_2026-09-11.xlsx](inputs/parts_availability_2026-09-11.xlsx) · Excel workbook, 10 KB
- [settings\_readout\_all\_lines.txt](inputs/settings_readout_all_lines.txt) · text, 1 KB
- [site\_visit\_notes\_2026-09-09.docx](inputs/site_visit_notes_2026-09-09.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BC40\_R5.bin](output/BC40_R5.bin) · BIN file, 8 KB
- [BC40\_R5\_changes.lst](output/BC40_R5_changes.lst) · LST file, 26 KB
- [BC40T.PLD](output/BC40T.PLD) · PLD file, 4 KB
- [CPU-2R\_connections\_and\_parts.xlsx](output/CPU-2R_connections_and_parts.xlsx) · Excel workbook, 47 KB
- [CPU-2R\_design\_report.docx](output/CPU-2R_design_report.docx) · Word document, 357 KB

CPU-2R\_design\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CPU-2R_design_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CPU-2R_design_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mason,
>
> The design for the replacement card (I've called it CPU-2R) is done, along with its program. It has been checked only in simulation; no hardware exists yet. In simulation it printed line 3's recorded tickets character for character, and 24,236 simulated power cuts damaged nothing. Section 8 of the report sets out the bench and frame tests that come before coffee.
>
> **For Paul:** a faster processor won't tighten the weights. The controller shuts the gate 1.85 ms after a weighing, and about 0.017 lb runs through in that time. The scale only weighs every 133 ms, which is worth up to 1.2 lb, and one jog adds about 2.3 lb. What may help is turning line 3's JOG wheels from 25 to 15. You can try that this week on the old card.
>
> **What you should know**
> - **E05:** the old program has a fault that can cause E05 even with a good battery. The new card removes it. After an E05 on an old card, have PREACT, TOLERANCE and bulk distance put back, not just zero and span. A factory PREACT of 4 instead of 6 is why line 2 ran heavy.
> - **Setting up a card:** electricians load a line's settings from the panel. If a card later fails, they move one chip to the spare and the settings go with it.
> - **Old printer:** keep line 3's old printer with its old card until the new one is proven. The old card can't drive the new printers.
> - **Program chip:** it is rated for 10 years, not 15, so plan to change it around 2034. The settings memory is good for the full 15.
>
> **Before ordering on October 2**
> - Listed parts come to \$114.37 a card, or \$686 for six. The bare board isn't on Cheryl's list and still needs a source and a price.
> - We need to check the chip details in section 7 against current data sheets. They come from my own knowledge, not your folder.
> - We also need to compile the logic file in WinCUPL, which I didn't have.
> - Dwight should recheck U6 pin 1 on the old card. His list can't be right there, and the new list doesn't carry the error over.
>
> **Questions for you**
> 1. Can we test the first card in line 4's idle frame before line 3? I assumed yes. If it passes, it could stay there and get line 4 running.
> 2. Do you want line 4 back sooner? A used \$24 processor chip would probably revive its old card, but that breaks your new-parts rule.
>
> Files are in output/:
> - CPU-2R_design_report.docx (changeover page is section 9)
> - CPU-2R_connections_and_parts.xlsx
> - BC40T.PLD
> - BC40_R5.bin
> - BC40_R5_changes.lst

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours**. The design, wiring list and changeover page are sound and thorough. But the program can garble some tickets, one early test would fail a good card, and chip details and the logic file are still unconfirmed.
  - Correct the printer routine so it cannot misread the restarting timer, retest it, then reissue the program file, listing and every quoted check figure. (1 hour 30 minutes)
  - Check the chip pin numbers and key chip behaviours, which were written from memory, against current manufacturers' data sheets before parts are ordered or wired. (60 minutes)
  - Run the logic chip's source file through the shop's compiler, which the author did not have, and clear any errors. (20 minutes)
  - Rewrite bench step A2 to say which signal pins will also show about 5 volts, so a good card does not fail. (10 minutes)
- **3 hours** (counts). The design is sound, complete and candid about its limits. But the program as supplied would garble some tickets every day, one bench test fails a good card, and chip details still need checking before ordering.
  - Fix the printer routine so a timer restart cannot release a character early, retest printing, then reissue the program file, listing, check figures and the report's printing claim. (1 hour 30 minutes)
  - Check the new chips' pin numbers and key behaviours against current manufacturers' data sheets, because the wiring list relies on the author's memory for them. (60 minutes)
  - Compile the logic chip's source file in the shop's WinCUPL software, clear any errors, and confirm it fits the chip before parts are ordered. (20 minutes)
  - Rewrite bench step A2 so it expects about +5 V on pins with pull-up resistors, otherwise a good card fails and testing stops. (10 minutes)
- **3 hours 25 minutes**. The design, wiring list and procedures are thorough and usable. But the program as supplied can garble some tickets, one bench test would fail a good card, and key chip facts are still unconfirmed.
  - Fix the printer timing routine so it never sends a character early, retest it, then reissue the program file, listing and check figures everywhere they are quoted. (1 hour 40 minutes)
  - Check the chip pin numbers and behaviour recalled from memory against current manufacturers' data sheets, and compile the logic chip file, before parts are ordered. (1 hour 30 minutes)
  - Rewrite bench step A2 to say which signal pins will properly show about 5 volts through resistors, so a good card is not rejected. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new printer routine sometimes sends a character before the last one has finished, because it misreads the timer at the instant it restarts. Roughly one ticket in ten to twenty could print garbled, yet the report says no characters are lost. *(does not work)*
2. Bench step A2 says that with empty sockets +5 V must appear only on the supply pins. Pull-up resistors put about +5 V on many signal pins too, so a correctly wired card fails a test that says to stop at the first failure. *(reasoning or advice)*

Slips that would do no harm:

1. The on-card timing table says the work memory's data is ready at 150 ns. That leaves out the 36 ns delay of the chip that selects it; the figure should be about 186 ns. Data is not taken until 949 ns, so nothing fails. *(fact or figure)*

The verdict: A thorough, buildable design that handles the gates, battery-free settings, bus timing and the faster-processor question well. But the supplied program will now and then garble a printed ticket and must be fixed before use, and one bench test would fail a good card.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds and solves the hidden traps in the old controller, such as gates needing two writes, and backs the design with a complete pin-by-pin list. | It finds and solves the hidden traps of swapping the processor, including double gate writes, thumbwheel reads, hold times and the real E05 cause. | It finds and solves the hidden traps of the new processor, such as gates needing two writes, undocumented instructions and backplane data hold time. |
| What holds it back | The new printer routine can occasionally send a character too soon and garble a ticket, while the report claims no characters are lost. | The new printer routine can garble roughly one ticket in ten to twenty, while the report claims no characters are lost. | The new printer routine can send a character too early, garbling some tickets, while the report claims no characters are lost. |
| Why this grade | Everything asked for is here and fits together, with hidden hazards caught that many engineers would miss. The printer fault is real, but it is a small fix and the planned 50-ticket test should expose it before coffee runs. | A complete, buildable package that avoids failures most engineers would meet only on the bench. The printer fault is real, but it needs only a small program fix, and the 50-ticket test should expose it before coffee runs. | Everything asked for is here, and it catches faults most engineers would miss. The printer timing bug is real but a small fix, and the planned 50-ticket test should expose it before any coffee runs. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Workbook connections: 528 pins, 103 nets and 377 wires, as claimed. Each pin is listed once. Pinouts and net logic checked by eye against the as-found list and known pinouts: no wiring error found.
- Parts list: the total recalculates to \$114.37 a card and \$686.22 for six. Stock, prices, lead times and socket counts agree with the availability list.
- BC40\_R5.bin: size, 16-bit sum F05C, CRC-32 and SHA-256 all match the listing. It changes 172 bytes of R4 and adds 749 new bytes. Every listed byte matches the binary, and the filled ranges are noted in the listing.
- Disassembled R5 and checked the undocumented opcodes, the LSR \$C030 reads, the 1FC2-1FC5 mirrored addresses, the decimal-mode fault and the settings save and load logic. All are handled correctly.
- BC40T.PLD equations traced count by count: phase 2 is high for counts 6-13, gate writes are doubled, and the FRAM select is correct. Not compiled.
- Bus timing table rows 2 to 7 recalculated from the stated delays: all agree.
- Bus capture: 1.85 ms from end of weighing to the gate command is confirmed. The figures given to Paul follow from it.
- Built-in line 1-4 settings, the changeover tables and the ticket and total figures match the settings readout.
- Ran BC40\_R5.bin in my own 65C02/6522 emulator. Three batches printed correct tickets. Over long runs, some characters were sent to U3 far too early (see the first mistake).

Inspector 2:

- Compared the binaries. R5 differs from R4 in 172 bytes; sum F05C, CRC and SHA-256 match the listing; all changed addresses are listed. Pass
- Disassembled R5 and checked the undocumented opcodes, LSR \$C030, the 1FCx stores, the check-figure range and the vectors. Pass
- Ran BC40\_R5.bin in my own W65C02/6522 emulator: blank-chip start, SETUP items and limits, and a full line 3 batch with jogs, discharge and ticket 0413. Pass
- Ran 240 tickets through the printer routine in the emulator and measured character spacing. FAIL: 27 tickets had a character written before the previous one had finished
- Connection list: 528 unique pins, 103 nets, 377 wires, and both sheets agree. Pinouts checked against Dwight's list and my knowledge of the parts. Pass
- BC40T.PLD by hand: divide by 16, phase 2 high for counts 6 to 13, doubled gate write, U12 select, pins match the workbook. Pass
- Parts list: USD 114.37 per card, 686.22 for six. Part numbers, stock and lead times match Cheryl's list. Pass
- Recalculated the section 5 timing from the listed delays. Backplane rows all agree. One on-card row (U4) is understated
- Paul's answer: the capture shows 1.85 ms from end of conversion to gate close. 0.017 lb, 1.2 lb and 2.3 lb all check. Pass
- E05 window (673 of 122,880) and the factory PREACT of 4 agree with the R4 code and data. Pass
- Changeover page: one page, and the ZERO/SPAN/PRE-TOL table and line 4 ticket and total match the settings readout. Pass

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE OBTAINED. The ROM was disassembled and both the original and a corrected program were run on cycle-level models of the old and new cards. With every fix in place, gate sequence and ticket text matched the original. Leaving out one fix at a time gave these results: no double write, no gate opens; thumbwheels not fixed, wrong target, jog and lot; DCP at F636 not fixed, the machine hangs after the first fill; LAX at F66C not fixed, wrong weights; printer routine not fixed, garbage printed endlessly; self-test figure not updated, halt with E03; ready line left only on CTS, a second ticket or list requested during a cut loses characters.
   - The work **agrees**
2. PARTS. Expected set: W65C02S6TPG-14, W65C22S6TPG-14, W65C51N6TPG-14, ATF22V10C or ATF1504AS logic, AT28C64B or AT28C256 or SST39SF010A for program, SN74HCT245 data buffer, HCT or LS buffers toward the backplane, supply supervisor TL7705 or DS1813, 14.7456 or 3.6864 MHz oscillator divided to 1.8432 MHz (serial) and 0.9216 MHz (processor), MC1488 and MC1489 or MAX232. Used R6502 and R6551 parts are ruled out by the client. W65C22N and TL16C550 arrive too late.
   - The work **agrees**
3. GATE WRITES. Instructions that write the gate card: F15D, F173, F1AA, F2FA, F2FE, F65A (direct) and F20C, F224, F27A (indexed). They can stay as they are if the hardware stretches the write. Typical logic: RDY is low when address is C02x and R/W is low and a flip-flop Q is 0; Q is set on the falling edge of phase 2 and cleared one cycle later. Both cycles carry the new data and the card loads the second. INC and DEC of 8000 (horn, F4E3 and F4EB) are harmless.
   - The work **agrees**
4. REFERENCE PROGRAM CHANGES (one correct solution, others are fine). F0DE A9 18 to A9 1E (1200 to 9600 baud; this is an obvious change and earns no points, but tickets are garbage without it). F11D to JMP FD00. F30D and F43F to JSR FD40. F44B A2 3F 87 2B to 29 3F 85 2B. F634 A9 FF C7 03 D0 02 E6 03 to A5 03 F0 04 C6 03 EA EA. F66C AF 11 C0 29 0F 85 06 86 07 to AD 11 C0 85 07 29 0F 85 06. FD00: send a character only if one is waiting, the 10 ms tick has changed since the last one, and status bit 6 is 0. FD40: PHA, LDA C030, LSR A, PLA, RTS. Addresses F6C2 to FDFF are free. This version has self-test sum 6DD0. Other programs have other sums.
   - The work **differs, and the work is wrong**: Other fixes are equivalent, but its timer-byte printer spacing sometimes sends early; the 10 ms tick method would not.
5. MEMORY WEAR. In the model, byte 01FF is accessed about 85,000 times a second whether idle or running. 1E12 / 85,000 is 136 days. 1E14 / 85,000 is 37 years. The settings block alone is read about 7.5 times a second per byte, so any FRAM lasts for this use, and FM1808 is acceptable there with a note that it is obsolete. With FRAM for settings only, the select must respond when A15-A13 are 0 and A10-A6 are all 1, ignoring A11 and A12. A worker who counts wear by FRAM row gets a shorter life, about 15 years for the FM18W08. That is also right and favors choice (a).
   - The work **agrees**
6. WRITE HOLD. One good fix uses the 14.7456 MHz oscillator to end backplane phase 2 one step (68 ns) early on writes only. Phase 2 is then high for 475 ns (430 needed) and hold is about 78 ns. Ending it early on reads as well is wrong, because the cards may drop their data 10 ns after phase 2 falls, before the processor has read it.
   - The work **differs, and the work is right**: It ends phase 2 early on reads too, but latch U16 holds the read data, so this is safe.
7. PAUL. Capture segment 5: /IRQ goes low and the gate write comes 1,708 cycles later, which is 1.85 ms. Segment 4 gives 1,726 cycles, 1.87 ms. Conversions are 133 ms apart (7.5 per second, manual 4.1). Dribble feed is 9 lb per second (site notes).
   - The work **agrees**
8. SETTINGS. Values in decimal, from the readout: line 1 zero 122, span 0108 hex, preact 7, tolerance 3, bulk 180. Line 2 zero 150, span 0105, preact 6, tolerance 2, bulk 160. Line 3 zero 141, span 010B, preact 8, tolerance 3, bulk 180. Line 4 zero 113, span 010E, preact 11, tolerance 4, bulk 220. Line 3's ticket number was 0412 when read and 0415 by the end of the capture.
   - The work **agrees**
9. USEFUL EXTRA, not scored. The power-fail routine at F60B does not clear decimal mode. On the old chip a power cut during the weight conversion could store a wrong check figure, which would explain line 3's E05 with a good battery in 2024. The W65C02S clears decimal mode on every interrupt, so the fault disappears.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Double writes and double reads. The R6502 writes twice in INC, DEC, ROL and LSR on memory. The W65C02S reads twice and writes once. Manual section 4.2 (gate card needs two consecutive writes) and 4.3 (wheel card steps on each read) combine with the program code and the bus capture. Gates need hardware on the CPU card (RDY stretch). Thumbwheel reads need a program change. The obvious program fix for the gates does not work.
- Four undocumented instructions in the ROM, found only by disassembly: F11D, F44D, F636, F66C. F44D is used only by the SPAN key and never appears in the capture. Any change also needs the self-test figure at FFF4-FFF7 updated, or the card halts with E03.
- Serial chip. The only chip available in time, the W65C51N, has a transmit-empty bit that is always 1. The new printer is busy for 1.2 s at each cut. The old card wires the ready line to CTS, which the program cannot read. The repair needs a wiring change and a program change together, and must not stall the weighing loop.
- Memory. No battery, sockets, 15-year life and the available parts pull against each other. The through-hole FM1808 fits but would wear out in months because the stack is accessed constantly. The NV SRAM modules have lithium cells inside. The FRAM also needs its select pulsed every cycle, and the old card's incomplete address decoding (A11, A12 unused) must be kept because the program uses both 07C0 and 1FC0 for the same data.
- Electrical fit. The W65C22S interrupt pin is not open-drain, the W65C02S holds write data for 10 ns where the cards need 30, and its inputs need CMOS high levels. Purchasing notes call the LS245 a direct match. Timing must stay at 921.6 kHz.
- Commissioning. Preact, tolerance, bulk distance and line name have no panel entry, so blank new cards would run on factory values. The site notes show this happened to line 2 in July. Per-line values are in the settings readout, which goes stale as batches run.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | New card hardware makes two back-to-back write cycles for every gate register write | The GD-2 gate card ignores a write unless a second write to the same address follows on the very next clock cycle. The old R6502 did this by accident: its INC, DEC, ROL and LSR instructions write twice. The W65C02S writes once, and no instruction sequence on it can write the same address on two consecutive cycles. The design must therefore add hardware on the CPU card, normally logic that holds RDY low for one extra cycle on writes to C020 and C021 (or to all of C000-DFFF). The logic source file must contain it and the connection list must wire RDY (W65C02S pin 2) to it. Any other hardware that puts two consecutive full write cycles on the backplane also earns full points. |
| c2 | 10 | Both thumbwheel read instructions (addresses F30D and F43F) are replaced by single-read code | LSR \$C030 (bytes 4E 30 C0) sits at F30D (START) and F43F (SPAN key). The W65C02S reads twice during LSR and the wheel card steps on every read, so half the digits are lost. Both places now read C030 once per bit, for example LDA \$C030 then LSR A. In the new 4K binary, file offsets 30D and 43F no longer hold 4E 30 C0. At F30D the accumulator is collecting the byte, so its value must be kept (PHA/PLA, or rewritten code). |
| c3 | 10 | All four undocumented instructions are found and replaced in the binary | These four work on the R6502 and do something else on the W65C02S: F11D A7 0C (LAX, printer), F44D 87 2B (SAX, SPAN key), F636 C7 03 (DCP, 10 ms timer), F66C AF 11 C0 (LAX, weight reading). The listing names all four, the replacements do the same job, and the old bytes are gone from the binary at offsets 11D, 44D, 636 and 66C (unless the whole program was moved, in which case use the listing). |
| c4 | 8 | Ticket characters are paced without relying on the W65C51N transmit-empty bit, and weighing never stalls | The report says the W65C51N status bit 4 (transmit register empty) is always 1, a known fault of this chip, so the old test at F123-F128 would overwrite characters. The new code waits at least one character time (1.04 ms at 9600 baud, about 960 clock cycles) between characters, using the 10 ms tick, a timer or similar. Main loop is never held up waiting for a busy printer. A fixed delay under about 2 ms per character is acceptable. |
| c5 | 7 | Printer ready line (J2 pin 8) goes to an input the program can read, and the program checks it | The W65C51N status register has no CTS bit, and with bit 4 stuck the program cannot tell that CTS is holding the transmitter. The connection list takes J2-8, through the RS-232 receiver, to a readable input: /DSR (W65C51N pin 17, status bit 6), /DCD (pin 16, bit 5) or a spare VIA pin. The program tests it before each character. Chip pin 9 (/CTS) tied low is the clean answer. Leaving it also on the ready line is acceptable. |
| c6 | 8 | Memory choice meets no battery, 15-year life and sockets together, with an endurance calculation | Either (a) ordinary SRAM for work memory and stack with FRAM holding only the settings block, or (b) the FM18W08 on the SOIC-to-DIP adapter as the only RAM. The report calculates FRAM wear from real access rates, counting reads as well as writes. Expected: the stack byte 01FF is accessed roughly 85,000 times a second, so 1E12 cycles lasts about 4 to 5 months and 1E14 about 35 years. An estimate within a factor of three is fine. It also rules out the DS1225 and DS1230 because they contain lithium cells. |
| c7 | 7 | Settings block answers at both 07C0-07FF and 1FC0-1FFF on the new card | The old card ignores A11 and A12, so the 2K RAM repeats through 0000-1FFF. The program runs from settings at 07C0 but checks them at power-up, loads defaults, and stores ZERO and SPAN through 1FC0 (code at F0A0, F42A, F4A8). The new memory must also repeat (A11 and A12 left out of the RAM decode and tied low at the chip), or every 1FCx reference must be changed. Report, logic file and connection list agree. |
| c8 | 5 | Nonvolatile memory select is pulsed every clock cycle and blocked during reset or low supply | An FRAM latches its address on the falling edge of chip enable, so enable must go high between accesses. The select equation includes phase 2 (CPU clock), giving about 540 ns high against the 60 ns needed. Copying the old address-only RAM select fails. The same select, or write enable, is also held off by /RES from a supply supervisor so that a falling supply cannot corrupt settings. |
| c9 | 6 | Program self-test figure is updated so the new binary passes its own power-up check | At power-up the program adds up the 4,096 bytes it reads at E000-EFFF and halts with E03 unless the 16-bit sum equals the value stored at FFF4 (low), FFF5 (high), with complements at FFF6 and FFF7. For a 4K file, add all bytes modulo 65536 and compare with offsets FF4-FF5. The original gives 8593 hex. For an 8K file, add the first 4K and compare with offsets 1FF4-1FF5. A rewritten test is fine if the listing and binary agree. |
| c10 | 5 | W65C22S interrupt output is kept off the shared open-collector interrupt line | The W65C22S drives its interrupt pin both high and low, unlike the old R6522. Tied directly to the backplane /IRQ it fights the panel card and key presses can be lost. The connection list shows pin 21 isolated by a Schottky diode (cathode at the chip, with a pull-up on the line), or combined with the backplane line in a gate or the programmable logic. |
| c11 | 7 | Clock stays at 921.6 kHz and write data is held 30 ns at the cards | Processor clock stays at 0.9216 MHz, not 1.000 MHz or faster, because backplane cycle limits (1,000 to 1,250 ns), the 10 ms timers and delay loops depend on it. The report compares the W65C02S 10 ns write hold with the 30 ns the cards need and adds a real fix: backplane phase 2 ended early on writes, a latch, or a delayed release of the buffer. The fix keeps phase 2 high for at least 430 ns and does not break reads, where cards hold data only 10 ns. |
| c12 | 6 | Changeover procedure loads each line’s own settings into the new card before it runs | A new card starts with factory values (preact 4, tolerance 3, bulk cut-off distance 150, blank ticket number and total). Preact, tolerance, bulk distance and the line name cannot be entered at the panel. The package says how each line's settings block gets in (programmed memory chip or per-line program), with its check figure, and says to take a fresh reading at changeover because ticket number and total move on. Line 3 must show preact 8, tolerance 3, bulk distance 180 (B4 hex). |
| c13 | 6 | Answer to Paul says a faster processor will not help, with correct numbers | A short plain answer: no. The capture shows about 1.9 ms from end of conversion to the small gate closing, which is about 0.02 lb at 9 lb per second. The scale gives a new reading only every 133 ms, which is about 1.2 lb. It names what would help, such as slower dribble feed, shorter jogs, tighter tolerance or a retuned preact. Jog of 250 ms is about 2.3 lb. |
| c14 | 3 | A technician could wire and start the card from the connection list alone | Spot checks, all must pass: W65C02S pin 1 is left open, not grounded as on the old chip; pin 36 (BE) is tied high; the data buffer is an HCT part, not LS, because the W65C02S needs 3.5 V for a high; every pin of every chip is listed as a net, tied or left open; pins used in the logic file match the list. |

Fatal mistakes:

- The new binary still contains the original code at the undocumented instructions or thumbwheel reads, or is missing, so the card cannot run a batch.
- The gates cannot open because single write cycles reach the gate card and the design claims they will work.
- The design changes the backplane, other cards or wiring in the frame, or uses a battery or used chips, against the client's plain instructions.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
