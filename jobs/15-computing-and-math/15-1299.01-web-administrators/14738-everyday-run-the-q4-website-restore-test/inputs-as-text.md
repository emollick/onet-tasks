# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WEB-RP-03 Restore test plan rev 4.docx

[Open the file](inputs/WEB-RP-03%20Restore%20test%20plan%20rev%204.docx) · Word document, 39 KB

| **Document** | WEB-RP-03                         | **Revision** | 4, September 14, 2026                   |
|--------------|-----------------------------------|--------------|-----------------------------------------|
| **Site**     | ptweb, www.penhallowtasker.com    | **Server**   | web01                                   |
| **Owner**    | Clyde Morrison, Web Administrator | **Approved** | Lorraine Mensah, Director of Operations |

#### 1. Why and when

We restore the website from an offsite backup set once a quarter, and again after any change of server, to prove that the set is whole and that we can get a working site out of it in the time we have promised. The test is of the backup and of restore.py together.

#### 2. What is covered

Covered: everything the site needs that lives on web01, namely the site files, the databases and the condition reports.

Not covered: lot photographs, which are in object storage with their own versioning; the saleroom system; the TLS certificate, which is issued again on a new server.

#### 3. What we have promised

| **Measure**           | **Target**                                                  |
|-----------------------|-------------------------------------------------------------|
| Data loss (RPO)       | No more than 24 hours                                       |
| Time to restore (RTO) | Site back within 4 hours of the decision to rebuild         |
| Sets kept offsite     | 14 daily, 8 weekly (Sundays), 12 monthly (1st of the month) |

Monthly sets from before the move to web01 on June 8, 2026 have names starting ptsite_full\_. They count towards the twelve.

#### 4. Before you start

Work on your own computer with Python 3.12 or later, never on web01. Use the most recent nightly set. Nothing needs installing: the site and the scripts use the standard library only. Keep the test copy on 127.0.0.1, and leave out --live so that the copy runs in test mode with mail off.

#### 5. Steps

1\. Note the start time. Unpack the outer .tar into a folder of its own and check every file against manifest.sha256.

2\. Run the restore into an empty folder.

> python3 restore.py ptweb-YYYYMMDD-0200.tar ptweb-test

3\. Check the restored databases: integrity and row counts.

4\. Check the restored files against job.log, and the condition reports against the catalogue.

5\. Start the copy and go through the addresses in the live checks file.

> python3 ptweb-test/app/manage.py runserver 8080

6\. Note the end time.

7\. Check the offsite listing, then work out data loss and time to restore.

#### 6. Checks

| **Check** | **What we look at** | **Passes when**                                                                                                                                                            |
|-----------|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1        | Backup set          | Every file named in manifest.sha256 is in the set and its checksum matches                                                                                                 |
| C2        | Databases load      | Every database dump in the set has been loaded into data/, and PRAGMA integrity_check returns ok for each                                                                  |
| C3        | Row counts          | Every table has the number of rows in counts.csv. Tables whose data is skipped on purpose (see backup.ini) should be there with no rows                                    |
| C4        | Site files          | Each folder has the number of files given in job.log                                                                                                                       |
| C5        | Condition reports   | Every report in the condition_reports table is in the restored copy                                                                                                        |
| C6        | Site answers        | Every address in the live checks file gives the same status and content type as the live site, and the page contains the look_for text where there is any                  |
| C7        | Sets kept           | The offsite listing shows the sets promised in section 3, with no gaps                                                                                                     |
| C8        | Data loss           | No more than 24 hours, for each kind of content in section 2. Take the loss as 5:00 pm on the day of the set and measure back to the time of the copy in the set (job.log) |
| C9        | Time to restore     | Run time plus the standing allowances in section 7 is no more than 4 hours                                                                                                 |

#### 7. Standing allowances

These parts of a real rebuild are not repeated each quarter. Add them to the run time, which is steps 1 to 6 of the clean run.

| **Part**                             | **Minutes** |
|--------------------------------------|-------------|
| New virtual server                   | 45          |
| Packages, web server and certificate | 40          |
| Fetch the set from offsite storage   | 5           |
| DNS change to take effect            | 20          |
| Total                                | 110         |

#### 8. When something does not pass

Record what the first run did, before changing anything. Find the cause and correct the script or the configuration. Then run steps 1 to 6 again in a new empty folder and record the second result beside the first. If the check still cannot pass with this set, leave it open and say what will close it.

