**From:** Cheryl Medina <cheryl@pryorgapradio.com>
**To:** Andre Sandoval <andre@pryorgapradio.com>
**Date:** Tuesday, June 9, 2026, 8:05 AM
**Subject:** Security spec for the Switchback terminal

Good morning Andre,

I hope you got up the Beartooth over the weekend. I have a nice one for you this week.

The sheriffs' data net has signed off its security requirements, so it's time to design the encryption for the SB-2. Please write the message security specification: how messages are encrypted and authenticated, how the keys are made, sent out and changed, and what happens when a terminal is lost. It needs to fit the radio we have. The frame sizes are fixed and the AM-20 module is already on the board.

Two people will work from it. Ruben will write the firmware straight from your document, and his note says what he needs. Carl Burns reviews it for the sheriffs before their committee votes. He'll want to see each of their requirements answered, with the arithmetic behind your tag length, counters, key changes and airtime, so he can check it himself.

Please send me two files by end of day Friday:

- the specification as a Word document, number PG-2026-014, Revision A
- the test vectors as a JSON file, worked from Ruben's bench inputs

Everything you need is in the folder: the sheriffs' requirements, Abigail's air interface, the pages from the AM-20 manual, Kayla's fleet plan and pilot counts, and Ruben's note and inputs. Where the design is a judgment call, make the call and say why in a line or two. You know this far better than any of us.

Thank you for taking this on. I've told Lorraine Walsh she's in very good hands, and I meant it.

Warmly,
Cheryl

Cheryl Medina
Pryor Gap Radio Works LLC, Billings, Montana
