# Configure three scale-house controllers within budget

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › everyday assignment for O\*NET task 7406

> **O\*NET task:** Evaluate factors such as reporting formats required, cost constraints, and need for security restrictions to determine hardware configuration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the hardware configuration of three grain scale-house controllers to meet a co-op's report formats, security rules and spending limit, on the shop's configuration form. |
|:---|:---|
| Employer (invented) | Pinhook Instrument & Computer, LLC, Lafayette, LA |
| To hand over | Excel workbook with three site configuration sheets and a job rollup |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-2603-coteau-prairie**  
> Tuesday, March 17, 2026
>
> **Sergio Sanders** 8:04 AM  
> Jordan, you've got Coteau Prairie. Three scale-house controllers: Rayne, Iota, Gueydan. Joyce Hudson's requirements (Rev B) and her report samples are in the job folder with Tariq's survey.
>
> **Sergio Sanders** 8:06 AM  
> Work out the hardware configuration for each site from what they have to print, what their insurer wants locked down and what the board will pay. SH-400 parts only, per EG-400 Rev 7. Put it on the CF-12: one Excel workbook, a filled site sheet for each controller plus the rollup.
>
> **Donna Ross** 8:11 AM  
> I quote straight off the rollup. March price list, list sell, no discount. Their \$11,400 is a hard stop. Show how far down Joyce's wish list in 6.2 we get and what's left over.
>
> **Jose Nakamura** 8:15 AM  
> I build straight off the site sheets. So slots, jumpers, what plugs into which port with which cable, firmware settings, all of it. Don't leave a port blank, tell me if it's off.
>
> **Jose Nakamura** 8:16 AM  
> Parts need to be on my bench May 15. Give me what we're short and the last day to order each one. The stock counts on the price list are good as of Friday, and nothing else is spoken for.
>
> **Sergio Sanders** 8:20 AM  
> Keep the "why this one" column short but fill it in. The co-op's treasurer will ask why Iota isn't the same box as Rayne, and I'd like the answer on the page.
>
> **Sergio Sanders** 8:21 AM  
> Name it Job2603_CF-12.xlsx. Thursday noon is fine. Their board meets on the 26th.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CF-12\_Rev4\_Configuration\_Form.xlsx](inputs/CF-12_Rev4_Configuration_Form.xlsx) · Excel workbook, 12 KB
- [CPG-2026-03\_RevB\_Requirements.pdf](inputs/CPG-2026-03_RevB_Requirements.pdf) · PDF, 60 KB
- [EG-400\_Rev7\_Configuration\_Guide.pdf](inputs/EG-400_Rev7_Configuration_Guide.pdf) · PDF, 91 KB
- [Job2603\_Site\_Survey.xlsx](inputs/Job2603_Site_Survey.xlsx) · Excel workbook, 13 KB
- [PL-2026-03\_Price\_List.xlsx](inputs/PL-2026-03_Price_List.xlsx) · Excel workbook, 11 KB
- [Report\_Samples\_R1\_R3\_R4\_R6.pdf](inputs/Report_Samples_R1_R3_R4_R6.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Job2603\_CF-12.xlsx](output/Job2603_CF-12.xlsx) · Excel workbook, 34 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Coteau Prairie is on the CF-12: a site sheet each for Rayne, Iota and Gueydan, plus the rollup. The quote comes to **\$11,271, which is \$129 under their \$11,400 limit**.
>
> **Donna: price** (list sell, before freight, sales tax and installation)
>
> | | Sell | Running total |
> |---|---|---|
> | Rayne | \$4,298 | \$4,298 |
> | Iota | \$2,975 | \$7,273 |
> | Gueydan | \$3,289 | \$10,562 |
> | 6.2(a) One spare drive of each size | \$709 | **\$11,271** |
>
> - **Wish list:** it stops at (a). The battery modules in (b) are \$735 and would put us \$606 over. Joyce asked us not to skip ahead, so the spare printer in (c) is out too.
> - **Before you share it:** the sheets show our cost and margin. Take those columns out before anything goes to the co-op.
>
> **Jose: short parts**
>
> | Part | Order | Last day |
> |---|---|---|
> | CM-2 | 1 | Fri Apr 3 |
> | SH-420 | 1 | Fri Apr 10 |
> | CL-2 | 1 | Fri Apr 17 |
> | POE-4 | 1 | Fri Apr 17 |
> | SSD-960 | 2 (1 is the spare) | Fri Apr 24 |
> | USB-LK | 1 | Fri Apr 24 |
> | SSD-480 | 1 (the spare) | Fri May 1 |
>
> - **CM-2 is the tight one:** April 3 is Good Friday, so place it by Thursday, April 2. That is five working days after the board votes.
> - **Don't substitute the CM-2W:** we have three in stock, but it has built-in Wi-Fi, which the insurer rules out.
>
> **Sergio: why the boxes differ**
> - **Iota:** it has one scale, two cameras and a ticket printer with a serial port, so two cards cover it. Rayne needs four cards and the disc writer. The smaller box saves \$410 in chassis and build.
> - **Gueydan:** it has one scale but still needs the bigger box. Its display is 20 mA and its printer is parallel only, so it takes three cards. Replacing the printer to fit the small box would cost at least \$132 more and use the last serial port.
>
> **To confirm before the build**
> 1. **Tariq:** are the DB9 connectors on the scales, meters and label printers female? The survey doesn't say, and our cables need them to be.
> 2. **Jose:** does our image give the cameras network addresses on the PoE ports? They are set to DHCP, and the guide doesn't say. If not, set fixed addresses on the bench.
> 3. **Joyce:** is it all right for Iota and Gueydan to send their daily reports to Rayne each night? Her R6 lists only ticket PDFs, but the examiner's disc needs both. I set it up that way.
>
> I put "Jordan" under Configured by and "A" for the revision; change either if you do it differently.
>
> The workbook is `output/Job2603_CF-12.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Each controller's parts, ports, cables and settings match the site survey, the insurer's rules and the company guide. The \$11,271 total and order dates check out, and the open questions are clearly flagged for the bench.
- **Nothing** (counts). Each controller meets the printing, security and storage needs. The \$11,271 quote is under the \$11,400 limit, every port is accounted for, and shortages carry correct order dates. The few open site questions are clearly flagged.
- **Nothing**. Each controller has the right parts, ports, cables and security settings. The \$11,271 quote adds up and stays under the \$11,400 limit. Short parts and order dates are correct, and open questions are clearly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to quote, order and build from. Each site's hardware fits its equipment and the insurer's rules. The \$11,271 total, with spare drives, leaves \$129 under the limit, and the order dates are right. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every part, jumper, port and cable choice fits the customer's needs and the company's rules, and the \$11,271 quote can be used directly. | Every site is configured correctly to the rules, down to each port, jumper and cable, and the price stays under the hard limit. | Every site is configured correctly down to each port, jumper and cable, and the quote lands at \$11,271 with the wish list stopped in order. |
| What holds it back | Some open checks, such as cable connector gender and camera addressing, sit in notes at the bottom of the rollup instead of beside the affected ports. | Open questions on cable connector gender and camera addressing sit in notes at the bottom of the rollup, where the bench could miss them. | Open questions on cable connector gender and camera addressing sit in notes at the bottom of the rollup, where the bench builder could miss them. |
| Why this grade | All three controllers are configured correctly, the price stays under the hard limit, and the wish list stops where it should. It also catches traps many would miss, including the Good Friday order date and the monthly disc size. | Parts, wiring, storage, power, price and order dates all check out against the source files. It avoids the traps, explains each choice briefly, and flags a holiday deadline that most people would miss. | The parts, storage sizes, power, prices and order dates all check out against the guide and price list. It avoids the traps, explains each choice briefly, and flags the Good Friday order deadline most people would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The parts, wiring, settings, drive sizes, prices and order dates agree with the customer's requirements and company guide. The quote is \$129 under the limit, and the few open questions are clearly flagged for the right people.
- **Nothing** (counts). Parts, wiring, settings, drive sizes, power and prices agree with the guide, survey and price list. The \$11,271 total is under the limit, order dates are right, and open questions are clearly flagged for confirmation before the build.
- **Nothing**. Parts, ports, prices, drive sizes, power and order dates all agree with the customer's requirements, survey and price list. The quote is under the limit, and the few open questions are clearly flagged to the right people.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All three controllers are configured correctly, with every port, cable and setting listed. The \$11,271 quote and the order dates match the price list, and open questions are flagged before the build. No mistakes were found.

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
| What it does best | Every site's cards, jumpers, ports, cables and settings follow the guide and survey, and the price stops correctly at \$11,271. | Every card, jumper, port, cable and drive size checks out against the guide, survey and price list, and the quote lands correctly at \$11,271. | Every part, port, jumper, cable and firmware setting is correct for each site, and the price stops at the right wish-list item. |
| What holds it back | Cable connector gender and camera network addressing are left for others to confirm, and printed pages are small and dense. | Cost and margin columns sit beside the sell prices, so someone must strip them out before the co-op sees the sheets. | Cost and margin columns sit beside customer-facing explanations, so someone must strip them before the treasurer can see the page. |
| Why this grade | All three designs work, meet the insurer's rules and fit the budget. The builder, the salesperson and the treasurer each get what they asked for, and it flags traps most people would miss, such as the Good Friday order date. | The builder, the quoter and the treasurer each get a correct, usable answer. It avoids the traps in the files and flags real unknowns, such as connector type and the Good Friday order date, which many would miss. | All three controllers are configured correctly, the quote is \$129 under the hard limit, and shortages and order dates are right. It also catches a holiday deadline, cable connector doubts and a camera addressing gap many would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out each site's cards from the survey and EG-400 before opening the work. Rayne needs 4 cards plus the disc writer (SH-420), Iota 2 cards (SH-410), Gueydan 3 cards (SH-420). All match.
- Checked slot rules: PoE in slot A, parallel card in C or D, COM numbering, and SER-22 port order (COM3/4 RS-232, COM5/6 RS-422). Correct.
- Checked jumpers: ACT for the passive 20 mA displays, RT on for Iota's scale at 210 ft, RT off for the send-only display. Correct.
- Compared every port row with the survey for tag, settings, run and cable. All match, no port is blank, and each site keeps at least one serial port open.
- Recalculated drive sizing: photo average 1.80 MB; totals 418.3, 205.6 and 118.0 GB; minimum drives 598, 294 and 169 GB. The 960, 480 and 240 GB drives are right.
- Checked the examiner's disc: August for all three sites is 1.05 GB, too big for a CD-R and fine on a DVD-R. ODD-DV is right.
- Recalculated supply loads x 1.25: 88.1, 51.25 and 58.75 W. PS-120, PS-60 and PS-60 are right.
- Compared every part's cost, sell price, stock, lead time and source with PL-2026-03 by script. No differences.
- Re-added prices: \$4,298 + \$2,975 + \$3,289 = \$10,562; spares \$709 bring it to \$11,271, leaving \$129. Batteries would be \$606 over. Correct.
- Recalculated shortages and order-by dates back from May 15. All seven short parts, quantities and dates are right, and April 3, 2026 is Good Friday.
- Checked the side claims: \$410 chassis and build saving, \$132 printer-swap penalty, SER-22 \$70 more, ODD-BD \$97 more. All correct.
- Checked S1 to S7 on each sheet against the requirements and EG-400 section 6. All are covered with settings.
- Checked formulas, SUMIF ranges and stored values, and looked at six of the 14 page images, including each site's first page and both rollup pages. No errors or unreadable parts.
- Compared message.md with the workbook. Figures, dates and claims agree.

Inspector 2:

- Storage: averaged the 32 test shots (1.80 MB), applied 2025 loads +15% flat for 7 years, added 40 GB system space and the other sites' PDFs at Rayne. Totals are 418.3 / 205.6 / 118.0 GB, so 960 / 480 / 240 GB drives at the 70% limit. Matches.
- Cards and slots: worked out each site independently against EG-400 Rev 7 (PoE in slot A, parallel in C or D, one spare serial port, SH-410 two-slot limit, CM-2 limits). The same configuration results at all three sites.
- Jumpers and port numbers: ACT for the passive 20 mA displays, RT on for Iota's scale at 210 ft, RT off for its display, COM and LPT numbering. All follow the guide.
- Port tables: compared every tag, run length and serial setting with the site survey by script. No mismatches, and every port is listed with a state.
- Cables: checked lengths and connectors for each serial and parallel device, including CBL-P25 for Iota's DB25F printer and CBL-S50 for the 42 ft run. Correct.
- Supplies: recalculated 88.1 / 51.25 / 58.75 W. PS-120 / PS-60 / PS-60 is right.
- Prices: compared every description, cost and sell price with PL-2026-03 by script. No differences. Site totals are \$4,298 / \$2,975 / \$3,289, or \$10,562 together.
- Wish list: spare drives \$709 bring the total to \$11,271, leaving \$129. Batteries at \$735 go \$606 over, so stopping at 6.2(a) is right.
- Shortages: recalculated needed, on hand and to order for every part, and the order dates back from May 15. All match, and April 3, 2026 is Good Friday.
- Examiner's disc: August for all three sites +15% is 1.05 GB, too big for a CD-R and fine on a DVD-R. Correct.
- Security S1 to S7: checked hardware and firmware settings on each sheet against the requirements. All covered.
- Comparison claims (\$410 smaller-box saving, \$132 printer replacement, \$70 SER-22, \$97 ODD-BD, 87% / 86% / 49% drive fill): all reproduce.
- Message figures compared with the workbook: they agree. Page images viewed (7 of 14) showed no cut-off or overlapping content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rayne: SH-420, CM-2, POE-4 (slot A), SER-4, CL-2, PAR-2 (slot C or D), 2 x SSD-960 mirrored, ODD-DV, TPM-2, INT-1, USB-LK, PS-120, 3 CBL-S25, 1 CBL-S50, 2 CBL-PAR10, KIT-M, LAB-4. Sell \$4,298, cost \$2,757. Four RS-232 devices (label printer cannot use USB, S4), two parallel-only printers, two passive 20 mA displays (CL-2 jumpers ACT), four PoE cameras fill all four slots; write-once disc needs the optical bay.
   - The work **agrees**
2. Iota: SH-410 two-slot, CM-2, POE-2 (slot A), SER-22 (slot B), 2 x SSD-480 mirrored, TPM-2, INT-1, USB-LK, PS-60, 2 CBL-S25, 1 CBL-P25 (DB25 ticket printer), KIT-M, LAB-2. Sell \$2,975, cost \$1,909. Indicator at 210 ft must use RS-422 (RT jumper on), display at 260 ft RS-422 (RT off); three RS-232 devices plus one open port; SER-22 combines both so two slots are enough and no disc is needed there.
   - The work **agrees**
3. Gueydan: SH-420, CM-2, POE-2 (slot A), CL-2 (ACT), PAR-1 (slot C or D), 2 x SSD-240 mirrored, TPM-2, INT-1, USB-LK, PS-60, 1 CBL-S25, 1 CBL-PAR10, KIT-M, LAB-4. Sell \$3,289, cost \$2,110. Keeping the parallel printer is cheaper than PRN-IMP plus a two-slot chassis, which would also leave no open serial port.
   - The work **agrees**
4. Processor is CM-2 at all sites: PDF/A (R2) rules out CM-1, the no-radio rule (S1) rules out CM-2W, and CM-3 is not needed. TPM-2 with software encryption meets S2, so SED drives are not needed.
   - The work **agrees**
5. Drive sizing at 7.4 MB per load (4 x 1.80 + 0.2), loads + 15%, 7 years, + 40 GB system, / 0.70: Rayne about 598 GB including 6.6 GB of PDFs from the other sites (588 without), so 960; Iota about 294 GB, so 480; Gueydan about 169 GB, so 240. Peak August disc is about 1.05 GB, so DVD-R is enough and CD-R is not.
   - The work **agrees**
6. Supply check: Rayne 70.5 W x 1.25 = 88.1 W (PS-120); Iota 41.0 W x 1.25 = 51.3 W (PS-60); Gueydan 47.0 W x 1.25 = 58.8 W (PS-60).
   - The work **agrees**
7. Three controllers sell for \$10,562 (cost \$6,776). Wish item (a), one spare SSD of each size, adds \$709, for \$11,271 and \$129 left under \$11,400 (cost with spares \$7,237, margin about 35.8%). Item (b), three BAT-24 at \$735, does not fit, so the list stops there.
   - The work **agrees**
8. Parts short including spares, one each except two SSD-960, with last order dates for May 15: CM-2 Apr 3 (6 wk), SH-420 Apr 10 (5 wk), POE-4 and CL-2 Apr 17 (4 wk), SSD-960 x 2 and USB-LK Apr 24 (3 wk), SSD-480 May 1 (2 wk).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
