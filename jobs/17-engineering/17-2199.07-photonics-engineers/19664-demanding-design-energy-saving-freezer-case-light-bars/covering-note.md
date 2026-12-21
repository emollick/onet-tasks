Teresa,

The FV-5 light bar design is done, but it doesn't reach 2.0. It saves **1.88 kWh a day** all in (4.66 down to 2.78, about 40%). With LEDs at the top of their voltage range that drops to 1.82, so I'd plan on **1.8** for Gloria's spec sheet, once a first case has been tested. Material is **$132.34 a case** against her $142.

**The design**
- **LED:** 416 Brightmoor BM3030-D per case.
- **Driver:** one Tarrant TX-60 at 1,090 mA feeds all six bars.
- **Boards:** three assemblies. The mullion top and bottom boards use the one-sided RF-70S lens, pointing left and right in turn. The mullion middle uses RF-70D. The end frames use RF-70S pointing at the door.

| | Limit | New design | Today |
|---|---|---|---|
| Average light in the dimmest door, at 50,000 h | 1,250 lux | 1,261 lux | 1,480 lux (new LEDs, 24 C) |
| Brightest to dimmest point | 2.5 : 1 | 2.45 : 1 | 8.4 : 1 |

The new figures are calculated. The same model run on today's bars matches Marvin's 270 readings, with no offset in the average and 1.1% scatter.

**What would get to 2.0:** the Corvane LED would save 2.04 typical. Its life test stops at 6,000 hours, so it can't support the 50,000-hour figure LTG-014 requires. A 9,000-hour reading could change that, so it's worth asking Corvane when one is due.

**Before you cut boards**
1. **Can the board shop build each case set from one LED reel?** Contrast has only 2% to spare, and mixing reels can break the limit. The fallback puts mullion boards on the end frames too. It drops the saving to 1.63 and costs $142.77, which is 77 cents over.
2. **What is the TX-60's output current tolerance?** It isn't on the datasheet, and average light has only 0.9% to spare. Covering 5% would pull the spec sheet number down to about 1.7.
3. **Is Alexander fine with one driver per case?** Today there are two. If this one fails, all five doors go dark.
4. **What screws hold the boards?** Heads over 5.2 mm would touch the lenses on the mullion top and bottom boards.

I left the Harpeth part and drawing numbers blank on the DXF for you to assign. String lines on it show connection order, not copper artwork. In the workbook, the options comparison and the 24 C first-case target are pasted results. The rest of the design calcs are live, but the LED count and string layout are fixed.

Files are in output/:
- FV-5_light_bar_calcs.xlsx
- FV-5_light_bar_boards.dxf
- FV-5_light_bar_design_note.pdf
