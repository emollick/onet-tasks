# BidFrame 7.4.3 release notes

Gavelworks Software. Released Friday, March 6, 2026. Build 7.4.3.1187.
Upgrades from 7.4.0, 7.4.1 and 7.4.2.

## What this release is for

7.4.3 is a security release. It closes the lot export flaw described in our
notice GW-2026-03 and adds signed bid ledgers for open lots.

Supported: PostgreSQL 13 to 17, PHP 8.2 to 8.4, bid gateway 3.8 and later on
Node.js 22.12 or later.

## Fixed

- GW-2026-03: the `filter` value on lot export was passed to the database
  unescaped. No sign-in was needed to reach it.
- BF-8841: soft close could skip an extension when two bids landed in the same
  millisecond.
- BF-8907: CSV export wrote reserve prices for lots marked "reserve private".
- BF-8915: phone numbers with extensions were cut off at 20 characters.

## Changed

- Every bid now has a permanent identifier (`bids.bid_uuid`).
- `lots.close_at` is now `lots.closes_at`.
- Each open lot carries a signature over its bid history. The lot closer will
  not close a lot that has no signature.

## Upgrade steps

1. Unpack the release beside the running one, for example
   `/srv/bidframe/rel/7.4.3`. Do not switch `current` yet.
2. `bf down` puts the site in maintenance mode. Bidders see a holding page.
   Stop the lot closer and the bid gateway.
3. `bf upgrade:schema` applies the schema file.
4. `bf ledger:resign` signs every lot that is open for bidding. It works
   through open lots one at a time and nothing may write to `bids` or `lots`
   while it runs. Progress is printed every 100 lots.
5. Switch `current` on every web node and on the closer host. Restart PHP-FPM.
6. `bf cache:warm`, start the gateway and the closer, then `bf up`.

Web nodes on 7.4.2 and 7.4.3 cannot serve the same database. 7.4.2 fails on
any page that reads the closing time once section 4 of the schema file has run.

Sections 1 to 3 only add things. 7.4.2 names its columns in every statement and
runs normally with those sections in place. If your database team prefers to
apply them separately, by any method, run `bf schema:verify` afterwards.
`bf upgrade:schema` skips a section when the finished objects are already there
with the same names, types, defaults and constraints.

## Timing

On our reference system (4 vCPU, 200,000 bids) the schema file finishes in
under 10 seconds. `bf ledger:resign` takes 4 minutes 10 seconds for each 1,000
open lots. It is single threaded, and more CPU does not help.

## Going back

Before step 4: `bf down`, run `rollback_743.sql` (reverses section 4, under a
second), switch `current` back, `bf up`. Allow 3 minutes.
After step 4 has started there is no downgrade. The only way back is to restore
the database from before the upgrade.

## Support

Monday to Friday, 7 a.m. to 7 p.m. Central. To have an engineer on the line for
a weekend or overnight upgrade, book by noon Central on the Thursday before:
Stephanie Soto, Upgrade Desk, upgrades@gavelworks.com.