restore.py, backup.py and backup.ini live in /srv/scripts on web01. Ryan King installs changed copies, normally the same day if he has them by 4:00 pm.

| **Overall result**    | **When**                                                     |
|-----------------------|--------------------------------------------------------------|
| Pass                  | Every check passed on the first run                          |
| Pass after correction | Every check passes by the end, some only on the second run   |
| Fail                  | Any check is still open at the end. Test again within 7 days |

#### 9. Record

Complete form WEB-RP-03F and send it to Lorraine Mensah for signature. Records are kept for three years and our insurer may ask to see them.

## WEB-RP-03F Restore test record (blank).docx

[Open the file](inputs/WEB-RP-03F%20Restore%20test%20record%20%28blank%29.docx) · Word document, 38 KB

| **Quarter**                      |     | **Date of test**        |     |
|----------------------------------|-----|-------------------------|-----|
| **Backup set used**              |     | **Tested by**           |     |
| **Tested on (computer, Python)** |     | **Plan revision**       |     |
| **Overall result**               |     | **Retest by (if Fail)** |     |

#### Checks

| **Check** |                   | **First run: what was found** | **Result** | **Second run: what was found** | **Result** |
|-----------|-------------------|-------------------------------|------------|--------------------------------|------------|
| C1        | Backup set        |                               |            |                                |            |
| C2        | Databases load    |                               |            |                                |            |
| C3        | Row counts        |                               |            |                                |            |
| C4        | Site files        |                               |            |                                |            |
| C5        | Condition reports |                               |            |                                |            |
| C6        | Site answers      |                               |            |                                |            |
| C7        | Sets kept         |                               |            |                                |            |
| C8        | Data loss         |                               |            |                                |            |
| C9        | Time to restore   |                               |            |                                |            |

#### Times

|                                            | **Start** | **End** | **Minutes** |
|--------------------------------------------|-----------|---------|-------------|
| First run                                  |           |         |             |
| Second run                                 |           |         |             |
| Standing allowances (plan section 7)       |           |         |             |
| Time to restore, clean run plus allowances |           |         |             |

#### Problems found

| **No.** | **Check** | **What happened** | **Cause** | **What was changed** | **Open or closed** | **Still to do, who, by when** |
|---------|-----------|-------------------|-----------|----------------------|--------------------|-------------------------------|
| 1       |           |                   |           |                      |                    |                               |
| 2       |           |                   |           |                      |                    |                               |
| 3       |           |                   |           |                      |                    |                               |
| 4       |           |                   |           |                      |                    |                               |

#### Changes needed to the plan or other documents

| **Changes** |     |
|-------------|-----|

#### Sign-off

|             | **Name**                                | **Signature** | **Date** |
|-------------|-----------------------------------------|---------------|----------|
| Tested by   |                                         |               |          |
| Reviewed by | Lorraine Mensah, Director of Operations |               |          |

## WEB-RP-03F Restore test record 2026-Q3.pdf

[Open the file](inputs/WEB-RP-03F%20Restore%20test%20record%202026-Q3.pdf) · PDF, 78 KB

```
--- page 1 of 2 ---
Website restore test record
Quarter
Q3 2026
Date of test
Thursday, September 10, 2026
Backup set used
ptweb-20260910-0200.tar
Tested by
Clyde Morrison
Tested on (computer, Python)
Office laptop PT-L14, Python 3.12.4
Plan revision
3
Overall result
Pass
Retest by (if Fail)
Checks
Check
First run: what was found
Result
Second run: what was found
Result
C1
Backup set
3 of 3 files match
Pass
—
—
C2
Databases load
One dump, loaded. integrity_check ok
Pass
—
—
C3
Row counts
14 of 14 tables match. web_sessions empty as intended
Pass
—
—
C4
Site files
All five folders match job.log
Pass
—
—
C5
Condition reports
101 listed, 101 present in static/reports
Pass
—
—
C6
Site answers
15 of 15 addresses match
Pass
—
—
C7
Sets kept
14 daily, 8 weekly, 12 monthly. No gaps
Pass
—
—
C8
Data loss
Set taken 2:00 am, loss at 5:00 pm: 15 hours
Pass
—
—
C9
Time to restore
2 h 24 min
Pass
—
—
Penhallow & Tasker Auctioneers   WEB-RP-03F

--- page 2 of 2 ---
Times
Start
End
Minutes
First run
9:22 am
9:56 am
34
Second run
—
—
—
Standing allowances (plan section 7)
110
Time to restore, clean run plus allowances
144
Problems found
No.
Check
What happened
Cause
What was changed
Open or 
closed
Still to do, who, by when
1
—
The test copy sent two test messages 
to the bids office when it started
Mail settings are restored as they are 
on the live site
Nothing in this test
Open
restore.py to switch mail off 
in test copies. Clyde 
Morrison, by September 18
Changes needed to the plan or other documents
Changes
Plan section 4: say that test copies run with mail off.
Sign-off
Name
Signature
Date
Tested by
Clyde Morrison, Web Administrator
C. Morrison
Sep 10, 2026
Reviewed by
Lorraine Mensah, Director of Operations
L. Mensah
Sep 11, 2026
Penhallow & Tasker Auctioneers   WEB-RP-03F
```

