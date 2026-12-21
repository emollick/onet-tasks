# Model the linen dock RFID portals

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › everyday assignment for O\*NET task 16368

> **O\*NET task:** Create simulations or models of radio frequency identification device (RFID) systems to provide information for selection and configuration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a spreadsheet radio model of six cart-scanning portals at a hospital linen plant and use it to choose antennas, cables, power settings and shielding. |
|:---|:---|
| Employer (invented) | Wiregrass Healthcare Linen Cooperative, Dothan, AL |
| To hand over | Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Clean dock RFID portals: notes from Wednesday 13 May 2026**
>
> **There:** Omar Walsh, Laura Jones, Stephen Delgado, Yuki Fuller, Juan Li. Typed up by Heather Riley.
>
> Thank you all for a good hour, and Yuki especially for the cart test.
>
> **What we settled**
>
> - All six ship lanes get the same portal: four antennas, one antenna model, one low and one high mounting height.
> - With the heavier of Yuki's two loads in the cart, every check point on RF-102 needs at least 6 dB of margin from its best antenna.
> - Every antenna radiates the same power, as near as the reader steps allow. We want the lowest power that gets the 6 dB, inside the FCC limits.
> - A tag on a cart in the next lane, or in the rewash queue, has to stay at least 3 dB short of waking up. Stephen will give up floor for shield panels only where they're needed.
> - Laura would much rather pull CL-240. CL-400 goes only where a run needs it.
> - Read speed is closed. Yuki's bench run cleared a full cart at walking pace in Mode 3, so we're running Mode 3.
>
> **Action item: the portal model (you, by Wednesday 20 May)**
>
> Please build the RF model of the portal in Excel and use it to choose our setup. Omar will order from it and Laura will set the readers from it, so it needs:
>
> - the antenna model and mounting heights, with every other combination we could have built run alongside
> - a read map of the cart cross-section for the setup you pick, for both loads
> - one row for each of the 24 antennas, with cable type and transmit setting
> - which panel positions on RF-101 get a panel
>
> Keep the formulas live, please, so we can change a cable length or a load later and see what moves. One .xlsx is all we need.
>
> Yuki's test, the drawings, Laura's cable schedule and the data sheets are in the folder. Thank you for taking this on!
>
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [antenna\_cable\_schedule\_rev2.xlsx](inputs/antenna_cable_schedule_rev2.xlsx) · Excel workbook, 7 KB
- [barlow\_BP-12\_shield\_panel.pdf](inputs/barlow_BP-12_shield_panel.pdf) · PDF, 3 KB
- [cart\_penetration\_test\_2026-05-07.xlsx](inputs/cart_penetration_test_2026-05-07.xlsx) · Excel workbook, 9 KB
- [clean\_dock\_portal\_drawings\_RF-101\_RF-102.pdf](inputs/clean_dock_portal_drawings_RF-101_RF-102.pdf) · PDF, 10 KB
- [coastline\_CL-240\_CL-400\_coax.pdf](inputs/coastline_CL-240_CL-400_coax.pdf) · PDF, 3 KB
- [halden\_HA-9065C\_HA-6100C\_antennas.pdf](inputs/halden_HA-9065C_HA-6100C_antennas.pdf) · PDF, 78 KB
- [kestwick\_KR-420\_reader.pdf](inputs/kestwick_KR-420_reader.pdf) · PDF, 3 KB
- [lavatag\_LT-58\_laundry\_tag.pdf](inputs/lavatag_LT-58_laundry_tag.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [clean\_dock\_portal\_RF\_model.xlsx](output/clean_dock_portal_RF_model.xlsx) · Excel workbook, 149 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Heather,
>
> The portal model is ready as one Excel workbook with live formulas. Of the 18 portals we could have built, only one meets every rule from the 13 May meeting.
>
> **The setup, same on all six lanes**
> - **Antennas:** HA-9065C at 18 in and 50 in on both posts, 24 in all.
> - **Power:** 28.87 dBm into each antenna (34.87 dBm EIRP), inside both FCC limits. Port settings run from 30.00 to 31.25 dBm.
> - **Cable:** 15 runs in CL-240 and 9 in CL-400. The CL-400 runs are Lane 3 left low and all of Lanes 4 and 6.
> - **Panels:** B, C, E, F and G. Leave A and D open.
> - **Read map:** the weakest check points have 6.0 dB with the terry load, at the center of shelves 3 and 5. With the flat load the weakest has 9.7 dB.
>
> **Before anyone orders**
> - **Laura:** Lane 5 left high is two pieces joined at the header box. I need the length of each piece before that run can be ordered. It also needs a jack-to-jack coupler, which isn't on the cable data sheet.
> - **Omar:** I listed six readers, one for each lane. Take off any you already have.
> - **Stephen:** G is the closest call. Without it, a tag in the rewash queue is only 0.8 dB short of waking, against the 3 dB agreed. If the queue moved from 24 ft to about 32 ft from the Lane 6 centerline, G could go.
>
> **What to know about the numbers**
> - **No slack in the 6 dB:** we asked for the lowest power that gets it, so the weakest points sit right on it. The model runs at 915 MHz, mid-band. At the top channel those points have 5.9 dB. Raising 14 of the settings by one 0.25 dB step fixes that, with nothing else changing.
> - **Between the check points:** dead center at 34 in up, the terry load has 4.2 dB. The tag should still wake, but that is below the 6 dB we set for the check points.
> - **Reflections:** the model leaves out reflections off the floor and doors, so test the first lane with a full terry cart before setting the rest.
>
> To try a change, type in the yellow cells. Cable lengths are on the Antenna schedule sheet, and loads are on Inputs and Cart test. The Summary sheet says NOT MET if a change breaks a rule.
>
> The workbook is `output/clean_dock_portal_RF_model.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The antenna choice, heights, cable types, reader settings and shield panels follow from the supplied data and meet every agreed rule. The faults touch only later experiments with new loads and one side remark, not what gets ordered or set.
- **Nothing** (the middle answer). The antenna choice, heights, cable types, transmit settings and shield panels are right and meet every agreed rule. The faults touch only side notes and future load trials, and the weight cell is labeled beside the load name.
- **Nothing**. The antenna choice, heights, cable types, reader settings and panel positions agree with the test data and drawings, so ordering and setup can proceed. The faults touch side notes and later what-if trials, not today's decisions.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add "type the new load's weight" to the load-change steps on all three sheets, make the summary check test both loads against 6 dB, then try a harder-to-read load.
- **15 minutes** (counts). Add "type the new load's weight" to the load-change steps on Inputs, Cart test and Notes, add a Summary check that flags the other load below 6 dB, then test it.
- **20 minutes**. Add "update the load's weight" to the new-load steps on the Notes, Inputs and Cart test sheets, and make the Summary check fail if either load drops below 6 dB.

**Confirmed mistakes**

Mistakes that matter:

1. The steps for trying a new load never say to update its weight, which alone decides which load sets the power. A harder-to-read load can be entered and every check still shows OK while that load falls below the agreed 6 dB. *(missing)*

Slips that would do no harm:

1. The read map calls dead center at 34 in up the worst gap in the cart, at 4.2 dB. The top of the top shelf is weaker, about 2.6 dB at 69 in. The agreed check points still pass. *(fact or figure)*
2. The linen loss chart does not follow a new load entered as instructed. It puts the new name on the old load's points, drops the fitted line and never plots the new readings. The calculations themselves do update. *(does not work)*

The verdict: The antenna choice, mounting heights, cable types, reader settings and shield panels are all correct and ready to order and set from. The weak spot is changing the load later: the instructions skip the weight, so the workbook can wrongly report that everything passes.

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
| What it does best | It picks the one portal setup that meets every rule and gives correct cable, transmit settings and panels, all traceable through live formulas. | It picks the one antenna setup that meets every agreed rule and gives correct cable, power and panel choices ready to order from. | It finds the one portal of 18 that meets every rule, then gives exact cable, reader setting and panel choices ready to order from. |
| What holds it back | The steps for trying a new load omit updating its weight, so a harder-to-read load could fall below 6 dB while checks show OK. | Instructions for trying a new load omit updating its weight, so a harder load could fall below 6 dB while checks still say OK. | The steps for trying a new load omit updating its weight, so a harder-to-read load could pass every check while falling short. |
| Why this grade | Omar can order and Laura can set readers from it today, and the choices are right. The flaws affect only later what-if use, and a note on the Inputs sheet partly covers the main one. | The setup, cable list, reader settings and shield panels are right and ready to use, with live formulas and clear checks. The missing weight instruction matters only for later what-if loads, not for this order. | Today's order and reader settings are right, and every requested part is there with live formulas. The new-load instruction has a real gap, but it affects later changes only, and most professionals would leave more wrong. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent recalculation gave the same antenna choice and power, and the cable, setting and panel figures follow the data sheets. The one loose note about the weakest spot changes no order or reader setting.
- **Nothing** (counts). The antenna choice, power settings, cable types and panels agree with the test data, drawings and data sheets, and the formulas respond correctly to changes. The one mislabeled "worst gap" note changes no order or setting.
- **Nothing**. Recalculating from the test readings and data sheets gave the same antenna choice and power, and the cable and panel choices follow. The note about the weakest spot is slightly wrong but changes no order or setting.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note on the Read map sheet calls the cart's center at 34 in high the worst gap in the stack, at 4.2 dB. The top few inches of the top shelf are weaker, about 3.2 dB at 68 in. Tags there should still wake. *(fact or figure)*

The verdict: The workbook picks the right antennas, heights, cables, power settings and shield panels, and its formulas update correctly when inputs change. Its one slip is a side note naming the wrong weakest spot in the cart, which changes nothing to be ordered or set.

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
| What it does best | It finds the one setup of 18 that meets every rule and turns it into orderable, settable rows with live formulas and clear checks. | It finds the one buildable setup of 18 that meets every rule, with live formulas and a ready-to-use setting for each antenna. | It finds the one portal setup that meets every agreed rule and turns it into a checked cable, reader-setting and panel list. |
| What holds it back | The read map note names the wrong spot as the cart's weakest, missing slightly weaker coverage near the top of the top shelf. | A read map note names the wrong spot as the weakest; the top inches of the top shelf are weaker still. | A note calls 34 inches the worst gap in the cart, though the top few inches of the top shelf are slightly weaker. |
| Why this grade | Antennas, cables, reader settings and panels are all correct and ready to order from. It also flags the two-piece cable, thin margins and the near-miss panel, which many professionals would overlook. The only slip is harmless. | Every requested piece is there and correct, so Omar can order and Laura can set readers from it. It also flags the two-piece cable, thin margins and a first-lane test. The only slip is harmless. | Everything requested is there, the figures agree with the data sheets, and formulas stay live. It also flags the two-piece cable, the missing coupler and the thin signal margin before anyone orders. The one slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own link model from the data sheets, RF-102 and Yuki's 42 readings. All 18 combinations matched the workbook's needed powers, including 28.87 dBm for HA-9065C at 18 and 50 in.
- Refitted the linen loss: FLAT 1.51 dB + 0.391 dB/in, TERRY 2.13 dB + 0.584 dB/in. Both match. All 42 typed readings match the source.
- Recomputed the 25 check points for both loads. The weakest is 6.0 dB with TERRY (shelves 3 and 5, center) and 9.7 dB with FLAT. Both match.
- Checked all 24 schedule rows against cable schedule rev 2. Lengths, connectors, ports and notes match.
- Cable type and settings hold: 15 runs in CL-240, 9 in CL-400, 30.00 to 31.25 dBm. Every antenna is at or above target and inside 30 dBm conducted and 36 dBm EIRP.
- Recomputed stray paths at 159, 135, 318 and 567 in. Panels at B, C, E, F and G are needed; A and D stay open. G without a panel is 0.8 dB short, as stated.
- Return link recomputed at about 26 dB over Mode 3 sensitivity. It matches.
- Recalculated the workbook in LibreOffice with changed frequency, cable lengths, loads, forced combinations, rewash distance and read mode. No errors; cable types, settings and panels followed, and NOT MET showed where a rule broke.
- Confirmed the message's claim that at 927.25 MHz exactly 14 settings rise one step and nothing else changes.
- Viewed the Summary, Combinations, Read map, Antenna schedule, Shield panels, Inputs and Notes pages. No overlaps or unreadable parts that matter.
- Tried other heights in the Read map spot checker. 34 in gives 4.2 dB, but 67 in gives 3.7 dB and 68 in gives 3.2 dB.

Inspector 2:

- Rebuilt the link budget independently (free-space loss, gain, pattern, slant linen loss): linen fit matches the workbook, FLAT 1.51 dB + 0.391 dB/in and TERRY 2.13 dB + 0.584 dB/in
- All 42 test runs, the pattern tables, tag, reader, cable, panel and drawing inputs looked over against the source files: no differences seen
- All 18 combinations recomputed: only HA-9065C at 18 and 50 in meets every rule, at 28.87 dBm; 24 and 50 in misses at 31.54 dBm against 31.50
- All 24 antenna rows recomputed: cable type, setting and power match; 15 CL-240 (272 ft) and 9 CL-400 (392 ft)
- Both FCC limits checked using the 6.0 dBi gain the data sheet names: highest 29.11 dBm conducted and 35.11 dBm EIRP, both inside
- Shield panel paths checked front and back, by hand and by tracing formulas: B, C, E, F and G needed, A and D open; G is 0.8 dB short without a panel and needs about 31.7 ft
- Read map checked for both loads: weakest TERRY 6.0 dB at center of shelves 3 and 5, weakest FLAT 9.7 dB, 4.2 dB at center 34 in up
- Return link recomputed: 25.9 dB over the Mode 3 sensitivity at the weakest point
- Top-channel claim run at 927.25 MHz: 14 settings go up one step; heights, cable types and panels do not change
- Recalculated in LibreOffice with changed cable lengths, loads, lane spacing, read mode and forced combinations: results follow, no formula errors, and NOT MET appears when a rule fails
- Formula patterns on the 300-row Paths sheet checked for consistency: no breaks
- Page images of the Summary, Combinations, Read map, Antenna schedule, Shield panels, Inputs, Cart test (first page) and Notes sheets viewed: readable and in line with the cell values
- Message claims compared with the workbook and the brief: all requested parts present and figures agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Load loss from Yuki's test (turn-on power, less 1.30 dB cable, plus 6.0 dBi, less free-space loss at 36 in + depth, plus 14.0 dBm sensitivity): TERRY about 2.1 dB + 0.58 dB per inch of linen; FLAT about 1.5 dB + 0.39 dB per inch (linear fits, tolerance about 0.3 dB and 0.03 dB/in). AIR runs agree with the data sheets within about 0.1 dB on average. TERRY is the heavier load and governs.
   - The work **agrees**
2. Setup: HA-9065C with antennas at 18 in (low) and 50 in (high). It needs the least radiated power of the 18 combinations: about 34.9 dBm EIRP for 6 dB at the worst check point (margin 7.1 dB at the 36 dBm FCC cap). Next are HA-9065C at 24/50 (35.3 dBm) and 24/56 (35.8 dBm); its other six height pairs need 37.7 dBm or more and cannot be used.
   - The work **agrees**
3. HA-6100C cannot meet 6 dB at any height pair: conducted power is capped at 30 dBm, so EIRP tops out at 33 dBm, and its best pair (18/50) needs about 34.1 dBm, leaving about 4.9 dB of margin.
   - The work **agrees**
4. Worst check points with TERRY at 18/50 are the cart centerline at 38 in and 62 in (tied, both 12 in off the high antenna's height): 6.0 dB. Other centerline points are about 7.7 dB (11 in), 7.4 dB (26 in), 8.7 dB (50 in); the 12 in left/right points are about 15 to 20 dB. With FLAT the worst point is about 9.7 dB at the same power.
   - The work **agrees**
5. Cable: CL-400 on 9 runs (Lane 3 left low at 36 ft, all four in Lane 4, all four in Lane 6); CL-240 on the other 15. On CL-240 those 9 runs would need 32.0 dBm or more, over the reader's 31.5 dBm maximum.
   - The work **agrees**
6. Transmit settings (dBm, ports 1 to 4; required EIRP - 6.0 + cable + connectors, rounded up to 0.25 dB): Lane 1 30.00/30.25/30.75/30.75; Lane 2 30.00/30.25/30.75/31.00; Lane 3 30.50/30.75/31.25/30.50; Lane 4 30.75/30.75/31.00/31.00; Lane 5 30.00/30.25/31.00/31.00; Lane 6 30.75/31.00/31.00/31.25. One step either way is acceptable from fitting choices. EIRP at each antenna lands at 34.9 to 35.1 dBm and conducted power into the antenna is about 29.1 dBm at most, inside both FCC limits.
   - The work **agrees**
7. Shield panels at B, C, E, F and G; none at A or D. Stray limit is -17 dBm at the tag. At about 35.1 dBm EIRP, tag power is about -8.7 dBm across 12 ft lanes (159 in path), -7.3 dBm across the 10 ft Lane 5 to 6 gap (135 in), -14.7 dBm at the rewash queue (318 in, asleep but inside the 3 dB guard) and -19.7 dBm across the 46 ft gap (567 in, passes unshielded). The 12 dB panel brings all the failing paths to -19.3 dBm or lower.
   - The work **agrees**
8. Return link is not the limit: at the worst point the tag's reply reaches the reader at about -56 dBm against -82 dBm sensitivity in Mode 3, about 26 dB to spare.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16368-model-the-linen-dock-rfid-portals/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16368-model-six-rfid-read-points-for-setup/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
