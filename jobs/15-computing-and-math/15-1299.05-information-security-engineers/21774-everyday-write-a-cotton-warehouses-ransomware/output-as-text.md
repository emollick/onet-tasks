# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## YCC\_Ransomware\_Plan.docx

[Open the file](output/YCC_Ransomware_Plan.docx) · Word document, 250 KB

[TABLE]

[TABLE]

[TABLE]

**Somebody asking questions?** Gins: send them to Sandra. Anybody else: Kenneth, 806-555-0110.

Post by every computer. August 2026. Takes the place of the March 2021 sheet. Throw that one away.

**Ransomware Response and Recovery Plan**

Yellowhouse Cooperative Compress. For the board, August 27, 2026. Not in force until Kenneth Berry approves it.

#### 1. The short answer

**If the backups in our building are still good, trucks are back on the computer about 20 hours after the systems go off**, at all three sites. Every time limit the managers set is met.

**If all we have is the cloud copy, Main takes about 29 hours. Sandra's limit is 24, so we miss it by 5.4.** The other time limits are met. We could also lose up to a day of bale records, about 8,100 bales in the worst case. Sandra's crew can key about 1,900 on top of regular work.

**The first case is tighter than it looks.** Main has 3.6 hours to spare. The insurance company's forensic firm can take up to 4 hours to start work, and our hours do not include a wait. If they take all 4, Main misses by 0.4 hours. That is why Judy calls the hotline in the first hour.

| **What**                              | **Longest down, in season** | **Local backups: back at hour** | **Result** | **Cloud only: back at hour** | **Result**           |
|---------------------------------------|-----------------------------|---------------------------------|------------|------------------------------|----------------------|
| **Receiving at Main**                 | 24 hours                    | 20.4                            | Makes it   | 29.4                         | **Misses by 5.4 h**  |
| **Receiving at Brownfield and Ralls** | 36 hours                    | 19.8                            | Makes it   | 30.4                         | Makes it             |
| **Electronic warehouse receipts**     | 48 hours                    | 22.6                            | Makes it   | 42.2                         | Makes it             |
| **Shipping and load-out**             | 48 hours                    | 22.6                            | Makes it   | 42.2                         | Makes it             |
| **Payroll**                           | 72 hours                    | 21.3                            | Makes it   | 33.9                         | Makes it             |
| **Accounting, patronage, 1099s**      | 5 days                      | 21.3                            | Makes it   | 33.9                         | Makes it             |
| **S: drive and HR files**             | 5 days                      | 28.8                            | Makes it   | 74.2                         | Makes it             |
| **Cameras**                           | 7 days                      | 28.3                            | Makes it   | 40.9                         | Makes it             |
| **Email**                             | 1 day                       | At Microsoft                    | Makes it   | At Microsoft                 | Makes it             |
| **Bale records lost**                 | 4 hours                     | 15 minutes                      | Makes it   | Up to 16.9 receiving hours   | **Misses by 12.9 h** |

Hours count from the minute the systems go off. From February through September every time limit is met in both cases. In the cloud case we could also lose up to 27 hours of load sheets, against the one day Sandra can re-key. The Excel schedule shows each server.

##### What we are asking for

Our first choice for closing the gap is the faster internet line. At twice the speed we measured in June, Main is back from the cloud at hour 23.3. That is inside 24 but leaves little room, so we also want a spare server kept ready. With both, it is hour 16.8. Section 12 has the rest of the list.

1.  **Kenneth and the board:** order the 1 Gbps line at Main by August 28. The carrier says about two weeks, so it can be in for the September 14 test. We do not have a price yet.

2.  **Blackwater:** put SCALE01 and the SQL log backups into the cloud copy before October 1.

3.  **Judy:** ask Mesa Ridge whether we may restore onto a spare server while their firm works on ours.

4.  **Kenneth:** set a practice for the week of September 21.

#### 2. Who decides

Agreed August 5 by Kenneth, Judy, Sandra and Yasmin. Phone numbers are in Appendix A.

| **Decision**                                          | **Who decides**                  | **If they can't be reached** | **Conditions**                                                                                                              |
|-------------------------------------------------------|----------------------------------|------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **Cut one PC, laptop or handheld off the network**    | Blackwater on-call               | Not needed                   | No need to ask. Tell Diane after.                                                                                           |
| **Cut off servers, site links, VPNs or the internet** | Blackwater on-call               | Not needed                   | **Any hour, nights and weekends, no need to ask.** Call Kenneth within 15 minutes. October through January call Sandra too. |
| **Declare an emergency and start this plan**          | Kenneth                          | Judy                         | If neither answers in 30 minutes, Yasmin starts it.                                                                         |
| **Stop receiving, use paper, send trucks elsewhere**  | Sandra                           | Barbara                      |                                                                                                                             |
| **Stop and restart the StapleDoc connection**         | Barbara                          | Sandra                       | Blackwater may stop it right away and tell her after.                                                                       |
| **Call the insurance hotline**                        | Judy                             | Kenneth                      | Same day, without waiting for all the facts. This plan aims for the first hour.                                             |
| **Start wiping and restoring**                        | Kenneth                          | Judy                         | Only after the forensic firm releases the machines in writing.                                                              |
| **Choose which backup date to go back to**            | Ethan Rahman, Blackwater         | Yasmin                       | With the forensic firm. Tell Sandra and Barbara how much must be keyed back in.                                             |
| **Put a system back in use**                          | The manager who uses it          | Judy                         | After Blackwater says it is clean.                                                                                          |
| **Spend money**                                       | Kenneth, up to \$25,000          | Judy, up to \$10,000         | Over \$25,000 goes to the board chair.                                                                                      |
| **Talk to the attackers, or pay**                     | Board chair and Kenneth together | Nobody else                  | Never without the insurance company's written okay.                                                                         |
| **Speak to gins, growers, merchants or press**        | Kenneth                          | Judy                         | Sandra may tell gins "our systems are down, we are on paper tickets" without asking.                                        |
| **Tell employees**                                    | Janet                            | Judy                         | Wording from Kenneth.                                                                                                       |

#### 3. The first hours

Use cell phones and the yard radios. If the internet is cut the desk phones go dead. Everyone writes down what they did and when (Appendix B). HV01 and HV02 are the two big machines in Main's server room that nearly all our servers run on. REPO01 holds the backups in our building. BKP01 runs them.

| **By**              | **Who**                      | **What they do**                                                                                                                                                                                                                                                                                |
|---------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Right away**      | Whoever sees it              | Page 1: stop, unplug, leave the power on, call Blackwater.                                                                                                                                                                                                                                      |
| **30 minutes**      | Blackwater on-call           | Working remotely. Cuts off what is infected, then anything it could spread to (section 4). Calls Kenneth within 15 minutes of cutting any server or site, and Sandra in season. Calls Ethan and Yasmin. Sends people: Main within 2 hours, Brownfield or Ralls within 3.                        |
| **30 minutes**      | Kenneth                      | Declares the emergency. If he and Judy can't be reached in 30 minutes, Yasmin does. Tells the board chair.                                                                                                                                                                                      |
| **45 minutes**      | Sandra                       | Puts all three sites on paper tickets. Tells gins "our systems are down, we are on paper tickets." Asks them to keep emailing bale lists.                                                                                                                                                       |
| **45 minutes**      | Barbara                      | Confirms with StapleDoc, 800-555-0158, warehouse code 448210, that our connection is shut off.                                                                                                                                                                                                  |
| **1 hour**          | Judy                         | **Calls the claim hotline, 800-555-0142, policy MRS-CY-4417-26.** Asks for the breach lawyer and the forensic firm right then, and for the firm to copy HV01 first. Writes down the time, the name and the claim number. Then calls the bank fraud desk to freeze online banking, then Rebecca. |
| **1 hour**          | Diane                        | Turns nothing off. Photographs screens. Gets the 8 spare laptops out and keeps them off our network. Forwards the main phone number to a cell.                                                                                                                                                  |
| **2 hours**         | Blackwater                   | Locks the accounts in section 8, saves the logs in section 5, and looks at REPO01 at its own screen. Tells Kenneth: **local case or cloud case.** In the cloud case, calls Llano Scale to have someone at Main by hour 11.                                                                      |
| **2 hours**         | Janet                        | Tells employees by text or phone, in Kenneth's words.                                                                                                                                                                                                                                           |
| **2 to 8 hours**    | Forensic firm                | Copies HV01 and HV02 and releases them in writing. Ethan and the firm settle on the backup date.                                                                                                                                                                                                |
| **8 hours**         | Kenneth                      | With the written release in hand, okays the wipe. Starts sooner if the release comes sooner.                                                                                                                                                                                                    |
| **8 to 12.5 hours** | Blackwater                   | Wipes and rebuilds HV01, builds a new BKP01, starts the first restore. Diane images the first three PCs.                                                                                                                                                                                        |
| **Hour 12**         | Kenneth, Sandra, Judy, Ethan | Check in by phone. Is Main going to make hour 24? If not, Sandra starts moving trucks (section 7).                                                                                                                                                                                              |

