**#business-systems** | Tuesday, April 21, 2026

**Teresa Thibodeaux** 9:04 AM
Good morning. The managers have approved the requirements for the Homeowner Services weekly phone report, and I should like to have it built. At present I copy totals from the phone system's Queue Activity screen by hand, and they do not tell me what I need to know. The requirements document sets out what the report must show and how each call is to be counted.

**Jamal Herrera** 9:11 AM
Good morning. This one is yours, please. We have not written anything against the Halden call records before, so you will need to work from the vendor's CDR reference guide and their support bulletin on queue statistics. I have attached both, along with this morning's export and our phone setup list. The export runs through Monday the 20th because the console works in UTC days.

Please write it in Python, to run on the reporting PC as described in section 5 of the requirements. Put the instructions for running it in a comment at the top of the program, so that whoever covers Mondays can follow them.

**Teresa Thibodeaux** 9:15 AM
Thank you. Please also send me the finished report for the week of April 13 through 19. I will take it to the managers' meeting on Friday morning, and the representatives will begin on the callback list as soon as it arrives.

**Jamal Herrera** 9:17 AM
To confirm, we need two files by the end of Thursday:

1. The program, `phone_report.py`
2. The report it produces for that week, `Phone_Report_2026-04-13.xlsx`

**Attachments**
- Weekly_Phone_Report_Requirements_v1.2.docx
- Halden_Voice_6.2_CDR_Reference.pdf
- Halden_Support_Bulletin_SB-0231.pdf
- CDR_CBCM01_20260413_20260420.txt
- Phone_Setup_List.xlsx
