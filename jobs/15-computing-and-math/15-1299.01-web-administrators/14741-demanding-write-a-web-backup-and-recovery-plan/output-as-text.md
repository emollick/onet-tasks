# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Backup\_and\_Recovery\_Plan\_v2.0.docx

[Open the file](output/Backup_and_Recovery_Plan_v2.0.docx) · Word document, 51 KB

Elm Fork Trades Institute. Replaces v1.2. Based on records to Monday, September 14, 2026. All times Central.

**If the Dallas building were lost at 6 p.m. today,** we would get back grades and enrollments as they stood on August 22, and none of the photographs, course files or activity records. It would take about 11 days. Someone with our administrator sign-ins could leave us nothing at all. Version 1.2 promised 24 hours of loss and 8 hours of downtime; that was wrong.

**With the changes in this plan,** losing Dallas costs at most 2 h 45 min of records and 9 h 25 min of downtime. Exhibit C allows 4 hours and 24 hours. These are estimates until we prove them in October.

##### What you must decide

|     | **Decision**                          | **Why**                                                                                                                                                                                                                                 | **I recommend**                            |
|-----|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| 1   | Let me start changing the servers     | The first repairs have dates, below, and cost nothing. If any is finished before you sign the letter to Gerald, the letter must be changed first                                                                                        | Yes, the day you read this                 |
| 2   | When the letter to Gerald goes        | It is also our notice that we fall short. Exhibit C gives five business days from learning it. Our survey was September 11                                                                                                              | Friday, September 18, not his September 21 |
| 3   | \$231 a month, and \$75 once          | Inside the \$275. The \$75 is outside it: \$20 for envelopes and \$55 Amazon charges to move data for the October exercise                                                                                                              | Yes                                        |
| 4   | 9 more hours of my time by October 16 | The changes need 51 hours and we have 42. The 9 hours buy the October restore exercise. Without it we cannot cure by November 2, even if everything works                                                                               | Yes                                        |
| 5   | Who may act, and who answers at night | Today only I would be called. Vernon does not cover nights and is away October 19 to 30. Let either of us move to Pflugerville without waiting for you, and choose an off-site place for the second envelope that we can reach at night | Yes to both; you name a third person       |

##### What cannot wait

| **By**                  | **Do this**                                                                         | **Or else**                                                                                        |
|-------------------------|-------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Now                     | Repair the nightly course database copy                                             | It has been cut short for 20 nights. Nobody was told, because the job reports success              |
| Fri, Sept 18            | Change the shared passwords and seal them, with the course-file key, outside Dallas | We would be locked out of our own copies. I find no record that they were changed after Wayne left |
| Tue, Sept 22, 9:32 a.m. | Save the database change logs from August 23 on                                     | After this a mistake could put the course site back to August 22 for good                          |
| Sat, Sept 26, midnight  | Save the August 22 copy                                                             | Our own cleanup deletes the last complete copy                                                     |
| Wed, Sept 30            | Stop deleting activity after one year                                               | From October 1 we start losing the proof behind 1,940 Trust completions                            |

Not everyone gets what they asked for in August. Section 4 says who, and why.

#### 1. What comes back, as of when, and how long

"Today" is a loss at 6 p.m. on Monday, September 14. "After" is a loss at 6 p.m. on Friday, October 16, with every recommended change in. Times run from the loss until people can use the service again. Each is worked step by step in the workbook. The April exercise measured the loading speeds; the totals are my estimates.

##### A mistake or a bad update wrecks the data

The whole database is ruined and we put it back to the moment before. The servers are fine.

|                                               | **Today**             |             | **After the changes** |             |
|-----------------------------------------------|-----------------------|-------------|-----------------------|-------------|
|                                               | **As of**             | **Back in** | **As of**             | **Back in** |
| Course site: grades, enrollments, completions | Sept 14, 6:00 p.m.    | 39 h 25 min | 6:00 p.m. that day    | 7 h 45 min  |
| Course site: photographs and course files     | Sept 14, 1:30 a.m.    | 3 h         | 4:00 p.m. that day    | 3 h 5 min   |
| Course site: activity records                 | Sept 14, 6:00 p.m. \* | 39 h 25 min | 6:00 p.m. that day    | 7 h 45 min  |
| Storefront                                    | Sept 14, 6:00 p.m.    | 2 h 40 min  | 6:00 p.m. that day    | 2 h 20 min  |
| Certificate lookup                            | Sept 14, 6:00 p.m.    | 2 h 15 min  | 6:00 p.m. that day    | 2 h         |
| Video, open courses                           | Sept 1, 3:00 a.m.     | 22 h 55 min | 1:00 a.m. that day    | 3 h 10 min  |
| Video, closed courses                         | Sept 1, 3:00 a.m.     | 22 h 55 min | 1:00 a.m. that day    | 20 h 50 min |
| Website code and shop pictures                | Sept 13, 3:00 a.m.    | 1 h 20 min  | 1:00 a.m. that day    | 1 h 35 min  |

\* Today, activity comes back only from August 15 on. Anything earlier: nothing.

Today's course site route starts from August 22 and replays 23 days of changes. It has never been tried at that length, and it closes on September 22.

##### One server is lost

The server and its boot disk are gone. Its data disk is a separate device at Stemmons and can be moved to a new server, so nothing is reloaded. We have not tried this. Version 1.2 said the Sunday snapshot holds the database. It has not since May 9, when the database moved to its own disk.

|                                               | **Today**          |             | **After the changes** |             |
|-----------------------------------------------|--------------------|-------------|-----------------------|-------------|
|                                               | **As of**          | **Back in** | **As of**             | **Back in** |
| Course site: grades, enrollments, completions | Sept 14, 6:00 p.m. | 1 h 35 min  | 6:00 p.m. that day    | 1 h 35 min  |
| Course site: photographs and course files     | Sept 14, 6:00 p.m. | 1 h 35 min  | 6:00 p.m. that day    | 1 h 35 min  |
| Course site: activity records                 | Sept 14, 6:00 p.m. | 1 h 35 min  | 6:00 p.m. that day    | 1 h 35 min  |
| Storefront                                    | Sept 14, 6:00 p.m. | 1 h 35 min  | 6:00 p.m. that day    | 1 h 35 min  |
| Certificate lookup                            | Sept 14, 6:00 p.m. | 1 h 35 min  | 6:00 p.m. that day    | 1 h 35 min  |
| Video, open courses                           | Sept 14, 6:00 p.m. | 1 h 35 min  | 6:00 p.m. that day    | 1 h 35 min  |
| Video, closed courses                         | Sept 14, 6:00 p.m. | 1 h 35 min  | 6:00 p.m. that day    | 1 h 35 min  |
| Website code and shop pictures                | Sept 13, 3:00 a.m. | 1 h 20 min  | 1:00 a.m. that day    | 1 h 35 min  |

**If the database disk goes too:** today we get grades and enrollments of Aug 22, 9:15 p.m. in 7 h, and activity records: nothing. After the changes, both as of 5:45 p.m. in 8 h 20 min.

##### The Dallas building is lost

Today the vault, the Stemmons sign-in and support PIN, the Amazon key and the key to the course files are all in that building. The Amazon account is still in Wayne's name, with its code on his phone. Most of the 11 days is spent getting in; I allowed Amazon 5 working days.

|                                               | **Today**          |             | **After the changes** |             |
|-----------------------------------------------|--------------------|-------------|-----------------------|-------------|
|                                               | **As of**          | **Back in** | **As of**             | **Back in** |
| Course site: grades, enrollments, completions | Aug 22, 9:15 p.m.  | 11 days     | 5:45 p.m. that day    | 9 h 25 min  |
| Course site: photographs and course files     | Nothing            | Never       | 4:00 p.m. that day    | 9 h 25 min  |
| Course site: activity records                 | Nothing            | Never       | 5:45 p.m. that day    | 9 h 25 min  |
| Storefront                                    | Sept 13, 9:43 p.m. | 11 days     | 5:45 p.m. that day    | 4 h 5 min   |
| Certificate lookup                            | Sept 13, 9:49 p.m. | 11 days     | 5:45 p.m. that day    | 3 h 40 min  |
| Video, open courses                           | Sept 1, 3:00 a.m.  | 11 days     | 1:00 a.m. that day    | 9 h 25 min  |
| Video, closed courses                         | Sept 1, 3:00 a.m.  | 11 days     | 1:00 a.m. that day    | 22 h 5 min  |
| Website code and shop pictures                | Nothing            | Never       | 1:00 a.m. that day    | 4 h 5 min   |

Today "11 days" means a plain site: our theme, the Trust roster job, the lookup page and the shop pictures have no copy outside Dallas. Orders after the last copy can be re-entered from Stripe.

##### Someone is loose with administrator sign-ins

Today one Stemmons sign-in can delete every server and snapshot, and one Amazon key can delete every copy in Ohio. After the changes, a locked copy in a separate account cannot be deleted by anyone for 35 days. The time allows 4 hours to shut the person out, then one person building new servers through the night.

|                                               | **Today** |             | **After the changes** |             |
|-----------------------------------------------|-----------|-------------|-----------------------|-------------|
|                                               | **As of** | **Back in** | **As of**             | **Back in** |
| Course site: grades, enrollments, completions | Nothing   | Never       | 5:45 p.m. that day    | 14 h 55 min |
| Course site: photographs and course files     | Nothing   | Never       | 4:00 p.m. that day    | 14 h 55 min |
| Course site: activity records                 | Nothing   | Never       | 5:45 p.m. that day    | 14 h 55 min |
| Storefront                                    | Nothing   | Never       | 5:45 p.m. that day    | 13 h 25 min |
| Certificate lookup                            | Nothing   | Never       | 5:45 p.m. that day    | 13 h 25 min |
| Video, open courses                           | Nothing   | Never       | 1:00 a.m. that day    | 14 h 55 min |
| Video, closed courses                         | Nothing   | Never       | 1:00 a.m. that day    | 23 h 50 min |
| Website code and shop pictures                | Nothing   | Never       | 1:00 a.m. that day    | 13 h 25 min |