**After 10 PM or on a weekend** nothing changes about who acts. Blackwater cuts first and calls second. If it starts overnight, Sandra has paper tickets out before trucks start at 6 AM.

#### 4. How we stop it

Blackwater works down this list and goes as far as the attack calls for. Every machine stays powered on.

|       | **Cut**                                                                                             | **What stops when we do**                                                                                                                                                                                                                       |
|-------|-----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1** | The infected machines, one click each in EDR, Blackwater's security tool                            | Only those machines. NVR01 has no EDR, so the camera network is blocked at the firewall instead.                                                                                                                                                |
| **2** | The backup server and REPO01. On site, unplug REPO01's network cable and leave it running           | Backups. The copies on REPO01 are locked for 14 days, but we don't leave it where they can reach it.                                                                                                                                            |
| **3** | Staff VPN and both vendor VPNs (BaleSight, Llano Scale)                                             | Remote work and vendor support                                                                                                                                                                                                                  |
| **4** | Links between Main, Brownfield and Ralls. DC02 at Brownfield is cut off too                         | BaleSight at Brownfield and Ralls, and their logins. They go to paper.                                                                                                                                                                          |
| **5** | The StapleDoc connection, at our end and by phone at theirs                                         | New receipts and shipping orders. Receipts already issued are safe.                                                                                                                                                                             |
| **6** | Servers from offices, scales, handhelds and NAS01                                                   | All computer work at Main. Paper tickets.                                                                                                                                                                                                       |
| **7** | Internet at all three sites, except EDR, Blackwater's remote tools, the phones and the cloud backup | Web and cloud services from our PCs. Email still works on cell phones.                                                                                                                                                                          |
| **8** | All internet. Last resort                                                                           | Desk phones, EDR and Blackwater's remote control, so someone has to be on site. **Unplug the cellular backup too. It comes on by itself when the fiber drops.** Brownfield and Ralls have their own lines, so cut each one at its own firewall. |

Blackwater also stops YCC logins from syncing to Microsoft 365, signs everyone out, and resets passwords there, so the attacker can't follow us into email.

**Nobody** turns off a server, runs a cleanup tool, deletes a file, or logs in to an infected machine with an administrator account.

#### 5. Evidence and the insurance company

| **What the policy says**                                                                              | **What we do**                                                                                                                                                                   |
|-------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Call the hotline as soon as practicable, never later than 48 hours after any manager knows            | Judy calls within the first hour. Kenneth if she can't. Telling Rebecca does not count.                                                                                          |
| They assign the breach lawyer and forensic firm. The firm starts within 4 hours of being assigned     | We don't hire our own. Blackwater is approved for restoring, up to \$185 an hour, and **not for forensic work**. Blackwater saves evidence and leaves the examining to the firm. |
| Don't wipe, reimage, rebuild or restore over an affected system until the firm releases it in writing | Kenneth keeps the release. This covers PCs and handhelds, not just servers. Unplugging from the network is allowed.                                                              |
| Up to \$15,000 to stop the spread in the first 24 hours without asking                                | Blackwater tracks those hours separately.                                                                                                                                        |
| Lost income counts after the first 10 hours, for up to 90 days                                        | Judy writes down when the systems went off and when each came back.                                                                                                              |
| Keep a dated record of decisions, actions and costs                                                   | Appendix B, from the first minute.                                                                                                                                               |

**Save before anything is wiped:** the ransom note and photos of screens, firewall and VPN logs from all three sites, EDR history (90 days), Windows logs from the servers, Microsoft 365 sign-in logs, REPO01 and BKP01 logs, and the forensic copies of HV01 and HV02. Keep DC02, NAS01 and the first infected PC unplugged and untouched until the firm says so.

**Money:** the first \$25,000 is ours. Two Blackwater engineers around the clock through hour 74 could reach about \$27,000 at the top rate. In the cloud case Kenneth calls the board chair early.

#### 6. Which backup, and how it all comes back

##### Local or cloud

- **Local case.** REPO01 starts, its copies open, and there is a copy from before the attacker got in. Copies go back 14 days. Bale records are lost back to the last log backup, 15 minutes or less.

- **Cloud case.** REPO01 is gone or won't open, or the attacker was in longer than 14 days. Cloud copies go back 30 days. Records are lost back to the last finished nightly copy.

- **In longer than 30 days.** No copy is sure to be clean. We build new Windows servers and bring back only the data. These hours would not hold. Kenneth hears that from Ethan the same day.

Ethan and the forensic firm pick the newest date that is before the first sign of the attacker. The newest copy is not always the right one. Each extra night we go back can mean another 7,650 bales to key, so where they can, they take Windows from the older date and the databases from the newest clean one.

##### Steps before the first server: 12.5 hours in both cases

| **Step**                                                        | **Hours** | **Done at** |
|-----------------------------------------------------------------|-----------|-------------|
| Cut off the network, lock accounts, save logs, call everybody   | 2.0       | 2.0         |
| Forensic firm copies HV01 and HV02 and releases them in writing | 6.0       | 8.0         |
| Wipe and rebuild HV01                                           | 3.0       | 11.0        |
| Build a new BKP01 and connect it to the backup copy             | 1.5       | 12.5        |

##### Servers, in order

|        | **Server** | **What it brings back**           | **Size, GB** | **Local: restore hours** | **Local: ready at** | **Cloud: restore hours** | **Cloud: ready at** |
|--------|------------|-----------------------------------|--------------|--------------------------|---------------------|--------------------------|---------------------|
| **1**  | DC01       | Logins. Nothing works without it  | 80           | 0.3                      | 13.8                | 1.3                      | 14.8                |
| **2**  | SQL01      | Bale, scale and Sage databases    | 600          | 2.5                      | 16.8                | 10.0                     | 25.3                |
| **3**  | WMS01      | BaleSight                         | 120          | 0.5                      | 17.6                | 2.0                      | 26.6                |
| **4**  | RF01       | Handhelds                         | 40           | 0.2                      | 18.1                | 0.7                      | 27.1                |
| **5**  | SCALE01    | Truck and bale scales             | 40           | 0.2                      | 18.6                | 3.0 rebuild              | 27.6                |
| **6**  | PRT01      | Bale tickets, tags, load sheets   | 40           | 0.2                      | 19.1                | 0.7                      | 28.1                |
| **7**  | RDS01      | BaleSight at Brownfield and Ralls | 150          | 0.6                      | 19.8                | 2.5                      | 30.4                |
| **8**  | EWR01      | Connection to StapleDoc           | 50           | 0.2                      | 20.6                | 0.8                      | 31.3                |
| **9**  | ACCT01     | Sage 300 and payroll              | 160          | 0.7                      | 21.3                | 2.7                      | 33.9                |
| **10** | FS01       | S: drive and HR files             | 2,400        | 10.0                     | 28.8                | 40.0                     | 74.2                |

"Ready" means restored, scanned and checked. All ten come back on HV01, which has the room. One engineer restores, one server at a time, because two at once each go half as fast. A second engineer checks behind.

SCALE01 is not in the cloud copy today. In the cloud case Llano Scale rebuilds it with Diane, 3 hours, starting when HV01 is ready.

##### Computers, handhelds and the rest

| **What**                                            | **Who**                     | **Local: done at** | **Cloud: done at** |
|-----------------------------------------------------|-----------------------------|--------------------|--------------------|
| First computers: 8 spare laptops, then 3 PCs imaged | Diane                       | 8.8                | 8.8                |
| 28 handhelds at Main, wiped and re-enrolled         | Diane or a helper           | 20.4               | 29.4               |
| 12 handhelds at Brownfield, 8 at Ralls              | One person at each site     | 19.1               | 28.1               |
| Barbara's match, then the StapleDoc connection on   | Barbara, Blackwater         | 22.6               | 42.2               |
| DC02 at Brownfield: wiped, never restored           | Blackwater                  | 21.8               | 32.4               |
| HV02, then NVR01 and 64 cameras. No old footage     | Blackwater, Hub Security    | 28.3               | 40.9               |
| All other PCs, 4 at a time, 50 minutes a batch      | Diane and a Blackwater tech | 36.3               | 45.3               |

