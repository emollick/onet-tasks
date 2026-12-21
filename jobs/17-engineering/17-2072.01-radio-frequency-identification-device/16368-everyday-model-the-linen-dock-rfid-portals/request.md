# Clean dock RFID portals: notes from Wednesday 13 May 2026

**There:** Omar Walsh, Laura Jones, Stephen Delgado, Yuki Fuller, Juan Li. Typed up by Heather Riley.

Thank you all for a good hour, and Yuki especially for the cart test.

**What we settled**

- All six ship lanes get the same portal: four antennas, one antenna model, one low and one high mounting height.
- With the heavier of Yuki's two loads in the cart, every check point on RF-102 needs at least 6 dB of margin from its best antenna.
- Every antenna radiates the same power, as near as the reader steps allow. We want the lowest power that gets the 6 dB, inside the FCC limits.
- A tag on a cart in the next lane, or in the rewash queue, has to stay at least 3 dB short of waking up. Stephen will give up floor for shield panels only where they're needed.
- Laura would much rather pull CL-240. CL-400 goes only where a run needs it.
- Read speed is closed. Yuki's bench run cleared a full cart at walking pace in Mode 3, so we're running Mode 3.

**Action item: the portal model (you, by Wednesday 20 May)**

Please build the RF model of the portal in Excel and use it to choose our setup. Omar will order from it and Laura will set the readers from it, so it needs:

- the antenna model and mounting heights, with every other combination we could have built run alongside
- a read map of the cart cross-section for the setup you pick, for both loads
- one row for each of the 24 antennas, with cable type and transmit setting
- which panel positions on RF-101 get a panel

Keep the formulas live, please, so we can change a cable length or a load later and see what moves. One .xlsx is all we need.

Yuki's test, the drawings, Laura's cable schedule and the data sheets are in the folder. Thank you for taking this on!

Heather
