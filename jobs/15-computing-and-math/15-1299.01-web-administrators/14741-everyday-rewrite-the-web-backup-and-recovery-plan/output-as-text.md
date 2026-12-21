# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-014\_Web\_Backup\_and\_Recovery\_Plan\_v3.0.docx

[Open the file](output/IT-014_Web_Backup_and_Recovery_Plan_v3.0.docx) · Word document, 61 KB

**WEB SITES DOWN? START HERE**

Pull-out sheet from IT-014, version 3.0. The full steps are in the plan, in the hurricane binder.

**1. Who to call (no answer in 15 minutes, call the next)**

| First  | Josiah Thompson, Web Administrator                                   | **713-555-0187** |
|--------|----------------------------------------------------------------------|------------------|
| Second | Roger Rivera, Senior Web Administrator (until December 31, 2026)     | **713-555-0119** |
| Third  | Liam Marquez, Network and Systems. Call him first for anything at HQ | **713-555-0163** |

| Trinity Cloud (servers), 24/7                                                    | 888-555-0133, option 2 | Account TC-55190    |
|----------------------------------------------------------------------------------|------------------------|---------------------|
| Coldbrook (backups), 24/7 for outages. Josiah, Roger or Diana must make the call | 888-555-0176           | Account CB-HRS-4417 |
| Marlin (DNS), Mon-Fri 7-7, web console any time                                  | 888-555-0109           | Account MD-20871    |

**2. Who decides**

| Declares the incident, approves spending, tells the owners | Diana Wells    | **713-555-0142** |
|------------------------------------------------------------|----------------|------------------|
| The same, if Diana does not answer in 15 minutes           | Jeffrey Olson  | **713-555-0104** |
| When the online store reopens                              | Beatriz Gordon | **713-555-0156** |

Write down the time the incident is declared. The recovery clock starts there.

**3. What comes back first**

|     | **Site**                  | **Runs on**    | **Back up within** | **Real time if Dallas is lost**            |
|-----|---------------------------|----------------|--------------------|--------------------------------------------|
| 1   | Online store              | web01, db01    | 4 hours            | 3 h 35 min                                 |
| 2   | Service portal            | app01, db01    | 8 hours            | 7 h 05 min, only if its .env file is found |
| 3   | Company site (www)        | web01, db01    | 24 hours           | 7 h 40 min                                 |
| 4   | Spec sheet library (docs) | app01          | 3 days             | 8 h 40 min                                 |
| 5   | Staff hub                 | hq-web2, at HQ | 3 days             | Not affected                               |

**4. Where the backups are**

| Store, portal, www, docs           | Coldbrook Storage, Denver. Bucket hrs-web-backup, one repository each for db01, web01 and app01 |
|------------------------------------|-------------------------------------------------------------------------------------------------|
| Staff hub                          | hq-nas1, in the HQ server room. **There is no other copy**                                      |
| Not backed up at all               | The service portal settings file (.env) on app01. Never delete app01 or its disk without it     |
| Passwords and keys                 | Password manager, vault "Web Infrastructure". Works from any laptop or phone                    |
| Locked out of the password manager | Emergency kit: sealed envelope, fire safe, San Antonio branch. Diana or Jeffrey                 |

**5. Which steps to follow**

| One site broken or hacked, servers fine        | Section 6.2, page 8  |
|------------------------------------------------|----------------------|
| One Trinity server lost (web01, db01 or app01) | Section 6.3, page 10 |
| Trinity Dallas lost altogether                 | Section 6.4, page 13 |
| HQ server room lost, or only the hub down      | Section 6.5, page 15 |
| Storm on the way                               | Section 6.6, page 16 |

Web Backup and Recovery Plan

| **Document** | **Version** | **Date**        | **Prepared by**                    | **Approved by**                                 |
|--------------|-------------|-----------------|------------------------------------|-------------------------------------------------|
| IT-014       | 3.0         | August 13, 2026 | Josiah Thompson, Web Administrator | Diana Wells, IT Manager. Signature in section 8 |

#### 1. Purpose and scope

This plan says how the company web sites are backed up and how to bring them back if something goes wrong. It is written for whoever is on call: someone who knows Linux but may never have worked on these sites.

It covers the online store, the service portal, the company site, the spec sheet library and the staff hub, the four servers they run on, and the connector that links the store to the ERP. It does not cover the ERP, the phones or the office network. Those are in the infrastructure recovery plan (IT-011), kept by the Network and Systems Administrator.

