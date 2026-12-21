# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## access\_list.xlsx

[Open the file](inputs/access_list.xlsx) · Excel workbook, 6 KB

**Sheet: Access**

| Who | Job | Login | Catalogs, addenda, prices | Lot photos | Full-size originals | Unsorted drop folder | Forms | News, press, newsletter, email pictures | Consignor statements + agreements | W-9s | Site code, logs | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Keith Long | Owner, auctioneer | no login | on website | on website | none | none | on website | on website | none | none | none | Does not want a login |
| Hannah Rojas | Operations | hrojas | on website | on website | none | none | on website | on website | add/change | add/change | none | Backup for Linh |
| Linh Pierce | Consignor accounts | lpierce | on website | on website | none | none | on website | on website | add/change | add/change | none | Uploads statements \~10 days after each sale |
| Dana Lane | Catalog manager | dlane | add/change | add/change | add/change | add/change | add/change | add/change | none | none | none | Sorts the drop folder into sales |
| Jesse Arnold | Photographer | jarnold | on website | add/change | add/change | add/change | on website | on website | none | none | none | Uploads from the laptop, 100+ at a time |
| Thuy Clark | Marketing | tclark | add/change | on website | look/copy only | none | add/change | add/change | none | none | none | Pulls originals for print ads |
| Cheyenne Murray | Web developer (part time) | cmurray | on website | on website | none | none | on website | on website | none | none | add/change | Code goes up through the deploy script, logs are read only |
| Logan Sanders | Web developer | lsanders | on website | on website | none | none | on website | on website | none | none | add/change | Same as Cheyenne |
| Marcus Bryant | Systems | root | all | all | all | all | all | all | all | all | all | Runs the server |

## env.example

[Open the file](inputs/env.example) · EXAMPLE file, 1 KB

```
# kag-site .env.example
APP_ENV=production            # production | staging
APP_URL=https://www.kenduskeagauction.com
DB_DSN=
DB_USER=
DB_PASS=
MAIL_DSN=

# ---------------------------------------------------------------
# Paths. Absolute, no trailing slash. One set for production, one
# for staging.  -- LOGAN to supply, CM 11/13
# ---------------------------------------------------------------

# Public files. nginx serves this folder at /media/
MEDIA_ROOT=

# Where things are under MEDIA_ROOT. The lots and sales tables only
# hold the sale number and the bare file name, so no folder below
# the pattern can be needed to find a file.
#   {year}  4 digits, year of the sale date    {sale}  e.g. 2511
#   {file}  file name exactly as it was on the old site
PHOTO_PATTERN=
SALE_DOC_PATTERN=

# Consignor statements and agreements. Read only to the app, which
# streams them after login. Staging needs its own folder, I will put
# made-up papers in it (as deploy).
#   {consignor}  e.g. C0412    {file}  as above
CONSIGNOR_ROOT=
CONSIGNOR_PATTERN=

# The app writes to all of these. Not shared between the two sites.
CACHE_DIR=                    # templates + routes, safe to delete any time
THUMB_DIR=                    # made on first request, nginx serves it at /thumbs/
SESSION_DIR=
LOG_DIR=
```

## links\_in\_use.csv

[Open the file](inputs/links_in_use.csv) · CSV table, 3 KB

| old\_url | where\_used | hits\_oct\_2026 |
|---|---|---|
| /images/email/logo\_email.png | All newsletter emails since 2021 | 1547 |
| /images/email/header\_2024.jpg | Newsletter emails since 2024 | 620 |
| /sleds | Flyer QR code, Oct 2026 sale | 199 |
| /bidform | Every print ad, back of catalogs | 192 |
| /forms/firearms\_transfer\_info.pdf | Email signature, Dana | 120 |
| /forms/phone\_bid\_request.pdf | Gun club newsletter | 83 |
| /terms | Sign at gallery, print ads | 80 |
| /catalogs/prices/KAG\_2303\_prices.pdf | Railroad historical society page | 73 |
| /catalogs/2511\_catalog\_FINAL\_rev2.pdf | Lighthouse collectors forum | 67 |
| /catalogs/2612\_catalog\_FINAL.pdf | Flyer QR code, Nov 2026 sale | 66 |
| /docs/newsletter/2026\_fall.pdf | Newsletter email | 66 |
| /catalogs/KAG\_2303\_catalog.pdf | Railroad historical society page | 52 |
| /sell | Yellow card mailer, print ads | 52 |
| /forms/absentee\_bid\_form.pdf | Email signature, Dana | 49 |
| /catalogs/Cat2019-03-16.pdf | Google results | 45 |
| /catalogs/Cat2020-03-21.pdf | Google results | 44 |
| /photos/2021/Hampden%20Estate%20-%20extra/0257.jpg | Family genealogy page | 39 |
| /media/2511/2511-0013-2.jpg | Lighthouse collectors forum | 38 |
| /media/2612/2612-0073-1.jpg | Auction listing service | 37 |
| /catalogs/Prices2019-08-24.pdf | Google results | 36 |
| /Photos/Sale\_2303/2303\_0041\_1.jpg | Railroad historical society page | 36 |
| /photos/2021/Hampden%20Estate/0057-3.jpg | Family genealogy page | 36 |
| /catalog/catalog\_1707.pdf | Corinth historical society page | 35 |
| /photos/2022/Canoe%20Collection/0130-2.jpg | Canoe restoration forum | 35 |
| /newsletter/2024\_fall.pdf | Newsletter email, Sept 2024 | 32 |
| /media/2612/2612-0032-1.jpg | Auction listing service | 31 |
| /forms/consignment\_agreement\_blank.pdf | Bidder confirmation email | 30 |
| /Photos/Sale\_2303/2303\_0013\_1.jpg | Railroad historical society page | 29 |
| /images/press/KAG\_fact\_sheet.pdf | Chamber of commerce page | 28 |
| /catalogs/2611\_addendum.pdf | Auction listing service | 27 |
| /media/2511/2511-0106-1.jpg | Lighthouse collectors forum | 26 |
| /catalogs/KAG\_2405\_addendum.pdf | Google results | 26 |
| /media/2612/2612-0027-3.jpg | Auction listing service | 26 |
| /catalogs/2611\_catalog\_FINAL.pdf | Auction listing service | 25 |
| /media/2610/walkthrough.mp4 | Snowmobile club page | 24 |
| /images/press/keith\_long\_headshot.jpg | State auctioneers association page | 23 |
| /Photos/Sale\_2410/2410\_0020\_1.jpg | Snowmobile club page | 23 |
| /catalogs/catalog\_1807.pdf | Google results | 18 |
| /lighthouse | Maine antiques press article, Nov 2025 | 16 |
| /images/auctions/031619/lot225a.jpg | Google Images | 15 |
| /forms/pickup\_and\_shipping.pdf | Auction listing service profile | 15 |
| /catalogs/prices/2511\_prices.pdf | Lighthouse collectors forum | 14 |
| /images/auctions/031619/lot166b.jpg | Google Images | 13 |
| /jpgs/082419/lot68a.jpg | Ship model forum | 9 |
| /images/news/2025/lighthouse-lens-record.jpg | Maine antiques press article, Nov 2025 | 8 |
| /photos/2021/Nautical+Art/0098.jpg | Ship model forum | 7 |
| /photos/2022/Clocks%20&amp;%20Instruments/0053-2.jpg | Clock collectors forum | 7 |
| /images/auctions/032120/lot19.jpg | Collector blog | 6 |
| /photos/2022/Canoe%20Collection/0144-2.jpg | Canoe restoration forum | 6 |
| /photos/2022/Clocks%20&amp;%20Instruments/0038.jpg | Clock collectors forum | 6 |
| /photos/2021/Nautical+Art/0121-2.jpg | Ship model forum | 5 |
| /consignors/agreements/C0655\_agreement.pdf | Linh, emailed to consignor | 4 |
| /consignors/2026/C0362\_stmt\_2609.pdf | Linh, emailed to consignor | 4 |
| /consignors/2026/C0676\_stmt\_2605.pdf | Linh, emailed to consignor | 1 |
| /photos/2023/2305/2305\_0105\_1.jpg | Carvers guild page | 1 |

