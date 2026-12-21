**From:** Carolyn Yang, Service Planning, Cienega Valley Transit
**To:** Latoya Jones <ljones@rillitofieldresearch.com>
**Cc:** Ruben Nunez <rnunez@rillitofieldresearch.com>
**Date:** Monday, March 9, 2026
**Subject:** Processing program for the on-board survey

Latoya,

Ruben says you will be writing the processing program in our contract. It should turn the raw on-board survey export into our weekday route table. I will use it for the fall 2025 survey now and run it myself on the April 2026 survey, which will come with the same file layouts but new names, dates and counts.

In one run, the program should:

1. Read the export, the run log and the boardings file, set aside records we can't use and take out duplicates.
2. Give every usable record an expansion weight, following our specification (SP-014).
3. Make the route table in the 2022 layout: minority, low-income, no vehicle, and two or more CVT buses, each with its 90 percent margin. I need one line per route and a system line, plus the number of one-way trips on an average weekday.
4. Add a column that says whether each route's low-income share is above the system's. Margaret OBrien, our director, will use it to choose which routes get outreach before the July fare change. If the survey can't settle it for a route, the column should say that.

Our planning computers run Windows with Python 3.11, pandas, numpy and openpyxl. I can't install anything else. I can type a command and edit a settings file, but I don't read code.

Please send me, by Friday, March 20:

- the program (.py), with a settings file if it needs one
- its output from the fall files:
  - the cleaned records with their weights (.csv)
  - a list of every record set aside or changed, with the reason (.csv)
  - the route table (.xlsx)
- a note of no more than two pages (.docx) that tells me how to run it, what you decided where our documents left you a choice, and what Margaret should know before she uses the fall table

I am out of the office until the 20th, so make the calls you need to make and tell me about them in the note.

Attached:

- CVT_OB_export_fall2025.csv
- run_log_fall2025.xlsx
- CVT_boardings_fall2025.xlsx
- CVT_SP-014_expansion_specification.docx
- CVT_OB_codebook_2025-26.docx
- field_memo_25-117.pdf
- route_table_fall2022.xlsx

Thank you,
Carolyn
