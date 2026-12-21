Anna,

The Outlook (three pages) and the forecast workbook are finished. I can't send email from here, so both are in the output folder.

**The first short year has moved from 2037 to 2034.** The base case is 450 thousand short tons short in 2034 and 3,210 short in 2040. The first short year is 2033 in the tight case and 2039 in the easy case.

**For Jack**
- **Consumption:** 2025 came in at 5,310 thousand short tons, against our forecast of 5,170. The higher forecast alone moves the first short year to 2036.
- **New closing date:** the February stipulation on LI-05 takes it the other two years. It would give 2034 even at No. 11's consumption.
- **New permit:** the one issued in November trims later shortfalls but doesn't change the first short year.
- **Don't split the 520:** "At a glance" says 520 of the 2037 increase comes from the closing date, net of the new permit. The closing date's share alone is exactly LI-05's annual cap.

**Please decide before it goes to members**
1. **Is it all right to leave out the tonnage stranded at closing sites?** No. 11 gave 3,120 for two sites. This year's figure is 8,000 for three, and subtracting one from the other would expose LI-05. I left it out of the Outlook; it is in the workbook.
2. **Are you comfortable with regional figures that come down to one site?** This affects Long Island in 2034–2036 (400, 400 and 280), its 2035 reserve, and New Jersey in 2039–2040. Section 7.1 tests company counts in the base year only, so I published them, as No. 11 did for New Jersey in 2039. The text doesn't draw attention to them.

**Checks**
- **Figures:** every figure in the text and tables matches the workbook.
- **Model:** run on No. 11's basis, it reproduces No. 11's Table 1 to within about 11 thousand short tons and gives the same first short year.
- **What-ifs:** I changed closing dates and permits in the workbook, and the results matched a separate calculation each time.

**For Ryan:** closing dates are in `In_EndDates` and permits are in `In_Permits`. `Text_Check` flags any figure in the issued text that no longer matches after a change.

**My assumptions**
- I kept No. 11's log-log equations, and "Method in brief" says so.
- I read the pending berth permit's 900 thousand metric tonnes as a new total limit, not an addition. It affects only the easy case.

The workbook holds company data and licensed Corlears data, so it should stay in the office.

Files are in /work/output:
- Concrete_Sand_Outlook_No12_July2026.docx
- Sand_Forecast_Workbook_No12_CONFIDENTIAL.xlsx