## marcus\_new\_server.eml

[Open the file](inputs/marcus_new_server.eml) · email, 3 KB

```
From: Marcus Bryant <marcus@kenduskeagauction.com>
To: Logan Sanders <logan@kenduskeagauction.com>
Cc: Hannah Rojas <hannah@kenduskeagauction.com>, Cheyenne Murray <cheyenne@kenduskeagauction.com>
Date: Mon, 16 Nov 2026 16:12:40 -0500
Subject: kag-web1 is up, what you have to work with

Logan,

New box is built and empty. What's on it:

  kag-web1    Debian 12, nginx 1.22, PHP 8.2-FPM, MariaDB 10.11, bash 5.2
  /           40 GB, OS and database. Keep site files off it.
  /srv        60 GB volume, ext4, nothing in it. All yours, lay it out how you like.

The acl package is installed (setfacl/getfacl) if plain owner/group isn't enough.

Accounts and groups, all created already:

  root          me
  deploy        Cheyenne's deploy script logs in as this       group kag-dev
  lsanders      you                                            group kag-dev
  cmurray       Cheyenne                                       group kag-dev
  kagweb        PHP runs the live site as this                 own group only
  kagstage      PHP runs the staging site as this              own group only
  www-data      nginx, both sites                              own group only
  dlane         Dana, SFTP                                     groups kag-photo, kag-docs
  jarnold       Jesse, SFTP                                    group kag-photo
  tclark        Thuy, SFTP                                     group kag-docs
  lpierce       Linh, SFTP                                     group kag-consign
  hrojas        Hannah, SFTP                                   group kag-consign

Each login's primary group is its own name. SFTP umask is 0002. If you need another group, make it in your script.

How I'll use what you give me:

1. I run make_tree.sh as root.
2. I copy files off the old host by move_map.csv, as root. old_path exactly as it is in the listing, new_path as the full path on the new box, blank if it's a drop. If a folder isn't there I create it.
3. I run make_tree.sh again. Everything I copied will be root:root at that point, so the second run has to put owners and permissions right on files as well as folders. It will get run again later on too, with the sites live, so it can't empty or break anything.

nginx: I'm writing the two server blocks (www.kenduskeagauction.com and staging.kenduskeagauction.com). Your redirects.conf gets included inside the live server { } block, so nothing in it that only works at http level. I need three paths per site from you: document root, the folder behind /media/, and the folder behind /thumbs/. nginx's and PHP's own logs stay in /var/log, I rotate those. The site's app log is yours to place.

Backups: restic, every night, all of /srv, with --exclude-caches. So anything that can be rebuilt should have a CACHEDIR.TAG in its folder (first line "Signature: 8a477f597d28d172789f06886806bc55") or we pay to store it.

Space: the old public_html is a bit over 40 GB and nearly all of that is photos, so there is one copy of the photos on this box, not one per site.

The archive folder is mine. root only. There are old database dumps going in there.

File listing off the old host will be in the share tomorrow morning.

Marcus
```

## old\_host\_filelist.txt

[Open the file](inputs/old_host_filelist.txt) · text, 1.1 MB

