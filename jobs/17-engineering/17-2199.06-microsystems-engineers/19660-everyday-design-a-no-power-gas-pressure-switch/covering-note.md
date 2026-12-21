Evelyn,

I've finished the design workbook and a two-page device definition sheet for Tuan. The die meets R1 to R9 on paper, but Joseph needs to settle one header question before Tuan fixes the pads.

| | LOW | HIGH |
|---|---|---|
| Drawn cavity radius | 1,558 µm | 1,145 µm |
| Drawn recess radius | 1,588 µm | 1,175 µm |
| Nominal setpoint | opens at 4.00 inWC | closes at 14.01 inWC |
| 3-sigma range | 3.53 to 4.48 inWC | 12.43 to 15.65 inWC |
| Allowed | 3.50 to 4.50 inWC | 12.25 to 15.75 inWC |

- **Wafer and gap:** I chose the 15 µm device layer with the 2.0 µm gap. It is the only one of the 16 stock pairs that passes.
- **Die size:** It is 6.75 × 4.60 mm, inside the 7.00 × 5.00 mm envelope.
- **Pull-up:** Use 10 MΩ on both lines. It is the only stock value that meets both R7 and R8. Worst-case current is 0.48 µA against the 0.50 limit.

**For Joseph, before Monday**
- **The conflict:** The header plan puts the pad shelf along the 7 mm edge, but the LOW, COM and HIGH lands sit beside the 5 mm edge. Straight wires to LOW and COM would cross the silicon corner where the gas boss seals.
- **What I assumed:** The sheet has the lands moving to face the shelf. Can they?
- **If they can't:** The same diaphragms fit a staggered die of about 6.98 × 5.00 mm, with no spare room. The wafer, gap and radii stay the same either way, so Tuan can start on those.

**Risks to know about**
- **R1 passes by only 0.017 inWC.** If LOW stays closed through an overpressure, its next opening could be as low as 3.44 inWC. Kathryn's hold test ran 14 days, so more sticking over months or years would also lower the opening point.
- **Cell voltage could pull the contacts closed early.** The source documents don't cover this. In the worst case, with perfectly smooth metal, HIGH could close at 11.97 inWC, below its limit. Roughness should reduce the effect. I'd ask Kathryn to measure closing on the first parts at 3.6 V and 0.1 V.

**For Cedar Mesa:** Please ask Raymond to confirm the moving contact metal thickness, which sets the recess depth. We also need his dicing tolerance and the alignment of the cavity to the moving contact.

To try other setpoints, change the yellow cells on the Inputs sheet. The Summary turns red if the wafer, gap or resistor no longer fits. The finite element figures on the Cross-check sheet are typed in and won't update.

Ravi

Files are in output/:
- WO-26-0738_GM6_die_design_workbook.xlsx
- WO-26-0738_GM6_device_definition_sheet.pdf
