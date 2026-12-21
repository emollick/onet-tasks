# Specify a lift station control panel

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Commercial and Industrial Equipment](../README.md) › everyday assignment for O\*NET task 898

> **O\*NET task:** Determine feasibility of using standardized equipment or develop specifications for equipment required to perform additional functions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether the company's standard pump control panel can do everything a condominium wants at its sewage station, then specify and list parts for the panel needed. |
|:---|:---|
| Employer (invented) | Tatnuck Pump & Control Co., Inc., Worcester, MA |
| To hand over | Equipment specification (Word) and priced materials list (Excel) |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **25 minutes**, so 96.8% of a person's time is saved (three judges: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Tesfaye, Service Manager <mtesfaye@tatnuckpump.com>  
> **To:** Miguel Garrett <mgarrett@tatnuckpump.com>  
> **Date:** Tuesday, July 14, 2026, 7:52 AM  
> **Subject:** Harding Meadow lift station: standard DP-2 or a special?
>
> Miguel,
>
> Harding Meadow, the condos in Holden, wants a new control panel at their lift station. Crystal Bishop's email lists what they want it to do. Beatriz surveyed the station last Thursday, and her form is in the folder.
>
> Please work out whether our standard DP-2 can do this, with or without the standard options. If it can't, write the spec for the panel we need to build instead. Follow the rules in TD-104, keep the standard DP-2 parts where they work, and use only parts on the approved list.
>
> I need two files:
>
> 1. **Equipment specification, ES-26-14, in Word.** I'll quote from it and Jeremy will build from it. Start with your answer on the DP-2 and why. Then take Crystal's nine items one by one, so I can tell her what she's getting. After that, give Jeremy what he needs: ratings and settings, the main components, the full controller point list, the sizing (24 volt supply, battery, transformer, rail space, level sensor loop), and the alarm list showing who gets each text. Include the field work at the station too.
>
> 2. **Materials list in Excel, for Kayla.** Everything in the finished panel plus the field parts, with our part numbers, quantities, our cost and a total. Show what's on the shelf and what has to be ordered, with lead times. Leave labor out. I'll add that.
>
> Crystal wants it running by the end of October. Assume Kayla can place orders on Monday, July 27, and tell me if the parts and shop time fit.
>
> I'd like both by noon Friday.
>
> Thanks,  
> Michelle
>
> **In the folder:**
> - Bishop_email_2026-07-06.eml
> - Harding_Meadow_survey_FS-3_2026-07-09.pdf
> - TD-104_DP-2_standard_panel_RevF.pdf
> - TD-110_panel_component_data_RevD.pdf
> - Approved_parts_list_2026-07-13.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Approved\_parts\_list\_2026-07-13.xlsx](inputs/Approved_parts_list_2026-07-13.xlsx) · Excel workbook, 15 KB
- [Bishop\_email\_2026-07-06.eml](inputs/Bishop_email_2026-07-06.eml) · email, 3 KB
- [Harding\_Meadow\_survey\_FS-3\_2026-07-09.pdf](inputs/Harding_Meadow_survey_FS-3_2026-07-09.pdf) · PDF, 9 KB
- [TD-104\_DP-2\_standard\_panel\_RevF.pdf](inputs/TD-104_DP-2_standard_panel_RevF.pdf) · PDF, 15 KB
- [TD-110\_panel\_component\_data\_RevD.pdf](inputs/TD-110_panel_component_data_RevD.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ES-26-14\_Harding\_Meadow\_equipment\_spec.docx](output/ES-26-14_Harding_Meadow_equipment_spec.docx) · Word document, 328 KB
- [ES-26-14\_Harding\_Meadow\_materials\_list.xlsx](output/ES-26-14_Harding_Meadow_materials_list.xlsx) · Excel workbook, 18 KB