**Spare laptops:** two each to Brownfield and Ralls, where nobody can image a PC, and four to Main's scale house and receiving. The receipts and shipping offices get the first three imaged PCs. Hub works business hours, so cameras may slip a day or more. In January, 1099s and W-2s already come ahead of the S: drive in this order.

(picture)

The S: drive server, FS01, is off the chart in the cloud case: ready at hour 74.2. In the local case, hour 28.8. Numbers beside the bars are the hour each is ready.

#### 7. Keeping trucks moving on paper

**Tickets.** One three-part ticket for each truck: gin, gin bale numbers, truck weight, warehouse row. Main has 400 and uses about 50 on a heavy day. Brownfield and Ralls have 150 each and use about 20 and 15.

**How long.** Main can run one day on paper before bales stack up without locations. Brownfield and Ralls can run a day and a half.

**Covering the 5.4 hours we are short in the cloud case.** If all of it falls in receiving hours, that is about 17 trucks. Sandra decides by hour 12, so there is time to call the gins:

- Send up to 15 trucks a day to Brownfield and Ralls, which have until hour 36.

- Ask gins to hold the last few loads until Main is back.

- If the gap falls between 10 PM and 6 AM, no trucks are affected.

**Keying it back in.** One clerk keys about 250 bales an hour. Sandra's crew can absorb about 4 hours of a heavy day, 1,900 bales. Line up extra people in both cases.

| **Worst case, heavy days**                 | **Local**   | **Cloud**    |
|--------------------------------------------|-------------|--------------|
| **Bales lost from the system**             | About 120   | About 8,100  |
| **Bales taken on paper while we are down** | About 7,650 | About 10,400 |
| **Clerk-hours to key both**                | About 31    | About 74     |

Key the lost bales first. They were received on the computer, so there may be no paper ticket. Use the gins' emailed lists and StapleDoc's report for weights. Some warehouse rows may have to be walked and scanned. In the cloud case we need **at least two clerks keying around the clock, and we planned on three**, to have receipts and shipping back inside 48 hours.

#### 8. Keeping the attacker from coming back with the backup

1.  Wipe the host first. Nothing is restored onto a machine the attacker could have touched.

2.  Restore onto a closed-off network with no link to the old one. The only ways out are to the cloud copy and to EDR.

3.  Use a date from before the first sign of the attacker, agreed with the forensic firm.

4.  Bring DC01 up first, alone. DC02 stays unplugged until it is wiped, or it would hand the attacker's changes back to DC01.

5.  Change the passwords in the table below before the system that uses them goes live.

6.  Scan each server with EDR, start it, and test it. If anything is found, stop and go back a date.

7.  Blackwater says it is clean. Then the manager who uses it says it is back in use.

8.  Wiped PCs and handhelds only. An old PC is never plugged into the new network.

9.  Open connections one at a time: handhelds and scales, Brownfield and Ralls, StapleDoc, then vendors only while they are working.

10. Turn nightly backups back on as soon as the first servers are live, to a clean place. Blackwater watches around the clock for 14 days.

| **Change these**                                                 | **When**                                                                                               | **Who**               |
|------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|-----------------------|
| **All domain administrator accounts, and krbtgt twice**          | With DC01, before anything joins it                                                                    | Blackwater, Diane     |
| **svc_sql**                                                      | With SQL01                                                                                             | Blackwater            |
| **svc_balesight**                                                | With WMS01. **BaleSight has to be on the phone.** Call them an hour ahead, 800-555-0151, customer 2086 | Blackwater, BaleSight |
| **svc_scale and Llano's VPN login**                              | With SCALE01                                                                                           | Blackwater, Llano     |
| **svc_ewr, the StapleDoc key and yccuser01**                     | With EWR01, before the connection goes on                                                              | Blackwater, StapleDoc |
| **Backup server, cloud backup and Microsoft 365 administrators** | First 2 hours                                                                                          | Blackwater            |
| **HV01, HV02, firewalls, REPO01 and NAS01**                      | As each is rebuilt or turned back on                                                                   | Blackwater            |
| **Every employee's password, with a fresh sign-in to email**     | At first login                                                                                         | Everybody, Diane      |
| **Bank portal logins**                                           | From a clean laptop, before the freeze is lifted                                                       | Judy, Kenneth         |

#### 9. Turning receipts back on

If we go back to an older backup and start sending, we could try to write a second receipt on a bale that already has one. Barbara owns this step.

1.  Keep the connection off, at StapleDoc's end as well as ours.

2.  From a clean laptop, log in to StapleDoc and download the report of receipts issued.

3.  Key in the bales that were lost.

4.  Match our bales to StapleDoc's. Mark every bale that already has a receipt so it can't be sent again.

5.  Blackwater and StapleDoc put in the new key and password.

6.  Barbara says go. Send a small batch, check it, then turn it on all the way. Shipping starts again from here.

Until then Barbara can look up any receipt already issued from any computer with internet. Two days late can be explained to growers. Three cannot, so she tells Kenneth by hour 36 if 48 is in doubt.

#### 10. If they ask for money

- **Only the board chair and Kenneth, together, decide** whether to talk or pay. Nobody else answers the note.

- Nothing is paid or promised until Mesa Ridge agrees in writing. Without that they pay nothing back. Their limit for payments is \$250,000.

- The breach lawyer checks whether the attacker is under sanctions. If so, paying is against the law and Mesa Ridge won't consent.

- Paying does not skip sections 5 to 9. Servers still have to be wiped and checked. It also doesn't prove stolen files were deleted.

- Both cases in this plan bring us back without paying.

#### 11. Who we tell

| **Who**                | **What**                                                                                                            | **Who says it**  |
|------------------------|---------------------------------------------------------------------------------------------------------------------|------------------|
| **Gins**               | "Our systems are down, we are on paper tickets. Please keep sending your bale lists." Nothing more without Kenneth. | Sandra           |
| **Employees**          | What to do, when to report, send questions to Kenneth. By text or phone.                                            | Janet            |
| **Growers, merchants** | When receipts and loads will start again.                                                                           | Kenneth          |
| **Press**              | One statement, checked by the breach lawyer.                                                                        | Kenneth          |
| **FBI**                | Report at ic3.gov. The breach lawyer usually files it.                                                              | Kenneth okays it |
| **Payroll bank**       | If payroll is down Wednesday at noon, ask the bank to repeat the last one and fix differences next time.            | Janet            |

##### Personal information

ACCT01, SQL01 and FS01 hold Social Security or tax ID numbers and bank accounts for **412 employees, current and past, and 2,140 growers**. Attackers often copy files before they lock them, so we assume it was taken until the forensic firm says otherwise. The breach lawyer decides who must be told and when. Our understanding, for the lawyer to confirm:

| **State**      | **Growers** | **Deadline as we understand it**                                                                                                                     |
|----------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Texas**      | 1,956       | People within 60 days of deciding there was a breach. The Attorney General within 30 days if 250 or more Texans are affected. We would be over that. |
| **New Mexico** | 163         | People within 45 days. The Attorney General if more than 1,000 residents are affected.                                                               |
| **Oklahoma**   | 21          | People without unreasonable delay. The Attorney General in larger breaches, 500 or more residents.                                                   |

Employees have not been counted by state. The lawyer should also say whether our warehouse license or our contracts require notice.

#### 12. Where we fall short, and what we would do

The dates are proposals. The first five matter most for this season.

