I've completed Form E-27 for T-114 and written the two-page letter. Two things can't wait for December 1 and December 4:

- **Today: push the emergency disconnect (SD1) in on T-114, tag it and the hazard switch, and leave both alone until the checkout.** While SD1 is out, one press of the hazard switch turns on the motor controller, even with the key off.
- **Don't release the eleven harness sets to Rev C on December 4, even if T-114 matches the chart.** The chart shows what Rev C will read, and Rev C has two design errors that T-114 will match.

**The two errors**
1. **The hazard switch turns the tractor on with the key off.** With the hazards on, 12 V feeds back through wire 212 and fuse F9 into everything the key powers. If someone sits down, releases the park brake, picks a direction and presses the pedal, it drives. A spare set of contacts already in the hazard switch can fix this, with a change to the dash harness only.
2. **The CAN data network has three 120 ohm resistors instead of two.** It will read 40 ohms where 60 is correct, which is likely to cause faults that come and go. The fix is to delete R7.

**A full match also leaves four things unproven:** the charge lockout (relay K2, which keeps the tractor off while it is on the charger), the stop lamps, the horn and the turn signals. The chart never operates them in a way that would show a fault. The letter adds short function checks for them, to do on December 1 after conditions G and H.

Release the eleven to a corrected Rev D only, and only after T-114 has passed the function checks, been corrected and passed the retest in the letter. The retest includes the turn signals, because the fix reroutes their feed and no chart reading would show a bad connection there.

**For Sara and Guadalupe**
- Key OFF is not dead. While SD1 is out, the controller stud has 74 V on it. With SD1 pushed in, the battery side is still live.
- In condition F the drive wheels turn. One person should stay on the seat while the other takes the readings, clear of the wheels. Move the leads only with the pedal up and the wheels stopped.
- I recommend having someone qualified on 80 V with them on December 1.

**On the chart**
- Every required blank is filled, and the layout is the same. I added one key line and two colors. Orange marks the 80 V rows, where the black lead goes on the pack negative post. Pink marks condition B readings caused by the hazard switch error.
- The X2 and X4 cavity maps are turned from Larkspur's drawing to show the wire side with the latch up.

**Assumptions to check**
- Six ground wires have no number on the drawings. I entered 240 and marked each one as assumed.
- The match limits in the letter are my own judgment. The encoder supply limit on the chart (11.4 to 12.6 V) is from the controller manual.
- The function checks and the order for starting up in conditions E and F are also my judgment, not Larkspur's.
- Everything comes from the drawings and data sheets. Nobody has checked it on the tractor or contacted Larkspur.

The letter is dated November 23 and set up for Yasmin Greene's signature, but it is not signed.

Files are in output/:
- Form_E-27_T-114_completed.xlsx
- Letter_T-114_Checkout_and_Harness_Release.docx