If they were inside before 6 p.m., we go back to just before they arrived. The locked copies reach back 35 days. Stripe still holds our payments, and the Trust holds its nightly rosters.

#### 2. Why today's figures are so low

| **Version 1.2 said**                         | **What the records show**                                                                                                                                                                                                                                                                                                                                        |
|----------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The course database is copied every night    | It stopped at about 60 percent from the evening of August 25. That day MySQL was raised to take larger items, for the EL-226 page. The copying program kept its old limit, so it fails at that page and drops every table after it: accounts, enrollments, quiz attempts. The log still says it worked. The September 3 staging trial failed for the same reason |
| (Not mentioned)                              | The activity record has been left out of every copy since November 2024. It exists only on the live server. The April exercise used an empty one                                                                                                                                                                                                                 |
| The Amazon bucket keeps old versions         | Turned off January 22 to save about \$49 a month                                                                                                                                                                                                                                                                                                                 |
| Passwords are in the vault                   | The vault runs in the Dallas building and has no copy outside it                                                                                                                                                                                                                                                                                                 |
| Copies are taken at 2:15 a.m.                | The database server keeps UTC. It is 9:15 p.m. Central, in the busiest hours                                                                                                                                                                                                                                                                                     |
| Order new servers at Stemmons Austin         | Without a reservation, typically two business days, weekdays only                                                                                                                                                                                                                                                                                                |
| Recovery takes 8 hours; April showed under 4 | April took 9 h 15 min from first step to last check, with a server already built, in the same building, using the Dallas database copy                                                                                                                                                                                                                           |

#### 3. What I recommend

| **Done by** | **No.** | **Change**                                                                                         | **What it buys**                                                                          | **Hours** | **Who** | **Cost**  |
|-------------|---------|----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|-----------|---------|-----------|
| Sept 18     | 16      | Change the shared passwords, then seal recovery sign-ins in two places                             | A way in when the vault is gone. Includes the course-file password                        | 1         | Web     | \$20 once |
| Sept 22     | 1       | Repair the nightly database job; prove it with a trial load                                        | A complete course database each night                                                     | 4         | Web     | storage   |
| Sept 22     | 2       | Stop the one-year deletion; copy the activity log out of Dallas                                    | Activity Evidence survives, and is kept (C-4). The setting itself is changed September 18 | 3         | Web     | storage   |
| Sept 25     | 14      | Take over the accounts in Wayne's name                                                             | Control of the Amazon account and the domain                                              | 3         | Web     | 0         |
| Sept 25     | 13      | Outside monitor with phone alerts                                                                  | Someone is told at night. Today's monitor is in the Dallas building                       | 1         | Web     | \$12      |
| Oct 2       | 4       | Second Amazon account; every copy locked for 35 days                                               | The protected copy (C-3)                                                                  | 9         | Web     | storage   |
| Oct 2       | A       | Copy website code, settings and the vault to the locked account nightly (my addition and estimate) | The shop, the lookup and our plugin survive an intruder                                   | 2         | Web     | storage   |
| Oct 2       | 8       | Copy the four boot disks to Pflugerville weekly                                                    | Saves 10 h 40 min of rebuilding. First copy Sunday, October 4                             | 2         | Vernon  | \$32      |
| Oct 7       | 3       | Send database change logs out every 15 minutes                                                     | 4-hour Recovery Point for records                                                         | 6         | Web     | storage   |
| Oct 7       | 5       | Copy course files every 2 hours                                                                    | 4-hour Recovery Point for photographs                                                     | 2         | Web     | storage   |
| Oct 9       | 6       | Store video as separate files, open courses readable at once                                       | Video in about 2 hours in place of 22                                                     | 3         | Web     | storage   |
| Oct 9       | 7       | Standby Reservation, with network and firewall at Pflugerville                                     | Servers in 30 minutes in place of 2 business days                                         | 5         | Vernon  | \$165     |
| Oct 15      | 15      | Full restore exercise at Pflugerville from the Ohio copy                                           | The only proof C-7 accepts as a cure of C-2                                               | 10        | Both    | \$55 once |
|             |         | **Total**                                                                                          | **\$231 a month, with \$22 for storage and requests. \$75 once**                          | **51**    |         |           |

Numbers are those on Vernon and Jonathan's options sheet. Line A is mine. "Web" is the web administrator. Prices are before tax. The old Amazon storage (\$16 a month) stays until the new copies pass the exercise.

**If you release no more hours:** everything but the exercise fits, in 41 hours. Vernon would take changes 6 and A. We would have the protection and no proof of it, and Exhibit C accepts only proof.

**What I left out, and why**

- **Stemmons Managed Backup, \$289 a month.** Over the limit by itself. It copies nightly, so it misses 4 hours. Restore requests after 2 p.m. wait until the next business day. One Stemmons sign-in can delete it, so it fails C-3. It covers 2 TB, and our data is already above that.

- **Live database copy in Austin, \$228 a month.** With the reservation that is \$393. It needs 14 of Vernon's hours and he has 12. It would also copy a mistake within seconds.

- **Hosted password vault, \$30 a month and 6 hours.** The sealed envelopes do the part recovery needs for \$20 and 1 hour.

- **Snapshots of the database disk, \$15 a month and 1 hour.** The money is there; the hour is not. It is the first thing I would add later, to shorten recovery from a mistake.

#### 4. Who does not get what they asked for

| **Who**          | **Asked for**                                                               | **Answer**                                                                                                                                                                                                                                                                               |
|------------------|-----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Diana Lane       | Storefront back in 4 hours in any event; no more than 1 hour of orders lost | **No on the 4 hours.** Losing Dallas takes 4 h 5 min and an intruder 13 h 25 min. A second shop kept running is the only sure way, and the \$44 a month left over will not buy it. Her team can take phone orders with Stripe links from the first minute. **Yes on orders:** 15 minutes |
| Andrea Papadakis | All 1.6 TB of video on the first day                                        | **Open courses, yes,** with the course site. **Closed courses, not promised.** They are in slow storage and come last, about 22 h 5 min after a loss of Dallas. They are closed to enrollment                                                                                            |
| Vernon Sims      | A live database copy in Austin                                              | **No.** Cost, hours, and it does not meet C-3                                                                                                                                                                                                                                            |
| Jonathan Dunn    | Managed Backup in place of everything else                                  | **No.** It costs more than he released and fails Exhibit C three ways                                                                                                                                                                                                                    |
| Lauren Daniels   | Lookup back the same working day; activity reports; photographs kept        | **Yes on the first two.** Lookup comes back first, in 3 h 40 min. **Photographs, nearly:** up to 2 h 45 min of uploads may have to be sent again                                                                                                                                         |

#### 5. Working procedure: the Dallas building is lost

**For whoever is on call. You do not need anyone's permission to start.** It works once changes 3 to 8, 16 and A are in (October 9). Until then, see the end of this section. The bucket elmfork-protected and the scripts holding.sh and thaw_closed.sh are made in those changes and do not exist yet. Nobody has run these steps; the October exercise is their first test. Clock times assume a loss at 6:00 p.m.; "T+" is time since the loss.

**Latest start: T+15 h 35 min.** Start the steps after that and we miss the Trust's 24 hours. A weeknight loss picked up at 8 a.m. still makes it, in 22 h 25 min. A Friday night loss left until Monday does not.

| **Step** | **What**                                                | **T+**        | **Clock**               | **Done when**                                          |
|----------|---------------------------------------------------------|---------------|-------------------------|--------------------------------------------------------|
| 1        | Confirm, declare, open the envelope, tell people        | 0:00 to 1:00  | 6:00 p.m. to 7:00 p.m.  | You have every sign-in on the list                     |
| 2        | Draw the reservation; start four servers                | 1:00 to 1:45  | 7:00 p.m. to 7:45 p.m.  | All four answer by SSH                                 |
| 3        | Stop old jobs; make disks; start MySQL and file share   | 1:45 to 2:15  | 7:45 p.m. to 8:15 p.m.  | df -h shows every disk                                 |
| 4        | Change the DNS addresses                                | 2:15 to 2:20  | 8:15 p.m. to 8:20 p.m.  | dig shows the new address                              |
| 5        | Certificate lookup back                                 | 2:15 to 3:40  | 8:15 p.m. to 9:40 p.m.  | A known certificate is found                           |
| 6        | Storefront back                                         | 2:15 to 4:05  | 8:15 p.m. to 10:05 p.m. | A test order goes through                              |
| 7        | Course database and activity log loaded, rolled forward | 2:15 to 7:45  | 8:15 p.m. to 1:45 a.m.  | Both loads and the roll-forward end without error      |
| 8        | Photographs, course files, open-course video            | 2:15 to 4:25  | 8:15 p.m. to 10:25 p.m. | File counts match                                      |
| 9        | Course site checked and opened                          | 7:20 to 9:25  | 1:20 a.m. to 3:25 a.m.  | A test completion is recorded. **Recovery Time stops** |
| 10       | Closed-course video                                     | 2:15 to 22:05 | 8:15 p.m. to 4:05 p.m.  | Copy ends                                              |
| 11       | Restart the backups; tell the Trust                     | After 9       | After 3:25 a.m.         | A new full copy is in Ohio                             |

##### In the envelope

Stemmons sign-in, its code key and the support PIN. Cloudflare sign-in and its code key. The read-only Amazon restore key. The course-file (restic) password. MySQL root password. Vault sign-in. The two public addresses reserved at Pflugerville. The web administrator's phone number, which is not in our files and must be added. One copy is in Judith's office safe, one off site.

##### Step 1. Confirm and declare

- Call Stemmons, 214-555-0180, and give the PIN. Ask: is the whole Dallas site down, and is there a time for its return?

- **Declare if** they say it is lost, or cannot promise it back within 6 hours, or have said nothing by T+1:00. Write down the time of the loss.