| **The gap**                                                                                                                        | **What we would do**                                                                                                                                                                                                                                                       | **Who**       | **By** |
|------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|--------|
| **Main misses 24 hours in the cloud case.** SQL01 alone takes 10 hours to come down a 200 Mbps line.                               | Order 1 Gbps on the same fiber. At only twice today's speed Main is back at hour 23.3. If it runs as fast as REPO01, hour 20.4. Test it, because faster is not proven.                                                                                                     | Kenneth       | Aug 28 |
| **Up to a day of bale records lost in the cloud case.** SQL log backups stay in the building.                                      | Send the 15-minute log backups to the cloud too. They are about 8 GB on the busiest day we have logged. Then we would lose about an hour or less, inside Sandra's 4.                                                                                                       | Yasmin        | Sep 11 |
| **SCALE01 is not in the cloud copy.** Ticket BDT-20817 is open.                                                                    | Add it now. It is 40 GB. Keep Llano's installer and settings with Blackwater as well.                                                                                                                                                                                      | Yasmin        | Aug 28 |
| **A slow forensic start uses up our margin in the local case.**                                                                    | Judy calls in the first hour. Train a second person at Main on handhelds, which saves 1.2 hours and keeps Main inside 24 even with a 4-hour wait. Ask Mesa Ridge now who the firm is, whether they can do HV01 first, and whether they need the 14,000 GB of camera video. | Judy, Sandra  | Sep 11 |
| **We wait for the old servers to be released.** 8 hours before the wipe starts.                                                    | Keep the spare R740 from the June test built and unplugged, and restore to that. Main is back from the cloud at hour 22.9. It needs Mesa Ridge's okay in writing, a change to Kenneth's rule in section 2, and a check that the spare is big enough.                       | Judy, Yasmin  | Sep 25 |
| **The cloud case depends on the fiber.** On the cellular backup it would take days.                                                | Ask Blackwater whether it could restore from its own office and bring the server over.                                                                                                                                                                                     | Yasmin        | Sep 25 |
| **NAS01 is in no backup.** Old files and saved claim clips. Most office logins can write to it.                                    | Back it up or move what matters. Cut down who can write to it.                                                                                                                                                                                                             | Diane, Yasmin | Sep 25 |

… (the rest is in the original file)

## YCC\_Recovery\_Schedule.xlsx

[Open the file](output/YCC_Recovery_Schedule.xlsx) · Excel workbook, 47 KB

**Sheet: Summary**

| Ransomware recovery schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellowhouse Cooperative Compress. How many hours after the systems go off each part of the business is back, worked both ways. Starts from the agreed planning times, the August 10 backup report and the June 18 restore test. |   |   |   |   |   |   |
| Limits shown: In season. Example clock: systems off Tue Nov 10, 6:00 AM |   |   |   |   |   |   |
| What | Who | Limit, hours | Backups in our building good: back at hour | Result | Cloud copy only: back at hour | Result |
| Receiving and weighing at Main | Sandra | 24 | 20.4167 | Makes it, 3.6 h to spare | 29.4167 | MISSES by 5.4 h |
| Receiving and weighing at Brownfield and Ralls | Sandra | 36 | 19.8333 | Makes it, 16.2 h to spare | 30.4167 | Makes it, 5.6 h to spare |
| Electronic warehouse receipts | Barbara | 48 | 22.5833 | Makes it, 25.4 h to spare | 42.1904 | Makes it, 5.8 h to spare |
| Shipping and load-out | Sandra | 48 | 22.5833 | Makes it, 25.4 h to spare | 42.1904 | Makes it, 5.8 h to spare |
| Payroll | Janet | 72 | 21.3333 | Makes it, 50.7 h to spare | 33.9167 | Makes it, 38.1 h to spare |
| Accounting, patronage, 1099s | Judy | 120 | 21.3333 | Makes it, 98.7 h to spare | 33.9167 | Makes it, 86.1 h to spare |
| S: drive and HR files | Everybody | 120 | 28.8333 | Makes it, 91.2 h to spare | 74.1667 | Makes it, 45.8 h to spare |
| Cameras | Sandra | 168 | 28.3333 | Makes it, 139.7 h to spare | 40.9167 | Makes it, 127.1 h to spare |
| Email | Everybody | 24 | n/a | Keeps running at Microsoft | n/a | Keeps running at Microsoft |
| Records lost, worst moment to be hit |   |   |   |   |   |   |
| What | Who | Can re-key, hours | Local: hours lost | Result | Cloud: hours lost | Result |
| Bales received (counted in receiving hours) | Sandra | 4 | 0.25 | Makes it | 16.9 | MISSES by 12.9 h |
| Load sheets (one day) | Sandra | 24 | 0.25 | Makes it | 27.4 | MISSES by 3.4 h |
| Accounting (two days) | Judy | 48 | 0.25 | Makes it | 27.4 | Makes it |
| Payroll (one week) | Janet | 168 | 0.25 | Makes it | 27.4 | Makes it |
| S: drive and HR files (two days) | Everybody | 48 | 24.5 | Makes it | 27.4 | Makes it |
| Milestones, hours from systems off |   |   |   |   |   |   |
| What |   |   | Local | By the clock | Cloud | By the clock |
| Network cut off, everybody called |   |   | 2 | 2026-11-10 08:00 | 2 | 2026-11-10 08:00 |
| First server restore starts |   |   | 12.5 | 2026-11-10 18:30 | 12.5 | 2026-11-10 18:30 |
| Servers for Main receiving all checked |   |   | 19.0833 | 2026-11-11 01:05 | 28.0833 | 2026-11-11 10:05 |
| Main handhelds back, trucks received at full speed |   |   | 20.4167 | 2026-11-11 02:25 | 29.4167 | 2026-11-11 11:25 |
| Last server (FS01) back |   |   | 28.8333 | 2026-11-11 10:50 | 74.1667 | 2026-11-13 08:10 |
| DC02 back at Brownfield |   |   | 21.8333 | 2026-11-11 03:50 | 32.4167 | 2026-11-11 14:25 |
| All PCs re-imaged, working around the clock |   |   | 36.25 | 2026-11-11 18:15 | 45.25 | 2026-11-12 03:15 |
| How to use this: open the Numbers sheet and change a yellow cell. Everything here follows. |   |   |   |   |   |   |
| These are planned hours, not promised ones. SQL01 has never been restored from the cloud, DC01 and FS01 have never been test restored, and the forensic firm's 6 hours is an estimate. See the What if and Sources sheets. |   |   |   |   |   |   |

**Sheet: Numbers**

