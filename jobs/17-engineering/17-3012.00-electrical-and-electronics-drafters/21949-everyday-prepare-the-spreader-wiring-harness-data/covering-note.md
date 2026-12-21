Dear Ms. Sullivan,

The harness data sheet for W2 (90-4420) is ready for your approval, sections A through F in one Excel workbook. **The design meets all 14 limits you gave:** 12 voltage drop, one slack and one grommet.

**Conductor sizes**

| Circuit | AWG | Highest drop (V) | Limit (V) | What sets the size |
|---|---|---|---|---|
| Y1 valve | 16 | 0.326 | 0.36 | Voltage drop |
| Y2 valve | 16 | 0.321 | 0.36 | Voltage drop |
| M2 vibrator | 10 | 0.490 | 0.60 | Voltage drop |
| M1 pre-wet pump | 12 | 0.307 | 0.60 | Cavity seal range |
| E1, E2 work lights | 14 | 0.686 | 0.72 | Voltage drop |
| E3, E4 strobes | 16 | 0.626 | 0.72 | Voltage drop |
| Sensor supply and ground | 18 | 0.016 | 0.16 | Minimum size |
| Signal and sync | 18 | none worked | none given | Fixed by our standard |

**Routing limits**
- **Trunk slack, N1 to N4:** 10.0 in worst case, against 12.0 in.
- **Grommet, N5 to N6:** the loom is 0.67 in outside diameter, in a 0.875 in bore.

**Points to note**
1. **Work lights:** this circuit has the least margin, 0.034 V at E1. 14 AWG is also the largest wire its connector contacts accept. If the trunk grows by more than about 12 in, or the lamp load by more than about 5 percent, the circuit must be reviewed.
2. **Pre-wet pump:** 14 AWG would meet the electrical limits, but its insulation is too small for the size 12 cavity seal. We have therefore used 12 AWG.
3. **Strobes E3 and E4:** these devices carry plugs, so W2 has receptacles with pins there. All other W2 connectors are plugs with sockets.

**For Mr. Moreno:** the calculations are live formulas, with inputs in blue. The lists of wires in each segment and the "Used on" notes are typed, so they will not update if an input changes. I took branch points from the "Routed from" column on 90-4415 sheet 3. The S1 drop includes wire 110, which is the stricter reading.

**One question, which need not hold up approval:** where along N5 to N6 does the grommet sit? 90-4415 gives only the bore. Splices SP1 to SP4 are at N5 and must be kept clear of the grommet on the form board drawing.

The customer approval line on the cover is blank for your signature. We will start the form board drawing once we have your approval.

Yours sincerely,

Miguel Harrison
Drafting, Fulton Interconnect Co.

Attachment: output/90-4420_W2_harness_data_sheet.xlsx