- Call Judith, 214-555-0121. If she does not answer, carry on. She tells Gerald, Lauren, Andrea, and Diana, whose team starts phone orders with Stripe links. Tell Gerald that tonight's roster will miss 11:59 p.m.

##### Step 2. Start the servers

In the Stemmons console choose site AUS1, then the Standby Reservation. Start each server from its newest image, with its blank disk attached at the same time. A server started without its disk may stop while booting.

| **Server** | **Size**      | **Private address** | **Data disk**           |
|------------|---------------|---------------------|-------------------------|
| web01      | 4 vCPU, 16 GB | 10.20.4.11          | none                    |
| db01       | 4 vCPU, 32 GB | 10.20.4.12          | 250 GB                  |
| files01    | 2 vCPU, 8 GB  | 10.20.4.13          | **2,400 GB**, not 3,000 |
| util01     | 2 vCPU, 4 GB  | 10.20.4.14          | 500 GB                  |

The reservation covers 3,500 GB. Our Dallas disks add up to 3,750 GB, so files01 must be smaller here. Its data needs about 1,850 GB.

##### Step 3. Stop old jobs first, then make the disks

**Do this before anything else.** The images wake up believing they are in Dallas. Their jobs would copy empty disks over good records and send the Trust an empty roster.

[TABLE]

Run lsblk to find the blank disk. It should be vdb. If it is not, use the name you see.

[TABLE]

On db01, files01 and web01, create /root/.aws-restore with the restore key from the envelope. If a server restarts later, mount its data disk again by hand: /etc/fstab still names the Dallas disk.

##### Step 4. DNS

In Cloudflare, change the A records for elmforktrades.com, www, learn and verify to web01's new public address, and vault and status to util01's. In the TXT record starting "v=spf1", replace 203.0.113.41 with web01's new address, or our mail will be refused. **Leave the MX record alone.** Check: dig +short verify.elmforktrades.com @1.1.1.1

##### Steps 5, 6 and 7. Databases, on db01

Use a separate window (tmux) for each load. Start all four together. Set DAY to the newest folder in the bucket; a 6 p.m. loss uses that morning's.

[TABLE]

As each of the first three loads ends, roll that database forward. Do not wait for the activity log.

[TABLE]

**Lookup, open first:** on web01 run /root/holding.sh off verify, look up two known certificates, and tell Judith. **Shop next:** /root/holding.sh off www, place one test order and refund it, and tell Diana the time of the last order we hold. She re-enters later ones from Stripe.

##### Step 8. Files and video

Start the first two on files01 together. They do not slow each other. Ask for the closed-course video now; it takes up to 12 hours to thaw.

[TABLE]

##### Step 9. Check and open the course site

[TABLE]

Lauren checks, or you do if she cannot be reached: sign in as a test learner; resume an Exhibit A course; play a video to the end; take its quiz; record a completion and see its certificate number; open a photograph sent that day; open the gradebook; **run an activity report for one Trust learner from October 2025.** If all pass, run /root/holding.sh off learn. Write down the time. Tell Judith.

##### Steps 10 and 11. Afterwards

- Roster: on web01 run sudo -u www-data php /var/www/learn/local/trustroster/cli/push.php. If the Trust's server refuses us, our address has changed; ask Gerald to allow the new one. Then put the full moodle job file back.

- Closed courses, after the thaw: aws s3 sync s3://elmfork-protected/video/closed /srv/video/closed --force-glacier-transfer

- Backups: set SITE=aus1 in /opt/backup/site.conf on db01, files01, util01 and web01, so new copies stay apart from the old. Put the backup job files back. Run /opt/backup/nightly_db.sh once by hand.

- Cost while we are there: about \$597 a month at Stemmons, and about \$193 once to Amazon.

##### If something goes wrong

| **What you see**                                                | **Do this**                                                                                          |
|-----------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| Stemmons console will not let you in                            | Call 214-555-0180 with the PIN. They can also do the work, at \$145 an hour                          |
| A dump does not end with "Dump completed"                       | Use the folder from the day before and both days' change logs. Adds about 1 h 30 min                 |
| Roll-forward stops: table does not exist                        | The log schema was not loaded. Run the moodle_log_schema.sql line, then start the roll-forward again |
| A command or script in /root is missing                         | The image is old. Scripts are also in the web01 file copy, under /etc/recovery                       |
| You are past the latest start, or a step runs over 2 hours late | Tell Judith at once. She must tell Gerald before the 24 hours end                                    |

##### If Dallas is lost before October 9

From September 22, with the envelopes sealed and the nightly copy repaired, do this. Sign in to Stemmons and order four servers at Pflugerville, typically two business days. Build them by hand in the order db01, files01, web01, util01 (10 h 40 min in all). Load the newest nightly copy from Ohio and restore the course files with the key in the envelope. Ask Amazon to thaw the September video file on the first day. Website code comes back from Ohio only after October 2. Before September 22 there is no working procedure, only the 11-day estimate in section 1.

#### 6. Dates through November 2

| **When**                 | **What**                                                                                                                                               | **Who**     |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| By Fri, Sept 18          | Letter to Gerald goes. Server freeze lifted. Deletion of activity stopped. August 22 copy and change logs saved. Envelopes sealed. Reservation ordered | Judith; Web |
| Mon, Sept 21             | Exercise booked with Stemmons. September 28 is the last day for an October 13 start                                                                    | Vernon      |
| Tue, Sept 22             | Nightly copy repaired, activity included, trial-loaded on staging                                                                                      | Web         |
| Fri, Sept 25             | Accounts out of Wayne's name. Ask Wayne first, 214-555-0143; his phone has the Amazon code. Outside monitor on                                         | Web; Judith |
| Fri, Oct 2               | Locked copy complete. Website code and vault copied. First images go to Pflugerville that Sunday                                                       | Web; Vernon |
| Fri, Oct 9               | 15-minute change logs, 2-hour file copies, video stored as separate files, Pflugerville network ready                                                  | Web; Vernon |
| Tue to Thu, Oct 13 to 15 | Exercise. Vernon runs section 5 from the page. I watch and keep the times. A second try fits inside the 72 hours                                       | Vernon; Web |
| Fri, Oct 16              | Result to Gerald. Figures in this plan replaced with measured ones                                                                                     | Judith      |
| Mon, Nov 2               | Last day to cure. I could repeat the exercise alone while Vernon is away, at normal hourly rates                                                       | Web         |

#### 7. What still worries me

- **Nights and October 19 to 30.** If I cannot be reached then, nobody is bound to start. That is decision 5.

- **Stemmons itself.** Dallas and Pflugerville are one account. If Stemmons suspends it for abuse or a late payment, both stop until they release it. We would still have the records in Ohio and nowhere ready to run them.

- **The estimates.** Not yet measured: the size of the activity log when copied (I used 7.5 GB), four database loads side by side, and every assumption marked A in the workbook. The exercise measures them.

- **The fault in the nightly copy.** I worked it out from the logs, the sizes and the failed staging load. I have not opened the files.

- **When the five days began.** I counted from the September 11 survey. Our log shows the failed staging load on September 3, put down then as a staging fault. If Gerald asks, that is the honest answer. You may want counsel to read the letter.

- **Disk space.** Once activity is kept for five years, db01's disk fills in early 2028. Another 250 GB is \$20 a month.

- **Staging** is not in the weekly snapshot. Losing it costs no records.

#### 8. People and upkeep

| **Who**           | **For**                                    | **Reach**                                             |
|-------------------|--------------------------------------------|-------------------------------------------------------|
| Web Administrator | All recovery work                          | Number to be added here and in the envelopes          |
| Vernon Sims       | Recovery when the web administrator is out | 214-555-0166, weekdays 8 to 6, answers within 4 hours |
| Stemmons support  | Servers, network, reservation              | 214-555-0180, any hour, PIN needed                    |
| Judith Hussain    | Telling clients and staff                  | 214-555-0121                                          |

Each week, check that last night's copy is complete and not smaller than the week before. Each quarter, and whenever a password changes, replace the envelopes. Each September, run the exercise before the annual statement to the Trust. Review this plan after every exercise.

## Backup\_and\_Recovery\_Workings\_v2.0.xlsx

[Open the file](output/Backup_and_Recovery_Workings_v2.0.xlsx) · Excel workbook, 57 KB

**Sheet: Results**

