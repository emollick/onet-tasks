Gloria,

RD-1 is ready for the router: all 15 parts Deepa routes to CNC are drawn and tagged, along with the full-size assembled plan. I laid the plan over SD-1 and SD-2 as a check, and it only differs at Helen's two changes. I haven't opened the DXF in our CAD or in George's CAM software, so he should do a test import before Thursday.

**Helen's red notes are in**
- The TT front corners are R3 at both ends instead of R2. The back corners stay R1/2.
- The last grommet in WS-2 is at 66° instead of 72°.

**Where Emma should look first**
- **Bending ply:** each layer is developed at its own mid-thickness radius, R95.4375 inner and R95.8125 outer. The slots are placed at the same radius.

| Skin | Cut length |
|---|---|
| SK-1 | 59.965 |
| SK-2 | 79.954 |
| SK-3 | 80.268 |
| SK-4 | 60.201 |

- **RB-1 cable holes:** they are 5.500 and 25.500 up from the bottom of the part. SD-4 gives 6 and 26 above the floor, and the rib starts 1/2 above the floor.
- **GB-1 notch:** the inside corner is R1/4 per CNC-04, because the shop drawing gives no radius.

**For George**
- The draw-bolt slots are 3/8 wide, as in CNC-04 Fig. 1, so the standard 1/2 tool won't fit them. All 16 pockets need a smaller cutter for the slot.
- The top plate dados and draw-bolt pockets are on the PKT_B layers, drawn as seen from above and not mirrored.

**My choices**
- In the plan, shared edges are drawn once, so the parts there are not separate closed shapes. The cut parts are.
- EP-1 and the back skin face are dashed in for reference. MP-1 and AG-1 are left out.
- The template's dimension styles use a comma for the decimal, so I set mine to a point.
- The title block says J. Novak, 11/11/2026. Change it if you want something else there.

The check plot is 11 sheets: two of the assembled plan and nine of parts. Sheet 2 also has a list of every part with its overall size and sheet number.

Files are in output/:
- 26-318_RD-1_layout.dxf
- 26-318_RD-1_checkplot.pdf
