# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo-web-site-before-June-25.docx

[Open the file](output/Memo-web-site-before-June-25.docx) · Word document, 72 KB

**To:** Harold Smith, Yolanda Meyer **From:** Kai King **Date:** June 12, 2026

**The site can be ready for Sale 215, for no new spending.** On May 28 three faults in our own code turned away three bids in every four at the worst of the evening. All three are fixed. In a test with the crowd we expect on June 25, all 297 bids went in, each in about two hundredths of a second. That test was on my machine, so Kevin repeats it on ours on Tuesday, June 16, before we rely on it.

**On Ridgeline:** R2 and R4 would have eased the queue on May 28, but none of the five fixes the fault that threw bids away, and four of them as written break our Terms of Sale. I am doing R1, R4 and R5 another way and not doing R2 or R3. The \$6,800 is not needed.

#### What went wrong on May 28

Between 8:05 and 8:20 PM the site was asked to take 922 bids and failed on **688**. From 8:00 to 8:30 it failed on 1,047 and took 318.

(picture)

*Bids a minute, 8:00 to 8:30 PM, from the application log.*

1.  **Looking cost as much as bidding.** An open lot page asks for the current bid every two seconds. Each time, the server also wrote “this visitor is still here” to disk. It can do only one write at a time, about 100 a second. By 8:15 there were 258 lot pages open, wanting about 129 a second, so a queue built up and answers took 16 seconds.

2.  **Bids gave up instead of waiting.** The site read the lot, then tried to write the bid. If anyone else wrote anything in between, the bid was thrown out. That is why 28 of 70 bids failed between 8:00 and 8:05, before the queue formed. The outbid email was also sent in the middle of recording a bid, and held everyone else up for about a fifth of a second.

3.  **Pages were slow to build, all week.** To show one lot’s price the server read every bid in the database. Every sale list and lot page took about a second before anything was sent.

It eased at about 8:32 because people left. Raising the workers from 4 to 8 did not help (see R3). Confirmed bids were safe, but failed ones were never recorded. In those 15 minutes I count 32 cases, on 20 lots, of someone trying for a lot and never getting a bid in. That is by internet address, so it is approximate. Virginia may want it for the three requests to reopen.

#### What I changed, and the difference

Looking no longer writes to disk, except once a minute at most to keep a bidder signed in. A bid now waits its turn, and its email goes out just after it is recorded. The database has an index, so a price is found at once. Pages use the small pictures we already had, and ask for them straight away.

[TABLE]

**Crowd test:** a copy of the site at Sale 215’s size, on my machine, with the disk slowed to web1’s speed (7.8 thousandths of a second a write, from Kevin’s monitor), for 90 seconds. 452 is the 258 pages of May 28 times 1.75, the rise in approved bidders (1,320 to 2,310) in Steven’s plan. At twice that, 904 pages, it still took all 578 acceptable bids. The old site, put through the same test at May 28’s size, failed 9 of the 18 bids it got round to. **Phone test:** Chrome set to act as a mid-range phone on a fair signal, with stand-in pictures of the right size. The real-phone figures are for ordinary hours; PageGauge has nothing after 8:00 PM on May 28. I expect three real visits in four to see a picture within 2 seconds. That is my estimate; PageGauge will tell us from June 17.

**Two things people will notice.** When the clock runs out, the page says “Closing...” until the server confirms, not “Closed” and then two more minutes. And the dealers’ chime now keeps up in a tab behind others. Before, Chrome let such a tab check only once a minute.

#### Ridgeline’s five items

