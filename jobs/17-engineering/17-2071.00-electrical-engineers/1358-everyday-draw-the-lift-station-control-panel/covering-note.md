Dear Ms. Cox:

Submittal 40 67 17-02, the electrical drawings for LCP-7, is ready for your review. It is the four-sheet set as Revision A, ISSUED FOR APPROVAL, on the District border: one 11 x 17 in. PDF and one DXF per sheet.

I checked the wiring as drawn against the Part 3 sequence, including power loss, phase fault and alternation. I also checked every field conductor against Ms. Hawkins's schedule, and all of them agree. The DXF files passed a file audit, but I have not opened them in AutoCAD.

**For your decision**

1. **Should a loss of 120 V control power be reported to the RTU?** If CB-5, CB-7 or CB-8 trips, both pumps stop and the high-level alarm is dead. DI-7 would still read "power / phase normal", because PMR-1 is fed from the 480 V bus. The drawings follow the specification and the approved equipment list, which has no spare relay for this. Adding one would change the approved list, so I have not done so.

**How the panel will behave**

- **Restart after an outage or phase fault:** the lead pump waits out the 10-second restart delay of PMR-1, and the lag pump follows 15 seconds later. If both selectors are left in HAND, both pumps restart together. The specification allows this, since the staggered start applies only to automatic control.
- **Existing field colors:** orange in W-1 and W-2 is a 480 V phase, although EDS-01 uses orange for circuits fed from outside the panel. Red and white in the pump power cables are also phases. Sheet 604 covers all of these, and the white conductors are to be re-marked black.

**What I assumed**

- The enclosure and inner-door bonding jumpers are #8; the approved conductor table does not give a size.
- The pump monitor and alternator input wires are #14 dark blue.
- The control transformer is fed from L1 and L2.
- 480 V wire number prefixes not given in EDS-01 are listed on sheet 601.

**Title block**

- DRAWN BY shows "EFC" for the company, because no individual was named.
- The date is your due date, 07/24/2026.
- CHECKED BY is blank under EDS-01, Article 1.3. Our checker must sign before fabrication.

Files are in output/:
- LS07-E-600_Set_RevA.pdf
- LS07-E-601_RevA.dxf
- LS07-E-602_RevA.dxf
- LS07-E-603_RevA.dxf
- LS07-E-604_RevA.dxf
