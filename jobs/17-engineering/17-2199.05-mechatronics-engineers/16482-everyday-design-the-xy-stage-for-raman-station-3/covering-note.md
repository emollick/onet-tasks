Marisol, the RS-3 design workbook is ready. Both axes meet every DS-07 rule and all of Sharon's limits. The parts come to **$4,780** against the $5,500 cap. With orders out 30 November, the last parts arrive 25 January, two weeks ahead of the 8 February date.

| | X axis | Y axis |
|---|---|---|
| Guide | KGR15-520-2R4B-SP | KGR15-280-2R4B-SP |
| Screw | BT1610-270-C5 | BT1205-120-C5 |
| Motor | HV-M06-020 | HV-M04-005 |
| Coupling | CB-32-14-10 | CB-20-08-08 |
| Scale | LG-270 (glass) | LG-120 (glass) |

| Error at the stone | Estimate | Limit |
|---|---|---|
| X | ±5.30 µm | ±6.0 µm |
| Y | ±5.23 µm | ±6.0 µm |
| Z | ±3.28 µm | ±8 µm |

**Zero-expansion scale, for Shirley and Danielle:** don't buy it.
- **Why it's worse:** the steel tray grows as it warms, and the glass scale grows nearly as much, so most of the error cancels. The zero-expansion scale doesn't grow, so the tray's full growth shows up as error.
- **X axis:** the error would go from ±5.3 to ±6.5 µm, over the limit.
- **Cost:** buying it for both axes takes the parts to $6,736. Even one axis alone breaks the cap.

**For Jose:**
- **Changing masses:** he can type new plate masses on the Masses sheet and see what moves against today's numbers. There is room for about 3.9 kg more before the X drive gets too soft, and no approved screw would fix that.
- **Error budget:** plate masses don't affect it.

**For Barbara:** the Parts list is sorted by maker. Each guide line is one full set, so the quantity is 1. If the orders slip, the guides must still go out by 14 December.

**Worth knowing:**
- **Little slack in accuracy:** a coarser guide or a steel tape scale on either axis breaks the ±6 µm limit.
- **Temperature:** the data is one October week, with a peak of 22.1 °C. The design holds to about 26 °C at the stage, so check that against a summer week when you can.
- **My assumption:** I put the cable chain's moving mass on X only, as the drawing seems to group it. Y has plenty of room either way.

The rejected options are in the workbook with the reason for each, along with my other assumptions.

Files are in /work/output:
- RS3_XY_stage_design_workbook.xlsx
