# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS series - NSF listing lapsed.eml

[Open the file](inputs/FS%20series%20-%20NSF%20listing%20lapsed.eml) · email, 2 KB

```
From: Robert Goldberg <rgoldberg@queensgatecaster.com>
To: Diane Drummond <ddrummond@queensgatecaster.com>
Cc: Isabella Johnson <ijohnson@queensgatecaster.com>, Gary Morgan <gmorgan@queensgatecaster.com>
Date: Thu, 12 Mar 2026 15:22:08 -0400
Subject: FS series - NSF listing lapsed, please keep it out of the search engines

Diane,

Following up from the Tuesday meeting so it's in writing.

The NSF/ANSI 2 listing on the old Miami Valley FS foodservice casters lapsed on February 28. The paperwork was in the old company's name and nobody re-filed after the purchase. The re-listing audit in Dayton is Thursday, April 9. I expect we pass, but I can't have us advertising a listing we don't hold today.

What I need until I tell you in writing that the listing is back:

- Nothing that presents the FS series as NSF-listed should be turning up in Google or anywhere else people search. That means every part page with a number starting FS-, the foodservice landing page, and the FS series brochure PDF.

- Please do NOT take the pages down or put them behind a login. Two hospital purchasing departments and the school district have those links in open POs, and they've been told the status by letter. Somebody with the link needs to be able to get to the page.

A few things that are fine as they are:

- The article about cleaning washdown casters. It doesn't claim anything.
- Tri-County's stainless carts. Those are on Tri-County's own listing, current through November 2027.
- Gary's old website. It comes down on the 26th and I can live with that.

I'll send a note the day the certificate comes through.

Robert

Robert Goldberg
Quality & Compliance Manager
Queensgate Caster & Wheel Co.
1180 Gest Street, Cincinnati, OH 45203
513-555-0148
```

## dns-zones.txt

[Open the file](inputs/dns-zones.txt) · text, 4 KB

```
; DNS zones for the search work - exported 3/12/2026 F. Howard
; 1 queensgatecaster.com   live
; 2 miamivalleywheel.com   live today at Gem City Internet
; 3 miamivalleywheel.com   NEW zone on our DNS, loads Thu 3/26 as written
; 4 tricountycart.com      live
; =====================================================================
; 1. queensgatecaster.com   (our DNS)
; =====================================================================
$ORIGIN queensgatecaster.com.
$TTL 3600
@        IN SOA   ns1.ohiodnsworks.net. hostmaster.queensgatecaster.com. ( 2026031102 7200 900 1209600 3600 )
@        IN NS    ns1.ohiodnsworks.net.
@        IN NS    ns2.ohiodnsworks.net.
@        IN A     203.0.113.24
@        IN MX    10 mx1.mailroute-ohio.net.
@        IN MX    20 mx2.mailroute-ohio.net.
@        IN TXT   "v=spf1 include:_spf.google.com include:mailroute-ohio.net -all"
@        IN TXT   "google-site-verification=rq2NcrnkXKRB3Ud7TPXuSN2Q08fM3C0SegPE5KkgNse"   ; Workspace mail, 2019 - leave
@        IN TXT   "google-site-verification=YyQxbbR7rCprw40P3rNup7RhtF4zCwbE6d_WX8i-sWb"
@        IN TXT   "MS=ms66645767"
www      IN CNAME qcw-legacy.hostplane.net.        ; 3/24 -> sites.harborline-cms.net.
shop     IN CNAME qcw-shop.hostplane.net.          ; 3/24 -> redirects.harborline-cms.net.
staging  IN CNAME staging-4471.harborline-cms.net.
portal   IN CNAME qcw.invoiceharbor.net.
_dmarc   IN TXT   "v=DMARC1; p=quarantine; rua=mailto:dmarc@queensgatecaster.com"
google._domainkey IN TXT "v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC7G-NfPq3u4ZYHuLgsEYeMWxyFeKUGdC4cExRvxEombQRqCd1shYyj1aSMw9d7vbGk-dI67nCmoKuQ8RTl0k03ZtIDAQAB"
vpn      IN A     203.0.113.61
; =====================================================================
; 2. miamivalleywheel.com   (Gem City Internet - Gary has the login)
; =====================================================================
$ORIGIN miamivalleywheel.com.
$TTL 86400
@        IN SOA   dns1.gemcityinternet.net. support.gemcityinternet.net. ( 2021090701 10800 3600 604800 86400 )
@        IN NS    dns1.gemcityinternet.net.
@        IN NS    dns2.gemcityinternet.net.
@        IN A     198.51.100.77
www      IN CNAME miamivalleywheel.com.
@        IN MX    10 mail.gemcityinternet.net.
@        IN TXT   "v=spf1 mx include:gemcityinternet.net ~all"
; =====================================================================
; 3. miamivalleywheel.com   NEW - ours, loads 3/26
; =====================================================================
$ORIGIN miamivalleywheel.com.
$TTL 3600
@        IN SOA   ns1.ohiodnsworks.net. hostmaster.queensgatecaster.com. ( 2026032601 7200 900 1209600 3600 )
@        IN NS    ns1.ohiodnsworks.net.
@        IN NS    ns2.ohiodnsworks.net.
@        IN A     203.0.113.90                     ; Harborline redirect service
www      IN CNAME redirects.harborline-cms.net.
@        IN MX    10 mx1.mailroute-ohio.net.       ; forwards to the Dayton branch inboxes
@        IN TXT   "v=spf1 include:mailroute-ohio.net -all"
; =====================================================================
; 4. tricountycart.com   (our DNS)
; =====================================================================
$ORIGIN tricountycart.com.
$TTL 3600
@        IN SOA   ns1.ohiodnsworks.net. hostmaster.queensgatecaster.com. ( 2025100603 7200 900 1209600 3600 )
@        IN NS    ns1.ohiodnsworks.net.
@        IN NS    ns2.ohiodnsworks.net.
@        IN A     203.0.113.140
www      IN CNAME tricountycart.com.
@        IN MX    10 mx1.mailroute-ohio.net.
@        IN TXT   "v=spf1 include:mailroute-ohio.net -all"
```

## domain-registrations-2026-03-12.csv

[Open the file](inputs/domain-registrations-2026-03-12.csv) · CSV table, 1 KB

| domain | registrar\_account | registered | expires | auto\_renew | nameservers | status | used\_for |
|---|---|---|---|---|---|---|---|
| queensgatecaster.com | QCW-IT | 1998-06-11 | 2028-06-10 | ON | ns1/ns2.ohiodnsworks.net | locked | main site, mail |
| queensgatecaster.net | QCW-IT | 2009-02-03 | 2027-02-02 | ON | ns1/ns2.ohiodnsworks.net | locked | parked |
| queensgatecasters.com | QCW-IT | 2009-02-03 | 2027-02-02 | ON | ns1/ns2.ohiodnsworks.net | locked | typo name, forwards to www |
| qcwheel.com | QCW-IT | 2003-09-17 | 2026-09-16 | ON | ns1/ns2.ohiodnsworks.net | locked | short name on truck decals, forwards to www |
| miamivalleywheel.com | MVW-GMORGAN | 2001-04-30 | 2026-04-30 | OFF | dns1/dns2.gemcityinternet.net | unlocked | Miami Valley Wheel site, forwarded mail |
| miamivalleycasters.com | MVW-GMORGAN | 2011-05-19 | 2026-05-19 | OFF | dns1/dns2.gemcityinternet.net | unlocked | never used |
| tricountycart.com | QCW-IT | 2004-10-22 | 2027-10-21 | ON | ns1/ns2.ohiodnsworks.net | locked | Tri-County site |
| tri-countycart.com | QCW-IT | 2014-07-08 | 2027-07-07 | ON | ns1/ns2.ohiodnsworks.net | locked | forwards to tricountycart.com |

## harborline-seo-domains-reference.pdf

