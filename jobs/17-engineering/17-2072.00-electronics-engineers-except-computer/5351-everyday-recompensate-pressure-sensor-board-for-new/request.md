**Ticket ENG-30418**
**Opened by:** Michelle Okafor, Product Engineering
**Queue:** Electronics Engineering
**Opened:** Fri 11 Dec 2026
**Subject:** 2150 sensor board, re-do the temp compensation for the new die

Hi! So the rev C pressure die is here, and the 2150 sensor board is still compensated for the old one. We also want to sell this thing outdoors now (Hector has two Quebec mills waiting), so it has to hold from -40 to +85. Limits are in the new ES-2150-07. Oh, and Justin says the bench runs out of span trim with the new modules on a Rev D board, so the gain needs a look too.

What I'm after is the resistor change that gets us there: a new R7, a new R12, and R8A or R8B for each of the 12 pilot units. R7 and R12 have to be one value for everybody. The R8 pads are already there, we've just never used them. No new layout please!

Justin's chamber data is attached, plus the schematic sheet, BOM, approved resistors and the supplier's change notice.

Please send back:

1. An Excel workbook with your calculations and a table by serial number of what to solder in R8A/R8B, with the before and after errors. Justin will build the pilots straight from that table. Live formulas if you can, so he can check it.
2. The ECR, filled in, in Word. I started the form (ECR-26-0187). Leave the approvals blank.

Wei also needs a rule in the ECR for picking R8 on production units from the three-temperature fixture data.

Other bits: there are 340 bare-tested Rev D boards in stores, and I'd like to rework those, not scrap them. No rev B modules left, we used the last in October. Chamber 2 is booked for the pilots the week of January 11. New board would be Rev E. Jorge will do the drawing and BOM markups from your ECR.

Change board is Thursday the 17th, and Christine likes the package two days ahead, so Tuesday would be great. Thanks!!

Michelle