| What comes back, as of when, and how long it takes |   |   |   |   |   |
|---|---|---|---|---|---|
| Every figure in the plan's four event tables. All cells are formulas that read the other sheets. Times are Central. "Today" is a loss at 6:00 p.m. on Monday, September 14, 2026. "After" is a loss at 6:00 p.m. on Friday, October 16, 2026, with all the recommended changes in. Times are rounded up to … |   |   |   |   |   |
| A. Data wrecked by a mistake or a bad update |   |   |   |   |   |
| What | Today: as of | Today: time | After: as of | After: time | Note |
| Course site: grades, enrollments, completions | 2026-09-14 18:00 | 1 day, 15:25:00 | 2026-10-16 18:00 | 7:45:00 | Today's route closes September 22 at 9:32 a.m.; after that it is August 22, 9:15 p.m. |
| Course site: photographs and course files | 2026-09-14 01:30 | 3:00:00 | 2026-10-16 16:00 | 3:05:00 | After: the 4:00 p.m. copy |
| Course site: activity records | 2026-09-14 18:00 | 1 day, 15:25:00 | 2026-10-16 18:00 | 7:45:00 | Today only from August 15, 12:04 p.m. on. Everything earlier: nothing |
| Storefront | 2026-09-14 18:00 | 2:40:00 | 2026-10-16 18:00 | 2:20:00 |   |
| Certificate lookup | 2026-09-14 18:00 | 2:15:00 | 2026-10-16 18:00 | 2:00:00 |   |
| Video, open courses | 2026-09-01 03:00 | 22:55:00 | 2026-10-16 01:00 | 3:10:00 |   |
| Video, closed courses | 2026-09-01 03:00 | 22:55:00 | 2026-10-16 01:00 | 20:50:00 |   |
| Website code and shop pictures | 2026-09-13 03:00 | 1:20:00 | 2026-10-16 01:00 | 1:35:00 |   |
| B. One server lost |   |   |   |   |   |
| What | Today: as of | Today: time | After: as of | After: time | Note |
| Course site: grades, enrollments, completions | 2026-09-14 18:00 | 1:35:00 | 2026-10-16 18:00 | 1:35:00 | The data disk survives the server. If it does not, see the two lines below |
| Course site: photographs and course files | 2026-09-14 18:00 | 1:35:00 | 2026-10-16 18:00 | 1:35:00 |   |
| Course site: activity records | 2026-09-14 18:00 | 1:35:00 | 2026-10-16 18:00 | 1:35:00 |   |
| Storefront | 2026-09-14 18:00 | 1:35:00 | 2026-10-16 18:00 | 1:35:00 |   |
| Certificate lookup | 2026-09-14 18:00 | 1:35:00 | 2026-10-16 18:00 | 1:35:00 |   |
| Video, open courses | 2026-09-14 18:00 | 1:35:00 | 2026-10-16 18:00 | 1:35:00 |   |
| Video, closed courses | 2026-09-14 18:00 | 1:35:00 | 2026-10-16 18:00 | 1:35:00 |   |
| Website code and shop pictures | 2026-09-13 03:00 | 1:20:00 | 2026-10-16 01:00 | 1:35:00 |   |
| If db01's data disk goes too: grades, enrollments, completions | 2026-08-22 21:15 | 7:00:00 | 2026-10-16 17:45 | 8:20:00 |   |
| If db01's data disk goes too: activity records | Nothing | Never | 2026-10-16 17:45 | 8:20:00 |   |
| C. The Dallas building lost |   |   |   |   |   |
| What | Today: as of | Today: time | After: as of | After: time | Note |
| Course site: grades, enrollments, completions | 2026-08-22 21:15 | 11 | 2026-10-16 17:45 | 9:25:00 | Today: estimate with no tested route |
| Course site: photographs and course files | Nothing | Never | 2026-10-16 16:00 | 9:25:00 | Today: copy is in Ohio, password is in Dallas |
| Course site: activity records | Nothing | Never | 2026-10-16 17:45 | 9:25:00 |   |
| Storefront | 2026-09-13 21:43 | 11 | 2026-10-16 17:45 | 4:05:00 | Today: orders only. Shop rebuilt plain. Later orders re-entered from Stripe |
| Certificate lookup | 2026-09-13 21:49 | 11 | 2026-10-16 17:45 | 3:40:00 | Today: records only. Page rewritten |
| Video, open courses | 2026-09-01 03:00 | 11 | 2026-10-16 01:00 | 9:25:00 | After: with the course site |
| Video, closed courses | 2026-09-01 03:00 | 11 | 2026-10-16 01:00 | 22:05:00 |   |
| Website code and shop pictures | Nothing | Never | 2026-10-16 01:00 | 4:05:00 |   |
| D. Someone loose with administrator sign-ins |   |   |   |   |   |
| What | Today: as of | Today: time | After: as of | After: time | Note |
| Course site: grades, enrollments, completions | Nothing | Never | 2026-10-16 17:45 | 14:55:00 | Today one person with our sign-ins can delete every copy |
| Course site: photographs and course files | Nothing | Never | 2026-10-16 16:00 | 14:55:00 |   |
| Course site: activity records | Nothing | Never | 2026-10-16 17:45 | 14:55:00 |   |
| Storefront | Nothing | Never | 2026-10-16 17:45 | 13:25:00 | Stripe still holds the payments |
| Certificate lookup | Nothing | Never | 2026-10-16 17:45 | 13:25:00 | The Trust holds its own nightly rosters |
| Video, open courses | Nothing | Never | 2026-10-16 01:00 | 14:55:00 |   |
| Video, closed courses | Nothing | Never | 2026-10-16 01:00 | 23:50:00 |   |
| Website code and shop pictures | Nothing | Never | 2026-10-16 01:00 | 13:25:00 |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue marks a typed-in number, here and on every sheet. Everything else is worked out. Kind: M = measured here, S = supplier's stated figure or price, A = my assumption. Change a blue cell and every sheet follows. |   |   |   |   |   |
| Name | What it is | Value | Unit | Kind | Where it comes from |
| Moment of loss |   |   |   |   |   |
| T\_now | Loss, today case | 2026-09-14 18:00 | Central | A | The question asked: 6 p.m. on the day of the request |
| T\_after | Loss, after the changes are in | 2026-10-16 18:00 | Central | A | Last day for the changes |
| Measured speeds |   |   |   |   |   |
| ld\_gb | Moodle dump loaded on April 18 | 4.62 | GB compressed | M | Restore exercise, load step |
| ld\_min | Time that load took | 201 | min | M | Restore exercise, 09:20 to 12:41. One stream, cannot be split; time follows size |
| wp\_gb | Storefront dump loaded on April 18 | 0.56 | GB compressed | M | Restore exercise |
| wp\_min | Time that load took | 24 | min | M | Restore exercise, 12:45 to 13:09 |
| rf\_h | Changes rolled forward on April 18 | 18 | hours | M | Restore exercise. Dump taken 9:15 p.m. April 17, rolled to 3:15 p.m. April 18 |
| rf\_min | Time the roll-forward took | 65 | min | M | Restore exercise, 15:20 to 16:25. Includes one failed first try, so it is on the slow side |
| sm\_mbs | Many small files from S3 (restic) | 30 | MB/s | M | Restore exercise, 171 GB in 95 min, steady |
| lg\_gb | Large test file from S3 | 20 | GB | M | Restore exercise |
| lg\_s | Time for that file | 445 | seconds | M | Restore exercise, 7 min 25 s. Same speed alongside another restore |
| chk\_full | Full course site check with the Registrar | 120 | min | M | Restore exercise, 16:30 to 18:30 |
| b\_web | Build web01 by hand | 370 | min | M | Restore exercise notes, October 2025 rebuild, 6 h 10 min |
| b\_db | Build db01 by hand | 80 | min | M | Same, 1 h 20 min |
| b\_files | Build files01 by hand | 70 | min | M | Same, 1 h 10 min |
| b\_util | Build util01 by hand | 120 | min | M | Same, 2 h. Not needed before the sites open |
| Supplier figures |   |   |   |   |   |
| s\_snap | Server restored from a boot snapshot | 20 | min | S | Stemmons section 3 |
| s\_new | New server at Dallas, self-service | 15 | min | S | Stemmons section 5 |
| s\_res | Capacity at Pflugerville under a Standby Reservation | 30 | min | S | Stemmons section 5, any hour |
| s\_img | Server started from a copied image | 15 | min | S | Stemmons section 4 |
| s\_notice | First notice from Stemmons when a site is down | 60 | min | S | Stemmons section 7. Used as the longest wait before moving to Pflugerville |
| s\_bd | New server at another site, no reservation | 2 | business days | S | Stemmons section 5, "typically", subject to capacity, Monday to Friday 8 to 5 |
| deep\_h | Thaw from S3 Glacier Deep Archive, standard | 12 | hours | S | Amazon's published upper figure for standard retrieval. Not in the folder; from general knowledge of the service |
| Assumptions |   |   |   |   |   |
| a\_start | Notice, stop the site, decide what to do (mistake, or one server) | 30 | min | A | No record to measure from |
| a\_attach | Attach a data disk and start the service on it | 15 | min | A | Stemmons section 2 says disks can be moved between servers at one site. We have not tried it |
| a\_set | Pflugerville: stop old jobs, format disks, start MySQL and the file share | 30 | min | A | To be measured in the October exercise |
| a\_chk | Short check of the shop, the lookup, or a server put back with its data intact | 30 | min | A | No record to measure from |
| a\_cont | Intruder: shut them out, change every sign-in, confirm the locked copy | 240 | min | A | No record to measure from |
| a\_copy | Copy a Moodle dump inside the building | 3 | min | M | Restore exercise, 09:15 to 09:18 |
| a\_aws | Amazon resets the second factor on the account in Wayne's name | 5 | working days | A | Options sheet, line 14, says "several working days". I used 5 |
| a\_fix | Remake lost website code and check, after servers are built | 1 | working days | A | No record to measure from. The lost code cannot be copied from anywhere |
| Sizes |   |   |   |   |   |
| act\_gb | Open-course video, /srv/video/active | 340 | GB | M | A. Papadakis, August notes |
| vid\_gb | Whole video library | 1597.05 | GB | M | Video job log, September 1 |
| m\_now | Last complete Moodle dump (August 23 UTC file) | 5.2887 | GB compressed | M | S3 listing, db/weekly/moodle\_20260823.sql.gz |
| w\_now | Storefront dump, September 14 | 0.6108 | GB compressed | M | S3 listing |
| c\_now | Certificate dump, September 14 | 0.0435 | GB compressed | M | S3 listing |
| f\_now | Course files, September 14 | 211.957 | GB | M | restic log, 197.4 GiB |
| f\_jul | Course files, July 1 | 188.012 | GB | M | restic log, 175.1 GiB |
| log\_gb | Activity log table in the live database | 52.04 | GB | M | Host survey, September 11 |
| moo\_gb | Whole Moodle database, live | 92.4 | GB | M | Host survey, September 11 |
| web\_gb | Code and pictures of the three websites on web01 | 18.396 | GB | M | Host survey, /var/www |
| restic\_gb | Course-file backup held in S3 | 229.506 | GB | M | S3 listing, restic/ total |
| Copy timings |   |   |   |   |   |
| bl\_int | Change logs sent out of Dallas every | 15 | min | A | Options sheet, line 3 |
| f\_int | Course files copied every | 120 | min | A | Recommended setting |
| f\_run | Longest normal run of the course-file copy | 43.6167 | min | M | restic log, longest of 76 nights from July 1. (June 18 took 2 hours, a supplier disk fault) |
| Derived from the inputs |   |   |   |   |   |
| lrate | Minutes to load one compressed GB, Moodle | 43.5065 | min/GB | calc | Check: September 3 trial, 3.304 GB, predicts 2 h 24 min; the log says "a bit over 2 hours" |
| wrate | Minutes to load one compressed GB, storefront | 42.8571 | min/GB | calc | Within 2 percent of the Moodle rate |
| rrate | Minutes to roll forward one hour of changes | 3.6111 | min/h | calc | Covers all three databases together, so it overstates the shop and the lookup |
| lg\_mbs | Speed of one large file from S3 | 44.9438 | MB/s | calc |   |
| grow | Growth of a complete Moodle dump | 0.0106 | GB/day | calc | Slope of July 22 to August 25 (UTC files), after the July 20 clear-out, before the fault |

