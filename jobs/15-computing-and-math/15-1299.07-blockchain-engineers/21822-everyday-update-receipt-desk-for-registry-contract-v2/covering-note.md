Carolyn, receipt-desk 2.7.0 and the migrated staging database are ready. One decision is needed before Harold's crew clicks through on Tuesday.

**For Tuesday:** the staging config still uses the stub gateway, as it did in 2.6.3. It accepts requests but mines nothing, so every release, hold or transfer the crew submits will sit at "waiting for confirmation". Do you want them to see confirmations? If so, someone needs to set `gateway.mode` to `firefly` in `config/staging.json` and check that FireFly can reach the box. I could only test against the stub, so the first real v2 submission should happen on staging before the 24th.

**What Christine should see**

All 92 queued messages are in: 90 applied and 2 were repeat deliveries. Every import matched our records, and nothing is left pending. I recalculated every receipt, hold, release weight and charge separately, and they all agree.

January billing so far is **$87.75**:

| Charge | Count | Amount |
|---|---|---|
| issue | 5 | $20.00 |
| transfer | 7 | $10.50 |
| hold | 9 | $27.00 |
| partial_release | 11 | $30.25 |

Open positions are 50 receipts, 8 of them partly released:

| Warehouse | Receipts | Remaining | Held | Net lb remaining |
|---|---|---|---|---|
| W-01 Causeway | 12 | 1,108 DRUM | 836 | 630,698.00 |
| W-01 Causeway | 6 | 7,900 CTN | 2,350 | 279,520.00 |
| W-02 Bartow | 18 | 1,026 DRUM | 477 | 548,572.10 |
| W-04 Palmetto | 7 | 6,989 CTN | 800 | 247,847.26 |
| W-05 Plant City | 7 | 458 DRUM | 178 | 194,143.99 |

`staging_2.7.0.db` goes in as `data/receipts.db`, already migrated. If FireFly delivers the same events again, they are skipped.

**Where the change note left room, I chose:**
- A repeated order reference is refused with 409.
- The release confirm box also subtracts releases already waiting when it says how many will remain.
- If a v1 request is still waiting when its receipt's import arrives, it is marked failed with a log warning. v1 is paused by then, so it can't confirm.
- An event for a receipt we don't have is logged and kept, and the queue carries on.
- The desk now shows Tampa dates, to match billing.

**For the 24th:**
- Back up the production database first, because 2.6.3 can't read it after the migration.
- `/cancel` won't switch itself off after March 31. The README says what to remove.

The service tests pass on Python 3.11 and 3.13, and the desk tests pass too. I also clicked through the holder, lender and warehouse screens in Chrome. There are no third-party packages.

Files are in output/:
- receipt-desk-2.7.0.zip
- staging_2.7.0.db