ES-26-14\_Harding\_Meadow\_equipment\_spec.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ES-26-14_Harding_Meadow_equipment_spec.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ES-26-14_Harding_Meadow_equipment_spec.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle,
>
> I've finished the spec (ES-26-14, Word) and the materials list (Excel). **The standard DP-2 can't do this job, with or without options.** The DP-2-D frame suits both pumps, but with the options Crystal needs, it fails all four TD-104 tests for staying standard. The spec is for a special that keeps the DP-2-D power parts, controller and point numbers in the next enclosure up, 36 x 30 x 12 in. It fits between the rack posts.
>
> **Cost:** materials are \$6,852.65 before tax, freight and labor. That is \$5,609.90 for the panel and \$1,242.75 for field parts. Seven items, \$2,669.00, have to be ordered.
>
> **Schedule:** the parts and shop time fit. With orders placed July 27, the enclosure arrives last, on August 31, and the panel is done about September 21. That leaves five and a half weeks for delivery, installation and startup, but I had no field crew time to check against. Ask Kayla to set aside the shelf stock now.
>
> **Tell Crystal before she buys:**
> - **Pump 2 can't warn of a seal leak.** The 2009 pump has no probe. The panel will be ready for one, so the 2027 pump should be bought with a seal probe.
> - **One pump at a time on the generator is automatic only in Auto.** Someone at the panel could still start both in Hand. I specified a warning label on the door.
> - **The light and horn go dark in a power cut.** The texts keep going for at least 4 hours.
>
> **My calls, for you to check:**
> - I listed four new floats, though only the lag float failed. All four cords are from 2009 and share one poured seal, and the floats are the backup if the sensor quits.
> - The amps alarm settings, the 60-second delay on the no-power text and the 10-minute text repeat are starting points to adjust at startup.
> - I added a text for a pump left out of Auto. Crystal didn't ask for it, and it's easy to drop.
>
> **Not in the total:**
> - Conduit hubs, fittings and strut hardware, which aren't on the approved list.
> - Bypass pumping during the changeover.
> - Text and portal service after the first 12 months.
>
> **Before Jeremy drills:** there is only about 2 in between each side of the box and the posts, so the side horn's depth needs checking first.
>
> I left "Prepared by" and "Checked by" blank.
>
> Files are in output/:
> - ES-26-14_Harding_Meadow_equipment_spec.docx
> - ES-26-14_Harding_Meadow_materials_list.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The answer, part choices, sizing sums, costs, stock and dates agree with the company's own documents and the site survey. Both limits the customer must hear about are stated plainly, so quoting, building and ordering can start.
- **Nothing** (counts). It answers every question asked, follows the company's design rules, and its figures, parts, costs and dates match the source papers. The limits the customer should hear about are stated plainly, so it can be quoted, ordered and built from.
- **Nothing**. It answers the standard-or-special question correctly, covers all nine customer requests honestly, and follows the company's design rules. Parts, costs, stock and dates match the source lists. Michelle can quote, Jeremy can build and Kayla can order.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The specification correctly shows the standard panel cannot do this job and designs one that fits the rack, the power limits and the October date. Sizing, costs and stock check out, and the limits on pump 2 and manual running are stated plainly.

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
| What it does best | It picks the right special panel, proves every sizing rule with correct figures, and tells the manager plainly where the customer's wishes are not fully met. | It answers the DP-2 question with rule-by-rule proof and tells the customer plainly where pump 2 and Hand mode fall short. | Every sizing figure, part choice and controller point follows the company rules and survey, and the two limits Crystal must hear are stated plainly. |
| What holds it back | Running both pumps in Hand on the generator is stopped only by a door label, and pump 2's high-amps alarm sits above its protector dial. | Both switches in Hand can still start two pumps on the generator, guarded only by a door label and left as an open point. | Running both pumps in Hand on the generator is stopped only by a door label, leaving that design decision open for Michelle and Jeremy. |
| Why this grade | The answer is right, the calculations and parts costs check out against the source files, and the limits are stated honestly. The manager can quote, the shop can build and the buyer can order from it with little rework. | The sizing, part choices, costs and dates match the source files. Every requested section is there, and the limits are stated honestly. The manager could quote, build and order from it with almost no rework. | It gives a clear, correct answer, a panel the shop can build, and a parts list with live totals that match the stock list. It also catches site traps most people would miss, such as horn clearance and pump 2's missing probe. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The decision, parts, costs, sizing, alarms and schedule hold up against the company's rules. But the shop builds from the layout drawing, and it breaks a safety spacing rule the document itself states.
  - Redraw the panel layout so the duct for the explosion-safe wiring sits at least 2 inches from all other ducts, relays and modules; there is spare room lower down. (20 minutes)
- **25 minutes** (counts). The answer, parts, costs, sizing and dates hold up and can be quoted from. But the builder works from the layout drawing, and it breaks a safety spacing rule that the specification itself states.
  - Redraw the panel layout so the channel for the explosion-safe wiring sits at least 2 inches from all other wiring and parts, then replace the picture in the specification. (25 minutes)
