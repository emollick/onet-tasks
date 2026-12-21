Rachel,

The YardTicket database is built, the pilot data loads into it, and I ran the August 29 close on a test copy. Nothing has been installed on db-bgr-02. Tunde can connect the app once he makes one portal change, below.

**August 29 close:** 27 statements, S2026-000872 to S2026-000898, $219,424.19 for 117 loads. A separate calculation outside the database gave every party the same amount. Another 20 loads scaled that week are unpaid until someone fixes the problem holding them.

**Where I said no**
- **Winona, refusing loads over a contract's volume:** the load is recorded and held, and can't be paid until an amendment is signed. A refused ticket would block every ticket behind it at the station.
- **Randy, overnight portal summary:** live pages are fast enough. With seven years of loads, the largest owner's pages came back in under 0.3 seconds.
- **Randy's promise to Floyd Dubois:** true for money, but he and the trust both see every load off the lot they share.

**What has to happen**
1. **Tunde, by September 25:** each portal page must run inside one transaction. If he misses a page it comes up blank; it never shows another member's figures.
2. **Winona:** run and check the August 29 close on production before anyone fixes the held loads, or her figures won't match mine. If they differ, look first at nine loads that arrived late.
3. **Ann:** find out who has owned the missing 1/6 of lot L-158 since August 16. She also needs to key contract C-26-035 and get amendments signed for C-25-088 and C-26-019.
4. **Winona, after that close:** choose between the two logging prices on C-26-027.
5. **Brandon:** check the paper for ticket MIL-02086, which arrived in two versions.
6. **Before October 5:**
   - Ann and Winona: records for all the other contracts, including volume already delivered on each.
   - Tunde: pilot tickets received after September 5.
   - Infrastructure: passwords and one nightly job.

I had no copy of PgBouncer (the connection pooler), so Tunde should try a portal page through it before go-live. The speed tests used made-up loads on a smaller machine than yours.

`output/` already held drafts of everything except the memo. I rechecked them, fixed four faults in `build.sql`, and wrote the memo, which runs three pages.

Files are in `/work/output`:
- build.sql
- load.sql (keep the `data` folder beside it)
- exceptions.csv
- first_close.csv
- design_memo.docx