| Numbers to change |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change the yellow cells only. Every other sheet follows. Hours are counted from the minute the systems go off. |   |   |   |   |   |   |   |   |   |   |
| 1. When |   |   |   |   |   |   |   |   |   |   |
| Season to compare against | In season |   | In season is October 1 to January 31. Picks which set of manager time limits is used. |   |   |   |   |   |   |   |
| Systems went off at | 2026-11-10 06:00 |   | Example only: a Tuesday morning in November. Type the real date and time to see clock times. |   |   |   |   |   |   |   |
| 2. Before any server can come back (one after the other) |   |   |   |   |   |   |   |   |   |   |
| Cut off the network, lock accounts, save logs, call everybody | 2 | hours | Restore test report, section 3 |   |   |   |   |   |   |   |
| Extra wait if the forensic firm is not working by hour 2 | 0 | hours | Agreed planning steps have no wait in them. The policy lets the firm take up to 4 hours to start after it is assigned. See What if. |   |   |   |   |   |   |   |
| Forensic firm copies HV01 and HV02 and releases them in writing | 6 | hours | Restore test report, section 3. An estimate. Not tested. |   |   |   |   |   |   |   |
| Wipe and rebuild HV01 | 3 | hours | Restore test report, section 3. Tested June 18. |   |   |   |   |   |   |   |
| Build new BKP01 on HV01 and connect it to the backup copy | 1.5 | hours | Restore test report, section 3. Tested June 18. |   |   |   |   |   |   |   |
| 3. Restore speed |   |   |   |   |   |   |   |   |   |   |
| From REPO01, in our building | 240 | GB an hour | Restore test report, section 2. Measured on SQL01 and WMS01. |   |   |   |   |   |   |   |
| From the cloud copy | 60 | GB an hour | Restore test report, section 2. Measured on one 48 GB server. Held back by the 200 Mbps line. |   |   |   |   |   |   |   |
| 4. Computers, handhelds and things we rebuild |   |   |   |   |   |   |   |   |   |   |
| Handhelds at Main | 28 | each | Systems list, PCs &amp; handhelds |   |   |   |   |   |   |   |
| Handhelds at Brownfield | 12 | each | Systems list, PCs &amp; handhelds |   |   |   |   |   |   |   |
| Handhelds at Ralls | 8 | each | Systems list, PCs &amp; handhelds |   |   |   |   |   |   |   |
| Minutes to wipe and re-enroll one handheld | 5 | minutes | Systems list, PCs &amp; handhelds. Starts after RF01 is checked. |   |   |   |   |   |   |   |
| People enrolling handhelds at Main, working at once | 1 | people | Assumption. Two people would take 1.2 hours off. |   |   |   |   |   |   |   |
| People enrolling handhelds at each outside site | 1 | people | Assumption. One person at Brownfield and one at Ralls, with Blackwater on the phone or on site. |   |   |   |   |   |   |   |
| PCs needed first | 11 | each | Systems list: 7 at Main, 2 at Brownfield, 2 at Ralls |   |   |   |   |   |   |   |
| Spare laptops ready to use | 8 | each | Systems list. On a desk in under an hour. |   |   |   |   |   |   |   |
| All desktops and laptops | 76 | each | Systems list: 62 desktops and 14 laptops |   |   |   |   |   |   |   |
| Minutes to wipe and image a batch of PCs | 50 | minutes | Restore test report, section 3 |   |   |   |   |   |   |   |
| PCs in a batch | 4 | each | Restore test report, section 3 |   |   |   |   |   |   |   |
| Rebuild DC02 at Brownfield | 2 | hours | Restore test report, section 3 |   |   |   |   |   |   |   |
| Wipe and rebuild HV02 | 3 | hours | Restore test report, section 3 |   |   |   |   |   |   |   |
| New NVR01, re-add 64 cameras | 4 | hours | Restore test report, section 3. Hub works business hours only. |   |   |   |   |   |   |   |
| 5. Trucks, bales and receipts |   |   |   |   |   |   |   |   |   |   |
| Bales on a heavy day at Main | 4500 | bales | Department notes, Sandra |   |   |   |   |   |   |   |
| Bales on a heavy day at Brownfield and Ralls | 3150 | bales | Department notes: 1,800 and 1,350 |   |   |   |   |   |   |   |
| Bales on a truck | 90 | bales | Department notes, Sandra |   |   |   |   |   |   |   |
| Receiving hours in a day | 16 | hours | Department notes: 6 AM to 10 PM |   |   |   |   |   |   |   |
| Bales one clerk can key in an hour | 250 | bales | Department notes, Sandra |   |   |   |   |   |   |   |
| Clerks keying at once | 3 | clerks | Assumption. With one clerk, receipts and shipping miss their limit in the cloud case. |   |   |   |   |   |   |   |
| Barbara's match against StapleDoc before the connection goes back on | 2 | hours | Assumption. Nobody has timed it. Barbara to correct. |   |   |   |   |   |   |   |
| Receiving hours lost, backups in our building | 0.25 | hours | Backup report: SQL log backup every 15 minutes |   |   |   |   |   |   |   |
| Receiving hours lost, cloud copy, worst moment | 16.9 | hours | SQL01 is backed up about 9:07 PM and the cloud copy finishes by 12:30 AM. Hit just before that: 9:07 to 10 PM, plus all the next day. |   |   |   |   |   |   |   |
| Clock hours lost, files and servers, backups in our building | 24.5 | hours | Backup report: backed up once a night. Only SQL01 also has 15-minute log backups. |   |   |   |   |   |   |   |
| Clock hours lost, anything, cloud copy, worst moment | 27.4 | hours | 9:07 PM one night to 12:30 AM two nights on, as above |   |   |   |   |   |   |   |
| 6. Servers, in the order they come back |   |   |   |   |   |   |   |   |   |   |
| Size and check time drive the hours. To change the order, renumber column E. If a server has no cloud copy it is rebuilt instead. |   |   |   |   |   |   |   |   |   |   |
| Server | What it brings back | Size to restore GB | Check after restore, minutes | Order back | Copy on REPO01? | Copy in the cloud? | Rebuild hours if no copy | Needs first | Needs first | Is the order OK? |
| YCC-DC01 | Logins. Everything else needs it | 80 | 60 | 1 | Yes | Yes |   |   |   | OK |
| YCC-SQL01 | Bale, scale and Sage databases | 600 | 90 | 2 | Yes | Yes |   | YCC-DC01 |   | OK |
| YCC-WMS01 | BaleSight | 120 | 45 | 3 | Yes | Yes |   | YCC-DC01 | YCC-SQL01 | OK |
| YCC-RF01 | Handheld scanners | 40 | 30 | 4 | Yes | Yes |   | YCC-DC01 | YCC-WMS01 | OK |
| YCC-SCALE01 | Truck and bale scales | 40 | 30 | 5 | Yes | No | 3 | YCC-SQL01 | YCC-WMS01 | OK |
| YCC-PRT01 | Bale tickets, tags, load sheets | 40 | 30 | 6 | Yes | Yes |   | YCC-DC01 |   | OK |
| YCC-RDS01 | BaleSight at Brownfield and Ralls | 150 | 45 | 7 | Yes | Yes |   | YCC-DC01 | YCC-WMS01 | OK |
| YCC-EWR01 | Connection to StapleDoc | 50 | 45 | 8 | Yes | Yes |   | YCC-SQL01 | YCC-WMS01 | OK |
| YCC-ACCT01 | Sage 300 and payroll | 160 | 45 | 9 | Yes | Yes |   | YCC-DC01 | YCC-SQL01 | OK |
| YCC-FS01 | S: drive, HR files | 2400 | 60 | 10 | Yes | Yes |   | YCC-DC01 |   | OK |
| 7. How long each department can be down (agreed July 28-30) |   |   |   |   |   |   |   |   |   |   |
| What | Who | In season, hours | Rest of year, hours |   |   |   |   |   |   |   |
| Receiving and weighing at Main | Sandra | 24 | 72 |   |   |   |   |   |   |   |
| Receiving and weighing at Brownfield and Ralls | Sandra | 36 | 72 |   |   |   |   |   |   |   |
| Electronic warehouse receipts | Barbara | 48 | 72 |   |   |   |   |   |   |   |
| Shipping and load-out | Sandra | 48 | 48 |   |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Local backups good**

