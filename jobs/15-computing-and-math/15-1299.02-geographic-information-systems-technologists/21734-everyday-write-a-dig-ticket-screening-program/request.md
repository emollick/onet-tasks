**From:** Virginia Armstrong, Damage Prevention Manager, Richardson Creek Communications
**To:** Adaeze Ward, GIS Technician, Sugar Creek Utility Locating (award@sugarcreeklocating.com)
**Cc:** Kevin Graham (kgraham@sugarcreeklocating.com); Isabella Crabtree, RCC IT; Reggie Lynch, RCC
**Date:** Wednesday, March 11, 2026, 8:17 AM
**Subject:** Ticket screening program, Exhibit C, due March 18

Adaeze,

Kevin tells me you are writing the ticket screening program under our agreement. I need it by noon on Wednesday, March 18. Isabella will install it on our server that afternoon, and it goes live on April 1.

Exhibit C, Rev 2 is the specification. Please follow it to the letter, including file names, column names and column order, because our billing import reads them as written.

Send me one zip file containing:

1. The program, screen_tickets.py, and its settings file.
2. The three output files from running it on the March 9 day file against our March 2 facility file.
3. A run note of one page or less (.md or .txt) for Isabella: what to install, the command to run, and how to change a distance. She knows servers and Python, not GIS.

Reggie screened 14 of the March 9 tickets by hand. Your results must agree with his on all 14: disposition, reason, nearest facility, hit count, and distance to within a foot. If one does not, find out why before you send anything.

We will run this every night on files you have not seen, with a new facility file each month, so nothing in it may be particular to March 9. A ticket marked CLEAR gets no locator. If the program clears one it should not have, somebody cuts our cable.

Attached:
- Exhibit_C_Ticket_Screening_Rev2.pdf
- RCC01_tickets_20260309.json
- RCC_facilities_20260302.gpkg
- Hand_screened_20260309.xlsx

Virginia Armstrong
Damage Prevention Manager
Richardson Creek Communications, Monroe, NC
