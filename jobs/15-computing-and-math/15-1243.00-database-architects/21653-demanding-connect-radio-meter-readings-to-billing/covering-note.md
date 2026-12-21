Rosemary,

I've put together the script, the February batch, the exceptions workbook and the memo. **The script has not run on a real SQL Server yet, because I don't have one.** I ran its logic on Keoni's extracts with TapLedger's own checks copied in, and it matched the batch file line for line. Thursday's run on the test copy is the first real one, so don't skip it.

**Batch header: 790 lines, hash 103421375.** It covers all 612 active services: 597 on actual readings, 6 estimated and 9 held.

Three things need you:

1. **Call Saline Fork on Thursday.** The final readings on three old meters can't be right (tickets CB-3387, CB-3494 and CB-3553). The meters are in its Benton yard. If it sends correct readings before you post Friday, Keoni can rebuild the batch and those bills go out Monday.
2. **Send the memo's last page to Dana today.** It lists what Ryan should check by February 25. It also has two likely leaks whose members need a call by Friday, and two inactive services with water passing.
3. **Expect to rebill two January accounts.** The radios at 103-0410 and 103-0420 look crossed, so each was probably billed for the other's water. Wait for Ryan's check. A second pair, 104-0880 and 104-0890, looks the same but hasn't been billed yet.

Other points to know:

- **Hourly readings:** they go in their own database, with room for all 11,400 radios for 36 months and no new license. The record can only start around January 5, because RegiLink deletes readings after 45 days. Keoni should ask Sorrel whether it still has the December hours.
- **Held services with a meter change:** five of the nine holds have one, and TapLedger's guide doesn't say how to enter it when you release the hold. Ask Corbett if you haven't done that before.
- **Loading the batch by hand:** the lines must go in one at a time, after the header. The memo has the steps.
- **The other three associations:** I need each one's closing day, and whether its billing rules match Dana's.

Opal

Files are in output/:
- bridge.sql
- CBWA_2026-02_batch.csv
- CBWA_2026-02_exceptions.xlsx
- CBWA_bridge_memo.docx
