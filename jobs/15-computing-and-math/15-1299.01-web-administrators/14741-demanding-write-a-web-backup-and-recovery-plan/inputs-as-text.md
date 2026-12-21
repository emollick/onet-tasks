# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Access\_Register\_2026-09-11.xlsx

[Open the file](inputs/Access_Register_2026-09-11.xlsx) · Excel workbook, 6 KB

**Sheet: Access**

| Service | Sign-in name | Who uses it | Second factor | Where the password is kept | Last confirmed | Note |
|---|---|---|---|---|---|---|
| Stemmons console | admin@elmforktrades.com | Web administrator, V. Sims | Code from vault entry | Vault | 2026-08-12 | Only administrator sign-in. Support PIN is in the same vault entry |
| AWS root, account 660419273851 | wayne.james@elmforktrades.com | W. James | Authenticator app on W. James's phone | Vault | 2025-11-04 | No other console sign-ins set up |
| AWS user elmfork-backup | access key, no console | Scripts on files01 and util01 | None | On the servers | 2026-09-11 | Made 2025-02 |
| Cloudflare (DNS) | webadmin@elmforktrades.com | Web administrator | Code from vault entry | Vault | 2026-08-12 |   |
| Domain registrar | wayne.james@elmforktrades.com | W. James | Email code | Vault | 2026-06-02 | elmforktrades.com paid to 2029-04-30 |
| Microsoft 365 admin | vsims.admin@elmforktrades.com | V. Sims | Authenticator app, V. Sims | V. Sims, own manager | 2026-08-03 |   |
| Microsoft 365 admin | webadmin@elmforktrades.com | Web administrator | Authenticator app, web administrator | Vault | 2026-08-12 |   |
| Stripe | jdunn@elmforktrades.com | J. Dunn | Text message | J. Dunn | 2026-07-14 | Owner |
| Stripe | dlane@elmforktrades.com | D. Lane | Text message | D. Lane | 2026-07-14 | Can view and refund |
| Moodle site administrator | webadmin | Web administrator | Code from vault entry | Vault | 2026-08-12 |   |
| Moodle site administrator | ldaniels | L. Daniels | Authenticator app | L. Daniels | 2026-08-12 |   |
| WordPress administrator | webadmin | Web administrator | Code from vault entry | Vault | 2026-08-12 |   |
| WordPress shop manager | dlane | D. Lane | None | D. Lane | 2026-07-14 |   |
| Server sign-in (SSH), all hosts | own key | Web administrator | Key on laptop | Laptop | 2026-08-10 |   |
| Server sign-in (SSH), all hosts | own key | V. Sims | Key on laptop | Laptop | 2026-08-03 | W. James key removed 2026-08-03 |
| MySQL root on db01 | root | Scripts, administrators | None | /root/.my.cnf on db01, and vault | 2026-08-12 |   |
| Trust file server (SFTP) | elmfork | trustroster plugin | Key on web01 | web01 | 2026-08-12 | Trust contact G. Greene |
| Vault (Vaultwarden) | each person's own | Web administrator, V. Sims, J. Hussain | Authenticator app | Each person | 2026-08-12 | https://vault.elmforktrades.com. Opened in the browser. No phone or desktop app in use |
| Outgoing mail relay | smtp-elmfork | Moodle, WordPress | None | Vault | 2026-03-30 |   |
| Theme and plugin licenses | webadmin@elmforktrades.com | Web administrator | None | Vault | 2026-05-18 | 4 licenses |

## Backup\_and\_Recovery\_Plan\_v1.2.docx

[Open the file](inputs/Backup_and_Recovery_Plan_v1.2.docx) · Word document, 38 KB

#### Elm Fork Trades Institute: Backup and Recovery Plan

Version 1.2, 17 February 2025. Owner: Wayne James, Web and Systems Administrator. Replaces v1.1 (March 2023).

##### 1. Purpose

This plan describes how our web systems are backed up and how they are brought back after a failure. It covers the course site (Moodle), the storefront (WordPress with WooCommerce), certificate lookup, and the video library.

##### 2. Summary

| **System**           | **Backed up**      | **Recovery point** | **Recovery time** |
|----------------------|--------------------|--------------------|-------------------|
| Course site database | Nightly, 2:15 a.m. | 24 hours           | 8 hours           |
| Course site files    | Nightly, 1:30 a.m. | 24 hours           | 8 hours           |
| Storefront           | Nightly, 2:15 a.m. | 24 hours           | 8 hours           |
| Certificate lookup   | Nightly, 2:15 a.m. | 24 hours           | 8 hours           |
| Video library        | Monthly            | 1 month            | 24 hours          |

##### 3. How it works

- Each night db01 dumps the three databases to util01. Dailies are kept two weeks and Sunday copies five weeks.

- util01 copies the dumps to Amazon S3. The bucket keeps old versions, so a file that is deleted or overwritten can be brought back.

- files01 backs up the Moodle data directory straight to S3 with restic. The backup is encrypted.

- Stemmons takes a snapshot of every server each Sunday. Because the snapshot holds the whole server, including the database, any server can be put back as it was on Sunday in under half an hour.

- The video library is copied to low-cost S3 storage on the first of the month.

##### 4. Recovering

1.  Server lost: restore the server from the Sunday snapshot, then load last night's database dump over it.

2.  Data deleted by mistake: load last night's dump on staging and copy back what is needed.

3.  Dallas data center lost: order new servers at the Stemmons Austin site, restore from S3, change DNS.

4.  Passwords needed for any of this are in the vault at vault.elmforktrades.com.

##### 5. Contacts

| **Who**                | **For**                    | **Reach**                     |
|------------------------|----------------------------|-------------------------------|
| Wayne James            | All recovery work          | 214-555-0143, any hour        |
| Vernon Sims (contract) | Help with servers          | 214-555-0166, weekdays 8 to 6 |
| Stemmons support       | Servers and network        | 214-555-0180, any hour        |
| Judith Hussain         | Decisions, telling clients | 214-555-0121                  |

##### 6. Review

Review each February. Run a restore exercise each spring.

## Department\_Recovery\_Needs\_Aug2026.docx

[Open the file](inputs/Department_Recovery_Needs_Aug2026.docx) · Word document, 37 KB

#### What each department needs back, and how fast

Notes from conversations between August 17 and 28, 2026. Theresa Hudson, Enterprise Accounts. These are what people told me. Nobody has agreed to any of it yet.

##### Lauren Daniels, Registrar

- The course site is everything. About 2,300 people sign in on an ordinary weekday, with the heaviest use from 6 p.m. to 11 p.m. and again at month end, when licenses come due.

- Learners upload photographs of their practical work through assignments. Around 150 to 500 files a day. Instructors grade from the photographs. If a photograph is gone the learner has to do the practical again.

- For an audit she runs the activity report for the learner and the course, and prints it with the certificate. The Trust has asked for 14 of these so far. She has never been asked for one she could not produce.

- Trust completions started in the second week of October 2025. 1,940 to date.

- Certificate lookup is what inspectors use at the job site. It is small and only we write to it. She wants it back the same working day. "If nothing else works, that one should."

##### Diana Lane, Customer Support

- The storefront takes 60 to 90 orders a day, about \$7,400, more at month end. She wants it back in 4 hours in any event at all and no more than 1 hour of orders lost.

- Payment is taken by Stripe. Each Stripe payment carries the buyer's name, email, phone and course codes. In February 2025 she re-entered 31 lost orders from the Stripe list in one afternoon.

- While the storefront is down her four people can take orders by phone and send a Stripe payment link.

##### Andrea Papadakis, Director of Instruction

- The server holds 1.6 TB of playback video. She wants all of it back on the first day.

- 61 of 148 courses are open for enrollment. Their video comes to 340 GB, and sits in its own folder, /srv/video/active. The rest is closed courses kept for reference, /srv/video/closed.

- Every Exhibit A course is among the 61, and each has video lessons that must be played to the end before the quiz opens.

- The camera masters are on the studio drives, not on our servers. Not part of this.

##### Vernon Sims, contract systems support

- Available Monday to Friday, 8 to 6, and answers within four hours. Nights and weekends if he happens to see the message. Away October 19 to 30, out of the country.

- Would like a live copy of the database running in Austin at all times.

##### Jonathan Dunn, Controller

- Already pays Stemmons and Amazon for what we have. Any change goes in as a new monthly line.

- Asks why we cannot just buy the Stemmons Managed Backup and be done with it. One bill, one phone number.

##### Enterprise accounts (my own)

- The Trust is 38 percent of this year's revenue. The agreement renews October 1, 2027.

- Gerald Greene reads what we send him line by line. He would rather have bad news than a surprise.

- The nightly roster has reached the Trust every night since October 2025. They keep all of them.

## Exhibit\_C\_Service\_Continuity.pdf

