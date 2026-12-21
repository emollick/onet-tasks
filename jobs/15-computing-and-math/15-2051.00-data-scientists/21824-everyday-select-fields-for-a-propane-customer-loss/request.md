**From:** Selam Park, Controller, Tenmile Creek Propane
**To:** Caleb Zhou, Larrabee Fuel Analytics (caleb.zhou@larrabeefuel.com)
**Cc:** Yuki Mendoza
**Date:** Tuesday, September 15, 2026
**Subject:** Choosing the fields for our customer-loss score

Caleb,

Please choose the fields for our score of which residential customers will leave in the coming season. The export has 65 candidates. Our scoring table holds 12.

The rules:

1. Twelve fields at most, and fewer if fewer do the job. A category counts as one field.
2. Every field must be known on July 1, when we score. The dictionary shows when each is filled in and which one we may not use.
3. No more than two outside fields. Yuki loads those by hand.
4. The table only multiplies and adds, so use logistic regression on the fields as they stand. It can hold separate points for each code and for a blank.
5. Choose and fit on 2024-25 only. Use 2025-26 once, at the end, as the check. The short model's AUC there must be within 0.01 of a logistic model using every permitted field.

Our last vendor's list changed when we dropped one route. I want to see how often each field is picked when the selection is repeated on resampled accounts.

Send me two things by Friday, September 25:

- **An Excel workbook with three sheets.** First, the chosen fields in order of importance, with the points for each in the field's own units, and the constant. Second, all 65 candidates, each marked kept or dropped, with how often it was picked and the specific reason. If a field was dropped because it repeats another, name the other. Third, the 2025-26 check, short model against full.
- **The script that produces it,** in Python or R. Yuki will rerun it and expects the same numbers.

Yuki enters the points on Monday, October 5. I will read every line of the second sheet, so "not significant" is not a reason.

Attached: accounts_2024-25.csv, accounts_2025-26.csv, field_dictionary.xlsx

Selam Park
Controller, Tenmile Creek Propane, Lynden
