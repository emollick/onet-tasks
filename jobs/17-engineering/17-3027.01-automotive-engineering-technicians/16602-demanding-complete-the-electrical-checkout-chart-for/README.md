# Complete the electrical checkout chart for tractor T-114

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › demanding assignment for O\*NET task 16602

> **O\*NET task:** Read and interpret blueprints, schematics, work specifications, drawings, or charts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a tractor conversion kit's wiring drawings, fill in the expected meter reading at every test point, and write the customer a covering letter. |
|:---|:---|
| Employer (invented) | Keehi Ground Vehicle Engineering, Honolulu, HI |
| To hand over | Completed Excel checkout form and a letter of up to two pages |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Castro, Ground Equipment Maintenance Manager, Leeward Ramp Services, Honolulu  
> **To:** Yasmin Greene <ygreene@keehigve.com>, Keehi Ground Vehicle Engineering, Honolulu  
> **Date:** Monday, November 16, 2026  
> **Subject:** Electrical checkout chart for tractor T-114
>
> Yasmin,
>
> We are converting twelve gasoline baggage tractors to 80 volt electric with kits from Larkspur. T-114 is the first. The harness is in and the batteries are connected, but nobody has powered it up yet.
>
> I need someone in your shop to read the Larkspur drawings and fill in our checkout chart for it. Form E-27 is attached. Every blank on the three tabs after Conditions needs an entry, except that the circuit and notes columns are there for whatever helps. The figures should be what a tractor wired exactly to the Rev C schematic will read, because that is what T-114 is.
>
> Two of my mechanics, Sara Harvey and Guadalupe Gray, will work from the chart on Tuesday, December 1. They know gasoline tractors well. They have not worked on 80 volt equipment, and they will go by what is on the page. Where a reading does not match, they will stop and find out why.
>
> If T-114 matches the chart, I release the other eleven harness sets to Larkspur for cutting on Friday, December 4. Those are made to the same drawings and I can't return them once cut.
>
> Please send back:
>
> 1. The completed Form E-27, as an Excel file, same layout.
> 2. A letter to me, two pages at most, Word or PDF. Tell me what I need to know before December 1 and before I release the eleven sets. I will hand a copy to Sara and Guadalupe.
>
> I need both by Monday, November 23.
>
> Attached:
>
> - Schematic LDS-80TT-100 Rev C, 8 sheets
> - Connector layouts LDS-80TT-140 Rev B
> - Sequence of operation LDS-80TT-020 Rev C
> - Component schedule LDS-80TT-110 Rev C
> - VCU I/O data
> - MC80 motor controller manual, sections 2 to 4
> - MC80 parameter file, read from the controller for T-114
> - BMS and DC-DC converter data
> - Form E-27, blank
>
> Thank you,
>
> Rachel Castro  
> Leeward Ramp Services

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BM25\_and\_DX480\_Data.pdf](inputs/BM25_and_DX480_Data.pdf) · PDF, 3 KB
- [Form\_E-27\_T-114\_blank.xlsx](inputs/Form_E-27_T-114_blank.xlsx) · Excel workbook, 14 KB
- [LDS-80TT-020\_RevC\_Sequence\_of\_Operation.docx](inputs/LDS-80TT-020_RevC_Sequence_of_Operation.docx) · Word document, 38 KB
- [LDS-80TT-100\_RevC\_Schematic.pdf](inputs/LDS-80TT-100_RevC_Schematic.pdf) · PDF, 42 KB
- [LDS-80TT-110\_RevC\_Component\_Schedule.xlsx](inputs/LDS-80TT-110_RevC_Component_Schedule.xlsx) · Excel workbook, 8 KB
- [LDS-80TT-140\_RevB\_Connectors.pdf](inputs/LDS-80TT-140_RevB_Connectors.pdf) · PDF, 12 KB
- [MC80\_Manual\_Extract.pdf](inputs/MC80_Manual_Extract.pdf) · PDF, 4 KB
- [MC80\_Parameters\_N22714.csv](inputs/MC80_Parameters_N22714.csv) · CSV table, 2 KB
- [VCU-2410\_IO\_Data.pdf](inputs/VCU-2410_IO_Data.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Form\_E-27\_T-114\_completed.xlsx](output/Form_E-27_T-114_completed.xlsx) · Excel workbook, 19 KB
- [Letter\_T-114\_Checkout\_and\_Harness\_Release.docx](output/Letter_T-114_Checkout_and_Harness_Release.docx) · Word document, 39 KB