It replaces version 2.1 completely. It describes what is running as of August 12, 2026, not what we would like to have. Where that falls short of the targets, it is listed in section 7.

#### 2. Sites and servers

Listed in recovery order. If several sites are down at once, bring them back in this order.

| **Site**               | **Address**                                                   | **Owner**       | **Server**              | **Data**                                                               |
|------------------------|---------------------------------------------------------------|-----------------|-------------------------|------------------------------------------------------------------------|
| 1\. Online store       | shop.harrisburgrestsupply.com                                 | Beatriz Gordon  | web01, database on db01 | Database shop_prod (5.8 GB), uploads (42 GB)                           |
| 2\. Service portal     | service.harrisburgrestsupply.com                              | Sophia Gonzales | app01, database on db01 | Database service_prod (1.9 GB), job photos (64 GB), settings file .env |
| 3\. Company site       | www.harrisburgrestsupply.com (the bare domain redirects here) | Gloria Taylor   | web01, database on db01 | Database www_prod (0.4 GB), uploads (6 GB)                             |
| 4\. Spec sheet library | docs.harrisburgrestsupply.com                                 | Deborah Collins | app01                   | PDFs and search index (38 GB), no database                             |
| 5\. Staff hub          | hub.harrisburgrestsupply.com (internal)                       | Jeffrey Olson   | hq-web2                 | Database hub (0.2 GB), site folder (3.6 GB)                            |

[TABLE]

**What depends on what.** db01 serves three sites: if it stops, the store, portal and www all stop. Docs needs only app01. The **ERP connector** runs on web01 every 15 minutes. It brings prices and stock from the ERP to the store and sends new orders back, through the office VPN. If it cannot reach the ERP the store stays open on the last prices and stock it has, and orders wait in the store until the next good run.

Trinity has a second site, Atlanta (ATL1). It is open to our account but nothing runs there. We do not buy Trinity's own server images, so the only backups are the ones in section 5. The old server, hq-web1, was retired on June 30, 2026 and its disks were wiped.

#### 3. People and vendors

| **Who**                                         | **Part in recovery**                                                                                 | **Phone**    |
|-------------------------------------------------|------------------------------------------------------------------------------------------------------|--------------|
| Josiah Thompson, Web Administrator              | First call. Leads web recovery                                                                       | 713-555-0187 |
| Roger Rivera, Senior Web Administrator          | Second call, through December 31, 2026. Away August 14 to 23, 2026                                   | 713-555-0119 |
| Liam Marquez, Network and Systems Administrator | Third call, and leads if the first two are out. Anything at HQ: VPN, firewall, virtual machines, NAS | 713-555-0163 |
| Diana Wells, IT Manager                         | Declares the incident, tells the owners, approves spending. Owns this plan                           | 713-555-0142 |
| Jeffrey Olson, VP Operations                    | Declares if Diana cannot be reached. Owner, staff hub                                                | 713-555-0104 |
| Beatriz Gordon, E-commerce Manager              | Owner, online store. Decides when it reopens                                                         | 713-555-0156 |
| Sophia Gonzales, Service Manager                | Owner, service portal                                                                                | 713-555-0171 |
| Gloria Taylor, Marketing Manager                | Owner, company site. Posts customer notices on social media                                          | 713-555-0138 |
| Deborah Collins, Purchasing Manager             | Owner, spec sheet library                                                                            | 713-555-0125 |

[TABLE]

#### 4. Recovery objectives

These targets were agreed with the site owners on July 30, 2026. The time to be back up runs from when the incident is declared, nights and weekends included. "Lose no more than" means orders, tickets and form entries. For uploaded pictures and files one day is fine, except on the service portal, where job photos count within the 4 hours. Docs has its own target of 7 days. Every site needs at least one copy somewhere other than where it runs.

##### 4.1 What we could lose

