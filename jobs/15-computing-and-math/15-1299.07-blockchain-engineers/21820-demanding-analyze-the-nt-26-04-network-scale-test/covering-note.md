Vincent,

The report (five pages), the workbook and the config for the next run are done. My answer is to hold Wave 1. Move it to October 26, on condition that new settings pass the cage run and then hold up on the live network. On that plan we reach 2,400 nodes on February 1, not January 11.

**The runs did not all pass.** Curtis's figures reproduce exactly, but they don't hold up:

| Criterion | Result |
|---|---|
| A1, speed | Passes at 508, 751 and 793 ms once clock errors are removed. It isn't evidence for growth: containers on the same host skipped the WAN delay and carrier NAT. |
| A2, delivery | Fails in R3, at 99.34% against 99.5%. The summary left out the 120 killed nodes. |
| A3, churn | Fails, because A2 fails in R3. |
| A4, gateway data | Fails in every run, at about 36 GB against 28. The summary counted received payload only. |

The live network is the better guide. It ran at 1,060 ms in August with 640 nodes, about twice the lab figure at similar size.

**Growth**
- **Today's settings:** these carry us to about 720 nodes. Wave 1 would reach about 1,460 ms against the 1,200 limit. Raising `max_peers` to 200 does not fix it.
- **New settings:** core nodes do most of the block forwarding. I forecast about 670 ms at 2,400.

**Losses**
- **Charlotte:** CLT1 holds 13 of the 21 validators, and losing it stops the ledger. Move seven out before the power work on November 14.
- **Fourth site:** we need one, because no three-site split survives losing any one site.

**How good the estimates are**
- **Today's settings:** good to about 10%. The model gave 1,108 ms for the live network against 1,060 measured.
- **New settings:** about 25%, because nobody has run them.
- **Gateways rejoining after a carrier outage:** I have no forecast. The cage run tests it.

**Before Thursday and the cage run**
- **Quote:** the RDU1 half-rack quote expires September 30. I don't have the price.
- **SIM overage:** it starts October 1, at about $8,900 a month until the new settings are live.
- **Votes:** I assumed a block needs 15 of 21 equal votes. Please confirm that before any validator moves.
- **Cage size:** the hosts don't have the memory for 2,400 nodes. The run is 1,440 with the same mix, so the live network after Wave 3 has to confirm the last step.
- **Not yet run:** I had no `uledgerd` or cage host here. The config is checked for YAML, known keys and gossipsub limits, and the corrected shaping script for syntax only. The pre-run checks cover both.

Everything is in `output/`:
- NT-26-04_report.docx
- NT-26-04_results.xlsx
- uledger-2400.yaml
