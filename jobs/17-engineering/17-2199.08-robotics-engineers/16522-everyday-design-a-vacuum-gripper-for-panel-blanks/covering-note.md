Carolyn,

The vacuum tool for powder line 1 is ready as drawing MFP-26-0318 rev A. You have the drawing set, the plate DXF and the page of numbers for Lucas. I built the drawing number from your PO.

One tool handles all four blanks with no changeover. It uses six Kolbrand OG-60-N cups on spring compensators, and one VE-10 ejector on one vacuum circuit. That takes both wrist outputs and one input, leaving one input spare. All six cups land on solid metal on every blank and clear the 4 in. hook strip.

**Pick positions for David** (flange center from the lower left corner, hook edge up, inches):

| Blank | X | Y |
|---|---|---|
| EC-2201 | 17.00 | 17.00 |
| EC-2214 | 15.00 | 15.50 |
| EC-2226 | 14.00 | 16.00 |
| EC-2240 | 12.32 | 8.60 |

The robot flange +Y (dowel hole) points to the hook edge. Robot +X then runs opposite to blank X. Teaching heights are on sheet 2.

**Worst case, all on EC-2201 (calculated, not tested):**

| | Result | Limit |
|---|---|---|
| Holding safety factor, vertical, light oil | 3.3 | 2.5 min |
| Grip time, before valve and signal delay | 0.28 s | 0.5 s max |
| Tool weight | 6.1 lb | – |
| Share of robot rating, tool plus blank | 73% | 90% max |

**Friday's plate:** the file is 1:1 with no kerf allowance. Etch the robot side. The only work after the laser is the dowel hole, drilled 5.8 mm and reamed 6 mm H7.

**Please check on your side:**
1. Do you have the robot accessory bag, R12-ACC-04? The centering disc and dowel come from it, and they are the only parts besides the plate that we are not supplying.
2. Can the stack sit within 0.12 in. of the taught position? EC-2214 and EC-2240 have the least room around the cups.
3. Is wrist rotation limited to 120°/s with a blank? The robot's inertia limit assumes it, and HS-04 doesn't show the setting.

**For Lucas:**
- **Wet oil:** EC-2201 drops to a safety factor of 2.4, under the 2.5 target. Wipe any sheets that come off the press wet.
- **Double blanks:** two stuck EC-2201 sheets would overload the robot, and the tool can't detect that. The double-blank check at the cart has to be working.
- **Power or air loss:** the ejector holds vacuum, but Kolbrand gives no hold time. It needs to be measured on the finished tool.
- **EC-2226:** it overhangs the cups by 9.9 in. against a 10 in. guide for plain sheet, and this one is slotted. Watch it on the first slow cycles.

**Still open with us:** Kolbrand states in print only that the compensators are silicone free. We need the same in writing for the cups, ejector, manifold, tube, fittings and cable before we ship. We also need to check the cable pinout before it is plugged in, because the catalog doesn't give it.

The drawn, checked and approved boxes are blank for signature.

Files are in output/:
- MFP-26-0318_drawings_revA.pdf
- MFP-26-0318-1_plate_revA.dxf
- MFP-26-0318_numbers_revA.pdf
