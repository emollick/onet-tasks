# Model the linen dock RFID portals

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16368 of [Radio Frequency Identification Device Specialists](../../../jobs/17-engineering/17-2072.01-radio-frequency-identification-device/README.md)

> **O\*NET task:** Create simulations or models of radio frequency identification device (RFID) systems to provide information for selection and configuration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-2072.01-radio-frequency-identification-device/16368-everyday-model-the-linen-dock-rfid-portals/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Build a spreadsheet radio model of six cart-scanning portals at a hospital linen plant and use it to choose antennas, cables, power settings and shielding. |
|:---|:---|
| Employer (invented) | Wiregrass Healthcare Linen Cooperative, Dothan, AL |
| To hand over | Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [clean\_dock\_portal\_RF\_model.xlsx](output/clean_dock_portal_RF_model.xlsx) · Excel workbook, 225 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Heather, the portal model is done as one Excel workbook with live formulas. It meets every rule from the 13 May meeting, and only one of the 18 combinations we could have built does.
>
> **The setup**
>
> | Item | Choice |
> |---|---|
> | Antenna | Halden HA-9065C, all 24 |
> | Mounting heights | 18 in low, 50 in high |
> | Power into each antenna | 28.87 dBm target; reader steps put each antenna between 28.88 and 29.11 |
> | Radiated power (EIRP) | At most 35.11 dBm, against the FCC limit of 36 |
> | Reader settings | 30.00 to 31.25 dBm by port, listed on the Antennas sheet |
> | Shield panels | B, C, E, F and G |
> | CL-400 cable | 9 runs: Lane 3 left low, all of Lane 4, all of Lane 6. The other 15 are CL-240. |
>
> - **Margin:** with the terry load (642 lb), the hardest check points are the cart center at shelves 3 and 5, at 6.0 dB. With flat linen the lowest is 9.7 dB.
> - **Other combinations:** the closest alternative, 24 and 50 in, needs more power than the reader can push down the longest Lane 6 run. The HA-6100C always needs more than the 30 dBm allowed into an antenna.
> - **Panels:** A has nothing beyond the wall. D isn't needed because distance alone keeps those tags 5.7 dB short of waking. At G, a rewash tag would be only 0.8 dB short without a panel.
>
> **Before ordering or switching on**
> 1. **Laura, Lane 5 left high:** this 20 ft run is two joined pieces, but the schedule doesn't give the split. Can it be one piece? If not, Omar needs both lengths and a joining adapter. The other 23 cables have order numbers.
> 2. **Little power in reserve:** Lane 6 left low is 0.4 dB from the reader's maximum. A load much harder to read through than terry would break the 6 dB rule there.
> 3. **Between shelves:** the 6 dB holds at the 25 check points. In between, terry drops to about 4.2 dB at the cart center, and 2.6 dB at the very top. Those tags should still read, with less to spare.
> 4. **Stephen, rewash queue:** keep carts within about 6 ft of the Lane 6 portal line, or the end cart reaches past panel G. I scaled that off the drawing.
> 5. **Try one lane first:** floor and metal reflections aren't in the model. Test a full terry cart, then a cart in the next lane with and without its panel.
>
> I calculated at 915 MHz, where the data sheets quote their figures. At the top reader channel the tightest point is about 5.9 dB. I listed six readers in case they aren't already in hand.
>
> To try changes, edit the blue-on-yellow cells. Cable lengths are on the Antennas sheet and loads are on Inputs. The setup, cables, settings and panels all update, so once Omar has ordered, use the "Your choice" and "Force cable" cells to lock in what was bought.
>
> The workbook is `output/clean_dock_portal_RF_model.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the antenna choice, heights, power, cables and shield panels, and they hold up. The order list and reader settings can be used now. The two flawed notes matter only if loads change, and the pass/fail checks still warn correctly.
- **Nothing** (counts). The equipment choice, cable types, reader settings and panel positions match the source documents, and the sheet recalculates properly when changed. The two faulty notes only matter after a future load change, when the check cells still warn correctly.
- **Nothing**. The antenna choice, heights, cables, power settings and panels agree with the supplied drawings, test and data sheets. The two faulty notes matter only after a later load change, when the check cells still show the failure.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Summary note "The 6 dB holds at the 25 check points" is fixed wording, as is a similar line on the Antennas sheet. If a heavier load makes the margin fail, the note still says it holds, contradicting the "Fails" cell above it. *(does not work)*
2. The Summary says a load costing 0.4 dB more than terry defeats Lane 6's lower left antenna. That antenna has over 1 dB spare at the shelves it serves. After such a change, the model wrongly shows the shortfall at shelf 5, erring on the safe side. *(reasoning or advice)*

The verdict: The antenna choice, mounting heights, cable types, 24 reader settings and five shield panels are all correct and ready to order and set from. The only faults are two Summary notes that can mislead after someone changes a load or cable length.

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
| What it does best | It correctly finds the only buildable setup of 18 and carries it live through power, cables, settings, read maps and shield panels. | It finds the only antenna and height combination that meets every rule, with live formulas fitted correctly to Yuki's cart test. | It works from the cart test to the only buildable setup of 18, with correct cable, reader settings and panels for every position, all live. |
| What holds it back | A few summary notes are fixed text, so they could contradict the live checks after someone changes a load. | A few Summary notes are fixed or loosely worded, so they could contradict the live checks after a heavier load is entered. | A few fixed or loosely worded notes, such as "The 6 dB holds", could contradict the live checks after a load change. |
| Why this grade | Omar can order and Laura can set readers straight from it. The choices are right, every rule is checked, and practical risks such as the jointed cable are flagged. The only slips are minor note wording. | My independent recalculation gave the same power for all 18 combinations. The antenna, cable, reader settings and panel choices are right, ready to order from, and flagged with honest practical warnings. The remaining slips are only wording. | The design choices are right and traceable to the test data. Omar can order and Laura can set readers from it. It also flags thin reserve, weak spots between shelves and the jointed cable. Its slips are only wording. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built an independent link model (free space, Halden pattern interpolation, terry and flat fits from the 42 readings, slant path through linen). All 18 combinations match the workbook to 0.01 dB. HA-9065C at 18/50 in and 28.87 dBm is the only buildable one.
- Refitted the cart test. Terry is 2.13 dB + 0.584 dB/in, flat is 1.51 dB + 0.391 dB/in, air check is 0.04 dB. All match.
- Compared all 24 antenna rows with cable schedule rev 2 and all 42 readings with the test file. No differences.
- Checked cable loss, connectors (including the 4 on Lane 5 left high), CL-240/CL-400 choice, 0.25 dB rounding, 30 dBm conducted, 36 dBm EIRP and the 31.5 dBm port limit on every row. All correct.
- Recalculated stray paths from RF-101. Panels at B, C, E, F and G are needed, D is 5.7 dB short without one, and A is not needed. Correct.
- Checked order quantities, part numbers and footage: 24 antennas, 5 panels, 14 CL-240 (252 ft), 9 CL-400 (392 ft), 1 jointed run. Correct.
- Recalculated about 19 changed cases in LibreOffice (cable lengths, loads, forced cable, antenna, PoE limit, margin, lane spacing). Picks, cables, settings and panels move and there are no formula errors. Two Summary notes go wrong, listed below.
- Looked at the page images of the Summary, Antennas, Read map, Combinations, Panels, Inputs, Cart test and Notes sheets. They are readable and the charts match the data.

Inspector 2:

- Rebuilt the link budget independently from the cart test, data sheets and RF-102. The linen fits match: FLAT 1.507 dB + 0.391 dB/in, TERRY 2.130 dB + 0.584 dB/in.
- Recomputed the power needed for all 18 antenna and height combinations. All match the Combinations sheet. HA-9065C at 18/50 in and 28.87 dBm is the only one that can be built.
- Compared all 24 cable rows (lane, port, length, connectors, notes) with Laura's rev 2 schedule, with no differences.
- Checked cable losses, 0.25 dB steps, FCC limits and the 31.50 dBm PoE+ cap for the 24 antennas. The settings and the 9 CL-400 runs are correct, and the footage totals (252 ft and 392 ft) add up.
- Compared all 42 cart-test readings with Yuki's file, with no differences.
- Checked stray-read distances, levels and panel choices against RF-101 and the BP-12 sheet. Panels at B, C, E, F and G, with none at A or D, is correct.
- Checked the read maps for both loads. The lowest margins are 6.00 dB (terry) and 9.74 dB (flat), and the left and right orientation is right.
- Checked the scaled cart top and bottom heights and the note on panel G's shadow over the rewash queue against the drawings. Both are reasonable.
- Recalculated the whole workbook in LibreOffice. There were no differences from the saved values and no error cells.
- Ran 15 what-if cases: cable lengths, forced cable, load overrides, held hardware, lane spacing, PoE limit, read mode and required margin. The pick, settings, panels and checks all respond correctly. One Summary sentence does not.
- Looked at rendered pages of the Summary, Antennas, Read map, Combinations, Panels, Inputs and Cart test sheets. They are readable, with no overlaps or cut-off text.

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