| **Site**       | **Lose no more than** | **At worst today**                        | **Met?**                            | **Go back at least** | **How far today**                                                         | **Met?**                 | **Copy elsewhere?**                                |
|----------------|-----------------------|-------------------------------------------|-------------------------------------|----------------------|---------------------------------------------------------------------------|--------------------------|----------------------------------------------------|
| Online store   | 1 hour                | About 32 min of orders, 1 day of pictures | Yes, unless a run is missed (gap 5) | 30 days              | Every half hour for 2 days, then daily for 30 days, monthly for 12 months | Yes                      | Yes, Denver                                        |
| Service portal | 4 hours, photos too   | 24 hours of tickets and photos            | **No** (gap 2)                      | 30 days              | Daily for 30 days, monthly for 12 months                                  | Yes                      | **No** for the .env file (gap 1). Rest yes, Denver |
| Company site   | 24 hours              | 24 hours                                  | Yes, nothing to spare               | 30 days              | Daily for 30 days, monthly for 12 months                                  | Yes                      | Yes, Denver                                        |
| Docs           | 7 days                | 7 days                                    | Yes, nothing to spare               | 8 weeks              | Weekly for 8 weeks, monthly for 6 months                                  | Yes                      | Yes, Denver                                        |
| Staff hub      | 24 hours              | 24 hours. Everything, if the room is lost | Yes, if the NAS survives            | 14 days              | Daily for 14 days                                                         | Yes, if the NAS survives | **No**, same room (gap 3)                          |

##### 4.2 How long it would really take

From the June 17, 2026 restore test: one person, one job at a time, everything built in Atlanta from the off-site copies. The Dallas column is that test plus DNS. The first two columns are added up from the same pieces and have not been tried as such. The hub time is from the real rebuild in January 2026.

[TABLE]

What would be lost is in 4.1, and again at the top of each procedure in section 6. The times do not include finding out what is wrong. They assume the people named in each procedure answer the phone.

#### 5. Backups

##### 5.1 What runs and when

[TABLE]

All times are Houston time. The Coldbrook copies are made with restic, encrypted, with a separate password for each server. The site code is not in these backups. It is in GitHub, in the repos shop-site, www-site, service-portal, erp-connector and server-config.

**How it has been running.** From July 30 to August 12, 2026 there were 811 runs and 4 failures. All four were on August 5 between 01:05 and 01:40, when Coldbrook could not be reached: two store runs and the nightly www and portal databases. The store was covered again at 02:05. The other two were run by hand at 08:12. The August 1 checks found no errors.

##### 5.2 Checking that they ran

A failed job sends an email, but only to Roger Rivera (gap 4). A job that never starts sends nothing. So until gap 4 is fixed the copies have to be looked at by hand. On db01, web01 and app01, as root:

[TABLE]

The newest store database should be less than 35 minutes old, the nightly jobs from last night, docs from last Sunday. For the hub, on hq-web2: ls -lh /mnt/nas/webbackup/hub. Two files from last night, about 31 MB and 3.3 GB.

##### 5.3 Passwords and keys

Never write a password or key in this document. It gets printed. The password manager is a cloud service and does not depend on HQ or Trinity.

| **What**                                                                    | **Where it is kept**                                                                                                   | **Who has it**             |
|-----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|----------------------------|
| Backup passwords, one per server. Without them the backups cannot be opened | Vault "Web Infrastructure", items "restic db01", "restic web01", "restic app01". Also on each server in /etc/restic/pw | Josiah, Roger, Liam, Diana |
| Coldbrook storage keys and console login                                    | Same vault, "Coldbrook"                                                                                                | Josiah, Roger, Liam, Diana |
| Ansible vault password, needed for every playbook                           | Same vault, "Ansible vault"                                                                                            | Josiah, Roger, Liam        |
| Trinity console login                                                       | Same vault, "Trinity console". The second factor is on each person's own phone                                         | Josiah, Roger, Liam, Diana |
| Marlin, Postlane and GitHub logins                                          | Same vault, one item each                                                                                              | Josiah, Roger, Liam        |
| Root password for hq-web2                                                   | Same vault, "hq-web2"                                                                                                  | Roger, Liam                |
| Emergency kit for the password manager                                      | Sealed envelope, fire safe, San Antonio branch office                                                                  | Diana, Jeffrey             |

#### 6. Recovery procedures

##### 6.1 Declaring an incident

1.  Whoever notices calls the first person on the list in section 3. No answer in 15 minutes, call the next.

2.  That person takes a first look (30 minutes at most) and calls Diana Wells. If she cannot be reached in 15 minutes, call Jeffrey Olson.

3.  Diana or Jeffrey declares the incident. Write down the time, the recovery clock starts here.

4.  Diana tells the site owners what is down and when to expect the next update, at least every 2 hours.

5.  Pick the procedure: one site (6.2), one Trinity server (6.3), all of Dallas (6.4), the HQ server room or the hub (6.5).

