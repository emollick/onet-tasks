# Select instrumentation for an endurance test stand

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21985

> **O\*NET task:** Select electronics equipment, components, or systems to meet functional specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose sensors, data acquisition modules, power supply and cables for a belt loader test stand from an approved parts library, checking each against the functional specification. |
|:---|:---|
| Employer (invented) | Brannock Ground Support Equipment, Atlanta, GA |
| To hand over | Excel workbook: selection schedule, error and power calculations, channel assignments, parts list |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Stand 7 review: notes and action item**  
> Tuesday, August 11, 2026, Product Test Lab, Atlanta  
> Present: Sven Flores, Russell Roberts, Andre Gordon, Keoni Banks, Luz Phillips (notes)  
> Sent to: Kwame Begay. Copy: Christine Vega, Purchasing
>
> Kwame, we missed you today and hope the training went well. It was a good meeting. Everyone is happy with the stand and the tag list is now frozen.
>
> **What we settled**
> - Sven's functional spec went to Rev B this afternoon. That is the one to work from.
> - Andre taped the cable routes last week and they are on his layout drawing.
> - Keoni counted the cage on Monday and pulled the approved parts library for you.
> - Russell would like one shelf spare of each pressure transmitter, since those are what we always lose. No other spares.
>
> **Action item: Kwame, by Wednesday, August 19**  
> Please select the instrumentation for Stand 7: the sensor for each of the 12 tags, the DAQ chassis and modules, the 24 V supply and anything it has to feed, and the sensor cordsets.
>
> Please send it as one Excel workbook with:
> 1. The selection schedule: for each tag and each piece of shared equipment, the part number, how it measures up to the spec, and a line on why it beat the nearest alternative.
> 2. The error figures for each channel and the 24 V loading, with live formulas so Sven can change a number.
> 3. The slot and channel assignments, so Andre can start on the wiring.
> 4. The parts list, showing what comes from the cage and what we buy. Christine will place the order from it on Friday the 21st.
>
> Sven signs the selections off and builds his test plan around them.
>
> Everything is in the folder: TS-07 Rev B, drawing TL-2607, the library extract, and the Corvane, Lindqvist, Bexley and Stannard datasheets.
>
> Thank you, Kwame. Stands 5 and 6 have run so well because of the care you took with them, and we are glad this one is in your hands.
>
> Luz  
> luz.phillips@brannockgse.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Approved\_parts\_library\_Stand7\_extract.xlsx](inputs/Approved_parts_library_Stand7_extract.xlsx) · Excel workbook, 27 KB
- [Bexley\_BX\_power\_datasheet.pdf](inputs/Bexley_BX_power_datasheet.pdf) · PDF, 46 KB
- [Corvane\_CX\_DAQ\_datasheet.pdf](inputs/Corvane_CX_DAQ_datasheet.pdf) · PDF, 48 KB
- [Lindqvist\_LQ\_transducer\_datasheet.pdf](inputs/Lindqvist_LQ_transducer_datasheet.pdf) · PDF, 47 KB
- [Stannard\_ST-E\_power\_datasheet.pdf](inputs/Stannard_ST-E_power_datasheet.pdf) · PDF, 44 KB
- [TL-2607\_Stand7\_device\_layout.pdf](inputs/TL-2607_Stand7_device_layout.pdf) · PDF, 43 KB
- [TS-07\_Functional\_Specification\_RevB.docx](inputs/TS-07_Functional_Specification_RevB.docx) · Word document, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Stand7\_instrumentation\_selection.xlsx](output/Stand7_instrumentation_selection.xlsx) · Excel workbook, 51 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Luz, the Stand 7 selection workbook is ready for Sven to review. All 12 channels come in under their error limits, and every part is status A and meets TS-07 Rev B.
>
> - **Chassis:** CX-CH8, with six modules and two empty slots.
> - **24 V supply:** ST-E120-24. The load is 3.26 A, which is 65% of what it delivers at 50 °C. The BX-DR120-24 we usually use would be at 87% once derated, over the 80% limit.
> - **Order:** 17 lines, \$5,955 at list. The longest lead is 4 weeks, so if Christine orders on August 21 everything is due by September 18.
> - **Spares:** one of each of the three pressure transmitters, as Russell asked.
>
> **Before Friday the 21st**
> - **Sven, PT-101:** section 8.3 points to the DM4-5000-S4-C, so the list buys two for \$424. The KP30-5000-S4-MA also passes and one is in the cage, so we would buy only one, for \$268. Its error is 20.8 psi instead of 24.0. I followed 8.3 as written; tell Christine if you prefer the KP30.
> - **Andre, cabinet:** the 8-slot chassis is 266 mm wide and needs 50 mm clear above and below. I had no cabinet drawing, so please confirm it fits.
> - **Keoni, cage stock:** please set aside the cage quantities now. This build takes the last KP30-0100-S4-MA, CX-TC4, CX-CTR4, 15 m M12-4 cordset and 10 m type K cable.
>
> **Two tight margins**
> - **IT-110 converter:** it runs at 79% at the 650 A start current and reaches the 80% limit at 660 A. Above that, use the BX-15D-330 (\$88).
> - **ST-112 gap:** the worst-case gap is 3.2 mm and the sensor is assured to 3.24 mm, so the bracket must be set carefully. The NV12-06-PF (\$52) allows 4.86 mm if the bracket can't hold that.
>
> **Assumptions**
> - For the 4-20 mA channels, I spread the module error over the 16 mA span.
> - I numbered slots and channels from 1, left to right.
> - Device pin numbers appear only for IT-110, because the folder doesn't give the others.
>
> Changing a yellow input updates the errors, loading, cordset lengths, quantities and cost. The written reasons do not update. I left the "Prepared by" and approval lines blank for signature.
>
> The workbook is `output/Stand7_instrumentation_selection.xlsx`.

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

