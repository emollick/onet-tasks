Astrid,

The BMS-20 integration workbook is done, all six tabs. The skid fits CP-2 with no new card, because the pump drive moves to EtherNet/IP as CS-04 requires. As Rev B drew it, the drive needed an analog output card we don't have and one more digital input than we have.

**Numbers to check**

| Item | Result | Tab |
|---|---|---|
| Level scaling | 9.914 gal/in; 20 mA = 566.5 gal at SG 1.05 | 2, section C |
| Fill meter pulses | Change from 100 to 10 pulses/gal. Pulses are then 50 ms at 60 gpm, and the card needs more than 33 ms | 2, section D |
| Pump speeds | Transfer 40 Hz, CIP and maximum 50 Hz, minimum 20 Hz | 4, section A |
| 24 VDC supply | 6.64 A of 10 A, 66.4%. Every fuse branch passes | 5 |

The panel is nearly full afterward. The spares left are one PNP/contact input, two NPN-only inputs, one 24 VDC output and one low-voltage relay.

**Lawrence needs to agree to these before Rev C.** I built them into the workbook because the batch does not work as written without them:
- **Batch size (comment 13):** Each transfer stops with 60 gal left in the tank. Adding another 500 gal makes 560, and the 540 gal interlock stops the fill partway through the vinegar. I changed the recipe to top up to 500 gal, so each batch sends 440 gal to the filler.
- **60 gal stop (comment 12):** It needs a 3 s delay. Without it, a broken level loop ends the transfer before the loop fault is declared.
- **Failed release check (comment 14):** Rev B gives no way forward after a failure. I made HS-20A start a new 60 s check.

**Still missing before Kayla can finish wiring.** Every PLC point is assigned, but these are not in the files:
- **120 VAC feed (comment 16):** Kayla needs to pick and record the CP-2 breaker for the mixer coil and FIT-21. Lawrence needs to give the FIT-21 power draw.
- **Brine request (comment 17):** Lawrence needs to give the two terminal numbers in panel SB-1.

**Question for Lawrence, not in the workbook or on the comments tab:** Should XV-24 stay open until P-21 has stopped? E-302 closes it as the pump starts its ramp down, which takes 8 s from 40 Hz, so the pump runs against a shut suction at every normal stop. I would hold SV-24 on until the drive reports stopped, 12 s at most. If he agrees, the interlock matrix needs that one change.

I used general PowerFlex 525 knowledge for the factory jumpers, fault F059 and the network bit numbers. Check those against the drive manual before power-up.

The workbook is `output/BMS-20_CP-2_Integration.xlsx`.
