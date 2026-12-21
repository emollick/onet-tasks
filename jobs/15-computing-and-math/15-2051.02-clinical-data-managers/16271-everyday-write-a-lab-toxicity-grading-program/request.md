**From:** Helen Jacobs, Associate Director, Biostatistics, Wynmere Oncology
**To:** Sean Choi, Clinical Data Manager, Jordan Creek Laboratories (sean.choi@jordancreeklabs.com)
**Cc:** Cynthia Lucas
**Date:** Tuesday, March 10, 2026
**Subject:** WYN-204-201: lab toxicity grading program

Hi Sean,

Friday's transfer loaded without a hitch, thank you. You and Diane make that part of my month very easy.

Cynthia tells me we have programming hours left on the work order, and I'd love to use them on this. Every month Alice grades the lab results by hand before our safety review, and with 38 patients now dosed it has outgrown her spreadsheet. Could you write us a program that does it?

It should read your lab transfer and our exposure export, grade everything to CTCAE v5.0 following Alice's rules, and write the four-sheet workbook laid out in section 7. We'll run it ourselves each month on the new pair of files, so please let us point it at them without editing the code. Python or R is fine, whichever you prefer. We have pandas and openpyxl on one side and tidyverse and openxlsx on the other, but no SAS license.

I've attached the grading rules, your transfer spec, and the February and March file pairs. February is there so you have a second month to try it on.

Please send back:

- the program, as one .py or .R file
- the workbook it produces from the March 6 files (.xlsx)
- a short README, a page at most, on how to run it and what to check if it stops

Alan Rodriguez, our medical monitor, will be working from the March workbook at the safety review on Thursday the 19th, so having everything by Tuesday the 17th would be wonderful.

Thank you so much. Alice is already planning what to do with her free afternoon!

Warmly,
Helen