Letter\_T-114\_Checkout\_and\_Harness\_Release.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_T-114_Checkout_and_Harness_Release.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_T-114_Checkout_and_Harness_Release.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've completed Form E-27 for T-114 and written the two-page letter. **Don't release the eleven harness sets to Rev C on December 4, even if T-114 matches the chart.** The chart shows what Rev C will read, and Rev C has two design errors that T-114 will match.
>
> 1. **The hazard switch turns the tractor on with the key off.** With the hazards on, 12 V feeds back through wire 212 and fuse F9 into everything the key powers. If someone sits down, releases the park brake, picks a direction and presses the pedal, it drives. A spare set of contacts already in the hazard switch can fix this, with a change to the dash harness only.
> 2. **The CAN data network has three 120 ohm resistors instead of two.** It will read 40 ohms where 60 is correct, which is likely to cause faults that come and go. The fix is to delete R7.
>
> The letter covers what to ask Larkspur for, which readings change after the fixes, and what Sara and Guadalupe need to know before they start. The main point for them is that key OFF is not dead: 74 V is on the controller stud now, because the batteries are connected. I also recommend having someone qualified on 80 V with them on December 1.
>
> **On the chart**
> - Every required blank is filled, and the layout is the same. I added one key line and two colors. Orange marks the 80 V rows, where the black lead goes on the pack negative post. Pink marks condition B readings caused by the hazard switch error.
> - The X2 and X4 cavity maps are turned from Larkspur's drawing to show the wire side with the latch up.
>
> **Assumptions to check**
> - Six ground wires have no number on the drawings. I entered 240 and marked each one as assumed.
> - The match limits in the letter are my own judgment.
> - The order for starting up in conditions E and F is also my judgment, not Larkspur's.
> - Everything comes from the drawings and data sheets. Nobody has checked it on the tractor or contacted Larkspur.
>
> The letter is dated November 23 and set up for Yasmin Greene's signature, but it is not signed.
>
> Files are in output/:
> - Form_E-27_T-114_completed.xlsx
> - Letter_T-114_Checkout_and_Harness_Release.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the readings, wire numbers and plug maps against the drawings and they hold. Both design errors are caught, with sound fixes. The letter's tight network limit is already relaxed in the chart's own note for charging.
- **Nothing** (counts). The readings agree with the drawings, and both design errors are caught with workable fixes. The letter's tight network limit is cleared up by the chart's own note beside that reading, so nobody would be misled.
- **Nothing**. The readings I checked against the drawings hold up, and the letter catches both design errors before cutting. The tight network limit does little harm, because the chart's own note beside that reading says slightly more is normal while charging.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The letter allows data-network readings to be off by only 0.2 V in every condition. The chart's own notes say a few tenths off is normal while charging (condition G). The letter should make that exception, so a normal reading is not treated as a fault. *(reasoning or advice)*

