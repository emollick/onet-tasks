**To:** Angela McCoy
**Re:** FX-0219, Rev A, ready for Jean

Angela,

FX-0219-L (2 sheets) and FX-0219-W (4 sheets) are drawn and ready for Jean to check. They are dated 12/11/2026, with CHECKED and APPROVED left blank. One point needs Jean's decision before anyone wires J1.

**For Jean to decide: sense wire gauge at J1**
- DS-114 section 10 calls for 26 AWG on the sense pair. FR-12 note 7 says J1 accepts only 14 to 20 AWG.
- The wires are W8 and W12 (TW1), going to J1-5 and J1-6. I drew them at 26 AWG per DS-114 and put a boxed HOLD note on W-1, with a reference on the wire list.
- If Jean prefers 20 AWG, only those two wire list lines and the hold notes change. The probes and holes stay the same, so this does not hold up drilling on Thursday.

**What is on the drawings**
- **Holes:** there are 61 holes, 59 for probes and 2 reamed for tooling pins. The probes are 37 size 100, 16 size 75 and 6 size 50.
- **Wires:** there are 61 wires, 11 shielded pairs and 7 jumpers. The fixture ID is set to 21.
- **Frame pins:** all 108 are shown as wired, jumpered, NC or CHASSIS.

I read the finished DXFs back against the board CAD, Douglas's access list and the FR-12 pin tables. Every hole position, net, channel and pin agrees. No solder cup has more than two leads.

**For Charlotte**
- In `FX-0219-L-1.dxf` the plate datum is at drawing 0,0, so the hole centers read directly as plate X and Y.
- L-2 is the mirrored wiring view and is marked "do not drill."
- I took the mounting holes and cable slot as already in the FR-12 blank, so they are not in the hole table. If the blanks come without them, they need adding.
- The inputs give no mounting hole size for S1. L-1 shows only its location, X 11.000, Y 8.600.

**For reading W-2:** J2 is drawn by channel, not in pin order, so each pair sits with its own shield.

Cheyenne

Files are in output/:
- FX-0219_revA_full_set.pdf
- FX-0219-L-1.dxf
- FX-0219-L-2.dxf
- FX-0219-W-1.dxf
- FX-0219-W-2.dxf
- FX-0219-W-3.dxf
- FX-0219-W-4.dxf