**What you need**

A laptop with WireGuard, Ansible, a copy of the server-config repo, and the password manager. You log in to the Trinity servers by SSH over WireGuard straight from the laptop. It does not go through HQ. If that fails, use the console in the Trinity web page.

**How to read the steps**

[TABLE]

**Names used in the commands**

| **Site** | **site=**     | **Files on** | **Files tag** | **Folder to restore**              | **Database on db01, and its tag** |
|----------|---------------|--------------|---------------|------------------------------------|-----------------------------------|
| Store    | shop          | web01        | shop-files    | /var/www/shop/shared               | shop_prod                         |
| Portal   | service       | app01        | service-files | /srv/service-portal/shared/storage | service_prod                      |
| www      | www           | web01        | www-files     | /var/www/www/shared                | www_prod                          |
| Docs     | none, no code | app01        | docs-files    | /srv/docs                          | none                              |

##### 6.2 One site is broken or hacked, the servers are fine

| **Who**             | Web lead (Josiah, then Roger, then Liam). For the hub: Liam                                                                                                                              |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Time**            | Store 2 h 30 min, portal 2 h 05 min, www 40 min, docs 1 h 05 min for a full restore. A bad release alone: about 35 min. Added up from the June test, plus 10 min to save the broken copy |
| **Meets targets?**  | Time: yes for every site, once you know what is wrong. For the store that leaves 1 h 30 min to find out                                                                                  |
| **What is lost**    | Files: back to the copy you choose. Database, if you have to go back: everything after that copy. Newest copies: store 30 min, portal and www last night, docs last Sunday               |
| **Use 6.3 instead** | If an intruder may have had root, or other sites on the same server look wrong too. Treat the server as lost and build a clean one                                                       |

| **What is wrong**                    | **Do these steps**          |
|--------------------------------------|-----------------------------|
| It broke right after a code release  | 1, 3, 4, then 10 to 13      |
| Files or pictures missing or damaged | 1 to 3, 5, 6, then 10 to 13 |
| Data wrong or missing                | 1 to 3, 5, 8, then 10 to 13 |
| Hacked                               | All of them except 4        |

[TABLE]

**Checks for each site** (used by every procedure)

| **Site** | **Check**                                                                                                                                                                                                 |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Store    | Home page and 3 category pages. Log in as the test customer. Place a test order with the Corduroy test card, see that the email arrives and the order shows up in the ERP. Compare 5 prices with the ERP. |
| Portal   | Log in as the test customer. Open an old ticket with photos. Open a new ticket with a photo. See that a saved gate code displays.                                                                         |
| www      | Home page, locations page. Send a quote request and see that it arrives in sales@.                                                                                                                        |
| Docs     | Open ten PDFs at random. Try the search box.                                                                                                                                                              |
| Hub      | Log in. Open a news item and an HR form.                                                                                                                                                                  |

**Hub.** On hq-web2, save the broken state, then restore from the NAS. Last night's copy or older, up to 14 days. Under 2 h 15 min.

[TABLE]

##### 6.3 Loss of one Trinity server

| **Who**            | Web lead. Liam only if the connector cannot reach the ERP                                                                                                                                     |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Time**           | **web01** lost: store 2 h 30 min, www 2 h 55 min. **db01** lost: store 1 h 45 min, portal 2 h 05 min, www 2 h 20 min. **app01** lost: portal 2 h 20 min, docs 3 h 15 min                      |
| **Meets targets?** | Time: yes, but for app01 only if the portal's .env file is found. Data: **no for the portal** (up to 24 hours against 4)                                                                      |
| **What is lost**   | web01: up to a day of uploaded pictures, no orders. db01: about 30 min of orders, up to 24 hours of tickets and quote requests. app01: up to 24 hours of job photos, up to 7 days of new PDFs |
| **Not tried yet**  | The times are added up from the June test. Moving the addresses to a new server in Dallas was not part of it. DNS does not change, so there is no DNS wait                                    |

**First, whichever server it is**

| **No.** | **Step**                                                                                                                                                                                 | **Min.** |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| 1       | Restart the server from the Trinity console and call Trinity. If it comes back, run the checks in 6.2 and stop here. If Trinity cannot give a time, do not wait for it: build a new one. |          |
| 2       | **app01: try to get the .env file off it before anything else.** See the box under C.                                                                                                    |          |
| 3       | Power the old server off and take its addresses off it. **Do not delete it** until the incident is closed.                                                                               |          |

