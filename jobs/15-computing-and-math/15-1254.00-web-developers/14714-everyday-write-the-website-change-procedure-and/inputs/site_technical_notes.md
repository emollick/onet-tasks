# skeletoncreekcoop.com technical notes

Mark Kim, IT. Last updated July 9, 2026.

## Where things are

| | Production | Staging |
|---|---|---|
| Address | https://www.skeletoncreekcoop.com | https://staging.skeletoncreekcoop.com (login in the password vault) |
| Server | web1 | web2 |
| WordPress folder | /var/www/sccoop | /var/www/sccoop-staging |
| Who has SSH | Dylan, Mark | Dylan, Mark |

Staging gets a fresh copy of the production database and uploads every Sunday at 11:00 p.m. Anything typed into staging during the week is gone after that. Use staging for code and plugins. Write content on production as a draft.

## Content

- WordPress, block editor. Pressing Update on a published page puts it live at once.
- To work on a published page without changing it, use **Rewrite & Republish** (Yoast Duplicate Post). It makes a draft copy. Republish puts the copy over the original, same address. It can be scheduled.
- **Public Post Preview** gives a link to a draft that works without a login. The link stops after 48 hours.
- WordPress keeps the last 25 revisions of each page. Revisions panel, pick one, Restore, Update.
- PDFs and photos are in the Media Library. Uploading a file with the same name makes a second file with -1 on the end, and old links keep opening the old one. To swap a PDF, use **Replace media** (Enable Media Replace) on the existing file and keep the file name.
- Photos: 1600 px wide is enough. Keep them under 300 KB. Fill in the alt text.
- Harvest hours are typed in two places, the harvest hours page and the page for each elevator. Change both.
- Cash bids and futures come from the vendor's feed. We can't edit them. If they are blank or wrong, Justin calls the vendor. The text around them is ours.
- Forms are Gravity Forms. Each form has a notification address. After any change to a form, send a test entry and make sure the department got it.
- The credit application and ACH form hold bank details. The credit mailbox gets a notice only, and the entry itself goes to the credit department's secure folder. Do not put the entry in the email.
- Page end dates are in the "End date" field on the page. It does not take the page down. Someone has to.

## Caches

Publishing a page clears that page from the server cache (W3 Total Cache). It does not clear Cloudflare, which can show the old page for up to 2 hours. After publishing, in Cloudflare go to Caching, Configuration, Custom Purge, and enter the full address of the page. For a replaced PDF, purge the PDF address too. After a site change, purge everything.

Dylan, Mark and Brittany each have a Cloudflare login.

## Redirects

Redirection plugin, Tools > Redirection. Use 301. Move the page to Trash first, then add the redirect from the old path to the new one. If older redirects point at the page you are taking down, change them to the new target so nobody is bounced twice.

To find links to a page you are taking down, on web1:

    cd /var/www/sccoop
    wp db search '/agronomy/old-page/' --all-tables

Fix the ones in menus and published pages. Trash empties itself after 30 days.

## Code

The theme (`sccoop`) and our own plugin (`sccoop-functions`) are in Git, repository `web/sccoop-site`. Other plugins are not in Git.

- `main` is what is on production.
- Branch for each request, named for the request number, such as `W26-086-footer-links`.
- The other one of us reads the merge request before it goes into `main`. If the other one is out, Brittany checks the change on staging and that is enough to merge.
- Tag each release on `main` by date, `v2026.06.23`. A second one the same day gets `.2`.

Deploy from the repository folder on your own machine:

    ./deploy.sh staging W26-086-footer-links
    ./deploy.sh production v2026.06.23

Production only takes a tag that is on `main`. The script copies the theme and `sccoop-functions`, clears the server cache, and adds a line to `/var/log/sccoop-deploy.log` on that server. It does not touch the database, uploads, other plugins or Cloudflare.

To go back, deploy the tag before it. About a minute.

    ./deploy.sh production v2026.06.04

## Plugin updates

Do staging first, then production, with WP-CLI in the WordPress folder.

    wp plugin list --update=available
    wp plugin list --format=csv > ~/plugins-before-2026-07-15.csv
    wp plugin update --all
    wp w3-total-cache flush all

To put one plugin back, take the old version number from the "before" file:

    wp plugin install <plugin-name> --version=<old version> --force

Gravity Forms is paid for and can't be put back that way. The old zips are in `/srv/plugin-archive/` on web1:

    wp plugin install /srv/plugin-archive/gravityforms_<old version>.zip --force

Save the new zip there after each Gravity Forms update. Minor WordPress security releases install themselves. Major WordPress versions go through as a site change.

## Backups

- Database and uploads every night at 2:15 a.m., kept 30 days.
- Before a site change or plugin round, on web1: `/srv/bin/backup-now.sh W26-086`. About 6 minutes. It prints the file name at the end.
- A full restore puts the whole site back to that time and loses any form entries and edits since. Mark decides on a full restore. Try the revision, the old tag or the old plugin version first.

## Logins on July 9

| Role | Logins |
|---|---|
| Administrator | dschmidt, mkim, sitebuild (contractor who built the site in 2024) |
| Editor | bmendez |
| Author, with their own location page | loc-enid, loc-enidstore, loc-hunter, loc-kremlin, loc-garber, loc-covington, loc-waukomis, loc-drummond, loc-lahoma, loc-carrier, loc-pondcreek, loc-medford, loc-billings, loc-hennessey |

When a login is deleted WordPress asks what to do with its content. Choose "Attribute all content to" dschmidt. "Delete all content" deletes the pages.

## What to look at after any site change

Home page, one location page, cash bids, harvest hours or current program page, credit application, member login link, main menu on a phone. Uptime alerts go to Dylan and Mark.