```
# host: web114  acct: kagauct  Tue Nov 17 08:52:14 EST 2026
# cd ~ && find public_html -type f -printf '%M %s %TY-%Tm-%Td %TH:%TM %p\n'
# mode  bytes  modified  path
-rw-r--r--       1266 2026-01-20 09:42 public_html/.htaccess
-rw-r--r--      10315 2019-02-11 15:05 public_html/auction.php
-rw-r--r--       9127 2023-04-18 15:44 public_html/sitemap.xml
-rw-r--r--        212 2019-01-21 10:47 public_html/php.ini
-rw-r--r--       2087 2023-04-18 10:54 public_html/index.php
-rw-r--r--       4922 2023-04-18 15:02 public_html/consign.php
-rw-r--r--      10514 2019-02-11 16:27 public_html/catalog_request.php
-rw-r--r--         53 2021-03-03 12:46 public_html/google7c41e0d95ab2f613.html
-rw-r--r--       3772 2019-01-21 09:59 public_html/contact.php
-rw-r--r--      13377 2023-04-18 11:41 public_html/upcoming.php
-rw-r--r--      11119 2023-04-18 15:44 public_html/search.php
-rw-r--r--    4925855 2026-11-17 07:48 public_html/error_log
-rw-r--r--      12215 2019-02-11 13:43 public_html/directions.html
-rw-r--r--      13781 2019-02-11 15:51 public_html/about.php
-rw-r--r--       1406 2019-02-11 13:54 public_html/favicon.ico
-rw-r--r--       1904 2019-01-21 08:26 public_html/404.html
-rw-r--r-- 2287554611 2022-08-03 16:42 public_html/public_html_backup_2022-08-03.zip
-rw-r--r--       2766 2019-01-21 09:59 public_html/news.php
-rw-r--r--      11024 2019-02-11 12:30 public_html/results.php
-rw-r--r--         21 2023-04-18 15:34 public_html/info.php
-rw-r--r--   48211907 2023-01-15 09:08 public_html/kagdb_2023-01-15.sql.gz
-rw-r--r--        118 2021-03-03 15:50 public_html/robots.txt
-rw-r--r--      18017 2021-03-03 11:39 public_html/css/lightbox.css
-rw-r--r--      13147 2021-03-03 13:06 public_html/css/print.css
-rw-r--r--       4740 2021-03-03 14:34 public_html/css/style_old.css
-rw-r--r--       3643 2021-03-03 10:20 public_html/css/style.css
-rw-r--r--      23269 2021-03-03 08:54 public_html/css/admin.css
-rw-r--r--         44 2019-01-28 10:06 public_html/consignors/index.html
-rw-r--r--      80923 2023-01-11 14:31 public_html/consignors/2023/C0920_stmt_2301.pdf
-rw-r--r--      82515 2023-08-29 09:43 public_html/consignors/2023/C0644_stmt_2308.pdf
-rw-r--r--      57443 2023-05-30 16:53 public_html/consignors/2023/C0810_stmt_2305.pdf
-rw-r--r--      66448 2023-05-09 12:27 public_html/consignors/2023/C0573_stmt_2304.pdf
-rw-r--r--      69726 2023-06-27 11:29 public_html/consignors/2023/C0184_stmt_2306.pdf
-rw-r--r--      80842 2023-09-26 11:42 public_html/consignors/2023/C0330_stmt_2309.pdf
-rw-r--r--      55235 2023-09-26 14:01 public_html/consignors/2023/C0561_stmt_2309.pdf
-rw-r--r--      94833 2023-02-21 16:09 public_html/consignors/2023/C0244_stmt_2302.pdf
-rw-r--r--      74906 2023-05-30 13:25 public_html/consignors/2023/C0910_stmt_2305.pdf
-rw-r--r--      93079 2023-02-21 17:33 public_html/consignors/2023/C0780_stmt_2302.pdf
-rw-r--r--      42230 2023-12-05 10:39 public_html/consignors/2023/C0644_stmt_2311.pdf
-rw-r--r--      81436 2023-09-26 09:17 public_html/consignors/2023/C0152_stmt_2309.pdf
-rw-r--r--      52033 2023-02-21 08:05 public_html/consignors/2023/C0209_stmt_2302.pdf
-rw-r--r--      60029 2023-02-21 17:09 public_html/consignors/2023/C0928_stmt_2302.pdf
-rw-r--r--      48606 2023-03-28 12:06 public_html/consignors/2023/C0368_stmt_2303.pdf
-rw-r--r--      66621 2023-02-21 12:02 public_html/consignors/2023/C0681_stmt_2302.pdf
-rw-r--r--      48089 2023-08-01 11:08 public_html/consignors/2023/C0615_stmt_2307.pdf
-rw-r--r--      68185 2023-05-30 09:05 public_html/consignors/2023/C0150_stmt_2305.pdf
-rw-r--r--      67164 2023-08-01 17:13 public_html/consignors/2023/C0910_stmt_2307.pdf
-rw-r--r--      82086 2023-06-27 14:16 public_html/consignors/2023/C0644_stmt_2306.pdf
-rw-r--r--      93368 2023-10-24 08:22 public_html/consignors/2023/C0193_stmt_2310.pdf
-rw-r--r--      75918 2023-05-09 13:00 public_html/consignors/2023/C0432_stmt_2304.pdf
-rw-r--r--      89647 2023-08-29 12:15 public_html/consignors/2023/C0280_stmt_2308.pdf
-rw-r--r--      83706 2023-08-01 09:43 public_html/consignors/2023/C0476_stmt_2307.pdf
-rw-r--r--      72439 2023-05-30 15:57 public_html/consignors/2023/C0244_stmt_2305.pdf
-rw-r--r--      68661 2023-12-05 15:09 public_html/consignors/2023/C0403_stmt_2311.pdf
-rw-r--r--      65367 2023-05-09 09:10 public_html/consignors/2023/C0405_stmt_2304.pdf
-rw-r--r--      55628 2023-03-28 08:22 public_html/consignors/2023/C0780_stmt_2303.pdf
-rw-r--r--      96258 2023-09-26 12:21 public_html/consignors/2023/C0782_stmt_2309.pdf
-rw-r--r--      56155 2023-05-30 10:26 public_html/consignors/2023/C0780_stmt_2305.pdf
-rw-r--r--      78814 2023-06-27 09:11 public_html/consignors/2023/C0318_stmt_2306.pdf
-rw-r--r--      43962 2023-09-26 12:02 public_html/consignors/2023/C0239_stmt_2309.pdf
-rw-r--r--      90014 2023-08-29 13:23 public_html/consignors/2023/C0368_stmt_2308.pdf
-rw-r--r--      68900 2023-08-01 16:13 public_html/consignors/2023/C0214_stmt_2307.pdf
-rw-r--r--      59408 2023-02-21 09:49 public_html/consignors/2023/C0722_stmt_2302.pdf
-rw-r--r--      73205 2023-06-27 11:18 public_html/consignors/2023/C0920_stmt_2306.pdf
-rw-r--r--      52138 2023-08-01 08:20 public_html/consignors/2023/C0349_stmt_2307.pdf
-rw-r--r--      58831 2023-12-05 12:04 public_html/consignors/2023/C0383_stmt_2311.pdf
-rw-r--r--      60126 2023-06-27 13:05 public_html/consignors/2023/C0534_stmt_2306.pdf
-rw-r--r--      98885 2023-02-21 11:33 public_html/consignors/2023/C0368_stmt_2302.pdf
-rw-r--r--      89834 2023-05-09 15:06 public_html/consignors/2023/C0296_stmt_2304.pdf
-rw-r--r--      68211 2023-09-26 15:22 public_html/consignors/2023/C0364_stmt_2309.pdf
-rw-r--r--      76951 2023-05-30 17:58 public_html/consignors/2023/C0655_stmt_2305.pdf
-rw-r--r--      60895 2023-10-24 11:48 public_html/consignors/2023/C0782_stmt_2310.pdf
-rw-r--r--      96120 2023-09-26 15:17 public_html/consignors/2023/C0529_stmt_2309.pdf
-rw-r--r--      61345 2023-10-24 12:33 public_html/consignors/2023/C0349_stmt_2310.pdf
-rw-r--r--      78081 2023-09-26 15:13 public_html/consignors/2023/C0743_stmt_2309.pdf
-rw-r--r--      80114 2023-12-05 09:48 public_html/consignors/2023/C0244_stmt_2311.pdf
-rw-r--r--      50175 2023-01-11 12:21 public_html/consignors/2023/C0363_stmt_2301.pdf
-rw-r--r--      79684 2023-01-11 16:41 public_html/consignors/2023/C0784_stmt_2301.pdf
-rw-r--r--      91064 2023-10-24 08:26 public_html/consignors/2023/C0591_stmt_2310.pdf
-rw-r--r--      52013 2023-08-01 10:33 public_html/consignors/2023/C0744_stmt_2307.pdf
-rw-r--r--      75944 2023-10-24 11:15 public_html/consignors/2023/C0362_stmt_2310.pdf
-rw-r--r--      83531 2023-01-11 12:16 public_html/consignors/2023/C0794_stmt_2301.pdf
-rw-r--r--      67803 2023-05-09 15:35 public_html/consignors/2023/C0214_stmt_2304.pdf
-rw-r--r--      56586 2023-03-28 13:43 public_html/consignors/2023/C0534_stmt_2303.pdf
-rw-r--r--      46003 2023-05-30 14:52 public_html/consignors/2023/C0784_stmt_2305.pdf
-rw-r--r--      67006 2023-06-27 14:44 public_html/consignors/2023/C0529_stmt_2306.pdf
-rw-r--r--      89505 2023-08-01 15:48 public_html/consignors/2023/C0881_stmt_2307.pdf
-rw-r--r--      69151 2023-08-01 12:27 public_html/consignors/2023/C0525_stmt_2307.pdf
-rw-r--r--      41616 2023-09-26 08:55 public_html/consignors/2023/C0644_stmt_2309.pdf
-rw-r--r--      69690 2023-01-11 11:11 public_html/consignors/2023/C0482_stmt_2301.pdf
-rw-r--r--      58278 2023-05-30 13:06 public_html/consignors/2023/C0287_stmt_2305.pdf
-rw-r--r--      76216 2023-06-27 08:01 public_html/consignors/2023/C0760_stmt_2306.pdf
-rw-r--r--      87909 2023-05-30 16:23 public_html/consignors/2023/C0853_stmt_2305.pdf
-rw-r--r--      68012 2023-12-05 13:20 public_html/consignors/2023/C0640_stmt_2311.pdf
-rw-r--r--      70940 2023-02-21 16:38 public_html/consignors/2023/C0193_stmt_2302.pdf
-rw-r--r--      44324 2023-08-29 10:14 public_html/consignors/2023/C0132_stmt_2308.pdf
-rw-r--r--      84755 2023-09-26 12:00 public_html/consignors/2023/C0125_stmt_2309.pdf
-rw-r--r--      74769 2023-03-28 12:22 public_html/consignors/2023/C0432_stmt_2303.pdf
-rw-r--r--      92060 2023-05-09 14:29 public_html/consignors/2023/C0588_stmt_2304.pdf
-rw-r--r--      93958 2023-10-24 16:24 public_html/consignors/2023/C0574_stmt_2310.pdf
-rw-r--r--      55420 2023-03-28 13:15 public_html/consignors/2023/C0308_stmt_2303.pdf
-rw-r--r--      96103 2023-08-01 16:57 public_html/consignors/2023/C0196_stmt_2307.pdf
-rw-r--r--      87192 2023-01-11 16:50 public_html/consignors/2023/C0500_stmt_2301.pdf
-rw-r--r--      75865 2023-03-28 15:02 public_html/consignors/2023/C0237_stmt_2303.pdf
-rw-r--r--      92658 2024-02-20 16:33 public_html/consignors/2024/C0186_stmt_2402.pdf
-rw-r--r--      71244 2024-02-20 16:24 public_html/consignors/2024/C0792_stmt_2402.pdf
-rw-r--r--      64143 2024-02-20 12:16 public_html/consignors/2024/C0881_stmt_2402.pdf
-rw-r--r--      45458 2024-10-08 15:03 public_html/consignors/2024/C0760_stmt_2410.pdf
-rw-r--r--      55185 2024-02-20 13:53 public_html/consignors/2024/C0806_stmt_2402.pdf
-rw-r--r--      77315 2024-03-19 12:18 public_html/consignors/2024/C0224_stmt_2403.pdf
-rw-r--r--      78407 2024-12-10 16:02 public_html/consignors/2024/C0380_stmt_2412.pdf
-rw-r--r--      78426 2024-07-30 15:39 public_html/consignors/2024/C0500_stmt_2407.pdf
-rw-r--r--      74602 2024-09-24 09:14 public_html/consignors/2024/C0777_stmt_2409.pdf
-rw-r--r--      94440 2024-04-16 13:16 public_html/consignors/2024/C0280_stmt_2404.pdf
-rw-r--r--      92121 2024-01-11 14:05 public_html/consignors/2024/C0651_stmt_2401.pdf
-rw-r--r--      94741 2024-09-24 17:57 public_html/consignors/2024/C0529_stmt_2409.pdf
-rw-r--r--      85584 2024-01-11 10:16 public_html/consignors/2024/C0899_stmt_2401.pdf
-rw-r--r--      95647 2024-10-29 14:18 public_html/consignors/2024/C0681_stmt_2411.pdf
-rw-r--r--      79299 2024-06-18 15:46 public_html/consignors/2024/C0810_stmt_2406.pdf
-rw-r--r--      67260 2024-12-10 15:49 public_html/consignors/2024/C0364_stmt_2412.pdf
-rw-r--r--      70283 2024-04-16 12:20 public_html/consignors/2024/C0886_stmt_2404.pdf
-rw-r--r--      88874 2024-03-19 09:53 public_html/consignors/2024/C0152_stmt_2403.pdf
-rw-r--r--      39096 2024-03-19 15:07 public_html/consignors/2024/C0651_stmt_2403.pdf
-rw-r--r--      83679 2024-02-20 12:38 public_html/consignors/2024/C0784_stmt_2402.pdf
-rw-r--r--      83763 2024-08-27 12:34 public_html/consignors/2024/C0286_stmt_2408.pdf
-rw-r--r--      39578 2024-12-10 09:10 public_html/consignors/2024/C0308_stmt_2412.pdf
-rw-r--r--      50626 2024-10-08 15:11 public_html/consignors/2024/C0140_stmt_2410.pdf
-rw-r--r--      91673 2024-05-14 17:03 public_html/consignors/2024/C0224_stmt_2405.pdf
-rw-r--r--      44269 2024-03-19 17:13 public_html/consignors/2024/C0797_stmt_2403.pdf
-rw-r--r--      74020 2024-10-08 13:41 public_html/consignors/2024/C0634_stmt_2410.pdf
-rw-r--r--      86562 2024-10-29 08:32 public_html/consignors/2024/C0797_stmt_2411.pdf
-rw-r--r--      62664 2024-05-14 17:30 public_html/consignors/2024/C0665_stmt_2405.pdf
-rw-r--r--      83570 2024-06-18 14:48 public_html/consignors/2024/C0611_stmt_2406.pdf
-rw-r--r--      61287 2024-10-29 14:28 public_html/consignors/2024/C0853_stmt_2411.pdf
-rw-r--r--      54884 2024-06-18 17:42 public_html/consignors/2024/C0210_stmt_2406.pdf
-rw-r--r--      49334 2024-05-14 17:14 public_html/consignors/2024/C0308_stmt_2405.pdf
-rw-r--r--      79754 2024-12-10 14:40 public_html/consignors/2024/C0811_stmt_2412.pdf
-rw-r--r--      47577 2024-02-20 12:07 public_html/consignors/2024/C0490_stmt_2402.pdf
-rw-r--r--      98324 2024-10-08 11:26 public_html/consignors/2024/C0866_stmt_2410.pdf
-rw-r--r--      68696 2024-12-10 10:17 public_html/consignors/2024/C0591_stmt_2412.pdf
-rw-r--r--      63511 2024-04-16 15:26 public_html/consignors/2024/C0797_stmt_2404.pdf
-rw-r--r--      55560 2024-04-16 13:32 public_html/consignors/2024/C0631_stmt_2404.pdf
-rw-r--r--      82329 2024-09-24 08:43 public_html/consignors/2024/C0143_stmt_2409.pdf
-rw-r--r--      98750 2024-09-24 12:34 public_html/consignors/2024/C0534_stmt_2409.pdf
-rw-r--r--      68552 2024-02-20 16:55 public_html/consignors/2024/C0280_stmt_2402.pdf
-rw-r--r--      74004 2024-05-14 09:52 public_html/consignors/2024/C0529_stmt_2405.pdf
-rw-r--r--      56436 2024-10-08 15:49 public_html/consignors/2024/C0125_stmt_2410.pdf
-rw-r--r--      39634 2024-03-19 16:29 public_html/consignors/2024/C0363_stmt_2403.pdf
-rw-r--r--      89346 2024-06-18 11:02 public_html/consignors/2024/C0376_stmt_2406.pdf
-rw-r--r--      86743 2024-08-27 10:35 public_html/consignors/2024/C0450_stmt_2408.pdf
-rw-r--r--      56505 2024-06-18 14:21 public_html/consignors/2024/C0876_stmt_2406.pdf
-rw-r--r--      57465 2024-12-10 13:10 public_html/consignors/2024/C0797_stmt_2412.pdf
-rw-r--r--      40050 2024-07-30 15:39 public_html/consignors/2024/C0881_stmt_2407.pdf
-rw-r--r--      50710 2024-04-16 12:33 public_html/consignors/2024/C0525_stmt_2404.pdf
-rw-r--r--      43621 2024-10-08 09:13 public_html/consignors/2024/C0403_stmt_2410.pdf
-rw-r--r--      83323 2024-09-24 12:15 public_html/consignors/2024/C0746_stmt_2409.pdf
-rw-r--r--      97716 2024-01-11 13:24 public_html/consignors/2024/C0698_stmt_2401.pdf
-rw-r--r--      40540 2024-01-11 15:56 public_html/consignors/2024/C0280_stmt_2401.pdf
-rw-r--r--      97571 2024-05-14 17:50 public_html/consignors/2024/C0574_stmt_2405.pdf
-rw-r--r--      72651 2024-08-27 09:58 public_html/consignors/2024/C0239_stmt_2408.pdf
-rw-r--r--      90755 2024-03-19 11:04 public_html/consignors/2024/C0410_stmt_2403.pdf
-rw-r--r--      68395 2024-10-29 15:40 public_html/consignors/2024/C0476_stmt_2411.pdf
-rw-r--r--      98930 2024-07-30 08:29 public_html/consignors/2024/C0899_stmt_2407.pdf
-rw-r--r--      95256 2024-03-19 16:37 public_html/consignors/2024/C0186_stmt_2403.pdf
-rw-r--r--      41178 2024-01-11 08:17 public_html/consignors/2024/C0794_stmt_2401.pdf
-rw-r--r--      59726 2024-02-20 10:42 public_html/consignors/2024/C0288_stmt_2402.pdf
-rw-r--r--      77895 2024-12-10 15:13 public_html/consignors/2024/C0252_stmt_2412.pdf
-rw-r--r--      97452 2024-04-16 10:17 public_html/consignors/2024/C0562_stmt_2404.pdf
-rw-r--r--      55694 2024-04-16 13:22 public_html/consignors/2024/C0490_stmt_2404.pdf
-rw-r--r--      56122 2024-04-16 12:20 public_html/consignors/2024/C0572_stmt_2404.pdf
-rw-r--r--      38973 2024-08-27 12:29 public_html/consignors/2024/C0806_stmt_2408.pdf
-rw-r--r--      57167 2024-06-18 14:43 public_html/consignors/2024/C0631_stmt_2406.pdf
-rw-r--r--      44475 2024-10-08 12:16 public_html/consignors/2024/C0313_stmt_2410.pdf
-rw-r--r--      91292 2024-08-27 10:44 public_html/consignors/2024/C0125_stmt_2408.pdf
-rw-r--r--      40106 2024-07-30 15:20 public_html/consignors/2024/C0143_stmt_2407.pdf
-rw-r--r--      44216 2024-01-11 09:37 public_html/consignors/2024/C0792_stmt_2401.pdf
-rw-r--r--      54325 2024-01-11 13:03 public_html/consignors/2024/C0920_stmt_2401.pdf
-rw-r--r--      54960 2024-07-30 14:49 public_html/consignors/2024/C0249_stmt_2407.pdf
-rw-r--r--      76759 2024-10-29 17:47 public_html/consignors/2024/C0670_stmt_2411.pdf
-rw-r--r--      69858 2024-10-08 15:43 public_html/consignors/2024/C0637_stmt_2410.pdf
-rw-r--r--      59516 2024-06-18 09:53 public_html/consignors/2024/C0368_stmt_2406.pdf
-rw-r--r--      73876 2024-05-14 17:02 public_html/consignors/2024/C0777_stmt_2405.pdf
-rw-r--r--      85392 2024-03-19 09:22 public_html/consignors/2024/C0147_stmt_2403.pdf
-rw-r--r--      47882 2024-03-19 12:50 public_html/consignors/2024/C0810_stmt_2403.pdf
-rw-r--r--      91877 2024-06-18 17:20 public_html/consignors/2024/C0899_stmt_2406.pdf
-rw-r--r--      76108 2024-07-30 17:52 public_html/consignors/2024/C0746_stmt_2407.pdf
-rw-r--r--      54473 2024-07-30 10:48 public_html/consignors/2024/C0631_stmt_2407.pdf
-rw-r--r--      89218 2024-05-14 08:40 public_html/consignors/2024/C0184_stmt_2405.pdf
-rw-r--r--     264093 2019-01-14 16:14 public_html/consignors/agreements/C0792_agreement.pdf
-rw-r--r--     427349 2021-02-07 15:12 public_html/consignors/agreements/C0125_agreement.pdf
-rw-r--r--     419791 2019-08-03 09:01 public_html/consignors/agreements/C0380_agreement.pdf
-rw-r--r--     401873 2018-11-04 09:00 public_html/consignors/agreements/C0620_agreement.pdf
-rw-r--r--     365647 2019-10-26 10:13 public_html/consignors/agreements/C0310_agreement.pdf
-rw-r--r--     221346 2020-06-20 11:50 public_html/consignors/agreements/C0574_agreement.pdf
-rw-r--r--     224721 2026-01-24 09:17 public_html/consignors/agreements/C0781_agreement.pdf
-rw-r--r--     268834 2021-11-19 14:13 public_html/consignors/agreements/C0920_agreement.pdf
-rw-r--r--     297314 2022-06-21 10:35 public_html/consignors/agreements/C0724_agreement.pdf
-rw-r--r--     232108 2020-12-29 16:48 public_html/consignors/agreements/C0214_agreement.pdf
-rw-r--r--     323169 2019-06-04 09:52 public_html/consignors/agreements/C0809_agreement.pdf
-rw-r--r--     179780 2019-02-13 09:59 public_html/consignors/agreements/C0874_agreement.pdf
-rw-r--r--     228327 2019-05-07 13:24 public_html/consignors/agreements/C0132_agreement.pdf
-rw-r--r--     290833 2020-06-13 16:41 public_html/consignors/agreements/C0308_agreement.pdf
-rw-r--r--     370158 2018-12-11 09:19 public_html/consignors/agreements/C0288_agreement.pdf
-rw-r--r--     389583 2019-10-29 15:46 public_html/consignors/agreements/C0853_agreement.pdf
-rw-r--r--     267575 2018-12-26 11:48 public_html/consignors/agreements/C0631_agreement.pdf
-rw-r--r--     380478 2019-11-16 11:07 public_html/consignors/agreements/C0313_agreement.pdf
-rw-r--r--     331038 2020-11-07 09:07 public_html/consignors/agreements/C0881_agreement.pdf
-rw-r--r--     277458 2019-01-21 13:34 public_html/consignors/agreements/C0119_agreement.pdf
-rw-r--r--     234713 2019-06-04 09:54 public_html/consignors/agreements/C0515_agreement.pdf
-rw-r--r--     412333 2019-02-07 15:22 public_html/consignors/agreements/C0295_agreement.pdf
-rw-r--r--     281002 2019-03-22 14:15 public_html/consignors/agreements/C0240_agreement.pdf
-rw-r--r--     308865 2021-04-01 12:57 public_html/consignors/agreements/C0655_agreement.pdf
-rw-r--r--     229622 2019-04-30 11:59 public_html/consignors/agreements/C0696_agreement.pdf
-rw-r--r--     419994 2019-06-13 12:12 public_html/consignors/agreements/C0280_agreement.pdf
-rw-r--r--     241280 2019-01-24 12:31 public_html/consignors/agreements/C0806_agreement.pdf
-rw-r--r--     318475 2018-11-24 15:35 public_html/consignors/agreements/C0186_agreement.pdf
-rw-r--r--     200560 2019-02-13 10:48 public_html/consignors/agreements/C0525_agreement.pdf
-rw-r--r--     284785 2021-10-02 10:40 public_html/consignors/agreements/C0147_agreement.pdf
-rw-r--r--     318864 2019-04-02 15:08 public_html/consignors/agreements/C0573_agreement.pdf
-rw-r--r--     402815 2019-02-10 10:11 public_html/consignors/agreements/C0482_agreement.pdf
-rw-r--r--     246319 2019-02-14 09:28 public_html/consignors/agreements/C0122_agreement.pdf
-rw-r--r--     392144 2019-03-09 15:39 public_html/consignors/agreements/C0698_agreement.pdf
-rw-r--r--     333734 2020-08-18 13:09 public_html/consignors/agreements/C0282_agreement.pdf
-rw-r--r--     386675 2020-06-12 15:36 public_html/consignors/agreements/C0231_agreement.pdf
-rw-r--r--     204001 2019-05-12 12:35 public_html/consignors/agreements/C0797_agreement.pdf
-rw-r--r--     202750 2018-11-28 10:05 public_html/consignors/agreements/C0362_agreement.pdf
-rw-r--r--     243898 2018-12-20 15:31 public_html/consignors/agreements/C0899_agreement.pdf
-rw-r--r--     382663 2021-05-02 12:09 public_html/consignors/agreements/C0363_agreement.pdf
-rw-r--r--     376214 2022-04-24 10:56 public_html/consignors/agreements/C0263_agreement.pdf
-rw-r--r--     299641 2018-12-12 13:00 public_html/consignors/agreements/C0744_agreement.pdf
-rw-r--r--     241151 2019-07-06 09:36 public_html/consignors/agreements/C0866_agreement.pdf

… (the rest is in the original file)
```