| **Item**                                            | **Doing it?**   | **Why**                                                                                                                                                                                                                                                                                                                                                                                     |
|-----------------------------------------------------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R1** Shrink every photo, discard the camera files | **Another way** | Photos are 97% of the weight but not of the wait. Of 3.9 seconds on a phone, the picture took about 0.6 to arrive; 1.5 was our server building the page and 1.8 was the page waiting before it asked. Lists now use the small copies we already had (38 KB, not 310). The camera files stay: Terms 5.1 promises them, and QR sheets and consignor emails link to them.                      |
| **R2** Edge Cache on the whole site                 | **No**          | It would show bids up to 60 seconds old; Terms 4.3 allows 5 near closing. It would also keep a page made for one signed-in bidder and show it to the next, maximum included (Terms 4.6). The \$210-a-month plan could be set up to avoid that, but we do not need it and nothing is to be bought before July.                                                                               |
| **R3** 12 workers, not 4                            | **No**          | Kevin went to 8 at 8:12 PM. Disk writes stayed at about 100 a second, and failed bids went from 43% to 82%, though the crowd was growing too. In my test of the old site, 12 workers failed 11 bids of 22. They were all waiting for the same disk.                                                                                                                                         |
| **R4** Refresh the bid every 10 seconds, not 2      | **Another way** | Ten seconds breaks the 5-second promise in Terms 4.3. The page now asks every 2 seconds from 11 minutes before closing, every 10 before that, and every 25 once closed. The saving that matters is that asking no longer writes to disk.                                                                                                                                                    |
| **R5** Let browsers keep files for a year           | **Another way** | Done for our own pages, where a picture’s address now changes when Stephanie re-shoots it. Printed and emailed addresses are checked every time. As Ridgeline wrote it, people who had seen an old picture could go on seeing it for a year, against Terms 5.2 (61 were re-shot last sale), and their one-line change would have switched off security headers the card processor requires. |

#### What I left alone or put off

- **Absentee bids entered in the last three minutes: please decide.** The office tool does not extend the clock or email the bidder who was passed. Terms 4.4 and 4.7 say these bids count like any other. I left it, because it changes how a sale runs. Until you and Virginia decide, the desk should enter them more than three minutes before a lot closes. To change it for this sale I need to know by Monday, June 15.

- **Voided bids and invoices: please have Accounts check.** Voids and absentee bids do not update the price stored for the settlement export. The site shows the right price. I have not seen the export, so check any lot with a voided or absentee bid before invoices go out on June 26.

- **Put off until after the sale:** a bigger server (not needed, and the faster-disk plans cannot arrive before the June 18 freeze); Edge Cache for photos only; and a middle-size picture, because list pictures will look slightly softer on a sharp phone.

- **Unchanged:** 240 lots to a page, closed lots at the end of the list, full-size photos one tap away, and the 30-minute sign-out, which may now come up to a minute early but never late. A tablet left signed in stays signed in until then, so counter staff should still sign people out.

#### What I could not test

- **Our own server.** Mine has one processor and web1 has two. Kevin’s run sheet includes the crowd test on web1, which prints PASS or FAIL. If it fails, he puts the old site back, and Wednesday, June 17 is left to sort it out. The old site should not carry June 25.

- **The web server settings file.** I had no copy of nginx to load it in. Kevin checks it before it takes effect.

- **iPhones, our real photos and chime, and the mail relay.** I had only Chrome and stand-ins. Someone should open a lot on an iPhone on Tuesday evening. The run sheet sends a real test email.

## Run-sheet-June-16.docx

[Open the file](output/Run-sheet-June-16.docx) · Word document, 39 KB

For Kevin Peters, from Kai King. The site is down from step 1 to step 4, about 10 minutes (30 allowed). Stop at the first check that fails and go to **Put it back**.

**Before Tuesday.** mkdir \~/sale215; cd \~/sale215; unzip svac-web-sale215.zip (the zip copied there), then cd svac-web; /srv/venv/bin/python -B -m unittest ends in **OK**. Unzip the old export (8e41c7a) somewhere else and run diff -rq OLD-EXPORT/svac-web /srv/svac-web: only the fonts, the chime and \_\_pycache\_\_ should be listed. Anything else is a hand edit; call me. systemctl cat svac-web should name /etc/systemd/system/svac-web.service; I have assumed that path.

[TABLE]

#### Put it back