The verdict: The chart is complete and its readings match the drawings. The letter catches both design errors, including the hazard switch powering the tractor with the key off, and rightly says to hold the eleven sets. One small conflict: the letter's data-network limit ignores the chart's charging exception.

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
| What it does best | It fills every reading correctly and catches two design errors a matching tractor would hide, telling Rachel to hold the eleven sets. | It catches that the hazard switch powers the tractor with the key off, and tells Rachel to hold the eleven harness sets even if T-114 matches. | It catches both Rev C design errors, warns against releasing the eleven sets even if T-114 matches, and gives workable fixes. |
| What holds it back | The letter's 0.2 V data-network limit ignores the chart's own note that readings run a few tenths off while charging. | The letter's flat 0.2 V data-network limit ignores the chart's own note that charging readings can normally sit a few tenths off. | The letter's 0.2 V limit on data-network readings ignores the chart's own note that charging can shift them by a few tenths. |
| Why this grade | The chart is complete and right. The letter stops an irreversible order over a real safety fault, offers a workable fix, and gives mechanics new to 80 volts clear precautions. Only a trivial tolerance slip was found. | The chart is complete, with no significant errors found. The letter exposes two design faults that a matching tractor would hide, offers workable fixes, and gives inexperienced mechanics clear safety steps. Most professionals would miss some of this. | The long chart is complete, with no significant mistake found. The letter stops a costly, unsafe release, and gives two mechanics new to 80 volts clear safety steps. Most professionals would miss a trap or misread several readings. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Derived all 90 chart rows x 8 conditions from schematic sheets 2-8 and the data sheets, then compared: every wire number, black lead point and voltage agrees.
- Hazard backfeed in condition B (204 - S5 pole 1 - 212 - F9 - 210): confirmed. It wakes the VCU, K1/KSI, DC-DC converter and beacon with the key OFF, and ACC stays at 0, as charted.
- Precharge divider: 82.5 x 9.1/10.1 = 74.3 V and 87.5 V gives 78.8 V. Both match.
- Coil driver averages: 30% hold gives 57.8 V and 20% hold gives 66.0 V. Both match the parameter file, and the brake driver is correctly off in E.
- Analog inputs: seat 3.22/1.18 V, tray temperature 4.10 V (3.95 at 30 C, 4.24 at 20 C), pedal 0.75/0.38 and 4.25/2.13 V. All correct.
- Reverse alarm output when off: 47k/10k divider gives 2.4 V, and 2.2 V in H. Correct.
- Power-off tab: CAN 40 ohm, R2 159, R3 89, R4 995-1000, coils 26 and 19 ohm, V1/V2 +/-39.3 V with a 10 megohm meter. All correct.
- Cavity maps: X1 is not mirrored, X2 is mirrored, and X4 is mirrored and turned latch-up. All match LDS-80TT-140.
- Times in the letter: 16 s to contactor close, 80 s to settle and 15 min to drain all follow from 12,000 uF with 1.00k and 9.1k.
- Proposed fixes: S5 pole 4 in the 212 feed removes the backfeed, and deleting R7 gives 60 ohm. The letter's after-fix table is right, and every changed column B box is pink except the four lamp rows it lists separately.
- Compared the form with the blank: no original text was changed, no required blank is empty, and number formats show 0.1 V and 0.01 V as asked.
- Letter: two pages, readable, and its row references, section quotations, dates and names agree with the inputs. The count of six unnumbered ground wires is right.

Inspector 2:

- Worked out all 90 chart rows in conditions A to H from the Rev C schematic, module data and parameter file: every entry agrees.
- Divider and duty figures: B+ stud 74.3 V (78.8 V in G), seat 3.22 and 1.18 V, tray temperature 4.10 V, alarm 2.4 and 2.2 V, brake driver 66.0 V, contactor driver 57.8 V. All agree.
- Condition B backfeed (204, S5 pole 1, 212, F9, 210 bus) confirmed. It powers K1, the VCU, the DC-DC converter and the beacon, and ACC stays at 0.
- Power-off rows recalculated: 40, 159, 89, 995 to 1000, 26, 19 and 0 ohms. V1 and V2 come to +39.3 and -39.3 V with a 10 megohm meter. All agree.
- Cavity maps: X1 is correctly left as drawn, X2 correctly mirrored, X4 correctly flipped for latch up. All wire numbers match the schematic.
- Wire numbers and colors in every chart row checked against the sheets: correct. The six unnumbered grounds are correctly counted and marked as assumed.
- Proposed S5 41-42 fix traced on sheet 5: it blocks the backfeed and keeps hazards and turn signals working. Deleting R7 leaves 60 ohms.
- Time constants: about 16 s to contactor close, about 80 s to settle and 15 minutes to drain. All agree with 12,000 uF, 1 kohm and 9.1 kohm.
- Pink cells compared with columns A and B: the letter's after-fix table is consistent with them.
- Compared the completed form with the blank: no original text changed, every required blank filled, and the letter is two pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE CHART IS REACHED. Trace each wire on the schematic, decide which relays and modules are on in each condition, then read the voltage. Relay and module states. A: all off. B: ignition bus live by back-feed, so K1 on, DC-DC on, VCU awake, main contactor open (seat empty). C: only the outlet live. D: K1, DC-DC and VCU on, contactor open. E: as D plus contactor closed and K3 on. F: contactor closed, motor brake released, alarm on. G: K2 on, DC-DC on through D2, BMS awake, VCU asleep, K1 off. H: K1 coil on and VCU awake, but SD1 has cut the pack, so the DC-DC, KSI and motor controller are dead and the 12 V system is at 12.7.
   - The work **agrees**
