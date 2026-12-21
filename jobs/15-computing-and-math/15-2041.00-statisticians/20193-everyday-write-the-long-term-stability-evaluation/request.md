**Service request SR-26-11847**
**Queue:** QA Statistics
**Requested by:** Sharon Rose, Manager, Stability Program
**Opened:** Tuesday, November 17, 2026
**Needed by:** Wednesday, November 25, 2026

**Subject:** Program for the long-term stability evaluation, plus the November run

We evaluate long-term stability data one test at a time in an old spreadsheet. It takes Kyle most of a week every quarter, and it doesn't follow Rev 3 of the work instruction. Please write a program that replaces it.

The program should read the LIMS export and the product table, do the evaluation in WI-QA-0417 Rev 3, and write the results workbook and the figures described in section 5.

- R or Python, either one. Both are on the stats server, which has no internet access, so please stick to the common packages.
- Kyle Jimenez will run it from the command line each quarter with a new export and a new product table. Products, batches and tests change, so they need to come from the files. He isn't a programmer, so put instructions for running it in the comments at the top.
- Latoya Okafor will review the code before we use it. She will rerun the check case in Appendix A.

Please attach to this ticket:

1. The program (.R or .py)
2. Results workbook (.xlsx) and figures (.pdf) from the November 16 export
3. Results workbook and figures from the check case

The November figures go straight into the annual product review binder. In your reply, list any product whose labeled expiry is not supported, with the numbers, because I have to open a quality event for it.

Attached:

- WI-QA-0417_rev3.pdf
- lims_stability_export_20261116.csv
- product_table_rev12.xlsx
- check_case_export.csv
- check_case_products.xlsx
