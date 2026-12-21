I've completed Form E-27 for T-114 and written the two-page letter. **Don't release the eleven harness sets to Rev C on December 4, even if T-114 matches the chart.** The chart shows what Rev C will read, and Rev C has two design errors that T-114 will match.

1. **The hazard switch turns the tractor on with the key off.** With the hazards on, 12 V feeds back through wire 212 and fuse F9 into everything the key powers. If someone sits down, releases the park brake, picks a direction and presses the pedal, it drives. A spare set of contacts already in the hazard switch can fix this, with a change to the dash harness only.
2. **The CAN data network has three 120 ohm resistors instead of two.** It will read 40 ohms where 60 is correct, which is likely to cause faults that come and go. The fix is to delete R7.

The letter covers what to ask Larkspur for, which readings change after the fixes, and what Sara and Guadalupe need to know before they start. The main point for them is that key OFF is not dead: 74 V is on the controller stud now, because the batteries are connected. I also recommend having someone qualified on 80 V with them on December 1.

**On the chart**
- Every required blank is filled, and the layout is the same. I added one key line and two colors. Orange marks the 80 V rows, where the black lead goes on the pack negative post. Pink marks condition B readings caused by the hazard switch error.
- The X2 and X4 cavity maps are turned from Larkspur's drawing to show the wire side with the latch up.

**Assumptions to check**
- Six ground wires have no number on the drawings. I entered 240 and marked each one as assumed.
- The match limits in the letter are my own judgment.
- The order for starting up in conditions E and F is also my judgment, not Larkspur's.
- Everything comes from the drawings and data sheets. Nobody has checked it on the tractor or contacted Larkspur.

The letter is dated November 23 and set up for Yasmin Greene's signature, but it is not signed.

Files are in output/:
- Form_E-27_T-114_completed.xlsx
- Letter_T-114_Checkout_and_Harness_Release.docx