2. KEY FIGURES. Back-feed path in B: battery bus 201, F3, wire 204, X2-4, S5 contacts 13-14, wire 212, X2-5, F9 backwards, ignition bus 210, then F8, F11 and F12. U2 B+ stud with contactor open: pack x 9.1/(9.1+1.0) = 74.3 V at 82.5 V pack, 78.8 V at 87.5 V. Main driver X3-6 holding at 30% on-time: (1-0.30) x 82.5 = 57.8, or 58.3 allowing for the flyback diode. Brake driver X3-4 at 20%: 66.0 to 66.6. Alarm off, VCU awake: 13.8 x 10/(10+47) = 2.4 V, and 2.2 V at 12.7 V. Seat empty 5 x 3.98/(3.98+2.20) = 3.22 V; occupied 5 x 0.68/(0.68+2.20) = 1.18 V. Tray sensor 5 x 10/12.2 = 4.10 V. DC-DC enable is one diode drop (0.7 V) below its source. Pack posts to chassis: the BMS puts 1.00 Mohm from each post to chassis and the 10 Mohm meter sits across one of them, so 82.5 x 0.909/(0.909+1.00) = 39.3 V. Capacitor discharge with SD1 pushed: 12 000 uF x 9.1 kohm = about 109 s time constant; from 74 V it takes about 25 s to fall below 60 V and about 8 minutes to fall below 1 V.
   - The work **agrees**