[Open the file](inputs/harborline-seo-domains-reference.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Harborline Sites  |  SEO & Domains Reference 8.2
1
Harborline Sites
SEO & Domains Reference
Release 8.2 | Commerce plan | Article set HS-310 to HS-319
HS-310 Domains and redirect domains
Each site has one primary address. Other addresses you own can be attached as redirect domains. A redirect
domain serves no pages. It answers requests from your uploaded redirect map, and anything not on the map
gets a 404.
Matching ignores the protocol, a leading www and letter case. The query string is part of the match. Redirect
maps can also be loaded on the primary address for paths from a previous site.
Each redirect domain has its own robots.txt box (Settings > Domains > [domain] > robots.txt). If the box is empty,
/robots.txt on that domain returns 404. Requests for /robots.txt are never redirected.
HS-311 robots.txt
Settings > SEO > robots.txt holds the file for the primary address. It is served exactly as you paste it. Harborline
adds nothing to it. Our onboarding team can supply a starter file.
HS-312 Sitemaps
Automatic sitemap is on by default and is served at /sitemap.xml. It lists every published page, including
product options, filter pages and unreleased imports, and fills lastmod from modified_at. It has no exclusion
settings. Turn it off at Settings > SEO > Automatic sitemap.
To use your own files, upload them to Files > Site root. They are served from the top level of the primary address
(for example /my-file.xml). Limits: 25 files, 10 MB each. While the automatic sitemap is on, the name sitemap.xml
is reserved, and an uploaded file with that name is not served.
HS-313 Search visibility
Pages and files can be Visible or Hidden. Hidden pages carry a robots meta tag with noindex. Hidden files are
sent with an X-Robots-Tag: noindex header. Hidden pages and files still open normally for anyone with the
address.
The setting can come from three places. The first one found wins:
Order
Set on
Where
1
The page or file itself
Page > Search visibility. Bulk edit is available from the page list.
2
The import batch
Catalog > Imports (see HS-314)
3
The template
Design > Templates > Search visibility
HS-314 Catalog imports
Products added by import are published at once but stay Hidden until the batch is released (Catalog > Imports >
Release batch). Release applies to the whole batch and takes effect within a few minutes. A batch cannot be
released in part.

--- page 2 of 3 ---
Harborline Sites  |  SEO & Domains Reference 8.2
2
HS-315 Filters and filter landing pages
Category pages accept the filters below. Parameters are always written in alphabetical order. A category shows
all of its products on one page, so there are no page numbers.
Parameter
Example
Purpose
brake
?brake=total-lock
Brake type
load
?load=1000
Minimum load rating, lb
mount
?mount=stem
Mounting
per_page
?per_page=48
Rows before lazy-load
sort
?sort=price_asc
Sort order
view
?view=table
Grid or table
wheel
?wheel=phenolic
Wheel material
A merchandiser can promote one filter combination to a filter landing page. It keeps the filter address but has
its own title, intro copy and canonical. Ordinary filter addresses carry the canonical of their category.
HS-316 How a product page loads
The server sends the page heading, description and image. The specification table, size grid and price breaks
are filled in by the visitor's browser from /api/catalog/. Styles and scripts come from /assets/ with a version
number, for example /assets/site.css?v=8.2.14. Cart and login calls go to /api/cart/ and /api/account/.
HS-317 URL export
Reports > URL export crawls the published site and joins the result to the page database. Addresses are shown
as they will be on the primary address, even when the export is run on a staging copy. It can also be pointed at
an outside site.
Column
Meaning
status
HTTP status returned
canonical_url
Canonical in the page head, or in the Link header for files
meta_robots, robots_source
Robots directive in effect, and which setting it came from. Blank source means
the default.
closest_match_pct,
closest_match_url
Text similarity to the most similar other page. Shared header and footer text is
left out. The address is shown at 90% and above, or where the canonical points
elsewhere.
source
How the record was created: editor, system, or import name
content_updated_at
Date the body text, specifications or images last changed. Blank if the record
has no date.
modified_at
Last time the record was saved by a person or a process, including imports and
bulk jobs
inlinks
Internal links pointing to the address

--- page 3 of 3 ---
Harborline Sites  |  SEO & Domains Reference 8.2
3
HS-318 Staging
Staging copies have their own robots.txt box and a Require password switch (Settings > Staging). With the
switch on, every request without the shared password gets a 401. Search visibility settings are copied to the
primary site at cutover. Require password is not.
HS-319 IndexNow
Settings > SEO > IndexNow. Off by default. When on, Harborline hosts the key file and sends an address each
time its page is published, changed or removed. Send all submits every Visible page once.
```

## redirect-map-v7.xlsx

[Open the file](inputs/redirect-map-v7.xlsx) · Excel workbook, 36 KB

**Sheet: Notes**

| Redirect map - new site cutover |   |   |
|---|---|---|
| Version | v7 |   |
| Owner | Isabella Johnson |   |
| Last edit | Thu 3/12/2026 |   |
| Tab | What it covers | Goes live |
| www old catalog | Old ColdFusion catalog addresses on www -&gt; new catalog | Tue 3/24 with cutover |
| shop | shop.queensgatecaster.com -&gt; www | Tue 3/24 with cutover |
| MVW | miamivalleywheel.com -&gt; www | Thu 3/26 |
| All rows are 301. The redirect service ignores http/https, www and upper/lower case when it matches, so there is one row per page. |   |   |
| Anything on an old site that is not on one of these tabs returns a 404 after the switch. |   |   |
| Old www pages that kept the same address (home, /resources/, /tag/, /locations/, /files/, /about/, /contact/, /careers/) are not listed. |   |   |

**Sheet: www old catalog**

| old\_url | new\_url | code | note |
|---|---|---|---|
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-101-SW&amp;cat=49 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-101-sw/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-102-BR&amp;cat=45 | https://www.queensgatecaster.com/accessories/brakes/qa-102-br/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-106-AX&amp;cat=47 | https://www.queensgatecaster.com/accessories/axles-bushings/qa-106-ax/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-112-AX&amp;cat=47 | https://www.queensgatecaster.com/accessories/axles-bushings/qa-112-ax/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-120-MO&amp;cat=50 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-120-mo/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-123-MO&amp;cat=50 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-123-mo/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-130-MO&amp;cat=50 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-130-mo/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-133-BR&amp;cat=45 | https://www.queensgatecaster.com/accessories/brakes/qa-133-br/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-142-ST&amp;cat=51 | https://www.queensgatecaster.com/accessories/stem-sockets/qa-142-st/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-143-SW&amp;cat=49 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-143-sw/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-145-AX&amp;cat=47 | https://www.queensgatecaster.com/accessories/axles-bushings/qa-145-ax/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-148-BR&amp;cat=45 | https://www.queensgatecaster.com/accessories/brakes/qa-148-br/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-154-BE&amp;cat=46 | https://www.queensgatecaster.com/accessories/bearings/qa-154-be/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-159-BR&amp;cat=45 | https://www.queensgatecaster.com/accessories/brakes/qa-159-br/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-169-MO&amp;cat=50 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-169-mo/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-171-BE&amp;cat=46 | https://www.queensgatecaster.com/accessories/bearings/qa-171-be/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QA-173-ST&amp;cat=51 | https://www.queensgatecaster.com/accessories/stem-sockets/qa-173-st/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-11-0312-HR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-11/qc-11-0312-hr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-11-0312-SP-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-11/qc-11-0312-sp-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-11-0415-TR-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-11/qc-11-0415-tr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-11-0420-HR-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-11/qc-11-0420-hr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-11-0420-PO-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-11/qc-11-0420-po-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-11-0520-TR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-11/qc-11-0520-tr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0312-HR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0312-hr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0415-HR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0415-hr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0415-HR-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0415-hr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0415-PO-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0415-po-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0415-PO-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0415-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0415-SP-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0415-sp-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0420-SP-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0420-sp-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0420-SP-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0420-sp-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-12-0520-PO-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-12/qc-12-0520-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-13-0312-HR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-13/qc-13-0312-hr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-13-0312-PO-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-13/qc-13-0312-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-13-0415-SP-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-13/qc-13-0415-sp-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-13-0420-SP-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-13/qc-13-0420-sp-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-13-0420-TR-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-13/qc-13-0420-tr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-13-0520-HR-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-13/qc-13-0520-hr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-13-0520-PO-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-13/qc-13-0520-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-14-0312-HR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-14/qc-14-0312-hr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-14-0312-PO-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-14/qc-14-0312-po-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-14-0312-TR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-14/qc-14-0312-tr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-14-0415-PO-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-14/qc-14-0415-po-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-14-0415-TR-R&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-14/qc-14-0415-tr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-14-0415-TR-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-14/qc-14-0415-tr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-14-0520-PO-S&amp;cat=16 | https://www.queensgatecaster.com/casters/light-duty/series-14/qc-14-0520-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-15-0312-SP-R&amp;cat=25 | https://www.queensgatecaster.com/casters/twin-wheel/series-15/qc-15-0312-sp-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-15-0415-PO-S&amp;cat=25 | https://www.queensgatecaster.com/casters/twin-wheel/series-15/qc-15-0415-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-15-0420-HR-R&amp;cat=25 | https://www.queensgatecaster.com/casters/twin-wheel/series-15/qc-15-0420-hr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-15-0420-HR-S&amp;cat=25 | https://www.queensgatecaster.com/casters/twin-wheel/series-15/qc-15-0420-hr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-15-0420-PO-S&amp;cat=25 | https://www.queensgatecaster.com/casters/twin-wheel/series-15/qc-15-0420-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-16-0415-HR-S&amp;cat=25 | https://www.queensgatecaster.com/casters/twin-wheel/series-16/qc-16-0415-hr-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-16-0520-TR-R&amp;cat=25 | https://www.queensgatecaster.com/casters/twin-wheel/series-16/qc-16-0520-tr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-17-0312-TR-R&amp;cat=24 | https://www.queensgatecaster.com/casters/low-profile/series-17/qc-17-0312-tr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-17-0420-HR-R&amp;cat=24 | https://www.queensgatecaster.com/casters/low-profile/series-17/qc-17-0420-hr-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-17-0420-PO-S&amp;cat=24 | https://www.queensgatecaster.com/casters/low-profile/series-17/qc-17-0420-po-s/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-17-0420-SP-R&amp;cat=24 | https://www.queensgatecaster.com/casters/low-profile/series-17/qc-17-0420-sp-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-17-0520-PO-R&amp;cat=24 | https://www.queensgatecaster.com/casters/low-profile/series-17/qc-17-0520-po-r/ | 301 |   |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-18-0312-HR-S&amp;cat=24 | https://www.queensgatecaster.com/casters/low-profile/series-18/qc-18-0312-hr-s/ | 301 |   |

… (430 more rows in the original file)

**Sheet: shop**

| old\_url | new\_url | code | note |
|---|---|---|---|
| https://shop.queensgatecaster.com/ | https://www.queensgatecaster.com/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=211 | https://www.queensgatecaster.com/casters/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=212 | https://www.queensgatecaster.com/casters/plate-mount/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=213 | https://www.queensgatecaster.com/casters/stem-mount/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=214 | https://www.queensgatecaster.com/casters/heavy-duty/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=215 | https://www.queensgatecaster.com/casters/leveling/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=216 | https://www.queensgatecaster.com/casters/light-duty/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=217 | https://www.queensgatecaster.com/casters/medium-duty/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=218 | https://www.queensgatecaster.com/casters/hollow-kingpin/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=219 | https://www.queensgatecaster.com/casters/high-temperature/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=220 | https://www.queensgatecaster.com/casters/stainless-steel/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=221 | https://www.queensgatecaster.com/casters/pneumatic/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=222 | https://www.queensgatecaster.com/casters/shock-absorbing/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=223 | https://www.queensgatecaster.com/casters/kingpinless/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=224 | https://www.queensgatecaster.com/casters/low-profile/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=225 | https://www.queensgatecaster.com/casters/twin-wheel/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=226 | https://www.queensgatecaster.com/casters/hospital-quiet/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=227 | https://www.queensgatecaster.com/casters/container/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=228 | https://www.queensgatecaster.com/casters/v-groove/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=229 | https://www.queensgatecaster.com/wheels/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=230 | https://www.queensgatecaster.com/wheels/polyurethane-on-iron/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=231 | https://www.queensgatecaster.com/wheels/phenolic/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=232 | https://www.queensgatecaster.com/wheels/hard-rubber/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=233 | https://www.queensgatecaster.com/wheels/mold-on-rubber/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=234 | https://www.queensgatecaster.com/wheels/cast-iron/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=235 | https://www.queensgatecaster.com/wheels/forged-steel/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=236 | https://www.queensgatecaster.com/wheels/nylon/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=237 | https://www.queensgatecaster.com/wheels/polyolefin/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=238 | https://www.queensgatecaster.com/wheels/pneumatic/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=239 | https://www.queensgatecaster.com/wheels/v-groove/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=240 | https://www.queensgatecaster.com/wheels/flanged/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=241 | https://www.queensgatecaster.com/wheels/thermoplastic-rubber/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=242 | https://www.queensgatecaster.com/wheels/solid-polyurethane/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=244 | https://www.queensgatecaster.com/accessories/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=245 | https://www.queensgatecaster.com/accessories/brakes/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=246 | https://www.queensgatecaster.com/accessories/bearings/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=247 | https://www.queensgatecaster.com/accessories/axles-bushings/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=248 | https://www.queensgatecaster.com/accessories/toe-guards/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=249 | https://www.queensgatecaster.com/accessories/swivel-locks/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=250 | https://www.queensgatecaster.com/accessories/mounting-hardware/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=251 | https://www.queensgatecaster.com/accessories/stem-sockets/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=252 | https://www.queensgatecaster.com/carts/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=253 | https://www.queensgatecaster.com/carts/platform-trucks/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=254 | https://www.queensgatecaster.com/carts/dollies/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=255 | https://www.queensgatecaster.com/carts/utility-carts/ | 301 |   |
| https://shop.queensgatecaster.com/category.php?id=256 | https://www.queensgatecaster.com/carts/drum-dollies/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-102-BR | https://www.queensgatecaster.com/accessories/brakes/qa-102-br/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-107-AX | https://www.queensgatecaster.com/accessories/axles-bushings/qa-107-ax/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-112-AX | https://www.queensgatecaster.com/accessories/axles-bushings/qa-112-ax/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-120-MO | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-120-mo/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-123-MO | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-123-mo/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-130-MO | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-130-mo/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-133-SW | https://www.queensgatecaster.com/accessories/swivel-locks/qa-133-sw/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-142-ST | https://www.queensgatecaster.com/accessories/stem-sockets/qa-142-st/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-145-AX | https://www.queensgatecaster.com/accessories/axles-bushings/qa-145-ax/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-154-BE | https://www.queensgatecaster.com/accessories/bearings/qa-154-be/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-165-TO | https://www.queensgatecaster.com/accessories/toe-guards/qa-165-to/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-171-BE | https://www.queensgatecaster.com/accessories/bearings/qa-171-be/ | 301 |   |
| https://shop.queensgatecaster.com/product.php?sku=QA-173-TO | https://www.queensgatecaster.com/accessories/toe-guards/qa-173-to/ | 301 |   |

… (363 more rows in the original file)

**Sheet: MVW**

| old\_url | new\_url | code | note |
|---|---|---|---|
| https://www.miamivalleywheel.com/ | https://www.queensgatecaster.com/ | 301 |   |
| https://www.miamivalleywheel.com/about.html | https://www.queensgatecaster.com/about/ | 301 |   |
| https://www.miamivalleywheel.com/contact.html | https://www.queensgatecaster.com/contact/ | 301 |   |
| https://www.miamivalleywheel.com/products/bearings.html | https://www.queensgatecaster.com/accessories/bearings/ | 301 |   |
| https://www.miamivalleywheel.com/products/casters.html | https://www.queensgatecaster.com/casters/ | 301 |   |
| https://www.miamivalleywheel.com/products/foodservice.html | https://www.queensgatecaster.com/casters/foodservice-nsf/ | 301 |   |
| https://www.miamivalleywheel.com/products/forged-wheels.html | https://www.queensgatecaster.com/wheels/forged-steel/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-310-3-poly.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-310-3-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-310-4-poly.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-310-4-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-310-5-poly.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-310-5-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-312-4-poly.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-312-4-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-312-5-poly.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-312-5-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-315-5-resin.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-315-5-resin/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-315-6-resin.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-315-6-resin/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-320-4-rubber.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-320-4-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-320-5-rubber.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-320-5-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-322-5-rubber.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-322-5-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-330-5-poly.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-330-5-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-330-6-poly.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-330-6-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-340-4-resin.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-340-4-resin/ | 301 |   |
| https://www.miamivalleywheel.com/products/fs-340-5-resin.html | https://www.queensgatecaster.com/casters/foodservice-nsf/fs-340-5-resin/ | 301 |   |
| https://www.miamivalleywheel.com/products/heavy-duty-casters.html | https://www.queensgatecaster.com/casters/heavy-duty/ | 301 |   |
| https://www.miamivalleywheel.com/products/kingpinless.html | https://www.queensgatecaster.com/casters/kingpinless/ | 301 |   |
| https://www.miamivalleywheel.com/products/leveling-casters.html | https://www.queensgatecaster.com/casters/leveling/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2701.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2701/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2702.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2702/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2703.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2703/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2710.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2710/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2711.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2711/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2712.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2712/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2720.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2720/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2721.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2721/ | 301 |   |
| https://www.miamivalleywheel.com/products/lr-2730.html | https://www.queensgatecaster.com/wheels/pallet-jack/lr-2730/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-330-3-polyolefin.html | https://www.queensgatecaster.com/casters/stem-mount/mv-330-3-polyolefin/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-330-3-rubber.html | https://www.queensgatecaster.com/casters/stem-mount/mv-330-3-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-330-4-nylon.html | https://www.queensgatecaster.com/casters/stem-mount/mv-330-4-nylon/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-330-4-polyolefin.html | https://www.queensgatecaster.com/casters/stem-mount/mv-330-4-polyolefin/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-330-4-rubber.html | https://www.queensgatecaster.com/casters/stem-mount/mv-330-4-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-330-5-nylon.html | https://www.queensgatecaster.com/casters/stem-mount/mv-330-5-nylon/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-335-3-nylon.html | https://www.queensgatecaster.com/casters/stem-mount/mv-335-3-nylon/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-335-3-polyolefin.html | https://www.queensgatecaster.com/casters/stem-mount/mv-335-3-polyolefin/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-335-4-nylon.html | https://www.queensgatecaster.com/casters/stem-mount/mv-335-4-nylon/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-335-4-rubber.html | https://www.queensgatecaster.com/casters/stem-mount/mv-335-4-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-335-5-nylon.html | https://www.queensgatecaster.com/casters/stem-mount/mv-335-5-nylon/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-335-5-polyolefin.html | https://www.queensgatecaster.com/casters/stem-mount/mv-335-5-polyolefin/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-335-5-rubber.html | https://www.queensgatecaster.com/casters/stem-mount/mv-335-5-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-421-5-phenolic.html | https://www.queensgatecaster.com/casters/plate-mount/mv-421-5-phenolic/ | 301 | dup of QC-21-0520-PH-S |
| https://www.miamivalleywheel.com/products/mv-450-4-phenolic.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-4-phenolic/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-4-rubber.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-4-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-5-phenolic.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-5-phenolic/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-5-poly.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-5-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-5-rubber.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-5-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-6-phenolic.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-6-phenolic/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-6-poly.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-6-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-6-rubber.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-6-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-8-phenolic.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-8-phenolic/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-8-poly.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-8-poly/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-450-8-rubber.html | https://www.queensgatecaster.com/casters/plate-mount/mv-450-8-rubber/ | 301 |   |
| https://www.miamivalleywheel.com/products/mv-455-4-phenolic.html | https://www.queensgatecaster.com/casters/plate-mount/mv-455-4-phenolic/ | 301 |   |

… (105 more rows in the original file)

## robots-all-hosts.txt

[Open the file](inputs/robots-all-hosts.txt) · text, 2 KB

```
robots.txt - every host, collected 3/12/2026 (IJ)
Everything between the dashed lines is the file as it stands today, except the first
one, which is what Harborline onboarding sent over for the new site.

------------------------------------------------------------------
www.queensgatecaster.com   ** DRAFT 3 FROM HARBORLINE - for the new site, not live **
------------------------------------------------------------------
# robots.txt for www.queensgatecaster.com
# Harborline onboarding, starter file, 3/11/2026
User-agent: *
Crawl-delay: 5
Disallow: /cart/
Disallow: /checkout/
Disallow: /account/
Disallow: /search/
Disallow: /compare/
Disallow: /api/
Disallow: /assets/
Disallow: /tag/
Disallow: /author/
Disallow: /*?

User-agent: Googlebot
Disallow: /account/
Allow: /assets/

User-agent: bingbot
Crawl-delay: 10

Sitemap: https://queensgatecaster.com/sitemap.xml

------------------------------------------------------------------
www.queensgatecaster.com   (old site, live until cutover)
------------------------------------------------------------------
User-agent: *
Disallow: /admin/
Disallow: /cfide/
Sitemap: https://www.queensgatecaster.com/sitemap_index_2021.xml

------------------------------------------------------------------
shop.queensgatecaster.com   (old shop, live until cutover)
------------------------------------------------------------------
User-agent: *
Disallow: /checkout.php
Disallow: /account.php
Disallow: /cart.php

------------------------------------------------------------------
www.miamivalleywheel.com   (live until 3/26)
------------------------------------------------------------------
User-agent: *
Crawl-delay: 10
Disallow: /cgi-bin/

------------------------------------------------------------------
www.tricountycart.com   (WordPress, staying)
------------------------------------------------------------------
User-agent: *
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php

Sitemap: https://www.tricountycart.com/wp-sitemap.xml

------------------------------------------------------------------
staging.queensgatecaster.com
------------------------------------------------------------------
User-agent: *
Disallow: /

------------------------------------------------------------------
portal.queensgatecaster.com   (vendor-managed invoice portal, we can't edit this one)
------------------------------------------------------------------
User-agent: *
Disallow: /
```

## search-account-notes.txt

[Open the file](inputs/search-account-notes.txt) · text, 3 KB

```
SEARCH ACCOUNTS - what we have and what we don't
Isabella, last updated Fri 3/13/2026


OLD GOOGLE SEARCH CONSOLE STUFF
-------------------------------
https://www.queensgatecaster.com/   (URL-prefix property)
   seo@riverbenddigitalagency.com    Owner, verified    via DNS TXT record
        token on their line: YyQxbbR7rCpr...
   ijohnson@queensgatecaster.com     Full user
   Riverbend's contract ended 12/31/2025. They've never handed the owner seat back.

https://shop.queensgatecaster.com/  (URL-prefix property)
   seo@riverbenddigitalagency.com    Owner, verified    same DNS record
   ijohnson@queensgatecaster.com     Full user

https://www.miamivalleywheel.com/   (URL-prefix property)
   mvwheel.webmaster (a personal mailbox Gary's nephew set up)   Owner, verified
        via HTML file: /googleface700d58ca0f68.html sitting on the Gem City server
   ijohnson@queensgatecaster.com     Full user, added by the nephew in January
   Nobody has the password to that mailbox any more.

tricountycart.com - never set up anywhere.


NEW ACCOUNT (Diane wants everything under this one)
---------------------------------------------------
webteam@queensgatecaster.com - Google account and Microsoft account, both working,
two-step codes go to Diane's phone. Nothing is verified under it yet.

I started "Add property > Domain" for each name and copied the TXT value Google gave me.
I stopped there.

   queensgatecaster.com
      google-site-verification=TzCc38rXfr9MKlK4yIafPvzXx8ZXFeMUOZUV4YZQYuN
   miamivalleywheel.com
      google-site-verification=yVxM_P01AcQqcxm5ZMAP5q9EAuMuQgoNvjCR0GMAXX1
   tricountycart.com
      google-site-verification=aNFrjYgisOgAO1542pCp1NELWMKPnwV6BONkVBxZcXE


BING WEBMASTER TOOLS
--------------------
Nothing exists for any of our names as far as anybody knows. Signed in as webteam@ and
started adding each site by hand. It offers an XML file, a meta tag, or a CNAME that points
to verify.bing.com. These are the CNAME host names it gave me:

   queensgatecaster.com     d390e998b0f6a0ba9fa90abeb568129e
   miamivalleywheel.com     1c4439db5f78a7f70f88b82625abbfbc
   tricountycart.com        32757efe6f130fd4c7728655dbfa06df

There's also an "Import from Google Search Console" button that I haven't touched.


ODDS AND ENDS
-------------
- Google Business Profiles for the four branches (Cincinnati, Dayton, Florence, Columbus)
  are Marcus's. He has them in hand.
- Sophia runs Google Ads out of a separate login. Not part of this.
- 12 months of page clicks for the old sites are in search-console-pages-12mo.xlsx.
```

## search-console-pages-12mo.xlsx

[Open the file](inputs/search-console-pages-12mo.xlsx) · Excel workbook, 45 KB

**Sheet: About**

| Search Console &gt; Performance &gt; Search results &gt; Pages |   |
|---|---|
| Search type | Web |
| Date range | Mar 1, 2025 - Feb 28, 2026 (12 months) |
| Pulled by | Isabella Johnson, 3/6/2026 |
| Tab | Property |
| www | https://www.queensgatecaster.com/ |
| mvw | https://www.miamivalleywheel.com/ (plus http and non-www) |
| shop | https://shop.queensgatecaster.com/ |
| Nothing for tricountycart.com - it was never set up. |   |

**Sheet: www**

| Top pages | Clicks | Impressions | CTR | Position |
|---|---|---|---|---|
| https://www.queensgatecaster.com/ | 21400 | 118400 | 0.1807 | 3.1 |
| https://www.queensgatecaster.com/resources/how-to-measure-a-caster/ | 7810 | 190803 | 0.0409 | 18.8 |
| https://www.queensgatecaster.com/resources/caster-wheel-hardness-chart/ | 5230 | 156809 | 0.0334 | 4.5 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=12&amp;view=all | 2480 | 77376 | 0.0321 | 12.3 |
| https://www.queensgatecaster.com/resources/swivel-vs-rigid-casters/ | 2240 | 45142 | 0.0496 | 15.9 |
| https://www.queensgatecaster.com/contact/ | 2105 | 60439 | 0.0348 | 23.9 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=30&amp;view=all | 1720 | 28449 | 0.0605 | 17.6 |
| https://www.queensgatecaster.com/locations/cincinnati-oh/ | 1615 | 78390 | 0.0206 | 9.8 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=14&amp;view=all | 1510 | 33809 | 0.0447 | 11 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=13&amp;view=all | 1240 | 54396 | 0.0228 | 17.5 |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-44-0620-PI-S&amp;cat=14 | 1180 | 74727 | 0.0158 | 7.4 |
| https://www.queensgatecaster.com/careers/ | 930 | 15982 | 0.0582 | 10.7 |
| https://www.queensgatecaster.com/resources/what-is-a-kingpinless-caster/ | 830 | 26852 | 0.0309 | 15.6 |
| https://www.queensgatecaster.com/resources/casters-for-concrete-floors/ | 804 | 20018 | 0.0402 | 16.8 |
| https://www.queensgatecaster.com/resources/dynamic-vs-static-load/ | 779 | 12472 | 0.0625 | 18 |
| https://www.queensgatecaster.com/resources/outdoor-casters/ | 757 | 28901 | 0.0262 | 20 |
| https://www.queensgatecaster.com/resources/shock-absorbing-casters-guide/ | 755 | 14898 | 0.0507 | 11.7 |
| https://www.queensgatecaster.com/resources/warehouse-cart-safety-checklist/ | 752 | 36100 | 0.0208 | 16.2 |
| https://www.queensgatecaster.com/resources/how-to-grease-a-swivel-raceway/ | 744 | 17414 | 0.0427 | 6.8 |
| https://www.queensgatecaster.com/resources/aerospace-tooling-casters/ | 741 | 18097 | 0.0409 | 11.1 |
| https://www.queensgatecaster.com/resources/overall-height-vs-wheel-diameter/ | 733 | 57995 | 0.0126 | 16 |
| https://www.queensgatecaster.com/resources/brewery-casters/ | 721 | 18254 | 0.0395 | 18.9 |
| https://www.queensgatecaster.com/resources/spring-loaded-caster-sizing/ | 696 | 30271 | 0.023 | 11.2 |
| https://www.queensgatecaster.com/catalog/item.cfm?pn=QC-21-0520-PH-S&amp;cat=12 | 690 | 13603 | 0.0507 | 11.5 |
| https://www.queensgatecaster.com/locations/dayton-oh/ | 690 | 19565 | 0.0353 | 23.5 |
| https://www.queensgatecaster.com/resources/returns-warranty-guide/ | 641 | 11864 | 0.054 | 7.4 |
| https://www.queensgatecaster.com/resources/theater-scenery-casters/ | 640 | 10203 | 0.0627 | 6.5 |
| https://www.queensgatecaster.com/resources/push-pull-force-cart-ergonomics/ | 638 | 29589 | 0.0216 | 5.7 |
| https://www.queensgatecaster.com/resources/top-plate-bolt-hole-patterns/ | 624 | 11258 | 0.0554 | 17.9 |
| https://www.queensgatecaster.com/about/ | 610 | 30660 | 0.0199 | 18.8 |
| https://www.queensgatecaster.com/resources/four-wheel-cart-layouts/ | 599 | 10935 | 0.0548 | 13.3 |
| https://www.queensgatecaster.com/resources/when-to-use-delrin-bearings/ | 570 | 17106 | 0.0333 | 22.9 |
| https://www.queensgatecaster.com/resources/forged-steel-die-cart-casters/ | 565 | 9573 | 0.059 | 4.8 |
| https://www.queensgatecaster.com/locations/florence-ky/ | 540 | 11018 | 0.049 | 12.4 |
| https://www.queensgatecaster.com/resources/caring-for-washdown-casters/ | 533 | 14058 | 0.0379 | 21.7 |
| https://www.queensgatecaster.com/resources/icwm-load-testing/ | 531 | 23651 | 0.0225 | 20.4 |
| https://www.queensgatecaster.com/resources/pallet-jack-wheel-replacement/ | 513 | 27712 | 0.0185 | 4.5 |
| https://www.queensgatecaster.com/resources/six-wheel-tilt-trucks/ | 512 | 11185 | 0.0458 | 10.9 |
| https://www.queensgatecaster.com/resources/casters-for-epoxy-floors/ | 494 | 8723 | 0.0566 | 8.9 |
| https://www.queensgatecaster.com/resources/casters-for-powder-coating-lines/ | 466 | 9467 | 0.0492 | 6 |
| https://www.queensgatecaster.com/locations/columbus-oh/ | 465 | 21512 | 0.0216 | 5.5 |
| https://www.queensgatecaster.com/resources/swivel-lead-explained/ | 458 | 7601 | 0.0603 | 7.6 |
| https://www.queensgatecaster.com/resources/autoclave-casters/ | 447 | 10197 | 0.0438 | 12.3 |
| https://www.queensgatecaster.com/resources/retrofitting-casters/ | 443 | 9027 | 0.0491 | 17.2 |
| https://www.queensgatecaster.com/resources/dynamometer-wheel-testing/ | 431 | 6987 | 0.0617 | 22.6 |
| https://www.queensgatecaster.com/resources/stainless-304-or-316/ | 428 | 10649 | 0.0402 | 4 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=29&amp;view=all | 420 | 9571 | 0.0439 | 5.4 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=35&amp;view=all | 420 | 10055 | 0.0418 | 7.6 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=48&amp;view=all | 412 | 9766 | 0.0422 | 7.2 |
| https://www.queensgatecaster.com/locations/louisville-ky/ | 412 | 8513 | 0.0484 | 12.4 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=19&amp;view=all | 399 | 16699 | 0.0239 | 17.1 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=34&amp;view=all | 393 | 8320 | 0.0472 | 17.3 |
| https://www.queensgatecaster.com/resources/flat-spots-polyurethane-wheels/ | 391 | 6701 | 0.0583 | 22.7 |
| https://www.queensgatecaster.com/locations/indianapolis-in/ | 388 | 10818 | 0.0359 | 8 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=39&amp;view=all | 386 | 6857 | 0.0563 | 23.1 |
| https://www.queensgatecaster.com/catalog/list.cfm?cat=26&amp;view=all | 379 | 11798 | 0.0321 | 10.6 |
| https://www.queensgatecaster.com/resources/toe-guards/ | 375 | 27277 | 0.0137 | 13 |
| https://www.queensgatecaster.com/resources/norwood-print-shop-story/ | 372 | 16153 | 0.023 | 12.2 |
| https://www.queensgatecaster.com/resources/casters-for-shipping-containers/ | 368 | 13440 | 0.0274 | 20.2 |

… (525 more rows in the original file)

**Sheet: mvw**

| Top pages | Clicks | Impressions | CTR | Position |
|---|---|---|---|---|
| https://www.miamivalleywheel.com/tools/load-calculator.html | 5940 | 364146 | 0.0163 | 10.7 |
| https://www.miamivalleywheel.com/ | 4910 | 95795 | 0.0513 | 13.4 |
| https://www.miamivalleywheel.com/products/foodservice.html | 3480 | 93395 | 0.0373 | 5.5 |
| https://www.miamivalleywheel.com/products/pallet-jack-wheels.html | 2050 | 63056 | 0.0325 | 11.2 |
| https://www.miamivalleywheel.com/products/mv-880-8-forged.html | 1890 | 38143 | 0.0496 | 16.3 |
| https://www.miamivalleywheel.com/repair.html | 1730 | 75295 | 0.023 | 18.2 |
| https://www.miamivalleywheel.com/products/poly-on-iron-wheels.html | 1050 | 43006 | 0.0244 | 13.2 |
| https://www.miamivalleywheel.com/tools/interchange-chart.html | 980 | 79654 | 0.0123 | 8.7 |
| https://www.miamivalleywheel.com/products/plate-casters.html | 920 | 37996 | 0.0242 | 13.7 |
| https://www.miamivalleywheel.com/products/mv-421-5-phenolic.html | 860 | 16282 | 0.0528 | 19.3 |
| https://www.miamivalleywheel.com/products/stem-casters.html | 760 | 15554 | 0.0489 | 17 |
| https://www.miamivalleywheel.com/tools/stem-size-guide.html | 620 | 10655 | 0.0582 | 21.7 |
| https://www.miamivalleywheel.com/products/leveling-casters.html | 530 | 9767 | 0.0543 | 15.6 |
| https://www.miamivalleywheel.com/products/heavy-duty-casters.html | 430 | 9011 | 0.0477 | 23.3 |
| https://www.miamivalleywheel.com/custom-wheels.html | 410 | 7622 | 0.0538 | 8.9 |
| https://www.miamivalleywheel.com/contact.html | 388 | 14901 | 0.026 | 9.6 |
| https://www.miamivalleywheel.com/dayton-will-call.html | 330 | 7113 | 0.0464 | 4.3 |
| http://miamivalleywheel.com/tools/load-calculator.html | 310 | 22215 | 0.014 | 11 |
| https://www.miamivalleywheel.com/products/fs-312-4-poly.html | 308 | 7076 | 0.0435 | 20.8 |
| https://www.miamivalleywheel.com/products/fs-320-4-rubber.html | 284 | 15096 | 0.0188 | 20.8 |
| https://www.miamivalleywheel.com/products/fs-340-4-resin.html | 279 | 16094 | 0.0173 | 16.9 |
| https://www.miamivalleywheel.com/products/fs-310-5-poly.html | 277 | 5751 | 0.0482 | 21.6 |
| https://www.miamivalleywheel.com/products/fs-315-6-resin.html | 271 | 4382 | 0.0618 | 9.2 |
| https://www.miamivalleywheel.com/products/fs-320-5-rubber.html | 268 | 19551 | 0.0137 | 7.8 |
| http://www.miamivalleywheel.com/ | 265 | 5103 | 0.0519 | 9.1 |
| https://www.miamivalleywheel.com/faq.html | 240 | 6246 | 0.0384 | 13.5 |
| https://www.miamivalleywheel.com/products/fs-330-5-poly.html | 232 | 3582 | 0.0648 | 16.4 |
| https://www.miamivalleywheel.com/products/fs-315-5-resin.html | 228 | 4152 | 0.0549 | 17.2 |
| https://www.miamivalleywheel.com/products/mv-895-12-poly.html | 225 | 3621 | 0.0621 | 13.6 |
| https://www.miamivalleywheel.com/about.html | 214 | 8039 | 0.0266 | 19 |
| https://www.miamivalleywheel.com/products/mv-450-5-phenolic.html | 211 | 4481 | 0.0471 | 12.7 |
| https://www.miamivalleywheel.com/products/mv-455-6-rubber.html | 208 | 3736 | 0.0557 | 18.2 |
| https://www.miamivalleywheel.com/products/mv-450-4-phenolic.html | 207 | 3749 | 0.0552 | 10.3 |
| https://www.miamivalleywheel.com/products/mv-450-6-phenolic.html | 204 | 4469 | 0.0456 | 8.2 |
| https://www.miamivalleywheel.com/products/mv-554-8-mold-on.html | 200 | 11556 | 0.0173 | 13.9 |
| https://www.miamivalleywheel.com/products/fs-310-3-poly.html | 197 | 4335 | 0.0454 | 4.7 |
| https://www.miamivalleywheel.com/products/mv-335-5-nylon.html | 197 | 9778 | 0.0201 | 4.7 |
| https://www.miamivalleywheel.com/products/fs-312-5-poly.html | 187 | 10210 | 0.0183 | 23.9 |
| https://www.miamivalleywheel.com/products/mv-880-6-forged.html | 180 | 8883 | 0.0203 | 4.9 |
| https://www.miamivalleywheel.com/products/mv-890-12-iron.html | 175 | 8280 | 0.0211 | 13 |
| https://www.miamivalleywheel.com/products/mv-885-12-iron.html | 173 | 6165 | 0.0281 | 16.1 |
| https://www.miamivalleywheel.com/products/fs-310-4-poly.html | 171 | 7327 | 0.0233 | 23.9 |
| https://www.miamivalleywheel.com/products/mv-460-8-rubber.html | 171 | 3234 | 0.0529 | 22.9 |
| https://www.miamivalleywheel.com/products/mv-880-10-iron.html | 171 | 5823 | 0.0294 | 4.9 |
| https://www.miamivalleywheel.com/products/fs-322-5-rubber.html | 169 | 2962 | 0.0571 | 21.7 |
| https://www.miamivalleywheel.com/products/mv-720-10-forged.html | 157 | 12948 | 0.0121 | 22.4 |
| https://www.miamivalleywheel.com/products/mv-335-5-rubber.html | 149 | 4515 | 0.033 | 17.1 |
| https://www.miamivalleywheel.com/products/lr-2730.html | 145 | 4850 | 0.0299 | 17.2 |
| https://www.miamivalleywheel.com/products/mv-527-5-nylon.html | 133 | 8183 | 0.0163 | 23 |
| https://www.miamivalleywheel.com/products/mv-880-8-iron.html | 132 | 3509 | 0.0376 | 17.1 |
| https://www.miamivalleywheel.com/products/mv-885-6-forged.html | 127 | 4891 | 0.026 | 17.1 |
| https://www.miamivalleywheel.com/products/mv-450-8-phenolic.html | 119 | 2554 | 0.0466 | 19.8 |
| https://www.miamivalleywheel.com/products/mv-542-6-polyolefin.html | 113 | 2017 | 0.056 | 19.3 |
| https://www.miamivalleywheel.com/products/mv-560-8-polyurethane.html | 109 | 3816 | 0.0286 | 8.3 |
| https://www.miamivalleywheel.com/products/mv-725-8-poly.html | 109 | 2080 | 0.0524 | 13 |
| https://www.miamivalleywheel.com/products/mv-895-12-forged.html | 93 | 6831 | 0.0136 | 10.3 |
| https://www.miamivalleywheel.com/products/mv-515-6-phenolic.html | 92 | 2989 | 0.0308 | 16.1 |
| https://www.miamivalleywheel.com/products/kingpinless.html | 88 | 1859 | 0.0473 | 10.4 |
| https://www.miamivalleywheel.com/products/mv-330-3-rubber.html | 88 | 5221 | 0.0169 | 17.8 |

… (91 more rows in the original file)

**Sheet: shop**

| Top pages | Clicks | Impressions | CTR | Position |
|---|---|---|---|---|
| https://shop.queensgatecaster.com/ | 1630 | 84538 | 0.0193 | 8.7 |
| https://shop.queensgatecaster.com/category.php?id=212 | 1310 | 40985 | 0.032 | 22.1 |
| https://shop.queensgatecaster.com/category.php?id=215 | 990 | 68399 | 0.0145 | 4.7 |
| https://shop.queensgatecaster.com/category.php?id=230 | 940 | 18802 | 0.05 | 7.1 |
| https://shop.queensgatecaster.com/category.php?id=213 | 880 | 68990 | 0.0128 | 21.1 |
| https://shop.queensgatecaster.com/product.php?sku=QC-21-0520-PH-S | 720 | 12697 | 0.0567 | 18.8 |
| https://shop.queensgatecaster.com/category.php?id=214 | 610 | 31744 | 0.0192 | 14.9 |
| https://shop.queensgatecaster.com/product.php?sku=QC-38-0420-NY-S | 228 | 7110 | 0.0321 | 10 |
| https://shop.queensgatecaster.com/product.php?sku=QC-48-0820-NY-S | 228 | 9652 | 0.0236 | 12 |
| https://shop.queensgatecaster.com/product.php?sku=QC-22-0520-PO-R | 226 | 5416 | 0.0417 | 16.6 |
| https://shop.queensgatecaster.com/product.php?sku=QA-142-ST | 225 | 4952 | 0.0454 | 22.9 |
| https://shop.queensgatecaster.com/product.php?sku=QC-30-0420-NY-S | 223 | 4417 | 0.0505 | 19.4 |
| https://shop.queensgatecaster.com/product.php?sku=QC-19-0415-PO-S | 221 | 4308 | 0.0513 | 12.2 |
| https://shop.queensgatecaster.com/product.php?sku=QC-41-0620-CI-R | 219 | 5545 | 0.0395 | 4.5 |
| https://shop.queensgatecaster.com/product.php?sku=QA-102-BR | 213 | 9705 | 0.0219 | 5 |
| https://shop.queensgatecaster.com/product.php?sku=QC-78-0420-PH-S | 213 | 3595 | 0.0592 | 10.1 |
| https://shop.queensgatecaster.com/product.php?sku=QC-27-0820-MR-S | 204 | 6543 | 0.0312 | 21.6 |
| https://shop.queensgatecaster.com/product.php?sku=QC-77-0420-PH-S | 204 | 4448 | 0.0459 | 5.6 |
| https://shop.queensgatecaster.com/product.php?sku=QC-15-0420-HR-S | 198 | 4533 | 0.0437 | 11.1 |
| https://shop.queensgatecaster.com/product.php?sku=QC-29-0520-NY-S | 191 | 3230 | 0.0591 | 11.4 |
| https://shop.queensgatecaster.com/category.php?id=224 | 190 | 3880 | 0.049 | 16.8 |
| https://shop.queensgatecaster.com/category.php?id=232 | 190 | 3300 | 0.0576 | 4.7 |
| https://shop.queensgatecaster.com/category.php?id=241 | 190 | 4088 | 0.0465 | 16.7 |
| https://shop.queensgatecaster.com/product.php?sku=QC-16-0520-HR-S | 190 | 14450 | 0.0131 | 22 |
| https://shop.queensgatecaster.com/product.php?sku=QC-82-0520-MR-S | 190 | 3050 | 0.0623 | 8.9 |
| https://shop.queensgatecaster.com/category.php?id=233 | 189 | 4510 | 0.0419 | 17.5 |
| https://shop.queensgatecaster.com/product.php?sku=QC-37-0820-NY-S | 187 | 3168 | 0.059 | 23.6 |
| https://shop.queensgatecaster.com/product.php?sku=QT-489 | 187 | 3944 | 0.0474 | 22.3 |
| https://shop.queensgatecaster.com/product.php?sku=QC-34-0420-PO-S | 185 | 12382 | 0.0149 | 21.7 |
| https://shop.queensgatecaster.com/category.php?id=231 | 184 | 4380 | 0.042 | 15.4 |
| https://shop.queensgatecaster.com/category.php?id=246 | 184 | 4095 | 0.0449 | 13.3 |
| https://shop.queensgatecaster.com/product.php?sku=QC-32-0820-PH-S | 184 | 7924 | 0.0232 | 6.3 |
| https://shop.queensgatecaster.com/product.php?sku=QC-44-0820-FS-S | 182 | 3970 | 0.0458 | 10.7 |
| https://shop.queensgatecaster.com/category.php?id=250 | 181 | 9630 | 0.0188 | 18.7 |
| https://shop.queensgatecaster.com/category.php?id=238 | 171 | 12116 | 0.0141 | 12.9 |
| https://shop.queensgatecaster.com/category.php?id=252 | 171 | 5985 | 0.0286 | 8.8 |
| https://shop.queensgatecaster.com/product.php?sku=QW-0620-HRB | 171 | 5309 | 0.0322 | 10.9 |
| https://shop.queensgatecaster.com/product.php?sku=QC-82-0820-MR-S | 169 | 4067 | 0.0416 | 21.2 |
| https://shop.queensgatecaster.com/category.php?id=239 | 168 | 4501 | 0.0373 | 6.8 |
| https://shop.queensgatecaster.com/category.php?id=216 | 167 | 2853 | 0.0585 | 8.3 |
| https://shop.queensgatecaster.com/product.php?sku=QC-51-0420-PH-R | 165 | 3820 | 0.0432 | 6.2 |
| https://shop.queensgatecaster.com/product.php?sku=QC-62-0420-NY-R | 165 | 8551 | 0.0193 | 11.8 |
| https://shop.queensgatecaster.com/product.php?sku=QT-368 | 164 | 2695 | 0.0609 | 15 |
| https://shop.queensgatecaster.com/product.php?sku=QW-0825-CIR | 164 | 4117 | 0.0398 | 18.7 |
| https://shop.queensgatecaster.com/category.php?id=242 | 162 | 2967 | 0.0546 | 14.8 |
| https://shop.queensgatecaster.com/product.php?sku=QC-81-0520-PO-R | 161 | 3849 | 0.0418 | 12.9 |
| https://shop.queensgatecaster.com/product.php?sku=QC-54-0820-PI-R | 158 | 4342 | 0.0364 | 12.8 |
| https://shop.queensgatecaster.com/product.php?sku=QC-49-0825-PI-R | 155 | 4973 | 0.0312 | 12.9 |
| https://shop.queensgatecaster.com/category.php?id=254 | 152 | 2726 | 0.0558 | 17 |
| https://shop.queensgatecaster.com/product.php?sku=QC-77-0620-PI-R | 150 | 3095 | 0.0485 | 19 |
| https://shop.queensgatecaster.com/product.php?sku=QC-61-0520-NY-R | 149 | 2436 | 0.0612 | 8.3 |
| https://shop.queensgatecaster.com/product.php?sku=QW-0820-NYL | 149 | 3591 | 0.0415 | 12.9 |
| https://shop.queensgatecaster.com/product.php?sku=QC-17-0420-SP-R | 146 | 11657 | 0.0125 | 20 |
| https://shop.queensgatecaster.com/category.php?id=251 | 145 | 9430 | 0.0154 | 19 |
| https://shop.queensgatecaster.com/category.php?id=220 | 144 | 4478 | 0.0322 | 16.2 |
| https://shop.queensgatecaster.com/product.php?sku=QW-1025-PLO | 143 | 3256 | 0.0439 | 12.9 |
| https://shop.queensgatecaster.com/product.php?sku=QC-34-0820-MR-S | 136 | 5277 | 0.0258 | 13.9 |
| https://shop.queensgatecaster.com/product.php?sku=QC-47-1025-CI-R | 135 | 6321 | 0.0214 | 8.1 |
| https://shop.queensgatecaster.com/category.php?id=218 | 133 | 3417 | 0.0389 | 9.9 |

… (304 more rows in the original file)

## url-export-tricountycart-2026-03-13.csv

[Open the file](inputs/url-export-tricountycart-2026-03-13.csv) · CSV table, 32 KB

| url | status | content\_type | template | title | word\_count | canonical\_url | meta\_robots | robots\_source | redirect\_url | closest\_match\_pct | closest\_match\_url | source | content\_updated\_at | modified\_at | inlinks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| https://www.tricountycart.com/ | 200 | text/html | home | Tri-County Cart Works \| Welded Steel Carts Made in Hamilton, Ohio | 520 | https://www.tricountycart.com/ | index,follow |   |   | 38 |   | editor | 2026-01-20 | 2026-03-09T03:11:05-04:00 | 140 |
| https://www.tricountycart.com/2022/08/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 141 | https://www.tricountycart.com/2022/08/ | noindex,follow | template |   | 32 |   | system |   | 2026-03-09T03:15:31-04:00 | 24 |
| https://www.tricountycart.com/2023/02/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 803 | https://www.tricountycart.com/2023/02/ | noindex,follow | template |   | 31 |   | system |   | 2026-03-09T03:15:34-04:00 | 29 |
| https://www.tricountycart.com/2023/11/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 672 | https://www.tricountycart.com/2023/11/ | noindex,follow | template |   | 35 |   | system |   | 2026-03-09T03:19:46-04:00 | 12 |
| https://www.tricountycart.com/2024/05/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 461 | https://www.tricountycart.com/2024/05/ | noindex,follow | template |   | 45 |   | system |   | 2026-03-09T03:15:39-04:00 | 11 |
| https://www.tricountycart.com/2025/06/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 518 | https://www.tricountycart.com/2025/06/ | noindex,follow | template |   | 25 |   | system |   | 2026-03-09T03:19:33-04:00 | 18 |
| https://www.tricountycart.com/about/ | 200 | text/html | page | About the Shop \| Tri-County Cart Works | 198 | https://www.tricountycart.com/about/ | index,follow |   |   | 39 |   | editor | 2024-03-28 | 2026-03-09T03:16:22-04:00 | 68 |
| https://www.tricountycart.com/author/rthomas/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 687 | https://www.tricountycart.com/author/rthomas/ | noindex,follow | template |   | 45 |   | system |   | 2026-03-09T03:11:56-04:00 | 29 |
| https://www.tricountycart.com/author/shopadmin/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 514 | https://www.tricountycart.com/author/shopadmin/ | noindex,follow | template |   | 44 |   | system |   | 2026-03-09T03:16:35-04:00 | 26 |
| https://www.tricountycart.com/cart/ | 200 | text/html | system | Cart \| Tri-County | 30 | https://www.tricountycart.com/cart/ | noindex,follow | template |   | 35 |   | system |   | 2026-03-09T03:12:49-04:00 | 139 |
| https://www.tricountycart.com/carts/ | 301 |   |   |   |   |   |   |   | https://www.tricountycart.com/utility-carts/ |   |   | system |   | 2026-03-09T03:18:34-04:00 | 3 |
| https://www.tricountycart.com/category/shop-notes/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 738 | https://www.tricountycart.com/category/shop-notes/ | noindex,follow | template |   | 23 |   | system |   | 2026-03-09T03:16:40-04:00 | 20 |
| https://www.tricountycart.com/category/uncategorized/ | 200 | text/html | archive | Archive \| Tri-County Cart Works | 98 | https://www.tricountycart.com/category/uncategorized/ | noindex,follow | template |   | 33 |   | system |   | 2026-03-09T03:16:53-04:00 | 5 |
| https://www.tricountycart.com/checkout/ | 200 | text/html | system | Checkout \| Tri-County | 30 | https://www.tricountycart.com/checkout/ | noindex,follow | template |   | 35 |   | system |   | 2026-03-09T03:11:54-04:00 | 139 |
| https://www.tricountycart.com/contact/ | 200 | text/html | page | Contact \| Tri-County Cart Works | 509 | https://www.tricountycart.com/contact/ | index,follow |   |   | 18 |   | editor | 2023-04-20 | 2026-03-09T03:17:08-04:00 | 44 |
| https://www.tricountycart.com/custom-carts/ | 200 | text/html | category | Custom Carts \| Tri-County Cart Works | 298 | https://www.tricountycart.com/custom-carts/ | index,follow |   |   | 23 |   | editor | 2024-12-24 | 2026-03-09T03:16:26-04:00 | 92 |
| https://www.tricountycart.com/custom-carts/tc-cu100/ | 200 | text/html | product | TC-CU100 \| 24 x 36 in. Custom Cart, 1,200 lb \| Tri-County | 208 | https://www.tricountycart.com/custom-carts/tc-cu100/ | index,follow |   |   | 77 |   | editor | 2020-12-04 | 2026-03-09T03:16:05-04:00 | 15 |
| https://www.tricountycart.com/custom-carts/tc-cu105/ | 200 | text/html | product | TC-CU105 \| 30 x 60 in. Custom Cart, 1,500 lb \| Tri-County | 229 | https://www.tricountycart.com/custom-carts/tc-cu105/ | index,follow |   |   | 59 |   | editor | 2026-01-16 | 2026-03-09T03:14:47-04:00 | 4 |
| https://www.tricountycart.com/custom-carts/tc-cu110/ | 200 | text/html | product | TC-CU110 \| 18 x 30 in. Custom Cart, 2,000 lb \| Tri-County | 208 | https://www.tricountycart.com/custom-carts/tc-cu110/ | index,follow |   |   | 60 |   | editor | 2025-09-04 | 2026-03-09T03:12:24-04:00 | 17 |
| https://www.tricountycart.com/custom-carts/tc-cu115/ | 200 | text/html | product | TC-CU115 \| 24 x 36 in. Custom Cart, 3,000 lb \| Tri-County | 271 | https://www.tricountycart.com/custom-carts/tc-cu115/ | index,follow |   |   | 58 |   | editor | 2022-08-19 | 2026-03-09T03:14:08-04:00 | 11 |
| https://www.tricountycart.com/custom-carts/tc-cu120/ | 200 | text/html | product | TC-CU120 \| 24 x 36 in. Custom Cart, 1,500 lb \| Tri-County | 259 | https://www.tricountycart.com/custom-carts/tc-cu120/ | index,follow |   |   | 74 |   | editor | 2025-05-19 | 2026-03-09T03:16:06-04:00 | 6 |
| https://www.tricountycart.com/cylinder-carts/ | 200 | text/html | category | Gas Cylinder Carts \| Tri-County Cart Works | 325 | https://www.tricountycart.com/cylinder-carts/ | index,follow |   |   | 32 |   | editor | 2025-01-13 | 2026-03-09T03:17:04-04:00 | 92 |
| https://www.tricountycart.com/cylinder-carts/tc-cy100/ | 200 | text/html | product | TC-CY100 \| 18 x 30 in. Gas Cylinder Cart, 2,400 lb \| Tri-County | 210 | https://www.tricountycart.com/cylinder-carts/tc-cy100/ | index,follow |   |   | 64 |   | editor | 2025-05-30 | 2026-03-09T03:15:50-04:00 | 6 |
| https://www.tricountycart.com/cylinder-carts/tc-cy105/ | 200 | text/html | product | TC-CY105 \| 18 x 30 in. Gas Cylinder Cart, 3,000 lb \| Tri-County | 255 | https://www.tricountycart.com/cylinder-carts/tc-cy105/ | index,follow |   |   | 58 |   | editor | 2022-12-08 | 2026-03-09T03:17:05-04:00 | 13 |
| https://www.tricountycart.com/cylinder-carts/tc-cy110/ | 200 | text/html | product | TC-CY110 \| 30 x 48 in. Gas Cylinder Cart, 2,000 lb \| Tri-County | 293 | https://www.tricountycart.com/cylinder-carts/tc-cy110/ | index,follow |   |   | 78 |   | editor | 2025-05-07 | 2026-03-09T03:11:07-04:00 | 3 |
| https://www.tricountycart.com/cylinder-carts/tc-cy115/ | 200 | text/html | product | TC-CY115 \| 24 x 36 in. Gas Cylinder Cart, 1,200 lb \| Tri-County | 162 | https://www.tricountycart.com/cylinder-carts/tc-cy115/ | index,follow |   |   | 77 |   | editor | 2025-05-19 | 2026-03-09T03:17:42-04:00 | 19 |
| https://www.tricountycart.com/cylinder-carts/tc-cy120/ | 200 | text/html | product | TC-CY120 \| 24 x 48 in. Gas Cylinder Cart, 2,000 lb \| Tri-County | 165 | https://www.tricountycart.com/cylinder-carts/tc-cy120/ | index,follow |   |   | 79 |   | editor | 2025-12-19 | 2026-03-09T03:11:24-04:00 | 18 |
| https://www.tricountycart.com/cylinder-carts/tc-cy125/ | 200 | text/html | product | TC-CY125 \| 24 x 36 in. Gas Cylinder Cart, 1,200 lb \| Tri-County | 188 | https://www.tricountycart.com/cylinder-carts/tc-cy125/ | index,follow |   |   | 62 |   | editor | 2020-03-10 | 2026-03-09T03:12:09-04:00 | 5 |
| https://www.tricountycart.com/cylinder-carts/tc-cy130/ | 200 | text/html | product | TC-CY130 \| 30 x 60 in. Gas Cylinder Cart, 3,000 lb \| Tri-County | 249 | https://www.tricountycart.com/cylinder-carts/tc-cy130/ | index,follow |   |   | 58 |   | editor | 2021-03-04 | 2026-03-09T03:17:44-04:00 | 9 |
| https://www.tricountycart.com/cylinder-carts/tc-cy135/ | 200 | text/html | product | TC-CY135 \| 30 x 48 in. Gas Cylinder Cart, 2,000 lb \| Tri-County | 243 | https://www.tricountycart.com/cylinder-carts/tc-cy135/ | index,follow |   |   | 69 |   | editor | 2024-07-19 | 2026-03-09T03:14:51-04:00 | 16 |
| https://www.tricountycart.com/cylinder-carts/tc-cy140/ | 200 | text/html | product | TC-CY140 \| 18 x 30 in. Gas Cylinder Cart, 1,500 lb \| Tri-County | 168 | https://www.tricountycart.com/cylinder-carts/tc-cy140/ | index,follow |   |   | 61 |   | editor | 2021-09-10 | 2026-03-09T03:16:05-04:00 | 11 |
| https://www.tricountycart.com/cylinder-carts/tc-cy145/ | 200 | text/html | product | TC-CY145 \| 18 x 30 in. Gas Cylinder Cart, 1,200 lb \| Tri-County | 203 | https://www.tricountycart.com/cylinder-carts/tc-cy145/ | index,follow |   |   | 67 |   | editor | 2021-12-07 | 2026-03-09T03:11:05-04:00 | 8 |
| https://www.tricountycart.com/dealers/ | 301 |   |   |   |   |   |   |   | https://www.tricountycart.com/find-a-dealer/ |   |   | system |   | 2026-03-09T03:16:56-04:00 | 1 |
| https://www.tricountycart.com/files/tri-county-cart-catalog-2026.pdf | 200 | application/pdf | file | Tri-County Cart Catalog 2026 |   | https://www.tricountycart.com/files/tri-county-cart-catalog-2026.pdf | index,follow |   |   |   |   | editor | 2026-01-15 | 2026-03-09T03:14:54-04:00 | 12 |
| https://www.tricountycart.com/find-a-dealer/ | 200 | text/html | page | Find a Dealer \| Tri-County Cart Works | 513 | https://www.tricountycart.com/find-a-dealer/ | index,follow |   |   | 21 |   | editor | 2023-10-30 | 2026-03-09T03:11:04-04:00 | 121 |
| https://www.tricountycart.com/my-account/ | 200 | text/html | system | My-Account \| Tri-County | 30 | https://www.tricountycart.com/my-account/ | noindex,follow | template |   | 33 |   | system |   | 2026-03-09T03:12:38-04:00 | 139 |
| https://www.tricountycart.com/privacy-policy/ | 200 | text/html | page | Privacy Policy \| Tri-County Cart Works | 176 | https://www.tricountycart.com/privacy-policy/ | index,follow |   |   | 20 |   | editor | 2025-10-17 | 2026-03-09T03:12:36-04:00 | 123 |
| https://www.tricountycart.com/replacement-casters/ | 200 | text/html | category | Replacement Casters \| Tri-County Cart Works | 315 | https://www.tricountycart.com/replacement-casters/ | index,follow |   |   | 25 |   | editor | 2023-10-11 | 2026-03-09T03:16:25-04:00 | 83 |
| https://www.tricountycart.com/replacement-casters/qc-23-0820-pi-r/ | 200 | text/html | product | QC-23-0820-PI-R Replacement Caster \| Tri-County | 139 | https://www.queensgatecaster.com/casters/plate-mount/series-23/qc-23-0820-pi-r/ | index,follow |   |   | 93 | https://www.queensgatecaster.com/casters/plate-mount/series-23/qc-23-0820-pi-r/ | editor | 2025-07-07 | 2026-03-09T03:11:31-04:00 | 8 |
| https://www.tricountycart.com/replacement-casters/qc-25-0520-ph-s/ | 200 | text/html | product | QC-25-0520-PH-S Replacement Caster \| Tri-County | 114 | https://www.queensgatecaster.com/casters/medium-duty/series-25/qc-25-0520-ph-s/ | index,follow |   |   | 93 | https://www.queensgatecaster.com/casters/medium-duty/series-25/qc-25-0520-ph-s/ | editor | 2025-01-28 | 2026-03-09T03:11:24-04:00 | 5 |
| https://www.tricountycart.com/replacement-casters/qc-27-0820-ph-s/ | 200 | text/html | product | QC-27-0820-PH-S Replacement Caster \| Tri-County | 166 | https://www.queensgatecaster.com/casters/medium-duty/series-27/qc-27-0820-ph-s/ | index,follow |   |   | 96 | https://www.queensgatecaster.com/casters/medium-duty/series-27/qc-27-0820-ph-s/ | editor | 2025-10-30 | 2026-03-09T03:12:59-04:00 | 2 |
| https://www.tricountycart.com/replacement-casters/qc-28-0520-po-s/ | 200 | text/html | product | QC-28-0520-PO-S Replacement Caster \| Tri-County | 180 | https://www.queensgatecaster.com/casters/plate-mount/series-28/qc-28-0520-po-s/ | index,follow |   |   | 91 | https://www.queensgatecaster.com/casters/plate-mount/series-28/qc-28-0520-po-s/ | editor | 2021-06-30 | 2026-03-09T03:16:46-04:00 | 8 |
| https://www.tricountycart.com/replacement-casters/qc-29-0820-ny-s/ | 200 | text/html | product | QC-29-0820-NY-S Replacement Caster \| Tri-County | 125 | https://www.queensgatecaster.com/casters/medium-duty/series-29/qc-29-0820-ny-s/ | index,follow |   |   | 97 | https://www.queensgatecaster.com/casters/medium-duty/series-29/qc-29-0820-ny-s/ | editor | 2022-03-23 | 2026-03-09T03:13:45-04:00 | 8 |
| https://www.tricountycart.com/replacement-casters/qc-29-0820-pi-s/ | 200 | text/html | product | QC-29-0820-PI-S Replacement Caster \| Tri-County | 111 | https://www.queensgatecaster.com/casters/medium-duty/series-29/qc-29-0820-pi-s/ | index,follow |   |   | 96 | https://www.queensgatecaster.com/casters/medium-duty/series-29/qc-29-0820-pi-s/ | editor | 2022-05-13 | 2026-03-09T03:16:04-04:00 | 4 |
| https://www.tricountycart.com/replacement-casters/qc-30-0520-ph-s/ | 200 | text/html | product | QC-30-0520-PH-S Replacement Caster \| Tri-County | 175 | https://www.queensgatecaster.com/casters/medium-duty/series-30/qc-30-0520-ph-s/ | index,follow |   |   | 97 | https://www.queensgatecaster.com/casters/medium-duty/series-30/qc-30-0520-ph-s/ | editor | 2024-05-20 | 2026-03-09T03:15:19-04:00 | 8 |
| https://www.tricountycart.com/replacement-casters/qc-45-1025-fs-s/ | 200 | text/html | product | QC-45-1025-FS-S Replacement Caster \| Tri-County | 138 | https://www.queensgatecaster.com/casters/heavy-duty/series-45/qc-45-1025-fs-s/ | index,follow |   |   | 91 | https://www.queensgatecaster.com/casters/heavy-duty/series-45/qc-45-1025-fs-s/ | editor | 2026-01-13 | 2026-03-09T03:13:25-04:00 | 2 |
| https://www.tricountycart.com/replacement-casters/qc-47-0620-pi-s/ | 200 | text/html | product | QC-47-0620-PI-S Replacement Caster \| Tri-County | 157 | https://www.queensgatecaster.com/casters/heavy-duty/series-47/qc-47-0620-pi-s/ | index,follow |   |   | 93 | https://www.queensgatecaster.com/casters/heavy-duty/series-47/qc-47-0620-pi-s/ | editor | 2024-12-20 | 2026-03-09T03:12:23-04:00 | 6 |
| https://www.tricountycart.com/shelf-trucks/ | 200 | text/html | category | Shelf Trucks \| Tri-County Cart Works | 316 | https://www.tricountycart.com/shelf-trucks/ | index,follow |   |   | 38 |   | editor | 2025-11-18 | 2026-03-09T03:15:00-04:00 | 74 |
| https://www.tricountycart.com/shelf-trucks/tc-sh100/ | 200 | text/html | product | TC-SH100 \| 30 x 48 in. Shelf Truck, 1,500 lb \| Tri-County | 228 | https://www.tricountycart.com/shelf-trucks/tc-sh100/ | index,follow |   |   | 75 |   | editor | 2022-04-08 | 2026-03-09T03:19:24-04:00 | 3 |
| https://www.tricountycart.com/shelf-trucks/tc-sh105/ | 200 | text/html | product | TC-SH105 \| 18 x 30 in. Shelf Truck, 1,200 lb \| Tri-County | 310 | https://www.tricountycart.com/shelf-trucks/tc-sh105/ | index,follow |   |   | 70 |   | editor | 2019-08-06 | 2026-03-09T03:19:15-04:00 | 14 |
| https://www.tricountycart.com/shelf-trucks/tc-sh110/ | 200 | text/html | product | TC-SH110 \| 24 x 36 in. Shelf Truck, 1,200 lb \| Tri-County | 199 | https://www.tricountycart.com/shelf-trucks/tc-sh110/ | index,follow |   |   | 74 |   | editor | 2025-06-27 | 2026-03-09T03:14:33-04:00 | 16 |
| https://www.tricountycart.com/shelf-trucks/tc-sh115/ | 200 | text/html | product | TC-SH115 \| 24 x 36 in. Shelf Truck, 3,000 lb \| Tri-County | 277 | https://www.tricountycart.com/shelf-trucks/tc-sh115/ | index,follow |   |   | 63 |   | editor | 2025-04-30 | 2026-03-09T03:14:22-04:00 | 7 |
| https://www.tricountycart.com/shelf-trucks/tc-sh120/ | 200 | text/html | product | TC-SH120 \| 24 x 36 in. Shelf Truck, 2,000 lb \| Tri-County | 314 | https://www.tricountycart.com/shelf-trucks/tc-sh120/ | index,follow |   |   | 75 |   | editor | 2022-08-26 | 2026-03-09T03:14:08-04:00 | 3 |
| https://www.tricountycart.com/shelf-trucks/tc-sh125/ | 200 | text/html | product | TC-SH125 \| 30 x 60 in. Shelf Truck, 3,000 lb \| Tri-County | 165 | https://www.tricountycart.com/shelf-trucks/tc-sh125/ | index,follow |   |   | 59 |   | editor | 2024-08-23 | 2026-03-09T03:16:25-04:00 | 5 |
| https://www.tricountycart.com/shelf-trucks/tc-sh130/ | 200 | text/html | product | TC-SH130 \| 30 x 48 in. Shelf Truck, 3,000 lb \| Tri-County | 271 | https://www.tricountycart.com/shelf-trucks/tc-sh130/ | index,follow |   |   | 59 |   | editor | 2023-06-07 | 2026-03-09T03:17:24-04:00 | 12 |
| https://www.tricountycart.com/shelf-trucks/tc-sh135/ | 200 | text/html | product | TC-SH135 \| 30 x 48 in. Shelf Truck, 2,400 lb \| Tri-County | 340 | https://www.tricountycart.com/shelf-trucks/tc-sh135/ | index,follow |   |   | 60 |   | editor | 2025-12-31 | 2026-03-09T03:16:06-04:00 | 17 |
| https://www.tricountycart.com/shelf-trucks/tc-sh140/ | 200 | text/html | product | TC-SH140 \| 24 x 36 in. Shelf Truck, 2,400 lb \| Tri-County | 268 | https://www.tricountycart.com/shelf-trucks/tc-sh140/ | index,follow |   |   | 77 |   | editor | 2022-10-13 | 2026-03-09T03:11:00-04:00 | 10 |
| https://www.tricountycart.com/shelf-trucks/tc-sh145/ | 200 | text/html | product | TC-SH145 \| 24 x 36 in. Shelf Truck, 3,000 lb \| Tri-County | 298 | https://www.tricountycart.com/shelf-trucks/tc-sh145/ | index,follow |   |   | 66 |   | editor | 2025-02-24 | 2026-03-09T03:17:26-04:00 | 14 |
| https://www.tricountycart.com/shelf-trucks/tc-sh150/ | 200 | text/html | product | TC-SH150 \| 24 x 36 in. Shelf Truck, 2,000 lb \| Tri-County | 222 | https://www.tricountycart.com/shelf-trucks/tc-sh150/ | index,follow |   |   | 76 |   | editor | 2025-08-25 | 2026-03-09T03:13:17-04:00 | 17 |

… (67 more rows in the original file)

## url-export-www-2026-03-13.csv

[Open the file](inputs/url-export-www-2026-03-13.csv) · CSV table, 636 KB

| url | status | content\_type | template | title | word\_count | canonical\_url | meta\_robots | robots\_source | redirect\_url | closest\_match\_pct | closest\_match\_url | source | content\_updated\_at | modified\_at | inlinks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| https://www.queensgatecaster.com/ | 200 | text/html | home | Queensgate Caster &amp; Wheel \| Industrial Casters, Wheels &amp; Carts \| Cincinnati, OH | 612 | https://www.queensgatecaster.com/ | index,follow |   |   | 28 |   | editor | 2026-03-04 | 2026-03-09T02:17:42-04:00 | 2210 |
| https://www.queensgatecaster.com/about/ | 200 | text/html | page | About Queensgate Caster &amp; Wheel \| Queensgate Caster | 260 | https://www.queensgatecaster.com/about/ | index,follow |   |   | 26 |   | editor | 2026-01-27 | 2026-03-09T02:19:01-04:00 | 840 |
| https://www.queensgatecaster.com/accessories/ | 200 | text/html | category | Caster Parts &amp; Accessories \| Queensgate Caster &amp; Wheel | 358 | https://www.queensgatecaster.com/accessories/ | index,follow |   |   | 26 |   | editor | 2026-02-24 | 2026-03-09T02:52:29-04:00 | 1047 |
| https://www.queensgatecaster.com/accessories/axles-bushings/ | 200 | text/html | category | Axles &amp; Bushings \| Queensgate Caster &amp; Wheel | 258 | https://www.queensgatecaster.com/accessories/axles-bushings/ | index,follow |   |   | 45 |   | editor | 2026-02-18 | 2026-03-09T02:05:15-04:00 | 548 |
| https://www.queensgatecaster.com/accessories/axles-bushings/qa-106-ax/ | 200 | text/html | product | QA-106-AX \| Axles &amp; Bushings | 140 | https://www.queensgatecaster.com/accessories/axles-bushings/qa-106-ax/ | index,follow |   |   | 70 |   | editor | 2021-10-15 | 2026-03-09T02:07:07-04:00 | 4 |
| https://www.queensgatecaster.com/accessories/axles-bushings/qa-107-ax/ | 200 | text/html | product | QA-107-AX \| Axles &amp; Bushings | 140 | https://www.queensgatecaster.com/accessories/axles-bushings/qa-107-ax/ | index,follow |   |   | 84 |   | editor | 2022-12-02 | 2026-03-09T02:12:48-04:00 | 7 |
| https://www.queensgatecaster.com/accessories/axles-bushings/qa-112-ax/ | 200 | text/html | product | QA-112-AX \| Axles &amp; Bushings | 179 | https://www.queensgatecaster.com/accessories/axles-bushings/qa-112-ax/ | index,follow |   |   | 78 |   | editor | 2025-08-22 | 2026-03-09T02:35:45-04:00 | 17 |
| https://www.queensgatecaster.com/accessories/axles-bushings/qa-145-ax/ | 200 | text/html | product | QA-145-AX \| Axles &amp; Bushings | 161 | https://www.queensgatecaster.com/accessories/axles-bushings/qa-145-ax/ | index,follow |   |   | 78 |   | editor | 2023-07-31 | 2026-03-09T02:57:43-04:00 | 3 |
| https://www.queensgatecaster.com/accessories/bearings/ | 200 | text/html | category | Wheel Bearings \| Queensgate Caster &amp; Wheel | 361 | https://www.queensgatecaster.com/accessories/bearings/ | index,follow |   |   | 40 |   | editor | 2026-01-23 | 2026-03-09T02:44:51-04:00 | 691 |
| https://www.queensgatecaster.com/accessories/bearings/qa-124-be/ | 200 | text/html | product | QA-124-BE \| Wheel Bearings | 99 | https://www.queensgatecaster.com/accessories/bearings/qa-124-be/ | index,follow |   |   | 66 |   | editor | 2025-10-24 | 2026-03-09T02:41:48-04:00 | 18 |
| https://www.queensgatecaster.com/accessories/bearings/qa-150-be/ | 200 | text/html | product | QA-150-BE \| Wheel Bearings | 159 | https://www.queensgatecaster.com/accessories/bearings/qa-150-be/ | index,follow |   |   | 79 |   | editor | 2022-09-20 | 2026-03-09T02:47:27-04:00 | 7 |
| https://www.queensgatecaster.com/accessories/bearings/qa-154-be/ | 200 | text/html | product | QA-154-BE \| Wheel Bearings | 157 | https://www.queensgatecaster.com/accessories/bearings/qa-154-be/ | index,follow |   |   | 76 |   | editor | 2025-02-21 | 2026-03-09T02:42:03-04:00 | 16 |
| https://www.queensgatecaster.com/accessories/bearings/qa-171-be/ | 200 | text/html | product | QA-171-BE \| Wheel Bearings | 111 | https://www.queensgatecaster.com/accessories/bearings/qa-171-be/ | index,follow |   |   | 67 |   | editor | 2024-03-29 | 2026-03-09T02:30:46-04:00 | 7 |
| https://www.queensgatecaster.com/accessories/brakes/ | 200 | text/html | category | Caster Brakes &amp; Wheel Locks \| Queensgate Caster &amp; Wheel | 188 | https://www.queensgatecaster.com/accessories/brakes/ | index,follow |   |   | 37 |   | editor | 2026-02-20 | 2026-03-09T02:18:03-04:00 | 353 |
| https://www.queensgatecaster.com/accessories/brakes/qa-102-br/ | 200 | text/html | product | QA-102-BR \| Caster Brakes &amp; Wheel Locks | 105 | https://www.queensgatecaster.com/accessories/brakes/qa-102-br/ | index,follow |   |   | 69 |   | editor | 2022-05-27 | 2026-03-09T02:57:43-04:00 | 13 |
| https://www.queensgatecaster.com/accessories/brakes/qa-133-br/ | 200 | text/html | product | QA-133-BR \| Caster Brakes &amp; Wheel Locks | 96 | https://www.queensgatecaster.com/accessories/brakes/qa-133-br/ | index,follow |   |   | 72 |   | editor | 2025-09-19 | 2026-03-09T02:55:38-04:00 | 12 |
| https://www.queensgatecaster.com/accessories/brakes/qa-148-br/ | 200 | text/html | product | QA-148-BR \| Caster Brakes &amp; Wheel Locks | 166 | https://www.queensgatecaster.com/accessories/brakes/qa-148-br/ | index,follow |   |   | 82 |   | editor | 2019-11-08 | 2026-03-09T02:29:29-04:00 | 7 |
| https://www.queensgatecaster.com/accessories/brakes/qa-159-br/ | 200 | text/html | product | QA-159-BR \| Caster Brakes &amp; Wheel Locks | 173 | https://www.queensgatecaster.com/accessories/brakes/qa-159-br/ | index,follow |   |   | 76 |   | editor | 2021-11-08 | 2026-03-09T02:20:02-04:00 | 12 |
| https://www.queensgatecaster.com/accessories/mounting-hardware/ | 200 | text/html | category | Mounting Hardware \| Queensgate Caster &amp; Wheel | 291 | https://www.queensgatecaster.com/accessories/mounting-hardware/ | index,follow |   |   | 26 |   | editor | 2025-12-19 | 2026-03-09T02:20:37-04:00 | 696 |
| https://www.queensgatecaster.com/accessories/mounting-hardware/qa-120-mo/ | 200 | text/html | product | QA-120-MO \| Mounting Hardware | 106 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-120-mo/ | index,follow |   |   | 67 |   | editor | 2023-12-06 | 2026-03-09T02:22:56-04:00 | 11 |
| https://www.queensgatecaster.com/accessories/mounting-hardware/qa-123-mo/ | 200 | text/html | product | QA-123-MO \| Mounting Hardware | 118 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-123-mo/ | index,follow |   |   | 71 |   | editor | 2023-12-22 | 2026-03-09T02:23:59-04:00 | 7 |
| https://www.queensgatecaster.com/accessories/mounting-hardware/qa-130-mo/ | 200 | text/html | product | QA-130-MO \| Mounting Hardware | 127 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-130-mo/ | index,follow |   |   | 81 |   | editor | 2025-11-14 | 2026-03-09T02:55:08-04:00 | 8 |
| https://www.queensgatecaster.com/accessories/mounting-hardware/qa-169-mo/ | 200 | text/html | product | QA-169-MO \| Mounting Hardware | 142 | https://www.queensgatecaster.com/accessories/mounting-hardware/qa-169-mo/ | index,follow |   |   | 71 |   | editor | 2025-11-20 | 2026-03-09T02:17:26-04:00 | 11 |
| https://www.queensgatecaster.com/accessories/stem-sockets/ | 200 | text/html | category | Stem Sockets &amp; Adapters \| Queensgate Caster &amp; Wheel | 389 | https://www.queensgatecaster.com/accessories/stem-sockets/ | index,follow |   |   | 39 |   | editor | 2026-01-23 | 2026-03-09T02:50:39-04:00 | 536 |
| https://www.queensgatecaster.com/accessories/stem-sockets/qa-102-st/ | 200 | text/html | product | QA-102-ST \| Stem Sockets &amp; Adapters | 147 | https://www.queensgatecaster.com/accessories/stem-sockets/qa-102-st/ | index,follow |   |   | 73 |   | editor | 2025-06-19 | 2026-03-09T02:27:15-04:00 | 14 |
| https://www.queensgatecaster.com/accessories/stem-sockets/qa-113-st/ | 200 | text/html | product | QA-113-ST \| Stem Sockets &amp; Adapters | 171 | https://www.queensgatecaster.com/accessories/stem-sockets/qa-113-st/ | index,follow |   |   | 81 |   | editor | 2020-10-29 | 2026-03-09T02:33:36-04:00 | 4 |
| https://www.queensgatecaster.com/accessories/stem-sockets/qa-142-st/ | 200 | text/html | product | QA-142-ST \| Stem Sockets &amp; Adapters | 176 | https://www.queensgatecaster.com/accessories/stem-sockets/qa-142-st/ | index,follow |   |   | 71 |   | editor | 2025-07-18 | 2026-03-09T02:51:24-04:00 | 6 |
| https://www.queensgatecaster.com/accessories/stem-sockets/qa-173-st/ | 200 | text/html | product | QA-173-ST \| Stem Sockets &amp; Adapters | 171 | https://www.queensgatecaster.com/accessories/stem-sockets/qa-173-st/ | index,follow |   |   | 78 |   | editor | 2024-07-23 | 2026-03-09T02:34:05-04:00 | 13 |
| https://www.queensgatecaster.com/accessories/swivel-locks/ | 200 | text/html | category | Swivel Locks \| Queensgate Caster &amp; Wheel | 302 | https://www.queensgatecaster.com/accessories/swivel-locks/ | index,follow |   |   | 20 |   | editor | 2026-03-12 | 2026-03-12T15:46:24-04:00 | 328 |
| https://www.queensgatecaster.com/accessories/swivel-locks/QA-143-SW | 200 | text/html | product | QA-143-SW \| Swivel Locks | 144 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-143-sw/ | index,follow |   |   | 100 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-143-sw/ | editor | 2024-10-14 | 2026-03-09T02:09:18-04:00 | 1 |
| https://www.queensgatecaster.com/accessories/swivel-locks/qa-101-sw/ | 200 | text/html | product | QA-101-SW \| Swivel Locks | 109 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-101-sw/ | index,follow |   |   | 76 |   | editor | 2025-10-31 | 2026-03-09T02:53:40-04:00 | 17 |
| https://www.queensgatecaster.com/accessories/swivel-locks/qa-133-sw/ | 200 | text/html | product | QA-133-SW \| Swivel Locks | 136 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-133-sw/ | index,follow |   |   | 79 |   | editor | 2024-06-28 | 2026-03-09T02:10:55-04:00 | 14 |
| https://www.queensgatecaster.com/accessories/swivel-locks/qa-143-sw/ | 200 | text/html | product | QA-143-SW \| Swivel Locks | 104 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-143-sw/ | index,follow |   |   | 73 |   | editor | 2024-04-19 | 2026-03-09T02:49:41-04:00 | 4 |
| https://www.queensgatecaster.com/accessories/swivel-locks/qa-149-sw/ | 200 | text/html | product | QA-149-SW \| Swivel Locks | 169 | https://www.queensgatecaster.com/accessories/swivel-locks/qa-149-sw/ | index,follow |   |   | 81 |   | editor | 2025-08-08 | 2026-03-09T02:18:10-04:00 | 4 |
| https://www.queensgatecaster.com/accessories/toe-guards/ | 200 | text/html | category | Toe Guards \| Queensgate Caster &amp; Wheel | 274 | https://www.queensgatecaster.com/accessories/toe-guards/ | index,follow |   |   | 39 |   | editor | 2026-01-02 | 2026-03-09T02:33:07-04:00 | 852 |
| https://www.queensgatecaster.com/accessories/toe-guards/qa-149-to/ | 200 | text/html | product | QA-149-TO \| Toe Guards | 141 | https://www.queensgatecaster.com/accessories/toe-guards/qa-149-to/ | index,follow |   |   | 76 |   | editor | 2023-08-18 | 2026-03-09T02:50:10-04:00 | 9 |
| https://www.queensgatecaster.com/accessories/toe-guards/qa-165-to/ | 200 | text/html | product | QA-165-TO \| Toe Guards | 109 | https://www.queensgatecaster.com/accessories/toe-guards/qa-165-to/ | index,follow |   |   | 74 |   | editor | 2025-10-02 | 2026-03-09T02:32:55-04:00 | 7 |
| https://www.queensgatecaster.com/accessories/toe-guards/qa-173-to/ | 200 | text/html | product | QA-173-TO \| Toe Guards | 105 | https://www.queensgatecaster.com/accessories/toe-guards/qa-173-to/ | index,follow |   |   | 81 |   | editor | 2022-06-14 | 2026-03-09T02:05:08-04:00 | 10 |
| https://www.queensgatecaster.com/accessories/toe-guards/qa-179-to/ | 200 | text/html | product | QA-179-TO \| Toe Guards | 100 | https://www.queensgatecaster.com/accessories/toe-guards/qa-179-to/ | index,follow |   |   | 68 |   | editor | 2025-06-20 | 2026-03-09T02:49:11-04:00 | 5 |
| https://www.queensgatecaster.com/account/ | 200 | text/html | system | My Account \| Queensgate Caster | 27 | https://www.queensgatecaster.com/account/ | noindex,nofollow | template |   | 19 |   | system |   | 2026-03-09T02:40:04-04:00 | 1816 |
| https://www.queensgatecaster.com/account/login/ | 200 | text/html | system | Log In \| Queensgate Caster | 63 | https://www.queensgatecaster.com/account/login/ | noindex,nofollow | template |   | 40 |   | system |   | 2026-03-09T02:13:41-04:00 | 1861 |
| https://www.queensgatecaster.com/account/orders/ | 200 | text/html | system | Order History \| Queensgate Caster | 82 | https://www.queensgatecaster.com/account/orders/ | noindex,nofollow | template |   | 40 |   | system |   | 2026-03-09T02:27:56-04:00 | 688 |
| https://www.queensgatecaster.com/account/register/ | 200 | text/html | system | Register \| Queensgate Caster | 43 | https://www.queensgatecaster.com/account/register/ | noindex,nofollow | template |   | 44 |   | system |   | 2026-03-09T02:10:09-04:00 | 589 |
| https://www.queensgatecaster.com/author/admin/ | 200 | text/html | author-archive | Posts by admin \| Queensgate Caster | 184 | https://www.queensgatecaster.com/author/admin/ | noindex,follow | template |   | 39 |   | system |   | 2026-03-09T02:35:15-04:00 | 7 |
| https://www.queensgatecaster.com/author/isabella-johnson/ | 200 | text/html | author-archive | Posts by isabella-johnson \| Queensgate Caster | 85 | https://www.queensgatecaster.com/author/isabella-johnson/ | noindex,follow | template |   | 32 |   | system |   | 2026-03-09T02:35:29-04:00 | 2 |
| https://www.queensgatecaster.com/author/marcus-smith/ | 200 | text/html | author-archive | Posts by marcus-smith \| Queensgate Caster | 344 | https://www.queensgatecaster.com/author/marcus-smith/ | noindex,follow | template |   | 27 |   | system |   | 2026-03-09T02:19:06-04:00 | 2 |
| https://www.queensgatecaster.com/author/riverbend-digital/ | 200 | text/html | author-archive | Posts by riverbend-digital \| Queensgate Caster | 283 | https://www.queensgatecaster.com/author/riverbend-digital/ | noindex,follow | template |   | 19 |   | system |   | 2026-03-09T02:51:45-04:00 | 7 |
| https://www.queensgatecaster.com/become-a-customer/ | 200 | text/html | page | Open an Account \| Queensgate Caster | 287 | https://www.queensgatecaster.com/become-a-customer/ | index,follow |   |   | 36 |   | editor | 2025-12-09 | 2026-03-09T02:33:11-04:00 | 1122 |
| https://www.queensgatecaster.com/brands/ | 200 | text/html | page | Brands We Stock \| Queensgate Caster | 813 | https://www.queensgatecaster.com/brands/ | index,follow |   |   | 43 |   | editor | 2025-07-11 | 2026-03-09T02:46:39-04:00 | 177 |
| https://www.queensgatecaster.com/careers/ | 200 | text/html | page | Careers \| Queensgate Caster | 466 | https://www.queensgatecaster.com/careers/ | index,follow |   |   | 19 |   | editor | 2025-09-30 | 2026-03-09T02:17:41-04:00 | 1034 |
| https://www.queensgatecaster.com/cart/ | 200 | text/html | system | Your Cart \| Queensgate Caster | 74 | https://www.queensgatecaster.com/cart/ | noindex,nofollow | template |   | 24 |   | system |   | 2026-03-09T02:35:48-04:00 | 1234 |
| https://www.queensgatecaster.com/carts/ | 200 | text/html | category | Carts, Dollies &amp; Trucks \| Queensgate Caster &amp; Wheel | 334 | https://www.queensgatecaster.com/carts/ | index,follow |   |   | 45 |   | editor | 2026-02-23 | 2026-03-09T02:31:05-04:00 | 1718 |
| https://www.queensgatecaster.com/carts/dollies/ | 200 | text/html | category | Machinery Dollies \| Queensgate Caster &amp; Wheel | 243 | https://www.queensgatecaster.com/carts/dollies/ | index,follow |   |   | 37 |   | editor | 2026-02-09 | 2026-03-09T02:32:59-04:00 | 217 |
| https://www.queensgatecaster.com/carts/dollies/hl-test-product-2/ | 200 | text/html | product | HL Test Product 2 (\$0.00) | 11 | https://www.queensgatecaster.com/carts/dollies/hl-test-product-2/ | index,follow |   |   | 22 |   | editor | 2026-01-28 | 2026-03-09T02:26:16-04:00 | 0 |
| https://www.queensgatecaster.com/carts/dollies/qt-305/ | 200 | text/html | product | QT-305 \| Machinery Dollies | 188 | https://www.queensgatecaster.com/carts/dollies/qt-305/ | index,follow |   |   | 72 |   | editor | 2023-12-26 | 2026-03-09T02:25:42-04:00 | 16 |
| https://www.queensgatecaster.com/carts/dollies/qt-312/ | 200 | text/html | product | QT-312 \| Machinery Dollies | 176 | https://www.queensgatecaster.com/carts/dollies/qt-312/ | index,follow |   |   | 81 |   | editor | 2024-04-30 | 2026-03-09T02:10:40-04:00 | 13 |
| https://www.queensgatecaster.com/carts/dollies/qt-334/ | 200 | text/html | product | QT-334 \| Machinery Dollies | 183 | https://www.queensgatecaster.com/carts/dollies/qt-334/ | index,follow |   |   | 71 |   | editor | 2021-09-03 | 2026-03-09T02:36:50-04:00 | 4 |
| https://www.queensgatecaster.com/carts/dollies/qt-351/ | 200 | text/html | product | QT-351 \| Machinery Dollies | 243 | https://www.queensgatecaster.com/carts/dollies/qt-351/ | index,follow |   |   | 74 |   | editor | 2022-01-21 | 2026-03-09T02:40:25-04:00 | 7 |
| https://www.queensgatecaster.com/carts/dollies/qt-363/ | 200 | text/html | product | QT-363 \| Machinery Dollies | 257 | https://www.queensgatecaster.com/carts/dollies/qt-363/ | index,follow |   |   | 65 |   | editor | 2024-04-12 | 2026-03-09T02:44:08-04:00 | 12 |

… (1,999 more rows in the original file)

## web-cutover-plan-rev5.docx

[Open the file](inputs/web-cutover-plan-rev5.docx) · Word document, 38 KB

Folake Howard, IT \| Rev 5 \| Friday, March 13, 2026 \| For: Diane, Isabella, Gary, William Martin (Harborline onboarding)

#### 1. What moves and what stays

| **Address**                  | **Today**                        | **After cutover**                                                                                       | **Who runs it**             |
|------------------------------|----------------------------------|---------------------------------------------------------------------------------------------------------|-----------------------------|
| www.queensgatecaster.com     | Old ColdFusion site              | New Harborline site. This is the one main address, https with www. Bare domain and http both 301 to it. | Us / Harborline             |
| shop.queensgatecaster.com    | Old PHP shop                     | Retired. Every page redirects to www.                                                                   | Harborline redirect service |
| www.miamivalleywheel.com     | Static site at Gem City Internet | Retired. Every page redirects to www.                                                                   | Harborline redirect service |
| www.tricountycart.com        | WordPress                        | No change. Tri-County keeps its own site and brand. I can drop files in its root any day.               | Us                          |
| staging.queensgatecaster.com | Build copy of the new site       | Stays up through May for content training.                                                              | Harborline                  |
| portal.queensgatecaster.com  | Invoice portal                   | No change.                                                                                              | Vendor                      |

Tri-County carts appear on both sites. They build them, so their page is the main one and our copy names theirs as the canonical. It goes the other way for the replacement casters they list: those name our page.

#### 2. Dates

| **When**         | **What**                                    | **Notes**                                                                                                                                       |
|------------------|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Wed 3/18, noon   | Cutoff for DNS requests for the 3/19 window | Send me exact records: host, type, value. I paste what I get.                                                                                   |
| Thu 3/19, 6-8 pm | DNS window                                  | queensgatecaster.com and tricountycart.com only                                                                                                 |
| Tue 3/24, 9 pm   | www and shop cut over                       | Special window, only the two CNAME changes already in the zone file. Nothing else gets added that night.                                        |
| Wed 3/25, noon   | Cutoff for DNS requests for the 3/26 window |                                                                                                                                                 |
| Thu 3/26, 6-8 pm | Miami Valley moves                          | Nameservers change from Gem City to ours, the new zone file loads, the redirects switch on, and the Gem City server is shut off the same night. |
| Thu 4/2, 6-8 pm  | Next regular DNS window                     |                                                                                                                                                 |

Anything in the Gem City zone before the 26th has to go through Gary, who needs three business days because Gem City only takes changes by phone. The nameserver change can take up to 48 hours to reach everybody; the old zone has a one-day TTL.

#### 3. Who does what in Harborline

- Isabella: pages, imports, search visibility settings, redirect map uploads.

- Folake: domains, robots.txt boxes, Site root files, staging settings.

- William is on call at Harborline from 8 pm on the 24th until midnight.

#### 4. Redirects

Redirect map v7 is loaded and tested on staging. All 301. The www old catalog and shop tabs go live on the 24th and the MVW tab on the 26th.

#### 5. Old addresses

- Both retired hosts get a robots.txt with Disallow: / from the night they switch. That way the search engines drop the old addresses quickly and people only find the new site.

- The miamivalleywheel.com registration runs out April 30 and I've left auto-renew off. The redirects only need to carry us through April. One less bill. Gary's mail forwards can move to our addresses before then.

- Old www server gets wiped April 10.

#### 6. Load

In February the old shop logged 88,400 requests from Googlebot, and about 61,700 of them were sort and filter combinations of the same list pages. Every one of those is a database call. The new site has the same kind of filters, so please keep the crawlers off sort, per-page, view, load and brake combinations. Harborline bills us for overage above 400,000 requests a month.

#### 7. Open items

| **\#** | **Item**                                                                                                                                                                                                     | **Owner** | **Status** |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|------------|
| 11     | Isabella sees staging pages when she searches our name in Google. A site: search shows about 210 of them. Staging has had Disallow: / in robots.txt since January 9, so these should fall off by themselves. | Folake    | Watching   |
| 12     | Import batch MVW-0227 (the Miami Valley parts, 148 pages) is published but not released. Needs releasing before the 24th so the batch is live with everything else.                                          | Isabella  | Open       |
| 13     | Short names qcwheel.com and queensgatecasters.com already forward to www. Leave alone.                                                                                                                       | Folake    | Closed     |
| 14     | New delivery zones for Columbus have to be entered before the quote form goes live.                                                                                                                          | Marcus    | Open       |
| 15     | robots.txt and sitemap for the new site. Waiting on Ben.                                                                                                                                                     | Ben       | Open       |
