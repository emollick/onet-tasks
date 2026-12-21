**From:** Carolyn Gilbert <cgilbert@gulfcommodityreceipts.com>
**To:** Dylan Moore <dmoore@gulfcommodityreceipts.com>
**Date:** Wednesday, January 14, 2026, 8:52 AM
**Subject:** receipt-desk 2.7.0 for registry v2

Morning Dylan,

Hope the long weekend plans are coming together. You've earned it after December.

Registry v2 is ready on Billy's side, so receipt-desk is next, and I'd love for you to take it. Could you update the service and the browser desk so holders can release part of a receipt and lenders can hold part of one? Sandra and Billy's change note has the rules, charges, REST calls and screens. The v2 contract source and the current 2.6.3 code are attached too.

Billy ran the staging cutover Monday night. On Tuesday he put Harold's dock scenarios straight through the contract, since our service can't speak v2 yet. You have our staging database from just before the cutover, and every event FireFly has queued for us since.

By noon Friday, please send me:

1. **receipt-desk-2.7.0.zip**: the whole repo, with service, desk, database migration, both configs, tests, README and changelog all up to date. Same rule as always, no third-party packages.
2. **staging_2.7.0.db**: the staging database after your migration, with the queued events applied.

Christine will load both on the staging box Friday afternoon. She'll check the January billing and the open positions by warehouse before we book production for Saturday the 24th, and Harold's crew will click through the desk on Tuesday.

The contract is frozen, so no changes there. Warehouses issue receipts through their own gateways, so that side isn't ours either.

Thank you! I know this one touches nearly everything, and I'm really glad it's you.

Carolyn

Attached:
- receipt-desk-2.6.3.zip
- GCR-1243_registry_v2_changes.docx
- ReceiptRegistryV2.sol
- staging_2026-01-12.db
- staging_v2_events_2026-01-13.ndjson