| If the backups in our building are still good |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Restores come from REPO01. One engineer restores, one server at a time. A second engineer checks, one at a time, while the next restore runs. Hours are counted from systems off. |   |   |   |   |   |   |   |   |   |   |   |   |
| Before any server can come back |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | What |   |   |   |   | Hours | Start | Finish |   |   | Finished by the clock |   |
| 1 | Cut off the network, lock accounts, save logs, call everybody |   |   |   |   | 2 | 0 | 2 |   |   | 2026-11-10 08:00 |   |
| 2 | Extra wait for the forensic firm to start |   |   |   |   | 0 | 2 | 2 |   |   | 2026-11-10 08:00 |   |
| 3 | Forensic firm copies HV01 and HV02 and releases them in writing |   |   |   |   | 6 | 2 | 8 |   |   | 2026-11-10 14:00 |   |
| 4 | Wipe and rebuild HV01 |   |   |   |   | 3 | 8 | 11 |   |   | 2026-11-10 17:00 |   |
| 5 | Build new BKP01 and connect it to the local copy on REPO01 |   |   |   |   | 1.5 | 11 | 12.5 |   |   | 2026-11-10 18:30 |   |
| Servers |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Server | What it brings back | How | Size GB | Restore hours | Restore start | Restore finish | Check start | Check hours | Ready to use | Ready by the clock | Restores done at |
| 1 | YCC-DC01 | Logins. Everything else needs it | Restore | 80 | 0.3333 | 12.5 | 12.8333 | 12.8333 | 1 | 13.8333 | 2026-11-10 19:50 | 12.8333 |
| 2 | YCC-SQL01 | Bale, scale and Sage databases | Restore | 600 | 2.5 | 12.8333 | 15.3333 | 15.3333 | 1.5 | 16.8333 | 2026-11-10 22:50 | 15.3333 |
| 3 | YCC-WMS01 | BaleSight | Restore | 120 | 0.5 | 15.3333 | 15.8333 | 16.8333 | 0.75 | 17.5833 | 2026-11-10 23:35 | 15.8333 |
| 4 | YCC-RF01 | Handheld scanners | Restore | 40 | 0.1667 | 15.8333 | 16 | 17.5833 | 0.5 | 18.0833 | 2026-11-11 00:05 | 16 |
| 5 | YCC-SCALE01 | Truck and bale scales | Restore | 40 | 0.1667 | 16 | 16.1667 | 18.0833 | 0.5 | 18.5833 | 2026-11-11 00:35 | 16.1667 |
| 6 | YCC-PRT01 | Bale tickets, tags, load sheets | Restore | 40 | 0.1667 | 16.1667 | 16.3333 | 18.5833 | 0.5 | 19.0833 | 2026-11-11 01:05 | 16.3333 |
| 7 | YCC-RDS01 | BaleSight at Brownfield and Ralls | Restore | 150 | 0.625 | 16.3333 | 16.9583 | 19.0833 | 0.75 | 19.8333 | 2026-11-11 01:50 | 16.9583 |
| 8 | YCC-EWR01 | Connection to StapleDoc | Restore | 50 | 0.2083 | 16.9583 | 17.1667 | 19.8333 | 0.75 | 20.5833 | 2026-11-11 02:35 | 17.1667 |
| 9 | YCC-ACCT01 | Sage 300 and payroll | Restore | 160 | 0.6667 | 17.1667 | 17.8333 | 20.5833 | 0.75 | 21.3333 | 2026-11-11 03:20 | 17.8333 |
| 10 | YCC-FS01 | S: drive, HR files | Restore | 2400 | 10 | 17.8333 | 27.8333 | 27.8333 | 1 | 28.8333 | 2026-11-11 10:50 | 27.8333 |
| Computers, handhelds and rebuilds |   |   |   |   |   |   |   |   |   |   |   |   |
|   | What |   | Who |   | Hours | Start | Finish |   |   |   | Finished by the clock |   |
|   | First PCs past the spare laptops, after release |   | Diane |   | 0.8333 | 8 | 8.8333 |   |   |   | 2026-11-10 14:50 |   |
|   | Handhelds at Main, after RF01 |   | Diane, helper |   | 2.3333 | 18.0833 | 20.4167 |   |   |   | 2026-11-11 02:25 |   |
|   | Handhelds at Brownfield, after RF01 |   | Blackwater tech |   | 1 | 18.0833 | 19.0833 |   |   |   | 2026-11-11 01:05 |   |
|   | Handhelds at Ralls, after RF01 |   | Site helper |   | 0.6667 | 18.0833 | 18.75 |   |   |   | 2026-11-11 00:45 |   |
|   | DC02 at Brownfield, after trucks move there |   | Blackwater |   | 2 | 19.8333 | 21.8333 |   |   |   | 2026-11-11 03:50 |   |
|   | HV02, after ACCT01 |   | Blackwater |   | 3 | 21.3333 | 24.3333 |   |   |   | 2026-11-11 06:20 |   |
|   | NVR01, after HV02 |   | Hub Security |   | 4 | 24.3333 | 28.3333 |   |   |   | 2026-11-11 10:20 |   |
|   | All other PCs, around the clock |   | Diane, tech |   | 15.8333 | 20.4167 | 36.25 |   |   |   | 2026-11-11 18:15 |   |
| When each department is back |   |   |   |   |   |   |   |   |   |   |   |   |
|   | What |   | Who |   | Limit, hours | Back at, hours | Hours to spare | Result |   |   | Back by the clock |   |
|   | Receiving and weighing at Main |   | Sandra |   | 24 | 20.4167 | 3.5833 | Makes it |   |   | 2026-11-11 02:25 |   |
|   | Receiving and weighing at Brownfield and Ralls |   | Sandra |   | 36 | 19.8333 | 16.1667 | Makes it |   |   | 2026-11-11 01:50 |   |
|   | Electronic warehouse receipts |   | Barbara |   | 48 | 22.5833 | 25.4167 | Makes it |   |   | 2026-11-11 04:35 |   |
|   | Shipping and load-out |   | Sandra |   | 48 | 22.5833 | 25.4167 | Makes it |   |   | 2026-11-11 04:35 |   |
|   | Payroll |   | Janet |   | 72 | 21.3333 | 50.6667 | Makes it |   |   | 2026-11-11 03:20 |   |
|   | Accounting, patronage, 1099s |   | Judy |   | 120 | 21.3333 | 98.6667 | Makes it |   |   | 2026-11-11 03:20 |   |
|   | S: drive and HR files |   | Everybody |   | 120 | 28.8333 | 91.1667 | Makes it |   |   | 2026-11-11 10:50 |   |
|   | Cameras |   | Sandra |   | 168 | 28.3333 | 139.667 | Makes it |   |   | 2026-11-11 10:20 |   |
| Receiving needs DC01, SQL01, WMS01, SCALE01, RF01 and PRT01, plus the handhelds. Brownfield and Ralls also need RDS01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipts: lost bales are keyed first so we never write a second receipt on a bale, then Barbara matches our list to StapleDoc, then the connection goes on. Shipping waits for that too. |   |   |   |   |   |   |   |   |   |   |   |   |
| EWR01, ACCT01 and FS01 normally run on HV02. They come back on HV01, which has room for every server except NVR01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Email is at Microsoft, not in our building. NAS01 is in no backup job, so there is nothing to restore for it in either case. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cloud copy only**

| If all we have is the cloud copy |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REPO01 is lost. Restores come down the internet line. SCALE01 has no cloud copy, so Llano Scale rebuilds it. One engineer restores, one server at a time. A second engineer checks, one at a time, while the next restore runs. Hours are counted from systems off. |   |   |   |   |   |   |   |   |   |   |   |   |
| Before any server can come back |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | What |   |   |   |   | Hours | Start | Finish |   |   | Finished by the clock |   |
| 1 | Cut off the network, lock accounts, save logs, call everybody |   |   |   |   | 2 | 0 | 2 |   |   | 2026-11-10 08:00 |   |
| 2 | Extra wait for the forensic firm to start |   |   |   |   | 0 | 2 | 2 |   |   | 2026-11-10 08:00 |   |
| 3 | Forensic firm copies HV01 and HV02 and releases them in writing |   |   |   |   | 6 | 2 | 8 |   |   | 2026-11-10 14:00 |   |
| 4 | Wipe and rebuild HV01 |   |   |   |   | 3 | 8 | 11 |   |   | 2026-11-10 17:00 |   |
| 5 | Build new BKP01 and connect it to the cloud copy |   |   |   |   | 1.5 | 11 | 12.5 |   |   | 2026-11-10 18:30 |   |
| Servers |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Server | What it brings back | How | Size GB | Restore hours | Restore start | Restore finish | Check start | Check hours | Ready to use | Ready by the clock | Restores done at |
| 1 | YCC-DC01 | Logins. Everything else needs it | Restore | 80 | 1.3333 | 12.5 | 13.8333 | 13.8333 | 1 | 14.8333 | 2026-11-10 20:50 | 13.8333 |
| 2 | YCC-SQL01 | Bale, scale and Sage databases | Restore | 600 | 10 | 13.8333 | 23.8333 | 23.8333 | 1.5 | 25.3333 | 2026-11-11 07:20 | 23.8333 |
| 3 | YCC-WMS01 | BaleSight | Restore | 120 | 2 | 23.8333 | 25.8333 | 25.8333 | 0.75 | 26.5833 | 2026-11-11 08:35 | 25.8333 |
| 4 | YCC-RF01 | Handheld scanners | Restore | 40 | 0.6667 | 25.8333 | 26.5 | 26.5833 | 0.5 | 27.0833 | 2026-11-11 09:05 | 26.5 |
| 5 | YCC-SCALE01 | Truck and bale scales | Rebuild | 40 | 3 | 11 | 14 | 27.0833 | 0.5 | 27.5833 | 2026-11-11 09:35 | 26.5 |
| 6 | YCC-PRT01 | Bale tickets, tags, load sheets | Restore | 40 | 0.6667 | 26.5 | 27.1667 | 27.5833 | 0.5 | 28.0833 | 2026-11-11 10:05 | 27.1667 |
| 7 | YCC-RDS01 | BaleSight at Brownfield and Ralls | Restore | 150 | 2.5 | 27.1667 | 29.6667 | 29.6667 | 0.75 | 30.4167 | 2026-11-11 12:25 | 29.6667 |
| 8 | YCC-EWR01 | Connection to StapleDoc | Restore | 50 | 0.8333 | 29.6667 | 30.5 | 30.5 | 0.75 | 31.25 | 2026-11-11 13:15 | 30.5 |
| 9 | YCC-ACCT01 | Sage 300 and payroll | Restore | 160 | 2.6667 | 30.5 | 33.1667 | 33.1667 | 0.75 | 33.9167 | 2026-11-11 15:55 | 33.1667 |
| 10 | YCC-FS01 | S: drive, HR files | Restore | 2400 | 40 | 33.1667 | 73.1667 | 73.1667 | 1 | 74.1667 | 2026-11-13 08:10 | 73.1667 |
| Computers, handhelds and rebuilds |   |   |   |   |   |   |   |   |   |   |   |   |
|   | What |   | Who |   | Hours | Start | Finish |   |   |   | Finished by the clock |   |
|   | First PCs past the spare laptops, after release |   | Diane |   | 0.8333 | 8 | 8.8333 |   |   |   | 2026-11-10 14:50 |   |
|   | Handhelds at Main, after RF01 |   | Diane, helper |   | 2.3333 | 27.0833 | 29.4167 |   |   |   | 2026-11-11 11:25 |   |
|   | Handhelds at Brownfield, after RF01 |   | Blackwater tech |   | 1 | 27.0833 | 28.0833 |   |   |   | 2026-11-11 10:05 |   |
|   | Handhelds at Ralls, after RF01 |   | Site helper |   | 0.6667 | 27.0833 | 27.75 |   |   |   | 2026-11-11 09:45 |   |
|   | DC02 at Brownfield, after trucks move there |   | Blackwater |   | 2 | 30.4167 | 32.4167 |   |   |   | 2026-11-11 14:25 |   |
|   | HV02, after ACCT01 |   | Blackwater |   | 3 | 33.9167 | 36.9167 |   |   |   | 2026-11-11 18:55 |   |
|   | NVR01, after HV02 |   | Hub Security |   | 4 | 36.9167 | 40.9167 |   |   |   | 2026-11-11 22:55 |   |
|   | All other PCs, around the clock |   | Diane, tech |   | 15.8333 | 29.4167 | 45.25 |   |   |   | 2026-11-12 03:15 |   |
| When each department is back |   |   |   |   |   |   |   |   |   |   |   |   |
|   | What |   | Who |   | Limit, hours | Back at, hours | Hours to spare | Result |   |   | Back by the clock |   |
|   | Receiving and weighing at Main |   | Sandra |   | 24 | 29.4167 | -5.4167 | MISSES by 5.4 h |   |   | 2026-11-11 11:25 |   |
|   | Receiving and weighing at Brownfield and Ralls |   | Sandra |   | 36 | 30.4167 | 5.5833 | Makes it |   |   | 2026-11-11 12:25 |   |
|   | Electronic warehouse receipts |   | Barbara |   | 48 | 42.1904 | 5.8096 | Makes it |   |   | 2026-11-12 00:11 |   |
|   | Shipping and load-out |   | Sandra |   | 48 | 42.1904 | 5.8096 | Makes it |   |   | 2026-11-12 00:11 |   |
|   | Payroll |   | Janet |   | 72 | 33.9167 | 38.0833 | Makes it |   |   | 2026-11-11 15:55 |   |
|   | Accounting, patronage, 1099s |   | Judy |   | 120 | 33.9167 | 86.0833 | Makes it |   |   | 2026-11-11 15:55 |   |
|   | S: drive and HR files |   | Everybody |   | 120 | 74.1667 | 45.8333 | Makes it |   |   | 2026-11-13 08:10 |   |
|   | Cameras |   | Sandra |   | 168 | 40.9167 | 127.083 | Makes it |   |   | 2026-11-11 22:55 |   |
| Receiving needs DC01, SQL01, WMS01, SCALE01, RF01 and PRT01, plus the handhelds. Brownfield and Ralls also need RDS01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipts: lost bales are keyed first so we never write a second receipt on a bale, then Barbara matches our list to StapleDoc, then the connection goes on. Shipping waits for that too. |   |   |   |   |   |   |   |   |   |   |   |   |
| EWR01, ACCT01 and FS01 normally run on HV02. They come back on HV01, which has room for every server except NVR01. |   |   |   |   |   |   |   |   |   |   |   |   |
| Email is at Microsoft, not in our building. NAS01 is in no backup job, so there is nothing to restore for it in either case. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: What if**