- **Nothing**. Every chosen part meets the specification and follows its selection rules. Stock, prices and delivery times match the parts library, the calculations are live and correct, and the order list and wiring assignments are ready to use.
- **Nothing** (counts). All twelve sensors and the shared equipment meet the specification. The error, power and cost sums check out, the order list matches the store count, and the few judgement calls are flagged to the right people.
- **Nothing**. Every part chosen meets the specification and follows its selection rules. The error, power, cable length and cost figures check out, and the order list and wiring assignments are complete enough to sign, buy and build from.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Every sensor, module, power unit and cable chosen meets the specification and follows its selection rules. The error and power sums are live and correct, and the \$5,955 order matches the library's stock, prices and lead times. No mistakes were found.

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
| What it does best | Every part chosen meets the spec and the house selection rules, with live error, loading and buy-quantity calculations that trace to the datasheets. | Every sensor, module and supply choice is right under the spec's own rules, backed by live error and loading formulas and checked alternatives. | Every sensor, module and supply choice follows the spec's own selection rules, with correct live error and loading sums behind each one. |
| What holds it back | The schedule and alternatives tabs are dense, and swapping a part means changing its details by hand in several tabs. | Swapping a part means retyping its number and figures across several tabs, and the written reasons do not update. | Reasons and part descriptions are typed text, so swapping a part means editing several tabs by hand. |
| Why this grade | All twelve sensors and the shared equipment are correct, avoiding many tempting wrong parts. The order list is ready to use, and close margins and a cheaper option are flagged to the right people. | All twelve sensors and the shared equipment meet the spec, avoiding traps such as heat-derated supplies and late deliveries. The order list is ready to use, and each person is told what to check before Friday's order. | All the part choices I checked against the spec, library and datasheets hold up, including the easily missed ones. Purchasing can order from it, the wiring can start, and it flags the few decisions people still need to make. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every part chosen meets the specification and follows the rules on stock, price and delivery. The error, power, cable and cost figures agree with the datasheets, and the order list and wiring assignments are complete.
- **Nothing** (counts). Every part chosen meets the specification and follows its selection rules. The error figures, power loading, cable lengths, stock counts and order total match the source documents, and the open choices are clearly flagged for the right people.
- **Nothing**. I reworked the part choices, error sums, power loading, cable lengths and order total from the source documents, and all agreed. All four requested sections are there, and tight margins are flagged to the right people.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook picks a suitable part for all 12 measurements and the shared equipment, with correct error, power and cable figures and an order list ready to use. It flags the tight margins clearly, and checking it against the source documents turned up nothing wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every part choice follows the specification's own rules, avoids the tempting wrong parts in the cage, and is backed by live error and loading calculations. | Every sensor, module and supply choice follows the spec's rules correctly, with live error and loading sums and a clear reason against the nearest alternative. | Every sensor, module, supply and cable choice follows the spec's rules correctly, with live calculations and the rejected alternatives shown. |
| What holds it back | The schedule and wiring tabs are dense, and swapping a part means retyping its number and figures on several tabs. | The written reasons and part details are typed text, so swapping a part means hand-editing several tabs. | Written reasons and rejected-part verdicts are typed text, so swapping a part means editing several tabs by hand. |
| Why this grade | All twelve sensors, the equipment, cables and order quantities check out against the specification. It also flags tight margins and a cheaper option for the right people, which most professionals would not do so completely. | All twelve sensors and shared equipment are correctly chosen, avoiding tempting wrong parts in stock. The order list is ready to use, the sums are live, and tight margins are flagged to the right people. | All the parts are right, including the easily missed traps such as heat-reduced power supply capacity and cable length. The order list is ready to use, and each colleague is told exactly what to check before ordering. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Selected all 12 sensors myself from TS-07 Rev B and the library (range, proof, response, port, connector, IP, status, lead, rule 8.3): all 12 part numbers match
- Recalculated the section 9 errors for all 12 channels: all match, worst is PT-101 at 23.99 psi against 30
- Checked the module and chassis choice for simultaneous sampling, spare channels, empty slot, Ethernet and 5-week lead: correct
- Added up the 24 V load at datasheet maximum: 3.260 A, 65% on the ST-E120-24 and 87% on the derated BX-DR120-24, as stated
- Worked the IT-110 converter rail: 28 + 650/5000 = 158 mA, 79% of 200 mA, reaching 80% at 660 A, as stated
- Worked the cordset lengths from TL-2607 plus 1.5 m and the next size up: all 11 match
- Compared every cage quantity, price, lead time, maker and status in the parts list and the alternatives tab with the library by script: no differences
- Re-added the order: 17 lines, 18 pieces, \$5,955, last delivery 18 Sep 2026; spares are one of each pressure transmitter
- Checked the slot and channel map, scaling, IT-110 pinout and wiring notes against the datasheets: consistent
- Recalculated the workbook with changed inputs (cable allowance, start current, order date, spares, RTD module error): results and pass/fail flags followed correctly, and the missing-item check tripped when a new cordset was needed
- Viewed the page images of the Summary, Selection, Slots and Parts list tabs: readable, nothing lost
- Checked the claims in message.md against the workbook and inputs: all true