… (6 more rows in the original file)

**Sheet: Moodle dumps**

| Size of the nightly Moodle dump, July 1 to September 14 |   |   |   |   |   |
|---|---|---|---|---|---|
| From nightly\_db.log. Files are named by UTC date, so a file dated the 23rd was taken at 9:15 p.m. Central on the 22nd. The July 21 drop is the clear-out of 312 old courses (OP-1266). The August 26 drop is the fault: the job has logged "rc=0" every night because the script reports the result of … |   |   |   |   |   |
| File | Taken (UTC) | GB compressed | Change on night before | Complete? | Note |
| moodle\_20260701.sql.gz | 2026-07-01 02:15 | 5.3448 |   | Yes |   |
| moodle\_20260702.sql.gz | 2026-07-02 02:15 | 5.3644 | 0.0037 | Yes |   |
| moodle\_20260703.sql.gz | 2026-07-03 02:15 | 5.3702 | 0.0011 | Yes |   |
| moodle\_20260704.sql.gz | 2026-07-04 02:15 | 5.3826 | 0.0023 | Yes |   |
| moodle\_20260705.sql.gz | 2026-07-05 02:15 | 5.3929 | 0.0019 | Yes |   |
| moodle\_20260706.sql.gz | 2026-07-06 02:15 | 5.4062 | 0.0025 | Yes |   |
| moodle\_20260707.sql.gz | 2026-07-07 02:15 | 5.4171 | 0.002 | Yes |   |
| moodle\_20260708.sql.gz | 2026-07-08 02:15 | 5.4272 | 0.0019 | Yes |   |
| moodle\_20260709.sql.gz | 2026-07-09 02:15 | 5.4337 | 0.0012 | Yes |   |
| moodle\_20260710.sql.gz | 2026-07-10 02:15 | 5.4456 | 0.0022 | Yes |   |
| moodle\_20260711.sql.gz | 2026-07-11 02:15 | 5.456 | 0.0019 | Yes |   |
| moodle\_20260712.sql.gz | 2026-07-12 02:15 | 5.4639 | 0.0015 | Yes |   |
| moodle\_20260713.sql.gz | 2026-07-13 02:15 | 5.4788 | 0.0027 | Yes |   |
| moodle\_20260714.sql.gz | 2026-07-14 02:15 | 5.4886 | 0.0018 | Yes |   |
| moodle\_20260715.sql.gz | 2026-07-15 02:15 | 5.4964 | 0.0014 | Yes |   |
| moodle\_20260716.sql.gz | 2026-07-16 02:15 | 5.5111 | 0.0027 | Yes |   |
| moodle\_20260717.sql.gz | 2026-07-17 02:15 | 5.5166 | 0.001 | Yes |   |
| moodle\_20260718.sql.gz | 2026-07-18 02:15 | 5.5249 | 0.0015 | Yes |   |
| moodle\_20260719.sql.gz | 2026-07-19 02:15 | 5.5386 | 0.0025 | Yes |   |
| moodle\_20260720.sql.gz | 2026-07-20 02:15 | 5.5483 | 0.0018 | Yes |   |
| moodle\_20260721.sql.gz | 2026-07-21 02:15 | 4.9447 | -0.1088 | Yes | 312 courses from 2019 to 2021 deleted July 20 |
| moodle\_20260722.sql.gz | 2026-07-22 02:15 | 4.9477 | 0.0006 | Yes |   |
| moodle\_20260723.sql.gz | 2026-07-23 02:15 | 4.9572 | 0.0019 | Yes |   |
| moodle\_20260724.sql.gz | 2026-07-24 02:15 | 4.9659 | 0.0018 | Yes |   |
| moodle\_20260725.sql.gz | 2026-07-25 02:15 | 4.9762 | 0.0021 | Yes |   |
| moodle\_20260726.sql.gz | 2026-07-26 02:15 | 4.9893 | 0.0026 | Yes |   |
| moodle\_20260727.sql.gz | 2026-07-27 02:15 | 5.0036 | 0.0029 | Yes |   |
| moodle\_20260728.sql.gz | 2026-07-28 02:15 | 5.0108 | 0.0014 | Yes |   |
| moodle\_20260729.sql.gz | 2026-07-29 02:15 | 5.0195 | 0.0017 | Yes |   |
| moodle\_20260730.sql.gz | 2026-07-30 02:15 | 5.0337 | 0.0028 | Yes |   |
| moodle\_20260731.sql.gz | 2026-07-31 02:15 | 5.0397 | 0.0012 | Yes |   |
| moodle\_20260801.sql.gz | 2026-08-01 02:15 | 5.0542 | 0.0029 | Yes |   |
| moodle\_20260802.sql.gz | 2026-08-02 02:15 | 5.0629 | 0.0017 | Yes |   |
| moodle\_20260803.sql.gz | 2026-08-03 02:15 | 5.0802 | 0.0034 | Yes |   |
| moodle\_20260804.sql.gz | 2026-08-04 02:15 | 5.0914 | 0.0022 | Yes |   |
| moodle\_20260805.sql.gz | 2026-08-05 02:15 | 5.0951 | 0.0007 | Yes |   |
| moodle\_20260806.sql.gz | 2026-08-06 02:15 | 5.1096 | 0.0028 | Yes |   |
| moodle\_20260807.sql.gz | 2026-08-07 02:15 | 5.1187 | 0.0018 | Yes |   |
| moodle\_20260808.sql.gz | 2026-08-08 02:15 | 5.1269 | 0.0016 | Yes |   |
| moodle\_20260809.sql.gz | 2026-08-09 02:15 | 5.1414 | 0.0028 | Yes |   |
| moodle\_20260810.sql.gz | 2026-08-10 02:15 | 5.1487 | 0.0014 | Yes |   |
| moodle\_20260811.sql.gz | 2026-08-11 02:15 | 5.1609 | 0.0024 | Yes |   |
| moodle\_20260812.sql.gz | 2026-08-12 02:15 | 5.1708 | 0.0019 | Yes |   |
| moodle\_20260813.sql.gz | 2026-08-13 02:15 | 5.183 | 0.0023 | Yes |   |
| moodle\_20260814.sql.gz | 2026-08-14 02:15 | 5.1877 | 0.0009 | Yes |   |
| moodle\_20260815.sql.gz | 2026-08-15 02:15 | 5.1999 | 0.0024 | Yes |   |
| moodle\_20260816.sql.gz | 2026-08-16 02:15 | 5.2148 | 0.0029 | Yes |   |
| moodle\_20260817.sql.gz | 2026-08-17 02:15 | 5.2203 | 0.0011 | Yes |   |
| moodle\_20260818.sql.gz | 2026-08-18 02:15 | 5.2333 | 0.0025 | Yes |   |
| moodle\_20260819.sql.gz | 2026-08-19 02:15 | 5.2428 | 0.0018 | Yes |   |
| moodle\_20260820.sql.gz | 2026-08-20 02:15 | 5.2563 | 0.0026 | Yes |   |
| moodle\_20260821.sql.gz | 2026-08-21 02:15 | 5.2668 | 0.002 | Yes |   |
| moodle\_20260822.sql.gz | 2026-08-22 02:15 | 5.2743 | 0.0014 | Yes |   |
| moodle\_20260823.sql.gz | 2026-08-23 02:15 | 5.2887 | 0.0027 | Yes | Last complete dump still held (Sunday copy) |
| moodle\_20260824.sql.gz | 2026-08-24 02:15 | 5.2931 | 0.0008 | Yes |   |
| moodle\_20260825.sql.gz | 2026-08-25 02:15 | 5.3126 | 0.0037 | Yes | Last complete dump made. Daily copy deleted September 8 |
| moodle\_20260826.sql.gz | 2026-08-26 02:15 | 3.2632 | -0.3858 | No | First dump after the August 25 change. MySQL on db01 was raised to accept items up to 128 MB; the dump program still stops at 16 MB. An EL-226 page is now over that |

… (32 more rows in the original file)

**Sheet: Copies held**