Decide by 7:30 PM Tuesday; Wednesday, June 17 is the spare day. No changes from 8:00 AM Thursday, June 18. The old site runs on the changed database, so leave the database alone. I tried this on a copy.

1.  sudo systemctl stop svac-web; sudo systemctl disable --now svac-mail; sudo rm /etc/systemd/system/svac-mail.service

2.  sudo mv /srv/svac-web /srv/svac-web.0616; sudo mv /srv/svac-web.old /srv/svac-web

3.  sudo cp /root/svac.old/svac-web.service /etc/systemd/system/; sudo cp /root/svac.old/svac.conf /etc/nginx/conf.d/

4.  sudo systemctl daemon-reload; sudo systemctl start svac-web; sudo nginx -t && sudo systemctl reload nginx

**It worked if** the step 4 curl says 200 and Sale 214 opens. Use before-0616.db only if the database itself is damaged, and **never after bidding opens on June 18: it would erase bids.**

**On June 25:** leave gunicorn at 4 workers. systemctl is-active svac-mail before 1:00 PM; if outbid emails stop, sudo systemctl restart svac-mail sends what is waiting.

## svac-web-sale215.zip

[Open the file](output/svac-web-sale215.zip) · ZIP archive, 54 KB

```
svac-web/requirements.txt  (49 bytes)
svac-web/deploy/svac-mail.service  (395 bytes)
svac-web/deploy/gunicorn.conf.py  (295 bytes)
svac-web/deploy/nginx.conf  (2,764 bytes)
svac-web/deploy/svac-web.service  (429 bytes)
svac-web/app/main.py  (6,343 bytes)
svac-web/app/sessions.py  (3,141 bytes)
svac-web/app/clock.py  (490 bytes)
svac-web/app/config.py  (1,536 bytes)
svac-web/app/kit.py  (3,802 bytes)
svac-web/app/__init__.py  (104 bytes)
svac-web/app/static/beat.js  (100 bytes)
svac-web/app/static/site.css  (2,586 bytes)
svac-web/app/static/private.js  (547 bytes)
svac-web/app/static/lot.js  (5,353 bytes)
svac-web/app/static/metrics.js  (1,438 bytes)
svac-web/app/static/catalog.js  (640 bytes)
svac-web/app/mailer.py  (4,536 bytes)
svac-web/app/pricing.py  (1,880 bytes)
svac-web/app/bidding.py  (4,072 bytes)
svac-web/app/templates/sale.html  (2,480 bytes)
svac-web/app/templates/home.html  (281 bytes)
svac-web/app/templates/signin.html  (465 bytes)
svac-web/app/templates/lot.html  (3,208 bytes)
svac-web/app/templates/account.html  (551 bytes)
svac-web/app/templates/base.html  (1,106 bytes)
svac-web/app/admin.py  (1,958 bytes)
svac-web/app/catalog.py  (5,336 bytes)
svac-web/app/notify.py  (1,837 bytes)
svac-web/app/db.py  (1,411 bytes)
svac-web/README.md  (2,051 bytes)
svac-web/tests/test_site.py  (2,066 bytes)
svac-web/tests/base.py  (2,843 bytes)
svac-web/tests/__init__.py  (0 bytes)
svac-web/tests/test_closing_night.py  (10,987 bytes)
svac-web/tools/rehearse.py  (11,258 bytes)
svac-web/tools/load_staging.py  (10,376 bytes)
svac-web/tools/bench.py  (1,486 bytes)
svac-web/tools/replace_photo.py  (1,279 bytes)
svac-web/db/migrations/0013_resale_cert.sql  (63 bytes)
svac-web/db/migrations/0016_mail_outbox.sql  (685 bytes)
svac-web/db/migrations/0015_lot_and_session_indexes.sql  (378 bytes)
svac-web/db/migrations/0014_photo_updated_at.sql  (157 bytes)
svac-web/db/schema.sql  (2,462 bytes)
svac-web/CHANGELOG.md  (2,132 bytes)
svac-web/wsgi.py  (1,372 bytes)
```
