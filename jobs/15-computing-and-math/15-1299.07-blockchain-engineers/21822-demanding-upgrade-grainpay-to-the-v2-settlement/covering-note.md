Larry,

GrainPay 3.0, the catch-up batch, the orders and the release note are ready. 3.0 passes its 63 tests, gives the right numbers on the tap, and works with the real 2.8.3 client. I haven't run it against the live network, the relayer or your feed service, because none of those are in the zip.

**Tonight:** please put the 2.8.3 server in maintenance. The V2 contract no longer refuses a second payment on a ticket, and 2.8.3 counts on it to. Three tickets have already been paid twice, $55,151.43 in all. 3.0 blocks this.

**The batch** balances at 250 documents.
- It reverses two documents from 1112. The network threw out nine blocks Thursday night, after 2.8.3 had counted them as final.
- One of those was Nitsch Family Farm at Ravenna, who was never paid.
- CAIR-604060 and BRDG-603818 were too new to count when the tap stopped, so they wait for the next batch.

**The orders:** ten of the 18 are ready to sign. The other eight are paid, void or not final yet, and the file gives the reason for each. Hold the ten until 3.0 has caught up on everything since 6 pm Saturday. It will then refuse any that have been paid since.

**Before Cairo in the morning:**
- `docs/cutover.md` has the steps to move the server over. It converts your database, so take a copy first.
- The feed has to backfill from block 4,811,999.
- The ticket file from the scale house now needs the grower's party number and the delivery date. I couldn't tell whether it already has them.

**Questions (none of these hold up the batch):**
1. Is 12 confirmations all right? Terry asked for 2, but Thursday showed 6 isn't enough. I set it to 12, and 3.0 can print a "not final yet" slip so trucks don't have to wait.
2. Can Dannebrog sign from a copy of the 3.0 folder this week? Their orders run out Friday noon, but they don't upgrade until the 24th.
3. How does Doris want to recover the double payments? Voiding looks best, but at two of the three sites a void takes back both payments.
4. What should Terry do about Sidney, Alliance, Bridgeport and Ord? PSN stops taking old-client orders at 6 pm on November 30, before those sites move.

I also made one call you should know about. Split tickets from old clients now come back REJECTED, because an old client can only name one payee. Stephen's desk can pay those until the site upgrades.

Files are in output/:
- grainpay-3.0.0.zip
- erp_batch_GP-26-1116.csv
- v2_orders.json
- release_note.docx