| Every copy we hold, and how old it is |   |   |   |   |   |
|---|---|---|---|---|---|
| As of September 14, 2026. UTC times from the logs turned into Central (UTC minus 5 hours). A database dump is as of the moment it starts. |   |   |   |   |   |
| What | Where | As of (UTC) | As of (Central) | Age at 6 p.m. September 14 | Note |
| Course database, complete, without activity log | Dallas (util01) and S3 Ohio: weekly/moodle\_20260823 | 2026-08-23 02:15 | 2026-08-22 21:15 | 22 days, 20:44:59 | Latest complete copy. Later files are cut short |
| Storefront database | Dallas (util01) and S3 Ohio | 2026-09-14 02:43 | 2026-09-13 21:43 | 20:16:13 | Complete each night |
| Certificate database | Dallas (util01) and S3 Ohio | 2026-09-14 02:49 | 2026-09-13 21:49 | 20:10:52 | Complete each night |
| Course files and photographs | S3 Ohio, encrypted (restic) |   | 2026-09-14 01:30 | 16:29:58 | files01 runs on Central time. The only record of the password is a file on files01, in Dallas |
| Video library | S3 Ohio, Deep Archive, one 1.6 TB file |   | 2026-09-01 03:00 | 13 days, 14:59:59 | Must be thawed and read whole |
| Server boot disks: web01, db01, files01, util01 | Dallas, Stemmons snapshot |   | 2026-09-13 03:00 | 1 day, 15:00:00 | No data disks. stg01 is not covered. All website code is here and nowhere else |
| MySQL change logs, oldest still held | Dallas, on db01's own data disk only | 2026-08-15 17:04 | 2026-08-15 12:04 | 30 days, 5:55:53 | 30-day limit. Starts where binlog.001412 ended |
| Activity log (when each learner signed in and what they opened) | Dallas, live database only. No copy anywhere | none | none | none | Left out of every dump since November 2024. Not in the April exercise |
| Who could destroy each copy today |   |   |   |   |   |
| Anything at Stemmons, all sites | One sign-in: admin@elmforktrades.com. Stemmons section 1 |   |   |   |   |
| Everything in S3 | One key, kept on files01 and util01. Old versions off since January 22 (OP-1215), no lock on the bucket |   |   |   |   |
| Both at once | Anyone with administrator access to files01 or util01 plus the Stemmons sign-in |   |   |   |   |

**Sheet: Times**

| How long: mistakes and single servers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Minutes on the longest path for each service. Work that runs alongside is not added. A blank means the step is not needed. The Dallas and intruder cases have their own sheets. |   |   |   |   |   |   |   |   |   |   |
| Data wrecked by a mistake or a bad update. TODAY |   |   |   |   |   |   |   |   |   |   |
| Service | Start | Server | Attach disk | Fetch or copy | Load | Roll forward | Checks | Total, min | Rounded up to 5 min | How it is worked |
| Course site: grades, enrollments, completions | 30 |   |   | 3 | 230.094 | 1981.6 | 120 | 2364.69 | 1 day, 15:25:00 | August 22 copy, then nearly 23 days of changes. The 23-day roll-forward has never been tried; April's was 18 hours |
| Photographs and course files | 30 |   |   | 117.754 |   |   | 30 | 177.754 | 3:00:00 | Restored from S3 with the password still on files01 |
| Storefront | 30 |   |   |   | 26.1778 | 73.1982 | 30 | 159.376 | 2:40:00 | Last night's copy plus changes since |
| Certificate lookup | 30 |   |   |   | 1.8625 | 72.8762 | 30 | 134.739 | 2:15:00 | As above. Overstated: few changes are ours |
| Video, open and closed courses | 30 |   |   | 1312.24 |   |   | 30 | 1372.24 | 22:55:00 | 12 h thaw, then the whole 1.6 TB file has to be read |
| Website code and shop pictures | 30 | 20 |   |   |   |   | 30 | 80 | 1:20:00 | web01 put back from Sunday's snapshot |
| Data wrecked by a mistake or a bad update. AFTER |   |   |   |   |   |   |   |   |   |   |
| Service | Start | Server | Attach disk | Fetch or copy | Load | Roll forward | Checks | Total, min | Rounded up to 5 min | How it is worked |
| Course site: grades, enrollments, completions | 30 |   |   | 3 | 255.151 | 53.2639 | 120 | 461.415 | 7:45:00 | 3:15 a.m. copy plus that day's changes. The activity log loads alongside in its own stream |
| Photographs and course files | 30 |   |   | 123.429 |   |   | 30 | 183.429 | 3:05:00 |   |
| Storefront | 30 |   |   |   | 26.6903 | 53.2639 | 30 | 139.954 | 2:20:00 |   |
| Certificate lookup | 30 |   |   |   | 1.8625 | 53.2639 | 30 | 115.126 | 2:00:00 |   |
| Video, open courses | 30 |   |   | 126.083 |   |   | 30 | 186.083 | 3:10:00 | Separate files, no thaw |
| Video, closed courses | 30 |   |   | 1186.16 |   |   | 30 | 1246.16 | 20:50:00 | 12 h thaw, then copy |
| Website code and shop pictures | 30 | 20 |   | 10.22 |   |   | 30 | 90.22 | 1:35:00 | Snapshot, then last night's file copy over it |
| One server lost (the server and its boot disk; its data disk survives). TODAY and AFTER |   |   |   |   |   |   |   |   |   |   |
| Service | Start | Server | Attach disk | Fetch or copy | Load | Roll forward | Checks | Total, min | Rounded up to 5 min | How it is worked |
| Any service that depends on db01 or files01 | 30 | 20 | 15 |   |   |   | 30 | 95 | 1:35:00 | Boot disk from snapshot, data disk moved across. No data reloaded |
| Website code and shop pictures (web01), today | 30 | 20 |   |   |   |   | 30 | 80 | 1:20:00 | Sunday's snapshot |
| Website code and shop pictures (web01), after | 30 | 20 |   | 10.22 |   |   | 30 | 90.22 | 1:35:00 | Sunday's snapshot plus last night's file copy |
| If db01's data disk is lost with it (deleted, or damaged beyond use). Course site |   |   |   |   |   |   |   |   |   |   |
| Service | Start | Server | Attach disk | Fetch or copy | Load | Roll forward | Checks | Total, min | Rounded up to 5 min | How it is worked |
| Today | 30 | 20 | 15 | 3 | 230.094 |   | 120 | 418.094 | 7:00:00 | The change logs are on the same disk, so nothing can be rolled forward |
| After | 30 | 20 | 15 | 3 | 255.151 | 52.3611 | 120 | 495.512 | 8:20:00 | Change logs are on util01 and in S3 |

**Sheet: Dallas today**

| Dallas lost today: why 11 days |   |   |   |
|---|---|---|---|
| There is no tested route. This is the shortest path I can support, and the second line is a guess about Amazon. If Amazon takes longer, so does everything after it. |   |   |   |
| Step | From | To | Basis |
| Building lost | 2026-09-14 18:00 | 2026-09-14 18:00 | The vault, the Stemmons and Cloudflare sign-ins, the Stemmons support PIN, the S3 key and the course-file password are all in it |
| Prove who we are to Amazon, Stemmons and Cloudflare | 2026-09-15 08:00 | 2026-09-21 17:00 | Amazon account is in Wayne's name with the code on his phone. "Several working days"; I used 5 |
| Order servers at Pflugerville | 2026-09-22 08:00 | 2026-09-23 17:00 | Two business days, typical, no reservation |
| Build db01, files01 and web01 by hand | 2026-09-24 08:00 | 2026-09-24 16:40 | October 2025 times |
| Load the August 22 course database (alongside) | 2026-09-24 09:20 | 2026-09-24 13:10 | Runs while web01 is built |
| Read back the whole video file (alongside) | 2026-09-24 10:30 | 2026-09-24 20:22 | Thaw asked for while servers are on order |
| Remake what is lost from web01, and check | 2026-09-24 20:22 | 2026-09-25 18:00 | Roster plugin, theme, lookup page, shop theme and pictures have no copy outside Dallas |
| Days from loss |   | 11 | Course site would open without photographs, course files or activity records |

**Sheet: Dallas after**

| Dallas lost after the changes: the clock |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Loss at 6:00 p.m. Central on Friday, October 16. Steps that start together run together: each database load uses one processor core and db01 has four. File and video restores together take 75 MB/s of files01's 125 MB/s line. Same step numbers as section 5 of the plan. |   |   |   |   |   |   |   |   |
| Step | What | Waits for | Start, min | Takes, min | End, min | Starts (Central) | Ends (Central) | Basis |
| 1 | Confirm the building is lost and declare it |   | 0 | 60 | 60 | 2026-10-16 18:00 | 2026-10-16 19:00 | Stemmons gives a first notice within 60 minutes. Do not wait longer |
| 2a | Draw the Standby Reservation | 1 | 60 | 30 | 90 | 2026-10-16 19:00 | 2026-10-16 19:30 | 30 minutes at any hour |
| 2b | Start four servers from the copied images | 2a | 90 | 15 | 105 | 2026-10-16 19:30 | 2026-10-16 19:45 | 15 minutes |
| 3 | Stop old jobs, make the disks, start MySQL and the file share | 2b | 105 | 30 | 135 | 2026-10-16 19:45 | 2026-10-16 20:15 | Assumption |
| 4 | Change the DNS addresses | 3 | 135 | 5 | 140 | 2026-10-16 20:15 | 2026-10-16 20:20 | TTL cut from 4 hours to 5 minutes as part of change 7 |
| 5a | Certificate lookup: fetch and load | 3 | 135 | 1.8786 | 136.879 | 2026-10-16 20:15 | 2026-10-16 20:16 |   |
| 5b | Certificate lookup: roll forward to 5:45 p.m. | 5a | 136.879 | 52.3611 | 189.24 | 2026-10-16 20:16 | 2026-10-16 21:09 | Whole-server rate, so slow side |
| 5c | Certificate lookup: check and open | 5b, 4 | 189.24 | 30 | 219.24 | 2026-10-16 21:09 | 2026-10-16 21:39 |   |
| 6a | Storefront: fetch and load | 3 | 135 | 26.9212 | 161.921 | 2026-10-16 20:15 | 2026-10-16 20:41 |   |
| 6b | Storefront: roll forward to 5:45 p.m. | 6a | 161.921 | 52.3611 | 214.282 | 2026-10-16 20:41 | 2026-10-16 21:34 |   |
| 6c | Storefront: check and open | 6b, 4 | 214.282 | 30 | 244.282 | 2026-10-16 21:34 | 2026-10-16 22:04 |   |
| 7a | Course database: fetch and load | 3 | 135 | 257.326 | 392.326 | 2026-10-16 20:15 | 2026-10-17 00:32 | The longest step. One stream |
| 7b | Course database: roll forward to 5:45 p.m. | 7a | 392.326 | 52.3611 | 444.687 | 2026-10-17 00:32 | 2026-10-17 01:24 |   |
| 7c | Activity log: fetch and load alongside | 3 | 135 | 329.382 | 464.382 | 2026-10-16 20:15 | 2026-10-17 01:44 | Own stream, own core. Size is estimated |
| 8a | Photographs and course files | 3 | 135 | 123.429 | 258.429 | 2026-10-16 20:15 | 2026-10-16 22:18 |   |
| 8b | Open-course video | 3 | 135 | 126.083 | 261.083 | 2026-10-16 20:15 | 2026-10-16 22:21 |   |
| 8c | Website code and shop pictures, last night's copy | 3 | 135 | 10.22 | 145.22 | 2026-10-16 20:15 | 2026-10-16 20:25 |   |
| 9 | Course site: check with the Registrar, record one test completion, open | 7b, 8a, 8b, 8c, 4 | 444.687 | 120 | 564.687 | 2026-10-17 01:24 | 2026-10-17 03:24 | Exhibit C Recovery Time stops here |
| 10a | Closed-course video: thaw | 3 | 135 | 720 | 855 | 2026-10-16 20:15 | 2026-10-17 08:15 | Asked for at step 3, up to 12 hours |
| 10b | Closed-course video: copy | 10a | 855 | 466.158 | 1321.16 | 2026-10-17 08:15 | 2026-10-17 16:01 |   |
| Results |   |   |   |   |   |   |   |   |
|   | Certificate lookup back |   |   |   | 219.24 |   | 2026-10-16 21:40 |   |
|   | Storefront back |   |   |   | 244.282 |   | 2026-10-16 22:05 | D. Lane asked for 4 hours |
|   | Course site back |   |   |   | 564.687 |   | 2026-10-17 03:25 | Exhibit C limit 24 hours |
|   | Activity log all back |   |   |   | 464.382 |   | 2026-10-17 01:45 | Finishes during the checks |
|   | Closed-course video back |   |   |   | 1321.16 |   | 2026-10-17 16:05 |   |
|   | Work after the decision to move, hours |   |   |   | 8.4167 |   |   | From declaring to open |
|   | Latest start that still meets 24 hours, hours after the loss |   |   |   | 15.5833 |   | 2026-10-17 09:35 | If nobody starts by then, we miss Exhibit C |
|   | Vernon starts alone at 8 a.m. next working day, weekday loss: hours to open |   |   |   | 22.4167 |   |   | Inside 24 hours, but only just. A Friday night or weekend loss would miss |