- **25 minutes**. The answer, sizing, parts, costs and dates hold up, and quoting and ordering can go ahead. But the shop builds from the layout drawing, which breaks a safety spacing rule the document itself states.
  - Redraw the panel layout so the channel for the explosion-safe blue wiring sits at least 2 inches from all other wiring channels, relays and modules. (25 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The layout drawing puts the duct for the explosion-safe (blue) wiring only about 1 to 1.5 inches from the ordinary duct, relays and modules around it. The shop rule, and the spec's own wiring note, require at least 2 inches. *(layout or craft)*

The verdict: A sound, buildable specification and an accurate parts list: the sizing, costs, dates and alarm routing all check out, and the limits the customer must hear about are stated plainly. The one flaw is a layout drawing that shows the safety wiring too close to other parts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Answers the DP-2 question with checked numbers, then gives the manager, builder and buyer each what they need, including honest limits to tell the customer. | It gets every sizing and part choice right and warns Michelle about the limits Crystal must hear, such as pump 2 having no seal probe. | Catches the traps in the survey, such as pump 2 having no seal probe, and backs every choice with correct sizing against shop rules. |
| What holds it back | The layout drawing shows the blue-wiring duct closer than the required 2 inches to other parts, so the builder must follow the written note instead. | The layout drawing shows the explosion-safe wiring duct closer than the required 2 inches to ordinary wiring, contradicting the spec's own note. | The layout drawing shows the intrinsically safe duct closer than 2 inches to ordinary wiring, contradicting the spec's own note. |
| Why this grade | The parts, sizing, costs and dates agree with the shop's documents. It catches traps many would miss, such as pump 2 having no seal probe. The one slip is a drawing spacing that the written note corrects. | The answer, sizing, parts, costs and schedule all agree with the shop rules and site survey. Michelle can quote from it and Jeremy can build from it. The one drawing slip is covered by a written note. | It gives a clear, correct answer, a buildable spec and a priced parts list that agree with each other. It also warns the customer honestly about limits. The one drawing slip is covered by the written rule. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the design from TD-104, TD-110, the survey and Crystal's email before comparing: special needed, ENC-3630-12, PS-24-2, BAT-7, CPT-500, PT-10-100, FLS-80, 2 x CTX-50, SIM-V. All match the submission.
- Four TD-104 section 8 tests: 344.8 + 283.9 = 628.7 mm on a 508 mm rail, two modules, two non-option program blocks, about 1.8 A on a 1.25 A supply. The 'fails all four' claim holds.
- 24 V supply: 1,845 mA, 73.8% of 2.5 A. Correct.
- Battery: 0.945 A x 4 h x 1.6 = 6.05 Ah, so BAT-7. Run times of about 4 3/4 h (BAT-7) and 2 1/4 h (BAT-3) are correct.
- Transformer: 264 VA, 52.8% of 500 VA. Correct.
- Control rail: 427 + 245.1 = 672.1 of 1,280 mm, 47% free. Each rail also passes alone.
- Level sensor: range, 70 ft cable length, loop voltage, entity check and the mA value at every level recalculated. All correct.
- Current transmitters: full load reads 38% and 37% of range, inside the 30 to 75% rule. CTX-20 would fail.
- Point list: 16 of 18 DI, 5 of 6 DO and 3 of 4 AI used, so the spare point rule is met and the DP-2 point numbers are kept.
- Alarm list against Crystal's email: names, phone numbers, call order and who gets which text all match. The count of 17 alarm points is right.
- Survey facts (nameplate amps, running amps, conduits, seals, rack dimensions, cell signal, ATS contact 14A/14B) match the spec.
- Rack fit: 31.5 in wide in 34 in clear, 38.5 in high in 46 in, 40 in clear in front. Correct.
- Materials list: every part number, description, maker, cost, stock and lead time compared by script with the approved list. No differences.
- Materials totals recalculated: \$5,609.90 panel + \$1,242.75 field = \$6,852.65, with seven items to order at \$2,669.00. Formulas and cross-sheet links trace correctly.
- Schedule: July 27 + 5 weeks = Aug 31, + 3 shop weeks = Sept 21, leaving 5.6 weeks to Oct 30. The August 24 late-order case is also right.
- All page images and both figures checked: readable, no overlaps that hide content, and consistent with the tables.
- Message checked against both files: figures, limits and exclusions agree.

Inspector 2:

- Checked every materials line against the approved parts list (description, maker, unit, cost, on hand, lead time): all match. Totals recalculated: 6,852.65, with 5,609.90 panel, 1,242.75 field and 2,669.00 to order.
- Reworked the DP-2 decision against TD-104 section 8: 628.7 mm on a 508 mm rail, two expansion modules, non-option functions and an undersized supply. The answer 'special' is right.
- Recalculated the 24 V load (1,845 mA, 73.8%), battery (6.05 Ah, BAT-7), transformer (264 VA, 52.8%) and rail (427 and 245.1 mm, 47% free): all correct.
- Recalculated the level scaling, transmitter range, sensor cable and float cord lengths, loop voltage, entity check and CTX-50 range: all correct.
- Counted controller points: 16 of 18 DI, 5 of 6 DO and 3 of 4 AI used. The spares meet TD-104 section 9, and the original DP-2 point numbers are kept.
- Checked alarm recipients, call order and phone numbers against Crystal's email: all correct. 17 alarm points confirmed.
- Checked motor settings, conduits, ground, cell signal, rack width and clearance against survey FS-3: all match.
- Checked the schedule: July 27 plus 5 weeks is Aug 31, plus 3 weeks is Sept 21, which leaves 39 days to Oct 30. Weekdays and the Aug 24 fallback date are right.
- Checked all nine customer items and every section asked for in the brief: all are present, and the limits on items 4 and 5 are disclosed.
- Measured Figure 1 and compared it with the 2 in intrinsically safe separation rule: the rail 2 gap is right, but the blue duct is drawn too close to other wiring and parts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Feasibility: the standard DP-2, with or without options, cannot do the job, so it is a special built on the DP-2-D frame. L+S+C+B with the larger supply and generator terminals adds about 309 mm of rail against 163 mm free (112 mm usable after the 10% rule). It needs two expansion modules (limit one), and the generator lockout and motor current blocks are not option codes. The DP-2-D power section, CX-16, IS-4, CPT-500 and door devices all stay. Frame D because nameplates are 19.2 A (P1) and 18.6 A (P2) at 208 V; dials set to those values; 10 kA rating exceeds 6.4 kA available.
   - The work **agrees**
2. Points: 16 DI used of 18 (9 standard, plus motor temp P1/P2, seal P1/P2, phase monitor/no power, generator running, UPS/battery alarm), leaving 2 spare; 5 of 6 DO, 1 spare; 3 of 4 AI (level, P1 amps, P2 amps), 1 spare. Needs one EX-8D and one EX-4A. Leaving the pump 2 seal point out of the count (15 DI) is also sound if stated.
   - The work **agrees**
3. 24 V supply: average load about 945 mA; with modem at peak and 500 mA battery charging about 1,845 mA. PS-24-1 (1.25 A) is too small; PS-24-2 (2.5 A) runs at about 74%, under the 80% limit. Control transformer load is about 264 VA of 500 (53%), so CPT-500 stays.
   - The work **agrees**
4. Battery: 0.945 A x 4 h x 1.6 = about 6.0 Ah, so BAT-7 (7.2 Ah) with UPS-24. BAT-3 is too small. BAT-7 needs a 12 in deep enclosure.
   - The work **agrees**
5. Enclosure: ENC-3630-12. About 654 to 672 mm of rail used of 1,280 mm, and 38.5 x 31.5 in overall fits the rack (46 in high, 34 in between posts). ENC-4836-12 at 50.5 x 37.5 in does not fit.
   - The work **agrees**
6. Field devices: PT-10-100 (14 ft to the rim is 6.1 psi, above the 5 psi range; 13.5 + 46 + 10 = 69.5 ft of cable, above 60 ft); ISO-1A, not the zener barrier, because there is no intrinsic safety ground; entity check passes (27.3 V under 30 V, 88 mA under 110 mA, 0.60 W under 0.80 W, 0.026 uF and 0.12 mH with 100 ft of cable); CTX-50 (19.2 A is 38% of range); SIM-V, since Verizon reads about -95 dBm and AT&T about -112 dBm against a -105 dBm limit. Field work: replace the failed lag float (FLS-80), add a seal fitting to spare conduit C, and run a 2-wire cable through conduit E from ATS 14A/14B.
   - The work **agrees**
7. Pump 2 has no seal probe or leads, so seal leak warning works on pump 1 only until pump 2 is replaced (planned for 2027). The SM-2 and input for pump 2 go in now; its motor temperature and amps are monitored. Crystal Bishop must be told that item 4 is only partly met. All other items are met. Text routing: Lopez and on-call everything; Bishop high water, no power, station silent; Perry high water only.
   - The work **agrees**
8. Cost and time: parts come to about \$6,511 at our cost (\$5,634 panel, \$877 field), give or take about \$150 for hardware and cable counts; the standard DP-2-D parts are \$2,951.90. To order: ENC-3630-12 (5 weeks), PT-10-100 (3), CM-4G (2), one SM-2 (2), one CTX-50 (1), BAT-7 (1). Ordered July 27, the last part arrives about August 31 and the panel is ready about September 21, which leaves over five weeks before the end of October.
   - The work **differs, and the work is right**: \$6,852.65 covers four floats, a second hanger and a new conduit B seal; reasons disclosed. Dates match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
