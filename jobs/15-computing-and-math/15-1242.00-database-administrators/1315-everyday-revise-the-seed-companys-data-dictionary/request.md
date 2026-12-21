Friday, January 16, 2026

SEEDOPS data dictionary: handover

I start on the Caldwell warehouse project Monday, so version 3.7 of the dictionary is yours. Nothing has been drafted. The January 6 council decisions and release R2026.01 both have to go into it. Noah Santos reviews it on Thursday, January 22, and it is published on Monday, January 26. The stewards and the report writers work from it that morning.

Two files go to Noah:

1. `SEEDOPS_Data_Dictionary_v3.7.xlsx`, the complete dictionary. Same sheets, same columns, same order as 3.6, with the change log carried on from where I stopped.
2. `SEEDOPS_descriptions_v3.7.sql`, the script that brings the column descriptions in the database into line with 3.7.

What you have:

- `SEEDOPS_Data_Dictionary_v3.6.xlsx`, the published version
- `DGC_Minutes_2026-01-06.docx`, the council's decisions
- `R2026.01_deploy.sql`, what Jin deployed on January 10, with the November hotfix at the end
- `catalog_columns_2026-01-15.csv` and `code_values_2026-01-15.csv`, pulled from production yesterday
- `DG-STD-02_Data_Dictionary_Standard_rev3.pdf`, the standard

How I want it done:

- The council decided what things mean. The wording is yours, and it has to meet the standard. Do not paste in the minutes or Jin's comments.
- Carry each decision through every term, column and code it touches, not only the ones the minutes name.
- Types and nullability come from the catalog extract, not from the deploy script.
- Leave every other entry exactly as it is. Some of the old definitions are poor. They have their own cleanup in the spring.
- Every change is in the log with its authority. Noah checks the log against the sheets line by line.
- Some columns in production have no description or an old one, because I fell behind. The script has to put those right too.

Put "Database Administration" under Prepared by.

Lars Sanchez