**Sheet: Intruder after**

| Intruder after the changes: the clock |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Someone with administrator sign-ins destroys everything they can reach at 6:00 p.m. on Friday, October 16. New servers in Dallas, built by hand, because an intruder may have altered or deleted the images. One person working through. If Stemmons suspends the account for abuse, nothing from step 2 on … |   |   |   |   |   |   |   |   |
| Step | What | Waits for | Start, min | Takes, min | End, min | Starts (Central) | Ends (Central) | Basis |
| 1 | Shut them out, change every sign-in, confirm the locked copy |   | 0 | 240 | 240 | 2026-10-16 18:00 | 2026-10-16 22:00 | Assumption |
| 2 | Order new servers at Dallas | 1 | 240 | 15 | 255 | 2026-10-16 22:00 | 2026-10-16 22:15 |   |
| 3 | Build db01 | 2 | 255 | 80 | 335 | 2026-10-16 22:15 | 2026-10-16 23:35 |   |
| 4 | Build files01 | 3 | 335 | 70 | 405 | 2026-10-16 23:35 | 2026-10-17 00:45 |   |
| 5 | Build web01, code from the locked copy | 4 | 405 | 370 | 775 | 2026-10-17 00:45 | 2026-10-17 06:55 | Three sites |
| 6a | Course database: fetch and load | 3 | 335 | 257.326 | 592.326 | 2026-10-16 23:35 | 2026-10-17 03:52 | While files01 and web01 are built |
| 6b | Course database: roll forward | 6a | 592.326 | 52.3611 | 644.687 | 2026-10-17 03:52 | 2026-10-17 04:44 |   |
| 6c | Activity log | 3 | 335 | 329.382 | 664.382 | 2026-10-16 23:35 | 2026-10-17 05:04 |   |
| 7a | Photographs and course files | 4 | 405 | 123.429 | 528.429 | 2026-10-17 00:45 | 2026-10-17 02:48 |   |
| 7b | Open-course video | 4 | 405 | 126.083 | 531.083 | 2026-10-17 00:45 | 2026-10-17 02:51 |   |
| 8 | Check and open the shop and the lookup | 5 | 775 | 30 | 805 | 2026-10-17 06:55 | 2026-10-17 07:25 | Their databases loaded hours before |
| 9 | Check and open the course site | 5, 6b, 6c, 7a, 7b | 775 | 120 | 895 | 2026-10-17 06:55 | 2026-10-17 08:55 |   |
| 10a | Closed-course video: thaw | 1 | 240 | 720 | 960 | 2026-10-16 22:00 | 2026-10-17 10:00 |   |
| 10b | Closed-course video: copy | 10a, 4 | 960 | 466.158 | 1426.16 | 2026-10-17 10:00 | 2026-10-17 17:46 |   |
| Results |   |   |   |   |   |   |   |   |
|   | Storefront and lookup back |   |   |   | 805 |   | 2026-10-17 07:25 |   |
|   | Course site back |   |   |   | 895 |   | 2026-10-17 08:55 |   |
|   | Closed-course video back |   |   |   | 1426.16 |   | 2026-10-17 17:50 |   |

**Sheet: Recovery points**

| Exhibit C Recovery Point, loss of Dallas |   |   |   |   |   |
|---|---|---|---|---|---|
| Exhibit C counts the longest gap among the Covered Records, using only copies held outside the Dallas building. |   |   |   |   |   |
| Covered Record | Today: latest copy outside Dallas | Today: gap at 6 p.m. Sept 14 | After: worst gap at any hour | After: gap at 6 p.m. | Working |
| Enrollment, progress, grades, quizzes, completions | 2026-08-22 21:15 | 22 days 20 h 44 min | 0:15:00 | 0:15:00 | Later dumps are cut short. After: change logs leave every 15 minutes |
| Photographs and course files | none we can open | no limit | 2:45:00 | 2:00:00 | Today the copy is in Ohio but its password is only in Dallas. After: a run every 2 hours, usable when the next finishes |
| Activity Evidence | none | no limit | 0:15:00 | 0:15:00 | Today no copy exists. After: nightly dump plus change logs |
| Recovery Point under C-1(e) |   | none | 2:45:00 | 2:00:00 | Limit in C-2: 4 hours |

**Sheet: Money**

| Money |   |   |   |   |   |
|---|---|---|---|---|---|
| New monthly spending against the \$275 released, and one-time costs. Prices from the options workbook and Stemmons section 8. Before tax. |   |   |   |   |   |
| Monthly, new | Quantity | Unit | Rate, \$ | \$ a month | Working |
| Change 7, Standby Reservation at Pflugerville | 1 | month | 165 | 165 | Stemmons section 8 |
| Change 8, copies of the four boot disks at Pflugerville | 320 | GB | 0.1 | 32 | 4 disks of 80 GB |
| Change 13, outside monitor with phone alerts | 1 | month | 12 | 12 | Options line 13 |
| Locked database copies, 35 nights | 491.322 | GB | 0.0125 | 6.1415 | S3 Standard-IA. Course, activity log, storefront and certificates |
| Change logs, 35 days | 42.7658 | GB | 0.023 | 0.9836 | 35.85 GB written August 13 to September 11 (29.34 days), host survey |
| Course files and photographs | 239.723 | GB | 0.023 | 5.5136 | S3 Standard |
| Website code, pictures, settings and the vault | 18.396 | GB | 0.023 | 0.4231 |   |
| Open-course video | 340 | GB | 0.004 | 1.36 | S3 Glacier Instant Retrieval, readable at once |
| Closed-course video | 1257.05 | GB | 0.001 | 1.2445 | S3 Glacier Deep Archive |
| Requests and transfer, allowance | 2 | x today | 3.41 | 6.82 | Twice the August bill: more frequent copies, and the lock on older files is renewed nightly |
| Storage and requests, subtotal |   |   |   | 22.4864 | The old S3 bucket (\$16.27 in August) stays until the new one has passed the exercise. Closing it later brings this down |
| New monthly spending |   |   |   | 231.486 |   |
| Released |   |   |   | 275 | Limit in the request |
| Left over |   |   |   | 43.5136 |   |
| One time | Quantity | Unit | Rate, \$ | \$ | Working |
| Change 16, sealed envelopes | 1 |   | 20 | 20 | Options line 16 |
| October exercise: data out of Amazon | 494.607 | GB | 0.09 | 44.5146 | First 100 GB a month free. Stemmons charges nothing for the exercise; Amazon does |
| October exercise: video retrieval | 340 | GB | 0.03 | 10.2 | Glacier Instant Retrieval |
| October exercise: database retrieval | 14.0378 | GB | 0.01 | 0.1404 | Standard-IA |
| One-time total |   |   |   | 74.855 | Outside the \$275 a month. Needs its own approval |
| If Dallas is really lost | Quantity | Unit | Rate, \$ | \$ | Working |
| Same data out of Amazon as in the exercise |   |   |   | 54.855 |   |
| Closed-course video, out and thawed | 1257.05 | GB | 0.11 | 138.276 | 0.09 transfer plus 0.02 retrieval |
| Amazon, one time, if it happens |   |   |   | 193.131 |   |
| Four servers at Pflugerville while in use | 1 | month | 345 | 345 | 98 + 164 + 52 + 31 |
| Disks at Pflugerville while in use | 3150 | GB | 0.08 | 252 | 250 db01, 2,400 files01, 500 util01. The reservation covers 3,500 GB; our Dallas disks are 3,750 GB, so files01 must be smaller there |
| Turned down | Quantity | Unit | Rate, \$ | \$ a month | Why |
| Change 10, live database copy at Pflugerville | 1 | month | 228 | 228 | With the reservation, over the limit. 14 hours, Vernon only, and he has 12. It would copy a mistake within seconds |
| with the reservation it would come to |   |   |   | 393 | Against \$275 |
| Change 11, Stemmons Managed Backup | 1 | month | 289 | 289 | Over the limit alone. Nightly, so misses 4 hours. Restores start next business day. One sign-in can delete it |
| Change 12, hosted password vault | 1 | month | 30 | 30 | 6 hours. Change 16 does the part recovery needs for \$20 and 1 hour |
| Change 9, data-disk snapshots, db01 only | 250 | GB | 0.06 | 15 | Affordable, but no hours. Would shorten recovery from a mistake. First thing to add later |
| Change 9, data-disk snapshots, all disks | 3750 | GB | 0.06 | 225 | Same building, and deletable with one sign-in |

