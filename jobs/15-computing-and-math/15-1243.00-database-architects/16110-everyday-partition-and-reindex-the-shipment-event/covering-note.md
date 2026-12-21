I've written the numbered deploy scripts, the backout and the design sheet (three pages) for SHIPMENT_EVENT. I had no Oracle here, so none of the scripts has been run or compiled. Homer's run on Thursday is the first real test.

I did check the rewritten dock board and router queries in PostgreSQL, on Homer's sample rows plus generated data. They returned the same rows as the old ones.

**Design**
- **Partitions:** the table gets one partition per month of EVENT_DTM, converted online. The first purge removes March to August 2024: 56.2 million rows, leaving about 221 million.
- **Indexes:** six are dropped and six added, for a total of eight, which is the DBS-014 limit. By the DBS-014 formula they take 26 GB, against 37.8 GB today.
- **Portal and dock board:** neither scans the whole table any more. My estimates are about 20 buffer gets for a portal search and 10,000 for a dock board refresh, against millions today. Homer's timings will show whether the terminals can go to 5 minutes.

**For Homer on Thursday**
- Run 01 to 05, then 06 (tests, FRTTST only), then 90 (the backout).
- FRTTST needs EVT_DATA and EVT_IDX; script 01 stops if they are missing.
- The first partition will be P_202407 in August and P_202408 in September. The scripts work out the cutoff from the run date.

**Before September 13**
- **Deleted rows do not come back.** Script 03 removes them, and the backout does not restore them. Someone should first confirm that March to August 2024 is in the warehouse copy.
- **Hold the 02:15 warehouse extract that night.** Run it later the same Sunday, after script 05.
- **Recycle the dock board client's connection pool after script 04.** Otherwise old connections get one error each.
- **Keep the freed space in OPS_DATA and OPS_IDX.** The backout needs it. I proposed keeping it until October 2.

**Questions**
1. Does any quarterly or yearly job look up by terminal, customer reference or event type? I dropped those three indexes because they show no use, but the counts only go back to July 11.
2. Does LoadPoint send the trailer history dates as DATE? If it sends TIMESTAMP, that screen will search all 26 partitions. Script 01 is read-only and will show this if Homer runs it in FRTPRD.
3. Is 04:00 the right time to give up on the conversion? That is my placeholder until Thursday's timings are in.

I put you down as author and dated everything August 19.

Files are in /work/output:
- CHG0048817_01_precheck.sql
- CHG0048817_02_partition.sql
- CHG0048817_03_purge_indexes.sql
- CHG0048817_04_packages.sql
- CHG0048817_05_checks.sql
- CHG0048817_06_test_FRTTST.sql
- CHG0048817_90_backout.sql
- CHG0048817_design_sheet.docx
