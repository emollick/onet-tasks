Hey,

I'm off from Monday until after New Year's, so this one's yours. Sorry, I only got as far as pulling the files together.

We're replacing BenchTrack with a hosted shop system in the spring. Brittany Howard, who runs integrations at the new vendor, asked how the trade portal works with it today, so she can see what their side has to take over. You and Janet Davis (she runs production) are walking her through it on Thursday the 17th. What she needs is sequence diagrams, three of them:

- **SEQ-02 Upload and quote.** From the customer picking a file to a price on screen, or to the desk having to look at it.
- **SEQ-03 Approve and deposit.** From hitting Approve to the customer getting a BenchTrack job number.
- **SEQ-04 Weigh-up, balance and ship.** From the weigh-up showing in BenchTrack to the tracking email. Include the customer whose card gets declined and who pays from the link.

Draw what the code does now, not what we'd like it to do. All the code for these three is in the folder, and the README has the names we use for everything.

Please put the failures on there too, not just the good day. Brittany will definitely ask what happens when BenchTrack is down. The BenchTrack calls are the part she cares about most, so on those show the method, the path, and the fields we send and get back. Plain short labels are fine everywhere else.

SEQ-01 (sign-in) is in there as well. Make the new ones look like a set with it: same kind of arrows, numbering, boxes and title block. Version 1.0, your date.

What I'd like at the end:

- one PDF, 11x17 landscape, a page per diagram. Janet prints these, so if one gets too cramped to read, run it onto a second page.
- the editable source, so we can change them when the new system goes in. PlantUML, Mermaid, draw.io, whatever you like working in.

No need to touch the code.

Thanks, and happy holidays!

Dylan