## live-checks-2026-12-11.csv

[Open the file](inputs/live-checks-2026-12-11.csv) · CSV table, 1 KB

| checked\_at | path | status | content\_type | look\_for |
|---|---|---|---|---|
| 2026-12-11 06:00:02 | /healthz | 200 | application/json | ok |
| 2026-12-11 06:00:03 | / | 200 | text/html | Holiday Gallery Auction |
| 2026-12-11 06:00:04 | /sales/ | 200 | text/html | 24 sales listed |
| 2026-12-11 06:00:05 | /sales/431/ | 200 | text/html | 115 lots |
| 2026-12-11 06:00:06 | /sales/432/ | 200 | text/html | 61 lots |
| 2026-12-11 06:00:07 | /lots/431-76/ | 200 | text/html | Condition report (PDF) |
| 2026-12-11 06:00:08 | /results/430/ | 200 | text/html | Hammer total \$210,315 |
| 2026-12-11 06:00:09 | /search?q=windsor | 200 | text/html | 70 lots found |
| 2026-12-11 06:00:10 | /search?q=tall+case+clock | 200 | text/html | 23 lots found |
| 2026-12-11 06:00:11 | /search?q=tiffany+sterling | 200 | text/html | 19 lots found |
| 2026-12-11 06:00:12 | /register/431/ | 200 | text/html | Registration closes 5:00 pm, Tuesday, December 15 |
| 2026-12-11 06:00:13 | /register/430/ | 200 | text/html | registration for this sale is closed |
| 2026-12-11 06:00:14 | /reports/PT-427-044.pdf | 200 | application/pdf |   |
| 2026-12-11 06:00:15 | /reports/PT-431-076.pdf | 200 | application/pdf |   |
| 2026-12-11 06:00:16 | /pages/conditions-of-sale/ | 200 | text/html | Conditions of sale |
| 2026-12-11 06:00:17 | /static/css/site.css | 200 | text/css | --oxblood |
| 2026-12-11 06:00:18 | /pages/no-such-page/ | 404 | text/html | Page not found |

## offsite-listing-2026-12-11.csv

[Open the file](inputs/offsite-listing-2026-12-11.csv) · CSV table, 3 KB

