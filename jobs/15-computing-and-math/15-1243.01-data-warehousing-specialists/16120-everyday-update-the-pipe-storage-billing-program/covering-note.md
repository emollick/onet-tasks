Kavita, the program now bills aged storage, and the April register and Sage upload are ready for Jacqueline. **April comes to $28,268.04**: $27,805.56 in storage plus $462.48 in minimum top-ups. The old flat method would have given $27,641.75.

**Who is aged in April:** seven customers. Everyone else is flat, including Lone Mesa (starts 5/1) and Matagorda (starts 6/1).

| Customer | Flat would have been | April aged | Change |
|---|---|---|---|
| 10118 Tres Cruces | 787.94 | 1,068.14 | +280.20 |
| 10131 Gulf Meridian | 1,072.61 | 913.66 | -158.95 |
| 10153 Sabine Crest | 2,130.35 | 1,846.37 | -283.98 |
| 10160 Nueces Ridge | 1,691.04 | 1,859.43 | +168.39 |
| 10166 Armistead | 1,231.63 | 1,822.54 | +590.91 |
| 10197 Pinto Creek | 690.72 | 1,239.55 | +548.83 |
| 10203 San Bernard | 1,000.52 | 481.41 | -519.11 |

**What I checked**
- **Old months:** the March upload matches the billed file exactly, and the March register and summary dollars match too. Every upload back to January 2023 is the same from the old and new programs.
- **Schedule B:** the worked example comes out to the penny ($72.50 + $69.02 + $108.48 = $250.00).
- **April:** I recalculated the aged lines a second way and they agree. The register, summary, receipts and upload all tie.

**Jacqueline, when you review**
- **Top-ups:** they are on Summary and in the upload, not on Register, so Register totals $27,805.56. Three yards got one: 10118 yard 02, 10131 yard 02 and 10197 yard 03.
- **Gulf Meridian yard 03:** it shows $0.00 and has no upload line, because all of that pipe was still in its free days.
- **Shipped before month end:** seven aged items show with zero tons. The rate column is blank on all aged rows because no single rate applies.
- **Aged upload lines:** quantity is ton-days and rate is the monthly rate, per Thuy's layout. Quantity x rate won't equal the amount until you divide by 30.
- **Receipts tab:** I added ticket, PO/AFE reference, age and the yard where the pipe was first received, to help with disputes. Pipe from before the mart started shows 12/31/2022 as its receipt date.

**Running it:** the command line is the same, plus `--terms storage_terms.csv`. You can leave that off if the file is in the folder you run from.

**Barbara, on the terms file:** the program reads it fresh each run. It stops with a message if the file is missing, dates overlap, a number is missing or unreadable, or an aged customer number isn't in the mart. If a name doesn't match its customer number, it prints a warning but still bills, so watch for lines starting with CHECK.

Files are in output/:
- storage_register.py
- storage_register_2026-04.xlsx
- storage_upload_2026-04.csv