[Open the file](inputs/Exhibit_C_Service_Continuity.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MPTT-2025-031  Exhibit C
Page 1
EXHIBIT C
SERVICE CONTINUITY AND RECORD PROTECTION
to the Training Services Agreement No. MPTT-2025-031, effective October 1, 2025, between
Metroplex Pipe and Mechanical Training Trust ("Trust") and Elm Fork Trades Institute, Inc.
("Provider")
C-1. Definitions
(a)  "Covered Service" means the online course site at learn.elmforktrades.com as used by apprentices and
journeymen enrolled by the Trust ("Trust Learners"), in the courses listed in Exhibit A.
(b)  "Covered Records" means all enrollment, progress, grade, quiz and completion records of Trust
Learners; everything a Trust Learner has submitted through the Covered Service, including
photographs of practical work; and Activity Evidence.
(c)  "Activity Evidence" means the record of when a Trust Learner signed in, which lessons the Trust
Learner opened, and the time spent in each, in enough detail to support the hours stated on the
completion.
(d)  "Primary Facility" means the building in which the Covered Service ordinarily runs.
(e)  "Recovery Point" means the interval between the moment of a loss and the latest earlier moment to
which the Covered Records can be restored from a copy held outside the Primary Facility. Where
different Covered Records can be restored to different moments, the longest interval applies.
(f)  "Recovery Time" means the interval from the moment Trust Learners lose use of the Covered Service
until a Trust Learner can sign in, resume a course listed in Exhibit A, play its lessons including video
lessons, and have a completion recorded. It runs at all hours and on all days. It is not suspended by the
hours of Provider or of any supplier to Provider.
C-2. Objectives
Provider shall maintain the means to restore the Covered Service and the Covered Records, after any event
including the complete loss of the Primary Facility, within the following limits:
Measure
Limit
Recovery Point
4 hours
Recovery Time
24 hours
C-3. Protected copy
Provider shall keep at least one complete copy of the Covered Records which cannot be altered or deleted,
for not less than 30 days after it is made, by any person holding any single administrative credential of
Provider or of Provider's suppliers.
C-4. Activity Evidence
Provider shall keep the Activity Evidence for every completion by a Trust Learner for five (5) years after the
date of completion, and shall produce it within ten (10) business days of a written request. Provider
acknowledges that the Trust's funding of each completion depends upon it.

--- page 2 of 2 ---
MPTT-2025-031  Exhibit C
Page 2
C-5. Nightly roster
Provider shall deliver to the Trust's file server by 11:59 p.m. Central each day a roster showing, for each
Trust Learner, courses enrolled, percent complete, and completions with date and certificate number.
C-6. Continuity statement
Before September 30 of each year, Provider shall deliver a written continuity statement signed by an officer.
The statement shall give the Recovery Point and Recovery Time supported by the arrangements in place on
its date, and shall distinguish what has been demonstrated by an actual restoration from what is planned or
estimated. A statement that is materially inaccurate when made is a material breach to which the cure period
in C-7 does not apply.
C-7. Notice and cure
If Provider becomes aware that it does not meet any requirement of C-2, C-3 or C-4, it shall notify the Trust
in writing within five (5) business days, with a dated plan of correction. Provider shall then have forty-five
(45) days from the date of the notice to cure. Cure of a failure under C-2 is shown by a restoration, from the
copy held outside the Primary Facility, completed within the limits.
C-8. Suppliers
Provider may use hosting and storage suppliers but remains answerable for them. Provider shall tell the
Trust the city and state in which each copy of the Covered Records is held.
For the Trust
For Provider
signed   G. Greene, Vendor Assurance
September 24, 2025
signed   J. Hussain, Director of Operations
September 22, 2025
```

## Operations\_Log\_2026.xlsx

[Open the file](inputs/Operations_Log_2026.xlsx) · Excel workbook, 11 KB

**Sheet: 2026**

| Ref | Date | By | Where | What | Status |
|---|---|---|---|---|---|
| OP-1208 | 2026-01-02 | WJ | web01 | Monthly OS patches, all hosts. web01 and util01 restarted. | Closed |
| OP-1209 | 2026-01-05 | WJ | Moodle | Month-end rush over. Peak 412 people at once on Dec 30. | Closed |
| OP-1210 | 2026-01-07 | WJ | Storefront | Diana: coupon FALL25 still working. Expired it. | Closed |
| OP-1211 | 2026-01-09 | WJ | Moodle | Two learners locked out after changing email. Reset. | Closed |
| OP-1212 | 2026-01-13 | WJ | Storefront | WooCommerce 9.5.2 applied. | Closed |
| OP-1213 | 2026-01-15 | WJ | Verify | Inspector in Garland could not open the lookup page on an old phone. Allowed TLS 1.2 again. | Closed |
| OP-1214 | 2026-01-20 | WJ | Moodle | Added course HV-114 for Andrea. Video copied to files01. | Closed |
| OP-1215 | 2026-01-22 | WJ | Backups | S3 bill was \$61 last month, most of it old versions of the dumps. Suspended versioning on elmfork-backup and cleared the old versions. Back to about \$12. | Closed |
| OP-1216 | 2026-01-27 | WJ | Moodle | Slow evening. A report query from the gradebook had been running three hours. Killed it. | Closed |
| OP-1217 | 2026-01-30 | WJ | util01 | Uptime Kuma updated. | Closed |
| OP-1218 | 2026-02-02 | WJ | All | Monthly OS patches. | Closed |
| OP-1219 | 2026-02-04 | WJ | Trust | Roster arrived at 23:58 last night, cutting it close. Moved two other jobs away from 23:00. | Closed |
| OP-1220 | 2026-02-09 | WJ | Moodle | 4.5.2 applied. Staging first, then live at 05:30. | Closed |
| OP-1221 | 2026-02-11 | WJ | Storefront | Sales tax table updated for Jonathan. | Closed |
| OP-1222 | 2026-02-17 | WJ | Backups | Plan review due. No changes needed, left at v1.2. | Closed |
| OP-1223 | 2026-02-19 | WJ | Moodle | Certificate template EL-04 had the old address. Fixed, 11 certificates reissued. | Closed |
| OP-1224 | 2026-02-24 | WJ | files01 | Video library over 1.5 TB. Grew volume from 2.5 to 3 TB. | Closed |
| OP-1225 | 2026-02-26 | WJ | DNS | Added status.elmforktrades.com for Uptime Kuma. | Closed |
| OP-1226 | 2026-03-02 | WJ | All | Monthly OS patches. | Closed |
| OP-1227 | 2026-03-04 | WJ | Moodle | Learner uploads over 20 MB refused. Raised to 64 MB for phone photographs. | Closed |
| OP-1228 | 2026-03-10 | WJ | Storefront | Checkout error for Discover cards. Stripe plugin setting. Fixed in 20 minutes, no orders lost. | Closed |
| OP-1229 | 2026-03-12 | WJ | Verify | Added bulk lookup for the city of Mesquite, 50 numbers at a time. | Closed |
| OP-1230 | 2026-03-17 | WJ | Moodle | Quiz PL-209 question 14 key was wrong. Andrea corrected, 63 attempts regraded. | Closed |
| OP-1231 | 2026-03-19 | WJ | Moodle | Cleared trashdir by hand, 9 GB. | Closed |
| OP-1232 | 2026-03-24 | WJ | web01 | Certificate renewed by certbot. | Closed |
| OP-1233 | 2026-03-30 | WJ | Mail | New password on the mail relay. Updated Moodle and WordPress. | Closed |
| OP-1234 | 2026-04-01 | WJ | All | Monthly OS patches. | Closed |
| OP-1235 | 2026-04-06 | WJ | Moodle | 4.5.3 applied. | Closed |
| OP-1236 | 2026-04-08 | WJ | Storefront | Diana: duplicate emails on orders. Two copies of one plugin. Removed the older. | Closed |
| OP-1237 | 2026-04-14 | WJ | Trust | Trust asked for activity on 3 learners. Lauren ran it from the activity report, sent same day. | Closed |
| OP-1238 | 2026-04-18 | WJ | Backups | Spring restore exercise. Pass. Write-up filed. | Closed |
| OP-1239 | 2026-04-21 | WJ | Moodle | Two theme faults found in the exercise fixed on live as well, straight on web01. | Closed |
| OP-1240 | 2026-04-23 | WJ | stg01 | Reset staging after the exercise. | Closed |
| OP-1241 | 2026-04-28 | WJ | Moodle | Month end. Raised PHP workers from 60 to 90 until May 2. | Closed |
| OP-1242 | 2026-05-01 | WJ | All | Monthly OS patches. | Closed |
| OP-1243 | 2026-05-05 | WJ | Storefront | Added bundle EL-RENEW-8. | Closed |
| OP-1244 | 2026-05-07 | WJ | db01 | Boot disk at 91 percent. MySQL data is the cause. Ordered a 250 GB volume. | Closed |
| OP-1245 | 2026-05-09 | WJ | db01 | Saturday 05:00. Moved /var/lib/mysql to the new volume. Down 1 h 50 min. Boot disk now 14 percent. | Closed |
| OP-1246 | 2026-05-12 | WJ | Moodle | Faster since the move. Gradebook opens in 3 s, was 8 s. | Closed |
| OP-1247 | 2026-05-18 | WJ | WordPress | Renewed 4 plugin licenses. | Closed |
| OP-1248 | 2026-05-20 | WJ | Moodle | H5P activities blank in Safari. Cleared caches, fine. | Closed |
| OP-1249 | 2026-05-26 | WJ | Verify | Lauren: one certificate shows as not found. Typed with letter O in place of zero. Page now treats them alike. | Closed |
| OP-1250 | 2026-05-29 | WJ | Moodle | Month end, 438 at once. No trouble. | Closed |
| OP-1251 | 2026-06-01 | WJ | All | Monthly OS patches. | Closed |
| OP-1252 | 2026-06-02 | WJ | Domain | Registrar renewal paid to April 2029. | Closed |
| OP-1253 | 2026-06-04 | WJ | Moodle | trustroster plugin: Trust wants certificate number in the file. Added on web01. | Closed |
| OP-1254 | 2026-06-09 | WJ | Moodle | 4.5.4 applied. | Closed |
| OP-1255 | 2026-06-11 | WJ | Storefront | Phone number in footer wrong. Fixed. | Closed |
| OP-1256 | 2026-06-16 | WJ | Trust | Trust asked for activity on 5 learners. Sent. | Closed |
| OP-1257 | 2026-06-18 | WJ | files01 | restic took 2 hours last night, usually 35 min. A failed disk on Stemmons's side, they replaced it. | Closed |
| OP-1258 | 2026-06-22 | WJ | util01 | Vaultwarden updated to 1.32.7. | Closed |
| OP-1259 | 2026-06-23 | WJ | web01 | Certificate renewed by certbot. | Closed |
| OP-1260 | 2026-06-30 | WJ | Moodle | Month end, 455 at once. Slow from 19:30 to 20:15. | Closed |
| OP-1261 | 2026-07-01 | WJ | All | Monthly OS patches. | Closed |
| OP-1262 | 2026-07-07 | WJ | Storefront | WooCommerce 10.0 on staging. Tax plugin not ready. Held. | Open |
| OP-1263 | 2026-07-09 | WJ | Moodle | Lauren: learner says upload vanished. It was on her phone, never sent. | Closed |
| OP-1264 | 2026-07-14 | WJ | Accounts | Went through who has what with Jonathan and Diana. | Closed |
| OP-1265 | 2026-07-16 | WJ | Moodle | Course PL-301 closed, moved its video to /srv/video/closed. | Closed |
| OP-1266 | 2026-07-20 | WJ | Moodle | Deleted the 2019 to 2021 courses with Lauren's list, 312 courses with their attempts and grades. Lauren has the paper file. Database a good bit smaller. | Closed |

… (29 more rows in the original file)

## Recovery\_Options\_and\_Rates.xlsx

[Open the file](inputs/Recovery_Options_and_Rates.xlsx) · Excel workbook, 8 KB

**Sheet: Options**

| Possible changes, collected by V. Sims and J. Dunn. Prices as of September 2, 2026. Hours are V. Sims's estimates and can be done by either of us unless noted. |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | Change | Hours to set up | Monthly cost | One-time cost | Remarks |
| 1 | Review and test the nightly database dump job, change as needed | 4 | 0 | 0 | Includes one trial load on stg01 |
| 2 | Review what the dump leaves out and how long records are kept | 3 | Storage only | 0 |   |
| 3 | Send MySQL binary logs to S3 as they are written | 6 | Storage only | 0 | mysqlbinlog can stream them to util01 and a job copies them up every 15 minutes |
| 4 | Second AWS account for backups, with its own sign-ins, and point all jobs at it | 9 | Storage only | 0 | Account itself is free |
| 5 | Run the Moodle files backup more often than nightly | 2 | 0 | 0 | files01 can take it. Runs must not overlap |
| 6 | Change how video is copied to S3 | 3 | Storage only | 0 | Separate files in place of one tar |
| 7 | Standby Reservation, AUS1 | 5 | 165 | 0 | See Stemmons rates. Hours are for the network and firewall at AUS1 |
| 8 | Cross-region image copy | 2 | See Stemmons rates | 0 | Boot disks of web01, db01, files01, util01 |
| 9 | Attached volume snapshots | 1 | See Stemmons rates | 0 |   |
| 10 | Live database copy at AUS1 (replica) | 14 | 228 | 0 | Server and 250 GB volume always on, plus V. Sims's monthly check. V. Sims only |
| 11 | Stemmons Managed Backup | 4 | 289 | 0 | Nightly. See Stemmons section 6 |
| 12 | Move the password vault to a hosted service, 5 people | 6 | 30 | 0 |   |
| 13 | Outside uptime monitor with phone alerts | 1 | 12 | 0 | Checks every minute from three cities |
| 14 | Take over accounts still in W. James's name | 3 | 0 | 0 | Amazon may take several working days to reset the second factor |
| 15 | Full restore exercise at AUS1 from S3 | 10 | 0 | 0 | Covered by the reservation, once a year |
| 16 | Sealed envelope of recovery sign-ins in J. Hussain's office safe and one off site | 1 | 0 | 20 |   |

**Sheet: AWS rates**

| us-east-2, per GB | Storage per GB-month | Retrieval per GB | Remarks |
|---|---|---|---|
| S3 Standard | 0.023 | 0 |   |
| S3 Standard-IA | 0.0125 | 0.01 |   |
| S3 Glacier Instant Retrieval | 0.004 | 0.03 |   |
| S3 Glacier Flexible Retrieval | 0.0036 | 0.01 | Standard retrieval |
| S3 Glacier Deep Archive | 0.001 | 0.02 | Standard retrieval. Bulk 0.0025 |
| Transfer out to the internet |   | 0.09 | First 100 GB each month free |
| Transfer in |   | 0 |   |

**Sheet: Now paying**

| Supplier | Line | August 2026 |
|---|---|---|
| Stemmons | Servers (5) | 397 |
| Stemmons | Attached volumes, 3,750 GB | 300 |
| Amazon | S3 storage, all classes | 12.86 |
| Amazon | Requests and transfer | 3.41 |
| Cloudflare | DNS | 0 |
| Total |   | 713.27 |

## Restore\_Exercise\_2026-04-18.docx

[Open the file](inputs/Restore_Exercise_2026-04-18.docx) · Word document, 37 KB

#### Restore exercise, Saturday 18 April 2026

Run by Wayne James. Lauren Daniels checked the course site in the afternoon. All times Central.

Aim: show that last night's database and files can be brought back into a working course site. I used stg01, which already had Nginx, PHP and our Moodle code on it, and a spare 500 GB volume on files01 for the files.

| **Step**                                                                                    | **Start** | **End** | **Amount**          | **Notes**                                                                                                                               |
|---------------------------------------------------------------------------------------------|-----------|---------|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Copy moodle_20260418.sql.gz from /backup on util01 to stg01                                 | 09:15     | 09:18   | 4.62 GB             | Local network                                                                                                                           |
| Load it into MySQL                                                                          | 09:20     | 12:41   | 4.62 GB compressed  | One stream, it cannot be split. CPU on one core flat out the whole time, disks idle. Expect the time to follow the size                 |
| restic restore of moodledata from S3, run on files01                                        | 09:30     | 11:05   | 171 GB              | 30 MB/s, steady. The small files set the pace, not the line                                                                             |
| Test copy of one large file from S3 to files01                                              | 11:10     | 11:17   | 20 GB               | 7 min 25 s, about 45 MB/s. Same figure when I ran it alongside another restore                                                          |
| Load wp_store, for comparison                                                               | 12:45     | 13:09   | 0.56 GB compressed  | Same rate as Moodle                                                                                                                     |
| Roll Moodle forward from db01's binary logs to 15:15                                        | 15:20     | 16:25   | 18 hours of changes | First try stopped because the standard log table is not in the dump. Made an empty one from live and ran again with --idempotent. Clean |
| Check with Lauren: sign in, open a course, take a quiz, certificate, gradebook, roster file | 16:30     | 18:30   |                     | Two small theme faults on staging, not from the restore                                                                                 |

##### Result

PASS. Database and files came back and the site worked. Restore work ran from 09:15 to 12:41, under four hours against a target of eight.

##### For next time

- Did not rebuild any server. For reference, when I rebuilt them for Ubuntu 24.04 in October 2025 my notes say: web01 6 h 10 min (three sites, PHP settings, our plugins, mail, certificates), db01 1 h 20 min, files01 1 h 10 min, util01 2 h. All hands-on.

- Did not touch the video archive.

- Next exercise: October.

## Stemmons\_Service\_Description\_2026-2.pdf

[Open the file](inputs/Stemmons_Service_Description_2026-2.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Stemmons Hosting Co.   Service description 2026-2
Page 1
Stemmons Hosting Co.
Virtual server service description and rates. Edition 2026-2, in force from June 1, 2026
1. Sites
Site
Where
Offered
DAL1
Dallas, TX (Stemmons corridor)
Virtual servers, attached volumes, snapshots
DAL2
Carrollton, TX
Managed Backup storage only. No customer servers
AUS1
Pflugerville, TX
Virtual servers, attached volumes, snapshots. Separate power
and carriers from DAL1
One account and one console serve all sites. Anyone with administrator rights on the account can create, change
or delete servers, volumes, snapshots, images and backup sets at every site. Deletion takes effect at once.
2. Servers and volumes
Each server has one boot disk. Attached volumes are separate devices, billed by provisioned size, and can be
moved between servers at the same site. Network ports are 1 Gbit/s per server, shared by all traffic on that
server. Boot disks and volumes are held on redundant storage within the site. This protects against failure of a
drive, not against loss of the site or deletion.
3. Snapshots
The weekly snapshot policy is included for boot disks. Snapshots are point-in-time images of the disk, kept on the
site's own storage and usable only at that site. Attached volumes are not part of a server snapshot. A volume can
be enrolled separately at the rate in section 8, daily or weekly, keep 7.
A server restored from a boot snapshot is normally running within 20 minutes of the request.
4. Cross-region image copy
Boot snapshots can be copied to a second site after each weekly run and held there as images (latest two kept).
A server started from an image at the second site is normally running within 15 minutes of being given capacity.
Attached volumes are not copied.
5. Capacity and provisioning
Request
Usual delivery
New server at your home site (DAL1), console
self-service
15 minutes
New server at another site, no reservation
Subject to capacity. Typically two business days. Orders are
worked Monday to Friday, 8 to 5 Central
New server at another site, with a Standby Reservation
30 minutes, any hour. Covers up to four servers of the sizes you
run today and volumes up to 3.5 TB in total. Server hours and
volumes are billed at normal rates only while in use
Public IP addresses
Belong to a site. They do not move between sites
A Standby Reservation includes one exercise a year of up to 72 hours without usage charges. Book it ten
business days ahead.

--- page 2 of 2 ---
Stemmons Hosting Co.   Service description 2026-2
Page 2
6. Managed Backup (optional)
Nightly image-level backup of servers and attached volumes up to 2 TB of protected data per account, kept 14
days at DAL2. Managed by us from your account console. Restores are to DAL1 or, where you hold capacity
there, AUS1. Restore requests are started the same business day if received before 2 p.m., otherwise the next
business day. Files of several hundred gigabytes should be expected to restore overnight.
7. Support and service levels
Telephone support is answered at all hours at 214-555-0180. The caller must give the account support PIN.
Availability target 99.9 percent each month for each site. If a site is down we publish a first notice within 60
minutes and then every two hours. The remedy for missed availability is a credit of up to one month's server
charges. We do not accept liability for lost data; customers are responsible for their own copies.
An account suspended for non-payment or suspected abuse is unavailable at all sites until the matter is closed.
Data is removed 14 days after an account is closed.
8. Rates
Item
Rate
Server, 4 vCPU / 32 GB
$164.00 per month
Server, 4 vCPU / 16 GB
$98.00 per month
Server, 2 vCPU / 8 GB
$52.00 per month
Server, 2 vCPU / 4 GB
$31.00 per month
Attached volume
$0.08 per GB-month provisioned
Boot disk weekly snapshot
Included
Attached volume snapshot enrollment
$0.06 per GB-month of provisioned volume
Cross-region image copy
$0.10 per GB-month of provisioned boot disk
Standby Reservation, AUS1
$165.00 per month
Managed Backup, up to 2 TB protected
$289.00 per month
Outbound transfer
Included to 10 TB per month, then $0.01 per
GB
Engineer time, on request
$145.00 per hour, two-hour minimum
All charges plus tax where due. Rates may change on 60 days' notice.
```

## host\_survey\_2026-09-11.txt

[Open the file](inputs/host_survey_2026-09-11.txt) · text, 16 KB

```
ELM FORK TRADES INSTITUTE - HOST SURVEY
Taken Friday 2026-09-11, 09:40 to 11:15 Central, by V. Sims, for the continuity plan.
Raw output, hosts in no special order. I have cut long listings where marked [cut]. Nothing has been changed on any host.

####################################################################
## 1. STEMMONS CONSOLE  (account ELMFORK-0417, site DAL1)
####################################################################
NAME     VCPU RAM   BOOT DISK     ATTACHED VOLUME        OS            PRIVATE IP
web01    4    16G   web01-boot 80G   -                   Ubuntu 24.04  10.20.4.11
db01     4    32G   db01-boot 80G    db01-vol1 250G      Ubuntu 24.04  10.20.4.12
files01  2    8G    files01-boot 80G files01-vol1 3000G  Ubuntu 24.04  10.20.4.13
util01   2    4G    util01-boot 80G  util01-vol1 500G    Ubuntu 24.04  10.20.4.14
stg01    2    8G    stg01-boot 80G   -                   Ubuntu 24.04  10.20.4.20

Snapshot policy "weekly-all":  Sunday 03:00 Central, keep 4, status ACTIVE
Held: 2026-09-06 03:00, 2026-08-30 03:00, 2026-08-23 03:00, 2026-08-16 03:00  (next run Sunday 2026-09-13 03:00)
Members: web01-boot  db01-boot  files01-boot  util01-boot
Standby reservation: none      Cross-region image copy: off      Managed Backup: not subscribed

####################################################################
## 2. web01
####################################################################
$ timedatectl | grep zone
                Time zone: America/Chicago (CDT, -0500)
$ df -H -x tmpfs
Filesystem                    Size  Used Avail Use% Mounted on
/dev/vda1                      84G   49G   35G  59% /
10.20.4.13:/srv/moodledata    3.0T  1.9T  1.1T  63% /mnt/moodledata
10.20.4.13:/srv/video         3.0T  1.9T  1.1T  63% /mnt/video
$ ls /etc/nginx/sites-enabled
learn.elmforktrades.com.conf  verify.elmforktrades.com.conf  www.elmforktrades.com.conf
$ du -sh --si /var/www/*
1.3G    /var/www/learn
96M     /var/www/verify
17G     /var/www/www          (14G of that is wp-content/uploads)
$ grep -E "release|version " /var/www/learn/version.php
$version  = 2024100706.00;
$release  = '4.5.6 (Build: 20250811)';
$ git -C /var/www/learn status
fatal: not a git repository (or any of the parent directories): .git
$ ls /var/www/learn/local /var/www/learn/theme /var/www/learn/mod | grep -E "trustroster|elmfork|customcert"
customcert
elmfork                       <- our theme, WJ 2023
trustroster                   <- our plugin, WJ 2025, sends the nightly roster to the Trust
$ grep -E "wwwroot|dataroot|dbhost|prefix" /var/www/learn/config.php
$CFG->dbhost    = '10.20.4.12';
$CFG->prefix    = 'mdl_';
$CFG->wwwroot   = 'https://learn.elmforktrades.com';
$CFG->dataroot  = '/mnt/moodledata';
$ cat /etc/cron.d/moodle
* * * * *  www-data  php /var/www/learn/admin/cli/cron.php >/dev/null
0 23 * * * www-data  php /var/www/learn/local/trustroster/cli/push.php
$ ls /etc/cron.d
certbot  e2scrub_all  moodle  php  wordpress
$ certbot certificates 2>/dev/null | grep -E "Name|Expiry|Domains"
  Certificate Name: elmforktrades.com
    Domains: elmforktrades.com www.elmforktrades.com learn.elmforktrades.com verify.elmforktrades.com
    Expiry Date: 2026-11-19 10:22:07+00:00 (VALID: 68 days)
$ cat /etc/letsencrypt/renewal/elmforktrades.com.conf | grep authenticator
authenticator = webroot

####################################################################
## 3. db01
####################################################################
$ timedatectl | grep zone
                Time zone: Etc/UTC (UTC, +0000)
$ lsblk
NAME   MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
vda    253:0    0   80G  0 disk
`-vda1 253:1    0   79G  0 part /
vdb    253:16   0  250G  0 disk /var/lib/mysql
$ df -H -x tmpfs
Filesystem              Size  Used Avail Use% Mounted on
/dev/vda1                84G   12G   72G  15% /
/dev/vdb                268G  146G  122G  55% /var/lib/mysql
10.20.4.14:/backup      537G  121G  416G  23% /backup
$ mysqld --version
/usr/sbin/mysqld  Ver 8.0.43-0ubuntu0.24.04.1 for Linux on x86_64 ((Ubuntu))
$ cat /etc/cron.d/backup
15 2 * * *  root  /opt/backup/nightly_db.sh
$ cat /opt/backup/nightly_db.sh
#!/bin/bash
# nightly dumps.  WJ 2023-02
# WJ 2024-11  leave out the standard log, dump was running into the morning
DEST=/backup/db
LOG=/var/log/backup/nightly_db.log
TS=$(date +%Y%m%d)
for DB in moodle wp_store certs; do
  OUT=$DEST/daily/${DB}_$TS.sql.gz
  SKIP=""
  [ "$DB" = "moodle" ] && SKIP="--ignore-table=moodle.mdl_logstore_standard_log"
  echo "$(date -u +%FT%TZ) $DB start" >> $LOG
  mysqldump --single-transaction --quick --routines --triggers --source-data=2 \
      $SKIP $DB 2>/dev/null | gzip > $OUT
  echo "$(date -u +%FT%TZ) $DB end rc=$? bytes=$(stat -c %s $OUT) file=$(basename $OUT)" >> $LOG
  if [ $(date +%u) = 7 ]; then
    cp $OUT $DEST/weekly/ && echo "$(date -u +%FT%TZ) $DB weekly copy ok" >> $LOG
  fi
done
echo "$(date -u +%FT%TZ) nightly_db finished" >> $LOG

$ grep -rEv "^\s*(#|$)" /etc/mysql/conf.d /etc/mysql/mysql.conf.d
/etc/mysql/conf.d/mysql.cnf:[mysql]
/etc/mysql/conf.d/mysqldump.cnf:[mysqldump]
/etc/mysql/conf.d/mysqldump.cnf:quick
/etc/mysql/conf.d/mysqldump.cnf:quote-names
/etc/mysql/conf.d/mysqldump.cnf:max_allowed_packet     = 16M
/etc/mysql/mysql.conf.d/mysqld.cnf:[mysqld]
/etc/mysql/mysql.conf.d/mysqld.cnf:user                   = mysql
/etc/mysql/mysql.conf.d/mysqld.cnf:bind-address           = 10.20.4.12
/etc/mysql/mysql.conf.d/mysqld.cnf:innodb_buffer_pool_size = 22G
/etc/mysql/mysql.conf.d/mysqld.cnf:max_connections        = 300
/etc/mysql/mysql.conf.d/mysqld.cnf:max_allowed_packet     = 128M

mysql> SELECT @@log_bin, @@binlog_format, @@binlog_expire_logs_seconds, @@gtid_mode;
| 1 | ROW | 2592000 | OFF |

mysql> SELECT table_schema, COUNT(*) tables, ROUND(SUM(data_length+index_length)/1e9,1) gb ... GROUP BY 1;
| certs      |   6 |   0.3 |
| moodle     | 487 |  92.4 |
| wp_store   |  94 |   3.4 |

mysql> largest and commonly asked-about tables in moodle [cut to 19 of 487]
| table                             | rows (est) |     GB |
| mdl_logstore_standard_log         |  141882604 |  52.04 |
| mdl_grade_grades_history          |   46114870 |  14.21 |
| mdl_question_attempt_step_data    |   41240118 |   5.41 |
| mdl_course_modules_completion     |   29871940 |   4.12 |
| mdl_question_attempts             |    8402266 |   3.26 |
| mdl_question_attempt_steps        |   27900412 |   2.91 |
| mdl_scorm_scoes_value             |   14100927 |   2.87 |
| mdl_grade_grades                  |    6011874 |   1.72 |
| mdl_files                         |    2244917 |   1.38 |
| mdl_quiz_attempts                 |    1120442 |   1.14 |
| mdl_task_log                      |    1804552 |   0.96 |
| mdl_page                          |       4418 |   0.19 |
| mdl_user_enrolments               |     412206 |   0.11 |
| mdl_assign_submission             |     318440 |   0.09 |
| mdl_user                          |      61377 |   0.07 |
| mdl_course_completions            |     388120 |   0.06 |
| mdl_sessions                      |       9204 |   0.03 |
| mdl_course                        |       1207 |   0.02 |
| mdl_customcert_issues             |     171023 |   0.02 |

mysql> SELECT FROM_UNIXTIME(MIN(timecreated)) FROM moodle.mdl_logstore_standard_log;
| 2025-09-11 05:00:04 |

mysql> SELECT plugin,name,value FROM moodle.mdl_config_plugins WHERE plugin IN ('logstore_standard','backup') AND name IN (...);
| backup            | backup_auto_active | 0   |
| logstore_standard | buffersize         | 50  |
| logstore_standard | jsonformat         | 1   |
| logstore_standard | logguests          | 0   |
| logstore_standard | loglifetime        | 365 |

$ ls -l --time-style=full-iso /var/lib/mysql/binlog.0*
-rw-r----- 1 mysql mysql 1073763258 2026-08-13 03:22:59 +0000 /var/lib/mysql/binlog.001409
-rw-r----- 1 mysql mysql 1073754556 2026-08-13 22:15:52 +0000 /var/lib/mysql/binlog.001410
-rw-r----- 1 mysql mysql 1073749440 2026-08-14 21:31:20 +0000 /var/lib/mysql/binlog.001411
-rw-r----- 1 mysql mysql 1073778462 2026-08-15 17:04:07 +0000 /var/lib/mysql/binlog.001412
-rw-r----- 1 mysql mysql 1073757485 2026-08-16 17:33:59 +0000 /var/lib/mysql/binlog.001413
-rw-r----- 1 mysql mysql 1073783230 2026-08-17 12:05:05 +0000 /var/lib/mysql/binlog.001414
-rw-r----- 1 mysql mysql 1073742059 2026-08-18 10:12:45 +0000 /var/lib/mysql/binlog.001415
-rw-r----- 1 mysql mysql 1073743758 2026-08-19 09:40:13 +0000 /var/lib/mysql/binlog.001416
-rw-r----- 1 mysql mysql 1073774481 2026-08-20 09:01:06 +0000 /var/lib/mysql/binlog.001417
-rw-r----- 1 mysql mysql 1073795204 2026-08-21 03:43:37 +0000 /var/lib/mysql/binlog.001418
-rw-r----- 1 mysql mysql 1073796668 2026-08-21 22:33:57 +0000 /var/lib/mysql/binlog.001419
-rw-r----- 1 mysql mysql 1073763624 2026-08-22 18:47:08 +0000 /var/lib/mysql/binlog.001420
-rw-r----- 1 mysql mysql 1073747613 2026-08-23 14:32:09 +0000 /var/lib/mysql/binlog.001421
-rw-r----- 1 mysql mysql 1073758962 2026-08-24 11:53:34 +0000 /var/lib/mysql/binlog.001422
-rw-r----- 1 mysql mysql 1073755333 2026-08-25 09:07:50 +0000 /var/lib/mysql/binlog.001423
-rw-r----- 1 mysql mysql  412883017 2026-08-25 19:40:12 +0000 /var/lib/mysql/binlog.001424
-rw-r----- 1 mysql mysql 1073746610 2026-08-26 04:12:35 +0000 /var/lib/mysql/binlog.001425
-rw-r----- 1 mysql mysql 1073755015 2026-08-26 22:16:35 +0000 /var/lib/mysql/binlog.001426
-rw-r----- 1 mysql mysql 1073770581 2026-08-27 20:39:25 +0000 /var/lib/mysql/binlog.001427
-rw-r----- 1 mysql mysql 1073777207 2026-08-28 18:19:28 +0000 /var/lib/mysql/binlog.001428
-rw-r----- 1 mysql mysql 1073796916 2026-08-29 12:21:30 +0000 /var/lib/mysql/binlog.001429
-rw-r----- 1 mysql mysql 1073788259 2026-08-30 11:28:06 +0000 /var/lib/mysql/binlog.001430
-rw-r----- 1 mysql mysql 1073790602 2026-08-31 10:08:46 +0000 /var/lib/mysql/binlog.001431
-rw-r----- 1 mysql mysql 1073747651 2026-09-01 05:56:54 +0000 /var/lib/mysql/binlog.001432
-rw-r----- 1 mysql mysql 1073772127 2026-09-02 00:06:46 +0000 /var/lib/mysql/binlog.001433
-rw-r----- 1 mysql mysql 1073793120 2026-09-02 23:24:15 +0000 /var/lib/mysql/binlog.001434
-rw-r----- 1 mysql mysql 1073748878 2026-09-03 22:23:37 +0000 /var/lib/mysql/binlog.001435
-rw-r----- 1 mysql mysql 1073782995 2026-09-04 17:47:49 +0000 /var/lib/mysql/binlog.001436
-rw-r----- 1 mysql mysql 1073778079 2026-09-05 16:44:06 +0000 /var/lib/mysql/binlog.001437
-rw-r----- 1 mysql mysql 1073764930 2026-09-06 17:03:40 +0000 /var/lib/mysql/binlog.001438
-rw-r----- 1 mysql mysql 1073745595 2026-09-07 17:07:09 +0000 /var/lib/mysql/binlog.001439
-rw-r----- 1 mysql mysql 1073792478 2026-09-08 16:24:59 +0000 /var/lib/mysql/binlog.001440
-rw-r----- 1 mysql mysql 1073791121 2026-09-09 16:44:05 +0000 /var/lib/mysql/binlog.001441
-rw-r----- 1 mysql mysql 1073781588 2026-09-10 14:18:44 +0000 /var/lib/mysql/binlog.001442
-rw-r----- 1 mysql mysql 1073756262 2026-09-11 11:31:45 +0000 /var/lib/mysql/binlog.001443
-rw-r----- 1 mysql mysql  896290986 2026-09-11 15:02:40 +0000 /var/lib/mysql/binlog.001444

####################################################################
## 4. files01
####################################################################
$ timedatectl | grep zone
                Time zone: America/Chicago (CDT, -0500)
$ lsblk
vda    253:0    0   80G  0 disk
`-vda1 253:1    0   79G  0 part /
vdb    253:16   0    3T  0 disk /srv
$ du -sh --si /srv/*
212G    /srv/moodledata
1.6T    /srv/video
$ ls /srv/moodledata
antivirus_quarantine  cache  filedir  lang  localcache  lock  models  muc  sessions  temp  trashdir
$ cat /etc/cron.d/backup
30 1 * * *  root  /opt/backup/files_restic.sh
0 3 1 * *   root  /opt/backup/video_archive.sh
$ cat /opt/backup/files_restic.sh
#!/bin/bash
# WJ 2023-03
export RESTIC_REPOSITORY=s3:s3.us-east-2.amazonaws.com/elmfork-backup/restic/files01
export RESTIC_PASSWORD_FILE=/root/.restic-pw
set -a; . /root/.aws-backup; set +a
L=/var/log/backup/files_restic.log
echo "$(date +%FT%T%z) restic backup /srv/moodledata" >> $L
restic backup /srv/moodledata --exclude cache --exclude localcache --exclude temp --exclude sessions | grep -E "Files:|processed|snapshot" | sed 's/^/  /' >> $L
restic forget --keep-daily 14 --keep-weekly 8 >/dev/null && echo "$(date +%FT%T%z) forget --keep-daily 14 --keep-weekly 8: ok" >> $L
$ restic key list
 ID        User  Host     Created
---------------------------------------------
*7c1f0a52  root  files01  2023-03-02 14:11:04
$ cat /opt/backup/video_archive.sh
#!/bin/bash
# WJ 2024-05  one tar a month, keep three
set -a; . /root/.aws-backup; set +a
M=$(date +%Y%m); L=/var/log/backup/video_archive.log
echo "$(date +%FT%T%z) tar /srv/video -> s3://elmfork-backup/video/video-$M.tar" >> $L
tar -C /srv -cf - video | aws s3 cp - s3://elmfork-backup/video/video-$M.tar --expected-size 1800000000000 --storage-class DEEP_ARCHIVE
[cut: logging and removal of the tar from three months back]
$ ls -la /root | grep -E "aws|restic"
-rw-------  1 root root   116 Feb 14  2025 .aws-backup
-rw-------  1 root root    33 Mar  2  2023 .restic-pw

####################################################################
## 5. util01
####################################################################
$ timedatectl | grep zone
                Time zone: Etc/UTC (UTC, +0000)
$ lsblk
vda    253:0    0   80G  0 disk
`-vda1 253:1    0   79G  0 part /
vdb    253:16   0  500G  0 disk /backup
$ docker ps --format "{{.Names}}  {{.Image}}  {{.Mounts}}"
vaultwarden   vaultwarden/server:1.32.7     /opt/vaultwarden/data
uptime-kuma   louislam/uptime-kuma:1        /opt/uptime-kuma/data
$ grep DOMAIN /opt/vaultwarden/.env
DOMAIN=https://vault.elmforktrades.com
$ cat /etc/cron.d/backup
0 5 * * *   root  /opt/backup/prune.sh
30 5 * * *  root  /opt/backup/offsite_sync.sh
$ cat /opt/backup/prune.sh
#!/bin/bash
B=$(find /backup/db -name '*.sql.gz' | wc -l)
find /backup/db/daily  -name '*.sql.gz' -mtime +13 -delete
find /backup/db/weekly -name '*.sql.gz' -mtime +34 -delete
A=$(find /backup/db -name '*.sql.gz' | wc -l)
echo "$(date -u +%FT%TZ) prune: removed $((B-A)) file(s) from /backup/db" >> /var/log/backup/offsite_sync.log
$ cat /opt/backup/offsite_sync.sh
#!/bin/bash
set -a; . /root/.aws-backup; set +a
L=/var/log/backup/offsite_sync.log
echo "$(date -u +%FT%TZ) sync start /backup/db -> s3://elmfork-backup/db" >> $L
aws s3 sync /backup/db s3://elmfork-backup/db --delete --storage-class STANDARD_IA --no-progress | sed 's/ to s3.*//' >> $L
echo "$(date -u +%FT%TZ) sync end rc=${PIPESTATUS[0]}" >> $L
$ sha1sum /root/.aws-backup        # same file as on files01
9b0f6e0c41d2a7f8e35c9a1d7be20c5518f4a6e3  /root/.aws-backup
$ cat /etc/exports
/backup  10.20.4.0/24(rw,sync,no_subtree_check,no_root_squash)

####################################################################
## 6. AWS  (run from util01 with the backup key)
####################################################################
$ aws sts get-caller-identity --query Arn
"arn:aws:iam::660419273851:user/elmfork-backup"
$ aws s3api get-bucket-location --bucket elmfork-backup
{ "LocationConstraint": "us-east-2" }
$ aws s3api get-bucket-versioning --bucket elmfork-backup
{ "Status": "Suspended" }
$ aws s3api get-object-lock-configuration --bucket elmfork-backup
An error occurred (ObjectLockConfigurationNotFoundError) when calling the GetObjectLockConfiguration operation: Object Lock configuration does not exist for this bucket
$ aws iam list-attached-user-policies --user-name elmfork-backup
{ "AttachedPolicies": [ { "PolicyName": "elmfork-backup-bucket-all" } ] }
  (policy text: Allow s3:* on arn:aws:s3:::elmfork-backup and arn:aws:s3:::elmfork-backup/*; Allow iam:Get*, iam:List* on itself)

####################################################################
## 7. DNS  (zone export, Cloudflare, elmforktrades.com)
####################################################################
elmforktrades.com.          14400  IN  A      203.0.113.41   ; proxied=false
www.elmforktrades.com.      14400  IN  A      203.0.113.41   ; proxied=false
learn.elmforktrades.com.    14400  IN  A      203.0.113.41   ; proxied=false
verify.elmforktrades.com.   14400  IN  A      203.0.113.41   ; proxied=false
vault.elmforktrades.com.    14400  IN  A      203.0.113.44   ; proxied=false
status.elmforktrades.com.   14400  IN  A      203.0.113.44   ; proxied=false
elmforktrades.com.          3600   IN  MX 0   elmforktrades-com.mail.protection.outlook.com.
elmforktrades.com.          3600   IN  TXT    "v=spf1 include:spf.protection.outlook.com ip4:203.0.113.41 -all"

-- end of survey --
```

## nightly\_db.log

[Open the file](inputs/nightly_db.log) · log, 30 KB

```
2026-07-01T02:15:01Z moodle start
2026-07-01T02:59:48Z moodle end rc=0 bytes=5344792188 file=moodle_20260701.sql.gz
2026-07-01T02:59:49Z wp_store start
2026-07-01T03:04:50Z wp_store end rc=0 bytes=588680056 file=wp_store_20260701.sql.gz
2026-07-01T03:04:51Z certs start
2026-07-01T03:05:15Z certs end rc=0 bytes=41244079 file=certs_20260701.sql.gz
2026-07-01T03:05:16Z nightly_db finished
2026-07-02T02:15:01Z moodle start
2026-07-02T03:01:38Z moodle end rc=0 bytes=5364403127 file=moodle_20260702.sql.gz
2026-07-02T03:01:39Z wp_store start
2026-07-02T03:06:44Z wp_store end rc=0 bytes=588359850 file=wp_store_20260702.sql.gz
2026-07-02T03:06:45Z certs start
2026-07-02T03:07:10Z certs end rc=0 bytes=41253647 file=certs_20260702.sql.gz
2026-07-02T03:07:11Z nightly_db finished
2026-07-03T02:15:01Z moodle start
2026-07-03T03:00:41Z moodle end rc=0 bytes=5370221977 file=moodle_20260703.sql.gz
2026-07-03T03:00:42Z wp_store start
2026-07-03T03:05:57Z wp_store end rc=0 bytes=588279997 file=wp_store_20260703.sql.gz
2026-07-03T03:05:58Z certs start
2026-07-03T03:06:23Z certs end rc=0 bytes=41330697 file=certs_20260703.sql.gz
2026-07-03T03:06:24Z nightly_db finished
2026-07-04T02:15:01Z moodle start
2026-07-04T03:01:38Z moodle end rc=0 bytes=5382567523 file=moodle_20260704.sql.gz
2026-07-04T03:01:39Z wp_store start
2026-07-04T03:06:46Z wp_store end rc=0 bytes=589268820 file=wp_store_20260704.sql.gz
2026-07-04T03:06:47Z certs start
2026-07-04T03:07:12Z certs end rc=0 bytes=41327053 file=certs_20260704.sql.gz
2026-07-04T03:07:13Z nightly_db finished
2026-07-05T02:15:01Z moodle start
2026-07-05T03:02:34Z moodle end rc=0 bytes=5392933474 file=moodle_20260705.sql.gz
2026-07-05T03:03:23Z moodle weekly copy ok
2026-07-05T03:03:24Z wp_store start
2026-07-05T03:08:31Z wp_store end rc=0 bytes=589808015 file=wp_store_20260705.sql.gz
2026-07-05T03:08:37Z wp_store weekly copy ok
2026-07-05T03:08:38Z certs start
2026-07-05T03:09:02Z certs end rc=0 bytes=41332767 file=certs_20260705.sql.gz
2026-07-05T03:09:03Z certs weekly copy ok
2026-07-05T03:09:04Z nightly_db finished
2026-07-06T02:15:01Z moodle start
2026-07-06T03:02:12Z moodle end rc=0 bytes=5406211385 file=moodle_20260706.sql.gz
2026-07-06T03:02:13Z wp_store start
2026-07-06T03:07:25Z wp_store end rc=0 bytes=590103055 file=wp_store_20260706.sql.gz
2026-07-06T03:07:26Z certs start
2026-07-06T03:07:51Z certs end rc=0 bytes=41357111 file=certs_20260706.sql.gz
2026-07-06T03:07:52Z nightly_db finished
2026-07-07T02:15:01Z moodle start
2026-07-07T03:02:45Z moodle end rc=0 bytes=5417078990 file=moodle_20260707.sql.gz
2026-07-07T03:02:46Z wp_store start
2026-07-07T03:07:50Z wp_store end rc=0 bytes=589858512 file=wp_store_20260707.sql.gz
2026-07-07T03:07:51Z certs start
2026-07-07T03:08:16Z certs end rc=0 bytes=41404570 file=certs_20260707.sql.gz
2026-07-07T03:08:17Z nightly_db finished
2026-07-08T02:15:01Z moodle start
2026-07-08T03:01:15Z moodle end rc=0 bytes=5427237830 file=moodle_20260708.sql.gz
2026-07-08T03:01:16Z wp_store start
2026-07-08T03:06:32Z wp_store end rc=0 bytes=590366970 file=wp_store_20260708.sql.gz
2026-07-08T03:06:33Z certs start
2026-07-08T03:06:58Z certs end rc=0 bytes=41453711 file=certs_20260708.sql.gz
2026-07-08T03:06:59Z nightly_db finished
2026-07-09T02:15:01Z moodle start
2026-07-09T03:01:38Z moodle end rc=0 bytes=5433748312 file=moodle_20260709.sql.gz
2026-07-09T03:01:39Z wp_store start
2026-07-09T03:06:43Z wp_store end rc=0 bytes=590866279 file=wp_store_20260709.sql.gz
2026-07-09T03:06:44Z certs start
2026-07-09T03:07:09Z certs end rc=0 bytes=41533836 file=certs_20260709.sql.gz
2026-07-09T03:07:10Z nightly_db finished
2026-07-10T02:15:01Z moodle start
2026-07-10T03:03:08Z moodle end rc=0 bytes=5445614873 file=moodle_20260710.sql.gz
2026-07-10T03:03:09Z wp_store start
2026-07-10T03:08:24Z wp_store end rc=0 bytes=590187683 file=wp_store_20260710.sql.gz
2026-07-10T03:08:25Z certs start
2026-07-10T03:08:49Z certs end rc=0 bytes=41513751 file=certs_20260710.sql.gz
2026-07-10T03:08:50Z nightly_db finished
2026-07-11T02:15:01Z moodle start
2026-07-11T03:01:57Z moodle end rc=0 bytes=5455966622 file=moodle_20260711.sql.gz
2026-07-11T03:01:58Z wp_store start
2026-07-11T03:07:05Z wp_store end rc=0 bytes=591980345 file=wp_store_20260711.sql.gz
2026-07-11T03:07:06Z certs start
2026-07-11T03:07:31Z certs end rc=0 bytes=41504859 file=certs_20260711.sql.gz
2026-07-11T03:07:32Z nightly_db finished
2026-07-12T02:15:01Z moodle start
2026-07-12T03:01:48Z moodle end rc=0 bytes=5463917692 file=moodle_20260712.sql.gz
2026-07-12T03:02:38Z moodle weekly copy ok
2026-07-12T03:02:39Z wp_store start
2026-07-12T03:07:40Z wp_store end rc=0 bytes=591653033 file=wp_store_20260712.sql.gz
2026-07-12T03:07:46Z wp_store weekly copy ok
2026-07-12T03:07:47Z certs start
2026-07-12T03:08:12Z certs end rc=0 bytes=41542052 file=certs_20260712.sql.gz
2026-07-12T03:08:13Z certs weekly copy ok
2026-07-12T03:08:14Z nightly_db finished
2026-07-13T02:15:01Z moodle start
2026-07-13T03:03:00Z moodle end rc=0 bytes=5478800852 file=moodle_20260713.sql.gz
2026-07-13T03:03:01Z wp_store start
2026-07-13T03:08:15Z wp_store end rc=0 bytes=590725441 file=wp_store_20260713.sql.gz
2026-07-13T03:08:16Z certs start
2026-07-13T03:08:41Z certs end rc=0 bytes=41563426 file=certs_20260713.sql.gz
2026-07-13T03:08:42Z nightly_db finished
2026-07-14T02:15:01Z moodle start
2026-07-14T03:03:07Z moodle end rc=0 bytes=5488649013 file=moodle_20260714.sql.gz
2026-07-14T03:03:08Z wp_store start
2026-07-14T03:08:20Z wp_store end rc=0 bytes=592022902 file=wp_store_20260714.sql.gz
2026-07-14T03:08:21Z certs start
2026-07-14T03:08:45Z certs end rc=0 bytes=41611170 file=certs_20260714.sql.gz
2026-07-14T03:08:46Z nightly_db finished
2026-07-15T02:15:01Z moodle start
2026-07-15T03:03:17Z moodle end rc=0 bytes=5496354758 file=moodle_20260715.sql.gz
2026-07-15T03:03:18Z wp_store start
2026-07-15T03:08:34Z wp_store end rc=0 bytes=593095494 file=wp_store_20260715.sql.gz
2026-07-15T03:08:35Z certs start
2026-07-15T03:09:00Z certs end rc=0 bytes=41655037 file=certs_20260715.sql.gz
2026-07-15T03:09:01Z nightly_db finished
2026-07-16T02:15:01Z moodle start
2026-07-16T03:03:04Z moodle end rc=0 bytes=5511091544 file=moodle_20260716.sql.gz
2026-07-16T03:03:05Z wp_store start
2026-07-16T03:08:05Z wp_store end rc=0 bytes=592742374 file=wp_store_20260716.sql.gz
2026-07-16T03:08:06Z certs start
2026-07-16T03:08:31Z certs end rc=0 bytes=41669444 file=certs_20260716.sql.gz
2026-07-16T03:08:32Z nightly_db finished
2026-07-17T02:15:01Z moodle start
2026-07-17T03:03:24Z moodle end rc=0 bytes=5516612891 file=moodle_20260717.sql.gz
2026-07-17T03:03:25Z wp_store start
2026-07-17T03:08:42Z wp_store end rc=0 bytes=593553103 file=wp_store_20260717.sql.gz
2026-07-17T03:08:43Z certs start
2026-07-17T03:09:08Z certs end rc=0 bytes=41736550 file=certs_20260717.sql.gz
2026-07-17T03:09:09Z nightly_db finished
2026-07-18T02:15:01Z moodle start
2026-07-18T03:02:05Z moodle end rc=0 bytes=5524850415 file=moodle_20260718.sql.gz
2026-07-18T03:02:06Z wp_store start
2026-07-18T03:07:21Z wp_store end rc=0 bytes=593439470 file=wp_store_20260718.sql.gz
2026-07-18T03:07:22Z certs start
2026-07-18T03:07:48Z certs end rc=0 bytes=41775785 file=certs_20260718.sql.gz
2026-07-18T03:07:49Z nightly_db finished
2026-07-19T02:15:01Z moodle start
2026-07-19T03:01:24Z moodle end rc=0 bytes=5538587649 file=moodle_20260719.sql.gz
2026-07-19T03:02:14Z moodle weekly copy ok
2026-07-19T03:02:15Z wp_store start
2026-07-19T03:07:30Z wp_store end rc=0 bytes=594313336 file=wp_store_20260719.sql.gz
2026-07-19T03:07:36Z wp_store weekly copy ok
2026-07-19T03:07:37Z certs start
2026-07-19T03:08:02Z certs end rc=0 bytes=41757878 file=certs_20260719.sql.gz
2026-07-19T03:08:03Z certs weekly copy ok
2026-07-19T03:08:04Z nightly_db finished
2026-07-20T02:15:01Z moodle start
2026-07-20T03:03:22Z moodle end rc=0 bytes=5548331680 file=moodle_20260720.sql.gz
2026-07-20T03:03:23Z wp_store start
2026-07-20T03:08:38Z wp_store end rc=0 bytes=593774590 file=wp_store_20260720.sql.gz
2026-07-20T03:08:39Z certs start
2026-07-20T03:09:04Z certs end rc=0 bytes=41781916 file=certs_20260720.sql.gz
2026-07-20T03:09:05Z nightly_db finished
2026-07-21T02:15:01Z moodle start
2026-07-21T02:58:16Z moodle end rc=0 bytes=4944653976 file=moodle_20260721.sql.gz
2026-07-21T02:58:17Z wp_store start
2026-07-21T03:03:20Z wp_store end rc=0 bytes=594852183 file=wp_store_20260721.sql.gz
2026-07-21T03:03:21Z certs start
2026-07-21T03:03:46Z certs end rc=0 bytes=41896895 file=certs_20260721.sql.gz
2026-07-21T03:03:47Z nightly_db finished
2026-07-22T02:15:01Z moodle start
2026-07-22T02:58:26Z moodle end rc=0 bytes=4947734412 file=moodle_20260722.sql.gz
2026-07-22T02:58:27Z wp_store start
2026-07-22T03:03:45Z wp_store end rc=0 bytes=594198163 file=wp_store_20260722.sql.gz
2026-07-22T03:03:46Z certs start
2026-07-22T03:04:11Z certs end rc=0 bytes=41912887 file=certs_20260722.sql.gz
2026-07-22T03:04:12Z nightly_db finished
2026-07-23T02:15:01Z moodle start
2026-07-23T02:57:40Z moodle end rc=0 bytes=4957159328 file=moodle_20260723.sql.gz
2026-07-23T02:57:41Z wp_store start
2026-07-23T03:02:53Z wp_store end rc=0 bytes=595458880 file=wp_store_20260723.sql.gz
2026-07-23T03:02:54Z certs start
2026-07-23T03:03:19Z certs end rc=0 bytes=41917815 file=certs_20260723.sql.gz
2026-07-23T03:03:20Z nightly_db finished
2026-07-24T02:15:01Z moodle start
2026-07-24T02:56:32Z moodle end rc=0 bytes=4965904878 file=moodle_20260724.sql.gz
2026-07-24T02:56:33Z wp_store start
2026-07-24T03:01:36Z wp_store end rc=0 bytes=595274745 file=wp_store_20260724.sql.gz
2026-07-24T03:01:37Z certs start
2026-07-24T03:02:02Z certs end rc=0 bytes=41897752 file=certs_20260724.sql.gz
2026-07-24T03:02:03Z nightly_db finished
2026-07-25T02:15:01Z moodle start
2026-07-25T02:57:37Z moodle end rc=0 bytes=4976228143 file=moodle_20260725.sql.gz
2026-07-25T02:57:38Z wp_store start
2026-07-25T03:02:49Z wp_store end rc=0 bytes=595752158 file=wp_store_20260725.sql.gz
2026-07-25T03:02:50Z certs start
2026-07-25T03:03:15Z certs end rc=0 bytes=42017181 file=certs_20260725.sql.gz
2026-07-25T03:03:16Z nightly_db finished
2026-07-26T02:15:01Z moodle start
2026-07-26T02:57:53Z moodle end rc=0 bytes=4989284443 file=moodle_20260726.sql.gz
2026-07-26T02:58:38Z moodle weekly copy ok
2026-07-26T02:58:39Z wp_store start
2026-07-26T03:03:44Z wp_store end rc=0 bytes=596355537 file=wp_store_20260726.sql.gz
2026-07-26T03:03:50Z wp_store weekly copy ok
2026-07-26T03:03:51Z certs start
2026-07-26T03:04:16Z certs end rc=0 bytes=42014165 file=certs_20260726.sql.gz
2026-07-26T03:04:17Z certs weekly copy ok
2026-07-26T03:04:18Z nightly_db finished
2026-07-27T02:15:01Z moodle start
2026-07-27T02:59:08Z moodle end rc=0 bytes=5003556613 file=moodle_20260727.sql.gz
2026-07-27T02:59:09Z wp_store start
2026-07-27T03:04:24Z wp_store end rc=0 bytes=596109685 file=wp_store_20260727.sql.gz
2026-07-27T03:04:25Z certs start
2026-07-27T03:04:50Z certs end rc=0 bytes=41985139 file=certs_20260727.sql.gz
2026-07-27T03:04:51Z nightly_db finished
2026-07-28T02:15:01Z moodle start
2026-07-28T02:58:32Z moodle end rc=0 bytes=5010785630 file=moodle_20260728.sql.gz
2026-07-28T02:58:33Z wp_store start
2026-07-28T03:03:51Z wp_store end rc=0 bytes=596350378 file=wp_store_20260728.sql.gz
2026-07-28T03:03:52Z certs start
2026-07-28T03:04:17Z certs end rc=0 bytes=42039551 file=certs_20260728.sql.gz
2026-07-28T03:04:18Z nightly_db finished
2026-07-29T02:15:01Z moodle start
2026-07-29T02:58:54Z moodle end rc=0 bytes=5019500805 file=moodle_20260729.sql.gz
2026-07-29T02:58:55Z wp_store start
2026-07-29T03:04:10Z wp_store end rc=0 bytes=596661655 file=wp_store_20260729.sql.gz
2026-07-29T03:04:11Z certs start
2026-07-29T03:04:36Z certs end rc=0 bytes=42080627 file=certs_20260729.sql.gz
2026-07-29T03:04:37Z nightly_db finished
2026-07-30T02:15:01Z moodle start
2026-07-30T02:59:23Z moodle end rc=0 bytes=5033703827 file=moodle_20260730.sql.gz
2026-07-30T02:59:24Z wp_store start

… (the rest is in the original file)
```

## offsite\_files\_video\_jobs.log

[Open the file](inputs/offsite_files_video_jobs.log) · log, 60 KB

```
# Pulled 2026-09-14 08:05 by V. Sims. Three logs pasted one after the other.
# ===================== util01:/var/log/backup/offsite_sync.log =====================
2026-07-01T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-01T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260617.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260617.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260617.sql.gz
upload: /backup/db/daily/certs_20260701.sql.gz
upload: /backup/db/daily/moodle_20260701.sql.gz
upload: /backup/db/daily/wp_store_20260701.sql.gz
2026-07-01T05:32:19Z sync end rc=0
2026-07-02T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-02T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260618.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260618.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260618.sql.gz
upload: /backup/db/daily/certs_20260702.sql.gz
upload: /backup/db/daily/moodle_20260702.sql.gz
upload: /backup/db/daily/wp_store_20260702.sql.gz
2026-07-02T05:32:18Z sync end rc=0
2026-07-03T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-03T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260619.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260619.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260619.sql.gz
upload: /backup/db/daily/certs_20260703.sql.gz
upload: /backup/db/daily/moodle_20260703.sql.gz
upload: /backup/db/daily/wp_store_20260703.sql.gz
2026-07-03T05:32:21Z sync end rc=0
2026-07-04T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-04T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260620.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260620.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260620.sql.gz
upload: /backup/db/daily/certs_20260704.sql.gz
upload: /backup/db/daily/moodle_20260704.sql.gz
upload: /backup/db/daily/wp_store_20260704.sql.gz
2026-07-04T05:32:25Z sync end rc=0
2026-07-05T05:00:01Z prune: removed 6 file(s) from /backup/db
2026-07-05T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260621.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260621.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260621.sql.gz
delete: s3://elmfork-backup/db/weekly/certs_20260531.sql.gz
delete: s3://elmfork-backup/db/weekly/moodle_20260531.sql.gz
delete: s3://elmfork-backup/db/weekly/wp_store_20260531.sql.gz
upload: /backup/db/daily/certs_20260705.sql.gz
upload: /backup/db/daily/moodle_20260705.sql.gz
upload: /backup/db/daily/wp_store_20260705.sql.gz
upload: /backup/db/weekly/certs_20260705.sql.gz
upload: /backup/db/weekly/moodle_20260705.sql.gz
upload: /backup/db/weekly/wp_store_20260705.sql.gz
2026-07-05T05:34:44Z sync end rc=0
2026-07-06T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-06T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260622.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260622.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260622.sql.gz
upload: /backup/db/daily/certs_20260706.sql.gz
upload: /backup/db/daily/moodle_20260706.sql.gz
upload: /backup/db/daily/wp_store_20260706.sql.gz
2026-07-06T05:32:18Z sync end rc=0
2026-07-07T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-07T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260623.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260623.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260623.sql.gz
upload: /backup/db/daily/certs_20260707.sql.gz
upload: /backup/db/daily/moodle_20260707.sql.gz
upload: /backup/db/daily/wp_store_20260707.sql.gz
2026-07-07T05:32:19Z sync end rc=0
2026-07-08T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-08T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260624.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260624.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260624.sql.gz
upload: /backup/db/daily/certs_20260708.sql.gz
upload: /backup/db/daily/moodle_20260708.sql.gz
upload: /backup/db/daily/wp_store_20260708.sql.gz
2026-07-08T05:32:18Z sync end rc=0
2026-07-09T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-09T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260625.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260625.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260625.sql.gz
upload: /backup/db/daily/certs_20260709.sql.gz
upload: /backup/db/daily/moodle_20260709.sql.gz
upload: /backup/db/daily/wp_store_20260709.sql.gz
2026-07-09T05:32:23Z sync end rc=0
2026-07-10T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-10T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260626.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260626.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260626.sql.gz
upload: /backup/db/daily/certs_20260710.sql.gz
upload: /backup/db/daily/moodle_20260710.sql.gz
upload: /backup/db/daily/wp_store_20260710.sql.gz
2026-07-10T05:32:23Z sync end rc=0
2026-07-11T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-11T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260627.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260627.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260627.sql.gz
upload: /backup/db/daily/certs_20260711.sql.gz
upload: /backup/db/daily/moodle_20260711.sql.gz
upload: /backup/db/daily/wp_store_20260711.sql.gz
2026-07-11T05:32:22Z sync end rc=0
2026-07-12T05:00:01Z prune: removed 6 file(s) from /backup/db
2026-07-12T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260628.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260628.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260628.sql.gz
delete: s3://elmfork-backup/db/weekly/certs_20260607.sql.gz
delete: s3://elmfork-backup/db/weekly/moodle_20260607.sql.gz
delete: s3://elmfork-backup/db/weekly/wp_store_20260607.sql.gz
upload: /backup/db/daily/certs_20260712.sql.gz
upload: /backup/db/daily/moodle_20260712.sql.gz
upload: /backup/db/daily/wp_store_20260712.sql.gz
upload: /backup/db/weekly/certs_20260712.sql.gz
upload: /backup/db/weekly/moodle_20260712.sql.gz
upload: /backup/db/weekly/wp_store_20260712.sql.gz
2026-07-12T05:34:48Z sync end rc=0
2026-07-13T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-13T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260629.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260629.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260629.sql.gz
upload: /backup/db/daily/certs_20260713.sql.gz
upload: /backup/db/daily/moodle_20260713.sql.gz
upload: /backup/db/daily/wp_store_20260713.sql.gz
2026-07-13T05:32:28Z sync end rc=0
2026-07-14T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-14T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260630.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260630.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260630.sql.gz
upload: /backup/db/daily/certs_20260714.sql.gz
upload: /backup/db/daily/moodle_20260714.sql.gz
upload: /backup/db/daily/wp_store_20260714.sql.gz
2026-07-14T05:32:21Z sync end rc=0
2026-07-15T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-15T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260701.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260701.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260701.sql.gz
upload: /backup/db/daily/certs_20260715.sql.gz
upload: /backup/db/daily/moodle_20260715.sql.gz
upload: /backup/db/daily/wp_store_20260715.sql.gz
2026-07-15T05:32:19Z sync end rc=0
2026-07-16T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-16T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260702.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260702.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260702.sql.gz
upload: /backup/db/daily/certs_20260716.sql.gz
upload: /backup/db/daily/moodle_20260716.sql.gz
upload: /backup/db/daily/wp_store_20260716.sql.gz
2026-07-16T05:32:19Z sync end rc=0
2026-07-17T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-17T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260703.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260703.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260703.sql.gz
upload: /backup/db/daily/certs_20260717.sql.gz
upload: /backup/db/daily/moodle_20260717.sql.gz
upload: /backup/db/daily/wp_store_20260717.sql.gz
2026-07-17T05:32:24Z sync end rc=0
2026-07-18T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-18T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260704.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260704.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260704.sql.gz
upload: /backup/db/daily/certs_20260718.sql.gz
upload: /backup/db/daily/moodle_20260718.sql.gz
upload: /backup/db/daily/wp_store_20260718.sql.gz
2026-07-18T05:32:30Z sync end rc=0
2026-07-19T05:00:01Z prune: removed 6 file(s) from /backup/db
2026-07-19T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260705.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260705.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260705.sql.gz
delete: s3://elmfork-backup/db/weekly/certs_20260614.sql.gz
delete: s3://elmfork-backup/db/weekly/moodle_20260614.sql.gz
delete: s3://elmfork-backup/db/weekly/wp_store_20260614.sql.gz
upload: /backup/db/daily/certs_20260719.sql.gz
upload: /backup/db/daily/moodle_20260719.sql.gz
upload: /backup/db/daily/wp_store_20260719.sql.gz
upload: /backup/db/weekly/certs_20260719.sql.gz
upload: /backup/db/weekly/moodle_20260719.sql.gz
upload: /backup/db/weekly/wp_store_20260719.sql.gz
2026-07-19T05:34:36Z sync end rc=0
2026-07-20T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-20T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260706.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260706.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260706.sql.gz
upload: /backup/db/daily/certs_20260720.sql.gz
upload: /backup/db/daily/moodle_20260720.sql.gz
upload: /backup/db/daily/wp_store_20260720.sql.gz
2026-07-20T05:32:22Z sync end rc=0
2026-07-21T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-21T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260707.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260707.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260707.sql.gz
upload: /backup/db/daily/certs_20260721.sql.gz
upload: /backup/db/daily/moodle_20260721.sql.gz
upload: /backup/db/daily/wp_store_20260721.sql.gz
2026-07-21T05:32:11Z sync end rc=0
2026-07-22T05:00:01Z prune: removed 3 file(s) from /backup/db
2026-07-22T05:30:01Z sync start /backup/db -> s3://elmfork-backup/db
delete: s3://elmfork-backup/db/daily/certs_20260708.sql.gz
delete: s3://elmfork-backup/db/daily/moodle_20260708.sql.gz
delete: s3://elmfork-backup/db/daily/wp_store_20260708.sql.gz
upload: /backup/db/daily/certs_20260722.sql.gz
upload: /backup/db/daily/moodle_20260722.sql.gz
upload: /backup/db/daily/wp_store_20260722.sql.gz
2026-07-22T05:32:08Z sync end rc=0

… (the rest is in the original file)
```

## s3\_listing\_2026-09-14.csv

[Open the file](inputs/s3_listing_2026-09-14.csv) · CSV table, 6 KB

| Key | Size\_bytes | LastModified\_UTC | StorageClass |
|---|---|---|---|
| db/daily/certs\_20260901.sql.gz | 43118708 | 2026-09-01T05:30:32Z | STANDARD\_IA |
| db/daily/moodle\_20260901.sql.gz | 3291885435 | 2026-09-01T05:30:35Z | STANDARD\_IA |
| db/daily/wp\_store\_20260901.sql.gz | 607561688 | 2026-09-01T05:31:23Z | STANDARD\_IA |
| db/daily/certs\_20260902.sql.gz | 43161908 | 2026-09-02T05:30:24Z | STANDARD\_IA |
| db/daily/moodle\_20260902.sql.gz | 3299152791 | 2026-09-02T05:30:45Z | STANDARD\_IA |
| db/daily/wp\_store\_20260902.sql.gz | 607804013 | 2026-09-02T05:31:20Z | STANDARD\_IA |
| db/daily/certs\_20260903.sql.gz | 43199921 | 2026-09-03T05:30:11Z | STANDARD\_IA |
| db/daily/moodle\_20260903.sql.gz | 3304075342 | 2026-09-03T05:30:48Z | STANDARD\_IA |
| db/daily/wp\_store\_20260903.sql.gz | 606278284 | 2026-09-03T05:31:30Z | STANDARD\_IA |
| db/daily/certs\_20260904.sql.gz | 43200515 | 2026-09-04T05:30:20Z | STANDARD\_IA |
| db/daily/moodle\_20260904.sql.gz | 3311853700 | 2026-09-04T05:30:39Z | STANDARD\_IA |
| db/daily/wp\_store\_20260904.sql.gz | 608390966 | 2026-09-04T05:31:13Z | STANDARD\_IA |
| db/daily/certs\_20260905.sql.gz | 43202043 | 2026-09-05T05:30:33Z | STANDARD\_IA |
| db/daily/moodle\_20260905.sql.gz | 3313992774 | 2026-09-05T05:30:19Z | STANDARD\_IA |
| db/daily/wp\_store\_20260905.sql.gz | 607794370 | 2026-09-05T05:31:54Z | STANDARD\_IA |
| db/daily/certs\_20260906.sql.gz | 43237231 | 2026-09-06T05:30:46Z | STANDARD\_IA |
| db/daily/moodle\_20260906.sql.gz | 3321494317 | 2026-09-06T05:30:23Z | STANDARD\_IA |
| db/daily/wp\_store\_20260906.sql.gz | 607324701 | 2026-09-06T05:31:30Z | STANDARD\_IA |
| db/daily/certs\_20260907.sql.gz | 43310196 | 2026-09-07T05:30:28Z | STANDARD\_IA |
| db/daily/moodle\_20260907.sql.gz | 3331651843 | 2026-09-07T05:30:11Z | STANDARD\_IA |
| db/daily/wp\_store\_20260907.sql.gz | 609164578 | 2026-09-07T05:31:19Z | STANDARD\_IA |
| db/daily/certs\_20260908.sql.gz | 43323767 | 2026-09-08T05:30:41Z | STANDARD\_IA |
| db/daily/moodle\_20260908.sql.gz | 3331803455 | 2026-09-08T05:30:09Z | STANDARD\_IA |
| db/daily/wp\_store\_20260908.sql.gz | 607912796 | 2026-09-08T05:31:20Z | STANDARD\_IA |
| db/daily/certs\_20260909.sql.gz | 43300455 | 2026-09-09T05:30:31Z | STANDARD\_IA |
| db/daily/moodle\_20260909.sql.gz | 3339728328 | 2026-09-09T05:30:49Z | STANDARD\_IA |
| db/daily/wp\_store\_20260909.sql.gz | 609842624 | 2026-09-09T05:31:50Z | STANDARD\_IA |
| db/daily/certs\_20260910.sql.gz | 43389382 | 2026-09-10T05:30:53Z | STANDARD\_IA |
| db/daily/moodle\_20260910.sql.gz | 3345175882 | 2026-09-10T05:30:15Z | STANDARD\_IA |
| db/daily/wp\_store\_20260910.sql.gz | 610046555 | 2026-09-10T05:31:18Z | STANDARD\_IA |
| db/daily/certs\_20260911.sql.gz | 43381988 | 2026-09-11T05:30:51Z | STANDARD\_IA |
| db/daily/moodle\_20260911.sql.gz | 3350637130 | 2026-09-11T05:30:49Z | STANDARD\_IA |
| db/daily/wp\_store\_20260911.sql.gz | 610597248 | 2026-09-11T05:31:42Z | STANDARD\_IA |
| db/daily/certs\_20260912.sql.gz | 43415788 | 2026-09-12T05:30:47Z | STANDARD\_IA |
| db/daily/moodle\_20260912.sql.gz | 3353516895 | 2026-09-12T05:30:24Z | STANDARD\_IA |
| db/daily/wp\_store\_20260912.sql.gz | 609331182 | 2026-09-12T05:31:52Z | STANDARD\_IA |
| db/daily/certs\_20260913.sql.gz | 43517811 | 2026-09-13T05:30:15Z | STANDARD\_IA |
| db/daily/moodle\_20260913.sql.gz | 3362428583 | 2026-09-13T05:30:49Z | STANDARD\_IA |
| db/daily/wp\_store\_20260913.sql.gz | 610058056 | 2026-09-13T05:31:45Z | STANDARD\_IA |
| db/daily/certs\_20260914.sql.gz | 43457383 | 2026-09-14T05:30:08Z | STANDARD\_IA |
| db/daily/moodle\_20260914.sql.gz | 3367148999 | 2026-09-14T05:30:41Z | STANDARD\_IA |
| db/daily/wp\_store\_20260914.sql.gz | 610815424 | 2026-09-14T05:31:32Z | STANDARD\_IA |
| db/weekly/certs\_20260816.sql.gz | 42664460 | 2026-08-16T05:32:13Z | STANDARD\_IA |
| db/weekly/moodle\_20260816.sql.gz | 5214817740 | 2026-08-16T05:32:08Z | STANDARD\_IA |
| db/weekly/wp\_store\_20260816.sql.gz | 602464415 | 2026-08-16T05:32:08Z | STANDARD\_IA |
| db/weekly/certs\_20260823.sql.gz | 42881655 | 2026-08-23T05:32:41Z | STANDARD\_IA |
| db/weekly/moodle\_20260823.sql.gz | 5288730014 | 2026-08-23T05:32:14Z | STANDARD\_IA |
| db/weekly/wp\_store\_20260823.sql.gz | 603814079 | 2026-08-23T05:32:21Z | STANDARD\_IA |
| db/weekly/certs\_20260830.sql.gz | 43068130 | 2026-08-30T05:32:21Z | STANDARD\_IA |
| db/weekly/moodle\_20260830.sql.gz | 3284005967 | 2026-08-30T05:32:35Z | STANDARD\_IA |
| db/weekly/wp\_store\_20260830.sql.gz | 605210386 | 2026-08-30T05:32:20Z | STANDARD\_IA |
| db/weekly/certs\_20260906.sql.gz | 43237231 | 2026-09-06T05:32:44Z | STANDARD\_IA |
| db/weekly/moodle\_20260906.sql.gz | 3321494317 | 2026-09-06T05:32:08Z | STANDARD\_IA |
| db/weekly/wp\_store\_20260906.sql.gz | 607324701 | 2026-09-06T05:32:17Z | STANDARD\_IA |
| db/weekly/certs\_20260913.sql.gz | 43517811 | 2026-09-13T05:32:53Z | STANDARD\_IA |
| db/weekly/moodle\_20260913.sql.gz | 3362428583 | 2026-09-13T05:32:36Z | STANDARD\_IA |
| db/weekly/wp\_store\_20260913.sql.gz | 610058056 | 2026-09-13T05:32:45Z | STANDARD\_IA |
| restic/files01/config | 155 | 2023-03-02T20:11:04Z | STANDARD |
| restic/files01/data/ (13,418 objects, rolled up) | 229418220113 | 2026-09-14T07:10:02Z | STANDARD |

… (24 more rows in the original file)
