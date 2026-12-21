Tunde,

The LF-10M workbook and the wiring diagram (41-W-0107 Rev A, 11 x 17) are done. Duane can order from the workbook Tuesday afternoon; none of the open points below changes a purchased part. One point needs your decision before a frame ships.

**What I chose**
- **Drive:** HS-075 servo, PG80-20 gearhead and HSD-075 drive, with no brake. It is the only combination in the Saginaw quote that meets both tests on 120 V. It gives 381 in-lb at the jack against the 307.5 we need, which is 1.5 times Curtis's highest reading.
- **Coupling:** CJ095-H. The cheaper urethane version passes on the jack catalog torque but not on Curtis's readings.
- **Sensors:** LCS-10K load cell, 0.90% worst case at 500 lbf. LP-25 displacement sensor, within 0.0012 in.
- **Supply:** 11.5 A nameplate against our 12 A limit.
- **Cost:** up $2,029.08 a frame net, $171 under Carl's $2,200. Jerry's $185 bracket set is still an estimate, and assembly and panel labor are not included.

**Proof load**
The drive torque limit is set at 64%, whatever the load reading says. At that setting a stalled drive stops at about 13,700 lbf on the easiest-running frame. It still restarts at 10,000 lbf on the stiffest, with 4% to spare. The factory setting is 300%, so the limit must be changed before the motor is coupled.

**Your decision: jog speed**
- If the platen hits something solid at 2 in/min with a false load reading, motor momentum adds to that 13,700. I estimate the peak at 14,600 to 15,700 lbf, depending on frame stiffness, which nobody has measured.
- I left jog at 2 in/min as agreed. The first frame needs the stall test on the Build checks tab before it ships.
- If you would rather not wait for that test, set jog to 1 in/min. That keeps the estimate under 15,000.

**Before metal is cut or settings are final**
- **Jerry:**
  - The gearhead pilot depth is not in the bulletin, so he needs Saginaw's certified print.
  - He should measure the jack shaft extension and the jig-hole depth on a frame, because our drawing and the data sheets disagree.
  - The 1.00 in coupling hub length is my assumption; Wolverine should confirm it.
  - The motor stands about 15 in out from the base, so the crate needs checking.
- **Y. Fontenot:** How does the console know the DOWN switch sits at 0.15 in and not at zero? Fallback settings are on the Limits tab.
- **Duane:** The order list is set for one frame. Change the one cell if you want both labs' frames. The longest lead is three weeks, for the gearhead and the bracket set.

**For Curtis**
- I wired the drive's enable signal through the contactor as well as the console, so the motor goes free the moment the contactor drops. The seal-in therefore uses the contactor's spare pole.
- The enclosure must mount with its 16 in side vertical. I assumed it sits on the bench beside the frame.

The drawing is dated 08/18/26. I left drawn, checked and approved blank, and the LF-10M assembly number still needs assigning.

Files are in output/:
- LF-10M_drive_and_electrical_design.xlsx
- 41-W-0107_LF-10M_wiring_diagram_RevA.pdf
