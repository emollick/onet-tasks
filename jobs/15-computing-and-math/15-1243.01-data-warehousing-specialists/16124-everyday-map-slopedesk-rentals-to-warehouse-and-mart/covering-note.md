Katherine,

STTM-027, version 1.0, is ready for Nicholas's review. Every sheet of DS-FRM-007 is filled in, and Open Items reads None.

**Checks:** I applied the rules to the December 8 extract sample.
- All 39 sample lines that should load did so within the keys and NOT NULL limits in the table script.
- The worked example (ticket 410433, line 2) comes out at 146.17 net.
- Mart net revenue equals posted warehouse net revenue, $1,665.50 for the two seasons the mart covers.
- I have not run anything on SQL Server, on the full history, or on real Rental Guru rows.

**For Nicholas to confirm:** the standard and the session notes do not cover these points, so I chose a rule for each.
1. **First seen date:** I use the earliest created date among a guest's own record and any duplicates merged into it. Denise Archuleta therefore shows 2022, not 2024.
2. **Guests merged after they are loaded:** the old guest row is closed and its sales lines move to the surviving guest. The nightly load has to look for these merges, because SlopeDesk does not update the ticket when customers are merged.
3. **Overwrite (T1) columns:** a change is written to all versions of the guest, not only the current one.
4. **Ticket discounts on refunds:** the data dictionary does not say which sign SlopeDesk uses, so the rule works with either.

**For Keoni:** the load needs the full current CUSTOMER and ITEM tables each night, including merged and inactive rows. The documents do not say whether the nightly files are full or changes only.

**For Amanda:** the warehouse will hold Brazos Ridge tickets from November 1, 2023. The mart is rebuilt only for the current and prior season, so it will start with 2025-26 and 2026-27.

**For you to fill in:** "Prepared by" on the Cover and "Author" in the revision history are blank, because the work order gives no name.

The workbook is at `output/STTM-027_SlopeDesk_EDW_SNS.xlsx`.
