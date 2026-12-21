# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Room\_424\_426\_Disaster\_Recovery\_Plan.docx

[Open the file](output/Room_424_426_Disaster_Recovery_Plan.docx) · Word document, 295 KB

Server room 424 and evidence room 426. **Suite 420, 4th floor, 1318 Eye Street NW.** Give this address to 911.

| **Smoke, flames, horn or bell: get out first.** Close the door behind you. Take the stairs: west stair at the end of the corridor, or east stair past the suite door. Call 911 from a safe place. Nobody goes back in until the Fire Department says so. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

1\. Write down the time. Call Terrence. No answer in two minutes: Michael, then Billy.

2\. Find your trouble

[TABLE]

3\. Shutting down: Terrence, Michael or Billy, from anywhere on the VPN or from the tray in rack A

| Step 1                                                                     | Step 2                                          | Step 3          | Step 4                               | Step 5       | Step 6                           |
|----------------------------------------------------------------------------|-------------------------------------------------|-----------------|--------------------------------------|--------------|----------------------------------|
| Test, intranet, archive, forensic image, processing, ticketing, accounting | Web, agents, search, productions, file transfer | SQL01 and SQL02 | File servers, then MFA01, DC02, DC01 | Hosts 1 to 5 | Storage arrays, backup appliance |
| **3 min**                                                                  | **3 min**                                       | **4 min**       | **2 min**                            | **2 min**    | **3 min**                        |

Leave the network equipment on. Do not log out: after step 4 you cannot sign in again.

**Red button** (emergency power off): just inside the door of 424, on the left. It drops everything at once, batteries included. Press it **only** for fire at the equipment, smoke, water reaching live equipment, or someone being shocked. Never for heat or a plain power cut.

4\. Before the hour is up

| **By 15 minutes** | Ingrid knows. The service company for the trouble is on its way (4 hours to arrive). If Ingrid cannot be reached in 30 minutes, Terrence decides for her.                                                                                                       |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **By 30 minutes** | Priya has started the log. Bruce knows if 426 is hot, wet or open. Nadia is ready to call clients.                                                                                                                                                              |
| **By 60 minutes** | Terrence tells Ingrid what failed, what is off and when it will be back. **More than 8 hours from the start: declare now.** Nobody can say: ask again every hour, and decide by hour 4. Only Ingrid or Terrence can declare; the code is in the password vault. |

Who to call

| Fire, smoke, injury               | **911**          | Keith Berry, building engineer        | **202-555-0160** |
|-----------------------------------|------------------|---------------------------------------|------------------|
| Terrence Whitfield, runs the room | **202-555-0142** | Lobby security desk                   | **202-555-0162** |
| Michael Medina, systems           | **202-555-0143** | Sentry Point, fire alarm (SP-40718)   | **202-555-0163** |
| Billy Tidwell, network            | **703-555-0144** | Brightwell, UPS (BP-1907)             | **703-555-0166** |
| Ingrid Flores, decides            | **202-555-0141** | Anacostia, cooling (AM-3312)          | **202-555-0167** |
| Bruce Salazar, evidence           | **301-555-0146** | Tri-County, agent system (TC-0926)    | **301-555-0168** |
| Priya Dominguez, log              | **202-555-0147** | Beltway, water cleanup (no. 2281)     | **301-555-0173** |
| Nadia Woods, clients              | **202-555-0145** | Standby site: Ingrid or Terrence only | **540-555-0170** |

Disaster Recovery Plan

Server room 424 and evidence room 426

Franklin Square Discovery Services, LLC  
Suite 420, 1318 Eye Street NW

| **Version**    | 1.0, September 25, 2026                            | Next full review | July 2027, with the recovery targets    |
|----------------|----------------------------------------------------|------------------|-----------------------------------------|
| **Plan owner** | Priya Dominguez, Continuity and Compliance Planner | Replaces         | Nothing. This is the first written plan |

##### Approval