| What if |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row works the whole schedule again with the change named. Yellow cells can be changed. The first and fifth rows match the two schedule sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Situation | Restore from | GB an hour | Extra wait for forensic firm | Hours before first restore | Host ready at | People on Main handhelds | SQL01 growth | Main receiving, hour | Against the limit | Brownfield and Ralls, hour | Against the limit | Receipts and shipping, hour | Against the limit |   |   |
| Local backups good, as planned | Local | 240 | 0 | 12.5 | 11 | 1 | 0 | 20.4167 | Makes it, 3.6 h to spare | 19.8333 | Makes it, 16.2 h to spare | 22.5833 | Makes it, 25.4 h to spare |   |   |
| Local, and the forensic firm takes the full 4 hours to start | Local | 240 | 4 | 16.5 | 15 | 1 | 0 | 24.4167 | MISSES by 0.4 h | 23.8333 | Makes it, 12.2 h to spare | 26.5833 | Makes it, 21.4 h to spare |   |   |
| Local, firm takes 4 hours, two people on handhelds | Local | 240 | 4 | 16.5 | 15 | 2 | 0 | 23.25 | Makes it, 0.8 h to spare | 23.8333 | Makes it, 12.2 h to spare | 26.5833 | Makes it, 21.4 h to spare |   |   |
| Local, SQL01 has grown 20% by November | Local | 240 | 0 | 12.5 | 11 | 1 | 0.2 | 20.9167 | Makes it, 3.1 h to spare | 20.3333 | Makes it, 15.7 h to spare | 23.0833 | Makes it, 24.9 h to spare |   |   |
| Cloud copy only, as planned | Cloud | 60 | 0 | 12.5 | 11 | 1 | 0 | 29.4167 | MISSES by 5.4 h | 30.4167 | Makes it, 5.6 h to spare | 42.1904 | Makes it, 5.8 h to spare |   |   |
| Cloud, and the forensic firm takes the full 4 hours to start | Cloud | 60 | 4 | 16.5 | 15 | 1 | 0 | 33.4167 | MISSES by 9.4 h | 34.4167 | Makes it, 1.6 h to spare | 46.1904 | Makes it, 1.8 h to spare |   |   |
| Cloud, SQL01 has grown 20% by November | Cloud | 60 | 0 | 12.5 | 11 | 1 | 0.2 | 31.4167 | MISSES by 7.4 h | 32.4167 | Makes it, 3.6 h to spare | 44.1904 | Makes it, 3.8 h to spare |   |   |
| Cloud, two people on handhelds | Cloud | 60 | 0 | 12.5 | 11 | 2 | 0 | 28.25 | MISSES by 4.3 h | 30.4167 | Makes it, 5.6 h to spare | 41.0237 | Makes it, 7.0 h to spare |   |   |
| FIX 1: cloud on a 1 Gbps line that runs as fast as REPO01 | Cloud | 240 | 0 | 12.5 | 11 | 1 | 0 | 20.4167 | Makes it, 3.6 h to spare | 19.8333 | Makes it, 16.2 h to spare | 33.1904 | Makes it, 14.8 h to spare |   |   |
| FIX 1, cautious: 1 Gbps line only doubles the speed | Cloud | 120 | 0 | 12.5 | 11 | 1 | 0 | 23.25 | Makes it, 0.8 h to spare | 22.6667 | Makes it, 13.3 h to spare | 36.0237 | Makes it, 12.0 h to spare |   |   |
| FIX 2: cloud, restore onto a spare server kept ready | Cloud | 60 | 0 | 6 | 2 | 1 | 0 | 22.9167 | Makes it, 1.1 h to spare | 23.9167 | Makes it, 12.1 h to spare | 35.6904 | Makes it, 12.3 h to spare |   |   |
| FIX 1 cautious and FIX 2 together | Cloud | 120 | 0 | 6 | 2 | 1 | 0 | 16.75 | Makes it, 7.3 h to spare | 16.1667 | Makes it, 19.8 h to spare | 29.5237 | Makes it, 18.5 h to spare |   |   |
| FIX 1 and two people on handhelds, firm takes 4 hours | Cloud | 240 | 4 | 16.5 | 15 | 2 | 0 | 23.25 | Makes it, 0.8 h to spare | 23.8333 | Makes it, 12.2 h to spare | 36.0237 | Makes it, 12.0 h to spare |   |   |
| Cloud, and the fiber is down too (LTE only, about 20 Mbps) | Cloud | 6 | 0 | 12.5 | 11 | 1 | 0 | 159.667 | MISSES by 135.7 h | 184.917 | MISSES by 148.9 h | 195.25 | MISSES by 147.3 h |   |   |
| FIX 1: the 1 Gbps speeds are assumptions until the line is in and tested. The June test got 60 GB an hour from 200 Mbps. Main's receiving makes 24 hours at about 106 GB an hour or better. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FIX 2: allows 2 hours to cut off and up to 4 more for the forensic firm to start and help pick the backup date. Needs the insurance company's okay in writing first, and a check that the spare R740 is big enough (about 1,300 GB of disk and 200 GB of memory for the first eight servers and BKP01). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The receipts result carries the full worst-case keying from the Numbers sheet. Sending the SQL log backups to the cloud would take most of that keying away. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working. Do not change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | restores done | restores done | restores done | restores done | restores done | restores done | restores done | restores done | restores done | restores done | ready | ready | ready | ready | ready |
|   | YCC-DC01 | YCC-SQL01 | YCC-WMS01 | YCC-RF01 | YCC-SCALE01 | YCC-PRT01 | YCC-RDS01 | YCC-EWR01 | YCC-ACCT01 | YCC-FS01 | YCC-DC01 | YCC-SQL01 | YCC-WMS01 | YCC-RF01 | YCC-SCALE01 |
| Local backups good, as planned | 12.8333 | 15.3333 | 15.8333 | 16 | 16.1667 | 16.3333 | 16.9583 | 17.1667 | 17.8333 | 27.8333 | 13.8333 | 16.8333 | 17.5833 | 18.0833 | 18.5833 |
| Local, and the forensic firm takes the full 4 hours to start | 16.8333 | 19.3333 | 19.8333 | 20 | 20.1667 | 20.3333 | 20.9583 | 21.1667 | 21.8333 | 31.8333 | 17.8333 | 20.8333 | 21.5833 | 22.0833 | 22.5833 |
| Local, firm takes 4 hours, two people on handhelds | 16.8333 | 19.3333 | 19.8333 | 20 | 20.1667 | 20.3333 | 20.9583 | 21.1667 | 21.8333 | 31.8333 | 17.8333 | 20.8333 | 21.5833 | 22.0833 | 22.5833 |
| Local, SQL01 has grown 20% by November | 12.8333 | 15.8333 | 16.3333 | 16.5 | 16.6667 | 16.8333 | 17.4583 | 17.6667 | 18.3333 | 28.3333 | 13.8333 | 17.3333 | 18.0833 | 18.5833 | 19.0833 |
| Cloud copy only, as planned | 13.8333 | 23.8333 | 25.8333 | 26.5 | 26.5 | 27.1667 | 29.6667 | 30.5 | 33.1667 | 73.1667 | 14.8333 | 25.3333 | 26.5833 | 27.0833 | 27.5833 |
| Cloud, and the forensic firm takes the full 4 hours to start | 17.8333 | 27.8333 | 29.8333 | 30.5 | 30.5 | 31.1667 | 33.6667 | 34.5 | 37.1667 | 77.1667 | 18.8333 | 29.3333 | 30.5833 | 31.0833 | 31.5833 |
| Cloud, SQL01 has grown 20% by November | 13.8333 | 25.8333 | 27.8333 | 28.5 | 28.5 | 29.1667 | 31.6667 | 32.5 | 35.1667 | 75.1667 | 14.8333 | 27.3333 | 28.5833 | 29.0833 | 29.5833 |
| Cloud, two people on handhelds | 13.8333 | 23.8333 | 25.8333 | 26.5 | 26.5 | 27.1667 | 29.6667 | 30.5 | 33.1667 | 73.1667 | 14.8333 | 25.3333 | 26.5833 | 27.0833 | 27.5833 |
| FIX 1: cloud on a 1 Gbps line that runs as fast as REPO01 | 12.8333 | 15.3333 | 15.8333 | 16 | 16 | 16.1667 | 16.7917 | 17 | 17.6667 | 27.6667 | 13.8333 | 16.8333 | 17.5833 | 18.0833 | 18.5833 |
| FIX 1, cautious: 1 Gbps line only doubles the speed | 13.1667 | 18.1667 | 19.1667 | 19.5 | 19.5 | 19.8333 | 21.0833 | 21.5 | 22.8333 | 42.8333 | 14.1667 | 19.6667 | 20.4167 | 20.9167 | 21.4167 |
| FIX 2: cloud, restore onto a spare server kept ready | 7.3333 | 17.3333 | 19.3333 | 20 | 20 | 20.6667 | 23.1667 | 24 | 26.6667 | 66.6667 | 8.3333 | 18.8333 | 20.0833 | 20.5833 | 21.0833 |
| FIX 1 cautious and FIX 2 together | 6.6667 | 11.6667 | 12.6667 | 13 | 13 | 13.3333 | 14.5833 | 15 | 16.3333 | 36.3333 | 7.6667 | 13.1667 | 13.9167 | 14.4167 | 14.9167 |
| FIX 1 and two people on handhelds, firm takes 4 hours | 16.8333 | 19.3333 | 19.8333 | 20 | 20 | 20.1667 | 20.7917 | 21 | 21.6667 | 31.6667 | 17.8333 | 20.8333 | 21.5833 | 22.0833 | 22.5833 |
| Cloud, and the fiber is down too (LTE only, about 20 Mbps) | 25.8333 | 125.833 | 145.833 | 152.5 | 152.5 | 159.167 | 184.167 | 192.5 | 219.167 | 619.167 | 26.8333 | 127.333 | 146.583 | 153 | 153.5 |