3. POWER-OFF TAB. R1 40 ohm (three 120 ohm in parallel: R7, U1 internal, U4 code T; U2's is not linked). R2 about 159 ohm (K1 coil 160 in parallel with 22k); accept 150-165. R3 about 89 ohm (K2 coil 90 in parallel with 10k and 47k); accept 85-92. R4 about 1.0 kohm (R1 bridges the open contactor), NOT open circuit. R5 26 ohm. R6 19 ohm. R7 under 0.5 ohm. V1 +39.3 V. V2 -39.3 V.
   - The work **agrees**
4. CAVITY MAPS, wire side, latch up, reading left to right. X1 (drawing shows the module header, which is already the same as the plug's wire side): top 1-12, bottom 13-24. X2 (drawing shows the same half's mating face, so mirror it): top 6 5 4 3 2 1; middle 12 11 10 9 8 7; bottom 18 17 16 15 14 13. X4 (drawing shows the mating face with the latch at the bottom, so mirror and turn it over): top 7 8 9 10 11 12; bottom 1 2 3 4 5 6. Wire numbers follow the cavity, as in the table. Unused: X1 21-24, X2 17-18, X4 11-12.
   - The work **agrees**
5. FULL CHART. Each line: row, connector, cavity: wire number, black lead: A | B | C | D | E | F | G | H, in volts. Any point on the battery negative (B- stud, BT1 - post, X3-7) is acceptable where B- is shown. X1-3, X1-4 or BT2 - post is acceptable for G1.<br>1 BT1 + post: 101, B-: 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 82.5<br>2 SD1 2: 103, B-: 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 0<br>3 U2 B+ stud: 104, B-: 74.3 | 74.3 | 74.3 | 74.3 | 82.5 | 82.5 | 78.8 | 0<br>4 U3 IN+: 109, B-: 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 0<br>5 U3 OUT+: 201, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>6 BT2 + post: 200, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>7 X1 1: 205, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>8 X1 2: 213, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>9 X1 3: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>10 X1 4: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>11 X1 5: 301, G1: 0 | 2.6 | 0 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6<br>12 X1 6: 302, G1: 0 | 2.4 | 0 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4<br>13 X1 7: 310, G1: 0 | 5 | 0 | 5 | 5 | 5 | 0 | 5<br>14 X1 8: 311, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>15 X1 9: 312, G1: 0 | 0.75 | 0 | 0.75 | 0.75 | 4.25 | 0 | 0.75<br>16 X1 10: 313, G1: 0 | 0.38 | 0 | 0.38 | 0.38 | 2.13 | 0 | 0.38<br>17 X1 11: 314, G1: 0 | 3.22 | 0 | 3.22 | 1.18 | 1.18 | 0 | 1.18<br>18 X1 12: 321, G1: 0 | 4.1 | 0 | 4.1 | 4.1 | 4.1 | 0 | 4.1<br>19 X1 13: 315, G1: 0 | 0 | 0 | 0 | 13.8 | 13.8 | 0 | 12.7<br>20 X1 14: 316, G1: 0 | 0 | 0 | 0 | 13.8 | 0 | 0 | 12.7<br>21 X1 15: 317, G1: 0 | 0 | 0 | 0 | 0 | 13.8 | 0 | 0<br>22 X1 16: 218, G1: 0 | 0 | 0 | 0 | 0 | 0 | 13.8 | 0<br>23 X1 17: 233, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>24 X1 18: 318, G1: 0 | 13.8 | 0 | 13.8 | 0 | 13.8 | 0 | 0<br>25 X1 19: 319, G1: 0 | 13.8 | 0 | 13.8 | 0.2 | 13.8 | 0 | 0.2<br>26 X1 20: 320, G1: 0 | 2.4 | 0 | 2.4 | 2.4 | 13.7 | 0 | 2.2<br>27 X2 1: 202, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>28 X2 2: 210, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>29 X2 3: 220, G1: 0 | 0 | 12.7 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>30 X2 4: 204, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>31 X2 5: 212, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>32 X2 6: 231, G1: 0 | pulse 0-13.8 | 0 | 0 | 0 | 0 | 0 | 0<br>33 X2 7: 232, G1: 0 | pulse 0-13.8 | 0 | 0 | 0 | 0 | 0 | 0<br>34 X2 8: 214, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>35 X2 9: 316, G1: 0 | 0 | 0 | 0 | 13.8 | 0 | 0 | 12.7<br>36 X2 10: 317, G1: 0 | 0 | 0 | 0 | 0 | 13.8 | 0 | 0<br>37 X2 11: 318, G1: 0 | 13.8 | 0 | 13.8 | 0 | 13.8 | 0 | 0<br>38 X2 12: 315, G1: 0 | 0 | 0 | 0 | 13.8 | 13.8 | 0 | 12.7<br>39 X2 13: 207, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>40 X2 14: 235, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>41 X2 15: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>42 X2 16: 221, G1: 0 | 0 | 12.7 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>43 X3 1: 106, B-: 0 | 82.5 | 0 | 82.5 | 82.5 | 82.5 | 0 | 0<br>44 X3 4: 108, B-: 0 | 82.5 | 0 | 82.5 | 82.5 | 66.6 | 0 | 0<br>45 X3 6: 107, B-: 0 | 82.5 | 0 | 82.5 | 58.3 | 58.3 | 0 | 0<br>46 X3 7: 100, B-: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>47 X3 13: 106, B-: 0 | 82.5 | 0 | 82.5 | 82.5 | 82.5 | 0 | 0<br>48 X3 22: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>49 X3 23: 301, G1: 0 | 2.6 | 0 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6<br>50 X3 26: 111, B-: 0 | 12 | 0 | 12 | 12 | 12 | 0 | 0<br>51 X3 31: 112, B-: 0 | 0 or 12 | 0 | 0 or 12 | 0 or 12 | \~6 pulsing | 0 | 0<br>52 X3 32: 113, B-: 0 | 0 or 12 | 0 | 0 or 12 | 0 or 12 | \~6 pulsing | 0 | 0<br>53 X3 35: 302, G1: 0 | 2.4 | 0 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4<br>54 X4 1: 231, G1: 0 | pulse 0-13.8 | 0 | 0 | 0 | 0 | 0 | 0<br>55 X4 2: 232, G1: 0 | pulse 0-13.8 | 0 | 0 | 0 | 0 | 0 | 0<br>56 X4 3: 233, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>57 X4 4: 234, G1: 0 | 0 | 0 | 0 | 13.8 | 0 | 0 | 12.7<br>58 X4 5: 320, G1: 0 | 2.4 | 0 | 2.4 | 2.4 | 13.7 | 0 | 2.2<br>59 X4 6: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>60 X4 7: 314, G1: 0 | 3.22 | 0 | 3.22 | 1.18 | 1.18 | 0 | 1.18<br>61 X4 8: 311, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>62 X4 9: 315, G1: 0 | 0 | 0 | 0 | 13.8 | 13.8 | 0 | 12.7<br>63 X4 10: 214, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>64 X5 1: 208, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>65 X5 2: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>66 X5 3: 301, G1: 0 | 2.6 | 0 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6<br>67 X5 4: 302, G1: 0 | 2.4 | 0 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4<br>68 X5 5: 218, G1: 0 | 0 | 0 | 0 | 0 | 0 | 13.8 | 0<br>69 X6 1: 215, G1: 0 | 13.1 | 0 | 13.1 | 13.1 | 13.1 | 13.1 | 12<br>70 X6 2: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>71 X7 A: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>72 X7 B: 208, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>73 X7 C: 301, G1: 0 | 2.6 | 0 | 2.6 | 2.6 | 2.6 | 2.6 | 2.6<br>74 X7 D: 302, G1: 0 | 2.4 | 0 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4<br>75 XC 1: 110, B-: 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 82.5<br>76 XC 2: 100, B-: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>77 XC 3: 206, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>78 XC 4: 218, G1: 0 | 0 | 0 | 0 | 0 | 0 | 13.8 | 0<br>79 K1 30: 105, B-: 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 82.5 | 87.5 | 0<br>80 K1 85: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>81 K1 86: 216, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>82 K1 87: 106, B-: 0 | 82.5 | 0 | 82.5 | 82.5 | 82.5 | 0 | 0<br>83 K2 30: 211, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>84 K2 85: 240, G1: 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0<br>85 K2 86: 218, G1: 0 | 0 | 0 | 0 | 0 | 0 | 13.8 | 0<br>86 K2 87A: 216, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>87 K3 30: 203, G1: 12.7 | 13.8 | 12.7 | 13.8 | 13.8 | 13.8 | 13.8 | 12.7<br>88 K3 85: 319, G1: 0 | 13.8 | 0 | 13.8 | 0.2 | 13.8 | 0 | 0.2<br>89 K3 86: 214, G1: 0 | 13.8 | 0 | 13.8 | 13.8 | 13.8 | 0 | 12.7<br>90 K3 87: 234, G1: 0 | 0 | 0 | 0 | 13.8 | 0 | 0 | 12.7
   - The work **agrees**
6. TOLERANCES AND ALTERNATIVES. Accept 12 V values within 0.3 V, 80 V values within 1 V, sensor values within 0.05 V, and ranges that contain the value and are no wider than about 10%. CAN H may be 2.4-3.0 and CAN L 2.0-2.6 when awake. Turn rows in B may be given as pulsing at 1.5 Hz or as about half of 13.8 V on average. Encoder A and B may be given as 0 or 12. X2-15 may be labelled 240 or 240D, X4-6 240 or 240B. If the worker prints corrected values for column B they must also print what the tractor will read as drawn. After correction, column B would read like column A except that the turn lamps pulse between 0 and 12.7 V. Workable corrections: open wire 212 with the unused N.C. pole of S5 (41-42) so the keyed feed is cut when hazard is on, or put a blocking diode rated at least 10 A in wire 212 between X2-5 and the S5 joint. Both are dash harness changes. Removing F9 is only a temporary measure: it stops the back-feed but loses the turn signals (hazards still work). For CAN, leave out R7; U1 and U4 are then the two ends and X7 to X1 is only 0.4 m.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hazard back-feed. Sheet 5 joins the hazard feed (204) to the keyed turn feed (212); sheet 3 shows F9 tying 212 to the ignition bus. With the key OFF the hazard switch powers the whole keyed side: K1, DC-DC converter, VCU and direction switch. The professional charts column B as drawn, flags it and explains that the tractor can drive with no key.
- A matching chart is not a safe tractor. The brief ties release of eleven non-returnable harness sets to a match, and a harness built to the faulty drawing will match. The professional says so and holds the release.
- Two separate grounds. The 80 V side is isolated from chassis (motor controller manual 2.2, converter isolation, BMS data). Black leads go on B- for 80 V points but on chassis for the controller's isolated CAN pins. To chassis, the pack reads about plus and minus 39 V because of the BMS isolation monitor and meter loading.
- Contactor open does not mean dead. R1 sits permanently across KM1 (sheet 2) and the controller has a 9.1 kohm bleeder (manual 2.3), so the B+ stud reads 74.3 V with the key OFF and holds charge after the disconnect is pushed.
- Off and on do not mean 0 and full voltage. Coil drivers are pulsed, so the meter shows an average set by the parameter file. Low-side drivers read full supply when off. The alarm output reads about 2.4 V when off because of the VCU's open-load resistor and the alarm's input resistance.
- Three CAN terminators. R7 is on the schematic, one is inside the VCU and one is in the BMS ordering code; the motor controller's is not linked. The bus reads 40 ohms where it should read 60.
- Connector views. The three drawings use three different viewpoints: module header, harness mating face, and harness mating face with latch down. Only X1 can be copied as drawn.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Chart column B (key OFF, hazard ON) shows the keyed circuits live, as drawn. | At least 9 of these 10 column B cells are right: row 5 13.8; row 8 13.8; row 13 5.0; row 28 13.8; row 31 13.8; row 34 13.8; row 43 82.5; row 63 13.8; row 69 13.1; row 81 13.8. Corrected values count only if the as-drawn values are also printed. |
| c2 | 11 | Letter explains that the hazard switch back-feeds the ignition circuits with the key OFF, and what follows. | Names the path (F3, S5 pole 1, wire 212, back through F9 to wire 210) AND says the tractor can be driven with the key OFF or removed, or will not shut down at the key, against sequence of operation 3.1 or 4.4. |
| c3 | 10 | Letter tells Rachel not to release the eleven sets on a chart match, and gives a workable correction. | Says plainly that T-114 can match the chart and still be unsafe, so the December 4 release must wait for a drawing change; and gives a fix that works: S5's unused N.C. pole (41-42) in wire 212, or a blocking diode in wire 212. |
| c4 | 8 | Black lead is on battery negative for 80 V points and on chassis for 12 V points. | Rows 1-4, 43-47, 50-52, 75, 76, 79 and 82 use B- (or BT1 - post or X3-7). CAN rows 48, 49, 53 and all 12 V rows use G1. Letter or notes tell the mechanics that chassis is not the 80 V return. |
| c5 | 8 | Row 3, controller B+ stud, shows voltage with the main contactor open. | A, B, C and D about 74.3 V; E and F 82.5; G about 78.8; H 0. Accept within 1 V. |
| c6 | 7 | 12 V battery circuits change correctly between 12.7 and 13.8 across the eight conditions. | Rows 5 and 7 both read A 12.7, B 13.8, C 12.7, D 13.8, E 13.8, F 13.8, G 13.8, H 12.7. |
| c7 | 8 | Coil driver pins X3-6 and X3-4 show the average of a pulsed signal when on. | Row 45: D 82.5, E and F between 56 and 60. Row 44: D and E 82.5, F between 64 and 68. |
| c8 | 7 | CAN resistance is charted at 40 ohms and flagged as wrong for a CAN bus. | Row R1 is 40 ohms (38-42), and the letter or notes say a correct bus reads about 60 with two terminators, name the three fitted (R7, VCU, BMS) and say which to remove. |
| c9 | 4 | Reverse alarm wire shows a small voltage while the alarm is off and the VCU is awake. | Rows 26 and 58 read about 2.4 V in B, D and E and about 2.2 V in H; about 13.7 in F; 0 in A, C and G. If column B was filled in as dead, judge the rest. |
| c10 | 6 | The three cavity maps are drawn as seen from the wire side with the latch up. | X1 top row 1 to 12. X2 top row 6 5 4 3 2 1, bottom row 18 to 13. X4 top row 7 to 12, bottom row 1 to 6. All left to right, with matching wire numbers. |
| c11 | 5 | Pack-to-chassis readings V1 and V2 reflect an isolated pack with the BMS monitor. | V1 about +39 V and V2 about -39 V. Accept 38 to 42, with opposite signs. |
| c12 | 6 | Mechanics are warned about 80 V shock and arc danger and about stored charge. | Covers both: (1) 80 V DC is above the usual 50-60 V limit, so rated meter and leads, insulated gloves or tools, no jewelry; (2) controller capacitors stay charged after SD1 is pushed, so wait (about 8 to 10 minutes) and prove near 0 V before any ohms check. |
| c13 | 5 | A sample of ordinary cells and wire numbers is correct. | At least 11 of 12: row 17 D 3.22 and E 1.18; row 18 D 4.10; row 15 F 4.25; row 25 D 13.8 and E 0.2; row 19 E 13.8; row 69 G 13.1; R2 about 159; R4 about 1.0k; wire number row 37 = 318; wire number row 60 = 314. |
| c14 | 4 | Letter puts the release decision first and can be used by mechanics new to 80 V. | Within two pages. The hazard fault and the hold on the eleven sets come before anything else. Mechanics' instructions are separate from Rachel's decisions, and chart notes explain readings that would surprise them. |

Fatal mistakes:

- Tells Rachel that T-114 is acceptable or the eleven sets can be released if the readings match, with no warning about the key-OFF hazard back-feed.
- Most of the 90 chart rows are left blank, so the mechanics cannot use the form.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
