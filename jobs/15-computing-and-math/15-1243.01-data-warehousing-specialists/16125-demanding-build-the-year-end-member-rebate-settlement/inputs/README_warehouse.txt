SAC RIVER DEALERS COOPERATIVE - WAREHOUSE NOTES
sacriver_dw.db (SQLite 3)                     A. Burns, last updated 2026-05-27

The warehouse is one file. Suppliers send purchase files through the week and
everything is loaded on Friday. The latest load_date in fact_purchase tells you
how current a copy is. Take a copy before you run anything that writes.

TABLES

dim_member        One row per member (owner). withdrawn_date is the last day of
                  membership, blank if active.

dim_store         One row per location per owner. store_no is the permanent
                  location number. store_key changes when the location changes
                  hands. eff_from is the first day, eff_to is the day AFTER the
                  last day. is_current = 1 is the owner as of the latest load.

dim_item          One row per SKU per program class, same date convention.

fact_purchase     One row per invoice or credit line.
                    doc_type         INV or CRM
                    doc_date         date on the supplier's document
                    invoice_no       the supplier's own number. Two suppliers can
                                     use the same number.
                    orig_invoice_no  on a credit, the invoice being credited, when
                                     the supplier gives it. Same supplier, same
                                     SKU. A SKU appears once on an invoice.
                    ext_amount       dollars before freight, negative on credits
                    freight_amount   freight billed on the line
                    load_date        Friday it was loaded
                  store_key and item_key are looked up at load using doc_date.

fact_advance      Quarterly advances, one row per member per supplier.
                  DRAFT when the script has run. Julia sets POSTED, with the date
                  and check number, when the checks go out. VOID is a check that
                  was stopped. The replacement is a new row.

fact_supplier_remittance
                  Money received. remit_type CY is the rebate for the program
                  year shown. PYA is the supplier taking back rebate on credits
                  it issued after it closed that year.

fact_settlement   Year-end settlement, one row per member per supplier. Loaded
                  from Julia's workbook for program year 2025. It had a cut-off
                  of 2025-06-20, and Tallgrass was settled in September with a
                  cut-off of 2025-09-05. Same DRAFT and POSTED meaning.

rule_advance_rate Advance rates by supplier and date.

HOW WE DO THINGS

- Rates, limits and dates live in rule_ tables with eff_from, eff_to and
  authority. They do not go in the SQL.
- Scripts are numbered in run order. 10-19 advances, 20-79 settlement,
  80-89 posting.
- POSTED rows are never updated or deleted.
- Add tables if you need them. Do not change or drop columns in the ones above.
  Julia's reports read them.
- Scripts run with run_rules.py (Python 3, standard library only). It is what is
  on Julia's machine.