… (more columns in the original file)

**Sheet: Catch-up keying**

| Catch-up keying |   |   |   |
|---|---|---|---|
| On heavy days, how many bales have to be keyed back in. Worst case for each line. Counts every receiving hour the outage could cover. |   |   |   |
|   | Backups in our building good | Cloud copy only | How it is worked |
| Receiving hours whose records are lost | 0.25 | 16.9 | From the Numbers sheet |
| Bales lost from the system | 119.531 | 8080.31 | Hours lost x bales an hour, all sites |
| Clerk-hours to key the lost bales | 0.4781 | 32.3212 | 250 bales an hour each |
| Hours to key them with the clerks on the Numbers sheet | 0.1594 | 10.7737 | Must be done before the StapleDoc connection goes on |
| Receiving hours on paper at Main, most | 16 | 21.4167 | Most receiving hours that fit in the outage |
| Receiving hours on paper at Brownfield and Ralls, most | 16 | 22.4167 | Same |
| Bales taken on paper tickets | 7650 | 10436.7 | Keyed after trucks are moving |
| Clerk-hours to key the paper tickets | 30.6 | 41.7469 | On top of the lost bales |
| Bales the crew can key on top of regular work | 1912.5 | 1912.5 | Sandra: about 4 hours of a heavy day |
| Trucks at Main past the one day on paper, most | 0 | 16.9271 | Receiving hours past hour 24 x trucks an hour. None if the gap falls at night. Brownfield and Ralls can take about 15 a day. |
| Going back one more night to find a clean copy adds up to one more heavy day, 7,650 bales, about 31 clerk-hours. |   |   |   |

**Sheet: Sources**

| Where the numbers came from, and what we had to assume |   |   |
|---|---|---|
| Number | Came from | Watch out for |
| Server sizes | Backup report, August 10, 2026, size to restore | SQL01 was 576 GB at the June test and is 600 GB now. It will be bigger in November. Update these from Yasmin's latest report. |
| Restore speed, local | June 18 test: SQL01 and WMS01 both 240 GB an hour | Measured |
| Restore speed, cloud | June 18 test: EWR01, 48 GB, 60 GB an hour | Measured on one small server. Nothing the size of SQL01 has ever come down from the cloud. |
| Steps before any restore, 12.5 hours | Agreed in July by Yasmin and the recovery bench | Building HV01 and BKP01 was tested. The forensic firm's 6 hours was not. HV02 holds 14,000 GB of camera video. Copying that too could take far longer, so agree ahead that HV01 goes first. |
| Forensic firm's start time | Policy section IV.B: begins within 4 hours of assignment | Not in the agreed 12.5 hours. Shown on the What if sheet. Every hour of wait moves every server by an hour. |
| Check times | Restore test report, section 3 | DC01's 60 minutes includes passwords and cleaning out DC02. Never practiced. |
| SCALE01 in the cloud case | Backup report: not in the cloud copy job, ticket BDT-20817 | Change its cloud copy to Yes on the Numbers sheet when the ticket is done. |
| Order of the servers | Systems list, needs these up first | RF01 is checked before SCALE01 and PRT01 so handhelds can be enrolled while the other two are checked. |
| Handhelds | Systems list: 48, about 5 minutes each | Assumed one person working at each of the three sites. |
| First PCs | Systems list: 11 needed first, 8 spare laptops | Four laptops go to the outside sites and four to Main's scale house and receiving. The receipts and shipping offices get the three PCs imaged first. |
| Keying lost bales | Sandra: 250 bales an hour | Assumed three clerks. Bales received on the computer have no paper ticket. Their warehouse row may have to be walked and scanned. |
| Match against StapleDoc | Assumed 2 hours | Barbara has not timed it. |
| DC02, HV02, NVR01 | Restore test report, section 3 | Started after trucks are moving. Hub works business hours, so cameras could slip a day or more. The limit is 7 days. |
| NAS01 | Systems list | Not in the backup report at all. If it is hit, the old file archive and saved claim clips are gone. |
| Breaks, shift changes, travel, parts | Not in these hours | The schedule runs around the clock with two engineers. Yasmin needs a second shift for the cloud case. |
