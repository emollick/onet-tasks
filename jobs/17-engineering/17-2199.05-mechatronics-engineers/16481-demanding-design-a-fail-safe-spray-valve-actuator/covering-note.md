Gloria,

The sizing workbook and a four-page design memo are done. Isabella can place Friday's order from the Order sheet: **$2,111.00** for two actuators. The last parts arrive about December 28. Parts for one actuator come to $917.50.

**The design meets every requirement except R4, the 0.15 s opening.** Full open takes 0.21 s on a 22 V battery and 0.17 s on a normal bus. The motors and gearing that could open faster either overheat holding the disc or can't break a dry seat.

Donald rarely sprays wide open, though. At the angles he used on August 19, the valve is in position in 12 to 23 feet at 145 mph, even at 22 V. He asked for 30 to 35. The paragraph for him is on page 2 of the memo.

**What we're buying**
- **Motor and gearhead:** B35-24 motor with the P42-3-81 gearhead.
- **Spring:** TS-23, wound to 165° with the valve shut.
- **Electronics:** VMC-2420Z drive and MAH-14 encoder on the stem. The 2420B drives and 12-bit encoders on our shelf are not substitutes.
- **Power-loss circuit:** two relays and a 3.3 Ω resistor. The spring shuts the valve in 0.87 s at worst, or about a quarter second from a normal spraying angle with the pump on.

**Before Friday**
- Isabella should confirm the vendors will hold their quantity-4 prices on two.
- The stem coupling isn't on the quote sheet. It has to carry 22.5 N·m.

**Before wiring**
- Lucas needs to confirm two things I assumed about the flow controller:
  - It goes straight to the last working angle when the booms come on. If it ramps up instead, Donald won't see the times above.
  - It can drop the spray enable signal at the end of each pass.
- Varden needs to confirm how the drive's enable input works and whether it has a fault output. If the drive faults with power still on, the valve shuts but can damage the gearhead.

**Bench risk:** shutting time and spring margin both depend on gearhead drag, which the maker doesn't publish, so I estimated it. Abigail's first three tests check this. If the estimate is off, the fixes are trim resistors (on this order) or a stronger spring, three weeks out and not on this order.

In January, change the yellow cells on the Inputs sheet and the results update, including the opening, closing and motor temperature simulations. The blue-grey columns are pasted results and won't move.

Files are in output/:
- FV-3_actuator_sizing.xlsx
- FV-3_actuator_design_memo.docx
