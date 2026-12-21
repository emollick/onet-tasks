**From:** Barbara Mendez <bmendez@nolanaresearch.com>
**To:** Hannah Schultz <hschultz@nolanaresearch.com>
**Cc:** Frank Jacobs, Kyle Fowler
**Date:** Wednesday, September 9, 2026, 9:12 AM
**Subject:** A weighting function, and the 2026 county survey

Hi Hannah,

Thank you for the lovely job on the hospital tables. The client called just to say so.

The next one will save us all some grief. Frank has weighted every general population study by hand in Excel, about two days each time, and we have three more coming this fall. Please write it as a Python function that any of us can use on any of these studies, following Hiroshi's standard (WS-03). Other studies will have different raking variables, and more or fewer of them, so please keep anything specific to the county survey out of the function itself.

Then use it to weight the 2026 Hidalgo County Community Survey, which came out of the field last month.

Frank's 2025 weights are in the 2025 data file. Run on that year's data, your function should come within 0.01 of his wt_final on every case. Please set that check up so we can rerun it whenever the code changes.

Could you send me:

- the weighting module (.py)
- the script that runs the 2026 survey, and the 2025 check (.py)
- the 2026 data file with wt_final added (.csv)
- the 2026 weighting summary (.xlsx), laid out like Frank's from 2025 and written by the code

Kyle will run the Edinburg school district study himself in October. He can call a function and edit a script, but he isn't a programmer, so please put a short how-to at the top of the module and make the error messages plain. Our shared machine has Python 3.11 with pandas, numpy and openpyxl, so please stick to those.

Tuesday the 15th would be perfect, since Laura starts the client's tables on Wednesday.

Thank you, as always!

Barbara

Attached: WS-03_weighting_standard.docx, hccs_2026_data.csv, hccs_2025_data_weighted.csv, hccs_targets_and_sample.xlsx, hccs_codebook.xlsx, hccs_2025_weighting_summary.xlsx
