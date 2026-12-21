**Work order GS-26-0217**
**Opened:** Monday, February 9, 2026
**Requested by:** Nancy Watkins, Manager, Geotechnical Services, Spokane (nwatkins@pacificcontinentalrwy.com)
**Subject:** Inclinometer reduction program, Kootenai Subdivision
**Needed by:** Thursday, February 19

Hello, and thank you for taking this one on. Harold has been reducing our inclinometer readings by hand, one survey at a time, and with four active casings he can't keep up. I'd love to give him and Danielle a program that does the job.

Please write it in Python. It should read the readout exports and the casing register, reduce every survey the way GS-114 sets out, and write the workbook and the PDF charts described in section 7. Danielle and Harold will run it from the command line each time Betty brings in new readings. Each new export carries all the surveys to date, so they should be able to point the program at a folder of fresh exports and run it without touching the code. Their PCs have Python 3.11 with numpy, pandas, openpyxl and matplotlib, and nothing else can be installed. Neither of them is a programmer, so if a file can't be read or a casing isn't in the register, please have it say so in plain words.

Harold's hand reduction of SCB-1 for October 14 is attached. He checked it carefully, so your numbers should match his to 0.001 in.

Please send back:

1. The program (.py), with short instructions for running it at the top of the file.
2. The workbook (.xlsx) and charts (.pdf) it produces from the attached exports, which run through last week's readings. Stephanie Gordon in Division Engineering will use these on her slope call on Friday the 20th, so they should be ready to hand to her as they are.

Attached: four exports (SCB-1, SCB-2, SCB-3, RC-1), the casing register, GS-114 Rev. 3 and Harold's hand reduction.

With thanks, as always,
Nancy
