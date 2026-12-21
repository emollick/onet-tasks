**From:** Heather Herrera, QA Manager <hherrera@pequonnockdealer.com>
**To:** Miguel Lawrence
**Cc:** Lars Anderson
**Date:** Friday, December 11, 2026, 8:12 AM
**Subject:** 8.4.0-rc2 invoice output check

Miguel,

The invoice batch for the Dealer 014 test company ran on rc2 last night. 61 invoices, job finished clean. Now I need to know whether what came out is right.

Check all of it against Martha's invoice rules: the amounts in the export and the printed invoices. Every invoice, not a sample.

Send back one Excel workbook with two tabs:

1. **Problems.** One row per distinct problem, not per invoice. Give the rule it breaks, what the output shows and what it should show with a worked example, every invoice number affected, the dollar effect, and the cause as far as the files let you pin it down. Say what you saw that points there. Put them in the order you'd want them fixed.
2. **Invoice check.** All 61, one row each: billed total, correct total, difference, whether the print is right, and which problems apply.

If one invoice has two things wrong, split the dollars between them so the problem totals add up to the overall difference.

Lars and his developers will work from the Problems tab Monday morning, so it has to make sense without you in the room. Julia will do the tracker entries from it. Don't open any yourself.

Attached:
- BulkLedger_8.4_Invoice_Rules_v1.3.docx
- dealer014_test_data.xlsx (settings, prices, accounts, contracts, tickets, as they stood before the batch)
- invoice_export_8.4.0-rc2.csv
- invoice_print_8.4.0-rc2.pdf
- invbatch_20261210-01.log
- release_notes_8.4.0-rc2.txt

I need it by end of day.

Heather
