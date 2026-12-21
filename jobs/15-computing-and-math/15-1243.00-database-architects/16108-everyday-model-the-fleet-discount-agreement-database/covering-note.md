Noah,

The model, the load and the one-page diagram are done. The scripts run clean on Postgres 16 in the order you gave. On a scratch database, run `CREATE EXTENSION btree_gist` first, because the standard keeps it out of the script.

**Checks**
- **Beverly's examples:** all four of her hand-worked lookups come back as she has them.
- **Pricing rules:** I priced every account, store and product separately from the workbook for 96 dates. It matched the database on every row, about 1.06 million.
- **Load:** all 67 agreements are in. The 234 discount rows became 246, because 12 of them cover both DSL and RFR. The load stops if anything fails to match the workbook.

**Needed from Beverly: the early-May tier postings**
- Billing goes back to June 1, but the Tier Log starts with the June 3 posting. The older ones are in her binder.
- Until they are added, lookups for June 1 and 2 put nine tiered agreements, and any terminals on them, on tier 1. That is probably wrong for most of them, since seven of the nine were posted to tier 2 or 3 on June 3.
- The nine are listed in the load script header, with how to add them.

**Calls to check on Friday** (the rest are in the script headers)
- **Renewal list:** it runs from today through today plus 60 days. As of today it has eight agreements.
- **Renewed tiered deals:** they start on tier 1 until their own first posting. Once FA-27-003 is signed, Loess Hills would drop from tier 2 to tier 1 on January 1 until the desk posts. If that isn't what Julie wants, the desk can post a tier dated January 1.
- **"Replaces" column:** I left it out. It is always the account's previous agreement, so the standard says not to store it.
- **Dollar cap:** any rate of $3.00 a gallon or more is refused, which catches 38 typed for 0.38. Samantha's doc doesn't ask for this.

**For Jorge:** a discount row and its rates must be saved in one transaction, or the database refuses them. The model header lists this and the other rules left to the screen.

**Before January 4:** the desk will keep working in the workbook until go-live, so the load has to be refreshed from the final copy and rerun into empty tables.

Files are in output/:
- fleet_model.sql
- fleet_load.sql
- fleet_erd.pdf
