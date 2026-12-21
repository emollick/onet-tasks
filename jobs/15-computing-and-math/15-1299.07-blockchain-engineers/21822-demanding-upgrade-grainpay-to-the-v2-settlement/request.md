**From:** Larry Burke, Integration Engineering, Midplains United Cooperative
**To:** Christian Sandoval
**Date:** Monday, November 16, 2026, 7:22 AM
**Subject:** GrainPay 3.0

Morning Christian,

You've probably heard PSN put the V2 settlement contract in Friday night. 2.8.3 took one look at it and started posting zeros, so I shut the indexer off and nothing has gone to ERP since Thursday's batch. I left the API up and kept the node tap running until 6 Saturday evening so we'd have a clean cut to work from.

I need GrainPay 3.0, server and client both, working with the V2 contract. The source is in the zip. There's a draft of the v2 API in docs/api.md that the elevator guys already signed off on, so stick with that. Sites move over on Terry's rollout sheet, not all at once, so old clients have to keep working against the new server till then. Standard library only, same as always.

Then run it over the tap and get Doris caught up. One batch, GP-26-1116, everything from the end of 1112 through the end of the tap.

Last thing, the outboxes at Cairo, Elm Creek, Ravenna and Dannebrog have been filling up (outbox_export.json). Build the v2 orders for those so the sites can sign them and I can turn them loose. The site keys stay at the sites, so leave them unsigned, just give me the typed data and the digest for each. Keep the nonce each one already has and give them all a deadline of noon Friday the 20th, our time.

Send me back:

- `grainpay-3.0.0.zip`, the whole source tree, with tests
- `erp_batch_GP-26-1116.csv`, same layout as 1112
- `v2_orders.json`
- `release_note.docx`, two pages tops. It's going to me, Doris and Terry, so plain English please. Tell us what changed, anything in the numbers or the orders we should know about, and what you need one of us to decide. Terry asked about the confirmations in that email thread, so give him an answer in there too.

PSN's change notice and the V2 contract source are in the folder, along with Doris's spec, the ticket and party files, and the email thread from yesterday.

I'd like to put this in tomorrow when Cairo goes, so end of day would be great.

Thanks man,
Larry
