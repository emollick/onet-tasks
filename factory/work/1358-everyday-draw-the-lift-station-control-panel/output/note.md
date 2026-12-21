Dear Ms. Cox:

Submittal 40 67 17-02, the electrical drawings for LCP-7, is ready for your review. It is the four-sheet set as Revision A, ISSUED FOR APPROVAL, on the District border: one 11 x 17 in. PDF and one DXF per sheet.

I checked the wiring as drawn against the Part 3 sequence, including power loss, phase fault and alternation. I also checked every field conductor against Ms. Hawkins's schedule, and all of them agree. The DXF files passed a file audit, but I have not opened them in AutoCAD.

**For your decision, before fabrication is released**

**Should a loss of 120 V control power be reported to the RTU? I recommend yes.**

- **The gap:** if CB-5, CB-7 or CB-8 trips, both pumps stop and the high-level alarm is dead. DI-7 still reads "power / phase normal", because PMR-1 is fed from the 480 V bus. A CB-5 or CB-7 trip also cuts the RTU cabinet's 120 V supply through CB-11, leaving the RTU on its battery.
- **The fix:** add one control relay, the same type as CR-1 to CR-6, with its coil across wires 118 and N. Its normally open contact goes in series with PMR-1 contact 21-24 on line 329. DI-7 would then open on loss of control power as well as on a phase fault.
- **What it involves:** no new field wiring or RTU point. The approved equipment list and enclosure layout would need a revision for the added relay, and we would reissue sheets 603 and 604.

The drawings now follow the specification and the approved equipment list, which has no relay free for this, so it is not shown. If you prefer to leave it out, they stand as submitted.

**How the panel will behave**

- **Restart after an outage or phase fault, in AUTO:** the lead pump waits out the 10-second restart delay of PMR-1, and the lag pump follows 15 seconds later.
- **The same, in HAND:** a pump restarts by itself when PMR-1 resets. If both selectors are in HAND, both pumps start together. The specification allows this, since the staggered start applies only to automatic control. Note 2 on sheet 602 tells the crew.
- **Existing field colors:** orange in W-1 and W-2 is a 480 V phase, although EDS-01 uses orange for circuits fed from outside the panel. Red and white in the pump power cables are also phases. Sheet 604 covers all of these, and the white conductors are to be re-marked black.

**What I assumed**

- The common 120 V neutral (N) is #10, to match the T-1 secondary. The receptacle and RTU neutrals are #12, to match their supply wires. The approved conductor table does not list neutrals separately.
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