I approve this plan. It puts into effect the recovery targets approved on July 22, 2026, and the standby agreement with Rapidan Ridge. It gives Terrence Whitfield authority to declare when I cannot be reached within 30 minutes.

|                                      |          |
|--------------------------------------|----------|
| **Ingrid Flores**, Managing Director | **Date** |

##### Contents

[1. The plan in brief [3](#the-plan-in-brief)](#the-plan-in-brief)

[2. What is in the rooms and what depends on it [4](#what-is-in-the-rooms-and-what-depends-on-it)](#what-is-in-the-rooms-and-what-depends-on-it)

[3. Who does what [6](#who-does-what)](#who-does-what)

[4. First actions for each kind of trouble [7](#first-actions-for-each-kind-of-trouble)](#first-actions-for-each-kind-of-trouble)

[5. Deciding to move to the standby site [9](#deciding-to-move-to-the-standby-site)](#deciding-to-move-to-the-standby-site)

[6. Bringing services back at Culpeper [10](#bringing-services-back-at-culpeper)](#bringing-services-back-at-culpeper)

[7. How much recent work could be lost [13](#how-much-recent-work-could-be-lost)](#how-much-recent-work-could-be-lost)

[8. Protecting the evidence [14](#protecting-the-evidence)](#protecting-the-evidence)

[9. Telling clients and others [15](#telling-clients-and-others)](#telling-clients-and-others)

[10. Running at Culpeper and coming home [16](#running-at-culpeper-and-coming-home)](#running-at-culpeper-and-coming-home)

[11. Keeping the plan current and tested [17](#keeping-the-plan-current-and-tested)](#keeping-the-plan-current-and-tested)

[Appendix A. Staff and vendor numbers [18](#appendix-a.-staff-and-vendor-numbers)](#appendix-a.-staff-and-vendor-numbers)

[Appendix B. Client firms [20](#appendix-b.-client-firms)](#appendix-b.-client-firms)

[Appendix C. Evidence items, in the order they come out [21](#appendix-c.-evidence-items-in-the-order-they-come-out)](#appendix-c.-evidence-items-in-the-order-they-come-out)

[Appendix D. Equipment and machine details [23](#appendix-d.-equipment-and-machine-details)](#appendix-d.-equipment-and-machine-details)

[Appendix E. Forms [25](#appendix-e.-forms)](#appendix-e.-forms)

[Appendix F. Actions to strengthen the plan [27](#appendix-f.-actions-to-strengthen-the-plan)](#appendix-f.-actions-to-strengthen-the-plan)

The appendices are for our own use. They are left off any copy that goes outside the company.

#### 1. The plan in brief

This plan says what we do if server room 424 stops working, and how we protect the evidence in room 426 next door. It is written so that whoever answers the phone at 2 a.m. can work from it. Page 1 covers the first hour and can be used alone.

- **Small trouble is fixed in the room.** If room 424 will be working again within 8 hours of failing, we stay.

- **Anything longer goes to Culpeper.** If it will take more than 8 hours, or nobody can say by hour 4, Ingrid Flores declares to Rapidan Ridge, our standby site. If she cannot be reached within 30 minutes, Terrence Whitfield decides.

- **The review platform is open again 15 hours 15 minutes after we declare.** Our target is 16 hours and our agreements promise 24. Every other service also meets its target (section 6).

- **The margin on the platform is 45 minutes, with everyone available.** If Terrence or Michael Medina is away, it opens at 18 hours 15 minutes: past our target, still inside the 24 hours promised.

- **The most recent work we could lose** is 40 minutes of review coding and 4 hours 45 minutes of matter files (section 7).

- **Nine of the 46 evidence items come out first.** They sit on shelf 5 of the two safes. On the September 11 log, no copy of them exists outside these rooms (section 8).

- **Clients hear from us by phone and email** within the time in their agreement, counted from our declaration (section 9).

##### What the plan covers

It covers any loss of room 424 or of access to it: power, cooling, water, fire and a closed building. Email, telephones and the password vault are cloud services and do not depend on the room, so we can still talk to each other and to clients. Staff work from home during a recovery.

It does not cover a cyber attack. If one is suspected, use this plan for people and calls, but restore nothing until Michael and Terrence are satisfied that the copies at Culpeper are clean.

##### How times are written

A time such as **+5:45** means 5 hours 45 minutes after we declare. “Hour 4” or “minute 5” without a plus sign counts from when the trouble started. Step codes such as R1 match Terrence’s and Michael’s working sheet.

#### 2. What is in the rooms and what depends on it

(picture: Floor plan of Suite 420 showing rooms 424 and 426, racks, cooling units, UPS, safes, emergency power off button, valves, extinguishers and exits)

Figure 1. Suite 420, revised September 9, 2026. The red button (1) and the agent abort switch (2) are just inside the door of 424, left and right as you enter.

Room 424: equipment

| Where               | Equipment                                                                                                                    | Power used                        | If it is lost                                                                                |
|---------------------|------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|----------------------------------------------------------------------------------------------|
| **Rack A**          | Two firewalls, two core switches, two internet circuits, console tray                                                        | 0.6 kW                            | Nothing can be reached                                                                       |
| **Rack B**          | Five virtual hosts, which run 27 machines; local backup appliance                                                            | 3.6 kW                            | Every service stops. Backups stop, and so do copies to Culpeper                              |
| **Rack C**          | Main flash array and its shelf (databases and machine disks), file array (matter files), archive array, forensic image store | 3.8 kW                            | Every service stops. This rack holds nearly all the data and sits below the 5th floor pantry |
| **Floor and walls** | UPS (16 kW), cooling units CRAC-1 and CRAC-2, room sensor                                                                    | Not on the UPS, except the sensor | See section 4                                                                                |

Services and what they run on

| Tier | Service                      | Machines                                              | Data held in                                 |
|------|------------------------------|-------------------------------------------------------|----------------------------------------------|
| 1    | Internet edge and client VPN | Firewalls and switches in rack A                      | None                                         |
| 1    | Sign-in and identity         | DC01, DC02, MFA01                                     | Flash array                                  |
| 1    | Review platform              | SQL01, SQL02, FS01, SRCH01, WEB01, WEB02, AGT01 to 03 | Flash array; matter files on the file array  |
| 2    | Client file transfer         | SFT01                                                 | Flash array                                  |
| 2    | Productions                  | PRD01                                                 | Flash array                                  |
| 3    | Processing                   | PRCDB, PRC01 to 03, FS02                              | Flash array; staging files on the file array |
| 3    | Ticketing and monitoring     | TKT01, MON01                                          | Flash array                                  |
| 3    | Accounting                   | ACC01                                                 | Flash array                                  |
| 4    | Closed matter archive        | FS03                                                  | Archive array                                |
| 4    | Forensic images              | FOR01                                                 | Forensic image store                         |
| 4    | Test and intranet            | DSQL, DWEB, INT01                                     | Flash array                                  |

Every service needs racks A and B and sign-in. That is why network and sign-in come back first.

##### Room 426: evidence

Two bolted-down safes, A and B, with five shelves each, hold 46 original devices. The safes are rated to protect magnetic media from fire for two hours. Room 426 shares its cooling and fire system with room 424, so trouble in one is usually trouble in both.

The numbers that decide what we do

| Fact                           | Figure             | What it means                                                                                |
|--------------------------------|--------------------|----------------------------------------------------------------------------------------------|
| **Load on the UPS**            | 8.0 kW             | Measured September 9, 2026                                                                   |
| **Battery life at that load**  | 26 minutes         | Tested July 21, 2026                                                                         |
| **Clean shutdown**             | 17 minutes         | Timed July 18, 2026. Latest safe start is minute 9. We start at minute 5                     |
| **Both cooling units off**     | 90°F at 22 minutes | The arrays’ limit is 95°F. On the same slope that comes at about minute 28                   |
| **CRAC-1 off, CRAC-2 running** | 84°F at 40 minutes | CRAC-2 removes about 7 kW and the room makes 8 kW, so some equipment must go off             |
| **Starting the room again**    | 1 hour 15 minutes  | 30 minutes of steady power first, then 45 minutes. At least one cooling unit must be running |
| **Building generator**         | Does not feed us   | It runs stair lights, the fire pump and one elevator                                         |

#### 3. Who does what

| Person                 | Job in a recovery                                                                                                        | If away                                                  |
|------------------------|--------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| **Ingrid Flores**      | Decides whether to declare and calls Rapidan Ridge. Deals with the landlord, insurer and repairs to room 424             | Terrence                                                 |
| **Terrence Whitfield** | Runs the response in the room and then the recovery. Restores matter files, search and web. Orders replacement equipment | Michael. Ingrid for orders                               |
| **Michael Medina**     | Restores sign-in and databases. Sets up backups at Culpeper. Restores processing                                         | Terrence. Billy for backups                              |
| **Billy Tidwell**      | Drives to Culpeper, opens our cage and brings up the network. Restores file transfer and productions                     | Michael for the firewall. Terrence for the drive and DNS |
| **Nadia Woods**        | Tells clients. Checks matters and opens the platform to them                                                             | Priya. Bruce for checks                                  |
| **Bruce Salazar**      | Protects, moves and signs for the evidence. Checks processing results                                                    | Ingrid for evidence. Nadia for checks                    |
| **Priya Dominguez**    | Keeps the incident log and the forms. Second person for an evidence move                                                 | Nadia                                                    |

Who is allowed to do what

|              | Open 424 | Open 426 and safes | Password vault key | Declare to Rapidan Ridge | Enter our Culpeper cage |
|--------------|----------|--------------------|--------------------|--------------------------|-------------------------|
| **Ingrid**   | Yes      | Yes                | Yes                | Yes                      | Yes                     |
| **Terrence** | Yes      | –                  | Yes                | Yes                      | Yes                     |
| **Michael**  | Yes      | –                  | Yes                | –                        | Yes                     |
| **Billy**    | Yes      | –                  | Yes                | –                        | Yes                     |
| **Bruce**    | –        | Yes                | –                  | –                        | Yes                     |
| **Nadia**    | –        | –                  | –                  | –                        | With an escort          |
| **Priya**    | –        | –                  | –                  | –                        | With an escort          |

- Nobody except Ingrid and Terrence can declare. If neither answers, keep calling both, look after the room and the evidence, and have Billy ready to leave.

- A safe is opened with two people present, and one of them is always Bruce or Ingrid.

- Codes, safe combinations and the declaration code are in the password vault. Four people carry the hardware key that opens it. A sealed paper copy of the declaration code is in Ingrid’s bank box.

- Anyone entering the Culpeper building needs photo identification. Anyone not on the list must be escorted by someone who is.

- After 7 p.m. and at weekends the elevators need a badge. The lobby is staffed at all hours.

#### 4. First actions for each kind of trouble

##### Any trouble

1.  People first. If anyone is in danger, leave and call 911.

2.  Write down the time. The 8 hour and 4 hour limits count from when the room stopped working.

3.  Call Terrence, then Michael, then Billy until one answers. That person leads until Terrence is reached.

4.  Call the building engineer and the right service company at once. UPS and cooling engineers take up to 4 hours to arrive, which is also our limit for deciding.

5.  Tell Ingrid within 15 minutes, even if the trouble looks small.

##### Loss of power

1.  Check that it is a power cut and not a tripped panel. Call Keith Berry. He normally calls Pepco.

2.  Both cooling units stop with the power, so the room starts to heat at once.

3.  At **minute 5**, if the power is not back, start the shutdown below. Once begun, finish it.

4.  If you find out late, start anyway and keep the order. The databases are safely down 10 minutes after you begin.

5.  When power returns, follow “Starting the room again”.

**At night, treat a 78°F text as a possible power cut.** The sensor texts about heat, not power. After a power cut, the first text may not come until minute 7 to 9. If you cannot confirm the room has power, start the shutdown.

Last time: May 11, 2026, a Pepco fault of 2 hours 10 minutes. Clean shutdown, back the same afternoon.

##### Loss of cooling

1.  Read the temperature on the display by the UPS, or remotely. Call Keith about the condenser water, and Anacostia Mechanical. Ask Anacostia to bring its two portable coolers.

2.  **Both units off:** if neither restarts within 5 minutes, do the full shutdown. Do not wait for the 78°F text.

3.  **Only CRAC-1 off:** do shutdown step 1 now. Then turn off the archive array and the forensic image store, which nothing else uses. Move the remaining machines off one host and turn that off too. That brings the load from 8.0 kW to about 6.4 kW, which CRAC-2 can carry.

4.  If the room still reaches 85°F, carry on with shutdown steps 2 to 6.

5.  **Only CRAC-2 off:** the room holds its temperature. Book a repair.

Last time: February 19, 2025, condenser loop closed for 5 hours. With Tier 3 and 4 machines off, the room held at 82°F.

##### Water

1.  If water is reaching live equipment, press the red button. Do not step into standing water near power.

2.  From above, usually the 5th floor pantry over rack C: call Keith. He has the only key to the riser closet by the freight elevator, where that supply shuts off.

3.  From CRAC-1 or its pipes: turn the two valves at the north end of the unit a quarter turn. CRAC-1 will stop, so follow “Loss of cooling”.

4.  Cover the top of the racks with the plastic sheeting. Leave front and back open or they will overheat. The sheeting and wet vacuum are in room 426, so Bruce or Ingrid has to open it.

5.  Look at room 426. If water is heading for the safes, call Bruce and go to section 8.

6.  Call Beltway Restoration. Turn nothing on that has been wet.

Last time: July 8, 2024, about two gallons from the 5th floor pantry. The tray caught it. No damage.

##### Fire or smoke

1.  One detector rings a bell. Treat it as real: get out, close the door and call 911.

2.  Two detectors sound a horn. **Thirty seconds later the agent is released.** Get out and close the door.

3.  On the way out, press the red button if the fire is at the equipment and you can reach it safely. Use an extinguisher only on something small, with the exit behind you.

4.  The abort switch holds the release only while you press it. Use it only if you can see that there is no fire.

5.  Leave the safes closed. Do not go to room 426 for evidence.

6.  If the red button was not pressed, the racks are still running with no cooling. Terrence or Michael starts the full shutdown remotely at once.

7.  Nobody goes back in until the Fire Department clears the room and it has been aired. Turn on nothing that has soot in it.

8.  Call Tri-County. Refilling the agent can take two business days. Until then only the sprinkler protects the rooms, so Ingrid decides with Tri-County and the insurer whether to run them. Expect to declare.

##### Kept out of the building

1.  Do not cross a police or fire line. Everyone works from home.

2.  **If the room has power and cooling, this is not an outage.** Terrence watches it remotely and we do not declare.

3.  Call Larkspur and the lobby desk to learn how long it will last, and ask for an escorted visit if it will be more than a day.

4.  If power or cooling fails while nobody can get in, shut down remotely. The outage starts then, and so does the 4 hour limit.

5.  The evidence stays locked in the safes. Moving it needs a staff vehicle at the door.

Last time: January 22, 2026, police closed the block for 3 hours 20 minutes. June 14, 2025, streets closed to vehicles for 11 hours. The room ran normally both times.

##### Shutting the room down

One step after another, by console, from anywhere with the VPN up or from the tray in rack A.

| Step | What goes down                                                                         | Minutes | Running total |
|------|----------------------------------------------------------------------------------------|---------|---------------|
| 1    | Test, intranet, archive, forensic image, processing, ticketing and accounting machines | 3       | 3             |
| 2    | Web, agents, search, productions, file transfer                                        | 3       | 6             |
| 3    | SQL01 and SQL02                                                                        | 4       | 10            |
| 4    | File servers, then MFA01, DC02, DC01                                                   | 2       | 12            |
| 5    | Hosts 1 to 5                                                                           | 2       | 14            |
| 6    | Storage arrays and backup appliance                                                    | 3       | 17            |

Leave the network equipment on so that you can stay connected. Do not log out: the sign-in machines go off in step 4.

##### Starting the room again

1.  Wait for 30 minutes of steady power, with at least one cooling unit running. If only CRAC-2 is running, start Tiers 1 and 2 only.

2.  Start the network, then storage, then the hosts, then DC01. Bring up the rest in the reverse of the shutdown order. Allow 45 minutes.

3.  Nadia and Terrence open a sample of matters before anyone outside is let in.

4.  Michael checks that the next run of every backup job is clean. Priya closes the log.

#### 5. Deciding to move to the standby site

**Declare** when either of these is true:

- The room will be out of service for more than 8 hours, counted from when it stopped.

- It is hour 4 and nobody can say how long it will be.

**Do not declare** when the building is closed but the room is still running.

**Who decides.** Ingrid Flores. If she cannot be reached within 30 minutes, Terrence Whitfield decides. Start calling her in the first 15 minutes so this never uses up the 4 hours.

When to ask

| When              | What Ingrid needs to hear                                                                                                                                          |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Hour 1**        | Terrence: what failed, what is off, what is damaged, and who is repairing it. If it is plainly more than 8 hours, declare now                                      |
| **Hours 2 and 3** | Keith or the service company: a time, and how sure they are. If it looks bad, send Billy toward Culpeper before declaring. It commits us to nothing and gains time |
| **Hour 4**        | The decision. No answer counts as “more than 8 hours”                                                                                                              |

A repair must be finished by **6 hours 45 minutes** for the room to be back by hour 8, because starting it takes 1 hour 15 minutes after power returns. If nobody will promise that, declare.

##### How to declare

1.  Take the declaration code from the password vault. Never send it by email or text.

2.  Call the Rapidan Ridge declaration line. The number is on page 1. It is answered at all hours. Give the code and agreement number RR-2026-0117.

3.  Write down the declaration number, the time, and the name of the person you spoke to. **The time you make this call is +0:00.** Every target and client notice runs from it.

4.  Watch for the email that confirms it. Rapidan Ridge has our computing ready within 4 hours of confirming.

5.  Tell Terrence, Michael, Billy, Nadia, Bruce and Priya. The steps in section 6 begin.

**If things improve.** A declaration can be cancelled without charge within the first hour. After that, carry on.

None of the five incidents since 2024 would have led us to declare. The longest loss of any service was 5 hours, in February 2025, and only Tiers 3 and 4 were off.

#### 6. Bringing services back at Culpeper

Our cage at Culpeper already holds a full set of backup copies, a standby firewall and switch, and two live internet circuits. When we declare, Rapidan Ridge adds computing that is reserved for us. The people named first in the table are assumed to be available, and each does one thing at a time.

Running order

[TABLE]

● A delay here delays the review platform by the same amount. Shaded rows are the moments a service is back. If T2 runs late, Priya finishes it so that Nadia can start R5 on time. Michael adds PRD01 and the Tier 3 machines to the backup jobs as each one comes up.

**Rest before Tier 3.** Steps X1 to X3, K1 and K2 have days to spare. Once productions are back at +16:15, everyone stops for 10 hours. Nobody drives home from Culpeper after a shift like this; book a room. The table shows the soonest these steps could run. With the rest, they start at +26:15 and still meet every target.

Who is busy when

(picture: Chart of recovery steps by person and hour after declaration. Review platform opens at 15 hours 15 minutes against a 16 hour target)

Figure 2. Red outlines mark the chain of steps that sets the time of the review platform.

How this compares with our targets

[TABLE]

Spare time for Tier 3 is counted after the 10 hour rest. The review platform meets the 24 hours in our agreements whether counted from our declaration (+15:15) or from the failure itself (hour 19:15). The June 13, 2026 test timed the individual steps. The whole sequence has not yet been run against the clock.

##### If time is being lost

- **Give R4 to Billy.** He is free from +7:15 and is the named stand-in. Starting R4 at +10:45, while Terrence finishes R3, opens the platform at +14:45.

- **Watch the drive.** N1 allows 2 hours from downtown in normal traffic. Billy can be 30 minutes late before anything else slips.

- **Do not add people to R1.** Most of its 5 hours is checking that cannot be split.

If someone is away

[TABLE]

All cases stay within 24 hours. If Terrence or Michael is away, Billy must take R4 and B1, or the platform is not back until +20:15.

##### Will everything fit?

Yes. Tiers 1 to 3 need 176 of 192 processors, 1,072 of 1,152 GB of memory and 100.5 of 110 TB of storage in the reserved pool. Tier 4 does not fit, so it waits for new equipment in our second cabinet.

##### Tier 4: archive, forensic images, test and intranet

| Step   | Work                                                                                                                    | Who      | Time             | Done by         |
|--------|-------------------------------------------------------------------------------------------------------------------------|----------|------------------|-----------------|
| **H1** | Order one host, an archive array and a forensic image store, on the quick ship list                                     | Terrence | 2 hours          | Day we declare  |
| **H2** | Delivery to cabinet 2. Deliveries are taken Mon to Fri, 7 to 5. Give the duty desk 24 hours’ notice and quote cage C-14 | Supplier | 10 business days | Business day 10 |
| **H3** | Rack, cable and build                                                                                                   | Michael  | 8 hours          | Business day 11 |
| **H4** | Restore FOR01, 40 TB. Runs unattended                                                                                   | Michael  | 37 hours         | Business day 13 |
| **H5** | Restore FS03, 84 TB. Same link, so it follows H4                                                                        | Michael  | 77 hours         | Business day 16 |
| **H6** | Test and intranet machines, when there is time                                                                          | Billy    | 6 hours          | After H5        |

If we declare after the supplier closes, every date moves one business day. Both targets are still met.

#### 7. How much recent work could be lost

We restore from the copies at Culpeper. The most we can lose is the longest gap between two backups plus the time the copy takes to arrive. Figures are from the week ending September 11, 2026, when every job ran clean.

| Service                           | Backed up                                  | Copy takes | Most we could lose | Limit    | Met? |
|-----------------------------------|--------------------------------------------|------------|--------------------|----------|------|
| **Sign-in and identity**          | Every 12 hours                             | 20 min     | 12h 20m            | 24 hours | Yes  |
| **Review platform: databases**    | Every 30 minutes                           | 10 min     | 40 minutes         | 1 hour   | Yes  |
| **Review platform: matter files** | Every 4 hours                              | 45 min     | 4h 45m             | 8 hours  | Yes  |
| **Client file transfer**          | Every hour                                 | 15 min     | 1h 15m             | 4 hours  | Yes  |
| **Productions**                   | Every 4 hours                              | 20 min     | 4h 20m             | 8 hours  | Yes  |
| **Processing**                    | Nightly                                    | 3 hours    | 27 hours           | 48 hours | Yes  |
| **Ticketing and monitoring**      | Every 12 hours                             | 10 min     | 12h 10m            | 24 hours | Yes  |
| **Accounting**                    | Every 12 hours                             | 10 min     | 12h 10m            | 24 hours | Yes  |
| **Closed matter archive**         | Saturdays                                  | 5 hours    | 7 days 5 hours     | 14 days  | Yes  |
| **Forensic images**               | Wednesday and Sunday nights                | 6 hours    | 4 days 6 hours     | 7 days   | Yes  |
| **Test and intranet**             | Saturdays, local only; monthly to Culpeper | 1 hour     | About a month      | None set | –    |

- **Databases can be newer than files.** After a restore, the databases may list documents from the last few hours whose files did not reach Culpeper. Terrence looks for these in R5, and Nadia asks the firm to send them again.

- **Web, agent and search machines** are backed up nightly. They hold no case data, and the indexes can be rebuilt from the files.

- **One missed backup** can double these figures. Michael fixes a failed review platform job the same day.

#### 8. Protecting the evidence

Original devices cannot be recreated, so they have no recovery time. They are protected first wherever that is safe. No item is worth an injury.

Leave it or move it?

| What is happening                                                          | What to do                                                                                                          |
|----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| **Fire or smoke**                                                          | **Leave the safes closed.** They are made for this. Nobody goes in until the Fire Department clears the room        |
| **Water near room 426**                                                    | Move the items if you can get in and out safely. The safes are rated for fire, not for water                        |
| **Cooling lost**                                                           | Leave them while the safes are closed and repairs are under way. Bruce decides if the rooms will stay hot overnight |
| **Power lost, or building closed**                                         | Leave them locked in the safes. Check with the lobby desk that the suite is secure                                  |
| **We have declared and the rooms will be unusable or open to contractors** | Move everything to Culpeper, in daylight if possible                                                                |

Bruce decides on a move. Ingrid decides if he cannot be reached.

##### What comes out first

The rule is how much would be lost for good. Where no verified image exists, the original is the only copy. Where the image has not yet reached Culpeper, the only copy is next door in room 424, in the same danger.

| Order | Take                           | Where                                               | Items | Why                                                                                       |
|-------|--------------------------------|-----------------------------------------------------|-------|-------------------------------------------------------------------------------------------|
| **1** | EV-2026-007, 011, 012, 013     | Safe A, shelf 5                                     | 4     | No verified image. 007 must stay sealed and may not be imaged                             |
| **2** | EV-2026-014, 015               | Safe B, shelf 5                                     | 2     | No verified image                                                                         |
| **3** | EV-2026-010, 008, 009          | Safe A, shelf 5                                     | 3     | Image verified but not yet at Culpeper. 010 is one of a pair with 011: keep them together |
| **4** | All other items on active hold | Safe A, shelves 1 to 4, then safe B, shelves 1 to 4 | 31    | Verified image at Culpeper. A court would still want the original                         |
| **5** | Released items awaiting return | Safe B, shelves 1 to 4                              | 6     | Verified image at Culpeper, and no longer on hold                                         |

Position at close of business Friday, September 11, 2026. Appendix C lists every item in this order. The list changes each week; the rule does not.

**If there is only time for one thing, empty shelf 5 of both safes.** That takes the first nine items and nothing else.

##### How to move it

1.  Two people, one of them Bruce or Ingrid. Priya is normally the second.

2.  Bring the six padded, lockable cases from the forensic lab, room 428. They hold the contents of both safes in one trip.

3.  Take items in the order above. Check each number against Appendix C as it leaves the shelf. Do not open a sealed item. Keep phones in their shielded bags and take their chargers.

4.  Fill in custody form FSD-11 for every item: date, time, from, to, reason, and both signatures.

5.  Lock the case, fit a numbered seal, write the seal number on the forms and photograph the seal.

6.  Drive straight to Culpeper in a staff vehicle. No courier, and never leave the cases unattended.

7.  At Culpeper, Bruce signs in and escorts the second person to cage C-14. Check and photograph the seals before opening a case. Lock the items in our two media cabinets. Rapidan Ridge staff may not handle evidence.

8.  Record the new place of each item on its FSD-11 and in the evidence log. Nadia tells each firm whose items moved, the same day.

9.  To bring items home, do the same in reverse once room 426 has been accepted.

##### If an item is damaged

Do not turn it on, dry it or clean it. Photograph it where it is and note the time. Bruce sends it to Chesapeake Media Recovery, which signs our custody form. Nadia tells the firm the same day.

#### 9. Telling clients and others

Nadia Woods tells clients, and Priya stands in. The time allowed runs from our declaration and is set by each firm’s agreement.

1.  Start as soon as there is a declaration number. Call every firm that is owed a call, and email every firm, **within 2 hours**. That is inside every notice time we have agreed.

2.  Phone first, then email the same person. If nobody answers, leave a message, send the email anyway, and call again at 8 a.m.


… (the rest is in the original file)