| key | size\_bytes | last\_modified | md5 |
|---|---|---|---|
| daily/ptweb-20261128-0200.tar | 225280 | 2026-11-28 02:00:13 | 3141dad21bde1e14796be8feac0447c8 |
| daily/ptweb-20261129-0200.tar | 225280 | 2026-11-29 02:00:10 | ba8a3a751231bc26c9204ce5a0c9dc44 |
| daily/ptweb-20261130-0200.tar | 225280 | 2026-11-30 02:00:09 | 4a71c501232940270a154bdeb9a5aed1 |
| daily/ptweb-20261201-0200.tar | 225280 | 2026-12-01 02:00:12 | 07513ab4e292eb316f06ef0c77b177b4 |
| daily/ptweb-20261202-0200.tar | 225280 | 2026-12-02 02:00:16 | 3ad48162e70a522efb6b75a3193ac40b |
| daily/ptweb-20261203-0200.tar | 225280 | 2026-12-03 02:00:11 | 09635fffb206953769cc48bf7d72dfa0 |
| daily/ptweb-20261204-0200.tar | 225280 | 2026-12-04 02:00:09 | 07a03e4f6757cee0fe06aefaeff9e360 |
| daily/ptweb-20261205-0200.tar | 225280 | 2026-12-05 02:00:09 | 7b98aa856551deb5aff86da9c07f2b54 |
| daily/ptweb-20261206-0200.tar | 225280 | 2026-12-06 02:00:09 | 39d8dc8cd3a96623b9c8ecf2ded992d9 |
| daily/ptweb-20261207-0200.tar | 225280 | 2026-12-07 02:00:15 | 59e03eff5703dbcd60ca20b98fb716ef |
| daily/ptweb-20261208-0200.tar | 225280 | 2026-12-08 02:00:13 | a078e5f350843095637cbbdbcae132e1 |
| daily/ptweb-20261209-0200.tar | 225280 | 2026-12-09 02:00:16 | 8aa18c385c8ca16b2f4c79bbd1755b1b |
| daily/ptweb-20261210-0200.tar | 225280 | 2026-12-10 02:00:16 | f395651ccf58d30c5eeed29e94680b33 |
| daily/ptweb-20261211-0200.tar | 235520 | 2026-12-11 02:00:10 | 7b4d51666015e6e46539de8ea11994f6 |
| weekly/ptweb-20261018-0200.tar | 10926080 | 2026-10-18 02:00:21 | a95a7b0447c70f7228ee1401eb4ffc39 |
| weekly/ptweb-20261025-0200.tar | 10926080 | 2026-10-25 02:00:16 | bb4a2f22dfc389f17797e2b84d88bd93 |
| weekly/ptweb-20261101-0200.tar | 10936320 | 2026-11-01 02:00:23 | 94be580d2333bb1e6d8caa27fb53478c |
| weekly/ptweb-20261108-0200.tar | 215040 | 2026-11-08 02:00:09 | 9cd13592cd6b40edfbbdc7717cfd2407 |
| weekly/ptweb-20261115-0200.tar | 225280 | 2026-11-15 02:00:11 | 11dc9c86a1e7b72133311c3225448ba2 |
| weekly/ptweb-20261122-0200.tar | 225280 | 2026-11-22 02:00:09 | 940eff183adf61411dab22b63d432d92 |
| weekly/ptweb-20261129-0200.tar | 225280 | 2026-11-29 02:00:10 | ba8a3a751231bc26c9204ce5a0c9dc44 |
| weekly/ptweb-20261206-0200.tar | 225280 | 2026-12-06 02:00:09 | 39d8dc8cd3a96623b9c8ecf2ded992d9 |
| monthly/ptsite\_full\_20260101.tar | 122880 | 2026-01-01 02:00:19 | 88366124800bfc3ace64b06e64db1ada |
| monthly/ptsite\_full\_20260201.tar | 133120 | 2026-02-01 02:00:17 | 4ff2d355adc8a160272c7ae155a1e16f |
| monthly/ptsite\_full\_20260301.tar | 133120 | 2026-03-01 02:00:15 | 06717ab346b6b9bafccf012df15b1249 |
| monthly/ptsite\_full\_20260401.tar | 1966080 | 2026-04-01 02:00:18 | db358d83c87156b1de2cc8fd0d37300b |
| monthly/ptsite\_full\_20260501.tar | 3563520 | 2026-05-01 02:00:16 | 22e5cfe3a0837caff3b82da041c04fb7 |
| monthly/ptsite\_full\_20260601.tar | 6195200 | 2026-06-01 02:00:13 | c1234c6a459ad09df23d50093ba6a6ee |
| monthly/ptweb-20260701-0200.tar | 7198720 | 2026-07-01 02:00:23 | ac6caa42c72428b80da44880333767f2 |
| monthly/ptweb-20260801-0200.tar | 8232960 | 2026-08-01 02:00:22 | 15a0da0d235cacceb7f7ebaeb5d33908 |
| monthly/ptweb-20260901-0200.tar | 8243200 | 2026-09-01 02:00:21 | 575c8656d22df3aad5f2b7809fb151f9 |
| monthly/ptweb-20261001-0200.tar | 9850880 | 2026-10-01 02:00:24 | 4cdc732637844edaea3a6c575fd36b4c |
| monthly/ptweb-20261101-0200.tar | 10936320 | 2026-11-01 02:00:23 | 94be580d2333bb1e6d8caa27fb53478c |
| monthly/ptweb-20261201-0200.tar | 225280 | 2026-12-01 02:00:12 | 07513ab4e292eb316f06ef0c77b177b4 |

