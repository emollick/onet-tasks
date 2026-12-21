**#data-requests** | Monday, May 4, 2026

**Kavita Marshall** 8:52 AM
morning. need you on the storage register ahead of everything else pls. Aged storage terms went live 4/1 and storage_register.py still bills everybody flat on month-end tons. April billing is sitting until it's changed

**Barbara Shaw** 8:58 AM
Rules are in the Schedule B PDF. Who's on it and what they signed for is in storage_terms.csv. Not everybody starts 4/1, go by the dates. I'll keep adding customers to that file so the program needs to read it, please don't type them in. Anybody not on there stays flat exactly like today

**Jacqueline Green** 9:03 AM
in close mtgs all day so quick list:
- Register tab stays one row per customer/yard/item. Add ton-days and $ for free / tier 1 / 2 / 3 on the right
- if an aged customer had pipe here in April and it shipped before the 30th it still has to show
- Summary: add flat or aged, and the minimum top-up in its own column, then the total
- new tab listing every receipt behind the aged charges: receipt date, tons left at month end, ton-days by tier. Customers WILL argue
- upload csv same columns same order or Sage chokes. New charge codes are in dim_charge_code

**Kavita Marshall** 9:10 AM
also has to still run for old months. March needs to come back to the same dollars we billed, the March files are in there to check against. Db is last night's mart copy, Thuy's table notes are with it and have the upload layout. Keep the command line as is, plus whatever you need for the terms file

send back:
1. updated storage_register.py
2. storage_register_2026-04.xlsx
3. storage_upload_2026-04.csv

Jacqueline wants to look tomorrow and posts to Sage Weds am. thx, late for my 9:15
