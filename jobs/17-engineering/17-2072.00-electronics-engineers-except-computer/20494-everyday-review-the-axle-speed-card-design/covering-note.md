Theresa,

It's a hold. Please don't place the pilot board order on Friday. The filled-in DR-07 is attached, and the reasons on its cover can go to John as they stand.

**Does it cure the dropouts?** The input half does. At 3 km/h and the largest sensor gap, the weakest signal is 309 mV and the worst card needs 230 mV. The output and supply halves aren't ready, and weak outputs could bring missing pulses back.

**Class A comments, all to close before boards are ordered:**
1. **Outputs too weak:** each one drives two receiving cards and must sink 9.1 mA. By our derating rules it can be relied on for 2.2 mA. Tyler counted one receiver.
2. **Regulator overheats:** it reaches 150 °C at 45 V in 70 °C air. Our limit is 110 °C and the part's maximum is 125 °C.
3. **100 V transient:** it puts 67 V across the regulator, which is rated for 60 V.
4. **Cold:** the regulator isn't rated below 0 °C, and the card must work at -25 °C.
5. **Axle 3 and 4 outputs swapped:** pins 17 and 18 don't match slot A5.

Hector's tests passed because they used one load, bypassed the regulator in the hot and cold runs, and used a fixture wired from the schematic.

There are also three B and four C comments. Comment 6, on the input resistors, is a B but may change the board, so Tyler should fix it in the same revision.

**To lift the hold:** Tyler sends a revised schematic, parts list and calculations that close 1 to 5, and we re-review. That needs no new boards. He should work 1 and 2 together, because more output drive means more heat in the regulator. I can't give you a new order date until he has a fix for those two.

**Please note:**
- I dated the form July 15, the day you need it. Change it if you sign off on another day.
- I marked 5.1, one pulse per tooth, as "Meets" for detection at the input only. Whether the pulse reaches the receivers is under 6.1, which fails.
- 6.3, the output LOW time, is "Not shown". It has only been measured at room temperature with one load.
- I suggest the full retest in comment 8 is done on a pilot card before any go into cars. As a Class B comment it doesn't block the build, so that is your call.

The file is `output/DR-07_4417_ASC-2_design_review.xlsx`.

Ann