**A. web01 lost** (store and www down)

[TABLE]

**B. db01 lost** (store, portal and www down)

[TABLE]

**C. app01 lost** (portal and docs down)

[TABLE]

[TABLE]

##### 6.4 Loss of Trinity's Dallas data center

| **Who**            | Web lead on the servers. Liam for the VPN tunnel. Beatriz for the store                                                                                                                                     |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Time**           | Store **3 h 35 min**, portal **7 h 05 min**, www **7 h 40 min**, docs **8 h 40 min**. Measured in June, plus DNS. The last three include a full hour for DNS. With step 2 done early it is nearer 5 minutes |
| **Meets targets?** | Time: yes. The store has only 25 min to spare. The portal only if its .env file is found, see the box on page 12. Data: **no for the portal** (up to 24 hours against 4)                                    |
| **What is lost**   | About 30 min of orders, up to 24 hours of tickets, job photos and quote requests, a day of pictures, up to 7 days of new PDFs. The hub is not affected                                                      |
| **Move or wait?**  | Ask Trinity for a time. Diana decides. The store has 25 min to spare, so settle it within 15 min of declaring. The portal has less than an hour                                                             |

Everything is rebuilt in Trinity's Atlanta site, ATL1, from the Denver copies. Our Dallas addresses do not move there, so DNS has to change. The clock starts when the incident is declared.

[TABLE]

##### 6.5 Loss of the server room at Harrisburg Blvd

| **Who**            | Liam leads, with the web lead. The ERP, VPN and network are in IT-011                                                                                                                                         |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Time**           | Store, portal, www and docs **stay up**. Hub: **no time can be given**, because its only backup is in the same room. 2 h 15 min if the NAS, or a copy taken off it, survives and Liam has a host to run it on |
| **Meets targets?** | Public sites: yes. **Hub: no**, neither the 3 days nor the 24 hours                                                                                                                                           |
| **What is lost**   | Hub: everything, unless a copy is found. Store: nothing, but prices and stock stop updating and orders do not reach the ERP                                                                                   |
| **Also use this**  | If only hq-web2 has failed and the NAS is fine: start at step 4. That was done for real in January 2026 in 2 h 15 min                                                                                         |

[TABLE]

##### 6.6 Before a storm

Start when the National Weather Service puts Harris County under a tropical storm or hurricane watch, or when Jeffrey Olson says so. The store, portal, www and docs run in Dallas and **stay up** through a storm in Houston. Only the hub and the link to the ERP are at risk.

[TABLE]

##### 6.7 Closing the incident

1.  On every server that was rebuilt, start the timed jobs the same night: systemctl start cron. Until then it makes no backups. Check that crontab -l lists the backups in section 5.1.

2.  Run a full backup of whatever was restored and check that it finished (section 5.2):

[TABLE]

3.  Each owner confirms their site is working.

4.  Once Diana agrees, delete the /root/incident folders (they hold customer data) and any dead Trinity server. Never delete an old app01 before its .env file is safe.

5.  Write down what happened, what was lost and how long it took. Update this plan if a step was wrong.

#### 7. Known gaps

##### 7.1 Open gaps

Most serious first. Nothing has been changed on the servers yet. Due dates are for Diana to fill in.