## old\_htaccess.txt

[Open the file](inputs/old_htaccess.txt) · text, 1 KB

```
# public_html/.htaccess  (copied off old host 11/17/26)
Options -Indexes
AddHandler application/x-httpd-php56 .php
ErrorDocument 404 /404.html

RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://www.kenduskeagauction.com/$1 [R=301,L]
RewriteCond %{HTTP_HOST} ^kenduskeagauction\.com$ [NC]
RewriteRule ^(.*)$ https://www.kenduskeagauction.com/$1 [R=301,L]

# --- pages
Redirect 301 /index.html /index.php
Redirect 301 /upcoming.html /upcoming.php
Redirect 301 /results.html /results.php

# --- 2019 site: photos used to be in /jpgs, catalogs in /catalog
Redirect 301 /jpgs/ /images/auctions/
Redirect 301 /catalog/ /catalogs/

# --- short ones for print ads and the sign at the gallery
Redirect 301 /bidform /forms/absentee_bid_form.pdf
Redirect 301 /terms /forms/buyer_terms_2026.pdf
Redirect 301 /sell /forms/how_to_consign.pdf
Redirect 301 /lighthouse /catalogs/2511_catalog_FINAL_rev2.pdf
Redirect 301 /sleds /catalogs/2610_catalog_FINAL.pdf

# --- when photos moved to Photos/Sale_ , March 2023
RedirectMatch 301 ^/photos/2023/(\d{4})/(.*)$ /Photos/Sale_$1/$2

# --- Thuy, newsletter links went out wrong, 9/9/24
Redirect 301 /newsletter/ /docs/newsletter/

<FilesMatch "\.(jpg|jpeg|png|gif|pdf)$">
  Header set Cache-Control "max-age=604800"
</FilesMatch>
<Files "php.ini">
  Deny from all
</Files>
```

