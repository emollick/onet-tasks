**Plant Harlow handover**
Thursday, January 8, 2026

I move to the Elberton job on Monday, so the Plant Harlow groundwater statistics are yours. Here is where it stands.

We evaluate the ash pond wells twice a year for Oconee Basin Power. Until now it has been done in a spreadsheet, one tab per event, typed in by hand. Fatima Stephens wants that replaced with a program before she certifies the Fall 2025 event. I have gathered the files but have not written any code.

What is needed:

1. **A Python program** that reads the lab files and the field pH, works out the limits, and makes the determinations the way the Statistical Analysis Plan requires. It should run from the command line. Paul Munoz will run it for Spring 2026 and after. He does not write code, so a new event should only mean adding files and editing a settings file. Include a README he can follow and tests that show the calculations are right. numpy, pandas, scipy and openpyxl are fine. Nothing that needs a licence.

2. **A results workbook (.xlsx)** written by the program. Fall 2025 is the main event. Also run Fall 2023, Spring 2024, Fall 2024 and Spring 2025, so the record is on one basis since background was last updated. Include what Section 7.2 of the Plan asks for, and show how the design does against Section 5.

3. **A memo to Fatima (.docx, two pages at most)**. Tell her what Fall 2025 shows, what she needs to decide or do, and the method choices she is putting her name to. She is a hydrogeologist and knows the site. She will not read the code.

Put the program in one folder and zip it with the workbook and memo.

Fatima needs it by the end of Monday, January 12. Gerald Bowman at the cooperative gets her determination after that.

The files are the Plan, lab data from both labs, the December resamples, Paul's field log, the well table and map, Walter's background memo from 2023, and the old Spring 2025 sheet so you can see what was reported. EDD_columns.txt explains the lab layouts. Build the limits from the lab data, not from the old sheet.

I will be in the field from Monday with no signal, so write down any assumption you have to make.

Sven Martinez
Burnt Fork Hydrogeologic, LLC
smartinez@burntforkhydro.com
