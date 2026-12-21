# web01 notes

Graciela Johnston, last updated Jan 12, 2026

web01 is our VPS at Hollis Street Hosting. Debian 12, Apache, PHP 8.2, MariaDB 10.11. All three public sites have lived here since August 23, 2025.

## The sites

| Short name | Address | What it is | Files | Database |
|---|---|---|---|---|
| main | https://www.normanskillfuel.com | WordPress. Prices, service areas, contact forms | `/var/www/normanskillfuel.com` | `nf_wp` |
| orders | https://orders.normanskillfuel.com | Our own Laravel app. Customers order deliveries and look up old tickets | `/var/www/orders` and `/srv/orders-data` | `nf_orders` |
| sds | https://sds.normanskillfuel.com | Static pages with the safety data sheet PDFs | `/var/www/sds.normanskillfuel.com` | none |

`/srv/orders-data` is outside the web root on purpose because it has customer paperwork in it. The app reaches it through two symlinks in `storage/app`. It holds:

- `tickets/` signed delivery tickets, PDF, filed by year and month. These are the only copies.
- `gauge-photos/` tank gauge pictures customers upload. File names are whatever the customer's phone called them.
- `export/` the nightly file for the dispatch system. Dispatch asks for old ones now and then.

The orders code is in Git here at the office, but `.env` isn't, and neither is `vendor/`. I'd like the backup to have everything the site needs to run without a build step.

## Stuff we don't need to keep

- `wp-content/cache/` on main. Page cache, rebuilds itself.
- `wp-content/updraft/` on main. Leftover zips from a backup plugin we turned off in September. Jerry wants to hang on to them on web01 until the spring, so don't clear them off the server, just don't bring them down.
- `storage/logs/` and `storage/framework/` on orders. Logs, sessions and compiled views. Laravel does need the empty folders to be there (`logs`, `framework/cache/data`, `framework/sessions`, `framework/views`).
- `/var/www/old-store`. The accessory shop we closed in 2024. Already archived on the file server.
- `/var/www/html`. Debian's default page.
- Let's Encrypt certificates. Certbot reissues them.

Do bring down the Apache site configs in `/etc/apache2/sites-available`. They're tiny, and I had to rewrite them from memory in August.

## Getting in from backup01

Arthur set up two accounts, both by key, both for root on backup01. The aliases are in root's ssh config on backup01 (see his survey).

- **`web01-backup`** logs in as `webbackup`. Read only. It's in the `www-data` group so it can read everything listed above, including `.env` and `wp-config.php`. Its `~/.my.cnf` has a database login that can dump both databases and nothing else.
- **`web01-deploy`** logs in as `webdeploy`. This is the one for putting things back. It can run `sudo rsync` and `sudo systemctl reload php8.2-fpm` with no password. Its `~/.my.cnf` has full rights on `nf_wp` and `nf_orders`.

Site files are a mix of `webdeploy:www-data` (code) and `www-data:www-data` (uploads, tickets, photos). If ownership comes back wrong, uploads stop working. The user and group numbers on backup01 don't match web01.

## Timing

web01's clock is on UTC. backup01 is on Eastern.

The orders export runs at 07:00 UTC, which is 2 AM here in winter and 3 AM in summer, and takes 15 to 20 minutes. It marks orders as sent in `nf_orders` and writes the file to `export/`, so the backup should start after it's done, all year round.

On backup01, the file server pull is finished by about 2:45 AM, and Arthur's offsite copy starts at 5:00 AM and takes everything under `/srv/backups`.

The first pull will be the long one. Arthur gets around 12 MB/s from web01. After that it's only what changed. Tickets and photos add about 40 MB on a busy winter day.

## After putting something back

- **main:** `cd /var/www/normanskillfuel.com && wp cache flush`, then empty `wp-content/cache/`. Check the home page and `/service-areas/`.
- **orders:** `cd /var/www/orders && php artisan optimize:clear`, then `sudo systemctl reload php8.2-fpm`. `https://orders.normanskillfuel.com/health` should say `ok`.
- **sds:** nothing to clear. Open the site and click any PDF.

Run those as `webdeploy`.

Putting back `nf_orders` drops every order placed since that backup. Call these two **before** you do it:

- Janice Delgado, customer service, ext. 231 (cell 518-555-0142). Her desk re-keys missing orders from the confirmation emails in the orders@ mailbox.
- Emeka Ellis, dispatch, ext. 214 (dispatch desk is staffed from 5 AM, 518-555-0117).

Files only, or the main site's database, doesn't need a call. For anything else, or if a restore doesn't take: me, ext. 220, cell 518-555-0168. Hollis Street support is 518-555-0190, account NF-20817.