## repo\_tree\_and\_deploy.txt

[Open the file](inputs/repo_tree_and_deploy.txt) · text, 2 KB

```
$ git -C kag-site log -1 --format='%h %ad %an' --date=short
e41b7d2 2026-11-13 Cheyenne Murray

$ tree -a -L 3 --dirsfirst -I .git kag-site
kag-site
├── bin
│   ├── console
│   └── deploy.sh
├── config
│   ├── app.php
│   ├── routes.php
│   └── services.php
├── db
│   └── migrations
├── public
│   ├── assets
│   │   ├── css
│   │   ├── img
│   │   └── js
│   ├── favicon.ico
│   ├── google7c41e0d95ab2f613.html
│   ├── index.php
│   └── robots.txt
├── src
│   ├── Controller
│   ├── Media
│   ├── Model
│   └── Portal
├── templates
│   ├── auctions
│   ├── consign
│   ├── news
│   ├── portal
│   └── layout.twig
├── tests
├── vendor
├── .env.example
├── .gitignore
├── composer.json
├── composer.lock
└── README.md

22 directories, 15 files


---- from README.md, "Deploying" ----

    bin/deploy.sh production | staging

Runs from a dev machine and logs in as `deploy`. Both sites are the same code,
each with its own DEPLOY_PATH. What it does in DEPLOY_PATH:

  1. rsyncs the checkout to  releases/<YYYYMMDDHHMMSS>/
  2. links  releases/<stamp>/.env  ->  shared/.env
  3. repoints the  current  symlink at the new release
  4. deletes all but the newest 5 releases

It does not create releases/ or shared/. They have to exist and `deploy` has to
be able to write in DEPLOY_PATH. `current` does not exist until the first deploy.
The web root is  current/public.

Nothing uploaded, generated or logged goes inside a release. All of that is
found through the paths in .env. The app never writes to MEDIA_ROOT or
CONSIGNOR_ROOT.
```

