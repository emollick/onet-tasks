**From:** Heather Lawrence, Hardware Engineering Manager, Tintic Geophysical
**To:** Tunde Cooper, Hardware Engineer, Granary Embedded Systems <tunde.cooper@granaryembedded.com>
**Date:** Tuesday, March 17, 2026
**Subject:** PCIe 5.0 session on April 2, what we need from you

Tunde,

Thanks for agreeing to run our hardware group's technical session on Thursday, April 2. The topic is moving from PCIe 4.0 to 5.0. We are respinning the TG-4200 recorder carrier for your GE-C9 module, and nobody here has done a 32 GT/s board. You have 45 minutes, then 15 for questions.

Please send me two files by Friday, March 27:

1. The slide deck (PowerPoint), about 15 slides, with speaker notes. Two of the group are on the field truck that week and will only read it, so the slides and notes have to make sense without you talking.
2. The loss budget workbook (Excel) behind the worked example, with live formulas, so Juan can change a length or a material and see the result.

Use our board as the worked example. Take all six PCIe channels at the rate we want with GE-C9, on the laminate we have now and on the alternate the board shop quoted. I want people to see which ones work as routed, which need something done, and what. Show today's 16 GT/s result next to it for the four that are moving up.

The group sent in eight questions. Please answer every one in the deck. For Juan's question on our routing rules, go through the sheet line by line: what stays, what changes, and the new value.

Skip the PCIe basics. They all know lanes, link training and what a loss budget is for, at least roughly.

Attached:
- Session_questions_2026-03-13.docx
- TG4200_PCIe_channels.xlsx
- TG4200_coupon_IL_lot2231.csv (Laura's measurement, current laminate)
- JRC_Q26-0318_TG4200_stackup.pdf (board shop)
- TG-DR-014_PCIe_routing_rules_revC.docx
- Granary_TN-118_GE-C9_PCIe_numbers_rev2.pdf (the copy Sean Stone sent us)

Thanks,
Heather