Inspector 2:

- Worked out all 12 sensor selections independently from TS-07 Rev B and the library (range, proof, response, port, connector, IP, status, lead, the 8.3 cage/price rule): all match.
- Recalculated every channel error by section 9 (PT-101 24.0 psi, PT-102 12.5, PT-103 0.415, TE-104 0.398, LC-108 3.06, ZT-109 0.113, IT-110 5.16, ET-111 0.377 and the rest): all match and are inside their limits.
- Re-added the 24 V load: 3.26 A, 65% on ST-E120-24 and 87% on the derated BX-DR120-24: correct.
- Checked the ±15 V converter: 28 mA + 650/5000 = 158 mA, 79% of 200 mA, with 80% reached at 660 A: correct.
- Checked the DAQ choice (simultaneous sampling, one module per signal, spare channels, empty slot, CX-BR2 at 9 weeks, CX-CTR2 status N, CX-CH8U USB): correct.
- Checked cordset lengths against TL-2607 plus 1.5 m, with connector, shield and jacket: all 11 correct.
- Compared the parts list with the library by script (cage quantity, price, lead, maker, status): no differences. 17 lines, \$5,955, 18 pieces to buy, last due 18 September: correct.
- Compared the alternatives tab with the library, and checked its rejection reasons and errors: no wrong figures found.
- Checked slot and channel assignments, scaling, IT-110 pinout and arrow direction, active and loop-powered wiring, and shield and clearance notes against the datasheets: consistent.
- Recalculated the workbook in LibreOffice: every stored value reproduced, with no formula errors.
- Changed inputs (start current, error limit, cage counts, cabinet temperature, cordset route): results followed. A route needing a 20 m cordset not on the list drops out of the cost, but the 'Selected items not on this list' check shows 1.
- Viewed the page images of seven of the eight tabs: readable, with no overlaps or cut-off text that matters.
- Checked the message against the workbook and inputs: its figures, dates and last-in-cage items are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pressure, quantity 2 each with the spare: PT-101 = DM4-5000-S4-C (error about 24.0 psi against 30; KP30-5000 also fits but the cage holds 1 of 2, so lowest list price wins). PT-102 = KP30-3000-S4-MA (about 12.5 psi against 18; cage holds 3). PT-103 = KP30-0100-S4-MA (about 0.42 psi against 0.6; proof 300 psi against 240, where DM4-0100 at 200 psi fails).
   - The work **agrees**