## sale\_register.xlsx

[Open the file](inputs/sale_register.xlsx) · Excel workbook, 9 KB

**Sheet: Sales**

| Sale no | Sale date | Title | Location | Status | Notes |
|---|---|---|---|---|---|
| 1701 | 2017-01-02 | New Year's Antiques &amp; Fine Art | Gallery, Hammond St | held |   |
| 1702 | 2017-02-18 | Coins, Stamps &amp; Paper | Gallery, Hammond St | held |   |
| 1703 | 2017-03-25 | Orono Professor's Library &amp; Estate | Gallery, Hammond St | held |   |
| 1704 | 2017-05-06 | Spring Farm &amp; Heavy Equipment | Leased field, Hermon | held |   |
| 1705 | 2017-06-10 | Contents of a Castine Cottage | On site, Castine | held |   |
| 1706 | 2017-07-22 | Summer Americana | Gallery, Hammond St | held |   |
| 1707 | 2017-09-09 | Corinth Dairy Farm Dispersal | On site, Corinth | held |   |
| 1708 | 2017-10-14 | Fall Sporting &amp; Firearms | Gallery, Hammond St | held |   |
| 1709 | 2017-11-25 | Jewelry &amp; Silver | Gallery, Hammond St | held |   |
| 1801 | 2018-01-01 | New Year's Day Antiques &amp; Fine Art | Gallery, Hammond St | held |   |
| 1802 | 2018-02-17 | Coins &amp; Currency | Gallery, Hammond St | held |   |
| 1803 | 2018-03-17 | Brewer Machine Shop Liquidation | On site, Brewer | held |   |
| 1804 | 2018-04-28 | Spring Farm &amp; Heavy Equipment | Leased field, Hermon | held |   |
| 1805 | 2018-06-02 | Tools of a Boatbuilder | Gallery, Hammond St | held |   |
| 1806 | 2018-07-14 | Summer Americana | Gallery, Hammond St | held |   |
| 1807 | 2018-08-18 | Nautical &amp; Maine Art | Gallery, Hammond St | held |   |
| 1808 | 2018-09-22 | Dexter Mill Contents | On site, Dexter | held |   |
| 1809 | 2018-10-20 | Fall Sporting &amp; Firearms | Gallery, Hammond St | held |   |
| 1810 | 2018-12-01 | Jewelry, Watches &amp; Silver | Gallery, Hammond St | held |   |
| 1901 | 2019-01-01 | New Year's Day Antiques &amp; Fine Art | Gallery, Hammond St | held |   |
| 1902 | 2019-02-09 | Coins &amp; Currency | Gallery, Hammond St | held |   |
| 1903 | 2019-03-16 | Estate of a Bangor Physician | Gallery, Hammond St | held |   |
| 1904 | 2019-04-13 | Books, Maps &amp; Ephemera | Gallery, Hammond St | held |   |
| 1905 | 2019-05-04 | Spring Farm &amp; Heavy Equipment | Leased field, Hermon | held |   |
| 1906 | 2019-06-15 | Bucksport Captain's House | On site, Bucksport | held |   |
| 1907 | 2019-07-20 | Summer Americana | Gallery, Hammond St | held |   |
| 1908 | 2019-08-24 | Nautical &amp; Maine Art | Gallery, Hammond St | held |   |
| 1909 | 2019-09-21 | Newport Garage &amp; Collector Cars | On site, Newport | held |   |
| 1910 | 2019-10-12 | Fall Sporting &amp; Firearms | Gallery, Hammond St | held | 2 days, 10/12-10/13 |
| 1911 | 2019-11-30 | Jewelry, Watches &amp; Silver | Gallery, Hammond St | held |   |
| 2001 | 2020-01-01 | New Year's Day Antiques &amp; Fine Art | Gallery, Hammond St | held |   |
| 2002 | 2020-02-15 | Coins &amp; Currency | Gallery, Hammond St | held |   |
| 2003 | 2020-07-18 | Estate of a Veazie Collector | Gallery, Hammond St | held | postponed from 3/21/20 (covid) |
| 2004 | 2020-05-02 | Spring Farm &amp; Heavy Equipment | Leased field, Hermon | CANCELLED | covid, equipment rolled to 2006 |
| 2005 | 2020-08-22 | Nautical &amp; Maine Art | Gallery, Hammond St | held | online only |
| 2006 | 2020-09-19 | Fall Farm &amp; Heavy Equipment | Leased field, Hermon | held |   |
| 2007 | 2020-10-17 | Fall Sporting &amp; Firearms | Gallery, Hammond St | held | limited seating |
| 2008 | 2020-11-28 | Jewelry, Watches &amp; Silver | Gallery, Hammond St | held | online only |
| 2101 | 2021-01-01 | New Year's Day Antiques &amp; Fine Art | Gallery, Hammond St | held |   |
| 2102 | 2021-02-20 | Coins &amp; Currency | Gallery, Hammond St | held | online only |
| 2103 | 2021-03-27 | Contents of a Hampden Estate | On site, Hampden | held |   |
| 2104 | 2021-05-01 | Spring Farm &amp; Heavy Equipment | Leased field, Hermon | held |   |
| 2105 | 2021-06-12 | Moosehead Sporting Camp | On site, Greenville | held |   |
| 2106 | 2021-07-17 | Summer Americana | Gallery, Hammond St | held |   |
| 2107 | 2021-08-21 | Nautical &amp; Maine Art | Gallery, Hammond St | held |   |
| 2108 | 2021-09-18 | Brewer Tool &amp; Supply Liquidation | On site, Brewer | held |   |
| 2109 | 2021-10-16 | Fall Sporting &amp; Firearms | Gallery, Hammond St | held |   |
| 2110 | 2021-11-27 | Jewelry, Watches &amp; Silver | Gallery, Hammond St | held |   |
| 2201 | 2022-01-01 | New Year's Day Antiques &amp; Fine Art | Gallery, Hammond St | held |   |
| 2202 | 2022-02-12 | Coins &amp; Currency | Gallery, Hammond St | held |   |
| 2203 | 2022-03-19 | Clocks &amp; Musical Instruments | Gallery, Hammond St | held |   |
| 2204 | 2022-04-30 | Spring Farm &amp; Heavy Equipment | Leased field, Hermon | held |   |
| 2205 | 2022-05-21 | Ellsworth Restaurant Liquidation | On site, Ellsworth | held |   |
| 2206 | 2022-06-25 | Contents of a Dover-Foxcroft Farmhouse | On site, Dover-Foxcroft | held |   |
| 2207 | 2022-07-23 | Summer Americana | Gallery, Hammond St | held |   |
| 2208 | 2022-08-20 | Nautical &amp; Maine Art | Gallery, Hammond St | held |   |
| 2209 | 2022-09-24 | Old Town Canoe Collection | Gallery, Hammond St | held |   |
| 2210 | 2022-10-15 | Fall Sporting &amp; Firearms | Gallery, Hammond St | held |   |
| 2211 | 2022-11-26 | Jewelry, Watches &amp; Silver | Gallery, Hammond St | held |   |

… (51 more rows in the original file)