## ptweb change log 2026.xlsx

[Open the file](inputs/ptweb%20change%20log%202026.xlsx) · Excel workbook, 7 KB

**Sheet: 2026 H2**

| ptweb change log, June to December 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Ref | Area | What changed | Why | By |
| 2026-06-08 | CHG-26-038 | Server | Site moved from the old shared host to web01. Backup sets renamed ptweb-\*, were ptsite\_full\_\*. | Old host contract ended June 30 | CM |
| 2026-06-11 | CHG-26-039 | Server | nginx: redirect penhallowtasker.com to www. | Two addresses showing in search results | RK |
| 2026-06-19 | CHG-26-041 | Content | Results for sale 425 published. | Routine | CM |
| 2026-06-30 | CHG-26-043 | Server | Old host closed. DNS records for it removed. | Contract end | RK |
| 2026-07-08 | CHG-26-046 | Content | Shipping page: storage charge now \$10 per lot per day, was \$8. | Warehouse request, Wayne Hall | CM |
| 2026-07-21 | CHG-26-048 | Server | OS security updates on web01, restart 6:10 am, down 2 minutes. | Monthly patching | RK |
| 2026-08-05 | CHG-26-052 | Templates | Print stylesheet for lot pages. | Cataloguers print lot pages for viewings | CM |
| 2026-08-18 | CHG-26-055 | Server | OS security updates on web01, no restart. | Monthly patching | RK |
| 2026-09-10 | CHG-26-060 | Backup | Q3 restore test done. Record filed. | Quarterly | CM |
| 2026-09-14 | CHG-26-061 | Backup | restore.py: test copies run with mail off. Plan now rev 4. | Action from Q3 test | CM |
| 2026-09-22 | CHG-26-063 | Server | OS security updates on web01, restart 6:05 am, down 2 minutes. | Monthly patching | RK |
| 2026-09-24 | CHG-26-064 | App | New lot search. Finds every word in title, description or maker. Uses its own index, data/search.db, built by manage.py reindex (cron, 3:30 am, and after each catalogue import). | Old search read the whole lots table and matched exact phrases only | CM |
| 2026-10-06 | CHG-26-067 | Content | Conditions of sale: clause 5 reworded. | Counsel | CM |
| 2026-10-19 | CHG-26-070 | App | Condition reports moved from static/reports/ to documents/condition/ at 7:30 am, 130 files. Same names, now served at /reports/. Links on lot pages changed. Old folder left where it is for two weeks. | static/ is cached for 7 days and bidders were opening superseded reports | CM |
| 2026-10-20 | CHG-26-071 | Server | OS security updates on web01, no restart. | Monthly patching | RK |
| 2026-11-02 | CHG-26-074 | App | Old static/reports/ folder deleted. No hits on it since October 27. | Follows CHG-26-070 | CM |
| 2026-11-09 | CHG-26-076 | Database | Bidders, registrations, saved lots and sessions moved out of catalogue.db into data/registrations.db. backup.py and backup.ini changed so that both databases are dumped. | Catalogue imports were locking the database while people registered | CM |
| 2026-11-17 | CHG-26-078 | Server | OS security updates on web01, restart 6:08 am, down 2 minutes. | Monthly patching | RK |
| 2026-11-23 | CHG-26-080 | Content | Thanksgiving closing hours on the contact page. Taken down November 30. | Bids office request, Stephanie Aguilar | CM |
| 2026-11-30 | CHG-26-081 | Server | TLS certificate renewed, automatic. | 90 day renewal | RK |
| 2026-12-01 | CHG-26-082 | Content | Sale 431: full catalogue up, first condition reports added. | Cataloguing, David Weaver | CM |
| 2026-12-07 | CHG-26-084 | Content | Sale 432 preview published, 61 lots so far. | Cataloguing, David Weaver | CM |

## ptweb-20261211-0200.tar

[Open the file](inputs/ptweb-20261211-0200.tar) · TAR file, 230 KB

TAR file (230 KB).

## srv-scripts.zip

[Open the file](inputs/srv-scripts.zip) · ZIP archive, 4 KB

```
scripts/backup.py  (5,506 bytes)
scripts/backup.ini  (520 bytes)
scripts/restore.py  (1,994 bytes)
```
