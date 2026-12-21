polygon_logs.csv / base_logs.csv
Samir Carlson, 9 March 2026

What it is
  Our own contracts only: the StemEscrow proxy on each chain, plus PayoutRelay
  on Base. All importers are in here, not just Cutler Bay.
  Straight save of our eth_subscribe "logs" feed, one row per message, in the
  order the node sent them. The feed has been up since before go-live with no
  gaps. Stopped at Mon 9 March 04:00 UTC, which is midnight Sunday in Miami.

Columns
  seq               running number, per file
  received_at       when the message reached us, UTC
  block_number, block_timestamp (unix seconds), block_hash
  tx_hash, tx_index, log_index, address
  topic0..topic3, data    raw hex, not decoded
  removed           as sent by the node

Odds and ends
  - invoiceId is the invoice number in ASCII, right-padded with zeros to 32
    bytes. CBF- is Cutler Bay.
  - Addresses, topic hashes and the escrow balances I read at the head block
    are in deployments.json. Contract source is Hiroshi's .sol files.
  - grower_payout_profiles.csv is from onboarding. payout_chain_since says
    when the farm moved to its current chain.
  - Cutler Bay sometimes funds on Polygon for a farm that takes payment on
    Base. Those go through the router and come out of PayoutRelay.
  - Next dump will be the same layout, same file names, every Monday.