| **No.** | **Gap**                                                                 | **What it means**                                                                                                                                                                  | **Suggested fix**                                                                                                                                   | **Who**      | **Due** |
|---------|-------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------|
| 1       | The portal's settings file (.env, with the APP_KEY) is in no backup     | If app01 or Dallas is lost, the portal cannot be put back as it was. Settings retyped, and the customers' saved gate and alarm codes lost for good. The 8 hours cannot be promised | Put a copy in the password manager now. It takes minutes and changes nothing on the server. Then add the file to the nightly app01 backup           | Josiah       |         |
| 2       | Portal tickets and job photos are backed up once a night                | Up to 24 hours lost against a target of 4, including the photos that prove warranty work                                                                                           | Back up the database and the photos every hour. The runs take about 1 and 5 minutes. Keep all copies for 2 days, as for the store                   | Josiah       |         |
| 3       | The hub's only backup is in the same room as the hub                    | Fire or flood: hub and backup both gone, for good. There has been no copy outside since the USB drive stopped on June 30, 2026                                                     | Send the nightly hub backup to Coldbrook as well, about 4 GB. Until then, take a copy out before a storm (6.6)                                      | Josiah, Liam |         |
| 4       | Failure emails go only to Roger, and a job that never starts sends none | On August 5 four runs failed around 01:30 and were put right at 08:12. With Roger away or moved to the ERP project, nobody would know                                              | Send the emails to an address that Josiah and Liam both read. Add a daily check that warns when a copy is overdue                                   | Josiah       |         |
| 5       | A missed store backup breaks the 1 hour target                          | One missed run means about 62 minutes of orders at risk. On August 5 two were missed in a row: up to 1 h 32 min                                                                    | Try again after a few minutes when a run fails, and keep a second copy of the store database somewhere other than Coldbrook                         | Josiah       |         |
| 6       | If Dallas is lost the store has 25 minutes to spare                     | One delay, or a slow decision to move, and the 4 hours are missed                                                                                                                  | Two people build db01 and web01 side by side. On the June times that saves up to 55 minutes. Try it in the next test                                | Josiah, Liam |         |
| 7       | DNS for www, service and docs takes up to 1 hour to change              | Up to an hour longer before customers see the portal, www and docs if Dallas is lost                                                                                               | Set the TTL at Marlin to 300 seconds, as it is for the store. No cost                                                                               | Josiah       |         |
| 8       | www, docs and hub meet their targets with nothing to spare              | One missed run breaks them. www went 31 hours between copies on August 4 to 5. A missed Sunday means 14 days for docs                                                              | Back up www every 6 hours, docs every night (a run takes 5 minutes) and the hub twice a day                                                         | Josiah       |         |
| 9       | Each Trinity server can delete its own off-site backups                 | The servers clear out old copies themselves, so someone who breaks in as root could wipe the backups too                                                                           | Ask Coldbrook whether copies can be locked against deletion for 30 days, and what it costs. Check that each server has its own key                  | Josiah       |         |
| 10      | Some of this plan has never been tried                                  | Not tried: repairing one site, replacing a server inside Dallas, the portal without the live server's .env, the hub since January. The hub has no playbook                         | Restore test twice a year. Next time include the portal and the hub, from backups only. Write a playbook for the hub                                | Josiah, Liam |         |
| 11      | Access does not match who is on call                                    | Coldbrook and GitHub will not take a call from Liam. Josiah does not have the hq-web2 root password. The test customer and test card are not on the key list                       | Add Liam with both vendors, share the hq-web2 item with Josiah, put the test logins in the vault. Liam checks that his laptop can run the playbooks | Josiah, Liam |         |

##### 7.2 Last year's gaps (version 2.1)

| **No.** | **Gap in 2.1**                                                | **Now**                                                        | **What happened**                                                                                                                                                                                       |
|---------|---------------------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Only off-site copy is the weekly USB drive                    | **Closed** for store, www and docs. **Still open** for the hub | The three sites moved to Trinity on May 16 and 17, 2026 and are backed up to Denver: store every 30 minutes, www nightly, docs weekly. The hub stayed at HQ and lost its USB copy on June 30. Now gap 3 |
| 2       | Restoring the store has never been tried from start to finish | **Closed**                                                     | Done June 17, 2026 in Atlanta from the off-site copies: 3 h 25 min, or 3 h 35 min with DNS. What is still untried is in gap 10                                                                          |
| 3       | Certificate private keys are not backed up                    | **Closed**                                                     | The certificate folders on web01 and app01 are backed up every night and were restored in the June test                                                                                                 |

#### 8. Review and sign-off

Reviewed every August and after any change of server, host or backup method.

| **Version** | **Date**        | **Who**         | **Change**                                                                                                                                 |
|-------------|-----------------|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | June 14, 2023   | Roger Rivera    | First version                                                                                                                              |
| 2.0         | August 16, 2024 | Roger Rivera    | Added staff hub, USB rotation, storm checklist after Hurricane Beryl                                                                       |
| 2.1         | August 22, 2025 | Roger Rivera    | Phone numbers, sizes, gaps list                                                                                                            |
| 3.0         | August 13, 2026 | Josiah Thompson | Complete replacement after the move to Trinity Cloud. Added service portal, new targets, off-site backups, Dallas recovery, pull-out sheet |

| **Approved by**         | **Signature** | **Date** |
|-------------------------|---------------|----------|
| Diana Wells, IT Manager |               |          |