2. Temperature: TE-104 = PR-A4-N4-040 (Class A, 4-wire, 4 in; error 0.40 C against 0.5; Class B gives 0.74). TE-105 and TE-106 = TK-RU-M6, insulated type K M6 ring (about 2.56 C against 3.5; cage holds 4). TE-107 = PA-B4-WM (about 0.58 C against 1.0; in cage).
   - The work **agrees**
3. LC-108 = AS2-3000-M (about 3.1 lbf against 6; safe overload 4,500 lbf). ZT-109 = TW2-040-MA (about 0.113 in against 0.15; lowest list price of those that fit). ST-112 = NV12-04-PN (4 mm x 0.81 = 3.24 mm against 3.2 mm; 480 Hz at 3,600 rpm against 1,000 Hz; error 0.72 rpm).
   - The work **agrees**
4. IT-110 = LQ-C500 (+/-800 A, about 5.2 A error against 8; LQ-C1000 gives about 9.7 A). It needs +/-15 V: 28 mA + 650/5000 = 158 mA on the loaded rail, so BX-15D-200 at 79%. ET-111 = LQ-V150-D (about 0.38 V against 0.6; LQ-V300 gives about 0.76 V).
   - The work **agrees**
5. DAQ: CX-CH8 chassis with six modules: CX-AI8C (PT-101, PT-102, PT-103, ZT-109, ET-111), CX-AI4V (IT-110), CX-TC4 (TE-105, TE-106), CX-RTD4 (TE-104, TE-107), CX-BR4 (LC-108), CX-CTR4 (ST-112). Two slots stay empty. CX-CH6 leaves none, CX-CH8U is USB, and CX-BR2 has a 9-week lead.
   - The work **agrees**
6. 24 V load = 1.01 A chassis and modules + 0.16 A sensors + 0.29 A DC/DC converter + 1.80 A other loads = 3.26 A, so at least 4.08 A must be available at 50 C. ST-E120-24 gives 5.0 A (65% loaded). BX-DR120-24 derates to 3.75 A (87%) and fails. BX-DR240-24 works but lists higher.
   - The work **agrees**
7. Cordsets (route + 1.5 m, next standard length): LC-M4S-PUR-10 x4 (PT-101, PT-103, TE-104, ST-112), LC-M4S-PUR-15 x2 (PT-102, ZT-109), LC-M4S-PUR-05 x1 (TE-107), LC-M5S-PUR-05 x1 (IT-110), LC-M8S-PUR-15 x1 (LC-108), LC-TCK-PUR-10 x1 (TE-105), LC-TCK-PUR-05 x1 (TE-106). ET-111 needs none.
   - The work **agrees**
8. Parts list. Buy: DM4-5000-S4-C x2, KP30-0100-S4-MA x1, LC-M4S-PUR-15 x1, and one each of PR-A4-N4-040, AS2-3000-M, TW2-040-MA, LQ-C500, LQ-V150-D, NV12-04-PN, CX-CH8, CX-AI8C, CX-AI4V, CX-RTD4, CX-BR4, ST-E120-24, BX-15D-200, LC-M8S-PUR-15. From the cage: KP30-3000-S4-MA x2, KP30-0100-S4-MA x1, TK-RU-M6 x2, PA-B4-WM, CX-TC4, CX-CTR4, LC-M4S-PUR-15 x1 and the other cordsets. All lead times are 4 weeks or less.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