**Sheet: Hours**

| Hours and dates |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hours from the options workbook (V. Sims's estimates) except line A, which is mine. "Web" is the web administrator. |   |   |   |   |   |   |
| No. | Change | Hours | Web | Vernon | Done by | What it buys |
| 16 | Change the shared passwords, then seal recovery sign-ins in two places | 1 | 1 | 0 | 2026-09-18 | A way in when the vault is gone. Includes the course-file password |
| 1 | Repair the nightly database job; prove it with a trial load | 4 | 4 | 0 | 2026-09-22 | A complete course database each night |
| 2 | Stop the one-year deletion; copy the activity log out of Dallas | 3 | 3 | 0 | 2026-09-22 | Activity Evidence survives, and is kept (C-4). The setting itself is changed September 18 |
| 14 | Take over the accounts in Wayne's name | 3 | 3 | 0 | 2026-09-25 | Control of the Amazon account and the domain |
| 13 | Outside monitor with phone alerts | 1 | 1 | 0 | 2026-09-25 | Someone is told at night. Today's monitor is in the Dallas building |
| 4 | Second Amazon account; every copy locked for 35 days | 9 | 9 | 0 | 2026-10-02 | The protected copy (C-3) |
| A | Copy website code, settings and the vault to the locked account nightly (my addition and estimate) | 2 | 2 | 0 | 2026-10-02 | The shop, the lookup and our plugin survive an intruder |
| 8 | Copy the four boot disks to Pflugerville weekly | 2 | 0 | 2 | 2026-10-02 | Saves 10 h 40 min of rebuilding. First copy Sunday, October 4 |
| 3 | Send database change logs out every 15 minutes | 6 | 6 | 0 | 2026-10-07 | 4-hour Recovery Point for records |
| 5 | Copy course files every 2 hours | 2 | 2 | 0 | 2026-10-07 | 4-hour Recovery Point for photographs |
| 6 | Store video as separate files, open courses readable at once | 3 | 3 | 0 | 2026-10-09 | Video in about 2 hours in place of 22 |
| 7 | Standby Reservation, with network and firewall at Pflugerville | 5 | 0 | 5 | 2026-10-09 | Servers in 30 minutes in place of 2 business days |
| 15 | Full restore exercise at Pflugerville from the Ohio copy | 10 | 5 | 5 | 2026-10-15 | The only proof C-7 accepts as a cure of C-2 |
|   | All recommended changes | 51 | 39 | 12 |   |   |
|   | Available through October 16 | 42 | 30 | 12 |   |   |
|   | Short by | 9 | 9 | 0 |   | All on the web administrator's side. No new cash if the time comes out of other web work |
| If no more hours are released |   |   |   |   |   |   |
|   | Everything except the exercise | 41 | 29 | 12 |   | Vernon takes changes 6 and A (5 hours). Fits. But nothing is proven, and C-2 cannot be cured by November 2 |
|   | Left unused | 1 | 1 | 0 |   |   |
|   | Hours needed to add the exercise | 9 |   |   |   | This is what the extra hours buy |
| Not recommended, hours they would need |   |   |   |   |   |   |
| 9 | Data-disk snapshots | 1 |   |   |   |   |
| 10 | Live database copy at Pflugerville | 14 |   |   |   | Vernon only |
| 11 | Stemmons Managed Backup | 4 |   |   |   |   |
| 12 | Hosted password vault | 6 |   |   |   |   |

**Sheet: Deadlines**

| Dates that will not move |   |   |   |   |
|---|---|---|---|---|
| Each date worked from the record it depends on. |   |   |   |   |
| What ends or falls due | Starts from | Rule | Deadline (Central) | Why it matters |
| Oldest change log needed to roll the August 22 copy forward is deleted (binlog.001421) | 2026-08-23 14:32 | + 30 days (UTC), less 5 h | 2026-09-22 09:32 | After this, a mistake or a lost database disk puts the course site back to August 22, 9:15 p.m. |
| Last complete Moodle copy is deleted, Dallas then Ohio | 2026-08-23 05:00 | First midnight cleanup once 35 days old | 2026-09-27 | After this, no complete copy of the course database exists anywhere |
| Activity from October 1, 2025 starts to be deleted | 2025-10-01 | + 365 days | 2026-10-01 | C-4 requires five years. Change the setting by September 30 |
| Notice to the Trust | 2026-09-11 | + 5 business days (C-7) | 2026-09-18 | Counted from the day the survey was taken. Gerald's own date is September 21 |
| Cure, if the notice goes on September 18 | 2026-09-18 | + 45 days (C-7) | 2026-11-02 | Shown by a restoration completed within the limits |
| Book the October 13 exercise | 2026-10-13 | 10 business days ahead | 2026-09-28 | Counts October 12 as a working day. Stemmons section 5 |
| Annual statement due | 2026-09-30 | Before September 30 (C-6) | 2026-09-29 | The letter serves as this statement as well |
| Room on db01's data disk once activity is no longer deleted |   |   |   |   |
| Free now, GB | 122 |   |   | Host survey |
| Growth, activity log, GB a year | 52.04 |   |   | One year of records today |
| Growth, everything else, GB a year | 29.4389 |   |   | From dump growth |
| Full in about (years) | 1.4973 |   | 2028-03-10 12:31 | Add 250 GB before then, \$20 a month |

… (2 more sheets in the original file: Asked for, Letter check)

## Continuity\_Statement\_MPTT-2025-031.docx

[Open the file](output/Continuity_Statement_MPTT-2025-031.docx) · Word document, 38 KB

**Elm Fork Trades Institute, Inc.**

September 18, 2026

Gerald Greene, Vendor Assurance  
Metroplex Pipe and Mechanical Training Trust

**Continuity statement and notice under C-7, agreement MPTT-2025-031**

Mr. Greene:

We do not meet C-2 or C-3 of Exhibit C today, and one of our settings would have broken C-4 from October 1. This letter answers your four questions. It is also our notice under C-7 and our annual statement under C-6. It describes our arrangements as our records showed them on September 14, 2026. No repair had been completed when I signed.

**1. Recovery Point and Recovery Time today if Dallas were lost.** We cannot support a figure for either. The latest complete copy of the course database held outside Dallas was taken at 9:15 p.m. on August 22, 2026. It holds enrollments, grades, quizzes and completions. Every nightly copy of it since August 25 is incomplete, through a fault we have now identified. Photographs and other submitted files are copied to Ohio each night, but the key that opens that copy is kept in the Dallas building, so we could not count on reading it. Activity Evidence has no copy at all. Because Exhibit C counts the longest gap, we have no Recovery Point to offer. For Recovery Time, our estimate is 11 days to open a partial service without photographs, course files or Activity Evidence. We have not tested it.

**2. The protected copy required by C-3, and where each copy is kept.** No. The live records and a set of nightly database copies are in the Stemmons Hosting building in Dallas, Texas. A second set of database copies and the encrypted course files are in Amazon's us-east-2 region in Ohio; we do not have a city from Amazon. One administrative credential is enough to delete either set.

**3. Whether Activity Evidence since October 2025 would survive.** No. It exists only in the live database in Dallas. None of it has been removed by age: when we checked on September 11, 2026, the oldest record was from September 11, 2025. The system was set to delete activity after 365 days, so activity from October 1, 2025 would have started to go on October 1, 2026. We are changing that setting today. The nightly rosters you hold show completions and certificate numbers, but not activity.

**4. Our last restoration, and what it covered.** On April 18, 2026, on a test server in the same Dallas building. We loaded the previous night's course database from the copy held in Dallas, not the one in Ohio, and rolled it forward to 3:15 p.m. that day. We brought back 171 GB of course files from Ohio. Sign-in, a course, a quiz, a certificate, the gradebook and the roster file were checked and worked. It did not cover Activity Evidence, video, rebuilding a server, or working without Dallas. On September 3, 2026 a nightly copy loaded on that test server for other work did not produce a working site; that was the fault in answer 1.

**Correction plan**

| **Done by, 2026** | **What**                                                                                                                                          | **Clause** |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| September 18      | Deletion of activity after one year stopped. Recovery sign-ins and the encryption key sealed in two places away from the Dallas hosting building. | C-2, C-4   |
| September 22      | A complete nightly database copy, Activity Evidence included, held in Ohio and test-loaded.                                                       | C-2, C-4   |
| October 2         | A complete copy in a separate Amazon account in Ohio, locked so that no single credential can alter or delete it for 35 days.                     | C-3        |
| October 9         | Database records sent out of Dallas every 15 minutes and photographs every 2 hours. Standby servers reserved at Stemmons in Pflugerville, Texas.  | C-2        |
| October 13 to 15  | A full, timed restoration in Pflugerville from the Ohio copy. I will send you the result by October 16.                                           | C-2        |

With this done, we estimate a Recovery Point of 2 hours 45 minutes and a Recovery Time of 9 hours 25 minutes. Both are planned figures, not demonstrated ones, until the October restoration. The 45 days allowed by C-7 end on November 2, 2026.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Judith Hussain  
Director of Operations, Elm Fork Trades Institute, Inc.
